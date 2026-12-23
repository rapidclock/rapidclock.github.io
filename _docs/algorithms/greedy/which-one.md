---
title: Greedy, DP or Neither?
kind: technique
description: Two problems that differ in a single word, and for one of them the simple rule is always right, while for the other it is wrong two times out of three. Here are the questions that tell them apart, in the order in which you should ask them.
level: Advanced
time: 50 min
prereqs:
  - /algorithms/dynamic-programming/workshop/
  - /algorithms/greedy/find-and-break/
next:
  - /algorithms/greedy/the-whole-path/
---

## The problem

Here are five pairs of twins. In each pair, the two problems have almost the same text. Next to them, you see how often the obvious greedy rule was wrong on 500 random examples.

| The problem | First twin | | Second twin | |
| --- | --- | --- | --- | --- |
| Meetings, only one at a time | each counts the same | **0** | each brings a different sum | **336** |
| Fill a bag | all things weigh 3 kg | **0** | they weigh different amounts | **116** |
| The fewest coins | 1, 2, 5, 10 | **0** | 1, 3, 4, 10 | **50** |
| Cross a river on stones, up to 3 at a time | each stone costs 1 | **0** | each has its own price | **323** |
| Buy and sell a share, as often as you like | no fee | **0** | a fee for each sale | **284** |

A single word changes everything. "Maximum", "fewest", "best": those words stand in both twins, so they cannot help you.

What can?

## Building the idea

### Step 1: Three questions, in this order

1. **What do I decide first, and what is left?**
2. **How many different rests can there be?**
3. **Is one choice always safe?**

```text
What do I decide first? ───── nothing ──────────►  NEITHER: search, sort, count
        │
        ▼
What is left? The same question, only smaller? ─── no ───►  NEITHER: see Step 6
        │
       yes
        ▼
How many different rests? ─── far too many ───┐
        │                                     │
       few                                    │
        ▼                                     ▼
DP is right. Fast enough? ──── no ───►  Is one choice always safe? ── no ──►  NEITHER
        │                                     │
       yes                                   yes
        ▼                                     ▼
      done                                 GREEDY
```

Perhaps you are surprised that greedy comes **last**. It is the shorter program, after all. But dynamic programming is the safety net. It tries everything, so it needs no proof. And when you have it, you also have the *judge* that you need to test a greedy rule.

And if a simple rule jumps at you first? Then begin with the rule, and go straight to Step 3. That is no mistake. If it survives, you look for the reason. If it breaks, the broken example leads you to the table. How that works is the subject of the [next page](/algorithms/greedy/the-whole-path/).

### Step 2: Go through it once

Take the stones. In front of you are the stones 1 to 9, and you can jump 1, 2 or 3 ahead. Each stone has a price. How do you get to the last one as cheaply as possible?

- **What do I decide first?** How far the first jump goes. Three choices.
- **What is left?** The same problem from the stone on which I am standing. A colleague only needs to know *which stone*. How I got there does not matter.
- **How many different rests?** One for each stone. That is almost nothing.

So dynamic programming is right, and it needs three small steps for each stone. For a river with a million stones, that takes a second. **Done.** You do not need the third question at all.

Ask it all the same, to see how it goes.

- **Is one choice always safe?** "As far as possible" looks good.

### Step 3: Change a number

Now a test that takes one minute. **Take what the rule chooses first, and make it as bad as the text allows. Take what it blocks, and make that as good as the text allows.**

- *Each stone has its own price.* Then the third stone may cost 100. The rule jumps right onto it. **Broken.**
- *Each stone costs 1.* Then you cannot change anything. The text does not allow it. That is a good sign, and now it is worth looking for a [proof](/algorithms/greedy/proving/).

With the meetings, it is the same. If each one has a price, the one that ends first may be worth 1 euro, and the one that it blocks 100. If all are worth the same, there is nothing to change.

### Step 4: Greedy lives on sameness

Look at the table of the twins again, at the first ones only. All count the same. All weigh the same. All cost the same. No fee. (Only the coins are different. There, the numbers happen to fit together.)

Greedy is right when there is **only one thing that matters**. Then "better" is clear without calculating. As soon as a *second* number appears, there is a more and a less, and somebody has to weigh one against the other. That is what the table does.

| What is changed | Why the rule breaks |
| --- | --- |
| Meetings get a price | a single expensive one can be worth more than three cheap ones |
| Things get a weight | the best one leaves a gap that nothing fits into |
| The coins 3 and 4 | the 4 blocks 3 + 3 |
| Stones get a price | far is no longer the same as cheap |
| Every sale costs a fee | two small rises may be better as one large one |

There are exceptions. With [orders](/algorithms/greedy/the-right-order/), two numbers could be turned into one, the euros per hour. If you can do that, and *prove* it, greedy is alive again.

### Step 5: Often it is both

The two are not enemies. Many good solutions use one for one half of the problem, and the other one for the other half.

- **Greedy for the order, a table for the choice.** Meetings with prices: first sort by the end, then decide for each one, with it or without it. Without the sorted order, the note would be a whole set.
- **Guess the answer, and check it greedily.** The [reading plan](/algorithms/dynamic-programming/workshop/) with the longest day: guess 15 hours, fill up each day, and count.
- **A table for small pieces, greedy for the large rest.** With the coins 1, 3, 4 and 10, somebody who has to pay a million cents takes 10s first. Only for the last bit do you need the table.

### Step 6: When it is neither

There are four typical cases. Each one has its own sign.

| The sign | An example | What helps |
| --- | --- | --- |
| **There is nothing to decide.** The order does the work | in a sorted list, two numbers that add up to 100 | [two pointers](/algorithms/lists/two-pointers/), [a window](/algorithms/lists/sliding-window/), [binary search](/algorithms/searching/binary-search/) |
| **You can check a guess**, and everything above it works, too | which speed is just enough? | binary search on the answer |
| **You can go back.** The rest does not get smaller | the fewest moves of a knight | [breadth-first search](/algorithms/graph/traversals-bfs-dfs/) |
| **Everybody gets a partner** | people and tasks | matching, see the next step |

And if none of them fits, and every note needs *everything* that has happened so far, it may be one of the hard ones. If it is small, try [everything](/algorithms/techniques/backtracking/). If it is large, look for a rule that is [good enough](/algorithms/greedy/good-enough/).

### Step 7: "Could you move over?"

Five people, five tasks, and everybody writes down what they can do.

```text
Ada   cook, sing            greedy:  Ada cooks, Bo drives, nothing is left for Cy
Bo    cook, drive
Cy    drive, cook
Di    sing, paint, drive
Ed    paint, sew, cook
```

**Greedy?** Whoever has the fewest wishes may choose first, and takes the first free task. Four people get one, and Cy gets nothing.

**A table?** Go from person to person. What does the next one have to know? *Which* tasks are taken. That is a whole set. The program counts the notes: 232 for 6 people, 2,573 for 9, and 21,006 for 12. With 200 people, there is no hope.

**The way out:** take decisions back, but in a clever way. Cy would like to drive. Bo drives. *Bo, could you move over?* Bo could cook. But Ada cooks. *Ada, could you move over?* Ada can sing, and nobody has that yet. So Ada sings, Bo cooks, and Cy drives.

Such a chain of questions is called an *augmenting path*, and the method is called **matching**. It is neither greedy nor dynamic programming. And you will find out that you need it only if you *notice* that the other two do not fit.

### Step 8: Seen from another side

**What do you know after the first choice?** That is the whole difference, in one table.

| After the first choice, you know | So you keep | It is |
| --- | --- | --- |
| that it was right | one plan | greedy |
| that the worst one can be thrown out later | one plan and a heap | [greedy with regret](/algorithms/greedy/heaps-and-regret/) |
| not whether it was right. But the rest fits on a small note | the best for every note | dynamic programming |
| nothing | everything | [trying all](/algorithms/techniques/backtracking/) |

The more you know, the less you have to remember. That is why greedy is so fast. And it is why you have to pay for it with a proof.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | For every problem |
| --- | --- |
| 1. Play | solve three tiny examples by hand |
| 2. Decide | what is the first decision, and what is left? If there is no decision: search, sort or count |
| 3. Count | how many different rests are there, times choices? If you can afford it, write it, and you are done |
| 4. Suspect | is there only one thing that matters? Change a number. Does the rule survive? |
| 5. Hunt | the rule against the judge, on all small inputs. If it breaks, keep the example: it shows you what belongs on the note |
| 6. Say why | forced, swap, always ahead, or a ceiling |
| 7. Otherwise | guess and check, steps back and forth, partners. Or: small, then try everything. Large, then good enough |

</div>

## What people get wrong

- **"It says *maximum*, so it is dynamic programming."** Both twins say it.
- **"My rule was right on the three examples in the text."** With the coins 1, 3, 4 and 10, the wrong rule is right in 9 of 10 cases. Three examples prove nothing.
- **"DP is always right, so I will always take it."** It is right, but the note may be a whole set. And sometimes the simple rule is a thousand times faster.
- **"Greedy is for beginners."** To write it, perhaps. To *know that it is right* is the hardest part of these two sections.
- **"I have to know at once which one it is."** Nobody does. Experts, too, begin with the small examples and the question about what is left. They are only quicker at it.

## Try it yourself

{% include viz.html type="which-technique" %}

1. Go through all twelve problems. Say your reason *before* you press a button. A right answer with a wrong reason does not count. (On the [next page](/algorithms/greedy/the-whole-path/), the reasons are what you choose from.)
2. For each greedy problem: what is swapped for what?
3. For each one with dynamic programming: what is on the note?
4. For each "neither": which of the three questions failed?

## In code

The five pairs of twins. Every function returns two numbers, what greedy gets, and what is best.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import math

LIMIT, FEE = 10, 3


def meetings(some: list[tuple[int, int, int]]) -> tuple[int, int]:  # start, end, euros
    some = sorted(some, key=lambda m: m[1])
    greedy = free_from = 0
    best = [0]  # best[i]: with the first i meetings only
    for start, end, euros in some:
        if start >= free_from:
            greedy, free_from = greedy + euros, end
        before = sum(e <= start for _, e, _ in some)
        best.append(max(best[-1], best[before] + euros))
    return greedy, best[-1]


def bag(things: list[tuple[int, int]]) -> tuple[int, int]:  # kilos, euros
    greedy, room = 0, LIMIT
    best = [0] * (LIMIT + 1)  # best[r]: with room for r kilos
    for kilos, euros in sorted(things, key=lambda t: (-t[1] / t[0], t[0])):
        if kilos <= room:
            greedy, room = greedy + euros, room - kilos
        for r in range(LIMIT, kilos - 1, -1):
            best[r] = max(best[r], best[r - kilos] + euros)
    return greedy, best[LIMIT]


def coins(kinds: list[int], amount: int) -> tuple[int, int]:
    fewest = [0]
    for a in range(1, amount + 1):
        fewest.append(1 + min(fewest[a - coin] for coin in kinds if coin <= a))
    greedy, rest = 0, amount
    for coin in reversed(kinds):
        greedy, rest = greedy + rest // coin, rest % coin
    return greedy, fewest[amount]


def stones(costs: list[int]) -> tuple[int, int]:
    """Jump 1, 2 or 3 stones ahead, to the last one. Greedy always jumps as far as it can."""
    last = len(costs) - 1
    best = [0] + [math.inf] * last
    for i in range(1, last + 1):
        best[i] = costs[i] + min(best[max(0, i - 3):i])
    at = greedy = 0
    while at < last:
        at = min(at + 3, last)
        greedy += costs[at]
    return greedy, best[last]


def trading(prices: list[int], fee: int) -> tuple[int, int]:
    """Greedy takes each rise from one day to the next, if it is larger than the fee."""
    greedy = sum(max(0, b - a - fee) for a, b in zip(prices, prices[1:]))
    without, holding = 0, -prices[0]
    for price in prices[1:]:
        without, holding = max(without, holding + price - fee), max(holding, without - price)
    return greedy, without


if __name__ == "__main__":
    x = 1

    def roll(low: int, high: int) -> int:
        global x
        # home-made random numbers, the same in all three languages
        x = x * 48271 % 2147483647
        return low + x // 1000 % (high - low + 1)

    names = [
        "meetings: each worth 1 / worth different sums",
        "a bag: all things 3 kg / of different weight",
        "coins: 1 2 5 10 / 1 3 4 10",
        "stones: each costs 1 / different costs",
        "trading: no fee / a fee for each sale",
    ]
    wrong = [[0, 0] for _ in names]
    for _ in range(500):
        for twin in (0, 1):
            days = [(start, start + roll(1, 6), roll(1, 9) if twin else 1) for start in (roll(0, 15) for _ in range(7))]
            things = [(roll(1, 6) if twin else 3, roll(1, 20)) for _ in range(6)]
            prices = [roll(1, 9) for _ in range(8)]
            results = [
                meetings(days),
                bag(things),
                coins([1, 3, 4, 10] if twin else [1, 2, 5, 10], roll(1, 60)),
                stones([roll(1, 9) if twin else 1 for _ in range(9)]),
                trading(prices, FEE if twin else 0),
            ]
            for row, (greedy, best) in zip(wrong, results):
                row[twin] += greedy != best
    for name, (left, right) in zip(names, wrong):
        print(f"{name}: greedy wrong {left} / {right} times of 500")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const LIMIT: usize = 10;
const FEE: i32 = 3;
type Results = (i32, i32); // of the greedy rule, and of the table

/// Meetings: start, end, euros.
fn meetings(mut some: Vec<(i32, i32, i32)>) -> Results {
    some.sort_by_key(|m| m.1);
    let (mut greedy, mut free_from) = (0, 0);
    let mut best = vec![0]; // best[i]: with the first i meetings only
    for (i, &(start, end, euros)) in some.iter().enumerate() {
        if start >= free_from {
            greedy += euros;
            free_from = end;
        }
        let before = some.iter().filter(|m| m.1 <= start).count();
        best.push(best[i].max(best[before] + euros));
    }
    (greedy, best[some.len()])
}

/// Things: kilos, euros.
fn bag(mut things: Vec<(usize, i32)>) -> Results {
    // most euros per kilo first, compared without a division
    things.sort_by(|a, b| {
        (b.1 * a.0 as i32)
            .cmp(&(a.1 * b.0 as i32))
            .then(a.0.cmp(&b.0))
    });
    let (mut greedy, mut room) = (0, LIMIT);
    let mut best = [0; LIMIT + 1]; // best[r]: with room for r kilos
    for (kilos, euros) in things {
        if kilos <= room {
            greedy += euros;
            room -= kilos;
        }
        for r in (kilos..=LIMIT).rev() {
            best[r] = best[r].max(best[r - kilos] + euros);
        }
    }
    (greedy, best[LIMIT])
}

fn coins(kinds: &[usize], amount: usize) -> Results {
    let mut fewest = vec![0];
    for a in 1..=amount {
        let fitting = kinds.iter().filter(|&&coin| coin <= a);
        fewest.push(1 + fitting.map(|coin| fewest[a - coin]).min().unwrap());
    }
    let (mut greedy, mut rest) = (0, amount);
    for coin in kinds.iter().rev() {
        greedy += (rest / coin) as i32;
        rest %= coin;
    }
    (greedy, fewest[amount])
}

/// Jump 1, 2 or 3 stones ahead, to the last one. Greedy always jumps as far as it can.
fn stones(costs: &[i32]) -> Results {
    let last = costs.len() - 1;
    let mut best = vec![0];
    for i in 1..=last {
        best.push(costs[i] + best[i.saturating_sub(3)..].iter().min().unwrap());
    }
    let (mut at, mut greedy) = (0, 0);
    while at < last {
        at = (at + 3).min(last);
        greedy += costs[at];
    }
    (greedy, best[last])
}

/// Greedy takes each rise from one day to the next, if it is larger than the fee.
fn trading(prices: &[i32], fee: i32) -> Results {
    let greedy = prices
        .windows(2)
        .map(|pair| (pair[1] - pair[0] - fee).max(0))
        .sum();
    let (mut without, mut holding) = (0, -prices[0]);
    for price in &prices[1..] {
        (without, holding) = (
            without.max(holding + price - fee),
            holding.max(without - price),
        );
    }
    (greedy, without)
}

fn main() {
    let mut x = 1i64;
    let mut roll = |low: i32, high: i32| {
        // home-made random numbers, the same in all three languages
        x = x * 48271 % 2147483647;
        low + (x / 1000 % (high - low + 1) as i64) as i32
    };
    let names = [
        "meetings: each worth 1 / worth different sums",
        "a bag: all things 3 kg / of different weight",
        "coins: 1 2 5 10 / 1 3 4 10",
        "stones: each costs 1 / different costs",
        "trading: no fee / a fee for each sale",
    ];
    let mut wrong = [[0; 2]; 5];
    for _ in 0..500 {
        for twin in [0, 1] {
            let changed = twin == 1;
            let (mut days, mut things) = (vec![], vec![]);
            for _ in 0..7 {
                let start = roll(0, 15);
                days.push((
                    start,
                    start + roll(1, 6),
                    if changed { roll(1, 9) } else { 1 },
                ));
            }
            for _ in 0..6 {
                things.push((if changed { roll(1, 6) as usize } else { 3 }, roll(1, 20)));
            }
            let prices: Vec<i32> = (0..8).map(|_| roll(1, 9)).collect();
            let kinds = if changed {
                [1, 3, 4, 10]
            } else {
                [1, 2, 5, 10]
            };
            let amount = roll(1, 60) as usize;
            let costs: Vec<i32> = (0..9)
                .map(|_| if changed { roll(1, 9) } else { 1 })
                .collect();
            let results = [
                meetings(days),
                bag(things),
                coins(&kinds, amount),
                stones(&costs),
                trading(&prices, if changed { FEE } else { 0 }),
            ];
            for (row, (greedy, best)) in wrong.iter_mut().zip(results) {
                row[twin] += (greedy != best) as u32;
            }
        }
    }
    for (name, [left, right]) in names.iter().zip(wrong) {
        println!("{name}: greedy wrong {left} / {right} times of 500");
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
)

const (
	limit = 10
	fee   = 3
)

type meeting struct{ start, end, euros int }

// Each function returns the result of the greedy rule, and of the table.
func meetings(some []meeting) (greedy, best int) {
	slices.SortStableFunc(some, func(a, b meeting) int { return a.end - b.end })
	freeFrom := 0
	table := []int{0} // table[i]: with the first i meetings only
	for i, m := range some {
		if m.start >= freeFrom {
			greedy, freeFrom = greedy+m.euros, m.end
		}
		before := 0
		for before < len(some) && some[before].end <= m.start {
			before++
		}
		table = append(table, max(table[i], table[before]+m.euros))
	}
	return greedy, table[len(some)]
}

type thing struct{ kilos, euros int }

func bag(things []thing) (greedy, best int) {
	slices.SortStableFunc(things, func(a, b thing) int { // most euros per kilo first
		return cmp.Or(b.euros*a.kilos-a.euros*b.kilos, a.kilos-b.kilos)
	})
	room := limit
	var table [limit + 1]int // table[r]: with room for r kilos
	for _, t := range things {
		if t.kilos <= room {
			greedy, room = greedy+t.euros, room-t.kilos
		}
		for r := limit; r >= t.kilos; r-- {
			table[r] = max(table[r], table[r-t.kilos]+t.euros)
		}
	}
	return greedy, table[limit]
}

func coins(kinds []int, amount int) (greedy, best int) {
	fewest := make([]int, amount+1)
	for a := 1; a <= amount; a++ {
		fewest[a] = a // kind 1 is always there
		for _, coin := range kinds {
			if coin <= a {
				fewest[a] = min(fewest[a], 1+fewest[a-coin])
			}
		}
	}
	rest := amount
	for _, coin := range slices.Backward(kinds) {
		greedy, rest = greedy+rest/coin, rest%coin
	}
	return greedy, fewest[amount]
}

// stones: jump 1, 2 or 3 stones ahead, to the last one. Greedy always jumps as far as it can.
func stones(costs []int) (greedy, best int) {
	last := len(costs) - 1
	table := []int{0}
	for i := 1; i <= last; i++ {
		table = append(table, costs[i]+slices.Min(table[max(0, i-3):i]))
	}
	for at := 0; at < last; {
		at = min(at+3, last)
		greedy += costs[at]
	}
	return greedy, table[last]
}

// trading: greedy takes each rise from one day to the next, if it is larger than the fee.
func trading(prices []int, fee int) (greedy, best int) {
	without, holding := 0, -prices[0]
	for i, price := range prices[1:] {
		greedy += max(0, price-prices[i]-fee)
		without, holding = max(without, holding+price-fee), max(holding, without-price)
	}
	return greedy, without
}

func main() {
	x := 1
	roll := func(low, high int) int {
		// home-made random numbers, the same in all three languages
		x = x * 48271 % 2147483647
		return low + x/1000%(high-low+1)
	}
	names := []string{
		"meetings: each worth 1 / worth different sums",
		"a bag: all things 3 kg / of different weight",
		"coins: 1 2 5 10 / 1 3 4 10",
		"stones: each costs 1 / different costs",
		"trading: no fee / a fee for each sale",
	}
	wrong := make([][2]int, len(names))
	for range 500 {
		for twin := range 2 {
			changed := twin == 1
			rollIfChanged := func(low, high, otherwise int) int {
				if changed {
					return roll(low, high)
				}
				return otherwise
			}
			var days []meeting
			for range 7 {
				start := roll(0, 15)
				end := start + roll(1, 6)
				days = append(days, meeting{start, end, rollIfChanged(1, 9, 1)})
			}
			var things []thing
			for range 6 {
				kilos := rollIfChanged(1, 6, 3)
				things = append(things, thing{kilos, roll(1, 20)})
			}
			var prices, costs []int
			for range 8 {
				prices = append(prices, roll(1, 9))
			}
			kinds, theFee := []int{1, 2, 5, 10}, 0
			if changed {
				kinds, theFee = []int{1, 3, 4, 10}, fee
			}
			amount := roll(1, 60)
			for range 9 {
				costs = append(costs, rollIfChanged(1, 9, 1))
			}
			for row, play := range []func() (int, int){
				func() (int, int) { return meetings(days) },
				func() (int, int) { return bag(things) },
				func() (int, int) { return coins(kinds, amount) },
				func() (int, int) { return stones(costs) },
				func() (int, int) { return trading(prices, theFee) },
			} {
				if greedy, best := play(); greedy != best {
					wrong[row][twin]++
				}
			}
		}
	}
	for i, name := range names {
		fmt.Printf("%s: greedy wrong %d / %d times of 500\n", name, wrong[i][0], wrong[i][1])
	}
}
```

</div>
</div>

```text
meetings: each worth 1 / worth different sums: greedy wrong 0 / 336 times of 500
a bag: all things 3 kg / of different weight: greedy wrong 0 / 116 times of 500
coins: 1 2 5 10 / 1 3 4 10: greedy wrong 0 / 50 times of 500
stones: each costs 1 / different costs: greedy wrong 0 / 323 times of 500
trading: no fee / a fee for each sale: greedy wrong 0 / 284 times of 500
```

## Put it to work

### Could you move over?

Three attempts at the same problem: greedy, a table over sets, and matching. Look at `find`. It asks the owner of a task whether they can find another one, and the owner asks the next one, and so on.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache

Wishes = dict[str, list[str]]


def first_free(wishes: Wishes) -> dict[str, str]:
    """Greedy: whoever has the fewest wishes chooses first, and takes the first free task."""
    done: dict[str, str] = {}
    for person in sorted(wishes, key=lambda p: len(wishes[p])):
        for task in wishes[person]:
            if task not in done:
                done[task] = person
                break
    return done


def by_subsets(wishes: Wishes) -> tuple[int, int]:
    """Dynamic programming: correct, but the state is the whole set of taken tasks."""
    people = sorted(wishes)

    @cache
    def most(i: int, taken: frozenset[str]) -> int:
        if i == len(people):
            return 0
        free = [task for task in wishes[people[i]] if task not in taken]
        return max([most(i + 1, taken)] + [1 + most(i + 1, taken | {task}) for task in free])

    return most(0, frozenset()), most.cache_info().currsize


def move_over(wishes: Wishes) -> dict[str, str]:
    """Matching: is the task taken? Then ask its owner to move over to another one."""
    done: dict[str, str] = {}

    def find(person: str, asked: set[str]) -> bool:
        for task in wishes[person]:
            if task not in asked:
                asked.add(task)
                if task not in done or find(done[task], asked):
                    done[task] = person
                    return True
        return False

    for person in sorted(wishes):
        find(person, set())
    return done


if __name__ == "__main__":
    wishes = {
        "Ada": ["cook", "sing"],
        "Bo": ["cook", "drive"],
        "Cy": ["drive", "cook"],
        "Di": ["sing", "paint", "drive"],
        "Ed": ["paint", "sew", "cook"],
    }
    print("first free task:", len(first_free(wishes)), "people have a task")
    print("moving over:    ", len(move_over(wishes)), "people have a task")
    for size in (6, 9, 12):
        names = [f"p{i:02}" for i in range(size)]
        many = {p: [f"t{(i * step + step) % size}" for step in (1, 2, 3, 5)] for i, p in enumerate(names)}
        best, states = by_subsets(many)
        assert best == len(move_over(many))
        print(f"{size} people: {best} have a task, the table needs {states} states")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BTreeMap, HashMap, HashSet};

type Wishes = BTreeMap<String, Vec<String>>;
type Done = HashMap<String, String>; // task: person

/// Greedy: whoever has the fewest wishes chooses first, and takes the first free task.
fn first_free(wishes: &Wishes) -> Done {
    let mut people: Vec<&String> = wishes.keys().collect();
    people.sort_by_key(|&person| wishes[person].len());
    let mut done = Done::new();
    for person in people {
        if let Some(task) = wishes[person].iter().find(|&task| !done.contains_key(task)) {
            done.insert(task.clone(), person.clone());
        }
    }
    done
}

/// Dynamic programming: correct, but the state is the whole set of taken tasks.
fn by_subsets(
    people: &[Vec<u32>],
    i: usize,
    taken: u32,
    known: &mut HashMap<(usize, u32), u32>,
) -> u32 {
    if let Some(&answer) = known.get(&(i, taken)) {
        return answer;
    }
    let mut most = 0;
    if i < people.len() {
        most = by_subsets(people, i + 1, taken, known);
        for task in people[i].iter().filter(|&task| taken >> task & 1 == 0) {
            most = most.max(1 + by_subsets(people, i + 1, taken | 1 << task, known));
        }
    }
    known.insert((i, taken), most);
    most
}

/// Is the task taken? Then ask its owner to move over to another one.
fn find(wishes: &Wishes, person: &str, asked: &mut HashSet<String>, done: &mut Done) -> bool {
    for task in &wishes[person] {
        if asked.insert(task.clone()) {
            let owner = done.get(task).cloned();
            if owner.is_none_or(|owner| find(wishes, &owner, asked, done)) {
                done.insert(task.clone(), person.to_string());
                return true;
            }
        }
    }
    false
}

/// Matching.
fn move_over(wishes: &Wishes) -> Done {
    let mut done = Done::new();
    for person in wishes.keys() {
        find(wishes, person, &mut HashSet::new(), &mut done);
    }
    done
}

fn main() {
    let list = [
        ("Ada", "cook sing"),
        ("Bo", "cook drive"),
        ("Cy", "drive cook"),
        ("Di", "sing paint drive"),
        ("Ed", "paint sew cook"),
    ];
    let words = |text: &str| text.split(' ').map(str::to_string).collect();
    let wishes: Wishes = list
        .iter()
        .map(|(person, tasks)| (person.to_string(), words(tasks)))
        .collect();
    println!(
        "first free task: {} people have a task",
        first_free(&wishes).len()
    );
    println!(
        "moving over:     {} people have a task",
        move_over(&wishes).len()
    );
    for size in [6, 9, 12] {
        let tasks = |i: u32| [1, 2, 3, 5].map(|step| (i * step + step) % size);
        let people: Vec<Vec<u32>> = (0..size).map(|i| tasks(i).to_vec()).collect();
        let named = |i: u32| {
            (
                format!("p{i:02}"),
                tasks(i).map(|t| format!("t{t}")).to_vec(),
            )
        };
        let mut known = HashMap::new();
        let best = by_subsets(&people, 0, 0, &mut known);
        assert_eq!(
            best as usize,
            move_over(&(0..size).map(named).collect()).len()
        );
        println!(
            "{size} people: {best} have a task, the table needs {} states",
            known.len()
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
	"maps"
	"slices"
	"strings"
)

type wishes map[string][]string

// firstFree is greedy: whoever has the fewest wishes chooses first, and takes the first free task.
func firstFree(w wishes) map[string]string {
	people := slices.Sorted(maps.Keys(w))
	slices.SortStableFunc(people, func(a, b string) int { return len(w[a]) - len(w[b]) })
	done := map[string]string{} // task: person
	for _, person := range people {
		for _, task := range w[person] {
			if _, taken := done[task]; !taken {
				done[task] = person
				break
			}
		}
	}
	return done
}

// bySubsets is dynamic programming: correct, but the state is the whole set of taken tasks.
func bySubsets(people [][]int) (best, states int) {
	known := map[[2]int]int{}
	var most func(i, taken int) int
	most = func(i, taken int) int {
		if answer, ok := known[[2]int{i, taken}]; ok {
			return answer
		}
		answer := 0
		if i < len(people) {
			answer = most(i+1, taken)
			for _, task := range people[i] {
				if taken>>task&1 == 0 {
					answer = max(answer, 1+most(i+1, taken|1<<task))
				}
			}
		}
		known[[2]int{i, taken}] = answer
		return answer
	}
	return most(0, 0), len(known)
}

// moveOver is matching: is the task taken? Then ask its owner to move over to another one.
func moveOver(w wishes) map[string]string {
	done := map[string]string{}
	var find func(person string, asked map[string]bool) bool
	find = func(person string, asked map[string]bool) bool {
		for _, task := range w[person] {
			if asked[task] {
				continue
			}
			asked[task] = true
			if owner, taken := done[task]; !taken || find(owner, asked) {
				done[task] = person
				return true
			}
		}
		return false
	}
	for _, person := range slices.Sorted(maps.Keys(w)) {
		find(person, map[string]bool{})
	}
	return done
}

func main() {
	w := wishes{
		"Ada": strings.Fields("cook sing"),
		"Bo":  strings.Fields("cook drive"),
		"Cy":  strings.Fields("drive cook"),
		"Di":  strings.Fields("sing paint drive"),
		"Ed":  strings.Fields("paint sew cook"),
	}
	fmt.Println("first free task:", len(firstFree(w)), "people have a task")
	fmt.Println("moving over:    ", len(moveOver(w)), "people have a task")
	for _, size := range []int{6, 9, 12} {
		var people [][]int
		named := wishes{}
		for i := range size {
			var tasks []int
			name := fmt.Sprintf("p%02d", i)
			for _, step := range []int{1, 2, 3, 5} {
				task := (i*step + step) % size
				tasks = append(tasks, task)
				named[name] = append(named[name], fmt.Sprint("t", task))
			}
			people = append(people, tasks)
		}
		best, states := bySubsets(people)
		if best != len(moveOver(named)) {
			panic("they disagree")
		}
		fmt.Printf("%d people: %d have a task, the table needs %d states\n", size, best, states)
	}
}
```

</div>
</div>

```text
first free task: 4 people have a task
moving over:     5 people have a task
6 people: 6 have a task, the table needs 232 states
9 people: 9 have a task, the table needs 2573 states
12 people: 12 have a task, the table needs 21006 states
```

## How to recognise it

This table only gives you a first suspicion. Then ask the three questions.

| You read | Your suspicion | What decides |
| --- | --- | --- |
| "as many as possible", and all count the same | greedy | can you put them in a natural order? |
| a price *and* a weight, or a price *and* a time | dynamic programming | is the limit small enough for a table? |
| "in how many ways" | dynamic programming | counting is never greedy, there is no best choice |
| "is it possible to get *exactly*" | dynamic programming | the same |
| two texts, or a grid | dynamic programming | what is left of both? |
| "two players", "with a probability of" | dynamic programming | are there circles? |
| "make the largest one as small as possible" | guess and check | how do you check one guess? |
| "connect everything" | greedy | everything, or only some of them? |
| "the fewest steps", and you can go back | breadth-first search | are all steps equally expensive? |
| "each one gets at most one" on both sides | matching | |
| "directly after each other", "*one* piece of the row" | a window | does a longer piece always make it worse? |
| "cut the *whole* row into pieces" | dynamic programming | where does the last piece begin? |
| at most 20 things | subsets | |

## Check yourself

<details class="check">
<summary>In how many ways can you pay 1 euro with coins of 1, 2, 5, 10, 20 and 50 cents? With these coins, greedy is right. So is this greedy?</summary>
<p>No. “In how many ways” has no best choice, so there is nothing to be greedy about. You add up all the choices. That is dynamic programming.</p>
</details>

<details class="check">
<summary>You want to <em>fill</em> a bag of 10 kg as much as possible. Nothing has a price. Is there only one number now, and is “the heaviest first” right?</summary>
<p>No. Things of 6, 5 and 5 kg: the rule packs 6, and then nothing fits. There is a gap, because the things cannot be cut. The weight plays two roles here, it is the value and the cost.</p>
</details>

<details class="check">
<summary>Meetings again, all without a price. But now you want to be <em>busy as long as possible</em>. Is it still “the first to end”?</summary>
<p>No. Now each one is worth its length, so they have different values. That is the second twin, only in disguise. One meeting from 9 to 10, and another one from 9 to 17: the rule takes the short one.</p>
</details>

<details class="check">
<summary>Your table would need 50 billion fields. What do you try, and in which order?</summary>
<p>First a smaller note: is there anything on it that can be worked out from the rest? Then a safe choice, so greedy. Then another method: guess and check, matching. Then good enough.</p>
</details>

<details class="check">
<summary>The hunt over 100,000 small inputs finds no counterexample, but you find no proof either. What do you do?</summary>
<p>Look at which step of the proof fails, and build an input exactly for that. If this does not work either, keep the table as long as it is fast enough. And if you use the rule, say honestly that it is tested, but not proved.</p>
</details>

## Practice

1. **The hunter.** Write a function that gets a rule, a judge and a stream of inputs, and returns the first input on which the two disagree. Feed it with *all* lists of small numbers, the short ones first. Then try it. In a row of houses, you must not rob two neighbours. The rule is: the richest one first, and of two equal ones, the left one. (it finds 1, 2, 2) Then the rule for the share without a fee: take every rise. (it finds nothing)
2. **Only one purchase and one sale.** Somebody says: "Sell on the day with the highest price, the first one if there are several, and buy at the lowest price before it." Let your hunter look for the smallest counterexample, and then write the right solution, with a single loop. (2, 1, 2)
3. **Make your own twins.** Take these three problems, for which greedy is right, and change a few words so that it becomes wrong: boats for two people each, boards that need a nail, and the cables between the villages.

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> <code>itertools.product</code> gives you all lists of one length. The hunter itself is one line.</p>
<p><strong>2.</strong> Go through the days. Suppose that you sell today: which day would have been the best one to buy?</p>
<p><strong>3.</strong> Where do all things count the same? Give them a price. Where does the text say “at most two” or “all”? Change that.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

For the third one, there are many answers. Three of them: a boat carries any number of people up to a certain weight (then it is packing boxes, a hard problem). Every place for a nail has its own price (then it is a table over the places). Only some of the villages have to be connected, and the others may be used on the way (that is a hard problem, too, and if there are only a few, a table over subsets solves it).

```python
from collections.abc import Callable, Iterator
from itertools import product


def all_small(values: range, longest: int) -> Iterator[list[int]]:
    """Every list with 1 item, then with 2, and so on."""
    for length in range(1, longest + 1):
        for items in product(values, repeat=length):
            yield list(items)


def hunt(rule: Callable, judge: Callable, inputs: Iterator) -> object:
    """1. The smallest input on which the rule and the judge disagree."""
    return next((x for x in inputs if rule(x) != judge(x)), None)


def robber_rule(houses: list[int]) -> int:
    """The richest house first, then the richest that has no robbed neighbour."""
    robbed: set[int] = set()
    for i in sorted(range(len(houses)), key=lambda i: -houses[i]):
        if not {i - 1, i + 1} & robbed:
            robbed.add(i)
    return sum(houses[i] for i in robbed)


def robber(houses: list[int]) -> int:
    before = best = 0
    for euros in houses:
        before, best = best, max(best, before + euros)
    return best


def rises_rule(prices: list[int]) -> int:
    return sum(max(0, b - a) for a, b in zip(prices, prices[1:]))


def trades(prices: list[int]) -> int:
    without, holding = 0, -prices[0]
    for price in prices[1:]:
        without, holding = max(without, holding + price), max(holding, without - price)
    return without


def one_trade(prices: list[int]) -> int:  # 2. only one purchase and one sale: look back at the lowest
    lowest, best = prices[0], 0
    for price in prices:
        lowest = min(lowest, price)
        best = max(best, price - lowest)
    return best


def highest_price(prices: list[int]) -> int:  # the rule for one trade: sell at the highest price
    top = prices.index(max(prices))
    return prices[top] - min(prices[:top + 1])


if __name__ == "__main__":
    print(hunt(robber_rule, robber, all_small(range(1, 5), 5)))  # [1, 2, 2]
    print(hunt(rises_rule, trades, all_small(range(1, 5), 6)))  # None
    print(hunt(highest_price, one_trade, all_small(range(1, 5), 5)))  # [2, 1, 2]
```

</details>
