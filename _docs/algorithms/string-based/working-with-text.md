---
title: Working with Text
kind: technique
description: The same name can have three lengths, and two names that look the same can be different. Learn what a letter is to a computer, how to turn a text into something that you know already, and which few ideas solve most of the small problems with words.
level: Beginner
time: 50 min
prereqs:
  - /data-structures/hashing/hash-table/
  - /algorithms/lists/two-pointers/
next:
  - /algorithms/string-based/distance-metrics/
  - /algorithms/string-based/kmp/
---

## The problem

Zoë is on the guest list. She comes to the door and types her name into the machine, and the machine says: *not on the list*.

Somebody looks at both names. They are the same, letter by letter:

```text
on the list    Zoë
at the door    Zoë
```

So a programmer asks the computer how long the two names are. The answer is 3 for one of them, and 4 for the other one. In Go and Rust, the same two names have a length of 4 and 5.

None of these numbers is wrong. But then what is it that they count? As long as you do not know that, every program with text is a matter of luck. It works in the test, where all people are called Ben and Mia, and it breaks when Zoë arrives.

## Building the idea

### Step 1: A text is a row of numbers

A computer knows no letters. For every character in the world, there is a number, and everybody has agreed on the same ones. The list is called *Unicode*. `Z` is 90, `o` is 111, `ë` is 235, and `🙂` is 128,578.

So a text is an array of numbers, and you know everything about arrays already. That would be the whole story, if there were not two complications.

### Step 2: Characters and bytes

The first one: numbers have to be stored, and a byte holds only 0 to 255. If each character got four bytes, all would be simple, and every English text would be four times as large. So most programs store texts in *UTF-8*. Small numbers get one byte, and large ones get more:

| Character | Number | Bytes | How many |
| --- | --- | --- | --- |
| `Z` | 90 | 90 | 1 |
| `ë` | 235 | 195 171 | 2 |
| `€` | 8,364 | 226 130 172 | 3 |
| `🙂` | 128,578 | 240 159 153 130 | 4 |

And this is where your language matters:

| | Python | Rust | Go |
| --- | --- | --- | --- |
| Length counts | characters | **bytes** | **bytes** |
| `text[1]` gives | a character | nothing, it does not compile | a **byte** |
| One character after the other | `for c in text` | `text.chars()` | `for _, c := range text` |
| A list of characters | `list(text)` | `text.chars().collect::<Vec<_>>()` | `[]rune(text)` |

So `Zoë` has 3 characters, and 4 bytes. If you turn round the *bytes* of it, the two bytes of `ë` change places as well, and what comes out is `��oZ`.

### Step 3: Two ways to write the same sign

The second complication explains the guest list. There is a character for `ë`. But there is also one that says “two dots on top of the letter before”. So `ë` can be written as **one** character, 235, or as **two**, 101 and 776. On the screen, they look the same. To a computer, they are as different as `a` and `bc`.

Which one arrives depends on the keyboard, the phone and the program. You cannot see it, and you cannot choose it. So do what every good doorman does, and **bring everything into the same form at the door**: when it comes in, once, and before anything is compared or stored. This is called *normalising*. In Python, it is `unicodedata.normalize("NFC", text)`. Rust and Go need a package for it, `unicode-normalization` and `golang.org/x/text`.

The same is true for other differences that should not count: large and small letters, or two spaces instead of one.

### Step 4: After the door, it is an array

Now decide **once** what a “letter” is for this task, and turn the text into a list of these. Usually that means characters. After that, forget that it was a text. You have an array, and you have tools for arrays:

- the same from both ends? [Two pointers](/algorithms/lists/two-pointers/).
- the shortest piece with all these letters? [A sliding window](/algorithms/lists/sliding-window/).
- have I seen this word before? [A hash table](/data-structures/hashing/hash-table/).
- are there many words with the same beginning? [A trie](/data-structures/trees/trie/).

If you are sure that all characters are plain ones, as in program code, number plates or DNA, you may also work with the bytes. That is quicker. But write it down, so that others know.

### Step 5: What stays the same?

Many small problems with words ask whether two of them are *the same in some way*. There is one question that solves nearly all of them:

> What may be changed, and **what stays the same** when it is?

Compute what stays the same, and compare that.

| What may be changed | What stays the same | So compare |
| --- | --- | --- |
| the order of the letters (`listen`, `silent`) | how often each letter occurs | the counts |
| the place where it begins (`waterbottle`, `erbottlewat`) | who follows whom, in a circle | look for one word in the other one, written twice |
| large and small letters | the letter | both in small letters |
| each letter by another one, always the same (`hello`, `xpzzk`) | where the *same* letter comes again | the pattern `0 1 2 2 3` |

Look at the second line once more. Write `waterbottle` twice: `waterbottlewaterbottle`. Every rotated version is somewhere in there, since a rotated word begins somewhere in the first copy and runs on into the second one.

### Step 6: Grow from the middle

What is the longest piece of a text that reads the same in both directions? In `bananas`, it is `anana`.

The slow way takes each piece, and compares it from both ends. For `n` letters, there are `n²/2` pieces, and that means a lot of comparing twice. But look at it from the inside. `anana` has `nan` in it, and that has `a` in it. **If the inside is not the same in both directions, the outside can never be.** So begin in the middle, and grow, as long as the letters on the left and on the right are the same.

How many middles are there? Each letter can be one, and so can each gap between two letters, for words such as `abba`. The gaps are what most people forget.

### Step 7: Build long texts from pieces

A text cannot be changed in Python, nor in Go. `text += line` makes a **new** one, and copies everything that was there before. With 1,000 lines of 80 letters, that is 80 letters, then 160, then 240, and so on. Together, 40 million letters are copied for a text of 80,000.

So collect the pieces, and put them together **once** at the end: `"".join(pieces)` in Python, a `strings.Builder` in Go. In Rust, `push_str` adds to a `String` in place, because that is a [dynamic array](/data-structures/foundations/dynamic-array/) of bytes. For 20,000 lines, Go needed four seconds with `+=`, and three thousandths of a second with a builder.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | Do two words have the same letters? |
| --- | --- |
| At the door | the same form for all: normalised, small letters |
| A letter is | a character, not a byte |
| What may change | the order |
| What stays the same | how often each letter occurs |
| Building | nothing to build. Otherwise pieces in a list, joined once |
| Cost | one pass through each word |

</div>

## What people get wrong

- **“`len` tells me how many letters there are.”** In Rust and Go, it tells you the bytes. In Python the characters, and `Zoë` may have four of them.
- **“It works for all my tests.”** With plain letters, bytes and characters are the same. Put a `Zoë`, a `€` and a `🙂` into your tests, and you will know within a second.
- **“Then I always use what a person sees.”** That sounds best. But for a database column with room for 20 *bytes*, the bytes are right. Ask what the number is for.
- **“I normalise when I compare.”** Then you will forget it in one place out of ten. Do it once, where the text comes in.
- **“To cut a text, I take the first 100 bytes.”** The cut may go through the middle of a character. Rust stops the program then, and Go gives you a broken sign at the end.
- **“`+=` is fine, it was quick when I tried it.”** Python can sometimes hide it, when nobody else uses the text. Do not count on it. The pieces in a list are always quick.

## Try it yourself

{% include viz.html type="letters-and-bytes" %}

1. Look at `Zoë` with one character for the ë, and then with two. What is different, and in which row can you see it?
2. Turn the bytes round. Which characters survive, and why these?
3. Now turn the *characters* round, for the version with two. Where do the two dots go?
4. Keep only the first 3 bytes of `Zoë`. How does the program find out that it has to go back by one?
5. Type a word of your own with a sign that you like. Say all three lengths before you press the button.

## In code

The first lines show the three lengths. `reversed_bytes` is the wrong way on purpose. Then come the ideas from Steps 5 to 7.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter


def lengths(text: str) -> str:
    return f"{len(text.encode())} bytes, {len(text)} characters"


def reversed_bytes(text: str) -> str:
    """The wrong way: turns the bytes round, and not the characters."""
    return text.encode()[::-1].decode(errors="replace")


def same_letters(a: str, b: str) -> bool:
    return Counter(a) == Counter(b)


def is_rotated(a: str, b: str) -> bool:
    return len(a) == len(b) and b in a + a


def longest_palindrome(text: str) -> str:
    """Grow from each middle: a letter, or the gap between two letters."""
    best = ""
    for middle in range(len(text)):
        for left, right in ((middle, middle), (middle, middle + 1)):
            while left >= 0 and right < len(text) and text[left] == text[right]:
                left, right = left - 1, right + 1
            if right - left - 1 > len(best):
                best = text[left + 1 : right]
    return best


def copied(pieces: int, length: int) -> int:
    """How many letters are copied if a text grows with + each time?"""
    total = size = 0
    for _ in range(pieces):
        size += length
        total += size  # a new text, and everything is written again
    return total


if __name__ == "__main__":
    for text in ["Zoe", "Zo\u00eb", "Zoe\u0308", "5 \u20ac", "\U0001f642"]:
        print(f"{text}: {lengths(text)}")
    print("the same?", "yes" if "Zo\u00eb" == "Zoe\u0308" else "no")
    print("turned round:", "Zo\u00eb"[::-1], "and by bytes:", reversed_bytes("Zo\u00eb"))

    for a, b in [("listen", "silent"), ("aab", "abb")]:
        print(f"{a}, {b}: {'the same letters' if same_letters(a, b) else 'other letters'}")
    for a, b in [("waterbottle", "erbottlewat"), ("abc", "acb")]:
        print(f"{a}, {b}: {'rotated' if is_rotated(a, b) else 'not rotated'}")
    print(longest_palindrome("bananas"), longest_palindrome("abbey"))
    print(copied(1000, 80), "letters copied for a text of", 80 * 1000)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

fn lengths(text: &str) -> String {
    format!("{} bytes, {} characters", text.len(), text.chars().count())
}

/// The wrong way: turns the bytes round, and not the characters.
fn reversed_bytes(text: &str) -> String {
    let bytes: Vec<u8> = text.bytes().rev().collect();
    String::from_utf8_lossy(&bytes).into_owned()
}

fn count(text: &str) -> HashMap<char, usize> {
    let mut out = HashMap::new();
    for letter in text.chars() {
        *out.entry(letter).or_insert(0) += 1;
    }
    out
}

fn same_letters(a: &str, b: &str) -> bool {
    count(a) == count(b)
}

fn is_rotated(a: &str, b: &str) -> bool {
    a.len() == b.len() && a.repeat(2).contains(b)
}

/// Grow from each middle: a letter, or the gap between two letters.
fn longest_palindrome(text: &str) -> String {
    let text: Vec<char> = text.chars().collect(); // now, a place is a letter
    let mut best: &[char] = &[];
    for middle in 0..text.len() {
        for from in [middle, middle + 1] {
            // the piece from `left` to `right`, without `right` itself
            let (mut left, mut right) = (from, middle + 1);
            while left > 0 && right < text.len() && text[left - 1] == text[right] {
                (left, right) = (left - 1, right + 1);
            }
            if right - left > best.len() {
                best = &text[left..right];
            }
        }
    }
    best.iter().collect()
}

/// How many letters are copied if a text grows with + each time?
fn copied(pieces: usize, length: usize) -> usize {
    let (mut total, mut size) = (0, 0);
    for _ in 0..pieces {
        size += length;
        total += size; // a new text, and everything is written again
    }
    total
}

fn main() {
    for text in ["Zoe", "Zo\u{eb}", "Zoe\u{308}", "5 \u{20ac}", "\u{1f642}"] {
        println!("{text}: {}", lengths(text));
    }
    println!(
        "the same? {}",
        if "Zo\u{eb}" == "Zoe\u{308}" {
            "yes"
        } else {
            "no"
        }
    );
    let turned: String = "Zo\u{eb}".chars().rev().collect();
    println!(
        "turned round: {turned} and by bytes: {}",
        reversed_bytes("Zo\u{eb}")
    );

    for (a, b) in [("listen", "silent"), ("aab", "abb")] {
        let same = same_letters(a, b);
        println!(
            "{a}, {b}: {}",
            if same {
                "the same letters"
            } else {
                "other letters"
            }
        );
    }
    for (a, b) in [("waterbottle", "erbottlewat"), ("abc", "acb")] {
        println!(
            "{a}, {b}: {}",
            if is_rotated(a, b) {
                "rotated"
            } else {
                "not rotated"
            }
        );
    }
    println!(
        "{} {}",
        longest_palindrome("bananas"),
        longest_palindrome("abbey")
    );
    println!(
        "{} letters copied for a text of {}",
        copied(1000, 80),
        80 * 1000
    );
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
	"unicode/utf8"
)

func lengths(text string) string {
	return fmt.Sprintf("%d bytes, %d characters", len(text), utf8.RuneCountInString(text))
}

func turned(text string) string {
	letters := []rune(text) // now, a place is a character
	slices.Reverse(letters)
	return string(letters)
}

// reversedBytes is the wrong way: it turns the bytes round, and not the characters.
func reversedBytes(text string) string {
	bytes := []byte(text)
	slices.Reverse(bytes)
	return string([]rune(string(bytes))) // what is broken becomes a �
}

func count(text string) map[rune]int {
	out := map[rune]int{}
	for _, letter := range text { // range goes from character to character
		out[letter]++
	}
	return out
}

func sameLetters(a, b string) bool { return maps.Equal(count(a), count(b)) }

func isRotated(a, b string) bool { return len(a) == len(b) && strings.Contains(a+a, b) }

// longestPalindrome grows from each middle: a letter, or the gap between two letters.
func longestPalindrome(word string) string {
	text := []rune(word)
	best := []rune{}
	for middle := range text {
		for _, start := range [][]int{{middle, middle}, {middle, middle + 1}} {
			left, right := start[0], start[1]
			for left >= 0 && right < len(text) && text[left] == text[right] {
				left, right = left-1, right+1
			}
			if right-left-1 > len(best) {
				best = text[left+1 : right]
			}
		}
	}
	return string(best)
}

// copied: how many letters are copied if a text grows with + each time?
func copied(pieces, length int) int {
	total, size := 0, 0
	for range pieces {
		size += length
		total += size // a new text, and everything is written again
	}
	return total
}

func main() {
	for _, text := range []string{"Zoe", "Zo\u00eb", "Zoe\u0308", "5 \u20ac", "\U0001f642"} {
		fmt.Printf("%s: %s\n", text, lengths(text))
	}
	answer := "no"
	if "Zo\u00eb" == "Zoe\u0308" {
		answer = "yes"
	}
	fmt.Println("the same?", answer)
	fmt.Println("turned round:", turned("Zo\u00eb"), "and by bytes:", reversedBytes("Zo\u00eb"))

	letters := map[bool]string{true: "the same letters", false: "other letters"}
	for _, pair := range [][]string{{"listen", "silent"}, {"aab", "abb"}} {
		fmt.Printf("%s, %s: %s\n", pair[0], pair[1], letters[sameLetters(pair[0], pair[1])])
	}
	rotated := map[bool]string{true: "rotated", false: "not rotated"}
	for _, pair := range [][]string{{"waterbottle", "erbottlewat"}, {"abc", "acb"}} {
		fmt.Printf("%s, %s: %s\n", pair[0], pair[1], rotated[isRotated(pair[0], pair[1])])
	}
	fmt.Println(longestPalindrome("bananas"), longestPalindrome("abbey"))
	fmt.Println(copied(1000, 80), "letters copied for a text of", 80*1000)
}
```

</div>
</div>
{% endraw %}

```text
Zoe: 3 bytes, 3 characters
Zoë: 4 bytes, 3 characters
Zoë: 5 bytes, 4 characters
5 €: 5 bytes, 3 characters
🙂: 4 bytes, 1 characters
the same? no
turned round: ëoZ and by bytes: ��oZ
listen, silent: the same letters
aab, abb: other letters
waterbottle, erbottlewat: rotated
abc, acb: not rotated
anana bb
40040000 letters copied for a text of 80000
```

Lines two and three look the same here as well. The programs have written them with their numbers, `\u00eb` for the one character and `e\u0308` for the two, because in the program, you would not see the difference either.

Look also at how Rust and Go begin `longest_palindrome`: they make a list of characters first. After that line, the function is about an array.

## Put it to work

### Shorter by counting

A fax machine sends a page line by line, and most of it is white. So it does not send `wwwwwwwwwwwwb`, but `12w1b`: how many, and of what. Write both directions.

It is a small problem, and it has two traps that come back in every program that reads or writes text. **When does a group end?** When the next letter is different, or when there is *no* next letter. The second one is forgotten most often, and then the last group is missing. **And how long is a number?** Not always one digit. Read `12w` digit by digit: first 1, and then 1 · 10 + 2.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def squeeze(text: str) -> str:
    """aaabcc becomes 3a1b2c."""
    pieces = []
    begin = 0
    for i in range(1, len(text) + 1):
        if i == len(text) or text[i] != text[begin]:  # here, a group has ended
            pieces.append(f"{i - begin}{text[begin]}")
            begin = i
    return "".join(pieces)


def unpack(short: str) -> str:
    """The other way round. A number may have more than one digit."""
    pieces = []
    number = 0
    for sign in short:
        if sign.isdigit():
            number = number * 10 + int(sign)
        else:
            pieces.append(sign * number)
            number = 0
    return "".join(pieces)


if __name__ == "__main__":
    for text in ["aaabcc", "wwwwwwwwwwwwb", "abc", ""]:
        short = squeeze(text)
        back = "and back" if unpack(short) == text else "WRONG"
        print(f"'{text}' becomes '{short}', {back}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// aaabcc becomes 3a1b2c.
fn squeeze(text: &str) -> String {
    let text: Vec<char> = text.chars().collect();
    let mut out = String::new();
    let mut begin = 0;
    for i in 1..=text.len() {
        if i == text.len() || text[i] != text[begin] {
            // here, a group has ended
            out.push_str(&(i - begin).to_string());
            out.push(text[begin]);
            begin = i;
        }
    }
    out
}

/// The other way round. A number may have more than one digit.
fn unpack(short: &str) -> String {
    let mut out = String::new();
    let mut number = 0;
    for sign in short.chars() {
        if let Some(digit) = sign.to_digit(10) {
            number = number * 10 + digit as usize;
        } else {
            out.push_str(&sign.to_string().repeat(number));
            number = 0;
        }
    }
    out
}

fn main() {
    for text in ["aaabcc", "wwwwwwwwwwwwb", "abc", ""] {
        let short = squeeze(text);
        let back = if unpack(&short) == text {
            "and back"
        } else {
            "WRONG"
        };
        println!("'{text}' becomes '{short}', {back}");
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

// squeeze: aaabcc becomes 3a1b2c.
func squeeze(word string) string {
	text := []rune(word)
	var out strings.Builder
	begin := 0
	for i := 1; i <= len(text); i++ {
		if i == len(text) || text[i] != text[begin] { // here, a group has ended
			fmt.Fprintf(&out, "%d%c", i-begin, text[begin])
			begin = i
		}
	}
	return out.String()
}

// unpack is the other way round. A number may have more than one digit.
func unpack(short string) string {
	var out strings.Builder
	number := 0
	for _, sign := range short {
		if '0' <= sign && sign <= '9' {
			number = number*10 + int(sign-'0')
		} else {
			out.WriteString(strings.Repeat(string(sign), number))
			number = 0
		}
	}
	return out.String()
}

func main() {
	for _, text := range []string{"aaabcc", "wwwwwwwwwwwwb", "abc", ""} {
		short, back := squeeze(text), "WRONG"
		if unpack(short) == text {
			back = "and back"
		}
		fmt.Printf("'%s' becomes '%s', %s\n", text, short, back)
	}
}
```

</div>
</div>

```text
'aaabcc' becomes '3a1b2c', and back
'wwwwwwwwwwwwb' becomes '12w1b', and back
'abc' becomes '1a1b1c', and back
'' becomes '', and back
```

The third line gets longer instead of shorter. That is the price: this only helps where the same thing really comes many times in a row. And it only works for texts without digits.

### A letter for a letter

Somebody has written a secret message. Each letter has been replaced by another one, always by the same one. One word is `xpzzk`. Which words can it be?

What may be changed? Each letter, by any other one. What stays the same? *Where a letter comes again.* Letters three and four are the same, and all others are different. So give each letter a number when it comes up for the first time. `hello` becomes `0 1 2 2 3`, and `xpzzk` becomes `0 1 2 2 3` as well.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def shape(word: str) -> tuple[int, ...]:
    """For each letter: the how many-th new letter is it? hello: 0 1 2 2 3"""
    numbers: dict[str, int] = {}
    return tuple(numbers.setdefault(letter, len(numbers)) for letter in word)


def could_be(secret: str, words: list[str]) -> list[str]:
    return [word for word in words if shape(word) == shape(secret)]


if __name__ == "__main__":
    print(*shape("hello"))
    words = ["hello", "jelly", "world", "happy", "apple", "llama", "attic"]
    for secret in ["xpzzk", "qkkfg", "abcde"]:
        print(f"{secret}:", *could_be(secret, words))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

/// For each letter: the how many-th new letter is it? hello: 0 1 2 2 3
fn shape(word: &str) -> Vec<usize> {
    let mut numbers = HashMap::new();
    let mut out = Vec::new();
    for letter in word.chars() {
        let next = numbers.len();
        out.push(*numbers.entry(letter).or_insert(next));
    }
    out
}

fn could_be<'a>(secret: &str, words: &[&'a str]) -> Vec<&'a str> {
    words
        .iter()
        .copied()
        .filter(|word| shape(word) == shape(secret))
        .collect()
}

fn main() {
    let numbers: Vec<String> = shape("hello").iter().map(|n| n.to_string()).collect();
    println!("{}", numbers.join(" "));
    let words = [
        "hello", "jelly", "world", "happy", "apple", "llama", "attic",
    ];
    for secret in ["xpzzk", "qkkfg", "abcde"] {
        println!("{secret}: {}", could_be(secret, &words).join(" "));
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

// shape: for each letter, the how many-th new letter is it? hello: 0 1 2 2 3
func shape(word string) []int {
	numbers := map[rune]int{}
	out := []int{}
	for _, letter := range word {
		if _, known := numbers[letter]; !known {
			numbers[letter] = len(numbers)
		}
		out = append(out, numbers[letter])
	}
	return out
}

func couldBe(secret string, words []string) []string {
	out := []string{}
	for _, word := range words {
		if slices.Equal(shape(word), shape(secret)) {
			out = append(out, word)
		}
	}
	return out
}

func main() {
	fmt.Println(strings.Trim(fmt.Sprint(shape("hello")), "[]"))
	words := []string{"hello", "jelly", "world", "happy", "apple", "llama", "attic"}
	for _, secret := range []string{"xpzzk", "qkkfg", "abcde"} {
		fmt.Printf("%s: %s\n", secret, strings.Join(couldBe(secret, words), " "))
	}
}
```

</div>
</div>

```text
0 1 2 2 3
xpzzk: hello jelly happy
qkkfg: apple attic
abcde: world
```

This is a list of candidates, and not the solution. With a second word from the message, most of them drop out, because an `x` that was an `h` must stay an `h`. Trying that out is a task for [backtracking](/algorithms/techniques/backtracking/).

## How to recognise it

| You read | What it means |
| --- | --- |
| “the same letters”, “made from”, “rearranged” | Count, and forget the order. |
| “rotated”, “it does not matter where it begins” | Write it twice. |
| “reads the same in both directions” | Two pointers from outside, or grow from the middle. |
| “at most 100 characters”, “fits into the field” | Ask: characters or bytes? |
| “names”, “addresses”, “what people type in” | Normalise at the door. |
| “a report”, “a long page”, built in a loop | Collect the pieces, and join them once. |

**Change one sentence.** “Do these two words have the same letters?” Count them. “Which of 100,000 words have the same letters?” Do not compare pairs. Use the counts, or the sorted letters, as the key of a [hash table](/data-structures/hashing/hash-table/). “Which of them are the same *except for one typing error*?” Now nothing stays the same any more, and you need the [edit distance](/algorithms/string-based/distance-metrics/).

**The question that decides.** What is a letter in this task? And who has made sure that all texts have the same form?

**You have met this before.** On [Binary Numbers and Bits](/data-structures/foundations/binary-numbers/), a byte was a number, and it was your program that decided what it means. Text is the same story, with more than one byte for each sign.

## Check yourself

<details class="check">
<summary>A column in a database has room for 10 bytes. Will <code>Zoë Müller</code> fit?</summary>
<p>No. It has 10 characters, but <code>ë</code> and <code>ü</code> need two bytes each, so it has 12. If they are written with two characters each, it is even 14.</p>
</details>

<details class="check">
<summary>Two people compare words by sorting their letters. Two others count them. Do they always agree?</summary>
<p>Yes. If the letters are the same with the same counts, the sorted words are the same, and the other way round. Counting needs one pass, and sorting <code>n · log n</code>. For words, nobody will notice the difference, and a sorted word is an easy key for a hash table.</p>
</details>

<details class="check">
<summary>Why is it enough to look for the rotated word in the doubled one? Could it not be found there by accident?</summary>
<p>If a word with the same length occurs in the doubled one, it begins at some place in the first copy, or at the start of the second one. From there, it runs to the end of the first copy and goes on at its beginning. That <em>is</em> the rotated word. But the lengths must be the same: <code>bott</code> occurs in it as well.</p>
</details>

<details class="check">
<summary>You search for a plain word such as <code>price</code> in a long text, and work with bytes. Can you hit the middle of a character by accident?</summary>
<p>No. In UTF-8, all bytes of longer characters are 128 or more, and plain letters are below that. So a plain letter is never part of another character. That is one of the reasons why UTF-8 has won, and why searching in bytes is safe.</p>
</details>

<details class="check">
<summary>Growing from the middle needs <code>n²</code> steps in the worst case. For which text? And why is it quick for ordinary ones?</summary>
<p>For <code>aaaaaaaa</code>: from every middle, it grows to the edge. In ordinary texts, the letters on both sides are different after one or two steps nearly everywhere. There is also a method that never needs more than <code>n</code> steps, by Manacher. You will hardly ever need it.</p>
</details>

## Practice

The expected results are in brackets.

1. **Only once.** Which is the first letter of a word that occurs only once? (`success`: u. `noon`: there is none)
2. **Cut out of a newspaper.** Can you put together a message from the letters of a headline? Each letter can be used only once, and spaces do not count. (`see you` from `yes you see`: yes. From `yes you`: no)
3. **Nearly.** Does a word read the same in both directions if you may take out at most one letter? (`abca`: yes. `racecar`: yes. `abcda`: no)
4. **Cut to fit.** Keep at most so many *bytes* of a text, but never break a character. (`Zoë` with 4 bytes: `Zoë`. With 3 bytes: `Zo`. `5 €` with 4 bytes: `5` and the space)
5. **File 2 before file 10.** Sort names in the way that a person would. (`file10 file2 file1 a3b10 a3b9`: a3b9, a3b10, file1, file2, file10)
6. **The guest list.** Write the function for the door, so that large and small letters, additional spaces and both ways of writing `ë` make no difference. (With `Zoë Groß` and `Ana Li` on the list: “ ZOË  GROSS ” with two characters for the Ë gets in, and `ana  li` does as well. `Zoe Gross` does not)

<details class="check">
<summary>Hints</summary>
<ol>
<li>Two passes: count first, and then look at the letters in their order.</li>
<li>Count both. What must be true for each letter of the message?</li>
<li>Go inwards from both ends until two letters differ. Then one of these two has to go. Which one? Try both.</li>
<li>Bytes from 128 to 191 never begin a character. In binary, they begin with <code>10</code>. How far do you have to go back?</li>
<li>Cut each name into pieces: numbers, and everything else. Then the list of pieces is the <a href="/algorithms/searching/sorting-as-a-tool/">key</a>.</li>
<li>Python knows <code>casefold</code>, which goes further than <code>lower</code>. And <code>split()</code> without anything in the brackets throws away all spaces.</li>
</ol>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
import re
import unicodedata
from collections import Counter


# 1. The first letter that occurs only once
def first_single(word: str) -> str | None:
    count = Counter(word)
    return next((letter for letter in word if count[letter] == 1), None)


# 2. Cut out of a newspaper
def can_cut(message: str, paper: str) -> bool:
    needed = Counter(message.replace(" ", ""))
    there = Counter(paper)
    return all(there[letter] >= n for letter, n in needed.items())


# 3. Nearly the same from both ends
def nearly(word: str) -> bool:
    left, right = 0, len(word) - 1
    while left < right and word[left] == word[right]:
        left, right = left + 1, right - 1
    one = word[left + 1 : right + 1]  # without the letter on the left
    other = word[left:right]  # without the one on the right
    return one == one[::-1] or other == other[::-1]


# 4. Not more than so many bytes
def cut(text: str, limit: int) -> str:
    data = text.encode()
    end = min(limit, len(data))
    # a byte that begins with the bits 10 belongs to the character before it
    while 0 < end < len(data) and data[end] & 0b1100_0000 == 0b1000_0000:
        end -= 1
    return data[:end].decode()


# 5. file2 before file10
def natural(name: str) -> list[tuple[int, int, str]]:
    pieces = re.findall(r"\d+|\D+", name)
    return [(0, int(p), "") if p.isdigit() else (1, 0, p) for p in pieces]


# 6. The guest list
def at_the_door(name: str) -> str:
    return unicodedata.normalize("NFC", " ".join(name.split())).casefold()


if __name__ == "__main__":
    print(1, first_single("success"), first_single("noon"))
    print(2, can_cut("see you", "yes you see"), can_cut("see you", "yes you"))
    print(3, nearly("abca"), nearly("racecar"), nearly("abcda"))
    print(4, cut("Zo\u00eb", 4), cut("Zo\u00eb", 3), cut("5 \u20ac", 4) + "|")
    print(5, *sorted(["file10", "file2", "file1", "a3b10", "a3b9"], key=natural))
    guests = {at_the_door(name) for name in ["Zo\u00eb Gro\u00df", "Ana Li"]}
    print(6, at_the_door("  ZOE\u0308   GROSS ") in guests, end=" ")
    print(at_the_door("ana  li") in guests, at_the_door("Zoe Gross") in guests)
```

</details>
