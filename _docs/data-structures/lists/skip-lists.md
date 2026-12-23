---
title: Skip List
description: A sorted linked list with express lanes on top. Coin flips decide who gets a stop on which lane, and that luck does the work that balanced trees do with rotations.
level: Intermediate
time: 35 min
prereqs:
  - /data-structures/lists/linked-list/singly/
next:
  - /data-structures/trees/binary-search-tree/
  - /data-structures/storage/lsm-tree/
---

## The problem

A game has a leaderboard with a million players. Scores change every moment. Players want to know who is in the top ten, who is close to them, and who has between 5,000 and 5,100 points. All of those questions need the scores **in order**, all the time.

You know two ways to keep things in order, and each is good at half of it:

| | Find the place | Make room there |
| --- | --- | --- |
| Sorted array | 20 steps, by halving ([binary search](/algorithms/searching/binary-search/)) | Shift up to a million items |
| Sorted [linked list](/data-structures/lists/linked-list/singly/) | Walk up to a million nodes | Change 2 arrows |

Halving works on an array because you can jump straight to the middle. In a linked list there is no way to jump. So: **can we add something to a linked list that lets a search skip most of it?**

## Building the idea

Our list holds 3, 9, 14, 21, 30, 42, 57 and 66, and we look for 57.

### Step 1: An express train

Many cities have two kinds of train on the same line. The local stops everywhere. The express stops at a few stations. To travel far, take the express as long as it does not go past your station, then change to the local.

Build that. The bottom lane is the ordinary sorted list. Above it runs a second list, with only some of the items:

```text
lane 1:   ──→ 9 ──────→ 21 ──────→ 42 ──────→ 66
lane 0:   → 3 → 9 → 14 → 21 → 30 → 42 → 57 → 66
```

To find 57: take the express to 9, 21, 42. The next stop is 66, which is too far. Change down at 42. The next stop on the local is 57. Four stops where the plain list needs seven.

How many express stops are best? With `n` items and `k` stops on the express, you pass at most `k` stops above and then about `n / k` below. That sum is smallest when both are √n. For a million items it is 2,000 steps, where it was a million.

### Step 2: Lanes above lanes

If one express lane helps that much, add a faster one above it, and another above that. Let every lane hold **half** the items of the one below:

```text
lane 3:   ───────────────────────→ 42
lane 2:   ──→ 9 ─────────────────→ 42
lane 1:   ──→ 9 ──────→ 21 ──────→ 42 ──────→ 66
lane 0:   → 3 → 9 → 14 → 21 → 30 → 42 → 57 → 66
```

Now a search is one rule repeated:

> **Go right while the next key is smaller than what you want. Otherwise go down.**

Each lane down doubles the detail. If a lane skips every other item of the one below, then after changing down you need about one more step before you change again. A million items need about 20 lanes, so a search takes a few dozen steps. It is binary search, drawn as roads.

The same item appears on several lanes, but it is not stored several times. It is **one node with several arrows**, one for each lane it stops on. The number of arrows is its **height**. Here 42 has height 4 and 57 has height 1.

### Step 3: Perfect lanes cannot be kept

Insert a 5 between 3 and 9. If lane 1 must hold exactly every second item, then after the 5 everything is shifted by one: all the items that were on lane 1 should now be off it, and the others on. One insertion changes the height of the whole list. We are back to moving a million things.

### Step 4: Flip a coin

Here is the idea that makes it work, and it is a surprising one. Do not try to be exact. When a new item arrives, **flip a coin** to decide its height. It is always on lane 0. Heads, it also gets lane 1. Heads again, lane 2. The first tails stops.

About half of all items reach lane 1, a quarter lane 2, an eighth lane 3. Those are the proportions we wanted, and nobody had to count anything. The stops are not perfectly spaced. They do not need to be, just as real express stops are not.

And look at what an insertion touches: only the new item's own arrows. **Its height does not depend on any other item, so no other item ever has to change.** Balanced trees reach the same speed by checking and repairing after each change. A skip list never repairs anything.

What if you are unlucky, and all coins come up tails? Then you have a plain linked list, and it is slow. With a thousand items the chance of that is 1 in 2¹⁰⁰⁰. It is not worth worrying about.

### Step 5: Insert and delete

Insertion in a linked list needs the node before the new one. Here you need the node before it **on each lane**. The search passes through exactly those nodes: they are the places where it changed down. So write them down on the way.

Insert 50 with height 2, which means lanes 0 and 1. The search changes down at 42 on lane 1, and on lane 0 it stops at 42 as well, because the next stop would be 57. So 42 is the node before it on both lanes, and four writes put it in:

```text
lane 1:   … → 42 ──→ [50] ──────→ 66
lane 0:   … → 42 ──→ [50] → 57 → 66
```

Deleting is the same search, followed by going round the node on every lane where it stops.

### Step 6: Ranges come free

Find the first key that is at least 20, then walk along lane 0 until you pass 60. The bottom lane is a plain sorted list, so once you are there, each further result costs one step. This is where a skip list is nicer than a tree, in which "the next one" may mean going up and down again.

## What people get wrong

- **"It is random, so the results are random."** The answers are always right. Only the *time* depends on luck.
- **"Sorted input is the bad case, as with a simple search tree."** No. The coins do not look at the keys, so sorted, reversed and shuffled input all give the same shape on average.
- **"Each lane is a copy of the data."** Each lane is one more arrow in some of the nodes. On average that is 1 + ½ + ¼ + … = 2 arrows for each item.
- **"Half the items on the next lane is best."** A quarter works about as well and needs fewer arrows (1.33 on average). Redis uses a quarter.
- **"I'll give the same height to the same key by hashing it."** Then someone who knows your hash can choose keys that all have height 1. Use real coins.

## Try it yourself

This is the list from the text, with the same heights.

{% include viz.html type="skip-list" %}

1. Set **Value** to 57 and press **Search**. Compare the path with Step 2.
2. Search for 50, which is not there. The search ends exactly where it would belong.
3. **Insert** 50 and watch the coins. Then insert some more. Try to keep an eye on how the tall ones are spread.
4. Press **Reset** and insert 1, 2, 4, 5 and 6 in order. Sorted input does no harm.

## Operations and their cost

| Operation | Time, on average | Why |
| --- | --- | --- |
| Search | `O(log n)` | About log₂ `n` lanes, about two looks on each. |
| Insert, delete | `O(log n)` | One search, then a few arrows. |
| Smallest item | `O(1)` | The first on lane 0. |
| Next item in order | `O(1)` | One arrow. |
| All items from `a` to `b` | `O(log n + k)` for `k` results | One search, then a walk. |
| Worst case for a search | `O(n)` | Needs luck so bad that it does not happen. |

The program below counts how many keys a search looks at:

```text
     keys  looked at per search  arrows per key
     1000                  17.6            1.97
    10000                  24.8            1.98
   100000                  30.7            2.00
```

Ten times as many keys costs about six more looks. It is roughly 1.8 × log₂ `n`, not quite as good as binary search on an array, which needs log₂ `n`. That is the price of being able to insert cheaply.

## Build it by hand

### Build 1: Nodes with many arrows

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


MAX_LEVELS = 20  # enough for a million items


class Node:
    __slots__ = ("key", "next")

    def __init__(self, key: int, height: int) -> None:
        self.key = key
        self.next: list[Node | None] = [None] * height  # one arrow per lane


class SkipList:
    def __init__(self) -> None:
        self.head = Node(-1, MAX_LEVELS)  # stands before everything, on every lane
        self.seed = 870
        self.steps = 0  # how many keys we have looked at
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const MAX_LEVELS: usize = 20; // enough for a million items

struct Node {
    key: i64,
    next: Vec<Option<usize>>, // one arrow per lane: a position in `nodes`
}

struct SkipList {
    nodes: Vec<Node>, // nodes[0] is the head: it stands before everything, on every lane
    seed: u32,
    steps: u64, // how many keys we have looked at
}

impl SkipList {
    fn new() -> Self {
        let head = Node {
            key: -1,
            next: vec![None; MAX_LEVELS],
        };
        SkipList {
            nodes: vec![head],
            seed: 870,
            steps: 0,
        }
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
const maxLevels = 20 // enough for a million items

type Node struct {
	key  int
	next []*Node // one arrow per lane
}

type SkipList struct {
	head  *Node // stands before everything, on every lane
	seed  uint32
	steps int // how many keys we have looked at
}

func NewSkipList() *SkipList {
	return &SkipList{head: &Node{-1, make([]*Node, maxLevels)}, seed: 870}
}
```

</div>
</div>

The head is a node before everything, with an arrow on every lane. It means that every real node has something before it, so there are no special cases.

### Build 2: Coins

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def coin(self) -> bool:
    """Any random source will do. This one gives the same coins in every language."""
    x = self.seed
    x ^= x << 13 & 0xFFFFFFFF
    x ^= x >> 17
    x ^= x << 5 & 0xFFFFFFFF
    self.seed = x
    return x >> 31 == 1

def random_height(self) -> int:
    height = 1
    while height < MAX_LEVELS and self.coin():
        height += 1
    return height
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Any random source will do. This one gives the same coins in every language.
fn coin(&mut self) -> bool {
    self.seed ^= self.seed << 13;
    self.seed ^= self.seed >> 17;
    self.seed ^= self.seed << 5;
    self.seed >> 31 == 1
}

fn random_height(&mut self) -> usize {
    let mut height = 1;
    while height < MAX_LEVELS && self.coin() {
        height += 1;
    }
    height
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// coin: any random source will do. This one gives the same coins in every language.
func (s *SkipList) coin() bool {
	s.seed ^= s.seed << 13
	s.seed ^= s.seed >> 17
	s.seed ^= s.seed << 5
	return s.seed>>31 == 1
}

func (s *SkipList) randomHeight() int {
	height := 1
	for height < maxLevels && s.coin() {
		height++
	}
	return height
}
```

</div>
</div>

In your own code, use the random numbers of your language. Here we want all three programs to print the same thing, so they use the same tiny generator. You do not have to follow the lines in `coin`. They stir the [bits](/data-structures/foundations/binary-numbers/) of a number, and the result is as good as a coin: heads about half of the time.

### Build 3: The search, which does everything

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def nodes_before(self, key: int) -> list[Node]:
    """The last node smaller than `key`, on every lane."""
    before = [self.head] * MAX_LEVELS
    node = self.head
    for lane in reversed(range(MAX_LEVELS)):
        while (after := node.next[lane]) is not None and self.smaller(after, key):
            node = after  # ride on
        before[lane] = node  # the next stop is too far: change down
    return before

def smaller(self, node: Node, key: int) -> bool:
    self.steps += 1
    return node.key < key

def contains(self, key: int) -> bool:
    node = self.nodes_before(key)[0].next[0]
    return node is not None and node.key == key
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The last node smaller than `key`, on every lane.
fn nodes_before(&mut self, key: i64) -> [usize; MAX_LEVELS] {
    let mut before = [0; MAX_LEVELS];
    let mut node = 0;
    for lane in (0..MAX_LEVELS).rev() {
        while let Some(after) = self.nodes[node].next[lane] {
            self.steps += 1;
            if self.nodes[after].key >= key {
                break; // the next stop is too far: change down
            }
            node = after; // ride on
        }
        before[lane] = node;
    }
    before
}

fn contains(&mut self, key: i64) -> bool {
    let before = self.nodes_before(key)[0];
    self.nodes[before].next[0].is_some_and(|node| self.nodes[node].key == key)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// nodesBefore is the last node smaller than key, on every lane.
func (s *SkipList) nodesBefore(key int) (before [maxLevels]*Node) {
	node := s.head
	for lane := maxLevels - 1; lane >= 0; lane-- {
		for node.next[lane] != nil && s.smaller(node.next[lane], key) {
			node = node.next[lane] // ride on
		}
		before[lane] = node // the next stop is too far: change down
	}
	return before
}

func (s *SkipList) smaller(node *Node, key int) bool {
	s.steps++
	return node.key < key
}

func (s *SkipList) Contains(key int) bool {
	node := s.nodesBefore(key)[0].next[0]
	return node != nil && node.key == key
}
```

</div>
</div>

This is the heart of it. (In Python, `:=` gives the next node a name in the middle of the condition.) `node` is **not** set back to the head when changing down. You carry on from where you are. The result holds the place where the search went down on every lane, which is the answer to "what comes before `key`?" at every level of detail.

`contains` then asks one question: is the next node on lane 0 the one we want?

### Build 4: Insert

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def insert(self, key: int) -> None:
    before = self.nodes_before(key)
    node = Node(key, self.random_height())
    for lane in range(len(node.next)):
        node.next[lane] = before[lane].next[lane]
        before[lane].next[lane] = node
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn insert(&mut self, key: i64) {
    let before = self.nodes_before(key);
    let height = self.random_height();
    let id = self.nodes.len();
    let next = (0..height)
        .map(|lane| self.nodes[before[lane]].next[lane])
        .collect();
    self.nodes.push(Node { key, next });
    for lane in 0..height {
        self.nodes[before[lane]].next[lane] = Some(id);
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (s *SkipList) Insert(key int) {
	before := s.nodesBefore(key)
	node := &Node{key, make([]*Node, s.randomHeight())}
	for lane := range node.next {
		node.next[lane] = before[lane].next[lane]
		before[lane].next[lane] = node
	}
}
```

</div>
</div>

It is the two writes of a linked list, once for each lane of the new node. The order matters for the same reason as ever: first copy the old arrow, then overwrite it.

### Build 5: Delete

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def delete(self, key: int) -> bool:
    before = self.nodes_before(key)
    node = before[0].next[0]
    if node is None or node.key != key:
        return False
    for lane, after in enumerate(node.next):
        before[lane].next[lane] = after
    return True
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn delete(&mut self, key: i64) -> bool {
    let before = self.nodes_before(key);
    match self.nodes[before[0]].next[0] {
        Some(node) if self.nodes[node].key == key => {
            for lane in 0..self.nodes[node].next.len() {
                self.nodes[before[lane]].next[lane] = self.nodes[node].next[lane];
            }
            true
        }
        _ => false,
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (s *SkipList) Delete(key int) bool {
	before := s.nodesBefore(key)
	node := before[0].next[0]
	if node == nil || node.key != key {
		return false
	}
	for lane, after := range node.next {
		before[lane].next[lane] = after
	}
	return true
}
```

</div>
</div>

### Build 6: Ranges

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def between(self, low: int, high: int) -> list[int]:
    """All keys with low <= key < high, in order."""
    out = []
    node = self.nodes_before(low)[0].next[0]
    while node is not None and node.key < high:
        out.append(node.key)
        node = node.next[0]
    return out

def lane(self, level: int) -> list[int]:
    out, node = [], self.head.next[level]
    while node is not None:
        out.append(node.key)
        node = node.next[level]
    return out
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// All keys with low <= key < high, in order.
fn between(&mut self, low: i64, high: i64) -> Vec<i64> {
    let mut out = Vec::new();
    let start = self.nodes_before(low)[0];
    let mut at = self.nodes[start].next[0];
    while let Some(node) = at.map(|id| &self.nodes[id]).filter(|node| node.key < high) {
        out.push(node.key);
        at = node.next[0];
    }
    out
}

fn lane(&self, level: usize) -> Vec<i64> {
    std::iter::successors(self.nodes[0].next[level], |&id| self.nodes[id].next[level])
        .map(|id| self.nodes[id].key)
        .collect()
}

fn join(keys: &[i64]) -> String {
    keys.iter()
        .map(i64::to_string)
        .collect::<Vec<_>>()
        .join(" ")
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Between returns all keys with low <= key < high, in order.
func (s *SkipList) Between(low, high int) []int {
	var out []int
	node := s.nodesBefore(low)[0].next[0]
	for ; node != nil && node.key < high; node = node.next[0] {
		out = append(out, node.key)
	}
	return out
}

func (s *SkipList) lane(level int) []int {
	var out []int
	for node := s.head.next[level]; node != nil; node = node.next[level] {
		out = append(out, node.key)
	}
	return out
}

func join(keys []int) string { return strings.Trim(fmt.Sprint(keys), "[]") }
```

</div>
</div>

`lane` walks along a single lane from its beginning. We need it only for looking at the result.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
s = SkipList()
for key in [3, 9, 14, 21, 30, 42, 57, 66]:
    s.insert(key)
for level in (3, 2, 1, 0):
    print(f"lane {level}:", *s.lane(level))
print("20 to 60:", *s.between(20, 60))
print("delete 42:", "yes" if s.delete(42) else "no", " then:", *s.lane(0))

print("     keys  looked at per search  arrows per key")
for n in (1_000, 10_000, 100_000):
    s = SkipList()
    for i in range(n):
        s.insert(i * 7919 % 1_000_003)  # scattered, all different
    s.steps = 0
    for i in range(0, n, n // 1000):
        s.contains(i * 7919 % 1_000_003)
    arrows = sum(len(s.lane(level)) for level in range(MAX_LEVELS))
    print(f"{n:9}  {s.steps / 1000:20.1f}  {arrows / n:14.2f}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut s = SkipList::new();
for key in [3, 9, 14, 21, 30, 42, 57, 66] {
    s.insert(key);
}
for level in [3, 2, 1, 0] {
    println!("lane {level}: {}", join(&s.lane(level)));
}
println!("20 to 60: {}", join(&s.between(20, 60)));
let gone = if s.delete(42) { "yes" } else { "no" };
println!("delete 42: {gone}  then: {}", join(&s.lane(0)));

println!("     keys  looked at per search  arrows per key");
for n in [1_000, 10_000, 100_000] {
    let mut s = SkipList::new();
    for i in 0..n {
        s.insert(i * 7919 % 1_000_003); // scattered, all different
    }
    s.steps = 0;
    for i in (0..n).step_by(n as usize / 1000) {
        s.contains(i * 7919 % 1_000_003);
    }
    let arrows: usize = s.nodes[1..].iter().map(|node| node.next.len()).sum();
    let (looked, arrows) = (s.steps as f64 / 1000.0, arrows as f64 / n as f64);
    println!("{n:9}  {looked:20.1}  {arrows:14.2}");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
s := NewSkipList()
for _, key := range []int{3, 9, 14, 21, 30, 42, 57, 66} {
	s.Insert(key)
}
for level := 3; level >= 0; level-- {
	fmt.Printf("lane %d: %s\n", level, join(s.lane(level)))
}
fmt.Println("20 to 60:", join(s.Between(20, 60)))
gone := map[bool]string{true: "yes", false: "no"}[s.Delete(42)]
fmt.Println("delete 42:", gone, " then:", join(s.lane(0)))

fmt.Println("     keys  looked at per search  arrows per key")
for _, n := range []int{1_000, 10_000, 100_000} {
	s := NewSkipList()
	for i := range n {
		s.Insert(i * 7919 % 1_000_003) // scattered, all different
	}
	s.steps = 0
	for i := 0; i < n; i += n / 1000 {
		s.Contains(i * 7919 % 1_000_003)
	}
	arrows := 0
	for level := range maxLevels {
		arrows += len(s.lane(level))
	}
	looked, perKey := float64(s.steps)/1000, float64(arrows)/float64(n)
	fmt.Printf("%9d  %20.1f  %14.2f\n", n, looked, perKey)
}
```

</div>
</div>

```text
lane 3: 42
lane 2: 9 42
lane 1: 9 21 42 66
lane 0: 3 9 14 21 30 42 57 66
20 to 60: 21 30 42 57
delete 42: yes  then: 3 9 14 21 30 57 66
     keys  looked at per search  arrows per key
     1000                  17.6            1.97
    10000                  24.8            1.98
   100000                  30.7            2.00
```

**Break it on purpose.** All three of these are slow, so test with 1,000 and 2,000 keys only.

**Break 1: start from the head on every lane.** Move `node = self.head` inside the loop.

```text
20 to 60: 21 30 42 57
     1000                1019.5            1.97
     2000                1989.3            1.95
```

Every answer is still correct, and a search now looks at about as many keys as there are: on each lane it starts again from the far left. No test of the results will ever catch this. **For a structure whose whole point is speed, count the steps and test the count.**

**Break 2: give every node height 1.** Make the coin always say tails.

```text
lane 0: 3 9 14 21 30 42 57 66
     1000                 500.5            1.00
     2000                 999.6            1.00
```

A correct, sorted linked list, in which a search passes half of all the keys on average.

**Break 3: link only lane 0 when inserting.** Give the node its full height, but loop over one lane.

```text
lane 3:
lane 2:
lane 1:
lane 0: 3 9 14 21 30 42 57 66
     1000                 500.5            1.00
     2000                 999.6            1.00
```

It is the same slow list as in Break 2, though every node now carries its unused arrows. Again nothing is *wrong*, and again only the count gives it away.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

MAX_LEVELS = 20  # enough for a million items


class Node:
    __slots__ = ("key", "next")

    def __init__(self, key: int, height: int) -> None:
        self.key = key
        self.next: list[Node | None] = [None] * height  # one arrow per lane


class SkipList:
    def __init__(self) -> None:
        self.head = Node(-1, MAX_LEVELS)  # stands before everything, on every lane
        self.seed = 870
        self.steps = 0  # how many keys we have looked at

    def coin(self) -> bool:
        """Any random source will do. This one gives the same coins in every language."""
        x = self.seed
        x ^= x << 13 & 0xFFFFFFFF
        x ^= x >> 17
        x ^= x << 5 & 0xFFFFFFFF
        self.seed = x
        return x >> 31 == 1

    def random_height(self) -> int:
        height = 1
        while height < MAX_LEVELS and self.coin():
            height += 1
        return height

    def nodes_before(self, key: int) -> list[Node]:
        """The last node smaller than `key`, on every lane."""
        before = [self.head] * MAX_LEVELS
        node = self.head
        for lane in reversed(range(MAX_LEVELS)):
            while (after := node.next[lane]) is not None and self.smaller(after, key):
                node = after  # ride on
            before[lane] = node  # the next stop is too far: change down
        return before

    def smaller(self, node: Node, key: int) -> bool:
        self.steps += 1
        return node.key < key

    def contains(self, key: int) -> bool:
        node = self.nodes_before(key)[0].next[0]
        return node is not None and node.key == key

    def insert(self, key: int) -> None:
        before = self.nodes_before(key)
        node = Node(key, self.random_height())
        for lane in range(len(node.next)):
            node.next[lane] = before[lane].next[lane]
            before[lane].next[lane] = node

    def delete(self, key: int) -> bool:
        before = self.nodes_before(key)
        node = before[0].next[0]
        if node is None or node.key != key:
            return False
        for lane, after in enumerate(node.next):
            before[lane].next[lane] = after
        return True

    def between(self, low: int, high: int) -> list[int]:
        """All keys with low <= key < high, in order."""
        out = []
        node = self.nodes_before(low)[0].next[0]
        while node is not None and node.key < high:
            out.append(node.key)
            node = node.next[0]
        return out

    def lane(self, level: int) -> list[int]:
        out, node = [], self.head.next[level]
        while node is not None:
            out.append(node.key)
            node = node.next[level]
        return out


if __name__ == "__main__":
    s = SkipList()
    for key in [3, 9, 14, 21, 30, 42, 57, 66]:
        s.insert(key)
    for level in (3, 2, 1, 0):
        print(f"lane {level}:", *s.lane(level))
    print("20 to 60:", *s.between(20, 60))
    print("delete 42:", "yes" if s.delete(42) else "no", " then:", *s.lane(0))

    print("     keys  looked at per search  arrows per key")
    for n in (1_000, 10_000, 100_000):
        s = SkipList()
        for i in range(n):
            s.insert(i * 7919 % 1_000_003)  # scattered, all different
        s.steps = 0
        for i in range(0, n, n // 1000):
            s.contains(i * 7919 % 1_000_003)
        arrows = sum(len(s.lane(level)) for level in range(MAX_LEVELS))
        print(f"{n:9}  {s.steps / 1000:20.1f}  {arrows / n:14.2f}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const MAX_LEVELS: usize = 20; // enough for a million items

struct Node {
    key: i64,
    next: Vec<Option<usize>>, // one arrow per lane: a position in `nodes`
}

struct SkipList {
    nodes: Vec<Node>, // nodes[0] is the head: it stands before everything, on every lane
    seed: u32,
    steps: u64, // how many keys we have looked at
}

impl SkipList {
    fn new() -> Self {
        let head = Node {
            key: -1,
            next: vec![None; MAX_LEVELS],
        };
        SkipList {
            nodes: vec![head],
            seed: 870,
            steps: 0,
        }
    }

    /// Any random source will do. This one gives the same coins in every language.
    fn coin(&mut self) -> bool {
        self.seed ^= self.seed << 13;
        self.seed ^= self.seed >> 17;
        self.seed ^= self.seed << 5;
        self.seed >> 31 == 1
    }

    fn random_height(&mut self) -> usize {
        let mut height = 1;
        while height < MAX_LEVELS && self.coin() {
            height += 1;
        }
        height
    }

    /// The last node smaller than `key`, on every lane.
    fn nodes_before(&mut self, key: i64) -> [usize; MAX_LEVELS] {
        let mut before = [0; MAX_LEVELS];
        let mut node = 0;
        for lane in (0..MAX_LEVELS).rev() {
            while let Some(after) = self.nodes[node].next[lane] {
                self.steps += 1;
                if self.nodes[after].key >= key {
                    break; // the next stop is too far: change down
                }
                node = after; // ride on
            }
            before[lane] = node;
        }
        before
    }

    fn contains(&mut self, key: i64) -> bool {
        let before = self.nodes_before(key)[0];
        self.nodes[before].next[0].is_some_and(|node| self.nodes[node].key == key)
    }

    fn insert(&mut self, key: i64) {
        let before = self.nodes_before(key);
        let height = self.random_height();
        let id = self.nodes.len();
        let next = (0..height)
            .map(|lane| self.nodes[before[lane]].next[lane])
            .collect();
        self.nodes.push(Node { key, next });
        for lane in 0..height {
            self.nodes[before[lane]].next[lane] = Some(id);
        }
    }

    fn delete(&mut self, key: i64) -> bool {
        let before = self.nodes_before(key);
        match self.nodes[before[0]].next[0] {
            Some(node) if self.nodes[node].key == key => {
                for lane in 0..self.nodes[node].next.len() {
                    self.nodes[before[lane]].next[lane] = self.nodes[node].next[lane];
                }
                true
            }
            _ => false,
        }
    }

    /// All keys with low <= key < high, in order.
    fn between(&mut self, low: i64, high: i64) -> Vec<i64> {
        let mut out = Vec::new();
        let start = self.nodes_before(low)[0];
        let mut at = self.nodes[start].next[0];
        while let Some(node) = at.map(|id| &self.nodes[id]).filter(|node| node.key < high) {
            out.push(node.key);
            at = node.next[0];
        }
        out
    }

    fn lane(&self, level: usize) -> Vec<i64> {
        std::iter::successors(self.nodes[0].next[level], |&id| self.nodes[id].next[level])
            .map(|id| self.nodes[id].key)
            .collect()
    }
}

fn join(keys: &[i64]) -> String {
    keys.iter()
        .map(i64::to_string)
        .collect::<Vec<_>>()
        .join(" ")
}

fn main() {
    let mut s = SkipList::new();
    for key in [3, 9, 14, 21, 30, 42, 57, 66] {
        s.insert(key);
    }
    for level in [3, 2, 1, 0] {
        println!("lane {level}: {}", join(&s.lane(level)));
    }
    println!("20 to 60: {}", join(&s.between(20, 60)));
    let gone = if s.delete(42) { "yes" } else { "no" };
    println!("delete 42: {gone}  then: {}", join(&s.lane(0)));

    println!("     keys  looked at per search  arrows per key");
    for n in [1_000, 10_000, 100_000] {
        let mut s = SkipList::new();
        for i in 0..n {
            s.insert(i * 7919 % 1_000_003); // scattered, all different
        }
        s.steps = 0;
        for i in (0..n).step_by(n as usize / 1000) {
            s.contains(i * 7919 % 1_000_003);
        }
        let arrows: usize = s.nodes[1..].iter().map(|node| node.next.len()).sum();
        let (looked, arrows) = (s.steps as f64 / 1000.0, arrows as f64 / n as f64);
        println!("{n:9}  {looked:20.1}  {arrows:14.2}");
    }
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

const maxLevels = 20 // enough for a million items

type Node struct {
	key  int
	next []*Node // one arrow per lane
}

type SkipList struct {
	head  *Node // stands before everything, on every lane
	seed  uint32
	steps int // how many keys we have looked at
}

func NewSkipList() *SkipList {
	return &SkipList{head: &Node{-1, make([]*Node, maxLevels)}, seed: 870}
}

// coin: any random source will do. This one gives the same coins in every language.
func (s *SkipList) coin() bool {
	s.seed ^= s.seed << 13
	s.seed ^= s.seed >> 17
	s.seed ^= s.seed << 5
	return s.seed>>31 == 1
}

func (s *SkipList) randomHeight() int {
	height := 1
	for height < maxLevels && s.coin() {
		height++
	}
	return height
}

// nodesBefore is the last node smaller than key, on every lane.
func (s *SkipList) nodesBefore(key int) (before [maxLevels]*Node) {
	node := s.head
	for lane := maxLevels - 1; lane >= 0; lane-- {
		for node.next[lane] != nil && s.smaller(node.next[lane], key) {
			node = node.next[lane] // ride on
		}
		before[lane] = node // the next stop is too far: change down
	}
	return before
}

func (s *SkipList) smaller(node *Node, key int) bool {
	s.steps++
	return node.key < key
}

func (s *SkipList) Contains(key int) bool {
	node := s.nodesBefore(key)[0].next[0]
	return node != nil && node.key == key
}

func (s *SkipList) Insert(key int) {
	before := s.nodesBefore(key)
	node := &Node{key, make([]*Node, s.randomHeight())}
	for lane := range node.next {
		node.next[lane] = before[lane].next[lane]
		before[lane].next[lane] = node
	}
}

func (s *SkipList) Delete(key int) bool {
	before := s.nodesBefore(key)
	node := before[0].next[0]
	if node == nil || node.key != key {
		return false
	}
	for lane, after := range node.next {
		before[lane].next[lane] = after
	}
	return true
}

// Between returns all keys with low <= key < high, in order.
func (s *SkipList) Between(low, high int) []int {
	var out []int
	node := s.nodesBefore(low)[0].next[0]
	for ; node != nil && node.key < high; node = node.next[0] {
		out = append(out, node.key)
	}
	return out
}

func (s *SkipList) lane(level int) []int {
	var out []int
	for node := s.head.next[level]; node != nil; node = node.next[level] {
		out = append(out, node.key)
	}
	return out
}

func join(keys []int) string { return strings.Trim(fmt.Sprint(keys), "[]") }

func main() {
	s := NewSkipList()
	for _, key := range []int{3, 9, 14, 21, 30, 42, 57, 66} {
		s.Insert(key)
	}
	for level := 3; level >= 0; level-- {
		fmt.Printf("lane %d: %s\n", level, join(s.lane(level)))
	}
	fmt.Println("20 to 60:", join(s.Between(20, 60)))
	gone := map[bool]string{true: "yes", false: "no"}[s.Delete(42)]
	fmt.Println("delete 42:", gone, " then:", join(s.lane(0)))

	fmt.Println("     keys  looked at per search  arrows per key")
	for _, n := range []int{1_000, 10_000, 100_000} {
		s := NewSkipList()
		for i := range n {
			s.Insert(i * 7919 % 1_000_003) // scattered, all different
		}
		s.steps = 0
		for i := 0; i < n; i += n / 1000 {
			s.Contains(i * 7919 % 1_000_003)
		}
		arrows := 0
		for level := range maxLevels {
			arrows += len(s.lane(level))
		}
		looked, perKey := float64(s.steps)/1000, float64(arrows)/float64(n)
		fmt.Printf("%9d  %20.1f  %14.2f\n", n, looked, perKey)
	}
}
```

</div>
</div>

This version keeps duplicates. To refuse them, look at the node after `before[0]` before inserting, and stop if its key is equal. To make a map, store a value beside the key.

## In your standard library

None of the three has a skip list. (Java does: `ConcurrentSkipListMap`.) What they offer for keeping things in order:

| | What to use | Insert | Good up to |
| --- | --- | --- | --- |
| Python | A plain list with `bisect.insort` | `O(n)`, but as one fast block move | About 100,000 items, where an insert took 5.5 µs. At 400,000 it took 24 µs. |
| Rust | `BTreeMap`, `BTreeSet` | `O(log n)` | Any size. Has `range(a..b)`. |
| Go | A slice with `slices.BinarySearch` and `slices.Insert` | `O(n)`, a fast block move | About the same as Python. |

That first row is worth remembering. Moving 100,000 numbers in one go is something processors are very good at, so a sorted list beats clever structures for longer than you would expect. In Rust, a [B-tree](/data-structures/storage/b-tree/) is right there. In Go and Python, a skip list is the easiest ordered structure to write yourself when a sorted list becomes too slow.

## Put it to work

### The price on a given day

*A shop changes prices now and then, and sometimes enters a change late. What did coffee cost on day 199?*

There is no entry for day 199. You want the **last change that is not after it**. A hash table cannot answer that, because 199 is not a key. Any sorted structure can: it is "find the place, then look one to the left". That is a *floor* query, and it is the most common reason for wanting order.

This one is small, so use what the library has:

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from bisect import bisect_right


class PriceHistory:
    def __init__(self) -> None:
        self.days: list[int] = []  # the days with a change, always sorted
        self.prices: list[float] = []  # prices[i] begins on days[i]

    def set(self, day: int, price: float) -> None:
        i = bisect_right(self.days, day)  # how many days in the list are not after `day`?
        if i > 0 and self.days[i - 1] == day:
            self.prices[i - 1] = price  # a correction
        else:
            self.days.insert(i, day)
            self.prices.insert(i, price)

    def on(self, day: int) -> float | None:
        i = bisect_right(self.days, day)
        return self.prices[i - 1] if i > 0 else None  # the last change not after `day`


if __name__ == "__main__":
    coffee = PriceHistory()
    for day, price in [(1, 2.50), (90, 2.80), (200, 3.10), (45, 2.65), (90, 2.75)]:
        coffee.set(day, price)  # day 45 was entered late, and day 90 is corrected
    for day in [44, 45, 199, 365, 0]:
        price = coffee.on(day)
        print(f"day {day}:", f"{price:.2f}" if price else "not sold yet")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeMap;

#[derive(Default)]
struct PriceHistory {
    changes: BTreeMap<u32, f64>, // day -> price, always sorted
}

impl PriceHistory {
    fn on(&self, day: u32) -> Option<f64> {
        self.changes
            .range(..=day)
            .next_back()
            .map(|(_, &price)| price)
    }
}

fn main() {
    let mut coffee = PriceHistory::default();
    for (day, price) in [(1, 2.50), (90, 2.80), (200, 3.10), (45, 2.65), (90, 2.75)] {
        coffee.changes.insert(day, price); // the same day again replaces the price
    }
    for day in [44, 45, 199, 365, 0] {
        match coffee.on(day) {
            Some(price) => println!("day {day}: {price:.2}"),
            None => println!("day {day}: not sold yet"),
        }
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
)

type change struct {
	day   int
	price float64
}

type PriceHistory struct {
	changes []change // always sorted by day
}

// find returns the first place whose day is not before the given one.
func (p *PriceHistory) find(day int) int {
	i, _ := slices.BinarySearchFunc(p.changes, day, func(c change, day int) int {
		return c.day - day
	})
	return i
}

func (p *PriceHistory) Set(day int, price float64) {
	i := p.find(day)
	if i < len(p.changes) && p.changes[i].day == day {
		p.changes[i].price = price // a correction
		return
	}
	p.changes = slices.Insert(p.changes, i, change{day, price})
}

func (p *PriceHistory) On(day int) (price float64, ok bool) {
	i := p.find(day + 1) // so the entry before it is the last one not after day
	if i == 0 {
		return 0, false
	}
	return p.changes[i-1].price, true
}

func main() {
	coffee := &PriceHistory{}
	for _, c := range []change{{1, 2.50}, {90, 2.80}, {200, 3.10}, {45, 2.65}, {90, 2.75}} {
		coffee.Set(c.day, c.price) // day 45 was entered late, and day 90 is corrected
	}
	for _, day := range []int{44, 45, 199, 365, 0} {
		if price, ok := coffee.On(day); ok {
			fmt.Printf("day %d: %.2f\n", day, price)
		} else {
			fmt.Printf("day %d: not sold yet\n", day)
		}
	}
}
```

</div>
</div>
{% endraw %}

```text
day 44: 2.50
day 45: 2.65
day 199: 2.75
day 365: 3.10
day 0: not sold yet
```

In Python, everything rests on `bisect_right(days, day)`. It answers one question about a sorted list: **how many entries are not after `day`?** For the days 1, 45, 90, 200 and day 199, the answer is 3. So the entry we want is the third one, which has index 2, and that is why the program says `i - 1`. If the answer is 0, every change came later.

With a skip list it is `nodes_before(day + 1)[0]`: the search hands you the node on the left as a by-product.

### A live leaderboard

*A million players. Update a score, and tell a player "you are number 48,211".*

Finding a player's place in the order is easy. But how do you turn a place into a **number** without counting everyone before it?

Write on every arrow **how many places it moves forward**. An arrow from 21 to 42 that flies over 30 moves 2 places. Then a search can add up the numbers as it rides along, and when it arrives, the sum is the rank. It works the other way too: to find number 5,000, go right as long as the total stays within 5,000.

Updating is the careful part. When a new node lands in the middle of an arrow, that arrow is split in two and its number is shared out. Suppose an arrow leads from place 2 to place 7, so it says 5. A new player becomes number 4. Everybody behind moves back by one, so the arrow now has to end at place 8. Its first half goes from 2 to 4 and says **2**. The second half goes from 4 to 8 and says **4**. In the program below, those are `mine - places[lane]` and `places[lane] + node.jump[lane] + 1 - mine`, with `mine` = 4.

Arrows that fly over the new node, on lanes too high for it to reach, get one longer.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

import random

LEVELS = 16


class Node:
    def __init__(self, score: int, name: str, height: int) -> None:
        self.score, self.name = score, name
        self.next: list[Node | None] = [None] * height
        self.jump = [0] * height  # how many places each arrow moves forward

    def ahead_of(self, score: int, name: str) -> bool:
        return self.score > score or (self.score == score and self.name < name)


class Leaderboard:
    def __init__(self) -> None:
        self.head = Node(0, "", LEVELS)
        self.score_of: dict[str, int] = {}

    def _before(self, score: int, name: str) -> tuple[list[Node], list[int]]:
        """The last better node on every lane, and the place each one is in."""
        nodes, places = [self.head] * LEVELS, [0] * LEVELS
        node, place = self.head, 0
        for lane in reversed(range(LEVELS)):
            while (after := node.next[lane]) and after.ahead_of(score, name):
                place += node.jump[lane]
                node = after
            nodes[lane], places[lane] = node, place
        return nodes, places

    def set(self, name: str, score: int) -> None:
        if name in self.score_of:
            self._remove(name)
        self.score_of[name] = score
        nodes, places = self._before(score, name)
        height = 1
        while height < LEVELS and random.random() < 0.5:
            height += 1
        new = Node(score, name, height)
        mine = places[0] + 1
        for lane, node in enumerate(nodes):
            if lane < height:
                new.next[lane], node.next[lane] = node.next[lane], new
                new.jump[lane] = places[lane] + node.jump[lane] + 1 - mine
                node.jump[lane] = mine - places[lane]
            else:
                node.jump[lane] += 1  # this arrow now flies over one more player

    def _remove(self, name: str) -> None:
        nodes, _ = self._before(self.score_of[name], name)
        gone = nodes[0].next[0]
        for lane, node in enumerate(nodes):
            node.jump[lane] -= 1
            if lane < len(gone.next):
                node.next[lane] = gone.next[lane]
                node.jump[lane] += gone.jump[lane]

    def rank(self, name: str) -> int:
        return self._before(self.score_of[name], name)[1][0] + 1

    def at(self, place: int) -> str:
        node = self.head
        for lane in reversed(range(LEVELS)):
            while node.next[lane] and node.jump[lane] <= place:
                place -= node.jump[lane]
                node = node.next[lane]
        return node.name


if __name__ == "__main__":
    board = Leaderboard()
    for i in range(10_000):
        board.set(f"player{i}", i * 7919 % 10_007)
    board.set("dana", 5_000)
    print("dana is number", board.rank("dana"))
    board.set("dana", 9_990)
    print("dana is number", board.rank("dana"))
    print("number 3 is", board.at(3))
    print("number 5000 is", board.at(5_000), "with", board.score_of[board.at(5_000)])
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

const LEVELS: usize = 16;

struct Node {
    score: u32,
    name: String,
    next: Vec<Option<usize>>,
    jump: Vec<usize>, // how many places each arrow moves forward
}

struct Leaderboard {
    nodes: Vec<Node>, // nodes[0] is the head
    free: Vec<usize>, // slots of removed nodes, to use again
    slot_of: HashMap<String, usize>,
    seed: u32,
}

impl Leaderboard {
    fn new() -> Self {
        let (next, jump) = (vec![None; LEVELS], vec![0; LEVELS]);
        let head = Node {
            score: 0,
            name: String::new(),
            next,
            jump,
        };
        Leaderboard {
            nodes: vec![head],
            free: vec![],
            slot_of: HashMap::new(),
            seed: 870,
        }
    }

    fn random_height(&mut self) -> usize {
        self.seed ^= self.seed << 13;
        self.seed ^= self.seed >> 17;
        self.seed ^= self.seed << 5;
        1 + (self.seed.leading_ones() as usize).min(LEVELS - 1) // coins, all at once
    }

    /// The last better node on every lane, and the place each one is in.
    fn before(&self, score: u32, name: &str) -> ([usize; LEVELS], [usize; LEVELS]) {
        let (mut ids, mut places) = ([0; LEVELS], [0; LEVELS]);
        let (mut id, mut place) = (0, 0);
        for lane in (0..LEVELS).rev() {
            while let Some(after) = self.nodes[id].next[lane] {
                let other = &self.nodes[after];
                if (score, other.name.as_str()) >= (other.score, name) {
                    break;
                }
                place += self.nodes[id].jump[lane];
                id = after;
            }
            (ids[lane], places[lane]) = (id, place);
        }
        (ids, places)
    }

    fn set(&mut self, name: &str, score: u32) {
        self.remove(name);
        let (ids, places) = self.before(score, name);
        let height = self.random_height();
        let mine = places[0] + 1;
        let (next, jump) = (vec![None; height], vec![0; height]);
        let node = Node {
            score,
            name: name.to_string(),
            next,
            jump,
        };
        let id = self.free.pop().unwrap_or(self.nodes.len());
        if id == self.nodes.len() {
            self.nodes.push(node);
        } else {
            self.nodes[id] = node;
        }
        self.slot_of.insert(name.to_string(), id);
        for lane in 0..LEVELS {
            let left = ids[lane];
            if lane < height {
                self.nodes[id].next[lane] = self.nodes[left].next[lane].replace(id);
                self.nodes[id].jump[lane] = places[lane] + self.nodes[left].jump[lane] + 1 - mine;
                self.nodes[left].jump[lane] = mine - places[lane];
            } else {
                self.nodes[left].jump[lane] += 1; // this arrow now flies over one more
            }
        }
    }

    fn remove(&mut self, name: &str) {
        let Some(gone) = self.slot_of.remove(name) else {
            return;
        };
        let (ids, _) = self.before(self.nodes[gone].score, name);
        for lane in 0..LEVELS {
            self.nodes[ids[lane]].jump[lane] -= 1;
            if lane < self.nodes[gone].next.len() {
                self.nodes[ids[lane]].next[lane] = self.nodes[gone].next[lane];
                self.nodes[ids[lane]].jump[lane] += self.nodes[gone].jump[lane];
            }
        }
        self.free.push(gone);
    }

    fn rank(&self, name: &str) -> usize {
        self.before(self.nodes[self.slot_of[name]].score, name).1[0] + 1
    }

    fn at(&self, mut place: usize) -> &Node {
        let mut id = 0;
        for lane in (0..LEVELS).rev() {
            while let Some(after) = self.nodes[id].next[lane] {
                if self.nodes[id].jump[lane] > place {
                    break;
                }
                place -= self.nodes[id].jump[lane];
                id = after;
            }
        }
        &self.nodes[id]
    }
}

fn main() {
    let mut board = Leaderboard::new();
    for i in 0..10_000 {
        board.set(&format!("player{i}"), i * 7919 % 10_007);
    }
    board.set("dana", 5_000);
    println!("dana is number {}", board.rank("dana"));
    board.set("dana", 9_990);
    println!("dana is number {}", board.rank("dana"));
    println!("number 3 is {}", board.at(3).name);
    let middle = board.at(5_000);
    println!("number 5000 is {} with {}", middle.name, middle.score);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math/rand/v2"
)

const levels = 16

type Node struct {
	score int
	name  string
	next  []*Node
	jump  []int // how many places each arrow moves forward
}

func (n *Node) aheadOf(score int, name string) bool {
	return n.score > score || (n.score == score && n.name < name)
}

type Leaderboard struct {
	head    *Node
	scoreOf map[string]int
}

func NewLeaderboard() *Leaderboard {
	head := &Node{next: make([]*Node, levels), jump: make([]int, levels)}
	return &Leaderboard{head, map[string]int{}}
}

// before finds the last better node on every lane, and the place each one is in.
func (b *Leaderboard) before(score int, name string) (nodes [levels]*Node, places [levels]int) {
	node, place := b.head, 0
	for lane := levels - 1; lane >= 0; lane-- {
		for node.next[lane] != nil && node.next[lane].aheadOf(score, name) {
			place += node.jump[lane]
			node = node.next[lane]
		}
		nodes[lane], places[lane] = node, place
	}
	return nodes, places
}

func (b *Leaderboard) Set(name string, score int) {
	b.remove(name)
	b.scoreOf[name] = score
	nodes, places := b.before(score, name)
	height := 1
	for height < levels && rand.IntN(2) == 0 {
		height++
	}
	fresh := &Node{score, name, make([]*Node, height), make([]int, height)}
	mine := places[0] + 1
	for lane, node := range nodes {
		if lane < height {
			fresh.next[lane], node.next[lane] = node.next[lane], fresh
			fresh.jump[lane] = places[lane] + node.jump[lane] + 1 - mine
			node.jump[lane] = mine - places[lane]
		} else {
			node.jump[lane]++ // this arrow now flies over one more player
		}
	}
}

func (b *Leaderboard) remove(name string) {
	score, ok := b.scoreOf[name]
	if !ok {
		return
	}
	delete(b.scoreOf, name)
	nodes, _ := b.before(score, name)
	gone := nodes[0].next[0]
	for lane, node := range nodes {
		node.jump[lane]--
		if lane < len(gone.next) {
			node.next[lane] = gone.next[lane]
			node.jump[lane] += gone.jump[lane]
		}
	}
}

func (b *Leaderboard) Rank(name string) int {
	_, places := b.before(b.scoreOf[name], name)
	return places[0] + 1
}

func (b *Leaderboard) At(place int) *Node {
	node := b.head
	for lane := levels - 1; lane >= 0; lane-- {
		for node.next[lane] != nil && node.jump[lane] <= place {
			place -= node.jump[lane]
			node = node.next[lane]
		}
	}
	return node
}

func main() {
	board := NewLeaderboard()
	for i := range 10_000 {
		board.Set(fmt.Sprintf("player%d", i), i*7919%10_007)
	}
	board.Set("dana", 5_000)
	fmt.Println("dana is number", board.Rank("dana"))
	board.Set("dana", 9_990)
	fmt.Println("dana is number", board.Rank("dana"))
	fmt.Println("number 3 is", board.At(3).name)
	middle := board.At(5_000)
	fmt.Println("number 5000 is", middle.name, "with", middle.score)
}
```

</div>
</div>

```text
dana is number 5005
dana is number 17
number 3 is player3120
number 5000 is player7407 with 5006
```

This is how Redis does its sorted sets, down to the pairing with a hash map: the map answers "what is Dana's score?", and the skip list answers "who comes before that score?".

## Where it is used

- **Redis sorted sets.** Leaderboards, delayed jobs and time lines in thousands of products are a skip list with jump lengths, as above.
- **LevelDB and RocksDB.** New writes go into a skip list in memory, because it stays sorted and lets many threads read while others write. When it is full, it is written to disk in order. See [LSM Tree](/data-structures/storage/lsm-tree/).
- **Java's `ConcurrentSkipListMap`.** The standard sorted map for many threads is a skip list and not a tree.
- **Search engines.** Lucene stores long lists of document numbers with skip data on top, to jump ahead when it looks for documents that contain two words.

Why so often where there are many threads? An insertion changes a few arrows that can be swung one by one, and a list with a node on lane 0 but not yet on lane 1 is still a correct list. A tree rotation changes several nodes at once, and anyone reading in the middle of it would get lost.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- You need order *and* frequent changes.
- Many threads read and write at the same time.
- You must write an ordered structure yourself and want to get it right.
- You need ranks or long ranges.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- You only look things up by exact key. A [hash table](/data-structures/hashing/hash-table/) is faster.
- The data rarely changes. A sorted array is smaller and faster.
- Your language has a good ordered map already.
- You need a firm worst-case time.

</div>
</div>

## Drawbacks

- **Many jumps in memory.** Every look follows an arrow to somewhere else. A B-tree with the same number of items makes far fewer jumps, because each stop holds dozens of keys side by side.
- **Memory.** About two arrows per item, plus one allocation for each.
- **No firm promises.** The cost is an average. A single search may be a few times slower than the rest.
- **Randomness in tests.** Set the seed, or two runs will build different shapes.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Single thread, ordered map | [B-tree](/data-structures/storage/b-tree/) or [red-black tree](/data-structures/trees/red-black-tree/) | Faster or firmer, and usually in the library. |
| Exact lookups only | [Hash table](/data-structures/hashing/hash-table/) | `O(1)`. |
| Up to about 100,000 items | Sorted array | Shifting is quicker than chasing arrows. |
| Data on disk | [B-tree](/data-structures/storage/b-tree/) or [LSM tree](/data-structures/storage/lsm-tree/) | Read a block at a time, not a node at a time. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "sorted at any time", and it keeps changing | Order *and* changes. |
| "the next one after half past five" | Neighbours, and not equal ones. |
| "place 4,000 of the ranking" | Each arrow knows how many it jumps over. |
| "many threads write at the same time" | A change touches only a few arrows. |

**Change one sentence.** "What did it cost on 3 May?" If the list of prices is loaded once and never changes, a sorted array and [binary search](/algorithms/searching/binary-search/) will do. "New prices are entered all day long." That is a skip list, or a [balanced tree](/data-structures/trees/red-black-tree/).

**The question that decides.** Do I need the order *while* it changes? With only one of the two, something simpler is enough: a [hash table](/data-structures/hashing/hash-table/) for changes, a sorted array for order.

## Check yourself

<details class="check">
<summary>In the example list, which keys does a search for 30 look at?</summary>
<p>Lane 3: 42, too far. Lane 2: 9, go there, then 42, too far. Lane 1: 21, go there, then 42, too far. Lane 0: 30, not smaller, so stop. Looked at: 42, 9, 42, 21, 42, 30.</p>
</details>

<details class="check">
<summary>What fraction of nodes has height 3 or more, with a fair coin?</summary>
<p>A quarter. They needed two heads in a row.</p>
</details>

<details class="check">
<summary>Why does an insertion never change the height of another node?</summary>
<p>Heights come from coins, not from positions. Nothing about the other nodes' coins changes when a new one arrives.</p>
</details>

<details class="check">
<summary>You use a coin that comes up heads one time in four. What changes?</summary>
<p>Fewer lanes and fewer arrows (1.33 per node, not 2), and about the same number of steps per search, with more of them sideways. It trades a little time for memory.</p>
</details>

<details class="check">
<summary>In the leaderboard, a new player's node has height 2. Why do the arrows on lanes 2 and above need an update too?</summary>
<p>They fly over the new player, so they now move one place further than before. Forget that and all ranks beyond it are off by one.</p>
</details>

## Practice

The expected results are in brackets.

1. **No duplicates.** Make `insert` return `False` when the key is there. (Insert 3, 7 and 3: `True`, `True`, `False`)
2. **A map.** Store values, and support `get(key)` and `put(key, value)`. (Put 5 with `old`, and 5 with `new`. `get(5)` gives `new`, and there is only one key.)
3. **Neighbours.** Return the closest key on each side of a given number. (In 10 20 30 40: for 25 it is 20 and 30, for 20 it is 10 and 30, and for 5 it is nothing and 10)
4. **Delete a range.** Remove all keys from `a` to `b`, faster than one at a time. (From 10 20 … 90, remove 30 to 60. What is left is 10 20 70 80 90, on *every* lane.)
5. **Merge.** Join two skip lists into one in `O(n + m)`. (1 4 6 9 and 2 3 6 10 give 1 2 3 4 6 6 9 10)
6. **Expiring sessions.** Sessions end at different times. Support "add", "extend", and "remove everything that ended before now". Which key do you sort by, and what else do you need? (Anna ends at 10, Ben at 12, Cara at 10. Anna is extended to 20. At 15, Cara and Ben go, in this order.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Take the first of <code>nodes_before(key)</code>, the one on lane 0. Its <code>next[0]</code> is the first node that is not smaller.</p>
<p><strong>2.</strong> One more field. <code>put</code> on an existing key overwrites the value and leaves the arrows alone.</p>
<p><strong>3.</strong> The search gives you the left one. The right one is next to it on lane 0, or one further if the key itself is there.</p>
<p><strong>4.</strong> Search for both ends. On every lane, join the node before <code>a</code> to the first node after <code>b</code>.</p>
<p><strong>5.</strong> Merge the two bottom lanes as in a merge sort, and keep each node's height. Remember the last node on every lane as you go.</p>
<p><strong>6.</strong> Sort by (end time, session id), because two sessions can end at the same moment. A hash map from session id to end time lets you find the entry when a session is extended. It is the leaderboard again.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
class NoDoubles(SkipList):  # 1. look first, then insert
    def insert(self, key: int) -> bool:
        if self.contains(key):
            return False
        super().insert(key)  # the insert of the page
        return True


class ValueNode(Node):  # 2. in your own file, just add "value" to the slots
    __slots__ = ("value",)


Node = ValueNode  # `insert` makes its nodes with this name


class SkipMap(SkipList):
    def node_of(self, key: int) -> Node | None:
        node = self.nodes_before(key)[0].next[0]
        return node if node is not None and node.key == key else None

    def get(self, key: int) -> str | None:
        node = self.node_of(key)
        return None if node is None else node.value

    def put(self, key: int, value: str) -> None:
        if self.node_of(key) is None:
            self.insert(key)
        self.node_of(key).value = value


def neighbours(keys: SkipList, key: int) -> tuple[int | None, int | None]:  # 3.
    left = keys.nodes_before(key)[0]
    right = left.next[0]
    if right is not None and right.key == key:
        right = right.next[0]  # not the key itself
    return (
        None if left is keys.head else left.key,
        None if right is None else right.key,
    )


def delete_range(keys: SkipList, a: int, b: int) -> None:  # 4. one cut per lane
    before = keys.nodes_before(a)
    last = keys.nodes_before(b + 1)  # the last one to go, on each lane
    for lane in range(MAX_LEVELS):
        before[lane].next[lane] = last[lane].next[lane]


# 5. always take the smaller one
def merge(a: SkipList, b: SkipList) -> SkipList:
    out = SkipList()
    end = [out.head] * MAX_LEVELS  # the last node on every lane
    x, y = a.head.next[0], b.head.next[0]
    while x is not None or y is not None:
        if y is None or (x is not None and x.key <= y.key):
            node, x = x, x.next[0]
        else:
            node, y = y, y.next[0]
        for lane in range(len(node.next)):  # its height stays
            end[lane].next[lane] = node
            node.next[lane] = None
            end[lane] = node
    return out


class Sessions:  # 6. sorted by the end, and a map to find a session again
    def __init__(self) -> None:
        self.by_end = SkipList()  # its keys are pairs: (end, name)
        self.end: dict[str, int] = {}

    def set(self, name: str, end: int) -> None:  # both "add" and "extend"
        if name in self.end:
            self.by_end.delete((self.end[name], name))
        self.end[name] = end
        self.by_end.insert((end, name))

    def remove_ended(self, now: int) -> list[str]:
        gone = []
        node = self.by_end.head.next[0]
        while node is not None and node.key[0] < now:
            gone.append(node.key[1])
            del self.end[node.key[1]]
            self.by_end.delete(node.key)
            node = self.by_end.head.next[0]  # the next one to end
        return gone


def filled(keys: list[int]) -> SkipList:
    out = SkipList()
    for key in keys:
        out.insert(key)
    return out


if __name__ == "__main__":
    once = NoDoubles()
    print(once.insert(3), once.insert(7), once.insert(3), once.lane(0))
    pairs = SkipMap()
    pairs.put(5, "old")
    pairs.put(5, "new")
    print(pairs.get(5), pairs.lane(0))
    tens = filled([10, 20, 30, 40])
    print(neighbours(tens, 25), neighbours(tens, 20), neighbours(tens, 5))
    many = filled(list(range(10, 100, 10)))
    delete_range(many, 30, 60)
    print([many.lane(level) for level in range(4)])
    both = merge(filled([1, 4, 6, 9]), filled([2, 3, 6, 10]))
    print(both.lane(0), both.lane(1))
    sessions = Sessions()
    for name, end in (("anna", 10), ("ben", 12), ("cara", 10), ("anna", 20)):
        sessions.set(name, end)
    print(sessions.remove_ended(15), sessions.by_end.lane(0))
```

In exercise 6, the first arrow of the head always leads to the session that ends next. So removing all that have ended looks at no session that is still running, except for one.

</details>
