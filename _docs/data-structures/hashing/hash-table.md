---
title: Hash Table
description: How a dictionary finds one key among a million without searching. Turn text into an index, survive the collisions, keep the table sparse, and know exactly when the promise of constant time breaks.
level: Beginner
time: 45 min
prereqs:
  - /data-structures/foundations/dynamic-array/
next:
  - /data-structures/hashing/lru-cache/
  - /data-structures/hashing/bloom-filter/
  - /algorithms/lists/sliding-window/
---

## The problem

A shop has a million products and each has a code such as `KX-4471`. The till scans a code and needs the price. Now.

Put the products in a list and the till reads half a million codes on average before it finds the right one. In Python that took 4 ms per lookup. Sort them, and [binary search](/algorithms/searching/binary-search/) needs 20 looks, which is much better, and every new product has to be slotted into its place.

Look at how an array does it. Give an array the *number* 471,002, and it does not search at all. It multiplies and goes straight there. If only product codes were small numbers! So that is the question: **can we turn any key at all into a small number, and use it as an index?**

## Building the idea

Our shop sells fruit, and the table has 8 slots, numbered 0 to 7.

### Step 1: Turn the key into a number

In a cloakroom, nobody searches for your coat. Your ticket says 37, and the coat is on hook 37. We need a rule that gives every key its hook.

Text is stored as bytes, and bytes are numbers, so any arithmetic on them gives a number. Then take the remainder after dividing by the number of slots, and you have an index:

```text
slot = hash(key) % 8
```

The rule is called a **hash function**. It must give the same answer for the same key every time. After that, what makes a good one?

Try adding up the letters. "stop", "pots" and "tops" get the same number, because adding forgets the order. Short words all give small numbers, crowded into a few slots. A good hash function **spreads**: change one letter, and the result jumps somewhere unrelated. With the one we will write below:

| Key | `hash(key)` | Slot of 8 |
| --- | --- | --- |
| fig | 3,253,017,052 | 4 |
| fih | 3,269,795,425 | 1 |
| stop | 3,411,196,995 | 3 |
| pots | 2,397,789,545 | 1 |

### Step 2: Two keys want the same slot

Here are five fruits and the slots they are given: apple 7, grape 7, plum 0, fig 4, banana 1. Apple and grape both want slot 7. That is a **collision**.

You might hope that with enough slots this will not happen. It will. In a room of 23 people, it is more likely than not that two share a birthday, though the year has 365 days. In the same way, 1,200 keys in a *million* slots will probably collide somewhere. So a hash table is not a way to avoid collisions. **A hash table is a plan for what to do about them.** There are two plans.

**Plan A: a list in every slot.** Slot 7 holds a small list with apple and grape in it. To look up grape, go to slot 7 and walk its list. This is called **chaining**. It is simple, and each item costs an extra allocation and an arrow.

**Plan B: take the next free slot.** Apple sits in 7. Grape wants 7, finds it taken, and tries the next one. After 7 comes 0, round the corner, and that is free:

```text
slot:    0      1     2      3    4     5    6    7
      [ grape   .     .      .    .     .    .   apple ]
```

This is called **open addressing**, and trying the next slot is **linear probing**. Now plum wants slot 0. It is taken, so plum goes to 1. Then banana wants 1 and goes to 2:

```text
      [ grape  plum  banana  .   fig    .    .   apple ]
```

We follow plan B, since it is what Python, Rust and Go do today. Everything stays in one block of memory, and "the next slot" is right next door, which processors love.

### Step 3: How to look something up

Where is plum? Its hash says 0. Slot 0 holds grape. That does not mean plum is absent. It may have been pushed along. So follow the same path that an insertion would take: 0, then 1, and there it is.

Where is lemon, whose hash says 2? Slot 2 holds banana. Slot 3 is **empty**, so stop. If lemon had ever been stored, it would have taken slot 3 at the latest. **An empty slot is proof that the key is not here.**

This is why the table must store the key itself and not only the price. The hash tells you where to *start looking*. Only comparing the keys tells you that you have found it.

### Step 4: Deleting leaves a mark

Delete grape, and slot 0 becomes empty. Now look up plum: start at 0, see an empty slot, and stop. "No plum here." But plum is in slot 1!

By emptying slot 0, we broke the proof of Step 3. So do not empty it. Put a mark there that says *something was here, keep going*. It is called a **tombstone**.

```text
      [  x     plum  banana  .   fig    .    .   apple ]
```

A new key may reuse the slot. A search walks past it.

### Step 5: Keep the table partly empty

What happens as the table fills? Runs of taken slots grow and join up. A key that lands anywhere in a run must walk to its end and makes it longer still. This is **clustering**, and it does not get worse gradually. It explodes. Our program fills 65,536 slots to different levels and counts the slots looked at per lookup:

```text
full   looks if there   looks if not
 25%              1.2            1.4
 50%              1.5            2.4
 75%              2.4            8.3
 90%              5.0           55.9
 95%             11.9          217.4
```

At half full, everything is found in one or two looks. At 95 percent, finding that a key is *missing* takes over two hundred. The share of taken slots is called the **load factor**, and the whole promise of hash tables rests on keeping it down.

So when the table passes a limit, 70 percent here, make a new one **twice as big**. You cannot just copy the slots over, because `hash % 8` and `hash % 16` are different numbers. Every key must be placed again. It is a useful chore: in the bigger table, our fruits stop colliding altogether.

Is that not expensive? It is the argument of the [dynamic array](/data-structures/foundations/dynamic-array/) again. Doubling happens rarely enough that it adds only a constant amount per insertion.

Tombstones count as taken slots too, since searches must walk past them. Moving to a new table is also when they are swept away.

### Step 6: The two promises a key must keep

Everything above depends on two things that *you* are responsible for:

1. **Equal keys have equal hashes.** If `KX-4471` and `kx-4471` are equal in your program and hash differently, a search will start in the wrong place and miss.
2. **A key does not change while it is in the table.** If its content changes, so does its hash. The entry stays at the old slot while every search starts at the new one. The entry is there, and nobody can find it.

That is why Python refuses lists as keys, and why Go refuses slices.

### Step 7: When someone wants you to collide

"About one look" is an average over keys that spread well. What if they do not? In Python, the hash of a whole number is the remainder after dividing it by one fixed, very large number, 2⁶¹ − 1. So 5 has the hash 5, and so has 5 plus that number, and 5 plus twice that number. It is easy to make thousands of different numbers with the same hash. Here is the time to put them in a dict:

| Keys | Ordinary numbers | Numbers made to collide |
| --- | --- | --- |
| 1,000 | 0.04 ms | 6 ms |
| 5,000 | 0.19 ms | 150 ms |
| 20,000 | 0.78 ms | 2,471 ms |

Four times the keys, sixteen times the time. If those keys come from a web request, a stranger can stop your server with one small file. This is called **hash flooding**, and it was used against real sites. The defence is to mix a **secret random number**, chosen when the program starts, into every hash, so nobody outside can predict which keys collide. Python does this for text, and Rust and Go do it for everything. It is also why the order of a Rust or Go map differs from run to run.

## What people get wrong

- **"Lookups are `O(1)`, full stop."** On average, with a good hash and a table that is not too full. In the worst case every key collides and it is `O(n)`.
- **"Computing the hash is free."** It reads the whole key. For a key of a thousand letters, the hash is most of the work.
- **"Equal hash means equal key."** No. It means "look closer". Always compare the keys.
- **"A hash table keeps my items in order."** Go shuffles deliberately, and Rust varies from run to run. Python's `dict` remembers the order of *insertion*, which is still not sorted order.
- **"Finding the largest key is quick, since lookups are."** Nothing about the slots says anything about size. You must read them all.

## Try it yourself

{% include viz.html type="hash-map" %}

1. With **Separate chaining** selected, press **Run** and watch words that collide share a slot.
2. Switch to **Open addressing (linear probing)** and press **Run** on the same words. Find a word that ended up away from its own slot.
3. **Look up** a word that is not there. Which slot gave the proof?
4. **Delete** a word from the middle of a run, then look up one that was placed after it. The tombstone keeps it findable.
5. Use **Add key** until the table grows. Compare where the words sit before and after.

## Operations and their cost

| Operation | Average | Worst | Why |
| --- | --- | --- | --- |
| Look up, insert, delete | `O(1)` | `O(n)` | A few looks when the table is sparse. All keys in one run when it goes wrong. |
| Insert that causes a resize | `O(n)` | `O(n)` | Everything moves. Averaged over all insertions it is `O(1)`. |
| Go through all entries | `O(n + slots)` | | Empty slots have to be passed as well. |
| Smallest key, next key, a range of keys | `O(n)` | | The order was destroyed on purpose. |

"Constant" does not mean "instant". One lookup among a million text keys took about 0.5 µs in Python on the machine used here, nearly all of it waiting for memory: the slot is somewhere random, and so is the key it points to.

## Build it by hand

### Build 1: A hash function

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


def hash_of(key: str) -> int:
    """FNV-1a: mix in one byte at a time, so that every byte and its place count."""
    h = 0x811C9DC5
    for byte in key.encode():
        h = (h ^ byte) * 0x01000193 % 2**32
    return h ^ h >> 15  # stir the high bits into the low ones, which choose the slot
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// FNV-1a: mix in one byte at a time, so that every byte and its place count.
fn hash_of(key: &str) -> usize {
    let mut h: u32 = 0x811C9DC5;
    for byte in key.bytes() {
        h = (h ^ u32::from(byte)).wrapping_mul(0x01000193);
    }
    (h ^ h >> 15) as usize // stir the high bits into the low ones, which choose the slot
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// hashOf is FNV-1a: mix in one byte at a time, so that every byte and its place count.
func hashOf(key string) int {
	h := uint32(0x811C9DC5)
	for _, b := range []byte(key) {
		h = (h ^ uint32(b)) * 0x01000193
	}
	return int(h ^ h>>15) // stir the high bits into the low ones, which choose the slot
}
```

</div>
</div>

This one is called **FNV-1a**. For every byte it does two things: mix it in with [XOR](/data-structures/foundations/binary-numbers/) (written `^`), then multiply by a large odd number, which smears the change over the whole result. Because of the multiplication in between, "stop" and "pots" come out different.

The last line matters more than it looks. The remainder with 8 or 65,536 slots only looks at the *low* bits of the result, the ones at the right end, just as the remainder by 100 only looks at the last two digits. And multiplying never carries a change to the right: 123 × 7 = 861 and 923 × 7 = 6461 still end in the same two digits, although the numbers were different. So keys that differ further left would get the same slot. `h >> 15` pushes the high bits to the right end, and the XOR folds them in there. Without this line, the 95 percent row above says 1,111 looks where it now says 217.

### Build 2: The table

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
EMPTY, GONE = None, "GONE"  # never used, and used once but deleted


class HashMap:
    def __init__(self, slots: int = 8, max_load: float = 0.7) -> None:
        self.slots: list = [EMPTY] * slots  # each is EMPTY, GONE or [key, value]
        self.max_load = max_load
        self.count = 0  # live entries
        self.used = 0  # slots that are not EMPTY: live entries and GONE marks
        self.looks = 0  # how many slots we have looked at

    def __len__(self) -> int:
        return self.count
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
#[derive(Clone)]
enum Slot {
    Empty, // never used
    Gone,  // used once, but deleted
    Full(String, i32),
}
use Slot::{Empty, Full, Gone};

struct HashMap {
    slots: Vec<Slot>,
    max_load: f64,
    count: usize, // live entries
    used: usize,  // slots that are not Empty: live entries and Gone marks
    looks: usize, // how many slots we have looked at
}

impl HashMap {
    fn new(slots: usize, max_load: f64) -> Self {
        HashMap {
            slots: vec![Empty; slots],
            max_load,
            count: 0,
            used: 0,
            looks: 0,
        }
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type state byte

const (
	empty state = iota // never used
	gone               // used once, but deleted
	full
)

type slot struct {
	state state
	key   string
	value int
}

type HashMap struct {
	slots   []slot
	maxLoad float64
	count   int // live entries
	used    int // slots that are not empty: live entries and gone marks
	looks   int // how many slots we have looked at
}

func NewHashMap(slots int, maxLoad float64) *HashMap {
	return &HashMap{slots: make([]slot, slots), maxLoad: maxLoad}
}
```

</div>
</div>

There are three kinds of slot: never used, deleted, and full. Two counters are needed, because tombstones use up slots without being entries.

### Build 3: Find

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def find(self, key: str) -> int | None:
    """The slot that holds `key`, or None."""
    i = hash_of(key) % len(self.slots)
    while True:
        self.looks += 1
        slot = self.slots[i]
        if slot is EMPTY:
            return None  # had it been stored, it would be here or earlier
        if slot is not GONE and slot[0] == key:
            return i
        i = (i + 1) % len(self.slots)

def get(self, key: str) -> int | None:
    i = self.find(key)
    return None if i is None else self.slots[i][1]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The slot that holds `key`, if any.
fn find(&mut self, key: &str) -> Option<usize> {
    let mut i = hash_of(key) % self.slots.len();
    loop {
        self.looks += 1;
        match &self.slots[i] {
            Empty => return None, // had it been stored, it would be here or earlier
            Full(k, _) if k == key => return Some(i),
            _ => i = (i + 1) % self.slots.len(),
        }
    }
}

fn get(&mut self, key: &str) -> Option<i32> {
    let i = self.find(key)?;
    match self.slots[i] {
        Full(_, value) => Some(value),
        _ => None,
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// find returns the slot that holds key, or -1.
func (m *HashMap) find(key string) int {
	i := hashOf(key) % len(m.slots)
	for {
		m.looks++
		switch s := &m.slots[i]; {
		case s.state == empty:
			return -1 // had it been stored, it would be here or earlier
		case s.state == full && s.key == key:
			return i
		}
		i = (i + 1) % len(m.slots)
	}
}

func (m *HashMap) Get(key string) (value int, ok bool) {
	i := m.find(key)
	if i < 0 {
		return 0, false
	}
	return m.slots[i].value, true
}
```

</div>
</div>

Read it next to Step 3. There are three outcomes for a slot: empty means no, a match means yes, and anything else means keep walking. The loop always ends as long as at least one slot is empty, and the load limit makes sure of that.

### Build 4: Put

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def put(self, key: str, value: int) -> None:
    i = self.find(key)
    if i is not None:
        self.slots[i][1] = value
        return
    if self.used + 1 > self.max_load * len(self.slots):
        self.resize()
    self.place(key, value)

def place(self, key: str, value: int) -> None:
    """Store a key that is known to be new."""
    i = hash_of(key) % len(self.slots)
    while self.slots[i] is not EMPTY and self.slots[i] is not GONE:
        i = (i + 1) % len(self.slots)
    self.used += self.slots[i] is EMPTY  # True counts as 1
    self.count += 1
    self.slots[i] = [key, value]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn put(&mut self, key: &str, value: i32) {
    if let Some(i) = self.find(key) {
        self.slots[i] = Full(key.to_string(), value);
        return;
    }
    if (self.used + 1) as f64 > self.max_load * self.slots.len() as f64 {
        self.resize();
    }
    self.place(key.to_string(), value);
}

/// Store a key that is known to be new.
fn place(&mut self, key: String, value: i32) {
    let mut i = hash_of(&key) % self.slots.len();
    while matches!(self.slots[i], Full(..)) {
        i = (i + 1) % self.slots.len();
    }
    self.used += usize::from(matches!(self.slots[i], Empty));
    self.count += 1;
    self.slots[i] = Full(key, value);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (m *HashMap) Put(key string, value int) {
	if i := m.find(key); i >= 0 {
		m.slots[i].value = value
		return
	}
	if float64(m.used+1) > m.maxLoad*float64(len(m.slots)) {
		m.resize()
	}
	m.place(key, value)
}

// place stores a key that is known to be new.
func (m *HashMap) place(key string, value int) {
	i := hashOf(key) % len(m.slots)
	for m.slots[i].state == full {
		i = (i + 1) % len(m.slots)
	}
	if m.slots[i].state == empty {
		m.used++
	}
	m.count++
	m.slots[i] = slot{full, key, value}
}
```

</div>
</div>

First find out whether the key is there already. If you skip that and take the first free slot, a tombstone near the start of the path could end up with a second copy of a key that lives further along.

### Build 5: Resize

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def resize(self) -> None:
    old = self.slots
    busy = self.count + 1 > self.max_load * len(old) / 2
    self.slots = [EMPTY] * (2 * len(old) if busy else len(old))
    self.count = self.used = 0
    for slot in old:
        if slot is not EMPTY and slot is not GONE:
            self.place(*slot)  # the slot number depends on the size, so all move
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn resize(&mut self) {
    let size = self.slots.len();
    let busy = (self.count + 1) as f64 > self.max_load * size as f64 / 2.0;
    let fresh = vec![Empty; if busy { 2 * size } else { size }];
    let old = std::mem::replace(&mut self.slots, fresh);
    (self.count, self.used) = (0, 0);
    for slot in old {
        if let Full(key, value) = slot {
            self.place(key, value); // the slot number depends on the size, so all move
        }
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (m *HashMap) resize() {
	old, size := m.slots, len(m.slots)
	if float64(m.count+1) > m.maxLoad*float64(size)/2 {
		size *= 2
	}
	m.slots = make([]slot, size)
	m.count, m.used = 0, 0
	for _, s := range old {
		if s.state == full {
			m.place(s.key, s.value) // the slot number depends on the size, so all move
		}
	}
}
```

</div>
</div>

If most of the taken slots were tombstones, a table of the same size is enough. That is what `busy` checks.

### Build 6: Delete

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def delete(self, key: str) -> bool:
    i = self.find(key)
    if i is None:
        return False
    self.slots[i] = GONE  # not EMPTY: others may have walked past here
    self.count -= 1
    return True

def show(self, label: str) -> None:
    names = ["." if s is EMPTY else "x" if s is GONE else s[0] for s in self.slots]
    print(f"{label:<13} [{' '.join(names)}]")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn delete(&mut self, key: &str) -> bool {
    let Some(i) = self.find(key) else {
        return false;
    };
    self.slots[i] = Gone; // not Empty: others may have walked past here
    self.count -= 1;
    true
}

fn show(&self, label: &str) {
    let names: Vec<_> = self
        .slots
        .iter()
        .map(|slot| match slot {
            Empty => ".",
            Gone => "x",
            Full(key, _) => key,
        })
        .collect();
    println!("{label:<13} [{}]", names.join(" "));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (m *HashMap) Delete(key string) bool {
	i := m.find(key)
	if i < 0 {
		return false
	}
	m.slots[i] = slot{state: gone} // not empty: others may have walked past here
	m.count--
	return true
}

func (m *HashMap) Show(label string) {
	names := make([]string, len(m.slots))
	for i, s := range m.slots {
		names[i] = [...]string{".", "x", s.key}[s.state]
	}
	fmt.Printf("%-13s [%s]\n", label, strings.Join(names, " "))
}
```

</div>
</div>

`show` prints the slots in order, with a dot for an empty one and an `x` for a tombstone.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
prices = HashMap()
for i, fruit in enumerate(["apple", "grape", "plum", "fig", "banana"]):
    prices.put(fruit, 10 + i)
    prices.show(f"put {fruit}")
prices.delete("grape")
prices.show("delete grape")
print("plum costs", prices.get("plum"))
prices.put("lime", 15)
prices.show("put lime")
print("plum costs", prices.get("plum"), " fruits:", len(prices))

print("full   looks if there   looks if not")
for percent in (25, 50, 75, 90, 95):
    table = HashMap(slots=65_536, max_load=1)
    n = 65_536 * percent // 100
    for i in range(n):
        table.put(f"key {i}", i)
    row = []
    for first in (0, n):  # keys below n are there, and the ones from n on are not
        table.looks = 0
        for i in range(5_000):
            table.get(f"key {first + i * n // 5_000}")
        row.append(table.looks / 5_000)
    print(f"{percent:3}%  {row[0]:15.1f}  {row[1]:13.1f}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut prices = HashMap::new(8, 0.7);
for (i, fruit) in ["apple", "grape", "plum", "fig", "banana"]
    .iter()
    .enumerate()
{
    prices.put(fruit, 10 + i as i32);
    prices.show(&format!("put {fruit}"));
}
prices.delete("grape");
prices.show("delete grape");
println!("plum costs {}", prices.get("plum").unwrap());
prices.put("lime", 15);
prices.show("put lime");
println!(
    "plum costs {}  fruits: {}",
    prices.get("plum").unwrap(),
    prices.count
);

println!("full   looks if there   looks if not");
for percent in [25, 50, 75, 90, 95] {
    let mut table = HashMap::new(65_536, 1.0);
    let n = 65_536 * percent / 100;
    for i in 0..n {
        table.put(&format!("key {i}"), i as i32);
    }
    let mut row = [0.0; 2];
    for (column, first) in [0, n].into_iter().enumerate() {
        table.looks = 0; // keys below n are there, and the ones from n on are not
        for i in 0..5_000 {
            table.get(&format!("key {}", first + i * n / 5_000));
        }
        row[column] = table.looks as f64 / 5_000.0;
    }
    println!("{percent:3}%  {:15.1}  {:13.1}", row[0], row[1]);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
prices := NewHashMap(8, 0.7)
for i, fruit := range []string{"apple", "grape", "plum", "fig", "banana"} {
	prices.Put(fruit, 10+i)
	prices.Show("put " + fruit)
}
prices.Delete("grape")
prices.Show("delete grape")
cost, _ := prices.Get("plum")
fmt.Println("plum costs", cost)
prices.Put("lime", 15)
prices.Show("put lime")
cost, _ = prices.Get("plum")
fmt.Println("plum costs", cost, " fruits:", prices.count)

fmt.Println("full   looks if there   looks if not")
for _, percent := range []int{25, 50, 75, 90, 95} {
	table := NewHashMap(65_536, 1)
	n := 65_536 * percent / 100
	for i := range n {
		table.Put(fmt.Sprintf("key %d", i), i)
	}
	var row [2]float64
	for column, first := range []int{0, n} {
		table.looks = 0 // keys below n are there, and the ones from n on are not
		for i := range 5_000 {
			table.Get(fmt.Sprintf("key %d", first+i*n/5_000))
		}
		row[column] = float64(table.looks) / 5_000
	}
	fmt.Printf("%3d%%  %15.1f  %13.1f\n", percent, row[0], row[1])
}
```

</div>
</div>

```text
put apple     [. . . . . . . apple]
put grape     [grape . . . . . . apple]
put plum      [grape plum . . . . . apple]
put fig       [grape plum . . fig . . apple]
put banana    [grape plum banana . fig . . apple]
delete grape  [x plum banana . fig . . apple]
plum costs 12
put lime      [plum banana . . . . . apple . . lime . fig . . .]
plum costs 12  fruits: 5
full   looks if there   looks if not
 25%              1.2            1.4
 50%              1.5            2.4
 75%              2.4            8.3
 90%              5.0           55.9
 95%             11.9          217.4
```

An `x` is a tombstone. Follow plum: pushed to slot 1 by grape, still found after grape is gone, and finally in its own slot 0 after the table grows.

**Break it on purpose.**

**Break 1: really empty the slot.** In `delete`, write `EMPTY`.

```text
delete grape  [. plum banana . fig . . apple]
plum costs None
```

Plum is plainly there and the table swears that it is not. In a real program this appears as "sometimes, after deleting something, an unrelated customer disappears".

**Break 2: copy the slots when growing.** In `resize`, keep the lines up to the one that makes the new slots. Replace everything after it with a single line, `self.slots[: len(old)] = old`, so that every slot keeps its number.

```text
put lime      [x plum banana . fig . . apple . . lime . . . . .]
plum costs 12  fruits: 5
```

By chance, plum can still be found: its path starts at 0 in both sizes, and the tombstone there was copied as well, so the search walks on to slot 1. Ask for fig, whose slot is now 12, and it is lost. A test with one lucky key would pass.

**Break 3: use a lazy hash function.** Add up the bytes, in a table with 1,024 slots.

```text
full   looks if there   looks if not
 25%             81.3          187.4
 50%            198.1          438.1
```

Even a table that is one quarter full is slow. "key 12" and "key 21" collide, and so do "key 30" and all their relatives. **When a hash table is slow and not full, suspect the hash function.**

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


def hash_of(key: str) -> int:
    """FNV-1a: mix in one byte at a time, so that every byte and its place count."""
    h = 0x811C9DC5
    for byte in key.encode():
        h = (h ^ byte) * 0x01000193 % 2**32
    return h ^ h >> 15  # stir the high bits into the low ones, which choose the slot


EMPTY, GONE = None, "GONE"  # never used, and used once but deleted


class HashMap:
    def __init__(self, slots: int = 8, max_load: float = 0.7) -> None:
        self.slots: list = [EMPTY] * slots  # each is EMPTY, GONE or [key, value]
        self.max_load = max_load
        self.count = 0  # live entries
        self.used = 0  # slots that are not EMPTY: live entries and GONE marks
        self.looks = 0  # how many slots we have looked at

    def __len__(self) -> int:
        return self.count

    def find(self, key: str) -> int | None:
        """The slot that holds `key`, or None."""
        i = hash_of(key) % len(self.slots)
        while True:
            self.looks += 1
            slot = self.slots[i]
            if slot is EMPTY:
                return None  # had it been stored, it would be here or earlier
            if slot is not GONE and slot[0] == key:
                return i
            i = (i + 1) % len(self.slots)

    def get(self, key: str) -> int | None:
        i = self.find(key)
        return None if i is None else self.slots[i][1]

    def put(self, key: str, value: int) -> None:
        i = self.find(key)
        if i is not None:
            self.slots[i][1] = value
            return
        if self.used + 1 > self.max_load * len(self.slots):
            self.resize()
        self.place(key, value)

    def place(self, key: str, value: int) -> None:
        """Store a key that is known to be new."""
        i = hash_of(key) % len(self.slots)
        while self.slots[i] is not EMPTY and self.slots[i] is not GONE:
            i = (i + 1) % len(self.slots)
        self.used += self.slots[i] is EMPTY  # True counts as 1
        self.count += 1
        self.slots[i] = [key, value]

    def resize(self) -> None:
        old = self.slots
        busy = self.count + 1 > self.max_load * len(old) / 2
        self.slots = [EMPTY] * (2 * len(old) if busy else len(old))
        self.count = self.used = 0
        for slot in old:
            if slot is not EMPTY and slot is not GONE:
                self.place(*slot)  # the slot number depends on the size, so all move

    def delete(self, key: str) -> bool:
        i = self.find(key)
        if i is None:
            return False
        self.slots[i] = GONE  # not EMPTY: others may have walked past here
        self.count -= 1
        return True

    def show(self, label: str) -> None:
        names = ["." if s is EMPTY else "x" if s is GONE else s[0] for s in self.slots]
        print(f"{label:<13} [{' '.join(names)}]")


if __name__ == "__main__":
    prices = HashMap()
    for i, fruit in enumerate(["apple", "grape", "plum", "fig", "banana"]):
        prices.put(fruit, 10 + i)
        prices.show(f"put {fruit}")
    prices.delete("grape")
    prices.show("delete grape")
    print("plum costs", prices.get("plum"))
    prices.put("lime", 15)
    prices.show("put lime")
    print("plum costs", prices.get("plum"), " fruits:", len(prices))

    print("full   looks if there   looks if not")
    for percent in (25, 50, 75, 90, 95):
        table = HashMap(slots=65_536, max_load=1)
        n = 65_536 * percent // 100
        for i in range(n):
            table.put(f"key {i}", i)
        row = []
        for first in (0, n):  # keys below n are there, and the ones from n on are not
            table.looks = 0
            for i in range(5_000):
                table.get(f"key {first + i * n // 5_000}")
            row.append(table.looks / 5_000)
        print(f"{percent:3}%  {row[0]:15.1f}  {row[1]:13.1f}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// FNV-1a: mix in one byte at a time, so that every byte and its place count.
fn hash_of(key: &str) -> usize {
    let mut h: u32 = 0x811C9DC5;
    for byte in key.bytes() {
        h = (h ^ u32::from(byte)).wrapping_mul(0x01000193);
    }
    (h ^ h >> 15) as usize // stir the high bits into the low ones, which choose the slot
}

#[derive(Clone)]
enum Slot {
    Empty, // never used
    Gone,  // used once, but deleted
    Full(String, i32),
}
use Slot::{Empty, Full, Gone};

struct HashMap {
    slots: Vec<Slot>,
    max_load: f64,
    count: usize, // live entries
    used: usize,  // slots that are not Empty: live entries and Gone marks
    looks: usize, // how many slots we have looked at
}

impl HashMap {
    fn new(slots: usize, max_load: f64) -> Self {
        HashMap {
            slots: vec![Empty; slots],
            max_load,
            count: 0,
            used: 0,
            looks: 0,
        }
    }

    /// The slot that holds `key`, if any.
    fn find(&mut self, key: &str) -> Option<usize> {
        let mut i = hash_of(key) % self.slots.len();
        loop {
            self.looks += 1;
            match &self.slots[i] {
                Empty => return None, // had it been stored, it would be here or earlier
                Full(k, _) if k == key => return Some(i),
                _ => i = (i + 1) % self.slots.len(),
            }
        }
    }

    fn get(&mut self, key: &str) -> Option<i32> {
        let i = self.find(key)?;
        match self.slots[i] {
            Full(_, value) => Some(value),
            _ => None,
        }
    }

    fn put(&mut self, key: &str, value: i32) {
        if let Some(i) = self.find(key) {
            self.slots[i] = Full(key.to_string(), value);
            return;
        }
        if (self.used + 1) as f64 > self.max_load * self.slots.len() as f64 {
            self.resize();
        }
        self.place(key.to_string(), value);
    }

    /// Store a key that is known to be new.
    fn place(&mut self, key: String, value: i32) {
        let mut i = hash_of(&key) % self.slots.len();
        while matches!(self.slots[i], Full(..)) {
            i = (i + 1) % self.slots.len();
        }
        self.used += usize::from(matches!(self.slots[i], Empty));
        self.count += 1;
        self.slots[i] = Full(key, value);
    }

    fn resize(&mut self) {
        let size = self.slots.len();
        let busy = (self.count + 1) as f64 > self.max_load * size as f64 / 2.0;
        let fresh = vec![Empty; if busy { 2 * size } else { size }];
        let old = std::mem::replace(&mut self.slots, fresh);
        (self.count, self.used) = (0, 0);
        for slot in old {
            if let Full(key, value) = slot {
                self.place(key, value); // the slot number depends on the size, so all move
            }
        }
    }

    fn delete(&mut self, key: &str) -> bool {
        let Some(i) = self.find(key) else {
            return false;
        };
        self.slots[i] = Gone; // not Empty: others may have walked past here
        self.count -= 1;
        true
    }

    fn show(&self, label: &str) {
        let names: Vec<_> = self
            .slots
            .iter()
            .map(|slot| match slot {
                Empty => ".",
                Gone => "x",
                Full(key, _) => key,
            })
            .collect();
        println!("{label:<13} [{}]", names.join(" "));
    }
}

fn main() {
    let mut prices = HashMap::new(8, 0.7);
    for (i, fruit) in ["apple", "grape", "plum", "fig", "banana"]
        .iter()
        .enumerate()
    {
        prices.put(fruit, 10 + i as i32);
        prices.show(&format!("put {fruit}"));
    }
    prices.delete("grape");
    prices.show("delete grape");
    println!("plum costs {}", prices.get("plum").unwrap());
    prices.put("lime", 15);
    prices.show("put lime");
    println!(
        "plum costs {}  fruits: {}",
        prices.get("plum").unwrap(),
        prices.count
    );

    println!("full   looks if there   looks if not");
    for percent in [25, 50, 75, 90, 95] {
        let mut table = HashMap::new(65_536, 1.0);
        let n = 65_536 * percent / 100;
        for i in 0..n {
            table.put(&format!("key {i}"), i as i32);
        }
        let mut row = [0.0; 2];
        for (column, first) in [0, n].into_iter().enumerate() {
            table.looks = 0; // keys below n are there, and the ones from n on are not
            for i in 0..5_000 {
                table.get(&format!("key {}", first + i * n / 5_000));
            }
            row[column] = table.looks as f64 / 5_000.0;
        }
        println!("{percent:3}%  {:15.1}  {:13.1}", row[0], row[1]);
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

// hashOf is FNV-1a: mix in one byte at a time, so that every byte and its place count.
func hashOf(key string) int {
	h := uint32(0x811C9DC5)
	for _, b := range []byte(key) {
		h = (h ^ uint32(b)) * 0x01000193
	}
	return int(h ^ h>>15) // stir the high bits into the low ones, which choose the slot
}

type state byte

const (
	empty state = iota // never used
	gone               // used once, but deleted
	full
)

type slot struct {
	state state
	key   string
	value int
}

type HashMap struct {
	slots   []slot
	maxLoad float64
	count   int // live entries
	used    int // slots that are not empty: live entries and gone marks
	looks   int // how many slots we have looked at
}

func NewHashMap(slots int, maxLoad float64) *HashMap {
	return &HashMap{slots: make([]slot, slots), maxLoad: maxLoad}
}

// find returns the slot that holds key, or -1.
func (m *HashMap) find(key string) int {
	i := hashOf(key) % len(m.slots)
	for {
		m.looks++
		switch s := &m.slots[i]; {
		case s.state == empty:
			return -1 // had it been stored, it would be here or earlier
		case s.state == full && s.key == key:
			return i
		}
		i = (i + 1) % len(m.slots)
	}
}

func (m *HashMap) Get(key string) (value int, ok bool) {
	i := m.find(key)
	if i < 0 {
		return 0, false
	}
	return m.slots[i].value, true
}

func (m *HashMap) Put(key string, value int) {
	if i := m.find(key); i >= 0 {
		m.slots[i].value = value
		return
	}
	if float64(m.used+1) > m.maxLoad*float64(len(m.slots)) {
		m.resize()
	}
	m.place(key, value)
}

// place stores a key that is known to be new.
func (m *HashMap) place(key string, value int) {
	i := hashOf(key) % len(m.slots)
	for m.slots[i].state == full {
		i = (i + 1) % len(m.slots)
	}
	if m.slots[i].state == empty {
		m.used++
	}
	m.count++
	m.slots[i] = slot{full, key, value}
}

func (m *HashMap) resize() {
	old, size := m.slots, len(m.slots)
	if float64(m.count+1) > m.maxLoad*float64(size)/2 {
		size *= 2
	}
	m.slots = make([]slot, size)
	m.count, m.used = 0, 0
	for _, s := range old {
		if s.state == full {
			m.place(s.key, s.value) // the slot number depends on the size, so all move
		}
	}
}

func (m *HashMap) Delete(key string) bool {
	i := m.find(key)
	if i < 0 {
		return false
	}
	m.slots[i] = slot{state: gone} // not empty: others may have walked past here
	m.count--
	return true
}

func (m *HashMap) Show(label string) {
	names := make([]string, len(m.slots))
	for i, s := range m.slots {
		names[i] = [...]string{".", "x", s.key}[s.state]
	}
	fmt.Printf("%-13s [%s]\n", label, strings.Join(names, " "))
}

func main() {
	prices := NewHashMap(8, 0.7)
	for i, fruit := range []string{"apple", "grape", "plum", "fig", "banana"} {
		prices.Put(fruit, 10+i)
		prices.Show("put " + fruit)
	}
	prices.Delete("grape")
	prices.Show("delete grape")
	cost, _ := prices.Get("plum")
	fmt.Println("plum costs", cost)
	prices.Put("lime", 15)
	prices.Show("put lime")
	cost, _ = prices.Get("plum")
	fmt.Println("plum costs", cost, " fruits:", prices.count)

	fmt.Println("full   looks if there   looks if not")
	for _, percent := range []int{25, 50, 75, 90, 95} {
		table := NewHashMap(65_536, 1)
		n := 65_536 * percent / 100
		for i := range n {
			table.Put(fmt.Sprintf("key %d", i), i)
		}
		var row [2]float64
		for column, first := range []int{0, n} {
			table.looks = 0 // keys below n are there, and the ones from n on are not
			for i := range 5_000 {
				table.Get(fmt.Sprintf("key %d", first+i*n/5_000))
			}
			row[column] = float64(table.looks) / 5_000
		}
		fmt.Printf("%3d%%  %15.1f  %13.1f\n", percent, row[0], row[1])
	}
}
```

</div>
</div>

## In your standard library

Every language has an excellent one built in. You will use it more than any other structure except the array.

| | Python `dict` | Rust `HashMap` | Go `map` |
| --- | --- | --- | --- |
| Make one | `{}` | `HashMap::new()` | `map[K]V{}` |
| Missing key | `d[k]` raises, `d.get(k, 0)` gives a default | `get` returns an `Option` | Gives the zero value. `v, ok := m[k]` tells you which. |
| Count | `Counter`, or `defaultdict(int)` | `*m.entry(k).or_insert(0) += 1` | `m[k]++` |
| Delete | `del d[k]`, `d.pop(k, None)` | `m.remove(&k)` | `delete(m, k)` |
| Order when looping | As inserted | None, varies | None, shuffled on purpose |
| Keys may be | Anything hashable: text, numbers, tuples of those | Anything with `Hash` and `Eq` | Anything you can compare with `==` |
| Only keys | `set` | `HashSet` | `map[K]struct{}` |

How the real ones differ from yours:

- **Python** keeps the entries in a separate array in the order they arrived, and the hash table holds only small numbers that point into it. That is why looping is fast and in order of insertion, and it uses less memory too.
- **Rust and Go** (since Go 1.24) use a design known as a **Swiss table**. It keeps one extra byte per slot with 7 bits of the hash, side by side in groups. One processor instruction compares a whole group of 8 or 16 of these bytes at once. So a lookup rules out nearly all wrong slots without touching a single key, and the table can be 7/8 full and still be fast.

[Dictionaries](/languages/dictionaries/) in the languages track shows all everyday operations side by side.

## Put it to work

A hash table turns "search for it" into "know it". Whenever a loop contains another loop that looks something up, think of one.

### Find the pair that adds up

*A voucher is worth exactly 500. Which two items cost 500 together?*

Trying every pair is `n²/2` checks. Turn the question round. When you are looking at an item of 240, you do not need "some other item". You need one that costs exactly **260**. Has there been one? That is a lookup.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def pair_with_sum(numbers: list[int], target: int) -> tuple[int, int] | None:
    seen: dict[int, int] = {}  # number -> where it was
    for i, n in enumerate(numbers):
        if target - n in seen:
            return seen[target - n], i
        seen[n] = i
    return None


if __name__ == "__main__":
    prices = [310, 145, 260, 90, 420, 240]
    print("spend exactly 500:", pair_with_sum(prices, 500))
    print("spend exactly 180:", pair_with_sum(prices, 180))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

fn pair_with_sum(numbers: &[i32], target: i32) -> Option<(usize, usize)> {
    let mut seen = HashMap::new(); // number -> where it was
    for (i, &n) in numbers.iter().enumerate() {
        if let Some(&j) = seen.get(&(target - n)) {
            return Some((j, i));
        }
        seen.insert(n, i);
    }
    None
}

fn main() {
    let prices = [310, 145, 260, 90, 420, 240];
    for target in [500, 180] {
        match pair_with_sum(&prices, target) {
            Some(pair) => println!("spend exactly {target}: {pair:?}"),
            None => println!("spend exactly {target}: None"),
        }
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func pairWithSum(numbers []int, target int) (i, j int, ok bool) {
	seen := map[int]int{} // number -> where it was
	for j, n := range numbers {
		if i, ok := seen[target-n]; ok {
			return i, j, true
		}
		seen[n] = j
	}
	return 0, 0, false
}

func main() {
	prices := []int{310, 145, 260, 90, 420, 240}
	for _, target := range []int{500, 180} {
		if i, j, ok := pairWithSum(prices, target); ok {
			fmt.Printf("spend exactly %d: (%d, %d)\n", target, i, j)
		} else {
			fmt.Printf("spend exactly %d: None\n", target)
		}
	}
}
```

</div>
</div>

```text
spend exactly 500: (2, 5)
spend exactly 180: None
```

One pass, `O(n)`. Look up first and store afterwards, so that an item of 250 cannot be paired with itself. The pattern is "**have I seen what I need?**", and it solves a surprising number of problems.

### Group what belongs together

*Which of these words are made of the same letters?*

Comparing words in pairs is slow and awkward. The trick is to find a **key that is the same for everything that belongs together, and different for everything else**. For words with the same letters, that is the letters in sorted order.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import defaultdict


def anagrams(words: list[str]) -> list[list[str]]:
    groups: defaultdict[str, list[str]] = defaultdict(list)
    for word in words:
        groups["".join(sorted(word))].append(word)  # "stop" and "pots" -> "opst"
    return list(groups.values())


if __name__ == "__main__":
    words = ["stop", "night", "pots", "apple", "thing", "tops"]
    for group in sorted(anagrams(words)):
        print(*group)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

fn anagrams<'a>(words: &[&'a str]) -> Vec<Vec<&'a str>> {
    let mut groups: HashMap<Vec<char>, Vec<&str>> = HashMap::new();
    for &word in words {
        let mut key: Vec<char> = word.chars().collect();
        key.sort_unstable(); // "stop" and "pots" -> "opst"
        groups.entry(key).or_default().push(word);
    }
    groups.into_values().collect()
}

fn main() {
    let words = ["stop", "night", "pots", "apple", "thing", "tops"];
    let mut groups = anagrams(&words);
    groups.sort(); // the map gives them in no particular order
    for group in groups {
        println!("{}", group.join(" "));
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

func anagrams(words []string) map[string][]string {
	groups := map[string][]string{}
	for _, word := range words {
		letters := []rune(word)
		slices.Sort(letters) // "stop" and "pots" -> "opst"
		groups[string(letters)] = append(groups[string(letters)], word)
	}
	return groups
}

func main() {
	var lines []string
	for _, group := range anagrams([]string{"stop", "night", "pots", "apple", "thing", "tops"}) {
		lines = append(lines, strings.Join(group, " "))
	}
	slices.Sort(lines) // the map gives them in no particular order
	fmt.Println(strings.Join(lines, "\n"))
}
```

</div>
</div>

```text
apple
night thing
stop pots tops
```

Designing the key is the whole solution. The same idea groups log lines by hour (cut off the minutes), finds duplicate photos (a hash of the contents), or matches addresses (lower case, no spaces).

### Join two lists

*Orders carry a customer number. Print them with the customer's name.*

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
customers = [(7, "Ann"), (3, "Bob"), (9, "Cat")]
orders = [("tea", 3), ("cake", 7), ("milk", 3), ("rice", 5)]


def join(customers, orders):
    name_of = dict(customers)  # one pass to build
    for item, customer in orders:  # one pass to look up
        yield item, name_of.get(customer, "unknown")


if __name__ == "__main__":
    for item, name in join(customers, orders):
        print(f"{item:<5} {name}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

fn main() {
    let customers = [(7, "Ann"), (3, "Bob"), (9, "Cat")];
    let orders = [("tea", 3), ("cake", 7), ("milk", 3), ("rice", 5)];

    let name_of = HashMap::from(customers); // one pass to build
    for (item, customer) in orders {
        let name = name_of.get(&customer).unwrap_or(&"unknown"); // one pass to look up
        println!("{item:<5} {name}");
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type customer struct {
	id   int
	name string
}

type order struct {
	item     string
	customer int
}

func main() {
	customers := []customer{{7, "Ann"}, {3, "Bob"}, {9, "Cat"}}
	orders := []order{{"tea", 3}, {"cake", 7}, {"milk", 3}, {"rice", 5}}

	nameOf := make(map[int]string, len(customers)) // one pass to build
	for _, c := range customers {
		nameOf[c.id] = c.name
	}
	for _, o := range orders { // one pass to look up
		name, ok := nameOf[o.customer]
		if !ok {
			name = "unknown"
		}
		fmt.Printf("%-5s %s\n", o.item, name)
	}
}
```

</div>
</div>
{% endraw %}

```text
tea   Bob
cake  Ann
milk  Bob
rice  unknown
```

With 10,000 customers and a million orders, scanning the customers for each order is up to ten billion steps. Building a table first makes it about a million. Databases do precisely this and call it a **hash join**. If you see it in a query plan, this is what it means. They build the table from the *smaller* side, so that it fits in memory.

## Where it is used

- **In your language.** Python looks up every global name and most attributes in a dict. A running Python program does millions of lookups a second for its own purposes.
- **Database joins and grouping.** `GROUP BY` is the second problem above, and `JOIN` is the third.
- **Caches.** Redis and Memcached are, at heart, one huge hash table with a network connection.
- **Finding duplicates.** Backup tools cut files into pieces and use the hash of each piece as its key. A piece they have seen before is not stored again. Git names every file by a hash of its contents.
- **Compilers and routers.** Variable names to types, and network connections to their state.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- You look things up by an exact key.
- You count, group, or remove duplicates.
- You want to turn a loop inside a loop into two loops, one after the other.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- You need order: the smallest, the next, a range.
- You search by the beginning of a word, or for something similar.
- The keys are small whole numbers without gaps. An array is simpler and faster.
- There are only about ten items. Reading through them is just as quick.

</div>
</div>

## Drawbacks

- **No order at all.** Everything that asks "what comes next?" costs a full pass.
- **Memory.** Part of the table is always empty. A Python dict of a million whole numbers needs about 100 MB with its numbers, where a compact array of the values needs 8 MB.
- **A pause when it grows.** One unlucky insertion moves everything. If you know the size, ask for it at the start (`with_capacity` in Rust, `make(map[K]V, n)` in Go).
- **Jumps around in memory.** Every lookup goes somewhere random, so large tables run at the speed of memory and not of the processor.
- **Not safe to change from several threads at once.** Go even stops the program when it notices.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Keys in order, ranges, nearest key | [Balanced tree](/data-structures/trees/red-black-tree/), [B-tree](/data-structures/storage/b-tree/) or [skip list](/data-structures/lists/skip-lists/) | `O(log n)`, and sorted. |
| Keys that begin with something | [Trie](/data-structures/trees/trie/) | Shares the beginnings. |
| Small whole numbers as keys | [Dynamic array](/data-structures/foundations/dynamic-array/) or a [bitset](/data-structures/hashing/bitset/) | The key *is* the index. |
| "Is it in there?" for far too many keys | [Bloom filter](/data-structures/hashing/bloom-filter/) | About 10 bits per key, and it is sometimes wrong. |
| Throw out what has not been used | [LRU cache](/data-structures/hashing/lru-cache/) | A hash table and a list together. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "every name only once" | *Have I seen this one before?* |
| "how often does each one occur?" | One counter for each key. |
| "all orders of the same customer" | Collect by key. |
| "for each one, find the one that fits" | You can work out what the partner must look like. So look it up. |

**Change one sentence.** "Is 17 in the list?" A hash table. "Which number in the list is *closest* to 17?" A hash table knows only *equal* and *not equal*. For "closest", you need order: a sorted array, or a [balanced tree](/data-structures/trees/red-black-tree/).

**The question that decides.** Can I say *exactly* what I am looking for, letter by letter? Then a hash table finds it with one look.

## Check yourself

<details class="check">
<summary>In a table with 8 slots, keys A, B and C all hash to slot 6 and are added in that order, with linear probing. Where do they end up?</summary>
<p>A in 6, B in 7, and C in 0, round the corner.</p>
</details>

<details class="check">
<summary>You then delete B and look up C. What happens with a tombstone, and what without?</summary>
<p>With one: 6 holds A, 7 is a tombstone so keep going, 0 holds C. Without one: 6 holds A, 7 is empty, so the search stops and wrongly reports that C is missing.</p>
</details>

<details class="check">
<summary>Why can a table not simply be filled to 100 percent, so that no memory is wasted?</summary>
<p>The empty slot is what ends a search. With none left, a lookup for a missing key would go round for ever, and well before that point it takes hundreds of looks.</p>
</details>

<details class="check">
<summary>A class compares users by their email address, ignoring upper and lower case. Its hash function hashes the address as it is. What goes wrong?</summary>
<p><code>Ann@x.org</code> and <code>ann@x.org</code> are equal, but have different hashes. A search for one starts at a different slot than where the other was put, so it is not found. Hash the lower-case address.</p>
</details>

<details class="check">
<summary>You need to know if any number appears twice in a list of 50 million. Hash table or sorting?</summary>
<p>Both work. A set is <code>O(n)</code> and needs memory for 50 million entries, jumping all over it. Sorting is <code>O(n log n)</code>, can be done in place, and walks memory in order. For huge lists the sort is often as fast and uses far less memory. Measure.</p>
</details>

## Practice

The expected results are in brackets. For the first four, use the hash map or the set of your language.

1. **First letter that does not repeat.** In "swiss", it is `w`. (In "aabb", there is none)
2. **Same pattern.** Do "egg" and "add" have the same pattern? What about "foo" and "bar"? And "ab" and "cc"? (Yes, no, no)
3. **Longest run.** In `[100, 4, 200, 1, 3, 2]` the longest run of consecutive numbers is 1, 2, 3, 4. Find its length in `O(n)`, without sorting. (for these it is 4, and for `[1, 1, 1]` it is 1)
4. **Count the stretches.** How many stretches of a list add up to exactly `k`? Numbers may be negative. (`1 2 3` with `k = 3`: 2. And `1 -1 0` with `k = 0`: 3)
5. **Chaining.** Rewrite the program with a list in every slot. Which parts disappear? (Put 20 words into 8 slots, without growing. All of them are found, and after deleting one, the other 19 still are.)
6. **No pause.** Design a table that grows without moving everything at once. (Put in 10,000 words, and note the most entries that one `put` has moved. The ordinary table once moves several thousand. Yours should stay below 20.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Two passes: count, then find the first with a count of 1.</p>
<p><strong>2.</strong> Two maps, one in each direction. With only one, "ab" and "cc" would pass.</p>
<p><strong>3.</strong> Put all of them in a set. Go through the set, not through the list, which may hold the same number a thousand times. Start counting only from numbers whose predecessor is <em>not</em> in the set, so every number is visited at most twice.</p>
<p><strong>4.</strong> Keep a running total and count how often each total has occurred. A stretch ending here adds up to <code>k</code> if the total was <code>total − k</code> at some earlier point. Before the first item, the total 0 has occurred once. Leave that out, and you miss every stretch that begins at the first item. See <a href="/algorithms/lists/prefix-sums/">Prefix Sums</a>.</p>
<p><strong>5.</strong> Tombstones and the probing loop go. You can delete from a list directly, and the table still works when it is more than 100 percent full.</p>
<p><strong>6.</strong> Keep the old and the new table side by side. Every operation moves a few entries across, and lookups check both until the old one is empty. Redis does this.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
from collections import Counter, defaultdict


def first_single(text: str) -> str | None:  # 1. count, then look again
    count = Counter(text)
    for letter in text:
        if count[letter] == 1:
            return letter
    return None


def same_pattern(a: str, b: str) -> bool:  # 2. a map in each direction
    if len(a) != len(b):
        return False
    there: dict[str, str] = {}
    back: dict[str, str] = {}
    for x, y in zip(a, b):
        if there.get(x, y) != y or back.get(y, x) != x:
            return False
        there[x], back[y] = y, x
    return True


def longest_run(numbers: list[int]) -> int:  # 3. count only from a beginning
    known, best = set(numbers), 0
    for number in known:
        if number - 1 not in known:
            end = number
            while end in known:
                end += 1
            best = max(best, end - number)
    return best


# 4. which totals came before?
def stretches(numbers: list[int], k: int) -> int:
    seen: defaultdict[int, int] = defaultdict(int)
    seen[0] = 1  # before the first item
    total = found = 0
    for number in numbers:
        total += number
        found += seen[total - k]
        seen[total] += 1
    return found


class Chained:  # 5. every slot holds a list of [key, value]
    def __init__(self, slots: int = 8) -> None:
        self.slots: list[list] = [[] for _ in range(slots)]
        self.count = 0

    def chain(self, key: str) -> list:
        return self.slots[hash_of(key) % len(self.slots)]

    def get(self, key: str) -> int | None:
        for entry in self.chain(key):
            if entry[0] == key:
                return entry[1]
        return None

    def put(self, key: str, value: int) -> None:
        for entry in self.chain(key):
            if entry[0] == key:
                entry[1] = value
                return
        self.chain(key).append([key, value])
        self.count += 1

    def delete(self, key: str) -> bool:
        chain = self.chain(key)
        for i, entry in enumerate(chain):
            if entry[0] == key:
                del chain[i]  # nobody else is touched, so no mark is needed
                self.count -= 1
                return True
        return False


class NoPause:  # 6. two tables, and every call carries one slot across
    def __init__(self) -> None:
        self.old = Chained(0)  # nothing to carry at the beginning
        self.new = Chained(8)
        self.next_slot = 0  # the slots before this one are empty already
        self.moved = 0  # by the last call

    def carry(self) -> None:
        self.moved = 0
        if self.next_slot < len(self.old.slots):
            for key, value in self.old.slots[self.next_slot]:
                self.new.put(key, value)
                self.moved += 1
            self.old.slots[self.next_slot] = []
            self.next_slot += 1

    def get(self, key: str) -> int | None:
        self.carry()
        value = self.new.get(key)
        if value is None and self.old.slots:
            value = self.old.get(key)
        return value

    def put(self, key: str, value: int) -> None:
        self.carry()
        if self.old.slots:
            self.old.delete(key)  # or an old value could come across later
        self.new.put(key, value)
        # full: this is the old one now
        if self.new.count > len(self.new.slots):
            self.old, self.new = self.new, Chained(2 * len(self.new.slots))
            self.next_slot = 0


if __name__ == "__main__":
    print(first_single("swiss"), first_single("aabb"))
    for a, b in (("egg", "add"), ("foo", "bar"), ("ab", "cc")):
        print(same_pattern(a, b), end=" ")
    print()
    print(longest_run([100, 4, 200, 1, 3, 2]), longest_run([1, 1, 1]))
    print(stretches([1, 2, 3], 3), stretches([1, -1, 0], 0))

    words = [f"word{i}" for i in range(10_000)]
    small = Chained(8)
    for i in range(20):
        small.put(words[i], i)
    print([small.get(word) for word in words[:20]] == list(range(20)), end=" ")
    small.delete("word7")
    print([i for i in range(20) if small.get(words[i]) is None])

    table, most = NoPause(), 0
    for i, word in enumerate(words):
        table.put(word, i)
        most = max(most, table.moved)
    print("most:", most, all(table.get(w) == i for i, w in enumerate(words)))
```

In exercise 5, the mark `GONE`, the walk to the next slot and the count of used slots disappear.

In exercise 6, the old table must be empty before the new one is full. It is: after a change of tables, the new one has room for as many further words as the old one had slots, and each new word carries one slot across. What is left of the pause is the time for making the empty table.

</details>
