---
title: Knapsacks
kind: technique
description: Things on one side, a limit on the other. Whether the limit is kilograms, money, hours or megabytes, the table is the same. A single picture, a row that slides over itself, explains all the variants.
level: Beginner
time: 50 min
prereqs:
  - /algorithms/dynamic-programming/along-a-line/
next:
  - /algorithms/dynamic-programming/grids-and-sequences/
---

## The problem

The flea market again: a bag for **10 kg**, and four things.

| Thing | Weight | Worth | Euros per kg |
| --- | --- | --- | --- |
| radio | 3 kg | 14 euros | 4.67 |
| vase | 2 kg | 9 | 4.50 |
| lamp | 6 kg | 30 | **5.00** |
| books | 4 kg | 16 | 4.00 |

A clever idea: always pack what brings the most *per kilogram*. The lamp first, then the radio. That makes 44 euros, and 1 kg stays empty. Nothing fits into it.

The best is **46**, with the lamp and the books, the worst thing per kilogram. The empty kilogram was more expensive than the bad price. No rule that looks at one thing at a time can see that.

If you could cut the things into pieces, like flour or cheese, the clever idea would be [exactly right](/algorithms/greedy/). It fails because you must take a thing whole, or not at all.

## Building the idea

### Step 1: The limit becomes an axis

You know the note from [Finding the Subproblem](/algorithms/dynamic-programming/finding-the-state/): how far you are, and how much room there is. Here it is in the form "the first `n` things":

> `best(n, room)`: the most euros from the **first `n` things**, if the bag holds **`room` kg**.

You solve the problem for a bag of 0 kg, of 1 kg, of 2 kg and so on, although nobody asked for them. They are the answers to "and what fits *next to* the lamp?"

### Step 2: Fill one row

Take it or leave it, as with the stalls. Leaving it means: look straight up. Taking it means: go up, and as many places to the left as the thing weighs.

```text
room in kg:    0  1  2  3  4  5  6  7  8  9 10
nothing        0  0  0  0  0  0  0  0  0  0  0
+ radio 3:14   0  0  0 14 14 14 14 14 14 14 14
+ vase  2:9    0  0  9 14 14 23 23 23 23 23 23
+ lamp  6:30   0  0  9 14 14 23 30 30 39 44 44
+ books 4:16   0  0  9 14 16 23 30 30 39 44 46
```

The last field: without the books, 44. With them, 6 kg are left for everything else, and the row above says 30 for 6 kg. So 16 + 30 = **46**.

### Step 3: A row that slides

Look at a whole row at once, and there is a picture that explains this entire page. To pack the vase, take a **copy of the row, slide it 2 places to the right, and raise it by 9**. Then take the larger number in each column.

```text
the row so far          0  0  0 14 14 14 14 14 14 14 14
slid by 2, raised by 9        9  9  9 23 23 23 23 23 23
the larger one          0  0  9 14 14 23 23 23 23 23 23
```

*Slide by the weight, raise by the value.* Everything else is a variation of that.

### Step 4: One row is enough

Each row looks only at the one above. So keep a single row, and write over it.

But careful. The field for 10 kg wants to read the *old* field for 8 kg. If you go from left to right, that one has already been overwritten, and the vase is already in it. You would pack it a second time.

So go **from right to left**. Then everything to the left of you is still old:

```python
for kg, worth in items:
    for room in range(limit, kg - 1, -1):      # from right to left
        best[room] = max(best[room], worth + best[room - kg])
```

### Step 5: And if you go from left to right?

Then each thing may be packed again and again. For one vase, that is a bug. For a shop with as many vases as you like, it is **exactly right**.

```python
for kg, worth in kinds:
    for room in range(kg, limit + 1):          # from left to right
        best[room] = max(best[room], worth + best[room - kg])
```

One direction, two problems. *Once:* right to left, read the old row. *As often as you like:* left to right, read the new one. In the recursion, you see it even better: after taking a thing, the first one asks `best(n - 1, …)`, the second one `best(n, …)` again.

### Step 6: Handfuls, or orders?

In how many ways can you pay 6 cents with coins of 1, 3 and 4? There are two different answers, and both are correct.

- As **handfuls**, 1 + 1 + 4 is the same as 4 + 1 + 1. There are 4.
- As **orders**, they are different. There are 9.

The two programs differ only in which loop is outside:

| Outer loop | What it says | Counts |
| --- | --- | --- |
| over the **coins** | "First I decide about all the 1s. Then about the 3s. After that, no 1 ever comes again." | handfuls |
| over the **amount** | "For each amount: which coin came last?" Any coin may come after any other | orders |

Whatever is in the outer loop is decided once and for all. Keep that in mind, and you never have to learn it by heart.

In a recursion, you see it on the note. For orders, `rest` is enough. For handfuls, the note needs `(n, rest)`, because the colleague has to know which coins are still allowed.

### Step 7: At most, or exactly?

What is in the row at the very beginning, with nothing packed?

- **All 0:** "a bag with this much room". Some of it may stay empty.
- **Only field 0 is 0, all others are minus infinity:** "a bag that is *exactly* this heavy". Nothing weighs exactly 3 kg yet, so it is impossible.

The loops stay the same. Only the start decides what the numbers mean.

### Step 8: Other numbers in the fields

| You want to know | A field holds | Joined with |
| --- | --- | --- |
| the most value | euros | the larger one |
| the fewest things | a count | the smaller one |
| whether exactly this much is possible | yes or no | or |
| how many ways there are | a count | plus |

With yes and no, the sliding becomes tiny. (Skip this if you have never worked with bits.) Write the row as one long number of bits, then `can |= can << weight` packs one more thing, for all fields at once. See [Bitset](/data-structures/hashing/bitset/).

### Step 9: The catch

The table has one column for each kilogram. If the weights are given in *grams*, 10 kg are 10,000 columns, and the same bag costs a thousand times more work. The number of things has not changed.

So the cost is `O(things × limit)`, where the limit is a *number*, not a number of things. Up to about 10 million fields, nobody minds. For larger limits, look for a way out: can everything be divided by something? Are the *values* small? Then swap them, and ask "how light can 46 euros be?" (exercise 4). And if nothing helps, [a good answer](/algorithms/greedy/good-enough/) instead of the best may do.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The knapsack |
| --- | --- |
| Question | `best(n, room)`: the most euros from the first `n` things, with `room` kg |
| Choices | leave thing `n`, or take it if it fits |
| Rule | the larger of `best(n - 1, room)` and `worth + best(n - 1, room - kg)` |
| Stop | no things: 0 |
| Order | thing by thing. In a single row: right to left for "once", left to right for "often" |
| Answer | `best(4, 10)` |
| Cost | `O(things × limit)` time, one row of memory |

</div>

## What people get wrong

- **"Best value per kilogram first."** Right for flour, wrong for lamps.
- **"The direction of the inner loop is a matter of taste."** It decides whether a thing can be packed once or often. If your bag is worth too much, look there first.
- **"The order of the two loops is a matter of taste."** Only in one case: you look for the largest value, and may take each thing as often as you like. If each thing can be packed only *once*, the things must be outside. With the limit outside, the bag from the flea market is worth 30 or 48 euros, depending on the direction. And for *counting*, the order separates handfuls from orders.
- **"Knapsack is fast, it is only two loops."** One of them runs over a number that may be huge.
- **"The best bag uses the whole limit."** Not always. With "at most", empty room is fine.
- **"With one row, I still know what I have packed."** You do not. For the walk back, you need all the rows, or a second table with yes and no.

## Try it yourself

{% include viz.html type="knapsack" %}

1. Fill **every field**. Before each step, say which two numbers are being compared.
2. Show **whole rows**. Find the old row in the new one: where did it slide to?
3. Set the limit to 9. What is packed now, and why not the books?
4. Add a thing that weighs 1 kg and is worth 1 euro. Does the answer change?

## In code

First with the whole table and the walk back, then with a single row.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache

Item = tuple[str, int, int]  # name, kilograms, euros


def recursive(items: list[Item], limit: int) -> int:
    @cache
    def best(n: int, room: int) -> int:  # with only the first n things, and this much room
        if n == 0:
            return 0
        _, kg, worth = items[n - 1]
        without = best(n - 1, room)
        if kg > room:
            return without
        return max(without, worth + best(n - 1, room - kg))

    return best(len(items), limit)


def iterative(items: list[Item], limit: int) -> list[list[int]]:
    best = [[0] * (limit + 1)]  # the row for "no things at all"
    for _, kg, worth in items:
        above = best[-1]
        row = above[:]
        for room in range(kg, limit + 1):
            row[room] = max(above[room], worth + above[room - kg])
        best.append(row)
    return best


def packed(items: list[Item], best: list[list[int]]) -> list[str]:
    names, room = [], len(best[0]) - 1
    for n in range(len(items), 0, -1):
        if best[n][room] != best[n - 1][room]:  # it made a difference, so it is in the bag
            name, kg, _ = items[n - 1]
            names.append(name)
            room -= kg
    return names[::-1]


def one_row(items: list[Item], limit: int) -> int:
    best = [0] * (limit + 1)
    for _, kg, worth in items:
        for room in range(limit, kg - 1, -1):  # from right to left!
            best[room] = max(best[room], worth + best[room - kg])
    return best[limit]


if __name__ == "__main__":
    things = [("radio", 3, 14), ("vase", 2, 9), ("lamp", 6, 30), ("books", 4, 16)]
    best = iterative(things, 10)
    for n, row in enumerate(best):
        print(f"{'nothing' if n == 0 else '+ ' + things[n - 1][0]:8}", *(f"{euros:2}" for euros in row))
    print(best[-1][-1], "euros:", *packed(things, best))
    x = 1
    for _ in range(300):
        # home-made random numbers, the same in all three languages
        dice = [(x := x * 48271 % 2147483647) >> 8 for _ in range(16)]
        some = [("", 1 + a % 9, b % 50) for a, b in zip(dice[:8], dice[8:])]
        assert recursive(some, 20) == iterative(some, 20)[-1][-1] == one_row(some, 20)
    print("all three agree on 300 random bags")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Item = (&'static str, usize, u32); // name, kilograms, euros

/// With only the first n things, and this much room.
fn recursive(items: &[Item], n: usize, room: usize, known: &mut [Vec<Option<u32>>]) -> u32 {
    if n == 0 {
        return 0;
    }
    if let Some(answer) = known[n][room] {
        return answer;
    }
    let (_, kg, worth) = items[n - 1];
    let mut answer = recursive(items, n - 1, room, known);
    if kg <= room {
        answer = answer.max(worth + recursive(items, n - 1, room - kg, known));
    }
    known[n][room] = Some(answer);
    answer
}

fn iterative(items: &[Item], limit: usize) -> Vec<Vec<u32>> {
    let mut best = vec![vec![0; limit + 1]]; // the row for "no things at all"
    for &(_, kg, worth) in items {
        let above = best.last().unwrap();
        let mut row = above.clone();
        for room in kg..=limit {
            row[room] = above[room].max(worth + above[room - kg]);
        }
        best.push(row);
    }
    best
}

fn packed(items: &[Item], best: &[Vec<u32>]) -> Vec<&'static str> {
    let (mut names, mut room) = (vec![], best[0].len() - 1);
    for n in (1..=items.len()).rev() {
        if best[n][room] != best[n - 1][room] {
            // it made a difference, so it is in the bag
            let (name, kg, _) = items[n - 1];
            names.push(name);
            room -= kg;
        }
    }
    names.reverse();
    names
}

fn one_row(items: &[Item], limit: usize) -> u32 {
    let mut best = vec![0; limit + 1];
    for &(_, kg, worth) in items {
        for room in (kg..=limit).rev() {
            // from right to left!
            best[room] = best[room].max(worth + best[room - kg]);
        }
    }
    best[limit]
}

fn main() {
    let things = [
        ("radio", 3, 14),
        ("vase", 2, 9),
        ("lamp", 6, 30),
        ("books", 4, 16),
    ];
    let best = iterative(&things, 10);
    for (n, row) in best.iter().enumerate() {
        let name = if n == 0 {
            "nothing".into()
        } else {
            format!("+ {}", things[n - 1].0)
        };
        let row: Vec<String> = row.iter().map(|euros| format!("{euros:2}")).collect();
        println!("{name:8} {}", row.join(" "));
    }
    println!(
        "{} euros: {}",
        best[4][10],
        packed(&things, &best).join(" ")
    );
    let mut x = 1u64;
    for _ in 0..300 {
        let mut roll = || {
            // home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647;
            (x >> 8) as usize
        };
        let dice: Vec<usize> = (0..16).map(|_| roll()).collect();
        let some: Vec<Item> = (0..8)
            .map(|i| ("", 1 + dice[i] % 9, dice[i + 8] as u32 % 50))
            .collect();
        let answer = one_row(&some, 20);
        assert_eq!(answer, iterative(&some, 20)[8][20]);
        assert_eq!(
            answer,
            recursive(&some, 8, 20, &mut vec![vec![None; 21]; 9])
        );
    }
    println!("all three agree on 300 random bags");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import (
	"fmt"
	"slices"
	"strings"
)

type item struct {
	name      string
	kg, worth int
}

func recursive(items []item, limit int) int {
	known := map[[2]int]int{}
	var best func(n, room int) int // with only the first n things, and this much room
	best = func(n, room int) int {
		if n == 0 {
			return 0
		}
		if answer, ok := known[[2]int{n, room}]; ok {
			return answer
		}
		it := items[n-1]
		answer := best(n-1, room)
		if it.kg <= room {
			answer = max(answer, it.worth+best(n-1, room-it.kg))
		}
		known[[2]int{n, room}] = answer
		return answer
	}
	return best(len(items), limit)
}

func iterative(items []item, limit int) [][]int {
	best := [][]int{make([]int, limit+1)} // the row for "no things at all"
	for n, it := range items {
		above := best[n]
		row := slices.Clone(above)
		for room := it.kg; room <= limit; room++ {
			row[room] = max(above[room], it.worth+above[room-it.kg])
		}
		best = append(best, row)
	}
	return best
}

func packed(items []item, best [][]int) (names []string) {
	room := len(best[0]) - 1
	for n := len(items); n > 0; n-- {
		if best[n][room] != best[n-1][room] { // it made a difference, so it is in the bag
			names = append(names, items[n-1].name)
			room -= items[n-1].kg
		}
	}
	slices.Reverse(names)
	return names
}

func oneRow(items []item, limit int) int {
	best := make([]int, limit+1)
	for _, it := range items {
		for room := limit; room >= it.kg; room-- { // from right to left!
			best[room] = max(best[room], it.worth+best[room-it.kg])
		}
	}
	return best[limit]
}

func main() {
	things := []item{{"radio", 3, 14}, {"vase", 2, 9}, {"lamp", 6, 30}, {"books", 4, 16}}
	best := iterative(things, 10)
	for n, row := range best {
		name := "nothing"
		if n > 0 {
			name = "+ " + things[n-1].name
		}
		fmt.Printf("%-8s", name)
		for _, euros := range row {
			fmt.Printf(" %2d", euros)
		}
		fmt.Println()
	}
	fmt.Println(best[4][10], "euros:", strings.Join(packed(things, best), " "))
	x := 1
	for range 300 {
		var dice [16]int
		for i := range dice {
			// home-made random numbers, the same in all three languages
			x = x * 48271 % 2147483647
			dice[i] = x >> 8
		}
		var some []item
		for i := range 8 {
			some = append(some, item{"", 1 + dice[i]%9, dice[i+8] % 50})
		}
		answer := oneRow(some, 20)
		if answer != iterative(some, 20)[8][20] || answer != recursive(some, 20) {
			panic("they disagree")
		}
	}
	fmt.Println("all three agree on 300 random bags")
}
```

{% endraw %}

</div>
</div>

```text
nothing   0  0  0  0  0  0  0  0  0  0  0
+ radio   0  0  0 14 14 14 14 14 14 14 14
+ vase    0  0  9 14 14 23 23 23 23 23 23
+ lamp    0  0  9 14 14 23 30 30 39 44 44
+ books   0  0  9 14 16 23 30 30 39 44 46
46 euros: lamp books
all three agree on 300 random bags
```

## Put it to work

### Three relatives

**As often as you like.** The same four things, but the shop has as many of each as you want. The loop runs from left to right.

**A fair split.** Two children share presents of 8, 7, 6, 5 and 4 euros. How close can they come? There is no bag anywhere in this question, and it is a knapsack all the same: *which totals can one child reach?* Then take the one that is closest to half. For 9, 7, 2 and 2, half would be 10. But no selection makes 10, so the best is 9 against 11.

**Handfuls and orders.** The two loops of Step 6.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache


def as_often_as_you_like(kinds: list[tuple[int, int]], limit: int) -> int:
    best = [0] * (limit + 1)
    for kg, worth in kinds:
        for room in range(kg, limit + 1):  # from left to right: this kind may be in it already
            best[room] = max(best[room], worth + best[room - kg])
    return best[limit]


def as_often_recursive(kinds: list[tuple[int, int]], limit: int) -> int:
    @cache
    def best(n: int, room: int) -> int:
        if n == 0:
            return 0
        kg, worth = kinds[n - 1]
        without = best(n - 1, room)
        return max(without, worth + best(n, room - kg)) if kg <= room else without  # n, not n - 1

    return best(len(kinds), limit)


def fair_split(weights: list[int]) -> int:
    """Two groups. How close can their totals be?"""
    total = sum(weights)
    can = [True] + [False] * (total // 2)  # can[w]: some of them weigh exactly w together
    for weight in weights:
        for w in range(total // 2, weight - 1, -1):
            can[w] = can[w] or can[w - weight]
    return total - 2 * max(w for w in range(total // 2 + 1) if can[w])


def handfuls(coins: list[int], amount: int) -> int:
    """How many different handfuls of coins? 1+3 and 3+1 are the same."""
    ways = [1] + [0] * amount
    for coin in coins:
        for rest in range(coin, amount + 1):
            ways[rest] += ways[rest - coin]
    return ways[amount]


def orders(coins: list[int], amount: int) -> int:
    """In how many orders can you put the coins down? 1+3 and 3+1 are two."""
    ways = [1] + [0] * amount
    for rest in range(1, amount + 1):
        for coin in coins:
            if coin <= rest:
                ways[rest] += ways[rest - coin]
    return ways[amount]


if __name__ == "__main__":
    kinds = [(3, 14), (2, 9), (6, 30), (4, 16)]
    assert as_often_as_you_like(kinds, 10) == as_often_recursive(kinds, 10)
    print("as often as you like:", as_often_as_you_like(kinds, 10), "euros")
    print("fair split of 8 7 6 5 4, difference:", fair_split([8, 7, 6, 5, 4]))
    print("fair split of 9 7 2 2, difference:", fair_split([9, 7, 2, 2]))
    print("6 cents from 1, 3, 4:", handfuls([1, 3, 4], 6), "handfuls,", orders([1, 3, 4], 6), "orders")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn as_often_as_you_like(kinds: &[(usize, u32)], limit: usize) -> u32 {
    let mut best = vec![0; limit + 1];
    for &(kg, worth) in kinds {
        for room in kg..=limit {
            // from left to right: this kind may be in it already
            best[room] = best[room].max(worth + best[room - kg]);
        }
    }
    best[limit]
}

fn as_often_recursive(
    kinds: &[(usize, u32)],
    n: usize,
    room: usize,
    known: &mut [Vec<Option<u32>>],
) -> u32 {
    if n == 0 {
        return 0;
    }
    if let Some(answer) = known[n][room] {
        return answer;
    }
    let (kg, worth) = kinds[n - 1];
    let mut answer = as_often_recursive(kinds, n - 1, room, known);
    if kg <= room {
        // n, not n - 1
        answer = answer.max(worth + as_often_recursive(kinds, n, room - kg, known));
    }
    known[n][room] = Some(answer);
    answer
}

/// Two groups. How close can their totals be?
fn fair_split(weights: &[usize]) -> usize {
    let total: usize = weights.iter().sum();
    let mut can = vec![false; total / 2 + 1]; // can[w]: some of them weigh exactly w together
    can[0] = true;
    for &weight in weights {
        for w in (weight..=total / 2).rev() {
            can[w] = can[w] || can[w - weight];
        }
    }
    total - 2 * can.iter().rposition(|&c| c).unwrap()
}

/// How many different handfuls of coins? 1+3 and 3+1 are the same.
fn handfuls(coins: &[usize], amount: usize) -> u64 {
    let mut ways = vec![0; amount + 1];
    ways[0] = 1;
    for &coin in coins {
        for rest in coin..=amount {
            ways[rest] += ways[rest - coin];
        }
    }
    ways[amount]
}

/// In how many orders can you put the coins down? 1+3 and 3+1 are two.
fn orders(coins: &[usize], amount: usize) -> u64 {
    let mut ways = vec![0; amount + 1];
    ways[0] = 1;
    for rest in 1..=amount {
        for &coin in coins {
            if coin <= rest {
                ways[rest] += ways[rest - coin];
            }
        }
    }
    ways[amount]
}

fn main() {
    let kinds = [(3, 14), (2, 9), (6, 30), (4, 16)];
    let known = &mut vec![vec![None; 11]; 5];
    let euros = as_often_as_you_like(&kinds, 10);
    assert_eq!(euros, as_often_recursive(&kinds, 4, 10, known));
    println!("as often as you like: {euros} euros");
    println!(
        "fair split of 8 7 6 5 4, difference: {}",
        fair_split(&[8, 7, 6, 5, 4])
    );
    println!(
        "fair split of 9 7 2 2, difference: {}",
        fair_split(&[9, 7, 2, 2])
    );
    let (sets, rows) = (handfuls(&[1, 3, 4], 6), orders(&[1, 3, 4], 6));
    println!("6 cents from 1, 3, 4: {sets} handfuls, {rows} orders");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import "fmt"

type kind struct{ kg, worth int }

func asOftenAsYouLike(kinds []kind, limit int) int {
	best := make([]int, limit+1)
	for _, k := range kinds {
		for room := k.kg; room <= limit; room++ { // from left to right: this kind may be in it already
			best[room] = max(best[room], k.worth+best[room-k.kg])
		}
	}
	return best[limit]
}

func asOftenRecursive(kinds []kind, limit int) int {
	known := map[[2]int]int{}
	var best func(n, room int) int
	best = func(n, room int) int {
		if n == 0 {
			return 0
		}
		if answer, ok := known[[2]int{n, room}]; ok {
			return answer
		}
		answer := best(n-1, room)
		if k := kinds[n-1]; k.kg <= room {
			answer = max(answer, k.worth+best(n, room-k.kg)) // n, not n-1
		}
		known[[2]int{n, room}] = answer
		return answer
	}
	return best(len(kinds), limit)
}

// fairSplit makes two groups. How close can their totals be?
func fairSplit(weights []int) int {
	total := 0
	for _, w := range weights {
		total += w
	}
	can := make([]bool, total/2+1) // can[w]: some of them weigh exactly w together
	can[0] = true
	for _, weight := range weights {
		for w := total / 2; w >= weight; w-- {
			can[w] = can[w] || can[w-weight]
		}
	}
	w := total / 2
	for !can[w] {
		w--
	}
	return total - 2*w
}

// handfuls: how many different handfuls of coins? 1+3 and 3+1 are the same.
func handfuls(coins []int, amount int) int {
	ways := make([]int, amount+1)
	ways[0] = 1
	for _, coin := range coins {
		for rest := coin; rest <= amount; rest++ {
			ways[rest] += ways[rest-coin]
		}
	}
	return ways[amount]
}

// orders: in how many orders can you put the coins down? 1+3 and 3+1 are two.
func orders(coins []int, amount int) int {
	ways := make([]int, amount+1)
	ways[0] = 1
	for rest := 1; rest <= amount; rest++ {
		for _, coin := range coins {
			if coin <= rest {
				ways[rest] += ways[rest-coin]
			}
		}
	}
	return ways[amount]
}

func main() {
	kinds := []kind{{3, 14}, {2, 9}, {6, 30}, {4, 16}}
	euros := asOftenAsYouLike(kinds, 10)
	if euros != asOftenRecursive(kinds, 10) {
		panic("they disagree")
	}
	fmt.Println("as often as you like:", euros, "euros")
	fmt.Println("fair split of 8 7 6 5 4, difference:", fairSplit([]int{8, 7, 6, 5, 4}))
	fmt.Println("fair split of 9 7 2 2, difference:", fairSplit([]int{9, 7, 2, 2}))
	coins := []int{1, 3, 4}
	fmt.Printf("6 cents from 1, 3, 4: %d handfuls, %d orders\n", handfuls(coins, 6), orders(coins, 6))
}
```

{% endraw %}

</div>
</div>

```text
as often as you like: 48 euros
fair split of 8 7 6 5 4, difference: 0
fair split of 9 7 2 2, difference: 2
6 cents from 1, 3, 4: 4 handfuls, 9 orders
```

## How to recognise it

- **There is a budget:** weight, money, hours, memory, calories, seats.
- **Each thing is taken whole or not at all,** and what it costs is subtracted from the budget.
- **It often hides.** "Split into two equal groups", "put a plus or a minus before each number", "which totals are possible?" are all knapsacks. Look for a *sum that must not be exceeded, or must be hit*.
- **The limit is a manageable number.** If it says "up to 1,000,000,000", then this table is not what is meant.

It is greedy if the things can be cut into pieces. Then take the most valuable *per kilogram* first. It is also greedy if they all weigh the same. Then take the most valuable first.

## Check yourself

<details class="check">
<summary>In the row “+ lamp”, the field for 9 kg says 44. Where does it come from?</summary>
<p>Without the lamp, 23. With it, 30 plus what the row above says for 9 - 6 = 3 kg, which is 14. That makes 44.</p>
</details>

<details class="check">
<summary>By mistake, the loop runs from left to right. What does the program say about a single vase (2 kg, 9 euros) in a bag of 10 kg?</summary>
<p>45 euros. It packs the vase five times.</p>
</details>

<details class="check">
<summary>100 things, a limit of 10 kg, and weights in grams. How many fields does the table have? And in milligrams?</summary>
<p>About 100 × 10,000 = 1 million, which is nothing. In milligrams, it is a billion, for the same bag.</p>
</details>

<details class="check">
<summary>You want the bag to be exactly full. What do you change?</summary>
<p>The start: 0 only for 0 kg, minus infinity for all other fields. If the last field is still minus infinity at the end, the bag cannot be filled exactly.</p>
</details>

<details class="check">
<summary>Why does counting begin with a 1 in the field for 0 cents?</summary>
<p>There is one handful that is worth nothing: the empty one. Without this 1, there is nothing to add up, and everything stays 0.</p>
</details>

## Practice

1. **Plus or minus.** Put a plus or a minus before each of the numbers 1 1 1 1 1, so that the result is 3. In how many ways? (5)
2. **A few of each.** Two radios (3 kg, 14 euros), one vase (2 kg, 9 euros), one lamp (6 kg, 30 euros), and a bag for 12 kg. (58)
3. **Two limits.** The bag holds 10 kg *and* 12 litres. The radio needs 5 litres, the vase 2, the lamp 7 and the books 6. (44)
4. **Heavy numbers.** The radio weighs 3,000,000 g, the vase 2,000,001 g, the lamp 6,000,000 g, the books 4,000,000 g, and the bag holds 10,000,000 g. A table with ten million columns? Better not. (46)
5. **The last stone.** Two stones are smashed together, and the difference of their weights remains as a new stone. Again and again, until one is left. How light can it be, for 2 7 4 1 8 1? (1)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Which totals are possible after each number, and in how many ways? They can fall below 0, so keep them in a dictionary. In a list, Python takes place -1 for the last one, and says nothing.</p>
<p><strong>2.</strong> Two radios are simply two things. And how would you avoid 1,000 things for 1,000 radios?</p>
<p><strong>3.</strong> One more axis, and that axis runs backwards too.</p>
<p><strong>4.</strong> All together are worth only 69 euros. Let the euros be the axis: <code>lightest[v]</code>.</p>
<p><strong>5.</strong> Every stone ends up with a plus or a minus. So it is a fair split.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from math import inf


def signs(numbers: list[int], target: int) -> int:  # 1. ways[total] over all totals so far
    ways = {0: 1}
    for number in numbers:
        new: dict[int, int] = {}
        for total, count in ways.items():
            for t in (total + number, total - number):
                new[t] = new.get(t, 0) + count
        ways = new
    return ways.get(target, 0)


def limited(kinds: list[tuple[int, int, int]], limit: int) -> int:  # 2. (kg, euros, how many)
    best = [0] * (limit + 1)
    for kg, worth, count in kinds:
        for _ in range(count):  # two radios are two things
            for room in range(limit, kg - 1, -1):
                best[room] = max(best[room], worth + best[room - kg])
    return best[limit]


def in_bundles(kinds: list[tuple[int, int, int]], limit: int) -> int:  # 2. for 1,000 radios
    best = [0] * (limit + 1)
    for kg, worth, count in kinds:
        bundle = 1
        while count > 0:  # bundles of 1, 2, 4, 8, ... and what is left: every number can be made of them
            take = min(bundle, count)
            for room in range(limit, take * kg - 1, -1):
                best[room] = max(best[room], take * worth + best[room - take * kg])
            count, bundle = count - take, bundle * 2
    return best[limit]


def two_limits(items: list[tuple[int, int, int]], kilos: int, litres: int) -> int:  # 3.
    best = [[0] * (litres + 1) for _ in range(kilos + 1)]
    for kg, volume, worth in items:
        for k in range(kilos, kg - 1, -1):
            for v in range(litres, volume - 1, -1):
                best[k][v] = max(best[k][v], worth + best[k - kg][v - volume])
    return best[kilos][litres]


def by_value(items: list[tuple[int, int]], limit: int) -> int:  # 4. lightest[v]: least weight for v euros
    total = sum(worth for _, worth in items)
    lightest = [0] + [inf] * total
    for kg, worth in items:
        for v in range(total, worth - 1, -1):
            lightest[v] = min(lightest[v], kg + lightest[v - worth])
    return max(v for v in range(total + 1) if lightest[v] <= limit)


def last_stone(stones: list[int]) -> int:  # 5. a fair split in disguise
    can = {0}
    for stone in stones:
        can |= {c + stone for c in can}
    return min(abs(sum(stones) - 2 * c) for c in can)


if __name__ == "__main__":
    print(signs([1, 1, 1, 1, 1], 3))  # 5
    shop = [(3, 14, 2), (2, 9, 1), (6, 30, 1)]
    print(limited(shop, 12), in_bundles(shop, 12))  # 58 58
    print(two_limits([(3, 5, 14), (2, 2, 9), (6, 7, 30), (4, 6, 16)], 10, 12))  # 44
    print(by_value([(3_000_000, 14), (2_000_001, 9), (6_000_000, 30), (4_000_000, 16)], 10_000_000))  # 46
    print(last_stone([2, 7, 4, 1, 8, 1]))  # 1
```

</details>
