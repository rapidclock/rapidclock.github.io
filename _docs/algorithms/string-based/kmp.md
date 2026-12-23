---
title: KMP String Search
description: Find a word in a long text without ever going back in the text. The trick is one small question about the word itself, and its answer turns out to be useful for much more than searching.
level: Intermediate
time: 40 min
prereqs:
  - /algorithms/lists/two-pointers/
next:
  - /algorithms/string-based/aho-corasick/
  - /algorithms/string-based/rabin-karp/
---

## The problem

Find every place where a short word occurs in a long text. Your editor does it, your browser does it, and so does every tool that looks through log files.

The simple way is: try every position, and compare letter by letter. For ordinary text that is perfectly fine, since most attempts fail at the first letter.

But look at this one. The text is ten thousand times the letter `a`, and then a `b`. The word is a hundred times `a`, and then a `b`. At every position, the simple way compares a hundred letters, all of them right, and fails at the last one. That makes **a million comparisons** for a text of ten thousand letters. And at each new position it reads letters that it has just read.

There is a second annoyance. If the text comes from a network connection, letter by letter, "going back in the text" means keeping it around.

This page shows how to read every letter **once**, going only forward. The method was published by Donald Knuth, James Morris and Vaughan Pratt in 1977, and is named after them.

## Building the idea

### Step 1: When it fails, you know more than nothing

We are looking for `ababd`. We have read `abab`, and now comes a `c`:

```text
    text:   a b a b c a b c ...
    word:   a b a b d
                    ✗
```

The simple way now moves the word along by one and starts again at the second letter of the text. But why read it again? **We know what is there.** The last four letters were `abab`, because they matched.

### Step 2: Where could the word begin instead?

The word could still begin somewhere *inside* those four letters. Try it:

```text
    read:      a b a b
    by one:      a b a b d      b is not a:   impossible
    by two:        a b a b d    "ab" fits:    possible
```

By two it works, because `abab` **ends with `ab`**, and the word **begins with `ab`**. These two letters are already matched. We can go on from there, without touching the text again.

So the question after a failure is always the same: what we have just matched, how much of its **end** is at the same time a **beginning** of the word?

Such a piece is called a **border**: it is at the beginning and at the end. `abab` has the border `ab`. `abcab` also has `ab`. `abcd` has none. The whole thing itself does not count.

### Step 3: Look only at the word

Here comes the point that makes the method quick. After a failure we know the last letters of the text, and they are a piece of the *word*. So the answer depends **only on the word**. It can be worked out before we have seen a single letter of the text.

For each beginning of the word, write down how long its longest border is:

```text
    word:     a  b  a  b  d
    border:   0  0  1  2  0
```

Under the fourth letter is a 2: `abab` has a border of two letters.

### Step 4: One number says everything

While reading the text, keep a single number `k`: **how many letters of the word have just gone by.** For each new letter:

- It is the next letter of the word: `k` grows by one.
- It is not: make `k` smaller, down to the length of the border, and try once more. If that fails as well, take the border of the border, and so on, down to 0. (Why the border of the border? See Step 6.)
- `k` has reached the length of the word: found.

Follow it once. `k` is 4, after `abab`. The letter is a `c`. The word would need a `d`. So `k` becomes 2. Now the word would need an `a`. So `k` becomes 0. It needs an `a` again. So `k` stays 0, and the `c` is dealt with.

### Step 5: Why this is quick

It looks as if one letter could cost many steps, as `k` goes down and down. But **`k` only grows by one per letter.** It can only go down as often as it went up before. Over the whole text, that is at most as many steps down as there are letters. In total, there are at most two comparisons per letter, no matter what the word looks like.

You have seen this kind of argument before, with the [array that doubles](/data-structures/foundations/dynamic-array/). Expensive steps are paid for by cheap ones.

### Step 6: The table comes from the same trick

How do we find the borders? By searching for the word **in itself**. Suppose we know that `abab` has a border of 2, and the next letter comes. If it is equal to the third letter of the word, the border grows to 3. If not, try the next shorter border.

And where do you find the next shorter one? In the table already. Take `aabaa`. Its longest border is `aa`:

```text
    a a b a a
    a a             the border at the beginning
          a a       the border at the end: the same two letters
```

A shorter border of `aabaa` has to stand at the very beginning, so it is a beginning of the left `aa`. And it has to stand at the very end, so it is an end of the right `aa`. But both are the same letters. So it is at the beginning **and** at the end of `aa`, and that means: it is a border of `aa`. That is `a`. So **the next shorter border is always the border of the border.**

These are the same steps as in the search, with the word in place of the text. The program is almost the same, too.

## What people get wrong

- **"After a failure, `k` goes back to 0."** Then you lose words. In `aaab`, looking for `aab`, you would miss it.
- **"After finding one, `k` goes back to 0."** Then you lose those that overlap. `aba` occurs three times in `abababa`, and not twice.
- **"After a failure, take the next letter of the text."** Not before the same letter was tried with the shorter border.
- **"KMP is faster than what my language does."** Hardly ever. The search in your library compares many bytes at once. KMP is about certainty, about streams, and about borders.
- **"A border must not overlap itself."** It may. `aaaa` has the border `aaa`.

## Try it yourself

{% include viz.html type="kmp" %}

The arrow `j` is our `k`: the number of letters that match.

1. Watch the first failure. The word jumps two places, and the arrow in the text stays where it is.
2. Choose **Building the lps table** and press **Run**. "lps" is a common name for the table of borders. At the sixth letter, the border of 2 cannot grow. It drops to 1, and from there it can.
3. Choose **Naive search (for comparison)**, with the text `aaaaaaaaaaab` and the word `aaab`. It needs 36 comparisons. Then choose **KMP search**. It needs 20.
4. With **KMP search**, look for `aba` in `abababa`. After each find, one letter is kept.

## Operations and their cost

The text has `n` letters, and the word has `m`.

| | Time | Memory |
| --- | --- | --- |
| Find the borders | `O(m)` | `m` numbers |
| Search | `O(n)`, at most `2n` comparisons | One number |
| The simple way, ordinary text | About `n` | Nothing |
| The simple way, worst case | `O(n · m)` | Nothing |

## Build it by hand

### Build 1: The borders

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def borders(word: str) -> list[int]:
    """back[i]: how long is the longest border of the first i + 1 letters?"""
    back = [0] * len(word)
    k = 0
    for i in range(1, len(word)):
        while k > 0 and word[i] != word[k]:
            k = back[k - 1]
        if word[i] == word[k]:
            k += 1
        back[i] = k
    return back
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// back[i]: how long is the longest border of the first i + 1 letters?
fn borders(word: &[u8]) -> Vec<usize> {
    let mut back = vec![0; word.len()];
    let mut k = 0;
    for i in 1..word.len() {
        while k > 0 && word[i] != word[k] {
            k = back[k - 1];
        }
        if word[i] == word[k] {
            k += 1;
        }
        back[i] = k;
    }
    back
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// borders: back[i] is the length of the longest border of the first i + 1 letters.
func borders(word string) []int {
	back := make([]int, len(word))
	k := 0
	for i := 1; i < len(word); i++ {
		for k > 0 && word[i] != word[k] {
			k = back[k-1]
		}
		if word[i] == word[k] {
			k++
		}
		back[i] = k
	}
	return back
}
```

</div>
</div>

`k` is the length of the border so far. `back[k - 1]` is the border of this border, which is the next shorter one (Step 6). So none is left out.

### Build 2: The search

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def find_all(text: str, word: str) -> list[int]:
    back, found = borders(word), []
    k = 0  # this many letters of the word have just gone by
    for i, letter in enumerate(text):
        while k > 0 and letter != word[k]:
            k = back[k - 1]  # not that far, then. Try the next shorter one
        if letter == word[k]:
            k += 1
        if k == len(word):
            found.append(i + 1 - k)
            k = back[k - 1]  # the end of this one may begin the next one
    return found
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn find_all(text: &str, word: &str) -> Vec<usize> {
    let word = word.as_bytes();
    let (back, mut found) = (borders(word), Vec::new());
    let mut k = 0; // this many letters of the word have just gone by
    for (i, letter) in text.bytes().enumerate() {
        while k > 0 && letter != word[k] {
            k = back[k - 1]; // not that far, then. Try the next shorter one
        }
        if letter == word[k] {
            k += 1;
        }
        if k == word.len() {
            found.push(i + 1 - k);
            k = back[k - 1]; // the end of this one may begin the next one
        }
    }
    found
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func findAll(text, word string) (found []int) {
	back := borders(word)
	k := 0 // this many letters of the word have just gone by
	for i := range len(text) {
		for k > 0 && text[i] != word[k] {
			k = back[k-1] // not that far, then. Try the next shorter one
		}
		if text[i] == word[k] {
			k++
		}
		if k == len(word) {
			found = append(found, i+1-k)
			k = back[k-1] // the end of this one may begin the next one
		}
	}
	return found
}
```

</div>
</div>

Compare it with Build 1. The loop is the same. Only the text has taken the place of the word.

### Build 3: The simple way, to check against

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def naive(text: str, word: str) -> tuple[list[int], int]:
    found, compared = [], 0
    for start in range(len(text) - len(word) + 1):
        k = 0
        while k < len(word):
            compared += 1
            if text[start + k] != word[k]:
                break
            k += 1
        if k == len(word):
            found.append(start)
    return found, compared
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn naive(text: &str, word: &str) -> (Vec<usize>, usize) {
    let (text, word) = (text.as_bytes(), word.as_bytes());
    let (mut found, mut compared) = (Vec::new(), 0);
    for start in 0..=text.len() - word.len() {
        let mut k = 0;
        while k < word.len() {
            compared += 1;
            if text[start + k] != word[k] {
                break;
            }
            k += 1;
        }
        if k == word.len() {
            found.push(start);
        }
    }
    (found, compared)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func naive(text, word string) (found []int, compared int) {
	for start := 0; start+len(word) <= len(text); start++ {
		k := 0
		for k < len(word) {
			compared++
			if text[start+k] != word[k] {
				break
			}
			k++
		}
		if k == len(word) {
			found = append(found, start)
		}
	}
	return found, compared
}
```

</div>
</div>

It is slow, but it is so simple that there is nothing to get wrong. That makes it valuable. **Test the clever one against the simple one, with random input.**

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
print("borders of ababd:  ", *borders("ababd"))
print("borders of aabaaab:", *borders("aabaaab"))
print("ababd at:", *find_all("ababcabcabababd", "ababd"))
print("aba at:  ", *find_all("abababa", "aba"))

text = "a" * 10_000 + "b"
word = "a" * 100 + "b"
found, compared = naive(text, word)
assert find_all(text, word) == found
print(f"found at {found[0]}, and the simple way needed {compared} comparisons")

x, text = 1, ""
for _ in range(20_000):  # random texts, to be sure
    x = x * 48271 % 2147483647
    text += "ab"[x // 1024 % 2]
for word in ("a", "abab", "aabaa", "bbbbbb", "abbabaab"):
    assert find_all(text, word) == naive(text, word)[0]
print("both agree on 5 words in 20000 random letters")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let show = |list: &[usize]| {
    list.iter()
        .map(|n| n.to_string())
        .collect::<Vec<_>>()
        .join(" ")
};
println!("borders of ababd:   {}", show(&borders(b"ababd")));
println!("borders of aabaaab: {}", show(&borders(b"aabaaab")));
println!("ababd at: {}", show(&find_all("ababcabcabababd", "ababd")));
println!("aba at:   {}", show(&find_all("abababa", "aba")));

let text = "a".repeat(10_000) + "b";
let word = "a".repeat(100) + "b";
let (found, compared) = naive(&text, &word);
assert_eq!(find_all(&text, &word), found);
println!(
    "found at {}, and the simple way needed {compared} comparisons",
    found[0]
);

let (mut x, mut text) = (1usize, String::new());
for _ in 0..20_000 {
    x = x * 48271 % 2147483647; // random texts, to be sure
    text.push(['a', 'b'][x / 1024 % 2]);
}
for word in ["a", "abab", "aabaa", "bbbbbb", "abbabaab"] {
    assert_eq!(find_all(&text, word), naive(&text, word).0);
}
println!("both agree on 5 words in 20000 random letters");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
fmt.Println("borders of ababd:  ", show(borders("ababd")))
fmt.Println("borders of aabaaab:", show(borders("aabaaab")))
fmt.Println("ababd at:", show(findAll("ababcabcabababd", "ababd")))
fmt.Println("aba at:  ", show(findAll("abababa", "aba")))

text := strings.Repeat("a", 10_000) + "b"
word := strings.Repeat("a", 100) + "b"
found, compared := naive(text, word)
if !slices.Equal(findAll(text, word), found) {
	panic("they differ")
}
fmt.Printf("found at %d, and the simple way needed %d comparisons\n", found[0], compared)

x := 1
var random strings.Builder
for range 20_000 { // random texts, to be sure
	x = x * 48271 % 2147483647
	random.WriteByte("ab"[x/1024%2])
}
for _, word := range []string{"a", "abab", "aabaa", "bbbbbb", "abbabaab"} {
	found, _ := naive(random.String(), word)
	if !slices.Equal(findAll(random.String(), word), found) {
		panic("they differ")
	}
}
fmt.Println("both agree on 5 words in 20000 random letters")
```

</div>
</div>

```text
borders of ababd:   0 0 1 2 0
borders of aabaaab: 0 1 0 1 2 2 3
ababd at: 10
aba at:   0 2 4
found at 9900, and the simple way needed 1000001 comparisons
both agree on 5 words in 20000 random letters
```

The random texts consist only of `a` and `b`. That is on purpose. With all 26 letters, words of five letters would hardly ever occur, and the test would prove nothing.

**Break it on purpose.**

**Break 1: after a find, start from zero.**

```text
aba at:   0 4
```

The one in the middle is missing.

**Break 2: after a failure, start from zero.**

```text
ababd at:
aba at:   0 2 4
```

`ababd` is there, and it is not found. In the text, it comes right after another `ab`: `abababd`. When the third `a` arrived instead of the `d`, two letters should have been kept.

**Break 3: use the border once, and do not try again.** Replace the `while` in the search by an `if`.

```text
AssertionError
```

The difference is so small that you can read over it. And all lines up to the last one are still right. Only the random test catches it.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def borders(word: str) -> list[int]:
    """back[i]: how long is the longest border of the first i + 1 letters?"""
    back = [0] * len(word)
    k = 0
    for i in range(1, len(word)):
        while k > 0 and word[i] != word[k]:
            k = back[k - 1]
        if word[i] == word[k]:
            k += 1
        back[i] = k
    return back


def find_all(text: str, word: str) -> list[int]:
    back, found = borders(word), []
    k = 0  # this many letters of the word have just gone by
    for i, letter in enumerate(text):
        while k > 0 and letter != word[k]:
            k = back[k - 1]  # not that far, then. Try the next shorter one
        if letter == word[k]:
            k += 1
        if k == len(word):
            found.append(i + 1 - k)
            k = back[k - 1]  # the end of this one may begin the next one
    return found


def naive(text: str, word: str) -> tuple[list[int], int]:
    found, compared = [], 0
    for start in range(len(text) - len(word) + 1):
        k = 0
        while k < len(word):
            compared += 1
            if text[start + k] != word[k]:
                break
            k += 1
        if k == len(word):
            found.append(start)
    return found, compared


if __name__ == "__main__":
    print("borders of ababd:  ", *borders("ababd"))
    print("borders of aabaaab:", *borders("aabaaab"))
    print("ababd at:", *find_all("ababcabcabababd", "ababd"))
    print("aba at:  ", *find_all("abababa", "aba"))

    text = "a" * 10_000 + "b"
    word = "a" * 100 + "b"
    found, compared = naive(text, word)
    assert find_all(text, word) == found
    print(f"found at {found[0]}, and the simple way needed {compared} comparisons")

    x, text = 1, ""
    for _ in range(20_000):  # random texts, to be sure
        x = x * 48271 % 2147483647
        text += "ab"[x // 1024 % 2]
    for word in ("a", "abab", "aabaa", "bbbbbb", "abbabaab"):
        assert find_all(text, word) == naive(text, word)[0]
    print("both agree on 5 words in 20000 random letters")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// back[i]: how long is the longest border of the first i + 1 letters?
fn borders(word: &[u8]) -> Vec<usize> {
    let mut back = vec![0; word.len()];
    let mut k = 0;
    for i in 1..word.len() {
        while k > 0 && word[i] != word[k] {
            k = back[k - 1];
        }
        if word[i] == word[k] {
            k += 1;
        }
        back[i] = k;
    }
    back
}

fn find_all(text: &str, word: &str) -> Vec<usize> {
    let word = word.as_bytes();
    let (back, mut found) = (borders(word), Vec::new());
    let mut k = 0; // this many letters of the word have just gone by
    for (i, letter) in text.bytes().enumerate() {
        while k > 0 && letter != word[k] {
            k = back[k - 1]; // not that far, then. Try the next shorter one
        }
        if letter == word[k] {
            k += 1;
        }
        if k == word.len() {
            found.push(i + 1 - k);
            k = back[k - 1]; // the end of this one may begin the next one
        }
    }
    found
}

fn naive(text: &str, word: &str) -> (Vec<usize>, usize) {
    let (text, word) = (text.as_bytes(), word.as_bytes());
    let (mut found, mut compared) = (Vec::new(), 0);
    for start in 0..=text.len() - word.len() {
        let mut k = 0;
        while k < word.len() {
            compared += 1;
            if text[start + k] != word[k] {
                break;
            }
            k += 1;
        }
        if k == word.len() {
            found.push(start);
        }
    }
    (found, compared)
}

fn main() {
    let show = |list: &[usize]| {
        list.iter()
            .map(|n| n.to_string())
            .collect::<Vec<_>>()
            .join(" ")
    };
    println!("borders of ababd:   {}", show(&borders(b"ababd")));
    println!("borders of aabaaab: {}", show(&borders(b"aabaaab")));
    println!("ababd at: {}", show(&find_all("ababcabcabababd", "ababd")));
    println!("aba at:   {}", show(&find_all("abababa", "aba")));

    let text = "a".repeat(10_000) + "b";
    let word = "a".repeat(100) + "b";
    let (found, compared) = naive(&text, &word);
    assert_eq!(find_all(&text, &word), found);
    println!(
        "found at {}, and the simple way needed {compared} comparisons",
        found[0]
    );

    let (mut x, mut text) = (1usize, String::new());
    for _ in 0..20_000 {
        x = x * 48271 % 2147483647; // random texts, to be sure
        text.push(['a', 'b'][x / 1024 % 2]);
    }
    for word in ["a", "abab", "aabaa", "bbbbbb", "abbabaab"] {
        assert_eq!(find_all(&text, word), naive(&text, word).0);
    }
    println!("both agree on 5 words in 20000 random letters");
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

// borders: back[i] is the length of the longest border of the first i + 1 letters.
func borders(word string) []int {
	back := make([]int, len(word))
	k := 0
	for i := 1; i < len(word); i++ {
		for k > 0 && word[i] != word[k] {
			k = back[k-1]
		}
		if word[i] == word[k] {
			k++
		}
		back[i] = k
	}
	return back
}

func findAll(text, word string) (found []int) {
	back := borders(word)
	k := 0 // this many letters of the word have just gone by
	for i := range len(text) {
		for k > 0 && text[i] != word[k] {
			k = back[k-1] // not that far, then. Try the next shorter one
		}
		if text[i] == word[k] {
			k++
		}
		if k == len(word) {
			found = append(found, i+1-k)
			k = back[k-1] // the end of this one may begin the next one
		}
	}
	return found
}

func naive(text, word string) (found []int, compared int) {
	for start := 0; start+len(word) <= len(text); start++ {
		k := 0
		for k < len(word) {
			compared++
			if text[start+k] != word[k] {
				break
			}
			k++
		}
		if k == len(word) {
			found = append(found, start)
		}
	}
	return found, compared
}

func main() {
	show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
	fmt.Println("borders of ababd:  ", show(borders("ababd")))
	fmt.Println("borders of aabaaab:", show(borders("aabaaab")))
	fmt.Println("ababd at:", show(findAll("ababcabcabababd", "ababd")))
	fmt.Println("aba at:  ", show(findAll("abababa", "aba")))

	text := strings.Repeat("a", 10_000) + "b"
	word := strings.Repeat("a", 100) + "b"
	found, compared := naive(text, word)
	if !slices.Equal(findAll(text, word), found) {
		panic("they differ")
	}
	fmt.Printf("found at %d, and the simple way needed %d comparisons\n", found[0], compared)

	x := 1
	var random strings.Builder
	for range 20_000 { // random texts, to be sure
		x = x * 48271 % 2147483647
		random.WriteByte("ab"[x/1024%2])
	}
	for _, word := range []string{"a", "abab", "aabaa", "bbbbbb", "abbabaab"} {
		found, _ := naive(random.String(), word)
		if !slices.Equal(findAll(random.String(), word), found) {
			panic("they differ")
		}
	}
	fmt.Println("both agree on 5 words in 20000 random letters")
}
```

</div>
</div>

The Python program compares letters. The programs in Rust and Go compare bytes. That works for every text in UTF-8, since the bytes of one letter are never the beginning of another one. Only the positions are then positions of bytes, and not of letters. In `é a`, the `a` is at place 2 in Python, and at place 3 in Rust and Go.

## In your standard library

You should nearly always use what is there:

| | Find the first | Find all |
| --- | --- | --- |
| Python | `text.find(word)` | `re.finditer(re.escape(word), text)` |
| Rust | `text.find(word)` | `text.match_indices(word)` |
| Go | `strings.Index(text, word)` | Call `strings.Index` again on the rest |

None of the "find all" versions finds overlapping ones.

And what is inside? Python and Rust use a method called *Two-Way*. It also never needs more than a few comparisons per letter, and it gets by without a table. Go compares many bytes at once with special processor instructions, and changes to [Rabin-Karp](/algorithms/string-based/rabin-karp/) if that goes badly.

## Put it to work

The search itself is in your library. The **borders** are not. These two problems need nothing else.

### When does it start again?

*A traffic light was observed for 14 seconds. After how many seconds does it repeat?*

If something repeats every 6 seconds, then the recording without its first 6 seconds looks like the recording without its last 6. In other words, the recording has a **border** of 14 − 6 = 8. The longest border gives the shortest rhythm:

```text
    rhythm = length − longest border
```

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def borders(items: list) -> list[int]:
    back, k = [0] * len(items), 0
    for i in range(1, len(items)):
        while k > 0 and items[i] != items[k]:
            k = back[k - 1]
        if items[i] == items[k]:
            k += 1
        back[i] = k
    return back


def rhythm(items: list) -> int:
    """After how many items does it start again from the beginning?"""
    return len(items) - borders(items)[-1]


if __name__ == "__main__":
    lamp = "green green green yellow red red green green green yellow red red green green"
    print("the lamp repeats every", rhythm(lamp.split()), "seconds")
    print("abcabcab repeats every", rhythm(list("abcabcab")))
    print("abcabcax repeats every", rhythm(list("abcabcax")))
    print("5 5 5 5 repeats every", rhythm([5, 5, 5, 5]))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn borders<T: PartialEq>(items: &[T]) -> Vec<usize> {
    let (mut back, mut k) = (vec![0; items.len()], 0);
    for i in 1..items.len() {
        while k > 0 && items[i] != items[k] {
            k = back[k - 1];
        }
        if items[i] == items[k] {
            k += 1;
        }
        back[i] = k;
    }
    back
}

/// After how many items does it start again from the beginning?
fn rhythm<T: PartialEq>(items: &[T]) -> usize {
    items.len() - borders(items).last().unwrap_or(&0)
}

fn main() {
    let lamp = "green green green yellow red red green green green yellow red red green green";
    let lamp: Vec<&str> = lamp.split(' ').collect();
    println!("the lamp repeats every {} seconds", rhythm(&lamp));
    println!("abcabcab repeats every {}", rhythm(b"abcabcab"));
    println!("abcabcax repeats every {}", rhythm(b"abcabcax"));
    println!("5 5 5 5 repeats every {}", rhythm(&[5, 5, 5, 5]));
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

func borders[T comparable](items []T) []int {
	back, k := make([]int, len(items)), 0
	for i := 1; i < len(items); i++ {
		for k > 0 && items[i] != items[k] {
			k = back[k-1]
		}
		if items[i] == items[k] {
			k++
		}
		back[i] = k
	}
	return back
}

// rhythm: after how many items does it start again from the beginning?
func rhythm[T comparable](items []T) int {
	return len(items) - borders(items)[len(items)-1]
}

func main() {
	lamp := "green green green yellow red red green green green yellow red red green green"
	fmt.Println("the lamp repeats every", rhythm(strings.Fields(lamp)), "seconds")
	fmt.Println("abcabcab repeats every", rhythm([]byte("abcabcab")))
	fmt.Println("abcabcax repeats every", rhythm([]byte("abcabcax")))
	fmt.Println("5 5 5 5 repeats every", rhythm([]int{5, 5, 5, 5}))
}
```

</div>
</div>

```text
the lamp repeats every 6 seconds
abcabcab repeats every 3
abcabcax repeats every 8
5 5 5 5 repeats every 1
```

This works with anything that can be compared, not only with letters. The recording does not have to end after a full round, either. If the answer is the full length, nothing repeats.

### Put the pieces together

*A program sends its log in pieces, and to be safe, each piece repeats the end of the last one. Put them together without doubling anything.*

How much of the end of the left piece is also the beginning of the right one? Search for the right piece in the left one. When the left one is at its end, `k` says **how many letters of the right one have just gone by**. That is exactly the answer.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def borders(word: str) -> list[int]:
    back, k = [0] * len(word), 0
    for i in range(1, len(word)):
        while k > 0 and word[i] != word[k]:
            k = back[k - 1]
        if word[i] == word[k]:
            k += 1
        back[i] = k
    return back


def overlap(left: str, right: str) -> int:
    """How many letters at the end of left are also the beginning of right?"""
    back, k = borders(right), 0
    for letter in left:
        if k == len(right):
            k = back[k - 1]
        while k > 0 and letter != right[k]:
            k = back[k - 1]
        if letter == right[k]:
            k += 1
    return k


def join(pieces: list[str]) -> str:
    whole = pieces[0]
    for piece in pieces[1:]:
        whole += piece[overlap(whole, piece) :]
    return whole


if __name__ == "__main__":
    lines = ["10:01 start; 10:02 load; 10:03 lo", "02 load; 10:03 load; 10:04 re", "04 ready"]
    print([overlap(a, b) for a, b in zip(lines, lines[1:])])
    print(join(lines))
    print(join(["GATTACAGA", "ACAGATTTC", "TTTCATG"]))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn borders(word: &[u8]) -> Vec<usize> {
    let (mut back, mut k) = (vec![0; word.len()], 0);
    for i in 1..word.len() {
        while k > 0 && word[i] != word[k] {
            k = back[k - 1];
        }
        if word[i] == word[k] {
            k += 1;
        }
        back[i] = k;
    }
    back
}

/// How many letters at the end of left are also the beginning of right?
fn overlap(left: &str, right: &str) -> usize {
    let right = right.as_bytes();
    let (back, mut k) = (borders(right), 0);
    for letter in left.bytes() {
        if k == right.len() {
            k = back[k - 1];
        }
        while k > 0 && letter != right[k] {
            k = back[k - 1];
        }
        if letter == right[k] {
            k += 1;
        }
    }
    k
}

fn join(pieces: &[&str]) -> String {
    let mut whole = pieces[0].to_string();
    for piece in &pieces[1..] {
        let known = overlap(&whole, piece);
        whole.push_str(&piece[known..]);
    }
    whole
}

fn main() {
    let lines = [
        "10:01 start; 10:02 load; 10:03 lo",
        "02 load; 10:03 load; 10:04 re",
        "04 ready",
    ];
    let known: Vec<_> = lines
        .windows(2)
        .map(|pair| overlap(pair[0], pair[1]))
        .collect();
    println!("{known:?}");
    println!("{}", join(&lines));
    println!("{}", join(&["GATTACAGA", "ACAGATTTC", "TTTCATG"]));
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

func borders(word string) []int {
	back, k := make([]int, len(word)), 0
	for i := 1; i < len(word); i++ {
		for k > 0 && word[i] != word[k] {
			k = back[k-1]
		}
		if word[i] == word[k] {
			k++
		}
		back[i] = k
	}
	return back
}

// overlap: how many letters at the end of left are also the beginning of right?
func overlap(left, right string) int {
	back, k := borders(right), 0
	for i := range len(left) {
		if k == len(right) {
			k = back[k-1]
		}
		for k > 0 && left[i] != right[k] {
			k = back[k-1]
		}
		if left[i] == right[k] {
			k++
		}
	}
	return k
}

func join(pieces ...string) string {
	whole := pieces[0]
	for _, piece := range pieces[1:] {
		whole += piece[overlap(whole, piece):]
	}
	return whole
}

func main() {
	lines := []string{"10:01 start; 10:02 load; 10:03 lo", "02 load; 10:03 load; 10:04 re", "04 ready"}
	known := []int{overlap(lines[0], lines[1]), overlap(lines[1], lines[2])}
	fmt.Println(strings.ReplaceAll(fmt.Sprint(known), " ", ", "))
	fmt.Println(join(lines...))
	fmt.Println(join("GATTACAGA", "ACAGATTTC", "TTTCATG"))
}
```

</div>
</div>

```text
[17, 5]
10:01 start; 10:02 load; 10:03 load; 10:04 ready
GATTACAGATTTCATG
```

The last line shows the same with pieces of a genome. Machines that read genes deliver millions of short pieces, which overlap. (Real programs have to allow for reading errors, which makes it much harder.)

## Where it is used

- **Streams.** Finding the line that separates two files in an upload, while the data is still arriving. `k` is all that has to be remembered.
- **Many words at once.** [Aho-Corasick](/algorithms/string-based/aho-corasick/) is this method on a trie. It is in `grep`, in virus scanners, and in intrusion detection.
- **Repetition.** Finding rhythms in sounds, in measurements, or in genes, as above.
- **Where someone could attack you.** If strangers may choose both the text and the word, the simple way can be made slow on purpose.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- The text comes in pieces, and you cannot go back.
- You need the borders: rhythms, overlaps, repeated beginnings.
- The elements are not letters, so the library cannot help: numbers, events, notes.
- Overlapping finds count as well.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Looking for a word in a text in memory. The library is shorter, tested, and quicker.
- Many words. [Aho-Corasick](/algorithms/string-based/aho-corasick/).
- Typing errors allowed. [Edit distance](/algorithms/string-based/distance-metrics/).
- Upper and lower case, or accents. Normalise both first, then search.

</div>
</div>

## Drawbacks

- **It looks at every letter.** Other methods skip parts of the text. If the word has ten letters, and the tenth letter of the text does not occur in it at all, they can jump ahead by ten.
- **It is easy to get slightly wrong**, as the second and third breaks show.
- **The table needs a number for each letter** of the word. That is rarely a problem.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| One word, text in memory | Your library | Many bytes at once. |
| Long words, large alphabet | Boyer-Moore, which compares from the end of the word | Skips parts of the text. |
| Many words | [Aho-Corasick](/algorithms/string-based/aho-corasick/) | One walk for all of them. |
| Many words of the same length | [Rabin-Karp](/algorithms/string-based/rabin-karp/) | One hash per position. |
| Many searches in the same text | A search index | Prepares the text and not the word. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "it arrives piece by piece", "you cannot go back" | All that you may keep is how far you have got. |
| "after how many days does it start again?" | The rhythm, from the longest border. |
| "the end of one piece is the beginning of the next" | A border across two words. |

**Change one sentence.** "Where does this word stand in the document?" Your library. "The word goes by in a stream, and what has gone by is gone." That is KMP.

**The question that decides.** Is it about a *beginning* that stands at an *end* as well? That is a border.

## Check yourself

<details class="check">
<summary>What are the borders of the beginnings of <code>abacaba</code>?</summary>
<p>0, 0, 1, 0, 1, 2, 3. The whole word begins and ends with <code>aba</code>.</p>
</details>

<details class="check">
<summary><code>k</code> is 5, the next letter does not fit, and <code>back[4]</code> is 3. What happens?</summary>
<p><code>k</code> becomes 3, and the <em>same</em> letter is compared with the fourth letter of the word.</p>
</details>

<details class="check">
<summary>Why can it never jump too far and miss one?</summary>
<p>A find that begins earlier would need a longer border. We always take the longest one first.</p>
</details>

<details class="check">
<summary>For which words is the table all zeros, and what does that mean for the search?</summary>
<p>If the first letter does not occur again, as in <code>table</code>. After a failure, no beginning can be hidden in what was read, so it starts from zero.</p>
</details>

<details class="check">
<summary>A text of a million letters and a word of a thousand. How many comparisons at most?</summary>
<p>About two million for the search and two thousand for the table. The simple way could need a billion.</p>
</details>

## Practice

The expected results are in brackets.

1. **Count overlapping finds.** How often does `aa` occur in `aaaa`? (3 times)
2. **Made of copies.** Is `abcabcabc` made of several copies of a shorter word? Is `abcabcab`? And `abc`? (Yes, 3 copies of `abc`. No. No)
3. **Turned round.** Is `cdeab` the same as `abcde`, only started at another place? And `cdeba`? (Yes. No)
4. **Every border.** List *all* borders of a word, not only the longest. (For `abacaba`: `aba` and `a`)
5. **Shortest palindrome.** Which letters do you have to put in front of a word, as few as possible, so that it reads the same in both directions? (For `racecars`: `s`. For `abc`: `cb`)
6. **In a stream.** Write a class with `feed(piece)` that says how often the word has occurred so far, across the pieces. (Look for `aa`, and feed `ba`, `a` and `ab`: 0, 1, 2)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The end of one find may be the beginning of the next one. Look at what your program from above does with <code>k</code> after a find.</p>
<p><strong>2.</strong> The rhythm is the length of the word minus its longest border. The rhythm has to be shorter than the word, and the length has to be divisible by it: 9 / 3 works, and 8 / 3 does not.</p>
<p><strong>3.</strong> Look for <code>cdeab</code> in <code>abcdeabcde</code>.</p>
<p><strong>4.</strong> Start with the longest, then its border, and so on.</p>
<p><strong>5.</strong> Write the word, a sign that occurs nowhere, and then the word backwards. The longest border is the part that is a palindrome already.</p>
<p><strong>6.</strong> Keep <code>k</code> and the count in the class. Nothing else is needed.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def copies(word: str) -> int | None:  # 2. how many copies, or None
    rhythm = len(word) - borders(word)[-1]
    if rhythm < len(word) and len(word) % rhythm == 0:
        return len(word) // rhythm
    return None


def turned(word: str, other: str) -> bool:  # 3. twice in a row, it is in there
    return len(word) == len(other) and bool(find_all(other + other, word))


def all_borders(word: str) -> list[str]:  # 4. the border of the border
    back = borders(word)
    out, k = [], back[-1]
    while k > 0:
        out.append(word[:k])
        k = back[k - 1]
    return out


def put_in_front(word: str) -> str:  # 5. the front part that is a palindrome
    ready = borders(word + "\0" + word[::-1])[-1]
    return word[ready:][::-1]


class Counter:  # 6. only k and the count survive from piece to piece
    def __init__(self, word: str) -> None:
        self.word, self.back = word, borders(word)
        self.k = self.count = 0

    def feed(self, piece: str) -> int:
        for letter in piece:
            while self.k > 0 and letter != self.word[self.k]:
                self.k = self.back[self.k - 1]
            if letter == self.word[self.k]:
                self.k += 1
            if self.k == len(self.word):
                self.count += 1
                self.k = self.back[self.k - 1]
        return self.count


if __name__ == "__main__":
    print(len(find_all("aaaa", "aa")))  # 1.
    print(copies("abcabcabc"), copies("abcabcab"), copies("abc"))
    print(turned("cdeab", "abcde"), turned("cdeba", "abcde"))
    print(all_borders("abacaba"))
    print(put_in_front("racecars"), put_in_front("abc"))
    counter = Counter("aa")
    print([counter.feed(piece) for piece in ("ba", "a", "ab")])
```

In exercise 5, a border of “the word, a strange sign, the word backwards” is a front part of the word that reads the same backwards. The strange sign makes sure that the border cannot become longer than the word.

</details>
