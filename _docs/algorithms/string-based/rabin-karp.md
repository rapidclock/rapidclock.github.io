---
title: Rabin-Karp
description: Give every window of a text a number, and compute the next number from the last one in a single step. Good for searching, and even better for finding what two texts have in common, and for backing up only what has changed.
level: Intermediate
time: 40 min
prereqs:
  - /data-structures/hashing/hash-table/
  - /algorithms/lists/sliding-window/
next:
  - /algorithms/string-based/aho-corasick/
  - /algorithms/string-based/distance-metrics/
---

## The problem

Two students hand in essays, and you suspect that one has copied from the other. Is there a passage of 50 letters or more that is in both?

You could take every piece of 50 letters from the first essay, and look for it in the second. With two texts of 10,000 letters, that is 10,000 searches. It works, but it is not pretty. And if you have a thousand essays to compare with each other, it is hopeless.

It would be nice to use a [hash table](/data-structures/hashing/hash-table/): put in all pieces of the first text, and look up all pieces of the second. But there is a snag. To hash a piece of 50 letters, you have to read 50 letters. For 10,000 pieces, that is 500,000 letters, although the text only has 10,000. **Neighbouring pieces have 49 letters in common, and we read them again each time.**

Michael Rabin and Richard Karp found the way around this in 1987. Their idea is a hash value that can be **carried on**: from one piece to the next in one step, however long the pieces are.

## Building the idea

### Step 1: A window is a number

Take digits first, because it is easiest to see there. The text is `2359023141526739921`, and we look at windows of five digits. Each window simply *is* a number:

```text
    2 3 5 9 0 2 3 1 4 1 5 ...
    └───────┘                23590
      └───────┘              35902
        └───────┘            59023
```

### Step 2: From one to the next in one step

How do you get from 23590 to 35902 without reading five digits?

1. Take away the front digit: 23590 − **2** · 10000 = 3590
2. Move everything one place to the left: 3590 · 10 = 35900
3. Add the new digit: 35900 + **2** = 35902

That is always three operations, whether the window has 5 digits or 5,000.

Letters work just the same. For a computer, a byte is a digit between 0 and 255. So calculate with 256 in place of 10.

### Step 3: Keep the numbers small

A window with 50 letters is then a number with 120 digits. Calculating with that would be slow again.

So keep only the **remainder** of a division by a fixed number `q`. The nice thing about remainders is that you can take them at every step along the way, and the final result is the same. With `q = 13`:

```text
    23590 → remainder 8
    take away 2 · 10000:   10000 has remainder 3,   8 − 2 · 3 = 2
    move and add:          2 · 10 + 2 = 22,         remainder 9
    check:                 35902 = 13 · 2761 + 9    ✓
```

### Step 4: Equal numbers mean "perhaps"

There are many more windows than remainders, so different windows can have the same one. We look for `31415`, with remainder 7. There are two windows with remainder 7: `31415` itself, and `67399`. The second one is a false alarm.

So **an equal number is only a hint**. Compare the letters to be sure. But different numbers are a proof: if the remainders differ, then so do the windows.

With `q = 13`, one window in 13 is a false alarm. With a `q` of about a billion, it is one in a billion. So take a large one, and in practice every comparison is a hit.

### Step 5: Why not simply add up the letters?

That would also be easy to carry on: subtract the old letter, add the new one. But a sum does not know the **order**. `stop`, `tops`, `pots` and `spot` all have the same sum. In real text, that happens constantly. Multiplying before adding gives each place a weight of its own.

## What people get wrong

- **"The hash is equal, so the text is equal."** Without the comparison, the program is wrong once in a while, and nobody will ever be able to repeat it.
- **"Subtracting is easy with remainders."** `8 − 3 · 5` is less than zero. In Python, `%` still gives the right remainder. In Rust and Go it does not. Add `q` before you take the remainder.
- **"It is a method for finding one word."** Your library is quicker at that. This one shines with *many* words or *unknown* passages.
- **"Any `q` will do."** A power of two is terrible: with 256 as the base, only the last letters would count. Take a large prime number.
- **"Nobody will attack this."** If strangers know your base and your `q`, they can build texts in which everything is a false alarm. Choose the base at random when the program starts.

## Try it yourself

{% include viz.html type="rabin-karp" %}

1. Run the digits. At each window, calculate the three operations along with it. At window 12, the numbers agree and the digits do not.
2. Set the **Modulus q** to 101. The false alarm is gone.
3. Choose **Letters, base 256, mod q** and set `q` to 7. How many false alarms are there now?
4. Choose **Weak: sum of letter codes**. Now you see Step 5.

## Operations and their cost

The text has `n` letters, and the word has `m`.

| | Time | Memory |
| --- | --- | --- |
| Number of the first window | `O(m)` | One number |
| Each further window | 3 operations | |
| Search for one word | `O(n + m)`, if there are few false alarms | One number |
| Search for `w` words of the same length | `O(n + w · m)` | `w` numbers |
| Worst case | `O(n · m)` | |

The worst case does not need an attacker. If you look for `aaa` in `aaaa…`, every window is a real hit, and is compared in full.

## Build it by hand

### Build 1: The numbers of all windows

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
BASE, Q = 256, 1_000_000_007


def windows(items: bytes | list[int], length: int, base: int = BASE, q: int = Q) -> list[int]:
    """The number of each window of this length, from left to right."""
    if length > len(items):
        return []
    number = 0
    for item in items[:length]:
        number = (number * base + item) % q
    first = pow(base, length - 1, q)  # what the first item of a window is worth
    numbers = [number]
    for out, new in zip(items, items[length:]):
        number = ((number - out * first) * base + new) % q
        numbers.append(number)
    return numbers
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const BASE: u64 = 256;
const Q: u64 = 1_000_000_007;

/// The number of each window of this length, from left to right.
fn windows(items: &[u8], length: usize, base: u64, q: u64) -> Vec<u64> {
    if length > items.len() {
        return Vec::new();
    }
    let (mut number, mut first) = (0, 1);
    for (i, &item) in items[..length].iter().enumerate() {
        number = (number * base + item as u64) % q;
        if i > 0 {
            first = first * base % q; // what the first item of a window is worth
        }
    }
    let mut numbers = vec![number];
    for (&out, &new) in items.iter().zip(&items[length..]) {
        let rest = number + q - out as u64 * first % q; // + q: never below zero
        number = (rest * base + new as u64) % q;
        numbers.push(number);
    }
    numbers
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
const base, q = 256, 1_000_000_007

// windows gives the number of each window of this length, from left to right.
func windows(items []byte, length, base, q int) (numbers []int) {
	if length > len(items) {
		return nil
	}
	number, first := 0, 1
	for i, item := range items[:length] {
		number = (number*base + int(item)) % q
		if i > 0 {
			first = first * base % q // what the first item of a window is worth
		}
	}
	numbers = append(numbers, number)
	for i, next := range items[length:] {
		rest := number + q - int(items[i])*first%q // + q: never below zero
		number = (rest*base + int(next)) % q
		numbers = append(numbers, number)
	}
	return numbers
}
```

</div>
</div>

`first` is what the front item is worth: the base multiplied with itself, as often as there are places behind it. (In Python, `pow` with a third number keeps only the remainder at each step. That is much quicker than calculating the huge number first.) In Rust and Go, look for the comment about zero.

This version collects all numbers in a list, because that is easier to use. For a very long text, hand them out one by one.

### Build 2: Find one word

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def find_all(text: bytes, word: bytes) -> list[int]:
    wanted = windows(word, len(word))[0]
    return [
        start
        for start, number in enumerate(windows(text, len(word)))
        if number == wanted and text[start : start + len(word)] == word
    ]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn find_all(text: &[u8], word: &[u8]) -> Vec<usize> {
    let wanted = windows(word, word.len(), BASE, Q)[0];
    let numbers = windows(text, word.len(), BASE, Q).into_iter().enumerate();
    numbers
        .filter(|&(start, number)| number == wanted && text[start..].starts_with(word))
        .map(|(start, _)| start)
        .collect()
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func findAll(text, word []byte) (found []int) {
	wanted := windows(word, len(word), base, q)[0]
	for start, number := range windows(text, len(word), base, q) {
		if number == wanted && bytes.HasPrefix(text[start:], word) {
			found = append(found, start)
		}
	}
	return found
}
```

</div>
</div>

The numbers are compared first. Only if they are equal, the letters are.

### Build 3: Find many words

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def find_any(text: bytes, words: list[bytes]) -> list[tuple[int, bytes]]:
    """Many words, all of the same length."""
    length = len(words[0])
    by_number: dict[int, list[bytes]] = {}
    for word in words:
        by_number.setdefault(windows(word, length)[0], []).append(word)
    found = []
    for start, number in enumerate(windows(text, length)):
        for word in by_number.get(number, []):
            if text[start : start + length] == word:
                found.append((start, word))
    return found
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Many words, all of the same length.
fn find_any<'a>(text: &[u8], words: &[&'a str]) -> Vec<(usize, &'a str)> {
    let length = words[0].len();
    let mut by_number: HashMap<u64, Vec<&str>> = HashMap::new();
    for word in words {
        let number = windows(word.as_bytes(), length, BASE, Q)[0];
        by_number.entry(number).or_default().push(word);
    }
    let mut found = Vec::new();
    for (start, number) in windows(text, length, BASE, Q).iter().enumerate() {
        for word in by_number.get(number).into_iter().flatten() {
            if text[start..].starts_with(word.as_bytes()) {
                found.push((start, *word));
            }
        }
    }
    found
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Match struct {
	start int
	word  string
}

// findAny looks for many words, all of the same length.
func findAny(text string, words ...string) (found []Match) {
	length := len(words[0])
	byNumber := map[int][]string{}
	for _, word := range words {
		number := windows([]byte(word), length, base, q)[0]
		byNumber[number] = append(byNumber[number], word)
	}
	for start, number := range windows([]byte(text), length, base, q) {
		for _, word := range byNumber[number] {
			if strings.HasPrefix(text[start:], word) {
				found = append(found, Match{start, word})
			}
		}
	}
	return found
}
```

</div>
</div>

The hash table leads from the number to the words that have it. One lookup per window is enough, **whether there are three words or ten thousand**. They only have to be of the same length.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
digits = [int(digit) for digit in "2359023141526739921"]
print("remainders:", *windows(digits, 5, base=10, q=13))
print("31415 gives", windows([3, 1, 4, 1, 5], 5, base=10, q=13)[0])

print("abra at:", *find_all(b"abracadabra", b"abra"))
for start, word in find_any(b"the quick brown fox", [b"quic", b"brow", b"blue", b"n fo"]):
    print(start, word.decode())

x, text = 1, bytearray()
for _ in range(20_000):
    x = x * 48271 % 2147483647
    text.append(b"ab"[x // 1024 % 2])
for word in (b"a", b"abab", b"aabaa", b"abbabaab"):
    simple = [i for i in range(len(text)) if text.startswith(word, i)]
    assert find_all(bytes(text), word) == simple
print("right for 4 words in 20000 random letters")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let show = |list: Vec<String>| list.join(" ");
let digits: Vec<u8> = "2359023141526739921".bytes().map(|b| b - b'0').collect();
let numbers = windows(&digits, 5, 10, 13);
println!(
    "remainders: {}",
    show(numbers.iter().map(u64::to_string).collect())
);
println!("31415 gives {}", windows(&[3, 1, 4, 1, 5], 5, 10, 13)[0]);

let found = find_all(b"abracadabra", b"abra");
println!(
    "abra at: {}",
    show(found.iter().map(usize::to_string).collect())
);
for (start, word) in find_any(b"the quick brown fox", &["quic", "brow", "blue", "n fo"]) {
    println!("{start} {word}");
}

let (mut x, mut text) = (1u64, Vec::new());
for _ in 0..20_000 {
    x = x * 48271 % 2147483647;
    text.push(b"ab"[(x / 1024 % 2) as usize]);
}
for word in ["a", "abab", "aabaa", "abbabaab"] {
    let word = word.as_bytes();
    let simple: Vec<_> = (0..text.len())
        .filter(|&i| text[i..].starts_with(word))
        .collect();
    assert_eq!(find_all(&text, word), simple);
}
println!("right for 4 words in 20000 random letters");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
digits := []byte("2359023141526739921")
for i := range digits {
	digits[i] -= '0'
}
fmt.Println("remainders:", show(windows(digits, 5, 10, 13)))
fmt.Println("31415 gives", windows([]byte{3, 1, 4, 1, 5}, 5, 10, 13)[0])

fmt.Println("abra at:", show(findAll([]byte("abracadabra"), []byte("abra"))))
for _, m := range findAny("the quick brown fox", "quic", "brow", "blue", "n fo") {
	fmt.Println(m.start, m.word)
}

x := 1
var text []byte
for range 20_000 {
	x = x * 48271 % 2147483647
	text = append(text, "ab"[x/1024%2])
}
for _, word := range []string{"a", "abab", "aabaa", "abbabaab"} {
	var simple []int
	for i := range text {
		if bytes.HasPrefix(text[i:], []byte(word)) {
			simple = append(simple, i)
		}
	}
	if !slices.Equal(findAll(text, []byte(word)), simple) {
		panic("they differ")
	}
}
fmt.Println("right for 4 words in 20000 random letters")
```

</div>
</div>

```text
remainders: 8 9 3 11 0 1 7 8 4 5 10 11 7 9 11
31415 gives 7
abra at: 0 7
4 quic
10 brow
14 n fo
right for 4 words in 20000 random letters
```

The first line has two sevens, just as Step 4 said. The first one is at position 6, where `31415` begins, and the second one is the false alarm.

**Break it on purpose.**

**Break 1: trust the number.** In `find_all`, leave out the comparison of the letters, and set `Q` to 7.

```text
abra at: 0 3 4 5 7
```

Three of these places are not `abra`. With 13 in place of 7, there happens to be no false alarm in this word, and everything looks right. With the large `q`, you would never notice in testing. It would happen some day, to one user.

**Break 2: choose 256 as `q`.** Leave out the comparison here, too. (With it, the result would still be right, but nearly every second letter would be compared for nothing.)

```text
abra at: 0 2 4 7
```

Now every window that ends with `a` has the same number. 256 divided by 256 leaves nothing, so only the last letter counts.

**Break 3: forget to add `q`** in Rust or Go. In Go, the remainder of a number below zero is below zero too, and hits are lost. In Rust, with numbers that cannot be negative, the program stops with `attempt to subtract with overflow`. In a release build, it does not even stop, and goes on with nonsense.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
BASE, Q = 256, 1_000_000_007


def windows(items: bytes | list[int], length: int, base: int = BASE, q: int = Q) -> list[int]:
    """The number of each window of this length, from left to right."""
    if length > len(items):
        return []
    number = 0
    for item in items[:length]:
        number = (number * base + item) % q
    first = pow(base, length - 1, q)  # what the first item of a window is worth
    numbers = [number]
    for out, new in zip(items, items[length:]):
        number = ((number - out * first) * base + new) % q
        numbers.append(number)
    return numbers


def find_all(text: bytes, word: bytes) -> list[int]:
    wanted = windows(word, len(word))[0]
    return [
        start
        for start, number in enumerate(windows(text, len(word)))
        if number == wanted and text[start : start + len(word)] == word
    ]


def find_any(text: bytes, words: list[bytes]) -> list[tuple[int, bytes]]:
    """Many words, all of the same length."""
    length = len(words[0])
    by_number: dict[int, list[bytes]] = {}
    for word in words:
        by_number.setdefault(windows(word, length)[0], []).append(word)
    found = []
    for start, number in enumerate(windows(text, length)):
        for word in by_number.get(number, []):
            if text[start : start + length] == word:
                found.append((start, word))
    return found


if __name__ == "__main__":
    digits = [int(digit) for digit in "2359023141526739921"]
    print("remainders:", *windows(digits, 5, base=10, q=13))
    print("31415 gives", windows([3, 1, 4, 1, 5], 5, base=10, q=13)[0])

    print("abra at:", *find_all(b"abracadabra", b"abra"))
    for start, word in find_any(b"the quick brown fox", [b"quic", b"brow", b"blue", b"n fo"]):
        print(start, word.decode())

    x, text = 1, bytearray()
    for _ in range(20_000):
        x = x * 48271 % 2147483647
        text.append(b"ab"[x // 1024 % 2])
    for word in (b"a", b"abab", b"aabaa", b"abbabaab"):
        simple = [i for i in range(len(text)) if text.startswith(word, i)]
        assert find_all(bytes(text), word) == simple
    print("right for 4 words in 20000 random letters")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

const BASE: u64 = 256;
const Q: u64 = 1_000_000_007;

/// The number of each window of this length, from left to right.
fn windows(items: &[u8], length: usize, base: u64, q: u64) -> Vec<u64> {
    if length > items.len() {
        return Vec::new();
    }
    let (mut number, mut first) = (0, 1);
    for (i, &item) in items[..length].iter().enumerate() {
        number = (number * base + item as u64) % q;
        if i > 0 {
            first = first * base % q; // what the first item of a window is worth
        }
    }
    let mut numbers = vec![number];
    for (&out, &new) in items.iter().zip(&items[length..]) {
        let rest = number + q - out as u64 * first % q; // + q: never below zero
        number = (rest * base + new as u64) % q;
        numbers.push(number);
    }
    numbers
}

fn find_all(text: &[u8], word: &[u8]) -> Vec<usize> {
    let wanted = windows(word, word.len(), BASE, Q)[0];
    let numbers = windows(text, word.len(), BASE, Q).into_iter().enumerate();
    numbers
        .filter(|&(start, number)| number == wanted && text[start..].starts_with(word))
        .map(|(start, _)| start)
        .collect()
}

/// Many words, all of the same length.
fn find_any<'a>(text: &[u8], words: &[&'a str]) -> Vec<(usize, &'a str)> {
    let length = words[0].len();
    let mut by_number: HashMap<u64, Vec<&str>> = HashMap::new();
    for word in words {
        let number = windows(word.as_bytes(), length, BASE, Q)[0];
        by_number.entry(number).or_default().push(word);
    }
    let mut found = Vec::new();
    for (start, number) in windows(text, length, BASE, Q).iter().enumerate() {
        for word in by_number.get(number).into_iter().flatten() {
            if text[start..].starts_with(word.as_bytes()) {
                found.push((start, *word));
            }
        }
    }
    found
}

fn main() {
    let show = |list: Vec<String>| list.join(" ");
    let digits: Vec<u8> = "2359023141526739921".bytes().map(|b| b - b'0').collect();
    let numbers = windows(&digits, 5, 10, 13);
    println!(
        "remainders: {}",
        show(numbers.iter().map(u64::to_string).collect())
    );
    println!("31415 gives {}", windows(&[3, 1, 4, 1, 5], 5, 10, 13)[0]);

    let found = find_all(b"abracadabra", b"abra");
    println!(
        "abra at: {}",
        show(found.iter().map(usize::to_string).collect())
    );
    for (start, word) in find_any(b"the quick brown fox", &["quic", "brow", "blue", "n fo"]) {
        println!("{start} {word}");
    }

    let (mut x, mut text) = (1u64, Vec::new());
    for _ in 0..20_000 {
        x = x * 48271 % 2147483647;
        text.push(b"ab"[(x / 1024 % 2) as usize]);
    }
    for word in ["a", "abab", "aabaa", "abbabaab"] {
        let word = word.as_bytes();
        let simple: Vec<_> = (0..text.len())
            .filter(|&i| text[i..].starts_with(word))
            .collect();
        assert_eq!(find_all(&text, word), simple);
    }
    println!("right for 4 words in 20000 random letters");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"bytes"
	"fmt"
	"slices"
	"strings"
)

const base, q = 256, 1_000_000_007

// windows gives the number of each window of this length, from left to right.
func windows(items []byte, length, base, q int) (numbers []int) {
	if length > len(items) {
		return nil
	}
	number, first := 0, 1
	for i, item := range items[:length] {
		number = (number*base + int(item)) % q
		if i > 0 {
			first = first * base % q // what the first item of a window is worth
		}
	}
	numbers = append(numbers, number)
	for i, next := range items[length:] {
		rest := number + q - int(items[i])*first%q // + q: never below zero
		number = (rest*base + int(next)) % q
		numbers = append(numbers, number)
	}
	return numbers
}

func findAll(text, word []byte) (found []int) {
	wanted := windows(word, len(word), base, q)[0]
	for start, number := range windows(text, len(word), base, q) {
		if number == wanted && bytes.HasPrefix(text[start:], word) {
			found = append(found, start)
		}
	}
	return found
}

type Match struct {
	start int
	word  string
}

// findAny looks for many words, all of the same length.
func findAny(text string, words ...string) (found []Match) {
	length := len(words[0])
	byNumber := map[int][]string{}
	for _, word := range words {
		number := windows([]byte(word), length, base, q)[0]
		byNumber[number] = append(byNumber[number], word)
	}
	for start, number := range windows([]byte(text), length, base, q) {
		for _, word := range byNumber[number] {
			if strings.HasPrefix(text[start:], word) {
				found = append(found, Match{start, word})
			}
		}
	}
	return found
}

func main() {
	show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
	digits := []byte("2359023141526739921")
	for i := range digits {
		digits[i] -= '0'
	}
	fmt.Println("remainders:", show(windows(digits, 5, 10, 13)))
	fmt.Println("31415 gives", windows([]byte{3, 1, 4, 1, 5}, 5, 10, 13)[0])

	fmt.Println("abra at:", show(findAll([]byte("abracadabra"), []byte("abra"))))
	for _, m := range findAny("the quick brown fox", "quic", "brow", "blue", "n fo") {
		fmt.Println(m.start, m.word)
	}

	x := 1
	var text []byte
	for range 20_000 {
		x = x * 48271 % 2147483647
		text = append(text, "ab"[x/1024%2])
	}
	for _, word := range []string{"a", "abab", "aabaa", "abbabaab"} {
		var simple []int
		for i := range text {
			if bytes.HasPrefix(text[i:], []byte(word)) {
				simple = append(simple, i)
			}
		}
		if !slices.Equal(findAll(text, []byte(word)), simple) {
			panic("they differ")
		}
	}
	fmt.Println("right for 4 words in 20000 random letters")
}
```

</div>
</div>

## In your standard library

| | |
| --- | --- |
| Go | `hash/maphash` for hashing whole pieces. The search functions in `strings` and `bytes` use Rabin-Karp internally for some lengths. |
| Python, Rust | Nothing that can be carried on. |

Carrying a hash on is a matter of a few lines, as you see. For serious use there are faster ones, such as *Buzhash* and *Gear*, which shift and combine bits instead of multiplying.

## Put it to work

### The longest passage in common

*Find the longest passage that occurs in both texts.*

For a **given** length it is easy: put all windows of the first text into a hash table, and look up all windows of the second.

But which length? Look at it this way. If there is a common passage of 90 letters, there is also one of 89, and of 50. And if there is none of 91, there is none of 100. So use a [binary search](/algorithms/searching/binary-search/) on the length: try the middle, and then continue in the right half.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
BASE, Q = 256, 1_000_000_007

ESSAY = """Whales are mammals, not fish. A blue whale can weigh as much as thirty
elephants, and its heart is about the size of a small car. They breathe air."""
WEBSITE = """Facts about the sea! A blue whale can weigh as much as thirty
elephants, and its heart is about the size of a golf cart. Sharks are fish."""


def windows(items: bytes, length: int) -> list[int]:
    number = 0
    for item in items[:length]:
        number = (number * BASE + item) % Q
    first, numbers = pow(BASE, length - 1, Q), [number]
    for out, new in zip(items, items[length:]):
        number = ((number - out * first) * BASE + new) % Q
        numbers.append(number)
    return numbers


def shared(a: bytes, b: bytes, length: int) -> bytes | None:
    """A passage of this length that is in both, if there is one."""
    places: dict[int, list[int]] = {}
    for start, number in enumerate(windows(a, length)):
        places.setdefault(number, []).append(start)
    for start, number in enumerate(windows(b, length)):
        piece = b[start : start + length]
        if any(a[other : other + length] == piece for other in places.get(number, [])):
            return piece
    return None


def longest_shared(a: bytes, b: bytes) -> tuple[bytes, int]:
    best, tries = b"", 0
    low, high = 0, min(len(a), len(b))  # low works, and above high nothing does
    while low < high:
        middle, tries = (low + high + 1) // 2, tries + 1
        if piece := shared(a, b, middle):
            low, best = middle, piece
        else:
            high = middle - 1
    return best, tries


if __name__ == "__main__":
    passage, tries = longest_shared(ESSAY.encode(), WEBSITE.encode())
    print(f"{len(passage)} letters, found with {tries} tries:")
    print(passage.decode())
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

const BASE: u64 = 256;
const Q: u64 = 1_000_000_007;

const ESSAY: &str = "Whales are mammals, not fish. A blue whale can weigh as much as thirty
elephants, and its heart is about the size of a small car. They breathe air.";
const WEBSITE: &str = "Facts about the sea! A blue whale can weigh as much as thirty
elephants, and its heart is about the size of a golf cart. Sharks are fish.";

fn windows(items: &[u8], length: usize) -> Vec<u64> {
    let add = |number, item: &u8| (number * BASE + *item as u64) % Q;
    let mut number = items[..length].iter().fold(0, add);
    let first = (1..length).fold(1, |power, _| power * BASE % Q);
    let mut numbers = vec![number];
    for (&out, new) in items.iter().zip(&items[length..]) {
        number = add(number + Q - out as u64 * first % Q, new);
        numbers.push(number);
    }
    numbers
}

/// A passage of this length that is in both, if there is one.
fn shared<'a>(a: &'a [u8], b: &[u8], length: usize) -> Option<&'a [u8]> {
    let mut places: HashMap<u64, Vec<usize>> = HashMap::new();
    for (start, number) in windows(a, length).into_iter().enumerate() {
        places.entry(number).or_default().push(start);
    }
    for (start, number) in windows(b, length).iter().enumerate() {
        for &other in places.get(number).into_iter().flatten() {
            if a[other..other + length] == b[start..start + length] {
                return Some(&a[other..other + length]);
            }
        }
    }
    None
}

fn longest_shared<'a>(a: &'a [u8], b: &[u8]) -> (&'a [u8], u32) {
    let (mut best, mut tries) = (&a[..0], 0);
    let (mut low, mut high) = (0, a.len().min(b.len())); // low works, and above high nothing does
    while low < high {
        let middle = (low + high).div_ceil(2);
        tries += 1;
        match shared(a, b, middle) {
            Some(piece) => (low, best) = (middle, piece),
            None => high = middle - 1,
        }
    }
    (best, tries)
}

fn main() {
    let (passage, tries) = longest_shared(ESSAY.as_bytes(), WEBSITE.as_bytes());
    println!("{} letters, found with {tries} tries:", passage.len());
    println!("{}", String::from_utf8_lossy(passage));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

const base, q = 256, 1_000_000_007

const essay = `Whales are mammals, not fish. A blue whale can weigh as much as thirty
elephants, and its heart is about the size of a small car. They breathe air.`
const website = `Facts about the sea! A blue whale can weigh as much as thirty
elephants, and its heart is about the size of a golf cart. Sharks are fish.`

func windows(items string, length int) (numbers []int) {
	number, first := 0, 1
	for i := range length {
		number = (number*base + int(items[i])) % q
		if i > 0 {
			first = first * base % q
		}
	}
	numbers = append(numbers, number)
	for i := length; i < len(items); i++ {
		rest := number + q - int(items[i-length])*first%q
		number = (rest*base + int(items[i])) % q
		numbers = append(numbers, number)
	}
	return numbers
}

// shared gives a passage of this length that is in both, if there is one.
func shared(a, b string, length int) (string, bool) {
	places := map[int][]int{}
	for start, number := range windows(a, length) {
		places[number] = append(places[number], start)
	}
	for start, number := range windows(b, length) {
		for _, other := range places[number] {
			if a[other:other+length] == b[start:start+length] {
				return b[start : start+length], true
			}
		}
	}
	return "", false
}

func longestShared(a, b string) (best string, tries int) {
	low, high := 0, min(len(a), len(b)) // low works, and above high nothing does
	for low < high {
		middle := (low + high + 1) / 2
		tries++
		if piece, ok := shared(a, b, middle); ok {
			low, best = middle, piece
		} else {
			high = middle - 1
		}
	}
	return best, tries
}

func main() {
	passage, tries := longestShared(essay, website)
	fmt.Printf("%d letters, found with %d tries:\n", len(passage), tries)
	fmt.Println(passage)
}
```

</div>
</div>

```text
90 letters, found with 7 tries:
 A blue whale can weigh as much as thirty
elephants, and its heart is about the size of a 
```

Seven tries, for texts of about 150 letters. For texts with a million letters, it would be 20. Each try costs one pass through both.

### Back up only what has changed

*Every night, a large file is copied to a server. Usually only a few lines have changed. How do you avoid sending everything again?*

The obvious idea is to cut the file into blocks of 256 bytes, and to send only blocks that the server does not know yet. But if someone inserts one line **at the front**, everything moves along. Every block has a different content, and everything is sent again.

The solution is beautiful: **do not cut at fixed places. Let the content decide.** Carry the number of the last 16 bytes along, and cut wherever it can be divided by 256. That happens every 256 bytes on average. And it depends only on those 16 bytes, not on where they are in the file. If everything moves along, the cuts move with it.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
BASE, Q = 256, 1_000_000_007
WINDOW, AVERAGE = 16, 256


def cut_by_length(data: bytes) -> list[bytes]:
    return [data[start : start + AVERAGE] for start in range(0, len(data), AVERAGE)]


def cut_by_content(data: bytes) -> list[bytes]:
    """Cut wherever the last 16 bytes have a number that can be divided by 256."""
    first = pow(BASE, WINDOW - 1, Q)
    pieces, start, number = [], 0, 0
    for i, byte in enumerate(data):
        if i >= WINDOW:
            number -= data[i - WINDOW] * first
        number = (number * BASE + byte) % Q
        if i + 1 >= WINDOW and number % AVERAGE == 0:
            pieces.append(data[start : i + 1])
            start = i + 1
    return pieces + [data[start:]]


def new_pieces(old: list[bytes], new: list[bytes]) -> str:
    known = set(old)
    return f"{len(new)} pieces, {sum(piece not in known for piece in new)} of them new"


if __name__ == "__main__":
    x, yesterday = 1, bytearray()
    for _ in range(100_000):
        x = x * 48271 % 2147483647
        yesterday.append(x // 1024 % 26 + 97)
    today = b"one more line\n" + yesterday  # everything has moved along by 14 bytes
    yesterday = bytes(yesterday)
    print("by length: ", new_pieces(cut_by_length(yesterday), cut_by_length(today)))
    print("by content:", new_pieces(cut_by_content(yesterday), cut_by_content(today)))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashSet;

const BASE: u64 = 256;
const Q: u64 = 1_000_000_007;
const WINDOW: usize = 16;
const AVERAGE: usize = 256;

fn cut_by_length(data: &[u8]) -> Vec<&[u8]> {
    data.chunks(AVERAGE).collect()
}

/// Cut wherever the last 16 bytes have a number that can be divided by 256.
fn cut_by_content(data: &[u8]) -> Vec<&[u8]> {
    let first = (1..WINDOW).fold(1, |power, _| power * BASE % Q);
    let (mut pieces, mut start, mut number) = (Vec::new(), 0, 0);
    for (i, &byte) in data.iter().enumerate() {
        if i >= WINDOW {
            number += Q - data[i - WINDOW] as u64 * first % Q;
        }
        number = (number * BASE + byte as u64) % Q;
        if i + 1 >= WINDOW && number % AVERAGE as u64 == 0 {
            pieces.push(&data[start..=i]);
            start = i + 1;
        }
    }
    pieces.push(&data[start..]);
    pieces
}

fn new_pieces(old: Vec<&[u8]>, new: Vec<&[u8]>) -> String {
    let known: HashSet<&[u8]> = old.into_iter().collect();
    let fresh = new.iter().filter(|piece| !known.contains(*piece)).count();
    format!("{} pieces, {fresh} of them new", new.len())
}

fn main() {
    let (mut x, mut yesterday) = (1u64, Vec::new());
    for _ in 0..100_000 {
        x = x * 48271 % 2147483647;
        yesterday.push((x / 1024 % 26) as u8 + b'a');
    }
    let mut today = b"one more line\n".to_vec(); // everything has moved along by 14 bytes
    today.extend(&yesterday);
    println!(
        "by length:  {}",
        new_pieces(cut_by_length(&yesterday), cut_by_length(&today))
    );
    println!(
        "by content: {}",
        new_pieces(cut_by_content(&yesterday), cut_by_content(&today))
    );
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

const base, q = 256, 1_000_000_007
const window, average = 16, 256

func cutByLength(data []byte) (pieces []string) {
	for piece := range slices.Chunk(data, average) {
		pieces = append(pieces, string(piece))
	}
	return pieces
}

// cutByContent cuts wherever the last 16 bytes have a number that can be divided by 256.
func cutByContent(data []byte) (pieces []string) {
	first := 1
	for range window - 1 {
		first = first * base % q
	}
	start, number := 0, 0
	for i, b := range data {
		if i >= window {
			number += q - int(data[i-window])*first%q
		}
		number = (number*base + int(b)) % q
		if i+1 >= window && number%average == 0 {
			pieces = append(pieces, string(data[start:i+1]))
			start = i + 1
		}
	}
	return append(pieces, string(data[start:]))
}

func newPieces(old, now []string) string {
	known, fresh := map[string]bool{}, 0
	for _, piece := range old {
		known[piece] = true
	}
	for _, piece := range now {
		if !known[piece] {
			fresh++
		}
	}
	return fmt.Sprintf("%d pieces, %d of them new", len(now), fresh)
}

func main() {
	x := 1
	var yesterday []byte
	for range 100_000 {
		x = x * 48271 % 2147483647
		yesterday = append(yesterday, byte(x/1024%26+'a'))
	}
	today := append([]byte("one more line\n"), yesterday...) // everything has moved along by 14 bytes
	fmt.Println("by length: ", newPieces(cutByLength(yesterday), cutByLength(today)))
	fmt.Println("by content:", newPieces(cutByContent(yesterday), cutByContent(today)))
}
```

</div>
</div>

```text
by length:  391 pieces, 391 of them new
by content: 387 pieces, 2 of them new
```

One line was inserted at the front. With fixed blocks, all 391 pieces are new. With cuts by content, only two are: the one with the new line, and a stray one at the start. All the others are recognised.

This is how backup programs such as `restic` and `borg` store a hundred versions of a file in little more than the space of one.

## Where it is used

- **Backups and file sharing**, with cuts by content as above.
- **`rsync`** finds matching blocks in a file that has moved along, with a number that can be carried on.
- **Finding copies**: in essays, and in program code.
- **Biology**: comparing genomes by all their pieces of, say, 21 letters.
- **Pictures**: the same works in two dimensions, to find a small picture in a large one.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Many words of the same length.
- You do not know what you are looking for, only how long it is: repetitions, copies, common passages.
- Cutting data so that small changes stay small.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- One word in one text. The library.
- Words of many different lengths. [Aho-Corasick](/algorithms/string-based/aho-corasick/).
- You need a guarantee for the worst case, with input from strangers. [KMP](/algorithms/string-based/kmp/), or Aho-Corasick.
- Small differences are allowed. One other letter gives a completely different number.

</div>
</div>

## Drawbacks

- **It only finds exact copies.** Whoever changes every tenth word is not caught with windows of 50 letters. Use shorter windows, and count how many agree.
- **Division is slow** for a processor, compared with adding.
- **The guarantee is only "nearly always".** You have to choose `q` and the base with care.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| One word | Your library | Compares many bytes at once. |
| Many words, all lengths | [Aho-Corasick](/algorithms/string-based/aho-corasick/) | No false alarms, no fixed length. |
| Many different questions about one text | A suffix array | Finds repetitions of every length, but is much harder to build. |
| Whole files compared | An ordinary hash, such as SHA-256 | Nothing has to be carried on. |
| Similar, but not equal | [Edit distance](/algorithms/string-based/distance-metrics/) | Counts the differences. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "something occurs twice", and nobody says what | You only know how long it is. |
| "10,000 codes with 12 letters each" | One number for each window, and one look in a hash table. |
| "only a small part of the file has changed" | Cut where the content says so, and compare the pieces. |

**Change one sentence.** "Does *this* sentence occur in the book?" Your library. "Is there *any* passage of 50 letters that occurs in both books?" Nobody can tell you what to look for, and that is Rabin-Karp.

**The question that decides.** Do I know *what* I am looking for, or only *how long* it is?

**You have met this before.** "Is it a turned copy?" was an exercise on [KMP](/algorithms/string-based/kmp/) as well. For a single word, both are right, and your library is shorter than either of them.

## Check yourself

<details class="check">
<summary>The window 35902 is followed by a 3. Which number comes next?</summary>
<p>(35902 − 3 · 10000) · 10 + 3 = 59023.</p>
</details>

<details class="check">
<summary>Two windows have different remainders. Can they still be equal?</summary>
<p>No. The same letters always give the same number. Only the other direction is uncertain.</p>
</details>

<details class="check">
<summary>You look for 1,000 words with 8 letters each, in a text of a million letters. How many lookups are that?</summary>
<p>About a million, one for each window. A search per word would be a thousand passes.</p>
</details>

<details class="check">
<summary>Why does cutting by content find its way again after an insertion?</summary>
<p>A cut depends only on the 16 bytes before it. As soon as 16 bytes after the insertion have gone by, the same bytes give the same cuts as before.</p>
</details>

<details class="check">
<summary>What happens if you cut by content and the file consists only of zeros?</summary>
<p>All windows are equal. So either there is a cut after every byte, or none at all. Real programs therefore set a smallest and a largest length for a piece.</p>
</details>

## Practice

The expected results are in brackets.

1. **Repeated genes.** Find all pieces of 10 letters that occur more than once in a string of `A`, `C`, `G` and `T`. (In `ACGTACGTTAGGACGTACGTTACC`, there is one: `ACGTACGTTA`.)
2. **The longest repetition** within a single text. (In “she sells sea shells by the sea”: “ells ”, with the space. In `banana`: `ana`. The two places may overlap.)
3. **Is it a turned copy?** Is `cdeab` a rotation of `abcde`? And `cdeba`? (Yes. No)
4. **Palindromes.** Find all windows of 5 letters that read the same in both directions, with a second number for each window, read from right to left. (In `madamlevelradar`, they begin at 0, 5 and 10.)
5. **Smallest and largest.** Change `cut_by_content` so that no piece is shorter than 64 or longer than 1,024 bytes. (With the data from the worked problem: 311 pieces, and only 1 of them is new.)
6. **Find a small picture** in a large one, both as tables of numbers. (In the rows `1 2 3 4`, `5 6 7 8` and `9 1 6 7`, the picture `6 7` above `1 6` begins in row 1, column 1. Counting begins at 0.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> A set for "seen once", and a set for "seen twice". With four letters you can use base 4 and no remainder at all: 10 letters fit into 20 bits.</p>
<p><strong>2.</strong> Like the common passage, with a binary search on the length, but with only one text.</p>
<p><strong>3.</strong> Look for it in <code>abcdeabcde</code>.</p>
<p><strong>4.</strong> Work out the numbers of the text, and separately those of the reversed text. The window that begins at <code>start</code> is found in the reversed list at the same distance from the end.</p>
<p><strong>5.</strong> Do not check for a cut before 64, and always cut at 1,024.</p>
<p><strong>6.</strong> First a number for each row window, and then carry on a number over these numbers, column by column.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def repeated(gene: str, length: int = 10) -> list[str]:  # 1. base 4, exactly
    digits = ["ACGT".index(letter) for letter in gene]
    seen, twice = set(), {}
    for start, number in enumerate(windows(digits, length, 4, 4**length)):
        if number in seen:  # no two pieces share a number, so nothing to check
            twice[number] = gene[start : start + length]
        seen.add(number)
    return list(twice.values())


def longest_repetition(text: str) -> str:  # 2. try a length, and halve
    data = text.encode()

    def twice(length: int) -> bytes | None:
        places: dict[int, list[int]] = {}
        for start, number in enumerate(windows(data, length)):
            piece = data[start : start + length]
            for other in places.setdefault(number, []):
                if data[other : other + length] == piece:
                    return piece
            places[number].append(start)
        return None

    best, low, high = b"", 0, len(data) - 1
    while low < high:
        middle = (low + high + 1) // 2
        if piece := twice(middle):
            low, best = middle, piece
        else:
            high = middle - 1
    return best.decode()


def turned(a: str, b: str) -> bool:  # 3. twice in a row, it is in there
    return len(a) == len(b) and bool(find_all((b + b).encode(), a.encode()))


def palindromes(text: str, length: int) -> list[int]:  # 4.
    def same(piece: str) -> bool:
        return piece == piece[::-1]

    forwards = windows(text.encode(), length)
    backwards = windows(text[::-1].encode(), length)[::-1]
    return [
        start
        for start, (a, b) in enumerate(zip(forwards, backwards))
        if a == b and same(text[start : start + length])
    ]


def find_picture(large: list[list[int]], small: list[list[int]]):  # 6.
    height, width = len(small), len(small[0])

    def numbers(picture: list[list[int]]) -> list[list[int]]:
        rows = [windows(row, width) for row in picture]  # along each row
        columns = [list(column) for column in zip(*rows)]
        return [windows(column, height, 257) for column in columns]  # and down

    wanted = numbers(small)[0][0]
    return [
        (y, x)
        for x, column in enumerate(numbers(large))
        for y, number in enumerate(column)
        if number == wanted
        and [row[x : x + width] for row in large[y : y + height]] == small
    ]


if __name__ == "__main__":
    print(repeated("ACGTACGTTAGGACGTACGTTACC"))
    for text in ("she sells sea shells by the sea", "banana"):
        print(repr(longest_repetition(text)), end=" ")
    print()
    print(turned("cdeab", "abcde"), turned("cdeba", "abcde"))
    print(palindromes("madamlevelradar", 5))
    large = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 1, 6, 7]]
    print(find_picture(large, [[6, 7], [1, 6]]))
```

This goes below the program from [Back up only what has changed](#back-up-only-what-has-changed), in place of its last part.

```python
# Goes below the program from "Back up only what has changed".
SMALLEST, LARGEST = 64, 1024


def cut_between(data: bytes) -> list[bytes]:  # 5.
    first = pow(BASE, WINDOW - 1, Q)
    pieces, start, number = [], 0, 0
    for i, byte in enumerate(data):
        if i >= WINDOW:
            number -= data[i - WINDOW] * first
        number = (number * BASE + byte) % Q
        length = i + 1 - start
        if length < SMALLEST:
            continue  # the number is carried on, but nothing is cut here
        if number % AVERAGE == 0 or length == LARGEST:
            pieces.append(data[start : i + 1])
            start = i + 1
    return pieces + [data[start:]]


if __name__ == "__main__":
    x, yesterday = 1, bytearray()
    for _ in range(100_000):
        x = x * 48271 % 2147483647
        yesterday.append(x // 1024 % 26 + 97)
    today = b"one more line\n" + yesterday
    old, new = cut_between(bytes(yesterday)), cut_between(today)
    print(new_pieces(old, new))
    print(min(map(len, new[:-1])), max(map(len, new)))
```

In exercise 1, `4 ** 10` is larger than every number a window can have. So nothing is ever cut off by the remainder, and equal numbers mean equal pieces.

In exercise 2, why may one halve? If a piece of 20 letters occurs twice, then its first 19 letters do as well. So all lengths up to the answer work, and none above it.

</details>
