---
title: Dynamic Programming
description: Break a question into smaller questions, notice that the same ones come up again and again, and write their answers down. It has a frightening name and a very simple idea. Here it is built up from a recursion that everyone can write.
level: Intermediate
time: 55 min
prereqs:
  - /algorithms/techniques/backtracking/
  - /data-structures/hashing/hash-table/
next:
  - /algorithms/techniques/dp-patterns/
  - /algorithms/string-based/distance-metrics/
---

## The problem

In a far-away country, there are coins of **1, 3 and 4 cents**. Pay exactly **6 cents**, with as few coins as possible.

Take the largest one that fits, again and again? 4 + 1 + 1: three coins. But 3 + 3 needs only two. Being [greedy](/algorithms/techniques/greedy/) is wrong here.

Try everything? For 6 cents, that is easy. For 25 cents, it takes 229,970 questions, and with each further cent, about 60 % more. For one euro, you would not live to see the end.

And yet there is a program of five lines that finds the answer for one euro with 300 steps. It does nothing clever. It only **does nothing twice**.

## Building the idea

### Step 1: Pretend that you already know the smaller answers

Think only about the **last coin**. It is a 1, a 3 or a 4. Before that, you had paid 5, 3 or 2 cents.

Suppose somebody could tell you how many coins each of these needs. Then it would be easy: take the smallest of the three numbers, and add 1 for the last coin.

```text
    fewest(6) = 1 + the smallest of   fewest(5), fewest(3), fewest(2)
```

Who tells you? The same function. It asks for even smaller amounts, until 0 is left. For 0 cents, you need 0 coins.

That is the hardest part of dynamic programming, and you have just done it: **say the answer by means of smaller answers.**

### Step 2: The same questions, again and again

Draw who asks for what:

```text
                        6
              ┌─────────┼─────────┐
              2         3         5
              │       ┌─┴─┐   ┌───┼───┐
              1       0   2   1   2   4
              │           │   │   │  ...
              0           1   0   1
```

`fewest(2)` is asked for from 6, from 3 and from 5, and each time everything below it is computed again. In the whole tree, there are 24 questions for 6 cents, but only **7 different ones**: 0, 1, 2, 3, 4, 5, 6.

For 25 cents, there are 229,970 questions, and 26 different ones.

### Step 3: Write the answers down

So put a notebook next to it. Before computing something, look whether the answer is there. After computing it, write it down.

Two extra lines, and 229,970 becomes 26. This is called **memoisation**. Nothing about the idea of the function has changed.

### Step 4: Turn it round, and begin with the small ones

If you know that all smaller amounts will be needed anyway, you can work them out in order:

```text
    amount:   0   1   2   3   4   5   6
    fewest:   0   1   2   1   1   2   2
```

For 6, look at 5, 3 and 2, one step, three steps and four steps to the left: 2, 1 and 2 coins. The smallest is 1, so the answer is 2.

This is a **table**. No recursion, just a loop. The only thing you have to make sure of is the order: everything that you look at must be ready.

### Step 5: And which coins?

The table only says *how many*. For the coins themselves, **go back**. 6 needs 2 coins. Which neighbour needs 1? That is 3, so a 3 was used. 3 needs 1, and 0 needs 0. So another 3.

You could also write down for each amount which coin was the best. That is quicker, and needs a second list.

### Step 6: The recipe

1. **What is the question?** Say in one sentence what `fewest[x]` means. If you cannot, stop here.
2. **How does it follow from smaller questions?** Think about the last step.
3. **What are the smallest ones?** Usually 0 or an empty list.
4. **In which order?** So that everything needed is there.
5. **Where is the final answer?** Often in the last field, sometimes it is the best of all fields.

It works if two things are true. The best answer consists of best answers to smaller questions. And there are **not too many different questions**.

(The name says nothing. Richard Bellman chose it around 1950 because his boss disliked the word "research", and nobody could object to "dynamic".)

## What people get wrong

- **"Dynamic programming means filling in tables."** The table is the last step. If you begin with it, you are lost. Begin with the question.
- **"It is a kind of recursion."** It is recursion with a memory. Without repeated questions, it brings nothing: [merge sort](/algorithms/searching/merge-sort/) never asks the same thing twice.
- **"The meaning of the field was clear to me."** Write it down. "Fewest coins for *exactly* x" and "for *at most* x" are different tables.
- **"I start with 0 everywhere."** For "the fewest", impossible must be *infinitely many*, and not 0. Otherwise the impossible looks wonderful.
- **"The notebook can be used again for the next question."** Only if the coins are the same.

## Try it yourself

{% include viz.html type="dynamic-programming" %}

1. **Ask every time**: watch the row at the bottom. How often is the 1 asked for?
2. **Write answers down**, with the same amount. What happens at the orange nodes?
3. **Fill a table**: before each step, say the answer yourself.
4. Set the coins to `5, 3` and the amount to 7. How does the table show that something is not possible?

## Operations and their cost

The rule for all dynamic programming: **number of different questions, times the work for each.**

| Way | Time | Memory |
| --- | --- | --- |
| Ask every time | Grows by a factor with each cent | The depth |
| Write down | `O(amount × coins)` | One entry for each amount |
| Table | `O(amount × coins)` | The same, often less |

| | 6 cents | 25 cents | 100 cents |
| --- | --- | --- | --- |
| Questions, without memory | 24 | 229,970 | A number with 22 digits |
| Different questions | 7 | 26 | 101 |

## Build it by hand

### Build 1: Just ask

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def try_everything(coins: list[int], amount: int) -> tuple[float, int]:
    """The fewest coins for this amount. Also counts how many questions were asked."""
    questions = 0

    def fewest(rest: int) -> float:
        nonlocal questions
        questions += 1
        if rest == 0:
            return 0
        return min((1 + fewest(rest - coin) for coin in coins if coin <= rest), default=inf)

    return fewest(amount), questions
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The fewest coins for this amount. Also counts how many questions were asked.
fn try_everything(coins: &[usize], rest: usize, questions: &mut u32) -> Option<u32> {
    *questions += 1;
    if rest == 0 {
        return Some(0);
    }
    let fitting = coins.iter().filter(|&&coin| coin <= rest);
    fitting
        .filter_map(|coin| try_everything(coins, rest - coin, questions))
        .min()
        .map(|n| n + 1)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// tryEverything: the fewest coins for this amount. Also counts how many questions were asked.
func tryEverything(coins []int, amount int) (fewest, questions int) {
	var ask func(rest int) int
	ask = func(rest int) int {
		questions++
		if rest == 0 {
			return 0
		}
		best := impossible
		for _, coin := range coins {
			if coin <= rest {
				best = min(best, ask(rest-coin)+1)
			}
		}
		return best
	}
	return ask(amount), questions
}
```

</div>
</div>

Always begin with this one. It is short, it is right, and it will be the judge for everything that follows.

### Build 2: Write it down

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def write_down(coins: list[int], amount: int) -> tuple[float, int]:
    """The same, but no question is answered twice."""
    known: dict[int, float] = {0: 0}

    def fewest(rest: int) -> float:
        if rest not in known:
            known[rest] = min((1 + fewest(rest - coin) for coin in coins if coin <= rest), default=inf)
        return known[rest]

    return fewest(amount), len(known)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The same, but no question is answered twice. The outer Option says: is it known?
fn write_down(
    coins: &[usize],
    rest: usize,
    known: &mut [Option<Option<u32>>],
) -> Option<u32> {
    if rest == 0 {
        known[0] = Some(Some(0));
    }
    if known[rest].is_none() {
        let fitting = coins.iter().filter(|&&coin| coin <= rest);
        let fewest = fitting
            .filter_map(|coin| write_down(coins, rest - coin, known))
            .min();
        known[rest] = Some(fewest.map(|n| n + 1));
    }
    known[rest].unwrap()
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// writeDown: the same, but no question is answered twice.
func writeDown(coins []int, amount int) (fewest, questions int) {
	known := map[int]int{0: 0}
	var ask func(rest int) int
	ask = func(rest int) int {
		if answer, ok := known[rest]; ok {
			return answer
		}
		best := impossible
		for _, coin := range coins {
			if coin <= rest {
				best = min(best, ask(rest-coin)+1)
			}
		}
		known[rest] = best
		return best
	}
	return ask(amount), len(known)
}
```

</div>
</div>

Compare both, line by line. In Python, even this is unnecessary: write `@cache` from `functools` above the first function, and it is done.

### Build 3: The table

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def fill_table(coins: list[int], amount: int) -> list[float]:
    """The fewest coins for every amount from 0 up."""
    fewest: list[float] = [0]
    for rest in range(1, amount + 1):
        fewest.append(min((1 + fewest[rest - coin] for coin in coins if coin <= rest), default=inf))
    return fewest
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The fewest coins for every amount from 0 up. None means that it is not possible.
fn fill_table(coins: &[usize], amount: usize) -> Vec<Option<u32>> {
    let mut fewest = vec![Some(0)];
    for rest in 1..=amount {
        let fitting = coins.iter().filter(|&&coin| coin <= rest);
        let best = fitting.filter_map(|coin| fewest[rest - coin]).min();
        fewest.push(best.map(|n| n + 1));
    }
    fewest
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// fillTable: the fewest coins for every amount from 0 up.
func fillTable(coins []int, amount int) []int {
	fewest := make([]int, amount+1)
	for rest := 1; rest <= amount; rest++ {
		fewest[rest] = impossible
		for _, coin := range coins {
			if coin <= rest {
				fewest[rest] = min(fewest[rest], fewest[rest-coin]+1)
			}
		}
	}
	return fewest
}
```

</div>
</div>

### Build 4: The way back

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def which_coins(coins: list[int], fewest: list[float]) -> list[int]:
    """Walks back from the last amount. Which coin leads to one that needs one coin fewer?"""
    rest, used = len(fewest) - 1, []
    if fewest[rest] == inf:
        return []
    while rest > 0:
        coin = next(c for c in coins if c <= rest and fewest[rest - c] == fewest[rest] - 1)
        used.append(coin)
        rest -= coin
    return used
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Walks back from the last amount. Which coin leads to one that needs one coin fewer?
fn which_coins(coins: &[usize], fewest: &[Option<u32>]) -> Option<Vec<usize>> {
    let (mut rest, mut used) = (fewest.len() - 1, Vec::new());
    while rest > 0 {
        let before = fewest[rest]?.checked_sub(1);
        let coin = *coins
            .iter()
            .find(|&&c| c <= rest && fewest[rest - c] == before)?;
        used.push(coin);
        rest -= coin;
    }
    Some(used)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// whichCoins walks back from the last amount. Which coin leads to one that needs one coin fewer?
func whichCoins(coins []int, fewest []int) (used []int) {
	rest := len(fewest) - 1
	if fewest[rest] >= impossible {
		return nil
	}
	for rest > 0 {
		for _, coin := range coins {
			if coin <= rest && fewest[rest-coin] == fewest[rest]-1 {
				used = append(used, coin)
				rest -= coin
				break
			}
		}
	}
	return used
}
```

</div>
</div>

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
coins = [4, 3, 1]
print("fewest coins for 0 to 6:", *fill_table(coins, 6))
print("6 cents:", *which_coins(coins, fill_table(coins, 6)))
for amount in (6, 25):
    (count, tried), (same, written) = try_everything(coins, amount), write_down(coins, amount)
    assert count == same == fill_table(coins, amount)[amount]
    print(f"{amount} cents: {count} coins. {tried} questions, or {written} if written down")

def biggest_first(amount: int) -> int:
    count = 0
    for coin in coins:
        count += amount // coin
        amount %= coin
    return count

best = fill_table(coins, 100)
print("biggest first is worse for", sum(biggest_first(a) > best[a] for a in range(101)), "of 101 amounts")
print("7 cents with 5 and 3:", *(which_coins([5, 3], fill_table([5, 3], 7)) or ["not possible"]))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let coins = [4, 3, 1];
println!(
    "fewest coins for 0 to 6: {}",
    show(fill_table(&coins, 6).into_iter().flatten())
);
println!(
    "6 cents: {}",
    show(which_coins(&coins, &fill_table(&coins, 6)).unwrap())
);
for amount in [6, 25] {
    let (mut tried, mut known) = (0, vec![None; amount + 1]);
    let count = try_everything(&coins, amount, &mut tried);
    assert_eq!(count, write_down(&coins, amount, &mut known));
    assert_eq!(count, fill_table(&coins, amount)[amount]);
    let written = known.iter().flatten().count();
    println!(
        "{amount} cents: {} coins. {tried} questions, or {written} if written down",
        count.unwrap()
    );
}

let biggest_first = |mut amount: usize| {
    let mut count = 0;
    for coin in coins {
        count += (amount / coin) as u32;
        amount %= coin;
    }
    Some(count)
};
let best = fill_table(&coins, 100);
let worse = (0..=100)
    .filter(|&amount| biggest_first(amount) > best[amount])
    .count();
println!("biggest first is worse for {worse} of 101 amounts");
let seven = which_coins(&[5, 3], &fill_table(&[5, 3], 7));
println!(
    "7 cents with 5 and 3: {}",
    seven.map_or("not possible".to_string(), show)
);
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
coins := []int{4, 3, 1}
fmt.Println("fewest coins for 0 to 6:", show(fillTable(coins, 6)))
fmt.Println("6 cents:", show(whichCoins(coins, fillTable(coins, 6))))
for _, amount := range []int{6, 25} {
	count, tried := tryEverything(coins, amount)
	same, written := writeDown(coins, amount)
	if count != same || count != fillTable(coins, amount)[amount] {
		panic("wrong")
	}
	fmt.Printf("%d cents: %d coins. %d questions, or %d if written down\n", amount, count, tried, written)
}

biggestFirst := func(amount int) (count int) {
	for _, coin := range coins {
		count += amount / coin
		amount %= coin
	}
	return count
}
worse := 0
for amount, best := range fillTable(coins, 100) {
	if biggestFirst(amount) > best {
		worse++
	}
}
fmt.Println("biggest first is worse for", worse, "of 101 amounts")
if used := whichCoins([]int{5, 3}, fillTable([]int{5, 3}, 7)); used == nil {
	fmt.Println("7 cents with 5 and 3: not possible")
}
```

</div>
</div>

```text
fewest coins for 0 to 6: 0 1 2 1 1 2 2
6 cents: 3 3
6 cents: 2 coins. 24 questions, or 7 if written down
25 cents: 7 coins. 229970 questions, or 26 if written down
biggest first is worse for 24 of 101 amounts
7 cents with 5 and 3: not possible
```

**Break it on purpose.**

**Break 1: 0 for the impossible.** Use 0 in place of infinity.

```text
7 cents with 5 and 3: 1 coin
```

One coin! It takes a 5, and then 2 cents are missing. They cannot be paid with these coins. But "impossible" looks like "0 coins" here, and that seems to be a bargain.

**Break 2: forget to write it down.** Leave out the line that stores the answer in `known`, and return it directly. Everything is still right. But 40 cents need 314 million questions, and in Python that takes minutes. That is why the test counts the questions: a missing memory does not show in the result.

**Break 3: go through the table from right to left.** Then the smaller amounts are not known yet when they are needed. The order is not a detail.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from math import inf


def try_everything(coins: list[int], amount: int) -> tuple[float, int]:
    """The fewest coins for this amount. Also counts how many questions were asked."""
    questions = 0

    def fewest(rest: int) -> float:
        nonlocal questions
        questions += 1
        if rest == 0:
            return 0
        return min((1 + fewest(rest - coin) for coin in coins if coin <= rest), default=inf)

    return fewest(amount), questions


def write_down(coins: list[int], amount: int) -> tuple[float, int]:
    """The same, but no question is answered twice."""
    known: dict[int, float] = {0: 0}

    def fewest(rest: int) -> float:
        if rest not in known:
            known[rest] = min((1 + fewest(rest - coin) for coin in coins if coin <= rest), default=inf)
        return known[rest]

    return fewest(amount), len(known)


def fill_table(coins: list[int], amount: int) -> list[float]:
    """The fewest coins for every amount from 0 up."""
    fewest: list[float] = [0]
    for rest in range(1, amount + 1):
        fewest.append(min((1 + fewest[rest - coin] for coin in coins if coin <= rest), default=inf))
    return fewest


def which_coins(coins: list[int], fewest: list[float]) -> list[int]:
    """Walks back from the last amount. Which coin leads to one that needs one coin fewer?"""
    rest, used = len(fewest) - 1, []
    if fewest[rest] == inf:
        return []
    while rest > 0:
        coin = next(c for c in coins if c <= rest and fewest[rest - c] == fewest[rest] - 1)
        used.append(coin)
        rest -= coin
    return used


if __name__ == "__main__":
    coins = [4, 3, 1]
    print("fewest coins for 0 to 6:", *fill_table(coins, 6))
    print("6 cents:", *which_coins(coins, fill_table(coins, 6)))
    for amount in (6, 25):
        (count, tried), (same, written) = try_everything(coins, amount), write_down(coins, amount)
        assert count == same == fill_table(coins, amount)[amount]
        print(f"{amount} cents: {count} coins. {tried} questions, or {written} if written down")

    def biggest_first(amount: int) -> int:
        count = 0
        for coin in coins:
            count += amount // coin
            amount %= coin
        return count

    best = fill_table(coins, 100)
    print("biggest first is worse for", sum(biggest_first(a) > best[a] for a in range(101)), "of 101 amounts")
    print("7 cents with 5 and 3:", *(which_coins([5, 3], fill_table([5, 3], 7)) or ["not possible"]))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The fewest coins for this amount. Also counts how many questions were asked.
fn try_everything(coins: &[usize], rest: usize, questions: &mut u32) -> Option<u32> {
    *questions += 1;
    if rest == 0 {
        return Some(0);
    }
    let fitting = coins.iter().filter(|&&coin| coin <= rest);
    fitting
        .filter_map(|coin| try_everything(coins, rest - coin, questions))
        .min()
        .map(|n| n + 1)
}

/// The same, but no question is answered twice. The outer Option says: is it known?
fn write_down(
    coins: &[usize],
    rest: usize,
    known: &mut [Option<Option<u32>>],
) -> Option<u32> {
    if rest == 0 {
        known[0] = Some(Some(0));
    }
    if known[rest].is_none() {
        let fitting = coins.iter().filter(|&&coin| coin <= rest);
        let fewest = fitting
            .filter_map(|coin| write_down(coins, rest - coin, known))
            .min();
        known[rest] = Some(fewest.map(|n| n + 1));
    }
    known[rest].unwrap()
}

/// The fewest coins for every amount from 0 up. None means that it is not possible.
fn fill_table(coins: &[usize], amount: usize) -> Vec<Option<u32>> {
    let mut fewest = vec![Some(0)];
    for rest in 1..=amount {
        let fitting = coins.iter().filter(|&&coin| coin <= rest);
        let best = fitting.filter_map(|coin| fewest[rest - coin]).min();
        fewest.push(best.map(|n| n + 1));
    }
    fewest
}

/// Walks back from the last amount. Which coin leads to one that needs one coin fewer?
fn which_coins(coins: &[usize], fewest: &[Option<u32>]) -> Option<Vec<usize>> {
    let (mut rest, mut used) = (fewest.len() - 1, Vec::new());
    while rest > 0 {
        let before = fewest[rest]?.checked_sub(1);
        let coin = *coins
            .iter()
            .find(|&&c| c <= rest && fewest[rest - c] == before)?;
        used.push(coin);
        rest -= coin;
    }
    Some(used)
}

fn show<T: ToString>(items: impl IntoIterator<Item = T>) -> String {
    items
        .into_iter()
        .map(|item| item.to_string())
        .collect::<Vec<_>>()
        .join(" ")
}

fn main() {
    let coins = [4, 3, 1];
    println!(
        "fewest coins for 0 to 6: {}",
        show(fill_table(&coins, 6).into_iter().flatten())
    );
    println!(
        "6 cents: {}",
        show(which_coins(&coins, &fill_table(&coins, 6)).unwrap())
    );
    for amount in [6, 25] {
        let (mut tried, mut known) = (0, vec![None; amount + 1]);
        let count = try_everything(&coins, amount, &mut tried);
        assert_eq!(count, write_down(&coins, amount, &mut known));
        assert_eq!(count, fill_table(&coins, amount)[amount]);
        let written = known.iter().flatten().count();
        println!(
            "{amount} cents: {} coins. {tried} questions, or {written} if written down",
            count.unwrap()
        );
    }

    let biggest_first = |mut amount: usize| {
        let mut count = 0;
        for coin in coins {
            count += (amount / coin) as u32;
            amount %= coin;
        }
        Some(count)
    };
    let best = fill_table(&coins, 100);
    let worse = (0..=100)
        .filter(|&amount| biggest_first(amount) > best[amount])
        .count();
    println!("biggest first is worse for {worse} of 101 amounts");
    let seven = which_coins(&[5, 3], &fill_table(&[5, 3], 7));
    println!(
        "7 cents with 5 and 3: {}",
        seven.map_or("not possible".to_string(), show)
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
	"strings"
)

const impossible = math.MaxInt32

// tryEverything: the fewest coins for this amount. Also counts how many questions were asked.
func tryEverything(coins []int, amount int) (fewest, questions int) {
	var ask func(rest int) int
	ask = func(rest int) int {
		questions++
		if rest == 0 {
			return 0
		}
		best := impossible
		for _, coin := range coins {
			if coin <= rest {
				best = min(best, ask(rest-coin)+1)
			}
		}
		return best
	}
	return ask(amount), questions
}


// writeDown: the same, but no question is answered twice.
func writeDown(coins []int, amount int) (fewest, questions int) {
	known := map[int]int{0: 0}
	var ask func(rest int) int
	ask = func(rest int) int {
		if answer, ok := known[rest]; ok {
			return answer
		}
		best := impossible
		for _, coin := range coins {
			if coin <= rest {
				best = min(best, ask(rest-coin)+1)
			}
		}
		known[rest] = best
		return best
	}
	return ask(amount), len(known)
}


// fillTable: the fewest coins for every amount from 0 up.
func fillTable(coins []int, amount int) []int {
	fewest := make([]int, amount+1)
	for rest := 1; rest <= amount; rest++ {
		fewest[rest] = impossible
		for _, coin := range coins {
			if coin <= rest {
				fewest[rest] = min(fewest[rest], fewest[rest-coin]+1)
			}
		}
	}
	return fewest
}


// whichCoins walks back from the last amount. Which coin leads to one that needs one coin fewer?
func whichCoins(coins []int, fewest []int) (used []int) {
	rest := len(fewest) - 1
	if fewest[rest] >= impossible {
		return nil
	}
	for rest > 0 {
		for _, coin := range coins {
			if coin <= rest && fewest[rest-coin] == fewest[rest]-1 {
				used = append(used, coin)
				rest -= coin
				break
			}
		}
	}
	return used
}


func show(items []int) string { return strings.Trim(fmt.Sprint(items), "[]") }

func main() {
	coins := []int{4, 3, 1}
	fmt.Println("fewest coins for 0 to 6:", show(fillTable(coins, 6)))
	fmt.Println("6 cents:", show(whichCoins(coins, fillTable(coins, 6))))
	for _, amount := range []int{6, 25} {
		count, tried := tryEverything(coins, amount)
		same, written := writeDown(coins, amount)
		if count != same || count != fillTable(coins, amount)[amount] {
			panic("wrong")
		}
		fmt.Printf("%d cents: %d coins. %d questions, or %d if written down\n", amount, count, tried, written)
	}

	biggestFirst := func(amount int) (count int) {
		for _, coin := range coins {
			count += amount / coin
			amount %= coin
		}
		return count
	}
	worse := 0
	for amount, best := range fillTable(coins, 100) {
		if biggestFirst(amount) > best {
			worse++
		}
	}
	fmt.Println("biggest first is worse for", worse, "of 101 amounts")
	if used := whichCoins([]int{5, 3}, fillTable([]int{5, 3}, 7)); used == nil {
		fmt.Println("7 cents with 5 and 3: not possible")
	}
}
```

</div>
</div>

## In your standard library

| | |
| --- | --- |
| Python | `@functools.cache` above a function writes down everything. `@lru_cache(maxsize=…)` with a limit. |
| Rust | Nothing. A `Vec` or a `HashMap`. |
| Go | Nothing. A slice or a `map`. |

`@cache` is the quickest way from the idea to a working program. Two warnings: the arguments must be hashable, so tuples and not lists. And for deep recursion, Python stops after 1,000 levels. Then you need the table.

## Put it to work

### The best stretch

*For each day, you know how much a share has gone up or down. When should you have bought and sold?*

In other words: which stretch has the largest sum? There are `n²/2` stretches. But ask the right question:

**What is the best stretch that ends today?** There are only two possibilities. Either it goes on from the best one that ended yesterday, or it begins today. If yesterday's sum is below zero, it only does harm. Then begin anew.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def best_stretch(changes: list[int]) -> tuple[int, int, int]:
    """The stretch with the largest sum. Gives the sum, the first day and the last day."""
    best = (changes[0], 0, 0)
    here, start = 0, 0  # the best sum of a stretch that ends today, and where it begins
    for today, change in enumerate(changes):
        if here <= 0:  # what we bring along does not help: begin anew
            here, start = 0, today
        here += change
        if here > best[0]:
            best = (here, start, today)
    return best


if __name__ == "__main__":
    changes = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    total, first, last = best_stretch(changes)
    print(f"plus {total}, from day {first} to day {last}")
    x = 1
    for _ in range(300):  # compare with adding up every stretch
        some = [(x := x * 48271 % 2147483647) // 1024 % 21 - 10 for _ in range(12)]
        every = [sum(some[i:j]) for j in range(1, 13) for i in range(j)]
        assert best_stretch(some)[0] == max(every)
    print("right for 300 random lists")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The stretch with the largest sum. Gives the sum, the first day and the last day.
fn best_stretch(changes: &[i64]) -> (i64, usize, usize) {
    let mut best = (changes[0], 0, 0);
    let (mut here, mut start) = (0, 0); // the best sum that ends today, and where it begins
    for (today, change) in changes.iter().enumerate() {
        if here <= 0 {
            (here, start) = (0, today); // what we bring along does not help: begin anew
        }
        here += change;
        if here > best.0 {
            best = (here, start, today);
        }
    }
    best
}

fn main() {
    let (total, first, last) = best_stretch(&[-2, 1, -3, 4, -1, 2, 1, -5, 4]);
    println!("plus {total}, from day {first} to day {last}");
    let mut x = 1i64;
    for _ in 0..300 {
        let mut next = || {
            x = x * 48271 % 2147483647;
            x / 1024 % 21 - 10
        };
        let some: Vec<i64> = (0..12).map(|_| next()).collect(); // compare with every stretch
        let every = (1..=12)
            .flat_map(|n| some.windows(n))
            .map(|part| part.iter().sum::<i64>());
        assert_eq!(Some(best_stretch(&some).0), every.max());
    }
    println!("right for 300 random lists");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// bestStretch: the stretch with the largest sum. Gives the sum, the first day and the last day.
func bestStretch(changes []int) (best, first, last int) {
	best = changes[0]
	here, start := 0, 0 // the best sum of a stretch that ends today, and where it begins
	for today, change := range changes {
		if here <= 0 { // what we bring along does not help: begin anew
			here, start = 0, today
		}
		here += change
		if here > best {
			best, first, last = here, start, today
		}
	}
	return best, first, last
}

func main() {
	total, first, last := bestStretch([]int{-2, 1, -3, 4, -1, 2, 1, -5, 4})
	fmt.Printf("plus %d, from day %d to day %d\n", total, first, last)
	x := 1
	for range 300 { // compare with adding up every stretch
		some := make([]int, 12)
		for i := range some {
			x = x * 48271 % 2147483647
			some[i] = x/1024%21 - 10
		}
		most := some[0]
		for i := range some {
			sum := 0
			for _, change := range some[i:] {
				sum += change
				most = max(most, sum)
			}
		}
		if best, _, _ := bestStretch(some); best != most {
			panic("wrong")
		}
	}
	fmt.Println("right for 300 random lists")
}
```

</div>
</div>

```text
plus 6, from day 3 to day 6
right for 300 random lists
```

One pass, and only two numbers to remember. Since each day only looks at the day before, no table is needed. This is known as *Kadane's algorithm*. The story goes that in 1977, somebody had a program with `n²` steps, a colleague needed a night to find one with `n log n`, and then Jay Kadane heard of it and wrote down this one within a minute. He had asked the right question.

Mind the last point of the recipe: the answer is not in the last field. It is the best of **all** days.

### Beautiful lines

*A text shall be put into lines of 17 letters. Where do you break it?*

Every simple editor fills each line as far as possible. That is greedy. But it can go wrong: a line that is filled to the brim can leave the next one nearly empty. So give each gap at the end of a line a price, its size *squared*. One large gap is worse than many small ones.

The question: **what is the lowest price for all words from this one on?** Try every possible end for the first line, and add the price for the rest.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from math import inf


def full_lines(words: list[str], width: int) -> list[str]:
    """Puts as many words as possible into each line."""
    lines = [words[0]]
    for word in words[1:]:
        if len(lines[-1]) + 1 + len(word) <= width:
            lines[-1] += " " + word
        else:
            lines.append(word)
    return lines


def even_lines(words: list[str], width: int) -> list[str]:
    """Large gaps at the end of a line are bad: each one costs its size squared."""
    n = len(words)
    cost: list[float] = [inf] * n + [0]  # the lowest cost for all words from this one on
    line_end = [n] * n
    for first in reversed(range(n)):
        length = -1
        for end in range(first + 1, n + 1):
            length += 1 + len(words[end - 1])
            if length > width:
                break
            gap = 0 if end == n else (width - length) ** 2  # the last line may be short
            if gap + cost[end] < cost[first]:
                cost[first], line_end[first] = gap + cost[end], end
    lines, first = [], 0
    while first < n:
        lines.append(" ".join(words[first : line_end[first]]))
        first = line_end[first]
    return lines


if __name__ == "__main__":
    text = "A short line is a small mistake but a very short line is an unforgivable one"
    for wrap in (full_lines, even_lines):
        lines = wrap(text.split(), 17)
        for line in lines:
            print(f"|{line:17}|")
        print("cost:", sum((17 - len(line)) ** 2 for line in lines[:-1]))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Puts as many words as possible into each line.
fn full_lines(words: &[&str], width: usize) -> Vec<String> {
    let mut lines = vec![words[0].to_string()];
    for word in &words[1..] {
        let line = lines.last_mut().unwrap();
        if line.len() + 1 + word.len() <= width {
            *line += " ";
            *line += word;
        } else {
            lines.push(word.to_string());
        }
    }
    lines
}

/// Large gaps at the end of a line are bad: each one costs its size squared.
fn even_lines(words: &[&str], width: usize) -> Vec<String> {
    let n = words.len();
    let mut cost = vec![usize::MAX; n]; // the lowest cost for all words from this one on
    cost.push(0);
    let mut line_end = vec![n; n];
    for first in (0..n).rev() {
        let mut length = 0;
        for end in first + 1..=n {
            length += words[end - 1].len() + (end > first + 1) as usize;
            if length > width {
                break;
            }
            let gap = if end == n { 0 } else { (width - length).pow(2) }; // the last may be short
            if gap.saturating_add(cost[end]) < cost[first] {
                (cost[first], line_end[first]) = (gap + cost[end], end);
            }
        }
    }
    let (mut lines, mut first) = (Vec::new(), 0);
    while first < n {
        lines.push(words[first..line_end[first]].join(" "));
        first = line_end[first];
    }
    lines
}

fn main() {
    let text =
        "A short line is a small mistake but a very short line is an unforgivable one";
    let words: Vec<&str> = text.split(' ').collect();
    for wrap in [full_lines, even_lines] {
        let lines = wrap(&words, 17);
        for line in &lines {
            println!("|{line:17}|");
        }
        let gaps = lines[..lines.len() - 1]
            .iter()
            .map(|line| (17 - line.len()).pow(2));
        println!("cost: {}", gaps.sum::<usize>());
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
	"strings"
)

// fullLines puts as many words as possible into each line.
func fullLines(words []string, width int) []string {
	lines := []string{words[0]}
	for _, word := range words[1:] {
		if last := len(lines) - 1; len(lines[last])+1+len(word) <= width {
			lines[last] += " " + word
		} else {
			lines = append(lines, word)
		}
	}
	return lines
}

// evenLines: large gaps at the end of a line are bad. Each one costs its size squared.
func evenLines(words []string, width int) (lines []string) {
	n := len(words)
	cost, lineEnd := make([]int, n+1), make([]int, n) // the lowest cost from this word on
	for first := n - 1; first >= 0; first-- {
		cost[first] = math.MaxInt32
		length := -1
		for end := first + 1; end <= n; end++ {
			length += 1 + len(words[end-1])
			if length > width {
				break
			}
			gap := (width - length) * (width - length)
			if end == n {
				gap = 0 // the last line may be short
			}
			if gap+cost[end] < cost[first] {
				cost[first], lineEnd[first] = gap+cost[end], end
			}
		}
	}
	for first := 0; first < n; first = lineEnd[first] {
		lines = append(lines, strings.Join(words[first:lineEnd[first]], " "))
	}
	return lines
}

func main() {
	text := "A short line is a small mistake but a very short line is an unforgivable one"
	for _, wrap := range []func([]string, int) []string{fullLines, evenLines} {
		cost, lines := 0, wrap(strings.Fields(text), 17)
		for i, line := range lines {
			fmt.Printf("|%-17s|\n", line)
			if i < len(lines)-1 {
				cost += (17 - len(line)) * (17 - len(line))
			}
		}
		fmt.Println("cost:", cost)
	}
}
```

</div>
</div>

```text
|A short line is a|
|small mistake but|
|a very short line|
|is an            |
|unforgivable one |
cost: 144
|A short line is  |
|a small mistake  |
|but a very       |
|short line is an |
|unforgivable one |
cost: 58
```

In the first version, "is an" stands alone in a line. The second one gives up a little space at the beginning and wins at the end. A greedy program can never do that, since it would have to know what is still to come.

TeX, the program with which most mathematical books are set, has done it exactly like this since 1982. The table goes from back to front here. It has to, because the question was asked "from this word on".

## Where it is used

- **Comparing texts and genes**: [edit distance](/algorithms/string-based/distance-metrics/), and `git diff`.
- **Navigation.** [Bellman-Ford](/algorithms/graph/bellman-ford/) is dynamic programming on a map.
- **Databases.** In which order should ten tables be joined? The planner in PostgreSQL works it out for all subsets.
- **Speech and mobile phones.** The Viterbi algorithm finds the most probable sentence, or the most probable data in a noisy signal.
- **Learning machines.** Backpropagation computes each intermediate result once and uses it many times.
- **Finance and logistics**: when to sell, how much to store.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- "The fewest", "the most", "in how many ways", "is it possible".
- The answer consists of answers to smaller questions of the same kind.
- The same small questions come up again and again.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Every question is different. Then there is nothing to write down. [Backtracking](/algorithms/techniques/backtracking/).
- A simple rule is provably right. [Greedy](/algorithms/techniques/greedy/) is faster.
- The questions depend on the whole history. Then there are as many as there are paths.

</div>
</div>

## Drawbacks

- **It is hard to find.** The question is the art, and it takes practice.
- **Memory.** For two texts of a million letters, the table would have a trillion fields.
- **The amount itself counts.** For 1 million euros in cents, the table has 100 million entries, even with just three coins.
- **The program does not explain itself.** Write down in a comment what a field means.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| The exchange argument works | [Greedy](/algorithms/techniques/greedy/) | No table needed. |
| No repetitions | Divide and conquer, as in [merge sort](/algorithms/searching/merge-sort/) | Nothing to remember. |
| Many rules, few items | [Backtracking](/algorithms/techniques/backtracking/) | Pruning, and no table. |
| Steps with different costs | [Dijkstra](/algorithms/graph/dijkstra/) | Works out only what is close. |

## Check yourself

<details class="check">
<summary>In the example, what does <code>fewest[5]</code> mean? Say it in one sentence.</summary>
<p>The fewest coins with which you can pay exactly 5 cents. It is 2: a 4 and a 1.</p>
</details>

<details class="check">
<summary>The table is 0 1 2 1 1 2 2. What is the entry for 7?</summary>
<p>Look at 6, 4 and 3: 2, 1 and 1. The smallest is 1, so 2 coins: 4 + 3.</p>
</details>

<details class="check">
<summary>How long does it take for an amount of 1,000 with 6 kinds of coins?</summary>
<p>1,000 questions with 6 looks each: 6,000 steps.</p>
</details>

<details class="check">
<summary>What is the difference between writing down and filling a table?</summary>
<p>The order. Writing down starts at the top and only computes what is needed. The table starts at the bottom and needs no recursion. The answers are the same.</p>
</details>

<details class="check">
<summary>Why does it not help to write down answers in merge sort?</summary>
<p>Every part of the list occurs only once. No question is asked twice.</p>
</details>

## Practice

1. **Stairs.** You take one or two steps at a time. In how many ways can you climb 10 steps?
2. **In how many ways** can you pay 6 cents with coins of 1, 3 and 4? 4 + 1 + 1 and 1 + 4 + 1 are the same.
3. **Do not rob neighbours.** Houses in a row, each with an amount of money. You may not choose two next to each other. What is the most?
4. **Cut into words.** Can `thedogsleeps` be cut into words from a list?
5. **The longest rising row.** In 3 1 4 1 5 9 2 6, choose as many as possible that go up from left to right.
6. **Is there a fair division?** Can a list of weights be divided into two groups with the same sum?

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The last move was one step or two. So add both answers.</p>
<p><strong>2.</strong> Let the coins be the outer loop. Then each kind is added only once, and the order does not matter.</p>
<p><strong>3.</strong> For each house: the best up to here is either without it, or with it and the best up to the one before the last.</p>
<p><strong>4.</strong> Is the text up to place <code>i</code> possible? Yes, if the text up to an earlier place is, and the rest is a word.</p>
<p><strong>5.</strong> The longest one that ends <em>exactly here</em>: look at all smaller ones before it. The answer is the best of all places.</p>
<p><strong>6.</strong> Which sums are possible? Begin with 0, and add each weight. It is enough to look for half of the total.</p>
</details>
