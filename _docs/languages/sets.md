---
title: Sets
description: Python set, Rust HashSet and Go's map-as-set. Constant-time membership, removing duplicates, and set algebra for comparing collections, with the costs and pitfalls of each.
level: Beginner
time: 18 min
prereqs:
  - /languages/dictionaries/
next:
  - /languages/functional-programming/
  - /algorithms/graph/traversals-bfs-dfs/
---

## Why it matters

Two questions come up constantly: "have I seen this before?" and "what's different between these two collections?". A list answers the first by scanning every element, which is fine for ten items and painful for a hundred thousand. A set answers it in constant time, and it answers the second question with one operator.

Sets show up wherever you track visited nodes in a graph search, remove duplicate records, compare permissions or tags, or work out what changed between yesterday's and today's file listing.

## The mental model

### Step 1: A set is a dictionary without values

A hash set stores only keys. Everything from [dictionaries]({{ '/languages/dictionaries/' | relative_url }}) carries over: hashing picks a slot, collisions are resolved within the table, and the table grows to stay sparse. So adding, removing and testing membership all take `O(1)` on average.

It also inherits the rules. Elements must be hashable (Python), `Eq + Hash` (Rust) or comparable (Go), and must not change while they're in the set. There's no order you can rely on.

### Step 2: Membership is the whole point

`x in some_list` compares `x` with every element until it finds a match: `O(n)`. `x in some_set` hashes `x` and looks in one place: `O(1)`. If you test membership inside a loop over another collection, that's the difference between `O(n · m)` and `O(n + m)`. Converting a list to a set once, then testing against the set, is one of the most effective one-line speedups there is.

### Step 3: Set algebra is a loop of membership tests

Every set operation is built from the same move: walk one set and look things up in the other.

- **Union** `A ∪ B`: everything in either. Copy one, add the other: `O(|A| + |B|)`.
- **Intersection** `A ∩ B`: what both have. Walk the *smaller* set and test each item against the larger: `O(min(|A|, |B|))`. Good libraries do this for you.
- **Difference** `A − B`: in A but not B. Walk A: `O(|A|)`.
- **Symmetric difference** `A △ B`: in exactly one of them.
- **Subset** `A ⊆ B`: every item of A is in B. Can stop at the first miss.

### Step 4: Duplicates vanish, and so does order

Adding something that's already there does nothing. That's what makes `set(items)` a one-step deduplication. The catch: the result's order follows the hash table, not your input. If order matters, deduplicate with a seen-set while walking the list, or use a dictionary (Python's `dict.fromkeys(items)` keeps first-seen order).

### Step 5: Other kinds of set

- A **sorted set** (Rust `BTreeSet`) keeps elements in order, so it can answer "smallest element ≥ x" and iterate in order, at `O(log n)` per operation.
- A **bit set** stores small integers as bits in a word. Membership is one bit test and union is one OR instruction per 64 elements.
- A **Bloom filter** answers "possibly in the set" or "definitely not" in a tiny amount of memory, accepting some false positives.

## Try it yourself

{% include viz.html type="set-ops" %}

Worth trying:

1. Run the default **intersection**. It tests only the 3 items of B, not the 6 of A.
2. Swap the contents of A and B and run again. The cost is the same, because the smaller set is always the one walked.
3. Try **Is A a subset of B?** with A = `bob, gil` and then A = `bob, zed`. The second one stops at the first miss.

## Membership and removing duplicates

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
if __name__ == "__main__":
    banned = {"spam", "scam", "phish"}
    print("scam" in banned, "hello" in banned)   # True False
    banned.add("spam")                           # already there: no change
    banned.discard("nothing")                    # no error if missing
    print(len(banned))                           # 3

    emails = ["b@x.io", "a@x.io", "b@x.io", "c@x.io", "a@x.io"]
    print(len(set(emails)))                      # 3 unique (order lost)
    print(list(dict.fromkeys(emails)))           # ['b@x.io', 'a@x.io', 'c@x.io'] (order kept)

    seen, dupes = set(), []
    for e in emails:
        if e in seen:
            dupes.append(e)
        seen.add(e)
    print(dupes)                                 # ['b@x.io', 'a@x.io']
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashSet;

fn main() {
    let mut banned: HashSet<&str> = HashSet::from(["spam", "scam", "phish"]);
    println!("{} {}", banned.contains("scam"), banned.contains("hello")); // true false
    let added = banned.insert("spam"); // false: it was already there
    banned.remove("nothing");
    println!("{} {}", added, banned.len()); // false 3

    let emails = ["b@x.io", "a@x.io", "b@x.io", "c@x.io", "a@x.io"];
    let unique: HashSet<&str> = emails.iter().copied().collect();
    println!("{}", unique.len()); // 3

    // Keep first-seen order: insert() returns false for repeats.
    let mut seen = HashSet::new();
    let ordered: Vec<&str> = emails.iter().copied().filter(|e| seen.insert(*e)).collect();
    println!("{:?}", ordered); // ["b@x.io", "a@x.io", "c@x.io"]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func main() {
	// Go has no set type. A map to the empty struct is the idiom:
	// struct{} takes no memory, and the keys are the set.
	banned := map[string]struct{}{"spam": {}, "scam": {}, "phish": {}}
	_, isBanned := banned["scam"]
	_, other := banned["hello"]
	fmt.Println(isBanned, other) // true false
	banned["spam"] = struct{}{}  // already there: no change
	delete(banned, "nothing")
	fmt.Println(len(banned)) // 3

	emails := []string{"b@x.io", "a@x.io", "b@x.io", "c@x.io", "a@x.io"}
	seen := map[string]bool{} // map[T]bool reads more naturally: if seen[e]
	var ordered, dupes []string
	for _, e := range emails {
		if seen[e] {
			dupes = append(dupes, e)
			continue
		}
		seen[e] = true
		ordered = append(ordered, e)
	}
	fmt.Println(ordered, dupes) // [b@x.io a@x.io c@x.io] [b@x.io a@x.io]
}
```

</div>
</div>

## Set algebra

A practical example: compare the permissions a user has with the ones a page needs.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
if __name__ == "__main__":
    has = {"read", "write", "comment"}
    needs = {"read", "write", "admin"}

    print(sorted(has | needs))     # union:        ['admin', 'comment', 'read', 'write']
    print(sorted(has & needs))     # intersection: ['read', 'write']
    print(sorted(needs - has))     # missing:      ['admin']
    print(sorted(has ^ needs))     # in only one:  ['admin', 'comment']
    print(needs <= has)            # subset?       False
    print({"read"} <= has)         # True

    # Methods accept any iterable, operators need two sets.
    print(sorted(has.union(["share"])))   # ['comment', 'read', 'share', 'write']
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeSet;

fn main() {
    // BTreeSet keeps items sorted, so the output is predictable.
    let has: BTreeSet<&str> = ["read", "write", "comment"].into();
    let needs: BTreeSet<&str> = ["read", "write", "admin"].into();

    println!("{:?}", &has | &needs); // {"admin", "comment", "read", "write"}
    println!("{:?}", &has & &needs); // {"read", "write"}
    println!("{:?}", &needs - &has); // {"admin"}
    println!("{:?}", &has ^ &needs); // {"admin", "comment"}
    println!("{}", needs.is_subset(&has)); // false

    // The methods return lazy iterators, no new set unless you collect.
    let missing: Vec<&&str> = needs.difference(&has).collect();
    println!("{:?}", missing); // ["admin"]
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
)

type set map[string]struct{}

func of(items ...string) set {
	s := set{}
	for _, x := range items {
		s[x] = struct{}{}
	}
	return s
}

func (s set) has(x string) bool { _, ok := s[x]; return ok }

func union(a, b set) set {
	out := maps.Clone(a)
	maps.Copy(out, b)
	return out
}

func intersect(a, b set) set {
	if len(a) > len(b) {
		a, b = b, a // walk the smaller one
	}
	out := set{}
	for x := range a {
		if b.has(x) {
			out[x] = struct{}{}
		}
	}
	return out
}

func minus(a, b set) set {
	out := set{}
	for x := range a {
		if !b.has(x) {
			out[x] = struct{}{}
		}
	}
	return out
}

func sorted(s set) []string { return slices.Sorted(maps.Keys(s)) }

func main() {
	has := of("read", "write", "comment")
	needs := of("read", "write", "admin")
	fmt.Println(sorted(union(has, needs)))     // [admin comment read write]
	fmt.Println(sorted(intersect(has, needs))) // [read write]
	fmt.Println(sorted(minus(needs, has)))     // [admin]
	fmt.Println(len(minus(needs, has)) == 0)   // false: needs is not a subset of has
}
```

</div>
</div>

## Comparing two snapshots

"What was added, removed and kept?" between two lists of files, users or config keys is three set operations.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def diff(before, after):
    before, after = set(before), set(after)
    return sorted(after - before), sorted(before - after), sorted(before & after)


if __name__ == "__main__":
    yesterday = ["a.txt", "b.txt", "c.txt"]
    today = ["b.txt", "c.txt", "d.txt", "e.txt"]
    added, removed, kept = diff(yesterday, today)
    print("added:", added)       # added: ['d.txt', 'e.txt']
    print("removed:", removed)   # removed: ['a.txt']
    print("kept:", kept)         # kept: ['b.txt', 'c.txt']
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeSet;

fn diff<'a>(before: &[&'a str], after: &[&'a str]) -> (Vec<&'a str>, Vec<&'a str>, Vec<&'a str>) {
    let b: BTreeSet<&str> = before.iter().copied().collect();
    let a: BTreeSet<&str> = after.iter().copied().collect();
    (
        a.difference(&b).copied().collect(),
        b.difference(&a).copied().collect(),
        b.intersection(&a).copied().collect(),
    )
}

fn main() {
    let yesterday = ["a.txt", "b.txt", "c.txt"];
    let today = ["b.txt", "c.txt", "d.txt", "e.txt"];
    let (added, removed, kept) = diff(&yesterday, &today);
    println!("added: {:?}", added); // added: ["d.txt", "e.txt"]
    println!("removed: {:?}", removed); // removed: ["a.txt"]
    println!("kept: {:?}", kept); // kept: ["b.txt", "c.txt"]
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

func diff(before, after []string) (added, removed, kept []string) {
	b := map[string]bool{}
	for _, x := range before {
		b[x] = true
	}
	a := map[string]bool{}
	for _, x := range after {
		a[x] = true
		if b[x] {
			kept = append(kept, x)
		} else {
			added = append(added, x)
		}
	}
	for _, x := range before {
		if !a[x] {
			removed = append(removed, x)
		}
	}
	slices.Sort(added)
	slices.Sort(removed)
	slices.Sort(kept)
	return
}

func main() {
	yesterday := []string{"a.txt", "b.txt", "c.txt"}
	today := []string{"b.txt", "c.txt", "d.txt", "e.txt"}
	added, removed, kept := diff(yesterday, today)
	fmt.Println("added:", added)     // added: [d.txt e.txt]
	fmt.Println("removed:", removed) // removed: [a.txt]
	fmt.Println("kept:", kept)       // kept: [b.txt c.txt]
}
```

</div>
</div>

## How the three compare

| | Python `set` | Rust `HashSet` / `BTreeSet` | Go |
| --- | --- | --- | --- |
| Type | Built in; `frozenset` is immutable and hashable | Standard library | None; use `map[T]struct{}` or `map[T]bool` |
| Literal | `{1, 2}` (but `{}` is an empty dict) | `HashSet::from([1, 2])` | `map[int]struct{}{1: {}, 2: {}}` |
| Add / test | `add`, `in` | `insert` (returns bool), `contains` | `s[x] = ...`, `_, ok := s[x]` |
| Algebra | <code>&#124;</code> <code>&amp;</code> <code>-</code> <code>^</code> <code>&lt;=</code> | The same operators on references, or iterator methods | Write the loops |
| Sorted variant | Sort when needed | `BTreeSet` | Sort the keys |
| A set of sets | `frozenset` elements | `BTreeSet<BTreeSet<T>>` (HashSet isn't `Hash`) | Keys must be comparable, so encode inner sets |

## Mistakes that bite

- **`{}` is not an empty set in Python.** It's an empty dict. Use `set()`.
- **Testing membership against a list in a loop.** `if user in allowed_list` inside a loop over a million users is a million scans. Build `set(allowed_list)` once.
- **Expecting order.** `list(set(xs))` returns the unique items in an arbitrary order that can change between runs. Use the seen-set loop or `dict.fromkeys` when order matters.
- **Putting mutable things in a set.** Lists can't go into a Python set, and objects whose hash depends on fields you change get lost inside one.
- **Modifying a set while iterating it.** Python raises `RuntimeError`; collect changes and apply them afterwards.
- **NaN.** `float("nan") != float("nan")`, so a set can hold several NaNs and `nan in s` can be false. Rust sidesteps this: `f64` isn't `Eq`, so it can't be a set element.

## Choosing a set

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Use a hash set when

- You test "is x in here?" more than once.
- You need unique values and don't care about order.
- You're comparing two collections: what's shared, missing or new.
- You track visited items in a search or a crawler.

</div>
<div class="verdict-no" markdown="1">
### Use something else when

- You also need a value per item: a dictionary.
- You need the items in order, or the nearest item to x: a sorted set (`BTreeSet`), or a sorted list with binary search.
- The items are small integers: a bit set or a boolean array.
- There are billions of items and occasional false positives are fine: a Bloom filter.

</div>
</div>

## Check yourself

<details class="check">
<summary>A has 1,000,000 items and B has 10. About how many lookups does a good A ∩ B take?</summary>
<p>10. Walk the smaller set and test each item against the larger one.</p>
</details>

<details class="check">
<summary>How do you remove duplicates from a Python list but keep the first occurrence of each, in order?</summary>
<p><code>list(dict.fromkeys(items))</code>, or a loop with a seen-set that appends an item only the first time it's seen.</p>
</details>

<details class="check">
<summary>Why does Go's set idiom use map[T]struct{} rather than map[T]bool?</summary>
<p>struct{} has zero size, so the map stores only keys, and there's no way to get a "false" entry that is present but means absent. map[T]bool is also common because <code>if seen[x]</code> reads nicely; both work.</p>
</details>

<details class="check">
<summary>In Rust, why can't you put a HashSet inside another HashSet?</summary>
<p>HashSet doesn't implement Hash, because its iteration order isn't fixed, so two equal sets could hash differently. A BTreeSet has a defined order and does implement Hash.</p>
</details>
