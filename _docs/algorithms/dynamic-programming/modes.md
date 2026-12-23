---
title: States That Switch
kind: technique
description: Sometimes it is not enough to know how far you are. It also matters what mode you are in, such as empty, full or resting. Draw the modes and the arrows between them, and you can read the program off the drawing.
level: Intermediate
time: 45 min
prereqs:
  - /algorithms/dynamic-programming/along-a-line/
next:
  - /algorithms/dynamic-programming/ranges/
---

## The problem

You have a barn for one load of wheat. You know the prices of the next seven days: **3, 6, 2, 7, 8, 1 and 5**. You may buy a load when the barn is empty, and sell it when it is full. After each sale, the barn has to be **cleaned for a day** before you can buy again. How much can you earn?

"Buy low, sell high" says: buy at 2, sell at 8, that is 6. But then you clean on the day when wheat costs 1, and miss the next deal. Selling at 7 already is better, although tomorrow brings 8. Then you can buy at 1 and sell at 5, and have **9**.

What does the note say? "It is day 4" is not enough. On day 4, may you sell? Only if the barn is full.

## Building the idea

### Step 1: Ask what you may do now

Do the [test](/algorithms/dynamic-programming/finding-the-state/). Two people have come to day 4. One has wheat in the barn, the other does not. One may sell, the other may buy. Two futures, so something is missing: **the mode of the barn**.

There are three modes, and no more: *empty*, *full*, *cleaning*. It does not matter when you bought, or how often you have sold.

### Step 2: Draw the arrows

Do not write any code yet. Draw the modes, and what can happen on one day:

```text
                       buy:  - price
     wait  ↻  EMPTY ───────────────────▶ FULL  ↻  wait
                ▲                          │
                │                          │  sell:  + price
     the day is over                       │
                └─────── CLEANING ◀────────┘
```

This drawing is the whole problem. Such a thing is called a **state machine**.

### Step 3: Read the rules off the drawing

For each mode, ask: which arrows lead *into* it?

```text
empty today      =  the larger of   empty yesterday,   cleaning yesterday
full today       =  the larger of   full yesterday,    empty yesterday - price
cleaning today   =                  full yesterday + price
```

Each field holds the most money that you can have on this day, *if the barn is in this mode in the evening*. In the beginning, the barn is empty, and you have 0. The other two modes are impossible, so they are minus infinity, written as `-`.

```text
price  empty  full  cleaning
    3      0    -3         -
    6      0    -3         3
    2      3    -2        -1
    7      3    -2         5
    8      5    -2         6
    1      6     4        -1
    5      6     4         9
```

Look at the price of 1. *Full* says 4. That is the 5 of the evening when the barn was clean again, minus 1. It is not the 6 of the higher sale, since that barn is still being cleaned. This is where selling at 7 wins.

### Step 4: All at once

Calculate all modes of a day from **yesterday's** numbers, and only then replace them. If you write `empty` first, and then use the new one for `full`, nobody ever waits for the cleaning, and the program says 13 instead of 9. In Python and Go, one line can set all three together. In Rust, you give the new ones their own names first.

### Step 5: Digits have modes too

A hotel leaves out every room number with a 13 in it. How many of the numbers from 0 to 54321 can it use?

Write the number digit by digit, from the left. Short numbers get zeros in front, so 42 is 00042. What does the next person have to know, apart from the place?

- **Was the last digit a 1?** Then a 3 is forbidden now. Yes or no is enough. *Which* digit it was does not matter.
- **Are we still on the edge?** The number must not exceed 54321.

```text
limit:     5 4 3 2 1

so far     5 4 .        exactly like the limit: the next digit may be 0 to 3
so far     5 3 .        already smaller: the next digit may be 0 to 9
so far     4 .          already smaller, and it stays that way for ever
```

So there are two questions with yes or no, which makes at most four modes for each place. For all numbers up to 1,000,000,000,000,000,000, that is 19 places with four modes and ten digits: 760 small steps.

### Step 6: Find the modes

The mode is the answer to "**what may I do now, and does it depend on the past?**" Make it as rough as you can.

| The rule says | The mode is |
| --- | --- |
| never the same thing twice in a row | what came last |
| at most two in a row | how many in a row at the end: 0, 1 or 2 |
| after a sale, two days of rest | how many days of rest are left |
| at most five times | how many times are left |
| the sum has to be divisible by 7 | the remainder so far: 0 to 6 |
| not larger than the limit | still on the edge, yes or no |

Several rules together are no problem. Then the note has several modes, and their numbers multiply.

Be careful with the zeros in front of a number. For the hotel, they do no harm. But suppose that a number must never have the same digit twice in a row. Then 00042 would be refused, although 42 is fine. From 0 to 1,000, the program would count 729 numbers instead of 820. The note needs one more yes or no: *has the number begun yet?*

### Step 7: Seen from another side

**A road with lanes.** Think of the three modes as three lanes of a road, side by side. Each day takes you one step forward. You may stay in your lane, or change it where there is an arrow, and each change costs or brings money. You look for the best way to the end of the road.

So it is a way through a [grid](/algorithms/dynamic-programming/grids-and-sequences/) again: one column for each day, one row for each mode. The drawing only says which steps are allowed.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The barn | Numbers without 13 |
| --- | --- | --- |
| Question | `most(day, mode)`: the most money after this day, with the barn in this mode | `count(place, after 1, edge)`: how many ways to finish the number |
| Choices | the arrows of the drawing | the next digit |
| Rule | the best of all arrows into the mode | the sum over all digits that are allowed |
| Stop | before day 1: empty with 0, the rest impossible | no place left: 1 finished number |
| Order | day by day, all modes at once | place by place |
| Answer | the last day, empty or cleaning | `count(0, no, yes)` |
| Cost | days × modes | places × modes × 10 |

</div>

## What people get wrong

- **"I check in the code whether I bought yesterday."** The program does not know what you did yesterday. There are many yesterdays. If a rule needs it, it belongs on the note.
- **"All modes begin with 0."** Then you begin with a full barn as a present. What is impossible is minus infinity.
- **"I update one after the other."** See Step 4. This mistake is hard to find, because the result is only a little too good.
- **"The mode has to be exact."** "After a 1" is enough. With "the last digit", it works too, but with five times as many modes.
- **"Buy at every low, sell at every high."** Without the cleaning day, that is even right: take every rise. It is [greedy](/algorithms/greedy/which-one/) then. The day of cleaning makes one deal cost you another one, and that is where dynamic programming begins.

## Try it yourself

{% include viz.html type="dp-table" problem="barn" %}

1. Before each field, name the arrows that lead into this mode.
2. Where does the 9 at the end come from? Go back, and say what you did on each day.
3. Set the prices to `1, 2, 3, 4, 5`. How often is it worth selling?
4. And with `5, 4, 3, 2, 1`?

## In code

The barn. The loop asks "what can I have by now?", as on the card above. The recursion asks "what can I still earn from here?" It is the mirror image again: it follows the arrows that lead *out* of a mode, its stop lies after the last day, and its answer is on the first one. Both give 9.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache
from math import inf

EMPTY, FULL, CLEANING = "empty", "full", "cleaning"


def recursive(prices: list[int]) -> float:
    @cache
    def most(day: int, barn: str) -> float:  # the most money from this day on
        if day == len(prices):
            return 0
        tomorrow = day + 1
        if barn == EMPTY:
            return max(most(tomorrow, EMPTY), most(tomorrow, FULL) - prices[day])
        if barn == FULL:
            return max(most(tomorrow, FULL), most(tomorrow, CLEANING) + prices[day])
        return most(tomorrow, EMPTY)

    return most(0, EMPTY)


def iterative(prices: list[int]) -> tuple[list[tuple[float, float, float]], float]:
    empty, full, cleaning = 0, -inf, -inf  # the most money so far, with the barn like this
    days = []
    for price in prices:
        empty, full, cleaning = (
            max(empty, cleaning),  # wait, or the cleaning is over
            max(full, empty - price),  # wait, or buy
            full + price,  # sell
        )
        days.append((empty, full, cleaning))
    return days, max(empty, cleaning)


if __name__ == "__main__":
    prices = [3, 6, 2, 7, 8, 1, 5]
    days, best = iterative(prices)
    assert best == recursive(prices)
    print("price  empty  full  cleaning")
    for price, day in zip(prices, days):
        empty, full, cleaning = ("-" if money == -inf else money for money in day)
        print(f"{price:5}  {empty:>5}  {full:>4}  {cleaning:>8}")
    print("best:", best)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const NEVER: i32 = i32::MIN / 2;

#[derive(Clone, Copy)]
enum Barn {
    Empty,
    Full,
    Cleaning,
}
use Barn::*;

/// The most money from this day on.
fn recursive(prices: &[i32], day: usize, barn: Barn, known: &mut [[Option<i32>; 3]]) -> i32 {
    if day == prices.len() {
        return 0;
    }
    if let Some(answer) = known[day][barn as usize] {
        return answer;
    }
    let mut tomorrow = |barn| recursive(prices, day + 1, barn, known);
    let answer = match barn {
        Empty => tomorrow(Empty).max(tomorrow(Full) - prices[day]),
        Full => tomorrow(Full).max(tomorrow(Cleaning) + prices[day]),
        Cleaning => tomorrow(Empty),
    };
    known[day][barn as usize] = Some(answer);
    answer
}

fn iterative(prices: &[i32]) -> (Vec<[i32; 3]>, i32) {
    let (mut empty, mut full, mut cleaning) = (0, NEVER, NEVER); // the most money so far
    let mut days = vec![];
    for price in prices {
        (empty, full, cleaning) = (
            empty.max(cleaning),     // wait, or the cleaning is over
            full.max(empty - price), // wait, or buy
            full + price,            // sell
        );
        days.push([empty, full, cleaning]);
    }
    (days, empty.max(cleaning))
}

fn main() {
    let prices = [3, 6, 2, 7, 8, 1, 5];
    let (days, best) = iterative(&prices);
    assert_eq!(best, recursive(&prices, 0, Empty, &mut [[None; 3]; 7]));
    println!("price  empty  full  cleaning");
    for (price, day) in prices.iter().zip(days) {
        let [empty, full, cleaning] = day.map(|m| {
            if m < NEVER / 2 {
                "-".to_string()
            } else {
                m.to_string()
            }
        });
        println!("{price:5}  {empty:>5}  {full:>4}  {cleaning:>8}");
    }
    println!("best: {best}");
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

const never = math.MinInt32

const (
	empty = iota
	full
	cleaning
)

func recursive(prices []int) int {
	known := map[[2]int]int{}
	var most func(day, barn int) int // the most money from this day on
	most = func(day, barn int) int {
		if day == len(prices) {
			return 0
		}
		key := [2]int{day, barn}
		if answer, ok := known[key]; ok {
			return answer
		}
		switch barn {
		case empty:
			known[key] = max(most(day+1, empty), most(day+1, full)-prices[day])
		case full:
			known[key] = max(most(day+1, full), most(day+1, cleaning)+prices[day])
		case cleaning:
			known[key] = most(day+1, empty)
		}
		return known[key]
	}
	return most(0, empty)
}

func iterative(prices []int) (days [][3]int, best int) {
	now := [3]int{0, never, never} // the most money so far, with the barn like this
	for _, price := range prices {
		now = [3]int{
			max(now[empty], now[cleaning]),   // wait, or the cleaning is over
			max(now[full], now[empty]-price), // wait, or buy
			now[full] + price,                // sell
		}
		days = append(days, now)
	}
	return days, max(now[empty], now[cleaning])
}

func main() {
	prices := []int{3, 6, 2, 7, 8, 1, 5}
	days, best := iterative(prices)
	if best != recursive(prices) {
		panic("they disagree")
	}
	show := func(money int) string {
		if money < never/2 {
			return "-"
		}
		return fmt.Sprint(money)
	}
	fmt.Println("price  empty  full  cleaning")
	for i, day := range days {
		fmt.Printf("%5d  %5s  %4s  %8s\n", prices[i], show(day[empty]), show(day[full]), show(day[cleaning]))
	}
	fmt.Println("best:", best)
}
```

</div>
</div>

```text
price  empty  full  cleaning
    3      0    -3         -
    6      0    -3         3
    2      3    -2        -1
    7      3    -2         5
    8      5    -2         6
    1      6     4        -1
    5      6     4         9
best: 9
```

## Put it to work

### Numbers without 13

This is called **digit DP**, and it counts numbers with a certain property up to a limit that is far too large for trying. The property may be anything that you can check digit by digit with a small note.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache


def recursive(limit: int) -> int:
    """How many numbers from 0 to the limit do NOT contain 13?"""
    digits = [int(d) for d in str(limit)]

    @cache
    def count(place: int, after_1: bool, on_the_edge: bool) -> int:
        if place == len(digits):
            return 1  # one complete number
        largest = digits[place] if on_the_edge else 9
        return sum(
            count(place + 1, digit == 1, on_the_edge and digit == largest)
            for digit in range(largest + 1)
            if not (after_1 and digit == 3)
        )

    return count(0, False, True)


def iterative(limit: int) -> int:
    ways = {(False, True): 1}  # (after a 1, on the edge): how many beginnings
    for limit_digit in map(int, str(limit)):
        new: dict[tuple[bool, bool], int] = {}
        for (after_1, on_the_edge), count in ways.items():
            largest = limit_digit if on_the_edge else 9
            for digit in range(largest + 1):
                if not (after_1 and digit == 3):
                    mode = (digit == 1, on_the_edge and digit == largest)
                    new[mode] = new.get(mode, 0) + count
        ways = new
    return sum(ways.values())


if __name__ == "__main__":
    for limit in (20, 1000, 54321):
        slow = sum("13" not in str(n) for n in range(limit + 1))
        assert slow == recursive(limit) == iterative(limit)
        print(f"0 to {limit}: {slow} without 13")
    print("0 to 10^18:", iterative(10**18), "without 13")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

type Known = HashMap<(usize, bool, bool), u64>;

/// In how many ways can the number go on from this place, without 13?
fn count(digits: &[u32], place: usize, after_1: bool, on_the_edge: bool, known: &mut Known) -> u64 {
    if place == digits.len() {
        return 1; // one complete number
    }
    if let Some(&answer) = known.get(&(place, after_1, on_the_edge)) {
        return answer;
    }
    let largest = if on_the_edge { digits[place] } else { 9 };
    let mut answer = 0;
    for digit in 0..=largest {
        if !(after_1 && digit == 3) {
            let edge = on_the_edge && digit == largest;
            answer += count(digits, place + 1, digit == 1, edge, known);
        }
    }
    known.insert((place, after_1, on_the_edge), answer);
    answer
}

fn digits_of(limit: u64) -> Vec<u32> {
    limit
        .to_string()
        .chars()
        .map(|c| c.to_digit(10).unwrap())
        .collect()
}

/// How many numbers from 0 to the limit do NOT contain 13?
fn recursive(limit: u64) -> u64 {
    count(&digits_of(limit), 0, false, true, &mut HashMap::new())
}

fn iterative(limit: u64) -> u64 {
    let mut ways = HashMap::from([((false, true), 1)]); // (after a 1, on the edge): beginnings
    for limit_digit in digits_of(limit) {
        let mut new = HashMap::new();
        for ((after_1, on_the_edge), count) in ways {
            let largest = if on_the_edge { limit_digit } else { 9 };
            for digit in 0..=largest {
                if !(after_1 && digit == 3) {
                    let mode = (digit == 1, on_the_edge && digit == largest);
                    *new.entry(mode).or_insert(0) += count;
                }
            }
        }
        ways = new;
    }
    ways.values().sum()
}

fn main() {
    for limit in [20, 1000, 54321] {
        let slow = (0..=limit)
            .filter(|n| !n.to_string().contains("13"))
            .count() as u64;
        assert!(slow == recursive(limit) && slow == iterative(limit));
        println!("0 to {limit}: {slow} without 13");
    }
    println!("0 to 10^18: {} without 13", iterative(10u64.pow(18)));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import (
	"fmt"
	"strconv"
	"strings"
)

type mode struct{ after1, onTheEdge bool }

// recursive: how many numbers from 0 to the limit do NOT contain 13?
func recursive(limit int) int {
	digits := strconv.Itoa(limit)
	type state struct {
		place int
		mode
	}
	known := map[state]int{}
	var count func(place int, after1, onTheEdge bool) int
	count = func(place int, after1, onTheEdge bool) int {
		if place == len(digits) {
			return 1 // one complete number
		}
		key := state{place, mode{after1, onTheEdge}}
		if answer, ok := known[key]; ok {
			return answer
		}
		largest := 9
		if onTheEdge {
			largest = int(digits[place] - '0')
		}
		for digit := 0; digit <= largest; digit++ {
			if !(after1 && digit == 3) {
				known[key] += count(place+1, digit == 1, onTheEdge && digit == largest)
			}
		}
		return known[key]
	}
	return count(0, false, true)
}

func iterative(limit int) (total int) {
	ways := map[mode]int{{false, true}: 1} // how many beginnings are there for each mode?
	for _, limitDigit := range strconv.Itoa(limit) {
		next := map[mode]int{}
		for m, count := range ways {
			largest := 9
			if m.onTheEdge {
				largest = int(limitDigit - '0')
			}
			for digit := 0; digit <= largest; digit++ {
				if !(m.after1 && digit == 3) {
					next[mode{digit == 1, m.onTheEdge && digit == largest}] += count
				}
			}
		}
		ways = next
	}
	for _, count := range ways {
		total += count
	}
	return total
}

func main() {
	for _, limit := range []int{20, 1000, 54321} {
		slow := 0
		for n := 0; n <= limit; n++ {
			if !strings.Contains(strconv.Itoa(n), "13") {
				slow++
			}
		}
		if slow != recursive(limit) || slow != iterative(limit) {
			panic("they disagree")
		}
		fmt.Printf("0 to %d: %d without 13\n", limit, slow)
	}
	fmt.Println("0 to 10^18:", iterative(1_000_000_000_000_000_000), "without 13")
}
```

{% endraw %}

</div>
</div>

```text
0 to 20: 20 without 13
0 to 1000: 981 without 13
0 to 54321: 51654 without 13
0 to 10^18: 841554882220704500 without 13
```

The program checks itself against slow counting for the three small limits. For the numbers from 50 to 100, count up to 100 and subtract the count up to 49.

## How to recognise it

- **"May I do this now?" depends on what you did before**, and not only on where you are.
- **You can name the situations:** empty, full, resting. In the air, on the ground. Even, odd.
- **Words** such as "after that you must wait", "at most two in a row", "only when you have", "at most three times".
- **How many numbers up to N** have a certain kind of digits, with a gigantic N.

If the number of modes gets out of hand, because everything that has ever happened matters, then the note is too large, and this is not the way.

## Check yourself

<details class="check">
<summary>On day 5, at a price of 8, “cleaning” says 6. What has been bought and sold?</summary>
<p>Bought at 2 and sold at 8. The way with 3 to 6 is not in it, because after that sale the barn was being cleaned on the day with the price of 2.</p>
</details>

<details class="check">
<summary>The cleaning now takes two days. How many modes are there?</summary>
<p>Four: empty, full, first day of cleaning, second day of cleaning. The rest of the program stays as it is.</p>
</details>

<details class="check">
<summary>You may sell at most twice. What is on the note?</summary>
<p>The day, the mode, and how many sales are left. That is two or three times as many fields.</p>
</details>

<details class="check">
<summary>How many rows of <code>n</code> digits, each 0 or 1, never have two 1s side by side? Which modes do you need?</summary>
<p>Two: the last digit was a 0, or a 1. After a 0, both are allowed, after a 1 only a 0. So <code>zero, one = zero + one, zero</code>.</p>
</details>

<details class="check">
<summary>Once a number is smaller than the limit, why can it never come back “to the edge”?</summary>
<p>If an earlier digit is smaller, the whole number stays smaller, whatever follows. A 4 at the front is below 5…, even with only 9s behind it.</p>
</details>

## Practice

Draw the modes and the arrows first.

1. **A fee.** Prices as above, no cleaning, but every sale costs 2 euros. (7)
2. **Few sales.** Prices as above, no cleaning, no fee, but at most one sale. Then at most two. (6 and 10)
3. **Paint the houses.** Three houses, three colours. The prices are 17 2 17, then 16 16 5, then 14 3 19. Neighbours must not have the same colour. (10)
4. **Lamps.** Four lamps in a row, each on or off, but never three lit ones side by side. In how many ways? (13)
5. **The sum of the digits.** How many numbers from 0 to 100 have a sum of digits that can be divided by 5? (20)
6. **Two machines.** Four jobs have to be done one after the other, in a fixed order. On the first machine, they take 4, 9, 3 and 8 minutes, on the second one 7, 2, 9 and 1. Changing the machine takes 2 minutes. You may begin at either one. How quickly can you be finished? (16)
7. **Neighbours differ.** How many numbers from 0 to 1,000 never have the same digit twice in a row? (820)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Two modes are enough now. Pay the fee on one of the arrows, for example when you sell.</p>
<p><strong>2.</strong> Let every purchase use up one of the allowed deals.</p>
<p><strong>3.</strong> The mode is the colour of the last house.</p>
<p><strong>4.</strong> How many lit ones are at the end? 0, 1 or 2.</p>
<p><strong>5.</strong> The mode is the remainder when you divide the sum so far by 5, together with “on the edge”.</p>
<p><strong>6.</strong> The mode is the machine that you are standing at.</p>
<p><strong>7.</strong> The mode is the last digit, or “the number has not begun yet”. And the edge.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from functools import cache
from math import inf


def with_fee(prices: list[int], fee: int) -> float:  # 1. two modes, and the fee when selling
    empty, full = 0, -inf
    for price in prices:
        empty, full = max(empty, full + price - fee), max(full, empty - price)
    return empty


def few_sales(prices: list[int], sales: int) -> float:  # 2. the mode also counts
    empty, full = [0] * (sales + 1), [-inf] * (sales + 1)
    for price in prices:
        for k in range(sales, 0, -1):  # from the largest k down: then empty[k - 1] is still yesterday's
            empty[k] = max(empty[k], full[k] + price)
            full[k] = max(full[k], empty[k - 1] - price)
    return empty[sales]


def paint(costs: list[tuple[int, ...]]) -> int:  # 3. mode: the colour of the last house
    best = [0] * len(costs[0])
    for house in costs:
        best = [c + min(b for j, b in enumerate(best) if j != i) for i, c in enumerate(house)]
    return min(best)


def lamps(n: int) -> int:  # 4. mode: how many are on in a row at the end (0, 1 or 2)
    zero, one, two = 1, 0, 0
    for _ in range(n):
        zero, one, two = zero + one + two, zero, one
    return zero + one + two


def divisible(limit: int, by: int) -> int:  # 5. sum of the digits divisible by `by`?
    digits = [int(d) for d in str(limit)]

    @cache
    def count(place: int, rest: int, edge: bool) -> int:
        if place == len(digits):
            return rest == 0
        top = digits[place] if edge else 9
        return sum(count(place + 1, (rest + d) % by, edge and d == top) for d in range(top + 1))

    return count(0, 0, True)


def two_machines(first: list[int], second: list[int], change: int) -> int:  # 6. mode: which one
    a = b = 0
    for x, y in zip(first, second):
        a, b = min(a, b + change) + x, min(b, a + change) + y
    return min(a, b)


def neighbours_differ(limit: int) -> int:  # 7. never the same digit twice in a row
    digits = [int(d) for d in str(limit)]

    @cache
    def count(place: int, last: int, edge: bool) -> int:  # last = -1: the number has not begun yet
        if place == len(digits):
            return 1
        top, total = digits[place] if edge else 9, 0
        for d in range(top + 1):
            if d != last:
                begun = last != -1 or d > 0  # a zero in front is not a part of the number
                total += count(place + 1, d if begun else -1, edge and d == top)
        return total

    return count(0, -1, True)


if __name__ == "__main__":
    prices = [3, 6, 2, 7, 8, 1, 5]
    print(with_fee(prices, 2), few_sales(prices, 1), few_sales(prices, 2))  # 7 6 10
    print(paint([(17, 2, 17), (16, 16, 5), (14, 3, 19)]), lamps(4))  # 10 13
    print(divisible(100, 5), two_machines([4, 9, 3, 8], [7, 2, 9, 1], 2), neighbours_differ(1000))  # 20 16 820
```

</details>
