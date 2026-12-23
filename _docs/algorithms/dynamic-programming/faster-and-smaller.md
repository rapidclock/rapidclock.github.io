---
title: Faster and Smaller
kind: technique
description: Your program is right, but too slow, or it needs too much memory. There are only two numbers to attack, namely how many fields there are, and how many looks each field needs. This page shows the six tricks that cover almost everything.
level: Advanced
time: 50 min
prereqs:
  - /algorithms/dynamic-programming/along-a-line/
  - /algorithms/dynamic-programming/knapsack/
  - /algorithms/lists/sliding-window/
next:
  - /algorithms/dynamic-programming/workshop/
---

## The problem

You look for the longest rising row in **100,000 numbers**. Your program from [Decisions Along a Line](/algorithms/dynamic-programming/along-a-line/) is right. But every number looks at all the earlier ones, and that makes 5 billion looks. In Python, you wait for more than three minutes.

The same table, with one small idea more, takes **a few hundredths of a second**.

This page comes late for a reason. First you need a program that is right. It is the judge for everything that you do here. A fast program that is wrong is easy to write.

## Building the idea

### Step 1: Count

What a dynamic program costs is always a product:

> **fields × looks for each field**

| | Fields | Looks for each field |
| --- | --- | --- |
| Coins | amount | kinds of coins |
| Bag | things × limit | 2 |
| Rising row | n | up to n |
| Ranges | n² | up to n |
| Round trip | 2ⁿ × n | n |

A modern computer makes some 100 million such steps in a second in Rust or Go, and perhaps 10 million in Python. So calculate first. If it is fast enough, stop reading.

### Step 2: Less memory

How far back do the arrows reach? Whatever lies further back is never read again, so you do not have to keep it.

- The stalls look two fields back: **two numbers** instead of a table.
- The bag looks one row up: **one row**, filled from right to left.
- Two texts look one row up and one field to the left: one row, and one number more.

This saves memory, but not time. And you pay for it: the walk back is gone, because the trail has been overwritten.

### Step 3: Fewer fields

Look at your note once more. Is something on it that you can work out from the rest?

- With a [set](/algorithms/dynamic-programming/subsets/) of jobs that are gone, you know whose turn it is. So the person is not on the note.
- Two robots in the same grid: two rows and two columns are four numbers. But both have made the same number of steps, so three are enough.
- The limit of the bag is huge, but the values are small. [Swap them](/algorithms/dynamic-programming/knapsack/): ask for the lightest bag of each value.

One number less on the note is worth more than any other trick on this page.

### Step 4: A sum that slides

For the dice, every field adds up **six** neighbours. The next field adds up nearly the same six:

```text
field 9:     ways of  3 + 4 + 5 + 6 + 7 + 8
field 10:    ways of      4 + 5 + 6 + 7 + 8 + 9
```

So keep the sum, add the new one, and take off the oldest one. Two steps instead of six. And if the die had 1,000 faces, two steps instead of 1,000.

### Step 5: The best one of a window

You cross a river on stones. Each stone has a price, and one jump takes you at most 3 stones further. So every field looks for the **cheapest of the last three**. Subtracting does not help here. When the cheapest one drops out of the window, you would have to search again.

But think about which stones can still be useful. Suppose that one stone lies *further ahead* than another, and is *not more expensive*. Then nobody will ever want the other one again. It drops out of reach earlier, and it costs more. **Throw it away.**

```text
price:     2    9    4    8    7    3    9    9    1    5
cost:      2   11    6   10   13    9   18   18   10   15

after the stone with cost 9:    6  10  13  9    becomes    6  9
```

What is left in the list is always sorted, with the cheapest one in front. New ones come in at the back, and throw out all the more expensive ones before them. Old ones leave at the front. Every stone comes in once and leaves once, so it is `O(n)`, no matter how far you can jump. You know this from the [sliding window](/algorithms/lists/sliding-window/).

### Step 6: Search instead of looking at all

Now the rising row. For each number, you look for the longest row that it can follow. Let us throw things away here, too.

Two rows have the same length. One ends with 8, the other one with 6. Which one do you want to keep? The 6. Whatever can follow the 8 can follow the 6 as well. So for each length, **only the smallest end counts**:

```text
number     the smallest end of a row with 1, 2, 3, … numbers
5          5
2          2
8          2  8
6          2  6
3          2  3
6          2  3  6
9          2  3  6  9
7          2  3  6  7
```

Each number does one of two things. It is larger than all ends: then it makes the longest row longer. Or it replaces the first end that is not smaller than it.

Why exactly there? All the ends in front of that place are smaller, so the number can follow the last of them. That gives a row of the same length as before, with a smaller end. And everything behind that place is at least as large, so the list stays sorted.

And because this list is *sorted*, you find the place with a [binary search](/algorithms/searching/binary-search/). For 100,000 numbers, that takes at most 17 looks each instead of up to 100,000.

### Step 7: Leaps

In how many orders can you pay 1,000,000,000,000,000,000 cents with coins of 1, 3 and 4? Even one step for each cent is too much.

But every step does exactly the same thing. It takes the last four answers, and makes the next one out of them. Imagine a **machine** that moves the window of four numbers one place further. Now put two of these machines behind each other. That is a machine that moves it by *two*. Two of those make one for four. Then 8, 16, 32 and so on.

```text
1  →  2  →  4  →  8  →  …  →  after 60 doublings, more than 10¹⁸ steps
```

Such a machine is a small square of numbers, a *matrix*. Each row says how one of the four new numbers is made of the four old ones. The newest one comes first:

```text
1 0 1 1      the new answer: the last one, plus the third last, plus the fourth last
1 0 0 0      the last one moves one place further
0 1 0 0      so does the second last
0 0 1 0      and the third last
```

To put two machines behind each other, multiply the squares. For the field in row `i` and column `j`, take row `i` of the one and column `j` of the other, multiply them number by number, and add up.

Now make 10¹⁸ out of the machines for 1, 2, 4, 8 … steps. Written in binary, it has 60 digits, and 24 of them are a 1. So about 60 multiplications are for the doublings, and 24 for putting the right ones together. **84 small multiplications instead of 10¹⁸ steps.**

At the beginning, the window is `1 0 0 0`: there is one way to pay 0 cents, and before that, there is nothing. With these four numbers, only the first column of the square counts. So the answer is the number at the top left.

This works whenever the number of steps is gigantic, the note is tiny, and every step is the same.

### Step 8: Seen from another side

**Rub out arrows.** Think of the map with places and roads again. All these tricks do the same thing: they find places and roads that **cannot be on the best way, or not better than another one**, and rub them out.

- A place nobody will come back to: forget it (Step 2).
- Two places that always mean the same: make one of them (Step 3).
- A road that is never better than its neighbour: never look at it again (Steps 5 and 6).

"Is not better, and will never be" is the thought behind all of it. If at the end only *one* road is left at each place, you do not need a table at all. Then you have found a [greedy](/algorithms/greedy/from-zero/) method.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | Faster and smaller |
| --- | --- |
| First | a slow program that is right, and a count: fields × looks |
| Memory | keep only as much as the arrows reach back |
| Fields | what can be worked out from the rest does not belong on the note |
| A sum over a window | add the new one, take off the old one |
| The best of a window | throw away everything that is older and not better |
| The best of all earlier ones | keep the best for each length, sorted, and search |
| The same step, very often | double it |
| After every change | compare with the slow program on random examples |

</div>

## What people get wrong

- **"I write the fast version right away."** Then you have nothing to compare it with. The slow one takes ten minutes, and saves you hours.
- **"One row makes it faster."** It needs less memory. The number of steps stays the same.
- **"The list at the end is the longest rising row."** Only its *length* is certain. Here, 2 3 6 7 happens to be a real one. But after 2, 5, 1, the list says `1 5`, although the 1 comes after the 5.
- **"For 'never falling' I can take the same code."** Almost. An equal number may follow now, so look for the first end that is *larger*. In Python, that is `bisect_right`.
- **"With 10¹⁸, the numbers get too large."** Yes, the real answer has more than 10¹⁷ digits. That is why such exercises ask only for the remainder.

## Try it yourself

{% include viz.html type="piles" %}

1. Before each step, say which end the next number will replace.
2. Enter `1, 2, 3, 4, 5, 6`, and then `6, 5, 4, 3, 2, 1`. How long does the list get?
3. Find three numbers after which the list is no real rising row.

## In code

Both programs for the rising row. The second one is shorter, and faster by a factor of thousands.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from bisect import bisect_left


def compare_all(row: list[int]) -> int:
    ends_at: list[int] = []
    for i, number in enumerate(row):
        ends_at.append(1 + max((ends_at[j] for j in range(i) if row[j] < number), default=0))
    return max(ends_at)


def smallest_end(row: list[int], show: bool = False) -> int:
    end: list[int] = []  # end[k]: the smallest number on which a rising row of k + 1 numbers ends
    for number in row:
        k = bisect_left(end, number)  # the first one that is not smaller
        end[k : k + 1] = [number]  # replace it, or append at the end
        if show:
            print(number, "->", *end)
    return len(end)


if __name__ == "__main__":
    print("longest:", smallest_end([5, 2, 8, 6, 3, 6, 9, 7], show=True))
    x, long = 1, []
    for _ in range(2000):
        # home-made random numbers, the same in all three languages
        x = x * 48271 % 2147483647
        long.append(x)
    assert compare_all(long) == smallest_end(long)
    print("2000 random numbers:", smallest_end(long))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn compare_all(row: &[u64]) -> usize {
    let mut ends_at: Vec<usize> = vec![];
    for i in 0..row.len() {
        let before = (0..i).filter(|&j| row[j] < row[i]).map(|j| ends_at[j]);
        ends_at.push(1 + before.max().unwrap_or(0));
    }
    ends_at.into_iter().max().unwrap()
}

fn smallest_end(row: &[u64], show: bool) -> usize {
    let mut end = vec![]; // end[k]: the smallest number on which a rising row of k + 1 numbers ends
    for &number in row {
        let k = end.partition_point(|&e| e < number); // the first one that is not smaller
        if k == end.len() {
            end.push(number);
        } else {
            end[k] = number;
        }
        if show {
            let words: Vec<String> = end.iter().map(|e| e.to_string()).collect();
            println!("{number} -> {}", words.join(" "));
        }
    }
    end.len()
}

fn main() {
    println!("longest: {}", smallest_end(&[5, 2, 8, 6, 3, 6, 9, 7], true));
    let (mut x, mut long) = (1, vec![]);
    for _ in 0..2000 {
        // home-made random numbers, the same in all three languages
        x = x * 48271 % 2147483647;
        long.push(x);
    }
    assert_eq!(compare_all(&long), smallest_end(&long, false));
    println!("2000 random numbers: {}", smallest_end(&long, false));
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

func compareAll(row []int) int {
	endsAt := make([]int, len(row))
	for i := range row {
		for j := range i {
			if row[j] < row[i] {
				endsAt[i] = max(endsAt[i], endsAt[j])
			}
		}
		endsAt[i]++
	}
	return slices.Max(endsAt)
}

func smallestEnd(row []int, show bool) int {
	var end []int // end[k]: the smallest number on which a rising row of k+1 numbers ends
	for _, number := range row {
		k, _ := slices.BinarySearch(end, number) // the first one that is not smaller
		if k == len(end) {
			end = append(end, number)
		} else {
			end[k] = number
		}
		if show {
			fmt.Println(number, "->", strings.Trim(fmt.Sprint(end), "[]"))
		}
	}
	return len(end)
}

func main() {
	fmt.Println("longest:", smallestEnd([]int{5, 2, 8, 6, 3, 6, 9, 7}, true))
	x, long := 1, []int{}
	for range 2000 {
		// home-made random numbers, the same in all three languages
		x = x * 48271 % 2147483647
		long = append(long, x)
	}
	if compareAll(long) != smallestEnd(long, false) {
		panic("they disagree")
	}
	fmt.Println("2000 random numbers:", smallestEnd(long, false))
}
```

</div>
</div>

```text
5 -> 5
2 -> 2
8 -> 2 8
6 -> 2 6
3 -> 2 3
6 -> 2 3 6
9 -> 2 3 6 9
7 -> 2 3 6 7
longest: 4
2000 random numbers: 78
```

## Put it to work

### Stones in a river

With a reach of 500 stones, the slow program makes 500 looks for each stone, and the fast one about two.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


def look_at_all(toll: list[int], reach: int) -> int:
    """cost[i]: cheapest way to stand on stone i. One jump goes at most `reach` stones far."""
    cost = [toll[0]]
    for i in range(1, len(toll)):
        cost.append(toll[i] + min(cost[max(0, i - reach) : i]))
    return cost[-1]


def keep_the_useful(toll: list[int], reach: int) -> int:
    cost = [toll[0]]
    useful = deque([0])  # stones that can still be the cheapest one, cheapest first
    for i in range(1, len(toll)):
        if useful[0] < i - reach:
            useful.popleft()  # out of reach
        cost.append(toll[i] + cost[useful[0]])
        while useful and cost[useful[-1]] >= cost[i]:
            useful.pop()  # the new one is further ahead, and not more expensive
        useful.append(i)
    return cost[-1]


if __name__ == "__main__":
    toll = [2, 9, 4, 8, 7, 3, 9, 9, 1, 5]
    print("small example:", look_at_all(toll, 3), keep_the_useful(toll, 3))
    x, long = 1, []
    for _ in range(3000):
        # home-made random numbers, the same in all three languages
        x = x * 48271 % 2147483647
        long.append(x // 1000 % 100)
    assert look_at_all(long, 500) == keep_the_useful(long, 500)
    print("3000 stones, reach 500:", keep_the_useful(long, 500))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::VecDeque;

/// cost[i]: cheapest way to stand on stone i. One jump goes at most `reach` stones far.
fn look_at_all(toll: &[u64], reach: usize) -> u64 {
    let mut cost = vec![toll[0]];
    for i in 1..toll.len() {
        let before = &cost[i.saturating_sub(reach)..i];
        cost.push(toll[i] + before.iter().min().unwrap());
    }
    cost[toll.len() - 1]
}

fn keep_the_useful(toll: &[u64], reach: usize) -> u64 {
    let mut cost = vec![toll[0]];
    let mut useful = VecDeque::from([0]); // stones that can still be the cheapest one, cheapest first
    for i in 1..toll.len() {
        if useful[0] + reach < i {
            useful.pop_front(); // out of reach
        }
        cost.push(toll[i] + cost[useful[0]]);
        while useful
            .back()
            .is_some_and(|&last: &usize| cost[last] >= cost[i])
        {
            useful.pop_back(); // the new one is further ahead, and not more expensive
        }
        useful.push_back(i);
    }
    cost[toll.len() - 1]
}

fn main() {
    let toll = [2, 9, 4, 8, 7, 3, 9, 9, 1, 5];
    println!(
        "small example: {} {}",
        look_at_all(&toll, 3),
        keep_the_useful(&toll, 3)
    );
    let (mut x, mut long) = (1, vec![]);
    for _ in 0..3000 {
        // home-made random numbers, the same in all three languages
        x = x * 48271 % 2147483647;
        long.push(x / 1000 % 100);
    }
    assert_eq!(look_at_all(&long, 500), keep_the_useful(&long, 500));
    println!("3000 stones, reach 500: {}", keep_the_useful(&long, 500));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"slices"
)

// lookAtAll: cost[i] is the cheapest way to stand on stone i. One jump goes at most reach stones far.
func lookAtAll(toll []int, reach int) int {
	cost := []int{toll[0]}
	for i := 1; i < len(toll); i++ {
		cost = append(cost, toll[i]+slices.Min(cost[max(0, i-reach):i]))
	}
	return cost[len(cost)-1]
}

func keepTheUseful(toll []int, reach int) int {
	cost := []int{toll[0]}
	useful := []int{0} // stones that can still be the cheapest one, cheapest first
	for i := 1; i < len(toll); i++ {
		if useful[0] < i-reach {
			useful = useful[1:] // out of reach
		}
		cost = append(cost, toll[i]+cost[useful[0]])
		for len(useful) > 0 && cost[useful[len(useful)-1]] >= cost[i] {
			useful = useful[:len(useful)-1] // the new one is further ahead, and not more expensive
		}
		useful = append(useful, i)
	}
	return cost[len(cost)-1]
}

func main() {
	toll := []int{2, 9, 4, 8, 7, 3, 9, 9, 1, 5}
	fmt.Println("small example:", lookAtAll(toll, 3), keepTheUseful(toll, 3))
	x, long := 1, []int{}
	for range 3000 {
		// home-made random numbers, the same in all three languages
		x = x * 48271 % 2147483647
		long = append(long, x/1000%100)
	}
	if lookAtAll(long, 500) != keepTheUseful(long, 500) {
		panic("they disagree")
	}
	fmt.Println("3000 stones, reach 500:", keepTheUseful(long, 500))
}
```

</div>
</div>

```text
small example: 15 15
3000 stones, reach 500: 71
```

### A billion billion steps

The slow program checks the fast one for all amounts below 200. After that, only the fast one can go on.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
PRIME = 1_000_000_007  # only the remainder: the real number has more than 10^17 digits
Matrix = list[list[int]]


def times(a: Matrix, b: Matrix) -> Matrix:
    return [[sum(x * y for x, y in zip(row, col)) % PRIME for col in zip(*b)] for row in a]


def step_by_step(coins: list[int], amount: int) -> int:
    ways = [1]
    for rest in range(1, amount + 1):
        ways.append(sum(ways[rest - coin] for coin in coins if coin <= rest) % PRIME)
    return ways[amount]


def in_leaps(coins: list[int], amount: int) -> int:
    """In how many orders can you pay? The last few answers are the window, one step is a square."""
    size = max(coins)
    step = [[int(col + 1 in coins) for col in range(size)]]  # the new answer
    step += [[int(col == row) for col in range(size)] for row in range(size - 1)]  # the others move
    result = [[int(i == j) for j in range(size)] for i in range(size)]  # a machine that does nothing
    while amount:
        if amount % 2:
            result = times(result, step)
        step = times(step, step)  # 1, 2, 4, 8, ... steps at once
        amount //= 2
    return result[0][0]  # the window begins with 1 0 0 0


if __name__ == "__main__":
    coins = [1, 3, 4]
    assert all(step_by_step(coins, n) == in_leaps(coins, n) for n in range(200))
    print("6 cents:", in_leaps(coins, 6), "orders")
    print("10^18 cents:", in_leaps(coins, 10**18), "(the remainder)")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const PRIME: u64 = 1_000_000_007; // only the remainder: the real number has more than 10^17 digits
type Matrix = Vec<Vec<u64>>;

fn times(a: &Matrix, b: &Matrix) -> Matrix {
    let size = a.len();
    let cell =
        |i: usize, j: usize| (0..size).map(|k| a[i][k] * b[k][j] % PRIME).sum::<u64>() % PRIME;
    (0..size)
        .map(|i| (0..size).map(|j| cell(i, j)).collect())
        .collect()
}

fn step_by_step(coins: &[usize], amount: usize) -> u64 {
    let mut ways = vec![1];
    for rest in 1..=amount {
        let fitting = coins.iter().filter(|&&coin| coin <= rest);
        ways.push(fitting.map(|coin| ways[rest - coin]).sum::<u64>() % PRIME);
    }
    ways[amount]
}

/// In how many orders can you pay? The last few answers are the window, one step is a square.
fn in_leaps(coins: &[usize], mut amount: u64) -> u64 {
    let size = *coins.iter().max().unwrap();
    let mut step: Matrix = vec![vec![0; size]; size];
    for &coin in coins {
        step[0][coin - 1] = 1; // the new answer
    }
    for row in 1..size {
        step[row][row - 1] = 1; // the others move
    }
    // a machine that does nothing
    let mut result: Matrix = (0..size)
        .map(|i| (0..size).map(|j| (i == j) as u64).collect())
        .collect();
    while amount > 0 {
        if amount % 2 == 1 {
            result = times(&result, &step);
        }
        step = times(&step, &step); // 1, 2, 4, 8, ... steps at once
        amount /= 2;
    }
    result[0][0] // the window begins with 1 0 0 0
}

fn main() {
    let coins = [1, 3, 4];
    assert!((0..200).all(|n| step_by_step(&coins, n) == in_leaps(&coins, n as u64)));
    println!("6 cents: {} orders", in_leaps(&coins, 6));
    println!(
        "10^18 cents: {} (the remainder)",
        in_leaps(&coins, 10u64.pow(18))
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"slices"
)

const prime = 1_000_000_007 // only the remainder: the real number has more than 10^17 digits

type matrix [][]int

func square(size int) matrix {
	m := make(matrix, size)
	for i := range m {
		m[i] = make([]int, size)
	}
	return m
}

func times(a, b matrix) matrix {
	c := square(len(a))
	for i := range a {
		for j := range a {
			for k := range a {
				c[i][j] = (c[i][j] + a[i][k]*b[k][j]) % prime
			}
		}
	}
	return c
}

func stepByStep(coins []int, amount int) int {
	ways := []int{1}
	for rest := 1; rest <= amount; rest++ {
		sum := 0
		for _, coin := range coins {
			if coin <= rest {
				sum += ways[rest-coin]
			}
		}
		ways = append(ways, sum%prime)
	}
	return ways[amount]
}

// inLeaps: in how many orders can you pay? The last few answers are the window, one step is a square.
func inLeaps(coins []int, amount int) int {
	size := slices.Max(coins)
	step, result := square(size), square(size)
	for _, coin := range coins {
		step[0][coin-1] = 1 // the new answer
	}
	for row := range size {
		result[row][row] = 1 // a machine that does nothing
		if row > 0 {
			step[row][row-1] = 1 // the others move
		}
	}
	for ; amount > 0; amount /= 2 {
		if amount%2 == 1 {
			result = times(result, step)
		}
		step = times(step, step) // 1, 2, 4, 8, ... steps at once
	}
	return result[0][0] // the window begins with 1 0 0 0
}

func main() {
	coins := []int{1, 3, 4}
	for n := range 200 {
		if stepByStep(coins, n) != inLeaps(coins, n) {
			panic("they disagree")
		}
	}
	fmt.Println("6 cents:", inLeaps(coins, 6), "orders")
	fmt.Println("10^18 cents:", inLeaps(coins, 1_000_000_000_000_000_000), "(the remainder)")
}
```

</div>
</div>

```text
6 cents: 9 orders
10^18 cents: 649991130 (the remainder)
```

## How to recognise it

Which trick helps? Look at what one field does:

- **It adds up neighbours in a row:** a sum that slides.
- **It looks for the smallest or largest of the last `k`:** throw away what is older and not better.
- **It looks for the best of *all* earlier ones with a condition** such as "smaller than me": keep it sorted, and search.
- **The number of steps is gigantic,** and the note is tiny: double.
- **The table does not fit into memory:** how far back do the arrows reach?

If none of that helps, there may be another way to describe the state. Or a rule that is [always safe](/algorithms/greedy/), and no table at all.

## Check yourself

<details class="check">
<summary>The list of ends is 2 3 6 7. Now a 4 comes. What does the list look like?</summary>
<p>2 3 4 7. The 4 replaces the first end that is not smaller, the 6. A row of three numbers can now end on 4.</p>
</details>

<details class="check">
<summary>At most 3 stones per jump. The useful ones have the costs 10 and 13. The next stone has a cost of 9. What is left?</summary>
<p>Only the 9. It lies further ahead than the other two, and it is cheaper.</p>
</details>

<details class="check">
<summary>How many doublings do you need for a million equal steps?</summary>
<p>20, since 2²⁰ is a little more than a million.</p>
</details>

<details class="check">
<summary>Somebody has a table with 10,000 × 10,000 fields, and needs only the number at the end. How much memory is necessary?</summary>
<p>One row, or two, if each field looks only one row up: 10,000 numbers instead of 100 million.</p>
</details>

<details class="check">
<summary>What do you do if the fast and the slow program do not agree?</summary>
<p>Look for the <em>smallest</em> example on which they differ, with a loop over all tiny inputs. With four numbers, you see the mistake at once.</p>
</details>

## Practice

1. **One row.** Find out how many letters `garden` and `danger` have in common, in the right order, without keeping the whole table. (2)
2. **Many faces.** Rewrite the dice so that the number of faces no longer matters for the time. Three dice with 6 faces show 10 in how many ways? (27)
3. **All weights at once.** With weights of 3, 5 and 9 kg, which totals can you make? Pack the whole row of yes and no into a single number. How many totals are there, with 0? (8)
4. **Envelopes.** One fits into another only if it is smaller in both directions: 5 × 4, 6 × 4, 6 × 7, 2 × 3. How many can be put into each other? There may be 100,000 of them. (3)
5. **Never falling.** The longest row in 5 1 4 4 2 4 that never falls. (4)
6. **Endless stairs.** You climb one or two steps at a time. In how many ways can you climb 10 steps? And 1,000,000,000,000,000? For the second answer, give the remainder after dividing by 1,000,000,007. (89 and 133,295,545)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The field needs above, left, and diagonal. The diagonal one has just been overwritten, so save it in a variable.</p>
<p><strong>2.</strong> Step 4. Take care at the beginning, where there is nothing to take off yet.</p>
<p><strong>3.</strong> “Slide the row by 3” is a shift of the bits.</p>
<p><strong>4.</strong> Sort by width. Then it is a rising row of heights. But equal widths must not follow each other, so in which order do they have to stand?</p>
<p><strong>5.</strong> One word in the code changes.</p>
<p><strong>6.</strong> Step 7, with a window of only two numbers. What are the two rows of the square?</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from bisect import bisect_left, bisect_right


def common(a: str, b: str) -> int:  # 1. one row and one number more; the shorter word gives the width
    if len(b) > len(a):
        a, b = b, a
    row = [0] * (len(b) + 1)
    for x in a:
        diagonal = 0  # the old value one place to the left
        for j, y in enumerate(b, 1):
            diagonal, row[j] = row[j], (diagonal + 1 if x == y else max(row[j], row[j - 1]))
    return row[-1]


def dice(count: int, faces: int, total: int) -> int:  # 2. a running sum in place of `faces` looks
    row = [1] + [0] * total
    for _ in range(count):
        new, running = [0] * (total + 1), 0
        for t in range(1, total + 1):
            running += row[t - 1] - (row[t - 1 - faces] if t > faces else 0)
            new[t] = running
        row = new
    return row[total]


def weights(numbers: list[int]) -> int:  # 3. a set of totals in the bits of one number
    can = 1
    for number in numbers:
        can |= can << number
    return can.bit_count()


def envelopes(sizes: list[tuple[int, int]]) -> int:  # 4. equal widths: the higher one first
    end: list[int] = []
    for _, height in sorted(sizes, key=lambda s: (s[0], -s[1])):
        k = bisect_left(end, height)
        end[k : k + 1] = [height]
    return len(end)


def not_falling(row: list[int]) -> int:  # 5. equal numbers are allowed now: bisect_right
    end: list[int] = []
    for number in row:
        k = bisect_right(end, number)
        end[k : k + 1] = [number]
    return len(end)


def stairs(steps: int, prime: int = 1_000_000_007) -> int:  # 6. the window holds two numbers
    def times(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:  # one machine behind the other
        return [[sum(x * y for x, y in zip(row, col)) % prime for col in zip(*b)] for row in a]

    result, machine = [[1, 0], [0, 1]], [[1, 1], [1, 0]]  # "do nothing" and "one step"
    while steps:
        if steps % 2:
            result = times(result, machine)
        machine = times(machine, machine)  # 1, 2, 4, 8, ... steps at once
        steps //= 2
    return result[0][0]


if __name__ == "__main__":
    print(common("garden", "danger"), dice(3, 6, 10), weights([3, 5, 9]))  # 2 27 8
    print(envelopes([(5, 4), (6, 4), (6, 7), (2, 3)]), not_falling([5, 1, 4, 4, 2, 4]))  # 3 4
    print(stairs(10), stairs(10**15))  # 89 133295545
```

</details>
