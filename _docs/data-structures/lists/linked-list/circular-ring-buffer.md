---
title: Circular and Ring Buffers
description: A fixed-size array whose ends wrap around to meet, giving a queue with O(1) push and pop, no allocation after startup, and nothing ever shifted in memory.
level: Beginner
time: 14 min
prereqs:
  - /data-structures/lists/linked-list/singly/
next:
  - /data-structures/lists/linked-list/doubly/
  - /algorithms/lists/sliding-window/
---

## The problem

A queue hands items out in the order they arrived: first in, first out. The obvious way to build one on an array is to append at the end and remove from the front. Removing from the front of an array, though, means shifting every remaining item one slot to the left. For a queue that is busy all day, that shifting is pure waste.

A linked list fixes the shifting but allocates a node for every item, which is slow and unpredictable. In an audio driver, a network card, or a logging pipeline, you cannot afford to call the allocator thousands of times a second, and you often have a hard memory budget.

The ring buffer keeps the array and gets rid of the shifting. Instead of moving the items, it moves the *indexes*.

## Building the idea

### Step 1: Two indexes into a fixed array

Allocate an array of capacity `N` once. Keep a `head` index (where the oldest item is, the next one to read) and a count of how many items are stored. The next free slot is `head + count`.

### Step 2: Wrap around with modulo

When an index runs off the end of the array, it continues at index 0. In code, that is `(index + 1) % N`. Picture the array bent into a circle so that the last slot sits next to the first. That picture is where the name comes from, but in memory it is still a plain flat array.

### Step 3: Push and pop only move indexes

- **Push**: write into slot `(head + count) % N`, then increment `count`.
- **Pop**: read slot `head`, then advance `head` by one (wrapping) and decrement `count`.

No item ever moves after it is written. Both operations are a few arithmetic steps, every time.

### Step 4: Decide what "full" means for you

When `count == N`, there is no free slot. You have two reasonable policies, and the right one depends on the job:

- **Reject** (or block) the new item. Right for work queues where every item matters: the producer waits or reports back-pressure.
- **Overwrite** the oldest item. Right when only recent data matters: the last 1,000 log lines, the last second of audio, a moving chart of CPU usage.

<div class="callout" markdown="1">
**Why keep a count instead of a separate tail index?**
With only `head` and `tail`, an empty buffer and a full buffer both have `head == tail`, and you can't tell them apart. The fixes are: keep a count (as here), always leave one slot unused, or let the indexes run freely and wrap only when you use them. That last trick, with a power-of-two capacity, lets you replace `%` with a fast bitwise AND and is what the Linux kernel's `kfifo` does.
</div>

## Try it yourself

{% include viz.html type="ring-buffer" %}

Worth trying:

1. Pop a few items, then push until the `write` marker passes the end of the flat array and reappears at index 0.
2. Fill the buffer completely with **Reject** selected and try one more push.
3. Switch to **Overwrite oldest** and push again. The read marker gets pushed forward as the oldest item is lost.

## Operations and their cost

| Operation | Time | Notes |
| --- | --- | --- |
| Push | `O(1)` | No allocation, no shifting. |
| Pop | `O(1)` | The slot is not cleared, just reused later. |
| Peek oldest or newest | `O(1)` | `buf[head]` and `buf[(head + count - 1) % N]`. |
| Read item `i` from the oldest | `O(1)` | `buf[(head + i) % N]`, so random access still works. |
| Grow capacity | `O(n)` | Copy into a bigger array, unwrapping as you go. Fixed-size rings never do this. |

Memory is exactly `N` slots, decided up front, which is a feature when you need predictable usage.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


class RingBuffer:
    """Fixed-capacity FIFO. overwrite=True drops the oldest item when full."""

    def __init__(self, capacity, overwrite=False):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.buf = [None] * capacity
        self.head = 0
        self.count = 0
        self.overwrite = overwrite

    def __len__(self):
        return self.count

    def push(self, item):
        cap = len(self.buf)
        if self.count == cap:
            if not self.overwrite:
                return False
            self.buf[self.head] = item  # oldest slot is the next write slot
            self.head = (self.head + 1) % cap
            return True
        self.buf[(self.head + self.count) % cap] = item
        self.count += 1
        return True

    def pop(self):
        if self.count == 0:
            raise IndexError("pop from empty ring buffer")
        item = self.buf[self.head]
        self.buf[self.head] = None  # let the garbage collector reclaim it
        self.head = (self.head + 1) % len(self.buf)
        self.count -= 1
        return item

    def __iter__(self):
        for i in range(self.count):
            yield self.buf[(self.head + i) % len(self.buf)]


if __name__ == "__main__":
    rb = RingBuffer(4, overwrite=True)
    for x in range(1, 7):
        rb.push(x)
    print(list(rb))  # [3, 4, 5, 6]: 1 and 2 were overwritten

    # The standard library version: deque with maxlen overwrites the oldest.
    recent = deque(maxlen=3)
    for line in ["boot", "ok", "warn", "error"]:
        recent.append(line)
    print(list(recent))  # ['ok', 'warn', 'error']
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::VecDeque;

/// Fixed-capacity FIFO backed by a boxed slice.
struct RingBuffer<T> {
    buf: Box<[Option<T>]>,
    head: usize,
    count: usize,
}

impl<T> RingBuffer<T> {
    fn new(capacity: usize) -> Self {
        assert!(capacity > 0);
        RingBuffer { buf: (0..capacity).map(|_| None).collect(), head: 0, count: 0 }
    }

    /// Returns the item back if the buffer is full.
    fn push(&mut self, item: T) -> Result<(), T> {
        if self.count == self.buf.len() {
            return Err(item);
        }
        let i = (self.head + self.count) % self.buf.len();
        self.buf[i] = Some(item);
        self.count += 1;
        Ok(())
    }

    fn pop(&mut self) -> Option<T> {
        if self.count == 0 {
            return None;
        }
        let item = self.buf[self.head].take();
        self.head = (self.head + 1) % self.buf.len();
        self.count -= 1;
        item
    }
}

fn main() {
    let mut rb = RingBuffer::new(3);
    for x in 1..=4 {
        if let Err(rejected) = rb.push(x) {
            println!("full, rejected {rejected}");
        }
    }
    println!("{:?} {:?}", rb.pop(), rb.pop()); // Some(1) Some(2)
    rb.push(5).unwrap();
    rb.push(6).unwrap(); // wraps around to the start of the array
    let rest: Vec<_> = std::iter::from_fn(|| rb.pop()).collect();
    println!("{:?}", rest); // [3, 5, 6]

    // The standard library growable version.
    let mut dq: VecDeque<i32> = VecDeque::with_capacity(4);
    dq.push_back(1);
    dq.push_front(0);
    println!("{:?}", dq); // [0, 1]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// RingBuffer is a fixed-capacity FIFO. It is not safe for concurrent use;
// for a goroutine-to-goroutine queue, a buffered channel is the idiomatic choice.
type RingBuffer[T any] struct {
	buf   []T
	head  int
	count int
}

func NewRingBuffer[T any](capacity int) *RingBuffer[T] {
	return &RingBuffer[T]{buf: make([]T, capacity)}
}

func (r *RingBuffer[T]) Push(x T) bool {
	if r.count == len(r.buf) {
		return false
	}
	r.buf[(r.head+r.count)%len(r.buf)] = x
	r.count++
	return true
}

func (r *RingBuffer[T]) Pop() (T, bool) {
	var zero T
	if r.count == 0 {
		return zero, false
	}
	x := r.buf[r.head]
	r.buf[r.head] = zero // drop the reference
	r.head = (r.head + 1) % len(r.buf)
	r.count--
	return x, true
}

func main() {
	r := NewRingBuffer[string](3)
	for _, s := range []string{"a", "b", "c", "d"} {
		if !r.Push(s) {
			fmt.Println("full, rejected", s)
		}
	}
	x, _ := r.Pop()
	fmt.Println("popped", x) // a
	r.Push("d")              // lands in slot 0
	for r.count > 0 {
		v, _ := r.Pop()
		fmt.Print(v, " ") // b c d
	}
	fmt.Println()

	// A buffered channel is a ring buffer with locking built in.
	ch := make(chan int, 2)
	ch <- 1
	ch <- 2
	fmt.Println(<-ch, <-ch) // 1 2
}
```

</div>
</div>

### Mistakes that bite

- **Confusing empty with full.** If you track only two indexes, both states look like `head == tail`. Keep a count or sacrifice a slot.
- **Negative modulo.** Stepping backwards with `(i - 1) % N` gives `-1` in C, Go, Rust and Java when `i` is 0. Use `(i - 1 + N) % N`.
- **Holding references in freed slots.** In garbage-collected languages, a popped slot still points at the old object until overwritten. Clear it, as the examples do, or large objects stay alive.
- **Sharing between threads without care.** A single-producer, single-consumer ring can be lock-free with atomic indexes and the right memory ordering. Anything more needs a lock or a purpose-built queue.

## Where it is used

- **Network cards and drivers.** NICs and the Linux kernel exchange packets through descriptor rings. io_uring, the modern Linux I/O interface, is literally a pair of ring buffers shared between the application and the kernel.
- **Audio and video.** Sound drivers keep a ring of samples; the hardware reads from one side while software writes the other, and a small fixed latency is the result.
- **Logging and tracing.** Flight-recorder style logs (`dmesg`, Java Flight Recorder, eBPF perf buffers) keep the last N events and overwrite older ones.
- **Language runtimes.** Go's buffered channels, Rust's `VecDeque` and Java's `ArrayDeque` are all circular arrays under the hood.
- **High-throughput messaging.** The LMAX Disruptor, used in trading systems, passes millions of messages per second between threads through a pre-allocated ring.
- **Streaming algorithms.** A moving average over the last `k` readings is a ring of size `k`; see [sliding window]({{ '/algorithms/lists/sliding-window/' | relative_url }}).

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- A FIFO queue with a known maximum size.
- You need "the last N things" and older data can be dropped.
- Allocation during operation is forbidden or expensive (embedded, real-time, kernel code).
- One producer and one consumer pass data at high speed.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- The number of items is unbounded and nothing may be dropped. Use a growable deque.
- You need priority order rather than arrival order. Use a [heap]({{ '/data-structures/trees/heaps/' | relative_url }}).
- You need to insert or remove in the middle.

</div>
</div>

## Drawbacks

- **Fixed capacity.** You must pick `N` up front. Too small and you drop or block; too large and you waste memory.
- **Wrap-around complicates bulk reads.** The stored items may be split into two pieces (end of the array, then the start), so copying them out takes two copies.
- **Overwrite mode loses data silently** unless you count drops. Expose a counter so someone notices.
- **Concurrency is subtle.** Lock-free versions rely on careful memory ordering and are easy to get wrong.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| A queue that can grow | `VecDeque`, `ArrayDeque`, `collections.deque` | Grow on demand while keeping `O(1)` work at both ends. |
| A queue between goroutines or threads | Go channels, `crossbeam` channels, `queue.Queue` | Correct blocking and wake-up built in. |
| Items processed by priority | [Heap][heaps] | Hands out the most urgent item, not the oldest. |
| Frequent removal from the middle | [Doubly linked list][doubly] | `O(1)` unlink given a node. |
| Durable, replayable streams | A log such as Kafka | The same append-and-read-forward idea, but on disk and shared. |

## Check yourself

<details class="check">
<summary>Capacity 8, head is 6, count is 4. Which indexes hold data, and where does the next push go?</summary>
<p>Indexes 6, 7, 0 and 1. The next push goes to (6 + 4) mod 8 = 2.</p>
</details>

<details class="check">
<summary>Why does a power-of-two capacity help?</summary>
<p>For <code>N</code> = 2<sup>k</sup>, <code>i % N</code> equals <code>i &amp; (N - 1)</code>, a single fast bitwise instruction instead of a division.</p>
</details>

<details class="check">
<summary>You need the last 10,000 log lines for a crash report. Reject or overwrite?</summary>
<p>Overwrite. The newest lines are the ones that explain the crash, so dropping the oldest is exactly right.</p>
</details>

[heaps]: <{{ '/data-structures/trees/heaps/' | relative_url }}>
[doubly]: <{{ '/data-structures/lists/linked-list/doubly/' | relative_url }}>
