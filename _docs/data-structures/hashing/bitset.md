---
title: Bitset
description: A set of numbers squeezed to one bit each. Combine two sets of a million users with a few thousand instructions, and use a single number to stand for a whole group of choices.
level: Intermediate
time: 25 min
prereqs:
  - /data-structures/foundations/dynamic-array/
next:
  - /data-structures/hashing/bloom-filter/
  - /algorithms/techniques/dp-patterns/
---

## The problem

You run an app with a million users, numbered from 0. Every day you record who was active. Your colleague asks: *how many people were active on both Monday and Tuesday?*

Say 400,000 people were active on each day. With a [hash set](/data-structures/hashing/hash-table/) for each day, Python needs about 28 MB per day and 21 ms for the answer. With the structure on this page it is 0.13 MB per day and **0.016 ms**. That is 200 times smaller and 1,300 times faster, and the answer is just as exact.

How little do you need to remember about one user on one day? Only yes or no. So the question is: **what if we store precisely that, and nothing else?**

## Building the idea

On Monday the users 1, 3 and 4 were active. On Tuesday, 3 and 5.

### Step 1: A row of light switches

Imagine a long wall of light switches, one for each user. User 3 active? Switch number 3 is on.

Computer memory is made of just such switches. Each is a **bit**, which is 0 or 1. We do not store the user's number anywhere. **The position is the number.** Here are the switches 7 down to 0:

```text
position:  7 6 5 4 3 2 1 0
Monday:    0 0 0 1 1 0 1 0       users 4, 3, 1
Tuesday:   0 0 1 0 1 0 0 0       users 5, 3
```

We write position 0 on the right, as with ordinary numbers, where the smallest digit is on the right too.

A million users need a million bits, and with 8 bits to a byte that is 125,000 bytes. A hash set stores a whole number for each member, plus the empty part of the table.

### Step 2: Finding one switch

A computer cannot pick up a single bit. It works on **words** of 64 bits. So user 70 lives in some word, at some place inside it:

```text
word  = 70 / 64 = 1   (rounded down)
place = 70 % 64 = 6
```

To touch that one switch, make a helper word that has a single 1 at the right place: `1 << 6`, a 1 pushed six places to the left. It is called a **mask**. Then:

| To do | Write | Why it works |
| --- | --- | --- |
| Switch on | `word OR mask` | OR with 1 gives 1. OR with 0 changes nothing. |
| Switch off | `word AND NOT mask` | AND with 0 gives 0. AND with 1 changes nothing. |
| Look | `(word >> 6) AND 1` | Push the bit to the far right, and drop all the others. |

### Step 3: Sixty-four answers at once

Now the question from the beginning. Who was active on both days? Those whose switch is on in both rows. That is what AND does, and it does it for a whole word in one instruction:

```text
Monday:    0 0 0 1 1 0 1 0
Tuesday:   0 0 1 0 1 0 0 0
AND:       0 0 0 0 1 0 0 0       user 3
```

This is where the speed comes from. A hash set takes one member at a time and looks it up. A bitset asks about 64 users in a single step, and the next 64 are right beside them in memory. A million users are 15,625 words.

| Question | Operation |
| --- | --- |
| In both | `A AND B` |
| In at least one | `A OR B` |
| In A but not in B | `A AND NOT B` |
| In exactly one | `A XOR B` |

### Step 4: How many are on?

Counting switches one by one would give away what we gained. Processors have an instruction for it, called **population count**: how many 1s are in this word? Every language offers it. So "how many were active on both days" is an AND and a count for each word.

### Step 5: Visit only those that are on

To list the members, you could look at all 64 places in each word. If only three are on, that is a waste.

There is a neat trick. For a word `w`, the value `w AND −w` has exactly one bit on: the **lowest** one of `w`. To see why, recall how computers store −w: flip every bit, then add one. Adding one travels through the flipped zeros at the bottom and stops at the lowest 1:

```text
w:         0 0 0 1 1 0 1 0
flipped:   1 1 1 0 0 1 0 1
−w:        1 1 1 0 0 1 1 0      above the lowest 1 all is flipped, below all is 0
w AND −w:  0 0 0 0 0 0 1 0
```

Report its position, switch it off, and repeat until the word is 0. The work depends on how many bits are on, and not on how many places there are.

### Step 6: One number is one set

If there are at most 64 things, the whole set fits in a **single number**. That opens a door. A number can be a key in a hash table, an index into an array, or a loop counter. And if you count from 0 to 2ⁿ − 1, you pass through **every possible subset** of `n` things, each exactly once:

```text
0 = 000   nobody
1 = 001   first
2 = 010   second
3 = 011   first and second
…
7 = 111   everybody
```

One worked problem below rests entirely on that.

## What people get wrong

- **"A bitset is always smaller than a hash set."** It pays for every *possible* member, and not only for those that are there. Ten users with numbers up to four billion need half a gigabyte.
- **"I'll use an array of true and false, it's the same thing."** It has the same shape and is 8 times larger (a boolean takes a byte), and you cannot AND 64 of them at once.
- **"`1 << 40` is fine."** In Go, Rust, C or Java it depends on the type. A 32-bit 1 pushed 40 places is lost, gives nonsense, or stops the program. Make sure the 1 has 64 bits.
- **"`x & 1 == 1` tests the last bit in every language."** In Python, Go and Rust it does. In C and Java the `==` is worked out first, and you get something else. In doubt, use brackets.

## Try it yourself

{% include viz.html type="bitset" %}

1. Press **Combine** and check the AND row by hand.
2. Change **Operation** to "A AND NOT B". Which question about users does that answer?
3. Press **List set A**. Follow how `word` and `−word` agree on just one bit.
4. Make **Set A** `0, 11` and list it again. Two rounds, although there are twelve places.

## Operations and their cost

`U` is the largest possible number, and there are `n` members.

| Operation | Time | Why |
| --- | --- | --- |
| Add, remove, test | `O(1)` | One word. |
| Both, either, without | `O(U / 64)` | One instruction per word, often four or eight words at once. |
| Count | `O(U / 64)` | One instruction per word. |
| List the members | `O(U / 64 + n)` | Look at each word, stop at each bit that is on. |
| Memory | `U / 8` bytes | However many members there are. |

When does it beat a hash set on memory? A hash set needs very roughly 10 to 70 bytes per member, depending on the language. A bitset needs `U / 8` bytes in total. So once more than about one in a few hundred of the possible members is present, the bitset is smaller.

## Build it by hand

### Build 1: Add, remove, test

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
FULL = 2**64 - 1  # Python's numbers have no fixed size, so keep to 64 bits by hand


class BitSet:
    def __init__(self, size: int) -> None:
        self.words = [0] * ((size + 63) // 64)  # rounded up

    def add(self, i: int) -> None:
        self.words[i // 64] |= 1 << i % 64  # OR: switch this one on

    def remove(self, i: int) -> None:
        self.words[i // 64] &= ~(1 << i % 64) & FULL  # AND with all bits but this one

    def __contains__(self, i: int) -> bool:
        return self.words[i // 64] >> i % 64 & 1 == 1  # bring it to the end, look at it
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct BitSet {
    words: Vec<u64>,
}

impl BitSet {
    fn new(size: usize) -> Self {
        BitSet {
            words: vec![0; size.div_ceil(64)],
        }
    }

    fn add(&mut self, i: usize) {
        self.words[i / 64] |= 1 << (i % 64); // OR: switch this one on
    }

    fn remove(&mut self, i: usize) {
        self.words[i / 64] &= !(1 << (i % 64)); // AND with all bits but this one
    }

    fn contains(&self, i: usize) -> bool {
        self.words[i / 64] >> (i % 64) & 1 == 1 // bring it to the end, look at it
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type BitSet []uint64

func NewBitSet(size int) BitSet { return make(BitSet, (size+63)/64) } // rounded up

func (s BitSet) Add(i int)           { s[i/64] |= 1 << (i % 64) }  // OR: switch this one on
func (s BitSet) Remove(i int)        { s[i/64] &^= 1 << (i % 64) } // AND NOT: only this one off
func (s BitSet) Contains(i int) bool { return s[i/64]>>(i%64)&1 == 1 }
```

</div>
</div>

Compare each line with the table in Step 2. Python needs one extra touch. Its whole numbers have no fixed size, and flipping "all" bits gives a negative number, so we cut back to 64 bits.

### Build 2: Combine whole sets

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def both(self, other: BitSet) -> BitSet:
    out = BitSet(0)
    out.words = [a & b for a, b in zip(self.words, other.words)]
    return out

def either(self, other: BitSet) -> BitSet:
    out = BitSet(0)
    out.words = [a | b for a, b in zip(self.words, other.words)]
    return out

def without(self, other: BitSet) -> BitSet:
    out = BitSet(0)
    out.words = [a & ~b & FULL for a, b in zip(self.words, other.words)]
    return out
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn combine(&self, other: &BitSet, rule: impl Fn(u64, u64) -> u64) -> BitSet {
    let words = self
        .words
        .iter()
        .zip(&other.words)
        .map(|(&a, &b)| rule(a, b));
    BitSet {
        words: words.collect(),
    }
}

fn both(&self, other: &BitSet) -> BitSet {
    self.combine(other, |a, b| a & b)
}

fn either(&self, other: &BitSet) -> BitSet {
    self.combine(other, |a, b| a | b)
}

fn without(&self, other: &BitSet) -> BitSet {
    self.combine(other, |a, b| a & !b)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (s BitSet) combine(other BitSet, rule func(a, b uint64) uint64) BitSet {
	out := make(BitSet, len(s))
	for w := range s {
		out[w] = rule(s[w], other[w])
	}
	return out
}

func (s BitSet) Both(other BitSet) BitSet {
	return s.combine(other, func(a, b uint64) uint64 { return a & b })
}

func (s BitSet) Either(other BitSet) BitSet {
	return s.combine(other, func(a, b uint64) uint64 { return a | b })
}

func (s BitSet) Without(other BitSet) BitSet {
	return s.combine(other, func(a, b uint64) uint64 { return a &^ b })
}
```

</div>
</div>

### Build 3: Count and list

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def __len__(self) -> int:
    return sum(word.bit_count() for word in self.words)

def __iter__(self) -> Iterator[int]:
    for w, word in enumerate(self.words):
        while word:
            low = word & -word  # the lowest bit that is on, alone
            yield 64 * w + low.bit_length() - 1
            word ^= low  # switch it off, and look for the next
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn len(&self) -> u32 {
    self.words.iter().map(|word| word.count_ones()).sum()
}

fn members(&self) -> Vec<usize> {
    let mut out = Vec::new();
    for (w, &word) in self.words.iter().enumerate() {
        let mut word = word;
        while word != 0 {
            out.push(64 * w + word.trailing_zeros() as usize);
            word &= word - 1; // switch the lowest bit off, and look for the next
        }
    }
    out
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (s BitSet) Len() int {
	count := 0
	for _, word := range s {
		count += bits.OnesCount64(word)
	}
	return count
}

func (s BitSet) Members() []int {
	var out []int
	for w, word := range s {
		for ; word != 0; word &= word - 1 { // switch the lowest bit off each time
			out = append(out, 64*w+bits.TrailingZeros64(word))
		}
	}
	return out
}
```

</div>
</div>

Rust and Go use `word &= word - 1` to switch the lowest bit off. It is the same trick from the other side: taking one away flips the lowest 1 and everything below it, and the AND clears them.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
monday, tuesday = BitSet(100), BitSet(100)
for user in [1, 3, 4, 70, 99]:
    monday.add(user)
for user in [3, 5, 70]:
    tuesday.add(user)
print("monday, bits 7 to 0: ", f"{monday.words[0]:08b}")
print("tuesday, bits 7 to 0:", f"{tuesday.words[0]:08b}")
print("both days:   ", *monday.both(tuesday))
print("either day:  ", *monday.either(tuesday))
print("only monday: ", *monday.without(tuesday))
monday.remove(4)
print("without 4:   ", *monday, " count", len(monday))
print("is 3 there?  ", "yes" if 3 in monday else "no")
print("is 4 there?  ", "yes" if 4 in monday else "no")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let (mut monday, mut tuesday) = (BitSet::new(100), BitSet::new(100));
for user in [1, 3, 4, 70, 99] {
    monday.add(user);
}
for user in [3, 5, 70] {
    tuesday.add(user);
}
println!("monday, bits 7 to 0:  {:08b}", monday.words[0]);
println!("tuesday, bits 7 to 0: {:08b}", tuesday.words[0]);
println!("both days:    {}", show(&monday.both(&tuesday)));
println!("either day:   {}", show(&monday.either(&tuesday)));
println!("only monday:  {}", show(&monday.without(&tuesday)));
monday.remove(4);
println!("without 4:    {}  count {}", show(&monday), monday.len());
println!(
    "is 3 there?   {}",
    if monday.contains(3) { "yes" } else { "no" }
);
println!(
    "is 4 there?   {}",
    if monday.contains(4) { "yes" } else { "no" }
);
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
monday, tuesday := NewBitSet(100), NewBitSet(100)
for _, user := range []int{1, 3, 4, 70, 99} {
	monday.Add(user)
}
for _, user := range []int{3, 5, 70} {
	tuesday.Add(user)
}
fmt.Printf("monday, bits 7 to 0:  %08b\n", monday[0])
fmt.Printf("tuesday, bits 7 to 0: %08b\n", tuesday[0])
fmt.Println("both days:   ", show(monday.Both(tuesday)))
fmt.Println("either day:  ", show(monday.Either(tuesday)))
fmt.Println("only monday: ", show(monday.Without(tuesday)))
monday.Remove(4)
fmt.Println("without 4:   ", show(monday), " count", monday.Len())
yes := map[bool]string{true: "yes", false: "no"}
fmt.Println("is 3 there?  ", yes[monday.Contains(3)])
fmt.Println("is 4 there?  ", yes[monday.Contains(4)])
```

</div>
</div>

```text
monday, bits 7 to 0:  00011010
tuesday, bits 7 to 0: 00101000
both days:    3 70
either day:   1 3 4 5 70 99
only monday:  1 4 99
without 4:    1 3 70 99  count 4
is 3 there?   yes
is 4 there?   no
```

User 70 and user 99 live in the second word, so these tests also check that the word is chosen correctly.

**Break it on purpose.**

**Break 1: use XOR in `remove`.** It looks clever: XOR turns a 1 into a 0. Remove user 4, and then remove them again.

```text
without 4:    1 3 4 70 99  count 5
```

XOR *toggles*. The second removal switches user 4 back on. Always ask what an operation does when it is done twice.

**Break 2: forget to round up.** Make the array `size // 64` words long.

```text
IndexError: list index out of range
```

100 users need two words, and this gives one. It would work for sizes 64, 128 and every other multiple, which are just the sizes people like to test.

**Break 3: use the wrong remainder.** Put every user at place `i % 63`.

```text
monday, bits 7 to 0:  00011010
tuesday, bits 7 to 0: 00101000
both days:    3 71
either day:   1 3 4 5 71 100
only monday:  1 4 100
```

Small numbers are still right, and 70 has turned into 71 and 99 into 100. An error like this passes every test with numbers below 63.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from collections.abc import Iterator

FULL = 2**64 - 1  # Python's numbers have no fixed size, so keep to 64 bits by hand


class BitSet:
    def __init__(self, size: int) -> None:
        self.words = [0] * ((size + 63) // 64)  # rounded up

    def add(self, i: int) -> None:
        self.words[i // 64] |= 1 << i % 64  # OR: switch this one on

    def remove(self, i: int) -> None:
        self.words[i // 64] &= ~(1 << i % 64) & FULL  # AND with all bits but this one

    def __contains__(self, i: int) -> bool:
        return self.words[i // 64] >> i % 64 & 1 == 1  # bring it to the end, look at it

    def both(self, other: BitSet) -> BitSet:
        out = BitSet(0)
        out.words = [a & b for a, b in zip(self.words, other.words)]
        return out

    def either(self, other: BitSet) -> BitSet:
        out = BitSet(0)
        out.words = [a | b for a, b in zip(self.words, other.words)]
        return out

    def without(self, other: BitSet) -> BitSet:
        out = BitSet(0)
        out.words = [a & ~b & FULL for a, b in zip(self.words, other.words)]
        return out

    def __len__(self) -> int:
        return sum(word.bit_count() for word in self.words)

    def __iter__(self) -> Iterator[int]:
        for w, word in enumerate(self.words):
            while word:
                low = word & -word  # the lowest bit that is on, alone
                yield 64 * w + low.bit_length() - 1
                word ^= low  # switch it off, and look for the next


if __name__ == "__main__":
    monday, tuesday = BitSet(100), BitSet(100)
    for user in [1, 3, 4, 70, 99]:
        monday.add(user)
    for user in [3, 5, 70]:
        tuesday.add(user)
    print("monday, bits 7 to 0: ", f"{monday.words[0]:08b}")
    print("tuesday, bits 7 to 0:", f"{tuesday.words[0]:08b}")
    print("both days:   ", *monday.both(tuesday))
    print("either day:  ", *monday.either(tuesday))
    print("only monday: ", *monday.without(tuesday))
    monday.remove(4)
    print("without 4:   ", *monday, " count", len(monday))
    print("is 3 there?  ", "yes" if 3 in monday else "no")
    print("is 4 there?  ", "yes" if 4 in monday else "no")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct BitSet {
    words: Vec<u64>,
}

impl BitSet {
    fn new(size: usize) -> Self {
        BitSet {
            words: vec![0; size.div_ceil(64)],
        }
    }

    fn add(&mut self, i: usize) {
        self.words[i / 64] |= 1 << (i % 64); // OR: switch this one on
    }

    fn remove(&mut self, i: usize) {
        self.words[i / 64] &= !(1 << (i % 64)); // AND with all bits but this one
    }

    fn contains(&self, i: usize) -> bool {
        self.words[i / 64] >> (i % 64) & 1 == 1 // bring it to the end, look at it
    }

    fn combine(&self, other: &BitSet, rule: impl Fn(u64, u64) -> u64) -> BitSet {
        let words = self
            .words
            .iter()
            .zip(&other.words)
            .map(|(&a, &b)| rule(a, b));
        BitSet {
            words: words.collect(),
        }
    }

    fn both(&self, other: &BitSet) -> BitSet {
        self.combine(other, |a, b| a & b)
    }

    fn either(&self, other: &BitSet) -> BitSet {
        self.combine(other, |a, b| a | b)
    }

    fn without(&self, other: &BitSet) -> BitSet {
        self.combine(other, |a, b| a & !b)
    }

    fn len(&self) -> u32 {
        self.words.iter().map(|word| word.count_ones()).sum()
    }

    fn members(&self) -> Vec<usize> {
        let mut out = Vec::new();
        for (w, &word) in self.words.iter().enumerate() {
            let mut word = word;
            while word != 0 {
                out.push(64 * w + word.trailing_zeros() as usize);
                word &= word - 1; // switch the lowest bit off, and look for the next
            }
        }
        out
    }
}

fn show(set: &BitSet) -> String {
    set.members()
        .iter()
        .map(usize::to_string)
        .collect::<Vec<_>>()
        .join(" ")
}

fn main() {
    let (mut monday, mut tuesday) = (BitSet::new(100), BitSet::new(100));
    for user in [1, 3, 4, 70, 99] {
        monday.add(user);
    }
    for user in [3, 5, 70] {
        tuesday.add(user);
    }
    println!("monday, bits 7 to 0:  {:08b}", monday.words[0]);
    println!("tuesday, bits 7 to 0: {:08b}", tuesday.words[0]);
    println!("both days:    {}", show(&monday.both(&tuesday)));
    println!("either day:   {}", show(&monday.either(&tuesday)));
    println!("only monday:  {}", show(&monday.without(&tuesday)));
    monday.remove(4);
    println!("without 4:    {}  count {}", show(&monday), monday.len());
    println!(
        "is 3 there?   {}",
        if monday.contains(3) { "yes" } else { "no" }
    );
    println!(
        "is 4 there?   {}",
        if monday.contains(4) { "yes" } else { "no" }
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math/bits"
	"strings"
)

type BitSet []uint64

func NewBitSet(size int) BitSet { return make(BitSet, (size+63)/64) } // rounded up

func (s BitSet) Add(i int)           { s[i/64] |= 1 << (i % 64) }  // OR: switch this one on
func (s BitSet) Remove(i int)        { s[i/64] &^= 1 << (i % 64) } // AND NOT: only this one off
func (s BitSet) Contains(i int) bool { return s[i/64]>>(i%64)&1 == 1 }


func (s BitSet) combine(other BitSet, rule func(a, b uint64) uint64) BitSet {
	out := make(BitSet, len(s))
	for w := range s {
		out[w] = rule(s[w], other[w])
	}
	return out
}

func (s BitSet) Both(other BitSet) BitSet {
	return s.combine(other, func(a, b uint64) uint64 { return a & b })
}

func (s BitSet) Either(other BitSet) BitSet {
	return s.combine(other, func(a, b uint64) uint64 { return a | b })
}

func (s BitSet) Without(other BitSet) BitSet {
	return s.combine(other, func(a, b uint64) uint64 { return a &^ b })
}


func (s BitSet) Len() int {
	count := 0
	for _, word := range s {
		count += bits.OnesCount64(word)
	}
	return count
}

func (s BitSet) Members() []int {
	var out []int
	for w, word := range s {
		for ; word != 0; word &= word - 1 { // switch the lowest bit off each time
			out = append(out, 64*w+bits.TrailingZeros64(word))
		}
	}
	return out
}


func show(s BitSet) string { return strings.Trim(fmt.Sprint(s.Members()), "[]") }

func main() {
	monday, tuesday := NewBitSet(100), NewBitSet(100)
	for _, user := range []int{1, 3, 4, 70, 99} {
		monday.Add(user)
	}
	for _, user := range []int{3, 5, 70} {
		tuesday.Add(user)
	}
	fmt.Printf("monday, bits 7 to 0:  %08b\n", monday[0])
	fmt.Printf("tuesday, bits 7 to 0: %08b\n", tuesday[0])
	fmt.Println("both days:   ", show(monday.Both(tuesday)))
	fmt.Println("either day:  ", show(monday.Either(tuesday)))
	fmt.Println("only monday: ", show(monday.Without(tuesday)))
	monday.Remove(4)
	fmt.Println("without 4:   ", show(monday), " count", monday.Len())
	yes := map[bool]string{true: "yes", false: "no"}
	fmt.Println("is 3 there?  ", yes[monday.Contains(3)])
	fmt.Println("is 4 there?  ", yes[monday.Contains(4)])
}
```

</div>
</div>

## In your standard library

| | Python | Rust | Go |
| --- | --- | --- | --- |
| A bitset type | A plain `int` of any size | None (crates `fixedbitset`, `bitvec`) | `math/big.Int`, or your own |
| Count | `x.bit_count()` | `x.count_ones()` | `bits.OnesCount64(x)` |
| Position of the lowest 1 | `(x & -x).bit_length() - 1` | `x.trailing_zeros()` | `bits.TrailingZeros64(x)` |
| Position of the highest 1 | `x.bit_length() - 1` | `63 - x.leading_zeros()` | `bits.Len64(x) - 1` |

In Python, one huge number *is* the best bitset. `monday & tuesday` works on a number with a million bits, all at once, in compiled code. That is where the 0.016 ms at the top of the page comes from. Only do not build it with a million separate `x |= 1 << i`, since each of those copies the whole number. Set the bits in a `bytearray` and convert at the end with `int.from_bytes`.

## Put it to work

### All primes below a million

*Which numbers have no divisor but 1 and themselves?*

Rather than testing each number, cross out. Write down all numbers. Take the first one that is left, 3 say, keep it, and cross out its multiples. The next one left is prime again, since nothing smaller divides it. This is the **sieve of Eratosthenes**, more than 2,000 years old.

All it has to remember about a number is "crossed out or not". And even numbers above 2 are never prime, so only the odd ones need a bit:

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def primes_below(n: int) -> list[int]:
    crossed = bytearray(n // 16 + 1)  # one bit for each odd number
    found = [2]
    for number in range(3, n, 2):
        i = number // 2
        if crossed[i >> 3] >> (i & 7) & 1:
            continue
        found.append(number)
        for multiple in range(number * number, n, 2 * number):
            i = multiple // 2
            crossed[i >> 3] |= 1 << (i & 7)
    return found


if __name__ == "__main__":
    print(*primes_below(50))
    n = 1_000_000
    print(len(primes_below(n)), "primes below a million, in", n // 16 + 1, "bytes")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn primes_below(n: usize) -> Vec<usize> {
    let mut crossed = vec![0_u8; n / 16 + 1]; // one bit for each odd number
    let mut found = vec![2];
    for number in (3..n).step_by(2) {
        let i = number / 2;
        if crossed[i >> 3] >> (i & 7) & 1 == 1 {
            continue;
        }
        found.push(number);
        for multiple in (number * number..n).step_by(2 * number) {
            let i = multiple / 2;
            crossed[i >> 3] |= 1 << (i & 7);
        }
    }
    found
}

fn main() {
    let small: Vec<_> = primes_below(50).iter().map(usize::to_string).collect();
    println!("{}", small.join(" "));
    let n = 1_000_000;
    let count = primes_below(n).len();
    println!("{count} primes below a million, in {} bytes", n / 16 + 1);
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

func primesBelow(n int) []int {
	crossed := make([]byte, n/16+1) // one bit for each odd number
	found := []int{2}
	for number := 3; number < n; number += 2 {
		i := number / 2
		if crossed[i>>3]>>(i&7)&1 == 1 {
			continue
		}
		found = append(found, number)
		for multiple := number * number; multiple < n; multiple += 2 * number {
			i := multiple / 2
			crossed[i>>3] |= 1 << (i & 7)
		}
	}
	return found
}

func main() {
	fmt.Println(strings.Trim(fmt.Sprint(primesBelow(50)), "[]"))
	n := 1_000_000
	fmt.Println(len(primesBelow(n)), "primes below a million, in", n/16+1, "bytes")
}
```

</div>
</div>

```text
2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
78498 primes below a million, in 62501 bytes
```

A list of booleans would take 1,000,000 bytes. This takes 62,501, and that fits into the fastest part of the processor's memory. For large limits, small size means speed.

Crossing out starts at `number * number`, because any smaller multiple has a smaller factor and is crossed out already.

### The smallest team with all the skills

*You need five skills. Each person has some of them. What is the smallest group that covers everything?*

There are two sets here, and both fit in a number. A person's **skills**: five bits. A **team**: one bit for each person. Then "everything the team can do" is an OR, "do they cover it all?" is a comparison with `11111`, and "try every team" is a loop over numbers.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
SKILLS = ["web", "data", "design", "ops", "sales"]
PEOPLE = {
    "Ann": ["web", "ops"],
    "Bob": ["data", "design"],
    "Cat": ["web", "sales"],
    "Dan": ["ops", "sales", "design"],
    "Eve": ["data", "web"],
}


def smallest_team() -> list[str]:
    names = list(PEOPLE)
    can = [sum(1 << SKILLS.index(s) for s in PEOPLE[name]) for name in names]
    everything = (1 << len(SKILLS)) - 1  # 11111
    best = (1 << len(names)) - 1  # everybody
    for team in range(1 << len(names)):  # every number is one possible team
        covered = 0
        for person in range(len(names)):
            if team >> person & 1:
                covered |= can[person]
        if covered == everything and team.bit_count() < best.bit_count():
            best = team
    return [name for person, name in enumerate(names) if best >> person & 1]


if __name__ == "__main__":
    print(*smallest_team())
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const SKILLS: [&str; 5] = ["web", "data", "design", "ops", "sales"];
const PEOPLE: [(&str, &[&str]); 5] = [
    ("Ann", &["web", "ops"]),
    ("Bob", &["data", "design"]),
    ("Cat", &["web", "sales"]),
    ("Dan", &["ops", "sales", "design"]),
    ("Eve", &["data", "web"]),
];

fn smallest_team() -> Vec<&'static str> {
    let bit = |skill: &&str| 1_u32 << SKILLS.iter().position(|s| s == skill).unwrap();
    let can = PEOPLE.map(|(_, skills)| skills.iter().map(bit).sum::<u32>());
    let everything = (1 << SKILLS.len()) - 1; // 11111
    let in_team = |team: u32, person: usize| team >> person & 1 == 1;
    let covered = |team: u32| {
        (0..PEOPLE.len())
            .filter(|&p| in_team(team, p))
            .fold(0, |all, p| all | can[p])
    };
    let best = (0..1_u32 << PEOPLE.len()) // every number is one possible team
        .filter(|&team| covered(team) == everything)
        .min_by_key(|team| team.count_ones())
        .unwrap();
    (0..PEOPLE.len())
        .filter(|&p| in_team(best, p))
        .map(|p| PEOPLE[p].0)
        .collect()
}

fn main() {
    println!("{}", smallest_team().join(" "));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math/bits"
	"slices"
	"strings"
)

var skills = []string{"web", "data", "design", "ops", "sales"}
var people = []struct {
	name string
	can  []string
}{
	{"Ann", []string{"web", "ops"}},
	{"Bob", []string{"data", "design"}},
	{"Cat", []string{"web", "sales"}},
	{"Dan", []string{"ops", "sales", "design"}},
	{"Eve", []string{"data", "web"}},
}

func smallestTeam() (names []string) {
	can := make([]uint, len(people))
	for p, person := range people {
		for _, skill := range person.can {
			can[p] |= 1 << slices.Index(skills, skill)
		}
	}
	everything := uint(1)<<len(skills) - 1     // 11111
	best := uint(1)<<len(people) - 1           // everybody
	for team := range uint(1) << len(people) { // every number is one possible team
		covered := uint(0)
		for p := range people {
			if team>>p&1 == 1 {
				covered |= can[p]
			}
		}
		if covered == everything && bits.OnesCount(team) < bits.OnesCount(best) {
			best = team
		}
	}
	for p, person := range people {
		if best>>p&1 == 1 {
			names = append(names, person.name)
		}
	}
	return names
}

func main() {
	fmt.Println(strings.Join(smallestTeam(), " "))
}
```

</div>
</div>

```text
Dan Eve
```

Dan and Eve cover all five. With 5 people there are 32 teams, and with 20 there are a million, still quick. With 40 there are a million million, and you need something better. This way of writing "a set of small choices" as one number is also the key to a family of dynamic programming solutions: see [Dynamic Programming Patterns](/algorithms/techniques/dp-patterns/).

## Where it is used

- **Search and analytics.** Databases such as Oracle, ClickHouse and Druid keep one bitset for each value of a column: a row of bits for "country = NL", another for "plan = pro". A filter with three conditions is two ANDs.
- **Chess programs.** A board has 64 squares, so each kind of piece is one 64-bit number. "All squares my knights attack" takes a few shifts.
- **Operating systems.** Which blocks of a disk are free? One bit for each block. The sets of signals, processors and file descriptors in Unix are bitsets too.
- **Permissions.** `chmod 755` is three groups of three bits: read, write, execute.
- **Inside other structures.** [Bloom filters](/data-structures/hashing/bloom-filter/) are bitsets with hashing. The Go and Rust hash tables find the matching slots in a group with a bit mask.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Members are whole numbers from a limited range, and a fair share of them is present.
- You combine large sets: both, either, without.
- You have up to 64 things and need fast sets of them.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Members are text, or numbers spread over a huge range.
- Only a tiny part of the range is ever used.
- You need to store more than yes or no.

</div>
</div>

## Drawbacks

- **The range decides the memory.** One member with the number four billion costs as much as four billion members.
- **It grows awkwardly.** A new largest number means a longer array, and both sides of an AND must have the same length.
- **It is easy to get wrong by one.** Shifts, remainders and brackets invite mistakes. Hide them in three small functions and never write them anywhere else.
- **Two threads can clash.** Changing user 3 rewrites the word that also holds user 4.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Few members out of a huge range | [Hash table](/data-structures/hashing/hash-table/) | Pays only for what is there. |
| Some parts of the range crowded, others empty | **Roaring bitmap** | Cuts the range into blocks of 65,536 and stores each as a short list or as a bitset, whichever is smaller. Lucene, Spark and ClickHouse use it. |
| Members are not numbers, and a rare mistake is fine | [Bloom filter](/data-structures/hashing/bloom-filter/) | Hashes the member to a few bits. |
| You need the nearest member, or a range | [Balanced tree](/data-structures/trees/red-black-tree/) | Though for small ranges a bitset can do it, a word at a time. |

## Check yourself

<details class="check">
<summary>Which word and which place hold user 200?</summary>
<p>200 / 64 = 3, so word 3 (the fourth word). 200 − 192 = 8, so place 8.</p>
</details>

<details class="check">
<summary>What is <code>w AND (w − 1)</code> when <code>w</code> is a power of two, and what is that good for?</summary>
<p>Zero, because a power of two has a single 1 and this switches it off. So <code>w != 0 and w &amp; (w − 1) == 0</code> tests for a power of two.</p>
</details>

<details class="check">
<summary>How do you find the users who were active on Monday or Tuesday, but not both?</summary>
<p><code>Monday XOR Tuesday</code>.</p>
</details>

<details class="check">
<summary>You store which of 10 million web pages contain each of 50,000 words, one bitset per word. How much memory, and why is that a bad idea?</summary>
<p>50,000 × 10,000,000 / 8 bytes = 62.5 GB. Most words are on very few pages, so nearly all bits are 0. A list of page numbers per word is far smaller for the rare words. Roaring bitmaps choose the better form for each block.</p>
</details>

<details class="check">
<summary>Why is the loop over all subsets of 40 people hopeless, although each check takes a nanosecond?</summary>
<p>2⁴⁰ is about 1.1 million million. At a nanosecond each that is 18 minutes, and with 50 people it is 13 days. Each further person doubles it.</p>
</details>

## Practice

1. **The odd one out.** Every number in a list appears twice, except one. Find it with `O(1)` memory.
2. **Missing number.** A list holds 0 to `n` with one missing. Find it without adding anything up.
3. **Count the bits** of every number from 0 to `n` in `O(n)`.
4. **Active all week.** Given seven bitsets, count the users who were active on every day, and on at least five days.
5. **Letters.** Given many words, find the two with no letter in common whose lengths multiply to the most.
6. **First free block.** Find the first 0 in a bitset with a billion bits, fast, again and again.

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> XOR everything. Pairs cancel out.</p>
<p><strong>2.</strong> XOR all numbers from 0 to <code>n</code> with all numbers in the list.</p>
<p><strong>3.</strong> The count for <code>i</code> is the count for <code>i / 2</code> plus the last bit of <code>i</code>.</p>
<p><strong>4.</strong> Every day is six ANDs. For "at least five", keep three bitsets that together form a small counter for each user, and add each day to it with XOR and AND.</p>
<p><strong>5.</strong> A word's letters are 26 bits. Two words share none if the AND is 0.</p>
<p><strong>6.</strong> Skip words that are all ones by comparing with −1. For more speed, put a second bitset on top: one bit for each word, on when that word is full. Then a third.</p>
</details>
