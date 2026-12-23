---
title: Choosing an Algorithm
description: How to get from a problem to a method when nobody names one. Say it without the story, write down the slow way, find out what it does twice or for nothing, and ask what you know about the data. With one list and six questions about it, exercises that answer back, and a table to look things up in.
kind: guide
level: Intermediate
time: 60 min
prereqs:
  - /data-structures/foundations/cost/
  - /algorithms/searching/binary-search/
  - /algorithms/lists/sliding-window/
  - /algorithms/lists/prefix-sums/
next:
  - /algorithms/field-test/
---

<p class="drill-score"></p>

## Why it matters

You can build a binary search now, and a sliding window, and perhaps Dijkstra's algorithm. On each of those pages, you knew from the first line what the solution would be. It was the title.

At work, the title is missing. Somebody says: “The delivery vans are overloaded on Mondays”, and whether that is a sorting problem, a graph problem or no problem at all is what *you* have to find out. Many people then go through the methods they know, one after the other, and look for one that sounds similar. That goes wrong often, since two problems that sound the same may need different methods, and two that have nothing in common may need the same one.

There is a better way, and it does not begin with the methods at all. It begins with **the slowest program that is right**.

## The mental model

A good algorithm is rarely a flash of genius. **It is what is left of the slow way when you take out everything that it does twice, and everything that it does for nothing.** So look for the waste, and not for the method.

### Step 1: Say it in one sentence, without the story

The story is there for people. Take it away, and write down what is given, and what is asked:

| The story | What is left |
| --- | --- |
| A ship takes the parcels in the order in which they stand there. It has to be done in 5 days. How small can the ship be? | Cut a list into at most 5 pieces, so that the heaviest one is as light as possible. |
| Bus stops on the same line should not be closer than 300 m. Which ones are? | Find all neighbours in a sorted list with a difference below 300. |
| Which course do I have to take first? | Put things in an order, so that every arrow points forwards. |

Two things often get lost here, and both of them decide everything later on. **Does the order count?** Parcels in a fixed order are a different problem from parcels that you may pick freely. And **may a thing be used more than once?**

### Step 2: The slow way, multiplied

Now describe the plainest program that is right. There is always one. It tries everything that could be an answer, and checks each of them. How many are there, for `n` things?

| It tries all … | That makes | With 20 things | With 1,000 things |
| --- | --- | --- | --- |
| things | `n` | 20 | 1,000 |
| pairs, or stretches of neighbours | about `n²/2` | 200 | 500,000 |
| groups of three | about `n³/6` | 1,100 | 166 million |
| selections | `2ⁿ` | 1 million | hopeless |
| orders | `n!` | hopeless | hopeless |

Multiply that by the work for one check, and compare it with what your computer can do in the time that you have. In one second, Python manages some 10 million simple steps, and Rust and Go ten times as many or more.

**If it is fast enough, you are finished.** That is no defeat. The slow way is short, and it is right.

If not, you have learned something. Read the same table backwards, and the size of the input tells you what kind of program you are looking for:

| How many things? | You can afford, in about a second of Python |
| --- | --- |
| up to 9 | all orders |
| up to 20 | all selections |
| up to 200 | three loops inside each other |
| up to 3,000 | two loops inside each other |
| up to 500,000 | sorting, or one pass with a heap |
| up to 5 million | one or two passes, with a hash table |
| more than that, or a question that is asked all the time | halving: 30 steps for a billion |

A task with 15 crates probably wants you to try all selections. A task with a million of them cannot.

### Step 3: What does the slow way do twice, or for nothing?

This is the heart of it. Follow the slow program with your finger for a small example, and watch. There are only a few kinds of waste, and each of them has its remedy:

| What the slow way does | What helps | Where |
| --- | --- | --- |
| It goes through everything to **find one thing**, again and again. | Put the things into a hash table, or sort them once. | [Hash Table](/data-structures/hashing/hash-table/), [Binary Search](/algorithms/searching/binary-search/) |
| It **adds up the same neighbours** again. | Carry the total along, or write down all totals from the beginning. | [Sliding Window](/algorithms/lists/sliding-window/), [Prefix Sums](/algorithms/lists/prefix-sums/) |
| It compares pairs of which it **could know that they are too large**. | Sort. Then one look rules out many pairs at once. | [Two Pointers](/algorithms/lists/two-pointers/), [Intervals](/algorithms/lists/intervals/) |
| It looks for **the smallest one** again and again, although hardly anything has changed. | A heap. | [Heap](/data-structures/trees/heaps/) |
| It keeps looking at things that **can never be the answer any more**. | Throw them away as soon as something better comes. | [Monotonic Stack](/algorithms/lists/monotonic-stack/) |
| It tries **every value** for the answer, although a check tells you “too small” or “enough”. | Guess in the middle, and halve. | [Binary Search](/algorithms/searching/binary-search/) |
| It finishes orders or selections that **were wrong after two steps**. | Check at every step, and turn round early. | [Backtracking](/algorithms/techniques/backtracking/) |
| It answers **the same smaller question** again. | Write the answer down. | [Dynamic Programming](/algorithms/dynamic-programming/) |
| It tries choices, although **one of them is always safe**. | Take that one, and nothing else. | [Greedy Algorithms](/algorithms/greedy/) |
| It comes to **the same place** by many ways. | Mark each place when you reach it. | [BFS and DFS](/algorithms/graph/traversals-bfs-dfs/) |

If you find no waste, then perhaps there is none, and the slow way is the best one. That happens. If you are to print all pairs, no program can do it faster than there are pairs.

### Step 4: What do you know about the data?

Each remedy needs permission. It works because of something that you *know* about the data, and without that, it gives wrong answers. And it does so without any error message.

| Method | It needs | It breaks when |
| --- | --- | --- |
| Binary search | One border: “no” before it, and “yes” after it | the list is not sorted, or “yes” and “no” alternate |
| Sliding window | One more thing makes it worse, one less makes it better | there are negative numbers |
| Two pointers after sorting | The order does not count | you need neighbours, or the first one |
| Counting instead of comparing | Few different values, all whole numbers | the values may be anything |
| Breadth first | All steps cost the same | steps have different costs |
| Dijkstra | A way never gets better by going on | a step costs less than nothing |
| A greedy rule | A reason why it is always safe | you only have the feeling that it is |
| Dynamic programming | Few different smaller questions | the past counts in all its details |

So ask about each property that you use: **who promised me that?** “There are no negative numbers” is true until somebody invents the refund.

### Step 5: What exactly is asked?

The same data with a different question needs a different method. So look at the verb once more:

- **All of them.** Then the output alone takes time, and nothing is faster than that. Usually backtracking, or a loop.
- **How many?** You often do not have to *find* them for that. Count with prefix sums, or with a table.
- **The best one.** Guess and check, dynamic programming, or a greedy rule. The [dynamic programming and greedy sections](/algorithms/greedy/which-one/) are about telling them apart.
- **Is there one?** You may stop at the first one that you find.
- **The ten best.** You do not need the order of the others. A heap with ten places is enough.
- **An order.** Sort if each thing has a number. If they depend on each other, it is a [topological sort](/algorithms/graph/topological-sort/).
- **Once, or again and again?** For one question, a loop is right. For a million questions about the same data, preparing pays off.

### Step 6: Let the slow way be the judge

You now have a quick program, and you believe that it is right. The slow way from Step 2 *is* right. So let both of them solve a thousand small random examples, and compare. That takes ten lines, and it finds what you have overlooked. You will see one in a minute.

## One list, six questions

A shop writes down what it spends each day, in euros:

```text
day      1   2   3   4   5   6   7   8
costs    6   9   4  12   3   7   5  11
```

Here are six questions about this list. They look very much alike, and they lead to six different methods. Imagine 100,000 days instead of eight. Then there are 5 billion stretches and just as many pairs, so the slow way is out.

**1. How many days in a row cost at most 20 euros together?** The slow way adds up each stretch, and nearly all of it twice: days 1 to 3, and then days 2 to 4. So carry the total along. And you know that every day costs something. A stretch that is too expensive will not get cheaper by growing, so it may lose its first day for good. That is a [sliding window](/algorithms/lists/sliding-window/). (3 days, such as 6 + 9 + 4)

**2. Now there are refunds: `6, 9, −4, 12, 3, −7, 5, 11`. Is there a stretch that costs exactly 20?** One property has gone, and the window goes with it. When it is too expensive, should it lose a day at the front, or wait for the next refund? Nobody can tell. But the totals from the beginning are still useful. A stretch costs 20 if the total at its end is 20 more than the total before it. So look for that one in a hash table. These are [prefix sums](/algorithms/lists/prefix-sums/), and they do not mind negative numbers. (Days 2 to 5)

**3. Which two days cost exactly 20 together?** “Two days”, and not “in a row”. So the order does not count any more, and you may sort. Then the smallest and the largest one together tell you which of them can go: [two pointers](/algorithms/lists/two-pointers/). (9 and 11. A hash table works as well: for each day, look for what is missing up to 20.)

**4. How many days can you pay with 20 euros, if you may choose them?** All selections of 100,000 days are hopeless. But here, one choice is always safe. Whatever somebody else picks, if the cheapest day is not among theirs, they can swap one for it and lose nothing. So sort, and take the cheapest ones. That is a [greedy rule](/algorithms/greedy/from-zero/), and the swap is its reason. (4 days: 3 + 4 + 5 + 6)

**5. Can you choose days that cost exactly 20 together?** Only one word is different, “exactly”, and the safe choice is gone. Taking the cheapest ones gives 18, and then nothing fits. But the slow way asks the same thing again and again: “Can the first `k` days make 13?” There are only 21 different sums. Write them down. That is a [knapsack](/algorithms/dynamic-programming/knapsack/), and so dynamic programming. (Yes: 9 + 11, or 4 + 5 + 11)

**6. Three people share the list, and each one pays for some days in a row. How much does the one who pays most have to pay at least?** Trying all places for two cuts takes 5 billion steps. But if somebody says “22 euros”, you can check that in one pass: fill up the first person, then the second one, then the third. And if 22 is enough, 23 is enough as well. So there is one border, and you can halve: [binary search](/algorithms/searching/binary-search/) for the answer. (22: days 1 to 3, 4 to 6, and 7 to 8)

Look at what decided. It was never the topic, since that is the same six times. It was **“in a row” or “any”, “at most” or “exactly”, and whether something can be negative.** Read a task for such words, and not for its nouns.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Days = list[int]


def longest_up_to(days: Days, limit: int) -> int:
    """How many days in a row cost at most `limit`? No refunds allowed."""
    total = first = best = 0
    for last, cost in enumerate(days):
        total += cost
        while total > limit:
            total -= days[first]
            first += 1
        best = max(best, last - first + 1)
    return best


def exact_stretch(days: Days, wanted: int) -> tuple[int, int] | None:
    """The first and the last day of a stretch that adds up to `wanted`."""
    total, seen = 0, {0: 0}  # the total so far, and after how many days
    for day, cost in enumerate(days, start=1):
        total += cost
        if total - wanted in seen:
            return seen[total - wanted] + 1, day
        seen.setdefault(total, day)
    return None


def two_days(days: Days, wanted: int) -> tuple[int, int] | None:
    """The costs of any two days that add up to `wanted`."""
    costs = sorted(days)
    low, high = 0, len(costs) - 1
    while low < high:
        both = costs[low] + costs[high]
        if both == wanted:
            return costs[low], costs[high]
        if both < wanted:
            low += 1
        else:
            high -= 1
    return None


def most_days(days: Days, limit: int) -> int:
    """How many days can be paid with `limit`, if you may choose them?"""
    paid = 0
    for cost in sorted(days):
        if cost > limit:
            break
        limit -= cost
        paid += 1
    return paid


def some_days(days: Days, wanted: int) -> bool:
    """Is there any choice of days that adds up to exactly `wanted`?"""
    sums = {0}
    for cost in days:
        sums |= {s + cost for s in sums if s + cost <= wanted}
    return wanted in sums


def fair_share(days: Days, people: int) -> int:
    """Cut the list into `people` pieces. How small can the largest be?"""

    def enough(limit: int) -> bool:
        pieces, total = 1, 0
        for cost in days:
            if total + cost > limit:
                pieces, total = pieces + 1, 0
            total += cost
        return pieces <= people

    low, high = max(days), sum(days)
    while low < high:
        limit = (low + high) // 2
        if enough(limit):
            high = limit
        else:
            low = limit + 1
    return low


if __name__ == "__main__":
    days = [6, 9, 4, 12, 3, 7, 5, 11]
    print("1:", longest_up_to(days, 20), "days in a row")
    refunds = [6, 9, -4, 12, 3, -7, 5, 11]
    print("2: from day %d to day %d" % exact_stretch(refunds, 20))
    print("3: %d and %d" % two_days(days, 20))
    print("4:", most_days(days, 20), "days")
    print("5:", "yes" if some_days(days, 20) else "no")
    print("6:", fair_share(days, 3), "euros")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{HashMap, HashSet};

/// How many days in a row cost at most `limit`? No refunds allowed.
fn longest_up_to(days: &[i64], limit: i64) -> usize {
    let (mut total, mut first, mut best) = (0, 0, 0);
    for (last, cost) in days.iter().enumerate() {
        total += cost;
        while total > limit {
            total -= days[first];
            first += 1;
        }
        best = best.max(last + 1 - first);
    }
    best
}

/// The first and the last day of a stretch that adds up to `wanted`.
fn exact_stretch(days: &[i64], wanted: i64) -> Option<(usize, usize)> {
    let mut total = 0;
    // the total so far, and after how many days
    let mut seen = HashMap::from([(0, 0)]);
    for (i, cost) in days.iter().enumerate() {
        total += cost;
        if let Some(before) = seen.get(&(total - wanted)) {
            return Some((before + 1, i + 1));
        }
        seen.entry(total).or_insert(i + 1);
    }
    None
}

/// The costs of any two days that add up to `wanted`.
fn two_days(days: &[i64], wanted: i64) -> Option<(i64, i64)> {
    let mut costs = days.to_vec();
    costs.sort();
    let mut rest = costs.as_slice(); // the ends that are still possible
    while let [low, .., high] = rest {
        match (low + high).cmp(&wanted) {
            std::cmp::Ordering::Equal => return Some((*low, *high)),
            std::cmp::Ordering::Less => rest = &rest[1..],
            std::cmp::Ordering::Greater => rest = &rest[..rest.len() - 1],
        }
    }
    None
}

/// How many days can be paid with `limit`, if you may choose them?
fn most_days(days: &[i64], mut limit: i64) -> usize {
    let mut costs = days.to_vec();
    costs.sort();
    let affordable = |cost: &&i64| {
        limit -= **cost;
        limit >= 0
    };
    costs.iter().take_while(affordable).count()
}

/// Is there any choice of days that adds up to exactly `wanted`?
fn some_days(days: &[i64], wanted: i64) -> bool {
    let mut sums = HashSet::from([0]);
    for cost in days {
        let more: Vec<i64> = sums.iter().map(|s| s + cost).collect();
        sums.extend(more.into_iter().filter(|&s| s <= wanted));
    }
    sums.contains(&wanted)
}

/// Cut the list into `people` pieces. How small can the largest be?
fn fair_share(days: &[i64], people: usize) -> i64 {
    let enough = |limit: i64| {
        let (mut pieces, mut total) = (1, 0);
        for cost in days {
            if total + cost > limit {
                (pieces, total) = (pieces + 1, 0);
            }
            total += cost;
        }
        pieces <= people
    };
    let mut low = days.iter().copied().max().unwrap_or(0);
    let mut high = days.iter().sum();
    while low < high {
        let limit = (low + high) / 2;
        if enough(limit) {
            high = limit;
        } else {
            low = limit + 1;
        }
    }
    low
}

fn main() {
    let days = [6, 9, 4, 12, 3, 7, 5, 11];
    println!("1: {} days in a row", longest_up_to(&days, 20));
    if let Some((a, b)) = exact_stretch(&[6, 9, -4, 12, 3, -7, 5, 11], 20) {
        println!("2: from day {a} to day {b}");
    }
    if let Some((a, b)) = two_days(&days, 20) {
        println!("3: {a} and {b}");
    }
    println!("4: {} days", most_days(&days, 20));
    println!("5: {}", if some_days(&days, 20) { "yes" } else { "no" });
    println!("6: {} euros", fair_share(&days, 3));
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

// longestUpTo: how many days in a row cost at most limit? No refunds allowed.
func longestUpTo(days []int, limit int) int {
	total, first, best := 0, 0, 0
	for last, cost := range days {
		total += cost
		for total > limit {
			total -= days[first]
			first++
		}
		best = max(best, last-first+1)
	}
	return best
}

// exactStretch: the first and the last day of a stretch that adds up to wanted.
func exactStretch(days []int, wanted int) (int, int, bool) {
	total := 0
	seen := map[int]int{0: 0} // the total so far, and after how many days
	for i, cost := range days {
		total += cost
		if before, ok := seen[total-wanted]; ok {
			return before + 1, i + 1, true
		}
		if _, ok := seen[total]; !ok {
			seen[total] = i + 1
		}
	}
	return 0, 0, false
}

// twoDays returns the costs of any two days that add up to wanted.
func twoDays(days []int, wanted int) (int, int, bool) {
	costs := slices.Sorted(slices.Values(days))
	low, high := 0, len(costs)-1
	for low < high {
		both := costs[low] + costs[high]
		if both == wanted {
			return costs[low], costs[high], true
		}
		if both < wanted {
			low++
		} else {
			high--
		}
	}
	return 0, 0, false
}

// mostDays: how many days can be paid with limit, if you may choose them?
func mostDays(days []int, limit int) int {
	paid := 0
	for _, cost := range slices.Sorted(slices.Values(days)) {
		if cost > limit {
			break
		}
		limit -= cost
		paid++
	}
	return paid
}

// someDays: is there any choice of days that adds up to exactly wanted?
func someDays(days []int, wanted int) bool {
	sums := make([]bool, wanted+1)
	sums[0] = true
	for _, cost := range days {
		for s := wanted; s >= cost; s-- { // backwards, so that no day counts twice
			sums[s] = sums[s] || sums[s-cost]
		}
	}
	return sums[wanted]
}

// fairShare cuts the list into pieces. How small can the largest be?
func fairShare(days []int, people int) int {
	enough := func(limit int) bool {
		pieces, total := 1, 0
		for _, cost := range days {
			if total+cost > limit {
				pieces, total = pieces+1, 0
			}
			total += cost
		}
		return pieces <= people
	}
	low, high := slices.Max(days), 0
	for _, cost := range days {
		high += cost
	}
	for low < high {
		limit := (low + high) / 2
		if enough(limit) {
			high = limit
		} else {
			low = limit + 1
		}
	}
	return low
}

func main() {
	days := []int{6, 9, 4, 12, 3, 7, 5, 11}
	fmt.Println("1:", longestUpTo(days, 20), "days in a row")
	if a, b, ok := exactStretch([]int{6, 9, -4, 12, 3, -7, 5, 11}, 20); ok {
		fmt.Println("2: from day", a, "to day", b)
	}
	if a, b, ok := twoDays(days, 20); ok {
		fmt.Println("3:", a, "and", b)
	}
	fmt.Println("4:", mostDays(days, 20), "days")
	answer := "no"
	if someDays(days, 20) {
		answer = "yes"
	}
	fmt.Println("5:", answer)
	fmt.Println("6:", fairShare(days, 3), "euros")
}
```

</div>
</div>

```text
1: 3 days in a row
2: from day 2 to day 5
3: 9 and 11
4: 4 days
5: yes
6: 22 euros
```

### And now the judge

Does the window from question 1 really break when there are refunds? Do not believe it, and do not argue. Ask. This goes below the Python program above:

```python
# Goes below the program above.
import random


def slow(days: list[int], limit: int) -> int:
    """Try every stretch."""
    best = 0
    for first in range(len(days)):
        for last in range(first, len(days)):
            if sum(days[first : last + 1]) <= limit:
                best = max(best, last - first + 1)
    return best


def judge(quick, smallest_cost: int) -> str:
    random.seed(1)
    for size in range(1, 6):  # short lists first, so that you can read them
        for _ in range(500):
            days = [random.randint(smallest_cost, 9) for _ in range(size)]
            limit = random.randint(1, 20)
            got, right = quick(days, limit), slow(days, limit)
            if got != right:
                return f"{days}, limit {limit}: {got}, but {right} is right"
    return "2,500 lists, no difference"


print("without refunds:", judge(longest_up_to, 1))
print("with refunds:   ", judge(longest_up_to, -9))
```

```text
without refunds: 2,500 lists, no difference
with refunds:    [6, -6], limit 5: 1, but 2 is right
```

One line shows what an hour of thinking may miss. A day costs 6 euros, and on the next day, they are paid back. Together the two days cost nothing. But the window has thrown the first one away, because 6 was too much *at that moment*.

Two details are worth copying. The lists are **short**, so that you can check the example by hand. And they come **from the shortest to the longest**, so the first one that is found is also one of the easiest to read.

## Practise choosing

Eight tasks. For each one, go through the steps: say it without the story, multiply the slow way, look for the waste, and ask what you know. **Decide before you read the four answers.** Often two of them would work, and one is better. Every wrong answer tells you what is wrong with it.

### Two tickets with the same number

{% include drill.html id="alg-tickets" %}

### Radio masts

{% include drill.html id="alg-masts" %}

### The fullest hour

{% include drill.html id="alg-parking" %}

### The small plane

{% include drill.html id="alg-plane" %}

### Nothing gained, nothing lost

{% include drill.html id="alg-balance" %}

### Money for the way

{% include drill.html id="alg-bonus" %}

### The prescription

{% include drill.html id="alg-medicines" %}

### The round table

{% include drill.html id="alg-table" %}

If you got all of them right for the right reason, go on to the [field test](/algorithms/field-test/). There, nobody gives you four answers.

## Look it up

This table is for later, when you have found the question and only want to remember the name. `n` is the number of things.

| The question | If you know … | Then | Steps |
| --- | --- | --- | --- |
| Where is `x`? | it is asked once | a loop | `n` |
| | the list is sorted | [binary search](/algorithms/searching/binary-search/) | `log n` |
| | it is asked very often | a [hash table](/data-structures/hashing/hash-table/) | 1 each |
| What is the smallest value that is enough? | if one is enough, every larger one is | [binary search](/algorithms/searching/binary-search/) for the answer | `log` of the range, times one check |
| Put them in order | nothing | your library, and [the right key](/algorithms/searching/sorting-as-a-tool/) | `n log n` |
| | whole numbers, and few different ones | [counting](/algorithms/searching/radix-sort/) | `n` |
| The `k` best ones | `k` is small | a [heap](/data-structures/trees/heaps/) with `k` places | `n log k` |
| Who is number `k`? | it is asked once | [quickselect](/algorithms/searching/quicksort/) | about `n` |
| A stretch of neighbours | growing only makes it worse | [sliding window](/algorithms/lists/sliding-window/) | `n` |
| | anything may happen | [prefix sums](/algorithms/lists/prefix-sums/), often with a hash table | `n` |
| Two things that fit together | the order does not count | sort, and [two pointers](/algorithms/lists/two-pointers/) | `n log n` |
| The next one that is larger | | [monotonic stack](/algorithms/lists/monotonic-stack/) | `n` |
| What overlaps? | each thing has a beginning and an end | sort by the beginning: [intervals](/algorithms/lists/intervals/) | `n log n` |
| The best one, and the data is spread over several computers | two reports can be joined | [divide and conquer](/algorithms/techniques/divide-and-conquer/) | `n`, or `n log n` |
| All selections, orders or placements | | [backtracking](/algorithms/techniques/backtracking/) | very many |
| The best selection | the rest is the same question, and there are few different rests | [dynamic programming](/algorithms/dynamic-programming/) | rests × choices |
| | one choice is always safe | a [greedy rule](/algorithms/greedy/) | usually `n log n` |
| A fair choice, and you do not know from how many | | [reservoir sampling](/algorithms/techniques/reservoir-sampling/) | `n` |
| What can I reach? With how few steps? | all steps cost the same | [breadth-first search](/algorithms/graph/traversals-bfs-dfs/) | places + connections |
| The cheapest way | no step costs less than nothing | [Dijkstra](/algorithms/graph/dijkstra/) | about the same, times `log` |
| | some steps do | [Bellman-Ford](/algorithms/graph/bellman-ford/) | places × connections |
| | you need it from everywhere to everywhere | [Floyd-Warshall](/algorithms/graph/bellman-ford/) | places³ |
| The fewest moves in a puzzle, or a way with keys, tickets or a tank | what somebody must know to go on | [a node is a state](/algorithms/graph/when-a-node-is-a-state/) | number of states |
| In which order, if some depend on others? | nothing depends on itself | [topological sort](/algorithms/graph/topological-sort/) | places + connections |
| Connect everything as cheaply as possible | | [minimum spanning tree](/algorithms/graph/minimum-spanning-tree/) | connections × `log` |
| Who can get to whom, and back? | the connections go one way | [strongly connected components](/algorithms/graph/strongly-connected-components/) | places + connections |
| Something about a node and all that is below it | it is a tree | [post-order](/algorithms/tree/traversals/): the children first | `n` |
| What do two nodes have in common above them? | it is asked very often | [lowest common ancestor](/algorithms/tree/lowest-common-ancestor/) | `log n` each |
| Are two words the same, apart from order, rotation or case? | what stays the same | [compare only that](/algorithms/string-based/working-with-text/) | length of the word |
| Does this word occur in the text? | | your library, or [KMP](/algorithms/string-based/kmp/) if it must never be slow | length of the text |
| Do thousands of words occur in it? | you know them beforehand | [Aho-Corasick](/algorithms/string-based/aho-corasick/) | length of the text |
| Which long pieces occur twice? | | [Rabin-Karp](/algorithms/string-based/rabin-karp/) | length of the text |
| How similar are two words? | | [edit distance](/algorithms/string-based/distance-metrics/) | length × length |

## Mistakes that bite

- **Beginning with the method.** “That could be dynamic programming.” Perhaps. But first write down the slow way. You need it anyway, as a judge.
- **Listening to the topic.** “A map, so Dijkstra.” If all roads cost the same, breadth-first search is enough. And if the question is which cables to buy, it is a spanning tree.
- **Not multiplying.** Two loops over 300 things are 45,000 steps. No clever method will save anything that a person notices.
- **Using a property that nobody has promised.** The numbers were positive in all the examples that you have seen. That is not the same thing as “always positive”.
- **Sorting something whose order was important.** After sorting, “in a row” means something else. Keep the old places next to the values if you need them.
- **Stopping at the first method that works.** Ask for a second one. If you can say why the first one is better, you have understood both.
- **Testing with the example from the task.** Nearly every wrong method gets that one right. That is why somebody chose it.

## Check yourself

<details class="check">
<summary>The slow way needs 45,000 steps, once per day. What do you do?</summary>
<p>You write it, and go on to something else. That is a few thousandths of a second per day.</p>
</details>

<details class="check">
<summary>Which stretch of days has the largest total? In one version of the task, all numbers are positive, and in the other one, some are negative. What changes?</summary>
<p>If all of them are positive, the answer is the whole list, and there is nothing to compute. The task only makes sense with negative numbers. Then ask at each day: is it better to go on with the stretch that ends yesterday, or to begin again today? That is the idea of <a href="/algorithms/dynamic-programming/along-a-line/">Decisions Along a Line</a>.</p>
</details>

<details class="check">
<summary>“Sort the list first” is good advice very often. Name a question for which it destroys the answer.</summary>
<p>Everything with “in a row”, “the next one” or “before”: the longest stretch, the next warmer day, the first number that appears twice. If you still need to sort, sort pairs of a value and its place.</p>
</details>

<details class="check">
<summary>A task says that there are at most 18 things. Why might somebody write that?</summary>
<p>Because 2¹⁸ is 262,144, and so all selections can be tried. The size is often the best hint in the whole task. For all orders, 18 would already be far too many.</p>
</details>

<details class="check">
<summary>Your quick program and your slow one give different answers for one of a thousand random lists. Which one is wrong?</summary>
<p>You do not know yet. Usually it is the quick one. But look at the example by hand, since the list is short. Sometimes the slow one has a mistake, and sometimes both are right, and the task did not say what to do when two answers are equally good.</p>
</details>

<details class="check">
<summary>Two people solve the same task. One uses a hash table, and the other one sorts and uses two pointers. Who is right?</summary>
<p>Perhaps both. For “which two days cost 20 together?”, the hash table needs one pass and extra memory, and sorting needs a little longer and next to no memory. If the question becomes “at most 20, as close as possible”, only the sorted list can still answer it. So the next question decides, and not the first one.</p>
</details>
