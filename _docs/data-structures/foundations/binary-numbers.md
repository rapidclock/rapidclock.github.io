---
title: Binary Numbers and Bits
kind: technique
description: A number inside a computer is a row of switches. Learn to read that row, to change a single switch, and to understand the short lines of code such as "x & 7" or "1 << i" that so many programs use.
level: Beginner
time: 40 min
prereqs:
  - /data-structures/foundations/cost/
next:
  - /data-structures/foundations/dynamic-array/
  - /data-structures/hashing/bitset/
  - /data-structures/hashing/hash-table/
  - /algorithms/searching/radix-sort/
---

## The problem

A script does not start, and a colleague tells you to type `chmod 754 report.sh`. It works. But what does 754 mean?

On Linux and macOS, every file has nine switches. The owner may read it, write to it, and run it. The group may, or may not. And so may everybody else. That is three switches each, so three digits: 7 for the owner, 5 for the group, 4 for the rest. Reading counts 4, writing counts 2, running counts 1, and each digit is the sum of what is allowed.

| Digit | Sum | Letters | Allowed |
| --- | --- | --- | --- |
| 7 | 4 + 2 + 1 | `rwx` | read, write, run |
| 5 | 4 + 1 | `r-x` | read, run |
| 4 | 4 | `r--` | read |

But why 4, 2 and 1? Why not simply 3, 2 and 1? Try it. With those, a 3 could mean "read", and it could also mean "write and run". The sum would not tell you which.

With 4, 2 and 1, this never happens. Three switches can stand in eight ways, and they give eight different sums, from 0 to 7. So here is the question of this page. **What is so special about 1, 2 and 4, and which number comes next?**

The answer is the way in which a computer stores everything. It also explains lines like `x & 7`, `h >> 8` or `1 << i`, which you will meet on many pages of this site.

## Building the idea

### Step 1: Every place is worth something

What does 802 mean? Eight hundreds, no tens, and two ones. Each place is worth ten times as much as the one to its right. That is because there are ten digits: after 9, a place is full, and the next one has to take over.

Now take away eight of the digits, and keep only 0 and 1. A place is full after 1, so the next one has to take over at 2. Each place is worth only **twice** as much as the one to its right:

| Place | 3 | 2 | 1 | 0 |
| --- | --- | --- | --- | --- |
| Worth | 8 | 4 | 2 | 1 |
| Digit | 1 | 1 | 0 | 1 |

So `1101` is 8 + 4 + 1 = 13. This is a **binary number**, and each of its digits is a **bit**. Eight bits are a **byte**, and a byte can hold the numbers from 0 to 255.

Count up a few steps, and look at the last digit, and at the one before it:

```text
0   1   10   11   100   101   110   111   1000
```

Two things are worth remembering. **Places are counted from the right, and the first one is number 0.** And place `i` is worth 2ⁱ, which is one more than all the places to its right together: 8 is one more than 4 + 2 + 1. That is why two different rows can never have the same sum.

This answers the question from above. After 1, 2 and 4 comes 8.

### Step 2: From a number to its row

By hand, take the largest place that still fits. Into 13 fits an 8, and 5 are left. A 4 fits, and 1 is left. A 2 does not fit. The 1 fits. That gives `1101`.

A program does it from the other end. How do you get the last digit of 802? It is what is left over when you divide by 10. And dividing by 10 drops it, which leaves 80. In binary it is the same with 2:

| `n` | `n % 2`, the last digit | `n // 2`, the rest |
| --- | --- | --- |
| 13 | 1 | 6 |
| 6 | 0 | 3 |
| 3 | 1 | 1 |
| 1 | 1 | 0 |

Read the second column from the bottom to the top: `1101`. In Python, `bin(13)` shows you the row, and in a program you can write `0b1101` instead of 13.

### Step 3: A row of switches is a number

Now forget about counting for a moment. A row of bits is also a row of **switches**, and each one answers a question with yes or no. Read is the switch at place 2, write the one at place 1, run the one at place 0.

"Which switches are on?" and "Which number is it?" are two ways to look at the same row. So one number can hold many answers. In Rust and Go, an ordinary number has room for 64 of them, and in Python for as many as you like.

The number in which only switch `i` is on is 2ⁱ. It is written **`1 << i`**: take a 1, and push it `i` places to the left. So `1 << 0` is 1, `1 << 1` is 2, and `1 << 2` is 4. There they are, run, write and read.

### Step 4: Five tools

Each of them works on all places at once, and no place cares about its neighbours. Here with 6, which is `110`, and 3, which is `011`:

| Tool | Name | What it does at each place | Example |
| --- | --- | --- | --- |
| `a & b` | AND | 1 where both have a 1 | `110 & 011` is `010`, so 2 |
| <code>a &#124; b</code> | OR | 1 where at least one has a 1 | <code>110 &#124; 011</code> is `111`, so 7 |
| `a ^ b` | XOR | 1 where they differ | `110 ^ 011` is `101`, so 5 |
| `a << k` | shift left | pushes the row left, and zeros come in | `110 << 1` is `1100`, so 12 |
| `a >> k` | shift right | pushes the row right, and the last bits fall off | `110 >> 1` is `11`, so 3 |

There is also `~a`, which turns every bit round. Rust writes it `!a`, and Go `^a`.

With these you can work on a single switch and leave all the others alone. The trick is always the same: prepare a second row, a **mask**, that has a 1 only where you want something to happen.

| You want to | Write | Because |
| --- | --- | --- |
| ask about switch `i` | `x >> i & 1` | it is pushed to place 0, and everything else is wiped out |
| switch it on | <code>x &#124; (1 << i)</code> | OR with 1 gives 1, and OR with 0 changes nothing |
| switch it off | `x & ~(1 << i)` | AND with 0 gives 0, and AND with 1 changes nothing |
| flip it | `x ^ (1 << i)` | XOR with 1 turns a bit round, and XOR with 0 changes nothing |

You do not have to learn this table. Ask instead: *what should happen to the other switches?* Nothing. Which tool with which bit changes nothing?

XOR has one more habit that the others do not have. **Do it twice, and it is undone.** `x ^ y ^ y` is `x` again, because every bit is turned round and then turned back.

### Step 5: Pushing is dividing

Dropping the last digit of 802 divides it by 10. Dropping the last two divides by 100, and what you dropped is the remainder. In binary, each dropped place divides by 2:

```text
29 is  11 101
       ──  ───
        3    5       29 // 8 is 3, and 29 % 8 is 5
```

So `29 >> 3` is the same as `29 // 8`. And the three bits that fell off are the remainder. If you want only those, wipe out the others with a mask of three ones, `111`, which is 7:

> **`x & 7` is the same as `x % 8`.**

This is the line that you will meet most often. A hash table with 16 boxes picks one with `h & 15`, and a ring buffer with 8 places goes round with `i & 7`. People then say that they use the **low bits** of the number, those on the right. The ones on the left are the high bits.

It works because 8 is `1000`, a single 1. One less is `0111`, and those are exactly the places below it. With 10 it fails. 9 is `1001`, and that is not a row of ones. So the shortcut is only for **powers of two**, and that is the reason why so many sizes in computing are 16, 256 or 1,024.

Push and mask together cut a piece out of the middle. `x >> 8 & 255` drops eight places, and keeps the next eight.

### Step 6: Numbers below zero

How do you store −1 when there are only zeros and ones? Think of a clock. A byte has 256 rows. Count up from `11111110` to `11111111`, and once more. All eight places are full, and there is no ninth, so the row starts again at `00000000`.

On a clock, one hour before 0 is the last hour. So one step before `00000000` is `11111111`, and this row can stand for −1. The one before it, `11111110`, is −2. This way of writing is called **two's complement**, and nearly every computer uses it.

There is a quick way from a number to its negative: **turn every bit round, and add 1.**

```text
 12     00001100
~12     11110011     plus 12: eight ones, which is -1
-12     11110100     plus 12: one more, which is 0
```

Now put 12 and −12 on top of each other and use AND. Something useful happens:

> **`x & -x` keeps only the lowest 1 of `x`.**

Why? To the right of its lowest 1, `x` has only zeros. Turned round, they are ones. Adding 1 makes them tip over to 0, one after the other, up to the place of the lowest 1, which becomes 1 again. Everything further to the left stays turned round. So the two rows have a single 1 in common.

With `x & -x` you can visit only the switches that are on: find the lowest, report it, switch it off, and go on until nothing is left. A [bitset](/data-structures/hashing/bitset/) and a [Fenwick tree](/data-structures/trees/fenwick-tree/) live on this.

One warning for Python. Its numbers have no end on the left, so −1 is a row of ones that never stops, and `~5` is −6. If you need a fixed width, cut it off with a mask: `~5 & 255` is 250.

### Step 7: Four bits, one letter

Long rows are hard to read. So people write four bits as one digit. Four bits go from 0 to 15, and because there are only ten digits, the letters `a` to `f` stand for 10 to 15. This is called **hexadecimal**, and it begins with `0x`.

| Bits | Hexadecimal | Decimal |
| --- | --- | --- |
| `1111 1111` | `0xff` | 255 |
| `0010 1110` | `0x2e` | 46 |
| `0001 0000 0000` | `0x100` | 256 |

It is the same number in each column. Two hexadecimal digits are always exactly one byte, which is why web colours have six of them.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | Switches in a number |
| --- | --- |
| Only switch `i` | `1 << i` |
| Is it on? | `x >> i & 1` |
| On, off, flip | <code>x &#124; m</code>, `x & ~m`, `x ^ m`, with `m = 1 << i` |
| Divide by 2ᵏ | `x >> k` |
| Remainder by 2ᵏ | `x & ((1 << k) - 1)` |
| Lowest 1 | `x & -x` |
| Without the lowest 1 | `x & (x - 1)` |
| Cost | one step each, for all 64 switches at once |

</div>

## What people get wrong

- **"The first place is place 1."** It is place 0, at the right end, because it is worth 2⁰ = 1. Whoever begins with 1 is off by a factor of two.
- **"`2 ^ 10` is 1,024."** In Python, Rust and Go, `^` is XOR, and `2 ^ 10` is 8. The power is `2 ** 10` in Python, and `1 << 10` in all three.
- **"I know which operator goes first."** `1 << 3 - 1` is 4 in Python and Rust, and 7 in Go. The same text means two different things. Write the brackets.
- **"`x & 15` is the remainder by 16, so `x & 9` is the remainder by 10."** Only a size with a single 1 has nothing but ones below it.
- **"Shifting is a trick to make programs faster."** Compilers replace `x / 8` by a shift themselves. Write `/` when you mean dividing, and `>>` when you mean places.
- **"A negative number has a minus sign in front of its bits."** Then there would be two zeros, and adding would need special cases. With the clock of Step 6, adding just works.

## Try it yourself

{% include viz.html type="binary-numbers" %}

1. Write 77 in binary, with pen and paper. Then press **Run** and compare. Why is there only one way?
2. Set **Task** to "Count up" and start at 7, then at 253. What happens when all eight places are full?
3. Set **Task** to "Combine two rows". Find two numbers for which `a & b` is 0 and <code>a &#124; b</code> is 255.
4. Choose `a ^ b` with 22 and 28. Then type the result into **a**, and leave **b** as it is.
5. Set **Task** to "Push a row sideways". For which numbers does nothing but zeros fall off?
6. Set **Task** to "Find the negative" and try 12, 13 and 16. Say before the last step which 1 the two rows share.

## In code

Everything from the steps above, checked against what the language can do itself. `ones` lists the switches that are on, without looking at the others.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def to_bits(n: int, width: int = 8) -> str:
    """The digits of n in binary, found from the right."""
    digits = ""
    for _ in range(width):
        digits = str(n % 2) + digits  # the last digit ...
        n //= 2  # ... and the number without it
    return digits


def from_bits(digits: str) -> int:
    """Every new digit pushes the others one place to the left."""
    n = 0
    for digit in digits:
        n = n * 2 + int(digit)
    return n


READ, WRITE, RUN = 1 << 2, 1 << 1, 1 << 0  # 4, 2 and 1: one switch each


def rights(n: int) -> str:
    """The three letters that ls -l prints for a number from 0 to 7."""
    letters = ""
    for switch, letter in [(READ, "r"), (WRITE, "w"), (RUN, "x")]:
        letters += letter if n & switch else "-"
    return letters


def ones(n: int) -> list[int]:
    """The places that hold a 1, from the right."""
    places = []
    while n > 0:
        low = n & -n  # only the lowest 1
        places.append(low.bit_length() - 1)
        n ^= low  # switch it off
    return places


if __name__ == "__main__":
    print("13 is", to_bits(13), "and back:", from_bits(to_bits(13)))
    fine = sum(from_bits(to_bits(n)) == n and to_bits(n) == format(n, "08b") for n in range(256))
    print(f"right for {fine} of 256 numbers")
    print("754 means", " ".join(rights(int(digit)) for digit in "754"))

    x = 5
    for name, value in [
        ("x", x),
        ("x | WRITE", x | WRITE),  # on
        ("x & ~RUN", x & ~RUN),  # off
        ("x ^ RUN", x ^ RUN),  # flipped
        ("x ^ RUN ^ RUN", x ^ RUN ^ RUN),  # and flipped back
    ]:
        print(f"{name:14}{to_bits(value)}  {value}  {rights(value)}")

    print("29 >> 3 is", 29 >> 3, "and 29 & 7 is", 29 & 7)
    eight = sum(n & 7 == n % 8 and n >> 3 == n // 8 for n in range(1000))
    ten = sum(n & 9 == n % 10 for n in range(1000))
    print(f"& 7 is the remainder by 8 for {eight} of 1000 numbers")
    print(f"& 9 is the remainder by 10 for {ten} of 1000 numbers")

    print("-12 in one byte:", to_bits(-12 & 255), "and 12 & -12 is", 12 & -12)
    print("44 is", to_bits(44), "with ones at the places", ones(44))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The digits of n in binary, found from the right.
fn to_bits(mut n: u32, width: usize) -> String {
    let mut digits = Vec::new();
    for _ in 0..width {
        digits.push(if n % 2 == 1 { '1' } else { '0' }); // the last digit ...
        n /= 2; // ... and the number without it
    }
    digits.iter().rev().collect()
}

/// Every new digit pushes the others one place to the left.
fn from_bits(digits: &str) -> u32 {
    let mut n = 0;
    for digit in digits.chars() {
        n = n * 2 + digit.to_digit(2).unwrap();
    }
    n
}

const READ: u32 = 1 << 2; // 4, 2 and 1: one switch each
const WRITE: u32 = 1 << 1;
const RUN: u32 = 1 << 0;

/// The three letters that ls -l prints for a number from 0 to 7.
fn rights(n: u32) -> String {
    let mut letters = String::new();
    for (switch, letter) in [(READ, 'r'), (WRITE, 'w'), (RUN, 'x')] {
        letters.push(if n & switch != 0 { letter } else { '-' });
    }
    letters
}

/// The places that hold a 1, from the right.
fn ones(mut n: u32) -> Vec<u32> {
    let mut places = Vec::new();
    while n > 0 {
        let low = n & n.wrapping_neg(); // only the lowest 1
        places.push(low.trailing_zeros());
        n ^= low; // switch it off
    }
    places
}

fn main() {
    println!(
        "13 is {} and back: {}",
        to_bits(13, 8),
        from_bits(&to_bits(13, 8))
    );
    let fine = (0..256)
        .filter(|&n| from_bits(&to_bits(n, 8)) == n && to_bits(n, 8) == format!("{n:08b}"))
        .count();
    println!("right for {fine} of 256 numbers");
    let words: Vec<String> = [7, 5, 4].iter().map(|&digit| rights(digit)).collect();
    println!("754 means {}", words.join(" "));

    let x = 5;
    for (name, value) in [
        ("x", x),
        ("x | WRITE", x | WRITE),         // on
        ("x & ~RUN", x & !RUN),           // off. Rust writes ! where Python writes ~
        ("x ^ RUN", x ^ RUN),             // flipped
        ("x ^ RUN ^ RUN", x ^ RUN ^ RUN), // and flipped back
    ] {
        println!("{name:14}{}  {value}  {}", to_bits(value, 8), rights(value));
    }

    println!("29 >> 3 is {} and 29 & 7 is {}", 29 >> 3, 29 & 7);
    let eight = (0..1000)
        .filter(|n| n & 7 == n % 8 && n >> 3 == n / 8)
        .count();
    let ten = (0..1000).filter(|n| n & 9 == n % 10).count();
    println!("& 7 is the remainder by 8 for {eight} of 1000 numbers");
    println!("& 9 is the remainder by 10 for {ten} of 1000 numbers");

    let minus = 12u32.wrapping_neg() & 255;
    println!(
        "-12 in one byte: {} and 12 & -12 is {}",
        to_bits(minus, 8),
        12 & -12
    );
    println!(
        "44 is {} with ones at the places {:?}",
        to_bits(44, 8),
        ones(44)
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

// toBits returns the digits of n in binary, found from the right.
func toBits(n, width int) string {
	digits := ""
	for range width {
		digits = fmt.Sprint(n%2) + digits // the last digit ...
		n /= 2                            // ... and the number without it
	}
	return digits
}

// fromBits reads them again: every new digit pushes the others one place to the left.
func fromBits(digits string) int {
	n := 0
	for _, digit := range digits {
		n = n*2 + int(digit-'0')
	}
	return n
}

const (
	READ  = 1 << 2 // 4, 2 and 1: one switch each
	WRITE = 1 << 1
	RUN   = 1 << 0
)

// rights returns the three letters that ls -l prints for a number from 0 to 7.
func rights(n int) string {
	letters := ""
	for i, switchOn := range []int{READ, WRITE, RUN} {
		if n&switchOn != 0 {
			letters += "rwx"[i : i+1]
		} else {
			letters += "-"
		}
	}
	return letters
}

// ones returns the places that hold a 1, from the right.
func ones(n int) []string {
	var places []string
	for n > 0 {
		low := n & -n // only the lowest 1
		places = append(places, fmt.Sprint(bits.TrailingZeros(uint(low))))
		n ^= low // switch it off
	}
	return places
}

func main() {
	fmt.Println("13 is", toBits(13, 8), "and back:", fromBits(toBits(13, 8)))
	fine, eight, ten := 0, 0, 0
	for n := range 256 {
		if fromBits(toBits(n, 8)) == n && toBits(n, 8) == fmt.Sprintf("%08b", n) {
			fine++
		}
	}
	fmt.Printf("right for %d of 256 numbers\n", fine)
	fmt.Println("754 means", rights(7), rights(5), rights(4))

	x := 5
	for _, row := range []struct {
		name  string
		value int
	}{
		{"x", x},
		{"x | WRITE", x | WRITE},         // on
		{"x & ~RUN", x &^ RUN},           // off. Go writes &^ for "and not"
		{"x ^ RUN", x ^ RUN},             // flipped
		{"x ^ RUN ^ RUN", x ^ RUN ^ RUN}, // and flipped back
	} {
		fmt.Printf("%-14s%s  %d  %s\n", row.name, toBits(row.value, 8), row.value, rights(row.value))
	}

	fmt.Println("29 >> 3 is", 29>>3, "and 29 & 7 is", 29&7)
	for n := range 1000 {
		if n&7 == n%8 && n>>3 == n/8 {
			eight++
		}
		if n&9 == n%10 {
			ten++
		}
	}
	fmt.Printf("& 7 is the remainder by 8 for %d of 1000 numbers\n", eight)
	fmt.Printf("& 9 is the remainder by 10 for %d of 1000 numbers\n", ten)

	fmt.Println("-12 in one byte:", toBits(-12&255, 8), "and 12 & -12 is", 12&-12)
	fmt.Printf("44 is %s with ones at the places [%s]\n", toBits(44, 8), strings.Join(ones(44), ", "))
}
```

</div>
</div>

```text
13 is 00001101 and back: 13
right for 256 of 256 numbers
754 means rwx r-x r--
x             00000101  5  r-x
x | WRITE     00000111  7  rwx
x & ~RUN      00000100  4  r--
x ^ RUN       00000100  4  r--
x ^ RUN ^ RUN 00000101  5  r-x
29 >> 3 is 3 and 29 & 7 is 5
& 7 is the remainder by 8 for 1000 of 1000 numbers
& 9 is the remainder by 10 for 200 of 1000 numbers
-12 in one byte: 11110100 and 12 & -12 is 4
44 is 00101100 with ones at the places [2, 3, 5]
```

The two lines about remainders are worth a second look. `& 7` is right every time. `& 9` is right for 200 of 1,000 numbers, so a quick test with one small number would have told you that all is well.

## Put it to work

### Take a colour apart

`#2e8b57` is a sea green. A web colour is one number that holds three: two hexadecimal digits each for red, green and blue. Take them out, change them, and put them together again.

To get the green, drop the eight bits of blue on its right with `>> 8`. The red is still in front of it, so keep only eight bits with `& 255`. The other direction is the same walk backwards. Push each colour to its place, and lay the three on top of each other. OR does that, because no two of them have a 1 at the same place.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def split(colour: int) -> tuple[int, int, int]:
    """Red, green and blue: drop what lies to the right, then keep the last eight bits."""
    return colour >> 16 & 255, colour >> 8 & 255, colour & 255


def join(red: int, green: int, blue: int) -> int:
    """Push each byte to its place. The three never overlap, so OR puts them together."""
    return red << 16 | green << 8 | blue


if __name__ == "__main__":
    sea = 0x2E8B57
    print("sea green:", split(sea))
    print("and back: ", f"#{join(*split(sea)):06x}")

    red, green, blue = split(sea)
    print("half as bright:", split(join(red // 2, green // 2, blue // 2)))
    print("number halved: ", split(sea // 2))  # not the same thing
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Red, green and blue: drop what lies to the right, then keep the last eight bits.
fn split(colour: u32) -> (u32, u32, u32) {
    (colour >> 16 & 255, colour >> 8 & 255, colour & 255)
}

/// Push each byte to its place. The three never overlap, so OR puts them together.
fn join(red: u32, green: u32, blue: u32) -> u32 {
    red << 16 | green << 8 | blue
}

fn main() {
    let sea = 0x2E8B57;
    let (red, green, blue) = split(sea);
    println!("sea green: {:?}", split(sea));
    println!("and back:  #{:06x}", join(red, green, blue));

    println!(
        "half as bright: {:?}",
        split(join(red / 2, green / 2, blue / 2))
    );
    println!("number halved:  {:?}", split(sea / 2)); // not the same thing
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// split returns red, green and blue: drop what lies to the right, then keep the last eight bits.
func split(colour int) (red, green, blue int) {
	return colour >> 16 & 255, colour >> 8 & 255, colour & 255
}

// join pushes each byte to its place. The three never overlap, so OR puts them together.
func join(red, green, blue int) int {
	return red<<16 | green<<8 | blue
}

func show(colour int) string {
	red, green, blue := split(colour)
	return fmt.Sprintf("(%d, %d, %d)", red, green, blue)
}

func main() {
	sea := 0x2E8B57
	red, green, blue := split(sea)
	fmt.Println("sea green:", show(sea))
	fmt.Printf("and back:  #%06x\n", join(red, green, blue))

	fmt.Println("half as bright:", show(join(red/2, green/2, blue/2)))
	fmt.Println("number halved: ", show(sea/2)) // not the same thing
}
```

</div>
</div>

```text
sea green: (46, 139, 87)
and back:  #2e8b57
half as bright: (23, 69, 43)
number halved:  (23, 69, 171)
```

The last line shows what goes wrong when you forget that these are three numbers. Halving the whole number pushes everything one place to the right. Green is 139, an odd number, so its last bit falls into the first place of blue, which is worth 128. 43 + 128 is 171, and the dark green has become a blue.

### Try every selection

Five parcels weigh 7, 5, 4, 9 and 6 kilos, and your bicycle carries 20. Which ones do you take, so that as little as possible of the 20 is wasted?

Every parcel is in or out, so a selection is a row of five switches. And a row of switches is a number. So **counting from 0 to 31 visits every selection exactly once**. One plain loop is enough.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def best_load(weights: list[int], limit: int) -> tuple[int, int]:
    """The heaviest load that is allowed, and the row of switches that says which parcels it is."""
    best, best_row = 0, 0
    for row in range(1 << len(weights)):  # from "all off" to "all on"
        load = sum(weight for i, weight in enumerate(weights) if row >> i & 1)
        if best < load <= limit:
            best, best_row = load, row
    return best, best_row


if __name__ == "__main__":
    weights = [7, 5, 4, 9, 6]
    for row in [0, 1, 2, 3, 13, 31]:
        chosen = [weight for i, weight in enumerate(weights) if row >> i & 1]
        print(f"{row:2} is {row:05b}: {chosen} weighs {sum(chosen)}")
    best, row = best_load(weights, 20)
    print(f"best load up to 20: {best}, row {row} of {1 << len(weights)}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The parcels whose switch is on.
fn chosen(weights: &[u32], row: u32) -> Vec<u32> {
    let on = |i: usize| row >> i & 1 == 1;
    (0..weights.len())
        .filter(|&i| on(i))
        .map(|i| weights[i])
        .collect()
}

/// The heaviest load that is allowed, and the row of switches that says which parcels it is.
fn best_load(weights: &[u32], limit: u32) -> (u32, u32) {
    let (mut best, mut best_row) = (0, 0);
    for row in 0..1u32 << weights.len() {
        // from "all off" to "all on"
        let load: u32 = chosen(weights, row).iter().sum();
        if best < load && load <= limit {
            (best, best_row) = (load, row);
        }
    }
    (best, best_row)
}

fn main() {
    let weights = [7, 5, 4, 9, 6];
    for row in [0, 1, 2, 3, 13, 31] {
        let load = chosen(&weights, row);
        let sum: u32 = load.iter().sum();
        println!("{row:2} is {row:05b}: {load:?} weighs {sum}");
    }
    let (best, row) = best_load(&weights, 20);
    println!(
        "best load up to 20: {best}, row {row} of {}",
        1 << weights.len()
    );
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

// chosen returns the parcels whose switch is on, and their weight together.
func chosen(weights []int, row int) (names []string, load int) {
	for i, weight := range weights {
		if row>>i&1 == 1 {
			names = append(names, fmt.Sprint(weight))
			load += weight
		}
	}
	return names, load
}

// bestLoad returns the heaviest load that is allowed, and the row of switches that says which parcels it is.
func bestLoad(weights []int, limit int) (best, bestRow int) {
	for row := range 1 << len(weights) { // from "all off" to "all on"
		if _, load := chosen(weights, row); best < load && load <= limit {
			best, bestRow = load, row
		}
	}
	return best, bestRow
}

func main() {
	weights := []int{7, 5, 4, 9, 6}
	for _, row := range []int{0, 1, 2, 3, 13, 31} {
		names, load := chosen(weights, row)
		fmt.Printf("%2d is %05b: [%s] weighs %d\n", row, row, strings.Join(names, ", "), load)
	}
	best, row := bestLoad(weights, 20)
	fmt.Printf("best load up to 20: %d, row %d of %d\n", best, row, 1<<len(weights))
}
```

</div>
</div>

```text
 0 is 00000: [] weighs 0
 1 is 00001: [7] weighs 7
 2 is 00010: [5] weighs 5
 3 is 00011: [7, 5] weighs 12
13 is 01101: [7, 4, 9] weighs 20
31 is 11111: [7, 5, 4, 9, 6] weighs 31
best load up to 20: 20, row 13 of 32
```

Counting through all rows is the shortest way to try everything, and it is a good judge for a cleverer program. But every further parcel doubles the number of rows. With 20 parcels there are a million, which is quickly done. With 60, nobody lives long enough. For this kind of problem, [knapsack](/algorithms/dynamic-programming/knapsack/) shows a way that does not try everything.

## How to recognise it

- **The numbers 1, 2, 4, 8, 16 or 255, 1,024, 65,535** in somebody's code. They are single switches, or rows of ones.
- **Options joined by <code>&#124;</code>**, such as <code>re.I &#124; re.M</code> in Python. Each option is one switch. `re.I` is 2 and `re.M` is 8, so together they are 10.
- **"Up to 20 things, and each one is in or out."** A selection is a number, and a loop visits them all.
- **"What has changed?"** between two rows of switches. XOR answers it for all of them at once.
- **A size that must be a power of two.** Somebody wants to replace a remainder by a mask.

What looks similar, and is something else:

| What you see | What to use |
| --- | --- |
| Thousands or millions of things, in or out | A [bitset](/data-structures/hashing/bitset/): many such numbers in a row |
| A few settings with names, and nobody counts bytes | An ordinary set, or one variable for each. It is easier to read |
| The remainder by any other number | `%` |

## Check yourself

<details class="check">
<summary>A fourth permission is added to read, write and run. Which number must it get, and what is the largest digit then?</summary>
<p>8, the next place. With 5, 6 or 7, some sums could be reached in two ways. All four together are 8 + 4 + 2 + 1 = 15, so one digit from 0 to 9 is no longer enough. This is what the hexadecimal digits are good for.</p>
</details>

<details class="check">
<summary>A hash table has 1,000 boxes and picks one with <code>h & 999</code>. It seems to work. What is wrong?</summary>
<p>999 is <code>1111100111</code>, and it has two zeros in the middle. Wherever the mask has a 0, the result has a 0 as well. So three quarters of the boxes can never be picked, and the others are far too full. Take 1,024 boxes and <code>h & 1023</code>, or write <code>h % 1000</code>.</p>
</details>

<details class="check">
<summary>Why does <code>x & (x - 1)</code> switch off the lowest 1?</summary>
<p>Taking 1 away from a row that ends in <code>…1000</code> gives <code>…0111</code>. The lowest 1 becomes 0, the zeros below it become ones, and everything further to the left stays the same. AND keeps what is 1 in both rows, and that is only the part on the left.</p>
</details>

<details class="check">
<summary>You store eight settings in one number, and somebody else stores them in eight variables. When is each of you right?</summary>
<p>One number is good if there are millions of users, if you often compare all the settings at once, or if a file format asks for it. Eight variables are good in nearly every other case, because their names say what they mean. Saving seven bytes once is not worth a riddle.</p>
</details>

<details class="check">
<summary>What does <code>x >> 4 & 15</code> give for <code>0x2e8b57</code>, without working out any decimal number?</summary>
<p>5. Four bits are one hexadecimal digit. <code>>> 4</code> drops the last digit, the 7, and <code>& 15</code> keeps the one that is now at the end.</p>
</details>

## Practice

The expected results are in brackets.

1. **By hand.** Write 45 in binary, and `10110` in decimal. (`101101` and 22)
2. **Permissions.** What do `chmod 640` and `chmod 775` allow? (`rw-r-----` and `rwxrwxr-x`)
3. **Power of two?** Find out whether a number is a power of two, without a loop. (1, 64 and 1,024 are. 0 and 96 are not)
4. **How many ones?** Count the ones of a number, with as many rounds as there are ones. (255 has 8, and 1,000 has 6)
5. **The one that is alone.** In `7 3 9 3 7`, every number occurs twice, except one. Find it with a single variable, and without sorting. (9)
6. **What has changed?** The settings were `10110` and are now `11100`. Which switches were turned on, and which off? (on: 3, off: 1)
7. **A date in 16 bits.** ZIP files store a date as one number: seven bits for the year minus 1980, then four for the month, then five for the day. Pack 23 December 2026, and unpack it again. (23,959)
8. **Every selection.** Which selections of 3, 5, 6, 9 and 12 add up to 14? (3 + 5 + 6, and 5 + 9)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Which is the largest place that fits into 45?</p>
<p><strong>2.</strong> Take each digit alone, and write it as a sum of 4, 2 and 1.</p>
<p><strong>3.</strong> A power of two has a single 1. What is left when you switch it off? Take care of 0.</p>
<p><strong>4.</strong> <code>x & (x - 1)</code> is <code>x</code> without its lowest 1.</p>
<p><strong>5.</strong> Which tool undoes itself when it is used twice with the same number? The order does not matter.</p>
<p><strong>6.</strong> XOR marks the places that differ. Then look at the new row at these places.</p>
<p><strong>7.</strong> The day needs no push, the month has to go past the five bits of the day, and the year past both. For the way back, a mask with five ones is 31, and one with four ones is 15.</p>
<p><strong>8.</strong> Count from 0 to 31, and read each number as a row of five switches.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
def rights(n: int) -> str:  # 2. one digit is three switches
    return "".join(letter if n & switch else "-" for switch, letter in [(4, "r"), (2, "w"), (1, "x")])


def power_of_two(n: int) -> bool:  # 3. exactly one 1: without the lowest 1, nothing is left
    return n > 0 and n & (n - 1) == 0


def count_ones(n: int) -> int:  # 4. switch off the lowest 1 until the row is empty
    count = 0
    while n > 0:
        n &= n - 1
        count += 1
    return count


def alone(numbers: list[int]) -> int:  # 5. two equal numbers cancel each other out
    left = 0
    for n in numbers:
        left ^= n
    return left


def changed(old: int, new: int) -> tuple[list[int], list[int]]:  # 6. what differs, split by the new state
    places = [i for i in range(8) if (old ^ new) >> i & 1]
    return [i for i in places if new >> i & 1], [i for i in places if not new >> i & 1]


def pack(year: int, month: int, day: int) -> int:  # 7. seven bits, four bits, five bits
    return (year - 1980) << 9 | month << 5 | day


def unpack(date: int) -> tuple[int, int, int]:
    return 1980 + (date >> 9), date >> 5 & 15, date & 31


def selections(numbers: list[int], goal: int) -> list[list[int]]:  # 8. count through all rows of switches
    found = []
    for row in range(1 << len(numbers)):
        chosen = [n for i, n in enumerate(numbers) if row >> i & 1]
        if sum(chosen) == goal:
            found.append(chosen)
    return found


if __name__ == "__main__":
    print(f"{45:b}", int("10110", 2))  # 1. 45 = 32 + 8 + 4 + 1, and 16 + 4 + 2 = 22
    print(rights(6) + rights(4) + rights(0), rights(7) + rights(7) + rights(5))
    print([n for n in [0, 1, 64, 96, 1024] if power_of_two(n)])
    print(count_ones(255), count_ones(1000))
    print(alone([7, 3, 9, 3, 7]))
    print("on:", changed(0b10110, 0b11100)[0], "off:", changed(0b10110, 0b11100)[1])
    print(pack(2026, 12, 23), unpack(pack(2026, 12, 23)))
    print(selections([3, 5, 6, 9, 12], 14))
```

</details>
