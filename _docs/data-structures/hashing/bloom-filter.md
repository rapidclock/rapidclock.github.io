---
title: Bloom Filter
description: A set that forgets its members and still answers "is it in there?", in about ten bits each. A no is certain and a yes is only probable, and that turns out to be a very good deal.
level: Intermediate
time: 30 min
prereqs:
  - /data-structures/hashing/hash-table/
  - /data-structures/hashing/bitset/
next:
  - /data-structures/storage/lsm-tree/
---

## The problem

A browser wants to warn you about dangerous websites. There is a list with 10 million of them. Before every page you open, it must check whether the address is on that list.

A [hash table](/data-structures/hashing/hash-table/) of 10 million addresses, at 50 letters each, is well over half a gigabyte. On a phone, that is out of the question. Asking a server each time is slow, and it tells the server every page you visit.

Now look at how the answers are spread. Of ten thousand pages you open, perhaps one is on the list. Nearly every check ends in "no". So suppose something tiny could say, for almost all pages, **"definitely not on the list"**, and for the few others, "maybe, ask the server". Then the server is asked very rarely, and everything stays correct.

So the question is: **how small can a set become, if a "yes" is allowed to be wrong now and then, but a "no" is not?**

## Building the idea

The list of bad sites is `scam`, `fake` and `spam`, and we have just 24 bits.

### Step 1: Remember a footprint, not the thing

Someone has walked over fresh snow. You cannot tell who from a footprint. But if there is *no* footprint, you know for certain that nobody walked there.

Take a row of bits, all 0. For each bad site, compute a [hash](/data-structures/hashing/hash-table/), take the remainder after dividing by 24, and switch that bit on. The name of the site is not stored at all. To check a site, compute its hash and look at the bit:

- The bit is **0**: it was never added. If it had been, the bit would be 1. This is certain.
- The bit is **1**: *somebody* switched it on. Perhaps this site, and perhaps another one that has the same bit.

All its errors go in one direction. It may raise a **false alarm**, but it never misses a real one.

### Step 2: One bit is a weak witness

With 3 of 24 bits on, a stranger hits one of them in one case out of eight. Too many false alarms. You could take more bits, but there is a much better way.

If one witness says "I think I saw this person", you doubt it. If three witnesses who do not know each other all say so, you are fairly sure. So use **three hashes for each site**, giving three bits. All three must be on for a "maybe". A single 0 is enough for a certain "no".

```text
position:  0         1         2
           012345678901234567890123
add scam   ...................###..      19, 20, 21
add fake   ..#................###.#      2, 20, 23
add spam   .##.#..#...........###.#      1, 4, 7
```

`fake` wanted bit 20, which was on already. That is fine. Bits may be shared. (The places run from left to right here, as in a list. On other pages place 0 is on the right. It makes no difference, as long as everybody counts the same way.)

### Step 3: Ask four questions

| Ask | Its bits | Answer |
| --- | --- | --- |
| `scam` | 21 on, 20 on, 19 on | Maybe. (True.) |
| `book` | 9 off | No, and certain after one look. |
| `game` | 23 on, 8 off | No, and certain. |
| `news` | 7 on, 2 on, 21 on | **Maybe. And it is wrong.** |

Look at `news`. Nobody added it. But bit 7 was switched on by `spam`, bit 2 by `fake` and bit 21 by `scam`. Three strangers have together left exactly the footprints that `news` would have left. That is a false alarm, and the browser now asks the server and learns that all is well.

### Step 4: How many bits, how many hashes?

More bits help, always. More hashes help up to a point. Each hash is another witness, but it also switches on more bits. If nearly all bits are on, every witness says yes to everybody.

The best point is where **half of the bits are on**. The program below adds 20,000 members, asks about 20,000 strangers, and counts false alarms:

```text
bits per item, hashes, false alarms
            4,      1,      22.20%
            4,      3,      14.71%
            8,      1,      11.99%
            8,      6,       2.07%
           10,      7,       0.81%
           16,     11,       0.02%
            8,     20,      17.83%
```

Read it in pairs. At 8 bits per item, going from 1 hash to 6 cuts false alarms from 12 percent to 2. Going on to 20 brings them back up to 18. Three rules are worth remembering:

- **About 10 bits per item with 7 hashes gives one percent.**
- Every 5 bits more make it about ten times better.
- The best number of hashes is about 0.7 times the bits per item.

And one thing is remarkable. **The size of the items does not matter.** One percent costs 10 bits, whether you store short words or whole films. The browser's list of 10 million sites fits in 12 MB.

### Step 5: Why you cannot delete

Remove `fake` by switching its bits off: 2, 20 and 23. But 20 also belongs to `scam`! From then on, asking for `scam` gives a certain "no", and that is false. The one promise we had is broken.

So in a plain Bloom filter, nothing can be taken out. If the set changes, you build a new filter from time to time. (Or use one of the alternatives further down.)

### Step 6: Seven hashes for the price of one

Do we need seven different hash functions? No. Compute one good 64-bit hash and cut it into two halves, `first` and `step`. Then use the places `first`, `first + step`, `first + 2 × step`, and so on. For this purpose that is as good as seven separate ones, and it is what nearly all real versions do.

## What people get wrong

- **"It is a small hash set."** It cannot give you anything back. You cannot list its members, count them exactly, or attach a value to them. It answers one question.
- **"One percent wrong means one percent of answers are wrong."** It is one percent of the questions about things that are *not* in the set. A "no" is never wrong. And if most of your questions are about members, the filter hardly helps at all.
- **"I'll add items as they come."** The size is fixed at the start. Put in twice as many as planned, and the one percent becomes 14 percent. It does not fail. It quietly says "maybe" to more and more.
- **"A maybe is good enough to act on."** Behind every Bloom filter there must be something that knows the truth, or a case in which a mistake does no harm.

## Try it yourself

{% include viz.html type="bloom-filter" %}

1. Press **Ask** for `book`, then for `game`. How many looks does each need?
2. Ask for `news`, and read who switched its bits on.
3. Set **Hashes** to 1 and press **Build**. Ask for some words of your own. Then try 8. Watch the chance of a false alarm.
4. Go back to 3 hashes and **Add** more and more words. When does "maybe" become the usual answer?

## Operations and their cost

There are `k` hashes and `m` bits.

| Operation | Cost | Why |
| --- | --- | --- |
| Add | `O(k)` | Switch on `k` bits. |
| Ask, answer no | About 2 looks | Half of the bits are off, so one turns up quickly. |
| Ask, answer maybe | `k` looks | All must be checked. |
| Delete | Impossible | Bits are shared. |
| Join two filters | `O(m / 64)` | OR them, if they have the same size and hashes. |
| Memory | `m` bits | About 10 per item for one percent. |

None of this depends on how many items there are.

## Build it by hand

### Build 1: A 64-bit hash

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


def hash64(text: str) -> int:
    """FNV-1a with 64 bits, and a last stir."""
    h = 0xCBF29CE484222325
    for byte in text.encode():
        h = (h ^ byte) * 0x100000001B3 % 2**64
    h = (h ^ h >> 32) * 0xD6E8FEB86659FD93 % 2**64
    return h ^ h >> 32
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// FNV-1a with 64 bits, and a last stir.
fn hash64(text: &str) -> u64 {
    let mut h: u64 = 0xCBF29CE484222325;
    for byte in text.bytes() {
        h = (h ^ u64::from(byte)).wrapping_mul(0x100000001B3);
    }
    h = (h ^ h >> 32).wrapping_mul(0xD6E8FEB86659FD93);
    h ^ h >> 32
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// hash64 is FNV-1a with 64 bits, and a last stir.
func hash64(text string) uint64 {
	h := uint64(0xCBF29CE484222325)
	for _, b := range []byte(text) {
		h = (h ^ uint64(b)) * 0x100000001B3
	}
	h = (h ^ h>>32) * 0xD6E8FEB86659FD93
	return h ^ h>>32
}
```

</div>
</div>

This is FNV-1a again, as in [Hash Table](/data-structures/hashing/hash-table/), now with 64 bits so that there is enough to cut in two.

### Build 2: From an item to its places

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class BloomFilter:
    def __init__(self, bits: int, hashes: int) -> None:
        self.bits, self.hashes = bits, hashes
        self.data = bytearray((bits + 7) // 8)

    def places(self, item: str) -> list[int]:
        h = hash64(item)
        first, step = h % 2**32, h >> 32 | 1  # one hash, cut into two numbers
        return [(first + i * step) % self.bits for i in range(self.hashes)]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct BloomFilter {
    bits: u64,
    hashes: u64,
    data: Vec<u8>,
}

impl BloomFilter {
    fn new(bits: u64, hashes: u64) -> Self {
        BloomFilter {
            bits,
            hashes,
            data: vec![0; bits.div_ceil(8) as usize],
        }
    }

    fn places(&self, item: &str) -> impl Iterator<Item = usize> {
        let h = hash64(item);
        let (first, step) = (h % (1 << 32), h >> 32 | 1); // one hash, cut into two numbers
        let bits = self.bits;
        (0..self.hashes).map(move |i| ((first + i * step) % bits) as usize)
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type BloomFilter struct {
	bits, hashes uint64
	data         []byte
}

func NewBloomFilter(bits, hashes uint64) *BloomFilter {
	return &BloomFilter{bits, hashes, make([]byte, (bits+7)/8)}
}

func (f *BloomFilter) places(item string) []uint64 {
	h := hash64(item)
	first, step := h%(1<<32), h>>32|1 // one hash, cut into two numbers
	out := make([]uint64, f.hashes)
	for i := range out {
		out[i] = (first + uint64(i)*step) % f.bits
	}
	return out
}
```

</div>
</div>

`step` gets its last bit set (`| 1`), so it is never zero. With a step of zero, all places would be the same one.

### Build 3: Add and ask

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def add(self, item: str) -> None:
    for place in self.places(item):
        self.data[place // 8] |= 1 << place % 8

def might_contain(self, item: str) -> bool:
    return all(self.data[place // 8] >> place % 8 & 1 for place in self.places(item))

def show(self) -> str:
    return "".join(".#"[self.data[i // 8] >> i % 8 & 1] for i in range(self.bits))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn add(&mut self, item: &str) {
    for place in self.places(item) {
        self.data[place / 8] |= 1 << (place % 8);
    }
}

fn might_contain(&self, item: &str) -> bool {
    self.places(item)
        .all(|place| self.data[place / 8] >> (place % 8) & 1 == 1)
}

fn show(&self) -> String {
    let is_on = |i: usize| self.data[i / 8] >> (i % 8) & 1 == 1;
    (0..self.bits as usize)
        .map(|i| if is_on(i) { '#' } else { '.' })
        .collect()
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (f *BloomFilter) Add(item string) {
	for _, place := range f.places(item) {
		f.data[place/8] |= 1 << (place % 8)
	}
}

func (f *BloomFilter) MightContain(item string) bool {
	for _, place := range f.places(item) {
		if f.data[place/8]>>(place%8)&1 == 0 {
			return false
		}
	}
	return true
}

func (f *BloomFilter) Show() string {
	var out strings.Builder
	for i := range f.bits {
		out.WriteByte(".#"[f.data[i/8]>>(i%8)&1])
	}
	return out.String()
}
```

</div>
</div>

Asking stops at the first bit that is off. `show` prints the row of bits, with a `#` for each one that is on.

### Build 4: Measure it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def false_alarms(bits_per_item: int, hashes: int, items: int = 20_000) -> float:
    """The share of strangers that the filter takes for members."""
    f = BloomFilter(bits_per_item * items, hashes)
    for i in range(items):
        f.add(f"member {i}")
    if not all(f.might_contain(f"member {i}") for i in range(items)):
        raise AssertionError("a member was denied")
    return sum(f.might_contain(f"stranger {i}") for i in range(items)) / items
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The share of strangers that the filter takes for members.
fn false_alarms(bits_per_item: u64, hashes: u64) -> f64 {
    let items = 20_000;
    let mut f = BloomFilter::new(bits_per_item * items, hashes);
    for i in 0..items {
        f.add(&format!("member {i}"));
    }
    assert!((0..items).all(|i| f.might_contain(&format!("member {i}"))));
    let wrong = (0..items)
        .filter(|i| f.might_contain(&format!("stranger {i}")))
        .count();
    wrong as f64 / items as f64
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// falseAlarms is the share of strangers that the filter takes for members.
func falseAlarms(bitsPerItem, hashes uint64) float64 {
	const items = 20_000
	f := NewBloomFilter(bitsPerItem*items, hashes)
	for i := range items {
		f.Add(fmt.Sprintf("member %d", i))
	}
	wrong := 0
	for i := range items {
		if !f.MightContain(fmt.Sprintf("member %d", i)) {
			panic("a member was denied")
		}
		if f.MightContain(fmt.Sprintf("stranger %d", i)) {
			wrong++
		}
	}
	return float64(wrong) / items
}
```

</div>
</div>

Two things are tested here, and the first matters more. **Every member must be found.** That is the promise. The number of false alarms is only a matter of how good it is.

### Check it

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
f = BloomFilter(bits=24, hashes=3)
for site in ["scam", "fake", "spam"]:
    f.add(site)
    print(f"add {site}  {f.show()}  {f.places(site)}")
for site in ["scam", "book", "game", "news"]:
    answer = "maybe" if f.might_contain(site) else "no"
    print(f"ask {site}  {answer:<5}  {f.places(site)}")

print("bits per item, hashes, false alarms")
for bits, hashes in [(4, 1), (4, 3), (8, 1), (8, 6), (10, 7), (16, 11), (8, 20)]:
    print(f"{bits:13}, {hashes:6}, {false_alarms(bits, hashes):11.2%}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut f = BloomFilter::new(24, 3);
let places = |f: &BloomFilter, site: &str| f.places(site).collect::<Vec<_>>();
for site in ["scam", "fake", "spam"] {
    f.add(site);
    println!("add {site}  {}  {:?}", f.show(), places(&f, site));
}
for site in ["scam", "book", "game", "news"] {
    let answer = if f.might_contain(site) { "maybe" } else { "no" };
    println!("ask {site}  {answer:<5}  {:?}", places(&f, site));
}

println!("bits per item, hashes, false alarms");
for (bits, hashes) in [(4, 1), (4, 3), (8, 1), (8, 6), (10, 7), (16, 11), (8, 20)] {
    println!(
        "{bits:13}, {hashes:6}, {:10.2}%",
        100.0 * false_alarms(bits, hashes)
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
f := NewBloomFilter(24, 3)
places := func(site string) string {
	return strings.ReplaceAll(fmt.Sprint(f.places(site)), " ", ", ")
}
for _, site := range []string{"scam", "fake", "spam"} {
	f.Add(site)
	fmt.Printf("add %s  %s  %s\n", site, f.Show(), places(site))
}
for _, site := range []string{"scam", "book", "game", "news"} {
	answer := "no"
	if f.MightContain(site) {
		answer = "maybe"
	}
	fmt.Printf("ask %s  %-5s  %s\n", site, answer, places(site))
}

fmt.Println("bits per item, hashes, false alarms")
for _, c := range [][2]uint64{{4, 1}, {4, 3}, {8, 1}, {8, 6}, {10, 7}, {16, 11}, {8, 20}} {
	fmt.Printf("%13d, %6d, %10.2f%%\n", c[0], c[1], 100*falseAlarms(c[0], c[1]))
}
```

</div>
</div>
{% endraw %}

```text
add scam  ...................###..  [21, 20, 19]
add fake  ..#................###.#  [2, 23, 20]
add spam  .##.#..#...........###.#  [1, 4, 7]
ask scam  maybe  [21, 20, 19]
ask book  no     [9, 10, 11]
ask game  no     [23, 8, 17]
ask news  maybe  [7, 2, 21]
bits per item, hashes, false alarms
            4,      1,      22.20%
            4,      3,      14.71%
            8,      1,      11.99%
            8,      6,       2.07%
           10,      7,       0.81%
           16,     11,       0.02%
            8,     20,      17.83%
```

**Break it on purpose.**

**Break 1: allow deleting.** After adding, remove `fake` by switching its bits off.

```text
ask scam  no     [21, 20, 19]
```

A dangerous site is now "certainly" harmless.

**Break 2: use the same place for every hash.** In `places`, leave out `+ i * step`.

```text
            4,      1,      22.20%
            8,      6,      11.99%
           10,      7,       9.62%
           16,     11,       6.24%
```

Seven witnesses, and all of them are the same person. The answers are still allowed, as no member is denied, but ten bits per item now give 10 percent false alarms, and it no longer matters how many hashes there are.

**Break 3: put in ten times too many.** Make the filter for a tenth of the items.

```text
            8,      6,      99.70%
           10,      7,      99.62%
           16,     11,      99.05%
```

It still never denies a member, so nobody notices. It just says "maybe" to everyone, and has become useless.

## Implementation

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


def hash64(text: str) -> int:
    """FNV-1a with 64 bits, and a last stir."""
    h = 0xCBF29CE484222325
    for byte in text.encode():
        h = (h ^ byte) * 0x100000001B3 % 2**64
    h = (h ^ h >> 32) * 0xD6E8FEB86659FD93 % 2**64
    return h ^ h >> 32


class BloomFilter:
    def __init__(self, bits: int, hashes: int) -> None:
        self.bits, self.hashes = bits, hashes
        self.data = bytearray((bits + 7) // 8)

    def places(self, item: str) -> list[int]:
        h = hash64(item)
        first, step = h % 2**32, h >> 32 | 1  # one hash, cut into two numbers
        return [(first + i * step) % self.bits for i in range(self.hashes)]

    def add(self, item: str) -> None:
        for place in self.places(item):
            self.data[place // 8] |= 1 << place % 8

    def might_contain(self, item: str) -> bool:
        return all(self.data[place // 8] >> place % 8 & 1 for place in self.places(item))

    def show(self) -> str:
        return "".join(".#"[self.data[i // 8] >> i % 8 & 1] for i in range(self.bits))


def false_alarms(bits_per_item: int, hashes: int, items: int = 20_000) -> float:
    """The share of strangers that the filter takes for members."""
    f = BloomFilter(bits_per_item * items, hashes)
    for i in range(items):
        f.add(f"member {i}")
    if not all(f.might_contain(f"member {i}") for i in range(items)):
        raise AssertionError("a member was denied")
    return sum(f.might_contain(f"stranger {i}") for i in range(items)) / items


if __name__ == "__main__":
    f = BloomFilter(bits=24, hashes=3)
    for site in ["scam", "fake", "spam"]:
        f.add(site)
        print(f"add {site}  {f.show()}  {f.places(site)}")
    for site in ["scam", "book", "game", "news"]:
        answer = "maybe" if f.might_contain(site) else "no"
        print(f"ask {site}  {answer:<5}  {f.places(site)}")

    print("bits per item, hashes, false alarms")
    for bits, hashes in [(4, 1), (4, 3), (8, 1), (8, 6), (10, 7), (16, 11), (8, 20)]:
        print(f"{bits:13}, {hashes:6}, {false_alarms(bits, hashes):11.2%}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// FNV-1a with 64 bits, and a last stir.
fn hash64(text: &str) -> u64 {
    let mut h: u64 = 0xCBF29CE484222325;
    for byte in text.bytes() {
        h = (h ^ u64::from(byte)).wrapping_mul(0x100000001B3);
    }
    h = (h ^ h >> 32).wrapping_mul(0xD6E8FEB86659FD93);
    h ^ h >> 32
}

struct BloomFilter {
    bits: u64,
    hashes: u64,
    data: Vec<u8>,
}

impl BloomFilter {
    fn new(bits: u64, hashes: u64) -> Self {
        BloomFilter {
            bits,
            hashes,
            data: vec![0; bits.div_ceil(8) as usize],
        }
    }

    fn places(&self, item: &str) -> impl Iterator<Item = usize> {
        let h = hash64(item);
        let (first, step) = (h % (1 << 32), h >> 32 | 1); // one hash, cut into two numbers
        let bits = self.bits;
        (0..self.hashes).map(move |i| ((first + i * step) % bits) as usize)
    }

    fn add(&mut self, item: &str) {
        for place in self.places(item) {
            self.data[place / 8] |= 1 << (place % 8);
        }
    }

    fn might_contain(&self, item: &str) -> bool {
        self.places(item)
            .all(|place| self.data[place / 8] >> (place % 8) & 1 == 1)
    }

    fn show(&self) -> String {
        let is_on = |i: usize| self.data[i / 8] >> (i % 8) & 1 == 1;
        (0..self.bits as usize)
            .map(|i| if is_on(i) { '#' } else { '.' })
            .collect()
    }
}

/// The share of strangers that the filter takes for members.
fn false_alarms(bits_per_item: u64, hashes: u64) -> f64 {
    let items = 20_000;
    let mut f = BloomFilter::new(bits_per_item * items, hashes);
    for i in 0..items {
        f.add(&format!("member {i}"));
    }
    assert!((0..items).all(|i| f.might_contain(&format!("member {i}"))));
    let wrong = (0..items)
        .filter(|i| f.might_contain(&format!("stranger {i}")))
        .count();
    wrong as f64 / items as f64
}

fn main() {
    let mut f = BloomFilter::new(24, 3);
    let places = |f: &BloomFilter, site: &str| f.places(site).collect::<Vec<_>>();
    for site in ["scam", "fake", "spam"] {
        f.add(site);
        println!("add {site}  {}  {:?}", f.show(), places(&f, site));
    }
    for site in ["scam", "book", "game", "news"] {
        let answer = if f.might_contain(site) { "maybe" } else { "no" };
        println!("ask {site}  {answer:<5}  {:?}", places(&f, site));
    }

    println!("bits per item, hashes, false alarms");
    for (bits, hashes) in [(4, 1), (4, 3), (8, 1), (8, 6), (10, 7), (16, 11), (8, 20)] {
        println!(
            "{bits:13}, {hashes:6}, {:10.2}%",
            100.0 * false_alarms(bits, hashes)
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

// hash64 is FNV-1a with 64 bits, and a last stir.
func hash64(text string) uint64 {
	h := uint64(0xCBF29CE484222325)
	for _, b := range []byte(text) {
		h = (h ^ uint64(b)) * 0x100000001B3
	}
	h = (h ^ h>>32) * 0xD6E8FEB86659FD93
	return h ^ h>>32
}

type BloomFilter struct {
	bits, hashes uint64
	data         []byte
}

func NewBloomFilter(bits, hashes uint64) *BloomFilter {
	return &BloomFilter{bits, hashes, make([]byte, (bits+7)/8)}
}

func (f *BloomFilter) places(item string) []uint64 {
	h := hash64(item)
	first, step := h%(1<<32), h>>32|1 // one hash, cut into two numbers
	out := make([]uint64, f.hashes)
	for i := range out {
		out[i] = (first + uint64(i)*step) % f.bits
	}
	return out
}

func (f *BloomFilter) Add(item string) {
	for _, place := range f.places(item) {
		f.data[place/8] |= 1 << (place % 8)
	}
}

func (f *BloomFilter) MightContain(item string) bool {
	for _, place := range f.places(item) {
		if f.data[place/8]>>(place%8)&1 == 0 {
			return false
		}
	}
	return true
}

func (f *BloomFilter) Show() string {
	var out strings.Builder
	for i := range f.bits {
		out.WriteByte(".#"[f.data[i/8]>>(i%8)&1])
	}
	return out.String()
}

// falseAlarms is the share of strangers that the filter takes for members.
func falseAlarms(bitsPerItem, hashes uint64) float64 {
	const items = 20_000
	f := NewBloomFilter(bitsPerItem*items, hashes)
	for i := range items {
		f.Add(fmt.Sprintf("member %d", i))
	}
	wrong := 0
	for i := range items {
		if !f.MightContain(fmt.Sprintf("member %d", i)) {
			panic("a member was denied")
		}
		if f.MightContain(fmt.Sprintf("stranger %d", i)) {
			wrong++
		}
	}
	return float64(wrong) / items
}

func main() {
	f := NewBloomFilter(24, 3)
	places := func(site string) string {
		return strings.ReplaceAll(fmt.Sprint(f.places(site)), " ", ", ")
	}
	for _, site := range []string{"scam", "fake", "spam"} {
		f.Add(site)
		fmt.Printf("add %s  %s  %s\n", site, f.Show(), places(site))
	}
	for _, site := range []string{"scam", "book", "game", "news"} {
		answer := "no"
		if f.MightContain(site) {
			answer = "maybe"
		}
		fmt.Printf("ask %s  %-5s  %s\n", site, answer, places(site))
	}

	fmt.Println("bits per item, hashes, false alarms")
	for _, c := range [][2]uint64{{4, 1}, {4, 3}, {8, 1}, {8, 6}, {10, 7}, {16, 11}, {8, 20}} {
		fmt.Printf("%13d, %6d, %10.2f%%\n", c[0], c[1], 100*falseAlarms(c[0], c[1]))
	}
}
```

</div>
</div>
{% endraw %}

## In your standard library

None of the three has a Bloom filter, but each has a good hash, and that is the difficult part.

| | A hash to build on | Same in every run? |
| --- | --- | --- |
| Python | `hashlib.blake2b(data, digest_size=16)` | Yes |
| Rust | `RandomState::new().hash_one(x)` | No |
| Go | `hash/maphash`, or `hash/fnv` | `maphash` no, `fnv` yes |

The last column matters if you **save** the filter to disk or send it to someone. The hash must then give the same places tomorrow and on the other computer. Python's built-in `hash()` changes for text with every start of the program.

To choose the size for `n` items and a rate of false alarms `p`:

```text
bits   = −n × ln(p) / 0.48
hashes = 0.7 × bits / n
```

The next program uses exactly that.

## Put it to work

### Has the crawler been here before?

*A crawler follows links across the web. It must not visit the same page twice. There are billions of pages.*

A hash set of all visited addresses would need hundreds of gigabytes. With a filter, it is about 1.2 GB for a billion pages. What does a false alarm cost here? The crawler thinks it has seen a new page and skips it. One page in a hundred is missed, and for a crawler that is acceptable. A certain "no" means that the page is certainly new.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import math
from hashlib import blake2b


class Seen:
    """Remembers up to `items` addresses, and is wrong about `error` of the new ones."""

    def __init__(self, items: int, error: float) -> None:
        self.bits = math.ceil(-items * math.log(error) / math.log(2) ** 2)
        self.hashes = round(self.bits / items * math.log(2))
        self.data = bytearray(self.bits // 8 + 1)

    def before(self, item: str) -> bool:
        """Was this one here before? Remembers it for the next time."""
        h = int.from_bytes(blake2b(item.encode(), digest_size=16).digest(), "little")
        first, step = h % 2**64, h >> 64
        known = True
        for i in range(self.hashes):
            byte, bit = divmod((first + i * step) % self.bits, 8)
            known = known and self.data[byte] >> bit & 1 == 1
            self.data[byte] |= 1 << bit
        return known


if __name__ == "__main__":
    seen = Seen(items=100_000, error=0.01)
    print("bits per address:", round(seen.bits / 100_000, 1), " hashes:", seen.hashes)
    skipped = sum(seen.before(f"https://example.org/page/{i}") for i in range(100_000))
    again = sum(seen.before(f"https://example.org/page/{i}") for i in range(100_000))
    print("new pages skipped by mistake: under 1%", skipped < 1_000)
    print("old pages recognised:", again)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::f64::consts::LN_2;
use std::hash::{BuildHasher, RandomState};

/// Remembers up to `items` addresses, and is wrong about `error` of the new ones.
struct Seen {
    bits: u64,
    hashes: u64,
    data: Vec<u8>,
    hasher: RandomState, // the hash of the standard library, with a secret start
}

impl Seen {
    fn new(items: u64, error: f64) -> Self {
        let bits = (-(items as f64) * error.ln() / (LN_2 * LN_2)).ceil();
        let hashes = (bits / items as f64 * LN_2).round() as u64;
        let data = vec![0; bits as usize / 8 + 1];
        Seen {
            bits: bits as u64,
            hashes,
            data,
            hasher: RandomState::new(),
        }
    }

    /// Was this one here before? Remembers it for the next time.
    fn before(&mut self, item: &str) -> bool {
        let first = self.hasher.hash_one(item);
        let step = self.hasher.hash_one(first) | 1;
        let mut known = true;
        for i in 0..self.hashes {
            let place = first.wrapping_add(i.wrapping_mul(step)) % self.bits;
            let (byte, mask) = (&mut self.data[place as usize / 8], 1 << (place % 8));
            known &= *byte & mask != 0;
            *byte |= mask;
        }
        known
    }
}

fn main() {
    let mut seen = Seen::new(100_000, 0.01);
    let per_item = seen.bits as f64 / 100_000.0;
    println!("bits per address: {per_item:.1}  hashes: {}", seen.hashes);
    let mut visit = || (0..100_000).filter(|i| seen.before(&page(*i))).count();
    let (skipped, again) = (visit(), visit());
    let fine = if skipped < 1_000 { "True" } else { "False" };
    println!("new pages skipped by mistake: under 1% {fine}");
    println!("old pages recognised: {again}");
}

fn page(i: u32) -> String {
    format!("https://example.org/page/{i}")
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"hash/maphash"
	"math"
)

// Seen remembers a number of addresses, and is wrong about a few of the new ones.
type Seen struct {
	bits, hashes uint64
	data         []byte
	seed1, seed2 maphash.Seed
}

func NewSeen(items, wrong float64) *Seen {
	bits := math.Ceil(-items * math.Log(wrong) / (math.Ln2 * math.Ln2))
	hashes := math.Round(bits / items * math.Ln2)
	data := make([]byte, int(bits)/8+1)
	return &Seen{uint64(bits), uint64(hashes), data, maphash.MakeSeed(), maphash.MakeSeed()}
}

// Before: was this one here before? Remembers it for the next time.
func (s *Seen) Before(item string) bool {
	first, step := maphash.String(s.seed1, item), maphash.String(s.seed2, item)|1
	known := true
	for i := range s.hashes {
		place := (first + i*step) % s.bits
		known = known && s.data[place/8]>>(place%8)&1 == 1
		s.data[place/8] |= 1 << (place % 8)
	}
	return known
}

func main() {
	seen := NewSeen(100_000, 0.01)
	fmt.Printf("bits per address: %.1f  hashes: %d\n", float64(seen.bits)/100_000, seen.hashes)
	visit := func() (count int) {
		for i := range 100_000 {
			if seen.Before(fmt.Sprintf("https://example.org/page/%d", i)) {
				count++
			}
		}
		return count
	}
	skipped := visit()
	fine := map[bool]string{true: "True", false: "False"}[skipped < 1_000]
	fmt.Println("new pages skipped by mistake: under 1%", fine)
	fmt.Println("old pages recognised:", visit())
}
```

</div>
</div>

```text
bits per address: 9.6  hashes: 7
new pages skipped by mistake: under 1% True
old pages recognised: 100000
```

Notice the order of the questions. First ask **what a mistake costs**. Then decide whether a Bloom filter is allowed at all.

### Leave the disk alone

*A database keeps its rows in 20 files. A row is in one of them, or in none. Reading a file takes 1,000 times longer than looking in memory.*

Without help, looking for a row that does not exist means reading all 20 files to be sure. Put a small filter for each file in memory. Before you touch a file, ask its filter. "No" is certain, so skip the file.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def hash64(text: str) -> int:
    h = 0xCBF29CE484222325
    for byte in text.encode():
        h = (h ^ byte) * 0x100000001B3 % 2**64
    h = (h ^ h >> 32) * 0xD6E8FEB86659FD93 % 2**64
    return h ^ h >> 32


class Table:
    """A file on a slow disk, with a Bloom filter for its keys in memory."""

    def __init__(self, rows: dict[str, str]) -> None:
        self.rows = rows  # imagine this part on the disk
        self.reads = 0
        self.bits = bytearray(10 * len(rows))  # a byte for each bit, to keep it short
        for key in rows:
            for place in self.places(key):
                self.bits[place] = 1

    def places(self, key: str) -> list[int]:
        h = hash64(key)
        return [(h % 2**32 + i * (h >> 32 | 1)) % len(self.bits) for i in range(7)]

    def get(self, key: str, use_filter: bool) -> str | None:
        if use_filter and not all(self.bits[p] for p in self.places(key)):
            return None  # certainly not here: leave the disk alone
        self.reads += 1
        return self.rows.get(key)


def disk_reads(tables: list[Table], keys: list[str], use_filter: bool) -> int:
    for table in tables:
        table.reads = 0
    for key in keys:
        for table in tables:  # newest first
            if table.get(key, use_filter) is not None:
                break
    return sum(table.reads for table in tables)


if __name__ == "__main__":
    # user 0 is in table 0, user 1 in table 1, ..., user 20 in table 0 again
    tables = [
        Table({f"user {i}": f"row {i}" for i in range(t, 20_000, 20)}) for t in range(20)
    ]
    here = [f"user {i}" for i in range(1_000)]
    missing = [f"user {i}" for i in range(20_000, 21_000)]
    for name, keys in [("1,000 users who exist", here), ("1,000 who do not", missing)]:
        without, with_filter = (disk_reads(tables, keys, use) for use in (False, True))
        print(f"{name:<22} {without:6} disk reads, with filters {with_filter:5}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

fn hash64(text: &str) -> u64 {
    let mut h: u64 = 0xCBF29CE484222325;
    for byte in text.bytes() {
        h = (h ^ u64::from(byte)).wrapping_mul(0x100000001B3);
    }
    h = (h ^ h >> 32).wrapping_mul(0xD6E8FEB86659FD93);
    h ^ h >> 32
}

/// A file on a slow disk, with a Bloom filter for its keys in memory.
struct Table {
    rows: HashMap<String, String>, // imagine this part on the disk
    reads: usize,
    bits: Vec<bool>, // a byte for each bit, to keep it short
}

fn places(key: &str, bits: usize) -> impl Iterator<Item = usize> {
    let h = hash64(key);
    (0..7).map(move |i| ((h % (1 << 32) + i * (h >> 32 | 1)) % bits as u64) as usize)
}

impl Table {
    fn new(rows: HashMap<String, String>) -> Self {
        let mut bits = vec![false; 10 * rows.len()];
        for place in rows.keys().flat_map(|key| places(key, 10 * rows.len())) {
            bits[place] = true;
        }
        Table {
            rows,
            reads: 0,
            bits,
        }
    }

    fn get(&mut self, key: &str, use_filter: bool) -> Option<&String> {
        if use_filter && !places(key, self.bits.len()).all(|place| self.bits[place]) {
            return None; // certainly not here: leave the disk alone
        }
        self.reads += 1;
        self.rows.get(key)
    }
}

fn disk_reads(tables: &mut [Table], keys: std::ops::Range<usize>, use_filter: bool) -> usize {
    tables.iter_mut().for_each(|table| table.reads = 0);
    for key in keys.map(|i| format!("user {i}")) {
        // newest first, and stop at the first that has it
        tables
            .iter_mut()
            .any(|table| table.get(&key, use_filter).is_some());
    }
    tables.iter().map(|table| table.reads).sum()
}

fn main() {
    // user 0 is in table 0, user 1 in table 1, ..., user 20 in table 0 again
    let row = |i| (format!("user {i}"), format!("row {i}"));
    let table = |t| Table::new((t..20_000).step_by(20).map(row).collect());
    let mut tables: Vec<Table> = (0..20).map(table).collect();
    for (name, keys) in [
        ("1,000 users who exist", 0..1_000),
        ("1,000 who do not", 20_000..21_000),
    ] {
        let without = disk_reads(&mut tables, keys.clone(), false);
        let with_filter = disk_reads(&mut tables, keys, true);
        println!("{name:<22} {without:6} disk reads, with filters {with_filter:5}");
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func hash64(text string) uint64 {
	h := uint64(0xCBF29CE484222325)
	for _, b := range []byte(text) {
		h = (h ^ uint64(b)) * 0x100000001B3
	}
	h = (h ^ h>>32) * 0xD6E8FEB86659FD93
	return h ^ h>>32
}

// Table is a file on a slow disk, with a Bloom filter for its keys in memory.
type Table struct {
	rows  map[string]string // imagine this part on the disk
	reads int
	bits  []bool // a byte for each bit, to keep it short
}

func NewTable(rows map[string]string) *Table {
	t := &Table{rows: rows, bits: make([]bool, 10*len(rows))}
	for key := range rows {
		for _, place := range t.places(key) {
			t.bits[place] = true
		}
	}
	return t
}

func (t *Table) places(key string) (out [7]uint64) {
	h := hash64(key)
	for i := range out {
		out[i] = (h%(1<<32) + uint64(i)*(h>>32|1)) % uint64(len(t.bits))
	}
	return out
}

func (t *Table) Get(key string, useFilter bool) (row string, ok bool) {
	if useFilter {
		for _, place := range t.places(key) {
			if !t.bits[place] {
				return "", false // certainly not here: leave the disk alone
			}
		}
	}
	t.reads++
	row, ok = t.rows[key]
	return row, ok
}

func diskReads(tables []*Table, first int, useFilter bool) (total int) {
	for _, table := range tables {
		table.reads = 0
	}
	for i := range 1_000 {
		for _, table := range tables { // newest first
			if _, ok := table.Get(fmt.Sprintf("user %d", first+i), useFilter); ok {
				break
			}
		}
	}
	for _, table := range tables {
		total += table.reads
	}
	return total
}

func main() {
	// user 0 is in table 0, user 1 in table 1, ..., user 20 in table 0 again
	tables := make([]*Table, 20)
	for t := range tables {
		rows := map[string]string{}
		for i := t; i < 20_000; i += 20 {
			rows[fmt.Sprintf("user %d", i)] = fmt.Sprintf("row %d", i)
		}
		tables[t] = NewTable(rows)
	}
	for _, c := range []struct {
		name  string
		first int
	}{{"1,000 users who exist", 0}, {"1,000 who do not", 20_000}} {
		without, with := diskReads(tables, c.first, false), diskReads(tables, c.first, true)
		fmt.Printf("%-22s %6d disk reads, with filters %5d\n", c.name, without, with)
	}
}
```

</div>
</div>
{% endraw %}

```text
1,000 users who exist   10500 disk reads, with filters  1075
1,000 who do not        20000 disk reads, with filters   151
```

For rows that do not exist, 20,000 slow reads have become 151. A false alarm costs one wasted read, and the answer is right in any case. This is the most common use of Bloom filters by far: see [LSM Tree](/data-structures/storage/lsm-tree/).

## Where it is used

- **Databases.** RocksDB, Cassandra, HBase and many others keep a filter for each file on disk, as above. PostgreSQL offers it as a kind of index.
- **Web browsers.** Early versions of Chrome kept its list of dangerous sites this way. Newer ones use a different compact structure with the same bargain.
- **Content delivery networks.** Akamai found that about three quarters of the files requested were asked for only once. They store a file only at its *second* request, and a Bloom filter remembers the first.
- **Joins between two databases.** One side sends a filter of its keys, and the other side only sends rows that might match.
- **Compressed genomes.** Is this short piece of DNA anywhere in the sample? There are billions of pieces, and a few mistakes are fine.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Most of the answers will be "no".
- A "no" saves something slow: a disk read, a network request.
- A false alarm costs little, or something else checks it.
- You know roughly how many items there will be.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- A false alarm does real harm, with nothing behind it to check.
- Most answers will be "yes".
- Items are removed often.
- The whole set fits comfortably in memory. Use a hash set.

</div>
</div>

## Drawbacks

- **Sometimes wrong**, by design.
- **Nothing can be removed**, and it cannot grow.
- **It wears out silently.** Count what you add, and build a new one when it is full.
- **Each hash is a jump in memory.** A large filter costs up to `k` slow memory accesses per "maybe". Fast versions keep all bits of an item inside one 64-byte block.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Items must be removed | Cuckoo filter, or counters in place of bits | A cuckoo filter keeps a short fingerprint of each item, and that can be deleted. |
| The set never changes | Xor filter or ribbon filter | About a fifth to a quarter smaller. RocksDB offers ribbon filters. |
| No mistakes allowed | [Hash table](/data-structures/hashing/hash-table/) | Stores the items themselves. |
| Members are small whole numbers | [Bitset](/data-structures/hashing/bitset/) | One bit each, exact. |
| *How many different* items were there? | HyperLogLog | 12 KB for any number of items, within about one percent. |
| *How often* was this item seen? | Count-min sketch | The same idea with counters in place of bits. It may count too high, but never too low. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "is it in there?", and "not enough memory for all of them" | Give up a little certainty for a lot of room. |
| "asking takes long, and the answer is nearly always no" | Something small in front catches most of the questions. |
| "now and then, a mistake does no harm" | That is the permission you need. |

**Change one sentence.** "Never show a customer the same advertisement twice." If the filter is wrong, somebody misses an advertisement, and nobody minds. "Never send a customer the same *bill* twice." If the filter is wrong, a bill is never sent at all. Here you need an exact set.

**The question that decides.** What happens when it says "yes" by mistake? If you do not know, do not use one.

## Check yourself

<details class="check">
<summary>A filter says "maybe" for a word. What do you know?</summary>
<p>Only that all its bits are on. It was added, or others have switched on those bits.</p>
</details>

<details class="check">
<summary>You OR two filters of the same size with the same hashes. What do you get? What about AND?</summary>
<p>OR gives exactly the filter of both sets together. AND gives a filter that says maybe for everything in both sets, but it can have more false alarms than one that was built from the common items directly.</p>
</details>

<details class="check">
<summary>99 percent of your questions are about items that are in the set. Is a filter in front of the database worth it?</summary>
<p>No. For members it always says maybe, so you go to the database anyway. It could save at most the remaining one percent.</p>
</details>

<details class="check">
<summary>Why is it best when half of the bits are on?</summary>
<p>A bit tells you most when it is equally likely to be on or off. If almost all are off, you are wasting memory. If almost all are on, a 1 means nothing.</p>
</details>

<details class="check">
<summary>A sign-up form uses a filter to say at once "this name is taken". What happens on a false alarm, and is that acceptable?</summary>
<p>One free name in a hundred is refused, and its owner picks another one. Nobody gets a name that is taken. For most sites that is fine. If not, check the database whenever the filter says maybe.</p>
</details>

## Practice

The expected results are in brackets. Where a result is measured, yours will be close to it, and not exactly the same.

1. **Size it.** 50 million items, one false alarm in a thousand. How many megabytes and how many hashes? (About 94 MB and 10 hashes)
2. **Counting filter.** Replace each bit with a small counter so that items can be removed. What happens when a counter overflows? (Add anna, ben and cara, and remove ben. Then ben is out, and the other two are still in.)
3. **How many are in there?** Estimate the number of items from the number of bits that are on. (With 50,000 bits, 7 hashes and 5,000 items, the estimate is less than 2 percent off.)
4. **One that grows.** Start a new, larger filter when the old one is full. How do you ask? What happens to the false alarms? (Begin with room for 1,000 at 1 percent, and put in 10,000. No member is denied, and the false alarms stay below 2 percent.)
5. **Blocks.** Put all bits of an item into one 64-byte block. Measure the false alarms, and in Rust or Go the speed as well. (Python is too slow to show a difference.) (With 10 bits per item and 7 hashes, 0.8 percent become about 1.1.)
6. **Common customers.** Two shops want to know roughly how many customers they share, without showing each other their lists. What can they do, and what does it still give away? (Shops with 3,000 and 2,000 customers, 500 of them in both: the estimate is between 450 and 550.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Use the three rules of Step 4. One in a hundred costs 10 bits, and 5 more make it ten times better. So 15 bits each, which is 94 MB, and 0.7 × 15 gives 10 hashes. (The exact formula, <code>-math.log(0.001) / 0.48</code>, says 14.4 bits and 90 MB.)</p>
<p><strong>2.</strong> Four bits per counter are almost always enough. If one reaches 15, leave it there for good and never lower it. That costs a false alarm at worst. But only remove what you know you have added. An item that merely got a "maybe" stands on bits that belong to others, and removing it makes the filter deny real members.</p>
<p><strong>3.</strong> Every time a hash switches on one of the <code>m</code> bits, the share of bits that are off is multiplied by <code>1 - 1 / m</code>, on average. After <code>n</code> items with <code>k</code> hashes that has happened <code>n × k</code> times. How often must you multiply to get down to the share you see? That question is a logarithm: <code>n = math.log(off / m) / math.log(1 - 1 / m) / k</code>, where <code>off</code> is the number of bits that are off. Test it with a filter whose size you know.</p>
<p><strong>4.</strong> Ask all of them. The false alarms add up, so give each new filter a stricter rate than the one before.</p>
<p><strong>5.</strong> Use a part of the hash to pick the block and the rest to pick bits inside it. Some blocks get more items than others, so false alarms rise a little.</p>
<p><strong>6.</strong> Each builds a filter with the same settings. Estimate the size of each, and of the two ORed together, with exercise 3. Customers of both shops are counted twice in <code>A + B</code> and once in the two together, so the difference is the number they share. But whoever has a filter can test any address against it, so it is not secret.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
import math


class CountingFilter(BloomFilter):  # 2. one byte per counter keeps it simple
    def __init__(self, bits: int, hashes: int) -> None:
        super().__init__(bits, hashes)
        self.data = bytearray(bits)

    def add(self, item: str) -> None:
        for place in self.places(item):
            if self.data[place] < 15:
                self.data[place] += 1

    # only for items that were really added
    def remove(self, item: str) -> None:
        for place in self.places(item):
            if self.data[place] < 15:  # a full counter has lost count: leave it
                self.data[place] -= 1

    def might_contain(self, item: str) -> bool:
        return all(self.data[place] for place in self.places(item))


def estimate(f: BloomFilter) -> float:  # 3. how often was "off" made rarer?
    off = f.bits - sum(byte.bit_count() for byte in f.data)
    return math.log(off / f.bits) / math.log(1 - 1 / f.bits) / f.hashes


class GrowingFilter:  # 4. each new one is twice as large, and twice as strict
    def __init__(self, room: int, bits_per_item: int = 10) -> None:
        self.room, self.bits_per_item = room, bits_per_item
        self.filters: list[BloomFilter] = []
        self.left = 0

    def add(self, item: str) -> None:
        if self.left == 0:
            bits = self.room * self.bits_per_item
            hashes = round(0.7 * self.bits_per_item)
            self.filters.append(BloomFilter(bits, hashes))
            self.left, self.room = self.room, 2 * self.room
            # 5 more are ten times better, 2 more 2.5 times
            self.bits_per_item += 2
        self.filters[-1].add(item)
        self.left -= 1

    def might_contain(self, item: str) -> bool:
        return any(f.might_contain(item) for f in self.filters)


class BlockFilter(BloomFilter):  # 5. 512 bits lie side by side in memory
    def places(self, item: str) -> list[int]:
        h = hash64(item)
        block = h % (self.bits // 512)
        h = hash64(item + "?")  # fresh bits for the places inside
        first, step = h % 2**32, h >> 32 | 1
        inside = [(first + i * step) % 512 for i in range(self.hashes)]
        return [512 * block + place for place in inside]


def alarms(f, items: int) -> float:
    for i in range(items):
        f.add(f"member {i}")
    assert all(f.might_contain(f"member {i}") for i in range(items))
    return sum(f.might_contain(f"stranger {i}") for i in range(20_000)) / 20_000


def shop(customers: range) -> BloomFilter:
    f = BloomFilter(50_000, 7)
    for number in customers:
        f.add(f"customer {number}")
    return f


def shared(a: BloomFilter, b: BloomFilter) -> float:  # 6. A + B - together
    together = BloomFilter(a.bits, a.hashes)
    together.data = bytearray(x | y for x, y in zip(a.data, b.data))
    return estimate(a) + estimate(b) - estimate(together)


if __name__ == "__main__":
    # 1.
    print(50_000_000 * 15 / 8 / 1_000_000, "MB", round(0.7 * 15), "hashes")
    names = CountingFilter(1000, 7)
    for name in ("anna", "ben", "cara"):
        names.add(name)
    names.remove("ben")
    print([names.might_contain(name) for name in ("anna", "ben", "cara")])
    print("estimate:", round(estimate(shop(range(5000)))))
    growing = GrowingFilter(1000)
    print("growing:", alarms(growing, 10_000), len(growing.filters), "filters")
    for kind in (BloomFilter, BlockFilter):
        print(kind.__name__, alarms(kind(512 * 400, 7), 512 * 40))
    print("shared:", round(shared(shop(range(3000)), shop(range(2500, 4500)))))
```

In exercise 4, you must ask all the filters, because you do not know into which one an item went. A stranger can be taken for a member by each of them. With 1 percent, 0.4, 0.16 and so on, all of these together stay below 2 percent, however many filters there are. With 1 percent each, ten filters would have nearly 10.

In exercise 6, the shops exchange filters and not names. But a shop that suspects somebody to be a customer of the other one can simply ask the filter. If this matters, a Bloom filter is the wrong tool.

</details>
