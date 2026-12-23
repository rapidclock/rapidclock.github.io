---
title: Dynamic Array
description: What a Python list, a Rust Vec and a Go slice do behind your back. Build an array that grows, find out why doubling is the trick that makes it cheap, and learn the mistakes that turn a fast program into a slow one.
level: Beginner
time: 30 min
prereqs:
  - /data-structures/foundations/cost/
next:
  - /data-structures/lists/linked-list/singly/
  - /data-structures/lists/stack/
  - /algorithms/lists/two-pointers/
---

## The problem

You are reading orders from a network connection and want to keep them in the order they arrive. You have no idea how many will come. It could be five or five million.

You use `list.append`, or `push`, or `append`, as you have a thousand times, and it works. Try one small variation: put each new order at the **front** instead. Same list, same number of items. Timed in Python:

| Orders | `append(x)` | `insert(0, x)` |
| --- | --- | --- |
| 50,000 | 2 ms | 253 ms |
| 100,000 | 3 ms | 1,011 ms |
| 200,000 | 7 ms | 4,006 ms |

Twice the orders, four times the time: the second column is [quadratic](/data-structures/foundations/cost/), and the first is not. Two lines that look like siblings are 500 times apart. To see why, you have to look under the list at what memory can do. And once you look, a harder question appears. Memory is handed out in blocks of fixed size, so **how can a list keep growing without copying itself all the time?**

## Building the idea

Five letters, `a` to `e`, arrive one at a time.

### Step 1: An array is one block and one multiplication

Think of memory as a very long street of numbered boxes. An **array** is a stretch of neighbouring boxes, all the same size, rented in one go. If the stretch starts at address 5,000 and each item takes 8 boxes, then item `i` lives at:

```text
address = 5000 + i × 8
```

That is why reading `a[4_000_000]` costs the same as reading `a[0]`. Nobody walks past the first four million items. It is one multiplication and one addition, and then a direct trip. **The whole power of an array comes from its items being the same size and side by side**, and everything on this page is the price of keeping them that way.

But a Python list happily holds a letter next to a long text. How can those be the same size? They are not in the boxes. **Each box of a Python list holds only the address of its value**, and all addresses have the same size. The value itself lies somewhere else. In Rust and Go, a list of numbers has the numbers right in the boxes.

It also answers the puzzle above. To put something at the front while staying side by side, every existing item has to move over by one. With 200,000 items that is 200,000 moves for one insertion.

### Step 2: The block cannot grow where it is

You rented 4 boxes and a fifth item arrives. Can you just take the next box along? No, because it probably belongs to somebody else. The only general answer is to **rent a bigger block elsewhere, copy everything over, and give the old one back**.

So growing costs one copy per item already there. The only thing you can choose is how often to do it.

### Step 3: Grow by one, and watch the copies pile up

The obvious policy wastes nothing: when full, get a block with one more slot. For the letters:

```text
b arrives: copy a                    1
c arrives: copy a b                  2
d arrives: copy a b c                3
e arrives: copy a b c d              4      total 10
```

Every arrival copies everybody. For 10,000 items, `1 + 2 + … + 9,999` is just under **50 million copies** to store 10,000 things.

What if you add 100 slots at a time? You move house a hundred times less often, so it is a hundred times cheaper: about 495,000 copies. Better, and still the same disease. Double the number of items and the copies still go up four times. **A fixed extra amount, whatever its size, is quadratic.**

### Step 4: Double, and the copies disappear into the total

Now make the extra room depend on how much you already have. When full, take a block **twice as big**.

```text
a arrives: block of 1
b arrives: full, move to 2, copy 1
c arrives: full, move to 4, copy 2
d arrives: there is room
e arrives: full, move to 8, copy 4        total 7
```

Each move is bigger than the last, which looks alarming. But each move also buys a stretch of free arrivals as long as everything that came before. Add up the copies for 10,000 items: `1 + 2 + 4 + … + 8,192`. Every term is one more than the sum of all the earlier ones, so the total is less than twice the last: 16,383. That is **1.6 copies per item**, and it stays below 2 however many items arrive.

Here is a way to see it without adding anything up. Charge every arrival three coins. One pays for writing the item. The other two go in the bank. When a block of 8 fills up, its newest 4 items have 8 coins in the bank between them, and 8 is exactly what it costs to move all 8 items. **The items that arrived since the last move have already paid for the next one.** That is what [amortized](/data-structures/foundations/cost/) `O(1)` means: a constant price per item, even though the bill arrives in lumps.

### Step 5: The price is empty rooms

After doubling, up to half of the block is empty. The list has two sizes, and it is worth keeping them apart in your head:

- the **length**, how many items it holds
- the **capacity**, how many its block has room for

Nothing says the factor must be 2. Any factor above 1 gives amortized `O(1)`, because the moves still get rarer as the list grows. A smaller factor wastes less room and copies more:

| Policy, 10,000 items | Copies | Empty slots at the end |
| --- | --- | --- |
| One more | 49,995,000 | 0 |
| 100 more | 495,100 | 1 |
| An eighth more | 87,487 | 975 |
| Double | 16,383 | 6,384 |

The languages have made different choices. Rust's `Vec` doubles. Go doubles while a slice is small and moves gradually towards growing by a quarter. Python's lists grow by about an eighth.

### Step 6: The middle is expensive, unless order does not matter

Inserting at index 1 of `a b c d e` moves four items over. Removing index 1 moves the rest back. On average that is half the list, so both are `O(n)`.

If you do not care about the order, there is a way out worth remembering. To remove index 1, **move the last item into the gap** and shorten the list:

```text
a b c d e      remove index 1
a e c d        one move, whatever the length
```

This is called **swap remove**. Games use it for bullets and particles, where thousands disappear per frame and nobody cares which is first.

### Step 7: Shrink late, or thrash

A list that held a million items and now holds ten should give memory back. The natural rule is the mirror image of growing: when it falls to half full, halve the block. It has a trap. Picture a block of 2,048 holding 1,025 items:

```text
pop:   1,024 items, half full, move to a block of 1,024 (1,024 copies)
push:  full, move to a block of 2,048                    (1,024 copies)
pop:   half full again...
```

One pop and one push now cost 2,048 copies, every time. This is called **thrashing**. The repair is to leave a gap between the two rules: halve the block only when it is **a quarter** full. After any move, up or down, the block is half full, and a long run of pushes or pops must happen before the next one.

## What people get wrong

- **"Appending is `O(1)`."** Amortized. One append in a long run copies everything. If a single slow call hurts you, reserve the room first.
- **"Doubling wastes half the memory."** At worst, briefly, just after a move. And the alternative that wastes nothing did 3,000 times the copying.
- **"Growing by a big fixed step is good enough."** It is quadratic, just with a smaller number in front. It will be fine in testing and slow in production.
- **"Deleting from the front is like deleting from the back."** `a.pop(0)` shifts the whole list. If you do it in a loop, you want a [ring buffer](/data-structures/lists/linked-list/circular-ring-buffer/).
- **"Clearing the length frees the memory."** Most libraries keep the capacity when you clear a list, so that it can be refilled without copying. Rust has `shrink_to_fit`, and in Go you assign a fresh slice.
- **"A reference to an item stays good."** After a move, the item lives somewhere else. In C this is a classic crash, in Rust it does not compile, and in Go you quietly keep the old copy.

## Try it yourself

{% include viz.html type="dynamic-array" %}

1. Press **Push one** until the block is full, then once more. Watch the copy, and read **Copies per push**.
2. Keep pushing. The copies come less and less often, and the average stays under 2.
3. Switch **Show** to **Growth: add 4 slots each time** and push the same number. The average now climbs without stopping.
4. Press **Insert at front** and count how many items move.
5. Switch to the two Go slices sharing an array, and read about it under [In your standard library](#in-your-standard-library).

## Operations and their cost

| Operation | Time | Why |
| --- | --- | --- |
| Read or write `a[i]` | `O(1)` | One multiplication gives the address. |
| Add at the end | `O(1)` amortized, `O(n)` at worst | Usually one write. Occasionally a full copy, already paid for by the items before it. |
| Remove from the end | `O(1)` amortized | The length goes down by one. |
| Insert or remove at index `i` | `O(n − i)` | Everything after `i` shifts. Near the end it is cheap, at the front it is not. |
| Swap remove | `O(1)` | One item moves. The order changes. |
| Search by value | `O(n)` | Look at each. `O(log n)` if the array is sorted. |

The space is one slot per item plus the empty slots. In Rust and Go, that is all: the items lie in the slots themselves, with nothing between them, and only a [bitset](/data-structures/hashing/bitset/) packs tighter. In Python, a list of a million whole numbers is 8 MB of addresses and another 28 MB of number objects. In every language, no other structure in this track is as fast to walk through.

## Build it by hand

You will build a growing list out of blocks that cannot grow, count its copies, and test the policies of Steps 3 to 7. Languages hide the block from you, so the program plays fair: once a block is made, it never appends to it.

### Build 1: A block, a length and a move

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections.abc import Callable


class DynamicArray:
    def __init__(self, grow: Callable[[int], int] = lambda cap: 2 * cap) -> None:
        self.block: list[object] = [None]  # stands for one fixed-size piece of memory
        self.length = 0  # slots in use; len(self.block) is the capacity
        self.copies = 0  # so we can count the work
        self.grow = grow

    def move_to(self, capacity: int) -> None:
        """Ask for a new block and copy every item across."""
        bigger: list[object] = [None] * capacity
        for i in range(self.length):
            bigger[i] = self.block[i]
        self.copies += self.length
        self.block = bigger
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct DynamicArray<T> {
    block: Box<[Option<T>]>, // one fixed-size piece of memory
    length: usize,           // slots in use; block.len() is the capacity
    copies: usize,           // so we can count the work
    grow: fn(usize) -> usize,
}

impl<T> DynamicArray<T> {
    fn new(grow: fn(usize) -> usize) -> Self {
        DynamicArray {
            block: Box::new([None]),
            length: 0,
            copies: 0,
            grow,
        }
    }

    /// Ask for a new block and move every item across.
    fn move_to(&mut self, capacity: usize) {
        let mut bigger: Box<[Option<T>]> = (0..capacity).map(|_| None).collect();
        for i in 0..self.length {
            bigger[i] = self.block[i].take();
        }
        self.copies += self.length;
        self.block = bigger;
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type DynamicArray[T any] struct {
	block  []T // one fixed-size piece of memory; we never call append on it
	length int // slots in use; len(block) is the capacity
	copies int // so we can count the work
	grow   func(int) int
}

func New[T any](grow func(int) int) *DynamicArray[T] {
	return &DynamicArray[T]{block: make([]T, 1), grow: grow}
}

// moveTo asks for a new block and copies every item across.
func (a *DynamicArray[T]) moveTo(capacity int) {
	bigger := make([]T, capacity)
	for i := range a.length {
		bigger[i] = a.block[i]
	}
	a.copies += a.length
	a.block = bigger
}
```

</div>
</div>

The growth policy is a function you hand in, which lets you compare them later. Python's list stands in for the raw block here.

### Build 2: Push and read

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def push(self, x: object) -> None:
    if self.length == len(self.block):
        self.move_to(self.grow(self.length))
    self.block[self.length] = x
    self.length += 1

def get(self, i: int) -> object:
    if not 0 <= i < self.length:  # the block may be longer than the list
        raise IndexError(i)
    return self.block[i]

def items(self) -> str:
    return " ".join(str(x) for x in self.block[: self.length])
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn push(&mut self, x: T) {
    if self.length == self.block.len() {
        self.move_to((self.grow)(self.length));
    }
    self.block[self.length] = Some(x);
    self.length += 1;
}

fn get(&self, i: usize) -> Option<&T> {
    self.block[..self.length].get(i)?.as_ref() // the block may be longer than the list
}

fn items(a: &DynamicArray<char>) -> String {
    let found: Vec<String> = (0..a.length)
        .filter_map(|i| a.get(i))
        .map(|c| c.to_string())
        .collect();
    found.join(" ")
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (a *DynamicArray[T]) Push(x T) {
	if a.length == len(a.block) {
		a.moveTo(a.grow(a.length))
	}
	a.block[a.length] = x
	a.length++
}

func (a *DynamicArray[T]) Get(i int) T {
	if i < 0 || i >= a.length { // the block may be longer than the list
		panic(fmt.Sprintf("index %d out of range", i))
	}
	return a.block[i]
}

func items(a *DynamicArray[string]) string {
	return strings.Join(a.block[:a.length], " ")
}
```

</div>
</div>

`push` is an `if` and a write. Notice the check in `get`. With a length of 5 and a capacity of 8, slot 6 exists in memory and is not part of the list. Forgetting that difference is how programs read stale data. `items` only writes the list out as a text, so that you can look at it.

### Build 3: Pop, and shrink with care

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def pop(self, shrink_at: int = 4) -> object:
    x = self.get(self.length - 1)
    self.length -= 1
    self.block[self.length] = None  # let go of the item
    if 0 < self.length <= len(self.block) // shrink_at:
        self.move_to(len(self.block) // 2)
    return x
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn pop(&mut self, shrink_at: usize) -> Option<T> {
    self.length = self.length.checked_sub(1)?;
    let x = self.block[self.length].take();
    if 0 < self.length && self.length <= self.block.len() / shrink_at {
        self.move_to(self.block.len() / 2);
    }
    x
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (a *DynamicArray[T]) Pop(shrinkAt int) T {
	x := a.Get(a.length - 1)
	a.length--
	var zero T
	a.block[a.length] = zero // let go of the item
	if 0 < a.length && a.length <= len(a.block)/shrinkAt {
		a.moveTo(len(a.block) / 2)
	}
	return x
}
```

</div>
</div>

The popped slot is emptied on purpose. In a language with a garbage collector, a leftover reference in an unused slot keeps the object alive long after you thought it was gone.

### Build 4: The middle

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def insert(self, at: int, x: object) -> None:
    if not 0 <= at <= self.length:  # at == length is fine: that is the end
        raise IndexError(at)
    self.push(x)  # make room at the end
    for i in range(self.length - 1, at, -1):  # from the back, or items overwrite each other
        self.block[i] = self.block[i - 1]
    self.block[at] = x

def remove(self, at: int) -> object:
    x = self.get(at)
    for i in range(at, self.length - 1):
        self.block[i] = self.block[i + 1]
    self.pop()
    return x

def swap_remove(self, at: int) -> object:
    """Fill the gap with the last item. Fast, and it changes the order."""
    x = self.get(at)
    self.block[at] = self.block[self.length - 1]
    self.pop()
    return x
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn insert(&mut self, at: usize, x: T) {
    assert!(at <= self.length, "index {at} out of range"); // at == length is the end
    self.push(x); // make room at the end
    for i in (at + 1..self.length).rev() {
        self.block.swap(i, i - 1); // x travels from the back to its place
    }
}

fn remove(&mut self, at: usize) -> Option<T> {
    for i in at..self.length.checked_sub(1)? {
        self.block.swap(i, i + 1);
    }
    self.pop(4)
}

/// Fill the gap with the last item. Fast, and it changes the order.
fn swap_remove(&mut self, at: usize) -> Option<T> {
    self.block.swap(at, self.length.checked_sub(1)?);
    self.pop(4)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (a *DynamicArray[T]) Insert(at int, x T) {
	if at < 0 || at > a.length { // at == length is fine: that is the end
		panic(fmt.Sprintf("index %d out of range", at))
	}
	a.Push(x)                            // make room at the end
	for i := a.length - 1; i > at; i-- { // from the back, or items overwrite each other
		a.block[i] = a.block[i-1]
	}
	a.block[at] = x
}

func (a *DynamicArray[T]) Remove(at int) T {
	x := a.Get(at)
	for i := at; i < a.length-1; i++ {
		a.block[i] = a.block[i+1]
	}
	a.Pop(4)
	return x
}

// SwapRemove fills the gap with the last item. Fast, and it changes the order.
func (a *DynamicArray[T]) SwapRemove(at int) T {
	x := a.Get(at)
	a.block[at] = a.block[a.length-1]
	a.Pop(4)
	return x
}
```

</div>
</div>

The direction of the loop in `insert` matters. Going from the back, each item moves into a slot that has just been vacated. Going from the front, the first move overwrites the second item before it has been saved.

### Build 5: Put the claims to the test

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
a = DynamicArray()
for x in "abcde":
    a.push(x)
    print(f"push {x}: length {a.length}, capacity {len(a.block)}, copies {a.copies}")
a.insert(1, "X")
print("insert X at 1:", a.items())
a.remove(1)
print("remove at 1:  ", a.items())
a.swap_remove(1)
print("swap_remove 1:", a.items())
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut a = DynamicArray::new(|cap| 2 * cap);
for x in "abcde".chars() {
    a.push(x);
    println!(
        "push {x}: length {}, capacity {}, copies {}",
        a.length,
        a.block.len(),
        a.copies
    );
}
a.insert(1, 'X');
println!("insert X at 1: {}", items(&a));
a.remove(1);
println!("remove at 1:   {}", items(&a));
a.swap_remove(1);
println!("swap_remove 1: {}", items(&a));
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
a := New[string](double)
for _, x := range []string{"a", "b", "c", "d", "e"} {
	a.Push(x)
	fmt.Printf("push %s: length %d, capacity %d, copies %d\n", x, a.length, len(a.block), a.copies)
}
a.Insert(1, "X")
fmt.Println("insert X at 1:", items(a))
a.Remove(1)
fmt.Println("remove at 1:  ", items(a))
a.SwapRemove(1)
fmt.Println("swap_remove 1:", items(a))
```

</div>
</div>

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
policies = {
    "one more": lambda cap: cap + 1,
    "100 more": lambda cap: cap + 100,
    "an eighth more": lambda cap: cap + cap // 8 + 1,
    "double": lambda cap: 2 * cap,
}
for name, grow in policies.items():
    a = DynamicArray(grow)
    for x in range(10_000):
        a.push(x)
    print(f"{name}: {a.copies} copies, {len(a.block) - a.length} slots empty")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let policies: [(&str, fn(usize) -> usize); 4] = [
    ("one more", |cap| cap + 1),
    ("100 more", |cap| cap + 100),
    ("an eighth more", |cap| cap + cap / 8 + 1),
    ("double", |cap| 2 * cap),
];
for (name, grow) in policies {
    let mut a = DynamicArray::new(grow);
    for x in 0..10_000 {
        a.push(x);
    }
    println!(
        "{name}: {} copies, {} slots empty",
        a.copies,
        a.block.len() - a.length
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
policies := []struct {
	name string
	grow func(int) int
}{
	{"one more", func(c int) int { return c + 1 }},
	{"100 more", func(c int) int { return c + 100 }},
	{"an eighth more", func(c int) int { return c + c/8 + 1 }},
	{"double", double},
}
for _, p := range policies {
	a := New[int](p.grow)
	for x := range 10_000 {
		a.Push(x)
	}
	fmt.Printf("%s: %d copies, %d slots empty\n", p.name, a.copies, len(a.block)-a.length)
}
```

</div>
</div>

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
for shrink_at in [2, 4]:
    a = DynamicArray()
    for x in range(1025):  # one past a full block of 1024
        a.push(x)
    before = a.copies
    for _ in range(100):
        a.pop(shrink_at)
        a.push(0)
    print(f"shrink at 1/{shrink_at}: {a.copies - before} copies for 100 pop-push pairs")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
for shrink_at in [2, 4] {
    let mut a = DynamicArray::new(|cap| 2 * cap);
    for x in 0..1025 {
        a.push(x); // one past a full block of 1024
    }
    let before = a.copies;
    for _ in 0..100 {
        a.pop(shrink_at);
        a.push(0);
    }
    println!(
        "shrink at 1/{shrink_at}: {} copies for 100 pop-push pairs",
        a.copies - before
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
for _, shrinkAt := range []int{2, 4} {
	a := New[int](double)
	for x := range 1025 { // one past a full block of 1024
		a.Push(x)
	}
	before := a.copies
	for range 100 {
		a.Pop(shrinkAt)
		a.Push(0)
	}
	fmt.Printf("shrink at 1/%d: %d copies for 100 pop-push pairs\n", shrinkAt, a.copies-before)
}
```

</div>
</div>

### Check it

```text
push a: length 1, capacity 1, copies 0
push b: length 2, capacity 2, copies 1
push c: length 3, capacity 4, copies 3
push d: length 4, capacity 4, copies 3
push e: length 5, capacity 8, copies 7
insert X at 1: a X b c d e
remove at 1:   a b c d e
swap_remove 1: a e c d
one more: 49995000 copies, 0 slots empty
100 more: 495100 copies, 1 slots empty
an eighth more: 87487 copies, 975 slots empty
double: 16383 copies, 6384 slots empty
shrink at 1/2: 204800 copies for 100 pop-push pairs
shrink at 1/4: 0 copies for 100 pop-push pairs
```

The first five lines are Step 4. The four policies are the table in Step 5. The last two lines are Step 7: the same 200 calls cost 204,800 copies or none at all, depending on one number.

**Break 1: insert from the front.** In `insert`, change the loop to `range(at + 1, self.length)`, so that it runs forwards.

```text
insert X at 1: a X b b b b
```

The `b` was copied into the next slot, then that `b` into the one after, and so on until everything else was gone.

**Break 2: check against the capacity.** In `get`, compare `i` with `len(self.block)` in place of `self.length`, then ask a list of five letters for `get(6)`. You get `None`, or whatever used to be there, and no error. The program does not crash. It carries on with a value that is not in the list.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections.abc import Callable


class DynamicArray:
    def __init__(self, grow: Callable[[int], int] = lambda cap: 2 * cap) -> None:
        self.block: list[object] = [None]  # stands for one fixed-size piece of memory
        self.length = 0  # slots in use; len(self.block) is the capacity
        self.copies = 0  # so we can count the work
        self.grow = grow

    def move_to(self, capacity: int) -> None:
        """Ask for a new block and copy every item across."""
        bigger: list[object] = [None] * capacity
        for i in range(self.length):
            bigger[i] = self.block[i]
        self.copies += self.length
        self.block = bigger

    def push(self, x: object) -> None:
        if self.length == len(self.block):
            self.move_to(self.grow(self.length))
        self.block[self.length] = x
        self.length += 1

    def get(self, i: int) -> object:
        if not 0 <= i < self.length:  # the block may be longer than the list
            raise IndexError(i)
        return self.block[i]

    def pop(self, shrink_at: int = 4) -> object:
        x = self.get(self.length - 1)
        self.length -= 1
        self.block[self.length] = None  # let go of the item
        if 0 < self.length <= len(self.block) // shrink_at:
            self.move_to(len(self.block) // 2)
        return x

    def insert(self, at: int, x: object) -> None:
        if not 0 <= at <= self.length:  # at == length is fine: that is the end
            raise IndexError(at)
        self.push(x)  # make room at the end
        for i in range(self.length - 1, at, -1):  # from the back, or items overwrite each other
            self.block[i] = self.block[i - 1]
        self.block[at] = x

    def remove(self, at: int) -> object:
        x = self.get(at)
        for i in range(at, self.length - 1):
            self.block[i] = self.block[i + 1]
        self.pop()
        return x

    def swap_remove(self, at: int) -> object:
        """Fill the gap with the last item. Fast, and it changes the order."""
        x = self.get(at)
        self.block[at] = self.block[self.length - 1]
        self.pop()
        return x

    def items(self) -> str:
        return " ".join(str(x) for x in self.block[: self.length])


if __name__ == "__main__":
    a = DynamicArray()
    for x in "abcde":
        a.push(x)
        print(f"push {x}: length {a.length}, capacity {len(a.block)}, copies {a.copies}")
    a.insert(1, "X")
    print("insert X at 1:", a.items())
    a.remove(1)
    print("remove at 1:  ", a.items())
    a.swap_remove(1)
    print("swap_remove 1:", a.items())

    policies = {
        "one more": lambda cap: cap + 1,
        "100 more": lambda cap: cap + 100,
        "an eighth more": lambda cap: cap + cap // 8 + 1,
        "double": lambda cap: 2 * cap,
    }
    for name, grow in policies.items():
        a = DynamicArray(grow)
        for x in range(10_000):
            a.push(x)
        print(f"{name}: {a.copies} copies, {len(a.block) - a.length} slots empty")

    for shrink_at in [2, 4]:
        a = DynamicArray()
        for x in range(1025):  # one past a full block of 1024
            a.push(x)
        before = a.copies
        for _ in range(100):
            a.pop(shrink_at)
            a.push(0)
        print(f"shrink at 1/{shrink_at}: {a.copies - before} copies for 100 pop-push pairs")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct DynamicArray<T> {
    block: Box<[Option<T>]>, // one fixed-size piece of memory
    length: usize,           // slots in use; block.len() is the capacity
    copies: usize,           // so we can count the work
    grow: fn(usize) -> usize,
}

impl<T> DynamicArray<T> {
    fn new(grow: fn(usize) -> usize) -> Self {
        DynamicArray {
            block: Box::new([None]),
            length: 0,
            copies: 0,
            grow,
        }
    }

    /// Ask for a new block and move every item across.
    fn move_to(&mut self, capacity: usize) {
        let mut bigger: Box<[Option<T>]> = (0..capacity).map(|_| None).collect();
        for i in 0..self.length {
            bigger[i] = self.block[i].take();
        }
        self.copies += self.length;
        self.block = bigger;
    }

    fn push(&mut self, x: T) {
        if self.length == self.block.len() {
            self.move_to((self.grow)(self.length));
        }
        self.block[self.length] = Some(x);
        self.length += 1;
    }

    fn get(&self, i: usize) -> Option<&T> {
        self.block[..self.length].get(i)?.as_ref() // the block may be longer than the list
    }

    fn pop(&mut self, shrink_at: usize) -> Option<T> {
        self.length = self.length.checked_sub(1)?;
        let x = self.block[self.length].take();
        if 0 < self.length && self.length <= self.block.len() / shrink_at {
            self.move_to(self.block.len() / 2);
        }
        x
    }

    fn insert(&mut self, at: usize, x: T) {
        assert!(at <= self.length, "index {at} out of range"); // at == length is the end
        self.push(x); // make room at the end
        for i in (at + 1..self.length).rev() {
            self.block.swap(i, i - 1); // x travels from the back to its place
        }
    }

    fn remove(&mut self, at: usize) -> Option<T> {
        for i in at..self.length.checked_sub(1)? {
            self.block.swap(i, i + 1);
        }
        self.pop(4)
    }

    /// Fill the gap with the last item. Fast, and it changes the order.
    fn swap_remove(&mut self, at: usize) -> Option<T> {
        self.block.swap(at, self.length.checked_sub(1)?);
        self.pop(4)
    }
}

fn items(a: &DynamicArray<char>) -> String {
    let found: Vec<String> = (0..a.length)
        .filter_map(|i| a.get(i))
        .map(|c| c.to_string())
        .collect();
    found.join(" ")
}

fn main() {
    let mut a = DynamicArray::new(|cap| 2 * cap);
    for x in "abcde".chars() {
        a.push(x);
        println!(
            "push {x}: length {}, capacity {}, copies {}",
            a.length,
            a.block.len(),
            a.copies
        );
    }
    a.insert(1, 'X');
    println!("insert X at 1: {}", items(&a));
    a.remove(1);
    println!("remove at 1:   {}", items(&a));
    a.swap_remove(1);
    println!("swap_remove 1: {}", items(&a));

    let policies: [(&str, fn(usize) -> usize); 4] = [
        ("one more", |cap| cap + 1),
        ("100 more", |cap| cap + 100),
        ("an eighth more", |cap| cap + cap / 8 + 1),
        ("double", |cap| 2 * cap),
    ];
    for (name, grow) in policies {
        let mut a = DynamicArray::new(grow);
        for x in 0..10_000 {
            a.push(x);
        }
        println!(
            "{name}: {} copies, {} slots empty",
            a.copies,
            a.block.len() - a.length
        );
    }

    for shrink_at in [2, 4] {
        let mut a = DynamicArray::new(|cap| 2 * cap);
        for x in 0..1025 {
            a.push(x); // one past a full block of 1024
        }
        let before = a.copies;
        for _ in 0..100 {
            a.pop(shrink_at);
            a.push(0);
        }
        println!(
            "shrink at 1/{shrink_at}: {} copies for 100 pop-push pairs",
            a.copies - before
        );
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

type DynamicArray[T any] struct {
	block  []T // one fixed-size piece of memory; we never call append on it
	length int // slots in use; len(block) is the capacity
	copies int // so we can count the work
	grow   func(int) int
}

func New[T any](grow func(int) int) *DynamicArray[T] {
	return &DynamicArray[T]{block: make([]T, 1), grow: grow}
}

// moveTo asks for a new block and copies every item across.
func (a *DynamicArray[T]) moveTo(capacity int) {
	bigger := make([]T, capacity)
	for i := range a.length {
		bigger[i] = a.block[i]
	}
	a.copies += a.length
	a.block = bigger
}


func (a *DynamicArray[T]) Push(x T) {
	if a.length == len(a.block) {
		a.moveTo(a.grow(a.length))
	}
	a.block[a.length] = x
	a.length++
}

func (a *DynamicArray[T]) Get(i int) T {
	if i < 0 || i >= a.length { // the block may be longer than the list
		panic(fmt.Sprintf("index %d out of range", i))
	}
	return a.block[i]
}


func (a *DynamicArray[T]) Pop(shrinkAt int) T {
	x := a.Get(a.length - 1)
	a.length--
	var zero T
	a.block[a.length] = zero // let go of the item
	if 0 < a.length && a.length <= len(a.block)/shrinkAt {
		a.moveTo(len(a.block) / 2)
	}
	return x
}


func (a *DynamicArray[T]) Insert(at int, x T) {
	if at < 0 || at > a.length { // at == length is fine: that is the end
		panic(fmt.Sprintf("index %d out of range", at))
	}
	a.Push(x)                            // make room at the end
	for i := a.length - 1; i > at; i-- { // from the back, or items overwrite each other
		a.block[i] = a.block[i-1]
	}
	a.block[at] = x
}

func (a *DynamicArray[T]) Remove(at int) T {
	x := a.Get(at)
	for i := at; i < a.length-1; i++ {
		a.block[i] = a.block[i+1]
	}
	a.Pop(4)
	return x
}

// SwapRemove fills the gap with the last item. Fast, and it changes the order.
func (a *DynamicArray[T]) SwapRemove(at int) T {
	x := a.Get(at)
	a.block[at] = a.block[a.length-1]
	a.Pop(4)
	return x
}


func items(a *DynamicArray[string]) string {
	return strings.Join(a.block[:a.length], " ")
}

func double(capacity int) int { return 2 * capacity }

func main() {
	a := New[string](double)
	for _, x := range []string{"a", "b", "c", "d", "e"} {
		a.Push(x)
		fmt.Printf("push %s: length %d, capacity %d, copies %d\n", x, a.length, len(a.block), a.copies)
	}
	a.Insert(1, "X")
	fmt.Println("insert X at 1:", items(a))
	a.Remove(1)
	fmt.Println("remove at 1:  ", items(a))
	a.SwapRemove(1)
	fmt.Println("swap_remove 1:", items(a))

	policies := []struct {
		name string
		grow func(int) int
	}{
		{"one more", func(c int) int { return c + 1 }},
		{"100 more", func(c int) int { return c + 100 }},
		{"an eighth more", func(c int) int { return c + c/8 + 1 }},
		{"double", double},
	}
	for _, p := range policies {
		a := New[int](p.grow)
		for x := range 10_000 {
			a.Push(x)
		}
		fmt.Printf("%s: %d copies, %d slots empty\n", p.name, a.copies, len(a.block)-a.length)
	}

	for _, shrinkAt := range []int{2, 4} {
		a := New[int](double)
		for x := range 1025 { // one past a full block of 1024
			a.Push(x)
		}
		before := a.copies
		for range 100 {
			a.Pop(shrinkAt)
			a.Push(0)
		}
		fmt.Printf("shrink at 1/%d: %d copies for 100 pop-push pairs\n", shrinkAt, a.copies-before)
	}
}
```

</div>
</div>

Rust's version stores `Option<T>` in each slot so that an empty slot has an honest value. The real `Vec` uses uninitialised memory and `unsafe` code to avoid that, and the logic is the same.

## In your standard library

This is the default sequence in all three languages: `list` in Python, `Vec<T>` in Rust, and slices, `[]T`, in Go. Use it unless you have a reason not to.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
if __name__ == "__main__":
    a = [5, 2, 8]
    a.append(1)  # amortized O(1)
    a.extend([9, 9])  # several at once
    a.pop()  # from the end: O(1)
    a.insert(0, 7)  # O(n): everything shifts
    a[1], a[-1] = a[-1], a[1]
    a.pop()  # those two lines are swap_remove(1)
    print(a)  # [7, 9, 2, 8, 1]

    a = [x for x in a if x != 9]  # drop many items: build a new list, O(n)
    print(a)  # [7, 2, 8, 1]

    row = a[1:3]  # a slice is a copy
    row[0] = 100
    print(a, row)  # [7, 2, 8, 1] [100, 8]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn main() {
    let mut a = Vec::with_capacity(10); // size known in advance: no copying at all
    a.extend([5, 2, 8, 1, 9]);
    a.insert(0, 7); // O(n): everything shifts
    a.swap_remove(1); // O(1): the last item fills the gap
    println!("{a:?} capacity {}", a.capacity()); // [7, 9, 2, 8, 1] capacity 10

    a.retain(|&x| x != 9); // drop many items in one O(n) pass
    println!("{a:?}"); // [7, 2, 8, 1]

    let row = &mut a[1..3]; // a slice is a view into the same block
    row[0] = 100;
    println!("{a:?}"); // [7, 100, 8, 1]

    // let first = &a[0];
    // a.push(6);            // error[E0502]: the push might move the block
    // println!("{first}");  // while `first` still points into it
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
	a := make([]int, 0, 10) // size known in advance: no copying at all
	a = append(a, 5, 2, 8, 1, 9)
	a = slices.Insert(a, 0, 7) // O(n): everything shifts
	a[1] = a[len(a)-1]         // O(1) removal: the last item fills the gap
	a = a[:len(a)-1]
	fmt.Println(a, "capacity", cap(a)) // [7 9 2 8 1] capacity 10

	a = slices.DeleteFunc(a, func(x int) bool { return x == 9 }) // one O(n) pass
	fmt.Println(a)                                               // [7 2 8 1]

	row := a[1:3]          // a slice is a view into the same block...
	row = append(row, 100) // ...and there was spare capacity, so this overwrote a[3]
	fmt.Println(a, row)    // [7 2 8 100] [2 8 100]
}
```

</div>
</div>

Two things to take away.

**Reserve when you know the size.** `Vec::with_capacity(n)` and `make([]T, 0, n)` skip all the copying. In Python, `[0] * n` gives you a list of the right size in one go, and you fill it by index.

**Know whether a slice is a copy or a view.** Python copies. Rust gives you a view and refuses to let the original grow while the view is alive. Go gives you a view and lets you do anything, which is how the last line of the Go program destroyed `a[3]`: `row` had a length of 2 and spare capacity behind it, so `append` wrote into the block that `a` was still using. When you hand part of a slice to someone who may append, use `slices.Clone`, or write `a[1:3:3]`, which limits the capacity so that the first append must move.

## Put it to work

### Remove many items in one pass

*Drop every cancelled order from a list of 200,000.*

Calling `remove` for each one is quadratic, because each call shifts the rest. But think about where the survivors finally end up: the third survivor belongs at index 2. So walk the list once, and **write each survivor where it belongs**. The write position never overtakes the read position, so nothing is overwritten before it has been read.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def drop_zeros(a: list[int]) -> None:
    keep = 0  # everything before `keep` is finished
    for x in a:
        if x != 0:
            a[keep] = x
            keep += 1
    del a[keep:]


if __name__ == "__main__":
    a = [4, 0, 7, 0, 0, 1, 3]
    drop_zeros(a)
    print(a)  # [4, 7, 1, 3]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn drop_zeros(a: &mut Vec<i32>) {
    let mut keep = 0; // everything before `keep` is finished
    for i in 0..a.len() {
        if a[i] != 0 {
            a[keep] = a[i];
            keep += 1;
        }
    }
    a.truncate(keep);
}

fn main() {
    let mut a = vec![4, 0, 7, 0, 0, 1, 3];
    drop_zeros(&mut a);
    println!("{a:?}"); // [4, 7, 1, 3]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func dropZeros(a []int) []int {
	keep := 0 // everything before keep is finished
	for _, x := range a {
		if x != 0 {
			a[keep] = x
			keep++
		}
	}
	return a[:keep]
}

func main() {
	fmt.Println(dropZeros([]int{4, 0, 7, 0, 0, 1, 3})) // [4 7 1 3]
}
```

</div>
</div>

This read-and-write pair is the first of the [two pointers](/algorithms/lists/two-pointers/) patterns. It is what `retain` in Rust and `slices.DeleteFunc` in Go do for you.

### A grid in one block

*Store a map with rows and columns, and look at the cells around a given one.*

A list of lists works, but each row is a separate block somewhere in memory. Lay the rows end to end in one block and compute the index the way the hardware computes addresses: **skip `r` whole rows, then go `c` cells along**.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Grid:
    def __init__(self, rows: int, cols: int) -> None:
        self.rows, self.cols = rows, cols
        self.cells = [0] * (rows * cols)  # one block, one row after another

    def at(self, r: int, c: int) -> int:
        return r * self.cols + c  # skip r whole rows, then c cells

    def neighbours(self, r: int, c: int) -> int:
        """How many of the 8 cells around (r, c) are set."""
        total = 0
        for y in range(max(r - 1, 0), min(r + 2, self.rows)):
            for x in range(max(c - 1, 0), min(c + 2, self.cols)):
                if (y, x) != (r, c):
                    total += self.cells[self.at(y, x)]
        return total


if __name__ == "__main__":
    g = Grid(3, 4)
    for r, c in [(0, 1), (1, 1), (2, 3)]:
        g.cells[g.at(r, c)] = 1
    print("cell (2, 3) is index", g.at(2, 3))
    print("around (1, 2):", g.neighbours(1, 2))
    print("around the corner (0, 0):", g.neighbours(0, 0))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Grid {
    rows: usize,
    cols: usize,
    cells: Vec<u32>, // one block, one row after another
}

impl Grid {
    fn new(rows: usize, cols: usize) -> Self {
        Grid {
            rows,
            cols,
            cells: vec![0; rows * cols],
        }
    }

    fn at(&self, r: usize, c: usize) -> usize {
        r * self.cols + c // skip r whole rows, then c cells
    }

    /// How many of the 8 cells around (r, c) are set.
    fn neighbours(&self, r: usize, c: usize) -> u32 {
        let mut total = 0;
        for y in r.saturating_sub(1)..(r + 2).min(self.rows) {
            for x in c.saturating_sub(1)..(c + 2).min(self.cols) {
                if (y, x) != (r, c) {
                    total += self.cells[self.at(y, x)];
                }
            }
        }
        total
    }
}

fn main() {
    let mut g = Grid::new(3, 4);
    for (r, c) in [(0, 1), (1, 1), (2, 3)] {
        let i = g.at(r, c);
        g.cells[i] = 1;
    }
    println!("cell (2, 3) is index {}", g.at(2, 3));
    println!("around (1, 2): {}", g.neighbours(1, 2));
    println!("around the corner (0, 0): {}", g.neighbours(0, 0));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type Grid struct {
	rows, cols int
	cells      []int // one block, one row after another
}

func NewGrid(rows, cols int) *Grid {
	return &Grid{rows, cols, make([]int, rows*cols)}
}

func (g *Grid) at(r, c int) int { return r*g.cols + c } // skip r whole rows, then c cells

// neighbours counts how many of the 8 cells around (r, c) are set.
func (g *Grid) neighbours(r, c int) int {
	total := 0
	for y := max(r-1, 0); y < min(r+2, g.rows); y++ {
		for x := max(c-1, 0); x < min(c+2, g.cols); x++ {
			if y != r || x != c {
				total += g.cells[g.at(y, x)]
			}
		}
	}
	return total
}

func main() {
	g := NewGrid(3, 4)
	for _, p := range [][2]int{{0, 1}, {1, 1}, {2, 3}} {
		g.cells[g.at(p[0], p[1])] = 1
	}
	fmt.Println("cell (2, 3) is index", g.at(2, 3))
	fmt.Println("around (1, 2):", g.neighbours(1, 2))
	fmt.Println("around the corner (0, 0):", g.neighbours(0, 0))
}
```

</div>
</div>
{% endraw %}

```text
cell (2, 3) is index 11
around (1, 2): 3
around the corner (0, 0): 2
```

The layout tells you something about speed. Neighbours in a row are neighbours in memory, and neighbours in a column are a whole row apart. Summing an 8,192 × 8,192 grid in Rust took 60 ms going along the rows and between 770 and 930 ms going down the columns: the same additions, 13 times slower. **Put the row loop on the outside.**

## Where it is used

- **Everywhere, by default.** JSON arrays, query results, function arguments and command lines all end up in one.
- **Inside other structures.** A [heap](/data-structures/trees/heaps/) is an array read as a tree, a [hash table](/data-structures/hashing/hash-table/) is an array of slots, and a [ring buffer](/data-structures/lists/linked-list/circular-ring-buffer/) is an array read as a circle. All of them grow by doubling, for the reason in Step 4.
- **Strings under construction.** Go's `strings.Builder` and Rust's `String` are growing arrays of bytes. Joining strings with `+` in a loop is the grow-by-one policy of Step 3.
- **Data and graphics.** A NumPy array and an image are both flat blocks indexed like the grid above. That is what lets one instruction work on eight numbers at once.
- **Games.** Engines keep each kind of component in its own packed array and delete with swap remove, so that every frame is one straight walk through memory.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Almost any sequence, especially one you build once and read many times.
- You add and remove at the end.
- You need `a[i]`, or you loop over everything.
- You will sort it or binary search it.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Frequent insertion or removal at the front.
- Constant "is this value in here?" questions on a large list.
- A single slow append is unacceptable and you cannot reserve in advance.

</div>
</div>

## Drawbacks

- **Occasional slow appends.** The copy of a very large list can take milliseconds, and during it both blocks exist, so the memory use briefly triples.
- **Shifting.** Any change away from the end is `O(n)`. For a few hundred items it does not matter, because moving a block of memory is one of the fastest things a computer does. For a few hundred thousand it does.
- **Unused room.** Up to half of the capacity after a growth spurt, and more after many deletions if the library does not shrink by itself. Python's does. Rust's and Go's do not.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Add and remove at both ends | [Ring buffer](/data-structures/lists/linked-list/circular-ring-buffer/) (`deque`, `VecDeque`) | Both ends are `O(1)`, and it is still one block. |
| Look things up by value or by key | [Hash table](/data-structures/hashing/hash-table/) | `O(1)` on average, not a scan. |
| Keep it sorted while it changes | [Balanced tree](/data-structures/trees/red-black-tree/) or [B-tree](/data-structures/storage/b-tree/) | `O(log n)` insertion, no shifting. |
| Remove from the middle, holding a reference to the item | [Doubly linked list](/data-structures/lists/linked-list/doubly/) | Constant time, whatever the length. |
| A fixed number of items, known in advance | A plain array | `[T; N]` in Rust and `[N]T` in Go need no block of their own. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "in the order in which they came" | The order is the order of adding. A list keeps it without any work. |
| "the 17th one", "every third one" | You know the *place*. You do not have to look for anything. |
| "read it once, then go through it" | Built once, walked through many times. |
| "a picture", "a board", "rows and columns" | A grid is an array, too. |

**Change one sentence.** "Show all messages in the order in which they came." That is an array. "The newest one *first*." That is still an array, and you read it backwards. "Only the last hundred, and forget the others." Now it is a [ring buffer](/data-structures/lists/linked-list/circular-ring-buffer/).

**The question that decides.** Can I say *which place* I want? If you can only say *what* you want, look at the [hash table](/data-structures/hashing/hash-table/).

## Check yourself

<details class="check">
<summary>A list doubles when full. You push 1,000 items into an empty one. How many copies are made, and what is the final capacity?</summary>
<p>The moves happen at 1, 2, 4, … 512 items, so the copies are 1 + 2 + 4 + … + 512 = 1,023. The capacity is 1,024.</p>
</details>

<details class="check">
<summary>Would growing by a factor of 10 be faster than doubling?</summary>
<p>It copies less: between 0.1 and 1.1 copies per item, where doubling makes between 1 and 2. But right after a move, 90% of the block is empty. For big lists, running out of memory is a worse problem than the copying.</p>
</details>

<details class="check">
<summary>Why does growing by 1,000 slots at a time stay quadratic?</summary>
<p>The number of moves is <code>n / 1000</code>, and the average move copies <code>n / 2</code> items. The product is <code>n² / 2000</code>. The 1,000 divides the total and does not change how it grows.</p>
</details>

<details class="check">
<summary>You must remove 5,000 particular items from a list of 100,000, and the order matters. How?</summary>
<p>Put the 5,000 into a <a href="/data-structures/hashing/hash-table/">set</a> first, so that "must this one go?" is a single lookup. Then make one pass with a read and a write position, as in <code>drop_zeros</code>: 100,000 steps. Calling remove 5,000 times would shift about 50,000 items each time, 250 million steps. And without the set, every one of the 100,000 steps would search through a list of 5,000, which is worse still.</p>
</details>

## Practice

The expected results are in brackets.

1. **Reverse in place.** Reverse a list using no second list. (`a b c d e` becomes `e d c b a`)
2. **Merge into the gap.** `a` has room at the end for all of `b`, and both are sorted. Merge `b` into `a` without extra memory. (`2 5 9 . . .` and `1 5 7` give `1 2 5 5 7 9`)
3. **Rotate.** Move the last `k` items of a list to the front, in `O(n)` time and `O(1)` extra memory. (`a b c d e f g` with `k = 2` becomes `f g a b c d e`. With `k = 9`, it is the same)
4. **Remove duplicates** from a sorted list in place, and return the new length. (`1 1 2 3 3 3 5` gives 4, and the first four are `1 2 3 5`)
5. **Spiral.** Print a grid stored in one block in spiral order, from the outside in. Use the grid with 3 rows and 4 columns that holds the numbers 0 to 11, row by row. (`0 1 2 3 7 11 10 9 8 4 5 6`)
6. **No slow appends.** Design a list whose worst single append is `O(1)`, not just amortized. (No item is ever copied. With blocks of 1, 2, 4 and 8, item 9 is at place 2 in the last block.)
7. **Undo the pointer.** You keep the *index* of an item in several places. Other items are removed with swap remove. How do you keep those indexes right? (Add a, b, c and d, and remove b. Whoever keeps d must still find d.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Swap the first with the last, then move both inwards.</p>
<p><strong>2.</strong> Fill from the back. Compare the largest remaining item of each and write the bigger one at the end, where there is only empty room.</p>
<p><strong>3.</strong> Reverse the whole list, then reverse the first <code>k</code> and the rest separately. Try it with five letters on paper and see why it works.</p>
<p><strong>4.</strong> The compaction pattern. Keep an item when it differs from the last one you kept.</p>
<p><strong>5.</strong> Keep four boundaries, top, bottom, left and right, and move one of them inwards after each side. Take care at the end: when only one row or one column is left, you must not walk back over it.</p>
<p><strong>6.</strong> Do not copy: keep a list of blocks of sizes 1, 2, 4, 8 and so on, and work out from the index which block an item is in. Or start the new block early and copy two old items on each append.</p>
<p><strong>7.</strong> One extra table from item id to its current index. When swap remove moves the last item, update that item's one entry. This is called a slot map, and game engines are built on it.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
class Blocks:  # 6. blocks of 1, 2, 4, 8 ... places, and nothing is ever copied
    def __init__(self) -> None:
        self.blocks: list[list] = []
        self.count = 0

    def place(self, i: int) -> tuple[int, int]:
        block = (i + 1).bit_length() - 1  # 1 item, then 2, then 4 come before
        return block, i + 1 - 2**block

    def append(self, item: str) -> None:
        block, place = self.place(self.count)
        if block == len(self.blocks):
            self.blocks.append([None] * 2**block)
        self.blocks[block][place] = item
        self.count += 1

    def get(self, i: int) -> str:
        block, place = self.place(i)
        return self.blocks[block][place]


class Handles:  # 7. everybody keeps a number that never changes
    def __init__(self) -> None:
        self.items: list[tuple[int, str]] = []  # (number, item), without gaps
        self.where: dict[int, int] = {}  # number -> index, now
        self.next_number = 0

    def add(self, item: str) -> int:
        number, self.next_number = self.next_number, self.next_number + 1
        self.where[number] = len(self.items)
        self.items.append((number, item))
        return number

    def get(self, number: int) -> str:
        return self.items[self.where[number]][1]

    def remove(self, number: int) -> None:
        gap, last = self.where.pop(number), self.items.pop()
        if gap < len(self.items):  # it was not the last one itself
            self.items[gap] = last
            self.where[last[0]] = gap  # the only one that has moved


# 1. between two places
def reverse(items: list, first: int, last: int) -> None:
    while first < last:
        items[first], items[last] = items[last], items[first]
        first, last = first + 1, last - 1


def merge_into(a: list, used: int, b: list) -> None:  # 2. fill from the back
    i, j = used - 1, len(b) - 1
    for write in range(used + len(b) - 1, -1, -1):
        if j < 0:
            return  # what is left of `a` stands in the right place already
        if i >= 0 and a[i] > b[j]:
            a[write], i = a[i], i - 1
        else:
            a[write], j = b[j], j - 1


def rotate(items: list, k: int) -> None:  # 3. turn round all, then both parts
    k %= len(items)
    reverse(items, 0, len(items) - 1)
    reverse(items, 0, k - 1)
    reverse(items, k, len(items) - 1)


# 4. keep what differs from the last kept
def without_doubles(items: list) -> int:
    kept = 0
    for item in items:
        if kept == 0 or item != items[kept - 1]:
            items[kept] = item
            kept += 1
    return kept


def spiral(cells: list, rows: int, columns: int) -> list:  # 5. four boundaries
    out = []
    top, bottom, left, right = 0, rows - 1, 0, columns - 1
    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            out.append(cells[top * columns + c])
        for r in range(top + 1, bottom + 1):
            out.append(cells[r * columns + right])
        # otherwise we would walk back over it
        if top < bottom and left < right:
            for c in range(right - 1, left - 1, -1):
                out.append(cells[bottom * columns + c])
            for r in range(bottom - 1, top, -1):
                out.append(cells[r * columns + left])
        top, bottom, left, right = top + 1, bottom - 1, left + 1, right - 1
    return out


if __name__ == "__main__":
    letters = list("abcde")
    reverse(letters, 0, 4)
    print(*letters)
    a = [2, 5, 9, None, None, None]
    merge_into(a, 3, [1, 5, 7])
    print(*a)
    for k in (2, 9):
        letters = list("abcdefg")
        rotate(letters, k)
        print(*letters)
    numbers = [1, 1, 2, 3, 3, 3, 5]
    kept = without_doubles(numbers)
    print(kept, numbers[:kept])
    print(*spiral(list(range(12)), 3, 4))
    blocks = Blocks()
    for letter in "abcdefghij":
        blocks.append(letter)
    sizes = [len(block) for block in blocks.blocks]
    print(blocks.get(9), blocks.place(9), sizes)
    room = Handles()
    a, b, c, d = (room.add(letter) for letter in "abcd")
    room.remove(b)
    print(room.get(a), room.get(c), room.get(d), room.items)
```

In exercise 6, the outer list of blocks grows too, but it stays tiny: 30 blocks hold a billion items. Real systems reserve such a block without filling it, so that one append really takes constant time.

</details>
