---
title: Bitset
description: A set of numbers squeezed to one bit each. Combine two sets of a million users with a few thousand instructions, and use a single number to stand for a whole group of choices.
level: Intermediate
time: 40 min
prereqs:
  - /data-structures/foundations/binary-numbers/
  - /data-structures/foundations/dynamic-array/
next:
  - /data-structures/hashing/bloom-filter/
  - /algorithms/dynamic-programming/subsets/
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

### Step 2: The whole row is one number

Where does a program keep such a row? In an ordinary number. The places of a [binary number](/data-structures/foundations/binary-numbers/) are worth 1, 2, 4, 8, 16, 32 and so on, counted from the right. Add up the places that hold a 1:

```text
position:     7   6   5   4   3   2   1   0
worth:      128  64  32  16   8   4   2   1
Monday:       0   0   0   1   1   0   1   0       16 + 8 + 2 = 26
Tuesday:      0   0   1   0   1   0   0   0       32 + 8     = 40
```

So all of Monday is the number 26, and all of Tuesday is the number 40. Nothing has to be converted. The computer keeps 26 as exactly this row of switches, and Python shows it to you if you ask: `bin(26)` is `0b11010`, where the `0b` only says "this is binary".

Keep both views in mind. **To you, it is a row of switches. To the program, it is one number.** Everything fast on this page comes from that.

### Step 3: Finding one switch

Now switch on user 6. You need a helper number with a single 1, at the right place. That is `1 << 6`: a 1, pushed six places to the left. Place 6 is worth 64, so the helper is the number 64. It is called a **mask**.

```text
Monday:     0 0 0 1 1 0 1 0       26
mask:       0 1 0 0 0 0 0 0       64
OR:         0 1 0 1 1 0 1 0       90   only user 6 has changed
```

There are three things you can do with one switch, and each is one line:

| To do | Write | Why it works |
| --- | --- | --- |
| Switch on | <code>row &#124; mask</code> (OR) | OR with 1 gives 1. OR with 0 changes nothing. |
| Switch off | `row & ~mask` (AND NOT) | `~` turns the mask round, so it is all 1s and a single 0. AND with 0 gives 0. AND with 1 changes nothing. |
| Look | `(row >> 6) & 1` | Push the bit to the far right, and drop all the others. |

A million users do not fit into one such number. Computers work on numbers of 64 bits, called **words**. So take a list of words. Word 0 holds the users 0 to 63, word 1 the users 64 to 127, and so on. Where is user 70?

```text
word  = 70 // 64 = 1      so many full words come before it
place = 70 %  64 = 6      and this is left over
```

User 70 is the switch at place 6 of word 1, and the mask is `1 << 6` again.

### Step 4: Sixty-four answers at once

Now the question from the beginning. Who was active on both days? Those whose switch is on in both rows. That is what AND does, and it does it for a whole word in one instruction:

```text
Monday:     0 0 0 1 1 0 1 0       26
Tuesday:    0 0 1 0 1 0 0 0       40
AND:        0 0 0 0 1 0 0 0        8      user 3
```

In a program that is `26 & 40`. The answer is 8, the row in which only switch 3 is on.

This is where the speed comes from. A hash set takes one member at a time and looks it up. A bitset asks about 64 users in a single step, and the next 64 are right beside them in memory. A million users are 15,625 words.

| Question | Operation | Written |
| --- | --- | --- |
| In both | A AND B | `A & B` |
| In at least one | A OR B | <code>A &#124; B</code> |
| In A but not in B | A AND NOT B | `A & ~B` |
| In exactly one | A XOR B | `A ^ B` |

### Step 5: How many are on?

Counting switches one by one would give away what we gained. Processors have an instruction for it, called **population count**: how many 1s are in this word? Every language offers it. In Python, `(26).bit_count()` is 3. So "how many were active on both days" is an AND and a count for each word.

### Step 6: Visit only those that are on

To list the members, you could look at all 64 places in each word. If only three are on, that is a waste. It would be nicer to jump from one 1 to the next.

Start with something you know. Take 1 away from 5000, and you get 4999. The zeros at the end have turned into nines, the 5 has become a 4, and further left nothing has happened. In binary it is the same, only that the zeros turn into ones:

```text
w:            0 0 0 1 1 0 1 0       26
w − 1:        0 0 0 1 1 0 0 1       25   the 1 is gone, with 1s behind
w AND w − 1:  0 0 0 1 1 0 0 0       24   the 1 is gone, nothing else
```

So **`w & (w - 1)` switches off the lowest 1**. What is missing now is exactly that 1: 26 − 24 = 2, which is place 1, so user 1 was there. Go on like this until the word is 0. For Monday the word goes 26, 24, 16, 0, and you meet the users 1, 3 and 4. That is three rounds for three users, however many places there are.

There is also a way to get the lowest 1 alone in a single step, **`w & -w`**. For 26 it gives 2. [Binary Numbers and Bits](/data-structures/foundations/binary-numbers/) shows why it works. Programs use whichever of the two is handier.

### Step 7: One number is one set

If there are at most 64 things, the whole set fits in a **single number**. That opens a door. A number can be a key in a hash table, an index into an array, or a loop counter. And if you count from 0 to 2ⁿ − 1, you pass through **every possible subset** of `n` things, each exactly once, because every row of `n` switches is one of these numbers:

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
- **"I'll use an array of true and false, it's the same thing."** It has the same shape and is 8 times larger, because a boolean takes a byte. (In a Python list it is 64 times larger, because every slot holds an address.) And you cannot AND 64 of them at once.
- **"`1 << 40` is fine."** In Go, Rust, C or Java it depends on the type. A 32-bit 1 pushed 40 places is lost, gives nonsense, or stops the program. Make sure the 1 has 64 bits.
- **"`x & 1 == 1` tests the last bit in every language."** In Python, Go and Rust it does. In C and Java the `==` is worked out first, and you get something else. In doubt, use brackets.

## Try it yourself

{% include viz.html type="bitset" %}

1. Press **Combine** and check the AND row by hand.
2. Change **Operation** to "A AND NOT B". Which question about users does that answer?
3. Press **List set A**. Follow how `word` and `−word` have just one 1 in common, the lowest one.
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
from __future__ import annotations

from collections.abc import Iterator


FULL = 2**64 - 1  # 64 ones. Python's numbers have no fixed size, so we keep to 64 bits by hand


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

Compare each line with the table in Step 3. In `1 << i % 64`, the remainder is worked out first, so it is the mask for the place.

Python needs one extra touch. Its whole numbers have no fixed size, so turning "all" bits round gives a negative number. `& FULL` cuts it back to 64 places. `FULL` is a row of 64 ones: one less than a 1 with 64 zeros behind it.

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

fn show(set: &BitSet) -> String {
    set.members()
        .iter()
        .map(usize::to_string)
        .collect::<Vec<_>>()
        .join(" ")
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

func show(s BitSet) string { return strings.Trim(fmt.Sprint(s.Members()), "[]") }
```

</div>
</div>

`low` is the lowest 1, alone, and it is a number: 8 for place 3. Its place is one less than the length of its row. `bit_length` gives that length: 8 is `1000`, so 4, and the place is 3.

Python uses `word & -word` here and takes the bit away with XOR. Rust and Go use the other way of Step 6, `word &= word - 1`, and ask the processor directly for the place of the lowest 1.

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

FULL = 2**64 - 1  # 64 ones. Python's numbers have no fixed size, so we keep to 64 bits by hand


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

**In Python, one huge number is the best bitset.** The class above is for understanding. Each of its words is a number object of its own, so it takes five times the memory of the table, and its loops run in Python. But a whole number in Python may have a million bits, and `monday & tuesday` works on all of them at once, in compiled code. That is where the 0.016 ms at the top of the page comes from.

Only do not build it with a million separate <code>x &#124;= 1 << i</code>, since each of those copies the whole number. Set the switches in a `bytearray`, which is a list of bytes that you can change, and turn it into a number at the end:

```python
def row_of(users: list[int], size: int) -> int:
    switches = bytearray((size + 7) // 8)  # eight users in each byte
    for user in users:
        switches[user // 8] |= 1 << user % 8
    return int.from_bytes(switches, "little")  # "little": the first byte holds the lowest places


if __name__ == "__main__":
    monday = row_of([1, 3, 4, 70, 99], 100)
    tuesday = row_of([3, 5, 70], 100)
    both = monday & tuesday
    print("active on both days:", both.bit_count())
    print("was user 70?", both >> 70 & 1 == 1)
    while both:
        low = both & -both
        print("user", low.bit_length() - 1)
        both ^= low
```

```text
active on both days: 2
was user 70? True
user 3
user 70
```

Do not forget the `"little"`. Without it, the first byte counts as the highest, and users 1, 3 and 4 turn up as 97, 99 and 100.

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
        if crossed[i >> 3] >> (i & 7) & 1:  # i >> 3 is i // 8, and i & 7 is i % 8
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

An array with one byte for every number would take 1,000,000 bytes, and a Python list of `True` and `False` eight times that. This takes 62,501, and that fits into the fastest part of the processor's memory. For large limits, small size means speed.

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

Dan and Eve cover all five. With 5 people there are 32 teams, and with 20 there are a million, still quick. With 40 there are a million million, and you need something better. This way of writing "a set of small choices" as one number is also the key to a family of dynamic programming solutions: see [Subsets](/algorithms/dynamic-programming/subsets/).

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

## How to recognise it

| You read | What it means |
| --- | --- |
| "free or taken, for each of a million seats" | One yes or no for each small number. |
| "all who have A and B, but not C" | Whole sets are combined, 64 members at once. |
| "every selection of 15 things" | Each selection is a number, from 0 to 32,767. |

**Change one sentence.** "Which seats are taken?" A bitset. "*Who* sits on each seat?" Now it is more than yes or no, and you need an array of names.

**The question that decides.** Is it only yes or no, and do the things have numbers without large gaps?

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
<summary>Why is the loop over all subsets of 60 people hopeless, although each check takes a nanosecond?</summary>
<p>2⁶⁰ is about a million million million. At a nanosecond each, that is 36 years. With 40 people it is 18 minutes, and with 50 it is 13 days. Each further person doubles it.</p>
</details>

## Practice

The expected results are in brackets.

1. **Two that are alone.** Every number in a list appears twice, except for two different ones. Find both with `O(1)` memory. (`4 1 2 7 1 2` gives 4 and 7)
2. **Missing number.** A list holds 0 to `n` with one missing. Find it without adding anything up. (`5 0 2 1 4` gives 3)
3. **Count the bits** of every number from 0 to `n` in `O(n)`, without `bit_count`. (For 8: `0 1 1 2 1 2 2 3 1`)
4. **Active all week.** Given seven bitsets, count the users who were active on every day, and on at least five days. (From Monday to Sunday: `0 1 3`, `0 1 2 3`, `0 1 2 3`, `0 3`, `0 1 3`, `0 1 2`, `0 2 3`. Every day: 1 user. At least five days: 3 users)
5. **Letters.** Given many words, find the two with no letter in common whose lengths multiply to the most. (`stone lamp bicycle forest sky train umbrella`: `sky` and `umbrella`, 24)
6. **First free block.** Find the first 0 in a bitset with a billion bits, fast, again and again. (Try it with a million bits. The first 700,000 are on, so the answer is 700,000. Free block 5, and the answer is 5. Each answer should look at only a handful of words.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> XOR everything. The pairs cancel out, and what is left is <code>a ^ b</code>. Wherever it has a 1, the two numbers differ. Take one such place, and divide the list into those with a 1 there and those with a 0. Each half has only a single one that is alone.</p>
<p><strong>2.</strong> XOR all numbers from 0 to <code>n</code> with all numbers in the list.</p>
<p><strong>3.</strong> The count for <code>i</code> is the count for <code>i / 2</code> plus the last bit of <code>i</code>.</p>
<p><strong>4.</strong> “Every day” is six ANDs. For “at least five”, keep a list of rows: <code>on[j]</code> holds everybody who was active on at least <code>j</code> days so far. <code>on[0]</code> is all users. For each new day, let <code>j</code> run backwards from the largest to 1: <code>on[j] = on[j] | (on[j-1] &amp; day)</code>. In words: you have at least <code>j</code> days if you had them before, or if you had <code>j − 1</code> and were active today.</p>
<p><strong>5.</strong> A word's letters are 26 bits. Two words share none if the AND is 0.</p>
<p><strong>6.</strong> Skip the words that are all ones, which means equal to <code>FULL</code>. In the first other word, turn the bits round, and look for the lowest 1. For more speed, put a second bitset on top: one bit for each word, on when that word is full. Then a third.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
# 1. divide them, XOR each
def two_alone(numbers: list[int]) -> tuple[int, int]:
    both = 0
    for number in numbers:
        both ^= number
    place = both & -both  # the lowest place where the two differ
    a = 0
    for number in numbers:
        if number & place:
            a ^= number
    return tuple(sorted((a, a ^ both)))


def missing(numbers: list[int]) -> int:  # 2. everybody meets a partner but one
    out = 0
    for i, number in enumerate(numbers):
        out ^= i ^ number
    return out ^ len(numbers)  # n itself is no index


def all_counts(n: int) -> list[int]:  # 3. half the number is known already
    counts = [0] * (n + 1)
    for i in range(1, n + 1):
        counts[i] = counts[i // 2] + (i & 1)
    return counts


def bitset(size: int, members: list[int]) -> BitSet:
    out = BitSet(size)
    for i in members:
        out.add(i)
    return out


def at_least(days: list[BitSet], wanted: int, size: int) -> BitSet:  # 4.
    on = [bitset(size, range(size))]  # everybody has at least 0 days
    on += [BitSet(size) for _ in range(wanted)]
    for day in days:
        for j in range(wanted, 0, -1):  # backwards, or today would count twice
            on[j] = on[j].either(on[j - 1].both(day))
    return on[wanted]


# 5. one number per word
def best_pair(words: list[str]) -> tuple[int, str, str]:
    letters = [sum(1 << ord(c) - ord("a") for c in set(word)) for word in words]
    best = (0, "", "")
    for i in range(len(words)):
        for j in range(i):
            if letters[i] & letters[j] == 0:
                size = len(words[i]) * len(words[j])
                best = max(best, (size, words[j], words[i]))
    return best


class Blocks:  # 6. each floor has one bit for each word of the floor below
    def __init__(self, size: int) -> None:
        self.floors = [BitSet(size)]
        while len(self.floors[-1].words) > 1:
            self.floors.append(BitSet(len(self.floors[-1].words)))
        self.looks = 0

    def take(self, i: int) -> None:
        for floor in self.floors:
            floor.add(i)
            i //= 64
            if floor.words[i] != FULL:
                return  # still room here, so nothing changes above

    def free(self, i: int) -> None:
        for floor in self.floors:
            floor.remove(i)  # above: the word below is not full any more
            i //= 64

    def first_free(self) -> int:  # there must be one
        self.looks, i = 0, 0
        for floor in reversed(self.floors):
            self.looks += 1
            free = ~floor.words[i] & FULL
            i = 64 * i + (free & -free).bit_length() - 1
        return i


if __name__ == "__main__":
    print(two_alone([4, 1, 2, 7, 1, 2]), missing([5, 0, 2, 1, 4]))
    print(all_counts(8))
    rows = "013 0123 0123 03 013 012 023".split()
    week = [bitset(8, [int(user) for user in row]) for row in rows]
    print(list(at_least(week, 7, 8)), list(at_least(week, 5, 8)))
    print(best_pair("stone lamp bicycle forest sky train umbrella".split()))
    disk = Blocks(1_000_000)
    for i in range(700_000):
        disk.take(i)
    print(disk.first_free(), "looks:", disk.looks, end=", ")
    disk.free(5)
    print(disk.first_free())
```

In exercise 4, “every day” is the same as “at least seven days”, so one function answers both.

In exercise 6, four floors are enough for 16 million blocks, and five for a billion. Each floor above has only a 64th of the bits of the floor below.

</details>
