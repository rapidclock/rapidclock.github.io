---
title: "Arrays: Lists, Vecs and Slices"
description: The everyday growable array in Python, Rust and Go. How it is laid out in memory, why appending is cheap but inserting at the front is not, and the sharing rules that cause most bugs.
level: Beginner
time: 25 min
prereqs:
  - /languages/basic-syntax-cheatsheet/
next:
  - /languages/dictionaries/
  - /algorithms/lists/two-pointers/
---

## Why it matters

Python's `list`, Rust's `Vec<T>` and Go's slices are the collection you reach for first, and usually the right one. They are also where most beginner performance problems and a surprising number of real bugs come from: a loop that takes minutes because it inserts at the front, a Go function that quietly changes its caller's data, a Rust program the compiler refuses because a reference is held across a `push`.

All three behave the same way underneath. Once you can picture that, the differences between the languages are easy to remember, because each one is a different answer to the same question: who is allowed to see the block of memory, and what happens when it moves?

## The mental model

### Step 1: One block, elements side by side

A dynamic array keeps its elements in one contiguous block of memory. Element `i` lives at `start + i × size`, so reading or writing any index is one multiplication and one memory access: `O(1)`, no matter how long the array is. Walking the elements in order is also very fast, because the CPU loads neighboring memory in batches.

### Step 2: Length and capacity

The block is usually bigger than what you've stored. **Length** is how many elements you have; **capacity** is how many fit before the block is full. Appending while `length < capacity` just writes into the next free slot.

### Step 3: Growing means copying

A block can't be extended in place, because the memory after it may belong to something else. When it's full, the array allocates a bigger block, copies every element across, and frees the old one. That copy costs `O(n)`.

The trick is to grow by a *multiple* of the current capacity. Doubling means a full copy happens after 1, 2, 4, 8, 16… pushes, so over `n` pushes the total copying is less than `2n`: on average a constant amount per push. That's what "amortized `O(1)` append" means. Growing by a fixed amount instead, say 4 slots at a time, makes the total copying grow with `n²`. You can see both in the visual below.

Each language picks its own multiple. Rust's `Vec` doubles. Go doubles small slices and moves toward 1.25× once they pass 256 elements. CPython grows by about 1/8 plus a small constant, trading more frequent copies for less wasted memory.

### Step 4: Inserting in the middle shifts everything after it

To insert at index 0, every existing element has to move one slot to the right. Removing from the front shifts everything left. Both are `O(n)`. At the end, nothing moves, so `append` and `pop` are cheap and `insert(0, x)` and `pop(0)` are not. If you need cheap operations at both ends, use a deque.

### Step 5: What's in the slots, and who can see the block

This is where the languages differ:

- **Python** stores *references* in the slots. Each element is a separate object somewhere else in memory; the list holds pointers to them. Assigning a list to another name shares it. Slicing makes a new list, but the elements inside are still shared.
- **Rust** stores the values themselves. The `Vec` owns its block, and a borrowed view of part of it is a slice, `&[T]`. The borrow checker won't let you keep a slice or reference while you push, because a push might move the block and leave that reference pointing at freed memory.
- **Go** stores values too, but a slice is a small header (pointer, length, capacity) that *points into* an array. Copying or re-slicing copies the header and shares the array. `append` writes into the shared array if there is spare capacity, and silently switches to a new array if there isn't.

## Try it yourself

{% include viz.html type="dynamic-array" %}

Worth trying:

1. With **double the capacity**, press **Push four** a few times and watch "Copies per push". It stays below 2.
2. Switch to **add 4 slots each time** and push up to 16. The copies per push keeps climbing.
3. Press **Insert at front** on a list of 8. Every element shifts.
4. Pick **Go: two slices sharing an array** and step through the slice surprise.

## Create, read and update

Indexing is the same everywhere. What differs is what happens when the index is out of range.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
if __name__ == "__main__":
    scores = [72, 88, 95, 61]
    print(scores[0], scores[-1])      # 72 61  (negative counts from the end)
    scores[3] = 64
    print(len(scores), scores)        # 4 [72, 88, 95, 64]

    zeros = [0] * 5                   # repeat a value
    squares = [n * n for n in range(5)]
    print(zeros, squares)             # [0, 0, 0, 0, 0] [0, 1, 4, 9, 16]

    try:
        scores[10]
    except IndexError as err:
        print("error:", err)          # error: list index out of range
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn main() {
    let mut scores = vec![72, 88, 95, 61];
    println!("{} {}", scores[0], scores[scores.len() - 1]); // 72 61
    scores[3] = 64;
    println!("{} {:?}", scores.len(), scores); // 4 [72, 88, 95, 64]

    let zeros = vec![0; 5];
    let squares: Vec<i32> = (0..5).map(|n| n * n).collect();
    println!("{:?} {:?}", zeros, squares); // [0, 0, 0, 0, 0] [0, 1, 4, 9, 16]

    // scores[10] would panic. get() returns an Option instead.
    match scores.get(10) {
        Some(v) => println!("found {v}"),
        None => println!("no element at 10"),
    }
    println!("last: {:?}", scores.last()); // last: Some(64)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func main() {
	scores := []int{72, 88, 95, 61}
	fmt.Println(scores[0], scores[len(scores)-1]) // 72 61
	scores[3] = 64
	fmt.Println(len(scores), scores) // 4 [72 88 95 64]

	zeros := make([]int, 5) // filled with the zero value
	squares := make([]int, 0, 5)
	for n := 0; n < 5; n++ {
		squares = append(squares, n*n)
	}
	fmt.Println(zeros, squares) // [0 0 0 0 0] [0 1 4 9 16]

	i := 10
	if i < len(scores) { // scores[10] would panic, so check first
		fmt.Println(scores[i])
	} else {
		fmt.Println("no element at", i)
	}
}
```

</div>
</div>

## Add and remove

Appending and popping at the end are cheap. Anything that touches the front or middle shifts elements. When you know the final size, reserve capacity up front and the array never has to copy.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
if __name__ == "__main__":
    tasks = ["write", "test"]
    tasks.append("ship")              # end: O(1) amortized
    tasks.insert(0, "plan")           # front: O(n), shifts everything
    tasks.extend(["rest", "repeat"])
    print(tasks)        # ['plan', 'write', 'test', 'ship', 'rest', 'repeat']

    last = tasks.pop()                # end: O(1)
    first = tasks.pop(0)              # front: O(n)
    tasks.remove("test")              # by value: O(n) search + shift
    print(first, last, tasks)         # plan repeat ['write', 'ship', 'rest']

    del tasks[1:]                     # drop a range
    print(tasks)                      # ['write']
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn main() {
    let mut tasks = vec!["write", "test"];
    tasks.push("ship"); // end: O(1) amortized
    tasks.insert(0, "plan"); // front: O(n)
    tasks.extend(["rest", "repeat"]);
    println!("{:?}", tasks); // ["plan", "write", "test", "ship", "rest", "repeat"]

    let last = tasks.pop(); // Option<&str>: None if empty
    let first = tasks.remove(0); // O(n), panics if out of range
    tasks.retain(|t| *t != "test"); // remove by condition
    println!("{} {:?} {:?}", first, last, tasks); // plan Some("repeat") ["write", "ship", "rest"]

    // Order doesn't matter? swap_remove is O(1): it moves the last element into the gap.
    let mut ids = vec![10, 20, 30, 40];
    ids.swap_remove(0);
    println!("{:?}", ids); // [40, 20, 30]

    let mut big: Vec<u64> = Vec::with_capacity(1000); // no copies until 1000
    big.extend(0..1000);
    println!("{} {}", big.len(), big.capacity() >= 1000); // 1000 true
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

func main() {
	tasks := []string{"write", "test"}
	tasks = append(tasks, "ship")           // always use the returned slice
	tasks = slices.Insert(tasks, 0, "plan") // front: O(n)
	tasks = append(tasks, "rest", "repeat")
	fmt.Println(tasks) // [plan write test ship rest repeat]

	last := tasks[len(tasks)-1]
	tasks = tasks[:len(tasks)-1] // pop from the end
	first := tasks[0]
	tasks = slices.Delete(tasks, 0, 1)
	tasks = slices.DeleteFunc(tasks, func(t string) bool { return t == "test" })
	fmt.Println(first, last, tasks) // plan repeat [write ship rest]

	big := make([]uint64, 0, 1000) // length 0, capacity 1000
	for i := uint64(0); i < 1000; i++ {
		big = append(big, i)
	}
	fmt.Println(len(big), cap(big)) // 1000 1000
}
```

</div>
</div>

## Slicing and copying

This is where the three languages really differ. Python's slice is a new list, Rust's is a borrowed view, and Go's shares memory with the original.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5]
    part = nums[1:3]          # a NEW list
    part[0] = 99
    print(nums, part)         # [1, 2, 3, 4, 5] [99, 3]

    alias = nums              # same list, two names
    alias.append(6)
    print(nums)               # [1, 2, 3, 4, 5, 6]

    grid = [[0] * 3] * 2      # trap: both rows are the SAME list
    grid[0][0] = 1
    print(grid)               # [[1, 0, 0], [1, 0, 0]]
    grid = [[0] * 3 for _ in range(2)]   # one new list per row
    grid[0][0] = 1
    print(grid)               # [[1, 0, 0], [0, 0, 0]]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn total(values: &[i32]) -> i32 {
    // Taking &[i32] accepts a whole Vec, part of one, or an array.
    values.iter().sum()
}

fn main() {
    let mut nums = vec![1, 2, 3, 4, 5];
    let part = &nums[1..3]; // a borrowed view, no copy
    println!("{:?} {}", part, total(part)); // [2, 3] 5

    let mut owned = nums[1..3].to_vec(); // an independent copy
    owned[0] = 99;
    println!("{:?} {:?}", nums, owned); // [1, 2, 3, 4, 5] [99, 3]

    // The borrow checker stops the classic bug: a reference held across a push.
    // let first = &nums[0];
    // nums.push(6);              // error: cannot borrow `nums` as mutable
    // println!("{first}");       // because `first` is still in use
    let first = nums[0]; // copy the value out instead
    nums.push(6);
    println!("{first} {:?}", nums); // 1 [1, 2, 3, 4, 5, 6]

    let grid = vec![vec![0; 3]; 2]; // each row is cloned: independent
    println!("{:?}", grid); // [[0, 0, 0], [0, 0, 0]]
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

func main() {
	nums := []int{1, 2, 3, 4, 5}
	part := nums[1:3] // shares nums' array
	part[0] = 99
	fmt.Println(nums, part) // [1 99 3 4 5] [99 3]

	// append into spare capacity overwrites the original's elements.
	head := nums[:2]
	head = append(head, 42)
	fmt.Println(nums) // [1 99 42 4 5]

	// Full slice expression: limit capacity so append must copy.
	safe := nums[:2:2]
	safe = append(safe, 7)
	fmt.Println(nums, safe) // [1 99 42 4 5] [1 99 7]

	// Or copy explicitly.
	clone := slices.Clone(nums)
	clone[0] = -1
	fmt.Println(nums[0], clone[0]) // 1 -1
}
```

</div>
</div>

## Transform, filter and sort

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
if __name__ == "__main__":
    people = [("ada", 36), ("alan", 41), ("grace", 36), ("linus", 28)]

    names = [name for name, _ in people]
    over_30 = [name for name, age in people if age > 30]
    print(names, over_30)   # ['ada', 'alan', 'grace', 'linus'] ['ada', 'alan', 'grace']

    by_age = sorted(people, key=lambda p: p[1])     # new list; stable
    print(by_age)   # [('linus', 28), ('ada', 36), ('grace', 36), ('alan', 41)]
    people.sort(key=lambda p: (-p[1], p[0]))         # in place: age desc, then name
    print(people)   # [('alan', 41), ('ada', 36), ('grace', 36), ('linus', 28)]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn main() {
    let mut people = vec![("ada", 36), ("alan", 41), ("grace", 36), ("linus", 28)];

    let names: Vec<&str> = people.iter().map(|(name, _)| *name).collect();
    let over_30: Vec<&str> = people.iter().filter(|(_, age)| *age > 30).map(|(n, _)| *n).collect();
    println!("{:?} {:?}", names, over_30); // ["ada", "alan", "grace", "linus"] ["ada", "alan", "grace"]

    people.sort_by_key(|p| p.1); // stable
    println!("{:?}", people); // [("linus", 28), ("ada", 36), ("grace", 36), ("alan", 41)]
    people.sort_by(|a, b| b.1.cmp(&a.1).then(a.0.cmp(b.0))); // age desc, then name
    println!("{:?}", people); // [("alan", 41), ("ada", 36), ("grace", 36), ("linus", 28)]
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
)

type person struct {
	name string
	age  int
}

func main() {
	people := []person{
		{"ada", 36}, {"alan", 41}, {"grace", 36}, {"linus", 28},
	}

	var names, over30 []string
	for _, p := range people {
		names = append(names, p.name)
		if p.age > 30 {
			over30 = append(over30, p.name)
		}
	}
	fmt.Println(names, over30) // [ada alan grace linus] [ada alan grace]

	slices.SortStableFunc(people, func(a, b person) int { return cmp.Compare(a.age, b.age) })
	fmt.Println(people) // [{linus 28} {ada 36} {grace 36} {alan 41}]
	slices.SortFunc(people, func(a, b person) int {
		return cmp.Or(cmp.Compare(b.age, a.age), cmp.Compare(a.name, b.name))
	})
	fmt.Println(people) // [{alan 41} {ada 36} {grace 36} {linus 28}]
}
```

</div>
</div>

Python's `sort` and Rust's `sort`/`sort_by` are stable: equal elements keep their order. Go's `slices.Sort` and `slices.SortFunc` are not; use `slices.SortStableFunc` when it matters.

## Stacks and queues

An array is a perfect stack: push and pop at the end. It's a poor queue, because taking from the front shifts everything. Each language has a double-ended queue for that, built on a [ring buffer]({{ '/data-structures/lists/linked-list/circular-ring-buffer/' | relative_url }}).

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque

if __name__ == "__main__":
    stack = []
    stack.append(1)
    stack.append(2)
    print(stack.pop())        # 2

    queue = deque(["a", "b"])
    queue.append("c")         # enqueue at the back: O(1)
    print(queue.popleft())    # a  (O(1), unlike list.pop(0))
    print(list(queue))        # ['b', 'c']
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::VecDeque;

fn main() {
    let mut stack = vec![1, 2];
    println!("{:?}", stack.pop()); // Some(2)

    let mut queue: VecDeque<&str> = VecDeque::from(["a", "b"]);
    queue.push_back("c");
    println!("{:?}", queue.pop_front()); // Some("a")
    println!("{:?}", queue); // ["b", "c"]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func main() {
	stack := []int{1, 2}
	top := stack[len(stack)-1]
	stack = stack[:len(stack)-1]
	fmt.Println(top, stack) // 2 [1]

	// A slice used as a queue: cheap to write, but the array's front is
	// never reused, so a long-lived queue keeps growing. Fine for a BFS;
	// for a long-running queue use a ring buffer or a channel.
	queue := []string{"a", "b"}
	queue = append(queue, "c")
	front := queue[0]
	queue = queue[1:]
	fmt.Println(front, queue) // a [b c]
}
```

</div>
</div>

## How the three compare

| | Python `list` | Rust `Vec<T>` | Go `[]T` |
| --- | --- | --- | --- |
| Stores | References to objects | Values, inline | Values, inline |
| Element types | Anything, mixed | One type `T` | One type `T` |
| Out-of-range index | `IndexError` | Panic (`get` returns `Option`) | Panic |
| Slice `a[i:j]` | New list (shallow copy) | Borrowed view `&[T]` | Shares the array |
| Assign `b = a` | Same list | Moves ownership (`clone()` to copy) | Copies header, shares array |
| Reserve capacity | Not exposed | `Vec::with_capacity(n)` | `make([]T, 0, n)` |
| Double-ended queue | `collections.deque` | `VecDeque` | Ring buffer, or a channel |
| Fixed-size array | `array` module, NumPy | `[T; N]` | `[N]T` |

## Mistakes that bite

- **Using a list as a queue in Python.** `list.pop(0)` is `O(n)`. A loop that drains 100,000 items from the front does about 5 billion element moves. Use `deque`.
- **`[[0] * 3] * 3` in Python.** All three rows are the same list. Build rows with a comprehension.
- **Changing a list while iterating over it.** In Python, removing items inside `for x in items` skips elements. Build a new list, or iterate over a copy. Rust won't compile it, and Go's `range` works on a snapshot of the header but sees writes to elements.
- **Forgetting that Go's `append` returns a slice.** `append(s, x)` without `s = ...` throws the result away. And two slices from the same array can overwrite each other's data, as the visual shows.
- **Modifying a copy in Go's `range`.** In `for _, p := range people { p.age++ }`, `p` is a copy of each element; nothing changes. Use `people[i].age++`.
- **Holding references across a push.** In Rust this is a compile error; in C++ and unsafe code it's a use-after-free. Copy the value out, or store an index instead of a reference.
- **`nil` versus empty in Go.** A `nil` slice and `[]int{}` both have length 0, but `encoding/json` writes the first as `null` and the second as `[]`.

## Choosing the right sequence

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Use the dynamic array when

- You add and remove at the end, and read by index or in order. This covers most code.
- You need to sort, binary search, or pass contiguous data to other code.
- You care about iteration speed: contiguous memory is hard to beat.

</div>
<div class="verdict-no" markdown="1">
### Use something else when

- You add or remove at the front: a deque.
- You mostly ask "is x in here?": a [set]({{ '/languages/sets/' | relative_url }}), which is `O(1)` instead of `O(n)`.
- You look things up by key: a [dictionary]({{ '/languages/dictionaries/' | relative_url }}).
- You store millions of numbers in Python: the `array` module or NumPy, which store raw values instead of pointers to objects.

</div>
</div>

## Check yourself

<details class="check">
<summary>A loop appends 1,000,000 items to an empty Vec that doubles its capacity. Roughly how many element copies does growing cause in total?</summary>
<p>About 1,000,000. The copies are 1 + 2 + 4 + … up to the last capacity below a million, which adds up to less than 2 × 1,000,000, and in practice close to 1,000,000. That's about one copy per push.</p>
</details>

<details class="check">
<summary>In Python, a = [1, 2, 3]; b = a[:]; b.append(4). What is a?</summary>
<p>[1, 2, 3]. <code>a[:]</code> is a new list. But if the elements were lists themselves, both lists would still share those inner lists.</p>
</details>

<details class="check">
<summary>In Go, s := make([]int, 2, 10); t := append(s, 5); u := append(s, 6). What is t[2]?</summary>
<p>6. Both appends fit in the spare capacity of the same array, so they write to the same slot. The second write wins, and t sees it.</p>
</details>

<details class="check">
<summary>Why does Rust refuse to compile a program that keeps &v[0] while calling v.push(x)?</summary>
<p>push may need to move the whole block to a bigger allocation. The reference would then point at freed memory. The borrow rules forbid a shared reference and a mutable use of the same Vec at the same time, which rules this out.</p>
</details>
