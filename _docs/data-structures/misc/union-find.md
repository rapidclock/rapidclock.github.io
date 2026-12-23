---
title: Union-Find (Disjoint Set Union)
description: Things keep getting connected, and you keep asking whether two of them belong together. One list of numbers and two small tricks answer that in about one step. The cheapest structure on this site, and one of the most surprising.
permalink: /data-structures/misc/union-find/
level: Intermediate
time: 35 min
prereqs:
  - /data-structures/graphs/
next:
  - /algorithms/graph/minimum-spanning-tree/
  - /algorithms/graph/traversals-bfs-dfs/
---

## The problem

Ten computers are being wired up, one cable at a time. In between, someone keeps asking: can computer 0 reach computer 9 yet?

This is a [graph](/data-structures/graphs/), so you could store the cables and search for a way each time. With ten computers, why not. With 100,000 and a question after every cable, each search may go through everything again. All to answer yes or no.

And we do not even want to know the *way*. We only want to know whether they **belong to the same group**. That is a much smaller question. For it, there is a structure that fits in one list of numbers.

It knows two operations:

- **join(a, b)**: the groups of `a` and `b` are now one.
- **head(a)**: who is the head of `a`'s group? Two things belong together exactly if they have the same head.

## Building the idea

### Step 1: Everyone has a head

Give each group a head: any one of its members. Write down for each member who that is.

"Are 0 and 2 together?" means comparing two entries. One step each. But when two groups are joined, **every member** of one of them needs a new head. If both have 50,000 members, that is 50,000 changes for one cable.

### Step 2: Only the head changes

Be lazier. Let everyone write down not their head, but **someone above them**. That may be the head, or someone who leads there. The head has their own number.

```text
    number   0  1  2  3  4  5  6  7  8  9
    above    1  3  3  3  4  6  6  8  8  8
```

0 says "ask 1". 1 says "ask 3". 3 says "that is me". So 3 is the head of 0, 1, 2 and 3. 4 is alone. 5 and 6 are together, and so are 7, 8 and 9.

To join two groups now, find both heads and let one point to the other. **One change**, no matter how large the groups are. Everybody else arrives at the new head on their own, by asking on.

In effect, each group is a tree. It is drawn upside down, with arrows that lead up to the root. But only the list is stored.

The usual names for these things: joining is *union*, looking for the head is *find*, the head is the *root*, and the one above is the *parent*. The visual below uses them, and the structure is called union-find after the two operations.

### Step 3: Do not let it become a chain

Asking takes as many steps as there are people above you. If we are careless, that can be many. Join 0 and 1, then 1 and 2, then 2 and 3, and always put the old head below the new one: that makes a chain of 10. 0 has to ask nine times.

The remedy is one comparison: **put the smaller group below the larger one.**

Why does that help so much? When does somebody get one more person above them? Only when their group goes below another. But that other group was at least as large. So their group has **at least doubled**. How often can a group double, if there are only 100,000 things? 16 times. So nobody ever has more than 16 above them.

### Step 4: Shorten the way while walking it

Whoever has walked the way once knows more than before. So use that. On the way up, let the one you are standing on point to the one **two steps above** instead of one. Then go there, and do the same again. So every second one on the way gets a shorter way.

That costs one more line. Each walk about halves the way for the next one. Ways that are used often become very short, all by themselves.

### Step 5: Both together

With both tricks, a walk takes about one step. Not exactly: it grows with the number of things, but so slowly that nobody will ever see it. Robert Tarjan proved in 1975 that the average is at most a certain function, which is at most 4 for every number of things that could fit into the universe.

You need not follow the proof. Here is a measurement: we joined 100,000 things at random until all were together. That took 686,000 joins, with two walks each. **On average, 0.92 steps per walk.**

## What people get wrong

- **"`join(a, b)` sets `above[b] = a`."** That is wrong unless `b` is a head. It would tear `b` out of its old group and leave the others behind. Always go to both heads first.
- **"The head says something about the group."** It is an accident. Never show it to users, and do not store it, since it changes with the next join.
- **"I can also separate them again."** No. The list does not remember who came from where.
- **"It gives me the way from a to b."** It only knows that there is one.
- **"The size is right everywhere."** Only at the heads. For everyone else it is an old value.

## Try it yourself

The trees are drawn from the list below them, and that list is everything that is stored.

{% include viz.html type="union-find" %}

1. Set **a** to 0 and press **Find a**. Afterwards, who is above 0?
2. Set **a** to 0 and **b** to 9, and press **Union a, b**. Which head goes below which, and why?
3. Choose **Naive: no tricks**, press **Worst case: chain 0 to 9**, and then **Find a** with 0. Do it twice.
4. The same with **Union by size + path compression**.

(This visual lets everyone on the way point straight to the head. Our program skips every second one. Both are common, and equally good.)

## Operations and their cost

| | Heads (Step 1) | No tricks | Smaller below larger | Both tricks |
| --- | --- | --- | --- | --- |
| Find the head | `O(1)` | `O(n)` | `O(log n)` | About 1 step |
| Join | `O(n)` | `O(n)` | `O(log n)` | About 2 steps |
| Memory | `n` numbers | `n` | `2n` | `2n` |

In books, "about 1 step" is written as `O(α(n))`, with the function mentioned above. It is an average over many operations. A single one can take up to `log₂ n` steps.

## Build it by hand

### Build 1: Everyone alone

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Groups:
    """Which things belong together? They are numbered from 0."""

    def __init__(self, things: int) -> None:
        self.above = list(range(things))  # at first, everyone is their own head
        self.size = [1] * things  # only right for heads
        self.count = things
        self.steps = 0
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Which things belong together? They are numbered from 0.
struct Groups {
    above: Vec<usize>,
    size: Vec<usize>, // only right for heads
    count: usize,
    steps: usize,
}

impl Groups {
    fn new(things: usize) -> Self {
        let above = (0..things).collect(); // at first, everyone is their own head
        Groups {
            above,
            size: vec![1; things],
            count: things,
            steps: 0,
        }
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Groups: which things belong together? They are numbered from 0.
type Groups struct {
	above []int
	size  []int // only right for heads
	count int
	steps int
}

func newGroups(things int) *Groups {
	g := &Groups{above: make([]int, things), size: make([]int, things), count: things}
	for i := range things {
		g.above[i], g.size[i] = i, 1 // at first, everyone is their own head
	}
	return g
}
```

</div>
</div>

### Build 2: Find the head

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def head(self, a: int) -> int:
    while self.above[a] != a:
        self.above[a] = self.above[self.above[a]]  # skip one, and stay there
        a = self.above[a]
        self.steps += 1
    return a

def together(self, a: int, b: int) -> bool:
    return self.head(a) == self.head(b)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn head(&mut self, mut a: usize) -> usize {
    while self.above[a] != a {
        self.above[a] = self.above[self.above[a]]; // skip one, and stay there
        a = self.above[a];
        self.steps += 1;
    }
    a
}

fn together(&mut self, a: usize, b: usize) -> bool {
    self.head(a) == self.head(b)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (g *Groups) head(a int) int {
	for g.above[a] != a {
		g.above[a] = g.above[g.above[a]] // skip one, and stay there
		a = g.above[a]
		g.steps++
	}
	return a
}

func (g *Groups) together(a, b int) bool { return g.head(a) == g.head(b) }
```

</div>
</div>

The line with "skip one" is the whole second trick. It is safe, because the one two steps above is in the same group. For the head itself, "above" is always the head again, so nothing can go wrong at the top.

### Build 3: Join

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def join(self, a: int, b: int) -> bool:
    """Says whether they were still apart."""
    a, b = self.head(a), self.head(b)
    if a == b:
        return False
    if self.size[a] < self.size[b]:
        a, b = b, a
    self.above[b] = a  # the smaller group goes below the larger one
    self.size[a] += self.size[b]
    self.count -= 1
    return True
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Says whether they were still apart.
fn join(&mut self, a: usize, b: usize) -> bool {
    let (mut a, mut b) = (self.head(a), self.head(b));
    if a == b {
        return false;
    }
    if self.size[a] < self.size[b] {
        (a, b) = (b, a);
    }
    self.above[b] = a; // the smaller group goes below the larger one
    self.size[a] += self.size[b];
    self.count -= 1;
    true
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// join says whether they were still apart.
func (g *Groups) join(a, b int) bool {
	a, b = g.head(a), g.head(b)
	if a == b {
		return false
	}
	if g.size[a] < g.size[b] {
		a, b = b, a
	}
	g.above[b] = a // the smaller group goes below the larger one
	g.size[a] += g.size[b]
	g.count--
	return true
}
```

</div>
</div>

The answer says whether anything happened. That is more useful than it looks: "they were connected already" means that this cable **closes a circle**. The maze below lives from that.

### Check it

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
groups = Groups(10)
for a, b in [(1, 0), (3, 2), (3, 1), (6, 5), (8, 7), (8, 9)]:
    groups.join(a, b)
    print(f"join {a} {b}: {' '.join(map(str, groups.above))}, {groups.count} groups")
print("0 and 2 together?", "yes" if groups.together(0, 2) else "no")
print("0 and 9 together?", "yes" if groups.together(0, 9) else "no")
print("join 0 2 again:", "they were apart" if groups.join(0, 2) else "nothing to do")

n = 100_000
chain = Groups(n)
for a in range(1, n):
    chain.join(a - 1, a)
chain.steps = 0
for a in range(n):
    chain.head(a)
print(f"{n} in a chain: {chain.steps} steps to find every head")

x, mixed = 1, Groups(n)
while mixed.count > 1:
    x = x * 48271 % 2147483647
    a = x % n
    x = x * 48271 % 2147483647
    mixed.join(a, x % n)
print(f"{n} at random, until all are together: {mixed.steps} steps")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut groups = Groups::new(10);
for (a, b) in [(1, 0), (3, 2), (3, 1), (6, 5), (8, 7), (8, 9)] {
    groups.join(a, b);
    let above: Vec<_> = groups.above.iter().map(usize::to_string).collect();
    println!("join {a} {b}: {}, {} groups", above.join(" "), groups.count);
}
let answer = |yes| if yes { "yes" } else { "no" };
println!("0 and 2 together? {}", answer(groups.together(0, 2)));
println!("0 and 9 together? {}", answer(groups.together(0, 9)));
let result = if groups.join(0, 2) {
    "they were apart"
} else {
    "nothing to do"
};
println!("join 0 2 again: {result}");

let n = 100_000;
let mut chain = Groups::new(n);
for a in 1..n {
    chain.join(a - 1, a);
}
chain.steps = 0;
for a in 0..n {
    chain.head(a);
}
println!("{n} in a chain: {} steps to find every head", chain.steps);

let (mut x, mut mixed) = (1, Groups::new(n));
while mixed.count > 1 {
    x = x * 48271 % 2147483647;
    let a = x % n;
    x = x * 48271 % 2147483647;
    mixed.join(a, x % n);
}
println!(
    "{n} at random, until all are together: {} steps",
    mixed.steps
);
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
groups := newGroups(10)
for _, p := range [][2]int{{1, 0}, {3, 2}, {3, 1}, {6, 5}, {8, 7}, {8, 9}} {
	groups.join(p[0], p[1])
	above := strings.Trim(fmt.Sprint(groups.above), "[]")
	fmt.Printf("join %d %d: %s, %d groups\n", p[0], p[1], above, groups.count)
}
answer := map[bool]string{true: "yes", false: "no"}
fmt.Println("0 and 2 together?", answer[groups.together(0, 2)])
fmt.Println("0 and 9 together?", answer[groups.together(0, 9)])
result := map[bool]string{true: "they were apart", false: "nothing to do"}
fmt.Println("join 0 2 again:", result[groups.join(0, 2)])

n := 100_000
chain := newGroups(n)
for a := 1; a < n; a++ {
	chain.join(a-1, a)
}
chain.steps = 0
for a := range n {
	chain.head(a)
}
fmt.Printf("%d in a chain: %d steps to find every head\n", n, chain.steps)

x, mixed := 1, newGroups(n)
for mixed.count > 1 {
	x = x * 48271 % 2147483647
	a := x % n
	x = x * 48271 % 2147483647
	mixed.join(a, x%n)
}
fmt.Printf("%d at random, until all are together: %d steps\n", n, mixed.steps)
```

</div>
</div>
{% endraw %}

```text
join 1 0: 1 1 2 3 4 5 6 7 8 9, 9 groups
join 3 2: 1 1 3 3 4 5 6 7 8 9, 8 groups
join 3 1: 1 3 3 3 4 5 6 7 8 9, 7 groups
join 6 5: 1 3 3 3 4 6 6 7 8 9, 6 groups
join 8 7: 1 3 3 3 4 6 6 8 8 9, 5 groups
join 8 9: 1 3 3 3 4 6 6 8 8 8, 4 groups
0 and 2 together? yes
0 and 9 together? no
join 0 2 again: nothing to do
100000 in a chain: 99999 steps to find every head
100000 at random, until all are together: 1261327 steps
```

After six joins, the list is the one from Step 2. Look at `join 3 1`: 1 already had 0 below it. Only the entry of 1 changed, and yet 0 now has 3 as its head.

The chain that would have been a disaster is harmless. Every element is at most one step below the head.

**Break it on purpose.**

**Break 1: join without finding the heads.** Drop the line with the two calls of `head`. Join only up to `6 5`, then add `join(6, 0)`, and ask for 0 and 1 as well.

```text
join 3 1: 1 3 3 3 4 5 6 7 8 9, 7 groups
join 6 5: 1 3 3 3 4 6 6 7 8 9, 6 groups
join 6 0: 6 3 3 3 4 6 6 7 8 9, 5 groups
0 and 2 together? no
0 and 1 together? no
join 0 2 again: they were apart
```

The last join should bring 6 to the others. Instead, it takes 0 away from 1, although those two were joined at the very start. **Joining has separated two things.**

**Break 2: drop the first trick.** Always put `a` below `b`, and leave the second trick out as well.

```text
2000 in a chain: 1999000 steps to find every head
```

Two million steps for 2,000 things, about a thousand each. We did not wait for 100,000, which would have been five billion.

**Break 3: only the second trick.** Put the skipping back, and still ignore the sizes.

```text
100000 in a chain: 247250 steps to find every head
```

From five billion to 247,250, with one line. Either trick alone is good enough in practice. That is why you often see versions with only one of them, as in the worked problems below.

## Implementation

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Groups:
    """Which things belong together? They are numbered from 0."""

    def __init__(self, things: int) -> None:
        self.above = list(range(things))  # at first, everyone is their own head
        self.size = [1] * things  # only right for heads
        self.count = things
        self.steps = 0

    def head(self, a: int) -> int:
        while self.above[a] != a:
            self.above[a] = self.above[self.above[a]]  # skip one, and stay there
            a = self.above[a]
            self.steps += 1
        return a

    def together(self, a: int, b: int) -> bool:
        return self.head(a) == self.head(b)

    def join(self, a: int, b: int) -> bool:
        """Says whether they were still apart."""
        a, b = self.head(a), self.head(b)
        if a == b:
            return False
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.above[b] = a  # the smaller group goes below the larger one
        self.size[a] += self.size[b]
        self.count -= 1
        return True


if __name__ == "__main__":
    groups = Groups(10)
    for a, b in [(1, 0), (3, 2), (3, 1), (6, 5), (8, 7), (8, 9)]:
        groups.join(a, b)
        print(f"join {a} {b}: {' '.join(map(str, groups.above))}, {groups.count} groups")
    print("0 and 2 together?", "yes" if groups.together(0, 2) else "no")
    print("0 and 9 together?", "yes" if groups.together(0, 9) else "no")
    print("join 0 2 again:", "they were apart" if groups.join(0, 2) else "nothing to do")

    n = 100_000
    chain = Groups(n)
    for a in range(1, n):
        chain.join(a - 1, a)
    chain.steps = 0
    for a in range(n):
        chain.head(a)
    print(f"{n} in a chain: {chain.steps} steps to find every head")

    x, mixed = 1, Groups(n)
    while mixed.count > 1:
        x = x * 48271 % 2147483647
        a = x % n
        x = x * 48271 % 2147483647
        mixed.join(a, x % n)
    print(f"{n} at random, until all are together: {mixed.steps} steps")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Which things belong together? They are numbered from 0.
struct Groups {
    above: Vec<usize>,
    size: Vec<usize>, // only right for heads
    count: usize,
    steps: usize,
}

impl Groups {
    fn new(things: usize) -> Self {
        let above = (0..things).collect(); // at first, everyone is their own head
        Groups {
            above,
            size: vec![1; things],
            count: things,
            steps: 0,
        }
    }

    fn head(&mut self, mut a: usize) -> usize {
        while self.above[a] != a {
            self.above[a] = self.above[self.above[a]]; // skip one, and stay there
            a = self.above[a];
            self.steps += 1;
        }
        a
    }

    fn together(&mut self, a: usize, b: usize) -> bool {
        self.head(a) == self.head(b)
    }

    /// Says whether they were still apart.
    fn join(&mut self, a: usize, b: usize) -> bool {
        let (mut a, mut b) = (self.head(a), self.head(b));
        if a == b {
            return false;
        }
        if self.size[a] < self.size[b] {
            (a, b) = (b, a);
        }
        self.above[b] = a; // the smaller group goes below the larger one
        self.size[a] += self.size[b];
        self.count -= 1;
        true
    }
}

fn main() {
    let mut groups = Groups::new(10);
    for (a, b) in [(1, 0), (3, 2), (3, 1), (6, 5), (8, 7), (8, 9)] {
        groups.join(a, b);
        let above: Vec<_> = groups.above.iter().map(usize::to_string).collect();
        println!("join {a} {b}: {}, {} groups", above.join(" "), groups.count);
    }
    let answer = |yes| if yes { "yes" } else { "no" };
    println!("0 and 2 together? {}", answer(groups.together(0, 2)));
    println!("0 and 9 together? {}", answer(groups.together(0, 9)));
    let result = if groups.join(0, 2) {
        "they were apart"
    } else {
        "nothing to do"
    };
    println!("join 0 2 again: {result}");

    let n = 100_000;
    let mut chain = Groups::new(n);
    for a in 1..n {
        chain.join(a - 1, a);
    }
    chain.steps = 0;
    for a in 0..n {
        chain.head(a);
    }
    println!("{n} in a chain: {} steps to find every head", chain.steps);

    let (mut x, mut mixed) = (1, Groups::new(n));
    while mixed.count > 1 {
        x = x * 48271 % 2147483647;
        let a = x % n;
        x = x * 48271 % 2147483647;
        mixed.join(a, x % n);
    }
    println!(
        "{n} at random, until all are together: {} steps",
        mixed.steps
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"strings"
)

// Groups: which things belong together? They are numbered from 0.
type Groups struct {
	above []int
	size  []int // only right for heads
	count int
	steps int
}

func newGroups(things int) *Groups {
	g := &Groups{above: make([]int, things), size: make([]int, things), count: things}
	for i := range things {
		g.above[i], g.size[i] = i, 1 // at first, everyone is their own head
	}
	return g
}

func (g *Groups) head(a int) int {
	for g.above[a] != a {
		g.above[a] = g.above[g.above[a]] // skip one, and stay there
		a = g.above[a]
		g.steps++
	}
	return a
}

func (g *Groups) together(a, b int) bool { return g.head(a) == g.head(b) }

// join says whether they were still apart.
func (g *Groups) join(a, b int) bool {
	a, b = g.head(a), g.head(b)
	if a == b {
		return false
	}
	if g.size[a] < g.size[b] {
		a, b = b, a
	}
	g.above[b] = a // the smaller group goes below the larger one
	g.size[a] += g.size[b]
	g.count--
	return true
}

func main() {
	groups := newGroups(10)
	for _, p := range [][2]int{{1, 0}, {3, 2}, {3, 1}, {6, 5}, {8, 7}, {8, 9}} {
		groups.join(p[0], p[1])
		above := strings.Trim(fmt.Sprint(groups.above), "[]")
		fmt.Printf("join %d %d: %s, %d groups\n", p[0], p[1], above, groups.count)
	}
	answer := map[bool]string{true: "yes", false: "no"}
	fmt.Println("0 and 2 together?", answer[groups.together(0, 2)])
	fmt.Println("0 and 9 together?", answer[groups.together(0, 9)])
	result := map[bool]string{true: "they were apart", false: "nothing to do"}
	fmt.Println("join 0 2 again:", result[groups.join(0, 2)])

	n := 100_000
	chain := newGroups(n)
	for a := 1; a < n; a++ {
		chain.join(a-1, a)
	}
	chain.steps = 0
	for a := range n {
		chain.head(a)
	}
	fmt.Printf("%d in a chain: %d steps to find every head\n", n, chain.steps)

	x, mixed := 1, newGroups(n)
	for mixed.count > 1 {
		x = x * 48271 % 2147483647
		a := x % n
		x = x * 48271 % 2147483647
		mixed.join(a, x%n)
	}
	fmt.Printf("%d at random, until all are together: %d steps\n", n, mixed.steps)
}
```

</div>
</div>
{% endraw %}

## In your standard library

None of the three has it, since it is so short. It is worth knowing by heart. For Python, SciPy has `scipy.cluster.hierarchy.DisjointSet`. Rust and Go have packages (in Rust, `petgraph::unionfind`), but most people write the ten lines.

If your things are names and not numbers, give each new name the next free number, with a map from name to number. The page about [graphs](/data-structures/graphs/#step-8-names-become-numbers) shows the three lines.

## Put it to work

### Which accounts are the same person?

*A shop has several accounts per customer. If two accounts share an e-mail address, they belong to the same person. Who belongs together?*

Accounts 0 and 2 share an address. Accounts 2 and 4 share another one. So 0 and 4 are the same person, although they have nothing in common. **Belonging together is passed on**, and that is what this structure is made for.

For each address, remember the first account that had it. Every further account with the same address is joined with that one.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import defaultdict

ACCOUNTS = [
    ("anna", ["anna@home.example", "a.berg@work.example"]),
    ("tom", ["tom@home.example"]),
    ("a. berg", ["a.berg@work.example", "berg@club.example"]),
    ("tom", ["tom@other.example"]),
    ("anna b", ["berg@club.example"]),
]


def head(above: list[int], a: int) -> int:
    while above[a] != a:
        above[a] = above[above[a]]
        a = above[a]
    return a


def same_person(accounts: list[tuple[str, list[str]]]) -> list[list[int]]:
    """The numbers of the accounts that belong together."""
    above = list(range(len(accounts)))
    first_with: dict[str, int] = {}
    for number, (_, addresses) in enumerate(accounts):
        for address in addresses:
            other = first_with.setdefault(address, number)
            above[head(above, number)] = head(above, other)  # nothing happens if equal
    people = defaultdict(list)
    for number in range(len(accounts)):
        people[head(above, number)].append(number)
    return sorted(people.values())


if __name__ == "__main__":
    for numbers in same_person(ACCOUNTS):
        names = ", ".join(ACCOUNTS[number][0] for number in numbers)
        addresses = sorted({address for number in numbers for address in ACCOUNTS[number][1]})
        print(f"{names}: {len(addresses)} addresses")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BTreeMap, BTreeSet, HashMap};

const ACCOUNTS: [(&str, &[&str]); 5] = [
    ("anna", &["anna@home.example", "a.berg@work.example"]),
    ("tom", &["tom@home.example"]),
    ("a. berg", &["a.berg@work.example", "berg@club.example"]),
    ("tom", &["tom@other.example"]),
    ("anna b", &["berg@club.example"]),
];

fn head(above: &mut [usize], mut a: usize) -> usize {
    while above[a] != a {
        above[a] = above[above[a]];
        a = above[a];
    }
    a
}

/// The numbers of the accounts that belong together.
fn same_person(accounts: &[(&str, &[&str])]) -> Vec<Vec<usize>> {
    let mut above: Vec<usize> = (0..accounts.len()).collect();
    let mut first_with = HashMap::new();
    for (number, (_, addresses)) in accounts.iter().enumerate() {
        for address in *addresses {
            let other = *first_with.entry(address).or_insert(number);
            let (a, b) = (head(&mut above, number), head(&mut above, other));
            above[a] = b; // nothing happens if they are equal
        }
    }
    let mut people: BTreeMap<usize, Vec<usize>> = BTreeMap::new();
    for number in 0..accounts.len() {
        people
            .entry(head(&mut above, number))
            .or_default()
            .push(number);
    }
    people.into_values().collect()
}

fn main() {
    for numbers in same_person(&ACCOUNTS) {
        let names: Vec<_> = numbers.iter().map(|&n| ACCOUNTS[n].0).collect();
        let addresses: BTreeSet<_> = numbers.iter().flat_map(|&n| ACCOUNTS[n].1).collect();
        println!("{}: {} addresses", names.join(", "), addresses.len());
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

type Account struct {
	name      string
	addresses []string
}

var accounts = []Account{
	{"anna", []string{"anna@home.example", "a.berg@work.example"}},
	{"tom", []string{"tom@home.example"}},
	{"a. berg", []string{"a.berg@work.example", "berg@club.example"}},
	{"tom", []string{"tom@other.example"}},
	{"anna b", []string{"berg@club.example"}},
}

func head(above []int, a int) int {
	for above[a] != a {
		above[a] = above[above[a]]
		a = above[a]
	}
	return a
}

// samePerson gives the numbers of the accounts that belong together.
func samePerson(accounts []Account) [][]int {
	above := make([]int, len(accounts))
	for i := range above {
		above[i] = i
	}
	firstWith := map[string]int{}
	for number, account := range accounts {
		for _, address := range account.addresses {
			other, known := firstWith[address]
			if !known {
				firstWith[address], other = number, number
			}
			above[head(above, number)] = head(above, other) // nothing happens if equal
		}
	}
	people := map[int][]int{}
	for number := range accounts {
		h := head(above, number)
		people[h] = append(people[h], number)
	}
	return slices.SortedFunc(maps.Values(people), slices.Compare)
}

func main() {
	for _, numbers := range samePerson(accounts) {
		var names []string
		addresses := map[string]bool{}
		for _, number := range numbers {
			names = append(names, accounts[number].name)
			for _, address := range accounts[number].addresses {
				addresses[address] = true
			}
		}
		fmt.Printf("%s: %d addresses\n", strings.Join(names, ", "), len(addresses))
	}
}
```

</div>
</div>

```text
anna, a. berg, anna b: 3 addresses
tom: 1 addresses
tom: 1 addresses
```

The two Toms stay separate. The same name proves nothing.

This uses only the second trick. For a few million accounts that is plenty. The program goes through all addresses once. Nobody ever compares two accounts with each other.

### Build a maze

*Make a maze in which there is exactly one way between any two places.*

Start with walls everywhere. Now go through all walls in random order, and ask about each one: **are the places on both sides connected already?** If not, take the wall out, and join them. If they are, leave it standing. Another gap would make a second way, and so a circle.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
ROWS, COLUMNS = 6, 14


def head(above: list[int], a: int) -> int:
    while above[a] != a:
        above[a] = above[above[a]]
        a = above[a]
    return a


def maze() -> str:
    # Every cell is one field, and between two cells is a field with a wall.
    picture = [["#"] * (2 * COLUMNS + 1) for _ in range(2 * ROWS + 1)]
    walls = []
    for r in range(ROWS):
        for c in range(COLUMNS):
            picture[2 * r + 1][2 * c + 1] = " "
            cell = r * COLUMNS + c
            if c + 1 < COLUMNS:
                walls.append((cell, cell + 1, 2 * r + 1, 2 * c + 2))
            if r + 1 < ROWS:
                walls.append((cell, cell + COLUMNS, 2 * r + 2, 2 * c + 1))
    x = 7
    for i in range(len(walls) - 1, 0, -1):  # shuffle
        x = x * 48271 % 2147483647
        j = x % (i + 1)
        walls[i], walls[j] = walls[j], walls[i]

    above = list(range(ROWS * COLUMNS))
    for a, b, row, column in walls:
        a, b = head(above, a), head(above, b)
        if a != b:  # no way between them yet: take this wall out
            above[a] = b
            picture[row][column] = " "
    picture[1][0] = picture[-2][-1] = " "  # way in, way out
    return "\n".join("".join(row) for row in picture)


if __name__ == "__main__":
    print(maze())
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const ROWS: usize = 6;
const COLUMNS: usize = 14;

fn head(above: &mut [usize], mut a: usize) -> usize {
    while above[a] != a {
        above[a] = above[above[a]];
        a = above[a];
    }
    a
}

fn maze() -> String {
    // Every cell is one field, and between two cells is a field with a wall.
    let mut picture = vec![vec!['#'; 2 * COLUMNS + 1]; 2 * ROWS + 1];
    let mut walls = Vec::new();
    for r in 0..ROWS {
        for c in 0..COLUMNS {
            picture[2 * r + 1][2 * c + 1] = ' ';
            let cell = r * COLUMNS + c;
            if c + 1 < COLUMNS {
                walls.push((cell, cell + 1, 2 * r + 1, 2 * c + 2));
            }
            if r + 1 < ROWS {
                walls.push((cell, cell + COLUMNS, 2 * r + 2, 2 * c + 1));
            }
        }
    }
    let mut x = 7;
    for i in (1..walls.len()).rev() {
        x = x * 48271 % 2147483647; // shuffle
        walls.swap(i, x % (i + 1));
    }

    let mut above: Vec<usize> = (0..ROWS * COLUMNS).collect();
    for (a, b, row, column) in walls {
        let (a, b) = (head(&mut above, a), head(&mut above, b));
        if a != b {
            above[a] = b; // no way between them yet: take this wall out
            picture[row][column] = ' ';
        }
    }
    picture[1][0] = ' '; // way in
    picture[2 * ROWS - 1][2 * COLUMNS] = ' '; // way out
    let rows: Vec<String> = picture.iter().map(|row| row.iter().collect()).collect();
    rows.join("\n")
}

fn main() {
    println!("{}", maze());
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"bytes"
	"fmt"
)

const rows, columns = 6, 14

func head(above []int, a int) int {
	for above[a] != a {
		above[a] = above[above[a]]
		a = above[a]
	}
	return a
}

func maze() string {
	// Every cell is one field, and between two cells is a field with a wall.
	picture := make([][]byte, 2*rows+1)
	for i := range picture {
		picture[i] = bytes.Repeat([]byte("#"), 2*columns+1)
	}
	var walls [][4]int
	for r := range rows {
		for c := range columns {
			picture[2*r+1][2*c+1] = ' '
			cell := r*columns + c
			if c+1 < columns {
				walls = append(walls, [4]int{cell, cell + 1, 2*r + 1, 2*c + 2})
			}
			if r+1 < rows {
				walls = append(walls, [4]int{cell, cell + columns, 2*r + 2, 2*c + 1})
			}
		}
	}
	x := 7
	for i := len(walls) - 1; i > 0; i-- { // shuffle
		x = x * 48271 % 2147483647
		j := x % (i + 1)
		walls[i], walls[j] = walls[j], walls[i]
	}

	above := make([]int, rows*columns)
	for i := range above {
		above[i] = i
	}
	for _, w := range walls {
		a, b := head(above, w[0]), head(above, w[1])
		if a != b { // no way between them yet: take this wall out
			above[a] = b
			picture[w[2]][w[3]] = ' '
		}
	}
	picture[1][0], picture[2*rows-1][2*columns] = ' ', ' ' // way in, way out
	return string(bytes.Join(picture, []byte("\n")))
}

func main() {
	fmt.Println(maze())
}
```

</div>
</div>

```text
#############################
  #       #   # #     # #   #
# ####### # ### ### ### # ###
#     #   # #           #   #
##### ### # # # # ####### ###
# #       #   # # #         #
# # ########### # # # # # ###
#       #     # #   # # # # #
### ### ### ##### ### # # # #
#   #         #     # # #   #
# ### ##### ##### ### ### # #
# #   #           #   #   #  
#############################
```

In the end, all places are connected, because every wall between two groups was removed. And there is no circle, because no wall within a group was.

That is not only a toy. Give the walls a *price* in place of a random order, always take the cheapest first, and the same program finds the cheapest network that connects everything. That is Kruskal's algorithm on the page about [minimum spanning trees](/algorithms/graph/minimum-spanning-tree/).

## Where it is used

- **Networks.** Kruskal's algorithm for the cheapest network.
- **Pictures.** Which pixels belong to the same spot? In one pass over the picture, neighbours of the same colour are joined.
- **Compilers.** If `a = b` and `b = c`, then all three have the same type. That is how the Rust compiler finds out types that you did not write down.
- **Finding duplicates** in customer data, as above.
- **Physics.** Which bodies touch each other, directly or by way of others? They have to be computed together.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Connections only ever get *more*.
- The only question is: same group or not? Perhaps also: how large, and how many groups?
- Many questions and many new connections, all mixed.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Connections also disappear.
- You need the way, or the distance.
- Edges have a direction. "I can reach you" does not mean "you can reach me".
- All connections are known, and you ask only once. A single [search](/algorithms/graph/traversals-bfs-dfs/) will do.

</div>
</div>

## Drawbacks

- **No way back.** Joining cannot be undone. (With the first trick alone, the *last* join can be undone, if you keep notes.)
- **It cannot list a group.** For that, go through all things and sort them by head, or keep a list for each head.
- **Even asking changes the list.** Two threads must not ask at the same time without protection. In Rust, the compiler tells you: `head` needs `&mut self`.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| The way, or the distance | [Breadth-first search](/algorithms/graph/traversals-bfs-dfs/) or [Dijkstra](/algorithms/graph/dijkstra/) | They keep track of how they got there. |
| Edges with a direction | [Strongly connected components](/algorithms/graph/strongly-connected-components/) | Being able to get there *and* back. |
| Connections disappear, and all is known in advance | Go through it backwards, with union-find | Disappearing becomes appearing. |
| Groups never change | A number for each thing | One lookup. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "belong together", "are the same person" | Groups that grow together. |
| "connect A with B", one after the other | Connections only get more. |
| "from when on is everybody connected?" | Count the groups until one is left. |
| "is this one superfluous?" | Both ends are in the same group already. |

**Change one sentence.** "Can I get from A to B?", while streets are being *built*. Union-find. "*How* do I get from A to B?" It does not know. That is a [search](/algorithms/graph/traversals-bfs-dfs/). "Can I get from A to B?", while streets are being *closed*. It cannot do that either, unless you know all closings in advance and go through them backwards.

**The question that decides.** Once two are together, do they stay together for ever?

## Check yourself

<details class="check">
<summary>The list says: above = 2 2 4 3 4. Which groups are there?</summary>
<p>0 and 1 point to 2, and 2 points to 4. So 0, 1, 2 and 4 are together, with 4 as head. 3 is alone.</p>
</details>

<details class="check">
<summary>A group with 3 members is joined with one of 5. For whom does the way to the head get longer?</summary>
<p>For the 3, by one step. The 5 notice nothing.</p>
</details>

<details class="check">
<summary>How do you know that everything is connected?</summary>
<p>When <code>count</code> is 1. That takes exactly <code>n − 1</code> successful joins.</p>
</details>

<details class="check">
<summary>You add an edge to a graph, and <code>join</code> returns <code>False</code>. What do you know?</summary>
<p>There was a way between the two already. The new edge closes a circle.</p>
</details>

<details class="check">
<summary>Why can the number of steps in the maze program not be large, although it ignores sizes?</summary>
<p>The second trick shortens every way that is used. The next walk along it takes about half as many steps.</p>
</details>

## Practice

The expected results are in brackets.

1. **How large is my group?** Give the size of the group of any thing. (Six things. Join 0 with 1, 1 with 2, and 3 with 4. Then 2 is in a group of 3, 4 in a group of 2, and 5 in a group of 1.)
2. **The one cable too many.** A network should be a tree, but one cable was added. Which one closes the circle? (0–1, 1–2, 3–4, 2–3, 1–4, 4–5: it is 1–4)
3. **How many islands?** Land appears on a map, one square at a time. Give the number of islands after each square. (In a map of 3 × 3, the squares (0, 0), (0, 1), (1, 2), (2, 1), (1, 1) and once more (1, 1) give 1 1 2 3 1 1)
4. **Friends of friends.** At which moment did everyone know everyone else, directly or by way of others? You have a log with times. (At 20, Ann meets Ben. At 5, Cat meets Dan. At 30, Ben meets Cat. At 25, Ann meets Dan. The answer is 25.)
5. **Equal and not equal.** Given statements such as `a == b`, `b == c`, `a != c`, are they possible together? (These are not, in whatever order they come. `a == b`, `b != c`, `c == d` are possible.)
6. **Bridges fall.** A list says in which order bridges collapse. After each one, how many islands can still be reached from island 0? (The bridges fall in this order: 0–2, 2–3, 0–1, 1–2. With island 0 itself, the numbers are 4 3 1 1.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> <code>size[head(a)]</code>, not <code>size[a]</code>.</p>
<p><strong>2.</strong> The first one for which <code>join</code> finds nothing to do.</p>
<p><strong>3.</strong> A new square adds one island. Join it with its up to four neighbours. Each successful join takes one away.</p>
<p><strong>4.</strong> Sort by time and join, until one group is left.</p>
<p><strong>5.</strong> First join everything that is said to be equal. Only then check the others: two things that should differ must not be in the same group.</p>
<p><strong>6.</strong> Go backwards. Start without any bridge, and build the last one that fell first.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def group_size(groups: Groups, a: int) -> int:  # 1. only the head knows
    return groups.size[groups.head(a)]


Pair = tuple[int, int]


def extra_cable(cables: list[Pair], things: int) -> Pair | None:
    groups = Groups(things)  # 2. both ends were connected already
    for a, b in cables:
        if not groups.join(a, b):
            return a, b
    return None


def islands(rows: int, columns: int, squares: list[Pair]) -> list[int]:
    groups = Groups(rows * columns)  # 3. one more for each square of land
    land, count, out = set(), 0, []
    for r, c in squares:
        if (r, c) not in land:
            land.add((r, c))
            count += 1
            for beside in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if beside in land:
                    there = beside[0] * columns + beside[1]
                    count -= groups.join(r * columns + c, there)  # True is 1
        out.append(count)
    return out


def all_know_each_other(log: list[tuple[int, str, str]]) -> int | None:  # 4.
    number: dict[str, int] = {}
    for _, a, b in log:
        for name in (a, b):
            number.setdefault(name, len(number))  # only if the name is new
    groups = Groups(len(number))
    for time, a, b in sorted(log):
        groups.join(number[a], number[b])
        if groups.count == 1:
            return time
    return None


def possible(statements: list[str]) -> bool:  # 5. first all that are equal
    groups = Groups(26)
    place = "abcdefghijklmnopqrstuvwxyz".index
    parts = [statement.split() for statement in statements]
    for a, sign, b in parts:
        if sign == "==":
            groups.join(place(a), place(b))
    for a, sign, b in parts:
        if sign == "!=" and groups.together(place(a), place(b)):
            return False
    return True


def reachable(falling: list[Pair], things: int) -> list[int]:  # 6.
    groups, out = Groups(things), []
    for a, b in reversed(falling):
        out.append(group_size(groups, 0))  # before this bridge is built again
        groups.join(a, b)
    return out[::-1]


if __name__ == "__main__":
    groups = Groups(6)
    for a, b in ((0, 1), (1, 2), (3, 4)):
        groups.join(a, b)
    print([group_size(groups, a) for a in (2, 4, 5)])
    print(extra_cable([(0, 1), (1, 2), (3, 4), (2, 3), (1, 4), (4, 5)], 6))
    print(islands(3, 3, [(0, 0), (0, 1), (1, 2), (2, 1), (1, 1), (1, 1)]))
    log = [(20, "Ann", "Ben"), (5, "Cat", "Dan")]
    log += [(30, "Ben", "Cat"), (25, "Ann", "Dan")]
    print(all_know_each_other(log))
    print(possible(["a != c", "a == b", "b == c"]), end=" ")
    print(possible(["a == b", "b != c", "c == d"]))
    print(reachable([(0, 2), (2, 3), (0, 1), (1, 2)], 4))
```

</details>
