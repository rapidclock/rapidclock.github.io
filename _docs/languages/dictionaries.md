---
title: Dictionaries and Hash Maps
description: Python dict, Rust HashMap and Go map. How a hash map finds a key in constant time, what makes a good key, why iteration order differs, and the counting and grouping patterns you'll use every day.
level: Beginner
time: 25 min
prereqs:
  - /languages/arrays/
next:
  - /languages/sets/
  - /languages/functional-programming/
---

## Why it matters

Whenever you find yourself searching a list for "the entry whose name is X", you want a dictionary. It answers "what's stored under this key?" in about the same time whether it holds ten entries or ten million. Counting words, caching results, grouping records, indexing rows by ID, remembering what you've already seen: most programs lean on a hash map somewhere.

It's worth knowing how they work, because the rules that trip people up all come straight from the mechanism: why a list can't be a key in Python, why Go randomizes iteration order on purpose, why two goroutines writing to one map crash the program, and why Rust's default hashing is slower than you might expect.

## The mental model

### Step 1: Turn the key into an array index

A hash map is an [array]({{ '/languages/arrays/' | relative_url }}) of **buckets** plus a **hash function**. The hash function turns any key into a big integer, and the remainder after dividing by the number of buckets picks a bucket. To find a key, hash it, jump straight to its bucket, and look only there. No scanning.

The hash function must be deterministic (the same key always gives the same hash) and should spread keys evenly, so that buckets fill up evenly.

### Step 2: Collisions are normal

There are far more possible keys than buckets, so different keys regularly land in the same bucket. Two classic ways to cope:

- **Separate chaining:** each bucket holds a small list of entries. Look up a key by walking its bucket's list.
- **Open addressing:** every entry lives in the array itself. If the slot is taken, try the next one (linear probing) until you find the key or an empty slot.

Either way, a lookup compares the key with the few entries that share its bucket. That's why keys need an **equality** check as well as a hash. The three languages in this guide all use open addressing, in refined forms: CPython probes with a scrambled sequence, and Rust's `HashMap` and Go's maps (since Go 1.24) use "Swiss tables", which check 8 or 16 slots at once using a few bits of the hash stored alongside.

### Step 3: Stay sparse by resizing

As the table fills, collisions and probe runs get longer. So when the **load factor**, entries divided by slots, passes a threshold (two thirds in CPython, seven eighths in Swiss tables), the map allocates a bigger table and re-inserts everything. That's `O(n)` once, but like a growing array it happens rarely enough that inserts stay `O(1)` on average.

### Step 4: Keys must not change

A key's bucket is fixed by its hash at the moment it's inserted. If the key later changes, its hash changes too, and the map looks in the wrong bucket: the entry is still there but can't be found. So:

- **Python** only accepts *hashable* keys: strings, numbers, tuples of hashable things, frozen sets. Lists and dicts are mutable and can't be keys.
- **Rust** requires `Eq + Hash`, and the map owns its keys, so you can't mutate one while it's inside.
- **Go** requires *comparable* types: no slices, maps or functions. Arrays and structs of comparable fields are fine.

Equal keys must have equal hashes. If you define your own equality, define the hash from the same fields.

### Step 5: Order is a policy decision

The physical order of the table depends on hash values, so it looks random. Each language makes a deliberate choice:

- **Python** dicts remember insertion order, guaranteed since 3.7. They keep a compact array of entries in the order added, plus a separate index table.
- **Rust** gives no guarantee. Use `BTreeMap` for sorted keys, or the `indexmap` crate for insertion order.
- **Go** randomizes the starting point of every `range` over a map, so nobody can come to rely on an order.

### Step 6: Hashes are seeded at random

If an attacker can predict your hash function, they can send thousands of keys that all land in one bucket, turning every lookup into a long scan. This "hash flooding" took down web servers in 2011. Since then, the default string hash in Python, Rust and Go is seeded randomly per process (or per map). It's also why Rust's default `HashMap` uses SipHash, which is harder to attack but slower than a plain hash; you can swap in a faster hasher when keys aren't attacker-controlled.

## Try it yourself

{% include viz.html type="hash-map" %}

Worth trying:

1. Step through the word count with **separate chaining**. Watch "on" collide with "cat" in bucket 7, and watch the table double when the seventh distinct word arrives.
2. Switch to **open addressing** and run the same words. Colliding keys now slide into the next free slot.
3. In open addressing, delete `cat`, then look up a word that was stored after it in the same run of slots. The deleted marker keeps it findable.

## Create, read, update and delete

The biggest difference is what happens when the key is missing: Python raises, Rust gives you an `Option`, Go silently gives you the zero value.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
if __name__ == "__main__":
    stock = {"apple": 3, "pear": 0}
    stock["fig"] = 12                  # insert or overwrite
    stock["apple"] += 1                # update
    print(stock["apple"])              # 4
    print(stock.get("kiwi"))           # None: get() never raises
    print(stock.get("kiwi", 0))        # 0
    print("pear" in stock)             # True: the key exists, even with value 0

    try:
        stock["kiwi"]
    except KeyError as err:
        print("missing:", err)         # missing: 'kiwi'

    removed = stock.pop("pear")        # delete and return the value
    print(removed, stock)              # 0 {'apple': 4, 'fig': 12}
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

fn main() {
    let mut stock: HashMap<&str, i32> = HashMap::from([("apple", 3), ("pear", 0)]);
    stock.insert("fig", 12); // returns the old value, if any
    *stock.get_mut("apple").unwrap() += 1;
    println!("{}", stock["apple"]); // 4  (indexing panics if missing)
    println!("{:?}", stock.get("kiwi")); // None
    println!("{}", stock.get("kiwi").copied().unwrap_or(0)); // 0
    println!("{}", stock.contains_key("pear")); // true

    let removed = stock.remove("pear"); // Option<i32>
    let mut left: Vec<_> = stock.iter().collect();
    left.sort(); // HashMap order is arbitrary, so sort to print
    println!("{:?} {:?}", removed, left); // Some(0) [("apple", 4), ("fig", 12)]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func main() {
	stock := map[string]int{"apple": 3, "pear": 0}
	stock["fig"] = 12
	stock["apple"]++
	fmt.Println(stock["apple"]) // 4
	fmt.Println(stock["kiwi"])  // 0: a missing key reads as the zero value

	// The "comma ok" form tells missing apart from zero.
	v, ok := stock["pear"]
	fmt.Println(v, ok) // 0 true
	_, ok = stock["kiwi"]
	fmt.Println(ok) // false

	delete(stock, "pear")          // no error if the key is absent
	fmt.Println(len(stock), stock) // 2 map[apple:4 fig:12]  (Println sorts keys)

	var nilMap map[string]int
	fmt.Println(nilMap["x"]) // 0: reading a nil map is fine
	// nilMap["x"] = 1      // panic: assignment to entry in nil map
}
```

</div>
</div>

## Count and group

Counting things and grouping things are the two jobs you'll do most. Each language has a tidy way to say "start from a default if the key is new".

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter, defaultdict

if __name__ == "__main__":
    words = "the cat sat on the mat the end".split()

    counts = Counter(words)
    print(counts.most_common(2))           # [('the', 3), ('cat', 1)]

    by_letter = defaultdict(list)          # missing keys start as []
    for w in words:
        by_letter[w[0]].append(w)
    print(dict(by_letter))
    # {'t': ['the', 'the', 'the'], 'c': ['cat'], 's': ['sat'], 'o': ['on'], 'm': ['mat'], 'e': ['end']}

    # Without the helpers: setdefault or get
    lengths = {}
    for w in words:
        lengths.setdefault(len(w), set()).add(w)
    print(sorted(lengths[3]))              # ['cat', 'end', 'mat', 'sat', 'the']
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BTreeMap, HashMap};

fn main() {
    let words: Vec<&str> = "the cat sat on the mat the end".split_whitespace().collect();

    // The entry API: one hash lookup, whether the key is new or not.
    let mut counts: HashMap<&str, usize> = HashMap::new();
    for &w in &words {
        *counts.entry(w).or_insert(0) += 1;
    }
    let mut top: Vec<(&str, usize)> = counts.into_iter().collect();
    top.sort_by(|a, b| b.1.cmp(&a.1).then(a.0.cmp(b.0)));
    println!("{:?}", &top[..2]); // [("the", 3), ("cat", 1)]

    // BTreeMap keeps keys sorted, handy for printing.
    let mut by_letter: BTreeMap<char, Vec<&str>> = BTreeMap::new();
    for &w in &words {
        by_letter.entry(w.chars().next().unwrap()).or_default().push(w);
    }
    println!("{:?}", by_letter);
    // {'c': ["cat"], 'e': ["end"], 'm': ["mat"], 'o': ["on"], 's': ["sat"], 't': ["the", "the", "the"]}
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

func main() {
	words := strings.Fields("the cat sat on the mat the end")

	counts := map[string]int{}
	for _, w := range words {
		counts[w]++ // the zero value makes counting free
	}
	fmt.Println(counts["the"], counts["cat"]) // 3 1

	byLetter := map[byte][]string{}
	for _, w := range words {
		byLetter[w[0]] = append(byLetter[w[0]], w) // nil slice + append works
	}
	// Map order is random; sort the keys for stable output.
	for _, k := range slices.Sorted(maps.Keys(byLetter)) {
		fmt.Printf("%c=%v ", k, byLetter[k])
	}
	fmt.Println() // c=[cat] e=[end] m=[mat] o=[on] s=[sat] t=[the the the]
}
```

</div>
</div>

## Composite keys

When the key is really two or more things, such as a grid position or a (user, day) pair, combine them into one hashable value rather than nesting maps or gluing strings together.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


@dataclass(frozen=True)        # frozen: immutable, so hashable
class Cell:
    row: int
    col: int


if __name__ == "__main__":
    seen = {(0, 0): "start", (2, 3): "goal"}   # tuples are hashable
    print(seen[(2, 3)])                         # goal

    walls = {Cell(1, 1): True}
    print(Cell(1, 1) in walls)                  # True: equal fields, equal hash

    try:
        {[1, 2]: "no"}
    except TypeError:
        print("lists can't be keys")            # TypeError: unhashable type
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash)]
struct Cell {
    row: i32,
    col: i32,
}

fn main() {
    let seen: HashMap<(i32, i32), &str> = HashMap::from([((0, 0), "start"), ((2, 3), "goal")]);
    println!("{}", seen[&(2, 3)]); // goal

    let mut walls = HashMap::new();
    walls.insert(Cell { row: 1, col: 1 }, true);
    println!("{}", walls.contains_key(&Cell { row: 1, col: 1 })); // true
    // f64 is not Eq or Hash (NaN != NaN), so it can't be a key directly.
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type cell struct{ row, col int }

func main() {
	seen := map[[2]int]string{
		{0, 0}: "start",
		{2, 3}: "goal",
	}
	fmt.Println(seen[[2]int{2, 3}]) // goal: arrays are comparable

	walls := map[cell]bool{
		{1, 1}: true,
	}
	fmt.Println(walls[cell{1, 1}]) // true: structs of comparable fields work
	// map[[]int]string{} would not compile: slices are not comparable.
}
```

</div>
</div>

## How the three compare

| | Python `dict` | Rust `HashMap<K, V>` | Go `map[K]V` |
| --- | --- | --- | --- |
| Missing key, plain access | `KeyError` | Panic on `map[&k]` | Zero value |
| Safe lookup | `d.get(k)`, `k in d` | `get(&k)` → `Option` | `v, ok := m[k]` |
| Insert-or-update | `d[k] = v`, `setdefault` | `insert`, `entry(k).or_insert(v)` | `m[k] = v` |
| Iteration order | Insertion order | Unspecified | Randomized on purpose |
| Sorted map | Sort the keys | `BTreeMap` | Sort the keys |
| Key requirement | Hashable | `Eq + Hash` | Comparable |
| Default hash | Randomized SipHash for `str` | SipHash-1-3, random seed | Random seed per map |
| Concurrent writes | Single operations are safe; read-modify-write needs a lock | Won't compile without a lock | Crashes: "concurrent map writes" |

## Mistakes that bite

- **Checking "is it there?" with the value.** In Go, `m[k] == 0` can't tell "missing" from "stored zero"; use `v, ok := m[k]`. In Python, `if d.get(k):` treats `0`, `""` and `[]` as missing; use `k in d`.
- **Relying on order you weren't promised.** Code that passes tests because a Rust `HashMap` happened to iterate in a nice order can break with a different seed. Sort, or use `BTreeMap`.
- **Writing to a Go map from several goroutines.** The runtime detects it and kills the program. Guard the map with a `sync.Mutex`, use `sync.Map` for the specific read-mostly cases it's designed for, or give each goroutine its own map and merge.
- **Modifying a dict while iterating it.** Python raises `RuntimeError: dictionary changed size during iteration`. Iterate over `list(d)` instead, or build a new dict. Go allows deletes during `range` but new entries may or may not be visited.
- **Mutable keys.** A Python object whose `__hash__` uses fields you later change becomes unfindable. Make key types immutable (`frozen=True`, tuples).
- **Writing to a nil map in Go.** `var m map[string]int` reads fine and panics on write. Create it with `make` or a literal.
- **Double lookups.** `if k in d: d[k] += 1 else: d[k] = 1` hashes twice. `Counter`, `defaultdict`, Rust's `entry` and Go's zero value all do it in one step.

## Choosing a key-value structure

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Use a hash map when

- You look things up by key far more often than you scan everything.
- Keys are arbitrary: strings, IDs, tuples.
- You're counting, grouping, deduplicating with extra data, or caching.

</div>
<div class="verdict-no" markdown="1">
### Use something else when

- Keys are small dense integers (0 to n): a plain array indexed by key is faster and smaller.
- You need keys in sorted order, or "the first key ≥ x": a sorted map such as Rust's `BTreeMap`, or a sorted list with binary search.
- You only need membership, no values: a [set]({{ '/languages/sets/' | relative_url }}).
- You have a handful of entries: a short list of pairs can be just as fast and keeps order.

</div>
</div>

## Check yourself

<details class="check">
<summary>Why can a tuple be a Python dict key but a list can't?</summary>
<p>A key's hash must never change while it's in the dict, or the dict would look in the wrong slot. Tuples are immutable (as long as their contents are hashable); lists can change, so Python refuses to hash them.</p>
</details>

<details class="check">
<summary>In Go, counts := map[string]int{}; counts["x"]++ works without initializing "x". Why?</summary>
<p>Reading a missing key returns the zero value, 0, so counts["x"]++ reads 0, adds 1, and stores 1.</p>
</details>

<details class="check">
<summary>A map doubles its capacity whenever it passes three-quarters full. Why does that keep inserts O(1) on average even though each resize is O(n)?</summary>
<p>Each resize re-inserts n entries but then allows about n more inserts before the next one. The resize cost spread across those inserts is a constant per insert, the same argument as for a growing array.</p>
</details>

<details class="check">
<summary>Your Rust program spends a lot of time hashing integer IDs that come from your own database. What could you change?</summary>
<p>The default SipHash protects against hash flooding by untrusted input, at some speed cost. For trusted keys, a faster hasher such as FxHash or ahash (from crates) is a common, safe choice.</p>
</details>
