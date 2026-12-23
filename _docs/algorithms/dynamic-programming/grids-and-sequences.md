---
title: Grids and Two Sequences
kind: technique
description: The cheapest way through a city, and the difference between two texts. They look like two topics. But whoever compares two texts walks through a grid, and then spelling, diffs and wildcards become one problem.
level: Intermediate
time: 50 min
prereqs:
  - /algorithms/dynamic-programming/along-a-line/
next:
  - /algorithms/dynamic-programming/modes/
---

## The problem

In this city, every crossing asks for a toll. Walk from the top left to the bottom right, only **right or down**, and pay as little as possible.

```text
1  2  9  1
4  9  1  1
1  1  1  8
9  9  1  1
```

Always go to the cheaper neighbour? Then you take the 2, have to take a 9 after it, and pay at least 16 in the end. The best way costs **10**. It begins with the expensive 4, because that opens the cheap street behind it.

There are 20 ways here. In a grid of 20 × 20, there are 35,345,263,800.

And now something completely different: two versions of a recipe. What has been deleted, and what is new?

```text
old:   wash  peel  cut   cook  salt   serve
new:   wash  cut   salt  cook  taste  serve
```

It is the same problem. You will see it in Step 4.

## Building the idea

### Step 1: How did you get here?

Ask about the **last step**. Into any crossing, you come from above or from the left. If you know the cheapest way to both, you are done:

```text
cheapest(row, col) = toll[row][col]
                     + the smaller of   cheapest(row - 1, col)     from above
                                        cheapest(row, col - 1)     from the left
```

At the upper edge, nobody comes from above. Say that this would cost infinitely much, and the rule works there as well. Only the start is an exception: nobody comes there from anywhere, and you just pay its toll.

### Step 2: Fill it

```text
toll                  cheapest way to this crossing
1  2  9  1             1   3  12  13
4  9  1  1             5  12  13  14
1  1  1  8             6   7   8  16
9  9  1  1            15  16   9  10
```

Look at the 8 in the right table. Its crossing asks for 1. Whoever comes from above has paid 13 before, and whoever comes from the left only 7. So 1 + 7.

Which order do the loops need? Each field asks above and left. Row by row works. Column by column works too. All that matters is that both neighbours are ready.

### Step 3: The way itself

Go back from the 10. Which neighbour was cheaper? The 9 on the left. Then the 8 above it. Then 7, 6, 5, 1. Read backwards: down, down, right, right, down, right.

### Step 4: Two texts are a grid

Now the two recipes. Write the old one down the side, and the new one along the top. Mark every place where the words are the same.

```text
             wash   cut   salt   cook   taste   serve
   wash       ■
   peel
   cut               ■
   cook                           ■
   salt                    ■
   serve                                          ■
```

Put one finger on each text, and read both from the beginning. At every moment, you decide which finger moves on:

- **Down:** only the finger on the old text. This word was *deleted*.
- **Right:** only the finger on the new text. This word was *added*.
- **Diagonally:** both fingers. The word was *kept*. That is allowed only on a ■.

So **every comparison of the two texts is a way through this grid**, from the top left to the bottom right. The best one goes through as many ■ as possible. *Cook* and *salt* have changed places, so no way meets both. You can keep only 4 of the 5.

### Step 5: The rule

The two fingers are the whole state. `common(i, j)` is the most words that can be kept, **from word `i` of the old text and word `j` of the new one onwards**.

- The words are equal: keep them. `1 + common(i + 1, j + 1)`.
- They are different: one of the two has to go. The larger of `common(i + 1, j)` and `common(i, j + 1)`.
- One text is at its end: 0, because there is nothing left to keep.

Why may you always keep equal words, without trying the rest? Because the other two ways would only save this word for *later*, and one word later is never worth more than one word now.

### Step 6: The way is the difference

This is the finished table. Walk through it from the top left. If the two words are equal, go diagonally. If not, go to the larger one of the two neighbours, below or on the right. If both are the same, as at *cook* and *salt*, either will do, and here we go down.

```text
          wash   cut   salt  cook  taste serve  –
  wash    [4]     3     2     2     1     1     0
  peel     3     [3]    2     2     1     1     0
  cut      3     [3]    2     2     1     1     0
  cook     2      2    [2]    2     1     1     0
  salt     2      2    [2]    1     1     1     0
  serve    1      1     1    [1]   [1]   [1]    0
  –        0      0     0     0     0     0    [0]
```

Write down each step. `-` for down, `+` for right, a space for diagonal:

```text
  wash
- peel
  cut
- cook
  salt
+ cook
+ taste
  serve
```

This is what `git diff` shows you.

### Step 7: One grid, many problems

Change what the three steps cost, and what is still to be done at the end of a text, and you get another famous problem. You do not have to learn them one by one.

| Problem | Down | Right | Diagonal | Joined with | One text is at its end |
| --- | --- | --- | --- | --- | --- |
| What do they have in common? | 0 | 0 | +1, only if equal | the largest | 0 |
| How many typing errors? | 1, a letter is missing | 1, one too many | 0 if equal, 1 if changed | the smallest | **as many as there are letters left** |
| The longest *piece* in both | not allowed | not allowed | +1 if equal, or back to 0 | the largest of all fields | 0 |
| Does the pattern `m*n` fit? | `*` stands for nothing | `*` takes one more letter | the letters fit | or | yes, if the name is used up and only `*` is left of the pattern |
| How often is `ana` hidden in `banana`? | skip a letter of the text | not allowed | take the letter, if equal | plus | 1 if all of `ana` has been found, otherwise 0 |

Do not forget the last column, because nobody will remind you. With a 0 in the second line, there would be no typing error at all between `cut` and `cute`.

### Step 8: Seen from another side

**One above the other.** Some people find the grid confusing. Then write the two texts one above the other, and leave gaps, so that equal words meet:

```text
old:   wash   peel   cut   cook   salt    –      –      serve
new:   wash    –     cut    –     salt   cook   taste   serve
```

Each *column* is one step in the grid. Two words: diagonal. A gap below: down. A gap above: right. So "find the best way" means "find the best arrangement with gaps". Biologists compare genes in exactly this form.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The city | Two texts |
| --- | --- | --- |
| Question | `cheapest(row, col)`: the cheapest way from the start to here | `common(i, j)`: the most equal words from here to both ends |
| Choices | I came from above, or from the left | keep both, or skip one |
| Rule | toll + the smaller one | equal: 1 + diagonal. If not, the larger of the two others |
| Stop | the first field. Outside: infinitely expensive | one text is at its end: 0 |
| Order | the top row first, each row from left to right | both loops backwards, from the last word to the first |
| Answer | bottom right | `common(0, 0)`, top left |
| Cost | `O(rows × columns)` | `O(length × length)` |

</div>

## What people get wrong

- **"A table is always filled from the top left to the bottom right."** The second program does the opposite. Look at what a field asks for, not at habits.
- **"There are as many rows as words."** One more. The empty text needs a row of its own, for "nothing left". Most mistakes in these programs come from that one row.
- **"What they have in common must be one piece."** Not here. Words in between may be skipped. If you want *one piece*, a difference sends you back to 0, and the answer is the largest of all fields.
- **"With four directions, it works the same way."** No. If you may also go up and left, you can walk in circles, and no order of the fields is right any more. Then you need [Dijkstra](/algorithms/graph/dijkstra/).
- **"Every grid is two-dimensional dynamic programming."** Then again, a state has as many numbers as the future needs. A robot that may break two walls needs three.

## Try it yourself

{% include viz.html type="dp-table" problem="grid" %}

1. Fill it **row by row**, then **column by column**. Why do both work?
2. Change the tolls so that the best way goes along the upper edge.

And two words:

{% include viz.html type="dp-table" problem="common" %}

1. Follow the way back. For each step, say which finger moves.
2. Compare a word with itself. Which fields does **By asking** never need?

## In code

The city, with the way back.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache
from math import inf


def recursive(toll: list[list[int]]) -> float:
    @cache
    def cheapest(row: int, col: int) -> float:  # from the top left to this field
        if row < 0 or col < 0:
            return inf  # outside: nobody comes from there
        if row == col == 0:
            return toll[0][0]
        return toll[row][col] + min(cheapest(row - 1, col), cheapest(row, col - 1))

    return cheapest(len(toll) - 1, len(toll[0]) - 1)


def iterative(toll: list[list[int]]) -> tuple[list[list[int]], str]:
    rows, cols = len(toll), len(toll[0])
    cheapest = [row[:] for row in toll]
    for row in range(rows):
        for col in range(cols):
            before = []
            if row > 0:
                before.append(cheapest[row - 1][col])
            if col > 0:
                before.append(cheapest[row][col - 1])
            if before:
                cheapest[row][col] += min(before)
    row, col, way = rows - 1, cols - 1, ""
    while row or col:  # back to the start: which neighbour was the cheaper one?
        if col == 0 or (row > 0 and cheapest[row - 1][col] < cheapest[row][col - 1]):
            row, way = row - 1, "down " + way
        else:
            col, way = col - 1, "right " + way
    return cheapest, way.strip()


if __name__ == "__main__":
    toll = [[1, 2, 9, 1], [4, 9, 1, 1], [1, 1, 1, 8], [9, 9, 1, 1]]
    cheapest, way = iterative(toll)
    assert cheapest[-1][-1] == recursive(toll)
    for row in cheapest:
        print(*(f"{c:2}" for c in row))
    print(way)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const OUTSIDE: u32 = u32::MAX / 2;

/// The cheapest way from the top left to this field.
fn recursive(toll: &[Vec<u32>], row: usize, col: usize, known: &mut [Vec<Option<u32>>]) -> u32 {
    if row == 0 && col == 0 {
        return toll[0][0];
    }
    if let Some(answer) = known[row][col] {
        return answer;
    }
    let mut before = OUTSIDE; // nobody comes from there
    if row > 0 {
        before = before.min(recursive(toll, row - 1, col, known));
    }
    if col > 0 {
        before = before.min(recursive(toll, row, col - 1, known));
    }
    known[row][col] = Some(toll[row][col] + before);
    toll[row][col] + before
}

fn iterative(toll: &[Vec<u32>]) -> (Vec<Vec<u32>>, String) {
    let (rows, cols) = (toll.len(), toll[0].len());
    let mut cheapest = toll.to_vec();
    for row in 0..rows {
        for col in 0..cols {
            let above = if row > 0 {
                cheapest[row - 1][col]
            } else {
                OUTSIDE
            };
            let left = if col > 0 {
                cheapest[row][col - 1]
            } else {
                OUTSIDE
            };
            if row + col > 0 {
                cheapest[row][col] += above.min(left);
            }
        }
    }
    let (mut row, mut col, mut way) = (rows - 1, cols - 1, vec![]);
    while row > 0 || col > 0 {
        // back to the start: which neighbour was the cheaper one?
        if col == 0 || (row > 0 && cheapest[row - 1][col] < cheapest[row][col - 1]) {
            row -= 1;
            way.push("down");
        } else {
            col -= 1;
            way.push("right");
        }
    }
    way.reverse();
    (cheapest, way.join(" "))
}

fn main() {
    let toll = vec![
        vec![1, 2, 9, 1],
        vec![4, 9, 1, 1],
        vec![1, 1, 1, 8],
        vec![9, 9, 1, 1],
    ];
    let (cheapest, way) = iterative(&toll);
    assert_eq!(
        cheapest[3][3],
        recursive(&toll, 3, 3, &mut vec![vec![None; 4]; 4])
    );
    for row in cheapest {
        let row: Vec<String> = row.iter().map(|c| format!("{c:2}")).collect();
        println!("{}", row.join(" "));
    }
    println!("{way}");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import (
	"fmt"
	"math"
	"slices"
	"strings"
)

const outside = math.MaxInt32

func recursive(toll [][]int) int {
	known := map[[2]int]int{{0, 0}: toll[0][0]}
	var cheapest func(row, col int) int // from the top left to this field
	cheapest = func(row, col int) int {
		if row < 0 || col < 0 {
			return outside // nobody comes from there
		}
		at := [2]int{row, col}
		if _, ok := known[at]; !ok {
			known[at] = toll[row][col] + min(cheapest(row-1, col), cheapest(row, col-1))
		}
		return known[at]
	}
	return cheapest(len(toll)-1, len(toll[0])-1)
}

func iterative(toll [][]int) ([][]int, string) {
	var cheapest [][]int
	for row := range toll {
		cheapest = append(cheapest, slices.Clone(toll[row]))
		for col := range toll[row] {
			above, left := outside, outside
			if row > 0 {
				above = cheapest[row-1][col]
			}
			if col > 0 {
				left = cheapest[row][col-1]
			}
			if row+col > 0 {
				cheapest[row][col] += min(above, left)
			}
		}
	}
	row, col, way := len(toll)-1, len(toll[0])-1, []string{}
	for row > 0 || col > 0 { // back to the start: which neighbour was the cheaper one?
		if col == 0 || (row > 0 && cheapest[row-1][col] < cheapest[row][col-1]) {
			row--
			way = append(way, "down")
		} else {
			col--
			way = append(way, "right")
		}
	}
	slices.Reverse(way)
	return cheapest, strings.Join(way, " ")
}

func main() {
	toll := [][]int{{1, 2, 9, 1}, {4, 9, 1, 1}, {1, 1, 1, 8}, {9, 9, 1, 1}}
	cheapest, way := iterative(toll)
	if cheapest[3][3] != recursive(toll) {
		panic("they disagree")
	}
	for _, row := range cheapest {
		fmt.Printf("%2d %2d %2d %2d\n", row[0], row[1], row[2], row[3])
	}
	fmt.Println(way)
}
```

{% endraw %}

</div>
</div>

```text
 1  3 12 13
 5 12 13 14
 6  7  8 16
15 16  9 10
down down right right down right
```

## Put it to work

### The difference between two texts

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache


def recursive(old: list[str], new: list[str]) -> int:
    @cache
    def common(i: int, j: int) -> int:  # how much do old[i:] and new[j:] have in common?
        if i == len(old) or j == len(new):
            return 0
        if old[i] == new[j]:
            return 1 + common(i + 1, j + 1)
        return max(common(i + 1, j), common(i, j + 1))

    return common(0, 0)


def iterative(old: list[str], new: list[str]) -> list[list[int]]:
    common = [[0] * (len(new) + 1) for _ in range(len(old) + 1)]
    for i in reversed(range(len(old))):
        for j in reversed(range(len(new))):
            if old[i] == new[j]:
                common[i][j] = 1 + common[i + 1][j + 1]
            else:
                common[i][j] = max(common[i + 1][j], common[i][j + 1])
    return common


def diff(old: list[str], new: list[str]) -> list[str]:
    common, i, j, out = iterative(old, new), 0, 0, []
    while i < len(old) or j < len(new):
        if i < len(old) and j < len(new) and old[i] == new[j]:
            out.append("  " + old[i])
            i, j = i + 1, j + 1
        elif j == len(new) or (i < len(old) and common[i + 1][j] >= common[i][j + 1]):
            out.append("- " + old[i])
            i += 1
        else:
            out.append("+ " + new[j])
            j += 1
    return out


if __name__ == "__main__":
    old = ["wash", "peel", "cut", "cook", "salt", "serve"]
    new = ["wash", "cut", "salt", "cook", "taste", "serve"]
    print(iterative(old, new)[0][0], "steps in common")
    assert iterative(old, new)[0][0] == recursive(old, new)
    print("\n".join(diff(old, new)))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// How much do old[i..] and new[j..] have in common?
fn recursive(
    old: &[&str],
    new: &[&str],
    i: usize,
    j: usize,
    known: &mut [Vec<Option<u32>>],
) -> u32 {
    if i == old.len() || j == new.len() {
        return 0;
    }
    if let Some(answer) = known[i][j] {
        return answer;
    }
    let answer = if old[i] == new[j] {
        1 + recursive(old, new, i + 1, j + 1, known)
    } else {
        recursive(old, new, i + 1, j, known).max(recursive(old, new, i, j + 1, known))
    };
    known[i][j] = Some(answer);
    answer
}

fn iterative(old: &[&str], new: &[&str]) -> Vec<Vec<u32>> {
    let mut common = vec![vec![0; new.len() + 1]; old.len() + 1];
    for i in (0..old.len()).rev() {
        for j in (0..new.len()).rev() {
            common[i][j] = if old[i] == new[j] {
                1 + common[i + 1][j + 1]
            } else {
                common[i + 1][j].max(common[i][j + 1])
            };
        }
    }
    common
}

fn diff(old: &[&str], new: &[&str]) -> Vec<String> {
    let (common, mut i, mut j, mut out) = (iterative(old, new), 0, 0, vec![]);
    while i < old.len() || j < new.len() {
        if i < old.len() && j < new.len() && old[i] == new[j] {
            out.push(format!("  {}", old[i]));
            (i, j) = (i + 1, j + 1);
        } else if j == new.len() || (i < old.len() && common[i + 1][j] >= common[i][j + 1]) {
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
    let old = ["wash", "peel", "cut", "cook", "salt", "serve"];
    let new = ["wash", "cut", "salt", "cook", "taste", "serve"];
    let common = iterative(&old, &new)[0][0];
    println!("{common} steps in common");
    assert_eq!(
        common,
        recursive(&old, &new, 0, 0, &mut vec![vec![None; 6]; 6])
    );
    println!("{}", diff(&old, &new).join("\n"));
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

func recursive(old, new []string) int {
	known := map[[2]int]int{}
	var common func(i, j int) int // how much do old[i:] and new[j:] have in common?
	common = func(i, j int) int {
		if i == len(old) || j == len(new) {
			return 0
		}
		if answer, ok := known[[2]int{i, j}]; ok {
			return answer
		}
		var answer int
		if old[i] == new[j] {
			answer = 1 + common(i+1, j+1)
		} else {
			answer = max(common(i+1, j), common(i, j+1))
		}
		known[[2]int{i, j}] = answer
		return answer
	}
	return common(0, 0)
}

func iterative(old, new []string) [][]int {
	common := make([][]int, len(old)+1)
	common[len(old)] = make([]int, len(new)+1)
	for i := len(old) - 1; i >= 0; i-- {
		common[i] = make([]int, len(new)+1)
		for j := len(new) - 1; j >= 0; j-- {
			if old[i] == new[j] {
				common[i][j] = 1 + common[i+1][j+1]
			} else {
				common[i][j] = max(common[i+1][j], common[i][j+1])
			}
		}
	}
	return common
}

func diff(old, new []string) (out []string) {
	common, i, j := iterative(old, new), 0, 0
	for i < len(old) || j < len(new) {
		if i < len(old) && j < len(new) && old[i] == new[j] {
			out = append(out, "  "+old[i])
			i, j = i+1, j+1
		} else if j == len(new) || (i < len(old) && common[i+1][j] >= common[i][j+1]) {
			out = append(out, "- "+old[i])
			i++
		} else {
			out = append(out, "+ "+new[j])
			j++
		}
	}
	return out
}

func main() {
	old := []string{"wash", "peel", "cut", "cook", "salt", "serve"}
	new := []string{"wash", "cut", "salt", "cook", "taste", "serve"}
	common := iterative(old, new)[0][0]
	fmt.Println(common, "steps in common")
	if common != recursive(old, new) {
		panic("they disagree")
	}
	fmt.Println(strings.Join(diff(old, new), "\n"))
}
```

</div>
</div>

```text
4 steps in common
  wash
- peel
  cut
- cook
  salt
+ cook
+ taste
  serve
```

The real `git diff` uses a faster method for texts that are nearly equal, but it looks for the same way through the same grid.

### File names with a star

`*.py` fits `main.py`, but not `main.pyc`. `?` stands for exactly one letter, and `*` for any number, even none. How many letters should the star take? *You do not know, so try*: it takes nothing and is done, or it takes one more letter and asks again.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache


def recursive(pattern: str, name: str) -> bool:
    @cache
    def fits(i: int, j: int) -> bool:  # does pattern[i:] describe name[j:]?
        if i == len(pattern):
            return j == len(name)
        if pattern[i] == "*":  # stands for nothing, or for one more letter
            return fits(i + 1, j) or (j < len(name) and fits(i, j + 1))
        return j < len(name) and pattern[i] in ("?", name[j]) and fits(i + 1, j + 1)

    return fits(0, 0)


def iterative(pattern: str, name: str) -> bool:
    m, n = len(pattern), len(name)
    fits = [[False] * (n + 1) for _ in range(m + 1)]
    fits[m][n] = True
    for i in reversed(range(m)):  # needs i + 1
        for j in reversed(range(n + 1)):  # needs j + 1, and begins behind the last letter
            if pattern[i] == "*":
                fits[i][j] = fits[i + 1][j] or (j < n and fits[i][j + 1])
            else:
                fits[i][j] = j < n and pattern[i] in ("?", name[j]) and fits[i + 1][j + 1]
    return fits[0][0]


if __name__ == "__main__":
    for pattern, name in (("*.py", "main.py"), ("*.py", "main.pyc"), ("m*n?p*", "main.py"), ("*a*b", "aabbc")):
        assert recursive(pattern, name) == iterative(pattern, name)
        print(pattern, name, "yes" if iterative(pattern, name) else "no")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Does pattern[i..] describe name[j..]?
fn recursive(
    pattern: &[u8],
    name: &[u8],
    i: usize,
    j: usize,
    known: &mut [Vec<Option<bool>>],
) -> bool {
    if i == pattern.len() {
        return j == name.len();
    }
    if let Some(answer) = known[i][j] {
        return answer;
    }
    let more = j < name.len();
    let answer = if pattern[i] == b'*' {
        // stands for nothing, or for one more letter
        recursive(pattern, name, i + 1, j, known)
            || (more && recursive(pattern, name, i, j + 1, known))
    } else {
        more && (pattern[i] == b'?' || pattern[i] == name[j])
            && recursive(pattern, name, i + 1, j + 1, known)
    };
    known[i][j] = Some(answer);
    answer
}

fn iterative(pattern: &[u8], name: &[u8]) -> bool {
    let (m, n) = (pattern.len(), name.len());
    let mut fits = vec![vec![false; n + 1]; m + 1];
    fits[m][n] = true;
    for i in (0..m).rev() {
        // needs i + 1
        for j in (0..=n).rev() {
            // needs j + 1, and begins behind the last letter
            fits[i][j] = if pattern[i] == b'*' {
                fits[i + 1][j] || (j < n && fits[i][j + 1])
            } else {
                j < n && (pattern[i] == b'?' || pattern[i] == name[j]) && fits[i + 1][j + 1]
            };
        }
    }
    fits[0][0]
}

fn main() {
    let examples = [
        ("*.py", "main.py"),
        ("*.py", "main.pyc"),
        ("m*n?p*", "main.py"),
        ("*a*b", "aabbc"),
    ];
    for (pattern, name) in examples {
        let (p, n) = (pattern.as_bytes(), name.as_bytes());
        let known = &mut vec![vec![None; n.len() + 1]; p.len()];
        assert_eq!(recursive(p, n, 0, 0, known), iterative(p, n));
        println!(
            "{pattern} {name} {}",
            if iterative(p, n) { "yes" } else { "no" }
        );
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import "fmt"

func recursive(pattern, name string) bool {
	known := map[[2]int]bool{}
	var fits func(i, j int) bool // does pattern[i:] describe name[j:]?
	fits = func(i, j int) bool {
		if i == len(pattern) {
			return j == len(name)
		}
		if answer, ok := known[[2]int{i, j}]; ok {
			return answer
		}
		var answer bool
		if pattern[i] == '*' { // stands for nothing, or for one more letter
			answer = fits(i+1, j) || (j < len(name) && fits(i, j+1))
		} else {
			answer = j < len(name) && (pattern[i] == '?' || pattern[i] == name[j]) && fits(i+1, j+1)
		}
		known[[2]int{i, j}] = answer
		return answer
	}
	return fits(0, 0)
}

func iterative(pattern, name string) bool {
	m, n := len(pattern), len(name)
	fits := make([][]bool, m+1)
	for i := range fits {
		fits[i] = make([]bool, n+1)
	}
	fits[m][n] = true
	for i := m - 1; i >= 0; i-- { // needs i+1
		for j := n; j >= 0; j-- { // needs j+1, and begins behind the last letter
			if pattern[i] == '*' {
				fits[i][j] = fits[i+1][j] || (j < n && fits[i][j+1])
			} else {
				fits[i][j] = j < n && (pattern[i] == '?' || pattern[i] == name[j]) && fits[i+1][j+1]
			}
		}
	}
	return fits[0][0]
}

func main() {
	examples := [][2]string{{"*.py", "main.py"}, {"*.py", "main.pyc"}, {"m*n?p*", "main.py"}, {"*a*b", "aabbc"}}
	for _, e := range examples {
		answer := "no"
		if iterative(e[0], e[1]) {
			answer = "yes"
		}
		if recursive(e[0], e[1]) != iterative(e[0], e[1]) {
			panic("they disagree")
		}
		fmt.Println(e[0], e[1], answer)
	}
}
```

{% endraw %}

</div>
</div>

```text
*.py main.py yes
*.py main.pyc no
m*n?p* main.py yes
*a*b aabbc no
```

A program that tries out every length for every star is quickly lost with `*a*a*a*b`. With the table, it is never more than pattern × name.

## How to recognise it

- **A map with fields, and a direction** that forbids going back.
- **Two texts, two lists, two rows of numbers** that are compared, aligned, merged or matched, *each in its own order*.
- **Words** such as "the fewest changes", "in common", "similar", "fits the pattern".

Then draw the grid, and say what "down", "right" and "diagonal" mean. If the order inside the two lists does not matter, it is no grid, but usually a job for a [hash table](/data-structures/hashing/hash-table/).

## Check yourself

<details class="check">
<summary>How many ways are there through a grid of 3 × 3 fields?</summary>
<p>The same table with “plus” instead of “the smaller one”: 1 1 1, then 1 2 3, then 1 3 6. So 6.</p>
</details>

<details class="check">
<summary>In the city, you may now also walk diagonally. What changes?</summary>
<p>One more neighbour to ask: <code>cheapest(row - 1, col - 1)</code>. The order of the loops still works, and so does the way back.</p>
</details>

<details class="check">
<summary>How many typing errors are there between <code>cut</code> and <code>cute</code>? Which steps does the way take?</summary>
<p>One. Three times diagonally for free, then once to the right for the new letter.</p>
</details>

<details class="check">
<summary>Two texts with 10,000 lines each. How large is the table?</summary>
<p>100 million fields. That is feasible in Rust or Go, and slow in Python. If you need only the number and not the way, one row is enough memory.</p>
</details>

<details class="check">
<summary>Two people walk from the top left to the bottom right, and both collect coins, each coin only once. What is on the note?</summary>
<p>Both positions. After the same number of steps, the row and the column of a person add up to the same number. So the step and the two rows are enough: three numbers instead of four.</p>
</details>

## Practice

1. **Round the walls.** `#` is a wall. In how many ways can you go through `.....`, `.#.#.`, `.....`, only right and down? (3)
2. **Typing errors.** You may change, delete or insert a letter. How many steps are there from `garden` to `danger`? And from `kitten` to `sitting`? (4 and 3)
3. **The largest free square.** In `..#..`, `.....`, `.....`, `#....`, how long is the side of the largest square without a wall? (3)
4. **In one piece.** What is the longest piece that is in both `photograph` and `tomography`? (`ograph`)
5. **Hidden.** In how many ways can you delete letters of `banana` so that `ana` remains? (4)
6. **Woven.** Can `aabbdc` be woven from `abc` and `abd`, each in its own order? And `acbabd`? (yes, no)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> A sum instead of a minimum. A wall has 0 ways.</p>
<p><strong>2.</strong> Look at the table in Step 7. Even if the letters differ, the diagonal is allowed, for 1. And if one word is at its end, what do you do with the rest of the other one?</p>
<p><strong>3.</strong> Ask for the largest square whose <em>lower right corner</em> is here. It needs three neighbours that are large enough.</p>
<p><strong>4.</strong> “It ends exactly here”, now with two texts.</p>
<p><strong>5.</strong> If the letters are equal, you may take them or wait. Add both.</p>
<p><strong>6.</strong> If you know how many letters came from the first and from the second word, how many of the third have been used?</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from functools import cache


def ways(plan: list[str]) -> int:  # 1. '#' is a wall. A sum in place of the minimum.
    rows, cols = len(plan), len(plan[0])
    count = [[0] * (cols + 1) for _ in range(rows + 1)]  # with a border of zeros above and left
    count[0][1] = 1  # so the first field gets its 1 from above, like all others
    for r in range(rows):
        for c in range(cols):
            if plan[r][c] != "#":
                count[r + 1][c + 1] = count[r][c + 1] + count[r + 1][c]
    return count[rows][cols]


def edit(a: str, b: str) -> int:  # 2. change, delete or insert one letter
    @cache
    def steps(i: int, j: int) -> int:  # to turn a, from letter i on, into b, from letter j on
        if i == len(a) or j == len(b):
            return (len(a) - i) + (len(b) - j)  # delete what is left of a, or insert what is left of b
        if a[i] == b[j]:
            return steps(i + 1, j + 1)
        return 1 + min(steps(i + 1, j + 1), steps(i + 1, j), steps(i, j + 1))

    return steps(0, 0)


def edit_table(a: str, b: str) -> int:  # 2. and the same with loops
    steps = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in reversed(range(len(a) + 1)):
        for j in reversed(range(len(b) + 1)):
            if i == len(a) or j == len(b):
                steps[i][j] = (len(a) - i) + (len(b) - j)
            elif a[i] == b[j]:
                steps[i][j] = steps[i + 1][j + 1]
            else:
                steps[i][j] = 1 + min(steps[i + 1][j + 1], steps[i + 1][j], steps[i][j + 1])
    return steps[0][0]


def square(plan: list[str]) -> int:  # 3. side[r][c]: the largest free square that ends here
    # A square of side 3 needs one of side 2 above it, one on its left, and one between them.
    # So the smallest of the three decides, and this field makes it one larger.
    side = [[0] * (len(plan[0]) + 1) for _ in range(len(plan) + 1)]
    for r, row in enumerate(plan, 1):
        for c, field in enumerate(row, 1):
            if field == ".":
                side[r][c] = 1 + min(side[r - 1][c], side[r][c - 1], side[r - 1][c - 1])
    return max(map(max, side))


def in_one_piece(a: str, b: str) -> str:  # 4. "ends here": different letters mean 0
    length = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    best = (0, 0)
    for i, x in enumerate(a, 1):
        for j, y in enumerate(b, 1):
            if x == y:
                length[i][j] = length[i - 1][j - 1] + 1
                best = max(best, (length[i][j], i))
    return a[best[1] - best[0] : best[1]]


def hidden(text: str, word: str) -> int:  # 5. in how many places can the word be found?
    @cache
    def ways(i: int, j: int) -> int:  # to find word, from letter j on, in text, from letter i on
        if j == len(word):
            return 1  # everything found: one complete way
        if i == len(text):
            return 0
        skip = ways(i + 1, j)
        return skip + ways(i + 1, j + 1) if text[i] == word[j] else skip

    return ways(0, 0)


def woven(a: str, b: str, c: str) -> bool:  # 6. is c made of a and b, each in its own order?
    @cache
    def fits(i: int, j: int) -> bool:  # i letters of a and j of b are used, so i + j of c
        if i + j == len(c):
            return True
        next_a = i < len(a) and a[i] == c[i + j] and fits(i + 1, j)
        return next_a or (j < len(b) and b[j] == c[i + j] and fits(i, j + 1))

    return len(a) + len(b) == len(c) and fits(0, 0)


if __name__ == "__main__":
    print(ways([".....", ".#.#.", "....."]))  # 3
    print(edit("garden", "danger"), edit("kitten", "sitting"), edit_table("kitten", "sitting"))  # 4 3 3
    print(square(["..#..", ".....", ".....", "#...."]))  # 3
    print(in_one_piece("photograph", "tomography"))  # ograph
    print(hidden("banana", "ana"), woven("abc", "abd", "aabbdc"), woven("abc", "abd", "acbabd"))  # 4 True False
```

</details>
