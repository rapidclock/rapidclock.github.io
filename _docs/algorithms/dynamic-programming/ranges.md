---
title: Ranges
kind: technique
description: Until now, one smaller problem was left after each decision. Here a decision breaks the problem into two. The state is a piece “from here to there”, and the art is to find the decision that keeps the two halves apart.
level: Intermediate
time: 45 min
prereqs:
  - /algorithms/dynamic-programming/grids-and-sequences/
next:
  - /algorithms/dynamic-programming/trees-and-dags/
---

## The problem

A board is 8 dm long and has marks at **3, 4 and 5**. It has to be sawn at all three marks. The sawmill takes money for each cut: as many euros as the piece *that is being sawn* is long, because it has to be carried to the saw.

The first cut costs 8 in any case. After that, it depends on the order. Most people begin in the middle: 8, then 4, then 4, which is **16**.

It can be done for **15**. First cut at 3, then at 5, then at 4: 8 + 5 + 2. With three marks, you find that by trying. With 20 marks, there are more than 2,000,000,000,000,000,000 orders.

## Building the idea

### Step 1: What is left? Two boards

Saw at 3. Now there are two pieces: from 0 to 3, and from 3 to 8. Both are the same problem again, only shorter. And, most important, **they have nothing to do with each other**. What you do with the left one changes nothing about the right one.

So the question needs two numbers: *from where to where*.

> `price(i, j)`: what it costs to saw the piece between mark `i` and mark `j` completely.

This is why such a problem is hard to describe as "the first `n`". In the middle of the work, you hold a piece that has lost something on both sides.

### Step 2: Try every first cut

You do not know which cut should come first. You know what to do in that case: try them all.

```text
price(i, j) = length of the piece  +  the smallest of   price(i, k) + price(k, j)
                                      for every mark k in between
```

If there is no mark in between, nothing has to be done: 0.

### Step 3: Short pieces first

A piece asks only for shorter ones. So begin with the pieces that have one mark inside, then those with two, and so on.

```text
one mark inside      0 to 4:   4
                     3 to 5:   2
                     4 to 8:   4
two marks inside     0 to 5:   5 + the smaller of (0 + 2) and (4 + 0)  =  7
                     3 to 8:   5 + the smaller of (0 + 4) and (2 + 0)  =  7
all three            0 to 8:   8 + the smallest of
                                   cut at 3:   0 + 7
                                   cut at 4:   4 + 4
                                   cut at 5:   7 + 0                   =  15
```

If you prefer the five moves from [Recursive to Iterative](/algorithms/dynamic-programming/recursive-and-iterative/): in the calls, `i` gets larger and `j` gets smaller. So `i` runs backwards, and `j` runs forwards. That is just as good.

### Step 4: When the halves do not stay apart

Now balloons in a row, with the numbers **3, 1, 5 and 8**. Burst one, and you win its number times its left neighbour times its right neighbour. At both ends of the row, imagine a 1. Then the neighbours move together. What is the most you can win?

Try the same thing: which one do I burst **first**? Say, the 1. But now the 3 and the 5 become neighbours. Whatever happens on the left changes what the right side is worth. The two halves touch each other, and the plan fails.

Turn it round. Which one do I burst **last**?

Suppose the 5 is the last one of the whole row. Then at the end, it stands alone between the two outer 1s: 1 × 5 × 1. And before that? The 5 was *there all the time*, like a wall. The left part never met the right part. Now they are independent.

> `most(i, j)`: the most that you can win with everything *between* `i` and `j`, while `i` and `j` themselves stay.

```text
most(i, j) = the largest of   most(i, k)  + row[i] × row[k] × row[j] +  most(k, j)
                              left of k      k is last: its neighbours    right of k
                                             are the borders i and j
```

The answer is 167. (The last one is the 8 then, not the 5. Burst the 1, the 5, the 3 and the 8, and you win 15 + 120 + 24 + 8.) This is the most useful trick on this page:

<div class="callout callout-tip" markdown="1">

**First or last?** Choose the decision that cuts the problem into two halves which never speak to each other again. If the *first* decision does not do that, try the *last*.

</div>

### Step 5: The same shape everywhere

| Problem | What divides the range |
| --- | --- |
| Saw a board | the first cut |
| Join heaps of stones, always two neighbours | the last joining. It is the sawing, in a film that runs backwards |
| Burst balloons | the last balloon |
| Where to put brackets in `1 - 2 - 3 * 4` | the operation that is worked out last |
| Build a search tree | the word at the top. Smaller ones go to its left, larger ones to its right |
| Cut a shape with many corners into triangles | the triangle on the side from the first to the last corner. Its third corner is the `k` |
| Text that reads the same both ways | nothing: here both *ends* are taken off, see [Recursive to Iterative](/algorithms/dynamic-programming/recursive-and-iterative/) |

### Step 6: What it costs

With `n` marks, there are about `n²/2` pieces, and on average, there are `n/3` places to divide one. That makes about `n³/6` steps. For 500, that is 20 million, which is fine. For 5,000, it is 20 billion, which is not.

### Step 7: Seen from another side

**A tree over the row.** Write the first cut at the top, and below it, on the left and on the right, the first cuts of the two halves. Every order of cutting is such a tree, and the pieces of wood hang at the bottom.

```text
        cut at 3                          cut at 4
        ┌──┴──────┐                  ┌───────┴───────┐
       3 dm    cut at 5           cut at 3        cut at 5
              ┌───┴────┐          ┌──┴──┐         ┌──┴──┐
           cut at 4   3 dm      3 dm   1 dm     1 dm   3 dm
           ┌──┴──┐
         1 dm   1 dm
```

Every piece is carried to the saw once for each cut *above* it. On the left, one of the long pieces hangs high up: 3 × 1 + 3 × 2 + 1 × 3 + 1 × 3 = 15. On the right, all four hang at depth 2, which is 8 × 2 = 16. So long pieces should hang high, and short ones may hang low.

You are looking for the best tree over a fixed row. If the pieces did *not* have to stay in their order, it would be much easier. Then you always join the two smallest ones, and you are [greedy](/algorithms/greedy/heaps-and-regret/).

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The board | The balloons |
| --- | --- | --- |
| Question | `price(i, j)`: to saw everything between marks `i` and `j` | `most(i, j)`: to burst everything between `i` and `j` |
| Choices | which cut comes first | which balloon comes last |
| Rule | length + the smallest `price(i, k) + price(k, j)` | the largest `most(i, k) + points + most(k, j)` |
| Stop | nothing in between: 0 | nothing in between: 0 |
| Order | short ranges before long ones | short ranges before long ones |
| Answer | `price(0, n)`, the whole board | `most(0, n)`, the whole row |
| Cost | `O(n³)` | `O(n³)` |

</div>

## What people get wrong

- **"Divide in the middle."** That is right when the marks are spread evenly. When they sit close together, first cut off the long empty ends.
- **"The first decision is the one that happens first."** The first one *in your thinking* may be the last one in time. For the balloons, only that works.
- **"I fill the table row by row, from the top."** Then the long piece reads short ones that do not exist yet, and the program is silently wrong. Short ones first.
- **"Is the border inside or outside?"** Decide once, and write it into the sentence. On this page, `i` and `j` themselves are never touched, only what lies *between* them. Most mistakes here are off by one.
- **"I have to add up the lengths of both halves."** You pay for the piece that is on the saw *now*. The halves pay for themselves later.

## Try it yourself

{% include viz.html type="dp-table" problem="cuts" %}

1. Watch the last field. Which places to cut does it compare?
2. Set the marks to `0, 2, 4, 6, 8`. Now the middle is right. Why?
3. Fill it with **short pieces first**, then with **i backwards, j forwards**. In what order do the fields appear?

## In code

The board, recursive and iterative. A second table keeps the best first cut for each piece. In Python and Rust, the loop compares pairs of a price and a `k`. The smallest pair is the one with the smallest price, and it brings its `k` along. With that table, a list of waiting pieces gives the order of the cuts.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache


def recursive(marks: list[int]) -> int:
    @cache
    def price(i: int, j: int) -> int:  # to cut the piece between mark i and mark j completely
        if j - i == 1:
            return 0  # no mark in between: nothing to do
        length = marks[j] - marks[i]
        return length + min(price(i, k) + price(k, j) for k in range(i + 1, j))

    return price(0, len(marks) - 1)


def iterative(marks: list[int]) -> tuple[int, list[int]]:
    n = len(marks)
    price = [[0] * n for _ in range(n)]
    first = [[0] * n for _ in range(n)]  # the best first cut in each piece
    for size in range(2, n):  # small pieces first
        for i in range(n - size):
            j = i + size
            cheapest, k = min((price[i][k] + price[k][j], k) for k in range(i + 1, j))
            price[i][j], first[i][j] = marks[j] - marks[i] + cheapest, k
    order, waiting = [], [(0, n - 1)]
    while waiting:
        i, j = waiting.pop()
        if j - i > 1:
            k = first[i][j]
            order.append(marks[k])
            waiting += [(k, j), (i, k)]
    return price[0][n - 1], order


def near_the_middle(marks: list[int]) -> int:
    """The rule that everybody thinks of first."""
    if len(marks) == 2:
        return 0
    middle = (marks[0] + marks[-1]) / 2
    k = min(range(1, len(marks) - 1), key=lambda m: abs(marks[m] - middle))
    return marks[-1] - marks[0] + near_the_middle(marks[: k + 1]) + near_the_middle(marks[k:])


if __name__ == "__main__":
    marks = [0, 3, 4, 5, 8]
    price, order = iterative(marks)
    assert price == recursive(marks)
    print("nearest to the middle first:", near_the_middle(marks))
    print("best:", price, "with the cuts at", *order)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The price to cut the piece between mark i and mark j completely.
fn recursive(marks: &[u32], i: usize, j: usize, known: &mut [Vec<Option<u32>>]) -> u32 {
    if j - i == 1 {
        return 0; // no mark in between: nothing to do
    }
    if let Some(answer) = known[i][j] {
        return answer;
    }
    let both = |k| recursive(marks, i, k, known) + recursive(marks, k, j, known);
    let answer = marks[j] - marks[i] + (i + 1..j).map(both).min().unwrap();
    known[i][j] = Some(answer);
    answer
}

fn iterative(marks: &[u32]) -> (u32, Vec<u32>) {
    let n = marks.len();
    let mut price = vec![vec![0; n]; n];
    let mut first = vec![vec![0; n]; n]; // the best first cut in each piece
    for size in 2..n {
        // small pieces first
        for i in 0..n - size {
            let j = i + size;
            let both = |k: usize| (price[i][k] + price[k][j], k);
            let (cheapest, k) = (i + 1..j).map(both).min().unwrap();
            (price[i][j], first[i][j]) = (marks[j] - marks[i] + cheapest, k);
        }
    }
    let (mut order, mut waiting) = (vec![], vec![(0, n - 1)]);
    while let Some((i, j)) = waiting.pop() {
        if j - i > 1 {
            let k = first[i][j];
            order.push(marks[k]);
            waiting.extend([(k, j), (i, k)]);
        }
    }
    (price[0][n - 1], order)
}

/// The rule that everybody thinks of first.
fn near_the_middle(marks: &[u32]) -> u32 {
    let last = marks.len() - 1;
    if last == 1 {
        return 0;
    }
    let both_ends = marks[0] + marks[last];
    let k = (1..last)
        .min_by_key(|&m| (2 * marks[m]).abs_diff(both_ends))
        .unwrap();
    marks[last] - marks[0] + near_the_middle(&marks[..=k]) + near_the_middle(&marks[k..])
}

fn main() {
    let marks = [0, 3, 4, 5, 8];
    let (price, order) = iterative(&marks);
    assert_eq!(price, recursive(&marks, 0, 4, &mut vec![vec![None; 5]; 5]));
    println!("nearest to the middle first: {}", near_the_middle(&marks));
    let order: Vec<String> = order.iter().map(|m| m.to_string()).collect();
    println!("best: {price} with the cuts at {}", order.join(" "));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
	"strings"
)

func recursive(marks []int) int {
	known := map[[2]int]int{}
	var price func(i, j int) int // to cut the piece between mark i and mark j completely
	price = func(i, j int) int {
		if j-i == 1 {
			return 0 // no mark in between: nothing to do
		}
		if answer, ok := known[[2]int{i, j}]; ok {
			return answer
		}
		cheapest := math.MaxInt
		for k := i + 1; k < j; k++ {
			cheapest = min(cheapest, price(i, k)+price(k, j))
		}
		known[[2]int{i, j}] = marks[j] - marks[i] + cheapest
		return known[[2]int{i, j}]
	}
	return price(0, len(marks)-1)
}

func iterative(marks []int) (int, []int) {
	n := len(marks)
	price, first := make([][]int, n), make([][]int, n) // first: the best first cut in each piece
	for i := range n {
		price[i], first[i] = make([]int, n), make([]int, n)
	}
	for size := 2; size < n; size++ { // small pieces first
		for i := 0; i+size < n; i++ {
			j := i + size
			cheapest := math.MaxInt
			for k := i + 1; k < j; k++ {
				if both := price[i][k] + price[k][j]; both < cheapest {
					cheapest, first[i][j] = both, k
				}
			}
			price[i][j] = marks[j] - marks[i] + cheapest
		}
	}
	var order []int
	var follow func(i, j int)
	follow = func(i, j int) {
		if j-i > 1 {
			k := first[i][j]
			order = append(order, marks[k])
			follow(i, k)
			follow(k, j)
		}
	}
	follow(0, n-1)
	return price[0][n-1], order
}

// nearTheMiddle is the rule that everybody thinks of first.
func nearTheMiddle(marks []int) int {
	last := len(marks) - 1
	if last == 1 {
		return 0
	}
	off := func(m int) int {
		d := 2*marks[m] - marks[0] - marks[last]
		return max(d, -d)
	}
	k := 1
	for m := 2; m < last; m++ {
		if off(m) < off(k) {
			k = m
		}
	}
	return marks[last] - marks[0] + nearTheMiddle(marks[:k+1]) + nearTheMiddle(marks[k:])
}

func main() {
	marks := []int{0, 3, 4, 5, 8}
	price, order := iterative(marks)
	if price != recursive(marks) {
		panic("they disagree")
	}
	fmt.Println("nearest to the middle first:", nearTheMiddle(marks))
	fmt.Println("best:", price, "with the cuts at", strings.Trim(fmt.Sprint(order), "[]"))
}
```

</div>
</div>

```text
nearest to the middle first: 16
best: 15 with the cuts at 3 5 4
```

## Put it to work

### Burst the balloons

The third function tries every order. It is the judge that tells you whether the clever version is right.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache


def recursive(row: list[int]) -> int:
    @cache
    def most(i: int, j: int) -> int:  # burst everything strictly between i and j
        return max(
            (most(i, k) + row[i] * row[k] * row[j] + most(k, j) for k in range(i + 1, j)),
            default=0,
        )

    return most(0, len(row) - 1)


def iterative(row: list[int]) -> int:
    n = len(row)
    most = [[0] * n for _ in range(n)]
    for i in reversed(range(n)):  # needs larger i ...
        for j in range(i + 2, n):  # ... and smaller j
            for k in range(i + 1, j):  # balloon k is the LAST one to burst between i and j
                points = most[i][k] + row[i] * row[k] * row[j] + most[k][j]
                most[i][j] = max(most[i][j], points)
    return most[0][n - 1]


def every_order(row: list[int]) -> int:
    """Tries every order: burst any balloon first, then the rest."""
    return max(
        (row[k - 1] * row[k] * row[k + 1] + every_order(row[:k] + row[k + 1 :]) for k in range(1, len(row) - 1)),
        default=0,
    )


if __name__ == "__main__":
    row = [1, 3, 1, 5, 8, 1]  # with a 1 at both ends
    print(recursive(row), iterative(row), every_order(row))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Burst everything strictly between i and j.
fn recursive(row: &[u32], i: usize, j: usize, known: &mut [Vec<Option<u32>>]) -> u32 {
    if let Some(answer) = known[i][j] {
        return answer;
    }
    let mut most = 0;
    for k in i + 1..j {
        let points = row[i] * row[k] * row[j];
        most = most.max(recursive(row, i, k, known) + points + recursive(row, k, j, known));
    }
    known[i][j] = Some(most);
    most
}

fn iterative(row: &[u32]) -> u32 {
    let n = row.len();
    let mut most = vec![vec![0; n]; n];
    for i in (0..n).rev() {
        // needs larger i ...
        for j in i + 2..n {
            // ... and smaller j
            for k in i + 1..j {
                // balloon k is the LAST one to burst between i and j
                let points = most[i][k] + row[i] * row[k] * row[j] + most[k][j];
                most[i][j] = most[i][j].max(points);
            }
        }
    }
    most[0][n - 1]
}

/// Tries every order: burst any balloon first, then the rest.
fn every_order(row: &[u32]) -> u32 {
    let mut best = 0;
    for k in 1..row.len() - 1 {
        let mut rest = row.to_vec();
        rest.remove(k);
        best = best.max(row[k - 1] * row[k] * row[k + 1] + every_order(&rest));
    }
    best
}

fn main() {
    let row = [1, 3, 1, 5, 8, 1]; // with a 1 at both ends
    let known = &mut vec![vec![None; row.len()]; row.len()];
    println!(
        "{} {} {}",
        recursive(&row, 0, 5, known),
        iterative(&row),
        every_order(&row)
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

func recursive(row []int) int {
	known := map[[2]int]int{}
	var most func(i, j int) int // burst everything strictly between i and j
	most = func(i, j int) int {
		if answer, ok := known[[2]int{i, j}]; ok {
			return answer
		}
		best := 0
		for k := i + 1; k < j; k++ {
			best = max(best, most(i, k)+row[i]*row[k]*row[j]+most(k, j))
		}
		known[[2]int{i, j}] = best
		return best
	}
	return most(0, len(row)-1)
}

func iterative(row []int) int {
	n := len(row)
	most := make([][]int, n)
	for i := n - 1; i >= 0; i-- { // needs larger i ...
		most[i] = make([]int, n)
		for j := i + 2; j < n; j++ { // ... and smaller j
			for k := i + 1; k < j; k++ { // balloon k is the LAST one to burst between i and j
				most[i][j] = max(most[i][j], most[i][k]+row[i]*row[k]*row[j]+most[k][j])
			}
		}
	}
	return most[0][n-1]
}

// everyOrder tries every order: burst any balloon first, then the rest.
func everyOrder(row []int) (best int) {
	for k := 1; k < len(row)-1; k++ {
		rest := slices.Delete(slices.Clone(row), k, k+1)
		best = max(best, row[k-1]*row[k]*row[k+1]+everyOrder(rest))
	}
	return best
}

func main() {
	row := []int{1, 3, 1, 5, 8, 1} // with a 1 at both ends
	fmt.Println(recursive(row), iterative(row), everyOrder(row))
}
```

</div>
</div>

```text
167 167 167
```

## How to recognise it

- **A row that must stay in its order,** and something is divided, joined or put in brackets.
- **After a decision, two parts are left,** not one.
- **The cost depends on a whole piece,** such as its length or its sum.
- **The numbers are small:** up to a few hundred.

Ask yourself: is there a decision after which left and right are independent? If yes, that is the `k`, and the rest is always the same. If there is none, the state may need more than two numbers, or it is another kind of problem.

## Check yourself

<details class="check">
<summary>Three marks and two ends make five points. How many pieces “from i to j” are there, and how many of them cost nothing?</summary>
<p>5 × 4 / 2 = 10 pieces. The four without a mark inside cost nothing, and the other six are worked out.</p>
</details>

<details class="check">
<summary>Balloons 3, 1, 5. Which one should be the last, and what do you win?</summary>
<p>The 5. First the 1, for 3 × 1 × 5 = 15. Then the 3, for 1 × 3 × 5 = 15. Then the 5 alone, for 5. Together 35.</p>
</details>

<details class="check">
<summary>Why may you not say “the first <code>n</code> marks” here, as with the stalls?</summary>
<p>After two cuts, you may hold a piece from the middle of the board. It has lost something on the left and on the right, so one number does not describe it.</p>
</details>

<details class="check">
<summary>Four heaps of stones in a row are joined, always two neighbours, and each time you carry the whole new heap. Why is that the board again?</summary>
<p>Let the film run backwards. A big heap falls into two, and you pay its size. The last joining is the first cut.</p>
</details>

<details class="check">
<summary>1,000 marks. About how many steps does it take?</summary>
<p>1,000³ / 6, about 170 million. A moment in Rust or Go, and a good ten seconds in Python.</p>
</details>

## Practice

For each one, first name the decision that divides the range.

1. **A chain of matrices.** To multiply a 10 × 30 table by a 30 × 5 one takes 10 × 30 × 5 steps, and gives a 10 × 5 one. In which order do you multiply 10 × 30, 30 × 5 and 5 × 60, so that it takes the fewest steps? (4,500)
2. **Heaps of stones.** Join 4, 1, 1 and 4, always two neighbours. Each joining costs as much as the new heap is large. (18)
3. **Brackets.** Put brackets into `1 - 2 - 3 * 4` so that the result is as large as possible. (11)
4. **Mirror words.** Cut `noonabbad` into as few pieces as possible, so that each piece reads the same from both sides. (3: noon, abba, d)
5. **A search tree.** One word stands at the top. Words that come before it in the alphabet hang on its left, words that come after it on its right, and so on downwards. To find the word at the top takes 1 step, one level lower 2, and so on. Three words are looked up 34, 8 and 50 times, in the order of the alphabet. How few steps are enough? (142)
6. **Triangles.** A flat shape has five corners, with the numbers 2, 5, 1, 4 and 3 in this order round it. Cut it into triangles, with straight lines from corner to corner that do not cross. A triangle costs its three numbers multiplied. How cheap can it get? (28)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The last multiplication. What size do the two tables have that it multiplies?</p>
<p><strong>2.</strong> The film that runs backwards.</p>
<p><strong>3.</strong> The operation that is worked out last. And for a minus, you need the <em>smallest</em> value on the right, so keep both.</p>
<p><strong>4.</strong> Two tables: ranges for “is this piece a mirror?”, then a line for the fewest pieces.</p>
<p><strong>5.</strong> Choose the word at the top. Then everything else moves down by one level, which costs once the sum of all.</p>
<p><strong>6.</strong> Do not ask which line comes first. The side between the first and the last corner belongs to exactly one triangle. Which corner is its third one?</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from functools import cache
from math import inf


def matrices(sizes: list[int]) -> int:  # 1. sizes[i] x sizes[i + 1] is matrix i
    @cache
    def cost(i: int, j: int) -> int:
        if j - i == 1:
            return 0
        return min(cost(i, k) + cost(k, j) + sizes[i] * sizes[k] * sizes[j] for k in range(i + 1, j))

    return cost(0, len(sizes) - 1)


def heaps(stones: list[int]) -> int:  # 2. like the board, but backwards
    @cache
    def cost(i: int, j: int) -> int:
        if j - i == 1:
            return 0
        return sum(stones[i:j]) + min(cost(i, k) + cost(k, j) for k in range(i + 1, j))

    return cost(0, len(stones))


def brackets(parts: list) -> int:  # 3. keep the largest AND the smallest value
    @cache
    def values(i: int, j: int) -> tuple[int, int]:
        if i == j:
            return parts[i], parts[i]
        low, high = inf, -inf
        for k in range(i + 1, j, 2):
            for a in values(i, k - 1):
                for b in values(k + 1, j):
                    v = {"+": a + b, "-": a - b, "*": a * b}[parts[k]]
                    low, high = min(low, v), max(high, v)
        return low, high

    return values(0, len(parts) - 1)[1]


def mirrors(word: str) -> int:  # 4. two shapes in one: ranges for "is it one?", a line for the cuts
    n = len(word)
    mirror = [[False] * n for _ in range(n)]
    for i in reversed(range(n)):
        for j in range(i, n):
            mirror[i][j] = word[i] == word[j] and (j - i < 2 or mirror[i + 1][j - 1])
    pieces = [0] + [n] * n
    for j in range(n):
        pieces[j + 1] = min(1 + pieces[i] for i in range(j + 1) if mirror[i][j])
    return pieces[n]


def search_tree(often: list[int]) -> int:  # 5. everything below the top word is one level deeper
    @cache
    def cost(i: int, j: int) -> int:
        if i == j:
            return 0
        return sum(often[i:j]) + min(cost(i, r) + cost(r + 1, j) for r in range(i, j))

    return cost(0, len(often))


def triangles(corners: list[int]) -> int:  # 6. the side from i to j belongs to one triangle: i, k, j
    @cache
    def cost(i: int, j: int) -> int:  # to cut up everything between corner i and corner j
        if j - i < 2:
            return 0
        return min(cost(i, k) + corners[i] * corners[k] * corners[j] + cost(k, j) for k in range(i + 1, j))

    return cost(0, len(corners) - 1)


if __name__ == "__main__":
    print(matrices([10, 30, 5, 60]), heaps([4, 1, 1, 4]))  # 4500 18
    print(brackets([1, "-", 2, "-", 3, "*", 4]), mirrors("noonabbad"))  # 11 3
    print(search_tree([34, 8, 50]), triangles([2, 5, 1, 4, 3]))  # 142 28
```

</details>
