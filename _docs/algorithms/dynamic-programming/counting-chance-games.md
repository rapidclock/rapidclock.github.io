---
title: Counting, Chance and Games
kind: technique
description: Nothing here is “the best”. You count all ways, work out a chance, or play against somebody who wants the opposite. The table stays the same. Only one question decides how the answers are joined, namely who makes the next decision.
level: Intermediate
time: 50 min
prereqs:
  - /algorithms/dynamic-programming/knapsack/
next:
  - /algorithms/dynamic-programming/faster-and-smaller/
---

## The problem

Three questions, and in none of them you look for the best of anything.

1. In how many ways can **three dice** show 10 together?
2. You walk along a street, and throw a die again and again to see how far you go. **How likely** is it that you ever stop on field 10?
3. There are 30 stones on the table. You take turns, and each may take 1, 3 or 4. Whoever takes the last one wins. **Who wins**, if nobody makes a mistake?

With three dice, you could still write down all 216 cases. With 30 dice, there are 221,073,919,720,733,357,899,776.

All three are dynamic programming, with the notes that you already know. What is new is only how the answers are put together.

## Building the idea

### Step 1: Count

What did the last die show? A 1, or a 2, or …, or a 6. If it was a 1, the other two showed 9. If it was a 2, they showed 8.

Nobody *chooses* here. All six cases count. So do not take the best of them, but **add them up**:

```text
ways(3 dice, 10) = ways(2 dice, 9) + ways(2 dice, 8) + … + ways(2 dice, 4)
                 =       4         +       5         + 6 + 5 + 4 +   3        = 27
```

```text
total:    1   2   3   4   5   6   7   8   9  10
0 dice    .   .   .   .   .   .   .   .   .   .      but 1 way for a total of 0
1 die     1   1   1   1   1   1   .   .   .   .
2 dice    .   1   2   3   4   5   6   5   4   3
3 dice    .   .   1   3   6  10  15  21  25  27
```

And the start? With no dice, there is **one** way to show 0: do nothing. With a 0 there, the whole table would be 0.

### Step 2: Count nothing twice

When you look for the best, it does not matter if you look at the same solution twice. The largest number stays the largest. When you **count**, it is a mistake.

So for counting, ask one more question: *does every solution come out of exactly one row of decisions?* "What did the last die show?" is safe, because it showed exactly one number. "Is there a 6 among them?" is not, because with two sixes, you would find the same throw twice. [Handfuls and orders](/algorithms/dynamic-programming/knapsack/) was the same trap.

### Step 3: Chance

How likely is it that you stop on field 10? You came from field 9 with a 1, or from field 8 with a 2, and so on. Each of these throws has a chance of one in six. So take a sixth of each, and add up:

```text
chance(10) = chance(9)/6 + chance(8)/6 + … + chance(4)/6
```

You start on field 0, so that chance is 1. Then the table begins:

```text
field:     0      1      2      3      4      5      6      7      8      9     10
chance:    1   0.167  0.194  0.227  0.265  0.309  0.360  0.254  0.268  0.280  0.289
```

These numbers do not add up to 1. They do not have to, since you stop on many fields. Far away, they get close to 0.286. That is 1 in 3.5, and an average throw takes you 3.5 fields further.

### Step 4: How many on average?

How many throws does it take to get past field 9? That is 10 fields or more.

> `throws(n)`: the average number of throws while there are still `n` fields to go.

One throw for sure. After that, one of six rests is left, all equally likely. So take their **average**:

```text
throws(10) = 1 + the average of   throws(9), throws(8), … , throws(4)   =  3.32
```

It is the old "1 + the smallest of", with "the average" in place of "the smallest". When *you* choose, take the best. When a die chooses, take the average.

### Step 5: Somebody works against you

Now the stones. Begin with small numbers, and write down whether **the one whose turn it is** can win.

- **0 stones:** the other one has just taken the last stone. Lost.
- **1 stone:** take it. Won.
- **2 stones:** you can only take 1. That leaves 1, and the other one wins. Lost.
- **3 or 4 stones:** take all. Won.
- **5 stones:** take 3. That leaves 2, and with 2, the other one is lost. **Won.**

There is the rule. You do not need a plan. You need *one* move that puts the other one into a lost position:

```text
wins(stones)  =  is there a move, so that NOT wins(what is left)?
```

If there is none, you are lost yourself, whatever you do. The lost positions are 0, 2, 7, 9, 14, 16, 21, 23, 28 and 30. So with 30 stones, the *second* player wins. And if you see how the list goes on, you can win this game without a computer.

### Step 6: By how much?

In a row are the numbers **8, 15, 3 and 7**. You take turns, and each takes one from the left or the right end. Whoever has the larger sum wins.

Always take the larger end? You take the 8, and the other one says thank you and takes the 15. You lose 15 to 18. Begin with the 7 instead. Now 8, 15 and 3 are left. Whether the other one takes the 8 or the 3, the 15 is then at an end, and it is yours: 22 to 11.

The trick is a single number: **by how much does the one whose turn it is win?** If I take the 8, the other one is on turn with the rest, and wins by `lead(rest)`. That is bad for me. So subtract it:

```text
lead(i, j) = the larger of   row[i] - lead(i + 1, j)     take the left one
                             row[j] - lead(i, j - 1)     take the right one
```

The *minus sign* is the whole game. There is one function for both players, because both want the same thing for themselves.

### Step 7: Who decides?

This is the question that sorts every problem of this section:

| Who decides next? | Join the answers with |
| --- | --- |
| **I do** | the best one: the largest, the smallest |
| **All** possibilities count | plus |
| **Chance** decides | the average, each with its chance |
| **Somebody against me** | the best one *for them*, with a minus |
| I ask only **whether** it is possible | or |

In many games, they take turns: you choose, then the die falls, then the other one chooses. Then use one after the other: the best, of the averages, of the best.

### Step 8: Seen from another side

**Water.** Pour one litre of water onto field 0. From each field, six pipes of the same size lead on to the next six. How much water flows through field 10? 0.289 litres. That is the chance.

**Copies.** For counting, imagine a walker on the starting field. At every fork, the walker splits into as many copies as there are ways. How many arrive at the end? That many ways there are.

In both pictures, the numbers flow *forwards*, from each field to the later ones. This is the "push" from [Recursive to Iterative](/algorithms/dynamic-programming/recursive-and-iterative/).

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | Dice | Taking from the ends |
| --- | --- | --- |
| Question | `ways(dice, total)`: how many ways to show this total | `lead(i, j)`: by how much the one on turn wins, with `i` to `j` left |
| Choices | what the last die shows. Nobody chooses | left end or right end |
| Rule | the sum of `ways(dice - 1, total - face)` | the larger one of number minus `lead` of the rest |
| Stop | no dice: 1 way for 0, none for anything else | nothing left: 0 |
| Order | die by die | short ranges before long ones |
| Answer | `ways(3, 10)` | `lead(first, last)` |
| Cost | `O(dice × total × 6)` | `O(n²)` |

</div>

There is no walk back when you count. All ways are in the number, not one of them.

## What people get wrong

- **"There are 0 ways to do nothing."** There is exactly one.
- **"The chances in the table must add up to 1."** Only if exactly one of the cases can happen. You may visit many fields.
- **"I take what is best for me right now."** Look at what you leave for the other one. That is what a game is about.
- **"I need one function for me, and one for the other player."** One is enough, with a minus. Two is where the mistakes creep in.
- **"Perfect play means that I win by the most."** It means that nobody can push you below this result. Against somebody who makes mistakes, you may even get more.
- **"Large numbers are no problem."** In Python, they are not. In Rust and Go, counts get too large for 64 bits very soon. That is why so many exercises ask for the remainder after dividing by 1,000,000,007.

## Try it yourself

{% include viz.html type="dp-table" problem="dice" %}

1. Which six fields does the last one add up?
2. Fill it **by asking**. How many fields are never needed?
3. Two dice: which total is the most likely one? Read it off the row.

## In code

All three questions about dice, as recursion and as table. The three functions look nearly the same. Look for the part that differs.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache

FACES = (1, 2, 3, 4, 5, 6)


@cache
def ways(dice: int, total: int) -> int:
    """In how many ways do so many dice show this total?"""
    if dice == 0:
        return 1 if total == 0 else 0
    return sum(ways(dice - 1, total - face) for face in FACES if face <= total)


@cache
def chance(field: int) -> float:
    """You start on field 0. How likely is it that you ever stop on this field?"""
    if field == 0:
        return 1.0
    return sum(chance(field - face) / 6 for face in FACES if face <= field)


@cache
def throws(left: int) -> float:
    """How many throws does it take on average, until no field is left?"""
    if left <= 0:
        return 0.0
    return 1 + sum(throws(left - face) for face in FACES) / 6


def ways_table(dice: int, total: int) -> int:
    row = [1] + [0] * total
    for _ in range(dice):
        row = [sum(row[t - face] for face in FACES if face <= t) for t in range(total + 1)]
    return row[total]


def chance_table(field: int) -> float:
    chances = [1.0]
    for f in range(1, field + 1):
        chances.append(sum(chances[f - face] / 6 for face in FACES if face <= f))
    return chances[field]


def throws_table(left: int) -> float:
    average = [0.0]
    for n in range(1, left + 1):
        average.append(1 + sum(average[max(n - face, 0)] for face in FACES) / 6)
    return average[left]


if __name__ == "__main__":
    assert ways(3, 10) == ways_table(3, 10)
    assert abs(chance(10) - chance_table(10)) < 1e-12 and abs(throws(10) - throws_table(10)) < 1e-12
    print("3 dice show 10 in", ways(3, 10), "of", 6**3, "ways")
    print(f"chance to stop on field 10: {chance(10):.4f}")
    print(f"average throws to get past field 9: {throws(10):.4f}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// In how many ways do so many dice show this total?
fn ways(dice: usize, total: usize, known: &mut [Vec<Option<u64>>]) -> u64 {
    if dice == 0 {
        return if total == 0 { 1 } else { 0 };
    }
    if let Some(answer) = known[dice][total] {
        return answer;
    }
    let answer = (1..=total.min(6))
        .map(|face| ways(dice - 1, total - face, known))
        .sum();
    known[dice][total] = Some(answer);
    answer
}

/// You start on field 0. How likely is it that you ever stop on this field?
fn chance(field: usize, known: &mut [Option<f64>]) -> f64 {
    if field == 0 {
        return 1.0;
    }
    if let Some(answer) = known[field] {
        return answer;
    }
    let answer = (1..=field.min(6))
        .map(|face| chance(field - face, known) / 6.0)
        .sum();
    known[field] = Some(answer);
    answer
}

/// How many throws does it take on average, until no field is left?
fn throws(left: usize, known: &mut [Option<f64>]) -> f64 {
    if left == 0 {
        return 0.0;
    }
    if let Some(answer) = known[left] {
        return answer;
    }
    let later: f64 = (1..=6)
        .map(|face| throws(left.saturating_sub(face), known))
        .sum();
    known[left] = Some(1.0 + later / 6.0);
    1.0 + later / 6.0
}

fn ways_table(dice: usize, total: usize) -> u64 {
    let mut row = vec![0; total + 1];
    row[0] = 1;
    for _ in 0..dice {
        row = (0..=total)
            .map(|t| (1..=t.min(6)).map(|face| row[t - face]).sum())
            .collect();
    }
    row[total]
}

fn chance_table(field: usize) -> f64 {
    let mut chances = vec![1.0];
    for f in 1..=field {
        chances.push((1..=f.min(6)).map(|face| chances[f - face] / 6.0).sum());
    }
    chances[field]
}

fn throws_table(left: usize) -> f64 {
    let mut average = vec![0.0];
    for n in 1..=left {
        let later: f64 = (1..=6).map(|face| average[n.saturating_sub(face)]).sum();
        average.push(1.0 + later / 6.0);
    }
    average[left]
}

fn main() {
    let three = ways(3, 10, &mut vec![vec![None; 11]; 4]);
    let (stop, average) = (chance(10, &mut [None; 11]), throws(10, &mut [None; 11]));
    assert_eq!(three, ways_table(3, 10));
    assert!((stop - chance_table(10)).abs() < 1e-12 && (average - throws_table(10)).abs() < 1e-12);
    println!("3 dice show 10 in {three} of 216 ways");
    println!("chance to stop on field 10: {stop:.4}");
    println!("average throws to get past field 9: {average:.4}");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
)

// recursive returns the three functions, each with its own notebook.
func recursive() (ways func(dice, total int) int, chance, throws func(field int) float64) {
	knownWays, knownChance, knownThrows := map[[2]int]int{}, map[int]float64{0: 1}, map[int]float64{0: 0}
	ways = func(dice, total int) int { // in how many ways do so many dice show this total?
		if dice == 0 {
			if total == 0 {
				return 1
			}
			return 0
		}
		key := [2]int{dice, total}
		if answer, ok := knownWays[key]; ok {
			return answer
		}
		for face := 1; face <= min(6, total); face++ {
			knownWays[key] += ways(dice-1, total-face)
		}
		return knownWays[key]
	}
	chance = func(field int) float64 { // how likely is it that you ever stop on this field?
		if answer, ok := knownChance[field]; ok {
			return answer
		}
		sum := 0.0
		for face := 1; face <= min(6, field); face++ {
			sum += chance(field-face) / 6
		}
		knownChance[field] = sum
		return sum
	}
	throws = func(left int) float64 { // how many throws on average, until no field is left?
		if answer, ok := knownThrows[left]; ok {
			return answer
		}
		sum := 0.0
		for face := 1; face <= 6; face++ {
			sum += throws(max(left-face, 0))
		}
		knownThrows[left] = 1 + sum/6
		return knownThrows[left]
	}
	return ways, chance, throws
}

func waysTable(dice, total int) int {
	row := make([]int, total+1)
	row[0] = 1
	for range dice {
		next := make([]int, total+1)
		for t := range next {
			for face := 1; face <= min(6, t); face++ {
				next[t] += row[t-face]
			}
		}
		row = next
	}
	return row[total]
}

func chanceTable(field int) float64 {
	chances := make([]float64, field+1)
	chances[0] = 1
	for f := 1; f <= field; f++ {
		for face := 1; face <= min(6, f); face++ {
			chances[f] += chances[f-face] / 6
		}
	}
	return chances[field]
}

func throwsTable(left int) float64 {
	average := make([]float64, left+1)
	for n := 1; n <= left; n++ {
		for face := 1; face <= 6; face++ {
			average[n] += average[max(n-face, 0)] / 6
		}
		average[n]++
	}
	return average[left]
}

func main() {
	ways, chance, throws := recursive()
	if ways(3, 10) != waysTable(3, 10) || math.Abs(chance(10)-chanceTable(10)) > 1e-12 || math.Abs(throws(10)-throwsTable(10)) > 1e-12 {
		panic("they disagree")
	}
	fmt.Println("3 dice show 10 in", ways(3, 10), "of 216 ways")
	fmt.Printf("chance to stop on field 10: %.4f\n", chance(10))
	fmt.Printf("average throws to get past field 9: %.4f\n", throws(10))
}
```

</div>
</div>

```text
3 dice show 10 in 27 of 216 ways
chance to stop on field 10: 0.2893
average throws to get past field 9: 3.3237
```

## Put it to work

### Who takes the last stone?

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache

MOVES = (1, 3, 4)  # so many stones may be taken. Whoever takes the last one wins.


@cache
def wins(stones: int) -> bool:
    """Can the player to move win? Yes, if one move leaves the other with a lost position."""
    return any(not wins(stones - take) for take in MOVES if take <= stones)


def wins_table(most: int) -> list[bool]:
    win = [False]  # nothing left: the other one took the last stone
    for stones in range(1, most + 1):
        win.append(any(not win[stones - take] for take in MOVES if take <= stones))
    return win


if __name__ == "__main__":
    table = wins_table(30)
    assert table == [wins(stones) for stones in range(31)]
    print("lost positions:", *(stones for stones, win in enumerate(table) if not win))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const MOVES: [usize; 3] = [1, 3, 4]; // so many stones may be taken. Whoever takes the last one wins.

/// Can the player to move win? Yes, if one move leaves the other with a lost position.
fn wins(stones: usize, known: &mut [Option<bool>]) -> bool {
    if let Some(answer) = known[stones] {
        return answer;
    }
    let answer = MOVES
        .iter()
        .any(|&take| take <= stones && !wins(stones - take, known));
    known[stones] = Some(answer);
    answer
}

fn wins_table(most: usize) -> Vec<bool> {
    let mut win = vec![false]; // nothing left: the other one took the last stone
    for stones in 1..=most {
        win.push(
            MOVES
                .iter()
                .any(|&take| take <= stones && !win[stones - take]),
        );
    }
    win
}

fn main() {
    let table = wins_table(30);
    let known = &mut [None; 31];
    assert!((0..=30).all(|stones| table[stones] == wins(stones, known)));
    let lost = (0..=30).filter(|&stones| !table[stones]);
    let lost: Vec<String> = lost.map(|stones| stones.to_string()).collect();
    println!("lost positions: {}", lost.join(" "));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

var moves = []int{1, 3, 4} // so many stones may be taken. Whoever takes the last one wins.

var known = map[int]bool{}

// wins: can the player to move win? Yes, if one move leaves the other with a lost position.
func wins(stones int) bool {
	if answer, ok := known[stones]; ok {
		return answer
	}
	answer := false
	for _, take := range moves {
		if take <= stones && !wins(stones-take) {
			answer = true
		}
	}
	known[stones] = answer
	return answer
}

func winsTable(most int) []bool {
	win := make([]bool, most+1) // win[0] is false: the other one took the last stone
	for stones := 1; stones <= most; stones++ {
		for _, take := range moves {
			if take <= stones && !win[stones-take] {
				win[stones] = true
			}
		}
	}
	return win
}

func main() {
	fmt.Print("lost positions:")
	for stones, win := range winsTable(30) {
		if win != wins(stones) {
			panic("they disagree")
		}
		if !win {
			fmt.Print(" ", stones)
		}
	}
	fmt.Println()
}
```

</div>
</div>

```text
lost positions: 0 2 7 9 14 16 21 23 28 30
```

The pattern repeats every 7 stones. Such patterns are common. If you print the lost positions of a game for small numbers, you often see the rule at once, and after that you do not need a table for 1,000,000,000 stones.

### Take from the ends

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache


def recursive(row: list[int]) -> int:
    @cache
    def lead(i: int, j: int) -> int:  # by how much does the player to move win, with i to j left?
        if i > j:
            return 0
        return max(row[i] - lead(i + 1, j), row[j] - lead(i, j - 1))

    return lead(0, len(row) - 1)


def iterative(row: list[int]) -> int:
    n = len(row)
    lead = [[0] * n for _ in range(n + 1)]
    for i in reversed(range(n)):  # needs i + 1
        lead[i][i] = row[i]
        for j in range(i + 1, n):  # needs j - 1
            lead[i][j] = max(row[i] - lead[i + 1][j], row[j] - lead[i][j - 1])
    return lead[0][n - 1]


def always_the_larger(row: list[int]) -> int:
    """You take the larger end each time. The other player plays perfectly."""
    if not row:
        return 0
    if row[0] >= row[-1]:
        taken, rest = row[0], row[1:]
    else:
        taken, rest = row[-1], row[:-1]
    if not rest:
        return taken
    left, right = rest[1:], rest[:-1]
    return taken + min(-rest[0] + always_the_larger(left), -rest[-1] + always_the_larger(right))


if __name__ == "__main__":
    row = [8, 15, 3, 7]
    assert recursive(row) == iterative(row)
    lead = iterative(row)
    print("perfect play:", (sum(row) + lead) // 2, "to", (sum(row) - lead) // 2)
    lead = always_the_larger(row)
    print("always the larger end:", (sum(row) + lead) // 2, "to", (sum(row) - lead) // 2)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// By how much does the player to move win, with row[i..end] left?
fn recursive(row: &[i32], i: usize, end: usize, known: &mut [Vec<Option<i32>>]) -> i32 {
    if i == end {
        return 0;
    }
    if let Some(answer) = known[i][end] {
        return answer;
    }
    let left = row[i] - recursive(row, i + 1, end, known);
    let right = row[end - 1] - recursive(row, i, end - 1, known);
    known[i][end] = Some(left.max(right));
    left.max(right)
}

fn iterative(row: &[i32]) -> i32 {
    let n = row.len();
    let mut lead = vec![vec![0; n + 1]; n + 1];
    for i in (0..n).rev() {
        // needs i + 1
        for end in i + 1..=n {
            // needs end - 1
            lead[i][end] = (row[i] - lead[i + 1][end]).max(row[end - 1] - lead[i][end - 1]);
        }
    }
    lead[0][n]
}

/// You take the larger end each time. The other player plays perfectly.
fn always_the_larger(row: &[i32]) -> i32 {
    let (first, last) = match row {
        [] => return 0,
        [only] => return *only,
        [first, .., last] => (*first, *last),
    };
    let rest = if first >= last {
        &row[1..]
    } else {
        &row[..row.len() - 1]
    };
    let end = rest.len() - 1;
    let left = -rest[0] + always_the_larger(&rest[1..]);
    let right = -rest[end] + always_the_larger(&rest[..end]);
    first.max(last) + left.min(right)
}

fn main() {
    let row = [8, 15, 3, 7];
    let sum: i32 = row.iter().sum();
    let lead = iterative(&row);
    assert_eq!(lead, recursive(&row, 0, 4, &mut vec![vec![None; 5]; 5]));
    println!("perfect play: {} to {}", (sum + lead) / 2, (sum - lead) / 2);
    let lead = always_the_larger(&row);
    println!(
        "always the larger end: {} to {}",
        (sum + lead) / 2,
        (sum - lead) / 2
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func recursive(row []int) int {
	known := map[[2]int]int{}
	var lead func(i, j int) int // by how much does the player to move win, with i to j left?
	lead = func(i, j int) int {
		if i > j {
			return 0
		}
		if answer, ok := known[[2]int{i, j}]; ok {
			return answer
		}
		known[[2]int{i, j}] = max(row[i]-lead(i+1, j), row[j]-lead(i, j-1))
		return known[[2]int{i, j}]
	}
	return lead(0, len(row)-1)
}

func iterative(row []int) int {
	n := len(row)
	lead := make([][]int, n+1)
	lead[n] = make([]int, n)
	for i := n - 1; i >= 0; i-- { // needs i+1
		lead[i] = make([]int, n)
		lead[i][i] = row[i]
		for j := i + 1; j < n; j++ { // needs j-1
			lead[i][j] = max(row[i]-lead[i+1][j], row[j]-lead[i][j-1])
		}
	}
	return lead[0][n-1]
}

// alwaysTheLarger: you take the larger end each time. The other player plays perfectly.
func alwaysTheLarger(row []int) int {
	if len(row) == 0 {
		return 0
	}
	last := len(row) - 1
	taken, rest := row[last], row[:last]
	if row[0] >= row[last] {
		taken, rest = row[0], row[1:]
	}
	if len(rest) == 0 {
		return taken
	}
	end := len(rest) - 1
	return taken + min(-rest[0]+alwaysTheLarger(rest[1:]), -rest[end]+alwaysTheLarger(rest[:end]))
}

func main() {
	row := []int{8, 15, 3, 7}
	sum := 0
	for _, coin := range row {
		sum += coin
	}
	lead := iterative(row)
	if lead != recursive(row) {
		panic("they disagree")
	}
	fmt.Println("perfect play:", (sum+lead)/2, "to", (sum-lead)/2)
	lead = alwaysTheLarger(row)
	fmt.Println("always the larger end:", (sum+lead)/2, "to", (sum-lead)/2)
}
```

</div>
</div>

```text
perfect play: 22 to 11
always the larger end: 15 to 18
```

## How to recognise it

- **"In how many ways …?"** Plus. Make sure that nothing is counted twice.
- **"How likely …?", "on average", "expected".** Plus, with chances.
- **Two players, perfect play.** The best move, with a minus.
- **All of it only if no position can come back.** In chess, you can move back and forth, so there are circles, and a table alone is not enough.

If the count has a simple shape, a formula may be faster: `n` things in a row are `n!`. The table is for when rules get in the way of the formula.

## Check yourself

<details class="check">
<summary>10 stones are on the table, and it is your turn. What do you take?</summary>
<p>1 leaves 9, and 3 leaves 7. Both are lost positions for the other one. 4 would be a mistake, because with 6 the other one wins.</p>
</details>

<details class="check">
<summary>How likely is it that you stop on field 2?</summary>
<p>Straight away with a 2, or with two 1s: 1/6 + 1/36 = 7/36, which is 0.194.</p>
</details>

<details class="check">
<summary>In the row, only 5 and 9 are left, and it is my turn. What is <code>lead</code>?</summary>
<p>I take the 9, and the other one gets the 5. So 4.</p>
</details>

<details class="check">
<summary>Why may you look at a solution twice when you want the largest, but not when you count?</summary>
<p>The largest of 3, 7 and 7 is 7. But 3 + 7 + 7 is not 3 + 7.</p>
</details>

<details class="check">
<summary>First you choose one of two dice, then it is thrown. How do you join the answers?</summary>
<p>For each die, the average over its faces. Then take the better one of the two averages, because that decision is yours.</p>
</details>

## Practice

Before each one: who decides next?

1. **Shapes of trees.** Every node has a left part and a right part, and both may be empty. How many different shapes are there with 0, 1, 2, 3, 4 and 5 nodes? (1, 1, 2, 5, 14, 42)
2. **Three bad coins.** They show heads with a chance of 0.5, 0.6 and 0.7. How likely are at least two heads? (0.65)
3. **Three in a row.** How often do you have to throw a coin, on average, until heads comes three times in a row? (14)
4. **Two piles.** Take any number of stones from one pile, or the same number from both. Whoever takes the last one wins. Which are the lost positions with up to 7 stones in each pile? (0 0, 1 2, 3 5, 4 7)
5. **Expensive guessing.** Somebody thinks of a number from 1 to 10. A wrong guess of `k` costs `k` euros, and you hear "higher" or "lower". With how much money can you be sure to find it? (16)
6. **Ribbons.** In how many ways can you cut 5 dm of ribbon into pieces of whole decimetres, if the order counts? (16)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The root has <code>k</code> nodes on its left. Every left part goes with every right part, so multiply.</p>
<p><strong>2.</strong> Coin by coin: how likely are exactly 0, 1, 2, 3 heads so far?</p>
<p><strong>3.</strong> You have two in a row. One more throw: done, or everything from the beginning. The unknown number is on both sides of the equation, so solve it by hand first.</p>
<p><strong>4.</strong> A position is lost if every move leads to a won one.</p>
<p><strong>5.</strong> You choose the guess. The number is chosen by somebody who wants you to pay.</p>
<p><strong>6.</strong> How long is the first piece?</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from functools import cache


@cache
def shapes(n: int) -> int:  # 1. the root has k things on the left: a PRODUCT, since both are free
    return 1 if n == 0 else sum(shapes(k) * shapes(n - 1 - k) for k in range(n))


def at_least(chances: list[float], heads: int) -> float:  # 2. row[h]: chance of exactly h heads
    row = [1.0] + [0.0] * len(chances)
    for p in chances:
        for h in range(len(chances), 0, -1):
            row[h] = row[h] * (1 - p) + row[h - 1] * p
        row[0] *= 1 - p
    return sum(row[heads:])


def heads_in_a_row(n: int) -> int:  # 3. throws of a coin, on average, until n heads come in a row
    # First you need n - 1 in a row. Then one more throw, and half of the time you begin again:
    # e = before + 1 + e / 2.   Solved for e, that is   e = 2 * before + 2.
    e = 0
    for _ in range(n):
        e = 2 * e + 2
    return e


@cache
def lost_piles(a: int, b: int) -> bool:  # 4. take any number from one pile, or the same from both
    moves = [(a - k, b) for k in range(1, a + 1)] + [(a, b - k) for k in range(1, b + 1)]
    moves += [(a - k, b - k) for k in range(1, min(a, b) + 1)]
    return not any(lost_piles(*move) for move in moves)


@cache
def guess(low: int, high: int) -> int:  # 5. wrong guess k costs k. The number is always the worst one.
    if low >= high:
        return 0
    return min(k + max(guess(low, k - 1), guess(k + 1, high)) for k in range(low, high + 1))


@cache
def ribbons(n: int) -> int:  # 6. groups in which order counts = first group is k long
    return 1 if n == 0 else sum(ribbons(n - k) for k in range(1, n + 1))


if __name__ == "__main__":
    print([shapes(n) for n in range(6)])  # [1, 1, 2, 5, 14, 42]
    print(round(at_least([0.5, 0.6, 0.7], 2), 2), heads_in_a_row(3))  # 0.65 14
    print([(a, b) for a in range(8) for b in range(a, 8) if lost_piles(a, b)])  # [(0, 0), (1, 2), (3, 5), (4, 7)]
    print(guess(1, 10), ribbons(5))  # 16 16
```

</details>
