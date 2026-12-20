---
title: KMP String Search
description: Knuth-Morris-Pratt finds every occurrence of a pattern in a text in linear time. It never re-reads a letter of the text, because a small table tells it how far it can slide the pattern after a mismatch.
level: Intermediate
time: 20 min
prereqs:
  - /algorithms/lists/two-pointers/
  - /algorithms/string-based/distance-metrics/
next:
  - /algorithms/string-based/rabin-karp/
---

## The problem

You want every place where a short string, the **pattern**, occurs inside a longer one, the **text**. Find in a text editor, `grep`, scanning network traffic for a known signature, locating a gene motif in a DNA sequence: all the same question.

The obvious method works, and most of the time it's fast enough. But on some inputs it does a startling amount of repeated work, and on a stream of data it needs to keep old text around to re-read. KMP, published by Knuth, Morris and Pratt in 1977, fixes both: it reads each letter of the text once, moving forward only, and the total work is `O(n + m)` for a text of length `n` and a pattern of length `m`, whatever the input.

## Building the idea

### Step 1: The naive search

Line the pattern up under the start of the text and compare letter by letter. If every letter matches, report a match. Either way, slide the pattern one position right and start comparing again from the pattern's first letter.

```text
text:     a b a b c a b c a b a b a b d
pattern:  a b a b d                        mismatch at the 5th letter
pattern:    a b a b d                      slide by 1, start over
```

In the worst case each of the `n` positions compares up to `m` letters, so `O(n · m)`. That worst case is not exotic. Search for `aaaa…ab` in a long run of `a`s and every position matches almost the whole pattern before failing at the last letter.

### Step 2: A mismatch tells you what the text says

Look at the first attempt again. We matched `abab` and then failed on `c`. At that moment we know, without looking, that the last four letters of text were `abab`. The naive search throws that knowledge away, slides one step, and re-reads those letters to find out that `b` doesn't match `a`.

Instead, ask: given that the text just said `abab`, where could the next match possibly start? A match starting inside those four letters would need its beginning to agree with what the text already said. The only candidates are the places where a **suffix** of `abab` is also a **prefix** of the pattern.

### Step 3: Borders

A string that is both a proper prefix and a suffix of `s` is called a **border** of `s`. "Proper" means shorter than `s` itself.

```text
abab      borders: "ab"         (ab|ab)
aabaa     borders: "a", "aa"    (aa|b|aa)
abcd      borders: none
```

After matching `j` letters of the pattern and then failing, slide the pattern so that its longest border of `p[0..j-1]` lines up with the end of what was matched. Those letters are already known to match, so comparison continues from the next pattern letter while the text pointer stays exactly where it was.

For `abab`, the longest border is `ab`. So the pattern slides two places, the `ab` under `ab`, and the next comparison is `c` against `p[2] = a`. The text pointer never moved back.

Why the *longest* border? A shorter slide could skip a real match; a longer slide is not possible because there is no longer border. Sliding by the longest border is the smallest slide that could still succeed, so nothing is ever missed.

### Step 4: Precompute the borders

Borders depend only on the pattern, not on the text. So before searching, compute a table: `lps[j]` is the length of the longest border of `p[0..j]` ("longest proper prefix that is also a suffix").

```text
p:     a  b  a  b  d
lps:   0  0  1  2  0
```

Reading it: after matching `aba` (indexes 0 to 2) the longest border is `a`, length 1. After matching `abab`, it's `ab`, length 2. When a mismatch happens at `p[j]`, the new `j` is `lps[j − 1]`. If `j` is already 0, there is nothing to slide; just move to the next text letter.

### Step 5: Why it's linear

Each comparison either matches, which moves the text pointer `i` forward, or fails, which slides the pattern forward by at least one place. The text pointer only moves forward and stops at `n`. The pattern's start position `i − j` only moves forward and also stops near `n`. So there are at most about `2n` comparisons in total, no matter how repetitive the input.

### Step 6: Build the table the same way

Computing `lps` naively would take `O(m²)` or worse. The trick is to run the same algorithm with the pattern searching inside itself. Keep `k`, the length of the current border. For each new letter `p[i]`:

<div class="steps" markdown="1">

1. If `p[i] == p[k]`, the border grows by one: `k += 1`.
2. If not, fall back to the next shorter border, `k = lps[k − 1]`, and try again. A border of a border is a border, so these are exactly the candidates, longest first.
3. When `k` reaches 0 and still doesn't match, the border is empty.
4. Record `lps[i] = k`.

</div>

The same counting argument makes this `O(m)`: `k` grows by at most one per letter, and each fallback shrinks it.

### Step 7: Keep going after a match

When all `m` letters match, report the match and treat it like a mismatch: set `j = lps[m − 1]`. In `aaaa` the pattern `aa` occurs at 0, 1 and 2. Resetting `j` to 0 after the first match would miss the overlapping one at 1.

## Try it yourself

{% include viz.html type="kmp" %}

Worth trying:

1. Run **KMP search** with the defaults and watch the text pointer `i`. It only moves right. Then switch to **Naive search**, run the same input, and compare the comparison counts.
2. Search `aaaaaaaaaaab` for `aaab` with KMP, then switch to the naive search and run it again (switching keeps what you typed). The naive search makes 36 comparisons on 12 letters; KMP makes 20.
3. Search `abababab` for `abab` in KMP mode. After each match the pattern keeps `ab` and finds the overlapping match.
4. Switch to **Building the lps table** with `aabaaab` and watch the fallback at index 5: the border `aa` can't grow, so it drops to `a`, which can.

## Operations and their cost

For a text of length `n` and a pattern of length `m`:

| Step | Time | Extra memory |
| --- | --- | --- |
| Build the `lps` table | `O(m)` | `O(m)` |
| Search, given the table | `O(n)`, at most about `2n` comparisons | `O(1)` |
| Whole search | `O(n + m)` | `O(m)` |
| Naive search, for comparison | `O(n · m)` worst case | `O(1)` |

Two properties matter more than the big-O in practice. KMP **never moves backwards in the text**, so it can read from a stream without buffering. And its bound holds on **every** input, including ones built by an attacker to be slow.

## Implementation

The table builder, a search that reports overlapping matches, a classic second use of the table (finding a string's shortest repeating block), and a count of comparisons against the naive method.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def build_lps(p):
    """lps[i] = length of the longest proper prefix of p[:i+1]
    that is also a suffix of it (its longest "border")."""
    lps = [0] * len(p)
    k = 0                               # length of the current border
    for i in range(1, len(p)):
        while k > 0 and p[i] != p[k]:
            k = lps[k - 1]              # try the next shorter border
        if p[i] == p[k]:
            k += 1
        lps[i] = k
    return lps


def kmp_search(text, p):
    """Start index of every occurrence of p in text, overlaps included."""
    if not p:
        raise ValueError("empty pattern")
    lps = build_lps(p)
    found = []
    j = 0                               # letters of p matched so far
    for i, ch in enumerate(text):       # i only ever moves forward
        while j > 0 and ch != p[j]:
            j = lps[j - 1]              # slide the pattern, keep i
        if ch == p[j]:
            j += 1
        if j == len(p):
            found.append(i - j + 1)
            j = lps[j - 1]              # keep the overlap
    return found


def shortest_period(s):
    """Shortest block that repeats to make s (s itself if none)."""
    n = len(s)
    period = n - build_lps(s)[-1]
    return s[:period] if n % period == 0 else s


def count_naive(text, p):
    steps = 0
    for s in range(len(text) - len(p) + 1):
        for j in range(len(p)):
            steps += 1
            if text[s + j] != p[j]:
                break
    return steps


def count_kmp(text, p):
    lps, steps, j = build_lps(p), 0, 0
    for ch in text:
        while True:
            steps += 1
            if ch == p[j]:
                j += 1
                break
            if j == 0:
                break
            j = lps[j - 1]
        if j == len(p):
            j = lps[j - 1]
    return steps


if __name__ == "__main__":
    print("lps(aabaaab):", build_lps("aabaaab"))
    print("ababd in ababcabcabababd:", kmp_search("ababcabcabababd", "ababd"))
    print("aa in aaaa:", kmp_search("aaaa", "aa"))
    print("period of abcabcabc:", shortest_period("abcabcabc"))
    text, p = "a" * 1000 + "b", "a" * 99 + "b"
    print("comparisons, naive:", count_naive(text, p), "kmp:", count_kmp(text, p))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// lps[i] = length of the longest proper prefix of p[..=i]
/// that is also a suffix of it (its longest "border").
fn build_lps(p: &[u8]) -> Vec<usize> {
    let mut lps = vec![0; p.len()];
    let mut k = 0; // length of the current border
    for i in 1..p.len() {
        while k > 0 && p[i] != p[k] {
            k = lps[k - 1]; // try the next shorter border
        }
        if p[i] == p[k] {
            k += 1;
        }
        lps[i] = k;
    }
    lps
}

/// Start index of every occurrence of p in text, overlaps included.
fn kmp_search(text: &[u8], p: &[u8]) -> Vec<usize> {
    assert!(!p.is_empty(), "empty pattern");
    let lps = build_lps(p);
    let mut found = Vec::new();
    let mut j = 0; // letters of p matched so far
    for (i, &ch) in text.iter().enumerate() {
        while j > 0 && ch != p[j] {
            j = lps[j - 1]; // slide the pattern, keep i
        }
        if ch == p[j] {
            j += 1;
        }
        if j == p.len() {
            found.push(i + 1 - j);
            j = lps[j - 1]; // keep the overlap
        }
    }
    found
}

/// Shortest block that repeats to make s (s itself if none). ASCII only.
fn shortest_period(s: &str) -> &str {
    let n = s.len();
    let period = n - build_lps(s.as_bytes())[n - 1];
    if n % period == 0 { &s[..period] } else { s }
}

fn count_naive(text: &[u8], p: &[u8]) -> usize {
    let mut steps = 0;
    for s in 0..=text.len() - p.len() {
        for j in 0..p.len() {
            steps += 1;
            if text[s + j] != p[j] {
                break;
            }
        }
    }
    steps
}

fn count_kmp(text: &[u8], p: &[u8]) -> usize {
    let lps = build_lps(p);
    let (mut steps, mut j) = (0, 0);
    for &ch in text {
        loop {
            steps += 1;
            if ch == p[j] {
                j += 1;
                break;
            }
            if j == 0 {
                break;
            }
            j = lps[j - 1];
        }
        if j == p.len() {
            j = lps[j - 1];
        }
    }
    steps
}

fn main() {
    println!("lps(aabaaab): {:?}", build_lps(b"aabaaab"));
    println!("ababd in ababcabcabababd: {:?}", kmp_search(b"ababcabcabababd", b"ababd"));
    println!("aa in aaaa: {:?}", kmp_search(b"aaaa", b"aa"));
    println!("period of abcabcabc: {}", shortest_period("abcabcabc"));
    let text = format!("{}b", "a".repeat(1000));
    let p = format!("{}b", "a".repeat(99));
    println!(
        "comparisons, naive: {} kmp: {}",
        count_naive(text.as_bytes(), p.as_bytes()),
        count_kmp(text.as_bytes(), p.as_bytes())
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

// buildLPS: lps[i] = length of the longest proper prefix of p[:i+1]
// that is also a suffix of it (its longest "border").
func buildLPS(p string) []int {
	lps := make([]int, len(p))
	k := 0 // length of the current border
	for i := 1; i < len(p); i++ {
		for k > 0 && p[i] != p[k] {
			k = lps[k-1] // try the next shorter border
		}
		if p[i] == p[k] {
			k++
		}
		lps[i] = k
	}
	return lps
}

// kmpSearch returns the start of every occurrence of p in text, overlaps included.
func kmpSearch(text, p string) []int {
	if p == "" {
		panic("empty pattern")
	}
	lps := buildLPS(p)
	found := []int{}
	j := 0 // letters of p matched so far
	for i := 0; i < len(text); i++ { // i only ever moves forward
		for j > 0 && text[i] != p[j] {
			j = lps[j-1] // slide the pattern, keep i
		}
		if text[i] == p[j] {
			j++
		}
		if j == len(p) {
			found = append(found, i-j+1)
			j = lps[j-1] // keep the overlap
		}
	}
	return found
}

// shortestPeriod returns the shortest block that repeats to make s.
func shortestPeriod(s string) string {
	n := len(s)
	period := n - buildLPS(s)[n-1]
	if n%period == 0 {
		return s[:period]
	}
	return s
}

func countNaive(text, p string) int {
	steps := 0
	for s := 0; s <= len(text)-len(p); s++ {
		for j := 0; j < len(p); j++ {
			steps++
			if text[s+j] != p[j] {
				break
			}
		}
	}
	return steps
}

func countKMP(text, p string) int {
	lps := buildLPS(p)
	steps, j := 0, 0
	for i := 0; i < len(text); i++ {
		for {
			steps++
			if text[i] == p[j] {
				j++
				break
			}
			if j == 0 {
				break
			}
			j = lps[j-1]
		}
		if j == len(p) {
			j = lps[j-1]
		}
	}
	return steps
}

func show(xs []int) string {
	parts := make([]string, len(xs))
	for i, x := range xs {
		parts[i] = fmt.Sprint(x)
	}
	return "[" + strings.Join(parts, ", ") + "]"
}

func main() {
	fmt.Println("lps(aabaaab):", show(buildLPS("aabaaab")))
	fmt.Println("ababd in ababcabcabababd:", show(kmpSearch("ababcabcabababd", "ababd")))
	fmt.Println("aa in aaaa:", show(kmpSearch("aaaa", "aa")))
	fmt.Println("period of abcabcabc:", shortestPeriod("abcabcabc"))
	text := strings.Repeat("a", 1000) + "b"
	p := strings.Repeat("a", 99) + "b"
	fmt.Println("comparisons, naive:", countNaive(text, p), "kmp:", countKMP(text, p))
}
```

</div>
</div>

All three print:

```text
lps(aabaaab): [0, 1, 0, 1, 2, 2, 3]
ababd in ababcabcabababd: [10]
aa in aaaa: [0, 1, 2]
period of abcabcabc: abc
comparisons, naive: 90200 kmp: 1902
```

The last line is the point of the whole algorithm: on a text of 1,001 letters, the naive search makes over 90,000 comparisons and KMP fewer than 2,000.

The search loop here is written as "for each letter of the text, fall back until it fits", which is the same algorithm as the `while` loop in the visual, rearranged so the text pointer is the `for` variable.

### Mistakes that bite

- **Resetting `j` to 0 after a match.** It looks harmless and silently drops overlapping matches. Use `j = lps[m − 1]`.
- **Moving the text pointer on a fallback.** After `j = lps[j − 1]`, compare the *same* text letter again. Advancing `i` skips letters and misses matches.
- **Off-by-one in the table.** `lps[j]` describes `p[0..j]` inclusive, so after a mismatch at `p[j]` you look up `lps[j − 1]`, not `lps[j]`.
- **Forgetting the empty pattern.** `p[0]` doesn't exist. Decide what an empty pattern means (most libraries say "matches at 0") and handle it before the loop.
- **Mixing bytes and characters.** The Rust and Go versions compare bytes. For UTF-8 that is safe: a valid UTF-8 pattern can only match at character boundaries, because no character's encoding appears inside another's. The positions reported are byte offsets, though, not character counts.

## Where it is used

- **Streaming search.** KMP keeps only the pattern, its table and the single number `j`. Data can arrive in chunks of any size, from a socket or a file too big for memory, and the search state carries across chunk boundaries with no buffering. Finding the boundary line between parts of an HTTP file upload, which may be split across network packets, is exactly this problem.
- **Many patterns at once.** The Aho-Corasick algorithm (1975) is KMP's failure links generalized from one pattern to a tree of thousands. It powers `grep -F` with a list of words, virus scanners such as ClamAV, and intrusion-detection systems such as Snort that look for many attack signatures in network traffic.
- **String structure.** The `lps` table (often called the prefix function) answers questions on its own: a string's shortest period, as in the example, whether one string is a rotation of another (search for it in `a + a`), and the number of distinct borders.
- **Ideas inside library search.** Most standard libraries don't use plain KMP, but they use its descendants. Rust's `str::find`, glibc's `memmem` for long needles, and since 3.10 CPython's `str.find` for long patterns all use the Two-Way algorithm (Crochemore and Perrin, 1991), which keeps KMP's linear worst case while using constant extra memory.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- The text arrives as a stream and you can't go back to re-read it.
- You need a guaranteed bound because the input could be hostile, such as a server searching user-supplied text.
- Small alphabets with lots of repetition, such as DNA (`ACGT`) or binary data, where the naive search degrades.
- You need the table itself: periods, borders, rotations.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- A one-off search in ordinary text. Your language's built-in `find` is usually faster, thanks to SIMD scans and skip heuristics.
- Many patterns: run Aho-Corasick once rather than KMP once per pattern.
- Many searches over the same large text: build an index such as a suffix array instead.
- Approximate matches ("find `color` or `colour`"): KMP only does exact matching.

</div>
</div>

## Drawbacks

- **Reads every letter.** Boyer-Moore-style algorithms can skip ahead several letters at a time on natural-language text, so they often examine far fewer than `n` letters. KMP never does better than reading all `n`.
- **Branchy inner loop.** The fallback loop is hard for CPUs to predict and doesn't vectorize, so on typical inputs a simple search built on a fast `memchr` wins.
- **Extra memory** for the table: `O(m)`, which only matters for very long patterns.
- **Easy to get subtly wrong.** The off-by-ones above are common, and they tend to fail only on repetitive inputs that tests don't cover.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Fast search in everyday text | Your standard library's `find` / `Index` | Tuned hybrids, often SIMD, with good worst cases. |
| Long patterns, large alphabet | Boyer-Moore or Horspool | Skips ahead by up to `m` letters per step. |
| Linear worst case with O(1) memory | Two-Way algorithm | What Rust and glibc use for long needles. |
| Many patterns at once | Aho-Corasick | One pass over the text for all patterns. |
| Many patterns of one length, or plagiarism detection | [Rabin-Karp][rabin-karp] | Compare hashes of whole windows. |
| Many queries on one big text | Suffix array or FM-index | Index once, then each search is near `O(m)`. |
| "Close enough" matches | [Edit distance][edit-distance] or the Bitap algorithm | KMP is exact only. |

## Check yourself

<details class="check">
<summary>What is the lps table for "abacaba"?</summary>
<p>[0, 0, 1, 0, 1, 2, 3]. The full string ends with "aba", which is also how it starts.</p>
</details>

<details class="check">
<summary>After a mismatch, why is it safe to slide by the longest border rather than by one position?</summary>
<p>Any match that starts inside the letters already matched must begin with a prefix of the pattern that equals a suffix of what was matched: a border. The longest border gives the smallest slide that could still succeed, so every possible match at a smaller slide has already been ruled out.</p>
</details>

<details class="check">
<summary>Roughly how many comparisons can KMP make on a text of length n?</summary>
<p>At most about 2n. Every successful comparison moves the text pointer forward, and every failed one slides the pattern forward. Neither can move more than n times.</p>
</details>

<details class="check">
<summary>Using the lps table, what is the shortest period of "abababab"?</summary>
<p>lps of the whole string is 6, so the period is 8 − 6 = 2: "ab". 8 is a multiple of 2, so the string is "ab" repeated four times.</p>
</details>

<details class="check">
<summary>Why is KMP a good fit for searching data that arrives over a network in chunks?</summary>
<p>It never needs to look back at earlier text. The whole search state between chunks is one integer, j, so each chunk can be processed and discarded.</p>
</details>

[rabin-karp]: <{{ '/algorithms/string-based/rabin-karp/' | relative_url }}>
[edit-distance]: <{{ '/algorithms/string-based/distance-metrics/' | relative_url }}>
