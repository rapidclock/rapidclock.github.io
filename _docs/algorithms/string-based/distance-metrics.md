---
title: Edit and Hamming Distance
description: Two ways to measure how different two strings are. Hamming counts mismatched positions; Levenshtein edit distance counts the fewest inserts, deletes and replacements, computed with a dynamic-programming table.
level: Intermediate
time: 18 min
prereqs:
  - /algorithms/lists/two-pointers/
next:
  - /algorithms/string-based/kmp/
  - /algorithms/string-based/rabin-karp/
---

## The problem

You type "recieve" and the spell checker offers "receive". A search box finds "Dostoevsky" when you typed "Dostoyevsky". A genome tool reports that two DNA reads differ by two letters. A network card notices that a received byte doesn't match its checksum and knows exactly which bit flipped.

Each of these needs a number for "how different are these two strings?". There are two classic answers, and choosing the wrong one gives nonsense:

- **Hamming distance** counts the positions where two equal-length strings differ.
- **Edit distance** (Levenshtein distance) counts the fewest single-character insertions, deletions and replacements that turn one string into the other.

## Building the idea

### Step 1: Hamming distance compares position by position

Line the two strings up and count the positions that don't match:

```text
k a r o l i n
k a t h r i n
    ^ ^ ^        3 differences
```

It's one pass, `O(n)`, and it means something precise: the number of single-symbol errors needed to get from one to the other. Richard Hamming introduced it in 1950 for error-correcting codes. For bit strings it's even simpler: XOR the two numbers and count the 1 bits, which modern CPUs do in a single instruction.

### Step 2: See where Hamming breaks

Compare "kitten" with "itten". One letter was deleted, yet every position from then on is shifted:

```text
k i t t e n
i t t e n
```

Hamming distance isn't even defined here (the lengths differ), and for "kitten" vs "ittenk" it would say 6, every position wrong, for what a person sees as a single moved letter. Whenever text can gain or lose characters, Hamming is the wrong tool.

### Step 3: Count edits instead

Edit distance allows three operations, each costing 1: **insert** a character, **delete** a character, or **replace** one character with another. The distance is the smallest number of operations that turns the first string into the second. Vladimir Levenshtein defined it in 1965.

"kitten" → "sitting" takes 3: replace k with s, replace e with i, insert g. No sequence of 2 works.

### Step 4: Think only about the last letters

How do you find the *fewest* edits without trying every sequence? Look at the last letter of each string. Any optimal edit sequence ends in one of three ways:

<div class="steps" markdown="1">

1. **Delete** the last letter of the first string, after turning the rest of it into the second string.
2. **Insert** the last letter of the second string, after turning the first string into the rest of it.
3. **Keep or replace** the last letter (free if they already match, 1 if not), after turning the rest of one into the rest of the other.

</div>

Each option leaves a smaller version of the same question, about prefixes of the two strings. The answer is the cheapest of the three.

### Step 5: Fill a table instead of recursing

Written as plain recursion, those three options branch into an exponential number of calls, mostly re-solving the same prefix pairs. There are only `(m + 1) × (n + 1)` different prefix pairs, so compute each one once and store it in a table, `d[i][j]` = distance between the first `i` letters of `s` and the first `j` letters of `t`. This is **dynamic programming**.

The first row and column are easy: turning `i` letters into nothing takes `i` deletes. Every other cell needs only three neighbors: the one above (delete), the one to the left (insert) and the one diagonally up-left (keep or replace). Fill row by row and the answer lands in the bottom-right corner.

### Step 6: Walk back to get the edits

The table gives the distance. To get the actual edits, start at the corner and step to whichever neighbor produced the current value: diagonal for keep or replace, up for delete, left for insert. The path read forwards is an optimal **alignment** of the two strings.

### Step 7: Save memory when you only need the number

Each row only reads the row above it. If you don't need the edits, keep two rows and the memory drops from `O(m · n)` to `O(min(m, n))`. If you only care whether the distance is at most some small `k` (spell checking rarely wants suggestions more than 2 edits away), you only need cells within `k` of the diagonal, which brings the time down to `O(k · n)`.

## Try it yourself

{% include viz.html type="edit-distance" %}

Worth trying:

1. Run **kitten → sitting** and watch each cell read its three neighbors. At the end, the path back from the corner spells out the three edits.
2. Try **recieve → receive**. Swapping two adjacent letters costs 2 here, one replace for each.
3. Try a word against itself. The diagonal stays at 0 the whole way down.
4. Switch to **Hamming** with `karolin` and `kathrin`, then try two words of different lengths.

## Operations and their cost

For strings of length `m` and `n`:

| Measure | Time | Memory | Notes |
| --- | --- | --- | --- |
| Hamming distance | `O(n)` | `O(1)` | Equal lengths only. |
| Hamming on machine words | `O(1)` | `O(1)` | XOR, then count bits. |
| Edit distance, number only | `O(m · n)` | `O(min(m, n))` | Two rows of the table. |
| Edit distance with the edits | `O(m · n)` | `O(m · n)` | Full table for the walk back. |
| "Is the distance at most k?" | `O(k · n)` | `O(k)` | Only cells near the diagonal. |

The `O(m · n)` for edit distance is close to the best possible: in 2015 Backurs and Indyk showed that a substantially faster algorithm for the general case would disprove a widely believed hypothesis in complexity theory.

## Implementation

Hamming on strings and on bits, edit distance with two rows, the full table with the walk back, and a small spelling suggester built on top.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def hamming(a, b):
    if len(a) != len(b):
        raise ValueError("Hamming distance needs equal lengths")
    return sum(x != y for x, y in zip(a, b))


def hamming_bits(x, y):
    return (x ^ y).bit_count()          # 1 bits = positions that differ


def levenshtein(s, t):
    """Distance only, keeping two rows of the table."""
    if len(s) < len(t):
        s, t = t, s                     # make the row the shorter string
    prev = list(range(len(t) + 1))
    for i, a in enumerate(s, 1):
        cur = [i]
        for j, b in enumerate(t, 1):
            cur.append(min(prev[j] + 1,              # delete
                           cur[j - 1] + 1,           # insert
                           prev[j - 1] + (a != b)))  # keep or replace
        prev = cur
    return prev[-1]


def edits(s, t):
    """One shortest list of edits, from the full table."""
    m, n = len(s), len(t)
    d = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        d[i][0] = i
    for j in range(n + 1):
        d[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1,
                          d[i - 1][j - 1] + (s[i - 1] != t[j - 1]))
    ops, i, j = [], m, n
    while i or j:
        if i and j and d[i][j] == d[i - 1][j - 1] + (s[i - 1] != t[j - 1]):
            same = s[i - 1] == t[j - 1]
            ops.append(s[i - 1] if same else f"{s[i - 1]}->{t[j - 1]}")
            i, j = i - 1, j - 1
        elif i and d[i][j] == d[i - 1][j] + 1:
            ops.append(f"-{s[i - 1]}")
            i -= 1
        else:
            ops.append(f"+{t[j - 1]}")
            j -= 1
    return ops[::-1]


def main():
    print("hamming:", hamming("karolin", "kathrin"))
    print("hamming bits:", hamming_bits(0b1011101, 0b1001001))
    print("levenshtein:", levenshtein("kitten", "sitting"))
    print("edits:", " ".join(edits("kitten", "sitting")))

    typo = "recieve"
    words = ["receive", "relieve", "deceive", "recipe"]
    ranked = sorted(words, key=lambda w: (levenshtein(typo, w), w))
    print("suggestions:", ", ".join(f"{w}={levenshtein(typo, w)}" for w in ranked))


if __name__ == "__main__":
    main()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn hamming(a: &str, b: &str) -> Option<usize> {
    let (a, b): (Vec<char>, Vec<char>) = (a.chars().collect(), b.chars().collect());
    if a.len() != b.len() {
        return None; // only defined for equal lengths
    }
    Some(a.iter().zip(&b).filter(|(x, y)| x != y).count())
}

fn hamming_bits(x: u64, y: u64) -> u32 {
    (x ^ y).count_ones() // 1 bits = positions that differ
}

/// Distance only, keeping two rows of the table.
fn levenshtein(s: &str, t: &str) -> usize {
    let (mut s, mut t): (Vec<char>, Vec<char>) = (s.chars().collect(), t.chars().collect());
    if s.len() < t.len() {
        std::mem::swap(&mut s, &mut t); // make the row the shorter string
    }
    let mut prev: Vec<usize> = (0..=t.len()).collect();
    for (i, a) in s.iter().enumerate() {
        let mut cur = vec![i + 1];
        for (j, b) in t.iter().enumerate() {
            let replace = prev[j] + usize::from(a != b);
            cur.push((prev[j + 1] + 1).min(cur[j] + 1).min(replace));
        }
        prev = cur;
    }
    prev[t.len()]
}

/// One shortest list of edits, from the full table.
fn edits(s: &str, t: &str) -> Vec<String> {
    let (s, t): (Vec<char>, Vec<char>) = (s.chars().collect(), t.chars().collect());
    let (m, n) = (s.len(), t.len());
    let mut d = vec![vec![0usize; n + 1]; m + 1];
    for i in 0..=m {
        d[i][0] = i;
    }
    for j in 0..=n {
        d[0][j] = j;
    }
    for i in 1..=m {
        for j in 1..=n {
            let cost = usize::from(s[i - 1] != t[j - 1]);
            d[i][j] = (d[i - 1][j] + 1).min(d[i][j - 1] + 1).min(d[i - 1][j - 1] + cost);
        }
    }
    let (mut ops, mut i, mut j) = (Vec::new(), m, n);
    while i > 0 || j > 0 {
        if i > 0 && j > 0 && d[i][j] == d[i - 1][j - 1] + usize::from(s[i - 1] != t[j - 1]) {
            ops.push(if s[i - 1] == t[j - 1] { s[i - 1].to_string() } else { format!("{}->{}", s[i - 1], t[j - 1]) });
            i -= 1;
            j -= 1;
        } else if i > 0 && d[i][j] == d[i - 1][j] + 1 {
            ops.push(format!("-{}", s[i - 1]));
            i -= 1;
        } else {
            ops.push(format!("+{}", t[j - 1]));
            j -= 1;
        }
    }
    ops.reverse();
    ops
}

fn main() {
    println!("hamming: {}", hamming("karolin", "kathrin").unwrap());
    println!("hamming bits: {}", hamming_bits(0b1011101, 0b1001001));
    println!("levenshtein: {}", levenshtein("kitten", "sitting"));
    println!("edits: {}", edits("kitten", "sitting").join(" "));

    let typo = "recieve";
    let mut words = vec!["receive", "relieve", "deceive", "recipe"];
    words.sort_by_key(|w| (levenshtein(typo, w), *w));
    let ranked: Vec<String> = words.iter().map(|w| format!("{w}={}", levenshtein(typo, w))).collect();
    println!("suggestions: {}", ranked.join(", "));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"errors"
	"fmt"
	"math/bits"
	"sort"
	"strings"
)

func Hamming(a, b string) (int, error) {
	ra, rb := []rune(a), []rune(b)
	if len(ra) != len(rb) {
		return 0, errors.New("Hamming distance needs equal lengths")
	}
	count := 0
	for i := range ra {
		if ra[i] != rb[i] {
			count++
		}
	}
	return count, nil
}

func HammingBits(x, y uint64) int {
	return bits.OnesCount64(x ^ y) // 1 bits = positions that differ
}

// Levenshtein returns the distance only, keeping two rows of the table.
func Levenshtein(a, b string) int {
	s, t := []rune(a), []rune(b)
	if len(s) < len(t) {
		s, t = t, s // make the row the shorter string
	}
	prev := make([]int, len(t)+1)
	for j := range prev {
		prev[j] = j
	}
	for i, x := range s {
		cur := []int{i + 1}
		for j, y := range t {
			cost := 1
			if x == y {
				cost = 0
			}
			cur = append(cur, min(prev[j+1]+1, cur[j]+1, prev[j]+cost))
		}
		prev = cur
	}
	return prev[len(t)]
}

// Edits returns one shortest list of edits, from the full table.
func Edits(a, b string) []string {
	s, t := []rune(a), []rune(b)
	m, n := len(s), len(t)
	d := make([][]int, m+1)
	for i := range d {
		d[i] = make([]int, n+1)
		d[i][0] = i
	}
	for j := 0; j <= n; j++ {
		d[0][j] = j
	}
	cost := func(i, j int) int {
		if s[i-1] == t[j-1] {
			return 0
		}
		return 1
	}
	for i := 1; i <= m; i++ {
		for j := 1; j <= n; j++ {
			d[i][j] = min(d[i-1][j]+1, d[i][j-1]+1, d[i-1][j-1]+cost(i, j))
		}
	}
	var ops []string
	for i, j := m, n; i > 0 || j > 0; {
		switch {
		case i > 0 && j > 0 && d[i][j] == d[i-1][j-1]+cost(i, j):
			if cost(i, j) == 0 {
				ops = append(ops, string(s[i-1]))
			} else {
				ops = append(ops, fmt.Sprintf("%c->%c", s[i-1], t[j-1]))
			}
			i, j = i-1, j-1
		case i > 0 && d[i][j] == d[i-1][j]+1:
			ops = append(ops, "-"+string(s[i-1]))
			i--
		default:
			ops = append(ops, "+"+string(t[j-1]))
			j--
		}
	}
	for l, r := 0, len(ops)-1; l < r; l, r = l+1, r-1 {
		ops[l], ops[r] = ops[r], ops[l]
	}
	return ops
}

func main() {
	h, _ := Hamming("karolin", "kathrin")
	fmt.Println("hamming:", h)
	fmt.Println("hamming bits:", HammingBits(0b1011101, 0b1001001))
	fmt.Println("levenshtein:", Levenshtein("kitten", "sitting"))
	fmt.Println("edits:", strings.Join(Edits("kitten", "sitting"), " "))

	typo := "recieve"
	words := []string{"receive", "relieve", "deceive", "recipe"}
	sort.Slice(words, func(i, j int) bool {
		di, dj := Levenshtein(typo, words[i]), Levenshtein(typo, words[j])
		return di < dj || (di == dj && words[i] < words[j])
	})
	var ranked []string
	for _, w := range words {
		ranked = append(ranked, fmt.Sprintf("%s=%d", w, Levenshtein(typo, w)))
	}
	fmt.Println("suggestions:", strings.Join(ranked, ", "))
}
```

</div>
</div>

All three print:

```text
hamming: 3
hamming bits: 2
levenshtein: 3
edits: k->s i t t e->i n +g
suggestions: relieve=1, receive=2, recipe=2, deceive=3
```

Look at the last line. The intended word, "receive", comes second: swapping two neighboring letters costs two replacements in plain edit distance, while "relieve" needs only one. Spell checkers use the Damerau-Levenshtein variant, which counts a swap of adjacent letters as one edit, for exactly this reason.

### Mistakes that bite

- **Using Hamming on text that can shift.** One missing character and every later position mismatches. Hamming is for fixed-length codes, hashes and aligned data.
- **Off-by-one between table and string indexes.** Row `i` of the table is about the first `i` characters, so it compares `s[i − 1]`, not `s[i]`. Most bugs in this algorithm are here.
- **Comparing bytes instead of characters.** "café" is 4 characters but 5 bytes in UTF-8. Comparing byte strings makes one accented letter count as two edits. Convert to characters (or Unicode code points) first, as the Rust and Go versions do.
- **Using the full table when you only need the number.** For two 100,000-character strings the full table has 10 billion cells. Two rows have 200,000.
- **Assuming the edits are unique.** Several different edit lists can have the same minimal length. The walk back finds one of them, and which one depends on the tie-breaking order.

## Where it is used

- **Spell checking and fuzzy search.** Suggestions are dictionary words within a small edit distance of what was typed. Libraries usually avoid computing distance to every word, using tricks such as Peter Norvig's "generate all strings within 2 edits" approach, BK-trees, or Lucene's Levenshtein automata, which power fuzzy queries in Elasticsearch.
- **Bioinformatics.** Comparing DNA and protein sequences uses the same table with weighted costs. The Needleman-Wunsch (1970) and Smith-Waterman (1981) algorithms are this dynamic program with scores for matches, mismatches and gaps.
- **Diff tools.** `diff` and Git compare files line by line using a related measure with only inserts and deletes (the longest common subsequence), solved with Myers's algorithm, which is fast when the two files are similar.
- **Error-correcting codes.** Hamming distance between valid codewords determines how many bit errors a code can detect and correct. ECC memory and QR codes are designed around it.
- **Similarity hashing.** Perceptual image hashes and SimHash for near-duplicate documents produce bit strings that are compared by Hamming distance: a few differing bits means "nearly the same image" or "nearly the same page".
- **Record linkage.** Matching "Jon Smyth" to "John Smith" across databases combines edit distance with other string-similarity measures.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- **Hamming:** equal-length codes, hashes, bit vectors, or aligned sequences where nothing can be inserted.
- **Edit distance:** human-typed text, typos, names, short sequences where characters can be missing or extra.
- You need the actual edits or an alignment, not just a score.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- Comparing one string against millions. Computing the table for each is too slow; use an index (BK-tree, Levenshtein automaton, n-gram index) to avoid most comparisons.
- Long documents. `O(m · n)` on two 1 MB files is a trillion cells; use a diff algorithm built for similar inputs.
- Meaning rather than spelling. "car" and "automobile" are far apart by any edit distance.

</div>
</div>

## Drawbacks

- **Quadratic time** for edit distance, with no general way around it.
- **Every edit costs the same** by default. Real typos are not uniform: neighboring keys are more likely to be swapped, and in DNA some substitutions are more common. Weighted costs fix this but need data to choose the weights.
- **Swapped letters cost 2** in plain Levenshtein, as the example shows.
- **Not normalized.** A distance of 3 is huge between two 4-letter words and tiny between two 400-letter documents. Divide by length if you need a similarity score.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Adjacent swaps counted as one edit | Damerau-Levenshtein distance | Adds a fourth operation, transposition. |
| Line-by-line file comparison | Longest common subsequence via Myers's diff | Fast when the inputs mostly agree. |
| Fuzzy lookup in a large dictionary | BK-tree or Levenshtein automaton | Skip most words without computing their distance. |
| Exact occurrences of a pattern in text | [KMP][kmp] or [Rabin-Karp][rabin-karp] | Linear time; edit distance is overkill. |
| Similarity of long documents | Shingling with Jaccard similarity or MinHash | Scales to millions of documents. |

## Check yourself

<details class="check">
<summary>What is the Hamming distance between 1011101 and 1001001?</summary>
<p>2. XOR gives 0010100, which has two 1 bits.</p>
</details>

<details class="check">
<summary>What is the edit distance from "flaw" to "lawn", and what are the edits?</summary>
<p>2: delete the f, then insert n at the end.</p>
</details>

<details class="check">
<summary>Why does each cell of the table only need its three neighbors above, left and diagonal?</summary>
<p>Every optimal edit sequence ends with a delete, an insert, or a keep/replace of the last characters. Each of those leaves a pair of shorter prefixes, and those three prefix pairs are exactly the cells above, to the left and diagonally above-left.</p>
</details>

<details class="check">
<summary>You only need to know whether two strings are within edit distance 1. How can you avoid the full table?</summary>
<p>Only cells within 1 of the diagonal can hold values of 1 or less, so compute just those: about <code>3n</code> cells. Or compare the strings directly: skip the common prefix, then check whether the rest matches after skipping one character in either or both strings.</p>
</details>

[kmp]: <{{ '/algorithms/string-based/kmp/' | relative_url }}>
[rabin-karp]: <{{ '/algorithms/string-based/rabin-karp/' | relative_url }}>
