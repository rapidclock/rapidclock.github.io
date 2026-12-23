---
title: LRU Cache
description: Keep what was used recently and drop what was not. Two ordinary structures, a hash table and a linked list, each cover the other's weakness, and every operation takes constant time.
level: Intermediate
time: 30 min
prereqs:
  - /data-structures/hashing/hash-table/
  - /data-structures/lists/linked-list/doubly/
next:
  - /data-structures/hashing/bloom-filter/
  - /data-structures/storage/b-tree/
---

## The problem

A news site has ten thousand articles. Building a page takes 50 ms of database work. Most readers want the same few articles, so you keep finished pages in memory and hand them out again. That is a **cache**. When the page is there it is a **hit**, and when it is not, it is a **miss**, and you do the slow work.

Memory is limited. There is room for a thousand pages. When the cache is full and a reader asks for a page that is not in it, **which one do you throw out?**

The best choice would be the page that nobody will want for the longest time. You cannot see the future. But the past is a good hint: a page read a second ago will probably be read again soon, and one untouched since yesterday probably will not. So throw out the **least recently used** page. That is LRU.

Deciding this is easy. Doing it quickly is the interesting part, because now even *reading* a page changes something.

## Building the idea

The cache has room for 3. The requests are A, B, C, A, D.

### Step 1: Write down the time of every use

The direct way: beside each page, store the time of its last use. To make room, look through all of them for the oldest time.

It is correct, and with a thousand pages, every miss costs a thousand looks. With a million pages, making room takes longer than the work you wanted to avoid. We need the oldest one *without looking for it*.

### Step 2: Keep them in order of use

Think of a pile of papers on your desk. Whenever you use one, you put it back **on top**. You never sort the pile. Yet the one at the bottom is always the one you have not touched for the longest time.

Do that with a list. The front is the most recent. After A, B and C it is `C B A`. Now someone reads A again. Move it to the front: `A C B`. Then D comes, and there is no room. B is at the end, so B goes: `D A C`.

No times and no searching. **The order itself is the memory of who was used when.**

### Step 3: Which list can do that?

Two things must be quick:

1. **Find** page A, somewhere in the list.
2. **Move** it from the middle to the front.

An array fails at moving, because everything in between shifts. A [doubly linked list](/data-structures/lists/linked-list/doubly/) moves a node with six writes, *if you are holding the node*. It is hopeless at finding one.

A [hash table](/data-structures/hashing/hash-table/) is the opposite. It finds anything at once, and has no idea of order.

So use both, on the same nodes. The hash table does not hold the page. It holds **the address of the node** in the list:

```text
map:    A ─────────────┐
        C ─────────────│──────────┐
        D ──┐          │          │
            ↓          ↓          ↓
list:      [D]  ⇄     [A]  ⇄     [C]      in order of use
```

The map answers "where is it?" and the list answers "who is next to go?". Neither can do the other's job, and together they do both in constant time. **When no structure does everything you need, let two share the same items.** It is one of the most useful ideas in this whole track.

### Step 4: The two operations

- **get(key)**: find the node with the map. Move it to the front. Return the value.
- **put(key, value)**: if the key is there, change the value and move the node to the front. If not, and the cache is full, drop the last node *and its map entry*. Then add a new node at the front and in the map.

One detail is easy to miss. When you drop the last node, you must also delete it from the map, and for that you need to know its **key**. So the node stores its key as well as its value, although the map already knows it.

### Step 5: How large should it be?

Requests in real life are lopsided: a few items are wanted all the time, and most hardly ever. The program below makes 200,000 requests for 10,000 items of that kind, with caches of different sizes:

```text
room for  1% of items: 35% hits
room for  5% of items: 56% hits
room for 10% of items: 65% hits
room for 25% of items: 78% hits
room for 50% of items: 88% hits
```

Room for one percent of the items answers a third of the requests. Fifty times more room gives you 2.5 times more hits. **The first bit of cache is worth the most.** Also look at it from the other side. Going from 78 to 88 percent hits seems small, and it cuts the *misses*, which are the slow work, nearly in half.

## What people get wrong

- **"Only writing changes a cache."** In an LRU cache, every read moves a node. Two threads that only read can still damage it if there is no lock.
- **"LRU is the best rule."** It is a good guess. If someone reads a million old articles once, each of them, one after another, pushes out a popular page. A worked problem below fixes that.
- **"A cache makes things faster."** Only for hits. For a miss, you pay for the look and then for the slow work too. Measure the hit rate, or you will not know.
- **"Dropping the oldest entry is the same thing."** Oldest *entered* is not least recently *used*. A page that everybody reads all day would be thrown out simply for having arrived early.

## Try it yourself

{% include viz.html type="lru-cache" %}

1. Press **Run requests** and match the frames with Step 2.
2. Set **Key** to C and press **Ask for key**. Before you press, say which page will be the next to go afterwards.
3. Set **Drop the** to "first one that came in", with the requests `A B A C A D A E A`, and run. Then run the same with "least recently used". Compare the slow fetches.
4. Set the requests to `A B C D A B C D A B C D` with room for 3. How many hits? This is the worst case for LRU: a loop that is one item too long.

## Operations and their cost

| Operation | Time | Why |
| --- | --- | --- |
| `get` | `O(1)` | One map lookup, six arrows. |
| `put` | `O(1)` | The same, and perhaps dropping the last node. |
| Find out what is next to go | `O(1)` | The end of the list. |
| Memory per item | A map entry, a node with two arrows, the key twice | In Python, roughly 200 bytes on top of the value. |

## Build it by hand

### Build 1: A node, a map and a ring

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: str = "", value: int = 0) -> None:
        self.key = key  # needed to remove the map entry when this node is dropped
        self.value = value
        self.prev = self.next = self


class LRUCache:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.node_of: dict[str, Node] = {}  # finds a node
        self.ring = Node()  # keeps the order: ring.next is the most recently used
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Node {
    key: String, // needed to remove the map entry when this node is dropped
    value: i32,
    prev: usize,
    next: usize,
}

struct LruCache {
    capacity: usize,
    node_of: HashMap<String, usize>, // finds a node: a position in `nodes`
    nodes: Vec<Node>,                // nodes[0] is the ring: its next is the most recent
}

const RING: usize = 0;

impl LruCache {
    fn new(capacity: usize) -> Self {
        let ring = Node {
            key: String::new(),
            value: 0,
            prev: RING,
            next: RING,
        };
        LruCache {
            capacity,
            node_of: HashMap::new(),
            nodes: vec![ring],
        }
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Node struct {
	key        string // needed to remove the map entry when this node is dropped
	value      int
	prev, next *Node
}

type LRUCache struct {
	capacity int
	nodeOf   map[string]*Node // finds a node
	ring     *Node            // keeps the order: ring.next is the most recently used
}

func NewLRUCache(capacity int) *LRUCache {
	ring := &Node{}
	ring.prev, ring.next = ring, ring
	return &LRUCache{capacity, map[string]*Node{}, ring}
}
```

</div>
</div>

The list is a ring with one dummy node, as in [Doubly Linked List](/data-structures/lists/linked-list/doubly/), so that no operation has special cases. The Rust version keeps its nodes in an array and uses positions in place of pointers. When a node is dropped, the newcomer takes over its slot, so the array never grows beyond the capacity.

### Build 2: Two moves on the list

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def unlink(self, node: Node) -> None:
    node.prev.next, node.next.prev = node.next, node.prev

def link_first(self, node: Node) -> None:
    node.prev, node.next = self.ring, self.ring.next
    node.next.prev = self.ring.next = node
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn unlink(&mut self, id: usize) {
    let Node { prev, next, .. } = self.nodes[id];
    self.nodes[prev].next = next;
    self.nodes[next].prev = prev;
}

fn link_first(&mut self, id: usize) {
    let first = self.nodes[RING].next;
    self.nodes[id].prev = RING;
    self.nodes[id].next = first;
    self.nodes[first].prev = id;
    self.nodes[RING].next = id;
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (c *LRUCache) unlink(node *Node) {
	node.prev.next, node.next.prev = node.next, node.prev
}

func (c *LRUCache) linkFirst(node *Node) {
	node.prev, node.next = c.ring, c.ring.next
	node.next.prev, c.ring.next = node, node
}
```

</div>
</div>

### Build 3: Get

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def get(self, key: str) -> int | None:
    node = self.node_of.get(key)
    if node is None:
        return None  # a miss: the caller fetches the value and puts it
    self.unlink(node)
    self.link_first(node)  # reading counts as using
    return node.value
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn get(&mut self, key: &str) -> Option<i32> {
    let id = *self.node_of.get(key)?; // a miss: the caller fetches it and puts it
    self.unlink(id);
    self.link_first(id); // reading counts as using
    Some(self.nodes[id].value)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (c *LRUCache) Get(key string) (value int, ok bool) {
	node, ok := c.nodeOf[key]
	if !ok {
		return 0, false // a miss: the caller fetches the value and puts it
	}
	c.unlink(node)
	c.linkFirst(node) // reading counts as using
	return node.value, true
}
```

</div>
</div>

### Build 4: Put

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def put(self, key: str, value: int) -> None:
    node = self.node_of.get(key)
    if node is not None:
        node.value = value
        self.unlink(node)
        self.link_first(node)
        return
    if len(self.node_of) == self.capacity:
        oldest = self.ring.prev
        self.unlink(oldest)
        del self.node_of[oldest.key]
    node = Node(key, value)
    self.node_of[key] = node
    self.link_first(node)

def keys(self) -> list[str]:
    out, node = [], self.ring.next
    while node is not self.ring:
        out.append(node.key)
        node = node.next
    return out
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn put(&mut self, key: &str, value: i32) {
    if let Some(&id) = self.node_of.get(key) {
        self.nodes[id].value = value;
        self.unlink(id);
        self.link_first(id);
        return;
    }
    let node = Node {
        key: key.to_string(),
        value,
        prev: RING,
        next: RING,
    };
    let id = if self.node_of.len() == self.capacity {
        let oldest = self.nodes[RING].prev;
        self.unlink(oldest);
        self.node_of.remove(&self.nodes[oldest].key);
        self.nodes[oldest] = node; // the newcomer takes over the slot
        oldest
    } else {
        self.nodes.push(node);
        self.nodes.len() - 1
    };
    self.node_of.insert(key.to_string(), id);
    self.link_first(id);
}

fn keys(&self) -> String {
    std::iter::successors(Some(&self.nodes[self.nodes[RING].next]), |node| {
        Some(&self.nodes[node.next])
    })
    .take(self.node_of.len())
    .map(|node| node.key.as_str())
    .collect::<Vec<_>>()
    .join(" ")
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (c *LRUCache) Put(key string, value int) {
	if node, ok := c.nodeOf[key]; ok {
		node.value = value
		c.unlink(node)
		c.linkFirst(node)
		return
	}
	if len(c.nodeOf) == c.capacity {
		oldest := c.ring.prev
		c.unlink(oldest)
		delete(c.nodeOf, oldest.key)
	}
	node := &Node{key: key, value: value}
	c.nodeOf[key] = node
	c.linkFirst(node)
}

func (c *LRUCache) Keys() string {
	var out []string
	for node := c.ring.next; node != c.ring; node = node.next {
		out = append(out, node.key)
	}
	return strings.Join(out, " ")
}
```

</div>
</div>

The order inside `put` matters. Look for the key first. If you make room first, then updating a page that is already there would throw out some innocent other page. `keys` walks round the ring and lists the keys, so that you can see the order.

### Build 5: Measure it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def hit_rate(capacity: int, items: int = 10_000, requests: int = 200_000) -> float:
    """A few items are asked for all the time, and most hardly ever."""
    cache, hits, seed = LRUCache(capacity), 0, 1
    for _ in range(requests):
        seed = seed * 48271 % 2147483647  # looks random, and is the same every time
        item = str(int(items ** (seed / 2147483647)))  # small numbers are popular
        if cache.get(item) is None:
            cache.put(item, 1)
        else:
            hits += 1
    return hits / requests
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// A few items are asked for all the time, and most hardly ever.
fn hit_rate(capacity: usize) -> f64 {
    let (items, requests) = (10_000_f64, 200_000);
    let (mut cache, mut hits, mut seed) = (LruCache::new(capacity), 0, 1_u64);
    for _ in 0..requests {
        seed = seed * 48271 % 2147483647;
        let item = items.powf(seed as f64 / 2147483647.0) as u32; // small numbers are popular
        let item = item.to_string();
        if cache.get(&item).is_some() {
            hits += 1;
        } else {
            cache.put(&item, 1);
        }
    }
    f64::from(hits) / f64::from(requests)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// hitRate: a few items are asked for all the time, and most hardly ever.
func hitRate(capacity int) float64 {
	const items, requests = 10_000, 200_000
	cache, hits, seed := NewLRUCache(capacity), 0, 1
	for range requests {
		seed = seed * 48271 % 2147483647
		item := math.Pow(items, float64(seed)/2147483647) // small numbers are popular
		key := strconv.Itoa(int(item))
		if _, ok := cache.Get(key); ok {
			hits++
		} else {
			cache.Put(key, 1)
		}
	}
	return float64(hits) / requests
}
```

</div>
</div>

The line with the power makes small numbers far more common than large ones, which is roughly how popularity works for articles, songs and words.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
cache = LRUCache(3)
for key in "ABC":
    cache.put(key, ord(key))
print("put A B C  ", *cache.keys())
print("get A      ", cache.get("A"), " ", *cache.keys())
cache.put("D", 68)
print("put D      ", *cache.keys())
print("get B      ", "miss" if cache.get("B") is None else "hit")
cache.put("C", 0)
print("put C again", *cache.keys())
cache.put("E", 69)
print("put E      ", *cache.keys())

for percent in (1, 5, 10, 25, 50):
    print(f"room for {percent:2}% of items: {hit_rate(100 * percent):.0%} hits")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut cache = LruCache::new(3);
for key in ["A", "B", "C"] {
    cache.put(key, i32::from(key.as_bytes()[0]));
}
println!("put A B C   {}", cache.keys());
println!("get A       {}   {}", cache.get("A").unwrap(), cache.keys());
cache.put("D", 68);
println!("put D       {}", cache.keys());
println!(
    "get B       {}",
    if cache.get("B").is_none() {
        "miss"
    } else {
        "hit"
    }
);
cache.put("C", 0);
println!("put C again {}", cache.keys());
cache.put("E", 69);
println!("put E       {}", cache.keys());

for percent in [1, 5, 10, 25, 50] {
    let rate = 100.0 * hit_rate(100 * percent);
    println!("room for {percent:2}% of items: {rate:.0}% hits");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
cache := NewLRUCache(3)
for _, key := range "ABC" {
	cache.Put(string(key), int(key))
}
fmt.Println("put A B C  ", cache.Keys())
value, _ := cache.Get("A")
fmt.Println("get A      ", value, " ", cache.Keys())
cache.Put("D", 68)
fmt.Println("put D      ", cache.Keys())
if _, ok := cache.Get("B"); !ok {
	fmt.Println("get B       miss")
}
cache.Put("C", 0)
fmt.Println("put C again", cache.Keys())
cache.Put("E", 69)
fmt.Println("put E      ", cache.Keys())

for _, percent := range []int{1, 5, 10, 25, 50} {
	fmt.Printf("room for %2d%% of items: %.0f%% hits\n", percent, 100*hitRate(100*percent))
}
```

</div>
</div>

The list is printed with the most recent first.

```text
put A B C   C B A
get A       65   A C B
put D       D A C
get B       miss
put C again C D A
put E       E C D
room for  1% of items: 35% hits
room for  5% of items: 56% hits
room for 10% of items: 65% hits
room for 25% of items: 78% hits
room for 50% of items: 88% hits
```

**Break it on purpose.**

**Break 1: do not move on `get`.** Delete the two lines that unlink and link.

```text
get A       65   C B A
put D       D C B
get B       hit
put C again C D B
room for  1% of items: 30% hits
room for  5% of items: 51% hits
```

A was just read, and it is thrown out all the same. This is now a first-in-first-out cache. It still works and nothing looks broken, but the hit rate is lower at every size. **A cache that is wrong only gets slower**, and that is why you should watch its hit rate.

**Break 2: forget the map entry.** When dropping the oldest, delete only the node.

```text
get B       hit
put C again C B D A
put E       E C B D A
```

B was dropped from the list, and the map still finds it. It even gets moved to the front, so the cache now holds more than its limit. Worse, `len(self.node_of)` keeps growing: this is a memory leak.

**Break 3: make room before looking.** Move the block that drops the oldest to the top of `put`.

```text
put C again C D A
put E       E C D
```

Updating C throws out C itself, as it was the last in line, and then adds it back. The result looks right by luck. If C had been anywhere else, some other page would have been lost for nothing.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: str = "", value: int = 0) -> None:
        self.key = key  # needed to remove the map entry when this node is dropped
        self.value = value
        self.prev = self.next = self


class LRUCache:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.node_of: dict[str, Node] = {}  # finds a node
        self.ring = Node()  # keeps the order: ring.next is the most recently used

    def unlink(self, node: Node) -> None:
        node.prev.next, node.next.prev = node.next, node.prev

    def link_first(self, node: Node) -> None:
        node.prev, node.next = self.ring, self.ring.next
        node.next.prev = self.ring.next = node

    def get(self, key: str) -> int | None:
        node = self.node_of.get(key)
        if node is None:
            return None  # a miss: the caller fetches the value and puts it
        self.unlink(node)
        self.link_first(node)  # reading counts as using
        return node.value

    def put(self, key: str, value: int) -> None:
        node = self.node_of.get(key)
        if node is not None:
            node.value = value
            self.unlink(node)
            self.link_first(node)
            return
        if len(self.node_of) == self.capacity:
            oldest = self.ring.prev
            self.unlink(oldest)
            del self.node_of[oldest.key]
        node = Node(key, value)
        self.node_of[key] = node
        self.link_first(node)

    def keys(self) -> list[str]:
        out, node = [], self.ring.next
        while node is not self.ring:
            out.append(node.key)
            node = node.next
        return out


def hit_rate(capacity: int, items: int = 10_000, requests: int = 200_000) -> float:
    """A few items are asked for all the time, and most hardly ever."""
    cache, hits, seed = LRUCache(capacity), 0, 1
    for _ in range(requests):
        seed = seed * 48271 % 2147483647  # looks random, and is the same every time
        item = str(int(items ** (seed / 2147483647)))  # small numbers are popular
        if cache.get(item) is None:
            cache.put(item, 1)
        else:
            hits += 1
    return hits / requests


if __name__ == "__main__":
    cache = LRUCache(3)
    for key in "ABC":
        cache.put(key, ord(key))
    print("put A B C  ", *cache.keys())
    print("get A      ", cache.get("A"), " ", *cache.keys())
    cache.put("D", 68)
    print("put D      ", *cache.keys())
    print("get B      ", "miss" if cache.get("B") is None else "hit")
    cache.put("C", 0)
    print("put C again", *cache.keys())
    cache.put("E", 69)
    print("put E      ", *cache.keys())

    for percent in (1, 5, 10, 25, 50):
        print(f"room for {percent:2}% of items: {hit_rate(100 * percent):.0%} hits")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

struct Node {
    key: String, // needed to remove the map entry when this node is dropped
    value: i32,
    prev: usize,
    next: usize,
}

struct LruCache {
    capacity: usize,
    node_of: HashMap<String, usize>, // finds a node: a position in `nodes`
    nodes: Vec<Node>,                // nodes[0] is the ring: its next is the most recent
}

const RING: usize = 0;

impl LruCache {
    fn new(capacity: usize) -> Self {
        let ring = Node {
            key: String::new(),
            value: 0,
            prev: RING,
            next: RING,
        };
        LruCache {
            capacity,
            node_of: HashMap::new(),
            nodes: vec![ring],
        }
    }

    fn unlink(&mut self, id: usize) {
        let Node { prev, next, .. } = self.nodes[id];
        self.nodes[prev].next = next;
        self.nodes[next].prev = prev;
    }

    fn link_first(&mut self, id: usize) {
        let first = self.nodes[RING].next;
        self.nodes[id].prev = RING;
        self.nodes[id].next = first;
        self.nodes[first].prev = id;
        self.nodes[RING].next = id;
    }

    fn get(&mut self, key: &str) -> Option<i32> {
        let id = *self.node_of.get(key)?; // a miss: the caller fetches it and puts it
        self.unlink(id);
        self.link_first(id); // reading counts as using
        Some(self.nodes[id].value)
    }

    fn put(&mut self, key: &str, value: i32) {
        if let Some(&id) = self.node_of.get(key) {
            self.nodes[id].value = value;
            self.unlink(id);
            self.link_first(id);
            return;
        }
        let node = Node {
            key: key.to_string(),
            value,
            prev: RING,
            next: RING,
        };
        let id = if self.node_of.len() == self.capacity {
            let oldest = self.nodes[RING].prev;
            self.unlink(oldest);
            self.node_of.remove(&self.nodes[oldest].key);
            self.nodes[oldest] = node; // the newcomer takes over the slot
            oldest
        } else {
            self.nodes.push(node);
            self.nodes.len() - 1
        };
        self.node_of.insert(key.to_string(), id);
        self.link_first(id);
    }

    fn keys(&self) -> String {
        std::iter::successors(Some(&self.nodes[self.nodes[RING].next]), |node| {
            Some(&self.nodes[node.next])
        })
        .take(self.node_of.len())
        .map(|node| node.key.as_str())
        .collect::<Vec<_>>()
        .join(" ")
    }
}

/// A few items are asked for all the time, and most hardly ever.
fn hit_rate(capacity: usize) -> f64 {
    let (items, requests) = (10_000_f64, 200_000);
    let (mut cache, mut hits, mut seed) = (LruCache::new(capacity), 0, 1_u64);
    for _ in 0..requests {
        seed = seed * 48271 % 2147483647;
        let item = items.powf(seed as f64 / 2147483647.0) as u32; // small numbers are popular
        let item = item.to_string();
        if cache.get(&item).is_some() {
            hits += 1;
        } else {
            cache.put(&item, 1);
        }
    }
    f64::from(hits) / f64::from(requests)
}

fn main() {
    let mut cache = LruCache::new(3);
    for key in ["A", "B", "C"] {
        cache.put(key, i32::from(key.as_bytes()[0]));
    }
    println!("put A B C   {}", cache.keys());
    println!("get A       {}   {}", cache.get("A").unwrap(), cache.keys());
    cache.put("D", 68);
    println!("put D       {}", cache.keys());
    println!(
        "get B       {}",
        if cache.get("B").is_none() {
            "miss"
        } else {
            "hit"
        }
    );
    cache.put("C", 0);
    println!("put C again {}", cache.keys());
    cache.put("E", 69);
    println!("put E       {}", cache.keys());

    for percent in [1, 5, 10, 25, 50] {
        let rate = 100.0 * hit_rate(100 * percent);
        println!("room for {percent:2}% of items: {rate:.0}% hits");
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
	"strconv"
	"strings"
)

type Node struct {
	key        string // needed to remove the map entry when this node is dropped
	value      int
	prev, next *Node
}

type LRUCache struct {
	capacity int
	nodeOf   map[string]*Node // finds a node
	ring     *Node            // keeps the order: ring.next is the most recently used
}

func NewLRUCache(capacity int) *LRUCache {
	ring := &Node{}
	ring.prev, ring.next = ring, ring
	return &LRUCache{capacity, map[string]*Node{}, ring}
}

func (c *LRUCache) unlink(node *Node) {
	node.prev.next, node.next.prev = node.next, node.prev
}

func (c *LRUCache) linkFirst(node *Node) {
	node.prev, node.next = c.ring, c.ring.next
	node.next.prev, c.ring.next = node, node
}

func (c *LRUCache) Get(key string) (value int, ok bool) {
	node, ok := c.nodeOf[key]
	if !ok {
		return 0, false // a miss: the caller fetches the value and puts it
	}
	c.unlink(node)
	c.linkFirst(node) // reading counts as using
	return node.value, true
}

func (c *LRUCache) Put(key string, value int) {
	if node, ok := c.nodeOf[key]; ok {
		node.value = value
		c.unlink(node)
		c.linkFirst(node)
		return
	}
	if len(c.nodeOf) == c.capacity {
		oldest := c.ring.prev
		c.unlink(oldest)
		delete(c.nodeOf, oldest.key)
	}
	node := &Node{key: key, value: value}
	c.nodeOf[key] = node
	c.linkFirst(node)
}

func (c *LRUCache) Keys() string {
	var out []string
	for node := c.ring.next; node != c.ring; node = node.next {
		out = append(out, node.key)
	}
	return strings.Join(out, " ")
}

// hitRate: a few items are asked for all the time, and most hardly ever.
func hitRate(capacity int) float64 {
	const items, requests = 10_000, 200_000
	cache, hits, seed := NewLRUCache(capacity), 0, 1
	for range requests {
		seed = seed * 48271 % 2147483647
		item := math.Pow(items, float64(seed)/2147483647) // small numbers are popular
		key := strconv.Itoa(int(item))
		if _, ok := cache.Get(key); ok {
			hits++
		} else {
			cache.Put(key, 1)
		}
	}
	return float64(hits) / requests
}

func main() {
	cache := NewLRUCache(3)
	for _, key := range "ABC" {
		cache.Put(string(key), int(key))
	}
	fmt.Println("put A B C  ", cache.Keys())
	value, _ := cache.Get("A")
	fmt.Println("get A      ", value, " ", cache.Keys())
	cache.Put("D", 68)
	fmt.Println("put D      ", cache.Keys())
	if _, ok := cache.Get("B"); !ok {
		fmt.Println("get B       miss")
	}
	cache.Put("C", 0)
	fmt.Println("put C again", cache.Keys())
	cache.Put("E", 69)
	fmt.Println("put E      ", cache.Keys())

	for _, percent := range []int{1, 5, 10, 25, 50} {
		fmt.Printf("room for %2d%% of items: %.0f%% hits\n", percent, 100*hitRate(100*percent))
	}
}
```

</div>
</div>

## In your standard library

**Python** has the whole thing. To cache a function's results, one line is enough:

```python
from functools import lru_cache


@lru_cache(maxsize=1000)
def article_page(number: int) -> str:
    return build_page_slowly(number)
```

`article_page.cache_info()` reports hits and misses. For a cache that you control yourself, `collections.OrderedDict` is a hash map and a linked list in one: `move_to_end(key)` moves, and `popitem(last=False)` drops the oldest.

**Go** has `container/list`. Put a pointer to your entry in the list and keep `map[string]*list.Element` beside it.

**Rust** has neither. Use the arena from this page, a crate such as `lru`, or a `BTreeMap` from "number of last use" to key, which is `O(log n)` and takes ten lines.

The first worked problem shows all three.

## Put it to work

### Entries that go out of date

*Remember the addresses of websites. An address may be used for 60 seconds, and after that it must be asked for again.*

Now there are two reasons to drop something: no room, and too old. The first is LRU as before. For the second, store with each entry the time when it expires, and check it **when somebody asks**. An expired entry that nobody asks for does no harm. It drifts to the end of the list and is dropped like any other.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import OrderedDict


class ExpiringCache:
    def __init__(self, capacity: int, seconds: int) -> None:
        self.capacity, self.seconds = capacity, seconds
        self.items: OrderedDict[str, tuple[str, int]] = OrderedDict()  # newest last

    def get(self, key: str, now: int) -> str | None:
        value, expires = self.items.get(key, (None, 0))
        if now >= expires:
            self.items.pop(key, None)  # missing, or too old to trust
            return None
        self.items.move_to_end(key)
        return value

    def put(self, key: str, value: str, now: int) -> None:
        self.items[key] = (value, now + self.seconds)
        self.items.move_to_end(key)
        if len(self.items) > self.capacity:
            self.items.popitem(last=False)


if __name__ == "__main__":
    dns = ExpiringCache(capacity=2, seconds=60)
    dns.put("shop.example", "10.0.0.7", now=0)
    print("at 59:", dns.get("shop.example", now=59))
    print("at 60:", dns.get("shop.example", now=60))
    for host, address in [("a", "10.0.0.1"), ("b", "10.0.0.2"), ("c", "10.0.0.3")]:
        dns.put(host, address, now=70)
    print("a:", dns.get("a", now=71), " b:", dns.get("b", now=71))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BTreeMap, HashMap};

struct Entry {
    value: String,
    expires: u64,
    turn: u64,
}

/// No list in the library fits, so every use gets a growing number, a turn, and
/// a sorted map from turn to key keeps the order. O(log n) where a list is O(1).
struct ExpiringCache {
    capacity: usize,
    seconds: u64,
    turn: u64,
    entries: HashMap<String, Entry>,
    order: BTreeMap<u64, String>, // the first is the least recently used
}

impl ExpiringCache {
    fn new(capacity: usize, seconds: u64) -> Self {
        let (entries, order) = (HashMap::new(), BTreeMap::new());
        ExpiringCache {
            capacity,
            seconds,
            turn: 0,
            entries,
            order,
        }
    }

    fn get(&mut self, key: &str, now: u64) -> Option<String> {
        let entry = self.entries.get_mut(key)?;
        self.order.remove(&entry.turn);
        if now >= entry.expires {
            self.entries.remove(key); // too old to trust
            return None;
        }
        self.turn += 1;
        entry.turn = self.turn;
        self.order.insert(self.turn, key.to_string());
        Some(entry.value.clone())
    }

    fn put(&mut self, key: &str, value: &str, now: u64) {
        self.turn += 1;
        let expires = now + self.seconds;
        let entry = Entry {
            value: value.to_string(),
            expires,
            turn: self.turn,
        };
        if let Some(old) = self.entries.insert(key.to_string(), entry) {
            self.order.remove(&old.turn);
        }
        self.order.insert(self.turn, key.to_string());
        if self.entries.len() > self.capacity {
            let (_, oldest) = self.order.pop_first().unwrap();
            self.entries.remove(&oldest);
        }
    }
}

fn main() {
    let show = |answer: Option<String>| answer.unwrap_or("None".to_string());
    let mut dns = ExpiringCache::new(2, 60);
    dns.put("shop.example", "10.0.0.7", 0);
    println!("at 59: {}", show(dns.get("shop.example", 59)));
    println!("at 60: {}", show(dns.get("shop.example", 60)));
    for (host, address) in [("a", "10.0.0.1"), ("b", "10.0.0.2"), ("c", "10.0.0.3")] {
        dns.put(host, address, 70);
    }
    println!(
        "a: {}  b: {}",
        show(dns.get("a", 71)),
        show(dns.get("b", 71))
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"container/list"
	"fmt"
)

type entry struct {
	key, value string
	expires    int
}

type ExpiringCache struct {
	capacity, seconds int
	order             *list.List // of *entry; the front is the most recently used
	where             map[string]*list.Element
}

func NewExpiringCache(capacity, seconds int) *ExpiringCache {
	return &ExpiringCache{capacity, seconds, list.New(), map[string]*list.Element{}}
}

func (c *ExpiringCache) drop(e *list.Element) {
	c.order.Remove(e)
	delete(c.where, e.Value.(*entry).key)
}

func (c *ExpiringCache) Get(key string, now int) string {
	e, ok := c.where[key]
	if !ok {
		return "None"
	}
	if item := e.Value.(*entry); now < item.expires {
		c.order.MoveToFront(e)
		return item.value
	}
	c.drop(e) // too old to trust
	return "None"
}

func (c *ExpiringCache) Put(key, value string, now int) {
	if e, ok := c.where[key]; ok {
		c.drop(e)
	}
	c.where[key] = c.order.PushFront(&entry{key, value, now + c.seconds})
	if c.order.Len() > c.capacity {
		c.drop(c.order.Back())
	}
}

func main() {
	dns := NewExpiringCache(2, 60)
	dns.Put("shop.example", "10.0.0.7", 0)
	fmt.Println("at 59:", dns.Get("shop.example", 59))
	fmt.Println("at 60:", dns.Get("shop.example", 60))
	for _, host := range [][2]string{{"a", "10.0.0.1"}, {"b", "10.0.0.2"}, {"c", "10.0.0.3"}} {
		dns.Put(host[0], host[1], 70)
	}
	fmt.Println("a:", dns.Get("a", 71), " b:", dns.Get("b", 71))
}
```

</div>
</div>
{% endraw %}

```text
at 59: 10.0.0.7
at 60: None
a: None  b: 10.0.0.2
```

Use a fresh time limit when a value is *stored*, and not when it is *read*. If reading extended it, a popular address would never be refreshed, however wrong it had become.

### Survive a scan

*Every night a backup reads all articles once. In the morning the cache is full of pages that nobody wants.*

LRU treats one visit as proof of interest. Ask for a little more. Split the cache in two. New pages go into a small **trial** part. Only when a page is asked for *a second time* does it move into the large **proven** part. A scan touches everything exactly once, so it washes through the trial part and never reaches the other.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import OrderedDict


class LRU:
    def __init__(self, capacity: int) -> None:
        self.capacity, self.keys = capacity, OrderedDict()

    def ask(self, key: int) -> bool:
        hit = key in self.keys
        self.add(key)
        return hit

    def add(self, key: int) -> int | None:
        """Make `key` the most recent. Returns the key that had to go, if any."""
        self.keys[key] = True
        self.keys.move_to_end(key)
        if len(self.keys) > self.capacity:
            return self.keys.popitem(last=False)[0]
        return None


class TwoPart:
    """New keys must prove themselves in `trial` before they enter `proven`."""

    def __init__(self, capacity: int) -> None:
        self.trial, self.proven = LRU(capacity // 5), LRU(capacity - capacity // 5)

    def ask(self, key: int) -> bool:
        if key in self.proven.keys:
            self.proven.add(key)
            return True
        if key in self.trial.keys:  # asked for a second time: promote it
            del self.trial.keys[key]
            demoted = self.proven.add(key)
            if demoted is not None:
                self.trial.add(demoted)  # one more chance
            return True
        self.trial.add(key)
        return False


def hit_rate(cache, scans: bool) -> float:
    hits, seed, never_again = 0, 1, 1_000_000
    for i in range(200_000):
        if scans and i % 2_000 == 0:  # now and then a backup reads everything once
            for _ in range(1_000):
                never_again += 1
                cache.ask(never_again)
        seed = seed * 48271 % 2147483647
        hits += cache.ask(int(10_000 ** (seed / 2147483647)))
    return hits / 200_000


if __name__ == "__main__":
    print("           quiet  with scans")
    for name, make in [("plain LRU", LRU), ("two parts", TwoPart)]:
        print(f"{name}  {hit_rate(make(1_000), False):6.1%}  {hit_rate(make(1_000), True):10.1%}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BTreeMap, HashMap};

struct Lru {
    capacity: usize,
    turn: u64,
    turn_of: HashMap<u32, u64>,
    order: BTreeMap<u64, u32>, // the first is the least recently used
}

impl Lru {
    fn new(capacity: usize) -> Self {
        Lru {
            capacity,
            turn: 0,
            turn_of: HashMap::new(),
            order: BTreeMap::new(),
        }
    }

    fn remove(&mut self, key: u32) -> bool {
        self.turn_of
            .remove(&key)
            .is_some_and(|turn| self.order.remove(&turn).is_some())
    }

    /// Make `key` the most recent. Returns the key that had to go, if any.
    fn add(&mut self, key: u32) -> Option<u32> {
        self.remove(key);
        self.turn += 1;
        self.turn_of.insert(key, self.turn);
        self.order.insert(self.turn, key);
        if self.order.len() <= self.capacity {
            return None;
        }
        let (_, oldest) = self.order.pop_first()?;
        self.turn_of.remove(&oldest);
        Some(oldest)
    }
}

trait Cache {
    fn ask(&mut self, key: u32) -> bool;
}

impl Cache for Lru {
    fn ask(&mut self, key: u32) -> bool {
        let hit = self.turn_of.contains_key(&key);
        self.add(key);
        hit
    }
}

/// New keys must prove themselves in `trial` before they enter `proven`.
struct TwoPart {
    trial: Lru,
    proven: Lru,
}

impl Cache for TwoPart {
    fn ask(&mut self, key: u32) -> bool {
        if self.proven.turn_of.contains_key(&key) {
            self.proven.add(key);
            return true;
        }
        if self.trial.remove(key) {
            // asked for a second time: promote it
            if let Some(demoted) = self.proven.add(key) {
                self.trial.add(demoted); // one more chance
            }
            return true;
        }
        self.trial.add(key);
        false
    }
}

fn hit_rate(mut cache: impl Cache, scans: bool) -> f64 {
    let (mut hits, mut seed, mut never_again) = (0, 1_u64, 1_000_000);
    for i in 0..200_000 {
        if scans && i % 2_000 == 0 {
            // now and then a backup reads everything once
            for _ in 0..1_000 {
                never_again += 1;
                cache.ask(never_again);
            }
        }
        seed = seed * 48271 % 2147483647;
        hits += u32::from(cache.ask(10_000_f64.powf(seed as f64 / 2147483647.0) as u32));
    }
    f64::from(hits) / 2_000.0
}

fn main() {
    let lru = || Lru::new(1_000);
    let two = || TwoPart {
        trial: Lru::new(200),
        proven: Lru::new(800),
    };
    println!("           quiet  with scans");
    println!(
        "plain LRU  {:5.1}%  {:9.1}%",
        hit_rate(lru(), false),
        hit_rate(lru(), true)
    );
    println!(
        "two parts  {:5.1}%  {:9.1}%",
        hit_rate(two(), false),
        hit_rate(two(), true)
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"container/list"
	"fmt"
	"math"
)

type LRU struct {
	capacity int
	order    *list.List // of int; the front is the most recently used
	where    map[int]*list.Element
}

func NewLRU(capacity int) *LRU { return &LRU{capacity, list.New(), map[int]*list.Element{}} }

func (c *LRU) Remove(key int) bool {
	e, ok := c.where[key]
	if ok {
		c.order.Remove(e)
		delete(c.where, key)
	}
	return ok
}

// Add makes key the most recent. It returns the key that had to go, if any.
func (c *LRU) Add(key int) (gone int, full bool) {
	c.Remove(key)
	c.where[key] = c.order.PushFront(key)
	if c.order.Len() <= c.capacity {
		return 0, false
	}
	gone = c.order.Back().Value.(int)
	return gone, c.Remove(gone)
}

func (c *LRU) Ask(key int) bool {
	_, hit := c.where[key]
	c.Add(key)
	return hit
}

// TwoPart: new keys must prove themselves in trial before they enter proven.
type TwoPart struct{ trial, proven *LRU }

func (c TwoPart) Ask(key int) bool {
	if _, ok := c.proven.where[key]; ok {
		c.proven.Add(key)
		return true
	}
	if c.trial.Remove(key) { // asked for a second time: promote it
		if demoted, full := c.proven.Add(key); full {
			c.trial.Add(demoted) // one more chance
		}
		return true
	}
	c.trial.Add(key)
	return false
}

type cache interface{ Ask(key int) bool }

func hitRate(c cache, scans bool) float64 {
	hits, seed, neverAgain := 0, 1, 1_000_000
	for i := range 200_000 {
		if scans && i%2_000 == 0 { // now and then a backup reads everything once
			for range 1_000 {
				neverAgain++
				c.Ask(neverAgain)
			}
		}
		seed = seed * 48271 % 2147483647
		if c.Ask(int(math.Pow(10_000, float64(seed)/2147483647))) {
			hits++
		}
	}
	return float64(hits) / 2_000
}

func main() {
	plain := func(scans bool) float64 { return hitRate(NewLRU(1_000), scans) }
	two := func(scans bool) float64 { return hitRate(TwoPart{NewLRU(200), NewLRU(800)}, scans) }
	fmt.Println("           quiet  with scans")
	fmt.Printf("plain LRU  %5.1f%%  %9.1f%%\n", plain(false), plain(true))
	fmt.Printf("two parts  %5.1f%%  %9.1f%%\n", two(false), two(true))
}
```

</div>
</div>

```text
           quiet  with scans
plain LRU   65.4%       53.7%
two parts   70.7%       70.4%
```

With scans going on, plain LRU loses 12 points and the version with two parts loses almost none. It is even better on quiet days, since many items are only ever asked for once. Databases have known this for a long time: PostgreSQL, MySQL and Linux's own file cache all use some way of making newcomers prove themselves.

## Where it is used

- **Database memory.** A database keeps recently used pages of its files in memory in something close to an LRU. It is often the largest part of a database's memory by far.
- **Operating systems.** Unused memory is filled with recently read files. Linux keeps two lists, active and inactive, much like the two parts above.
- **Web browsers and content delivery networks** keep what was recently fetched, close to the reader.
- **Processors** keep recent memory in caches of their own. There, exact LRU would cost too much wiring, so they use an approximation.
- **Redis** can work as an LRU cache. It saves the list altogether: it takes a few random keys and drops the one unused for longest. That is nearly as good.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Something slow is asked for again and again.
- What was used recently is likely to be used again.
- You must keep memory under a firm limit.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Requests are spread evenly. Then every rule is as good as chance.
- The answer must never be out of date.
- Everything fits in memory. Use a plain map.

</div>
</div>

## Drawbacks

- **Reads need a lock.** Since each read moves a node, many threads queue up for the same list. Large caches split into many small ones by key, or update the order only now and then.
- **One long scan empties it**, unless you defend against it.
- **It forgets how often.** A page read a thousand times yesterday loses to one read once just now.
- **It hides mistakes.** Everything seems fast until the cache is empty, after a restart for example, and then all the slow work arrives at once.
- **Old answers.** Whenever the real data changes, somebody has to remove the copy. This is the hard part of caching, and no eviction rule helps with it.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Popular items stay popular for a long time | Least *frequently* used (LFU) | Counts uses, and is not fooled by one visit. |
| Many threads, exactness not needed | Clock ("second chance") | Reading an item only sets a bit on it, and nothing moves. To make room, a hand goes round. It unsets every bit that it finds set, and drops the first item whose bit is not. |
| The very best hit rate | A library with a modern rule: Caffeine in Java, Ristretto in Go | They combine recency with counts of how often. |
| Values only go stale, with no limit on room | A map with expiry times | No order needed. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "we ask for the same things again and again" | Keep the answers. |
| "only 500 of them fit" | Somebody has to go. |
| "what nobody has needed for the longest time" | That is the rule itself. |

**Change one sentence.** "When it is full, throw out the one that was *loaded* first." That is a [queue](/data-structures/lists/linked-list/circular-ring-buffer/). "Throw out the one whose last *use* is the longest ago." That is this cache. "No answer may be older than five minutes." That has nothing to do with room. It needs a hash table with a time for each entry.

**The question that decides.** Is something that I have just used more likely to come back than something else? If not, this rule is no better than throwing out by chance.

## Check yourself

<details class="check">
<summary>Room for 2. Requests: A, B, A, C, B. Which are hits?</summary>
<p>Only the second A. When C arrives, B is the least recently used and goes. So the last B is a miss.</p>
</details>

<details class="check">
<summary>Why does the node store its key?</summary>
<p>When it is dropped from the end of the list, its entry in the map must be deleted too, and that needs the key. All we have at that moment is the node.</p>
</details>

<details class="check">
<summary>Why a doubly linked list and not a singly linked one?</summary>
<p>The map gives us a node in the middle. To unlink it we need the node before it, and a singly linked node does not know that one.</p>
</details>

<details class="check">
<summary>A program loops over 1,001 items again and again, with an LRU cache of 1,000. What is the hit rate?</summary>
<p>Zero. Each item is thrown out just before its next turn comes. First in, first out does no better, for the same reason. Throwing out an item <em>at random</em> does: only one item is missing at any moment, and the loop runs into it about twice in a round of 1,001.</p>
</details>

<details class="check">
<summary>The hit rate rises from 98 to 99 percent. Is that worth anything?</summary>
<p>The misses go from 2 percent to 1, so the slow system behind the cache gets half the load. Often that is the difference between one database server and two.</p>
</details>

## Practice

The expected results are in brackets.

1. **By weight.** Limit the cache by the total size of its values and not by their number. (Room 10. Put a with 4, b with 5, c with 3 and d with 9. a goes for c, and then *both* b and c go for d.)
2. **Tell the owner.** Call a function whenever an entry is dropped, for example to write it to disk. (Room 2. Put a, b and c. The owner hears of a, and if they look into the cache at this moment, it holds c and b.)
3. **Cache a function.** Write your own `lru_cache`. What do you use as the key when a function has several arguments? (Ask for `add(2, 3)` twice, and for `add(3, 2)` once. The function itself runs twice.)
4. **Clock.** Build the "second chance" cache from the table above. Compare its hit rate with LRU. (Room 3. Put A, B and C, read all three, and put D. A goes. With the requests of the program above and room for 1,000, the clock hits about 66 times in 100, and LRU 65.)
5. **One fetch only.** A popular page expires, and a thousand requests arrive before it is rebuilt. How do you make sure it is built once? (A question to think about. You need no code for it.)
6. **With an end.** Every entry also gets a time at which it ends. After that, `get` must not return it. (Room 2. Put a until 10 and b until 100. At 20, `get(a)` finds nothing. Then put c until 100. b must still be there.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Keep a running total. A large newcomer may push out several entries, so use <code>while</code> and not <code>if</code>. What do you do with a value larger than the whole cache?</p>
<p><strong>2.</strong> Call it after the cache is in a correct state again. The function might use the cache itself.</p>
<p><strong>3.</strong> A tuple of the arguments. Named arguments need a fixed order. If you have never written a function that returns a function, write a class: it keeps the function and the cache, and Python calls its method <code>__call__</code> when somebody “calls” the object.</p>
<p><strong>4.</strong> A fixed array of entries, a map from key to position, and one index for the hand. While the bit under the hand is set, unset it and move on.</p>
<p><strong>5.</strong> Keep a second map of fetches in progress. The first request starts one, and the others wait for it to finish. Go has this as <code>singleflight</code>.</p>
<p><strong>6.</strong> Remember the end next to the value. What do you do with an entry that you find, but that has ended? If you only answer “nothing” and leave it in, it goes on taking up room, and as the entry used last, it even pushes out others.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
# 1. `capacity` is a weight now, and so are the values
class WeightCache(LRUCache):
    def __init__(self, capacity: int) -> None:
        super().__init__(capacity)
        self.weight = 0

    def put(self, key: str, size: int) -> list[str]:
        dropped = []
        if key in self.node_of:
            self.drop(self.node_of[key])
        if size > self.capacity:
            return dropped  # it would push out everybody, and still not fit
        while self.weight + size > self.capacity:
            dropped.append(self.ring.prev.key)
            self.drop(self.ring.prev)
        self.node_of[key] = node = Node(key, size)
        self.link_first(node)
        self.weight += size
        return dropped

    def drop(self, node: Node) -> None:
        self.unlink(node)
        del self.node_of[node.key]
        self.weight -= node.value


class TellingCache(LRUCache):  # 2. first tidy up, and then tell
    def __init__(self, capacity: int, tell) -> None:
        super().__init__(capacity)
        self.tell = tell

    def put(self, key: str, value: int) -> None:
        oldest = self.ring.prev
        super().put(key, value)
        if oldest is not self.ring and oldest.key not in self.node_of:
            self.tell(self, oldest.key, oldest.value)


class Remembered:  # 3. the key holds all the arguments
    def __init__(self, function, capacity: int = 128) -> None:
        self.function = function
        self.cache = LRUCache(capacity)
        self.runs = 0

    def __call__(self, *args, **named):
        key = (args, tuple(sorted(named.items())))
        if key not in self.cache.node_of:
            self.runs += 1
            self.cache.put(key, self.function(*args, **named))
        return self.cache.get(key)


class ClockCache:  # 4. reading only sets a mark
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.entries: list[list] = []  # [key, value, used]
        self.place: dict[str, int] = {}
        self.hand = 0

    def get(self, key: str) -> int | None:
        if key not in self.place:
            return None
        entry = self.entries[self.place[key]]
        entry[2] = True
        return entry[1]

    def put(self, key: str, value: int) -> None:
        if key in self.place:
            self.entries[self.place[key]][1:] = [value, True]
        elif len(self.entries) < self.capacity:
            self.place[key] = len(self.entries)
            self.entries.append([key, value, False])
        else:
            while self.entries[self.hand][2]:
                # a second chance, but no third
                self.entries[self.hand][2] = False
                self.hand = (self.hand + 1) % self.capacity
            del self.place[self.entries[self.hand][0]]
            self.place[key] = self.hand
            self.entries[self.hand] = [key, value, False]
            self.hand = (self.hand + 1) % self.capacity


class EndingCache(LRUCache):  # 6. the value is a pair: (end, value)
    def read(self, key: str, now: int) -> int | None:
        node = self.node_of.get(key)
        if node is None:
            return None
        end, value = node.value
        if now >= end:
            # out with it, so that it takes no room from others
            self.unlink(node)
            del self.node_of[key]
            return None
        self.get(key)  # it counts as used
        return value


def hits(cache, items: int = 10_000, requests: int = 200_000) -> float:
    """The requests of `hit_rate`, for any cache."""
    found, seed = 0, 1
    for _ in range(requests):
        seed = seed * 48271 % 2147483647
        item = str(int(items ** (seed / 2147483647)))
        if cache.get(item) is None:
            cache.put(item, 1)
        else:
            found += 1
    return found / requests


if __name__ == "__main__":
    heavy = WeightCache(10)
    for key, size in (("a", 4), ("b", 5), ("c", 3), ("d", 9)):
        print(key, "drops", heavy.put(key, size), end=", ")
    print()

    def owner(cache: LRUCache, key: str, value: int) -> None:
        print("out:", key, "and inside:", cache.keys())

    telling = TellingCache(2, owner)
    for key in "abc":
        telling.put(key, 1)

    add = Remembered(lambda a, b: a + b)
    print(add(2, 3), add(2, 3), add(3, 2), "runs:", add.runs)

    clock = ClockCache(3)
    for key in "ABC":
        clock.put(key, 1)
    for key in "ABC":
        clock.get(key)
    clock.put("D", 1)
    print(sorted(clock.place))
    print("clock", hits(ClockCache(1000)), "lru", hits(LRUCache(1000)))

    ending = EndingCache(2)
    ending.put("a", (10, 1))
    ending.put("b", (100, 2))
    print(ending.read("a", 20), end=" ")
    ending.put("c", (100, 3))
    print(ending.read("b", 20), ending.read("c", 20))
```

Exercise 5 needs a second map, of the pages that are being built right now. The first request does not find the page in the cache, and not in this map either. So it writes itself in there and begins to build. The other 999 find the note and wait. When the page is ready, the first one puts it into the cache, wakes up everybody who is waiting, and takes out the note. **It must take out the note even if building the page has failed.** Otherwise, nobody will ever try again.

</details>
