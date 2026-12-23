---
title: LSM Tree
description: How databases such as RocksDB and Cassandra take in huge numbers of writes. Collect changes in memory, write them out sorted, and never change a file again. Learn how reads still find the right value, and what deleting means when nothing can be changed.
level: Intermediate
time: 45 min
prereqs:
  - /data-structures/storage/b-tree/
  - /data-structures/hashing/bloom-filter/
  - /data-structures/trees/heaps/
next:
  - /data-structures/choosing/
  - /data-structures/lists/skip-lists/
---

## The problem

Ten thousand electricity meters report their reading every second. All of it has to be stored on disk, and stay searchable.

A [B-tree](/data-structures/storage/b-tree/) finds the right leaf for each reading, and changes it there. Each meter's readings are in a different leaf. So 10,000 readings mean up to 10,000 blocks to be written, in 10,000 different places. A reading has 16 bytes, and a block has 4,096. We would write **256 times as much as we have to store**, and most disks cannot keep up.

What is a disk good at? Writing one long piece from beginning to end. The simplest way to use that is to append everything to the end of one file. That is as fast as the disk can go. But the file has no order. Finding one meter means reading all of it.

So we have two extremes: fast writes with hopeless reads, and good reads with slow writes. **The LSM tree is a well-chosen point in between.** The name stands for *log-structured merge*. It says how it works: write as if to a log, and merge later.

## Building the idea

### Step 1: Collect in memory, then write in one go

Keep the newest changes **in memory**, in order. When there are enough of them, say a thousand, write them all to a new file, sorted, in one go. Such a file is called a **run**. Then start again with an empty memory.

One trip to the disk for a thousand changes, and not a thousand trips. And each run is sorted, so finding something in it is easy.

> A run is never changed again. Not one byte.

That rule makes everything else simple. Nobody has to make room in the middle of a file, and whoever is reading a run can never be disturbed by a writer.

### Step 2: Reading: the newest wins

Suppose key 1 was set to 10, and later to 11. Now 10 is in an old run and 11 is in a newer one. Both are on disk. Which is right?

The newest. So look **in memory first, then in the newest run, then in the next older one**, and stop at the first hit. Everything further down is out of date.

```text
   in memory      [8=80]
   ------------------------------------------- disk
   newer run      [1=11  3=gone  4=40]
   older run      [1=10  3=30  6=60]
```

Look for 1: not in memory, but in the newer run. The answer is 11. The 10 is still there, and nobody ever gets to see it.

### Step 3: Deleting means writing

How do you delete key 3, if no run may be changed? You cannot take it out. If you only forget it in memory, then the next search finds the old 30 in the older run. The dead value comes back.

So **write down that it is gone**. Such a note is called a *tombstone*. It is an entry like any other, with the value "gone". A search for 3 finds it before the old value, and knows the answer: not there.

Yes, this means that deleting makes the database *larger* at first.

### Step 4: Merging, so that it does not get out of hand

With every run, there is one more place to look. After a day there would be thousands.

So from time to time, **merge** several runs into one. They are sorted, so that is easy: look at the first key of each, take the smallest, write it, and go on. ([Merging sorted files](/data-structures/trees/heaps/#merging-sorted-files) on the heap page does the same.) If the same key is at the front of several runs, only the newest value is copied. The old runs are then deleted.

It runs in the background, reads from beginning to end and writes from beginning to end. That is what disks do best.

And the tombstones? They may only be thrown away if **no older run is left** that could still contain the key. Otherwise the dead value would come back after all.

When do you merge what? A simple rule: as soon as there are **four runs of about the same size**, make one out of them. That one is four times as large. When there are four of those, merge them as well, and so on. Then every entry is copied again only a few times in its life, and there are never many runs.

### Step 5: Do not look where there is nothing

A search for a key that does not exist is the worst case. It has to look into *every* run before it can say no.

So keep a [Bloom filter](/data-structures/hashing/bloom-filter/) in memory for each run. It answers "surely not here" or "perhaps". Ten bits for each key are enough to be right 99 times out of 100. Now most runs are ruled out without touching the disk.

A run also never changes, which suits a Bloom filter: nothing ever has to be removed from it.

### Step 6: What if the power fails?

The newest changes are only in memory. If the machine stops, they are lost.

So before anything else, **append each change to a log** on disk. Appending is fast. The log is never searched. It is only read after a crash, to rebuild the memory. When the memory has been written out as a run, the log can be emptied. The first problem below builds one.

These six ideas are the whole structure. Each is simple, and you know most of them from other pages.

## What people get wrong

- **"It is a tree."** Hardly. It is a small ordered structure in memory and a few sorted files. The name comes from the first version, which used trees for both.
- **"Deleting frees space."** Not until the note and the old value meet in a merge. On a disk that is nearly full, deleting a lot may even fill it.
- **"Reads are slow."** For single keys, they are close to a B-tree, thanks to the filters. For *ranges* they are slower, since a filter cannot rule out a range, and every run has to take part.
- **"Data is written once."** It is copied again in each merge. In our test below, 3.6 times. In large databases, 10 to 30 times is normal.
- **"It is always better for writing."** If merging cannot keep up, runs pile up, reads get slower, and in the end new writes have to wait.

## Try it yourself

Memory holds three entries here, and four runs are merged into one. ✕ means "gone".

{% include viz.html type="lsm-tree" %}

1. **Get** 3. Where is the old value 30, and why is it not the answer?
2. **Get** 6, then **Get** 5. How many runs were really read?
3. Set **Key** to 6 and press **Delete**, then **Get** 6.
4. Press **Put 3 more** until there are four runs. Watch which entries survive the merge.

## Operations and their cost

`r` is the number of runs, and `n` the number of keys.

| Operation | Disk | Why |
| --- | --- | --- |
| Put, delete | One line at the end of the log | Everything else happens later, in one go. |
| Later, for each entry | Copied about `log₄(n / memory)` times | Once for each level of merging. |
| Get a key that exists | About 1 read | The filters rule out the other runs. |
| Get a key that does not | About `r / 100` reads | Only when a filter is wrong. |
| Range | `r` reads to begin with | Every run may hold a part of it. |

Space: old values and tombstones stay until they are merged away. With this rule for merging, there are moments when the data takes twice the space, since the old runs are deleted only after the new one is complete.

## Build it by hand

The runs are lists in memory here. On disk they would be files, and everything else stays the same.

### Build 1: A filter

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from bisect import bisect_left


class Filter:
    """A Bloom filter: 'surely not here', or 'perhaps'. Ten bits for each key."""

    def __init__(self, keys: list[int]) -> None:
        self.bits = [False] * (10 * len(keys))
        for key in keys:
            for place in self.places(key):
                self.bits[place] = True

    def places(self, key: int) -> list[int]:
        h = key * 0x9E3779B97F4A7C15 % 2**64
        a, b = h >> 32, h % 2**32
        return [(a + i * b) % len(self.bits) for i in range(7)]

    def perhaps(self, key: int) -> bool:
        return all(self.bits[place] for place in self.places(key))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// A Bloom filter: "surely not here", or "perhaps". Ten bits for each key.
struct Filter(Vec<bool>);

impl Filter {
    fn new(keys: &[u64]) -> Self {
        let mut filter = Filter(vec![false; 10 * keys.len()]);
        for &key in keys {
            for place in filter.places(key) {
                filter.0[place] = true;
            }
        }
        filter
    }

    fn places(&self, key: u64) -> [usize; 7] {
        let h = key.wrapping_mul(0x9E3779B97F4A7C15);
        let (a, b) = (h >> 32, h & 0xFFFF_FFFF);
        std::array::from_fn(|i| ((a + i as u64 * b) % self.0.len() as u64) as usize)
    }

    fn perhaps(&self, key: u64) -> bool {
        self.places(key).iter().all(|&place| self.0[place])
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Filter is a Bloom filter: "surely not here", or "perhaps". Ten bits for each key.
type Filter []bool

func newFilter(entries []Entry) Filter {
	filter := make(Filter, 10*len(entries))
	for _, e := range entries {
		for _, place := range filter.places(e.key) {
			filter[place] = true
		}
	}
	return filter
}

func (f Filter) places(key uint64) (places [7]uint64) {
	h := key * 0x9E3779B97F4A7C15
	a, b := h>>32, h&0xFFFFFFFF
	for i := range places {
		places[i] = (a + uint64(i)*b) % uint64(len(f))
	}
	return places
}

func (f Filter) perhaps(key uint64) bool {
	for _, place := range f.places(key) {
		if !f[place] {
			return false
		}
	}
	return true
}
```

</div>
</div>

That is the filter from the [Bloom filter](/data-structures/hashing/bloom-filter/) page, in short.

### Build 2: A run

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Run:
    """Sorted, and never changed again. On disk, this is a file."""

    def __init__(self, entries: list[tuple[int, int | None]], level: int) -> None:
        self.keys = [key for key, _ in entries]
        self.values = [value for _, value in entries]  # None: this key was deleted
        self.level = level  # how often it was merged
        self.filter = Filter(self.keys)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Entry = (u64, Option<i64>); // None: this key was deleted

/// Sorted, and never changed again. On disk, this is a file.
struct Run {
    entries: Vec<Entry>,
    level: u32, // how often it was merged
    filter: Filter,
}

impl Run {
    fn new(entries: Vec<Entry>, level: u32) -> Self {
        let keys: Vec<u64> = entries.iter().map(|e| e.0).collect();
        Run {
            entries,
            level,
            filter: Filter::new(&keys),
        }
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
const gone = -1 // the value of a key that was deleted

type Entry struct {
	key   uint64
	value int
}

// Run is sorted, and never changed again. On disk, this is a file.
type Run struct {
	entries []Entry
	level   int // how often it was merged
	filter  Filter
}

func newRun(entries []Entry, level int) Run {
	return Run{entries, level, newFilter(entries)}
}
```

</div>
</div>

### Build 3: Merge

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def merge(runs: list[Run], drop_deleted: bool) -> list[tuple[int, int | None]]:
    """One sorted list out of several, oldest run first. For each key, the newest wins."""
    at, out = [0] * len(runs), []
    while True:
        fronts = [run.keys[i] for run, i in zip(runs, at) if i < len(run.keys)]
        if not fronts:
            return out
        key, value = min(fronts), None
        for n, run in enumerate(runs):
            if at[n] < len(run.keys) and run.keys[at[n]] == key:
                value = run.values[at[n]]  # a later run overwrites an earlier one
                at[n] += 1
        if value is not None or not drop_deleted:
            out.append((key, value))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// One sorted list out of several, oldest run first. For each key, the newest wins.
fn merge(runs: &[Run], drop_deleted: bool) -> Vec<Entry> {
    let (mut at, mut out) = (vec![0; runs.len()], Vec::new());
    loop {
        let fronts = runs
            .iter()
            .zip(&at)
            .filter_map(|(run, &i)| run.entries.get(i));
        let Some(key) = fronts.map(|e| e.0).min() else {
            return out;
        };
        let mut value = None;
        for (run, i) in runs.iter().zip(&mut at) {
            if run.entries.get(*i).is_some_and(|e| e.0 == key) {
                value = run.entries[*i].1; // a later run overwrites an earlier one
                *i += 1;
            }
        }
        if value.is_some() || !drop_deleted {
            out.push((key, value));
        }
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// merge makes one sorted list out of several, oldest run first. For each key, the newest wins.
func merge(runs []Run, dropDeleted bool) (out []Entry) {
	at := make([]int, len(runs))
	for {
		next, any := Entry{}, false
		for n, run := range runs {
			if at[n] < len(run.entries) {
				// on equal keys, a later run overwrites an earlier one
				if front := run.entries[at[n]]; !any || front.key <= next.key {
					next, any = front, true
				}
			}
		}
		if !any {
			return out
		}
		for n, run := range runs {
			if at[n] < len(run.entries) && run.entries[at[n]].key == next.key {
				at[n]++
			}
		}
		if next.value != gone || !dropDeleted {
			out = append(out, next)
		}
	}
}
```

</div>
</div>

`at` says how far we have read in each run. In each round, find the smallest key at the front, and move on in **every** run that has it. So the outdated values are skipped along the way. The runs come in order of age, which is why the last one that has the key decides.

### Build 4: Write

The store holds the newest changes in memory, and a list of runs. It counts two things for the test at the end: how many entries were written, and into how many runs it had to look.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Store:
    def __init__(self, limit: int) -> None:
        self.limit = limit  # entries in memory
        self.memory: dict[int, int | None] = {}
        self.runs: list[Run] = []  # oldest first
        self.written = self.looks = 0

    def put(self, key: int, value: int | None) -> None:
        self.memory[key] = value
        if len(self.memory) == self.limit:
            self.flush()

    def delete(self, key: int) -> None:
        self.put(key, None)  # a note that it is gone

    def flush(self) -> None:
        self.add(Run(sorted(self.memory.items()), level=0))
        self.memory = {}
        while len(self.runs) >= 4 and self.runs[-4].level == self.runs[-1].level:
            group, self.runs = self.runs[-4:], self.runs[:-4]
            nothing_older = not self.runs
            if merged := merge(group, drop_deleted=nothing_older):  # empty if all of it was deleted
                self.add(Run(merged, group[0].level + 1))

    def add(self, run: Run) -> None:
        self.runs.append(run)
        self.written += len(run.keys)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Store {
    limit: usize, // entries in memory
    memory: BTreeMap<u64, Option<i64>>,
    runs: Vec<Run>, // oldest first
    written: usize,
    looks: usize,
}

fn new(limit: usize) -> Self {
    Store {
        limit,
        memory: BTreeMap::new(),
        runs: vec![],
        written: 0,
        looks: 0,
    }
}

fn put(&mut self, key: u64, value: Option<i64>) {
    self.memory.insert(key, value);
    if self.memory.len() == self.limit {
        self.flush();
    }
}

fn delete(&mut self, key: u64) {
    self.put(key, None); // a note that it is gone
}

fn flush(&mut self) {
    let entries = std::mem::take(&mut self.memory).into_iter().collect();
    self.add(Run::new(entries, 0));
    while let [.., a, _, _, d] = &self.runs[..] {
        if a.level != d.level {
            break;
        }
        let group = self.runs.split_off(self.runs.len() - 4);
        let nothing_older = self.runs.is_empty();
        let merged = merge(&group, nothing_older);
        if !merged.is_empty() {
            // it is empty if all of it was deleted
            self.add(Run::new(merged, group[0].level + 1));
        }
    }
}

fn add(&mut self, run: Run) {
    self.written += run.entries.len();
    self.runs.push(run);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Store struct {
	limit          int // entries in memory
	memory         map[uint64]int
	runs           []Run // oldest first
	written, looks int
}

func newStore(limit int) *Store { return &Store{limit: limit, memory: map[uint64]int{}} }

func (s *Store) sorted() (entries []Entry) {
	for _, key := range slices.Sorted(maps.Keys(s.memory)) {
		entries = append(entries, Entry{key, s.memory[key]})
	}
	return entries
}

func (s *Store) put(key uint64, value int) {
	s.memory[key] = value
	if len(s.memory) == s.limit {
		s.flush()
	}
}

func (s *Store) delete(key uint64) { s.put(key, gone) } // a note that it is gone

func (s *Store) flush() {
	s.add(newRun(s.sorted(), 0))
	s.memory = map[uint64]int{}
	for n := len(s.runs); n >= 4 && s.runs[n-4].level == s.runs[n-1].level; n = len(s.runs) {
		group := slices.Clone(s.runs[n-4:])
		s.runs = s.runs[:n-4]
		nothingOlder := len(s.runs) == 0
		if merged := merge(group, nothingOlder); len(merged) > 0 { // empty if all of it was deleted
			s.add(newRun(merged, group[0].level+1))
		}
	}
}

func (s *Store) add(run Run) {
	s.runs = append(s.runs, run)
	s.written += len(run.entries)
}
```

</div>
</div>

Deleting is a `put`. After a flush, look at the last four runs: if they are on the same level, merge them. (Comparing the first and the last of the four is enough. Levels never go up from an older run to a newer one, so the two in between are on the same level too.) The result may be the fourth one on *its* level, so check again. If everything in the four was deleted, nothing is left, and no run is written at all.

### Build 5: Read

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def get(self, key: int) -> int | None:
    if key in self.memory:
        return self.memory[key]
    for run in reversed(self.runs):  # the newest first
        if not run.filter.perhaps(key):
            continue
        self.looks += 1
        i = bisect_left(run.keys, key)
        if i < len(run.keys) and run.keys[i] == key:
            return run.values[i]  # None if it was deleted. Do not look further.
    return None
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn get(&mut self, key: u64) -> Option<i64> {
    if let Some(&value) = self.memory.get(&key) {
        return value;
    }
    for run in self.runs.iter().rev() {
        // the newest first
        if !run.filter.perhaps(key) {
            continue;
        }
        self.looks += 1;
        if let Ok(i) = run.entries.binary_search_by_key(&key, |e| e.0) {
            return run.entries[i].1; // None if it was deleted. Do not look further.
        }
    }
    None
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (s *Store) get(key uint64) (int, bool) {
	if value, ok := s.memory[key]; ok {
		return value, value != gone
	}
	for _, run := range slices.Backward(s.runs) { // the newest first
		if !run.filter.perhaps(key) {
			continue
		}
		s.looks++
		i, found := slices.BinarySearchFunc(run.entries, key, func(e Entry, key uint64) int {
			return int(e.key) - int(key)
		})
		if found { // if it was deleted, do not look further
			return run.entries[i].value, run.entries[i].value != gone
		}
	}
	return 0, false
}
```

</div>
</div>

`return run.values[i]` also returns "deleted". It must not go on looking in this case.

### Build 6: Show what is there

This is only for us: the memory, and then the runs from the newest to the oldest.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def show(self) -> str:
    def part(entries) -> str:
        return "[" + " ".join(f"{k}={'gone' if v is None else v}" for k, v in entries) + "]"

    runs = [part(zip(run.keys, run.values)) for run in self.runs]
    return "  ".join(["memory " + part(sorted(self.memory.items())), *reversed(runs)])
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn show(&self) -> String {
    let one = |(k, v): (&u64, &Option<i64>)| match v {
        Some(v) => format!("{k}={v}"),
        None => format!("{k}=gone"),
    };
    let memory: Vec<_> = self.memory.iter().map(one).collect();
    let mut parts = vec![format!("memory [{}]", memory.join(" "))];
    for run in self.runs.iter().rev() {
        let run: Vec<_> = run.entries.iter().map(|(k, v)| one((k, v))).collect();
        parts.push(format!("[{}]", run.join(" ")));
    }
    parts.join("  ")
}

fn word(value: Option<i64>) -> String {
    value.map_or("None".to_string(), |v| v.to_string())
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func show(entries []Entry) string {
	var parts []string
	for _, e := range entries {
		if e.value == gone {
			parts = append(parts, fmt.Sprintf("%d=gone", e.key))
		} else {
			parts = append(parts, fmt.Sprintf("%d=%d", e.key, e.value))
		}
	}
	return "[" + strings.Join(parts, " ") + "]"
}

func (s *Store) show() string {
	parts := []string{"memory " + show(s.sorted())}
	for _, run := range slices.Backward(s.runs) {
		parts = append(parts, show(run.entries))
	}
	return strings.Join(parts, "  ")
}

func word(value int, found bool) string {
	if !found {
		return "None"
	}
	return fmt.Sprint(value)
}
```

</div>
</div>

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
store = Store(limit=3)
for step, (key, value) in enumerate(
    [(3, 30), (1, 10), (6, 60), (1, 11), (4, 40), (3, None), (8, 80)]
    + [(2, 20), (6, 61), (7, 70), (5, 50), (4, None)],
    start=1,
):
    if value is None:
        store.delete(key)
    else:
        store.put(key, value)
    if step in (2, 3, 6, 7, 9, 12):
        print(f"after {step}: {store.show()}")
    if step in (6, 7):
        print(f"  get 1 = {store.get(1)}, get 3 = {store.get(3)}")
print(f"get 1: {store.get(1)}, get 7: {store.get(7)}, get 5: {store.get(5)}")

store = Store(limit=1)  # memory holds one entry, so each put makes a run
for key in (5, 6, 7, 8, 2, 3):
    store.put(key, 10 * key)
store.delete(5)
store.put(9, 90)
print(f"{store.show()}  get 5 = {store.get(5)}")
store = Store(limit=1)
for value in (10, None, None, None):  # after this merge, nothing at all is left
    store.put(1, value)
assert store.get(1) is None and not store.runs

store, x = Store(limit=1000), 1
for _ in range(100_000):
    x = x * 48271 % 2147483647
    store.put(x, 1)
print(f"{len(store.runs)} runs, sizes {[len(run.keys) for run in store.runs]}")
print(f"100000 keys put, {store.written} entries written")

for step, name in enumerate(["keys that are there", "keys that are not"]):
    x, store.looks = 1, 0
    for _ in range(10_000):
        x = x * 48271 % 2147483647
        store.get(x + step)
    print(f"10000 {name}: looked into {store.looks} runs")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut store = Store::new(3);
let puts = [(3, 30), (1, 10), (6, 60), (1, 11), (4, 40), (3, 0), (8, 80)];
let more = [(2, 20), (6, 61), (7, 70), (5, 50), (4, 0)];
for (step, &(key, value)) in puts.iter().chain(&more).enumerate() {
    match value {
        0 => store.delete(key), // 0 stands for "delete" here
        _ => store.put(key, Some(value)),
    }
    if [2, 3, 6, 7, 9, 12].contains(&(step + 1)) {
        println!("after {}: {}", step + 1, store.show());
    }
    if [6, 7].contains(&(step + 1)) {
        let (one, three) = (word(store.get(1)), word(store.get(3)));
        println!("  get 1 = {one}, get 3 = {three}");
    }
}
let mut get = |key| word(store.get(key));
println!("get 1: {}, get 7: {}, get 5: {}", get(1), get(7), get(5));

let mut store = Store::new(1); // memory holds one entry, so each put makes a run
for key in [5, 6, 7, 8, 2, 3] {
    store.put(key, Some(10 * key as i64));
}
store.delete(5);
store.put(9, Some(90));
println!("{}  get 5 = {}", store.show(), word(store.get(5)));
let mut store = Store::new(1);
for value in [Some(10), None, None, None] {
    store.put(1, value); // after this merge, nothing at all is left
}
assert!(store.get(1).is_none() && store.runs.is_empty());

let (mut store, mut x) = (Store::new(1000), 1);
for _ in 0..100_000 {
    x = x * 48271 % 2147483647;
    store.put(x, Some(1));
}
let sizes: Vec<_> = store.runs.iter().map(|run| run.entries.len()).collect();
println!("{} runs, sizes {sizes:?}", store.runs.len());
println!("100000 keys put, {} entries written", store.written);

for (name, step) in [("keys that are there", 0), ("keys that are not", 1)] {
    (x, store.looks) = (1, 0);
    for _ in 0..10_000 {
        x = x * 48271 % 2147483647;
        store.get(x + step);
    }
    println!("10000 {name}: looked into {} runs", store.looks);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
store := newStore(3)
for step, e := range []Entry{
	{3, 30}, {1, 10}, {6, 60}, {1, 11}, {4, 40}, {3, gone}, {8, 80},
	{2, 20}, {6, 61}, {7, 70}, {5, 50}, {4, gone},
} {
	if e.value == gone {
		store.delete(e.key)
	} else {
		store.put(e.key, e.value)
	}
	if slices.Contains([]int{2, 3, 6, 7, 9, 12}, step+1) {
		fmt.Printf("after %d: %s\n", step+1, store.show())
	}
	if step+1 == 6 || step+1 == 7 {
		fmt.Printf("  get 1 = %s, get 3 = %s\n", word(store.get(1)), word(store.get(3)))
	}
}
fmt.Printf("get 1: %s, get 7: %s, get 5: %s\n",
	word(store.get(1)), word(store.get(7)), word(store.get(5)))

store = newStore(1) // memory holds one entry, so each put makes a run
for _, key := range []uint64{5, 6, 7, 8, 2, 3} {
	store.put(key, int(10*key))
}
store.delete(5)
store.put(9, 90)
fmt.Printf("%s  get 5 = %s\n", store.show(), word(store.get(5)))
store = newStore(1)
for _, value := range []int{10, gone, gone, gone} { // after this merge, nothing at all is left
	store.put(1, value)
}
if _, found := store.get(1); found || len(store.runs) > 0 {
	panic("wrong")
}

store = newStore(1000)
x := uint64(1)
for range 100_000 {
	x = x * 48271 % 2147483647
	store.put(x, 1)
}
var sizes []string
for _, run := range store.runs {
	sizes = append(sizes, fmt.Sprint(len(run.entries)))
}
fmt.Printf("%d runs, sizes [%s]\n", len(store.runs), strings.Join(sizes, ", "))
fmt.Printf("100000 keys put, %d entries written\n", store.written)

for step, name := range []string{"keys that are there", "keys that are not"} {
	x, store.looks = 1, 0
	for range 10_000 {
		x = x * 48271 % 2147483647
		store.get(x + uint64(step))
	}
	fmt.Printf("10000 %s: looked into %d runs\n", name, store.looks)
}
```

</div>
</div>

```text
after 2: memory [1=10 3=30]
after 3: memory []  [1=10 3=30 6=60]
after 6: memory []  [1=11 3=gone 4=40]  [1=10 3=30 6=60]
  get 1 = 11, get 3 = None
after 7: memory [8=80]  [1=11 3=gone 4=40]  [1=10 3=30 6=60]
  get 1 = 11, get 3 = None
after 9: memory []  [2=20 6=61 8=80]  [1=11 3=gone 4=40]  [1=10 3=30 6=60]
after 12: memory []  [1=11 2=20 5=50 6=61 7=70 8=80]
get 1: 11, get 7: 70, get 5: 50
memory []  [2=20 3=30 5=gone 9=90]  [5=50 6=60 7=70 8=80]  get 5 = None
4 runs, sizes [64000, 16000, 16000, 4000]
100000 keys put, 360000 entries written
10000 keys that are there: looked into 10251 runs
10000 keys that are not: looked into 346 runs
```

After step 6, the old 1=10 and the new 1=11 are both there. After step 12 there were four runs, and they became one. Keys 3 and 4 have disappeared, together with their notes.

The line that begins with "memory []" is a second, tiny store. Four entries were merged into one large run, and then the next four into another. The note 5=gone had to stay, because the older run still contains 5=50.

Then the large test. 100,000 entries were put in, and 360,000 were written, so each was copied 3.6 times. With 16 bytes each, that is 5.8 MB. A B-tree that writes a block of 4 KB for each change would write up to 400 MB. (Real ones collect some changes too, so the gap is smaller in practice. But it is large.)

And reading? There are four runs. For a key that exists, 1.03 of them were read on average. For one that does not, 0.03.

**Break it on purpose.**

**Break 1: search the oldest run first.** In `get`, go through the runs without turning them round.

```text
  get 1 = 10, get 3 = 30
```

This line now comes after steps 6 and 7. Both answers are values from the past. Key 1 is 11 by now, and key 3 was deleted. Look at the end of the output as well: it says that fewer runs were opened than before. **A wrong answer can look like a faster program.**

**Break 2: really delete.** Let `delete` remove the key from memory, and write no note.

```text
  get 1 = 11, get 3 = 30
```

Key 3 is back with its old value 30. Nothing in the newer data says that it should not be.

**Break 3: throw tombstones away too early.** Drop them in every merge, even when older runs are left. Look at the line of the tiny store:

```text
memory []  [2=20 3=30 9=90]  [5=50 6=60 7=70 8=80]  get 5 = 50
```

The first four puts became one large run, with 5=50 in it. The next four were merged among themselves, and the note about 5 was dropped. **The deleted value is back, hours or days later.** This is one of the most unpleasant mistakes in a database, because at the time of the deletion everything looked right.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from bisect import bisect_left


class Filter:
    """A Bloom filter: 'surely not here', or 'perhaps'. Ten bits for each key."""

    def __init__(self, keys: list[int]) -> None:
        self.bits = [False] * (10 * len(keys))
        for key in keys:
            for place in self.places(key):
                self.bits[place] = True

    def places(self, key: int) -> list[int]:
        h = key * 0x9E3779B97F4A7C15 % 2**64
        a, b = h >> 32, h % 2**32
        return [(a + i * b) % len(self.bits) for i in range(7)]

    def perhaps(self, key: int) -> bool:
        return all(self.bits[place] for place in self.places(key))


class Run:
    """Sorted, and never changed again. On disk, this is a file."""

    def __init__(self, entries: list[tuple[int, int | None]], level: int) -> None:
        self.keys = [key for key, _ in entries]
        self.values = [value for _, value in entries]  # None: this key was deleted
        self.level = level  # how often it was merged
        self.filter = Filter(self.keys)


def merge(runs: list[Run], drop_deleted: bool) -> list[tuple[int, int | None]]:
    """One sorted list out of several, oldest run first. For each key, the newest wins."""
    at, out = [0] * len(runs), []
    while True:
        fronts = [run.keys[i] for run, i in zip(runs, at) if i < len(run.keys)]
        if not fronts:
            return out
        key, value = min(fronts), None
        for n, run in enumerate(runs):
            if at[n] < len(run.keys) and run.keys[at[n]] == key:
                value = run.values[at[n]]  # a later run overwrites an earlier one
                at[n] += 1
        if value is not None or not drop_deleted:
            out.append((key, value))


class Store:
    def __init__(self, limit: int) -> None:
        self.limit = limit  # entries in memory
        self.memory: dict[int, int | None] = {}
        self.runs: list[Run] = []  # oldest first
        self.written = self.looks = 0

    def put(self, key: int, value: int | None) -> None:
        self.memory[key] = value
        if len(self.memory) == self.limit:
            self.flush()

    def delete(self, key: int) -> None:
        self.put(key, None)  # a note that it is gone

    def flush(self) -> None:
        self.add(Run(sorted(self.memory.items()), level=0))
        self.memory = {}
        while len(self.runs) >= 4 and self.runs[-4].level == self.runs[-1].level:
            group, self.runs = self.runs[-4:], self.runs[:-4]
            nothing_older = not self.runs
            if merged := merge(group, drop_deleted=nothing_older):  # empty if all of it was deleted
                self.add(Run(merged, group[0].level + 1))

    def add(self, run: Run) -> None:
        self.runs.append(run)
        self.written += len(run.keys)

    def get(self, key: int) -> int | None:
        if key in self.memory:
            return self.memory[key]
        for run in reversed(self.runs):  # the newest first
            if not run.filter.perhaps(key):
                continue
            self.looks += 1
            i = bisect_left(run.keys, key)
            if i < len(run.keys) and run.keys[i] == key:
                return run.values[i]  # None if it was deleted. Do not look further.
        return None

    def show(self) -> str:
        def part(entries) -> str:
            return "[" + " ".join(f"{k}={'gone' if v is None else v}" for k, v in entries) + "]"

        runs = [part(zip(run.keys, run.values)) for run in self.runs]
        return "  ".join(["memory " + part(sorted(self.memory.items())), *reversed(runs)])


if __name__ == "__main__":
    store = Store(limit=3)
    for step, (key, value) in enumerate(
        [(3, 30), (1, 10), (6, 60), (1, 11), (4, 40), (3, None), (8, 80)]
        + [(2, 20), (6, 61), (7, 70), (5, 50), (4, None)],
        start=1,
    ):
        if value is None:
            store.delete(key)
        else:
            store.put(key, value)
        if step in (2, 3, 6, 7, 9, 12):
            print(f"after {step}: {store.show()}")
        if step in (6, 7):
            print(f"  get 1 = {store.get(1)}, get 3 = {store.get(3)}")
    print(f"get 1: {store.get(1)}, get 7: {store.get(7)}, get 5: {store.get(5)}")

    store = Store(limit=1)  # memory holds one entry, so each put makes a run
    for key in (5, 6, 7, 8, 2, 3):
        store.put(key, 10 * key)
    store.delete(5)
    store.put(9, 90)
    print(f"{store.show()}  get 5 = {store.get(5)}")
    store = Store(limit=1)
    for value in (10, None, None, None):  # after this merge, nothing at all is left
        store.put(1, value)
    assert store.get(1) is None and not store.runs

    store, x = Store(limit=1000), 1
    for _ in range(100_000):
        x = x * 48271 % 2147483647
        store.put(x, 1)
    print(f"{len(store.runs)} runs, sizes {[len(run.keys) for run in store.runs]}")
    print(f"100000 keys put, {store.written} entries written")

    for step, name in enumerate(["keys that are there", "keys that are not"]):
        x, store.looks = 1, 0
        for _ in range(10_000):
            x = x * 48271 % 2147483647
            store.get(x + step)
        print(f"10000 {name}: looked into {store.looks} runs")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeMap;

/// A Bloom filter: "surely not here", or "perhaps". Ten bits for each key.
struct Filter(Vec<bool>);

impl Filter {
    fn new(keys: &[u64]) -> Self {
        let mut filter = Filter(vec![false; 10 * keys.len()]);
        for &key in keys {
            for place in filter.places(key) {
                filter.0[place] = true;
            }
        }
        filter
    }

    fn places(&self, key: u64) -> [usize; 7] {
        let h = key.wrapping_mul(0x9E3779B97F4A7C15);
        let (a, b) = (h >> 32, h & 0xFFFF_FFFF);
        std::array::from_fn(|i| ((a + i as u64 * b) % self.0.len() as u64) as usize)
    }

    fn perhaps(&self, key: u64) -> bool {
        self.places(key).iter().all(|&place| self.0[place])
    }
}

type Entry = (u64, Option<i64>); // None: this key was deleted

/// Sorted, and never changed again. On disk, this is a file.
struct Run {
    entries: Vec<Entry>,
    level: u32, // how often it was merged
    filter: Filter,
}

impl Run {
    fn new(entries: Vec<Entry>, level: u32) -> Self {
        let keys: Vec<u64> = entries.iter().map(|e| e.0).collect();
        Run {
            entries,
            level,
            filter: Filter::new(&keys),
        }
    }
}

/// One sorted list out of several, oldest run first. For each key, the newest wins.
fn merge(runs: &[Run], drop_deleted: bool) -> Vec<Entry> {
    let (mut at, mut out) = (vec![0; runs.len()], Vec::new());
    loop {
        let fronts = runs
            .iter()
            .zip(&at)
            .filter_map(|(run, &i)| run.entries.get(i));
        let Some(key) = fronts.map(|e| e.0).min() else {
            return out;
        };
        let mut value = None;
        for (run, i) in runs.iter().zip(&mut at) {
            if run.entries.get(*i).is_some_and(|e| e.0 == key) {
                value = run.entries[*i].1; // a later run overwrites an earlier one
                *i += 1;
            }
        }
        if value.is_some() || !drop_deleted {
            out.push((key, value));
        }
    }
}

struct Store {
    limit: usize, // entries in memory
    memory: BTreeMap<u64, Option<i64>>,
    runs: Vec<Run>, // oldest first
    written: usize,
    looks: usize,
}

impl Store {
    fn new(limit: usize) -> Self {
        Store {
            limit,
            memory: BTreeMap::new(),
            runs: vec![],
            written: 0,
            looks: 0,
        }
    }

    fn put(&mut self, key: u64, value: Option<i64>) {
        self.memory.insert(key, value);
        if self.memory.len() == self.limit {
            self.flush();
        }
    }

    fn delete(&mut self, key: u64) {
        self.put(key, None); // a note that it is gone
    }

    fn flush(&mut self) {
        let entries = std::mem::take(&mut self.memory).into_iter().collect();
        self.add(Run::new(entries, 0));
        while let [.., a, _, _, d] = &self.runs[..] {
            if a.level != d.level {
                break;
            }
            let group = self.runs.split_off(self.runs.len() - 4);
            let nothing_older = self.runs.is_empty();
            let merged = merge(&group, nothing_older);
            if !merged.is_empty() {
                // it is empty if all of it was deleted
                self.add(Run::new(merged, group[0].level + 1));
            }
        }
    }

    fn add(&mut self, run: Run) {
        self.written += run.entries.len();
        self.runs.push(run);
    }

    fn get(&mut self, key: u64) -> Option<i64> {
        if let Some(&value) = self.memory.get(&key) {
            return value;
        }
        for run in self.runs.iter().rev() {
            // the newest first
            if !run.filter.perhaps(key) {
                continue;
            }
            self.looks += 1;
            if let Ok(i) = run.entries.binary_search_by_key(&key, |e| e.0) {
                return run.entries[i].1; // None if it was deleted. Do not look further.
            }
        }
        None
    }

    fn show(&self) -> String {
        let one = |(k, v): (&u64, &Option<i64>)| match v {
            Some(v) => format!("{k}={v}"),
            None => format!("{k}=gone"),
        };
        let memory: Vec<_> = self.memory.iter().map(one).collect();
        let mut parts = vec![format!("memory [{}]", memory.join(" "))];
        for run in self.runs.iter().rev() {
            let run: Vec<_> = run.entries.iter().map(|(k, v)| one((k, v))).collect();
            parts.push(format!("[{}]", run.join(" ")));
        }
        parts.join("  ")
    }
}

fn word(value: Option<i64>) -> String {
    value.map_or("None".to_string(), |v| v.to_string())
}

fn main() {
    let mut store = Store::new(3);
    let puts = [(3, 30), (1, 10), (6, 60), (1, 11), (4, 40), (3, 0), (8, 80)];
    let more = [(2, 20), (6, 61), (7, 70), (5, 50), (4, 0)];
    for (step, &(key, value)) in puts.iter().chain(&more).enumerate() {
        match value {
            0 => store.delete(key), // 0 stands for "delete" here
            _ => store.put(key, Some(value)),
        }
        if [2, 3, 6, 7, 9, 12].contains(&(step + 1)) {
            println!("after {}: {}", step + 1, store.show());
        }
        if [6, 7].contains(&(step + 1)) {
            let (one, three) = (word(store.get(1)), word(store.get(3)));
            println!("  get 1 = {one}, get 3 = {three}");
        }
    }
    let mut get = |key| word(store.get(key));
    println!("get 1: {}, get 7: {}, get 5: {}", get(1), get(7), get(5));

    let mut store = Store::new(1); // memory holds one entry, so each put makes a run
    for key in [5, 6, 7, 8, 2, 3] {
        store.put(key, Some(10 * key as i64));
    }
    store.delete(5);
    store.put(9, Some(90));
    println!("{}  get 5 = {}", store.show(), word(store.get(5)));
    let mut store = Store::new(1);
    for value in [Some(10), None, None, None] {
        store.put(1, value); // after this merge, nothing at all is left
    }
    assert!(store.get(1).is_none() && store.runs.is_empty());

    let (mut store, mut x) = (Store::new(1000), 1);
    for _ in 0..100_000 {
        x = x * 48271 % 2147483647;
        store.put(x, Some(1));
    }
    let sizes: Vec<_> = store.runs.iter().map(|run| run.entries.len()).collect();
    println!("{} runs, sizes {sizes:?}", store.runs.len());
    println!("100000 keys put, {} entries written", store.written);

    for (name, step) in [("keys that are there", 0), ("keys that are not", 1)] {
        (x, store.looks) = (1, 0);
        for _ in 0..10_000 {
            x = x * 48271 % 2147483647;
            store.get(x + step);
        }
        println!("10000 {name}: looked into {} runs", store.looks);
    }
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

// Filter is a Bloom filter: "surely not here", or "perhaps". Ten bits for each key.
type Filter []bool

func newFilter(entries []Entry) Filter {
	filter := make(Filter, 10*len(entries))
	for _, e := range entries {
		for _, place := range filter.places(e.key) {
			filter[place] = true
		}
	}
	return filter
}

func (f Filter) places(key uint64) (places [7]uint64) {
	h := key * 0x9E3779B97F4A7C15
	a, b := h>>32, h&0xFFFFFFFF
	for i := range places {
		places[i] = (a + uint64(i)*b) % uint64(len(f))
	}
	return places
}

func (f Filter) perhaps(key uint64) bool {
	for _, place := range f.places(key) {
		if !f[place] {
			return false
		}
	}
	return true
}

const gone = -1 // the value of a key that was deleted

type Entry struct {
	key   uint64
	value int
}

// Run is sorted, and never changed again. On disk, this is a file.
type Run struct {
	entries []Entry
	level   int // how often it was merged
	filter  Filter
}

func newRun(entries []Entry, level int) Run {
	return Run{entries, level, newFilter(entries)}
}

// merge makes one sorted list out of several, oldest run first. For each key, the newest wins.
func merge(runs []Run, dropDeleted bool) (out []Entry) {
	at := make([]int, len(runs))
	for {
		next, any := Entry{}, false
		for n, run := range runs {
			if at[n] < len(run.entries) {
				// on equal keys, a later run overwrites an earlier one
				if front := run.entries[at[n]]; !any || front.key <= next.key {
					next, any = front, true
				}
			}
		}
		if !any {
			return out
		}
		for n, run := range runs {
			if at[n] < len(run.entries) && run.entries[at[n]].key == next.key {
				at[n]++
			}
		}
		if next.value != gone || !dropDeleted {
			out = append(out, next)
		}
	}
}

type Store struct {
	limit          int // entries in memory
	memory         map[uint64]int
	runs           []Run // oldest first
	written, looks int
}

func newStore(limit int) *Store { return &Store{limit: limit, memory: map[uint64]int{}} }

func (s *Store) sorted() (entries []Entry) {
	for _, key := range slices.Sorted(maps.Keys(s.memory)) {
		entries = append(entries, Entry{key, s.memory[key]})
	}
	return entries
}

func (s *Store) put(key uint64, value int) {
	s.memory[key] = value
	if len(s.memory) == s.limit {
		s.flush()
	}
}

func (s *Store) delete(key uint64) { s.put(key, gone) } // a note that it is gone

func (s *Store) flush() {
	s.add(newRun(s.sorted(), 0))
	s.memory = map[uint64]int{}
	for n := len(s.runs); n >= 4 && s.runs[n-4].level == s.runs[n-1].level; n = len(s.runs) {
		group := slices.Clone(s.runs[n-4:])
		s.runs = s.runs[:n-4]
		nothingOlder := len(s.runs) == 0
		if merged := merge(group, nothingOlder); len(merged) > 0 { // empty if all of it was deleted
			s.add(newRun(merged, group[0].level+1))
		}
	}
}

func (s *Store) add(run Run) {
	s.runs = append(s.runs, run)
	s.written += len(run.entries)
}

func (s *Store) get(key uint64) (int, bool) {
	if value, ok := s.memory[key]; ok {
		return value, value != gone
	}
	for _, run := range slices.Backward(s.runs) { // the newest first
		if !run.filter.perhaps(key) {
			continue
		}
		s.looks++
		i, found := slices.BinarySearchFunc(run.entries, key, func(e Entry, key uint64) int {
			return int(e.key) - int(key)
		})
		if found { // if it was deleted, do not look further
			return run.entries[i].value, run.entries[i].value != gone
		}
	}
	return 0, false
}

func show(entries []Entry) string {
	var parts []string
	for _, e := range entries {
		if e.value == gone {
			parts = append(parts, fmt.Sprintf("%d=gone", e.key))
		} else {
			parts = append(parts, fmt.Sprintf("%d=%d", e.key, e.value))
		}
	}
	return "[" + strings.Join(parts, " ") + "]"
}

func (s *Store) show() string {
	parts := []string{"memory " + show(s.sorted())}
	for _, run := range slices.Backward(s.runs) {
		parts = append(parts, show(run.entries))
	}
	return strings.Join(parts, "  ")
}

func word(value int, found bool) string {
	if !found {
		return "None"
	}
	return fmt.Sprint(value)
}

func main() {
	store := newStore(3)
	for step, e := range []Entry{
		{3, 30}, {1, 10}, {6, 60}, {1, 11}, {4, 40}, {3, gone}, {8, 80},
		{2, 20}, {6, 61}, {7, 70}, {5, 50}, {4, gone},
	} {
		if e.value == gone {
			store.delete(e.key)
		} else {
			store.put(e.key, e.value)
		}
		if slices.Contains([]int{2, 3, 6, 7, 9, 12}, step+1) {
			fmt.Printf("after %d: %s\n", step+1, store.show())
		}
		if step+1 == 6 || step+1 == 7 {
			fmt.Printf("  get 1 = %s, get 3 = %s\n", word(store.get(1)), word(store.get(3)))
		}
	}
	fmt.Printf("get 1: %s, get 7: %s, get 5: %s\n",
		word(store.get(1)), word(store.get(7)), word(store.get(5)))

	store = newStore(1) // memory holds one entry, so each put makes a run
	for _, key := range []uint64{5, 6, 7, 8, 2, 3} {
		store.put(key, int(10*key))
	}
	store.delete(5)
	store.put(9, 90)
	fmt.Printf("%s  get 5 = %s\n", store.show(), word(store.get(5)))
	store = newStore(1)
	for _, value := range []int{10, gone, gone, gone} { // after this merge, nothing at all is left
		store.put(1, value)
	}
	if _, found := store.get(1); found || len(store.runs) > 0 {
		panic("wrong")
	}

	store = newStore(1000)
	x := uint64(1)
	for range 100_000 {
		x = x * 48271 % 2147483647
		store.put(x, 1)
	}
	var sizes []string
	for _, run := range store.runs {
		sizes = append(sizes, fmt.Sprint(len(run.entries)))
	}
	fmt.Printf("%d runs, sizes [%s]\n", len(store.runs), strings.Join(sizes, ", "))
	fmt.Printf("100000 keys put, %d entries written\n", store.written)

	for step, name := range []string{"keys that are there", "keys that are not"} {
		x, store.looks = 1, 0
		for range 10_000 {
			x = x * 48271 % 2147483647
			store.get(x + uint64(step))
		}
		fmt.Printf("10000 %s: looked into %d runs\n", name, store.looks)
	}
}
```

</div>
</div>

## In your standard library

There is no LSM tree in the standard library of any of the three. The parts are there:

| Part | Python | Rust | Go |
| --- | --- | --- | --- |
| Memory, in order | `dict`, sorted when flushing | `BTreeMap` | `map`, sorted when flushing |
| Search in a run | `bisect_left` | `binary_search_by_key` | `slices.BinarySearchFunc` |
| Merge runs | `heapq.merge` | `BinaryHeap` | `container/heap` |
| Really onto the disk | `os.fsync` | `File::sync_all` | `File.Sync` |

In a project, use a finished one, such as RocksDB. Go has two well-known ones written in Go itself, Pebble and Badger. Files, crashes and merging in the background are a lot of work to get right.

## Put it to work

### Survive a crash

*An account system says "done" for each change. After that, not even a power failure may lose the change.*

Write each change to the end of a file, and wait until it is really on the disk. After a crash, read the file from the start and do everything again.

Two details matter. **Writing to a file does not mean that it is on the disk.** The operating system keeps it in memory for a while. `fsync` waits until it is there. And the power may fail *in the middle* of a line. So each line carries a **checksum**, a number that is computed from the text of the line. If a single letter changes, or some are missing, the number no longer fits. Then the line is damaged, and reading stops there.

And one thing is easily forgotten: **cut off the damaged rest before you go on writing.** Otherwise the next change is glued to half a line. It would look damaged too, and at the next crash it would be lost with everything after it, although we had said "done".

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import os
import tempfile
from pathlib import Path
from zlib import crc32


class Log:
    """Every change is on disk before we say that it is done."""

    def __init__(self, path: Path) -> None:
        self.file = path.open("ab")

    def write(self, key: str, value: int) -> None:
        text = f"{key} {value}"
        self.file.write(f"{crc32(text.encode())} {text}\n".encode())
        self.file.flush()  # out of our program
        os.fsync(self.file.fileno())  # and really onto the disk


def recover(path: Path) -> dict[str, int]:
    """Do again whatever the log says, and cut it off at the first line that is damaged."""
    memory: dict[str, int] = {}
    good = 0  # the length of the part that is all right
    with path.open("rb") as file:
        for line in file:
            checksum, _, text = line.rstrip(b"\n").partition(b" ")
            if not line.endswith(b"\n") or checksum != str(crc32(text)).encode():
                break
            good += len(line)
            key, value = text.decode().split(" ")
            memory[key] = int(value)
    os.truncate(path, good)  # new lines must not be glued to a damaged one
    return memory


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "changes.log"
        log = Log(path)
        for key, value in [("ada", 100), ("bob", 50), ("ada", 70), ("cyd", 30)]:
            log.write(key, value)
        whole = path.read_bytes()
        print("after a crash:     ", recover(path))

        path.write_bytes(whole[:-4])  # the power failed while writing the last line
        print("last line cut off: ", recover(path))
        Log(path).write("dan", 20)  # the work goes on
        print("one more change:   ", recover(path))

        path.write_bytes(whole.replace(b"bob 50", b"bob 90"))  # a bad spot on the disk
        print("second line wrong: ", recover(path))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeMap;
use std::fs::{self, File};
use std::io::{Result, Write};
use std::path::Path;

/// A checksum: a different text nearly always gives a different number.
fn checksum(text: &str) -> u32 {
    let mut crc = !0u32;
    for byte in text.bytes() {
        crc ^= byte as u32;
        for _ in 0..8 {
            crc = if crc & 1 == 1 {
                crc >> 1 ^ 0xEDB8_8320
            } else {
                crc >> 1
            };
        }
    }
    !crc
}

/// Every change is on disk before we say that it is done.
struct Log(File);

impl Log {
    fn write(&mut self, key: &str, value: i32) -> Result<()> {
        let text = format!("{key} {value}");
        writeln!(self.0, "{} {text}", checksum(&text))?;
        self.0.sync_all() // really onto the disk
    }
}

/// Do again whatever the log says, and cut it off at the first line that is damaged.
fn recover(path: &Path) -> Result<BTreeMap<String, i32>> {
    let mut memory = BTreeMap::new();
    let mut good = 0; // the length of the part that is all right
    for line in fs::read_to_string(path)?.split_inclusive('\n') {
        let whole = line.strip_suffix('\n'); // None: the end of the line is missing
        let Some((sum, text)) = whole.and_then(|line| line.split_once(' ')) else {
            break;
        };
        if sum != checksum(text).to_string() {
            break;
        }
        good += line.len() as u64;
        let (key, value) = text.split_once(' ').expect("the checksum was right");
        memory.insert(key.to_string(), value.parse().unwrap());
    }
    // new lines must not be glued to a damaged one
    File::options().write(true).open(path)?.set_len(good)?;
    Ok(memory)
}

fn show(memory: BTreeMap<String, i32>) -> String {
    let entries: Vec<_> = memory.iter().map(|(k, v)| format!("'{k}': {v}")).collect();
    format!("{{{}}}", entries.join(", "))
}

fn main() -> Result<()> {
    let path = std::env::temp_dir().join(format!("changes-{}.log", std::process::id()));
    let mut log = Log(File::options().append(true).create_new(true).open(&path)?);
    for (key, value) in [("ada", 100), ("bob", 50), ("ada", 70), ("cyd", 30)] {
        log.write(key, value)?;
    }
    let whole = fs::read_to_string(&path)?;
    println!("after a crash:      {}", show(recover(&path)?));

    fs::write(&path, &whole[..whole.len() - 4])?; // power failed during the last line
    println!("last line cut off:  {}", show(recover(&path)?));
    log.write("dan", 20)?; // the work goes on
    println!("one more change:    {}", show(recover(&path)?));

    fs::write(&path, whole.replace("bob 50", "bob 90"))?; // a bad spot on the disk
    println!("second line wrong:  {}", show(recover(&path)?));
    fs::remove_file(path)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"hash/crc32"
	"log"
	"maps"
	"os"
	"path/filepath"
	"slices"
	"strings"
)

// Log: every change is on disk before we say that it is done.
type Log struct{ file *os.File }

func (l Log) write(key string, value int) error {
	text := fmt.Sprint(key, " ", value)
	_, err := fmt.Fprintln(l.file, crc32.ChecksumIEEE([]byte(text)), text)
	if err != nil {
		return err
	}
	return l.file.Sync() // really onto the disk
}

// recoverLog does again whatever the log says, and cuts it off at the first line that is damaged.
func recoverLog(path string) map[string]int {
	whole, err := os.ReadFile(path)
	check(err)
	memory := map[string]int{}
	good := 0 // the length of the part that is all right
	for line := range strings.Lines(string(whole)) {
		text, complete := strings.CutSuffix(line, "\n")
		sum, text, _ := strings.Cut(text, " ")
		if !complete || sum != fmt.Sprint(crc32.ChecksumIEEE([]byte(text))) {
			break
		}
		good += len(line)
		var key string
		var value int
		fmt.Sscan(text, &key, &value)
		memory[key] = value
	}
	check(os.Truncate(path, int64(good))) // new lines must not be glued to a damaged one
	return memory
}

func show(memory map[string]int) string {
	var parts []string
	for _, key := range slices.Sorted(maps.Keys(memory)) {
		parts = append(parts, fmt.Sprintf("'%s': %d", key, memory[key]))
	}
	return "{" + strings.Join(parts, ", ") + "}"
}

func check(err error) {
	if err != nil {
		log.Fatal(err)
	}
}

func main() {
	folder, err := os.MkdirTemp("", "log")
	check(err)
	defer os.RemoveAll(folder)
	path := filepath.Join(folder, "changes.log")
	file, err := os.OpenFile(path, os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0o600)
	check(err)
	for _, change := range []struct {
		key   string
		value int
	}{{"ada", 100}, {"bob", 50}, {"ada", 70}, {"cyd", 30}} {
		check(Log{file}.write(change.key, change.value))
	}
	whole, err := os.ReadFile(path)
	check(err)
	fmt.Println("after a crash:     ", show(recoverLog(path)))

	check(os.WriteFile(path, whole[:len(whole)-4], 0o600)) // power failed in the last line
	fmt.Println("last line cut off: ", show(recoverLog(path)))
	check(Log{file}.write("dan", 20)) // the work goes on
	fmt.Println("one more change:   ", show(recoverLog(path)))

	damaged := strings.Replace(string(whole), "bob 50", "bob 90", 1) // a bad spot on the disk
	check(os.WriteFile(path, []byte(damaged), 0o600))
	fmt.Println("second line wrong: ", show(recoverLog(path)))
}
```

</div>
</div>
{% endraw %}

```text
after a crash:      {'ada': 70, 'bob': 50, 'cyd': 30}
last line cut off:  {'ada': 70, 'bob': 50}
one more change:    {'ada': 70, 'bob': 50, 'dan': 20}
second line wrong:  {'ada': 100}
```

In the second case, the last change is lost. That is all right: since it was never complete, nobody was told "done". The half line was cut off, so the next change is safe.

In the last case, a line in the middle is damaged. We stop there, although the later lines are intact. Why? They may depend on the one we lost. A clear state from the past is better than a mixture. (For such a case, a real system first puts a copy of the damaged file aside.)

This is called a **write-ahead log**, and nearly every database has one, B-trees included. Waiting for the disk is slow, so real ones collect the changes of many users for a millisecond, and wait once for all of them.

### Throw away what is old

*Keep temperature readings for seven days. There is one per minute. Older ones have to go.*

In a B-tree, or with tombstones, that means one deletion for each reading. As much work as storing them was.

But readings arrive in order of time. Make one run for each day, and never merge different days. Then everything that expires tomorrow is in one file. **Deleting a day means deleting a file.**

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Readings:
    """Temperatures by minute, one sorted run for each day. Kept for `days` days."""

    def __init__(self, days: int) -> None:
        self.days = days
        self.runs: list[tuple[int, list[tuple[int, int]]]] = []  # the day, its readings
        self.thrown_away: list[int] = []  # the size of each run that was dropped

    def add_day(self, day: int, readings: list[tuple[int, int]]) -> None:
        self.runs.append((day, readings))
        while self.runs[0][0] <= day - self.days:
            _, old = self.runs.pop(0)  # on disk: delete one file
            self.thrown_away.append(len(old))

    def highest(self, first: int, last: int) -> int:
        """From minute `first` to minute `last`, counted from the very start."""
        best = -999
        for day, readings in self.runs:
            if (day + 1) * 1440 <= first or day * 1440 > last:
                continue  # the whole run is outside
            best = max([best] + [t for minute, t in readings if first <= minute <= last])
        return best


if __name__ == "__main__":
    store, x = Readings(days=7), 1
    for day in range(30):
        readings = []
        for minute in range(day * 1440, (day + 1) * 1440):
            x = x * 48271 % 2147483647
            readings.append((minute, 15 + x % 10 + day % 5))
        store.add_day(day, readings)

    print(f"runs: {len(store.runs)}, entries: {sum(len(r) for _, r in store.runs)}")
    print(f"deleted: {sum(store.thrown_away)} entries, by dropping {len(store.thrown_away)} runs")
    print(f"highest on day 27: {store.highest(27 * 1440, 28 * 1440 - 1)}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::VecDeque;

/// Temperatures by minute, one sorted run for each day. Kept for `days` days.
struct Readings {
    days: i32,
    runs: VecDeque<(i32, Vec<(i32, i32)>)>, // the day, its readings
    thrown_away: Vec<usize>,                // the size of each run that was dropped
}

impl Readings {
    fn add_day(&mut self, day: i32, readings: Vec<(i32, i32)>) {
        self.runs.push_back((day, readings));
        while self.runs[0].0 <= day - self.days {
            let (_, old) = self.runs.pop_front().unwrap(); // on disk: delete one file
            self.thrown_away.push(old.len());
        }
    }

    /// From minute `first` to minute `last`, counted from the very start.
    fn highest(&self, first: i32, last: i32) -> i32 {
        let inside = |day: i32| (day + 1) * 1440 > first && day * 1440 <= last;
        let runs = self.runs.iter().filter(|(day, _)| inside(*day)); // skip whole runs
        let readings = runs.flat_map(|(_, readings)| readings);
        readings
            .filter(|(m, _)| (first..=last).contains(m))
            .map(|r| r.1)
            .max()
            .unwrap_or(-999)
    }
}

fn main() {
    let mut store = Readings {
        days: 7,
        runs: VecDeque::new(),
        thrown_away: vec![],
    };
    let mut x = 1i64;
    for day in 0..30 {
        let mut readings = Vec::new();
        for minute in day * 1440..(day + 1) * 1440 {
            x = x * 48271 % 2147483647;
            readings.push((minute, 15 + (x % 10) as i32 + day % 5));
        }
        store.add_day(day, readings);
    }

    let entries: usize = store.runs.iter().map(|(_, r)| r.len()).sum();
    println!("runs: {}, entries: {entries}", store.runs.len());
    let (gone, files) = (
        store.thrown_away.iter().sum::<usize>(),
        store.thrown_away.len(),
    );
    println!("deleted: {gone} entries, by dropping {files} runs");
    println!(
        "highest on day 27: {}",
        store.highest(27 * 1440, 28 * 1440 - 1)
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type Reading struct{ minute, degrees int }

type Run struct {
	day      int
	readings []Reading // sorted by minute
}

// Readings holds temperatures by minute, one run for each day, for so many days.
type Readings struct {
	days       int
	runs       []Run
	thrownAway []int // the size of each run that was dropped
}

func (r *Readings) addDay(day int, readings []Reading) {
	r.runs = append(r.runs, Run{day, readings})
	for r.runs[0].day <= day-r.days {
		r.thrownAway = append(r.thrownAway, len(r.runs[0].readings))
		r.runs = r.runs[1:] // on disk: delete one file
	}
}

// highest looks from minute first to minute last, counted from the very start.
func (r *Readings) highest(first, last int) int {
	best := -999
	for _, run := range r.runs {
		if (run.day+1)*1440 <= first || run.day*1440 > last {
			continue // the whole run is outside
		}
		for _, reading := range run.readings {
			if first <= reading.minute && reading.minute <= last {
				best = max(best, reading.degrees)
			}
		}
	}
	return best
}

func main() {
	store, x := Readings{days: 7}, 1
	for day := range 30 {
		var readings []Reading
		for minute := day * 1440; minute < (day+1)*1440; minute++ {
			x = x * 48271 % 2147483647
			readings = append(readings, Reading{minute, 15 + x%10 + day%5})
		}
		store.addDay(day, readings)
	}

	entries := 0
	for _, run := range store.runs {
		entries += len(run.readings)
	}
	fmt.Printf("runs: %d, entries: %d\n", len(store.runs), entries)
	gone := 0
	for _, size := range store.thrownAway {
		gone += size
	}
	fmt.Printf("deleted: %d entries, by dropping %d runs\n", gone, len(store.thrownAway))
	fmt.Printf("highest on day 27: %d\n", store.highest(27*1440, 28*1440-1))
}
```

</div>
</div>

```text
runs: 7, entries: 10080
deleted: 33120 entries, by dropping 23 runs
highest on day 27: 26
```

33,120 readings disappeared, and not a single entry was looked at for it. Reading benefits as well: a question about day 27 touches one run and skips six, because each run knows the time it covers.

Databases for measurements and logs all work this way. The lesson goes beyond LSM trees: **put data that dies together in one place.**

## Where it is used

- **RocksDB**, made at Facebook from Google's LevelDB, is built into many other systems.
- **Cassandra, ScyllaDB and HBase** store everything this way.
- **CockroachDB and TiDB**, distributed SQL databases, sit on top of an LSM tree.
- **InfluxDB** and other databases for measurements.
- **Lucene**, inside Elasticsearch, builds its search index from pieces that never change, and merges them in the background.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- A constant stream of writes: measurements, logs, events, messages.
- Keys arrive in random order, and there are more of them than fit in memory.
- Mostly lookups of single keys.
- Data that expires by age.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Mostly reads, or many ranges. Use a B-tree.
- Every read must take the same time. Merging in the background gets in the way.
- Everything fits in memory. Then use an ordered map and a log.

</div>
</div>

## Drawbacks

- **Three costs that pull against each other.** Merge more often, and reads are faster and the disk is smaller, but more is written. You can have two of the three.
- **Merging competes** with your queries for the disk, often at the worst moment.
- **Ranges look into every run.**
- **Space is freed late.**
- **Many settings.** RocksDB has well over a hundred. Most of them are about when to merge what.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Reads and writes in equal parts | [B-tree](/data-structures/storage/b-tree/) | Every key is in exactly one place. |
| Everything fits in memory | [Hash table](/data-structures/hashing/hash-table/) or [skip list](/data-structures/lists/skip-lists/), and a log | No runs to manage. |
| Only appending, and reading from the start | A plain log file | There is nothing to search for. |
| Written once, read often | One sorted file with an index | It is an LSM tree with one run. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "every second, from every device" | A stream of writes that never ends. |
| "we write all the time, and look at it now and then" | Writing must be cheap, and reading may cost more. |
| "after 30 days, it can go" | Whole files can be thrown away. |

**Change one sentence.** "Keep the *current* temperature of 10,000 rooms." That is one value for each room, and a [hash table](/data-structures/hashing/hash-table/) in memory will do. "Keep *every* temperature of 10,000 rooms, for a year." Now it is a stream, and that is an LSM tree.

**The question that decides.** Are there many more writes than reads? With about the same number of both, a [B-tree](/data-structures/storage/b-tree/) is the quieter choice.

## Check yourself

<details class="check">
<summary>Memory holds 4=1. The newest run has 4=gone, and an older one 4=7. What is the value of 4?</summary>
<p>1. It was deleted at some point, and set again later. Memory is always the newest.</p>
</details>

<details class="check">
<summary>Why may a run never be changed?</summary>
<p>Changing it would mean writing in the middle of a file, which is what we wanted to avoid. It would also spoil the filter, and disturb anyone who is reading.</p>
</details>

<details class="check">
<summary>Two runs from the middle are merged. There are older and newer ones. Which entries may be left out?</summary>
<p>Values that were overwritten within those two runs. Tombstones have to stay, because an older run may still hold the key.</p>
</details>

<details class="check">
<summary>Someone deletes half of the database to free space. The disk gets fuller. What happened?</summary>
<p>For each deletion a note was written. The old values disappear only when they are merged with those notes, and merging needs space itself.</p>
</details>

<details class="check">
<summary>Why does a Bloom filter not help with "all keys from 100 to 200"?</summary>
<p>It can only answer for one exact key. You would have to ask for every single number in between, and for text that is impossible.</p>
</details>

## Practice

The expected results are in brackets. “The store of this page” is the first one in the complete program, after its twelve steps.

1. **Range.** Write `range(low, high)` that returns the valid entries in order, across memory and all runs. (In the store of this page, from 2 to 6: 2 with 20, 5 with 50, and 6 with 61. The 3 and the 4 are gone.)
2. **Smallest and largest.** Note both for each run, and skip runs that cannot contain the key. When does this help more than the filter? (Put 10,000 keys in order, with 100 in memory. Without the note, each search asks 3.4 filters on average, and with it only 1. With shuffled keys, the note hardly saves anything.)
3. **Merge everything at once.** Merge into a single run after each flush. How many entries are written for 10,000 puts? (With 100 in memory: 505,000)
4. **On disk.** Write runs as files, with an entry of fixed size, and search in them by halving. (10,000 entries take 160,000 bytes, and a search reads at most 14 of them.)
5. **Put it together.** Add the log to the store. Stop the program at any moment, and check that nothing is lost. (Cut the log off after every possible number of bytes. Each time, everything up to the last complete line must be there again.)
6. **Snapshots.** Someone wants to read the state of ten minutes ago, while writing goes on. What do you have to keep? (Take a snapshot, set key 1 to 99, and delete key 5. The snapshot still says 11 and 50, however much is written afterwards.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Merge as in <code>merge</code>, with memory as the newest run. Begin in each run at <code>bisect_left(low)</code>.</p>
<p><strong>2.</strong> When keys arrive roughly in order, such as times. For random keys, every run covers nearly the whole range.</p>
<p><strong>3.</strong> The first hundred is written 100 times, the next hundred 99 times, and so on. A year of data would be written thousands of times.</p>
<p><strong>4.</strong> Place number <code>i</code> starts at byte <code>i × 16</code>. The reader from the B-tree page can be reused.</p>
<p><strong>5.</strong> Write to the log first, then to memory. Empty the log only when the run is safely on disk. A run can be cut in half by a crash too, so write it under a temporary name and rename it when it is complete. To test "at any moment", cut the log file off after every possible number of bytes, start again, and compare with what had been confirmed by then.</p>
<p><strong>6.</strong> The list of runs at that moment, and a copy of the memory. The runs themselves never change, so it is enough not to delete them.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
import os
import tempfile
from pathlib import Path
from struct import pack, unpack


def entries_between(store: Store, low: int, high: int) -> list[tuple[int, int]]:
    parts = []  # 1. cut the part out of each run, and merge the parts
    memory = Run(sorted(store.memory.items()), level=0)
    # the oldest first, and memory is the newest
    for run in [*store.runs, memory]:
        a, b = bisect_left(run.keys, low), bisect_left(run.keys, high + 1)
        entries = list(zip(run.keys[a:b], run.values[a:b]))
        parts.append(Run(entries, run.level))
    return merge(parts, drop_deleted=True)


def filters_asked(store: Store, key: int, note: bool) -> int:  # 2.
    asked = 0
    for run in reversed(store.runs):
        if note and not run.keys[0] <= key <= run.keys[-1]:
            continue  # it cannot be in here
        asked += 1
        if run.filter.perhaps(key) and key in run.keys:
            break
    return asked


class OneRun(Store):  # 3. always merge everything
    def flush(self) -> None:
        self.runs.append(Run(sorted(self.memory.items()), level=0))
        self.memory = {}
        merged = merge(self.runs, drop_deleted=True)
        self.runs = []
        self.add(Run(merged, level=0))


def write_run(path: Path, entries: list[tuple[int, int]]) -> None:  # 4.
    path.write_bytes(b"".join(pack("<qq", *entry) for entry in entries))


def find_in_file(path: Path, key: int) -> tuple[int | None, int]:
    """The value, and how many entries were read."""
    reads = 0
    with path.open("rb") as file:
        low, high = 0, path.stat().st_size // 16 - 1
        while low <= high:
            middle = (low + high) // 2
            file.seek(16 * middle)
            here, value = unpack("<qq", file.read(16))
            reads += 1
            if here == key:
                return value, reads
            if here < key:
                low = middle + 1
            else:
                high = middle - 1
    return None, reads


class Durable:  # 5. first the log, then memory
    def __init__(self, folder: Path, limit: int) -> None:
        self.folder, self.limit = folder, limit
        self.memory: dict[str, str] = {}
        self.runs: list[dict[str, str]] = []
        for path in sorted(folder.glob("run-*")):  # a ".tmp" does not fit
            self.runs.append(dict(self.lines(path)))
        self.log = folder / "log"
        if self.log.exists():
            self.memory = dict(self.lines(self.log))
        self.file = self.log.open("ab")

    def lines(self, path: Path) -> list[list[str]]:
        text = path.read_text()
        whole = text[: text.rfind("\n") + 1]  # the last line may be cut off
        if len(whole) < len(text):
            os.truncate(path, len(whole))
        return [line.split() for line in whole.splitlines()]

    def put(self, key: str, value: str) -> None:
        self.file.write(f"{key} {value}\n".encode())
        self.file.flush()
        os.fsync(self.file.fileno())  # from now on, it cannot get lost
        self.memory[key] = value
        if len(self.memory) == self.limit:
            self.flush()

    def flush(self) -> None:
        text = "".join(f"{k} {v}\n" for k, v in sorted(self.memory.items()))
        path = self.folder / f"run-{len(self.runs):04}"
        with (self.folder / "new.tmp").open("w") as file:
            file.write(text)
            file.flush()
            os.fsync(file.fileno())
        (self.folder / "new.tmp").rename(path)  # it appears all at once
        self.runs.append(self.memory)
        self.memory = {}
        self.file.truncate(0)  # only now, when the run is safe

    def everything(self) -> dict[str, str]:
        out = {}
        for part in [*self.runs, self.memory]:
            out.update(part)
        return out


def snapshot(store: Store) -> Store:  # 6. the runs never change, so share them
    out = Store(store.limit)
    out.runs, out.memory = list(store.runs), dict(store.memory)
    return out


def page_store() -> Store:
    store = Store(limit=3)
    for key, value in [(3, 30), (1, 10), (6, 60), (1, 11), (4, 40), (3, None)]:
        store.put(key, value)
    for key, value in [(8, 80), (2, 20), (6, 61), (7, 70), (5, 50), (4, None)]:
        store.put(key, value)
    return store


if __name__ == "__main__":
    store = page_store()
    print(entries_between(store, 2, 6))

    shuffled, x = [], 1
    for _ in range(10_000):
        x = x * 48271 % 2147483647
        shuffled.append(x)
    for keys in (range(10_000), shuffled):
        full = Store(limit=100)
        for key in keys:
            full.put(key, 1)
        for note in (False, True):
            asked = sum(filters_asked(full, key, note) for key in keys[::50])
            print(asked / 200, end=" ")
    print("filters for each search")

    one = OneRun(limit=100)
    for key in range(10_000):
        one.put(key, 1)
    print("written:", one.written)

    with tempfile.TemporaryDirectory() as name:
        path = Path(name) / "run"
        write_run(path, [(3 * i, i) for i in range(10_000)])
        most = max(find_in_file(path, key)[1] for key in range(0, 30_000, 7))
        print(path.stat().st_size, find_in_file(path, 3000), "most:", most)

    changes = [(f"k{i % 5}", str(i)) for i in range(15)]
    with tempfile.TemporaryDirectory() as name:
        durable = Durable(Path(name), limit=4)
        for key, value in changes:
            durable.put(key, value)
        log, runs = durable.log.read_bytes(), len(durable.runs)
        # the power fails after so many bytes
        for cut in range(len(log), -1, -1):
            durable.log.write_bytes(log[:cut])
            lost = log.count(b"\n") - log[:cut].count(b"\n")
            expected = dict(changes[: len(changes) - lost])
            assert Durable(Path(name), 4).everything() == expected
        print("nothing was lost,", runs, "runs,", len(log), "bytes in the log")

    before = snapshot(store)
    store.put(1, 99)
    store.delete(5)
    for key in range(100, 200):
        store.put(key, 0)
    print(before.get(1), before.get(5), "and now", store.get(1), store.get(5))
```

Exercise 5 leaves out the merging, to keep it short. The order is what matters. The run must be complete on the disk, under its final name, before the log is emptied. If the program stops between these two, the entries are in both places, and that does no harm.

In exercise 6, merging must not delete a file that a snapshot still needs. So a real store counts for each run how many are reading it.

</details>
