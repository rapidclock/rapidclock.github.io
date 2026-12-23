---
title: Lowest Common Ancestor
description: Two nodes of a tree. Where do their ways to the top meet for the first time? Three methods, from two fingers up to jumps of powers of two.
level: Intermediate
time: 40 min
prereqs:
  - /algorithms/tree/traversals/
  - /data-structures/trees/binary-search-tree/
next:
  - /algorithms/graph/traversals-bfs-dfs/
  - /data-structures/trees/segment-tree/
---

## The problem

Two colleagues want something approved. Who is the **lowest** boss who is responsible for both? The head of the company certainly is. But nobody wants to bother them with it.

In a tree, everybody has exactly one way up to the root. If two of them set off, their ways meet somewhere, and from there on they are the same. The first common point is the **lowest common ancestor**.

```text
                       20
               /               \
            10                   30
          /    \               /    \
        5       15           25      35
       / \     /  \                 /  \
      3   7  12    17             33    40
```

7 goes over 5, **10**, 20. 17 goes over 15, **10**, 20. They meet at 10.

This one node also answers other questions. The only way from 7 to 17 is up to 10 and down again. So it tells you **how far apart** two nodes are.

## Building the idea

### Step 1: Write down one way, and check the other

Write down all nodes on the way from 7 to the root: 7, 5, 10, 20. Then climb up from 17, and look at each step whether the node is on your list. 17: no. 15: no. 10: yes.

This is right, simple, and for a small tree completely sufficient. It needs memory for one way.

### Step 2: Two fingers

Put one finger on each node. If both go up at the same speed, do they arrive at the meeting point at the same time?

Only if they **started at the same depth**. 10 is one step below the root, 3 is three steps below. If both go at once, the finger from 10 has passed the meeting point long before the other one arrives.

So first the lower finger climbs alone, until both are equally high. From then on, both have the same distance to every common ancestor. Now they climb together, and where they meet, that is it.

One case comes for free: if one node lies *above* the other, the lower finger arrives exactly at it while catching up. The answer is then the upper node itself. That is how it is defined, and it is what you want: whoever asks for their own approval together with their boss needs the boss.

### Step 3: If the tree is sorted

In a [search tree](/data-structures/trees/binary-search-tree/), you do not have to climb at all. Start at the **top**.

- Are both values smaller than the node? Then both are on the left. Go left.
- Are both larger? Go right.
- Otherwise, one is here and one is there, or one of them is the node itself. Here their ways part. Finished.

For 7 and 17: 20 is larger than both, so go left. 10 lies between them. That is the answer, after two looks. Nobody had to search for 7 or 17.

### Step 4: If there are no links to the parents

In many trees, each node only knows its children. Then let the answer come up from below, in [post-order](/algorithms/tree/traversals/). Each node asks both sides: *"Have you found one of the two?"*

- If I am one of them myself, I report myself.
- If **both** sides report something, the ways part at me. I report myself.
- If only one side reports something, I pass it on.

What arrives at the top is the answer. You have to visit the entire tree for this, since you do not know where to look.

### Step 5: Big jumps

What if there are a million questions, and the tree is 10,000 levels deep? Two fingers then need up to 10,000 steps for each question.

The slow part is that a finger goes only **one** step at a time. So prepare more for each node: who is 1 step above, who is 2 above, who is 4, 8, 16 above?

This table is easy to make, because **4 steps are twice 2 steps**. The one 4 above me is the one 2 above the one 2 above me. Each row comes from the one before.

With this, you can climb by any number of steps very quickly. 13 steps are 8 + 4 + 1, so three jumps. That is just the number in binary.

Now the second part: how far do both have to go together? You do not know it. So try the **biggest jump first**, with this rule:

> If they would land at **different** nodes, jump. If they would land at the **same** node, do not.

At the same node, you may have gone too far: it is a common ancestor, but perhaps not the lowest one. If you refuse such jumps and try smaller ones, you end up **directly below** the meeting point. One more step, and you are there.

14 kinds of jumps are enough for 10,000 levels. A question needs about 28 looks instead of 10,000 steps.

## What people get wrong

- **"Both fingers go up at once, and that is enough."** Only from the same depth.
- **"The common ancestor has to be above both."** A node counts as its own ancestor. For 10 and 3, the answer is 10.
- **"Smaller on the left, larger on the right: works everywhere."** Only in a search tree.
- **"With the jumps: jump if they meet."** Then you are perhaps too high up, and you do not notice it.
- **"If only one of the two is in the tree, the method from Step 4 finds an error."** It does not. It reports the one that it has found. Check this beforehand.

## Try it yourself

{% include viz.html type="lca" %}

1. Run it with 7 and 17 and **Binary search tree: find the split**. How many nodes are looked at?
2. Choose **Any binary tree: recursive search** with the same numbers. How many now?
3. Choose **Parent pointers: climb together**, and set p to 10 and q to 3. Which finger goes first?
4. Look for two nodes whose answer is 20, and which are both as deep as possible.

## Operations and their cost

`n` nodes, height `h`.

| Method | Prepare | One question | Memory |
| --- | --- | --- | --- |
| Write down one way | | `O(h)` | `O(h)` |
| Two fingers | `O(n)` for the depths | `O(h)` | `O(n)` |
| Search tree, from above | | `O(h)` | `O(1)` |
| From below, without parents | | `O(n)` | `O(h)` |
| **Big jumps** | `O(n log h)` | `O(log h)` | `O(n log h)` |

For a balanced tree with a million nodes, `h` is about 20. Then two fingers are just as good as the jumps, and much simpler. Jumps are worth it only for **tall** trees and **many** questions.

## Build it by hand

### Build 1: A family, from below

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Family:
    """A tree, stored from below: each node only knows its parent."""

    def __init__(self, parent_of: dict[int, int]) -> None:
        self.parent = parent_of  # the root is its own parent
        self.depth: dict[int, int] = {}
        for node in parent_of:  # in any order
            way = []
            while node not in self.depth and self.parent[node] != node:
                way.append(node)  # climb, until we know how deep we are
                node = self.parent[node]
            self.depth.setdefault(node, 0)  # only the root has no depth yet
            for below in reversed(way):  # and down again, one deeper each time
                self.depth[below] = self.depth[self.parent[below]] + 1

    def up_from(self, node: int) -> list[int]:
        way = [node]
        while self.parent[way[-1]] != way[-1]:
            way.append(self.parent[way[-1]])
        return way
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Up = HashMap<u32, u32>; // from each node to one above it

/// A tree, stored from below: each node only knows its parent.
struct Family {
    parent: Up, // the root is its own parent
    depth: HashMap<u32, usize>,
}

impl Family {
    /// Pairs of node and parent, in any order.
    fn new(pairs: &[(u32, u32)]) -> Self {
        let parent: Up = pairs.iter().copied().collect();
        let mut depth = HashMap::new();
        for &(mut node, _) in pairs {
            let mut way = Vec::new();
            while !depth.contains_key(&node) && parent[&node] != node {
                way.push(node); // climb, until we know how deep we are
                node = parent[&node];
            }
            let mut deep = *depth.entry(node).or_insert(0); // only the root has no depth yet
            for below in way.into_iter().rev() {
                deep += 1; // and down again, one deeper each time
                depth.insert(below, deep);
            }
        }
        Family { parent, depth }
    }

    fn up_from(&self, node: u32) -> Vec<u32> {
        let above = |&node: &u32| Some(self.parent[&node]).filter(|&parent| parent != node);
        std::iter::successors(Some(node), above).collect()
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Family is a tree, stored from below: each node only knows its parent.
type Family struct {
	parent map[int]int // the root is its own parent
	depth  map[int]int
}

// NewFamily gets pairs of node and parent, in any order.
func NewFamily(pairs [][2]int) *Family {
	f := &Family{map[int]int{}, map[int]int{}}
	for _, pair := range pairs {
		f.parent[pair[0]] = pair[1]
	}
	for node := range f.parent {
		var way []int
		for f.depth[node] == 0 && f.parent[node] != node {
			way = append(way, node) // climb, until we know how deep we are
			node = f.parent[node]
		}
		for _, below := range slices.Backward(way) { // and down again, one deeper each time
			f.depth[below] = f.depth[f.parent[below]] + 1
		}
	}
	return f
}

func (f *Family) UpFrom(node int) []int {
	way := []int{node}
	for f.parent[node] != node {
		node = f.parent[node]
		way = append(way, node)
	}
	return way
}
```

</div>
</div>

The tree is a map from each node to its parent. Many real trees look like this: an employee table with a column `boss_id`, folders, comments with replies. The root has itself as parent. This saves many special cases later: whoever climbs too far simply stays at the top.

Such a table is in no special order. An employee may stand above their boss. So to find the depth of a node, climb until you come to somebody whose depth is known, and count on the way back down. No node is climbed over twice.

### Build 2: Two fingers

This belongs to the class `Family`:

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Family:
    def meet(self, a: int, b: int) -> int:
        """Climb step by step."""
        while self.depth[a] > self.depth[b]:
            a = self.parent[a]
        while self.depth[b] > self.depth[a]:
            b = self.parent[b]
        while a != b:  # the same depth from here on, so they arrive together
            a, b = self.parent[a], self.parent[b]
        return a
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Climb step by step.
fn meet(&self, mut a: u32, mut b: u32) -> u32 {
    while self.depth[&a] > self.depth[&b] {
        a = self.parent[&a];
    }
    while self.depth[&b] > self.depth[&a] {
        b = self.parent[&b];
    }
    while a != b {
        (a, b) = (self.parent[&a], self.parent[&b]); // same depth: they arrive together
    }
    a
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Meet climbs step by step.
func (f *Family) Meet(a, b int) int {
	for f.depth[a] > f.depth[b] {
		a = f.parent[a]
	}
	for f.depth[b] > f.depth[a] {
		b = f.parent[b]
	}
	for a != b { // the same depth from here on, so they arrive together
		a, b = f.parent[a], f.parent[b]
	}
	return a
}
```

</div>
</div>

### Build 3: Prepare the jumps

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Jumps:
    def __init__(self, family: Family) -> None:
        self.depth = family.depth
        self.up = [family.parent]  # up[0] goes 1 step up, up[1] goes 2, up[2] goes 4 ...
        while 2 ** len(self.up) <= max(self.depth.values()):
            half = self.up[-1]
            self.up.append({node: half[half[node]] for node in half})
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Jumps<'a> {
    depth: &'a HashMap<u32, usize>,
    up: Vec<Up>, // up[0] goes 1 step up, up[1] goes 2, up[2] goes 4 ...
}

impl<'a> Jumps<'a> {
    fn new(family: &'a Family) -> Self {
        let deepest = *family.depth.values().max().unwrap();
        let mut up = vec![family.parent.clone()];
        while 1 << up.len() <= deepest {
            let half = up.last().unwrap();
            let twice = half
                .iter()
                .map(|(&node, middle)| (node, half[middle]))
                .collect();
            up.push(twice);
        }
        Jumps {
            depth: &family.depth,
            up,
        }
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Jumps struct {
	depth map[int]int
	up    []map[int]int // up[0] goes 1 step up, up[1] goes 2, up[2] goes 4 ...
}

func NewJumps(f *Family) *Jumps {
	deepest := slices.Max(slices.Collect(maps.Values(f.depth)))
	up := []map[int]int{f.parent}
	for 1<<len(up) <= deepest {
		half, twice := up[len(up)-1], map[int]int{}
		for node, middle := range half {
			twice[node] = half[middle]
		}
		up = append(up, twice)
	}
	return &Jumps{f.depth, up}
}
```

</div>
</div>

`half[half[node]]` is the whole trick: twice half the way.

### Build 4: Jump

And this belongs to the class `Jumps`:

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Jumps:
    def meet(self, a: int, b: int) -> int:
        """Climb with big jumps."""
        if self.depth[a] < self.depth[b]:
            a, b = b, a
        higher = self.depth[a] - self.depth[b]
        for i, up in enumerate(self.up):
            if higher >> i & 1:  # 5 levels are 4 + 1
                a = up[a]
        if a == b:
            return a
        for up in reversed(self.up):  # the biggest first, and stay just below the meeting point
            if up[a] != up[b]:
                a, b = up[a], up[b]
        return self.up[0][a]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Climb with big jumps.
fn meet(&self, mut a: u32, mut b: u32) -> u32 {
    if self.depth[&a] < self.depth[&b] {
        (a, b) = (b, a);
    }
    let higher = self.depth[&a] - self.depth[&b];
    for (i, up) in self.up.iter().enumerate() {
        if higher >> i & 1 == 1 {
            a = up[&a]; // 5 levels are 4 + 1
        }
    }
    if a == b {
        return a;
    }
    for up in self.up.iter().rev() {
        // the biggest first, and stay just below the meeting point
        if up[&a] != up[&b] {
            (a, b) = (up[&a], up[&b]);
        }
    }
    self.up[0][&a]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Meet climbs with big jumps.
func (j *Jumps) Meet(a, b int) int {
	if j.depth[a] < j.depth[b] {
		a, b = b, a
	}
	higher := j.depth[a] - j.depth[b]
	for i, up := range j.up {
		if higher>>i&1 == 1 { // 5 levels are 4 + 1
			a = up[a]
		}
	}
	if a == b {
		return a
	}
	for _, up := range slices.Backward(j.up) { // the biggest first
		if up[a] != up[b] { // and stay just below the meeting point
			a, b = up[a], up[b]
		}
	}
	return j.up[0][a]
}
```

</div>
</div>

`higher >> i & 1` looks at one single [binary digit](/data-structures/foundations/binary-numbers/) of `higher`. Is it a 1? Then the jump of this size is needed: 1, 2, 4, 8 and so on. In the second loop, each jump is needed at most once. If two jumps of 4 were possible, the jump of 8 would have been possible before.

### Build 5: The search tree

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def meet_in_search_tree(parent_of: dict[int, int], a: int, b: int) -> int:
    """If the values are sorted, it is the first one from above that lies between a and b."""
    children: dict[int, list[int]] = {node: [] for node in parent_of}
    for node, parent in parent_of.items():
        if node != parent:
            children[parent].append(node)
    node = next(node for node, parent in parent_of.items() if node == parent)
    while not min(a, b) <= node <= max(a, b):
        node = next(child for child in children[node] if (child < node) == (a < node))
    return node
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// If the values are sorted, it is the first one from above that lies between a and b.
fn meet_in_search_tree(parent: &Up, a: u32, b: u32) -> u32 {
    let mut children: HashMap<u32, Vec<u32>> = HashMap::new();
    for (&node, &above) in parent.iter().filter(|(node, above)| node != above) {
        children.entry(above).or_default().push(node);
    }
    let mut node = *parent.iter().find(|(node, above)| node == above).unwrap().0;
    while node < a.min(b) || node > a.max(b) {
        node = *children[&node]
            .iter()
            .find(|&&child| (child < node) == (a < node))
            .unwrap();
    }
    node
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// meetInSearchTree: if the values are sorted, it is the first one from above between a and b.
func meetInSearchTree(parent map[int]int, a, b int) int {
	children, node := map[int][]int{}, 0
	for child, above := range parent {
		if child == above {
			node = child // begin at the root
		} else {
			children[above] = append(children[above], child)
		}
	}
	for node < min(a, b) || node > max(a, b) {
		here := node
		sameSide := func(child int) bool { return (child < here) == (a < here) }
		node = children[here][slices.IndexFunc(children[here], sameSide)]
	}
	return node
}
```

</div>
</div>

### Check it

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
parent_of = {3: 5, 7: 5, 12: 15, 17: 15, 33: 35, 40: 35}  # in no special order
parent_of |= {20: 20, 10: 20, 30: 20, 5: 10, 15: 10, 25: 30, 35: 30}
family = Family(parent_of)
jumps = Jumps(family)
print("from 7 up:", *family.up_from(7))
print("from 17 up:", *family.up_from(17))
for a, b in [(7, 17), (3, 15), (10, 3), (12, 33)]:
    print(f"{a} and {b} meet at {family.meet(a, b)}")
for a in parent_of:
    for b in parent_of:
        assert family.meet(a, b) == jumps.meet(a, b) == meet_in_search_tree(parent_of, a, b)

x, parent_of = 1, {0: 0}  # a large tree, and a very tall one
for node in range(1, 20_000):
    x = x * 48271 % 2147483647
    parent_of[node] = max(0, node - 1 - x % 3)
family = Family(parent_of)
jumps = Jumps(family)
print(f"20000 nodes, up to {max(family.depth.values())} deep, and {len(jumps.up)} kinds of jumps")
for _ in range(200):
    x = x * 48271 % 2147483647
    a, b = x % 20_000, x // 20_000 % 20_000
    assert family.meet(a, b) == jumps.meet(a, b)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let pairs = [
    (3, 5),
    (7, 5),
    (12, 15),
    (17, 15),
    (33, 35),
    (40, 35),
    (20, 20),
    (10, 20),
    (30, 20),
    (5, 10),
    (15, 10),
    (25, 30),
    (35, 30),
];
let family = Family::new(&pairs);
let jumps = Jumps::new(&family);
for node in [7, 17] {
    let way: Vec<String> = family.up_from(node).iter().map(u32::to_string).collect();
    println!("from {node} up: {}", way.join(" "));
}
for (a, b) in [(7, 17), (3, 15), (10, 3), (12, 33)] {
    println!("{a} and {b} meet at {}", family.meet(a, b));
}
for (a, _) in pairs {
    for (b, _) in pairs {
        assert_eq!(family.meet(a, b), jumps.meet(a, b));
        assert_eq!(family.meet(a, b), meet_in_search_tree(&family.parent, a, b));
    }
}

let (mut x, mut pairs) = (1i64, vec![(0, 0)]); // a large tree, and a very tall one
for node in 1..20_000i64 {
    x = x * 48271 % 2147483647;
    pairs.push((node as u32, (node - 1 - x % 3).max(0) as u32));
}
let family = Family::new(&pairs);
let jumps = Jumps::new(&family);
let deepest = family.depth.values().max().unwrap();
println!(
    "20000 nodes, up to {deepest} deep, and {} kinds of jumps",
    jumps.up.len()
);
for _ in 0..200 {
    x = x * 48271 % 2147483647;
    let (a, b) = ((x % 20_000) as u32, (x / 20_000 % 20_000) as u32);
    assert_eq!(family.meet(a, b), jumps.meet(a, b));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
pairs := [][2]int{
	{3, 5}, {7, 5}, {12, 15}, {17, 15}, {33, 35}, {40, 35}, // in no special order
	{20, 20}, {10, 20}, {30, 20}, {5, 10}, {15, 10}, {25, 30}, {35, 30},
}
family := NewFamily(pairs)
jumps := NewJumps(family)
for _, node := range []int{7, 17} {
	fmt.Printf("from %d up: %s\n", node, strings.Trim(fmt.Sprint(family.UpFrom(node)), "[]"))
}
for _, p := range [][2]int{{7, 17}, {3, 15}, {10, 3}, {12, 33}} {
	fmt.Printf("%d and %d meet at %d\n", p[0], p[1], family.Meet(p[0], p[1]))
}
for a := range family.parent {
	for b := range family.parent {
		meet := family.Meet(a, b)
		if meet != jumps.Meet(a, b) || meet != meetInSearchTree(family.parent, a, b) {
			panic("wrong")
		}
	}
}

x, pairs := 1, [][2]int{{0, 0}} // a large tree, and a very tall one
for node := 1; node < 20_000; node++ {
	x = x * 48271 % 2147483647
	pairs = append(pairs, [2]int{node, max(0, node-1-x%3)})
}
family = NewFamily(pairs)
jumps = NewJumps(family)
deepest := slices.Max(slices.Collect(maps.Values(family.depth)))
fmt.Printf("20000 nodes, up to %d deep, and %d kinds of jumps\n", deepest, len(jumps.up))
for range 200 {
	x = x * 48271 % 2147483647
	a, b := x%20_000, x/20_000%20_000
	if family.Meet(a, b) != jumps.Meet(a, b) {
		panic("wrong")
	}
}
```

</div>
</div>
{% endraw %}

```text
from 7 up: 7 5 10 20
from 17 up: 17 15 10 20
7 and 17 meet at 10
3 and 15 meet at 10
10 and 3 meet at 10
12 and 33 meet at 20
20000 nodes, up to 10041 deep, and 14 kinds of jumps
```

The three methods are compared for all pairs of the small tree, and two of them on a tree with 20,000 nodes that is more than 10,000 levels deep. Different methods that agree are a good test, because they hardly ever make the same mistake.

**Break it on purpose.**

**Break 1: do not bring the fingers to the same depth.** In Build 2, take out the second `while`. Now only the first finger can catch up.

```text
7 and 17 meet at 10
3 and 15 meet at 10
10 and 3 meet at 20
12 and 33 meet at 20
```

7 and 17 are still right, and 3 and 15 are right, since there the first finger is the lower one. For 10 and 3, both set off, and they only meet at the very top.

**Break 2: try the smallest jumps first.**

```text
AssertionError
```

7 and 33 have to climb two steps, up to 10 and 30. First they jump 1. Then a jump of 2 would land at the same node, so it is refused. But the jump of 1 has been used already, and one step is missing. If you begin with the biggest, that cannot happen.

**Break 3: forget that one may lie above the other.**

```text
AssertionError
```

For 10 and 3, both fingers are at 10 after the first part. No jump is allowed, since they always land at the same node. Then comes the one last step up, and the result is 20.

## Implementation

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Family:
    """A tree, stored from below: each node only knows its parent."""

    def __init__(self, parent_of: dict[int, int]) -> None:
        self.parent = parent_of  # the root is its own parent
        self.depth: dict[int, int] = {}
        for node in parent_of:  # in any order
            way = []
            while node not in self.depth and self.parent[node] != node:
                way.append(node)  # climb, until we know how deep we are
                node = self.parent[node]
            self.depth.setdefault(node, 0)  # only the root has no depth yet
            for below in reversed(way):  # and down again, one deeper each time
                self.depth[below] = self.depth[self.parent[below]] + 1

    def up_from(self, node: int) -> list[int]:
        way = [node]
        while self.parent[way[-1]] != way[-1]:
            way.append(self.parent[way[-1]])
        return way

    def meet(self, a: int, b: int) -> int:
        """Climb step by step."""
        while self.depth[a] > self.depth[b]:
            a = self.parent[a]
        while self.depth[b] > self.depth[a]:
            b = self.parent[b]
        while a != b:  # the same depth from here on, so they arrive together
            a, b = self.parent[a], self.parent[b]
        return a


class Jumps:
    def __init__(self, family: Family) -> None:
        self.depth = family.depth
        self.up = [family.parent]  # up[0] goes 1 step up, up[1] goes 2, up[2] goes 4 ...
        while 2 ** len(self.up) <= max(self.depth.values()):
            half = self.up[-1]
            self.up.append({node: half[half[node]] for node in half})

    def meet(self, a: int, b: int) -> int:
        """Climb with big jumps."""
        if self.depth[a] < self.depth[b]:
            a, b = b, a
        higher = self.depth[a] - self.depth[b]
        for i, up in enumerate(self.up):
            if higher >> i & 1:  # 5 levels are 4 + 1
                a = up[a]
        if a == b:
            return a
        for up in reversed(self.up):  # the biggest first, and stay just below the meeting point
            if up[a] != up[b]:
                a, b = up[a], up[b]
        return self.up[0][a]


def meet_in_search_tree(parent_of: dict[int, int], a: int, b: int) -> int:
    """If the values are sorted, it is the first one from above that lies between a and b."""
    children: dict[int, list[int]] = {node: [] for node in parent_of}
    for node, parent in parent_of.items():
        if node != parent:
            children[parent].append(node)
    node = next(node for node, parent in parent_of.items() if node == parent)
    while not min(a, b) <= node <= max(a, b):
        node = next(child for child in children[node] if (child < node) == (a < node))
    return node


if __name__ == "__main__":
    parent_of = {3: 5, 7: 5, 12: 15, 17: 15, 33: 35, 40: 35}  # in no special order
    parent_of |= {20: 20, 10: 20, 30: 20, 5: 10, 15: 10, 25: 30, 35: 30}
    family = Family(parent_of)
    jumps = Jumps(family)
    print("from 7 up:", *family.up_from(7))
    print("from 17 up:", *family.up_from(17))
    for a, b in [(7, 17), (3, 15), (10, 3), (12, 33)]:
        print(f"{a} and {b} meet at {family.meet(a, b)}")
    for a in parent_of:
        for b in parent_of:
            assert family.meet(a, b) == jumps.meet(a, b) == meet_in_search_tree(parent_of, a, b)

    x, parent_of = 1, {0: 0}  # a large tree, and a very tall one
    for node in range(1, 20_000):
        x = x * 48271 % 2147483647
        parent_of[node] = max(0, node - 1 - x % 3)
    family = Family(parent_of)
    jumps = Jumps(family)
    print(f"20000 nodes, up to {max(family.depth.values())} deep, and {len(jumps.up)} kinds of jumps")
    for _ in range(200):
        x = x * 48271 % 2147483647
        a, b = x % 20_000, x // 20_000 % 20_000
        assert family.meet(a, b) == jumps.meet(a, b)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

type Up = HashMap<u32, u32>; // from each node to one above it

/// A tree, stored from below: each node only knows its parent.
struct Family {
    parent: Up, // the root is its own parent
    depth: HashMap<u32, usize>,
}

impl Family {
    /// Pairs of node and parent, in any order.
    fn new(pairs: &[(u32, u32)]) -> Self {
        let parent: Up = pairs.iter().copied().collect();
        let mut depth = HashMap::new();
        for &(mut node, _) in pairs {
            let mut way = Vec::new();
            while !depth.contains_key(&node) && parent[&node] != node {
                way.push(node); // climb, until we know how deep we are
                node = parent[&node];
            }
            let mut deep = *depth.entry(node).or_insert(0); // only the root has no depth yet
            for below in way.into_iter().rev() {
                deep += 1; // and down again, one deeper each time
                depth.insert(below, deep);
            }
        }
        Family { parent, depth }
    }

    fn up_from(&self, node: u32) -> Vec<u32> {
        let above = |&node: &u32| Some(self.parent[&node]).filter(|&parent| parent != node);
        std::iter::successors(Some(node), above).collect()
    }

    /// Climb step by step.
    fn meet(&self, mut a: u32, mut b: u32) -> u32 {
        while self.depth[&a] > self.depth[&b] {
            a = self.parent[&a];
        }
        while self.depth[&b] > self.depth[&a] {
            b = self.parent[&b];
        }
        while a != b {
            (a, b) = (self.parent[&a], self.parent[&b]); // same depth: they arrive together
        }
        a
    }
}

struct Jumps<'a> {
    depth: &'a HashMap<u32, usize>,
    up: Vec<Up>, // up[0] goes 1 step up, up[1] goes 2, up[2] goes 4 ...
}

impl<'a> Jumps<'a> {
    fn new(family: &'a Family) -> Self {
        let deepest = *family.depth.values().max().unwrap();
        let mut up = vec![family.parent.clone()];
        while 1 << up.len() <= deepest {
            let half = up.last().unwrap();
            let twice = half
                .iter()
                .map(|(&node, middle)| (node, half[middle]))
                .collect();
            up.push(twice);
        }
        Jumps {
            depth: &family.depth,
            up,
        }
    }

    /// Climb with big jumps.
    fn meet(&self, mut a: u32, mut b: u32) -> u32 {
        if self.depth[&a] < self.depth[&b] {
            (a, b) = (b, a);
        }
        let higher = self.depth[&a] - self.depth[&b];
        for (i, up) in self.up.iter().enumerate() {
            if higher >> i & 1 == 1 {
                a = up[&a]; // 5 levels are 4 + 1
            }
        }
        if a == b {
            return a;
        }
        for up in self.up.iter().rev() {
            // the biggest first, and stay just below the meeting point
            if up[&a] != up[&b] {
                (a, b) = (up[&a], up[&b]);
            }
        }
        self.up[0][&a]
    }
}

/// If the values are sorted, it is the first one from above that lies between a and b.
fn meet_in_search_tree(parent: &Up, a: u32, b: u32) -> u32 {
    let mut children: HashMap<u32, Vec<u32>> = HashMap::new();
    for (&node, &above) in parent.iter().filter(|(node, above)| node != above) {
        children.entry(above).or_default().push(node);
    }
    let mut node = *parent.iter().find(|(node, above)| node == above).unwrap().0;
    while node < a.min(b) || node > a.max(b) {
        node = *children[&node]
            .iter()
            .find(|&&child| (child < node) == (a < node))
            .unwrap();
    }
    node
}

fn main() {
    let pairs = [
        (3, 5),
        (7, 5),
        (12, 15),
        (17, 15),
        (33, 35),
        (40, 35),
        (20, 20),
        (10, 20),
        (30, 20),
        (5, 10),
        (15, 10),
        (25, 30),
        (35, 30),
    ];
    let family = Family::new(&pairs);
    let jumps = Jumps::new(&family);
    for node in [7, 17] {
        let way: Vec<String> = family.up_from(node).iter().map(u32::to_string).collect();
        println!("from {node} up: {}", way.join(" "));
    }
    for (a, b) in [(7, 17), (3, 15), (10, 3), (12, 33)] {
        println!("{a} and {b} meet at {}", family.meet(a, b));
    }
    for (a, _) in pairs {
        for (b, _) in pairs {
            assert_eq!(family.meet(a, b), jumps.meet(a, b));
            assert_eq!(family.meet(a, b), meet_in_search_tree(&family.parent, a, b));
        }
    }

    let (mut x, mut pairs) = (1i64, vec![(0, 0)]); // a large tree, and a very tall one
    for node in 1..20_000i64 {
        x = x * 48271 % 2147483647;
        pairs.push((node as u32, (node - 1 - x % 3).max(0) as u32));
    }
    let family = Family::new(&pairs);
    let jumps = Jumps::new(&family);
    let deepest = family.depth.values().max().unwrap();
    println!(
        "20000 nodes, up to {deepest} deep, and {} kinds of jumps",
        jumps.up.len()
    );
    for _ in 0..200 {
        x = x * 48271 % 2147483647;
        let (a, b) = ((x % 20_000) as u32, (x / 20_000 % 20_000) as u32);
        assert_eq!(family.meet(a, b), jumps.meet(a, b));
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"maps"
	"slices"
	"strings"
)

// Family is a tree, stored from below: each node only knows its parent.
type Family struct {
	parent map[int]int // the root is its own parent
	depth  map[int]int
}

// NewFamily gets pairs of node and parent, in any order.
func NewFamily(pairs [][2]int) *Family {
	f := &Family{map[int]int{}, map[int]int{}}
	for _, pair := range pairs {
		f.parent[pair[0]] = pair[1]
	}
	for node := range f.parent {
		var way []int
		for f.depth[node] == 0 && f.parent[node] != node {
			way = append(way, node) // climb, until we know how deep we are
			node = f.parent[node]
		}
		for _, below := range slices.Backward(way) { // and down again, one deeper each time
			f.depth[below] = f.depth[f.parent[below]] + 1
		}
	}
	return f
}

func (f *Family) UpFrom(node int) []int {
	way := []int{node}
	for f.parent[node] != node {
		node = f.parent[node]
		way = append(way, node)
	}
	return way
}

// Meet climbs step by step.
func (f *Family) Meet(a, b int) int {
	for f.depth[a] > f.depth[b] {
		a = f.parent[a]
	}
	for f.depth[b] > f.depth[a] {
		b = f.parent[b]
	}
	for a != b { // the same depth from here on, so they arrive together
		a, b = f.parent[a], f.parent[b]
	}
	return a
}

type Jumps struct {
	depth map[int]int
	up    []map[int]int // up[0] goes 1 step up, up[1] goes 2, up[2] goes 4 ...
}

func NewJumps(f *Family) *Jumps {
	deepest := slices.Max(slices.Collect(maps.Values(f.depth)))
	up := []map[int]int{f.parent}
	for 1<<len(up) <= deepest {
		half, twice := up[len(up)-1], map[int]int{}
		for node, middle := range half {
			twice[node] = half[middle]
		}
		up = append(up, twice)
	}
	return &Jumps{f.depth, up}
}

// Meet climbs with big jumps.
func (j *Jumps) Meet(a, b int) int {
	if j.depth[a] < j.depth[b] {
		a, b = b, a
	}
	higher := j.depth[a] - j.depth[b]
	for i, up := range j.up {
		if higher>>i&1 == 1 { // 5 levels are 4 + 1
			a = up[a]
		}
	}
	if a == b {
		return a
	}
	for _, up := range slices.Backward(j.up) { // the biggest first
		if up[a] != up[b] { // and stay just below the meeting point
			a, b = up[a], up[b]
		}
	}
	return j.up[0][a]
}

// meetInSearchTree: if the values are sorted, it is the first one from above between a and b.
func meetInSearchTree(parent map[int]int, a, b int) int {
	children, node := map[int][]int{}, 0
	for child, above := range parent {
		if child == above {
			node = child // begin at the root
		} else {
			children[above] = append(children[above], child)
		}
	}
	for node < min(a, b) || node > max(a, b) {
		here := node
		sameSide := func(child int) bool { return (child < here) == (a < here) }
		node = children[here][slices.IndexFunc(children[here], sameSide)]
	}
	return node
}

func main() {
	pairs := [][2]int{
		{3, 5}, {7, 5}, {12, 15}, {17, 15}, {33, 35}, {40, 35}, // in no special order
		{20, 20}, {10, 20}, {30, 20}, {5, 10}, {15, 10}, {25, 30}, {35, 30},
	}
	family := NewFamily(pairs)
	jumps := NewJumps(family)
	for _, node := range []int{7, 17} {
		fmt.Printf("from %d up: %s\n", node, strings.Trim(fmt.Sprint(family.UpFrom(node)), "[]"))
	}
	for _, p := range [][2]int{{7, 17}, {3, 15}, {10, 3}, {12, 33}} {
		fmt.Printf("%d and %d meet at %d\n", p[0], p[1], family.Meet(p[0], p[1]))
	}
	for a := range family.parent {
		for b := range family.parent {
			meet := family.Meet(a, b)
			if meet != jumps.Meet(a, b) || meet != meetInSearchTree(family.parent, a, b) {
				panic("wrong")
			}
		}
	}

	x, pairs := 1, [][2]int{{0, 0}} // a large tree, and a very tall one
	for node := 1; node < 20_000; node++ {
		x = x * 48271 % 2147483647
		pairs = append(pairs, [2]int{node, max(0, node-1-x%3)})
	}
	family = NewFamily(pairs)
	jumps = NewJumps(family)
	deepest := slices.Max(slices.Collect(maps.Values(family.depth)))
	fmt.Printf("20000 nodes, up to %d deep, and %d kinds of jumps\n", deepest, len(jumps.up))
	for range 200 {
		x = x * 48271 % 2147483647
		a, b := x%20_000, x/20_000%20_000
		if family.Meet(a, b) != jumps.Meet(a, b) {
			panic("wrong")
		}
	}
}
```

</div>
</div>
{% endraw %}

In Rust, the nodes are numbered, and the tables are vectors. In Python and Go, they are maps, so any names would work. With a million nodes, you would take arrays everywhere.

## In your standard library

Nothing in particular. In SQL, you climb with a recursive query (`WITH RECURSIVE`). For folders, Python has `os.path.commonpath`, which is exactly this question for paths:

```python
os.path.commonpath(["/home/ana/photos/raw", "/home/ana/music"])   # /home/ana
```

There the entire way up is in the name. So it is enough to compare the two from the left.

## Put it to work

### Who has to approve it?

*A team wants to buy something. Who is the lowest boss above all of them?*

For two, you know the answer. For more, take the first two, then the result and the third, and so on. The order does not matter.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import reduce

BOSS_OF = {"mia": "ada", "tom": "ada", "eva": "mia", "ian": "mia", "zoe": "tom", "leo": "eva", "kim": "eva"}


def upwards(name: str) -> list[str]:
    way = [name]
    while way[-1] in BOSS_OF:
        way.append(BOSS_OF[way[-1]])
    return way


def common_boss(a: str, b: str) -> str:
    """The first one above b (or b itself) who is also above a."""
    above_a = set(upwards(a))
    return next(name for name in upwards(b) if name in above_a)


if __name__ == "__main__":
    for team in (["leo", "kim"], ["leo", "kim", "ian"], ["leo", "eva"], ["kim", "ian", "zoe"]):
        print(" and ".join(team), "need the approval of", reduce(common_boss, team))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

struct Company(HashMap<&'static str, &'static str>); // who is whose boss?

impl Company {
    fn upwards(&self, name: &'static str) -> Vec<&'static str> {
        std::iter::successors(Some(name), |name| self.0.get(name).copied()).collect()
    }

    /// The first one above b (or b itself) who is also above a.
    fn common_boss(&self, a: &'static str, b: &'static str) -> &'static str {
        let above_a = self.upwards(a);
        self.upwards(b)
            .into_iter()
            .find(|name| above_a.contains(name))
            .unwrap()
    }
}

fn main() {
    let company = Company(HashMap::from([
        ("mia", "ada"),
        ("tom", "ada"),
        ("eva", "mia"),
        ("ian", "mia"),
        ("zoe", "tom"),
        ("leo", "eva"),
        ("kim", "eva"),
    ]));
    let teams = [
        vec!["leo", "kim"],
        vec!["leo", "kim", "ian"],
        vec!["leo", "eva"],
        vec!["kim", "ian", "zoe"],
    ];
    for team in teams {
        let boss = team
            .iter()
            .copied()
            .reduce(|a, b| company.common_boss(a, b))
            .unwrap();
        println!("{} need the approval of {boss}", team.join(" and "));
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"slices"
	"strings"
)

var bossOf = map[string]string{
	"mia": "ada", "tom": "ada", "eva": "mia", "ian": "mia", "zoe": "tom", "leo": "eva", "kim": "eva",
}

func upwards(name string) (way []string) {
	for ; name != ""; name = bossOf[name] {
		way = append(way, name)
	}
	return way
}

// commonBoss: the first one above b (or b itself) who is also above a.
func commonBoss(a, b string) string {
	aboveA := upwards(a)
	for _, name := range upwards(b) {
		if slices.Contains(aboveA, name) {
			return name
		}
	}
	return ""
}

func main() {
	for _, team := range [][]string{{"leo", "kim"}, {"leo", "kim", "ian"}, {"leo", "eva"}, {"kim", "ian", "zoe"}} {
		boss := team[0]
		for _, name := range team[1:] {
			boss = commonBoss(boss, name)
		}
		fmt.Println(strings.Join(team, " and "), "need the approval of", boss)
	}
}
```

</div>
</div>
{% endraw %}

```text
leo and kim need the approval of eva
leo and kim and ian need the approval of mia
leo and eva need the approval of eva
kim and ian and zoe need the approval of ada
```

This is the simple method from Step 1. A company has perhaps eight levels. Anything else would be exaggerated.

### How long is the cable between them?

*In a building, all cables run together in a tree. How many metres lie between two devices?*

Measure once how far each place is from the hub. The sum of two such distances contains the way that you want, but also the piece from the meeting point to the hub, and that twice. So subtract it twice.

```text
    distance(a, b) = metres(a) + metres(b) − 2 · metres(meeting point)
```

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
# For each place: where does its cable lead, and how many metres long is it?
CABLES = {"desk": ("hall", 12), "door": ("hall", 30), "scope": ("lab", 8), "hall": ("hub", 40), "lab": ("hub", 25)}


def to_hub(place: str) -> tuple[int, int]:
    """How many cables, and how many metres, are there from here to the hub?"""
    cables = metres = 0
    while place != "hub":
        place, length = CABLES[place]
        cables, metres = cables + 1, metres + length
    return cables, metres


def distance(a: str, b: str) -> int:
    (cables_a, metres_a), (cables_b, metres_b) = to_hub(a), to_hub(b)
    while a != b:  # climb with the lower one, until both are at the same place
        if cables_a >= cables_b:
            a, cables_a = CABLES[a][0], cables_a - 1
        else:
            b, cables_b = CABLES[b][0], cables_b - 1
    return metres_a + metres_b - 2 * to_hub(a)[1]  # from the meeting point up, counted twice


if __name__ == "__main__":
    for a, b in [("desk", "door"), ("desk", "scope"), ("hall", "door")]:
        print(f"{a} to {b}: {distance(a, b)} m")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

/// For each place: where does its cable lead, and how many metres long is it?
type Cables = HashMap<&'static str, (&'static str, u32)>;

/// How many cables, and how many metres, are there from here to the hub?
fn to_hub(cables: &Cables, mut place: &'static str) -> (u32, u32) {
    let (mut count, mut metres) = (0, 0);
    while place != "hub" {
        let (above, length) = cables[place];
        (place, count, metres) = (above, count + 1, metres + length);
    }
    (count, metres)
}

fn distance(cables: &Cables, mut a: &'static str, mut b: &'static str) -> u32 {
    let (mut count_a, metres_a) = to_hub(cables, a);
    let (mut count_b, metres_b) = to_hub(cables, b);
    while a != b {
        // climb with the lower one, until both are at the same place
        if count_a >= count_b {
            (a, count_a) = (cables[a].0, count_a - 1);
        } else {
            (b, count_b) = (cables[b].0, count_b - 1);
        }
    }
    metres_a + metres_b - 2 * to_hub(cables, a).1 // from the meeting point up, counted twice
}

fn main() {
    let cables = Cables::from([
        ("desk", ("hall", 12)),
        ("door", ("hall", 30)),
        ("scope", ("lab", 8)),
        ("hall", ("hub", 40)),
        ("lab", ("hub", 25)),
    ]);
    for (a, b) in [("desk", "door"), ("desk", "scope"), ("hall", "door")] {
        println!("{a} to {b}: {} m", distance(&cables, a, b));
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type Cable struct {
	above  string
	length int
}

// For each place: where does its cable lead, and how many metres long is it?
var cables = map[string]Cable{
	"desk": {"hall", 12}, "door": {"hall", 30}, "scope": {"lab", 8}, "hall": {"hub", 40}, "lab": {"hub", 25},
}

// toHub: how many cables, and how many metres, are there from here to the hub?
func toHub(place string) (count, metres int) {
	for place != "hub" {
		cable := cables[place]
		place, count, metres = cable.above, count+1, metres+cable.length
	}
	return count, metres
}

func distance(a, b string) int {
	countA, metresA := toHub(a)
	countB, metresB := toHub(b)
	for a != b { // climb with the lower one, until both are at the same place
		if countA >= countB {
			a, countA = cables[a].above, countA-1
		} else {
			b, countB = cables[b].above, countB-1
		}
	}
	_, shared := toHub(a)
	return metresA + metresB - 2*shared // from the meeting point up, counted twice
}

func main() {
	for _, pair := range [][2]string{{"desk", "door"}, {"desk", "scope"}, {"hall", "door"}} {
		fmt.Printf("%s to %s: %d m\n", pair[0], pair[1], distance(pair[0], pair[1]))
	}
}
```

</div>
</div>
{% endraw %}

```text
desk to door: 42 m
desk to scope: 85 m
hall to door: 30 m
```

The desk is 52 metres from the hub, and the door 70. They meet in the hall, at 40. So 52 + 70 − 80 = 42. The same formula works for any sums along ways in a tree.

## Where it is used

- **Git** looks for the *merge base* of two branches: the last common commit. (There, a commit can have two parents, so it is a little harder.)
- **Web browsers** need the common element for a selection from here to there (`commonAncestorContainer`).
- **Biology**: the last common ancestor of humans and chimpanzees.
- **Class hierarchies.** Which type do `if` and `else` have together?
- **Networks**: a message between two computers goes up to the common switch, and down again.
- **Folders and rights**: what is the smallest folder that contains both files?

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Distances and sums along the way between two nodes.
- *The smallest group that contains both*, in anything that is nested.
- Two fingers for small heights, jumps for tall trees with many questions.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- There can be several ways between two nodes. Then it is a [graph](/algorithms/graph/dijkstra/), and you need shortest paths.
- The tree changes all the time. The table with the jumps would have to be made again.

</div>
</div>

## Drawbacks

- **You need the parents.** If there are none, one walk through the tree has to collect them first.
- **The table is large**: 14 numbers per node for 10,000 levels, 20 for a million.
- **It is easy to be wrong by one step.** Test against the simple method.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| One question, small tree | Write down one way | Five lines, no preparation. |
| All questions are known in advance | One walk with [union-find](/data-structures/misc/union-find/) (Tarjan) | Nearly `O(1)` per question. |
| A very large number of questions, a fixed tree | Walk round the tree, and ask for the smallest depth in a range, with a [segment tree](/data-structures/trees/segment-tree/) or a table | Down to `O(1)` per question. |
| Paths as text | Compare from the left | The way up is in the name. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "the closest one that both have in common" | A boss, an ancestor, a folder, a category. |
| "how far apart are they?", in a tree | Up to the meeting point, and down again. |
| "who is responsible for both?" | The same question, in a company. |

**Change one sentence.** "Who is the closest common boss of these two?", asked once. Write down everybody above the first one, and walk up from the second. "The same question, a million times." Now the jumps pay off. "Some people have two bosses." Then it is no tree, and none of this works.

**The question that decides.** Is there exactly *one* way up from every node?

## Check yourself

<details class="check">
<summary>What is the lowest common ancestor of 25 and 33?</summary>
<p>30. 25 lies directly below it, and 33 below 35, which is also below 30.</p>
</details>

<details class="check">
<summary>And of 35 and 40?</summary>
<p>35. A node counts as its own ancestor.</p>
</details>

<details class="check">
<summary>How many steps is it from 3 to 12?</summary>
<p>Both are 3 deep, and they meet at 10, with a depth of 1. 3 + 3 − 2 · 1 = 4: over 5, 10 and 15.</p>
</details>

<details class="check">
<summary>A finger has to climb 21 steps. Which jumps?</summary>
<p>16, 4 and 1. 21 is 10101 in binary.</p>
</details>

<details class="check">
<summary>Why does the second loop end below the meeting point, and not at it?</summary>
<p>Because each jump that lands at the same node is refused. The meeting point is such a node.</p>
</details>

## Practice

The expected results are in brackets. They are for the tree at the beginning of this page, with 20 on top.

1. **Without parents.** Write Step 4 as a function for a normal binary tree. (3 and 7 meet at 5, 3 and 12 at 10, and 10 and 17 at 10)
2. **Is one above the other?** Yes or no, for two nodes. (10 and 17: yes. 5 and 15: no)
3. **The k-th one above.** Who is `k` levels above this node? With the jumps. (2 above 17 is 10. 3 above it is 20. 4 above it is nobody.)
4. **The deepest leaves.** Find the lowest node that has *all* the deepest leaves below it. (In the whole tree it is 20. Without 33 and 40, it is 10.)
5. **The longest on the way.** Each connection has a length. What is the longest one on the way from a to b? With the jumps. (From each node to its parent: 10 4, 30 7, 5 3, 15 9, 25 2, 35 6, 3 5, 7 1, 12 2, 17 3, 33 8, 40 1. From 7 to 17 the longest is 9, and from 3 to 40 it is 7.)
6. **Where do three meet?** Three friends stand at three nodes. At which one do they meet so that they walk as little as possible together? (For 3, 12 and 40, it is 10, with 8 steps altogether.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Return the node that has been found, or nothing. If both sides return something, return yourself.</p>
<p><strong>2.</strong> Their lowest common ancestor is the upper one.</p>
<p><strong>3.</strong> 37 = 32 + 4 + 1. So for 37 levels, take three jumps. First check whether the node is that deep at all: here, the root is its own parent, and you would simply stay there.</p>
<p><strong>4.</strong> After: report the height and the node. If both sides are equally high, it is you.</p>
<p><strong>5.</strong> For each jump, store also the longest connection on it. It is the larger one of the two halves.</p>
<p><strong>6.</strong> Ask for all three pairs. Two of the answers are the same, and the third is the place.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
class Node:
    def __init__(self, value: int, left=None, right=None) -> None:
        self.value, self.left, self.right = value, left, right


def meet(node: Node | None, a: int, b: int) -> Node | None:  # 1. ask both sides
    if node is None or node.value in (a, b):
        return node  # found one. The other one may be below it
    left, right = meet(node.left, a, b), meet(node.right, a, b)
    return node if left and right else left or right


def one_above_other(jumps: Jumps, a: int, b: int) -> bool:  # 2.
    return jumps.meet(a, b) in (a, b)


def above(jumps: Jumps, node: int, k: int) -> int | None:  # 3.
    if k > jumps.depth[node]:
        return None
    for i, up in enumerate(jumps.up):
        if k >> i & 1:
            node = up[node]
    return node


def above_deepest(node: Node | None) -> tuple[int, Node | None]:  # 4.
    """The height, and the lowest node above all the deepest leaves."""
    if node is None:
        return 0, None
    (left, a), (right, b) = above_deepest(node.left), above_deepest(node.right)
    if left == right:
        return left + 1, node  # they are on both sides, or this is a leaf
    return max(left, right) + 1, a if left > right else b


class LongJumps(Jumps):  # 5. each jump knows the longest connection on it
    def __init__(self, family: Family, length: dict[int, int]) -> None:
        super().__init__(family)
        self.longest = [length]
        for up in self.up[:-1]:
            half = self.longest[-1]
            self.longest.append({n: max(half[n], half[up[n]]) for n in half})

    def climb(self, node: int, levels: int) -> int:
        most = 0
        for i, up in enumerate(self.up):
            if levels >> i & 1:
                most, node = max(most, self.longest[i][node]), up[node]
        return most

    def longest_between(self, a: int, b: int) -> int:
        top = self.depth[self.meet(a, b)]
        return max(self.climb(node, self.depth[node] - top) for node in (a, b))


def three_meet(jumps: Jumps, a: int, b: int, c: int) -> tuple[int, int]:  # 6.
    meets = [jumps.meet(a, b), jumps.meet(a, c), jumps.meet(b, c)]
    place = max(meets, key=lambda node: jumps.depth[node])  # the deepest one

    def steps(node: int) -> int:
        top = jumps.meet(node, place)
        return jumps.depth[node] + jumps.depth[place] - 2 * jumps.depth[top]

    return place, steps(a) + steps(b) + steps(c)


if __name__ == "__main__":
    five, fifteen = Node(5, Node(3), Node(7)), Node(15, Node(12), Node(17))
    right = Node(30, Node(25), Node(35, Node(33), Node(40)))
    root = Node(20, Node(10, five, fifteen), right)
    print([meet(root, a, b).value for a, b in ((3, 7), (3, 12), (10, 17))])
    parent_of = {3: 5, 7: 5, 12: 15, 17: 15, 33: 35, 40: 35}
    parent_of |= {20: 20, 10: 20, 30: 20, 5: 10, 15: 10, 25: 30, 35: 30}
    family = Family(parent_of)
    jumps = Jumps(family)
    print(one_above_other(jumps, 10, 17), one_above_other(jumps, 5, 15))
    print([above(jumps, 17, k) for k in (2, 3, 4)])
    print(above_deepest(root)[1].value, end=" ")
    right.right = Node(35)
    print(above_deepest(root)[1].value)
    length = {20: 0, 10: 4, 30: 7, 5: 3, 15: 9, 25: 2, 35: 6}
    length |= {3: 5, 7: 1, 12: 2, 17: 3, 33: 8, 40: 1}
    cables = LongJumps(family, length)
    print(cables.longest_between(7, 17), cables.longest_between(3, 40))
    print(three_meet(jumps, 3, 12, 40))
```

In exercise 6, two of the three meeting points are always the same node, and the third one is that node or lies below it. So “the one that differs” and “the deepest one” are the same place. From there, each of the three has only their own way home, and no connection is walked by two of them.

</details>
