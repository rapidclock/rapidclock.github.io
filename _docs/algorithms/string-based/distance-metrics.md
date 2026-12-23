---
title: Edit and Hamming Distance
description: How different are two words? Count the letters you would have to change, insert or delete. A small table finds the answer, shows the changes themselves, corrects spelling, and turns out to be the heart of every diff tool.
level: Intermediate
time: 45 min
prereqs:
  - /data-structures/foundations/dynamic-array/
next:
  - /algorithms/dynamic-programming/grids-and-sequences/
  - /algorithms/string-based/kmp/
---

## The problem

Somebody types `recieve`. The word is not in the dictionary. What did they mean? Two versions of a file differ. Where? Two patients are called `Meyer` and `Meier`, with the same birthday. Is that one person or two?

A computer knows "equal" and "not equal". We need something in between: **how far apart** are two texts? As a number, so that you can say "closest" or "close enough".

There are two answers, a simple one and a good one.

## Building the idea

### Step 1: The simple one: count the places that differ

Write both below each other, and count:

```text
    k a r o l i n
    k a t h r i n
        ^ ^ ^          3 places differ
```

This is called the **Hamming distance**. It is one pass, and it is just right if letters can only be *wrong*, and never missing: bits on a line, or numbers from a sensor.

### Step 2: Where it fails

Leave out the first letter of `kitten`:

```text
    k i t t e n
    i t t e n
    ^ ^   ^ ^ ^
```

One letter is missing, and nearly every place is wrong, since **everything after it has moved**. Strictly, the Hamming distance is not even defined for different lengths. With text that people type, letters go missing all the time.

### Step 3: Count the edits

So count what you would *do* to turn one word into the other. Three things are allowed, and each counts as one:

- **replace** a letter,
- **delete** a letter,
- **insert** a letter.

`kitten` to `sitting` takes three: `k` becomes `s`, `e` becomes `i`, and a `g` is inserted. The **smallest** number that will do is the *edit distance*. It is also called the Levenshtein distance, after Vladimir Levenshtein, who described it in 1965.

But how do you know that it does not work with two? There are endless ways to edit. You cannot try them all.

### Step 4: Look only at the last letters

Here is the idea on which everything rests. Think about the **last** letter of both words, `n` and `g`. In the end, there are only three possibilities for what happens there:

1. The `n` is **deleted**. Before that, `kitte` had to become `sitting`.
2. The `g` is **inserted**. Before that, `kitten` had to become `sittin`.
3. The `n` **becomes** the `g`. Before that, `kitte` had to become `sittin`. (If both letters are equal, this costs nothing.)

Each is the same question with shorter words. If we knew these three answers, we would add to each of them what the last step costs: 1, 1, and in the third case 1 or nothing. Then we would take the smallest.

### Step 5: Do not ask the same thing twice

Asking three times, and each of those asks three times again: that would be millions of questions for two words of ten letters. But most of them are **the same question** again. There are only as many different ones as there are pairs of beginnings: 7 beginnings of `kitten` (with the empty one) times 8 beginnings of `sitting`. That is 56.

So make a table with 56 cells and fill it from the small to the large:

```text
           s  i  t  t  i  n  g
        0  1  2  3  4  5  6  7
    k   1  1  2  3  4  5  6  7
    i   2  2  1  2  3  4  5  6
    t   3  3  2  1  2  3  4  5
    t   4  4  3  2  1  2  3  4
    e   5  5  4  3  2  2  3  4
    n   6  6  5  4  3  3  2  3
```

The first row is easy: from nothing to `sit` takes 3 inserts. The first column is, too. And every other cell only looks at **three neighbours**: above (delete), left (insert), and diagonally above left (replace, or free if equal). In the corner at the bottom right is the answer.

This way of working, with small answers in a table to build larger ones, is called [dynamic programming](/algorithms/dynamic-programming/). It has a section of its own.

### Step 6: Read the edits from the table

The number alone is often not enough. *Which* edits are they? Start in the corner and go **backwards**. At each cell, ask: which neighbour did this number come from? Diagonally: replaced or equal. From above: deleted. From the left: inserted. At the top left, you have the whole list, last edit first.

### Step 7: You only need one row

Each row looks only at the one above it. If you want just the number, keep **one row** and overwrite it from left to right. For two texts of 10,000 letters, that is 10,000 numbers in place of a hundred million.

## What people get wrong

- **"Go from left to right and fix what does not fit."** At the first difference you do not know yet whether a letter is wrong, missing or too many. You need the rest of the word for that.
- **"The distance is the difference of the lengths."** That is only the smallest value it can have. `abc` and `xyz` have the same length and a distance of 3.
- **"3 is close."** With `kitten`, it is half of the word. With an address of 60 letters, it is a typing error. Set the number in relation to the length.
- **"Two swapped letters are one mistake."** To a person, yes. Here it is two, which you will see below.
- **"The first row is all zeros."** It counts the inserts. If it is all zeros, you have a different program, one that *searches* (see the exercises).

## Try it yourself

{% include viz.html type="edit-distance" %}

1. Run it with `kitten` and `sitting`. At each cell, guess the number before it appears.
2. At the end, follow the path back. Where does it leave the diagonal?
3. Compare `recieve` with `receive`. What is the distance?
4. Choose **Hamming (replace only)** with `kitten` and `itten`. What does it say?

## Operations and their cost

The texts have `n` and `m` letters.

| | Time | Memory |
| --- | --- | --- |
| Hamming distance | `O(n)` | Nothing |
| Edit distance, only the number | `O(n · m)` | One row |
| With the list of edits | `O(n · m)` | The whole table |
| Only if it is at most `k` | `O(n · k)` | One row |

`n · m` is nothing for words. For two books with a million letters each, it is a trillion cells. Nobody has found anything much better in general, and there are good reasons to believe that nobody will. But if the texts are *similar*, you only need the cells near the diagonal. That is what the last row means.

## Build it by hand

### Build 1: Hamming

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def hamming(a: str, b: str) -> int:
    if len(a) != len(b):
        raise ValueError("only for texts of the same length")
    return sum(x != y for x, y in zip(a, b))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn hamming(a: &str, b: &str) -> usize {
    assert_eq!(
        a.chars().count(),
        b.chars().count(),
        "only for texts of the same length"
    );
    a.chars().zip(b.chars()).filter(|(x, y)| x != y).count()
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func hamming(a, b string) (count int) {
	x, y := []rune(a), []rune(b)
	if len(x) != len(y) {
		panic("only for texts of the same length")
	}
	for i := range x {
		if x[i] != y[i] {
			count++
		}
	}
	return count
}
```

</div>
</div>

In Python, `x != y` is either `True` or `False`, and when you add them up, `True` counts as 1 and `False` as 0. You will see this again below.

### Build 2: The table

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def table(a: str, b: str) -> list[list[int]]:
    """rows[i][j]: how many edits from the first i letters of a to the first j of b."""
    rows = [list(range(len(b) + 1))]  # from nothing: insert all
    for i, x in enumerate(a, start=1):
        above, row = rows[-1], [i]  # to nothing: delete all
        for j, y in enumerate(b, start=1):
            row.append(min(above[j] + 1, row[j - 1] + 1, above[j - 1] + (x != y)))
        rows.append(row)
    return rows
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// rows[i][j]: how many edits from the first i letters of a to the first j of b.
fn table(a: &[char], b: &[char]) -> Vec<Vec<usize>> {
    let mut rows: Vec<Vec<usize>> = vec![(0..=b.len()).collect()]; // from nothing: insert all
    for (i, x) in a.iter().enumerate() {
        let (above, mut row) = (&rows[i], vec![i + 1]); // to nothing: delete all
        for (j, y) in b.iter().enumerate() {
            let replace = above[j] + usize::from(x != y);
            row.push(replace.min(above[j + 1] + 1).min(row[j] + 1));
        }
        rows.push(row);
    }
    rows
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// table: rows[i][j] is how many edits from the first i letters of a to the first j of b.
func table(a, b []rune) [][]int {
	rows := make([][]int, len(a)+1)
	for i := range rows {
		rows[i] = make([]int, len(b)+1)
		rows[i][0] = i // to nothing: delete all
	}
	for j := range rows[0] {
		rows[0][j] = j // from nothing: insert all
	}
	for i := 1; i <= len(a); i++ {
		for j := 1; j <= len(b); j++ {
			rows[i][j] = min(rows[i-1][j]+1, rows[i][j-1]+1, rows[i-1][j-1]+differ(a[i-1], b[j-1]))
		}
	}
	return rows
}

func differ(x, y rune) int {
	if x == y {
		return 0
	}
	return 1
}
```

</div>
</div>

The three values in `min` are Step 4: delete, insert, replace.

### Build 3: The list of edits

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def edits(a: str, b: str) -> list[str]:
    rows, i, j, steps = table(a, b), len(a), len(b), []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and rows[i][j] == rows[i - 1][j - 1] + (a[i - 1] != b[j - 1]):
            i, j = i - 1, j - 1
            if a[i] != b[j]:
                steps.append(f"{a[i]} becomes {b[j]}")
        elif i > 0 and rows[i][j] == rows[i - 1][j] + 1:
            i -= 1
            steps.append(f"delete {a[i]}")
        else:
            j -= 1
            steps.append(f"insert {b[j]}")
    return steps[::-1]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn edits(a: &str, b: &str) -> Vec<String> {
    let (a, b): (Vec<char>, Vec<char>) = (a.chars().collect(), b.chars().collect());
    let (rows, mut i, mut j) = (table(&a, &b), a.len(), b.len());
    let mut steps = Vec::new();
    while i > 0 || j > 0 {
        let same = |i: usize, j: usize| usize::from(a[i - 1] != b[j - 1]);
        if i > 0 && j > 0 && rows[i][j] == rows[i - 1][j - 1] + same(i, j) {
            (i, j) = (i - 1, j - 1);
            if a[i] != b[j] {
                steps.push(format!("{} becomes {}", a[i], b[j]));
            }
        } else if i > 0 && rows[i][j] == rows[i - 1][j] + 1 {
            i -= 1;
            steps.push(format!("delete {}", a[i]));
        } else {
            j -= 1;
            steps.push(format!("insert {}", b[j]));
        }
    }
    steps.reverse();
    steps
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func edits(first, second string) (steps []string) {
	a, b := []rune(first), []rune(second)
	rows, i, j := table(a, b), len(a), len(b)
	for i > 0 || j > 0 {
		switch {
		case i > 0 && j > 0 && rows[i][j] == rows[i-1][j-1]+differ(a[i-1], b[j-1]):
			i, j = i-1, j-1
			if a[i] != b[j] {
				steps = append(steps, fmt.Sprintf("%c becomes %c", a[i], b[j]))
			}
		case i > 0 && rows[i][j] == rows[i-1][j]+1:
			i--
			steps = append(steps, fmt.Sprintf("delete %c", a[i]))
		default:
			j--
			steps = append(steps, fmt.Sprintf("insert %c", b[j]))
		}
	}
	slices.Reverse(steps)
	return steps
}
```

</div>
</div>

### Build 4: With only one row

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def distance(a: str, b: str) -> int:
    """Only the number, with one row of memory."""
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, start=1):
        slanted, row[0] = row[0], i
        for j, y in enumerate(b, start=1):
            slanted, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, slanted + (x != y))
    return row[-1]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Only the number, with one row of memory.
fn distance(a: &str, b: &str) -> usize {
    let b: Vec<char> = b.chars().collect();
    let mut row: Vec<usize> = (0..=b.len()).collect();
    for (i, x) in a.chars().enumerate() {
        let mut slanted = std::mem::replace(&mut row[0], i + 1);
        for (j, &y) in b.iter().enumerate() {
            let best = (slanted + usize::from(x != y))
                .min(row[j] + 1)
                .min(row[j + 1] + 1);
            slanted = std::mem::replace(&mut row[j + 1], best);
        }
    }
    row[b.len()]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// distance is only the number, with one row of memory.
func distance(a, b string) int {
	letters := []rune(b)
	row := make([]int, len(letters)+1)
	for j := range row {
		row[j] = j
	}
	for i, x := range []rune(a) {
		slanted := row[0]
		row[0] = i + 1
		for j, y := range letters {
			best := min(row[j+1]+1, row[j]+1, slanted+differ(x, y))
			slanted, row[j+1] = row[j+1], best
		}
	}
	return row[len(letters)]
}
```

</div>
</div>

The difficulty lies in the diagonal. When we write into place `j`, we overwrite the value that the next place will need as "diagonally above left". So it is put aside first, in `slanted`.

### Check it

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
print("karolin, kathrin:", hamming("karolin", "kathrin"))
for row in table("kitten", "sitting"):
    print(*row)
print(", ".join(edits("kitten", "sitting")))
for a, b in [("kitten", "itten"), ("recieve", "receive"), ("", "abc"), ("same", "same")]:
    assert distance(a, b) == distance(b, a) == table(a, b)[-1][-1] == len(edits(a, b))
    print(f"'{a}' to '{b}': {distance(a, b)}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
println!("karolin, kathrin: {}", hamming("karolin", "kathrin"));
let chars = |text: &str| text.chars().collect::<Vec<char>>();
for row in table(&chars("kitten"), &chars("sitting")) {
    println!(
        "{}",
        row.iter()
            .map(usize::to_string)
            .collect::<Vec<_>>()
            .join(" ")
    );
}
println!("{}", edits("kitten", "sitting").join(", "));
for (a, b) in [
    ("kitten", "itten"),
    ("recieve", "receive"),
    ("", "abc"),
    ("same", "same"),
] {
    assert_eq!(distance(a, b), distance(b, a));
    assert_eq!(distance(a, b), edits(a, b).len());
    println!("'{a}' to '{b}': {}", distance(a, b));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
fmt.Println("karolin, kathrin:", hamming("karolin", "kathrin"))
for _, row := range table([]rune("kitten"), []rune("sitting")) {
	fmt.Println(strings.Trim(fmt.Sprint(row), "[]"))
}
fmt.Println(strings.Join(edits("kitten", "sitting"), ", "))
for _, pair := range [][2]string{{"kitten", "itten"}, {"recieve", "receive"}, {"", "abc"}, {"same", "same"}} {
	a, b := pair[0], pair[1]
	if distance(a, b) != distance(b, a) || distance(a, b) != len(edits(a, b)) {
		panic("they differ")
	}
	fmt.Printf("'%s' to '%s': %d\n", a, b, distance(a, b))
}
```

</div>
</div>
{% endraw %}

```text
karolin, kathrin: 3
0 1 2 3 4 5 6 7
1 1 2 3 4 5 6 7
2 2 1 2 3 4 5 6
3 3 2 1 2 3 4 5
4 4 3 2 1 2 3 4
5 5 4 3 2 2 3 4
6 6 5 4 3 3 2 3
k becomes s, e becomes i, insert g
'kitten' to 'itten': 1
'recieve' to 'receive': 2
'' to 'abc': 3
'same' to 'same': 0
```

The table is the one from Step 5. `recieve` to `receive` costs 2: `i` becomes `e`, and `e` becomes `i`.

**Break it on purpose.**

**Break 1: allow only replacing.** Remove the first two of the three values.

```text
0 1 2 3 4 5 6 7
1 1 2 3 4 5 6 7
2 2 1 3 4 4 6 7
3 3 3 1 3 5 5 7
4 4 4 3 1 4 6 6
5 5 5 5 4 2 5 7
6 6 6 6 6 5 2 6
insert s, k becomes i, i becomes t, t becomes i, e becomes n, n becomes g
```

Six edits in place of three. This version can only put the missing letter at the front, and then everything else sits one place off. It is the Hamming distance again, with the same weakness.

**Break 2: begin with zeros in the first row.**

```text
0 0 0 0 0 0 0 0
1 1 1 1 1 1 1 1
2 2 1 2 2 1 2 2
3 3 2 1 2 2 2 3
4 4 3 2 1 2 3 3
5 5 4 3 2 2 3 4
6 6 5 4 3 3 2 3
```

The inserts at the start are free now. That is wrong for this question. But it is the right answer to another one: "where in this long text is something similar to my word?" The start in the text should cost nothing then.

**Break 3: forget to put the diagonal aside.**

```text
AssertionError
```

The comparison with the full table catches it. With two ways to get the same number, always let them check each other.

## Implementation

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def hamming(a: str, b: str) -> int:
    if len(a) != len(b):
        raise ValueError("only for texts of the same length")
    return sum(x != y for x, y in zip(a, b))


def table(a: str, b: str) -> list[list[int]]:
    """rows[i][j]: how many edits from the first i letters of a to the first j of b."""
    rows = [list(range(len(b) + 1))]  # from nothing: insert all
    for i, x in enumerate(a, start=1):
        above, row = rows[-1], [i]  # to nothing: delete all
        for j, y in enumerate(b, start=1):
            row.append(min(above[j] + 1, row[j - 1] + 1, above[j - 1] + (x != y)))
        rows.append(row)
    return rows


def edits(a: str, b: str) -> list[str]:
    rows, i, j, steps = table(a, b), len(a), len(b), []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and rows[i][j] == rows[i - 1][j - 1] + (a[i - 1] != b[j - 1]):
            i, j = i - 1, j - 1
            if a[i] != b[j]:
                steps.append(f"{a[i]} becomes {b[j]}")
        elif i > 0 and rows[i][j] == rows[i - 1][j] + 1:
            i -= 1
            steps.append(f"delete {a[i]}")
        else:
            j -= 1
            steps.append(f"insert {b[j]}")
    return steps[::-1]


def distance(a: str, b: str) -> int:
    """Only the number, with one row of memory."""
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, start=1):
        slanted, row[0] = row[0], i
        for j, y in enumerate(b, start=1):
            slanted, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, slanted + (x != y))
    return row[-1]


if __name__ == "__main__":
    print("karolin, kathrin:", hamming("karolin", "kathrin"))
    for row in table("kitten", "sitting"):
        print(*row)
    print(", ".join(edits("kitten", "sitting")))
    for a, b in [("kitten", "itten"), ("recieve", "receive"), ("", "abc"), ("same", "same")]:
        assert distance(a, b) == distance(b, a) == table(a, b)[-1][-1] == len(edits(a, b))
        print(f"'{a}' to '{b}': {distance(a, b)}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn hamming(a: &str, b: &str) -> usize {
    assert_eq!(
        a.chars().count(),
        b.chars().count(),
        "only for texts of the same length"
    );
    a.chars().zip(b.chars()).filter(|(x, y)| x != y).count()
}

/// rows[i][j]: how many edits from the first i letters of a to the first j of b.
fn table(a: &[char], b: &[char]) -> Vec<Vec<usize>> {
    let mut rows: Vec<Vec<usize>> = vec![(0..=b.len()).collect()]; // from nothing: insert all
    for (i, x) in a.iter().enumerate() {
        let (above, mut row) = (&rows[i], vec![i + 1]); // to nothing: delete all
        for (j, y) in b.iter().enumerate() {
            let replace = above[j] + usize::from(x != y);
            row.push(replace.min(above[j + 1] + 1).min(row[j] + 1));
        }
        rows.push(row);
    }
    rows
}

fn edits(a: &str, b: &str) -> Vec<String> {
    let (a, b): (Vec<char>, Vec<char>) = (a.chars().collect(), b.chars().collect());
    let (rows, mut i, mut j) = (table(&a, &b), a.len(), b.len());
    let mut steps = Vec::new();
    while i > 0 || j > 0 {
        let same = |i: usize, j: usize| usize::from(a[i - 1] != b[j - 1]);
        if i > 0 && j > 0 && rows[i][j] == rows[i - 1][j - 1] + same(i, j) {
            (i, j) = (i - 1, j - 1);
            if a[i] != b[j] {
                steps.push(format!("{} becomes {}", a[i], b[j]));
            }
        } else if i > 0 && rows[i][j] == rows[i - 1][j] + 1 {
            i -= 1;
            steps.push(format!("delete {}", a[i]));
        } else {
            j -= 1;
            steps.push(format!("insert {}", b[j]));
        }
    }
    steps.reverse();
    steps
}

/// Only the number, with one row of memory.
fn distance(a: &str, b: &str) -> usize {
    let b: Vec<char> = b.chars().collect();
    let mut row: Vec<usize> = (0..=b.len()).collect();
    for (i, x) in a.chars().enumerate() {
        let mut slanted = std::mem::replace(&mut row[0], i + 1);
        for (j, &y) in b.iter().enumerate() {
            let best = (slanted + usize::from(x != y))
                .min(row[j] + 1)
                .min(row[j + 1] + 1);
            slanted = std::mem::replace(&mut row[j + 1], best);
        }
    }
    row[b.len()]
}

fn main() {
    println!("karolin, kathrin: {}", hamming("karolin", "kathrin"));
    let chars = |text: &str| text.chars().collect::<Vec<char>>();
    for row in table(&chars("kitten"), &chars("sitting")) {
        println!(
            "{}",
            row.iter()
                .map(usize::to_string)
                .collect::<Vec<_>>()
                .join(" ")
        );
    }
    println!("{}", edits("kitten", "sitting").join(", "));
    for (a, b) in [
        ("kitten", "itten"),
        ("recieve", "receive"),
        ("", "abc"),
        ("same", "same"),
    ] {
        assert_eq!(distance(a, b), distance(b, a));
        assert_eq!(distance(a, b), edits(a, b).len());
        println!("'{a}' to '{b}': {}", distance(a, b));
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

func hamming(a, b string) (count int) {
	x, y := []rune(a), []rune(b)
	if len(x) != len(y) {
		panic("only for texts of the same length")
	}
	for i := range x {
		if x[i] != y[i] {
			count++
		}
	}
	return count
}

// table: rows[i][j] is how many edits from the first i letters of a to the first j of b.
func table(a, b []rune) [][]int {
	rows := make([][]int, len(a)+1)
	for i := range rows {
		rows[i] = make([]int, len(b)+1)
		rows[i][0] = i // to nothing: delete all
	}
	for j := range rows[0] {
		rows[0][j] = j // from nothing: insert all
	}
	for i := 1; i <= len(a); i++ {
		for j := 1; j <= len(b); j++ {
			rows[i][j] = min(rows[i-1][j]+1, rows[i][j-1]+1, rows[i-1][j-1]+differ(a[i-1], b[j-1]))
		}
	}
	return rows
}

func differ(x, y rune) int {
	if x == y {
		return 0
	}
	return 1
}

func edits(first, second string) (steps []string) {
	a, b := []rune(first), []rune(second)
	rows, i, j := table(a, b), len(a), len(b)
	for i > 0 || j > 0 {
		switch {
		case i > 0 && j > 0 && rows[i][j] == rows[i-1][j-1]+differ(a[i-1], b[j-1]):
			i, j = i-1, j-1
			if a[i] != b[j] {
				steps = append(steps, fmt.Sprintf("%c becomes %c", a[i], b[j]))
			}
		case i > 0 && rows[i][j] == rows[i-1][j]+1:
			i--
			steps = append(steps, fmt.Sprintf("delete %c", a[i]))
		default:
			j--
			steps = append(steps, fmt.Sprintf("insert %c", b[j]))
		}
	}
	slices.Reverse(steps)
	return steps
}

// distance is only the number, with one row of memory.
func distance(a, b string) int {
	letters := []rune(b)
	row := make([]int, len(letters)+1)
	for j := range row {
		row[j] = j
	}
	for i, x := range []rune(a) {
		slanted := row[0]
		row[0] = i + 1
		for j, y := range letters {
			best := min(row[j+1]+1, row[j]+1, slanted+differ(x, y))
			slanted, row[j+1] = row[j+1], best
		}
	}
	return row[len(letters)]
}

func main() {
	fmt.Println("karolin, kathrin:", hamming("karolin", "kathrin"))
	for _, row := range table([]rune("kitten"), []rune("sitting")) {
		fmt.Println(strings.Trim(fmt.Sprint(row), "[]"))
	}
	fmt.Println(strings.Join(edits("kitten", "sitting"), ", "))
	for _, pair := range [][2]string{{"kitten", "itten"}, {"recieve", "receive"}, {"", "abc"}, {"same", "same"}} {
		a, b := pair[0], pair[1]
		if distance(a, b) != distance(b, a) || distance(a, b) != len(edits(a, b)) {
			panic("they differ")
		}
		fmt.Printf("'%s' to '%s': %d\n", a, b, distance(a, b))
	}
}
```

</div>
</div>
{% endraw %}

The Rust and Go versions first turn the text into a list of characters. Otherwise they would compare bytes, and an `é` would count as two edits.

## In your standard library

| | |
| --- | --- |
| Python | `difflib.get_close_matches("recieve", words)` suggests words. It uses a different measure of similarity, not the edit distance. `difflib.unified_diff` compares files. |
| Rust, Go | Nothing. For Rust, there is the package `strsim`. |
| Databases | PostgreSQL has `levenshtein(a, b)` in the extension `fuzzystrmatch`. |

## Put it to work

### Did you mean …?

*Someone types a word that is not in the dictionary. Suggest similar ones, with at most two edits.*

Measure the distance to each word. Two shortcuts save most of the work:

- If the lengths differ by more than 2, the distance is more than 2.
- If the smallest number in a row is more than 2, the end can only be worse. Stop.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
WORDS = "algorithm rhythm logarithm receive relieve recipe believe necessary accessory".split()


def distance(a: str, b: str, limit: int) -> int | None:
    """None as soon as it is clear that it will be more than limit."""
    if abs(len(a) - len(b)) > limit:
        return None
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, start=1):
        slanted, row[0] = row[0], i
        for j, y in enumerate(b, start=1):
            slanted, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, slanted + (x != y))
        if min(row) > limit:
            return None  # from here on it only gets worse
    return row[-1] if row[-1] <= limit else None


def suggest(typed: str, limit: int = 2) -> list[str]:
    close = [(distance(typed, word, limit), word) for word in WORDS]
    return [word for edits, word in sorted(pair for pair in close if pair[0] is not None)]


if __name__ == "__main__":
    for typed in ("algorythm", "recieve", "neccesary", "banana"):
        print(f"{typed}: did you mean {' or '.join(suggest(typed)) or '... no idea'}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const WORDS: [&str; 9] = [
    "algorithm",
    "rhythm",
    "logarithm",
    "receive",
    "relieve",
    "recipe",
    "believe",
    "necessary",
    "accessory",
];

/// None as soon as it is clear that it will be more than limit.
fn distance(a: &str, b: &str, limit: usize) -> Option<usize> {
    let b: Vec<char> = b.chars().collect();
    if a.chars().count().abs_diff(b.len()) > limit {
        return None;
    }
    let mut row: Vec<usize> = (0..=b.len()).collect();
    for (i, x) in a.chars().enumerate() {
        let mut slanted = std::mem::replace(&mut row[0], i + 1);
        for (j, &y) in b.iter().enumerate() {
            let best = (slanted + usize::from(x != y))
                .min(row[j] + 1)
                .min(row[j + 1] + 1);
            slanted = std::mem::replace(&mut row[j + 1], best);
        }
        if *row.iter().min()? > limit {
            return None; // from here on it only gets worse
        }
    }
    row.pop().filter(|&edits| edits <= limit)
}

fn suggest(typed: &str, limit: usize) -> Vec<&'static str> {
    let close = WORDS
        .iter()
        .filter_map(|word| Some((distance(typed, word, limit)?, *word)));
    let mut close: Vec<_> = close.collect();
    close.sort();
    close.into_iter().map(|(_, word)| word).collect()
}

fn main() {
    for typed in ["algorythm", "recieve", "neccesary", "banana"] {
        let words = suggest(typed, 2).join(" or ");
        let words = if words.is_empty() {
            "... no idea"
        } else {
            &words
        };
        println!("{typed}: did you mean {words}");
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"cmp"
	"fmt"
	"slices"
	"strings"
)

var words = strings.Fields("algorithm rhythm logarithm receive relieve recipe believe necessary accessory")

// distance says false as soon as it is clear that it will be more than limit.
func distance(a, b string, limit int) (int, bool) {
	from, to := []rune(a), []rune(b)
	if max(len(from)-len(to), len(to)-len(from)) > limit {
		return 0, false
	}
	row := make([]int, len(to)+1)
	for j := range row {
		row[j] = j
	}
	for i, x := range from {
		slanted := row[0]
		row[0] = i + 1
		for j, y := range to {
			replace := slanted
			if x != y {
				replace++
			}
			slanted, row[j+1] = row[j+1], min(row[j+1]+1, row[j]+1, replace)
		}
		if slices.Min(row) > limit {
			return 0, false // from here on it only gets worse
		}
	}
	return row[len(to)], row[len(to)] <= limit
}

func suggest(typed string, limit int) (close []string) {
	edits := map[string]int{}
	for _, word := range words {
		if d, ok := distance(typed, word, limit); ok {
			edits[word] = d
			close = append(close, word)
		}
	}
	slices.SortFunc(close, func(a, b string) int {
		return cmp.Or(cmp.Compare(edits[a], edits[b]), cmp.Compare(a, b))
	})
	return close
}

func main() {
	for _, typed := range []string{"algorythm", "recieve", "neccesary", "banana"} {
		found := cmp.Or(strings.Join(suggest(typed, 2), " or "), "... no idea")
		fmt.Printf("%s: did you mean %s\n", typed, found)
	}
}
```

</div>
</div>

```text
algorythm: did you mean algorithm
recieve: did you mean relieve or believe or receive or recipe
neccesary: did you mean necessary
banana: did you mean ... no idea
```

Look at the second line. `receive` comes only third! `relieve` is closer, with one replaced letter, while swapping two letters counts as two edits. A person would never see it like that. **A distance is only as good as the errors that it knows.**

Real spelling correction therefore allows a fourth edit, *swap two neighbours* (exercise 3), and prefers common words to rare ones. And it does not compare with all 100,000 words. It walks through a [trie](/data-structures/trees/trie/), and carries one row of the table along each branch. Words that begin the same way share the work.

**Turn the search round.** Sometimes there is a much shorter way. A shop has two million product codes with 8 characters, such as `K7QM20XA`. Somebody types one of them, and a single character is wrong. Do you have to compare it with two million codes?

No. Ask what the right code *can* be. One of 8 places is wrong, and at this place stands one of the 35 other characters. That makes only 8 · 35 = **280 candidates**. Make all of them, and look up each one in a [hash table](/data-structures/hashing/hash-table/) with the codes. That takes less than a thousandth of a second, no matter how many codes there are.

So before you compare one thing with a million others, count how many answers there could be. This only works if there are few: with two wrong characters, it is already 34,300, and with long words and missing letters, it is hopeless.

### What has changed in this file?

*Compare two versions of a program and show which lines were removed and which were added.*

Again there is a table with one cell for each pair of places, but with **lines** in place of letters. And two things are different. Replacing is not allowed, only deleting and inserting. Then the smallest number of edits means: **keep as many lines as possible**. So this time, the table counts what is *kept*, and the **larger** number wins.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
OLD = """def area(r):
    pi = 3.14
    return pi * r * r

print(area(2))"""
NEW = """import math

def area(r):
    return math.pi * r * r

print(area(2))"""


def diff(old: list[str], new: list[str]) -> list[str]:
    """Only deleting and inserting whole lines, and as little of it as possible."""
    n, m = len(old), len(new)
    # same[i][j]: how many lines can be kept from old[i:] and new[j:]
    same = [[0] * (m + 1) for _ in range(n + 1)]
    for i in reversed(range(n)):
        for j in reversed(range(m)):
            if old[i] == new[j]:
                same[i][j] = same[i + 1][j + 1] + 1
            else:
                same[i][j] = max(same[i + 1][j], same[i][j + 1])
    out, i, j = [], 0, 0
    while i < n or j < m:
        if i < n and j < m and old[i] == new[j]:
            out.append("  " + old[i])
            i, j = i + 1, j + 1
        elif j == m or (i < n and same[i + 1][j] >= same[i][j + 1]):
            out.append("- " + old[i])
            i += 1
        else:
            out.append("+ " + new[j])
            j += 1
    return out


if __name__ == "__main__":
    for line in diff(OLD.splitlines(), NEW.splitlines()):
        print("|" + line)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const OLD: &str = "\
def area(r):
    pi = 3.14
    return pi * r * r

print(area(2))";
const NEW: &str = "\
import math

def area(r):
    return math.pi * r * r

print(area(2))";

/// Only deleting and inserting whole lines, and as little of it as possible.
fn diff(old: &[&str], new: &[&str]) -> Vec<String> {
    let (n, m) = (old.len(), new.len());
    // same[i][j]: how many lines can be kept from old[i..] and new[j..]
    let mut same = vec![vec![0; m + 1]; n + 1];
    for i in (0..n).rev() {
        for j in (0..m).rev() {
            same[i][j] = if old[i] == new[j] {
                same[i + 1][j + 1] + 1
            } else {
                same[i + 1][j].max(same[i][j + 1])
            };
        }
    }
    let (mut out, mut i, mut j) = (Vec::new(), 0, 0);
    while i < n || j < m {
        if i < n && j < m && old[i] == new[j] {
            out.push(format!("  {}", old[i]));
            (i, j) = (i + 1, j + 1);
        } else if j == m || (i < n && same[i + 1][j] >= same[i][j + 1]) {
            out.push(format!("- {}", old[i]));
            i += 1;
        } else {
            out.push(format!("+ {}", new[j]));
            j += 1;
        }
    }
    out
}

fn main() {
    let (old, new): (Vec<_>, Vec<_>) = (OLD.lines().collect(), NEW.lines().collect());
    for line in diff(&old, &new) {
        println!("|{line}");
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

const before = `def area(r):
    pi = 3.14
    return pi * r * r

print(area(2))`
const after = `import math

def area(r):
    return math.pi * r * r

print(area(2))`

// diff: only deleting and inserting whole lines, and as little of it as possible.
func diff(old, new []string) (out []string) {
	n, m := len(old), len(new)
	// same[i][j]: how many lines can be kept from old[i:] and new[j:]
	same := make([][]int, n+1)
	for i := range same {
		same[i] = make([]int, m+1)
	}
	for i := n - 1; i >= 0; i-- {
		for j := m - 1; j >= 0; j-- {
			if old[i] == new[j] {
				same[i][j] = same[i+1][j+1] + 1
			} else {
				same[i][j] = max(same[i+1][j], same[i][j+1])
			}
		}
	}
	i, j := 0, 0
	for i < n || j < m {
		switch {
		case i < n && j < m && old[i] == new[j]:
			out = append(out, "  "+old[i])
			i, j = i+1, j+1
		case j == m || (i < n && same[i+1][j] >= same[i][j+1]):
			out = append(out, "- "+old[i])
			i++
		default:
			out = append(out, "+ "+new[j])
			j++
		}
	}
	return out
}

func main() {
	for _, line := range diff(strings.Split(before, "\n"), strings.Split(after, "\n")) {
		fmt.Println("|" + line)
	}
}
```

</div>
</div>

```text
|+ import math
|+ 
|  def area(r):
|-     pi = 3.14
|-     return pi * r * r
|+     return math.pi * r * r
|  
|  print(area(2))
```

You see this every day, in `git diff` and in code reviews. The program fills the table from the end to the start. Then the list can be read off from the front, and need not be turned round.

Git uses a cleverer order (by Eugene Myers, 1986), which only looks at cells near the diagonal. If two files have 10,000 lines and three of them have changed, it is done almost at once. The question that it answers is the same.

## Where it is used

- **Spelling correction**, search boxes ("did you mean"), and input on phones.
- **Version control**: `diff`, `git`, and merging.
- **Biology.** Comparing genes is the same table, with other costs: some letters are replaced more easily than others. There, it is called Needleman-Wunsch.
- **Speech recognition.** The quality is measured as the number of wrong words: an edit distance with words in place of letters.
- **Duplicates in data**: names and addresses that are nearly the same.
- **Hamming distance**: error correction in memory chips and in transmission, and comparing pictures by a fingerprint.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Short texts with typing errors.
- You need the changes themselves, and not only a number.
- Sequences of anything: lines, words, notes, steps.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- **Meaning.** `car` and `cat` are close, `car` and `automobile` are far apart. That needs [embeddings](/ai/neural-networks/embeddings/).
- Sound. `Meyer` and `Meier` are better compared by how they are pronounced.
- Words in another order. "John Smith" and "Smith, John" are far apart. Sort the words first.
- Long, very different texts.

</div>
</div>

## Drawbacks

- **Quadratic.** Twice the length means four times the work.
- **All edits cost the same.** An `a` that became an `s`, its neighbour on the keyboard, counts as much as an `a` that became a `7`. You can give each pair its own cost.
- **You cannot sort by it.** There is no index in an ordinary database that finds "all within distance 2".

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Same length, only wrong letters | Hamming distance | One pass. |
| Long texts: how similar are they roughly? | Count common pieces of three letters | Needs no table, and works with an index. |
| Exactly the same? | A hash | One number each. |
| The same meaning | Embeddings | Compares meaning and not letters. |
| Is this long passage in both? | [Rabin-Karp](/algorithms/string-based/rabin-karp/) | One pass per length. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "with typing errors", "did you mean …?" | How many small changes lie in between? |
| "what has changed between the two versions?" | The way through the table is the list of changes. |
| "what do both have in common, in the same order?" | The same table, counted the other way round. |

**Change one sentence.** "In how many digits do these two card numbers differ?" Same length, place by place: count. "One of them may have a digit *missing*." Then everything behind it is shifted, and that is the edit distance.

**The question that decides.** If one letter is missing at the front, should the rest still count as equal? If yes, you need the table.

## Check yourself

<details class="check">
<summary>What is the edit distance between <code>sunday</code> and <code>saturday</code>?</summary>
<p>3. Insert <code>a</code> and <code>t</code>, and replace <code>n</code> by <code>r</code>.</p>
</details>

<details class="check">
<summary>A cell has 4 above it, 3 to the left, and 3 diagonally. The letters are equal. What goes into it?</summary>
<p>3. The options are 5, 4 and 3 + 0.</p>
</details>

<details class="check">
<summary>Is the distance from <code>a</code> to <code>b</code> always the same as from <code>b</code> to <code>a</code>?</summary>
<p>Yes, since each edit can be undone: an insert by a delete, and a replacement by the opposite one.</p>
</details>

<details class="check">
<summary>What is the largest distance that two words with 4 and 7 letters can have?</summary>
<p>7. Replace four and insert three.</p>
</details>

<details class="check">
<summary>Why can there be several lists of edits with the same length?</summary>
<p>If two of the three neighbours give the same smallest value, both ways are equally good. From <code>ab</code> to <code>ba</code>, you can replace twice, or delete the <code>a</code> and insert it at the end.</p>
</details>

## Practice

The expected results are in brackets.

1. **Exactly one edit?** Say whether two words are exactly one edit apart, in one pass and without a table. (`cat` with `cart`, `cut` and `at`: yes. `cat` with `cat` and `dog`: no)
2. **Keep as much as possible.** What is the longest sequence of letters that occurs in both words in this order, not necessarily side by side? (For `kitten` and `sitting`: `ittn`)
3. **Swapped neighbours** should count as one edit. (`recieve` and `receive`: 1, and not 2)
4. **A place with something similar.** Find the place in a long text where something is most like a given word. (`receive` in “did you ever recieve my letter”: `recieve`, with 2 edits. The shorter `recie` would be just as good.)
5. **Costs from the keyboard.** Replacing a letter by its neighbour in the same row of the keyboard costs only half. (`cat` and `car`: 0.5. `cat` and `cap`: 1)
6. **A whole dictionary.** Find all words with a distance of at most 2, using a trie. (For `recieve`, in the list `algorithm rhythm receive relieve recipe believe necessary`: believe 2, receive 2, recipe 2 and relieve 1)
7. **The same from both sides.** You may insert letters into a word, anywhere. How many do you need at the least, so that it reads the same forwards and backwards? For `mbadm` it is 2 (`mbdadbm`), and for `leetcode` it is 5.

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Go to the first difference. Then the rest has to be equal: either both rests, or one of them shortened by one letter.</p>
<p><strong>2.</strong> That is <code>same</code> from the diff program, with letters.</p>
<p><strong>3.</strong> A fourth value for the smallest: if the last two letters are swapped, take the cell two up and two to the left, plus 1.</p>
<p><strong>4.</strong> First row all zeros, and the smallest number in the last row. The table is <code>word × text</code>. That gives you the <em>end</em> of the place. For its beginning, go back through the table, as in <code>edits</code>.</p>
<p><strong>5.</strong> Replace <code>(x != y)</code> by a function <code>cost(x, y)</code>.</p>
<p><strong>6.</strong> Walk down through the trie and compute the next row for each letter, from the row of the parent. If the smallest value in it is above 2, do not go deeper.</p>
<p><strong>7.</strong> Turn the question round: how many letters can stay as they are, without a new partner? Compare the word with itself backwards, but not with the edit distance. Use exercise 2. Every letter that is not kept needs one new letter.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def one_edit(a: str, b: str) -> bool:  # 1. go to the first difference
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    if len(a) == len(b):
        return i < len(a) and a[i + 1 :] == b[i + 1 :]
    if len(a) > len(b):
        a, b = b, a  # now b is the longer one
    return a[i:] == b[i + 1 :]


def keep(a: str, b: str) -> str:  # 2. how much can be kept from here on?
    same = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in reversed(range(len(a))):
        for j in reversed(range(len(b))):
            if a[i] == b[j]:
                same[i][j] = same[i + 1][j + 1] + 1
            else:
                same[i][j] = max(same[i + 1][j], same[i][j + 1])
    out, i, j = "", 0, 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            out, i, j = out + a[i], i + 1, j + 1
        elif same[i + 1][j] >= same[i][j + 1]:
            i += 1
        else:
            j += 1
    return out


def with_swaps(a: str, b: str) -> int:  # 3. one more value for the smallest
    rows = [list(range(len(b) + 1))]
    for i, x in enumerate(a, start=1):
        above, row = rows[-1], [i]
        for j, y in enumerate(b, start=1):
            best = min(above[j] + 1, row[j - 1] + 1, above[j - 1] + (x != y))
            if i > 1 and j > 1 and x == b[j - 2] and y == a[i - 2]:
                best = min(best, rows[i - 2][j - 2] + 1)
            row.append(best)
        rows.append(row)
    return rows[-1][-1]


def most_similar(word: str, text: str) -> tuple[int, str]:  # 4.
    rows = [[0] * (len(text) + 1)]  # beginning later in the text costs nothing
    for i, x in enumerate(word, start=1):
        above, row = rows[-1], [i]
        for j, y in enumerate(text, start=1):
            slanted = above[j - 1] + (x != y)
            row.append(min(above[j] + 1, row[j - 1] + 1, slanted))
        rows.append(row)
    fewest = min(rows[-1])
    end = j = max(j for j, value in enumerate(rows[-1]) if value == fewest)
    i = len(word)
    while i > 0:  # back to the first row: there the place begins
        other = word[i - 1] != text[j - 1]
        if j and rows[i][j] == rows[i - 1][j - 1] + other:
            i, j = i - 1, j - 1
        elif rows[i][j] == rows[i - 1][j] + 1:
            i -= 1
        else:
            j -= 1
    return fewest, text[j:end]


def typing(a: str, b: str) -> float:  # 5. a function instead of (x != y)
    keyboard = "qwertyuiop asdfghjkl zxcvbnm"

    def cost(x: str, y: str) -> float:
        if x == y:
            return 0
        return 0.5 if x + y in keyboard or y + x in keyboard else 1

    row: list[float] = list(range(len(b) + 1))
    for i, x in enumerate(a, start=1):
        above, row = row, [i]
        for j, y in enumerate(b, start=1):
            slanted = above[j - 1] + cost(x, y)
            row.append(min(above[j] + 1, row[j - 1] + 1, slanted))
    return row[-1]


# 6.
def in_dictionary(typed: str, words: list[str], most: int) -> dict[str, int]:
    trie: dict = {}
    for word in words:
        node = trie
        for letter in word:
            node = node.setdefault(letter, {})
        node["end"] = word
    found = {}

    def go_on(node: dict, above: list[int]) -> None:
        if "end" in node and above[-1] <= most:
            found[node["end"]] = above[-1]
        for x, child in node.items():
            if x == "end":
                continue
            row = [above[0] + 1]
            for j, y in enumerate(typed, start=1):
                slanted = above[j - 1] + (x != y)
                row.append(min(above[j] + 1, row[j - 1] + 1, slanted))
            # otherwise nothing further on can be close enough
            if min(row) <= most:
                go_on(child, row)

    go_on(trie, list(range(len(typed) + 1)))
    return dict(sorted(found.items()))


# 7. everything that is not kept needs a partner
def to_insert(word: str) -> int:
    return len(word) - len(keep(word, word[::-1]))


if __name__ == "__main__":
    others = ("cart", "cut", "at", "cat", "dog")
    print([one_edit("cat", other) for other in others])
    print(keep("kitten", "sitting"))
    print(with_swaps("recieve", "receive"), distance("recieve", "receive"))
    print(most_similar("receive", "did you ever recieve my letter"))
    print(typing("cat", "car"), typing("cat", "cap"))
    words = "algorithm rhythm receive relieve recipe believe necessary".split()
    print(in_dictionary("recieve", words, 2))
    print(to_insert("mbadm"), to_insert("leetcode"))
```

In exercise 6, words with the same beginning share the rows of that beginning. For `receive` and `recipe`, the first three rows are computed only once.

</details>
