---
title: Tree Traversals
description: Visit every node of a tree exactly once. There are four useful orders, and choosing the right one is usually half of the solution.
level: Beginner
time: 45 min
prereqs:
  - /data-structures/trees/binary-tree/
  - /data-structures/lists/stack/
  - /data-structures/foundations/recursion/
next:
  - /algorithms/tree/lowest-common-ancestor/
  - /algorithms/graph/traversals-bfs-dfs/
---

## The problem

With a list, there is one obvious way to look at everything: from the front to the back. With a tree, there is none. After each node, there are two ways to go on, and you can only take one of them at a time.

```text
              8
          /       \
        4           12
      /   \        /  \
     2     6     10    14
    /     / \
   1     5   7
```

So two questions arise. How do you make sure that nobody is forgotten? And in **which order** do the nodes come?

The second one is the interesting one. Think of folders on a disk. Whoever prints them wants to see a folder *before* its contents. Whoever measures them can only say how large a folder is *after* everything in it has been measured. It is the same tree and the same walk, but another order.

## Building the idea

### Step 1: Walk around the tree

Put your left hand on the tree at the top, and walk around it without ever taking your hand off. You go down on the left side, round each leaf, up again, and down to the next one.

On this walk, you come past each node **three times**:

1. when you arrive from above,
2. when you come back from its left side,
3. when you come back from its right side.

If a side is missing, two of these moments fall together. That does not matter.

### Step 2: Choose the moment for writing down

The walk is always the same. The three classic orders only differ in the moment at which you write down the node:

| Write down | Name | Result |
| --- | --- | --- |
| when arriving, **before** both sides | pre-order | 8 4 2 1 6 5 7 12 10 14 |
| **between** the two sides | in-order | 1 2 4 5 6 7 8 10 12 14 |
| when leaving, **after** both sides | post-order | 1 2 5 7 6 4 10 14 12 8 |

"Pre", "in" and "post" say where the **node** comes. Left always comes before right.

As a program, the walk is almost nothing: *go left, go right*. Where in between do you put the line that writes down? That is the entire difference.

### Step 3: What each order is good for

- **Before**: whoever is above is known first. For everything that goes **from top to bottom**: print a table of contents, copy a tree, save it to a file.
- **After**: whoever is below is finished first. For everything that goes **from bottom to top**: sizes, heights, sums, and deleting.
- **Between**: in a [search tree](/data-structures/trees/binary-search-tree/), everything smaller is on the left, and everything larger is on the right. So the order is **sorted**. Look at the table: 1 2 4 5 6 7 8 10 12 14.

One question helps with nearly every tree problem: *What does a node have to know from others, before it can do its own work?* If it needs something from its children, the work comes after. If it needs something from its parent, it comes before.

### Step 4: Level by level

There is a fourth order: first the root, then everybody one step below it, then everybody two steps below, and so on. No walk round the tree does this, since 12 comes before 2, although they are in quite different places.

Here a **[queue](/data-structures/lists/linked-list/circular-ring-buffer/)** helps. Take the one at the front, and put its children at the end. Whoever is higher up was put in earlier, and so comes out earlier.

If you also want to know where one level ends, use a small trick. Before you begin with a level, look at how many are waiting. These are exactly those of this level, and all who are added later belong to the next one.

### Step 5: Without recursion

Where does a recursive walk remember how to get back? On the [call stack](/data-structures/lists/stack/). So you can also do it yourself, with a stack of your own.

Why would anyone do that?

- You can **stop** and go on later. "The first value above 6" does not need the entire tree.
- A tree that is a million levels deep does not crash.

In-order goes like this. Go to the left as far as possible, and put everybody on the stack on the way. If there is no way further, take the top one, and give it out. Then do the same with its right side: one step to the right, and from there to the left as far as possible. The top of the stack is on the right:

```text
what happens                                  stack     given out
from 8 to the left as far as possible         8 4 2 1
take 1. Nothing on its right                  8 4 2     1
take 2. Nothing on its right                  8 4       2
take 4. To its right side: 6, then left: 5    8 6 5     4
take 5. Nothing on its right                  8 6       5
take 6. To its right side: 7                  8 7       6
take 7. Nothing on its right                  8         7
take 8. To its right side: 12, then left: 10  12 10     8
```

What do those on the stack have in common? Look at the line where 5 is given out. 6 and 8 are waiting. 5 is in the **left side** of both of them. So on the stack are the nodes **in whose left side we are right now**. They themselves come later, and so does everything on their right side.

And 4? It is not on the stack, although it is above 5. We are in its *right* side, so it has had its turn already.

If you can say in one sentence what the things on a stack have in common, you have understood the program.

### Step 6: The children first, without recursion

Post-order is harder. You take a node from the stack, but it is not its turn yet. First, both of its sides have to be finished. So how does it come back afterwards?

**Put it back yourself, and make a mark on it.** Then put its children on top of it. They come off before it does, with everything that is below them. When the marked node turns up again, both sides are done.

Here is the part of the tree with 6, 5 and 7. A star is the mark. It means "second visit":

```text
take  what happens                          stack     given out
      begin with 6                          6
6     put back 6 with a mark, then 7, 5     6* 7 5
5     put back 5 with a mark                6* 7 5*
5*    second visit                          6* 7      5
7     put back 7 with a mark                6* 7*
7*    second visit                          6*        7
6*    second visit: 5 and 7 are done                  6
```

5 is put in last, so that it is on top and comes first.

## What people get wrong

- **"In-order is always sorted."** Only in a search tree. In any other tree, it is just some order.
- **"You can rebuild the tree from one order."** Not from the values alone. 1 2 3 in-order fits five different trees. You need either a second order or marks for the gaps, as in the second problem below.
- **"Level by level is the same as pre-order."** They only begin with the same node.
- **"Recursion is slow."** Rarely by much. The danger is depth, and not speed. In a balanced tree with a million nodes, the depth is only 20.
- **"With a stack instead of the queue, I get the levels too."** You do not. You get a variant of pre-order.

## Try it yourself

{% include viz.html type="tree-traversal" %}

1. Run it with **Pre-order (node, left, right)**. Predict the next node before each step.
2. Choose **In-order (left, node, right)**. Which node comes first, and why is it not the root?
3. With **Post-order (left, right, node)**, the root comes last. Always?
4. Look at the queue in **Level-order (breadth-first)**. How many levels can be in it at the same time?
5. In **In-order with an explicit stack**, compare the stack with the way from the root to the current node. Who is missing from it?
6. **In-order with no stack (Morris)** hangs temporary links into the tree, in order to find the way back. That is clever, and you will rarely need it.

## Operations and their cost

`n` nodes, height `h`. The widest level has `w` nodes.

| Order | Time | Extra memory |
| --- | --- | --- |
| Before, between, after | `O(n)` | `O(h)`, for the way back |
| Level by level | `O(n)` | `O(w)`, up to `n / 2` |
| In-order with your own stack | `O(n)` in total | `O(h)` |
| The next value from it | `O(1)` on average | |
| Morris | `O(n)` | `O(1)`, but the tree is changed for a while |

Every node is visited once, so nothing is faster than `O(n)`. The memory is more interesting. In a balanced tree with a million nodes, the way back needs 20 places. But half of all nodes are on the lowest level, so the queue needs half a million.

In a tree that is one long line, it is the other way round: `h` is a million, and `w` is 1.

## Build it by hand

### Build 1: One walk, three orders

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


@dataclass
class Node:
    value: int
    left: "Node | None" = None
    right: "Node | None" = None


def walk(node: Node | None, order: str, out: list[int]) -> None:
    """The same walk each time. Only the moment of writing down is different."""
    if node is None:
        return
    if order == "before":  # pre-order
        out.append(node.value)
    walk(node.left, order, out)
    if order == "between":  # in-order
        out.append(node.value)
    walk(node.right, order, out)
    if order == "after":  # post-order
        out.append(node.value)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Tree = Option<Box<Node>>;

struct Node {
    value: i32,
    left: Tree,
    right: Tree,
}

#[derive(Clone, Copy, PartialEq)]
enum Order {
    Before,  // pre-order
    Between, // in-order
    After,   // post-order
}

/// The same walk each time. Only the moment of writing down is different.
fn walk(tree: &Tree, order: Order, out: &mut Vec<i32>) {
    let Some(node) = tree else { return };
    if order == Order::Before {
        out.push(node.value);
    }
    walk(&node.left, order, out);
    if order == Order::Between {
        out.push(node.value);
    }
    walk(&node.right, order, out);
    if order == Order::After {
        out.push(node.value);
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Node struct {
	value       int
	left, right *Node
}

// walk is the same each time. Only the moment of writing down is different.
func walk(node *Node, order string, out *[]int) {
	if node == nil {
		return
	}
	if order == "before" { // pre-order
		*out = append(*out, node.value)
	}
	walk(node.left, order, out)
	if order == "between" { // in-order
		*out = append(*out, node.value)
	}
	walk(node.right, order, out)
	if order == "after" { // post-order
		*out = append(*out, node.value)
	}
}
```

</div>
</div>

Normally, you write the three as separate functions with three lines each. Here they are in one, so that you see how little is different.

### Build 2: Level by level

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


def by_level(root: Node | None) -> list[list[int]]:
    levels, waiting = [], deque([root] if root else [])
    while waiting:
        levels.append([node.value for node in waiting])
        for _ in range(len(waiting)):  # exactly those of this level
            node = waiting.popleft()
            waiting.extend(child for child in (node.left, node.right) if child)
    return levels
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn by_level(root: &Tree) -> Vec<Vec<i32>> {
    let mut levels = Vec::new();
    let mut waiting: VecDeque<&Node> = root.as_deref().into_iter().collect();
    while !waiting.is_empty() {
        levels.push(waiting.iter().map(|node| node.value).collect());
        for _ in 0..waiting.len() {
            let node = waiting.pop_front().unwrap(); // exactly those of this level
            waiting.extend(
                [&node.left, &node.right]
                    .into_iter()
                    .filter_map(|t| t.as_deref()),
            );
        }
    }
    levels
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func byLevel(root *Node) (levels [][]int) {
	waiting := []*Node{root}
	for len(waiting) > 0 {
		var level []int
		var next []*Node
		for _, node := range waiting { // exactly those of this level
			if node != nil {
				level = append(level, node.value)
				next = append(next, node.left, node.right)
			}
		}
		if len(level) > 0 {
			levels = append(levels, level)
		}
		waiting = next
	}
	return levels
}
```

</div>
</div>

In Python and Rust, the length is taken **once**, before the loop begins. In Go, the next level is collected in a list of its own. That is the same idea.

### Build 3: One value at a time

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections.abc import Iterator


def in_order(root: Node | None) -> Iterator[int]:
    """One value at a time, without recursion. You may stop whenever you like."""
    waiting: list[Node] = []  # we are still in the left side of all of these
    node = root
    while node or waiting:
        while node:  # as far to the left as possible
            waiting.append(node)
            node = node.left
        node = waiting.pop()
        yield node.value
        node = node.right
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// One value at a time, without recursion. You may stop whenever you like.
struct InOrder<'a> {
    waiting: Vec<&'a Node>, // we are still in the left side of all of these
    next: Option<&'a Node>,
}

impl Iterator for InOrder<'_> {
    type Item = i32;

    fn next(&mut self) -> Option<i32> {
        while let Some(node) = self.next {
            self.waiting.push(node); // as far to the left as possible
            self.next = node.left.as_deref();
        }
        let node = self.waiting.pop()?;
        self.next = node.right.as_deref();
        Some(node.value)
    }
}

fn in_order(root: &Tree) -> InOrder<'_> {
    InOrder {
        waiting: Vec::new(),
        next: root.as_deref(),
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// inOrder gives one value at a time, without recursion. You may stop whenever you like.
func inOrder(root *Node) iter.Seq[int] {
	return func(yield func(int) bool) {
		var waiting []*Node // we are still in the left side of all of these
		for node := root; node != nil || len(waiting) > 0; {
			for ; node != nil; node = node.left { // as far to the left as possible
				waiting = append(waiting, node)
			}
			node = waiting[len(waiting)-1]
			waiting = waiting[:len(waiting)-1]
			if !yield(node.value) {
				return
			}
			node = node.right
		}
	}
}
```

</div>
</div>

This is Step 5, line by line. New is only the way in which a value is handed out:

- **Python**: `yield` gives out one value and freezes the function at this line, with everything it knows. When somebody asks for the next value, it goes on from exactly there. If nobody asks, nothing happens.
- **Rust**: the stack is stored in a `struct`, and each call of `next` does as much as is needed for one value.
- **Go**: the loop calls `yield` for each value. If the answer is `false`, nobody wants any more.

### Build 4: The children first, without recursion

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def after_both(root: Node | None) -> list[int]:
    """Post-order without recursion. Each node is taken from the stack twice."""
    out: list[int] = []
    waiting = [(root, False)]  # a node, and whether this is its second visit
    while waiting:
        node, second = waiting.pop()
        if node is None:
            continue
        if second:  # both sides are finished
            out.append(node.value)
        else:
            waiting.append((node, True))  # come back to it later
            waiting.append((node.right, False))
            waiting.append((node.left, False))  # on top, so it comes first
    return out
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Post-order without recursion. Each node is taken from the stack twice.
fn after_both(root: &Tree) -> Vec<i32> {
    let mut out = Vec::new();
    let mut waiting = vec![(root, false)]; // a node, and whether this is its second visit
    while let Some((tree, second)) = waiting.pop() {
        let Some(node) = tree else { continue };
        if second {
            out.push(node.value); // both sides are finished
        } else {
            waiting.push((tree, true)); // come back to it later
            waiting.push((&node.right, false));
            waiting.push((&node.left, false)); // on top, so it comes first
        }
    }
    out
}

fn tree(value: i32, left: Tree, right: Tree) -> Tree {
    Some(Box::new(Node { value, left, right }))
}

fn show(values: &[i32]) -> String {
    values
        .iter()
        .map(i32::to_string)
        .collect::<Vec<_>>()
        .join(" ")
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// afterBoth is post-order without recursion. Each node is taken from the stack twice.
func afterBoth(root *Node) (out []int) {
	type visit struct {
		node   *Node
		second bool
	}
	waiting := []visit{{root, false}}
	for len(waiting) > 0 {
		v := waiting[len(waiting)-1]
		waiting = waiting[:len(waiting)-1]
		switch {
		case v.node == nil: // a gap
		case v.second: // both sides are finished
			out = append(out, v.node.value)
		default: // come back to it later. The left side is on top, so it comes first
			waiting = append(waiting, visit{v.node, true}, visit{v.node.right, false}, visit{v.node.left, false})
		}
	}
	return out
}

func show(values []int) string { return strings.Trim(fmt.Sprint(values), "[]") }
```

</div>
</div>
{% endraw %}

This is Step 6. Compare it with `walk`: the three lines that put something on the stack are the three things that the recursive function still has to do. They are only written down in reverse, since what is put in last comes out first.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
left = Node(4, Node(2, Node(1)), Node(6, Node(5), Node(7)))
root = Node(8, left, Node(12, Node(10), Node(14)))
for order in ("before", "between", "after"):
    out: list[int] = []
    walk(root, order, out)
    print(f"{order}:", *out)
print("level by level:", *(" ".join(map(str, level)) for level in by_level(root)), sep=" | ")
first_large = next(value for value in in_order(root) if value > 6)
print("the first one above 6:", first_large)
out = []
walk(root, "between", out)
assert list(in_order(root)) == out == sorted(out)
print("after, without recursion:", *after_both(root))

deep = None
for value in range(10_000):
    deep = Node(value, deep)  # one long line to the left
print("10000 levels deep:", len(after_both(deep)), "nodes, and no crash")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let leaf = |value| tree(value, None, None);
let left = tree(4, tree(2, leaf(1), None), tree(6, leaf(5), leaf(7)));
let root = tree(8, left, tree(12, leaf(10), leaf(14)));
for (name, order) in [
    ("before", Order::Before),
    ("between", Order::Between),
    ("after", Order::After),
] {
    let mut out = Vec::new();
    walk(&root, order, &mut out);
    println!("{name}: {}", show(&out));
}
let levels: Vec<String> = by_level(&root).iter().map(|level| show(level)).collect();
println!("level by level: | {}", levels.join(" | "));
println!(
    "the first one above 6: {}",
    in_order(&root).find(|&value| value > 6).unwrap()
);
let mut out = Vec::new();
walk(&root, Order::Between, &mut out);
assert!(in_order(&root).eq(out.iter().copied()) && out.is_sorted());
println!("after, without recursion: {}", show(&after_both(&root)));

let mut deep = None;
for value in 0..10_000 {
    deep = tree(value, deep, None); // one long line to the left
}
let nodes = after_both(&deep).len();
println!("10000 levels deep: {nodes} nodes, and no crash");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
left := &Node{4, &Node{2, &Node{1, nil, nil}, nil}, &Node{6, &Node{5, nil, nil}, &Node{7, nil, nil}}}
root := &Node{8, left, &Node{12, &Node{10, nil, nil}, &Node{14, nil, nil}}}
for _, order := range []string{"before", "between", "after"} {
	var out []int
	walk(root, order, &out)
	fmt.Printf("%s: %s\n", order, show(out))
}
fmt.Print("level by level:")
for _, level := range byLevel(root) {
	fmt.Print(" | ", show(level))
}
fmt.Println()
for value := range inOrder(root) {
	if value > 6 {
		fmt.Println("the first one above 6:", value)
		break
	}
}
var out []int
walk(root, "between", &out)
if !slices.Equal(slices.Collect(inOrder(root)), out) || !slices.IsSorted(out) {
	panic("wrong")
}
fmt.Println("after, without recursion:", show(afterBoth(root)))

var deep *Node
for value := range 10_000 {
	deep = &Node{value, deep, nil} // one long line to the left
}
fmt.Println("10000 levels deep:", len(afterBoth(deep)), "nodes, and no crash")
```

</div>
</div>

```text
before: 8 4 2 1 6 5 7 12 10 14
between: 1 2 4 5 6 7 8 10 12 14
after: 1 2 5 7 6 4 10 14 12 8
level by level: | 8 | 4 12 | 2 6 10 14 | 1 5 7
the first one above 6: 7
after, without recursion: 1 2 5 7 6 4 10 14 12 8
10000 levels deep: 10000 nodes, and no crash
```

Try `walk` with the tree that is 10,000 levels deep. In Python, it ends with a `RecursionError`.

**Break it on purpose.**

**Break 1: a stack instead of the queue.** In `by_level`, take the last one (`pop`) and not the first one.

```text
level by level: | 8 | 4 12 | 4 10 | 2 6 | 2 5 | 1
```

The first two levels look right. But 12 puts its children on top of 4, and they are taken next. So 4 is still waiting in the third line, and 14 does not appear at all. With two levels in the test, you would not have noticed anything.

**Break 2: forget the right side.** In `in_order`, write `node = None` in place of `node = node.right`.

```text
the first one above 6: 8
```

Everything on a right side is missing. 7 is one of those, so the first one above 6 is now 8. An answer that looks quite reasonable is more dangerous than a crash.

**Break 3: write down the node first, and then call it "between".**

```text
AssertionError
```

`sorted(out)` finds this one at once. For search trees, that is the best test there is.

**Break 4: put the marked node on top.** In `after_both`, put in the children first, and then the node with its mark.

```text
after, without recursion: 8 4 2 1 6 5 7 12 10 14
```

Now each node comes back at once, before its children have had their turn. That is pre-order! Which order you get only depends on where the marked node is put. Between its two children, it gives in-order.

## Implementation

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque
from collections.abc import Iterator
from dataclasses import dataclass


@dataclass
class Node:
    value: int
    left: "Node | None" = None
    right: "Node | None" = None


def walk(node: Node | None, order: str, out: list[int]) -> None:
    """The same walk each time. Only the moment of writing down is different."""
    if node is None:
        return
    if order == "before":  # pre-order
        out.append(node.value)
    walk(node.left, order, out)
    if order == "between":  # in-order
        out.append(node.value)
    walk(node.right, order, out)
    if order == "after":  # post-order
        out.append(node.value)


def by_level(root: Node | None) -> list[list[int]]:
    levels, waiting = [], deque([root] if root else [])
    while waiting:
        levels.append([node.value for node in waiting])
        for _ in range(len(waiting)):  # exactly those of this level
            node = waiting.popleft()
            waiting.extend(child for child in (node.left, node.right) if child)
    return levels


def in_order(root: Node | None) -> Iterator[int]:
    """One value at a time, without recursion. You may stop whenever you like."""
    waiting: list[Node] = []  # we are still in the left side of all of these
    node = root
    while node or waiting:
        while node:  # as far to the left as possible
            waiting.append(node)
            node = node.left
        node = waiting.pop()
        yield node.value
        node = node.right


def after_both(root: Node | None) -> list[int]:
    """Post-order without recursion. Each node is taken from the stack twice."""
    out: list[int] = []
    waiting = [(root, False)]  # a node, and whether this is its second visit
    while waiting:
        node, second = waiting.pop()
        if node is None:
            continue
        if second:  # both sides are finished
            out.append(node.value)
        else:
            waiting.append((node, True))  # come back to it later
            waiting.append((node.right, False))
            waiting.append((node.left, False))  # on top, so it comes first
    return out


if __name__ == "__main__":
    left = Node(4, Node(2, Node(1)), Node(6, Node(5), Node(7)))
    root = Node(8, left, Node(12, Node(10), Node(14)))
    for order in ("before", "between", "after"):
        out: list[int] = []
        walk(root, order, out)
        print(f"{order}:", *out)
    print("level by level:", *(" ".join(map(str, level)) for level in by_level(root)), sep=" | ")
    first_large = next(value for value in in_order(root) if value > 6)
    print("the first one above 6:", first_large)
    out = []
    walk(root, "between", out)
    assert list(in_order(root)) == out == sorted(out)
    print("after, without recursion:", *after_both(root))

    deep = None
    for value in range(10_000):
        deep = Node(value, deep)  # one long line to the left
    print("10000 levels deep:", len(after_both(deep)), "nodes, and no crash")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::VecDeque;

type Tree = Option<Box<Node>>;

struct Node {
    value: i32,
    left: Tree,
    right: Tree,
}

#[derive(Clone, Copy, PartialEq)]
enum Order {
    Before,  // pre-order
    Between, // in-order
    After,   // post-order
}

/// The same walk each time. Only the moment of writing down is different.
fn walk(tree: &Tree, order: Order, out: &mut Vec<i32>) {
    let Some(node) = tree else { return };
    if order == Order::Before {
        out.push(node.value);
    }
    walk(&node.left, order, out);
    if order == Order::Between {
        out.push(node.value);
    }
    walk(&node.right, order, out);
    if order == Order::After {
        out.push(node.value);
    }
}

fn by_level(root: &Tree) -> Vec<Vec<i32>> {
    let mut levels = Vec::new();
    let mut waiting: VecDeque<&Node> = root.as_deref().into_iter().collect();
    while !waiting.is_empty() {
        levels.push(waiting.iter().map(|node| node.value).collect());
        for _ in 0..waiting.len() {
            let node = waiting.pop_front().unwrap(); // exactly those of this level
            waiting.extend(
                [&node.left, &node.right]
                    .into_iter()
                    .filter_map(|t| t.as_deref()),
            );
        }
    }
    levels
}

/// One value at a time, without recursion. You may stop whenever you like.
struct InOrder<'a> {
    waiting: Vec<&'a Node>, // we are still in the left side of all of these
    next: Option<&'a Node>,
}

impl Iterator for InOrder<'_> {
    type Item = i32;

    fn next(&mut self) -> Option<i32> {
        while let Some(node) = self.next {
            self.waiting.push(node); // as far to the left as possible
            self.next = node.left.as_deref();
        }
        let node = self.waiting.pop()?;
        self.next = node.right.as_deref();
        Some(node.value)
    }
}

fn in_order(root: &Tree) -> InOrder<'_> {
    InOrder {
        waiting: Vec::new(),
        next: root.as_deref(),
    }
}

/// Post-order without recursion. Each node is taken from the stack twice.
fn after_both(root: &Tree) -> Vec<i32> {
    let mut out = Vec::new();
    let mut waiting = vec![(root, false)]; // a node, and whether this is its second visit
    while let Some((tree, second)) = waiting.pop() {
        let Some(node) = tree else { continue };
        if second {
            out.push(node.value); // both sides are finished
        } else {
            waiting.push((tree, true)); // come back to it later
            waiting.push((&node.right, false));
            waiting.push((&node.left, false)); // on top, so it comes first
        }
    }
    out
}

fn tree(value: i32, left: Tree, right: Tree) -> Tree {
    Some(Box::new(Node { value, left, right }))
}

fn show(values: &[i32]) -> String {
    values
        .iter()
        .map(i32::to_string)
        .collect::<Vec<_>>()
        .join(" ")
}

fn main() {
    let leaf = |value| tree(value, None, None);
    let left = tree(4, tree(2, leaf(1), None), tree(6, leaf(5), leaf(7)));
    let root = tree(8, left, tree(12, leaf(10), leaf(14)));
    for (name, order) in [
        ("before", Order::Before),
        ("between", Order::Between),
        ("after", Order::After),
    ] {
        let mut out = Vec::new();
        walk(&root, order, &mut out);
        println!("{name}: {}", show(&out));
    }
    let levels: Vec<String> = by_level(&root).iter().map(|level| show(level)).collect();
    println!("level by level: | {}", levels.join(" | "));
    println!(
        "the first one above 6: {}",
        in_order(&root).find(|&value| value > 6).unwrap()
    );
    let mut out = Vec::new();
    walk(&root, Order::Between, &mut out);
    assert!(in_order(&root).eq(out.iter().copied()) && out.is_sorted());
    println!("after, without recursion: {}", show(&after_both(&root)));

    let mut deep = None;
    for value in 0..10_000 {
        deep = tree(value, deep, None); // one long line to the left
    }
    let nodes = after_both(&deep).len();
    println!("10000 levels deep: {nodes} nodes, and no crash");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"iter"
	"slices"
	"strings"
)

type Node struct {
	value       int
	left, right *Node
}

// walk is the same each time. Only the moment of writing down is different.
func walk(node *Node, order string, out *[]int) {
	if node == nil {
		return
	}
	if order == "before" { // pre-order
		*out = append(*out, node.value)
	}
	walk(node.left, order, out)
	if order == "between" { // in-order
		*out = append(*out, node.value)
	}
	walk(node.right, order, out)
	if order == "after" { // post-order
		*out = append(*out, node.value)
	}
}

func byLevel(root *Node) (levels [][]int) {
	waiting := []*Node{root}
	for len(waiting) > 0 {
		var level []int
		var next []*Node
		for _, node := range waiting { // exactly those of this level
			if node != nil {
				level = append(level, node.value)
				next = append(next, node.left, node.right)
			}
		}
		if len(level) > 0 {
			levels = append(levels, level)
		}
		waiting = next
	}
	return levels
}

// inOrder gives one value at a time, without recursion. You may stop whenever you like.
func inOrder(root *Node) iter.Seq[int] {
	return func(yield func(int) bool) {
		var waiting []*Node // we are still in the left side of all of these
		for node := root; node != nil || len(waiting) > 0; {
			for ; node != nil; node = node.left { // as far to the left as possible
				waiting = append(waiting, node)
			}
			node = waiting[len(waiting)-1]
			waiting = waiting[:len(waiting)-1]
			if !yield(node.value) {
				return
			}
			node = node.right
		}
	}
}

// afterBoth is post-order without recursion. Each node is taken from the stack twice.
func afterBoth(root *Node) (out []int) {
	type visit struct {
		node   *Node
		second bool
	}
	waiting := []visit{{root, false}}
	for len(waiting) > 0 {
		v := waiting[len(waiting)-1]
		waiting = waiting[:len(waiting)-1]
		switch {
		case v.node == nil: // a gap
		case v.second: // both sides are finished
			out = append(out, v.node.value)
		default: // come back to it later. The left side is on top, so it comes first
			waiting = append(waiting, visit{v.node, true}, visit{v.node.right, false}, visit{v.node.left, false})
		}
	}
	return out
}

func show(values []int) string { return strings.Trim(fmt.Sprint(values), "[]") }

func main() {
	left := &Node{4, &Node{2, &Node{1, nil, nil}, nil}, &Node{6, &Node{5, nil, nil}, &Node{7, nil, nil}}}
	root := &Node{8, left, &Node{12, &Node{10, nil, nil}, &Node{14, nil, nil}}}
	for _, order := range []string{"before", "between", "after"} {
		var out []int
		walk(root, order, &out)
		fmt.Printf("%s: %s\n", order, show(out))
	}
	fmt.Print("level by level:")
	for _, level := range byLevel(root) {
		fmt.Print(" | ", show(level))
	}
	fmt.Println()
	for value := range inOrder(root) {
		if value > 6 {
			fmt.Println("the first one above 6:", value)
			break
		}
	}
	var out []int
	walk(root, "between", &out)
	if !slices.Equal(slices.Collect(inOrder(root)), out) || !slices.IsSorted(out) {
		panic("wrong")
	}
	fmt.Println("after, without recursion:", show(afterBoth(root)))

	var deep *Node
	for value := range 10_000 {
		deep = &Node{value, deep, nil} // one long line to the left
	}
	fmt.Println("10000 levels deep:", len(afterBoth(deep)), "nodes, and no crash")
}
```

</div>
</div>
{% endraw %}

In Go, Build 3 is a function that can be used with `for … range`. In Rust, it is an `Iterator`, and all the usual tools such as `find` and `take` work with it.

## In your standard library

| | Tree | Walks |
| --- | --- | --- |
| Python | `ast.parse`, `os.walk`, `xml.etree` | `os.walk(top, topdown=False)` is post-order |
| Rust | `BTreeMap` | `iter()` is in-order, `range(a..b)` a part of it |
| Go | `filepath.WalkDir`, `ast.Inspect` | both pre-order |

None of them has a general tree for your own data. But the walks are everywhere. `os.walk` even lets you choose, and for deleting folders you need `topdown=False`: a folder must be empty before it can be removed.

## Put it to work

### Where is all my space?

*Folders contain files and further folders. Show each folder with its total size, the largest first.*

This needs both orders. The size of a folder is known only when all folders in it have been measured, so measuring goes **after**. In the list, a folder should stand above its contents, so showing goes **before**. Each folder keeps its result, so that the second walk can use it. Furthermore, a folder can have any number of children, and not only two. The walk stays the same, with a loop instead of *left* and *right*.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass, field


@dataclass
class Folder:
    name: str
    files: int  # megabytes directly in it
    inside: list["Folder"] = field(default_factory=list)
    total: int = 0  # with everything inside. Filled in by measure


def measure(folder: Folder) -> int:
    """After: a folder can only be measured when everything inside is."""
    folder.total = folder.files + sum(measure(child) for child in folder.inside)
    return folder.total


def show(folder: Folder, depth: int = 0) -> None:
    """Before: a folder stands above what is inside."""
    print(f"{'  ' * depth}{folder.name}: {folder.total} MB")
    for child in sorted(folder.inside, key=lambda child: -child.total):
        show(child, depth + 1)


if __name__ == "__main__":
    photos = Folder("photos", 120, [Folder("old", 900), Folder("raw", 2400)])
    music = Folder("music", 700, [Folder("old", 350)])
    home = Folder("home", 5, [Folder("letters", 40), photos, music])
    measure(home)
    show(home)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Folder {
    name: &'static str,
    files: u32, // megabytes directly in it
    inside: Vec<Folder>,
    total: u32, // with everything inside. Filled in by measure
}

/// After: a folder can only be measured when everything inside is.
fn measure(folder: &mut Folder) -> u32 {
    folder.total = folder.files + folder.inside.iter_mut().map(measure).sum::<u32>();
    folder.total
}

/// Before: a folder stands above what is inside.
fn show(folder: &Folder, depth: usize) {
    println!("{}{}: {} MB", "  ".repeat(depth), folder.name, folder.total);
    let mut children: Vec<&Folder> = folder.inside.iter().collect();
    children.sort_by_key(|child| std::cmp::Reverse(child.total));
    for child in children {
        show(child, depth + 1);
    }
}

fn folder(name: &'static str, files: u32, inside: Vec<Folder>) -> Folder {
    let total = 0;
    Folder {
        name,
        files,
        inside,
        total,
    }
}

fn main() {
    let old = folder("old", 900, vec![]);
    let photos = folder("photos", 120, vec![old, folder("raw", 2400, vec![])]);
    let music = folder("music", 700, vec![folder("old", 350, vec![])]);
    let letters = folder("letters", 40, vec![]);
    let mut home = folder("home", 5, vec![letters, photos, music]);
    measure(&mut home);
    show(&home, 0);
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
	"strings"
)

type Folder struct {
	name   string
	files  int // megabytes directly in it
	inside []*Folder
	total  int // with everything inside. Filled in by measure
}

// measure works after: a folder can only be measured when everything inside is.
func measure(folder *Folder) int {
	folder.total = folder.files
	for _, child := range folder.inside {
		folder.total += measure(child)
	}
	return folder.total
}

// show works before: a folder stands above what is inside.
func show(folder *Folder, depth int) {
	fmt.Printf("%s%s: %d MB\n", strings.Repeat("  ", depth), folder.name, folder.total)
	slices.SortFunc(folder.inside, func(a, b *Folder) int { return cmp.Compare(b.total, a.total) })
	for _, child := range folder.inside {
		show(child, depth+1)
	}
}

func folder(name string, files int, inside ...*Folder) *Folder {
	return &Folder{name: name, files: files, inside: inside}
}

func main() {
	photos := folder("photos", 120, folder("old", 900), folder("raw", 2400))
	music := folder("music", 700, folder("old", 350))
	home := folder("home", 5, folder("letters", 40), photos, music)
	measure(home)
	show(home, 0)
}
```

</div>
</div>

```text
home: 4515 MB
  photos: 3420 MB
    raw: 2400 MB
    old: 900 MB
  music: 1050 MB
    old: 350 MB
  letters: 40 MB
```

Two folders are called `old` here. A table with the sizes by *name* would mix them up. That is why each folder stores its own total.

Could you do everything in one walk? Not while printing. When you arrive at `home`, its size is not known yet.

### Save a tree and load it again

*Write a tree as a line of text, so that it can be built again exactly as it was.*

The values alone are not enough, as you know from above. But if you also write down **the gaps**, one order is enough. Pre-order is the most convenient one, since the root comes first when reading: you build the node, and after that both of its sides.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections.abc import Iterator


class Node:
    def __init__(self, value: int, left: "Node | None" = None, right: "Node | None" = None) -> None:
        self.value, self.left, self.right = value, left, right


def save(node: Node | None) -> str:
    """Before: first the node, then its left side, then its right side. A gap is a dot."""
    return "." if node is None else f"{node.value} {save(node.left)} {save(node.right)}"


def load(words: Iterator[str]) -> Node | None:
    """Reads in the same order in which it was written."""
    word = next(words)
    return None if word == "." else Node(int(word), load(words), load(words))


if __name__ == "__main__":
    tree = Node(8, Node(4, None, Node(6)), Node(12))
    text = save(tree)
    print(text)
    copy = load(iter(text.split()))
    assert copy and save(copy) == text and copy.left and copy.left.right
    print("4 has nothing on the left and", copy.left.right.value, "on the right")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::str::Split;

type Tree = Option<Box<Node>>;

struct Node {
    value: i32,
    left: Tree,
    right: Tree,
}

fn node(value: i32, left: Tree, right: Tree) -> Tree {
    Some(Box::new(Node { value, left, right }))
}

/// Before: first the node, then its left side, then its right side. A gap is a dot.
fn save(tree: &Tree) -> String {
    match tree {
        None => ".".to_string(),
        Some(node) => format!("{} {} {}", node.value, save(&node.left), save(&node.right)),
    }
}

/// Reads in the same order in which it was written.
fn load(words: &mut Split<char>) -> Tree {
    let value = words.next()?.parse().ok()?; // a dot is no number, so it is a gap
    let left = load(words);
    node(value, left, load(words))
}

fn main() {
    let tree = node(8, node(4, None, node(6, None, None)), node(12, None, None));
    let text = save(&tree);
    println!("{text}");
    let copy = load(&mut text.split(' '));
    assert_eq!(save(&copy), text);
    let four = copy.unwrap().left.unwrap();
    assert!(four.left.is_none());
    println!(
        "{} has nothing on the left and {} on the right",
        four.value,
        four.right.unwrap().value
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"strconv"
	"strings"
)

type Node struct {
	value       int
	left, right *Node
}

// save works before: first the node, then its left side, then its right side. A gap is a dot.
func save(node *Node) string {
	if node == nil {
		return "."
	}
	return fmt.Sprintf("%d %s %s", node.value, save(node.left), save(node.right))
}

// load reads in the same order in which it was written.
func load(words *[]string) *Node {
	word := (*words)[0]
	*words = (*words)[1:]
	value, err := strconv.Atoi(word)
	if err != nil { // a dot is no number, so it is a gap
		return nil
	}
	left := load(words)
	return &Node{value, left, load(words)}
}

func main() {
	tree := &Node{8, &Node{4, nil, &Node{6, nil, nil}}, &Node{12, nil, nil}}
	text := save(tree)
	fmt.Println(text)
	words := strings.Fields(text)
	copied := load(&words)
	if save(copied) != text || copied.left.left != nil {
		panic("wrong")
	}
	fmt.Println(copied.left.value, "has nothing on the left and", copied.left.right.value, "on the right")
}
```

</div>
</div>

```text
8 4 . 6 . . 12 . .
4 has nothing on the left and 6 on the right
```

`load` does not know in advance where the left side ends. It does not have to. It reads until the left side is complete, and what comes after that belongs to the right side. In the same way, compilers read nested brackets.

## Where it is used

- **Compilers** calculate `(2 + 3) * 4` in post-order: first both sides, then the sign.
- **Web browsers** go from top to bottom for colours and fonts, since children inherit them. For heights, they go from bottom to top.
- **Databases** read ranges in sorted order from a [B-tree](/data-structures/storage/b-tree/). That is in-order.
- **Deleting** a tree or a folder: post-order.
- **Build tools** build a module after everything that it needs. That is post-order in a graph, and it is called [topological sorting](/algorithms/graph/topological-sort/).

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Every node matters: count, add up, print, copy, check.
- *Before* for things that are passed down, *after* for things that are passed up.
- *Level by level* if the distance from the root counts.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- You are looking for one value in a search tree. Go down directly: `O(h)`.
- The same question comes again and again. Store the answer in the nodes, as [balanced trees](/data-structures/trees/avl-tree/) do with their height.
- There are circles. Then you have to remember who has been visited, as in [graphs](/algorithms/graph/traversals-bfs-dfs/).

</div>
</div>

## Drawbacks

- **Recursion needs depth.** In Python, it is over at about 1,000 levels. Rust and Go go much further, but Rust crashes hard at the end.
- **Level by level needs a lot of memory** in wide trees.
- **Changing while walking** is dangerous. If you delete the node at which you are standing, the way on is gone. In post-order it works, since the children are finished already.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Find a value | [Search tree](/data-structures/trees/binary-search-tree/), directly | One way instead of all. |
| Sums over ranges, with changes | [Segment tree](/data-structures/trees/segment-tree/) | The sums are stored in the nodes. |
| The nearest one that fulfils a condition | Level by level, and stop at the first one | The others would go deep first. |
| Relations with circles | [Graph traversal](/algorithms/graph/traversals-bfs-dfs/) | It remembers who has been visited. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "how large is the folder, with everything in it?" | The children first, then the node. |
| "print it, with everything inside moved to the right" | The node first, then the children. |
| "in order", from a search tree | Left, node, right. |
| "floor by floor", "all on the third level" | A queue, and not a stack. |

**Change one sentence.** "*Delete* the folder with everything in it." The children first, because a folder must be empty before it can go. "*Copy* the folder with everything in it." The node first, because the children need a place to go to.

**The question that decides.** Does the node need something from its children, or do the children need something from the node?

## Check yourself

<details class="check">
<summary>You want the height of each node. Which order?</summary>
<p>After. The height is one more than that of the higher child, so both children have to be finished.</p>
</details>

<details class="check">
<summary>You want the depth of each node. Which order?</summary>
<p>Before. The depth is one more than that of the parent.</p>
</details>

<details class="check">
<summary>In pre-order, the values are 5 3 9. In-order, they are 3 5 9. What does the tree look like?</summary>
<p>5 comes first in pre-order, so it is the root. In-order, 3 stands before it, so it is on the left, and 9 is on the right.</p>
</details>

<details class="check">
<summary>How much is in the queue at most, with 1,000 nodes in a single line?</summary>
<p>One. Each level has only one node.</p>
</details>

<details class="check">
<summary>What is on the stack in Build 3 when 5 is given out?</summary>
<p>6 and 8, with 6 on top. Their left sides are still being worked on. 4 is finished already, since 5 is to its right.</p>
</details>

## Practice

The expected results are in brackets. “The tree of this page” is the one from the beginning, with 8 on top.

1. **Before both, without recursion.** Pre-order with a stack of your own. You do not need any marks. (8 4 2 1 6 5 7 12 10 14)
2. **In zigzag.** Level by level, but every second level from right to left. (8, then 12 4, then 2 6 10 14, then 7 5 1)
3. **The k-th smallest value** of a search tree, without looking at all. (The third one is 4. And there is no eleventh one.)
4. **The same in the mirror?** Is the left side the mirror image of the right side? (A 1 with a 2 on each side: below the left 2 there are 3 and 4, and below the right 2 there are 4 and 3. That is one. With 3 and 4 on both sides, it is not.)
5. **Who is next?** Each node also knows its parent. You are standing at a node of a search tree. Find the one with the next larger value, without starting at the root. (After the 7 comes the 8, after the 8 the 10, and after the 14 nobody.)
6. **The same content?** Two search trees look different. Do they contain the same values? Stop at the first difference. (2 with 1 and 3 below it, and a chain 1, 2, 3: yes. The chain without the 3: no)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Take a node, give it out, and put in its children. Which one has to be put in first, so that the left one comes out first?</p>
<p><strong>2.</strong> Collect each level as before, and turn round every second one.</p>
<p><strong>3.</strong> Build 3, and stop after k values.</p>
<p><strong>4.</strong> Walk with two nodes at once. The left one of the one belongs to the right one of the other.</p>
<p><strong>5.</strong> If there is a right side: one step to the right, and then to the left as far as possible. If not, go up until you come from a left side.</p>
<p><strong>6.</strong> Build 3 for both trees, and ask each of them for one value in turn. Do not forget that one of them may end earlier.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
from itertools import zip_longest


# 1. right in first, left on top
def before_both(root: Node | None) -> list[int]:
    out, waiting = [], [root]
    while waiting:
        node = waiting.pop()
        if node:
            out.append(node.value)
            waiting += [node.right, node.left]
    return out


def zigzag(root: Node | None) -> list[list[int]]:  # 2.
    levels = by_level(root)
    return [level[::-1] if i % 2 else level for i, level in enumerate(levels)]


def kth(root: Node | None, k: int) -> int | None:  # 3. one value at a time
    for count, value in enumerate(in_order(root), start=1):
        if count == k:
            return value
    return None


def mirrored(a: Node | None, b: Node | None) -> bool:  # 4. two walks at once
    if a is None or b is None:
        return a is b
    if a.value != b.value:
        return False
    return mirrored(a.left, b.right) and mirrored(a.right, b.left)


class Linked:  # 5. a search tree in which everybody knows their parent
    def __init__(self, value: int, parent: "Linked | None" = None) -> None:
        self.value, self.parent = value, parent
        self.left: Linked | None = None
        self.right: Linked | None = None


def linked(node: Node | None, parent: Linked | None = None) -> Linked | None:
    if node is None:
        return None
    out = Linked(node.value, parent)
    out.left, out.right = linked(node.left, out), linked(node.right, out)
    return out


def find(node: Linked, value: int) -> Linked:
    while node.value != value:
        node = node.left if value < node.value else node.right
    return node


def next_one(node: Linked) -> Linked | None:
    if node.right:  # one step to the right, and then to the left
        node = node.right
        while node.left:
            node = node.left
        return node
    while node.parent and node is node.parent.right:
        node = node.parent  # this one had its turn before us
    return node.parent


def same_content(a: Node | None, b: Node | None) -> bool:  # 6.
    return all(x == y for x, y in zip_longest(in_order(a), in_order(b)))


if __name__ == "__main__":
    left = Node(4, Node(2, Node(1)), Node(6, Node(5), Node(7)))
    root = Node(8, left, Node(12, Node(10), Node(14)))
    print(before_both(root))
    print(zigzag(root))
    print(kth(root, 3), kth(root, 11))
    side, turned = Node(2, Node(3), Node(4)), Node(2, Node(4), Node(3))
    print(mirrored(side, turned), mirrored(side, side))
    top = linked(root)
    for value in (7, 8, 14):
        after = next_one(find(top, value))
        print(value, "then", after.value if after else "nobody", end="; ")
    print()
    chain = Node(1, None, Node(2, None, Node(3)))
    print(same_content(Node(2, Node(1), Node(3)), chain), end=" ")
    print(same_content(Node(2, Node(1), Node(3)), Node(1, None, Node(2))))
```

In exercise 6, `zip_longest` goes on with `None` when one of the trees has come to its end. With a plain `zip`, the missing 3 would not be noticed.

</details>
