---
title: Dynamic Programming Patterns
description: Nearly all problems that dynamic programming solves have one of six shapes. Pack a bag, compare two texts, walk through a grid, choose along a line, combine a range, or visit a set. Recognise the shape, and the table follows.
level: Advanced
time: 60 min
prereqs:
  - /algorithms/techniques/dynamic-programming/
next:
  - /algorithms/string-based/distance-metrics/
  - /algorithms/graph/bellman-ford/
---

## The problem

You are flying to a flea market with one bag. It may weigh **10 kg** at most. At home, there are four things that you could sell:

| | Weight | Worth |
| --- | --- | --- |
| Radio | 3 kg | 14 € |
| Vase | 2 kg | 9 € |
| Lamp | 6 kg | 30 € |
| Books | 4 kg | 16 € |

What do you pack? By value per kilogram, the lamp comes first (5 €), then the radio (4.67 €). Together they are worth 44 €, and one kilogram stays empty. But the lamp and the **books** weigh exactly 10 kg and are worth 46 €. So [greedy](/algorithms/techniques/greedy/) is wrong.

You know [how dynamic programming works](/algorithms/techniques/dynamic-programming/): find the right question, and write down the answers. But what is the question here? With coins, one number was enough: the amount. Here, that is no longer so.

This page shows how to find the question. There are only a few shapes, and you will meet them again and again.

## Building the idea

### Step 1: What do I have to remember?

You decide item by item: take it, or leave it. In the middle of it, someone interrupts you, and you leave the room. Another person has to go on. What do you have to tell them?

- Which items are **still to come**.
- How many kilograms are **still free**.

Not *which* ones you packed! That does not matter for the rest. Whether 5 kg are occupied by the radio and the vase, or by a stone: the future is the same.

These two numbers are the **state**. For each state there is one field in the table. That is the most important question in all of dynamic programming: **what does the future need to know about the past?** The less, the smaller the table.

### Step 2: The table

`best[i][kg]` is the most euros that you can get with only the first `i` items, in a bag for `kg` kilograms.

Look at one more item, the lamp (6 kg, 30 €), in a bag for 8 kg. There are only two possibilities:

- **Without it**: as before. That is the field above: 23.
- **With it**: 30 €, and 2 kg are left for the others. For them, look in the row above, 6 columns to the left: 9. Together 39.

```text
     kg:     0   1   2   3   4   5   6   7   8   9  10
    vase:    0   0   9  14  14  23  23  23  23  23  23
                     └───────── + 30 ────────┐
    lamp:    0   0   9  14  14  23  30  30  39  44  44
```

The larger one is written down: 39. Each field takes two looks. With 4 items and 11 columns, there are 44 fields.

### Step 3: What is in the bag?

Go back, as always. Begin with the last field: 46. Is the same number above it? No, 44. So the books are in the bag. Go up, and 4 to the left: 30. Above it is 23, so the lamp is, too. Go up, and 6 to the left: 0. Nothing more.

### Step 4: The six shapes

Now that you know one, here are all of them. The question in the third column is the one that you should learn.

| Shape | Example | What does a field mean? | Looks at |
| --- | --- | --- | --- |
| **Along a line** | Coins, best stretch, paid jobs | The best up to here, or the best that *ends* here | A few earlier fields |
| **Pack a bag** | Items with weights, fair division | With the first `i` items and this much space | Above, and above further left |
| **Two texts** | [Edit distance](/algorithms/string-based/distance-metrics/), what do two files have in common? | The first `i` letters of one, and the first `j` of the other | Left, above, diagonal |
| **Through a grid** | Cheapest way from corner to corner | The best way to this field | Left and above |
| **A range** | In which order do I multiply, cut or merge? | The best for the piece from `i` to `j` | All ways to divide it |
| **A set** | Round trip, who does which job? | These ones are done, and I am here | One less in the set |

### Step 5: How large will it be?

Fields times looks per field. For the bag: items × kilograms. For two texts: length × length. For a range: `n²` fields with `n` looks each, so `n³`.

For a **set**, there are `2ⁿ` fields. That sounds terrible, and it is. But it is still far less than all orders. For 12 places on a round trip, there are 39,916,800 orders, and the table needs 11,265 fields. With 20 places it is about 5 million fields, and the orders have 18 digits.

### Step 6: Save memory at the end

In the bag, each row looks only at the row above. So two rows are enough, or even one. But then the way back is lost, since it needs all rows. First get it right, then save.

## What people get wrong

- **"The bag problem is solved, it takes only `items × kilograms`."** The kilograms are a *number*, and not a count. In grams, the table is a thousand times wider. It is a good method only if the limit is small.
- **"I remember everything that might be important."** Then every state occurs once, and nothing is ever repeated. Ask what the future really needs.
- **"With one row, the direction does not matter."** It decides whether an item can be taken once or as often as you like.
- **"The answer is in the last field."** For "the best that *ends* here", it can be anywhere.
- **"I need a new idea for each problem."** You need to recognise the shape.

## Try it yourself

{% include viz.html type="knapsack" %}

1. Run it. Before each field, compare both possibilities yourself.
2. In the row of the lamp, at which field is it better for the first time to do without the radio and the vase?
3. Follow the way back. How can you see whether an item was taken?
4. Set **Show** to "Whole rows", and change the limit to 9. What is packed now?

## Operations and their cost

| Problem | Fields | Looks per field | Time |
| --- | --- | --- | --- |
| Bag, `n` items, limit `K` | `n × K` | 2 | `O(nK)` |
| Paid jobs | `n` | A [binary search](/algorithms/searching/binary-search/) | `O(n log n)` |
| Two texts | `n × m` | 3 | `O(nm)` |
| Grid | Width × height | 2 | `O(wh)` |
| A range | `n²` | `n` | `O(n³)` |
| Round trip | `2ⁿ × n` | `n` | `O(2ⁿ n²)` |

## Build it by hand

### Build 1: The table

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def fill(items: list[Item], limit: int) -> list[list[int]]:
    """best[i][kg]: the most euros with only the first i items, in a bag for this many kilograms."""
    best = [[0] * (limit + 1)]
    for _, weight, value in items:
        above = best[-1]
        row = above[:]  # without this item, everything stays as it was
        for kg in range(weight, limit + 1):
            row[kg] = max(above[kg], above[kg - weight] + value)
        best.append(row)
    return best
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// best[i][kg]: the most euros with only the first i items, in a bag for this many kilograms.
fn fill(items: &[Item], limit: usize) -> Vec<Vec<u64>> {
    let mut best = vec![vec![0; limit + 1]];
    for &(_, weight, value) in items {
        let above = best.last().unwrap();
        let mut row = above.clone(); // without this item, everything stays as it was
        for kg in weight..=limit {
            row[kg] = above[kg].max(above[kg - weight] + value);
        }
        best.push(row);
    }
    best
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// fill: best[i][kg] is the most euros with only the first i items, in a bag for this many kilograms.
func fill(items []Item, limit int) [][]int {
	best := [][]int{make([]int, limit+1)}
	for i, item := range items {
		above := best[i]
		row := slices.Clone(above) // without this item, everything stays as it was
		for kg := item.kg; kg <= limit; kg++ {
			row[kg] = max(above[kg], above[kg-item.kg]+item.euros)
		}
		best = append(best, row)
	}
	return best
}
```

</div>
</div>

One row for "no items at all" is at the top. As with [prefix sums](/algorithms/lists/prefix-sums/), it saves a special case.

### Build 2: The way back

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def chosen(items: list[Item], best: list[list[int]]) -> list[str]:
    """Goes back from the last field. Where the value has changed, the item was taken."""
    kg, names = len(best[0]) - 1, []
    for i in reversed(range(len(items))):
        name, weight, _ = items[i]
        if best[i + 1][kg] != best[i][kg]:
            names.append(name)
            kg -= weight
    return names[::-1]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Goes back from the last field. Where the value has changed, the item was taken.
fn chosen<'a>(items: &[Item<'a>], best: &[Vec<u64>]) -> Vec<&'a str> {
    let (mut kg, mut names) = (best[0].len() - 1, Vec::new());
    for (i, &(name, weight, _)) in items.iter().enumerate().rev() {
        if best[i + 1][kg] != best[i][kg] {
            names.push(name);
            kg -= weight;
        }
    }
    names.reverse();
    names
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// chosen goes back from the last field. Where the value has changed, the item was taken.
func chosen(items []Item, best [][]int) (names []string) {
	kg := len(best[0]) - 1
	for i := len(items) - 1; i >= 0; i-- {
		if best[i+1][kg] != best[i][kg] {
			names = append(names, items[i].name)
			kg -= items[i].kg
		}
	}
	slices.Reverse(names)
	return names
}
```

</div>
</div>

### Build 3: With one row

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def most_euros(items: list[Item], limit: int) -> int:
    """Only the result, with a single row."""
    best = [0] * (limit + 1)
    for _, weight, value in items:
        for kg in range(limit, weight - 1, -1):  # from the right, or it is taken twice
            best[kg] = max(best[kg], best[kg - weight] + value)
    return best[limit]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Only the result, with a single row.
fn most_euros(items: &[Item], limit: usize) -> u64 {
    let mut best = vec![0; limit + 1];
    for &(_, weight, value) in items {
        for kg in (weight..=limit).rev() {
            best[kg] = best[kg].max(best[kg - weight] + value); // from the right, or it is taken twice
        }
    }
    best[limit]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// mostEuros: only the result, with a single row.
func mostEuros(items []Item, limit int) int {
	best := make([]int, limit+1)
	for _, item := range items {
		for kg := limit; kg >= item.kg; kg-- { // from the right, or it is taken twice
			best[kg] = max(best[kg], best[kg-item.kg]+item.euros)
		}
	}
	return best[limit]
}
```

</div>
</div>

Go from right to left! `best[kg - weight]` must still be the value from *before* this item. From left to right, it would already contain it.

### Check it

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
items = [("radio", 3, 14), ("vase", 2, 9), ("lamp", 6, 30), ("books", 4, 16)]
best = fill(items, 10)
for (name, _, _), row in zip(items, best[1:]):
    print(f"{name:>5}:", *(f"{euros:2}" for euros in row))
print(f"{best[-1][-1]} euros:", *chosen(items, best))

x = 1
for _ in range(200):  # compare with every selection
    some = []
    for _ in range(8):
        x = x * 48271 % 2147483647
        some.append(("", x // 1024 % 9 + 1, x % 50))
    most = 0
    for bits in range(1 << 8):
        taken = [item for i, item in enumerate(some) if bits >> i & 1]
        if sum(weight for _, weight, _ in taken) <= 20:
            most = max(most, sum(value for _, _, value in taken))
    assert most == most_euros(some, 20) == fill(some, 20)[-1][-1]
print("right for 200 random bags")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let items = [
    ("radio", 3, 14),
    ("vase", 2, 9),
    ("lamp", 6, 30),
    ("books", 4, 16),
];
let best = fill(&items, 10);
for ((name, _, _), row) in items.iter().zip(&best[1..]) {
    let row: Vec<String> = row.iter().map(|euros| format!("{euros:2}")).collect();
    println!("{name:>5}: {}", row.join(" "));
}
println!("{} euros: {}", best[4][10], chosen(&items, &best).join(" "));

let mut x = 1u64;
for _ in 0..200 {
    let mut some = Vec::new(); // compare with every selection
    for _ in 0..8 {
        x = x * 48271 % 2147483647;
        some.push(("", (x / 1024 % 9 + 1) as usize, x % 50));
    }
    let selections = (0..1 << 8).map(|bits: u32| {
        let taken = (0..8).filter(|i| bits >> i & 1 == 1).map(|i| some[i]);
        taken.fold((0, 0), |(kg, euros), item| (kg + item.1, euros + item.2))
    });
    let most = selections
        .filter(|(kg, _)| *kg <= 20)
        .map(|(_, euros)| euros)
        .max()
        .unwrap();
    assert!(most == most_euros(&some, 20) && most == fill(&some, 20)[8][20]);
}
println!("right for 200 random bags");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
items := []Item{{"radio", 3, 14}, {"vase", 2, 9}, {"lamp", 6, 30}, {"books", 4, 16}}
best := fill(items, 10)
for i, item := range items {
	fmt.Printf("%5s:", item.name)
	for _, euros := range best[i+1] {
		fmt.Printf(" %2d", euros)
	}
	fmt.Println()
}
fmt.Printf("%d euros: %s\n", best[4][10], strings.Join(chosen(items, best), " "))

x := 1
for range 200 { // compare with every selection
	some := make([]Item, 8)
	for i := range some {
		x = x * 48271 % 2147483647
		some[i] = Item{"", x/1024%9 + 1, x % 50}
	}
	most := 0
	for bits := range 1 << 8 {
		kg, euros := 0, 0
		for i, item := range some {
			if bits>>i&1 == 1 {
				kg, euros = kg+item.kg, euros+item.euros
			}
		}
		if kg <= 20 {
			most = max(most, euros)
		}
	}
	if most != mostEuros(some, 20) || most != fill(some, 20)[8][20] {
		panic("wrong")
	}
}
fmt.Println("right for 200 random bags")
```

</div>
</div>
{% endraw %}

```text
radio:  0  0  0 14 14 14 14 14 14 14 14
 vase:  0  0  9 14 14 23 23 23 23 23 23
 lamp:  0  0  9 14 14 23 30 30 39 44 44
books:  0  0  9 14 16 23 30 30 39 44 46
46 euros: lamp books
right for 200 random bags
```

Compare the rows with the visual.

**Break it on purpose.**

**Break 1: from left to right.**

```text
AssertionError: 48 euros
```

48 euros is a lamp and **two** vases: 30 + 9 + 9. But there is only one vase. But this "mistake" is the right program for a different problem: if you can take **as many of each as you like**, go from left to right.

**Break 2: go back with the wrong column.** In `chosen`, forget `kg -= weight`. Then the way back goes straight up. In the last column, every row has a different value, so it says that all four things are in the bag: 15 kg.

**Break 3: use grams.** Write 3,000 for 3 kg, and 10,000 for the limit. The result is the same. But the table has 40,000 fields and not 44, for nothing. Divide by the greatest common divisor first, if there is one.

## Implementation

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Item = tuple[str, int, int]  # name, kilograms, euros


def fill(items: list[Item], limit: int) -> list[list[int]]:
    """best[i][kg]: the most euros with only the first i items, in a bag for this many kilograms."""
    best = [[0] * (limit + 1)]
    for _, weight, value in items:
        above = best[-1]
        row = above[:]  # without this item, everything stays as it was
        for kg in range(weight, limit + 1):
            row[kg] = max(above[kg], above[kg - weight] + value)
        best.append(row)
    return best


def chosen(items: list[Item], best: list[list[int]]) -> list[str]:
    """Goes back from the last field. Where the value has changed, the item was taken."""
    kg, names = len(best[0]) - 1, []
    for i in reversed(range(len(items))):
        name, weight, _ = items[i]
        if best[i + 1][kg] != best[i][kg]:
            names.append(name)
            kg -= weight
    return names[::-1]


def most_euros(items: list[Item], limit: int) -> int:
    """Only the result, with a single row."""
    best = [0] * (limit + 1)
    for _, weight, value in items:
        for kg in range(limit, weight - 1, -1):  # from the right, or it is taken twice
            best[kg] = max(best[kg], best[kg - weight] + value)
    return best[limit]


if __name__ == "__main__":
    items = [("radio", 3, 14), ("vase", 2, 9), ("lamp", 6, 30), ("books", 4, 16)]
    best = fill(items, 10)
    for (name, _, _), row in zip(items, best[1:]):
        print(f"{name:>5}:", *(f"{euros:2}" for euros in row))
    print(f"{best[-1][-1]} euros:", *chosen(items, best))

    x = 1
    for _ in range(200):  # compare with every selection
        some = []
        for _ in range(8):
            x = x * 48271 % 2147483647
            some.append(("", x // 1024 % 9 + 1, x % 50))
        most = 0
        for bits in range(1 << 8):
            taken = [item for i, item in enumerate(some) if bits >> i & 1]
            if sum(weight for _, weight, _ in taken) <= 20:
                most = max(most, sum(value for _, _, value in taken))
        assert most == most_euros(some, 20) == fill(some, 20)[-1][-1]
    print("right for 200 random bags")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Item<'a> = (&'a str, usize, u64); // name, kilograms, euros

/// best[i][kg]: the most euros with only the first i items, in a bag for this many kilograms.
fn fill(items: &[Item], limit: usize) -> Vec<Vec<u64>> {
    let mut best = vec![vec![0; limit + 1]];
    for &(_, weight, value) in items {
        let above = best.last().unwrap();
        let mut row = above.clone(); // without this item, everything stays as it was
        for kg in weight..=limit {
            row[kg] = above[kg].max(above[kg - weight] + value);
        }
        best.push(row);
    }
    best
}

/// Goes back from the last field. Where the value has changed, the item was taken.
fn chosen<'a>(items: &[Item<'a>], best: &[Vec<u64>]) -> Vec<&'a str> {
    let (mut kg, mut names) = (best[0].len() - 1, Vec::new());
    for (i, &(name, weight, _)) in items.iter().enumerate().rev() {
        if best[i + 1][kg] != best[i][kg] {
            names.push(name);
            kg -= weight;
        }
    }
    names.reverse();
    names
}

/// Only the result, with a single row.
fn most_euros(items: &[Item], limit: usize) -> u64 {
    let mut best = vec![0; limit + 1];
    for &(_, weight, value) in items {
        for kg in (weight..=limit).rev() {
            best[kg] = best[kg].max(best[kg - weight] + value); // from the right, or it is taken twice
        }
    }
    best[limit]
}

fn main() {
    let items = [
        ("radio", 3, 14),
        ("vase", 2, 9),
        ("lamp", 6, 30),
        ("books", 4, 16),
    ];
    let best = fill(&items, 10);
    for ((name, _, _), row) in items.iter().zip(&best[1..]) {
        let row: Vec<String> = row.iter().map(|euros| format!("{euros:2}")).collect();
        println!("{name:>5}: {}", row.join(" "));
    }
    println!("{} euros: {}", best[4][10], chosen(&items, &best).join(" "));

    let mut x = 1u64;
    for _ in 0..200 {
        let mut some = Vec::new(); // compare with every selection
        for _ in 0..8 {
            x = x * 48271 % 2147483647;
            some.push(("", (x / 1024 % 9 + 1) as usize, x % 50));
        }
        let selections = (0..1 << 8).map(|bits: u32| {
            let taken = (0..8).filter(|i| bits >> i & 1 == 1).map(|i| some[i]);
            taken.fold((0, 0), |(kg, euros), item| (kg + item.1, euros + item.2))
        });
        let most = selections
            .filter(|(kg, _)| *kg <= 20)
            .map(|(_, euros)| euros)
            .max()
            .unwrap();
        assert!(most == most_euros(&some, 20) && most == fill(&some, 20)[8][20]);
    }
    println!("right for 200 random bags");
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

type Item struct {
	name      string
	kg, euros int
}

// fill: best[i][kg] is the most euros with only the first i items, in a bag for this many kilograms.
func fill(items []Item, limit int) [][]int {
	best := [][]int{make([]int, limit+1)}
	for i, item := range items {
		above := best[i]
		row := slices.Clone(above) // without this item, everything stays as it was
		for kg := item.kg; kg <= limit; kg++ {
			row[kg] = max(above[kg], above[kg-item.kg]+item.euros)
		}
		best = append(best, row)
	}
	return best
}


// chosen goes back from the last field. Where the value has changed, the item was taken.
func chosen(items []Item, best [][]int) (names []string) {
	kg := len(best[0]) - 1
	for i := len(items) - 1; i >= 0; i-- {
		if best[i+1][kg] != best[i][kg] {
			names = append(names, items[i].name)
			kg -= items[i].kg
		}
	}
	slices.Reverse(names)
	return names
}


// mostEuros: only the result, with a single row.
func mostEuros(items []Item, limit int) int {
	best := make([]int, limit+1)
	for _, item := range items {
		for kg := limit; kg >= item.kg; kg-- { // from the right, or it is taken twice
			best[kg] = max(best[kg], best[kg-item.kg]+item.euros)
		}
	}
	return best[limit]
}


func main() {
	items := []Item{{"radio", 3, 14}, {"vase", 2, 9}, {"lamp", 6, 30}, {"books", 4, 16}}
	best := fill(items, 10)
	for i, item := range items {
		fmt.Printf("%5s:", item.name)
		for _, euros := range best[i+1] {
			fmt.Printf(" %2d", euros)
		}
		fmt.Println()
	}
	fmt.Printf("%d euros: %s\n", best[4][10], strings.Join(chosen(items, best), " "))

	x := 1
	for range 200 { // compare with every selection
		some := make([]Item, 8)
		for i := range some {
			x = x * 48271 % 2147483647
			some[i] = Item{"", x/1024%9 + 1, x % 50}
		}
		most := 0
		for bits := range 1 << 8 {
			kg, euros := 0, 0
			for i, item := range some {
				if bits>>i&1 == 1 {
					kg, euros = kg+item.kg, euros+item.euros
				}
			}
			if kg <= 20 {
				most = max(most, euros)
			}
		}
		if most != mostEuros(some, 20) || most != fill(some, 20)[8][20] {
			panic("wrong")
		}
	}
	fmt.Println("right for 200 random bags")
}
```

</div>
</div>
{% endraw %}

## In your standard library

None of the three languages has ready-made functions for these problems. In Python, `@functools.cache` works for any state that can be put in a tuple:

```python
from functools import cache

items = [(3, 14), (2, 9), (6, 30), (4, 16)]

@cache
def best(i: int, kg: int) -> int:
    if i == len(items):
        return 0
    weight, euros = items[i]
    without = best(i + 1, kg)
    return max(without, euros + best(i + 1, kg - weight)) if weight <= kg else without

print(best(0, 10))  # 46
```

This is the quickest way to try out whether your question is the right one. Afterwards, turn it into a table if you need to.

## Put it to work

### Jobs for money

*You get offers for jobs, each with a start, an end and a payment. You can only do one at a time. Which ones do you take?*

It is the meeting room from the page about [greedy algorithms](/algorithms/techniques/greedy/), but with money. There, sorting by end was enough. Now it is not.

Shape: **along a line**. Sort by end. `most[i]` is the most money with only the first `i` jobs. For each job there are two possibilities: without it, as before. Or with it, and then the best of all jobs that had ended when it began. How many are those? The ends are sorted, so ask a [binary search](/algorithms/searching/binary-search/).

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from bisect import bisect_right

Job = tuple[str, int, int, int]  # name, start, end, euros


def best_paid(jobs: list[Job]) -> tuple[int, list[str]]:
    """The most money, with never two jobs at the same time."""
    jobs = sorted(jobs, key=lambda job: job[2])
    ends = [end for _, _, end, _ in jobs]
    most = [0]  # most[i]: the most with only the first i jobs
    before = []  # how many jobs have ended when this one begins?
    for i, (_, start, _, euros) in enumerate(jobs):
        before.append(bisect_right(ends, start, hi=i))
        most.append(max(most[i], most[before[i]] + euros))
    names, i = [], len(jobs)
    while i > 0:
        if most[i] == most[i - 1]:
            i -= 1  # it goes just as well without this one
        else:
            names.append(jobs[i - 1][0])
            i = before[i - 1]
    return most[-1], names[::-1]


if __name__ == "__main__":
    jobs = [("garden", 8, 11, 50), ("shop", 9, 13, 90), ("tutor", 11, 13, 40), ("wedding", 12, 20, 170), ("dog", 13, 14, 15), ("bar", 14, 20, 100)]
    euros, names = best_paid(jobs)
    print(f"{euros} euros:", *names)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Job<'a> = (&'a str, u32, u32, u32); // name, start, end, euros

/// The most money, with never two jobs at the same time.
fn best_paid<'a>(jobs: &[Job<'a>]) -> (u32, Vec<&'a str>) {
    let mut jobs = jobs.to_vec();
    jobs.sort_by_key(|job| job.2);
    let mut most = vec![0]; // most[i]: the most with only the first i jobs
    let mut before = Vec::new(); // how many jobs have ended when this one begins?
    for (i, &(_, start, _, euros)) in jobs.iter().enumerate() {
        before.push(jobs[..i].partition_point(|job| job.2 <= start));
        most.push(most[i].max(most[before[i]] + euros));
    }
    let (mut names, mut i) = (Vec::new(), jobs.len());
    while i > 0 {
        if most[i] == most[i - 1] {
            i -= 1; // it goes just as well without this one
        } else {
            names.push(jobs[i - 1].0);
            i = before[i - 1];
        }
    }
    names.reverse();
    (most[jobs.len()], names)
}

fn main() {
    let jobs = [
        ("garden", 8, 11, 50),
        ("shop", 9, 13, 90),
        ("tutor", 11, 13, 40),
        ("wedding", 12, 20, 170),
        ("dog", 13, 14, 15),
        ("bar", 14, 20, 100),
    ];
    let (euros, names) = best_paid(&jobs);
    println!("{euros} euros: {}", names.join(" "));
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
	"sort"
	"strings"
)

type Job struct {
	name              string
	start, end, euros int
}

// bestPaid: the most money, with never two jobs at the same time.
func bestPaid(jobs []Job) (int, []string) {
	jobs = slices.SortedFunc(slices.Values(jobs), func(a, b Job) int { return cmp.Compare(a.end, b.end) })
	most := []int{0} // most[i]: the most with only the first i jobs
	var before []int // how many jobs have ended when this one begins?
	for i, job := range jobs {
		before = append(before, sort.Search(i, func(j int) bool { return jobs[j].end > job.start }))
		most = append(most, max(most[i], most[before[i]]+job.euros))
	}
	var names []string
	for i := len(jobs); i > 0; {
		if most[i] == most[i-1] {
			i-- // it goes just as well without this one
		} else {
			names = append(names, jobs[i-1].name)
			i = before[i-1]
		}
	}
	slices.Reverse(names)
	return most[len(jobs)], names
}

func main() {
	jobs := []Job{
		{"garden", 8, 11, 50}, {"shop", 9, 13, 90}, {"tutor", 11, 13, 40},
		{"wedding", 12, 20, 170}, {"dog", 13, 14, 15}, {"bar", 14, 20, 100},
	}
	euros, names := bestPaid(jobs)
	fmt.Printf("%d euros: %s\n", euros, strings.Join(names, " "))
}
```

</div>
</div>

```text
220 euros: garden wedding
```

The wedding (170 €) takes the whole afternoon. In the morning, the garden fits, but not the shop, since it ends an hour too late. Shop, dog and bar together would have been 205 €.

### The shortest round trip

*A parcel service has to visit twelve places and return. What is the shortest way?*

Shape: **a set**. You have been to some places, and are now at one of them. What does the future need to know? *Which* places have been visited, but not in which **order**. And where you are now.

Store the set as a number, with one bit for each place: a [bitset](/data-structures/hashing/bitset/). Then it can be used as an index into the table.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import permutations
from math import inf


def round_trip(places: list[tuple[int, int]]) -> tuple[int, list[int], int]:
    """The shortest way from place 0 through all others and back. Streets form a grid."""
    n = len(places)
    way = [[abs(a - c) + abs(b - d) for c, d in places] for a, b in places]
    # shortest[visited][last]: begin at 0, visit exactly these places, and end at the last one
    shortest = [[inf] * n for _ in range(1 << n)]
    shortest[1][0] = 0
    questions = 0
    for visited in range(1, 1 << n, 2):  # place 0 is always among them
        for last in range(n):
            if shortest[visited][last] == inf:
                continue
            questions += 1
            for after in range(1, n):
                if not visited >> after & 1:
                    longer = shortest[visited][last] + way[last][after]
                    now = visited | 1 << after
                    shortest[now][after] = min(shortest[now][after], longer)
    visited, last, order = (1 << n) - 1, 0, []
    total = missing = min(shortest[visited][p] + way[p][0] for p in range(1, n))
    while visited != 1:  # go back: who can have been the one before?
        last = next(p for p in range(1, n) if visited >> p & 1 and shortest[visited][p] + way[p][last] == missing)
        missing = shortest[visited][last]
        visited -= 1 << last
        order.append(last)
    return total, order[::-1], questions


if __name__ == "__main__":
    places = [(0, 0), (6, 2), (1, 7), (8, 5), (3, 3), (9, 1), (5, 8), (2, 5), (7, 9), (4, 1), (10, 7), (1, 2)]
    total, order, questions = round_trip(places)
    print(f"{total} long: 0", *order, 0)
    print(f"{questions} questions, not 39916800 orders")
    few = places[:8]  # compare with every order, as long as that is possible
    way = lambda a, b: abs(few[a][0] - few[b][0]) + abs(few[a][1] - few[b][1])
    every = (sum(way(a, b) for a, b in zip((0, *o), (*o, 0))) for o in permutations(range(1, 8)))
    print("with 8 places:", round_trip(few)[0], "and every order tried:", min(every))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn way(a: (i32, i32), b: (i32, i32)) -> i32 {
    (a.0 - b.0).abs() + (a.1 - b.1).abs() // streets form a grid
}

/// The shortest way from place 0 through all others and back.
fn round_trip(places: &[(i32, i32)]) -> (i32, Vec<usize>, u32) {
    let n = places.len();
    // shortest[visited][last]: begin at 0, visit exactly these places, and end at the last one
    let mut shortest: Vec<Vec<Option<i32>>> = vec![vec![None; n]; 1 << n];
    shortest[1][0] = Some(0);
    let mut questions = 0;
    for visited in (1..1usize << n).step_by(2) {
        // place 0 is always among them
        for last in 0..n {
            let Some(so_far) = shortest[visited][last] else {
                continue;
            };
            questions += 1;
            for after in (1..n).filter(|after| visited >> after & 1 == 0) {
                let longer = so_far + way(places[last], places[after]);
                let known = &mut shortest[visited | 1 << after][after];
                *known = Some(known.map_or(longer, |known| known.min(longer)));
            }
        }
    }
    let mut visited = (1usize << n) - 1;
    let via = |visited: usize, p: usize, next: usize| {
        shortest[visited][p].map(|so_far| so_far + way(places[p], places[next]))
    };
    let total = (1..n).filter_map(|p| via(visited, p, 0)).min().unwrap();
    let (mut missing, mut last, mut order) = (total, 0, Vec::new());
    while visited != 1 {
        // go back: who can have been the one before?
        last = (1..n)
            .find(|&p| via(visited, p, last) == Some(missing))
            .unwrap();
        missing = shortest[visited][last].unwrap();
        visited -= 1 << last;
        order.push(last);
    }
    order.reverse();
    (total, order, questions)
}

fn try_orders(places: &[(i32, i32)], here: usize, visited: usize) -> i32 {
    let next = (1..places.len()).filter(|p| visited >> p & 1 == 0);
    let ways = next
        .map(|p| way(places[here], places[p]) + try_orders(places, p, visited | 1 << p));
    ways.min().unwrap_or_else(|| way(places[here], places[0]))
}

fn main() {
    let places = [
        (0, 0),
        (6, 2),
        (1, 7),
        (8, 5),
        (3, 3),
        (9, 1),
        (5, 8),
        (2, 5),
        (7, 9),
        (4, 1),
        (10, 7),
        (1, 2),
    ];
    let (total, order, questions) = round_trip(&places);
    let order: Vec<String> = order.iter().map(usize::to_string).collect();
    println!("{total} long: 0 {} 0", order.join(" "));
    println!("{questions} questions, not 39916800 orders");
    let few = &places[..8]; // compare with every order, as long as that is possible
    println!(
        "with 8 places: {} and every order tried: {}",
        round_trip(few).0,
        try_orders(few, 0, 1)
    );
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

type Place struct{ x, y int }

func abs(n int) int { return max(n, -n) }

func way(a, b Place) int { return abs(a.x-b.x) + abs(a.y-b.y) } // streets form a grid

const unknown = math.MaxInt32

// roundTrip: the shortest way from place 0 through all others and back.
func roundTrip(places []Place) (total int, order []int, questions int) {
	n := len(places)
	// shortest[visited][last]: begin at 0, visit exactly these places, and end at the last one
	shortest := make([][]int, 1<<n)
	for visited := range shortest {
		shortest[visited] = slices.Repeat([]int{unknown}, n)
	}
	shortest[1][0] = 0
	for visited := 1; visited < 1<<n; visited += 2 { // place 0 is always among them
		for last, soFar := range shortest[visited] {
			if soFar == unknown {
				continue
			}
			questions++
			for after := 1; after < n; after++ {
				if visited>>after&1 == 0 {
					known := &shortest[visited|1<<after][after]
					*known = min(*known, soFar+way(places[last], places[after]))
				}
			}
		}
	}
	visited, last := 1<<n-1, 0
	total = unknown
	for p := 1; p < n; p++ {
		total = min(total, shortest[visited][p]+way(places[p], places[0]))
	}
	for missing := total; visited != 1; { // go back: who can have been the one before?
		for p := 1; p < n; p++ {
			if visited>>p&1 == 1 && shortest[visited][p]+way(places[p], places[last]) == missing {
				missing, last = shortest[visited][p], p
				break
			}
		}
		visited -= 1 << last
		order = append(order, last)
	}
	slices.Reverse(order)
	return total, order, questions
}

func tryOrders(places []Place, here, visited int) int {
	best := unknown
	for p := 1; p < len(places); p++ {
		if visited>>p&1 == 0 {
			best = min(best, way(places[here], places[p])+tryOrders(places, p, visited|1<<p))
		}
	}
	if best == unknown {
		return way(places[here], places[0])
	}
	return best
}

func main() {
	places := []Place{{0, 0}, {6, 2}, {1, 7}, {8, 5}, {3, 3}, {9, 1}, {5, 8}, {2, 5}, {7, 9}, {4, 1}, {10, 7}, {1, 2}}
	total, order, questions := roundTrip(places)
	fmt.Printf("%d long: 0 %s 0\n", total, strings.Trim(fmt.Sprint(order), "[]"))
	fmt.Println(questions, "questions, not 39916800 orders")
	few := places[:8] // compare with every order, as long as that is possible
	best, _, _ := roundTrip(few)
	fmt.Println("with 8 places:", best, "and every order tried:", tryOrders(few, 0, 1))
}
```

</div>
</div>
{% endraw %}

```text
46 long: 0 11 4 7 2 6 8 10 3 5 1 9 0
11265 questions, not 39916800 orders
with 8 places: 40 and every order tried: 40
```

This is the famous *travelling salesman*. For 12 places, it is done in a moment. For 20, it takes a second or two in Rust or Go. For 30, it needs more memory than most computers have, and nobody knows a method that is quick for all inputs. For hundreds of places, people use a [greedy](/algorithms/techniques/greedy/) route and improve it by exchanges.

## Where it is used

- **Loading** lorries, containers and planes, and dividing up budgets.
- **Cutting** rolls of paper, steel and wood with as little waste as possible.
- **Comparing genes.** Two texts, with prices for gaps.
- **Speech recognition**: which sounds belong to which letters?
- **Databases**: joining tables, with a table over sets.
- **Compilers** choose the cheapest instructions for an expression: a range.
- **Making pictures narrower** without distorting them: cut out the least important path from top to bottom. Through a grid.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- You recognise one of the six shapes.
- The future only needs to know a little about the past.
- The numbers are small: some thousand kilograms, some thousand letters, about 20 places.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Large or fractional weights. Then approximate, or use a solver.
- Sets with more than about 25 elements.
- You may cut the items, such as flour or gold dust. Then [greedy](/algorithms/techniques/greedy/) by value per kilogram is right.

</div>
</div>

## Drawbacks

- **Memory** is often the limit, before time is.
- **One more rule means one more dimension.** "At most three items" makes the table three times larger, "at most 10 litres" ten times.
- **Hard to read** for others. One sentence about the meaning of a field is worth more than ten comments.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Items can be divided | [Greedy](/algorithms/techniques/greedy/) by value per kg | Provably right. |
| Few items, huge weights | [Backtracking](/algorithms/techniques/backtracking/) with pruning | Does not depend on the size of the numbers. |
| Many rules of different kinds | A solver for integer programs | Made for that. |
| A round trip through 1,000 places | Improve step by step | Within a few percent of the best. |

## Check yourself

<details class="check">
<summary>What is the most important question when looking for the state?</summary>
<p>What does the future need to know about the past?</p>
</details>

<details class="check">
<summary>Look at the table in the output. How much are the first three items worth in a bag for 9 kg?</summary>
<p>44: the lamp and the radio weigh exactly 9 kg.</p>
</details>

<details class="check">
<summary>For which problem would you let the kilograms run from left to right?</summary>
<p>If each item is available as often as you like, as with coins.</p>
</details>

<details class="check">
<summary>On a round trip, why does the order of the visited places not matter?</summary>
<p>The rest of the way depends only on where you are and which places are still missing. For the same two things, only the shortest way to get there counts.</p>
</details>

<details class="check">
<summary>You look for the cheapest way through a grid, and you may also go up. Does the table still work?</summary>
<p>No. Then there is no order in which everything needed is ready. That is a question for <a href="/algorithms/graph/dijkstra/">Dijkstra</a>.</p>
</details>

## Practice

1. **Cheapest way through a grid**, from the top left to the bottom right. Only to the right and down.
2. **Fair division.** Two groups of weights, as equal as possible.
3. **What do both have in common?** The longest row of letters that occurs in both words in the same order. For `garden` and `danger`?
4. **At most three items.** Extend the bag problem.
5. **Cutting a log.** Each length has a price. How do you cut 8 metres to get the most?
6. **Who does what?** Ten people, ten jobs, and a cost for each pair. Every person gets one job.

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The cost of this field, plus the smaller of left and above.</p>
<p><strong>2.</strong> Pack a bag. The limit is half of the total weight, and the value is the weight.</p>
<p><strong>3.</strong> Two texts. Same letter: diagonal plus one. Otherwise: the larger of left and above.</p>
<p><strong>4.</strong> One more dimension: how many have been taken? With it, look in the table for one fewer.</p>
<p><strong>5.</strong> A bag with as many of each as you like. The weight is the length.</p>
<p><strong>6.</strong> A set. The number of people who have a job is the number of bits that are set. So the set alone is enough as the state.</p>
</details>
