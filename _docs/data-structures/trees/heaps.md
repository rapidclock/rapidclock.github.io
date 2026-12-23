---
title: Heap
description: The structure behind every priority queue. Derive its two rules from what a sorted list wastes, build it in an array with no pointers, and use it for top-k, merging sorted files and running medians.
level: Intermediate
time: 35 min
prereqs:
  - /data-structures/trees/binary-tree/
next:
  - /algorithms/graph/dijkstra/
  - /data-structures/trees/segment-tree/
  - /data-structures/trees/binary-search-tree/
---

## The problem

You run the triage desk of a busy emergency department. A thousand people are waiting, each with an urgency number where 1 is the most urgent. All day long the same two things happen: someone new arrives, and a doctor frees up and asks for **the most urgent person waiting**.

Two designs come to mind.

- **Keep a plain list.** An arrival is appended, which is free. But every free doctor makes you read all thousand names to find the smallest number.
- **Keep the list sorted.** The most urgent person is always at one end, which is free. But an arrival has to be slotted into place, and everyone after that place shifts along by one.

Run both for 10,000 arrivals and 10,000 departures, count the names read by the first and the names shifted by the second, and put the structure from this page beside them:

```text
triage: scan 10010000, sorted list 1456601, heap 245159
```

Ten million, one and a half million, a quarter of a million. The plain list does no work on arrival and pays for it later. The sorted list works on arrival, and most of that work is wasted: it decides the exact order of person 640 and person 641, and nobody ever asked. The doctors only ask one question.

So here is the question for this page: **how little order can you keep and still always know who is first?**

## Building the idea

One small example runs through every step. Six patients arrive with urgencies `5, 3, 8, 1, 9, 2`, in that order.

### Step 1: Ask for less than sorted

Think of a knockout tournament. After the final you know who is best. You do not know who is fourth, and you did not need to find out. What you have is a tree of matches in which every winner beat the players directly below.

Turn that into a rule about a tree of patients, called the **heap property**:

> Every item is smaller than or equal to its children.

That is all. It says nothing about left against right, and nothing about cousins. Here is a tree of our six patients that obeys it:

```text
            1
         /     \
        3       2
       / \     /
      5   9   8
```

The 3 sits left of the 2, and the bottom row reads 5, 9, 8. Neither matters. Follow any path upward and the numbers can only get smaller, so the top of the tree is the smallest of all. **One local rule, checked between neighbours, forces one global fact.** The item at the top is the **root**, and it is always the answer.

How much weaker is this than sorting? Seven different numbers can be sorted in exactly 1 way. They can be arranged as a heap in 80 ways. Landing in any one of 80 acceptable arrangements is a lot easier than landing in the only one, and that slack is where all the saved work comes from.

(This is a **min-heap**. Flip the rule so that parents are larger and you have a **max-heap**. Everything below works the same way with the comparison turned round.)

### Step 2: Keep the tree short by keeping it full

The heap property alone is not enough. This tree obeys it too:

```text
1
 \
  2
   \
    3
     \
      5 ...
```

It is a chain, and any repair that walks from top to bottom would visit everyone. We need the tree to be short, so add a second rule, about shape:

> Every row is full, except possibly the last, which fills from the left with no gaps.

A tree like that is called **complete**. Each row holds twice as many items as the row above, so the rows run out quickly: 1,000 items need 10 rows, and a million need 20. A walk from the root to the bottom is never longer than that, and the number of rows for `n` items is about `log2 n`, the number of times you can halve `n` before reaching 1.

### Step 3: Throw the pointers away

The shape rule has a second benefit. With no gaps, there is only one possible shape for six items, so there is no need to store the shape. Write the rows one after another into an array:

```text
index:   0   1   2   3   4   5
value:   1   3   2   5   9   8
         └┘  └────┘  └───────┘
        row 0  row 1    row 2
```

Where are the children of the item at index `i`? The items before it, `0` to `i − 1`, each own two children, and all of those children come first in the array. The root comes first as well, and nobody else does. That is `1 + 2i` items, and the first child of `i` sits right after them:

| To find | Go to index | For the 3, at index 1 |
| --- | --- | --- |
| Left child of `i` | `2i + 1` | 3, which holds 5 |
| Right child of `i` | `2i + 2` | 4, which holds 9 |
| Parent of `i` | `(i − 1) / 2`, rounded down | 0, which holds 1 |

There are no node objects and no pointers. **The tree is a way of reading the array**, and moving around it is arithmetic.

### Step 4: Push, by letting the newcomer climb

The first five patients are in: `[1, 3, 8, 5, 9]`. Now the 2 arrives. The shape rule leaves no choice about where it goes, because the only slot that keeps the tree complete is the next free one, index 5.

The shape is now right and the order may be wrong. It can be wrong in only one place, between the newcomer and its parent, because no other pair has changed. So compare those two, swap if the newcomer is smaller, and ask again one row up:

| Array | Looking at | Result |
| --- | --- | --- |
| `[1, 3, 8, 5, 9, 2]` | 2 at index 5, parent 8 at index 2 | 2 is smaller: swap |
| `[1, 3, 2, 5, 9, 8]` | 2 at index 2, parent 1 at index 0 | 2 is not smaller: stop |

This is called **sift up**. Two questions are worth stopping for.

**Why is it safe to stop at the first parent that is small enough?** Everything above that parent was a heap before and has not been touched.

**When the 2 took the 8's place, could it have upset the 8's other child?** No. That child was at least 8 already, and 2 is smaller still. Replacing a parent with something smaller never breaks the rule for its other child.

A newcomer climbs at most one full path. For a million patients, that is at most 19 comparisons, not a million shifts.

### Step 5: Pop, by letting a stand-in sink

A doctor is free. The answer is `a[0]`, the 1. Taking it leaves a hole at the root of `[1, 3, 2, 5, 9, 8]`.

The tempting move is to fill the hole with the smaller child, then fill that child's hole, and so on down. It keeps the order right and ruins the shape: the last hole opens somewhere in the middle of the bottom row, and the index arithmetic of Step 3 stops working.

Do it the other way round. Fix the shape first, using the only item that can leave without making a gap: **the last one**. Move the 8 to the root and shorten the array. Now the shape is right and the order is wrong in one place again, at the root. Let the 8 sink:

| Array | Looking at | Result |
| --- | --- | --- |
| `[8, 3, 2, 5, 9]` | 8 at index 0, children 3 and 2 | the smaller child is 2: swap |
| `[2, 3, 8, 5, 9]` | 8 at index 2, no children | stop |

This is **sift down**. The detail that matters is *the smaller child*. Had the 8 swapped with the 3, the 3 would have become the parent of the 2, and the rule would be broken one row higher than it was mended. Of the two children, only the smaller one is entitled to be a parent of the other.

Notice the pattern shared by both operations. **Keep the shape perfect at all times, let the order break in exactly one place, and chase that one break along one path.** Many structures on this site work this way.

### Step 6: Build a whole heap for less than it seems

You start the day with 15 patients already in the room, in the worst order possible: 15, 14, 13, down to 1. Pushing them one at a time works, and each push may climb the whole tree.

There is a cheaper way. Put them all in the array as they are. The shape is already complete, and only the order is wrong. Look at the bottom row: 8 of the 15 items have no children, so each is already a tiny heap with nothing to fix. Then take the parents, last one first, and sift each one down. By the time you reach a parent, everything below it is already a heap, so one sift down is all it takes.

Count how far items can sink:

| Row, from the bottom | Items | Can sink at most | Swaps at most |
| --- | --- | --- | --- |
| Leaves | 8 | 0 rows | 0 |
| Next | 4 | 1 row | 4 |
| Next | 2 | 2 rows | 4 |
| Root | 1 | 3 rows | 3 |
| **Total** | 15 | | **11** |

Pushing one at a time is the same table upside down: the 8 items in the bottom row are the ones that may climb 3 rows. **Most of a tree is at the bottom, so make the bottom the cheap place to be.** That turns `n log n` into something proportional to `n`. The program counts comparisons for both, on that worst-case order:

```text
n = 15: build 22 comparisons, pushes 34
n = 1000: build 1982 comparisons, pushes 7987
n = 100000: build 199978 comparisons, pushes 1468946
```

At 100,000 items, building takes 2 comparisons per item however large the heap gets, and pushing takes about 15 per item and keeps growing.

## What people get wrong

- **"A heap is sorted, or nearly sorted."** `[1, 3, 2, 5, 9, 8]` is a perfectly good heap. Printing the array or looping over it gives no useful order. The only position with a guarantee is index 0.
- **"The second smallest is at index 1."** It is at index 1 or 2, and you must look at both. The third smallest can be at any index from 1 to 6.
- **"A heap can find a given patient quickly."** It cannot. The rule never says which side something is on, so finding "patient 640" means reading the array from end to end.
- **"To keep the 10 largest, use a max-heap."** Use a *min*-heap of size 10. The first worked problem below shows why.
- **"Changing a priority in place is fine as long as I'm careful."** If you overwrite a number inside the array, the rule breaks and nothing tells you. The next pop may return the wrong patient. Sift the changed item up or down straight away, or leave the old entry alone and push a new one (see [Changing a priority](#changing-a-priority)).
- **"The heap in my language's memory is this."** The "heap" where objects are allocated only shares the name.

## Try it yourself

The tree and the array below are the same data. Watch the array: it is what the computer has.

{% include viz.html type="heap" start="1, 3, 8, 5, 9" value="2" %}

1. The heap starts as it was before the 2 arrived. Press **Push value** and match each frame to the table in Step 4.
2. Press **Pop smallest** and match it to the table in Step 5. Then press it several more times. Before each press, predict which value will move to the root and which child it will swap with.
3. Push 0 and count the swaps. It climbs to the top, and it never takes more swaps than there are rows above it.
4. Set **Build from** to `9, 8, 7, 6, 5, 4, 3, 2, 1` and press **Build heap**. The leaves are left alone, and most of the work happens in the lower half.

## Operations and their cost

| Operation | Time | Why |
| --- | --- | --- |
| Look at the smallest | `O(1)` | It is `a[0]`. |
| Push | `O(log n)` worst, `O(1)` on average | One climb. Half of all items belong in the bottom row and a quarter in the next, so a random newcomer stops after one or two swaps. |
| Pop the smallest | `O(log n)` | One descent, two comparisons per row. The stand-in came from the bottom, so it usually sinks most of the way back. |
| Build from `n` items | `O(n)` | The table in Step 6: the many are near the bottom and the few travel far. |
| Change or remove a given item | `O(log n)` if you know its index | Overwrite it (or swap it with the last item) and sift in whichever direction is needed. |
| Find an item | `O(n)` | The rule does not say where anything is. |

It takes one array slot per item and nothing more. A linked tree of the same items would spend two pointers on each.

## Build it by hand

You will write a min-heap in about 40 lines, plus a counter so that you can check the claims above. The pieces are shown in all three languages; pick yours once and every example on the site follows.

### Build 1: An array and two helpers

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class MinHeap:
    def __init__(self) -> None:
        self.a: list[int] = []
        self.compares = 0  # so we can count the work

    def less(self, i: int, j: int) -> bool:
        self.compares += 1
        return self.a[i] < self.a[j]

    def swap(self, i: int, j: int) -> None:
        self.a[i], self.a[j] = self.a[j], self.a[i]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
#[derive(Default)]
struct MinHeap {
    a: Vec<i64>,
    compares: usize, // so we can count the work
}

impl MinHeap {
    fn less(&mut self, i: usize, j: usize) -> bool {
        self.compares += 1;
        self.a[i] < self.a[j]
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type MinHeap struct {
	a        []int
	compares int // so we can count the work
}

func (h *MinHeap) less(i, j int) bool {
	h.compares++
	return h.a[i] < h.a[j]
}

func (h *MinHeap) swap(i, j int) { h.a[i], h.a[j] = h.a[j], h.a[i] }
```

</div>
</div>

`less` and `swap` are the only two things a heap ever does to its items. Keeping them separate means every comparison is counted, and it is also exactly how Go's standard library asks you to describe a heap.

### Build 2: Push and sift up

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def push(self, x: int) -> None:
    self.a.append(x)  # next free slot: the shape stays complete
    self.sift_up(len(self.a) - 1)

def sift_up(self, i: int) -> None:
    while i > 0:
        parent = (i - 1) // 2
        if not self.less(i, parent):
            return
        self.swap(i, parent)
        i = parent
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn push(&mut self, x: i64) {
    self.a.push(x); // next free slot: the shape stays complete
    self.sift_up(self.a.len() - 1);
}

fn sift_up(&mut self, mut i: usize) {
    while i > 0 {
        let parent = (i - 1) / 2;
        if !self.less(i, parent) {
            return;
        }
        self.a.swap(i, parent);
        i = parent;
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (h *MinHeap) Push(x int) {
	h.a = append(h.a, x) // next free slot: the shape stays complete
	h.siftUp(len(h.a) - 1)
}

func (h *MinHeap) siftUp(i int) {
	for i > 0 {
		parent := (i - 1) / 2
		if !h.less(i, parent) {
			return
		}
		h.swap(i, parent)
		i = parent
	}
}
```

</div>
</div>

The loop has two ways out. It stops when the item is not smaller than its parent (Step 4), or when `i` reaches 0 and there is no parent left. Equal items do not swap, which saves work and changes nothing.

### Build 3: Sift down

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def sift_down(self, i: int) -> None:
    n = len(self.a)
    while 2 * i + 1 < n:  # while i has at least a left child
        child = 2 * i + 1
        if child + 1 < n and self.less(child + 1, child):
            child += 1  # the right child is the smaller one
        if not self.less(child, i):
            return
        self.swap(i, child)
        i = child
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn sift_down(&mut self, mut i: usize) {
    let n = self.a.len();
    while 2 * i + 1 < n {
        // while i has at least a left child
        let mut child = 2 * i + 1;
        if child + 1 < n && self.less(child + 1, child) {
            child += 1; // the right child is the smaller one
        }
        if !self.less(child, i) {
            return;
        }
        self.a.swap(i, child);
        i = child;
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (h *MinHeap) siftDown(i int) {
	n := len(h.a)
	for 2*i+1 < n { // while i has at least a left child
		child := 2*i + 1
		if child+1 < n && h.less(child+1, child) {
			child++ // the right child is the smaller one
		}
		if !h.less(child, i) {
			return
		}
		h.swap(i, child)
		i = child
	}
}
```

</div>
</div>

Read the loop condition carefully, because this is where most hand-written heaps go wrong. In a complete tree, an item with no left child has no children at all, so `2i + 1 < n` is the whole test for "has a child". The right child needs its own check before you touch it: the very last parent may have only a left one.

### Build 4: Pop

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def pop(self) -> int | None:
    if not self.a:
        return None
    self.swap(0, len(self.a) - 1)  # answer to the end, last value to the root
    top = self.a.pop()
    self.sift_down(0)
    return top
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn pop(&mut self) -> Option<i64> {
    if self.a.is_empty() {
        return None;
    }
    let last = self.a.len() - 1;
    self.a.swap(0, last); // answer to the end, last value to the root
    let top = self.a.pop();
    self.sift_down(0);
    top
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (h *MinHeap) Pop() (top int, ok bool) {
	if len(h.a) == 0 {
		return 0, false
	}
	last := len(h.a) - 1
	h.swap(0, last) // answer to the end, last value to the root
	top, h.a = h.a[last], h.a[:last]
	h.siftDown(0)
	return top, true
}
```

</div>
</div>

Swapping first and then removing the last item handles every size, including a heap of one, where the item swaps with itself and `sift_down` finds nothing to do.

### Build 5: Build from a list

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
@classmethod
def build(cls, items: list[int]) -> "MinHeap":
    h = cls()
    h.a = list(items)
    for i in range(len(items) // 2 - 1, -1, -1):  # last parent first, root last
        h.sift_down(i)
    return h
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn build(items: &[i64]) -> Self {
    let mut h = MinHeap {
        a: items.to_vec(),
        compares: 0,
    };
    for i in (0..items.len() / 2).rev() {
        h.sift_down(i); // last parent first, root last
    }
    h
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func Build(items []int) *MinHeap {
	h := &MinHeap{a: slices.Clone(items)}
	for i := len(items)/2 - 1; i >= 0; i-- { // last parent first, root last
		h.siftDown(i)
	}
	return h
}
```

</div>
</div>

The loop starts at `n/2 − 1`, the parent of the last item, and runs **backwards** to the root. Backwards is the point: each sift down relies on everything beneath it already being a heap.

### Build 6: A checker, and the trace

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def broken_at(self) -> int | None:
    """Index of the first item smaller than its parent, or None if this is a heap."""
    for i in range(1, len(self.a)):
        if self.a[i] < self.a[(i - 1) // 2]:
            return i
    return None
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Index of the first item smaller than its parent, or None if this is a heap.
fn broken_at(&self) -> Option<usize> {
    (1..self.a.len()).find(|&i| self.a[i] < self.a[(i - 1) / 2])
}

fn show(at: Option<usize>) -> String {
    at.map_or("None".to_string(), |i| i.to_string())
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// brokenAt returns the index of the first item smaller than its parent, or
// "None" if this is a heap.
func (h *MinHeap) brokenAt() string {
	for i := 1; i < len(h.a); i++ {
		if h.a[i] < h.a[(i-1)/2] {
			return fmt.Sprint(i)
		}
	}
	return "None"
}

// list prints a slice as [1, 2, 3].
func list(a []int) string {
	return strings.ReplaceAll(fmt.Sprint(a), " ", ", ")
}
```

</div>
</div>

Every structure that keeps a rule deserves a function that checks the rule. This one is five lines, and it turns "I think it works" into a test you can run after every operation.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
h = MinHeap()
for x in [5, 3, 8, 1, 9, 2]:
    h.push(x)
    print(f"push {x}: {h.a}")
print("broken at:", h.broken_at())
print(f"pop {h.pop()}: {h.a}")
print("the rest:", [h.pop() for _ in range(len(h.a))])
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut h = MinHeap::default();
for x in [5, 3, 8, 1, 9, 2] {
    h.push(x);
    println!("push {x}: {:?}", h.a);
}
println!("broken at: {}", show(h.broken_at()));
println!("pop {}: {:?}", h.pop().unwrap(), h.a);
let rest: Vec<i64> = std::iter::from_fn(|| h.pop()).collect();
println!("the rest: {rest:?}");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
h := &MinHeap{}
for _, x := range []int{5, 3, 8, 1, 9, 2} {
	h.Push(x)
	fmt.Printf("push %d: %s\n", x, list(h.a))
}
fmt.Println("broken at:", h.brokenAt())
top, _ := h.Pop()
fmt.Printf("pop %d: %s\n", top, list(h.a))
var rest []int
for x, ok := h.Pop(); ok; x, ok = h.Pop() {
	rest = append(rest, x)
}
fmt.Println("the rest:", list(rest))
```

</div>
</div>

### Check it

The complete program below also counts the work of Steps 1 and 6. It prints:

```text
push 5: [5]
push 3: [3, 5]
push 8: [3, 5, 8]
push 1: [1, 3, 8, 5]
push 9: [1, 3, 8, 5, 9]
push 2: [1, 3, 2, 5, 9, 8]
broken at: None
pop 1: [2, 3, 8, 5, 9]
the rest: [2, 3, 5, 8, 9]
built: [1, 5, 2, 7, 6, 3, 9, 8, 12, 14, 11, 4, 10, 13, 15] broken at: None
n = 15: build 22 comparisons, pushes 34
n = 1000: build 1982 comparisons, pushes 7987
n = 100000: build 199978 comparisons, pushes 1468946
triage: scan 10010000, sorted list 1456601, heap 245159
```

Lines 1 to 9 are the example from the text. After `push 2` you should see the array of Step 4, and after `pop 1` the array of Step 5. The last line of the first group comes out in sorted order, because popping everything from a heap sorts it.

**Break it on purpose.** Make each change alone, in any of the languages, and see what the checker says.

**Break 1: always swap with the left child.** Delete the `if` in `sift_down` that moves to the right child. The first six lines are unchanged, because pushing never uses it. Then:

```text
pop 1: [3, 5, 2, 8, 9]
the rest: [3, 5, 8, 2, 9]
built: [8, 12, 4, 14, 6, 10, 2, 15, 7, 11, 5, 13, 3, 9, 1] broken at: 2
```

The patients come out in the wrong order: this is the 3-above-the-2 mistake from Step 5.

**Break 2: build from the top.** Change the loop in `build` to run forwards, from the root to the last parent.

```text
built: [13, 11, 1, 7, 5, 3, 2, 8, 12, 6, 14, 4, 10, 9, 15] broken at: 1
```

The root had its turn first, when the 1 was still three rows down. By the time the 1 has risen to index 2, nobody looks at the root again.

**Break 3: just delete the front.** Replace the body of `pop` after the empty check with "remove index 0 and let the rest shift left". It looks natural, and the first answer is even right.

```text
pop 1: [3, 2, 5, 9, 8]
the rest: [3, 2, 5, 9, 8]
```

Shifting gives every item a new index, and with it a new parent. The order that held between old parents and children means nothing between the new ones.

## Implementation

The complete programs. All three print the output shown above.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class MinHeap:
    def __init__(self) -> None:
        self.a: list[int] = []
        self.compares = 0  # so we can count the work

    def less(self, i: int, j: int) -> bool:
        self.compares += 1
        return self.a[i] < self.a[j]

    def swap(self, i: int, j: int) -> None:
        self.a[i], self.a[j] = self.a[j], self.a[i]

    def push(self, x: int) -> None:
        self.a.append(x)  # next free slot: the shape stays complete
        self.sift_up(len(self.a) - 1)

    def sift_up(self, i: int) -> None:
        while i > 0:
            parent = (i - 1) // 2
            if not self.less(i, parent):
                return
            self.swap(i, parent)
            i = parent

    def sift_down(self, i: int) -> None:
        n = len(self.a)
        while 2 * i + 1 < n:  # while i has at least a left child
            child = 2 * i + 1
            if child + 1 < n and self.less(child + 1, child):
                child += 1  # the right child is the smaller one
            if not self.less(child, i):
                return
            self.swap(i, child)
            i = child

    def pop(self) -> int | None:
        if not self.a:
            return None
        self.swap(0, len(self.a) - 1)  # answer to the end, last value to the root
        top = self.a.pop()
        self.sift_down(0)
        return top

    @classmethod
    def build(cls, items: list[int]) -> "MinHeap":
        h = cls()
        h.a = list(items)
        for i in range(len(items) // 2 - 1, -1, -1):  # last parent first, root last
            h.sift_down(i)
        return h

    def broken_at(self) -> int | None:
        """Index of the first item smaller than its parent, or None if this is a heap."""
        for i in range(1, len(self.a)):
            if self.a[i] < self.a[(i - 1) // 2]:
                return i
        return None


def triage(waiting: int, rounds: int) -> tuple[int, int, int]:
    """Work done by three designs while one patient arrives and one leaves, `rounds` times."""
    scan = shifts = 0
    seed = 1
    plain: list[int] = []
    ordered: list[int] = []  # most urgent last, so taking it is free
    heap = MinHeap()
    for step in range(waiting + rounds):
        seed = (seed * 1103515245 + 12345) % 2147483648
        x = seed // 65536
        plain.append(x)
        lo, hi = 0, len(ordered)
        while lo < hi:  # find the slot by halving, then shift everything after it
            mid = (lo + hi) // 2
            lo, hi = (mid + 1, hi) if ordered[mid] > x else (lo, mid)
        shifts += len(ordered) - lo
        ordered.insert(lo, x)
        heap.push(x)
        if step >= waiting:
            scan += len(plain)
            best = min(plain)
            plain.remove(best)
            assert best == ordered.pop() == heap.pop()
    return scan, shifts, heap.compares


if __name__ == "__main__":
    h = MinHeap()
    for x in [5, 3, 8, 1, 9, 2]:
        h.push(x)
        print(f"push {x}: {h.a}")
    print("broken at:", h.broken_at())
    print(f"pop {h.pop()}: {h.a}")
    print("the rest:", [h.pop() for _ in range(len(h.a))])

    worst = list(range(15, 0, -1))
    h = MinHeap.build(worst)
    print("built:", h.a, "broken at:", h.broken_at())
    for n in [15, 1000, 100_000]:
        worst = list(range(n, 0, -1))
        pushed = MinHeap()
        for x in worst:
            pushed.push(x)
        print(f"n = {n}: build {MinHeap.build(worst).compares} comparisons, pushes {pushed.compares}")

    scan, shifts, compares = triage(1000, 10_000)
    print(f"triage: scan {scan}, sorted list {shifts}, heap {compares}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
#[derive(Default)]
struct MinHeap {
    a: Vec<i64>,
    compares: usize, // so we can count the work
}

impl MinHeap {
    fn less(&mut self, i: usize, j: usize) -> bool {
        self.compares += 1;
        self.a[i] < self.a[j]
    }

    fn push(&mut self, x: i64) {
        self.a.push(x); // next free slot: the shape stays complete
        self.sift_up(self.a.len() - 1);
    }

    fn sift_up(&mut self, mut i: usize) {
        while i > 0 {
            let parent = (i - 1) / 2;
            if !self.less(i, parent) {
                return;
            }
            self.a.swap(i, parent);
            i = parent;
        }
    }

    fn sift_down(&mut self, mut i: usize) {
        let n = self.a.len();
        while 2 * i + 1 < n {
            // while i has at least a left child
            let mut child = 2 * i + 1;
            if child + 1 < n && self.less(child + 1, child) {
                child += 1; // the right child is the smaller one
            }
            if !self.less(child, i) {
                return;
            }
            self.a.swap(i, child);
            i = child;
        }
    }

    fn pop(&mut self) -> Option<i64> {
        if self.a.is_empty() {
            return None;
        }
        let last = self.a.len() - 1;
        self.a.swap(0, last); // answer to the end, last value to the root
        let top = self.a.pop();
        self.sift_down(0);
        top
    }

    fn build(items: &[i64]) -> Self {
        let mut h = MinHeap {
            a: items.to_vec(),
            compares: 0,
        };
        for i in (0..items.len() / 2).rev() {
            h.sift_down(i); // last parent first, root last
        }
        h
    }

    /// Index of the first item smaller than its parent, or None if this is a heap.
    fn broken_at(&self) -> Option<usize> {
        (1..self.a.len()).find(|&i| self.a[i] < self.a[(i - 1) / 2])
    }
}

/// Work done by three designs while one patient arrives and one leaves, `rounds` times.
fn triage(waiting: usize, rounds: usize) -> (usize, usize, usize) {
    let (mut scan, mut shifts) = (0, 0);
    let mut seed: i64 = 1;
    let mut plain: Vec<i64> = Vec::new();
    let mut ordered: Vec<i64> = Vec::new(); // most urgent last, so taking it is free
    let mut heap = MinHeap::default();
    for step in 0..waiting + rounds {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        let x = seed / 65536;
        plain.push(x);
        let at = ordered.partition_point(|&y| y > x); // find the slot by halving
        shifts += ordered.len() - at;
        ordered.insert(at, x);
        heap.push(x);
        if step >= waiting {
            scan += plain.len();
            let best = (0..plain.len()).min_by_key(|&i| plain[i]).unwrap();
            let best = plain.swap_remove(best);
            assert_eq!(Some(best), ordered.pop());
            assert_eq!(Some(best), heap.pop());
        }
    }
    (scan, shifts, heap.compares)
}

fn main() {
    let mut h = MinHeap::default();
    for x in [5, 3, 8, 1, 9, 2] {
        h.push(x);
        println!("push {x}: {:?}", h.a);
    }
    println!("broken at: {}", show(h.broken_at()));
    println!("pop {}: {:?}", h.pop().unwrap(), h.a);
    let rest: Vec<i64> = std::iter::from_fn(|| h.pop()).collect();
    println!("the rest: {rest:?}");

    let worst: Vec<i64> = (1..=15).rev().collect();
    let h = MinHeap::build(&worst);
    println!("built: {:?} broken at: {}", h.a, show(h.broken_at()));
    for n in [15, 1000, 100_000] {
        let worst: Vec<i64> = (1..=n).rev().collect();
        let mut pushed = MinHeap::default();
        for &x in &worst {
            pushed.push(x);
        }
        let built = MinHeap::build(&worst).compares;
        println!(
            "n = {n}: build {built} comparisons, pushes {}",
            pushed.compares
        );
    }

    let (scan, shifts, compares) = triage(1000, 10_000);
    println!("triage: scan {scan}, sorted list {shifts}, heap {compares}");
}

fn show(at: Option<usize>) -> String {
    at.map_or("None".to_string(), |i| i.to_string())
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"slices"
	"sort"
	"strings"
)

type MinHeap struct {
	a        []int
	compares int // so we can count the work
}

func (h *MinHeap) less(i, j int) bool {
	h.compares++
	return h.a[i] < h.a[j]
}

func (h *MinHeap) swap(i, j int) { h.a[i], h.a[j] = h.a[j], h.a[i] }

func (h *MinHeap) Push(x int) {
	h.a = append(h.a, x) // next free slot: the shape stays complete
	h.siftUp(len(h.a) - 1)
}

func (h *MinHeap) siftUp(i int) {
	for i > 0 {
		parent := (i - 1) / 2
		if !h.less(i, parent) {
			return
		}
		h.swap(i, parent)
		i = parent
	}
}

func (h *MinHeap) siftDown(i int) {
	n := len(h.a)
	for 2*i+1 < n { // while i has at least a left child
		child := 2*i + 1
		if child+1 < n && h.less(child+1, child) {
			child++ // the right child is the smaller one
		}
		if !h.less(child, i) {
			return
		}
		h.swap(i, child)
		i = child
	}
}

func (h *MinHeap) Pop() (top int, ok bool) {
	if len(h.a) == 0 {
		return 0, false
	}
	last := len(h.a) - 1
	h.swap(0, last) // answer to the end, last value to the root
	top, h.a = h.a[last], h.a[:last]
	h.siftDown(0)
	return top, true
}

func Build(items []int) *MinHeap {
	h := &MinHeap{a: slices.Clone(items)}
	for i := len(items)/2 - 1; i >= 0; i-- { // last parent first, root last
		h.siftDown(i)
	}
	return h
}

// brokenAt returns the index of the first item smaller than its parent, or
// "None" if this is a heap.
func (h *MinHeap) brokenAt() string {
	for i := 1; i < len(h.a); i++ {
		if h.a[i] < h.a[(i-1)/2] {
			return fmt.Sprint(i)
		}
	}
	return "None"
}

// triage counts the work of three designs while one patient arrives and one
// leaves, `rounds` times.
func triage(waiting, rounds int) (scan, shifts, compares int) {
	seed := 1
	var plain, ordered []int // ordered: most urgent last, so taking it is free
	heap := &MinHeap{}
	for step := range waiting + rounds {
		seed = (seed*1103515245 + 12345) % 2147483648
		x := seed / 65536
		plain = append(plain, x)
		at := sort.Search(len(ordered), func(i int) bool { return ordered[i] <= x })
		shifts += len(ordered) - at
		ordered = slices.Insert(ordered, at, x)
		heap.Push(x)
		if step >= waiting {
			scan += len(plain)
			best := slices.Index(plain, slices.Min(plain))
			plain = slices.Delete(plain, best, best+1)
			ordered = ordered[:len(ordered)-1]
			heap.Pop()
		}
	}
	return scan, shifts, heap.compares
}

func descending(n int) []int {
	out := make([]int, n)
	for i := range out {
		out[i] = n - i
	}
	return out
}

// list prints a slice as [1, 2, 3].
func list(a []int) string {
	return strings.ReplaceAll(fmt.Sprint(a), " ", ", ")
}

func main() {
	h := &MinHeap{}
	for _, x := range []int{5, 3, 8, 1, 9, 2} {
		h.Push(x)
		fmt.Printf("push %d: %s\n", x, list(h.a))
	}
	fmt.Println("broken at:", h.brokenAt())
	top, _ := h.Pop()
	fmt.Printf("pop %d: %s\n", top, list(h.a))
	var rest []int
	for x, ok := h.Pop(); ok; x, ok = h.Pop() {
		rest = append(rest, x)
	}
	fmt.Println("the rest:", list(rest))

	h = Build(descending(15))
	fmt.Println("built:", list(h.a), "broken at:", h.brokenAt())
	for _, n := range []int{15, 1000, 100_000} {
		worst := descending(n)
		pushed := &MinHeap{}
		for _, x := range worst {
			pushed.Push(x)
		}
		fmt.Printf("n = %d: build %d comparisons, pushes %d\n", n, Build(worst).compares, pushed.compares)
	}

	scan, shifts, compares := triage(1000, 10_000)
	fmt.Printf("triage: scan %d, sorted list %d, heap %d\n", scan, shifts, compares)
}
```

</div>
</div>

## In your standard library

In real code, use the heap your language ships. All three are the structure you just built, each with one surprise.

| | Python `heapq` | Rust `BinaryHeap` | Go `container/heap` |
| --- | --- | --- | --- |
| What it is | Functions that work on an ordinary list | A type that owns a `Vec` | Functions that drive a type you write |
| Order | Min-heap | **Max**-heap | Whatever your `Less` says |
| Push, pop | `heappush(a, x)`, `heappop(a)` | `h.push(x)`, `h.pop()` | `heap.Push(h, x)`, `heap.Pop(h)` |
| Look at the top | `a[0]` | `h.peek()` | `(*h)[0]` |
| Build in `O(n)` | `heapify(a)` | `BinaryHeap::from(vec)` | `heap.Init(h)` |
| Pop and push in one descent | `heapreplace`, `heappushpop` | assign through `h.peek_mut()` | change `(*h)[0]`, then `heap.Fix(h, 0)` |
| Change the item at index `i` | not offered | not offered | `heap.Fix(h, i)` |

The surprises, in order. Python compares whole tuples, so `(1, task_a)` and `(1, task_b)` compare the *tasks* when the priorities tie, and raise `TypeError` if tasks have no order. Rust's heap gives you the largest first, so wrap items in `Reverse` to get the smallest. Go asks you to write `Push` and `Pop` methods that work on the *end* of the slice, and then you must call `heap.Push(h, x)`, not `h.Push(x)`, which would skip the sifting.

**And if you need the largest first in Python?** Store the numbers with a minus in front. The largest number becomes the smallest one: push `-x`, and put the minus back when you take it out. With names attached, that is `(-priority, name)`. Since Python 3.14 there are also `heappush_max` and `heappop_max`, but the minus works everywhere, and you will meet it in other people's code.

This program deals with all of that. It also settles a question the heap leaves open: when two tasks have the same priority, which comes first? A heap makes no promise, so the program stores an arrival number after the priority and lets it break the tie.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq
from itertools import count

if __name__ == "__main__":
    order = count()  # 0, 1, 2, ...: breaks ties by arrival
    tasks: list[tuple[int, int, str]] = []
    for priority, name in [(2, "write report"), (1, "fix outage"), (2, "call Dana"), (3, "lunch")]:
        heapq.heappush(tasks, (priority, next(order), name))
    print("next up:", tasks[0][2])  # peek is just index 0
    while tasks:
        priority, _, name = heapq.heappop(tasks)
        print(priority, name)

    xs = [9, 4, 7, 1, 8, 2]
    heapq.heapify(xs)  # O(n), in place
    print("smallest:", xs[0], "largest two:", heapq.nlargest(2, xs))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn main() {
    let mut tasks = BinaryHeap::new(); // a MAX-heap, so wrap items in Reverse
    let list = [
        (2, "write report"),
        (1, "fix outage"),
        (2, "call Dana"),
        (3, "lunch"),
    ];
    for (order, (priority, name)) in list.into_iter().enumerate() {
        tasks.push(Reverse((priority, order, name))); // order breaks ties by arrival
    }
    println!("next up: {}", tasks.peek().unwrap().0 .2);
    while let Some(Reverse((priority, _, name))) = tasks.pop() {
        println!("{priority} {name}");
    }

    let xs = BinaryHeap::from(vec![9, 4, 7, 1, 8, 2]); // O(n)
    let sorted = xs.into_sorted_vec(); // ascending, reuses the heap's own memory
    println!(
        "smallest: {} largest two: {:?}",
        sorted[0],
        [sorted[5], sorted[4]]
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"container/heap"
	"fmt"
)

type Task struct {
	priority, order int
	name            string
}

// Five methods turn a slice into something container/heap can drive. Push and
// Pop work at the END of the slice; the package does the sifting.
type Queue []Task

func (q Queue) Len() int { return len(q) }
func (q Queue) Less(i, j int) bool {
	if q[i].priority != q[j].priority {
		return q[i].priority < q[j].priority
	}
	return q[i].order < q[j].order // ties go to the earlier arrival
}
func (q Queue) Swap(i, j int) { q[i], q[j] = q[j], q[i] }
func (q *Queue) Push(x any)   { *q = append(*q, x.(Task)) }
func (q *Queue) Pop() any {
	old := *q
	x := old[len(old)-1]
	*q = old[:len(old)-1]
	return x
}

type Ints []int

func (h Ints) Len() int           { return len(h) }
func (h Ints) Less(i, j int) bool { return h[i] < h[j] }
func (h Ints) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *Ints) Push(x any)        { *h = append(*h, x.(int)) }
func (h *Ints) Pop() any {
	old := *h
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

func main() {
	tasks := &Queue{}
	for i, t := range []Task{{2, 0, "write report"}, {1, 0, "fix outage"}, {2, 0, "call Dana"}, {3, 0, "lunch"}} {
		t.order = i
		heap.Push(tasks, t) // heap.Push, not tasks.Push
	}
	fmt.Println("next up:", (*tasks)[0].name)
	for tasks.Len() > 0 {
		t := heap.Pop(tasks).(Task)
		fmt.Println(t.priority, t.name)
	}

	xs := &Ints{9, 4, 7, 1, 8, 2}
	heap.Init(xs) // O(n), in place
	smallest := (*xs)[0]
	var sorted []int
	for xs.Len() > 0 {
		sorted = append(sorted, heap.Pop(xs).(int))
	}
	fmt.Printf("smallest: %d largest two: [%d, %d]\n", smallest, sorted[5], sorted[4])
}
```

</div>
</div>
{% endraw %}

```text
next up: fix outage
1 fix outage
2 write report
2 call Dana
3 lunch
smallest: 1 largest two: [9, 8]
```

"Write report" and "call Dana" are both priority 2, and they come out in the order they went in.

### Changing a priority

Real queues change their minds: a patient gets worse, a job is cancelled. There are two ways to handle it.

- **Leave the old entry and push a new one.** Give every entry a number of its own, and keep in a hash map which number is the valid one for each item. When an entry comes out of the heap with an old number, it is stale, so throw it away and pop again. (Do not compare the priorities instead. A job that goes from 2 to 3 and back to 2 has two entries that both look right, and it would run twice.) This is called **lazy deletion**. It needs no access to the inside of the heap, so it works with all three libraries, and it is what most implementations of [Dijkstra's algorithm](/algorithms/graph/dijkstra/) do. The cost is that stale entries take up space until they surface.
- **Track where each item is.** Keep a hash map from item to index and update it in `swap`. Then overwrite the priority and sift from that index. The heap stays small, and every swap now costs two map writes. In Go, `heap.Fix` and `heap.Remove` do the sifting for you if your `Swap` method keeps the indexes.

Start with the first. Move to the second when priorities change so often that stale entries outnumber live ones.

## Put it to work

A heap is the right idea when you catch yourself saying "the best one *so far*" or "whichever comes *next*". Here are the four shapes that sentence usually takes.

### The k largest of a stream

*Report the three slowest requests of the day. There are a billion of them, and they do not fit in memory.*

Keep only the current top three. Each new value has to beat **the weakest of the three**, so that is the one you need instantly, and "instantly give me the smallest" is a min-heap. Its root is the bar to clear. Most values fail that one comparison and are gone.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq
from collections.abc import Iterable


def top_k(stream: Iterable[int], k: int) -> list[int]:
    best: list[int] = []  # a min-heap of the k largest so far
    for x in stream:
        if len(best) < k:
            heapq.heappush(best, x)
        elif x > best[0]:  # beats the weakest of the current top k
            heapq.heapreplace(best, x)
    return sorted(best, reverse=True)


if __name__ == "__main__":
    latencies = [12, 340, 8, 95, 1210, 33, 560, 7, 870, 41]
    print(top_k(latencies, 3))  # [1210, 870, 560]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn top_k(stream: impl IntoIterator<Item = u32>, k: usize) -> Vec<u32> {
    let mut best = BinaryHeap::new(); // a min-heap of the k largest so far
    for x in stream {
        if best.len() < k {
            best.push(Reverse(x));
        } else if let Some(mut weakest) = best.peek_mut() {
            if x > weakest.0 {
                *weakest = Reverse(x); // sifts down when `weakest` goes out of scope
            }
        }
    }
    best.into_sorted_vec()
        .into_iter()
        .map(|Reverse(x)| x)
        .collect()
}

fn main() {
    let latencies = [12, 340, 8, 95, 1210, 33, 560, 7, 870, 41];
    println!("{:?}", top_k(latencies, 3)); // [1210, 870, 560]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"container/heap"
	"fmt"
	"slices"
)

type Ints []int

func (h Ints) Len() int           { return len(h) }
func (h Ints) Less(i, j int) bool { return h[i] < h[j] }
func (h Ints) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *Ints) Push(x any)        { *h = append(*h, x.(int)) }
func (h *Ints) Pop() any {
	old := *h
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

func topK(stream []int, k int) []int {
	best := Ints{} // a min-heap of the k largest so far
	for _, x := range stream {
		if len(best) < k {
			heap.Push(&best, x)
		} else if x > best[0] { // beats the weakest of the current top k
			best[0] = x
			heap.Fix(&best, 0)
		}
	}
	slices.Sort(best)
	slices.Reverse(best)
	return best
}

func main() {
	latencies := []int{12, 340, 8, 95, 1210, 33, 560, 7, 870, 41}
	fmt.Println(topK(latencies, 3)) // [1210 870 560]
}
```

</div>
</div>

Each value costs one comparison, plus one `O(log k)` descent if it gets in. The memory is `k` items whether the stream is a thousand long or a billion. Sorting everything would need all of it in memory and `O(n log n)` time.

### Merging sorted files

*Eight servers each wrote a log, sorted by time. Produce one log, sorted by time.*

The next line of the output must be the first unread line of one of the files, because everything behind those lines is later. So you need the smallest of eight candidates, again and again, and each time one is used its file supplies a replacement. The heap holds one entry per file, not one per line.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq


def merge(runs: list[list[int]]) -> list[int]:
    # One entry per run: (its next value, which run, position in that run).
    heads = [(run[0], r, 0) for r, run in enumerate(runs) if run]
    heapq.heapify(heads)
    out = []
    while heads:
        value, r, i = heads[0]
        out.append(value)
        if i + 1 < len(runs[r]):
            heapq.heapreplace(heads, (runs[r][i + 1], r, i + 1))  # same run moves up one
        else:
            heapq.heappop(heads)  # this run is used up
    return out


if __name__ == "__main__":
    print(merge([[1, 7, 12], [3, 4, 20, 21], [], [2, 9]]))
    # [1, 2, 3, 4, 7, 9, 12, 20, 21]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn merge(runs: Vec<Vec<i32>>) -> Vec<i32> {
    let mut rest: Vec<_> = runs.into_iter().map(|run| run.into_iter()).collect();
    // One entry per run: (its next value, which run).
    let mut heads: BinaryHeap<_> = rest
        .iter_mut()
        .enumerate()
        .filter_map(|(r, run)| run.next().map(|v| Reverse((v, r))))
        .collect();
    let mut out = Vec::new();
    while let Some(Reverse((value, r))) = heads.pop() {
        out.push(value);
        if let Some(next) = rest[r].next() {
            heads.push(Reverse((next, r))); // the same run moves up one
        }
    }
    out
}

fn main() {
    let runs = vec![vec![1, 7, 12], vec![3, 4, 20, 21], vec![], vec![2, 9]];
    println!("{:?}", merge(runs)); // [1, 2, 3, 4, 7, 9, 12, 20, 21]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"container/heap"
	"fmt"
)

// Heads holds the unread part of each run, ordered by its first value.
type Heads [][]int

func (h Heads) Len() int           { return len(h) }
func (h Heads) Less(i, j int) bool { return h[i][0] < h[j][0] }
func (h Heads) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *Heads) Push(x any)        { *h = append(*h, x.([]int)) }
func (h *Heads) Pop() any {
	old := *h
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

func merge(runs [][]int) []int {
	heads := Heads{}
	for _, run := range runs {
		if len(run) > 0 {
			heads = append(heads, run)
		}
	}
	heap.Init(&heads)
	var out []int
	for len(heads) > 0 {
		out = append(out, heads[0][0])
		heads[0] = heads[0][1:] // the same run moves up one
		if len(heads[0]) == 0 {
			heap.Pop(&heads) // this run is used up
		} else {
			heap.Fix(&heads, 0)
		}
	}
	return out
}

func main() {
	fmt.Println(merge([][]int{
		{1, 7, 12},
		{3, 4, 20, 21},
		{},
		{2, 9},
	})) // [1 2 3 4 7 9 12 20 21]
}
```

</div>
</div>

For `n` lines in `k` files that is `O(n log k)` time and `O(k)` memory. This is how a database sorts a table that is bigger than its memory: sort chunks that fit, write each to disk, then merge them. Python has it ready-made as `heapq.merge`.

### A running median

*After every request, report the median latency so far.*

A median needs a value in the middle, which looks like exactly the thing a heap cannot give. Cut the values into a smaller half and a larger half, though, and the median sits at the border: it is the **largest of the small half** or the **smallest of the large half**. Those are two root lookups, on two heaps standing back to back.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq


class RunningMedian:
    def __init__(self) -> None:
        self.low: list[int] = []  # the smaller half, as a max-heap (values negated)
        self.high: list[int] = []  # the larger half, as a min-heap

    def add(self, x: int) -> None:
        largest = -heapq.heappushpop(self.low, -x)  # x goes in, and the largest comes out
        heapq.heappush(self.high, largest)
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def median(self) -> float:
        if len(self.low) > len(self.high):
            return float(-self.low[0])
        return (-self.low[0] + self.high[0]) / 2


if __name__ == "__main__":
    m = RunningMedian()
    for x in [120, 95, 400, 101, 99]:
        m.add(x)
        print(f"after {x}: median {m.median():.1f}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::BinaryHeap;

#[derive(Default)]
struct RunningMedian {
    low: BinaryHeap<i64>,           // the smaller half, a max-heap
    high: BinaryHeap<Reverse<i64>>, // the larger half, a min-heap
}

impl RunningMedian {
    fn add(&mut self, x: i64) {
        // Pass x through `low`, so the value that moves to `high` is low's largest.
        self.low.push(x);
        self.high.push(Reverse(self.low.pop().unwrap()));
        if self.high.len() > self.low.len() {
            self.low.push(self.high.pop().unwrap().0);
        }
    }

    fn median(&self) -> f64 {
        let low = *self.low.peek().expect("no values yet") as f64;
        if self.low.len() > self.high.len() {
            return low;
        }
        (low + self.high.peek().unwrap().0 as f64) / 2.0
    }
}

fn main() {
    let mut m = RunningMedian::default();
    for x in [120, 95, 400, 101, 99] {
        m.add(x);
        println!("after {x}: median {:.1}", m.median());
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"container/heap"
	"fmt"
)

type Ints []int

func (h Ints) Len() int           { return len(h) }
func (h Ints) Less(i, j int) bool { return h[i] < h[j] }
func (h Ints) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *Ints) Push(x any)        { *h = append(*h, x.(int)) }
func (h *Ints) Pop() any {
	old := *h
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

type RunningMedian struct {
	low  Ints // the smaller half, as a max-heap (values negated)
	high Ints // the larger half, as a min-heap
}

func (m *RunningMedian) Add(x int) {
	// Pass x through low, so the value that moves to high is low's largest.
	heap.Push(&m.low, -x)
	heap.Push(&m.high, -heap.Pop(&m.low).(int))
	if len(m.high) > len(m.low) {
		heap.Push(&m.low, -heap.Pop(&m.high).(int))
	}
}

func (m *RunningMedian) Median() float64 {
	if len(m.low) > len(m.high) {
		return float64(-m.low[0])
	}
	return float64(-m.low[0]+m.high[0]) / 2
}

func main() {
	m := &RunningMedian{}
	for _, x := range []int{120, 95, 400, 101, 99} {
		m.Add(x)
		fmt.Printf("after %d: median %.1f\n", x, m.Median())
	}
}
```

</div>
</div>

```text
after 120: median 120.0
after 95: median 107.5
after 400: median 120.0
after 101: median 110.5
after 99: median 101.0
```

Passing every newcomer through `low` on its way to `high` looks wasteful, and it removes a whole set of `if` statements: whatever lands in `high` was the largest of the small half, so the border stays correct without comparing against it by hand.

### Jobs that come back

*A server must check its disk every 5 seconds, clear a cache every 8, and send a report every 15. How long may it sleep, and what is due when it wakes up?*

The next thing to happen is the job with the earliest time, so keep the jobs in a heap, sorted by when they are due. Two things are different from the problems above.

**The best item may not be allowed to go yet.** So look at the root before you take it. If the earliest job is not due, then no job is, and the root tells you exactly how long you can sleep.

**What comes out goes back in, changed.** After its turn, a job returns with a later time. The heap never gets empty, and it never grows.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq


class Timers:
    def __init__(self) -> None:
        self.queue: list[tuple[int, str, int]] = []  # (due at, name, every so many seconds)

    def every(self, seconds: int, name: str) -> None:
        heapq.heappush(self.queue, (seconds, name, seconds))

    def due(self, now: int) -> list[str]:
        """The jobs whose time has come. Each goes back in for its next turn."""
        names = []
        while self.queue[0][0] <= now:  # only look: a job that is not due stays inside
            when, name, seconds = self.queue[0]
            names.append(name)
            heapq.heapreplace(self.queue, (when + seconds, name, seconds))
        return names

    def pause(self, now: int) -> int:
        return self.queue[0][0] - now  # nobody else is due before the root


if __name__ == "__main__":
    timers = Timers()
    for seconds, name in [(8, "clear cache"), (5, "check disk"), (15, "send report")]:
        timers.every(seconds, name)
    clock = 0
    while clock < 20:
        names = timers.due(clock)
        sleep = timers.pause(clock)
        print(f"at {clock}: {', '.join(names) or 'nothing'}, then sleep {sleep}")
        clock += sleep
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::BinaryHeap;

#[derive(Default)]
struct Timers {
    queue: BinaryHeap<Reverse<(u32, &'static str, u32)>>, // (due at, name, every so many seconds)
}

impl Timers {
    fn every(&mut self, seconds: u32, name: &'static str) {
        self.queue.push(Reverse((seconds, name, seconds)));
    }

    /// The jobs whose time has come. Each goes back in for its next turn.
    fn due(&mut self, now: u32) -> Vec<&'static str> {
        let mut names = Vec::new();
        // only look: a job that is not due stays inside
        while let Some(mut root) = self.queue.peek_mut().filter(|root| root.0 .0 <= now) {
            let (when, name, seconds) = root.0;
            names.push(name);
            *root = Reverse((when + seconds, name, seconds));
        }
        names
    }

    fn pause(&self, now: u32) -> u32 {
        self.queue.peek().unwrap().0 .0 - now // nobody else is due before the root
    }
}

fn main() {
    let mut timers = Timers::default();
    for (seconds, name) in [(8, "clear cache"), (5, "check disk"), (15, "send report")] {
        timers.every(seconds, name);
    }
    let mut clock = 0;
    while clock < 20 {
        let names = timers.due(clock);
        let sleep = timers.pause(clock);
        let list = if names.is_empty() {
            "nothing".to_string()
        } else {
            names.join(", ")
        };
        println!("at {clock}: {list}, then sleep {sleep}");
        clock += sleep;
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"container/heap"
	"fmt"
	"strings"
)

type job struct {
	due   int
	name  string
	every int // seconds
}

type queue []job

func (q queue) Len() int { return len(q) }
func (q queue) Less(i, j int) bool {
	return q[i].due < q[j].due || q[i].due == q[j].due && q[i].name < q[j].name
}
func (q queue) Swap(i, j int) { q[i], q[j] = q[j], q[i] }
func (q *queue) Push(x any)   { *q = append(*q, x.(job)) }
func (q *queue) Pop() any {
	last := (*q)[len(*q)-1]
	*q = (*q)[:len(*q)-1]
	return last
}

// dueAt returns the jobs whose time has come. Each goes back in for its next turn.
func (q queue) dueAt(now int) (names []string) {
	for q[0].due <= now { // only look: a job that is not due stays inside
		names = append(names, q[0].name)
		q[0].due += q[0].every
		heap.Fix(&q, 0)
	}
	return names
}

// pause: nobody else is due before the root.
func (q queue) pause(now int) int { return q[0].due - now }

func main() {
	q := &queue{}
	for _, j := range []job{{8, "clear cache", 8}, {5, "check disk", 5}, {15, "send report", 15}} {
		heap.Push(q, j)
	}
	for clock := 0; clock < 20; clock += q.pause(clock) {
		names := q.dueAt(clock)
		if len(names) == 0 {
			names = []string{"nothing"}
		}
		fmt.Printf("at %d: %s, then sleep %d\n", clock, strings.Join(names, ", "), q.pause(clock))
	}
}
```

</div>
</div>
{% endraw %}

```text
at 0: nothing, then sleep 5
at 5: check disk, then sleep 3
at 8: clear cache, then sleep 2
at 10: check disk, then sleep 5
at 15: check disk, send report, then sleep 1
at 16: clear cache, then sleep 4
```

This is how the timers in operating systems and web servers work. Whenever the result of a step is a new candidate, the same shape is there: take out, change, put back. [Changing Your Mind Cheaply](/algorithms/greedy/heaps-and-regret/) glues planks together like that, always the two shortest, and the glued one goes back into the heap.

## Where it is used

- **Timers.** "What is the next thing due?" is the question of an event loop. Python's `asyncio` keeps its scheduled callbacks in a `heapq`, libuv (under Node.js) keeps its timers in a binary heap, and Go's runtime keeps them in a heap with four children per node instead of two.
- **Shortest paths.** [Dijkstra's algorithm](/algorithms/graph/dijkstra/) and [A\*](/ai/search/a-star/) repeatedly ask for the closest unexplored place. The heap is what makes them fast on a road network with millions of junctions.
- **Storage engines.** RocksDB and similar databases keep data in many sorted files and read them through a merging iterator with a heap of file cursors, exactly the second worked problem.
- **Search engines.** Finding the ten best of a million matching documents is the first worked problem. Lucene collects its top hits in a bounded priority queue.
- **Compression.** Huffman coding builds its tree by repeatedly joining the two least common symbols, which is two pops and a push.
- **Sorting with a guarantee.** Heap sort is a build followed by `n` pops, in place and never worse than `O(n log n)`. The unstable sorts in Rust and Go fall back to it when quicksort meets an unlucky input.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- You need the smallest or the largest again and again, and items keep arriving in between.
- You want the top `k` of something too large to sort or to store.
- You are combining several sorted sources into one.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- You need it once. Scan the list: `O(n)`, no structure at all.
- Everything arrives before anything is taken. Sort it.
- You also need to look items up by key, or walk them in order.

</div>
</div>

A quick test: write down what your loop does. If it is "add one" and "take the best", it is a heap. If the words "find", "is it in there" or "in order" appear, it is something else.

## Drawbacks

- **One question only.** A min-heap knows its minimum. Its maximum is somewhere in the bottom half, and finding it means reading that half.
- **Large heaps are slower than the comparison count suggests.** A descent jumps from index `i` to `2i`, so in a big array nearly every row is a different part of memory. Popping one item from Rust's `BinaryHeap` and pushing another took 30 ns with 1,000 items on the machine used for this page, and 513 ns with 10 million: 17 times longer for a path 2.3 times as long. Heaps with four or eight children per node are shallower and exist for this reason.
- **Not stable.** Items with equal priority come out in any order unless you store a tie-breaker.
- **Awkward to update.** Changing or cancelling an item needs lazy deletion or an index map, and both are extra code to get right.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| You need the smallest *and* the largest, or items in order | [Balanced search tree](/data-structures/trees/red-black-tree/) | Every operation is `O(log n)` and everything is in order. Slower than a heap at the heap's own job. |
| Priorities are small whole numbers | One list per priority | Push and pop are `O(1)`. |
| Huge numbers of timers, most of them cancelled before they fire | Timing wheel | `O(1)` to add and to cancel. Kafka and the Linux kernel use one for timeouts. |
| The `k`-th smallest, once, with everything in memory | Quickselect | `O(n)` on average, with no structure to build. |
| First come, first served | [Ring buffer](/data-structures/lists/linked-list/circular-ring-buffer/) | If arrival order is the priority, a queue already has it. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "always the cheapest one that is waiting" | Take the best, add new ones, take the best again. |
| "the ten best of a million" | Keep ten, and throw out the worst of them. |
| "several sorted lists become one" | The best of all the first ones, again and again. |
| "the middle value so far" | Two heaps, one for each half. |

**Change one sentence.** "Print the five cheapest offers." They are all there, and you ask once. Sort them, or use [quickselect](/algorithms/searching/quicksort/). "Take the cheapest offer, *again and again*, while new ones come in." That is a heap.

**The question that decides.** Do I only ever look at *one end*? As soon as you ask for anything else, a heap knows nothing.

**You have met this before.** The middle of a stream returns in the exercises of [Fenwick Tree](/data-structures/trees/fenwick-tree/). Ask yourself there which of the two ways also works when values are *taken out* again.

## Check yourself

<details class="check">
<summary>Is <code>[2, 5, 3, 9, 4, 6]</code> a min-heap? If not, which pair is wrong?</summary>
<p>No. Index 4 holds 4, and its parent, index (4 − 1) / 2 = 1, holds 5. Every other pair is fine. One sift up from index 4 repairs it: <code>[2, 4, 3, 9, 5, 6]</code>.</p>
</details>

<details class="check">
<summary>Push 0 onto <code>[1, 3, 2, 5, 9, 8]</code>. What does the array look like afterwards?</summary>
<p>0 goes to index 6. Its parent is index 2, holding 2, so they swap. Its next parent is index 0, holding 1, so they swap again. The result is <code>[0, 3, 1, 5, 9, 8, 2]</code>.</p>
</details>

<details class="check">
<summary>Why does pop move the last item to the root, when that item almost always sinks straight back down?</summary>
<p>Because it is the only item that can leave its place without opening a gap. Promoting the smaller child each time does fewer comparisons and ends with a hole in the middle of the bottom row, and then the index arithmetic no longer describes the tree.</p>
</details>

<details class="check">
<summary>In a min-heap of 1,000 different values, where can the largest one be?</summary>
<p>In any slot without children, because a parent is never larger than its child. Those are indexes 500 to 999, so finding it means reading 500 values.</p>
</details>

<details class="check">
<summary>You keep the 100 cheapest offers from a long stream. Min-heap or max-heap, and what does its root mean?</summary>
<p>A max-heap of size 100. The root is the most expensive of the offers you are keeping, which is the one a new offer has to beat and the one it replaces.</p>
</details>

## Practice

Try each one before opening the hint. The expected results are in brackets. The first three are warm-ups, and the last two are the kind of question a design review asks.

1. **Heap sort.** Sort an array in place, with no second array. *Use your own `sift_down`.* (`5 2 9 1 7 3 2` becomes `1 2 2 3 5 7 9`)
2. **Last stone.** You have stones of given weights. Repeatedly smash the two heaviest together: equal stones vanish, otherwise a stone of the difference remains. What is left at the end? (2 7 4 1 8 1 leave a stone of 1, and 3 3 leave nothing)
3. **One long rope.** You have several ropes and want to tie them into one. Tying two together costs as many cents as the two are long together. How cheap can it get? (5 5 5 5 cost 40. Whoever sorts once and then always ties the next one on pays 45. And 4 3 2 6 cost 29.)
4. **Nearly sorted log.** Every line of a log is at most 50 places away from where it belongs. Sort it while holding only 51 lines in memory. (Take the numbers 0 to 9,999, and turn round every block of 51.)
5. **Cancellable jobs.** Extend the task queue with `cancel(name)` and `reschedule(name, priority)`, both at most `O(log n)`. (Add mail with 2, backup with 1, report with 3 and scan with 4. Cancel backup, set report to 1, set mail to 5 and back to 2. The order is report, mail, scan, and mail comes only once.)
6. **Fair scheduler.** A thousand customers each have their own queue of jobs, with their own priorities. Always run the job of whichever customer has used the least computer time so far. (A has two jobs of 5 minutes, and B has four of 2 minutes. If A goes first, the order is A B B B A B.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Build a <em>max</em>-heap in the array. Swap the root with the last item, treat the array as one shorter, sift the new root down, and repeat. The sorted part grows from the back.</p>
<p><strong>2.</strong> A max-heap (in Python, numbers with a minus), two pops and at most one push per round.</p>
<p><strong>3.</strong> Which rope is paid for most often? One that was tied early, since it is part of every later rope. So always tie the two shortest. The new rope goes back to the others, and it may be longer than some of them.</p>
<p><strong>4.</strong> The first line of the answer is among the first 51 you read. Push 51, then alternate one pop with one push.</p>
<p><strong>5.</strong> Lazy deletion. A map from name to its current entry number; an entry that comes out with an old number is skipped. Rebuild the heap from the live entries when more than half of it is stale, so that it cannot grow without limit.</p>
<p><strong>6.</strong> A heap of customers keyed by time used, each holding a heap of its own jobs. After running a job, the customer's key only grows, so one sift down from the root puts them in their new place.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
import heapq


# the LARGER child moves up
def sift_down(a: list[int], i: int, n: int) -> None:
    while 2 * i + 1 < n:
        child = 2 * i + 1
        if child + 1 < n and a[child + 1] > a[child]:
            child += 1
        if a[child] <= a[i]:
            return
        a[i], a[child] = a[child], a[i]
        i = child


def heap_sort(a: list[int]) -> None:  # 1. the sorted part grows from the back
    for i in range(len(a) // 2 - 1, -1, -1):
        sift_down(a, i, len(a))
    for end in range(len(a) - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        sift_down(a, 0, end)


def last_stone(stones: list[int]) -> int:  # 2. a minus turns the order round
    heap = [-stone for stone in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        rest = heapq.heappop(heap) - heapq.heappop(heap)
        if rest != 0:
            heapq.heappush(heap, rest)
    return -heap[0] if heap else 0


def one_rope(ropes: list[int]) -> int:  # 3. always the two shortest
    heap, cost = list(ropes), 0
    heapq.heapify(heap)
    while len(heap) > 1:
        rope = heapq.heappop(heap) + heapq.heappop(heap)
        cost += rope
        heapq.heappush(heap, rope)
    return cost


def sort_nearly(lines: list[int], away: int) -> list[int]:  # 4. one in, one out
    heap, out = [], []
    for line in lines:
        heapq.heappush(heap, line)
        if len(heap) > away:
            out.append(heapq.heappop(heap))
    while heap:
        out.append(heapq.heappop(heap))
    return out


class Jobs:  # 5. what counts is the entry number
    def __init__(self) -> None:
        self.heap: list[tuple[int, int, str]] = []  # (priority, number, name)
        # name -> the number of its only valid entry
        self.valid: dict[str, int] = {}
        self.next_number = 0

    def set(self, name: str, priority: int) -> None:  # "add" and "reschedule"
        self.valid[name] = self.next_number
        heapq.heappush(self.heap, (priority, self.next_number, name))
        self.next_number += 1
        self.tidy()

    def cancel(self, name: str) -> None:
        self.valid.pop(name, None)  # its entry stays, and is out of date now
        self.tidy()

    def tidy(self) -> None:
        if len(self.heap) > 2 * len(self.valid) + 10:
            self.heap = [e for e in self.heap if self.valid.get(e[2]) == e[1]]
            heapq.heapify(self.heap)

    def pop(self) -> str | None:
        while self.heap:
            _, number, name = heapq.heappop(self.heap)
            if self.valid.get(name) == number:
                del self.valid[name]
                return name
        return None


# 6. a heap of heaps
def fair(customers: dict[str, list[tuple[int, int]]]) -> str:
    """The jobs are pairs of (priority, minutes)."""
    for jobs in customers.values():
        heapq.heapify(jobs)
    heap = [(0, name) for name in customers]  # (minutes used, customer)
    heapq.heapify(heap)
    order = []
    while heap:
        used, name = heap[0]
        _, minutes = heapq.heappop(customers[name])
        order.append(name)
        if customers[name]:
            heapq.heapreplace(heap, (used + minutes, name))  # one sift down
        else:
            heapq.heappop(heap)
    return " ".join(order)


if __name__ == "__main__":
    numbers = [5, 2, 9, 1, 7, 3, 2]
    heap_sort(numbers)
    print(*numbers)
    print(last_stone([2, 7, 4, 1, 8, 1]), last_stone([3, 3]))
    print(one_rope([5, 5, 5, 5]), one_rope([4, 3, 2, 6]))
    log = [i // 51 * 51 + 50 - i % 51 for i in range(9996)]
    print(log[:3], sort_nearly(log, 50) == sorted(log))
    jobs = Jobs()
    names = ["backup", "mail", "report", "scan"]
    for priority, name in enumerate(names, start=1):
        jobs.set(name, priority)
    jobs.cancel("backup")
    jobs.set("report", 1)
    jobs.set("mail", 5)
    jobs.set("mail", 2)
    print([jobs.pop() for _ in range(4)])
    print(fair({"A": [(1, 5), (2, 5)], "B": [(3, 2), (1, 2), (1, 2), (2, 2)]}))
```

In exercise 3, sorting once is not enough, because each knot makes a new rope that has to find its place among the others. “Take the two smallest, and put something back” is the sentence that calls for a heap.

</details>
