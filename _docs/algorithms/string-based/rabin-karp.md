---
title: Rabin-Karp
description: Rabin-Karp searches for a pattern by comparing hashes instead of letters. A rolling hash updates each window's fingerprint in constant time, which makes it easy to search for many patterns at once.
level: Intermediate
time: 18 min
prereqs:
  - /algorithms/lists/sliding-window/
  - /algorithms/string-based/kmp/
next:
  - /algorithms/string-based/distance-metrics/
---

## The problem

The naive search compares the pattern against every window of the text, letter by letter. Each comparison of a window costs up to `m` steps for a pattern of length `m`.

What if comparing a window cost one step? If each window had a short fingerprint, a single number, we could compare numbers instead of strings and only look at the letters when the numbers agree. Michael Rabin and Richard Karp turned this into an algorithm in 1987. The interesting part is not the hashing itself but how to get each window's fingerprint without re-reading the window.

It's rarely the fastest way to find one pattern. Its strength is elsewhere: finding many patterns in a single pass, and comparing arbitrary pieces of strings in constant time.

## Building the idea

### Step 1: Compare fingerprints, not strings

Give every string of length `m` a number, its hash, with one rule: equal strings get equal hashes. Then a window whose hash differs from the pattern's hash cannot be a match, and we can skip it without reading its letters.

If the hashes agree, the window might match. Then, and only then, compare the letters.

### Step 2: The catch is computing the hashes

A hash that reads all `m` letters of each window costs `m` per window, which is exactly what we were trying to avoid. We need a hash where the next window's value can be computed from the current one.

### Step 3: Treat the window as a number

Take the text `2359023141526739921` and windows of 5 digits. The first window is the number 23,590. The next window is 35,902. To get from one to the other:

<div class="steps" markdown="1">

1. Remove the leading digit's contribution: 23,590 − 2 · 10,000 = 3,590.
2. Shift everything one place left: 3,590 · 10 = 35,900.
3. Add the new digit: 35,900 + 2 = 35,902.

</div>

That's three arithmetic operations, whatever the window length. Letters work the same way: treat each character code as a digit in base 256 (or any base `B`). This is called a **rolling hash**, because it rolls along the text.

### Step 4: Keep the numbers small

A 20-letter window in base 256 is a 160-bit number. So keep only the remainder after dividing by some number `q`, the **modulus**. Addition, subtraction and multiplication all work on remainders: you can take the remainder at every step and get the same result as taking it once at the end. So the three-step roll still works, on small numbers.

With `q = 13`: `31415 mod 13 = 7`, and `23590 mod 13 = 8`. Rolling to the next window: `(8 − 2 · 3) · 10 + 2 = 22`, and `22 mod 13 = 9`. Check: `35902 mod 13 = 9`. The `3` there is `10,000 mod 13`, computed once up front.

### Step 5: Collisions are why you always check

Keeping only remainders means different windows can share a hash. In the example, the window `67399` also leaves remainder 7 mod 13, the same as the pattern. Comparing its letters shows it isn't a match. That's a **spurious hit**.

So a hash match only ever means "maybe". Skipping the letter check turns Rabin-Karp into an algorithm that is occasionally wrong. A large prime modulus such as `1,000,000,007` makes spurious hits rare, roughly one window in a billion for a well-behaved hash, so the checks cost almost nothing.

### Step 6: Why not just add up the letters?

Summing the letter codes also rolls easily: subtract the letter leaving, add the letter entering. But a sum ignores order, so `stop`, `spot`, `tops` and `pots` all get the same hash. On real text, anagrams and near-anagrams are common, and the spurious hits pile up. Multiplying by the base before adding makes each letter's position count, which is why Rabin-Karp uses the polynomial form.

### Step 7: Many patterns at once

Here is where Rabin-Karp shines. To look for a thousand different 8-letter patterns, put their hashes in a hash set. Roll through the text once, and for each window look its hash up in the set. That's one pass over the text, rather than a thousand separate searches.

## Try it yourself

{% include viz.html type="rabin-karp" %}

Worth trying:

1. Step through the **digits** example and check one rolled hash by hand using the "check" line under the formula. At window 12, `67399`, the hashes agree but the digits don't.
2. Change the modulus to `101` and run again. The spurious hit disappears.
3. Pick **Letters** and set the modulus to `7`. With only 7 possible hashes, three of the eight windows collide with `abra`.
4. Pick the **sum** hash. `tops`, `spot` and `pots` all collide with `stop`.

## Operations and their cost

For a text of length `n` and a pattern of length `m`:

| Step | Time | Notes |
| --- | --- | --- |
| Hash the pattern and the first window | `O(m)` | Also compute `B^(m−1) mod q` once. |
| Roll to the next window | `O(1)` | One subtract, one multiply, one add. |
| Expected total, one pattern | `O(n + m)` | Plus `O(m)` per real match to verify. |
| Worst case | `O(n · m)` | When almost every window is a hash hit. |
| `k` patterns of the same length | `O(n + k · m)` expected | One pass with a hash set. |
| Extra memory | `O(1)`, or `O(k)` for many patterns | |

The worst case happens in two ways: the text really does contain the pattern at almost every position (searching `aaaa…` for `aaa`), or an attacker who knows your base and modulus builds text full of collisions. Picking the base at random when the program starts defeats the second.

## Implementation

A single-pattern search that also counts spurious hits, and a multi-pattern search with a hash set. The demo runs the same search with a tiny modulus and a large one to show the difference.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
BASE = 256
MOD = 1_000_000_007          # a large prime


def hash_of(s, mod):
    h = 0
    for ch in s:
        h = (h * BASE + ord(ch)) % mod
    return h


def rabin_karp(text, p, mod=MOD):
    """Start of every occurrence of p in text, plus how many windows
    had the right hash but the wrong letters (spurious hits)."""
    n, m = len(text), len(p)
    if m == 0 or m > n:
        return [], 0
    high = pow(BASE, m - 1, mod)        # weight of a window's first letter
    hp, hw = hash_of(p, mod), hash_of(text[:m], mod)
    found, spurious = [], 0
    for s in range(n - m + 1):
        if hw == hp:
            if text[s:s + m] == p:       # always verify
                found.append(s)
            else:
                spurious += 1
        if s + m < n:                    # roll: drop text[s], add text[s+m]
            hw = (hw - ord(text[s]) * high) % mod
            hw = (hw * BASE + ord(text[s + m])) % mod
    return found, spurious


def find_any(text, patterns):
    """Every occurrence of any of several same-length patterns, in one pass."""
    m = len(patterns[0])
    wanted = {}                          # hash -> patterns with that hash
    for p in patterns:
        wanted.setdefault(hash_of(p, MOD), []).append(p)
    high = pow(BASE, m - 1, MOD)
    hw = hash_of(text[:m], MOD)
    hits = []
    for s in range(len(text) - m + 1):
        for p in wanted.get(hw, []):
            if text[s:s + m] == p:
                hits.append(f"{p}@{s}")
        if s + m < len(text):
            hw = (hw - ord(text[s]) * high) % MOD
            hw = (hw * BASE + ord(text[s + m])) % MOD
    return hits


if __name__ == "__main__":
    print("abra in abracadabra:", rabin_karp("abracadabra", "abra")[0])
    print("any of bra/cad/dab:", " ".join(find_any("abracadabra", ["bra", "cad", "dab"])))
    fox = "the quick brown fox jumps over the lazy dog"
    for q in (13, MOD):
        found, spurious = rabin_karp(fox, "the", mod=q)
        print(f"'the' with mod {q}: {found}, spurious hits: {spurious}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

const BASE: u64 = 256;
const MOD: u64 = 1_000_000_007; // a large prime

fn hash_of(s: &[u8], q: u64) -> u64 {
    s.iter().fold(0, |h, &c| (h * BASE + c as u64) % q)
}

fn pow_mod(mut b: u64, mut e: usize, q: u64) -> u64 {
    let mut r = 1 % q;
    b %= q;
    while e > 0 {
        if e & 1 == 1 {
            r = r * b % q;
        }
        b = b * b % q;
        e >>= 1;
    }
    r
}

/// Remove the first letter of the window and append `next`.
fn roll(hw: u64, first: u8, next: u8, high: u64, q: u64) -> u64 {
    let without = (hw + q - first as u64 * high % q) % q; // stay non-negative
    (without * BASE + next as u64) % q
}

/// Start of every occurrence of p in text, plus the number of spurious hits.
fn rabin_karp(text: &[u8], p: &[u8], q: u64) -> (Vec<usize>, usize) {
    let (n, m) = (text.len(), p.len());
    if m == 0 || m > n {
        return (vec![], 0);
    }
    let high = pow_mod(BASE, m - 1, q);
    let (hp, mut hw) = (hash_of(p, q), hash_of(&text[..m], q));
    let (mut found, mut spurious) = (Vec::new(), 0);
    for s in 0..=n - m {
        if hw == hp {
            if &text[s..s + m] == p {
                found.push(s); // always verify
            } else {
                spurious += 1;
            }
        }
        if s + m < n {
            hw = roll(hw, text[s], text[s + m], high, q);
        }
    }
    (found, spurious)
}

/// Every occurrence of any of several same-length patterns, in one pass.
fn find_any(text: &str, patterns: &[&str]) -> Vec<String> {
    let t = text.as_bytes();
    let m = patterns[0].len();
    let mut wanted: HashMap<u64, Vec<&str>> = HashMap::new();
    for &p in patterns {
        wanted.entry(hash_of(p.as_bytes(), MOD)).or_default().push(p);
    }
    let high = pow_mod(BASE, m - 1, MOD);
    let mut hw = hash_of(&t[..m], MOD);
    let mut hits = Vec::new();
    for s in 0..=t.len() - m {
        for p in wanted.get(&hw).into_iter().flatten() {
            if &t[s..s + m] == p.as_bytes() {
                hits.push(format!("{p}@{s}"));
            }
        }
        if s + m < t.len() {
            hw = roll(hw, t[s], t[s + m], high, MOD);
        }
    }
    hits
}

fn main() {
    println!("abra in abracadabra: {:?}", rabin_karp(b"abracadabra", b"abra", MOD).0);
    println!("any of bra/cad/dab: {}", find_any("abracadabra", &["bra", "cad", "dab"]).join(" "));
    let fox = b"the quick brown fox jumps over the lazy dog";
    for q in [13, MOD] {
        let (found, spurious) = rabin_karp(fox, b"the", q);
        println!("'the' with mod {q}: {found:?}, spurious hits: {spurious}");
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

const base = 256
const mod = 1_000_000_007 // a large prime

func hashOf(s string, q uint64) uint64 {
	var h uint64
	for i := 0; i < len(s); i++ {
		h = (h*base + uint64(s[i])) % q
	}
	return h
}

func powMod(b uint64, e int, q uint64) uint64 {
	r := 1 % q
	b %= q
	for ; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = r * b % q
		}
		b = b * b % q
	}
	return r
}

// roll removes the window's first letter and appends next.
func roll(hw uint64, first, next byte, high, q uint64) uint64 {
	without := (hw + q - uint64(first)*high%q) % q // stay non-negative
	return (without*base + uint64(next)) % q
}

// rabinKarp returns every match of p in text and the number of spurious hits.
func rabinKarp(text, p string, q uint64) ([]int, int) {
	n, m := len(text), len(p)
	found := []int{}
	if m == 0 || m > n {
		return found, 0
	}
	high := powMod(base, m-1, q)
	hp, hw := hashOf(p, q), hashOf(text[:m], q)
	spurious := 0
	for s := 0; s+m <= n; s++ {
		if hw == hp {
			if text[s:s+m] == p { // always verify
				found = append(found, s)
			} else {
				spurious++
			}
		}
		if s+m < n {
			hw = roll(hw, text[s], text[s+m], high, q)
		}
	}
	return found, spurious
}

// findAny reports every occurrence of any same-length pattern in one pass.
func findAny(text string, patterns []string) []string {
	m := len(patterns[0])
	wanted := map[uint64][]string{}
	for _, p := range patterns {
		h := hashOf(p, mod)
		wanted[h] = append(wanted[h], p)
	}
	high := powMod(base, m-1, mod)
	hw := hashOf(text[:m], mod)
	hits := []string{}
	for s := 0; s+m <= len(text); s++ {
		for _, p := range wanted[hw] {
			if text[s:s+m] == p {
				hits = append(hits, fmt.Sprintf("%s@%d", p, s))
			}
		}
		if s+m < len(text) {
			hw = roll(hw, text[s], text[s+m], high, mod)
		}
	}
	return hits
}

func show(xs []int) string {
	parts := make([]string, len(xs))
	for i, x := range xs {
		parts[i] = fmt.Sprint(x)
	}
	return "[" + strings.Join(parts, ", ") + "]"
}

func main() {
	found, _ := rabinKarp("abracadabra", "abra", mod)
	fmt.Println("abra in abracadabra:", show(found))
	fmt.Println("any of bra/cad/dab:", strings.Join(findAny("abracadabra", []string{"bra", "cad", "dab"}), " "))
	fox := "the quick brown fox jumps over the lazy dog"
	for _, q := range []uint64{13, mod} {
		found, spurious := rabinKarp(fox, "the", q)
		fmt.Printf("'the' with mod %d: %s, spurious hits: %d\n", q, show(found), spurious)
	}
}
```

</div>
</div>

All three print:

```text
abra in abracadabra: [0, 7]
any of bra/cad/dab: bra@1 cad@4 dab@6 bra@8
'the' with mod 13: [0, 31], spurious hits: 2
'the' with mod 1000000007: [0, 31], spurious hits: 0
```

With only 13 possible hash values, 2 of the 41 windows collide with `the` by accident. With a billion, none do. The answers are right either way, because every hash hit is checked.

### Mistakes that bite

- **Skipping the verification.** It passes every test with a big modulus and then fails, rarely and silently, in production. If you truly can't afford to verify, use two independent hashes and accept a tiny, known error rate, and say so in the code.
- **Negative remainders.** In Rust, Go, C and Java, `%` keeps the sign of the left side, so `(hw − x) % q` can be negative. Add `q` before taking the remainder, as the `roll` functions do. Python's `%` is always non-negative, which hides this bug when porting.
- **Overflow.** `hw · B` must fit in your integer type. With `q` around 10⁹ and `B = 256`, 64-bit integers are safe; with `q` around 10¹⁸ they are not.
- **Letting overflow be the modulus.** Using unsigned 64-bit wraparound as "mod 2⁶⁴" is fast and tempting, but strings built from the Thue-Morse sequence collide for every base. Use a prime modulus.
- **Recomputing `B^(m−1)` inside the loop.** It's the same for every window. Compute it once.

## Where it is used

- **Plagiarism detection.** Stanford's MOSS system and similar tools hash every `k`-word or `k`-token window of each document with a rolling hash, keep a sample of those fingerprints (the "winnowing" method), and report documents that share many of them. This is the many-patterns case at scale.
- **Backup and deduplication.** Tools such as restic, Borg and the LBFS file system split files into chunks where a rolling hash of the last few dozen bytes hits a chosen value. Inserting a byte near the start of a file only changes the chunks around it, so the rest still deduplicate. rsync uses a rolling checksum for a related job: finding blocks the other side already has.
- **Standard libraries.** Go's `strings.Index` falls back to Rabin-Karp when its fast brute-force search keeps failing, and `strings.LastIndex` uses it too, because it's simple and has a good average case.
- **Substring comparisons in constant time.** Store the hash of every prefix of a string. Then the hash of any substring can be computed in `O(1)`, so "are these two slices equal?" costs `O(1)` with high probability. This powers fast solutions to longest repeated substring and longest common substring, usually combined with binary search on the length.
- **Genomics.** Tools that index DNA by its `k`-mers, short fixed-length substrings, use rolling hashes such as ntHash to hash every `k`-mer of a long read in one pass.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- Many patterns of the same length, searched in one pass.
- Fingerprinting documents or files by their windows.
- Repeated "are these two substrings equal?" questions on the same string.
- Two-dimensional matching (finding a small image inside a big one) where rows and columns both roll.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- One pattern where you need a guaranteed worst case: [KMP][kmp] gives `O(n + m)` on every input.
- Patterns of many different lengths: each length needs its own rolling window. Use Aho-Corasick.
- Hostile input with a fixed, known hash: an attacker can force collisions. Randomize the base, or use a deterministic algorithm.
- Short patterns in ordinary text: the standard library's search is faster.

</div>
</div>

## Drawbacks

- **Probabilistic.** It's correct only because of the verification step, and fast only if collisions are rare.
- **Slower per letter** than a plain comparison: each step is a multiply, an add and a remainder, while a mismatch in the naive search is usually found on the first letter.
- **Quadratic worst case** if almost every window is a hash hit.
- **Numeric pitfalls**: overflow, negative remainders, and weak choices of modulus all produce wrong answers that are hard to reproduce.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| One pattern, guaranteed linear time | [KMP][kmp] or Two-Way | Deterministic `O(n + m)`. |
| Long patterns in natural text | Boyer-Moore or Horspool | Skips most of the text. |
| Many patterns of different lengths | Aho-Corasick | One automaton for all patterns. |
| Many searches on one fixed text | Suffix array or FM-index | Index once, query fast. |
| Near matches rather than exact ones | [Edit distance][edit-distance], or MinHash for whole documents | Hashing finds only exact windows. |

## Check yourself

<details class="check">
<summary>With q = 13 and hash("31415") = 7, what is the hash of the next window "14159"? (10⁴ mod 13 = 3.)</summary>
<p>(7 − 3 · 3) · 10 + 9 = −11, and −11 mod 13 = 2. Check: 14159 = 13 · 1089 + 2.</p>
</details>

<details class="check">
<summary>Why must the letters be compared after the hashes agree?</summary>
<p>Many different strings share each remainder, so equal hashes don't prove equal strings. Without the check, a spurious hit would be reported as a match.</p>
</details>

<details class="check">
<summary>Why is the sum of letter codes a poor hash for this job?</summary>
<p>It ignores order. Every rearrangement of the same letters, such as "stop", "spot" and "pots", gets the same hash, so real text produces many spurious hits.</p>
</details>

<details class="check">
<summary>You need to find any of 5,000 banned 10-letter phrases in a stream of chat messages. Why does Rabin-Karp suit this better than running KMP 5,000 times?</summary>
<p>Rabin-Karp hashes each 10-letter window once and checks it against a set of 5,000 hashes in constant time, so it reads the text once. KMP would read it 5,000 times, once per phrase.</p>
</details>

[kmp]: <{{ '/algorithms/string-based/kmp/' | relative_url }}>
[edit-distance]: <{{ '/algorithms/string-based/distance-metrics/' | relative_url }}>
