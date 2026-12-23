---
title: Dynamic Programming from Zero
kind: technique
description: Answer small versions of a question first, and none of them twice. That is all. This page builds the idea from one function that anybody can write, and then looks at it from four sides, so that at least one of them fits the way you think.
level: Beginner
time: 50 min
prereqs:
  - /data-structures/foundations/cost/
  - /data-structures/hashing/hash-table/
next:
  - /algorithms/dynamic-programming/finding-the-state/
---

## The problem

In a far-away country there are coins of **4, 3 and 1 cents**. Pay exactly **6 cents**, with as few coins as possible.

Most people begin with the largest coin that fits: 4, then 1, then 1. Three coins. But 3 + 3 is only two. The first coin looked good, and it was a mistake.

So try everything? For 6 cents that is quickly done. For 25 cents, a program that tries everything asks 229,970 questions, and with every further cent it is about 62 % more. For one euro, the number of questions has 22 digits. At a billion questions per second, that takes 34,000 years.

Further down on this page, the same program gets a notebook. Then it answers the question for one euro at once. It is a few lines longer, and it knows nothing clever about coins. It only refuses to work out the same thing twice.

## Building the idea

### Step 1: Decide one thing, and look at what is left

Do not try to see the whole solution. Make **one** decision: which coin do you put down first?

- A 4. Then 2 cents are left.
- A 3. Then 3 cents are left.
- A 1. Then 5 cents are left.

Now look at what is left. It is *the same problem again*, only smaller: pay 2 cents, or 3, or 5, with as few coins as possible.

Imagine a friend beside you who knows the answer for every smaller amount. You ask three times, and hear: 2 cents need 2 coins, 3 cents need 1, 5 cents need 2. Add the coin that you have just put down, and take the best:

```text
fewest(6) = the smallest of   1 + fewest(2)  =  1 + 2  =  3     first a 4
                              1 + fewest(3)  =  1 + 1  =  2     first a 3
                              1 + fewest(5)  =  1 + 2  =  3     first a 1
```

You did not plan, and you did not look ahead. You tried every *first step*, and trusted your friend with the rest.

### Step 2: The friend is you

Who is this friend? The same function, asked about a smaller amount. It puts down one coin and asks a friend of its own. That goes on until nothing is left to pay. And for 0 cents, nobody needs a friend: 0 coins.

```python
def fewest(rest):
    if rest == 0:
        return 0
    answers = []
    for coin in [4, 3, 1]:
        if coin <= rest:
            answers.append(1 + fewest(rest - coin))
    return min(answers)
```

A function that calls itself is called **recursive**. If it makes you dizzy to follow all the calls, do not follow them. Check only two things. Is the answer right *if* the friends are right? And is the smallest question answered without a friend? Then 1 is right because 0 is, 2 is right because 1 is, and so on, up to any amount.

Python can say the last five lines in one, and these pages do that often. Read it slowly once: the smallest `1 + fewest(rest - coin)`, for every coin in the list that fits.

```python
    return min(1 + fewest(rest - coin) for coin in [4, 3, 1] if coin <= rest)
```

### Step 3: The same question, again and again

This is who asks whom:

```text
                    6
       ┌────────────┼───────────────┐
       2            3               5
       │         ┌──┴──┐     ┌──────┼──────┐
       1         0     2     1      2      4
       │               │     │      │   ┌──┼──┐
       0               1     0      1   0  1  3
                       │            │      │ ┌┴─┐
                       0            0      0 0  2
                                                │
                                                1
                                                │
                                                0
```

There are 24 questions in this tree, but only **seven different ones**, namely 0 to 6. `fewest(2)` is asked for four times, and each time everything below it is worked out again from nothing.

For 25 cents, there are 229,970 questions, and 26 different ones. So the problem was never hard. The program was only *forgetful*.

### Step 4: Write the answers down

Give the function a notebook. Before it works something out, it looks there. Afterwards, it writes down what it has found.

```python
notebook = {}

def fewest(rest):
    if rest == 0:
        return 0
    if rest not in notebook:
        notebook[rest] = min(1 + fewest(rest - coin) for coin in [4, 3, 1] if coin <= rest)
    return notebook[rest]
```

Now 25 answers in a notebook replace 229,970 questions. The thought behind the function has not changed at all. This is called **memoisation**, and Python has it built in. Write `from functools import cache` at the top of the file, and `@cache` on the line above a recursive function. Then Python keeps the notebook for you.

### Step 5: Turn it round

In which order did the notebook fill up? 1, 2, 3, 4, 5, 6. Small amounts first, because every question waits for smaller ones.

If you know that beforehand, nobody has to ask. Just write the answers down in this order, in a list:

```text
rest:      0   1   2   3   4   5   6
fewest:    0   1   2   1   1   2   2
                   ▲   ▲       ▲   │
                   └───┴───────┴───┘
```

For 6, look 4, 3 and 1 places to the left. There you find 2, 1 and 2. The smallest is 1, and one more coin makes 2.

This is a **table**, filled by a loop. No friends, no recursion. There is only one thing to take care of, the order: whatever a field looks at must be ready by then.

### Step 6: And which coins are they?

The table says *how many*. To find out *which*, walk back. 6 needs 2 coins. Which coin leads to a field with a 1? The 3, to `fewest[3]`. And from there, which one leads to a field with a 0? The 3 again. So 3 + 3.

You did not have to keep any coins while you filled the table. The numbers themselves are the trail.

### Step 7: The same idea from four sides

People see this idea in different ways. All four pictures are the same thing. Keep the one that you like best.

**A clerk with a notebook.** The clerk is not clever, but never forgets. Whoever asks something that was asked before gets the answer from the notebook. (That was Step 4.)

**A folded tree.** Take the tree of Step 3, and lay equal nodes on top of each other. Its 24 nodes become 7 places, and the coins become one-way roads between them:

```text
from 6:  to 2, 3 or 5        from 3:  to 0 or 2
from 5:  to 1, 2 or 4        from 2:  to 1
from 4:  to 0, 1 or 3        from 1:  to 0
```

You are looking at a map. "The fewest coins for 6" is the shortest way from place 6 to place 0. For 25 cents, there are 87,841 different ways through the map, but only 26 places. Trying everything walks along all the ways. Dynamic programming visits each *place* once.

**A wall.** You lay the bricks row by row. Each brick rests on some that are already there. Nobody begins at the top. (Step 5.)

**A hand-over.** You have to leave in the middle of paying, and a colleague takes over. What do you have to tell them? Not which coins are already on the table. Only this: "5 cents are left." Nothing else matters for what comes next. Such a note is called a **state**. If there are only a few different notes, there are only a few different questions. How to find the right note is the real art, and it is the subject of the [next page](/algorithms/dynamic-programming/finding-the-state/).

### Step 8: What has to be true?

Two things, and no more:

1. **The answer can be put together from answers to smaller questions of the same kind.** Here, it is one coin, plus the best for what is left. Something worse for the rest could never be part of the best for the whole.
2. **There are few different questions.** If no question ever comes back, a notebook is of no use.

"Fewest" is not on this list. Replace "the smallest" by "add up", and the same program counts in how many orders you can pay. Replace it by "is there any", and it tells you whether you can pay at all. You will see that in the second program.

The name does not explain anything, by the way. Richard Bellman chose it around 1950, because it sounded good and nobody could object to it.

### The recipe card

Seven lines describe every dynamic program. If you can fill them in, the code is only typing. You will find this card on every page of the section, always with the same lines.

<div class="recipe" markdown="1">

| Recipe card | The fewest coins |
| --- | --- |
| Question | `fewest(rest)`: the fewest coins that pay exactly `rest` cents |
| Choices | the next coin: 4, 3 or 1, if it fits |
| Rule | 1 + the smallest `fewest(rest - coin)` |
| Stop | `fewest(0) = 0`. If no coin fits, it is infinitely many |
| Order | small amounts before large ones |
| Answer | `fewest(6)` |
| Cost | one question for each amount, one look for each coin: `O(amount × coins)` |

</div>

Why does the stop speak of *infinitely many*? With a 1 in the list, some coin always fits. But with coins of 5 and 3, nobody can pay 2 cents. Then the list of answers is empty, and `min` stops with an error. So tell it what to say in this case: `min(answers, default=inf)`, with `from math import inf` at the top. *Infinitely many* is a good word for "impossible" here, because it loses against every real answer.

## What people get wrong

- **"Dynamic programming means filling in tables."** The table is the last step, and you can leave it out. If you begin with it, you are lost. Begin with the question.
- **"It is the same as recursion."** Recursion is one way to write it down. [Merge sort](/algorithms/searching/merge-sort/) is recursive as well, but it never asks the same thing twice, so there is nothing to remember.
- **"It is for the smallest or the largest of something."** It also counts ways, adds up chances, and says yes or no. Only the joining part changes.
- **"The notebook has to know which coins I have used."** Nothing that has happened before changes what is possible with 5 cents. So it does not belong there.
- **"I begin with 0 in every field."** For "the fewest", impossible must be *infinitely many*. With a 0, the impossible looks wonderful, and every answer built on it is wrong.
- **"I can keep the notebook for the next question."** Only if the coins are the same.

## Try it yourself

{% include viz.html type="dynamic-programming" %}

1. Choose **Ask every time** and run it. How often is the 2 asked for? What happens below it each time?
2. Choose **Write answers down**, with the same amount. Look for the nodes marked "asked before". Nothing grows below them any more.
3. Choose **Fill a table**. Before each step, say the next number yourself.
4. Set the coins to `5, 3` and the amount to 7. How does the table say that something is impossible?

## In code

The three ways side by side, and the walk back. All of them agree.

<details class="check" markdown="1">
<summary>New to some of this Python? The short forms in this section</summary>

| You see | It means |
| --- | --- |
| `min(cost(c) for c in coins if c <= rest)` | the smallest `cost(c)`, for every `c` that fits. The same works with `max`, `sum`, `any` and `all` |
| `min((cost(c), c) for c in coins)` | the smallest of several *pairs*. The first number decides, and its `c` comes along |
| `min(answers, default=inf)` | the smallest, or infinity if there are no answers at all |
| `next(c for c in coins if c <= rest)` | the first `c` that fits |
| `[[0] * 5 for _ in range(3)]` | three rows with five zeros each. Not `[[0] * 5] * 3`: that is *one* row three times, and a change in it shows up in all three |
| `reversed(range(n))` | `n - 1`, `n - 2` and so on, down to 0 |
| `row[i:j]`, `row[i:]`, `row[::-1]` | from place `i` up to place `j - 1`, from place `i` to the end, and the whole row backwards |
| `a, b = b, a + b` | both at once. First the right side is worked out, with the old values |
| `for i, x in enumerate(row)` | every `x` in the row, together with its place `i` |
| `for a, b in zip(row, other)` | the first of both, then the second of both, and so on |
| `lambda x: x * 2` | a small function without a name. It gets `x`, and gives back `x * 2` |
| `def f(n: int) -> int` | a note for the reader: what goes in, and what comes out |
| `assert a == b` | stop with an error if this is not true |
| `x = x * 48271 % 2147483647` | home-made random numbers, so that the tests are the same in all three languages. In your own programs, take `random.randint(1, 9)` |

</details>

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from math import inf


def ask_every_time(coins: list[int], amount: int) -> tuple[float, int]:
    """The fewest coins for the amount, and how many questions that took."""
    questions = 0

    def fewest(rest: int) -> float:
        nonlocal questions
        questions += 1
        if rest == 0:
            return 0
        best = inf  # so far, no way to pay is known
        for coin in coins:
            if coin <= rest:
                best = min(best, 1 + fewest(rest - coin))
        return best

    return fewest(amount), questions


def with_a_notebook(coins: list[int], amount: int) -> tuple[float, int]:
    """The same function. But every answer is written down, and looked up first."""
    notebook: dict[int, float] = {}

    def fewest(rest: int) -> float:
        if rest == 0:
            return 0
        if rest in notebook:
            return notebook[rest]
        best = inf
        for coin in coins:
            if coin <= rest:
                best = min(best, 1 + fewest(rest - coin))
        notebook[rest] = best
        return best

    return fewest(amount), len(notebook)


def with_a_table(coins: list[int], amount: int) -> list[float]:
    """The same answers, smallest amount first. Nobody has to ask any more."""
    fewest = [0] + [inf] * amount
    for rest in range(1, amount + 1):
        for coin in coins:
            if coin <= rest:
                fewest[rest] = min(fewest[rest], 1 + fewest[rest - coin])
    return fewest


def which_coins(coins: list[int], fewest: list[float]) -> list[int]:
    """Walk back: which coin leads to an amount that needs exactly one coin fewer?"""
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
    print("fewest coins for 0 to 6:", *with_a_table(coins, 6))
    print("the coins for 6:", *which_coins(coins, with_a_table(coins, 6)))
    for amount in (6, 25):
        slow, questions = ask_every_time(coins, amount)
        quick, written = with_a_notebook(coins, amount)
        assert slow == quick == with_a_table(coins, amount)[amount]
        print(f"{amount} cents: {slow} coins, {questions} questions, {written} answers written down")
    print("100 cents:", with_a_table(coins, 100)[100], "coins")
    print("7 cents with 5 and 3:", *(which_coins([5, 3], with_a_table([5, 3], 7)) or ["impossible"]))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const IMPOSSIBLE: u32 = u32::MAX / 2; // large, but adding 1 to it is still safe

/// The fewest coins for the amount. Also counts how many questions that takes.
fn ask_every_time(coins: &[usize], rest: usize, questions: &mut u32) -> u32 {
    *questions += 1;
    if rest == 0 {
        return 0;
    }
    let mut best = IMPOSSIBLE; // so far, no way to pay is known
    for &coin in coins {
        if coin <= rest {
            best = best.min(1 + ask_every_time(coins, rest - coin, questions));
        }
    }
    best
}

/// The same function. But every answer is written down, and looked up first.
fn with_a_notebook(coins: &[usize], rest: usize, notebook: &mut Vec<Option<u32>>) -> u32 {
    if rest == 0 {
        return 0;
    }
    if let Some(answer) = notebook[rest] {
        return answer;
    }
    let mut best = IMPOSSIBLE;
    for &coin in coins {
        if coin <= rest {
            best = best.min(1 + with_a_notebook(coins, rest - coin, notebook));
        }
    }
    notebook[rest] = Some(best);
    best
}

/// The same answers, smallest amount first. Nobody has to ask any more.
fn with_a_table(coins: &[usize], amount: usize) -> Vec<u32> {
    let mut fewest = vec![IMPOSSIBLE; amount + 1];
    fewest[0] = 0;
    for rest in 1..=amount {
        for &coin in coins {
            if coin <= rest {
                fewest[rest] = fewest[rest].min(1 + fewest[rest - coin]);
            }
        }
    }
    fewest
}

/// Walk back: which coin leads to an amount that needs exactly one coin fewer?
fn which_coins(coins: &[usize], fewest: &[u32]) -> Vec<usize> {
    let (mut rest, mut used) = (fewest.len() - 1, vec![]);
    if fewest[rest] >= IMPOSSIBLE {
        return used;
    }
    while rest > 0 {
        let leads_on = |&&c: &&usize| c <= rest && fewest[rest - c] == fewest[rest] - 1;
        let coin = *coins.iter().find(leads_on).unwrap();
        used.push(coin);
        rest -= coin;
    }
    used
}

fn show<T: ToString>(items: &[T]) -> String {
    let words: Vec<String> = items.iter().map(T::to_string).collect();
    words.join(" ")
}

fn main() {
    let coins = [4, 3, 1];
    let six = with_a_table(&coins, 6);
    println!("fewest coins for 0 to 6: {}", show(&six));
    println!("the coins for 6: {}", show(&which_coins(&coins, &six)));
    for amount in [6, 25] {
        let (mut questions, mut notebook) = (0, vec![None; amount + 1]);
        let slow = ask_every_time(&coins, amount, &mut questions);
        assert_eq!(slow, with_a_notebook(&coins, amount, &mut notebook));
        assert_eq!(slow, with_a_table(&coins, amount)[amount]);
        let written = notebook.iter().flatten().count();
        println!(
            "{amount} cents: {slow} coins, {questions} questions, {written} answers written down"
        );
    }
    println!("100 cents: {} coins", with_a_table(&coins, 100)[100]);
    let seven = which_coins(&[5, 3], &with_a_table(&[5, 3], 7));
    let text = if seven.is_empty() {
        "impossible".into()
    } else {
        show(&seven)
    };
    println!("7 cents with 5 and 3: {text}");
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

// askEveryTime returns the fewest coins for the amount, and how many questions that took.
func askEveryTime(coins []int, amount int) (int, int) {
	questions := 0
	var fewest func(rest int) int
	fewest = func(rest int) int {
		questions++
		if rest == 0 {
			return 0
		}
		best := impossible // so far, no way to pay is known
		for _, coin := range coins {
			if coin <= rest {
				best = min(best, 1+fewest(rest-coin))
			}
		}
		return best
	}
	return fewest(amount), questions
}

// withANotebook is the same function. But every answer is written down, and looked up first.
func withANotebook(coins []int, amount int) (int, int) {
	notebook := map[int]int{}
	var fewest func(rest int) int
	fewest = func(rest int) int {
		if rest == 0 {
			return 0
		}
		if answer, ok := notebook[rest]; ok {
			return answer
		}
		best := impossible
		for _, coin := range coins {
			if coin <= rest {
				best = min(best, 1+fewest(rest-coin))
			}
		}
		notebook[rest] = best
		return best
	}
	return fewest(amount), len(notebook)
}

// withATable gives the same answers, smallest amount first. Nobody has to ask any more.
func withATable(coins []int, amount int) []int {
	fewest := make([]int, amount+1)
	for rest := 1; rest <= amount; rest++ {
		fewest[rest] = impossible
		for _, coin := range coins {
			if coin <= rest {
				fewest[rest] = min(fewest[rest], 1+fewest[rest-coin])
			}
		}
	}
	return fewest
}

// whichCoins walks back: which coin leads to an amount that needs exactly one coin fewer?
func whichCoins(coins, fewest []int) (used []int) {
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
	six := withATable(coins, 6)
	fmt.Println("fewest coins for 0 to 6:", show(six))
	fmt.Println("the coins for 6:", show(whichCoins(coins, six)))
	for _, amount := range []int{6, 25} {
		slow, questions := askEveryTime(coins, amount)
		quick, written := withANotebook(coins, amount)
		if slow != quick || slow != withATable(coins, amount)[amount] {
			panic("they disagree")
		}
		fmt.Printf("%d cents: %d coins, %d questions, %d answers written down\n", amount, slow, questions, written)
	}
	fmt.Println("100 cents:", withATable(coins, 100)[100], "coins")
	if used := whichCoins([]int{5, 3}, withATable([]int{5, 3}, 7)); used == nil {
		fmt.Println("7 cents with 5 and 3: impossible")
	}
}
```

</div>
</div>

```text
fewest coins for 0 to 6: 0 1 2 1 1 2 2
the coins for 6: 3 3
6 cents: 2 coins, 24 questions, 6 answers written down
25 cents: 7 coins, 229970 questions, 25 answers written down
100 cents: 25 coins
7 cents with 5 and 3: impossible
```

For one euro, only the table is asked. The forgetful version would still be running in 34,000 years.

## Put it to work

### One skeleton, three questions

What is the fewest number of coins? In how many orders can they be put down? Can the amount be paid at all? These are three problems with **one** recipe card. The choices, the order and the notes are the same. Only two small parts differ: the answer for 0, and what makes one answer out of several.

| Question | Answer for 0 | Join the answers with |
| --- | --- | --- |
| The fewest coins | 0 | 1 + the smallest |
| In how many orders? | 1: there is one way to do nothing | the sum |
| Is it possible? | yes | is any of them a yes? |

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections.abc import Callable
from functools import cache
from math import inf


def ask(coins: list[int], amount: int, stop, combine: Callable):
    """Recursive. `stop` is the answer for 0, `combine` makes one answer out of several."""

    @cache
    def answer(rest: int):
        if rest == 0:
            return stop
        return combine([answer(rest - coin) for coin in coins if coin <= rest])

    return answer(amount)


def fill(coins: list[int], amount: int, stop, combine: Callable):
    """Iterative. The same two parts, and a loop instead of the questions."""
    answer = [stop]
    for rest in range(1, amount + 1):
        answer.append(combine([answer[rest - coin] for coin in coins if coin <= rest]))
    return answer[amount]


if __name__ == "__main__":
    fewest = (0, lambda answers: 1 + min(answers, default=inf))
    ways = (1, sum)
    possible = (True, any)
    for coins, amount in (([4, 3, 1], 6), ([5, 3], 7), ([5, 3], 8)):
        results = []
        for stop, combine in (fewest, ways, possible):
            results.append(fill(coins, amount, stop, combine))
            assert results[-1] == ask(coins, amount, stop, combine)
        few, many, can = results
        print(f"{amount} from {coins}:", f"fewest {few}, orders {many}" if can else "impossible")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const IMPOSSIBLE: u64 = u64::MAX / 2;

/// Recursive. `stop` is the answer for 0, `combine` makes one answer out of several.
fn ask<T: Copy>(
    coins: &[usize],
    rest: usize,
    stop: T,
    combine: fn(&[T]) -> T,
    known: &mut Vec<Option<T>>,
) -> T {
    if rest == 0 {
        return stop;
    }
    if let Some(answer) = known[rest] {
        return answer;
    }
    let mut answers = vec![];
    for &coin in coins {
        if coin <= rest {
            answers.push(ask(coins, rest - coin, stop, combine, known));
        }
    }
    let answer = combine(&answers);
    known[rest] = Some(answer);
    answer
}

/// Iterative. The same two parts, and a loop instead of the questions.
fn fill<T: Copy>(coins: &[usize], amount: usize, stop: T, combine: fn(&[T]) -> T) -> T {
    let mut answer = vec![stop];
    for rest in 1..=amount {
        let fitting = coins.iter().filter(|&&coin| coin <= rest);
        let answers: Vec<T> = fitting.map(|coin| answer[rest - coin]).collect();
        answer.push(combine(&answers));
    }
    answer[amount]
}

/// Solve it both ways, and insist that they agree.
fn both<T: Copy + PartialEq>(coins: &[usize], amount: usize, stop: T, combine: fn(&[T]) -> T) -> T {
    let answer = fill(coins, amount, stop, combine);
    let known = &mut vec![None; amount + 1];
    assert!(answer == ask(coins, amount, stop, combine, known));
    answer
}

fn main() {
    let examples: [(&[usize], usize); 3] = [(&[4, 3, 1], 6), (&[5, 3], 7), (&[5, 3], 8)];
    for (coins, amount) in examples {
        let few = both(coins, amount, 0, |a: &[u64]| {
            1 + a.iter().copied().min().unwrap_or(IMPOSSIBLE)
        });
        let many = both(coins, amount, 1, |a: &[u64]| a.iter().sum());
        let can = both(coins, amount, true, |a: &[bool]| a.contains(&true));
        if can {
            println!("{amount} from {coins:?}: fewest {few}, orders {many}");
        } else {
            println!("{amount} from {coins:?}: impossible");
        }
    }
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

// ask is recursive. stop is the answer for 0, combine makes one answer out of several.
func ask[T any](coins []int, amount int, stop T, combine func([]T) T) T {
	known := map[int]T{0: stop}
	var answer func(rest int) T
	answer = func(rest int) T {
		if a, ok := known[rest]; ok {
			return a
		}
		var answers []T
		for _, coin := range coins {
			if coin <= rest {
				answers = append(answers, answer(rest-coin))
			}
		}
		known[rest] = combine(answers)
		return known[rest]
	}
	return answer(amount)
}

// fill is iterative. The same two parts, and a loop instead of the questions.
func fill[T any](coins []int, amount int, stop T, combine func([]T) T) T {
	answer := []T{stop}
	for rest := 1; rest <= amount; rest++ {
		var answers []T
		for _, coin := range coins {
			if coin <= rest {
				answers = append(answers, answer[rest-coin])
			}
		}
		answer = append(answer, combine(answers))
	}
	return answer[amount]
}

// both solves it both ways, and insists that they agree.
func both[T comparable](coins []int, amount int, stop T, combine func([]T) T) T {
	answer := fill(coins, amount, stop, combine)
	if answer != ask(coins, amount, stop, combine) {
		panic("they disagree")
	}
	return answer
}

func fewest(answers []int) int {
	best := math.MaxInt32
	for _, a := range answers {
		best = min(best, a+1)
	}
	return best
}

func sum(answers []int) (total int) {
	for _, a := range answers {
		total += a
	}
	return total
}

func anyTrue(answers []bool) bool { return slices.Contains(answers, true) }

func main() {
	examples := []struct {
		coins  []int
		amount int
	}{{[]int{4, 3, 1}, 6}, {[]int{5, 3}, 7}, {[]int{5, 3}, 8}}
	for _, e := range examples {
		few := both(e.coins, e.amount, 0, fewest)
		many := both(e.coins, e.amount, 1, sum)
		list := strings.ReplaceAll(fmt.Sprint(e.coins), " ", ", ")
		if both(e.coins, e.amount, true, anyTrue) {
			fmt.Printf("%d from %s: fewest %d, orders %d\n", e.amount, list, few, many)
		} else {
			fmt.Printf("%d from %s: impossible\n", e.amount, list)
		}
	}
}
```

{% endraw %}

</div>
</div>

```text
6 from [4, 3, 1]: fewest 2, orders 9
7 from [5, 3]: impossible
8 from [5, 3]: fewest 2, orders 2
```

4 + 1 + 1 and 1 + 4 + 1 count as two different orders here. To count them as one, you need another trick, which comes with the [knapsacks](/algorithms/dynamic-programming/knapsack/).

## How to recognise it

- **You can describe a solution as one decision after the other**, and after each decision, a smaller problem of the *same kind* is left.
- **Different ways lead to the same rest.** 4 + 1 and 1 + 4 both leave 1 cent of 6. This is what makes a notebook worth it.
- **The words** "the fewest", "the most", "the cheapest", "in how many ways", "is it possible".
- **The quick test:** write the function that tries everything, for a tiny example, and draw who asks whom. The same node twice? Then it is dynamic programming.

It is something else if there is nothing to decide, if one choice is always safe (then it is [greedy](/algorithms/greedy/), which is faster), or if no situation ever comes back (then it is [backtracking](/algorithms/techniques/backtracking/)).

## Check yourself

<details class="check">
<summary>The table so far is 0 1 2 1 1 2 2. What comes next, for 7 cents?</summary>
<p>Look 4, 3 and 1 places back: at 3, 4 and 6 cents, with 1, 1 and 2 coins. The smallest is 1, so 7 cents need 2 coins: 4 + 3.</p>
</details>

<details class="check">
<summary>The notebook has only 25 entries for 25 cents, but there are 26 different questions. Which one is missing?</summary>
<p>The question for 0. It is answered directly, without looking anything up, so nobody writes it down.</p>
</details>

<details class="check">
<summary>How much work is it to pay 1,000 cents with 6 kinds of coins?</summary>
<p>1,000 questions with at most 6 looks each: 6,000 small steps. Always multiply the number of different questions by the work for each.</p>
</details>

<details class="check">
<summary>You fill the table from the largest amount down to the smallest. What goes wrong?</summary>
<p>Each field looks at smaller amounts, and none of them is ready. You would join numbers that are not answers yet. The order of the loop follows from what a field looks at.</p>
</details>

<details class="check">
<summary>Why is the number of orders for 0 cents equal to 1, and not 0?</summary>
<p>If 4 cents are left and you put down a 4, you are done, and that is one complete way. With a 0 there, there would be nothing to add up, and the whole table would stay 0.</p>
</details>

## Practice

Fill in the recipe card first, all seven lines, and only then write the code. Do it once with a notebook and once with a table.

1. **Stairs.** You climb 10 steps and take one or two at a time. In how many ways? (89)
2. **Stairs with a toll.** Each step has a toll, which you pay when you leave it. You go up one or two steps at a time and may begin on step 0 or 1. What is the cheapest way past the end of 1, 100, 1, 1, 1, 100, 1, 1, 100, 1? (6)
3. **Square numbers.** With how few square numbers can you make 12? And 13? (4 + 4 + 4 is 3, and 9 + 4 is 2)
4. **The largest gap.** Which is the largest amount that you *cannot* pay with coins of 5 and 7? (23)
5. **Cut the rod.** A rod of length 8 may be cut into pieces. Lengths 1 to 8 sell for 1, 5, 8, 9, 10, 17, 17 and 20. How much can you get? (22)
6. **As many coins as possible.** Pay exactly 10 cents with coins of 4 and 3, and use as *many* as you can. Then try 5 cents. (3, and impossible)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The first move is one step or two. Add up both answers.</p>
<p><strong>2.</strong> Let the question be: how cheaply can I stand on step <code>i</code>?</p>
<p><strong>3.</strong> These are coins again, with the values 1, 4, 9, 16 and so on.</p>
<p><strong>4.</strong> Ask “is it possible?” for every amount up to 35. From 5 · 7 on, everything works.</p>
<p><strong>5.</strong> Decide about the first piece only. What is left is a shorter rod.</p>
<p><strong>6.</strong> Impossible has to lose against everything. What number does that, if the largest wins?</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from functools import cache
from math import inf


@cache
def stairs(n: int) -> int:  # 1. ways(n) = ways(n - 1) + ways(n - 2)
    return 1 if n <= 1 else stairs(n - 1) + stairs(n - 2)


def cheapest_climb(toll: list[int]) -> int:  # 2. cost[i]: cheapest way to stand on step i
    cost = [0, 0]
    for i in range(2, len(toll) + 1):
        cost.append(min(cost[i - 1] + toll[i - 1], cost[i - 2] + toll[i - 2]))
    return cost[-1]


@cache
def squares(n: int) -> int:  # 3. the coins are 1, 4, 9, 16, ...
    return min((1 + squares(n - r * r) for r in range(1, int(n**0.5) + 1)), default=0)


def largest_impossible(a: int, b: int) -> int:  # 4. can[x]: any instead of min
    can = [True]
    for x in range(1, a * b):
        can.append(any(x >= c and can[x - c] for c in (a, b)))
    return max(x for x in range(a * b) if not can[x])


def cut(prices: list[int], length: int) -> int:  # 5. most[n]: first piece, then the rest
    most = [0]
    for n in range(1, length + 1):
        most.append(max(prices[p - 1] + most[n - p] for p in range(1, min(n, len(prices)) + 1)))
    return most[length]


@cache
def most_coins(rest: int, coins: tuple[int, ...]) -> float:  # 6. impossible is now -inf
    if rest == 0:
        return 0
    return max((1 + most_coins(rest - c, coins) for c in coins if c <= rest), default=-inf)


if __name__ == "__main__":
    print(stairs(10), cheapest_climb([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]), squares(12), squares(13))
    # 89 6 3 2
    print(largest_impossible(5, 7), cut([1, 5, 8, 9, 10, 17, 17, 20], 8))  # 23 22
    print(most_coins(10, (4, 3)), most_coins(5, (4, 3)))  # 3 -inf
```

</details>
