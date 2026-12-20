---
title: Heap
description: A tree squeezed into an array that always hands you the smallest (or largest) item in constant time, and accepts new items in logarithmic time.
level: Intermediate
time: 18 min
prereqs:
  - /data-structures/trees/binary-tree/
next:
  - /algorithms/graph/dijkstra/
  - /data-structures/trees/segment-tree/
  - /data-structures/trees/binary-search-tree/
---

## The problem

Imagine you run the emergency room triage desk. Patients arrive all day, each with a severity score. Whenever a doctor frees up, you need the most urgent patient, right now. New patients keep arriving while you work.

You could keep everyone in a plain list and scan it each time a doctor is free. That is `O(n)` per lookup, and with hundreds of patients it adds up. You could keep the list fully sorted, but then every arrival costs `O(n)` to slide into place.

What you actually need is narrower than "sorted": you only ever ask for **the single most urgent item**. A heap is the structure built for exactly that question. It answers it in `O(1)`, and keeps itself ready for the next question in `O(log n)`.

## Building the idea

### Step 1: Relax "sorted" to "parent beats child"

A sorted list promises that every item is in order relative to every other item. That is far more than we need. A heap makes a much weaker promise, called the **heap property**:

> Every parent is smaller than or equal to its children.

That is a *min-heap*. Flip the comparison and you get a *max-heap*. Nothing is promised about siblings or cousins. The left child might be bigger than the right one, and a node deep on the left might be smaller than a node high on the right.

Follow the property up from any node and the values only get smaller, so the root must be the smallest value in the whole tree. That is the entire trick: a weak, local rule produces one strong global fact.

### Step 2: Keep the tree perfectly packed

The second rule is about shape. A heap is a **complete** binary tree: every level is full except possibly the last, and the last level fills from left to right with no gaps.

That rule looks cosmetic, but it buys two things:

- The height is always about `log2(n)`. A heap of a million items is only 20 levels deep, so any walk from the root to a leaf is short.
- The tree can live in a plain array with no pointers at all.

### Step 3: Store the tree in an array

Number the nodes level by level, left to right, starting at 0. Because there are no gaps, a node's position tells you where its relatives are:

| To find | Index |
| --- | --- |
| Left child of `i` | `2i + 1` |
| Right child of `i` | `2i + 2` |
| Parent of `i` | `(i - 1) / 2`, rounded down |

So "the tree" is just arithmetic on indexes. There are no node objects, no pointers, and the items sit next to each other in memory, which CPUs love.

### Step 4: Repair locally after each change

Every change breaks the rules in exactly one place, and we fix it by walking a single path.

- **Push**: put the new item in the next free slot (the end of the array) so the shape stays complete. It may be smaller than its parent, so swap it upward until it isn't. This is called *sift up* or *bubble up*.
- **Pop**: the answer is the root. Move the last item into the root's slot so the shape stays complete. It is probably too big for the top, so swap it downward with its smaller child until both children are bigger. This is *sift down*.

Each repair touches at most one node per level, so both cost `O(log n)`.

## Try it yourself

Push a few values and watch the new item climb. Then pop and watch the replacement sink. The array underneath is what actually lives in memory; the tree is just a way of reading it.

{% include viz.html type="heap" %}

Things worth trying:

1. Push a value smaller than everything in the heap. It climbs all the way to the root, and it never takes more swaps than the tree has levels.
2. Pop several times in a row. The values come out in sorted order. That is heap sort in a nutshell.
3. Use **Build heap** on a list in a bad order, such as `9, 8, 7, 6, 5, 4, 3, 2, 1`. Notice that the leaves never move and most work happens near the bottom.

## Operations and their cost

| Operation | Time | Why |
| --- | --- | --- |
| Peek at min | `O(1)` | It is always `a[0]`. |
| Push | `O(log n)` | Sift up walks at most one path from leaf to root. |
| Pop min | `O(log n)` | Sift down walks at most one path from root to leaf. |
| Build from `n` items | `O(n)` | Sift down from the last parent backward. Most nodes are near the bottom and travel a short distance. |
| Search for an arbitrary value | `O(n)` | The heap property says nothing about where a value lives, so you may have to look everywhere. |
| Remove or update an arbitrary item | `O(log n)` once found | Needs its index, so you usually keep a side map from item to index. |

Space is `O(n)` for the array, with no per-node overhead.

<div class="callout" markdown="1">
**Why is building a heap `O(n)` and not `O(n log n)`?**
Half the nodes are leaves and do no work. A quarter are one level up and move at most one step. An eighth move at most two steps, and so on. The sum `n/4·1 + n/8·2 + n/16·3 + …` converges to less than `n`. Pushing items one at a time would cost `O(n log n)`, so prefer the bulk build when you have all the data up front.
</div>

## Implementation

Every mainstream language ships a heap, and you should use it. Writing one yourself is still worth doing once, because the index math is where the bugs live. The versions below implement the same min-heap so you can compare them side by side, and each ends with the standard-library equivalent.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq


class MinHeap:
    """A min-heap stored in a Python list."""

    def __init__(self, items=None):
        self.a = list(items or [])
        # Build in O(n): sift down every parent, last one first.
        for i in range(len(self.a) // 2 - 1, -1, -1):
            self._sift_down(i)

    def __len__(self):
        return len(self.a)

    def peek(self):
        if not self.a:
            raise IndexError("peek from empty heap")
        return self.a[0]

    def push(self, x):
        self.a.append(x)
        self._sift_up(len(self.a) - 1)

    def pop(self):
        if not self.a:
            raise IndexError("pop from empty heap")
        top = self.a[0]
        last = self.a.pop()
        if self.a:
            self.a[0] = last
            self._sift_down(0)
        return top

    def _sift_up(self, i):
        a = self.a
        while i > 0:
            parent = (i - 1) // 2
            if a[i] >= a[parent]:
                break
            a[i], a[parent] = a[parent], a[i]
            i = parent

    def _sift_down(self, i):
        a, n = self.a, len(self.a)
        while True:
            smallest = i
            for child in (2 * i + 1, 2 * i + 2):
                if child < n and a[child] < a[smallest]:
                    smallest = child
            if smallest == i:
                return
            a[i], a[smallest] = a[smallest], a[i]
            i = smallest


if __name__ == "__main__":
    h = MinHeap([9, 4, 7, 1, 8, 2])
    h.push(3)
    print([h.pop() for _ in range(len(h))])  # [1, 2, 3, 4, 7, 8, 9]

    # In real code, use heapq. It works on a plain list.
    tasks = []
    heapq.heappush(tasks, (2, "write report"))
    heapq.heappush(tasks, (1, "fix outage"))
    heapq.heappush(tasks, (3, "lunch"))
    print(heapq.heappop(tasks))  # (1, 'fix outage')
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::BinaryHeap;

/// A min-heap stored in a Vec.
struct MinHeap<T: Ord> {
    a: Vec<T>,
}

impl<T: Ord> MinHeap<T> {
    fn from_vec(a: Vec<T>) -> Self {
        let mut h = MinHeap { a };
        // Build in O(n): sift down every parent, last one first.
        for i in (0..h.a.len() / 2).rev() {
            h.sift_down(i);
        }
        h
    }

    fn len(&self) -> usize {
        self.a.len()
    }

    fn peek(&self) -> Option<&T> {
        self.a.first()
    }

    fn push(&mut self, x: T) {
        self.a.push(x);
        self.sift_up(self.a.len() - 1);
    }

    fn pop(&mut self) -> Option<T> {
        if self.a.is_empty() {
            return None;
        }
        let last = self.a.len() - 1;
        self.a.swap(0, last);
        let top = self.a.pop();
        if !self.a.is_empty() {
            self.sift_down(0);
        }
        top
    }

    fn sift_up(&mut self, mut i: usize) {
        while i > 0 {
            let parent = (i - 1) / 2;
            if self.a[i] >= self.a[parent] {
                break;
            }
            self.a.swap(i, parent);
            i = parent;
        }
    }

    fn sift_down(&mut self, mut i: usize) {
        let n = self.a.len();
        loop {
            let mut smallest = i;
            for child in [2 * i + 1, 2 * i + 2] {
                if child < n && self.a[child] < self.a[smallest] {
                    smallest = child;
                }
            }
            if smallest == i {
                return;
            }
            self.a.swap(i, smallest);
            i = smallest;
        }
    }
}

fn main() {
    let mut h = MinHeap::from_vec(vec![9, 4, 7, 1, 8, 2]);
    h.push(3);
    println!("peek = {:?}", h.peek());
    let mut out = Vec::new();
    while h.len() > 0 {
        out.push(h.pop().unwrap());
    }
    println!("{:?}", out); // [1, 2, 3, 4, 7, 8, 9]

    // In real code, use BinaryHeap. It is a max-heap, so wrap items in
    // Reverse to get min-heap behavior.
    let mut tasks = BinaryHeap::new();
    tasks.push(Reverse((2, "write report")));
    tasks.push(Reverse((1, "fix outage")));
    tasks.push(Reverse((3, "lunch")));
    if let Some(Reverse(task)) = tasks.pop() {
        println!("{:?}", task); // (1, "fix outage")
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"cmp"
	"container/heap"
	"fmt"
)

// MinHeap is a min-heap stored in a slice.
type MinHeap[T cmp.Ordered] struct {
	a []T
}

func NewMinHeap[T cmp.Ordered](items []T) *MinHeap[T] {
	h := &MinHeap[T]{a: append([]T(nil), items...)}
	// Build in O(n): sift down every parent, last one first.
	for i := len(h.a)/2 - 1; i >= 0; i-- {
		h.siftDown(i)
	}
	return h
}

func (h *MinHeap[T]) Len() int { return len(h.a) }

func (h *MinHeap[T]) Push(x T) {
	h.a = append(h.a, x)
	h.siftUp(len(h.a) - 1)
}

func (h *MinHeap[T]) Pop() (T, bool) {
	var zero T
	if len(h.a) == 0 {
		return zero, false
	}
	top := h.a[0]
	last := len(h.a) - 1
	h.a[0] = h.a[last]
	h.a = h.a[:last]
	if len(h.a) > 0 {
		h.siftDown(0)
	}
	return top, true
}

func (h *MinHeap[T]) siftUp(i int) {
	for i > 0 {
		parent := (i - 1) / 2
		if h.a[i] >= h.a[parent] {
			return
		}
		h.a[i], h.a[parent] = h.a[parent], h.a[i]
		i = parent
	}
}

func (h *MinHeap[T]) siftDown(i int) {
	n := len(h.a)
	for {
		smallest := i
		for _, child := range []int{2*i + 1, 2*i + 2} {
			if child < n && h.a[child] < h.a[smallest] {
				smallest = child
			}
		}
		if smallest == i {
			return
		}
		h.a[i], h.a[smallest] = h.a[smallest], h.a[i]
		i = smallest
	}
}

// In real code, use container/heap. You supply five methods and it
// supplies the sift logic.
type Task struct {
	Priority int
	Name     string
}
type TaskQueue []Task

func (q TaskQueue) Len() int           { return len(q) }
func (q TaskQueue) Less(i, j int) bool { return q[i].Priority < q[j].Priority }
func (q TaskQueue) Swap(i, j int)      { q[i], q[j] = q[j], q[i] }
func (q *TaskQueue) Push(x any)        { *q = append(*q, x.(Task)) }
func (q *TaskQueue) Pop() any {
	old := *q
	item := old[len(old)-1]
	*q = old[:len(old)-1]
	return item
}

func main() {
	h := NewMinHeap([]int{9, 4, 7, 1, 8, 2})
	h.Push(3)
	var out []int
	for h.Len() > 0 {
		v, _ := h.Pop()
		out = append(out, v)
	}
	fmt.Println(out) // [1 2 3 4 7 8 9]

	q := &TaskQueue{}
	heap.Push(q, Task{2, "write report"})
	heap.Push(q, Task{1, "fix outage"})
	heap.Push(q, Task{3, "lunch"})
	fmt.Println(heap.Pop(q).(Task).Name) // fix outage
}
```

</div>
</div>

### Mistakes that bite

- **Off-by-one parent math.** With 0-based arrays, the parent is `(i - 1) / 2`. Some textbooks use 1-based arrays where it is `i / 2`. Mixing the two silently corrupts the heap.
- **Changing an item's priority in place.** If you mutate a value already in the heap, the heap property breaks and nothing notices. Either remove and re-insert it, or push a new entry and skip stale ones when they come out (the "lazy deletion" trick that most Dijkstra implementations use).
- **Assuming ties come out in insertion order.** Heaps are not stable. If order among equal priorities matters, push `(priority, sequence_number, item)` with an increasing counter.
- **Comparing items that can't be compared.** In Python, `heappush(h, (1, task_a))` will try to compare `task_a` with another task when priorities tie, and raise `TypeError`. The sequence-number trick above fixes this too.
- **Forgetting Rust's `BinaryHeap` is a max-heap.** Wrap items in `std::cmp::Reverse` to flip it.

## Where heaps show up

- **Operating system and runtime schedulers.** Timer wheels and run queues often keep "the next thing due" in a heap. Go's runtime keeps per-processor timers in a 4-ary heap, and many event loops (libuv, Python's `asyncio`) keep scheduled callbacks in a heap ordered by deadline.
- **Shortest paths and routing.** [Dijkstra's algorithm]({{ '/algorithms/graph/dijkstra/' | relative_url }}) and A\* repeatedly ask "which unexplored node is closest?". A heap answers that in `O(log n)`, which is what makes route planning on road networks practical.
- **Merging sorted streams.** Databases and search engines merge many sorted runs (for example, LSM-tree compaction in RocksDB and Cassandra, or external sort). A heap holding the head of each run produces the merged output one item at a time.
- **Top-k and streaming statistics.** To keep the 100 largest items from a stream of billions, hold a *min*-heap of size 100 and replace the root whenever something bigger arrives. Memory stays fixed. Two heaps back to back give a running median.
- **Compression.** Huffman coding repeatedly merges the two least frequent symbols; a min-heap supplies them.
- **Load balancing.** "Send the next request to the least loaded server" is a min-heap keyed by load.

## When to reach for a heap

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- You repeatedly need the minimum or maximum, and items keep arriving.
- You need the top `k` of a large or unbounded stream.
- You are merging `k` sorted sources.
- Priorities are known when you insert and rarely change.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- You need to search for arbitrary values, or iterate in sorted order.
- You need both the min and the max cheaply (consider a balanced tree or a min-max heap).
- Priorities change constantly and you can't tolerate stale entries.
- You only need the minimum once. A single `O(n)` scan is simpler.

</div>
</div>

A useful way to decide: write down the operations your code performs in its hot loop. If the list is "insert" and "take the best", it is a heap. If "find by key" or "in order" appears, look elsewhere.

## Drawbacks

- **Only one end is cheap.** A min-heap knows nothing useful about its maximum. Finding it takes `O(n)`.
- **No ordered iteration.** Walking the array does not give sorted output. Getting sorted output means popping everything, which is `O(n log n)` and destroys the heap.
- **Arbitrary updates need extra bookkeeping.** Decrease-key requires knowing where the item lives, so real implementations keep a hash map from item to index and update it on every swap.
- **Cache behavior gets worse at scale.** The top levels stay in cache, but each sift down jumps from index `i` to `2i`, which for large heaps lands on a new cache line every step. This is why some systems use 4-ary or 8-ary heaps.

## What to use instead

| If you need | Consider | Why it is better here |
| --- | --- | --- |
| Min and max, ordered iteration, range queries | [Balanced BST][red-black-tree] (`TreeMap`, `BTreeMap`, `sortedcontainers`) | Every operation is `O(log n)` and items are fully ordered. You pay a larger constant and pointer overhead. |
| Fast decrease-key for dense graph algorithms | Pairing heap or Fibonacci heap | Decrease-key is amortized `O(1)`. In practice a binary heap with lazy deletion is usually faster unless the graph is huge and dense. |
| Priorities from a small integer range | Bucket queue (array of lists) | Push and pop are `O(1)`. Used in some routing engines and in Dial's algorithm. |
| Timers with roughly uniform deadlines | Timing wheel | `O(1)` insert and expire. Linux and Kafka use hierarchical timing wheels for timeouts. |
| The smallest element exactly once | Linear scan | `O(n)` with no setup. A heap only pays off when you ask repeatedly. |
| The `k`-th smallest once | Quickselect | Average `O(n)` without building anything. |

## Check yourself

<details class="check">
<summary>A min-heap is stored as <code>[2, 5, 3, 9, 6, 4]</code>. What are the children of 5?</summary>
<p>5 is at index 1. Its children are at indexes 3 and 4, which hold 9 and 6.</p>
</details>

<details class="check">
<summary>Why does pop move the <em>last</em> element to the root, rather than promoting the smaller child?</summary>
<p>Promoting children would leave a hole somewhere in the middle of the bottom level, breaking the complete-tree shape and with it the array layout. Moving the last element keeps the shape perfect, so only the order needs repair.</p>
</details>

<details class="check">
<summary>You need the 10 largest numbers from a stream of a billion. Min-heap or max-heap?</summary>
<p>A min-heap of size 10. Its root is the smallest of your current top ten, so it is the one to evict when a bigger number arrives. Each step is <code>O(log 10)</code>, and memory never grows.</p>
</details>

<details class="check">
<summary>Is a sorted array a valid min-heap?</summary>
<p>Yes. Every parent index is smaller than its children's indexes, so in a sorted array every parent value is smaller too. The reverse is not true: most heaps are not sorted.</p>
</details>

[red-black-tree]: <{{ '/data-structures/trees/red-black-tree/' | relative_url }}>
