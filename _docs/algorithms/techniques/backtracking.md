---
title: Backtracking
description: Try one choice after the other, and as soon as something cannot work, take the last choice back. A few lines that solve puzzles, timetables and riddles, and the art is in noticing early that you are on the wrong track.
level: Intermediate
time: 45 min
prereqs:
  - /data-structures/lists/stack/
  - /data-structures/foundations/cost/
next:
  - /algorithms/dynamic-programming/from-zero/
  - /algorithms/greedy/from-zero/
---

## The problem

Put four queens on a board of 4 by 4 fields, so that none can attack another one. A queen moves in rows, columns and diagonals.

You could try all possibilities. One queen in each row, four columns each: `4 × 4 × 4 × 4 = 256` boards. For eight queens on a normal board, there are already more than 16 million.

But no person would do it like that. You put down the first queen, and then the second. If they attack each other, **you do not go on**. You do not try all the ways to place the other two. You already know that none of them can help.

That is the whole difference. For the normal board, a program that turns back early places 2,056 queens to find *all* 92 solutions.

## Building the idea

### Step 1: A row of decisions

Every such problem can be told as a row of small decisions. In which column does the queen of row 0 go? And that of row 1? Which digit goes into this cell? Do I take this item, or not?

The decisions form a **tree**. At the top, nothing is decided. Each branch is a choice. At the bottom are the finished answers. Here is the tree for "which of `a`, `b` and `c` do I take?":

```text
                    ?
            with a /  \ without a
                 ?      ?
         with b / \    / \
               ?   ?  ?   ?
              / \ / \/ \ / \        8 answers
```

### Step 2: Walk through the tree, but do not store it

The tree is enormous. But you only need the **one path** on which you are right now. Go down, and when you are finished there, go one step back up, and take the next branch.

Going back up means: **undo the last decision**. Afterwards, everything has to be exactly as it was before.

```text
    choose something
    go on from here
    take it back
```

These three lines are backtracking. They are always the same.

### Step 3: Turn back early

So far, that is only an orderly way to try everything. The power comes from a question that is asked **before** each step: *can this still work?*

If the queens in row 0 and 1 attack each other, turn round at once. With that, you skip not one board but all 16 with this beginning. The higher up in the tree you notice it, the more you save. This is called **pruning**, like cutting off a branch.

### Step 4: Where does the work go?

With four queens, starting on column 0:

```text
    row 0: column 0
    row 1: 0 and 1 are attacked, column 2
    row 2: all are attacked. Back!
    row 1: column 3
    row 2: column 1
    row 3: all are attacked. Back! And back! And back!
    row 0: column 1
    row 1: column 3
    row 2: column 0
    row 3: column 2.   Solved: 1 3 0 2
```

Eight queens were placed until the first solution was found.

### Step 5: A good order is worth more than a fast program

You may choose which decision comes **next**. Take the one with the **fewest possibilities**. If only one digit fits into a cell, write it down, since you cannot be wrong. If none fits, you notice your mistake now, and not a thousand steps later.

In the Sudoku below, this one change takes the program from 4,208 digits to 51. That is precisely the number of empty cells. It never had to guess at all.

### Step 6: What remains

It still is an exponential method. With pruning, the tree is much smaller, but it still grows by a factor with each row. For 10 queens, it takes 35,538 placements for all solutions, for 12 about 850,000. At some point, it is over. If you need a guarantee for large inputs, you have to know more about the problem.

## What people get wrong

- **"Undoing is a formality."** It is where most mistakes are. *Everything* that was changed has to be changed back: the list, the sets, the counters.
- **"I found a solution, so I store the list."** Then you store a reference to a list that is changed a moment later. In the end, all solutions are empty. Store a **copy**.
- **"Equal items need no special care."** From `a a b`, you get `ab` twice: once with the first `a`, and once with the second. The remedy: sort the items. And if you leave one out, leave out all equal ones behind it as well.
- **"Checking at the end is enough."** Then it is a complete search. Check at each step.
- **"Recursion is slow."** The recursion is not the problem. The number of nodes is.
- **"If it takes too long, I need a faster language."** That gives a factor of 50. Better pruning can give a factor of a million.

## Try it yourself

{% include viz.html type="backtracking" %}

1. Run it with 4 by 4. After how many queens is the first solution found?
2. Whenever it says "dead end": which queen is to blame? Is it always the last one?
3. Choose **All solutions**. Look at the tree. How many of its branches reach the bottom row?
4. Choose 5 by 5, and then 6 by 6. Which one finds its first solution more quickly?

## Operations and their cost

| | Number of steps |
| --- | --- |
| Take or leave, `n` items | `2ⁿ` selections |
| All orders of `n` things | `n!` |
| `n` places, `k` possibilities each | `kⁿ` |
| With pruning | Nobody can say in advance. Measure it. |
| Memory | Only the current path: `O(depth)` |

| Board | Without checking | Queens placed, for all solutions | Solutions |
| --- | --- | --- | --- |
| 4 by 4 | 256 | 16 | 2 |
| 8 by 8 | 16,777,216 | 2,056 | 92 |
| 10 by 10 | 10,000,000,000 | 35,538 | 724 |

## Build it by hand

### Build 1: All selections

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def all_selections(items: list[str]) -> list[str]:
    """Every way to take some of the items."""
    found, taken = [], []

    def decide(i: int) -> None:
        if i == len(items):  # everything is decided
            found.append("".join(taken) or "nothing")
            return
        taken.append(items[i])  # first with it ...
        decide(i + 1)
        taken.pop()  # ... and then without it
        decide(i + 1)

    decide(0)
    return found
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Every way to take some of the items.
fn all_selections(items: &[&str]) -> Vec<String> {
    fn decide(items: &[&str], taken: &mut Vec<String>, found: &mut Vec<String>) {
        let Some((first, rest)) = items.split_first() else {
            // everything is decided
            found.push(if taken.is_empty() {
                "nothing".to_string()
            } else {
                taken.concat()
            });
            return;
        };
        taken.push(first.to_string()); // first with it ...
        decide(rest, taken, found);
        taken.pop(); // ... and then without it
        decide(rest, taken, found);
    }
    let mut found = Vec::new();
    decide(items, &mut Vec::new(), &mut found);
    found
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// allSelections: every way to take some of the items.
func allSelections(items []string) (found []string) {
	var taken []string
	var decide func(i int)
	decide = func(i int) {
		if i == len(items) { // everything is decided
			if len(taken) == 0 {
				found = append(found, "nothing")
			} else {
				found = append(found, strings.Join(taken, ""))
			}
			return
		}
		taken = append(taken, items[i]) // first with it ...
		decide(i + 1)
		taken = taken[:len(taken)-1] // ... and then without it
		decide(i + 1)
	}
	decide(0)
	return found
}
```

</div>
</div>

First with the item, then without it. In between, it is taken out again.

A function that calls itself is easiest to read by its [promise](/data-structures/foundations/recursion/). This one says: **`decide(i)` goes through all choices from item `i` on, and leaves `taken` exactly as it found it.** The first half does the work. The second half is why there is a `pop`. All calls share one single list. So whoever puts something in has to take it out again.

Before you go on, say what `taken` contains at each moment for the two items `a` and `b`. Then compare:

```text
decide(0) with a             taken: a
    decide(1) with b         taken: a b       found: ab
    decide(1) without b      taken: a         found: a
decide(0) without a          taken: nothing
    decide(1) with b         taken: b         found: b
    decide(1) without b      taken: nothing   found: nothing
```

### Build 2: Queens

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def place_queens(size: int) -> list[int] | None:
    """For each row, the column of its queen. No two may attack each other."""
    columns: list[int] = []

    def is_free(column: int) -> bool:
        row = len(columns)
        return all(c != column and abs(c - column) != row - r for r, c in enumerate(columns))

    def place() -> bool:
        if len(columns) == size:
            return True
        for column in range(size):
            if is_free(column):
                columns.append(column)  # choose
                if place():  # go on from here
                    return True
                columns.pop()  # it did not work: undo, and try the next one
        return False

    return columns if place() else None
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn is_free(columns: &[usize], column: usize) -> bool {
    let row = columns.len();
    columns
        .iter()
        .enumerate()
        .all(|(r, &c)| c != column && c.abs_diff(column) != row - r)
}

/// For each row, the column of its queen. No two may attack each other.
fn place_queens(size: usize) -> Option<Vec<usize>> {
    fn place(columns: &mut Vec<usize>, size: usize) -> bool {
        if columns.len() == size {
            return true;
        }
        for column in 0..size {
            if is_free(columns, column) {
                columns.push(column); // choose
                if place(columns, size) {
                    return true; // go on from here
                }
                columns.pop(); // it did not work: undo, and try the next one
            }
        }
        false
    }
    let mut columns = Vec::new();
    place(&mut columns, size).then_some(columns)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func isFree(columns []int, column int) bool {
	for r, c := range columns {
		distance := len(columns) - r
		if c == column || c == column-distance || c == column+distance {
			return false
		}
	}
	return true
}

// placeQueens: for each row, the column of its queen. No two may attack each other.
func placeQueens(size int) []int {
	var columns []int
	var place func() bool
	place = func() bool {
		if len(columns) == size {
			return true
		}
		for column := range size {
			if isFree(columns, column) {
				columns = append(columns, column) // choose
				if place() {                      // go on from here
					return true
				}
				columns = columns[:len(columns)-1] // it did not work: undo, and try the next
			}
		}
		return false
	}
	place()
	return columns // empty if it is not possible
}
```

</div>
</div>

The function says *whether* it worked. As soon as one says yes, all the others above it stop as well.

Two queens stand on a diagonal if they are as many columns apart as rows. That is all the geometry there is.

### Build 3: The best one

There are 700 megabytes free on a memory stick. Which of the files with 320, 290, 270, 210, 180 and 130 megabytes fill it best? Now neither the first solution nor all of them are wanted, but the **best**. So never stop, and always remember the best one so far:

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def fill_best(sizes: list[int], space: int) -> list[int]:
    """Which of these files fill the space best?"""
    best: list[int] = []

    def decide(i: int, taken: list[int]) -> None:
        nonlocal best
        if sum(taken) > sum(best):
            best = taken  # better than everything so far
        if sum(taken) + sum(sizes[i:]) <= sum(best):
            return  # even with all the rest, it would not get any better
        if sum(taken) + sizes[i] <= space:
            decide(i + 1, taken + [sizes[i]])  # with it: a new list
        decide(i + 1, taken)  # without it: the old list, which nobody has changed

    decide(0, [])
    return best
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Which of these files fill the space best?
fn fill_best(sizes: &[u32], space: u32) -> Vec<u32> {
    fn decide(rest: &[u32], taken: Vec<u32>, space: u32, best: &mut Vec<u32>) {
        let used: u32 = taken.iter().sum();
        if used > best.iter().sum() {
            *best = taken.clone(); // better than everything so far
        }
        if used + rest.iter().sum::<u32>() <= best.iter().sum() {
            return; // even with all the rest, it would not get any better
        }
        if used + rest[0] <= space {
            let with_it = [&taken[..], &rest[..1]].concat(); // with it: a new list
            decide(&rest[1..], with_it, space, best);
        }
        decide(&rest[1..], taken, space, best); // without it: the old list, unchanged
    }
    let mut best = Vec::new();
    decide(sizes, Vec::new(), space, &mut best);
    best
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func sum(list []int) (total int) {
	for _, value := range list {
		total += value
	}
	return total
}

// fillBest: which of these files fill the space best?
func fillBest(sizes []int, space int) (best []int) {
	var decide func(i int, taken []int)
	decide = func(i int, taken []int) {
		if sum(taken) > sum(best) {
			best = taken // better than everything so far
		}
		if sum(taken)+sum(sizes[i:]) <= sum(best) {
			return // even with all the rest, it would not get any better
		}
		if sum(taken)+sizes[i] <= space {
			decide(i+1, slices.Concat(taken, sizes[i:i+1])) // with it: a new list
		}
		decide(i+1, taken) // without it: the old list, which nobody has changed
	}
	decide(0, nil)
	return best
}
```

</div>
</div>

Two things are new here:

- **The best so far helps you to turn back.** If even all the rest cannot beat it, this branch is not worth anything any more. The earlier you find a good solution, the more you save.
- **Nothing is undone.** `taken + [sizes[i]]` is a *new* list. It is handed down, and the old one stays as it is. What nobody has changed does not have to be changed back. That is the safest way, as long as copying is cheap.

### Build 4: Count all of them, with bits

(You can skip this one if you have not read about [binary numbers](/data-structures/foundations/binary-numbers/) yet. The page does not need it any more.)

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def count_queens(size: int) -> tuple[int, int]:
    """In how many ways is it possible? And how many queens were placed to find out?"""
    everything = (1 << size) - 1

    def place(columns: int, left: int, right: int) -> tuple[int, int]:
        if columns == everything:
            return 1, 0
        ways = placed = 0
        free = everything & ~(columns | left | right)
        while free:
            queen = free & -free  # the lowest free column, as a bit
            free -= queen
            more, below = place(columns | queen, (left | queen) << 1, (right | queen) >> 1)
            ways, placed = ways + more, placed + below + 1
        return ways, placed

    return place(0, 0, 0)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// In how many ways is it possible? And how many queens were placed to find out?
fn count_queens(size: u32) -> (u32, u32) {
    fn place(everything: u32, columns: u32, left: u32, right: u32) -> (u32, u32) {
        if columns == everything {
            return (1, 0);
        }
        let (mut ways, mut placed) = (0, 0);
        let mut free = everything & !(columns | left | right);
        while free != 0 {
            let queen = free & free.wrapping_neg(); // the lowest free column, as a bit
            free -= queen;
            let (more, below) = place(
                everything,
                columns | queen,
                (left | queen) << 1,
                (right | queen) >> 1,
            );
            (ways, placed) = (ways + more, placed + below + 1);
        }
        (ways, placed)
    }
    place((1 << size) - 1, 0, 0, 0)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// countQueens: in how many ways is it possible? And how many queens were placed to find out?
func countQueens(size int) (ways, placed int) {
	everything := 1<<size - 1
	var place func(columns, left, right int)
	place = func(columns, left, right int) {
		if columns == everything {
			ways++
			return
		}
		free := everything &^ (columns | left | right)
		for free != 0 {
			queen := free & -free // the lowest free column, as a bit
			free -= queen
			placed++
			place(columns|queen, (left|queen)<<1, (right|queen)>>1)
		}
	}
	place(0, 0, 0)
	return ways, placed
}
```

</div>
</div>

Instead of looking at all earlier queens, remember which columns are attacked, as one [bitset](/data-structures/hashing/bitset/) each for columns and for both kinds of diagonals. In the next row, the diagonals have moved by one place. So shift them.

Nothing is undone here either. The numbers are handed down as new values, and copying a number costs nothing. In Build 2, you can do the same with `columns`. Try it.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
print(*all_selections(["a", "b", "c"]))
for size in (3, 4, 8):
    columns = place_queens(size)
    print(f"{size} queens:", *(columns if columns else ["not possible"]))
print("700 megabytes:", *fill_best([320, 290, 270, 210, 180, 130], 700))
for size in (4, 8, 10):
    ways, placed = count_queens(size)
    print(f"size {size}: {ways} ways, {placed} queens placed, not {size**size}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
println!("{}", all_selections(&["a", "b", "c"]).join(" "));
for size in [3, 4, 8] {
    let columns = place_queens(size).map_or("not possible".to_string(), |columns| {
        columns
            .iter()
            .map(usize::to_string)
            .collect::<Vec<_>>()
            .join(" ")
    });
    println!("{size} queens: {columns}");
}
let files = fill_best(&[320, 290, 270, 210, 180, 130], 700);
let files: Vec<String> = files.iter().map(u32::to_string).collect();
println!("700 megabytes: {}", files.join(" "));
for size in [4u32, 8, 10] {
    let (ways, placed) = count_queens(size);
    println!(
        "size {size}: {ways} ways, {placed} queens placed, not {}",
        (size as u64).pow(size)
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
fmt.Println(strings.Join(allSelections([]string{"a", "b", "c"}), " "))
for _, size := range []int{3, 4, 8} {
	columns := strings.Trim(fmt.Sprint(placeQueens(size)), "[]")
	if columns == "" {
		columns = "not possible"
	}
	fmt.Printf("%d queens: %s\n", size, columns)
}
files := fillBest([]int{320, 290, 270, 210, 180, 130}, 700)
fmt.Println("700 megabytes:", strings.Trim(fmt.Sprint(files), "[]"))
for _, size := range []int{4, 8, 10} {
	ways, placed := countQueens(size)
	all := int(math.Pow(float64(size), float64(size)))
	fmt.Printf("size %d: %d ways, %d queens placed, not %d\n", size, ways, placed, all)
}
```

</div>
</div>

```text
abc ab ac a bc b c nothing
3 queens: not possible
4 queens: 1 3 0 2
8 queens: 0 4 7 5 2 6 1 3
700 megabytes: 290 270 130
size 4: 2 ways, 16 queens placed, not 256
size 8: 92 ways, 2056 queens placed, not 16777216
size 10: 724 ways, 35538 queens placed, not 10000000000
```

You can look up the numbers 2, 92 and 724. They have been known for a long time.

**Break it on purpose.**

**Break 1: forget to undo.** Leave out the line that takes the queen away again.

```text
3 queens: not possible
4 queens: not possible
8 queens: not possible
```

For 4 queens, it now says "not possible", although there are two solutions. The queen from the wrong attempt is still on the board, and is in everybody's way.

**Break 2: store the list and not a copy.** In Build 1, write `found.append(taken)`. You get eight answers, and all of them are empty: it is eight times the same list, and in the end everything has been taken out of it.

**Break 3: check only at the end.** Put down queens without checking, and check when all have been placed. The result is the same. But for the normal board, the program now looks at 16 million boards, and for 10 queens at ten billion.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def all_selections(items: list[str]) -> list[str]:
    """Every way to take some of the items."""
    found, taken = [], []

    def decide(i: int) -> None:
        if i == len(items):  # everything is decided
            found.append("".join(taken) or "nothing")
            return
        taken.append(items[i])  # first with it ...
        decide(i + 1)
        taken.pop()  # ... and then without it
        decide(i + 1)

    decide(0)
    return found


def place_queens(size: int) -> list[int] | None:
    """For each row, the column of its queen. No two may attack each other."""
    columns: list[int] = []

    def is_free(column: int) -> bool:
        row = len(columns)
        return all(c != column and abs(c - column) != row - r for r, c in enumerate(columns))

    def place() -> bool:
        if len(columns) == size:
            return True
        for column in range(size):
            if is_free(column):
                columns.append(column)  # choose
                if place():  # go on from here
                    return True
                columns.pop()  # it did not work: undo, and try the next one
        return False

    return columns if place() else None


def fill_best(sizes: list[int], space: int) -> list[int]:
    """Which of these files fill the space best?"""
    best: list[int] = []

    def decide(i: int, taken: list[int]) -> None:
        nonlocal best
        if sum(taken) > sum(best):
            best = taken  # better than everything so far
        if sum(taken) + sum(sizes[i:]) <= sum(best):
            return  # even with all the rest, it would not get any better
        if sum(taken) + sizes[i] <= space:
            decide(i + 1, taken + [sizes[i]])  # with it: a new list
        decide(i + 1, taken)  # without it: the old list, which nobody has changed

    decide(0, [])
    return best


def count_queens(size: int) -> tuple[int, int]:
    """In how many ways is it possible? And how many queens were placed to find out?"""
    everything = (1 << size) - 1

    def place(columns: int, left: int, right: int) -> tuple[int, int]:
        if columns == everything:
            return 1, 0
        ways = placed = 0
        free = everything & ~(columns | left | right)
        while free:
            queen = free & -free  # the lowest free column, as a bit
            free -= queen
            more, below = place(columns | queen, (left | queen) << 1, (right | queen) >> 1)
            ways, placed = ways + more, placed + below + 1
        return ways, placed

    return place(0, 0, 0)


if __name__ == "__main__":
    print(*all_selections(["a", "b", "c"]))
    for size in (3, 4, 8):
        columns = place_queens(size)
        print(f"{size} queens:", *(columns if columns else ["not possible"]))
    print("700 megabytes:", *fill_best([320, 290, 270, 210, 180, 130], 700))
    for size in (4, 8, 10):
        ways, placed = count_queens(size)
        print(f"size {size}: {ways} ways, {placed} queens placed, not {size**size}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Every way to take some of the items.
fn all_selections(items: &[&str]) -> Vec<String> {
    fn decide(items: &[&str], taken: &mut Vec<String>, found: &mut Vec<String>) {
        let Some((first, rest)) = items.split_first() else {
            // everything is decided
            found.push(if taken.is_empty() {
                "nothing".to_string()
            } else {
                taken.concat()
            });
            return;
        };
        taken.push(first.to_string()); // first with it ...
        decide(rest, taken, found);
        taken.pop(); // ... and then without it
        decide(rest, taken, found);
    }
    let mut found = Vec::new();
    decide(items, &mut Vec::new(), &mut found);
    found
}

fn is_free(columns: &[usize], column: usize) -> bool {
    let row = columns.len();
    columns
        .iter()
        .enumerate()
        .all(|(r, &c)| c != column && c.abs_diff(column) != row - r)
}

/// For each row, the column of its queen. No two may attack each other.
fn place_queens(size: usize) -> Option<Vec<usize>> {
    fn place(columns: &mut Vec<usize>, size: usize) -> bool {
        if columns.len() == size {
            return true;
        }
        for column in 0..size {
            if is_free(columns, column) {
                columns.push(column); // choose
                if place(columns, size) {
                    return true; // go on from here
                }
                columns.pop(); // it did not work: undo, and try the next one
            }
        }
        false
    }
    let mut columns = Vec::new();
    place(&mut columns, size).then_some(columns)
}

/// Which of these files fill the space best?
fn fill_best(sizes: &[u32], space: u32) -> Vec<u32> {
    fn decide(rest: &[u32], taken: Vec<u32>, space: u32, best: &mut Vec<u32>) {
        let used: u32 = taken.iter().sum();
        if used > best.iter().sum() {
            *best = taken.clone(); // better than everything so far
        }
        if used + rest.iter().sum::<u32>() <= best.iter().sum() {
            return; // even with all the rest, it would not get any better
        }
        if used + rest[0] <= space {
            let with_it = [&taken[..], &rest[..1]].concat(); // with it: a new list
            decide(&rest[1..], with_it, space, best);
        }
        decide(&rest[1..], taken, space, best); // without it: the old list, unchanged
    }
    let mut best = Vec::new();
    decide(sizes, Vec::new(), space, &mut best);
    best
}

/// In how many ways is it possible? And how many queens were placed to find out?
fn count_queens(size: u32) -> (u32, u32) {
    fn place(everything: u32, columns: u32, left: u32, right: u32) -> (u32, u32) {
        if columns == everything {
            return (1, 0);
        }
        let (mut ways, mut placed) = (0, 0);
        let mut free = everything & !(columns | left | right);
        while free != 0 {
            let queen = free & free.wrapping_neg(); // the lowest free column, as a bit
            free -= queen;
            let (more, below) = place(
                everything,
                columns | queen,
                (left | queen) << 1,
                (right | queen) >> 1,
            );
            (ways, placed) = (ways + more, placed + below + 1);
        }
        (ways, placed)
    }
    place((1 << size) - 1, 0, 0, 0)
}

fn main() {
    println!("{}", all_selections(&["a", "b", "c"]).join(" "));
    for size in [3, 4, 8] {
        let columns = place_queens(size).map_or("not possible".to_string(), |columns| {
            columns
                .iter()
                .map(usize::to_string)
                .collect::<Vec<_>>()
                .join(" ")
        });
        println!("{size} queens: {columns}");
    }
    let files = fill_best(&[320, 290, 270, 210, 180, 130], 700);
    let files: Vec<String> = files.iter().map(u32::to_string).collect();
    println!("700 megabytes: {}", files.join(" "));
    for size in [4u32, 8, 10] {
        let (ways, placed) = count_queens(size);
        println!(
            "size {size}: {ways} ways, {placed} queens placed, not {}",
            (size as u64).pow(size)
        );
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
	"slices"
	"strings"
)

// allSelections: every way to take some of the items.
func allSelections(items []string) (found []string) {
	var taken []string
	var decide func(i int)
	decide = func(i int) {
		if i == len(items) { // everything is decided
			if len(taken) == 0 {
				found = append(found, "nothing")
			} else {
				found = append(found, strings.Join(taken, ""))
			}
			return
		}
		taken = append(taken, items[i]) // first with it ...
		decide(i + 1)
		taken = taken[:len(taken)-1] // ... and then without it
		decide(i + 1)
	}
	decide(0)
	return found
}

func isFree(columns []int, column int) bool {
	for r, c := range columns {
		distance := len(columns) - r
		if c == column || c == column-distance || c == column+distance {
			return false
		}
	}
	return true
}

// placeQueens: for each row, the column of its queen. No two may attack each other.
func placeQueens(size int) []int {
	var columns []int
	var place func() bool
	place = func() bool {
		if len(columns) == size {
			return true
		}
		for column := range size {
			if isFree(columns, column) {
				columns = append(columns, column) // choose
				if place() {                      // go on from here
					return true
				}
				columns = columns[:len(columns)-1] // it did not work: undo, and try the next
			}
		}
		return false
	}
	place()
	return columns // empty if it is not possible
}

func sum(list []int) (total int) {
	for _, value := range list {
		total += value
	}
	return total
}

// fillBest: which of these files fill the space best?
func fillBest(sizes []int, space int) (best []int) {
	var decide func(i int, taken []int)
	decide = func(i int, taken []int) {
		if sum(taken) > sum(best) {
			best = taken // better than everything so far
		}
		if sum(taken)+sum(sizes[i:]) <= sum(best) {
			return // even with all the rest, it would not get any better
		}
		if sum(taken)+sizes[i] <= space {
			decide(i+1, slices.Concat(taken, sizes[i:i+1])) // with it: a new list
		}
		decide(i+1, taken) // without it: the old list, which nobody has changed
	}
	decide(0, nil)
	return best
}

// countQueens: in how many ways is it possible? And how many queens were placed to find out?
func countQueens(size int) (ways, placed int) {
	everything := 1<<size - 1
	var place func(columns, left, right int)
	place = func(columns, left, right int) {
		if columns == everything {
			ways++
			return
		}
		free := everything &^ (columns | left | right)
		for free != 0 {
			queen := free & -free // the lowest free column, as a bit
			free -= queen
			placed++
			place(columns|queen, (left|queen)<<1, (right|queen)>>1)
		}
	}
	place(0, 0, 0)
	return ways, placed
}

func main() {
	fmt.Println(strings.Join(allSelections([]string{"a", "b", "c"}), " "))
	for _, size := range []int{3, 4, 8} {
		columns := strings.Trim(fmt.Sprint(placeQueens(size)), "[]")
		if columns == "" {
			columns = "not possible"
		}
		fmt.Printf("%d queens: %s\n", size, columns)
	}
	files := fillBest([]int{320, 290, 270, 210, 180, 130}, 700)
	fmt.Println("700 megabytes:", strings.Trim(fmt.Sprint(files), "[]"))
	for _, size := range []int{4, 8, 10} {
		ways, placed := countQueens(size)
		all := int(math.Pow(float64(size), float64(size)))
		fmt.Printf("size %d: %d ways, %d queens placed, not %d\n", size, ways, placed, all)
	}
}
```

</div>
</div>

## In your standard library

Python has a module for the complete search. It is good for trying things out:

| Python `itertools` | Gives |
| --- | --- |
| `product("ab", repeat=3)` | All combinations with repetition: 8 |
| `permutations(items)` | All orders |
| `combinations(items, 3)` | All selections of three |

In Rust and Go, there is nothing of the kind. The important point is that none of these can be **pruned**. They give you everything, up to the end.

For real timetables and rosters, use a *solver*: Google's OR-Tools, or MiniZinc. They are backtracking with fifty years of experience built in.

## Put it to work

### Sudoku

*Fill in the empty cells, so that each row, each column and each square contains every digit once.*

It is the same pattern: choose an empty cell, try each digit that fits, go on, undo. To check quickly, remember for each row, column and square which digits are in use.

The interesting part is the question of *which* cell comes next. The program can do both: simply the first empty one, or the one with the fewest possibilities.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def solve(puzzle: str, best_first: bool) -> tuple[str, int]:
    """Fills in all the dots. Also says how many digits were written on the way."""
    cells = [0 if c == "." else int(c) for c in puzzle]
    used = [[set() for _ in range(9)] for _ in range(3)]  # digits in each row, column, square
    written = 0

    def groups(cell: int) -> list[set[int]]:
        row, column = divmod(cell, 9)
        return [used[0][row], used[1][column], used[2][row // 3 * 3 + column // 3]]

    def candidates(cell: int) -> list[int]:
        a, b, c = groups(cell)
        return [d for d in range(1, 10) if d not in a and d not in b and d not in c]

    def fill() -> bool:
        nonlocal written
        empty = [cell for cell in range(81) if cells[cell] == 0]
        if not empty:
            return True
        cell = min(empty, key=lambda cell: len(candidates(cell))) if best_first else empty[0]
        for digit in candidates(cell):
            written += 1
            cells[cell] = digit
            for group in groups(cell):
                group.add(digit)
            if fill():
                return True
            cells[cell] = 0
            for group in groups(cell):
                group.remove(digit)
        return False

    for cell in range(81):
        if cells[cell]:
            for group in groups(cell):
                group.add(cells[cell])
    fill()
    return "".join(map(str, cells)), written


if __name__ == "__main__":
    puzzle = "53..7....6..195....98....6.8...6...34..8.3..17...2...6.6....28....419..5....8..79"
    solution, first_empty = solve(puzzle, best_first=False)
    same, fewest_choices = solve(puzzle, best_first=True)
    assert solution == same
    for row in range(0, 81, 27):
        print(solution[row : row + 9], solution[row + 9 : row + 18], solution[row + 18 : row + 27])
    print("digits written, first empty cell first:", first_empty)
    print("digits written, cell with fewest choices first:", fewest_choices)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Sudoku {
    cells: Vec<usize>,
    used: [[[bool; 10]; 9]; 3], // digits in each row, column, square
    best_first: bool,
    written: u32,
}

fn groups(cell: usize) -> [usize; 3] {
    let (row, column) = (cell / 9, cell % 9);
    [row, column, row / 3 * 3 + column / 3]
}

impl Sudoku {
    fn new(puzzle: &str, best_first: bool) -> Self {
        let used = [[[false; 10]; 9]; 3];
        let mut sudoku = Sudoku {
            cells: vec![0; 81],
            used,
            best_first,
            written: 0,
        };
        for (cell, c) in puzzle.chars().enumerate() {
            if let Some(digit) = c.to_digit(10) {
                sudoku.set(cell, digit as usize, true);
            }
        }
        sudoku
    }

    fn set(&mut self, cell: usize, digit: usize, on: bool) {
        self.cells[cell] = if on { digit } else { 0 };
        for (kind, group) in groups(cell).into_iter().enumerate() {
            self.used[kind][group][digit] = on;
        }
    }

    fn candidates(&self, cell: usize) -> Vec<usize> {
        let [row, column, square] = groups(cell);
        let is_used =
            |d: usize| self.used[0][row][d] || self.used[1][column][d] || self.used[2][square][d];
        (1..10).filter(|&d| !is_used(d)).collect()
    }

    /// Fills in all empty cells. Also counts how many digits were written on the way.
    fn fill(&mut self) -> bool {
        let mut empty = (0..81).filter(|&cell| self.cells[cell] == 0);
        let next = if self.best_first {
            empty.min_by_key(|&cell| self.candidates(cell).len())
        } else {
            empty.next()
        };
        let Some(cell) = next else { return true };
        for digit in self.candidates(cell) {
            self.written += 1;
            self.set(cell, digit, true);
            if self.fill() {
                return true;
            }
            self.set(cell, digit, false);
        }
        false
    }
}

fn main() {
    let puzzle =
        "53..7....6..195....98....6.8...6...34..8.3..17...2...6.6....28....419..5....8..79";
    let (mut plain, mut clever) = (Sudoku::new(puzzle, false), Sudoku::new(puzzle, true));
    assert!(plain.fill() && clever.fill() && plain.cells == clever.cells);
    let rows: Vec<String> = plain
        .cells
        .chunks(9)
        .map(|row| row.iter().map(usize::to_string).collect())
        .collect();
    for three in rows.chunks(3) {
        println!("{}", three.join(" "));
    }
    println!("digits written, first empty cell first: {}", plain.written);
    println!(
        "digits written, cell with fewest choices first: {}",
        clever.written
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type Sudoku struct {
	cells     [81]int
	used      [3][9][10]bool // digits in each row, column, square
	bestFirst bool
	written   int
}

func groups(cell int) [3]int {
	row, column := cell/9, cell%9
	return [3]int{row, column, row/3*3 + column/3}
}

func (s *Sudoku) set(cell, digit int, on bool) {
	s.cells[cell] = 0
	if on {
		s.cells[cell] = digit
	}
	for kind, group := range groups(cell) {
		s.used[kind][group][digit] = on
	}
}

func (s *Sudoku) candidates(cell int) (digits []int) {
	g := groups(cell)
	for d := 1; d < 10; d++ {
		if !s.used[0][g[0]][d] && !s.used[1][g[1]][d] && !s.used[2][g[2]][d] {
			digits = append(digits, d)
		}
	}
	return digits
}

// Fill fills in all empty cells. Also counts how many digits were written on the way.
func (s *Sudoku) Fill() bool {
	next, choices := -1, []int(nil)
	for cell, digit := range s.cells {
		if digit != 0 {
			continue
		}
		if c := s.candidates(cell); next < 0 || s.bestFirst && len(c) < len(choices) {
			next, choices = cell, c
		}
	}
	if next < 0 {
		return true
	}
	for _, digit := range choices {
		s.written++
		s.set(next, digit, true)
		if s.Fill() {
			return true
		}
		s.set(next, digit, false)
	}
	return false
}

func main() {
	puzzle := "53..7....6..195....98....6.8...6...34..8.3..17...2...6.6....28....419..5....8..79"
	plain, clever := Sudoku{}, Sudoku{bestFirst: true}
	for cell, c := range puzzle {
		if c != '.' {
			plain.set(cell, int(c-'0'), true)
			clever.set(cell, int(c-'0'), true)
		}
	}
	if !plain.Fill() || !clever.Fill() || plain.cells != clever.cells {
		panic("no solution")
	}
	for cell, digit := range plain.cells {
		fmt.Print(digit)
		if cell%27 == 26 {
			fmt.Println()
		} else if cell%9 == 8 {
			fmt.Print(" ")
		}
	}
	fmt.Println("digits written, first empty cell first:", plain.written)
	fmt.Println("digits written, cell with fewest choices first:", clever.written)
}
```

</div>
</div>

```text
534678912 672195348 198342567
859761423 426853791 713924856
961537284 287419635 345286179
digits written, first empty cell first: 4208
digits written, cell with fewest choices first: 51
```

The same puzzle, the same program, one line of difference: **80 times fewer attempts**. With hard puzzles, the difference is even greater.

### Which invoices belong to this payment?

*A customer has paid 2,050 euros, without saying what for. Which of the open invoices add up to exactly this amount?*

Take it or leave it, for each invoice. With 16 invoices, that is 65,536 selections. There are two signs that it is pointless to go on:

- It is **already too much**.
- Even with **all** the rest, it is not enough.

For the second one, compute beforehand how much the rest is worth: these are [prefix sums](/algorithms/lists/prefix-sums/), from the back.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def which_invoices(amounts: list[int], total: int, careful: bool) -> tuple[list[int], int]:
    """Which of them add up to exactly this total? Also counts the decisions."""
    amounts = sorted(amounts, reverse=True)
    rest = [0]  # add up from the back. Turned round, rest[i] is the sum of all amounts from i on
    for amount in reversed(amounts):
        rest.append(rest[-1] + amount)
    rest.reverse()
    chosen: list[int] = []
    decisions = 0

    def decide(i: int, missing: int) -> bool:
        nonlocal decisions
        decisions += 1
        if missing == 0:
            return True
        if i == len(amounts):
            return False
        if careful and (missing < 0 or rest[i] < missing):
            return False  # already too much, or all the others together are not enough
        chosen.append(amounts[i])
        if decide(i + 1, missing - amounts[i]):
            return True
        chosen.pop()
        return decide(i + 1, missing)

    return (chosen if decide(0, total) else []), decisions


if __name__ == "__main__":
    amounts = [419, 85, 310, 127, 268, 94, 201, 356, 73, 145, 232, 178, 62, 399, 111, 287]
    for careful in (False, True):
        chosen, decisions = which_invoices(amounts, 2050, careful)
        print(*chosen, "in", decisions, "decisions")
    chosen, decisions = which_invoices(amounts, 3300, careful=True)
    print(chosen if chosen else "3300: not possible", "after", decisions, "decisions")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Search {
    amounts: Vec<i32>,
    rest: Vec<i32>, // rest[i] is the sum of all amounts from i on
    careful: bool,
    chosen: Vec<i32>,
    decisions: u32,
}

impl Search {
    fn new(amounts: &[i32], careful: bool) -> Self {
        let mut amounts = amounts.to_vec();
        amounts.sort_by(|a, b| b.cmp(a));
        let rest = (0..=amounts.len())
            .map(|i| amounts[i..].iter().sum())
            .collect();
        Search {
            amounts,
            rest,
            careful,
            chosen: Vec::new(),
            decisions: 0,
        }
    }

    /// Which of them add up to exactly this total? Also counts the decisions.
    fn decide(&mut self, i: usize, missing: i32) -> bool {
        self.decisions += 1;
        if missing == 0 {
            return true;
        }
        if i == self.amounts.len() {
            return false;
        }
        if self.careful && (missing < 0 || self.rest[i] < missing) {
            return false; // already too much, or all the others together are not enough
        }
        self.chosen.push(self.amounts[i]);
        if self.decide(i + 1, missing - self.amounts[i]) {
            return true;
        }
        self.chosen.pop();
        self.decide(i + 1, missing)
    }
}

fn main() {
    let amounts = [
        419, 85, 310, 127, 268, 94, 201, 356, 73, 145, 232, 178, 62, 399, 111, 287,
    ];
    for careful in [false, true] {
        let mut search = Search::new(&amounts, careful);
        assert!(search.decide(0, 2050));
        let chosen: Vec<String> = search.chosen.iter().map(i32::to_string).collect();
        println!("{} in {} decisions", chosen.join(" "), search.decisions);
    }
    let mut search = Search::new(&amounts, true);
    assert!(!search.decide(0, 3300));
    println!("3300: not possible after {} decisions", search.decisions);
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

// whichInvoices: which of them add up to exactly this total? Also counts the decisions.
func whichInvoices(amounts []int, total int, careful bool) (chosen []int, decisions int) {
	amounts = slices.Clone(amounts)
	slices.Sort(amounts)
	slices.Reverse(amounts)
	rest := make([]int, len(amounts)+1) // rest[i] is the sum of all amounts from i on
	for i := len(amounts) - 1; i >= 0; i-- {
		rest[i] = rest[i+1] + amounts[i]
	}
	var decide func(i, missing int) bool
	decide = func(i, missing int) bool {
		decisions++
		if missing == 0 {
			return true
		}
		if i == len(amounts) {
			return false
		}
		if careful && (missing < 0 || rest[i] < missing) {
			return false // already too much, or all the others together are not enough
		}
		chosen = append(chosen, amounts[i])
		if decide(i+1, missing-amounts[i]) {
			return true
		}
		chosen = chosen[:len(chosen)-1]
		return decide(i+1, missing)
	}
	decide(0, total)
	return chosen, decisions
}

func main() {
	amounts := []int{419, 85, 310, 127, 268, 94, 201, 356, 73, 145, 232, 178, 62, 399, 111, 287}
	for _, careful := range []bool{false, true} {
		chosen, decisions := whichInvoices(amounts, 2050, careful)
		fmt.Println(strings.Trim(fmt.Sprint(chosen), "[]"), "in", decisions, "decisions")
	}
	if chosen, decisions := whichInvoices(amounts, 3300, true); len(chosen) == 0 {
		fmt.Println("3300: not possible after", decisions, "decisions")
	}
}
```

</div>
</div>

```text
419 399 356 310 232 178 94 62 in 6901 decisions
419 399 356 310 232 178 94 62 in 445 decisions
3300: not possible after 33 decisions
```

Look at the last line. 3,300 is not possible, and the program knows that after 33 decisions, without trying the 65,536 selections. Showing that there is **no** solution is often the hardest part, and good pruning helps the most there.

It also helps to begin with the large amounts. They decide more.

## Where it is used

- **Timetables and rosters**, room plans, seating plans.
- **Regular expressions.** Many libraries try the possibilities by backtracking. With an unlucky pattern, that takes forever: in July 2019, a single such pattern brought down Cloudflare's servers all over the world for almost half an hour. Go and Rust use a different method for this reason.
- **Package managers.** Which versions fit together?
- **Compilers and proof systems.** SAT solvers check whether a chip or a program can do something wrong.
- **Puzzles and games.** In chess, it is called alpha-beta search.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- A row of decisions with strict rules.
- You can tell early that something cannot work.
- Small sizes: up to about 20 items for "take it or leave it", and up to about 10 for orders. With good pruning, much more is possible.
- You need only *one* solution.
- You want to be certain that there is none.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Mistakes only show at the very end. Then it is a complete search.
- The same situation comes up again and again on different paths. [Dynamic programming](/algorithms/dynamic-programming/).
- "Good" is good enough, and the input is large. [Greedy](/algorithms/greedy/), or a method that improves step by step.

</div>
</div>

## Drawbacks

- **Its time cannot be predicted.** One puzzle takes a millisecond, and the next one an hour.
- **Undoing is prone to mistakes.**
- **Deep recursion.** Python stops after 1,000 levels.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Many paths lead to the same situation | [Dynamic programming](/algorithms/dynamic-programming/) | Answers each one only once. |
| The best choice is always clear | [Greedy](/algorithms/greedy/) | No going back needed. |
| The *shortest* solution | [Breadth-first search](/algorithms/graph/traversals-bfs-dfs/) | Finds the closest one first. |
| Large plans with many rules | A solver | Far better pruning than you can write yourself. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "*all* ways to …", "every possible order" | You have to list them, so you have to walk all of them. |
| "fill in the rest, so that all rules are kept" | One decision after the other, with rules. |
| "is there any at all?", with at most 20 things | Try it out, and turn back early. |

**Change one sentence.** "*Print* all ways to pay 10 euros." Backtracking. "*How many* ways are there to pay 10 euros?" Nobody wants to see them, so you do not have to walk them one by one. The same rest comes up again and again, and that is [dynamic programming](/algorithms/dynamic-programming/counting-chance-games/).

**The question that decides.** Can I see early that a beginning leads nowhere? The earlier, the better. If you only see it at the very end, you have to try everything.

## Check yourself

<details class="check">
<summary>What are the three steps that every backtracking function repeats?</summary>
<p>Choose something, go on from there, and take it back.</p>
</details>

<details class="check">
<summary>Why does an early check save so much more than a late one?</summary>
<p>It cuts off the whole tree below. In row 1 of the normal board, that is <code>8⁶</code> boards at once.</p>
</details>

<details class="check">
<summary>Your program finds solutions, but the list contains the same one ten times. What happened?</summary>
<p>You stored the working list itself, and not a copy.</p>
</details>

<details class="check">
<summary>Two cells are empty: one with 2 possibilities, and one with 7. Which comes first, and why?</summary>
<p>The one with 2. Being wrong costs only one attempt there. And its digit may make the 7 fewer.</p>
</details>

<details class="check">
<summary>How much memory does it need for the board with 10 queens?</summary>
<p>Ten numbers. Only the current path has to be remembered, and not the tree.</p>
</details>

## Practice

The expected results are in brackets.

1. **All orders** of a list with different items, without the library. (For `abc` there are 6, and for `abcd` 24)
2. **All ways to set `n` pairs of brackets** correctly: for 2, `(())` and `()()`. (There are 5 for 3 pairs, and 14 for 4)
3. **Letters on a phone.** On old phones, 2 stands for `abc`, 3 for `def`, 4 for `ghi`, 5 for `jkl`, and 6 for `mno`. Print all rows of letters that 4-3-5-5-6 can be. (There are 243, and one of them is a well-known word.)
4. **A word in a grid.** Can you find it by going from letter to letter, up, down, left or right, without using one twice? (In the rows `tap`, `oce` and `nst`: `taco` yes, `coc` no)
5. **Colour a map** with four colours, so that neighbours are different. (One country lies in the middle, and five others lie around it in a ring. Each of these has the middle and two others as neighbours. With four colours it works, with three it does not.)
6. **Fair teams.** Divide 20 people into two groups, so that the total weights are as close to each other as possible. (For `4 7 1 9 6 8`, the totals are 17 and 18. For the 20 weights 50, 53, 56 and so on up to 107, they are equal.)
7. **Twice the same.** All selections of `a a b`, but each one only once. (6: `aab aa ab a b` and nothing)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Remember which ones are in use. Or swap each remaining item to the current place, and swap it back.</p>
<p><strong>2.</strong> Two rules are enough: at most <code>n</code> opening ones, and never more closing than opening ones.</p>
<p><strong>3.</strong> Three possibilities for each place. With a <a href="/data-structures/trees/trie/">trie</a> of all words, you notice early that no word begins like that.</p>
<p><strong>4.</strong> Mark the field while you are on the path, and remove the mark when going back.</p>
<p><strong>5.</strong> Next is always the country with the fewest colours left.</p>
<p><strong>6.</strong> Take or leave, with "the best so far" as in Build 3. The best is the one whose weight is closest to one half of all. Put the first person into group one, since otherwise you find everything twice. For many more people, use dynamic programming over the weight.</p>
<p><strong>7.</strong> Sort, and use Build 1. Before you go on <em>without</em> an item, skip all items that are equal to it.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def all_orders(items: str) -> list[str]:  # 1. who comes next?
    found, row, used = [], [], [False] * len(items)

    def place() -> None:
        if len(row) == len(items):
            found.append("".join(row))
            return
        for i, item in enumerate(items):
            if not used[i]:
                used[i] = True
                row.append(item)
                place()
                row.pop()
                used[i] = False

    place()
    return found


def brackets(pairs: int) -> list[str]:  # 2. two rules
    found = []

    def go_on(text: str, opened: int, closed: int) -> None:
        if len(text) == 2 * pairs:
            found.append(text)
            return
        if opened < pairs:
            go_on(text + "(", opened + 1, closed)
        if closed < opened:
            go_on(text + ")", opened, closed + 1)

    go_on("", 0, 0)
    return found


KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno"}


def phone(number: str) -> list[str]:  # 3. one decision for each digit
    if number == "":
        return [""]
    rest = phone(number[1:])
    return [letter + end for letter in KEYS[number[0]] for end in rest]


def in_grid(grid: list[str], word: str) -> bool:  # 4. mark, go on, unmark
    used = set()

    def step(y: int, x: int, i: int) -> bool:
        if i == len(word):
            return True
        if not (0 <= y < len(grid) and 0 <= x < len(grid[0])):
            return False
        if (y, x) in used or grid[y][x] != word[i]:
            return False
        used.add((y, x))
        around = ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1))
        found = any(step(b, a, i + 1) for b, a in around)
        used.remove((y, x))
        return found

    fields = [(y, x) for y in range(len(grid)) for x in range(len(grid[0]))]
    return any(step(y, x, 0) for y, x in fields)


# 5.
def colour(borders: dict[str, str], colours: int) -> dict[str, int] | None:
    chosen: dict[str, int] = {}

    def free(country: str) -> list[int]:
        taken = {chosen.get(other) for other in borders[country]}
        return [c for c in range(colours) if c not in taken]

    def paint() -> bool:
        waiting = [country for country in borders if country not in chosen]
        if not waiting:
            return True
        # the hardest one next
        country = min(waiting, key=lambda c: len(free(c)))
        for c in free(country):
            chosen[country] = c
            if paint():
                return True
            del chosen[country]
        return False

    return chosen if paint() else None


def teams(weights: list[int]) -> tuple[int, int]:  # 6. close to one half
    total, best = sum(weights), 0

    def decide(i: int, taken: int) -> None:
        nonlocal best
        if 2 * taken > total or best == total // 2:
            return  # too heavy already, or it cannot get any better
        best = max(best, taken)
        if i < len(weights):
            decide(i + 1, taken + weights[i])
            decide(i + 1, taken)

    decide(0, 0)
    return best, total - best


def different_selections(items: str) -> list[str]:  # 7. skip the equal ones
    items, found = "".join(sorted(items)), []

    def decide(i: int, taken: str) -> None:
        if i == len(items):
            found.append(taken or "nothing")
            return
        decide(i + 1, taken + items[i])
        after = i
        while after < len(items) and items[after] == items[i]:
            after += 1
        decide(after, taken)  # without this one, and without its copies

    decide(0, "")
    return found


if __name__ == "__main__":
    print(all_orders("abc"), len(all_orders("abcd")))
    print(brackets(2), len(brackets(3)), len(brackets(4)))
    words = phone("43556")
    print(len(words), "hello" in words)
    grid = ["tap", "oce", "nst"]
    print(in_grid(grid, "taco"), in_grid(grid, "coc"))
    ring = {"M": "ABCDE", "A": "MBE", "B": "MAC"}
    ring |= {"C": "MBD", "D": "MCE", "E": "MDA"}
    print(colour(ring, 4), colour(ring, 3))
    print(teams([4, 7, 1, 9, 6, 8]), teams(list(range(50, 108, 3))))
    print(different_selections("aab"))
```

In exercise 6, `decide` stops as soon as one group is heavier than one half. That group could just as well be the other one. So nothing is lost, and there is no need to put the first person anywhere.

In exercise 7, think of the copies of `a` as “how many of them do I take?”. `aab` with the first `a` and without the second is the same selection as the other way round. So whoever leaves out one `a` must leave out all that are still to come.

</details>
