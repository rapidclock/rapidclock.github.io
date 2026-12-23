---
title: Greedy from Zero
kind: technique
description: Take what looks best now, and never look back. Sometimes this is always right, and then nothing is faster. Often it is wrong, and nothing warns you. This page shows what makes the difference, starting from dynamic programming.
level: Beginner
time: 45 min
prereqs:
  - /algorithms/dynamic-programming/from-zero/
next:
  - /algorithms/greedy/find-and-break/
---

## The problem

You have one meeting room, and six groups want it today:

```text
8 ─────────────────────────────────── 17
   9 ─────────── 12
           11 ─────── 13
               12 ─────────── 15
                       14 ─────── 16
                           15 ─────────── 18
```

As many groups as possible should get the room. Whom do you let in?

With dynamic programming, you know how to begin: *take it or leave it*, for each group, and a table. That is right, and it works. But there is a one-line rule that finds the best answer without any table, for this day and for every other one.

There are also at least two other rules that sound just as good, and are wrong.

## Building the idea

### Step 1: Three good ideas

- **Whoever starts first gets the room.** That is 8 to 17, and the day is over. One group.
- **The shortest meeting first.** Two of them take only two hours: 11 to 13, and 14 to 16. After that, nobody else fits in. Two groups.
- **Whoever is finished first.** 9 to 12, then 12 to 15, then 15 to 18. **Three** groups.

All three sound reasonable. If somebody had told you only the second one, you would have believed it. On random days it is right in 97 of 100 cases, so you would not even notice for a long time. *Sounding good is not a reason.*

### Step 2: What is left after the first one?

Why is the third rule better? Look at what remains.

After 9 to 12, the room is free **from 12 o'clock on**. After 11 to 13, it is free from 13 o'clock on. Now compare the two rests of the day. Everything that you can still do from 13 o'clock on, you can also do from 12 o'clock on. The other way round, that is not true.

So whatever somebody plans after a later end, you can do as well. **The first step that ends earliest is never worse than any other first step.** You will never regret it. Such a step is called **safe**.

And after it, the same question is there again, with a shorter day. So the next step is safe for the same reason, and so on until the evening.

### Step 3: A tree with one branch

Put it into the language of dynamic programming. The [note](/algorithms/dynamic-programming/finding-the-state/) says from when on the room is free. The rule tries every group as the next one:

```text
most(free from) = the largest of   1 + most(end of this group)
                  over all groups that start at this time or later
```

But `most(12)` can never be smaller than `most(13)`. You know that *before you have worked them out*. So you do not have to compare anything. Only one of all these branches is worth looking at:

```text
      dynamic programming                    greedy

              ●                                 ●
      ┌───┬───┼───┬───┐                         │
      ●   ●   ●   ●   ●                         ●
     ┌┴┐ ┌┴┐      │                             │
     ●  ●  ●      ●                             ●

   try all of them, and compare       one step, then the next one
```

> **Greedy is dynamic programming in which one branch always wins.**

If only one branch is left, every question is asked once, nothing has to be written down, and the table is gone.

### Step 4: What has to be true?

1. **There is a safe first step.** At least one best solution begins with it. It does not have to be the only best one.
2. **What is left is the same problem, only smaller.** You know this one from dynamic programming.

The second point is the same for both. The first one is what makes the difference, and you have to *show* it. If you cannot, take the table.

### Step 5: The same rule can be right and wrong

"Always take the largest coin that fits." With the coins of the euro, 1, 2, 5, 10, 20 and 50, that is always right. This is how everybody pays. With coins of 1, 3 and 4, it is wrong for 6: 4 + 1 + 1 instead of 3 + 3.

And with **1, 5, 10, 20 and 25**, it goes well for a long time. 39 cents are fine. At 40, it is wrong: 25 + 10 + 5 instead of 20 + 20.

So greedy is not right or wrong "in itself". It depends on the *problem*, and sometimes on the numbers. A small change, and the rule breaks without any warning.

### Step 6: The shape of the program

Nearly all greedy programs look like this:

```python
for thing in sorted(things, key=rule):
    if it_fits(thing):
        take(thing)
```

Sort once, walk through once. That is why greedy programs are so short and so fast. All the difficulty sits in a single word, `rule`.

In Python, `rule` is a small function. It gets one thing and gives back a number, and the thing with the smallest number comes first. For the meetings, it is `lambda m: m[1]`. That is a function without a name: it gets a meeting `m`, a pair of start and end, and gives back `m[1]`, the end. If the largest should come first, give back the number with a minus.

### Step 7: Dynamic programming and greedy side by side

| | Dynamic programming | Greedy |
| --- | --- | --- |
| At each step | tries all choices | makes one choice |
| Needs | the answers to smaller questions *first* | only a rule |
| Looks back? | compares, then decides | never |
| Is it right? | yes, if the note is right | only if the step is safe |
| Speed | fields × looks | mostly just sorting |
| The hard part | finding the note | finding the rule, and showing that it is safe |

### Step 8: Seen from another side

**A hiker in the fog.** You want to reach the highest point, but you can see only the next few metres. So you always walk uphill. On a mountain with one summit, that always works. On a mountain with several, you end up on some small hill, and everything around you goes down. Dynamic programming has the map. Greedy has only the slope under its feet, and it needs a mountain with one summit.

**Regret.** After each step, ask: *could I ever be sorry about this?* Try hard to imagine a situation in which you are. If you find one, you have a counterexample, and the rule is dead. If you find out *why* there can be none, that is the proof. The next two pages do nothing else.

### The recipe card

The card has other lines here than in the last section. The most important one is the second.

<div class="recipe" markdown="1">

| Recipe card | One room |
| --- | --- |
| Rule | of all groups that still fit, take the one that is finished first |
| Why it is safe | it leaves at least as much of the day as any other |
| What is left | the same question, from the end of this group on |
| Tested | on 1,000 random days, never worse than the table |
| Cost | sorting, `O(n log n)`, then one walk |

</div>

## What people get wrong

- **"Greedy means: take the largest."** The rule can be anything. Here it is "the earliest end", which has nothing to do with size.
- **"It is right for my example."** "The shortest first" is right on 973 of 1,000 random days. That does not make it right.
- **"Greedy is a rough version, and gives you nearly the best."** If the step is safe, the result is exactly the best. If it is not, the result can be as bad as you like.
- **"I only have to find the right rule."** For many problems there is none. The bag from the flea market is one of them.
- **"Dynamic programming is always safer, so I take it always."** Safer, yes. But to pay a million euros in coins, the table needs 100 million fields, one for each cent. "The largest first" needs eight divisions, one for each coin.

## Try it yourself

{% include viz.html type="greedy" %}

1. Run all three rules. At which step do the first two make their mistake?
2. Change the meetings so that **is shortest** finds the best answer too.
3. Now find a day with only three meetings on which **is shortest** is wrong.

## In code

`ends_first` is the whole algorithm. Below it, the same thing as a recursion, so that you can see the single branch. The rest is the judge: a dynamic program that is certainly right, and 1,000 random days.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache

Meeting = tuple[int, int]  # start, end


def ends_first(meetings: list[Meeting]) -> list[Meeting]:
    chosen, free_from = [], 0
    for start, end in sorted(meetings, key=lambda m: m[1]):
        if start >= free_from:  # it fits: take it, and never look back
            chosen.append((start, end))
            free_from = end
    return chosen


def ends_first_recursive(meetings: list[Meeting], free_from: int = 0) -> list[Meeting]:
    """The same as a question about a smaller problem. There is only ONE smaller problem."""
    possible = [m for m in meetings if m[0] >= free_from]
    if not possible:
        return []
    first = min(possible, key=lambda m: m[1])
    return [first] + ends_first_recursive(possible, first[1])


def by_rule(meetings: list[Meeting], key) -> int:
    chosen: list[Meeting] = []
    for start, end in sorted(meetings, key=key):
        if all(end <= s or e <= start for s, e in chosen):
            chosen.append((start, end))
    return len(chosen)


def best(meetings: list[Meeting]) -> int:
    """Dynamic programming, as the judge: with or without the next meeting, for each one."""
    meetings = sorted(meetings)

    @cache
    def most(i: int, free_from: int) -> int:
        if i == len(meetings):
            return 0
        start, end = meetings[i]
        without = most(i + 1, free_from)
        return max(without, 1 + most(i + 1, end)) if start >= free_from else without

    return most(0, 0)


if __name__ == "__main__":
    day = [(8, 17), (9, 12), (11, 13), (12, 15), (14, 16), (15, 18)]
    print("ends first:", *(f"{start}-{end}" for start, end in ends_first(day)))
    rules = {
        "ends first": lambda m: (m[1], m[0]),
        "starts first": lambda m: (m[0], m[1]),
        "is shortest": lambda m: (m[1] - m[0], m[0]),
    }
    x, wrong = 1, {rule: 0 for rule in rules}
    for _ in range(1000):
        some = []
        for _ in range(7):
            # home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647
            start = x // 1000 % 20
            some.append((start, start + 1 + x // 100000 % 6))
        assert ends_first(some) == ends_first_recursive(some)
        for rule, key in rules.items():
            wrong[rule] += by_rule(some, key) < best(some)
    for rule, count in wrong.items():
        print(f"{rule}: not the best on {count} of 1000 random days")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

type Meeting = (u32, u32); // start, end
type Rule = fn(&Meeting) -> (u32, u32); // what to sort by

fn ends_first(meetings: &[Meeting]) -> Vec<Meeting> {
    let mut sorted = meetings.to_vec();
    sorted.sort_by_key(|m| m.1);
    let (mut chosen, mut free_from) = (vec![], 0);
    for (start, end) in sorted {
        if start >= free_from {
            chosen.push((start, end)); // it fits: take it, and never look back
            free_from = end;
        }
    }
    chosen
}

/// The same as a question about a smaller problem. There is only ONE smaller problem.
fn ends_first_recursive(meetings: &[Meeting], free_from: u32) -> Vec<Meeting> {
    let possible = meetings.iter().copied().filter(|m| m.0 >= free_from);
    let Some(first) = possible.min_by_key(|m| m.1) else {
        return vec![];
    };
    let mut chosen = vec![first];
    chosen.extend(ends_first_recursive(meetings, first.1));
    chosen
}

fn by_rule(meetings: &[Meeting], rule: Rule) -> u32 {
    let mut sorted = meetings.to_vec();
    sorted.sort_by_key(rule);
    let mut chosen: Vec<Meeting> = vec![];
    for (start, end) in sorted {
        if chosen.iter().all(|&(s, e)| end <= s || e <= start) {
            chosen.push((start, end));
        }
    }
    chosen.len() as u32
}

/// Dynamic programming, as the judge: with or without the next meeting, for each one.
fn best(
    sorted: &[Meeting],
    i: usize,
    free_from: u32,
    known: &mut HashMap<(usize, u32), u32>,
) -> u32 {
    if i == sorted.len() {
        return 0;
    }
    if let Some(&answer) = known.get(&(i, free_from)) {
        return answer;
    }
    let (start, end) = sorted[i];
    let mut answer = best(sorted, i + 1, free_from, known);
    if start >= free_from {
        answer = answer.max(1 + best(sorted, i + 1, end, known));
    }
    known.insert((i, free_from), answer);
    answer
}

fn main() {
    let day = [(8, 17), (9, 12), (11, 13), (12, 15), (14, 16), (15, 18)];
    let chosen: Vec<String> = ends_first(&day)
        .iter()
        .map(|(s, e)| format!("{s}-{e}"))
        .collect();
    println!("ends first: {}", chosen.join(" "));
    let rules: [(&str, Rule); 3] = [
        ("ends first", |m| (m.1, m.0)),
        ("starts first", |m| (m.0, m.1)),
        ("is shortest", |m| (m.1 - m.0, m.0)),
    ];
    let (mut x, mut wrong) = (1u64, [0; 3]);
    for _ in 0..1000 {
        let mut some = vec![];
        for _ in 0..7 {
            // home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647;
            let start = (x / 1000 % 20) as u32;
            some.push((start, start + 1 + (x / 100000 % 6) as u32));
        }
        assert_eq!(ends_first(&some), ends_first_recursive(&some, 0));
        some.sort();
        let most = best(&some, 0, 0, &mut HashMap::new());
        for (i, (_, rule)) in rules.iter().enumerate() {
            wrong[i] += (by_rule(&some, *rule) < most) as u32;
        }
    }
    for ((name, _), count) in rules.iter().zip(wrong) {
        println!("{name}: not the best on {count} of 1000 random days");
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import (
	"cmp"
	"fmt"
	"slices"
)

type meeting struct{ start, end int }

func endsFirst(meetings []meeting) (chosen []meeting) {
	sorted := slices.Clone(meetings)
	slices.SortStableFunc(sorted, func(a, b meeting) int { return a.end - b.end })
	freeFrom := 0
	for _, m := range sorted {
		if m.start >= freeFrom { // it fits: take it, and never look back
			chosen = append(chosen, m)
			freeFrom = m.end
		}
	}
	return chosen
}

// endsFirstRecursive asks about a smaller problem. There is only ONE smaller problem.
func endsFirstRecursive(meetings []meeting, freeFrom int) []meeting {
	first := meeting{end: -1}
	for _, m := range meetings {
		if m.start >= freeFrom && (first.end == -1 || m.end < first.end) {
			first = m
		}
	}
	if first.end == -1 {
		return nil
	}
	return append([]meeting{first}, endsFirstRecursive(meetings, first.end)...)
}

type rule struct {
	name    string
	compare func(a, b meeting) int
}

func byRule(meetings []meeting, r rule) int {
	sorted := slices.Clone(meetings)
	slices.SortStableFunc(sorted, r.compare)
	var chosen []meeting
	for _, m := range sorted {
		clash := func(c meeting) bool { return m.start < c.end && c.start < m.end }
		if !slices.ContainsFunc(chosen, clash) {
			chosen = append(chosen, m)
		}
	}
	return len(chosen)
}

// best is dynamic programming, as the judge: with or without the next meeting, for each one.
func best(meetings []meeting) int {
	sorted := slices.Clone(meetings)
	slices.SortFunc(sorted, func(a, b meeting) int { return a.start - b.start })
	known := map[[2]int]int{}
	var most func(i, freeFrom int) int
	most = func(i, freeFrom int) int {
		if i == len(sorted) {
			return 0
		}
		if answer, ok := known[[2]int{i, freeFrom}]; ok {
			return answer
		}
		answer := most(i+1, freeFrom)
		if sorted[i].start >= freeFrom {
			answer = max(answer, 1+most(i+1, sorted[i].end))
		}
		known[[2]int{i, freeFrom}] = answer
		return answer
	}
	return most(0, 0)
}

func main() {
	day := []meeting{{8, 17}, {9, 12}, {11, 13}, {12, 15}, {14, 16}, {15, 18}}
	fmt.Print("ends first:")
	for _, m := range endsFirst(day) {
		fmt.Printf(" %d-%d", m.start, m.end)
	}
	fmt.Println()
	rules := []rule{
		{"ends first", func(a, b meeting) int { return cmp.Or(a.end-b.end, a.start-b.start) }},
		{"starts first", func(a, b meeting) int { return cmp.Or(a.start-b.start, a.end-b.end) }},
		{"is shortest", func(a, b meeting) int {
			return cmp.Or((a.end-a.start)-(b.end-b.start), a.start-b.start)
		}},
	}
	x, wrong := 1, make([]int, len(rules))
	for range 1000 {
		var some []meeting
		for range 7 {
			// home-made random numbers, the same in all three languages
			x = x * 48271 % 2147483647
			start := x / 1000 % 20
			some = append(some, meeting{start, start + 1 + x/100000%6})
		}
		if !slices.Equal(endsFirst(some), endsFirstRecursive(some, 0)) {
			panic("they disagree")
		}
		for i, r := range rules {
			if byRule(some, r) < best(some) {
				wrong[i]++
			}
		}
	}
	for i, r := range rules {
		fmt.Printf("%s: not the best on %d of 1000 random days\n", r.name, wrong[i])
	}
}
```

{% endraw %}

</div>
</div>

```text
ends first: 9-12 12-15 15-18
ends first: not the best on 0 of 1000 random days
starts first: not the best on 128 of 1000 random days
is shortest: not the best on 27 of 1000 random days
```

## Put it to work

### When may you pay with the largest coin?

The table from [Dynamic Programming from Zero](/algorithms/dynamic-programming/from-zero/) is the judge. For three countries, it checks all amounts up to 1,000.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def largest_first(coins: list[int], amount: int) -> list[int]:
    used = []
    for coin in sorted(coins, reverse=True):
        while coin <= amount:
            used.append(coin)
            amount -= coin
    return used


def fewest(coins: list[int], most: int) -> list[int]:
    """The table from the dynamic programming section, as the judge."""
    table = [0]
    for amount in range(1, most + 1):
        table.append(1 + min(table[amount - coin] for coin in coins if coin <= amount))
    return table


if __name__ == "__main__":
    for coins in ([1, 2, 5, 10, 20, 50], [1, 3, 4], [1, 5, 10, 20, 25]):
        table = fewest(coins, 1000)
        wrong = [amount for amount in range(1001) if len(largest_first(coins, amount)) > table[amount]]
        print(*coins, end=": ")
        if wrong:
            first = wrong[0]
            print(f"wrong for {len(wrong)} of 1000 amounts, first for {first}:", *largest_first(coins, first))
        else:
            print("always right up to 1000")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn largest_first(coins: &[usize], mut amount: usize) -> Vec<usize> {
    let mut used = vec![];
    for &coin in coins.iter().rev() {
        // the coins are sorted
        while coin <= amount {
            used.push(coin);
            amount -= coin;
        }
    }
    used
}

/// The table from the dynamic programming section, as the judge.
fn fewest(coins: &[usize], most: usize) -> Vec<usize> {
    let mut table = vec![0];
    for amount in 1..=most {
        let fitting = coins.iter().filter(|&&coin| coin <= amount);
        table.push(1 + fitting.map(|coin| table[amount - coin]).min().unwrap());
    }
    table
}

fn show(items: &[usize]) -> String {
    let words: Vec<String> = items.iter().map(|i| i.to_string()).collect();
    words.join(" ")
}

fn main() {
    for coins in [
        vec![1, 2, 5, 10, 20, 50],
        vec![1, 3, 4],
        vec![1, 5, 10, 20, 25],
    ] {
        let table = fewest(&coins, 1000);
        let is_wrong = |&amount: &usize| largest_first(&coins, amount).len() > table[amount];
        let wrong: Vec<usize> = (0..=1000).filter(is_wrong).collect();
        print!("{}: ", show(&coins));
        match wrong.first() {
            Some(&first) => println!(
                "wrong for {} of 1000 amounts, first for {first}: {}",
                wrong.len(),
                show(&largest_first(&coins, first))
            ),
            None => println!("always right up to 1000"),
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

func largestFirst(coins []int, amount int) (used []int) {
	for _, coin := range slices.Backward(coins) { // the coins are sorted
		for coin <= amount {
			used = append(used, coin)
			amount -= coin
		}
	}
	return used
}

// fewest is the table from the dynamic programming section, as the judge.
func fewest(coins []int, most int) []int {
	table := make([]int, most+1)
	for amount := 1; amount <= most; amount++ {
		table[amount] = math.MaxInt
		for _, coin := range coins {
			if coin <= amount {
				table[amount] = min(table[amount], 1+table[amount-coin])
			}
		}
	}
	return table
}

func show(items []int) string { return strings.Trim(fmt.Sprint(items), "[]") }

func main() {
	for _, coins := range [][]int{{1, 2, 5, 10, 20, 50}, {1, 3, 4}, {1, 5, 10, 20, 25}} {
		var wrong []int
		for amount, best := range fewest(coins, 1000) {
			if len(largestFirst(coins, amount)) > best {
				wrong = append(wrong, amount)
			}
		}
		fmt.Print(show(coins), ": ")
		if len(wrong) > 0 {
			first := show(largestFirst(coins, wrong[0]))
			fmt.Printf("wrong for %d of 1000 amounts, first for %d: %s\n", len(wrong), wrong[0], first)
		} else {
			fmt.Println("always right up to 1000")
		}
	}
}
```

{% endraw %}

</div>
</div>

```text
1 2 5 10 20 50: always right up to 1000
1 3 4: wrong for 249 of 1000 amounts, first for 6: 4 1 1
1 5 10 20 25: wrong for 195 of 1000 amounts, first for 40: 25 10 5
```

## How to recognise it

- **"As many as possible", "as few as possible"**, and there is a natural way to put the things in order.
- **After one choice, the same problem is left,** and you can say in *one sentence* why no other first step leaves more.
- **The input is large:** 100,000 things and more.

These are reasons to *suspect* greedy, and nothing more. What to do with a suspicion is the subject of the next page: try to break it.

## Check yourself

<details class="check">
<summary>A seventh group wants the room from 13 to 14. Whom does the rule let in now?</summary>
<p>9 to 12, then 13 to 14, because it ends before 12 to 15 does. Then 14 to 16. It is still three groups.</p>
</details>

<details class="check">
<summary>Two groups are finished at the same time. Which one do you take?</summary>
<p>It makes no difference. The rest of the day is the same.</p>
</details>

<details class="check">
<summary>Now every group pays a different price, and you want as much money as possible. Is the rule still safe?</summary>
<p>No. The later end may bring much more money, and then you would regret the early one. That is take it or leave it, as in Decisions Along a Line.</p>
</details>

<details class="check">
<summary>With coins of 1, 3 and 4, which is the next amount after 6 where “largest first” is wrong?</summary>
<p>10. It pays 4 + 4 + 1 + 1, but 4 + 3 + 3 is one coin less. For 9, both ways need three coins.</p>
</details>

<details class="check">
<summary>Why does a greedy program need no notebook?</summary>
<p>A notebook helps when the same question comes back from several branches. Here there is only one branch, so every question comes up once.</p>
</details>

## Practice

For each one: what is the rule, and why will you never regret the first step? One sentence is enough. Compare yours with the reasons in the solutions.

1. **Biscuits.** Four children want at least 4, 2, 7 and 3 g of biscuit. There are biscuits of 3, 5, 1 and 3 g, one for each child at most. How many children can you make happy? (3)
2. **Filling stations.** With a full tank, you get 400 km far. The stations are at 150, 300, 420, 700 and 900 km, and the goal is at 1,100. Where do you stop, if you want to stop as rarely as possible? (300 and 700)
3. **Wheat without cleaning.** Prices 3 6 2 7 8 1 5. You may hold one load at a time, and buy and sell as often as you like, even on the same day. (13)
4. **Cancel meetings.** How many of the six groups above have to be sent away, so that the rest fits into one room? (3)
5. **Boats for two.** A boat carries at most two people and 100 kg. The people weigh 50, 90, 60, 40, 70 and 30 kg. How few boats are enough? (4)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The child with the smallest wish, and the smallest biscuit that is enough. A larger one may be needed later.</p>
<p><strong>2.</strong> Drive as far as you can. Whoever stops earlier is behind you after the stop.</p>
<p><strong>3.</strong> A long rise is the sum of its small rises.</p>
<p><strong>4.</strong> To send away as few as possible means to keep as many as possible.</p>
<p><strong>5.</strong> The heaviest person needs a boat in any case. Who may come along? If even the lightest one is too heavy, nobody can.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions, and the reasons</summary>

1. **Biscuits.** Suppose that a plan gives the child with the smallest wish a larger biscuit than necessary. Swap it for the smallest one that is enough. If another child had that one, this child gets the larger one now, and is still happy.
2. **Filling stations.** Whoever stops earlier drives on with the same full tank, but behind you. So nobody is ever further than you after the same number of stops.
3. **Wheat.** Whatever you do, your gain is a sum of daily changes. Nobody can get more than all the rises and none of the falls, and that is exactly what you get.
4. **Meetings.** The number of groups is fixed. So the fewest that are sent away and the most that are kept belong to the same plan.
5. **Boats.** Suppose that Kim goes with the heaviest person, and the lightest one goes with Lou. Swap Kim and the lightest one. Kim fitted in with the heaviest person of all, so Kim fits in with Lou as well.

```python
def biscuits(wishes: list[int], sizes: list[int]) -> int:  # 1. the smallest biscuit that is enough
    happy = 0
    wishes = sorted(wishes)
    for size in sorted(sizes):
        if happy < len(wishes) and size >= wishes[happy]:
            happy += 1
    return happy


def refuel(stations: list[int], goal: int, tank: int) -> list[int]:  # 2. stop as late as possible
    stops, at = [], 0
    for here, after in zip(stations, stations[1:] + [goal]):
        if after - at > tank:
            stops.append(here)
            at = here
    return stops


def rises(prices: list[int]) -> int:  # 3. every rise counts
    return sum(max(0, b - a) for a, b in zip(prices, prices[1:]))


def cancel(meetings: list[tuple[int, int]]) -> int:  # 4. all of them, minus as many as possible
    kept, free_from = 0, 0
    for start, end in sorted(meetings, key=lambda m: m[1]):
        if start >= free_from:
            kept, free_from = kept + 1, end
    return len(meetings) - kept


def boats(weights: list[int], limit: int) -> int:  # 5. the heaviest takes the lightest, if that works
    weights = sorted(weights)
    light, heavy, count = 0, len(weights) - 1, 0
    while light <= heavy:
        if weights[light] + weights[heavy] <= limit:
            light += 1
        heavy -= 1
        count += 1
    return count


if __name__ == "__main__":
    print(biscuits([4, 2, 7, 3], [3, 5, 1, 3]))  # 3
    print(refuel([150, 300, 420, 700, 900], 1100, 400))  # [300, 700]
    print(rises([3, 6, 2, 7, 8, 1, 5]))  # 13
    print(cancel([(8, 17), (9, 12), (11, 13), (12, 15), (14, 16), (15, 18)]))  # 3
    print(boats([50, 90, 60, 40, 70, 30], 100))  # 4
```

</details>
