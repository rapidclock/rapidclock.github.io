---
title: Find a Rule, Then Break It
kind: technique
description: Collect every rule that could be right, and then try to destroy them all. A small program does it for you, and it shows you the smallest example on which a rule fails. What survives is not proven yet, but most wrong ideas die here within a minute.
level: Beginner
time: 45 min
prereqs:
  - /algorithms/greedy/from-zero/
next:
  - /algorithms/greedy/proving/
---

## The problem

You suspect that a problem is greedy. But *which* rule? For the meetings, there are at least four that sound good:

- whoever **starts first**;
- whoever is **shortest**;
- whoever has the **fewest conflicts** with others;
- whoever **ends first**.

Now somebody tests the third one on 400,000 random days with seven meetings each, and it is never wrong. It must be right, then?

It is not. There is a day with 11 meetings on which it loses. If the random days had 20 or 30 meetings, you would find a mistake now and then. But looking at such a day, nobody can see *why* the rule fails.

You need a better way to hunt. You also need to know what it means if the hunt finds nothing.

## Building the idea

### Step 1: Collect rules

Do not wait for inspiration. Make a list, like this:

1. **Sort by everything there is.** Write down every property of a thing, such as its beginning, end, length, weight, value. Each one upwards and downwards. Then the combinations: sums, differences, value *per* kilogram.
2. **What leaves the most?** After the first step, what remains? The rule that leaves the most freedom is a hot candidate. That is how "ends first" was found.
3. **What cannot be avoided?** The heaviest person needs a boat in any case. The first hole has to be covered by *something*. Begin there, and do the best with it.
4. **As late as possible.** Refuel at the last station that you can reach. Do the job on the last day that is allowed.
5. **What counts the most?** In a number, the first digit is worth more than all the others together. So first make that one as good as possible, then the next one.
6. **Ask the judge.** Let a slow program that tries everything print its best solutions for tiny examples. By what are they sorted? This often shows you a rule that you would never have thought of.

### Step 2: Attack by hand

Now change sides. You are not a friend of the rule any more. You are its **enemy**, and you may build the example. These attacks find most mistakes in a minute:

| Attack | Against "the shortest first" |
| --- | --- |
| One thing that is **gigantic** | a meeting that lasts all day: harmless here |
| One small thing **in the middle of two** good ones | 0 to 3, **2 to 4**, 3 to 6: broken |
| **Equal** things: which one is taken then? | 0 to 2, 1 to 3, 2 to 4: depends on luck |
| The last one **just does not fit** | important for bags and boats |
| Run it **backwards**, from the end to the beginning | does the rule still find *equally many*? |

### Step 3: Let the machine hunt

By hand, you find what you think of. A program finds what you do *not* think of. But do not let it guess at random. Let it go through **all** examples, **the smallest ones first**:

```python
for count in range(1, most + 1):
    for day in combinations_with_replacement(possible, count):
        if len(greedy(day, rule)) < best(day):
            return day
```

First all days with one meeting, then all with two, and so on. The same meeting may come twice, because two groups can want the same time. With six hours and up to four meetings, there are only 12,649 days. If two meetings are equally good for a rule, it takes the one that ends first. This is what comes out:

```text
starts first       0 ────────── 3
                       1 ── 2
                            2 ── 3         1 instead of 2

is shortest        0 ────────── 3
                            2 ──────── 4
                                 3 ──────── 5         1 instead of 2

fewest conflicts   nothing found
ends first         nothing found
```

Two rules are dead. Because it is the *smallest* example, you see at once why. A random find with nine meetings would only have told you *that* it is wrong.

### Step 4: Surviving is not a proof

Two rules are left, and one of them is wrong all the same. How do you find that out? By thinking about **what the rule looks at**.

It looks at the number of conflicts. So build a trap out of exactly that:

> Let the rule love something that is bad, and hate something that is good.

The four meetings in the first line are the best plan. The meeting from 5 to 7 destroys two of them. It is bad. But it collides with only two others, which sounds good to the rule.

```text
the best four:      0 ─── 3   3 ─── 6   6 ─── 9   9 ─── 12
bad, 2 conflicts:                  5 ─── 7
three times:              2 ─── 4
three times:                                 8 ─── 10
```

Now make the good ones look worse. Three meetings from 2 to 4 give the first two good ones three more conflicts each. Three meetings from 8 to 10 do the same with the other two. So the rule takes 5 to 7 first, and after that, only two more fit. **3 instead of 4.**

The hunt could not find this, because it stopped at four meetings. So if a hunt finds nothing, you know exactly one thing: *there is no small counterexample*. That is a good sign. It is not a proof.

### Step 5: Two properties are a warning

Look at which problems stay greedy and which do not:

| One property | A second one is added |
| --- | --- |
| Meetings that all count the same: only the **end** matters | Each one pays a different **price** |
| A bag with things of the same weight: only the **value** matters | Different **weights** |
| Lamps, each needs a different amount of cable | You may also save something with each |

When things differ in two ways that pull in *different directions*, there is no single order that is right for both. Then the rule usually breaks, and you need a table. Sometimes, a quotient or a sum makes one out of two properties. That is rare, and it has a page of its own, [The Right Order](/algorithms/greedy/the-right-order/).

### Step 6: When a test *is* a proof

For coins, there is something special. If "the largest first" is wrong at all, then it is already wrong for some amount **below the sum of the two largest coins**. So you have to check only a few amounts, and then you know it for *all* of them. This was proven by Dexter Kozen and Shmuel Zaks in 1994.

For the euro coins, from 1 to 200 cents, checking up to 300 *cents* is enough: always right. The old British coins of 1, 3, 6, 12, 24 and 30 pence were not so good. For 48 pence, people paid 30 + 12 + 6, although 24 + 24 was possible.

### Step 7: Seen from another side

**A game against an enemy.** You must say your rule first. Then the enemy builds the day. They know exactly what you will do, and want to embarrass you. If you are the enemy, what do you build? People who play this game with themselves, and really want to win as the enemy, find mistakes much faster than people who look for confirmation.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The hunt |
| --- | --- |
| Collect | sort by every property, up and down. What leaves the most? What cannot be avoided? |
| Attack | gigantic, in the middle, equal, just does not fit, backwards |
| Hunt | all examples, the smallest first, against a judge that tries everything |
| Trap | make a bad thing look good to the rule, and a good one look bad |
| Broken | the rule is dead. Try the next one. If none is left: a table. Keep the example, it [shows you the table](/algorithms/greedy/the-whole-path/) |
| Survived | now you have to [prove](/algorithms/greedy/proving/) it |

</div>

## What people get wrong

- **"It was right on 400,000 random days."** So was a wrong rule. Random days hardly ever look like a trap.
- **"This counterexample is only an exception."** One is enough. A rule that is wrong *once* is no rule.
- **"The rule is broken, so greedy does not work here."** Only *this* rule is broken. Go through your list first.
- **"I test it with large examples."** With large ones, you see that something is wrong. With small ones, you see *why*.
- **"With equal things, it makes no difference which one I take."** Often true, sometimes deadly. What happens in a tie is a part of the rule.

## Try it yourself

{% include viz.html type="rule-lab" %}

1. Choose **is shortest**, and look at the example. Then let the machine **hunt for a counterexample**. Which one is easier to understand?
2. Do the same with **starts first**.
3. Choose **has the fewest conflicts**, and hunt. Then switch on the **trap**. Which meeting is taken first, and which two does it destroy?
4. Try to break **ends first**, by hand. What stops you?

## In code

Four rules, one judge, and a hunt. You can use `smallest_counterexample` for any other problem, if you replace the examples, the rule and the judge.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import combinations_with_replacement

Meeting = tuple[int, int]  # start, end


def clash(a: Meeting, b: Meeting) -> bool:
    return a[0] < b[1] and b[0] < a[1]


def conflicts(m: Meeting, others: list[Meeting]) -> int:
    return sum(clash(m, other) for other in others)


RULES = {
    "starts first": lambda m, left: m[0],
    "is shortest": lambda m, left: m[1] - m[0],
    "fewest conflicts": conflicts,
    "ends first": lambda m, left: m[1],
}


def greedy(meetings: list[Meeting], rule) -> list[Meeting]:
    chosen, left = [], list(meetings)
    while left:
        m = min(left, key=lambda m: (rule(m, left), m[1], m[0]))
        chosen.append(m)
        left = [other for other in left if not clash(m, other)]  # m itself goes, too
    return chosen


def best(meetings: list[Meeting]) -> int:
    """The judge. It tries both, for each meeting. Slow, and beyond all doubt."""
    if not meetings:
        return 0
    first, rest = meetings[0], meetings[1:]
    return max(best(rest), 1 + best([m for m in rest if not clash(first, m)]))


def smallest_counterexample(rule, hours: int, most: int) -> tuple[Meeting, ...] | None:
    """All days with 1 meeting, then all with 2, and so on. So the first find is a smallest one."""
    possible = [(s, e) for s in range(hours) for e in range(s + 1, hours + 1)]
    for count in range(1, most + 1):
        for day in combinations_with_replacement(possible, count):
            if len(greedy(list(day), rule)) < best(list(day)):
                return day
    return None


if __name__ == "__main__":
    for name, rule in RULES.items():
        day = smallest_counterexample(rule, hours=6, most=4)
        text = "nothing found" if day is None else " ".join(f"{s}-{e}" for s, e in day)
        print(f"{name}: {text}")
    trap = [(0, 3), (3, 6), (6, 9), (9, 12), (5, 7)] + [(2, 4)] * 3 + [(8, 10)] * 3
    print("the trap: fewest conflicts", len(greedy(trap, conflicts)), "best", best(trap))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Meeting = (u32, u32); // start, end
type Rule = fn(&Meeting, &[Meeting]) -> u32;

fn clash(a: &Meeting, b: &Meeting) -> bool {
    a.0 < b.1 && b.0 < a.1
}

fn conflicts(m: &Meeting, others: &[Meeting]) -> u32 {
    others.iter().filter(|other| clash(m, other)).count() as u32
}

const RULES: [(&str, Rule); 4] = [
    ("starts first", |m, _| m.0),
    ("is shortest", |m, _| m.1 - m.0),
    ("fewest conflicts", conflicts),
    ("ends first", |m, _| m.1),
];

fn greedy(meetings: &[Meeting], rule: Rule) -> usize {
    let (mut chosen, mut left) = (0, meetings.to_vec());
    while let Some(&m) = left.iter().min_by_key(|m| (rule(m, &left), m.1, m.0)) {
        chosen += 1;
        left.retain(|other| !clash(&m, other)); // m itself goes, too
    }
    chosen
}

/// The judge. It tries both, for each meeting. Slow, and beyond all doubt.
fn best(meetings: &[Meeting]) -> usize {
    let Some((first, rest)) = meetings.split_first() else {
        return 0;
    };
    let fitting: Vec<Meeting> = rest.iter().copied().filter(|m| !clash(first, m)).collect();
    best(rest).max(1 + best(&fitting))
}

/// Adds `count` more meetings to the day in every possible way, until the rule fails.
/// The same meeting may come twice.
fn extend(day: &mut Vec<Meeting>, possible: &[Meeting], count: usize, rule: Rule) -> bool {
    if count == 0 {
        return greedy(day, rule) < best(day);
    }
    for (i, &m) in possible.iter().enumerate() {
        day.push(m);
        if extend(day, &possible[i..], count - 1, rule) {
            return true;
        }
        day.pop();
    }
    false
}

/// All days with 1 meeting, then all with 2, and so on. So the first find is a smallest one.
fn smallest_counterexample(rule: Rule, hours: u32, most: usize) -> Option<Vec<Meeting>> {
    let possible: Vec<Meeting> = (0..hours)
        .flat_map(|s| (s + 1..=hours).map(move |e| (s, e)))
        .collect();
    let mut day = vec![];
    (1..=most)
        .any(|count| extend(&mut day, &possible, count, rule))
        .then_some(day)
}

fn main() {
    for (name, rule) in RULES {
        let text = match smallest_counterexample(rule, 6, 4) {
            None => "nothing found".to_string(),
            Some(day) => day
                .iter()
                .map(|(s, e)| format!("{s}-{e}"))
                .collect::<Vec<_>>()
                .join(" "),
        };
        println!("{name}: {text}");
    }
    let mut trap = vec![(0, 3), (3, 6), (6, 9), (9, 12), (5, 7)];
    trap.extend([(2, 4), (2, 4), (2, 4), (8, 10), (8, 10), (8, 10)]);
    println!(
        "the trap: fewest conflicts {} best {}",
        greedy(&trap, conflicts),
        best(&trap)
    );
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

func clash(a, b meeting) bool { return a.start < b.end && b.start < a.end }

func conflicts(m meeting, others []meeting) (count int) {
	for _, other := range others {
		if clash(m, other) {
			count++
		}
	}
	return count
}

type rule func(m meeting, left []meeting) int

func greedy(meetings []meeting, r rule) (chosen int) {
	left := slices.Clone(meetings)
	for len(left) > 0 {
		m := slices.MinFunc(left, func(a, b meeting) int {
			return cmp.Or(r(a, left)-r(b, left), a.end-b.end, a.start-b.start)
		})
		chosen++
		left = slices.DeleteFunc(left, func(other meeting) bool { return clash(m, other) }) // m itself goes, too
	}
	return chosen
}

// best is the judge. It tries both, for each meeting. Slow, and beyond all doubt.
func best(meetings []meeting) int {
	if len(meetings) == 0 {
		return 0
	}
	first, rest := meetings[0], meetings[1:]
	var fitting []meeting
	for _, m := range rest {
		if !clash(first, m) {
			fitting = append(fitting, m)
		}
	}
	return max(best(rest), 1+best(fitting))
}

// extend adds count more meetings to the day in every possible way, until the rule fails.
// The same meeting may come twice.
func extend(day, possible []meeting, count int, r rule) []meeting {
	if count == 0 {
		if greedy(day, r) < best(day) {
			return day
		}
		return nil
	}
	for i, m := range possible {
		if found := extend(append(slices.Clone(day), m), possible[i:], count-1, r); found != nil {
			return found
		}
	}
	return nil
}

// smallestCounterexample tries all days with 1 meeting, then all with 2, and so on.
// So the first find is a smallest one.
func smallestCounterexample(r rule, hours, most int) []meeting {
	var possible []meeting
	for s := range hours {
		for e := s + 1; e <= hours; e++ {
			possible = append(possible, meeting{s, e})
		}
	}
	for count := 1; count <= most; count++ {
		if found := extend(nil, possible, count, r); found != nil {
			return found
		}
	}
	return nil
}

func main() {
	rules := []struct {
		name string
		rule rule
	}{
		{"starts first", func(m meeting, _ []meeting) int { return m.start }},
		{"is shortest", func(m meeting, _ []meeting) int { return m.end - m.start }},
		{"fewest conflicts", conflicts},
		{"ends first", func(m meeting, _ []meeting) int { return m.end }},
	}
	for _, r := range rules {
		fmt.Print(r.name, ":")
		day := smallestCounterexample(r.rule, 6, 4)
		if day == nil {
			fmt.Print(" nothing found")
		}
		for _, m := range day {
			fmt.Printf(" %d-%d", m.start, m.end)
		}
		fmt.Println()
	}
	trap := []meeting{{0, 3}, {3, 6}, {6, 9}, {9, 12}, {5, 7}}
	trap = append(trap, meeting{2, 4}, meeting{2, 4}, meeting{2, 4}, meeting{8, 10}, meeting{8, 10}, meeting{8, 10})
	fmt.Println("the trap: fewest conflicts", greedy(trap, conflicts), "best", best(trap))
}
```

{% endraw %}

</div>
</div>

```text
starts first: 0-3 1-2 2-3
is shortest: 0-3 2-4 3-5
fewest conflicts: nothing found
ends first: nothing found
the trap: fewest conflicts 3 best 4
```

## Put it to work

### Is this money any good?

Thanks to Step 6, this little program does not only test a currency. It decides about it once and for all.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def largest_first(coins: list[int], amount: int) -> int:
    count = 0
    for coin in sorted(coins, reverse=True):
        count += amount // coin
        amount %= coin
    return count


def first_mistake(coins: list[int]) -> int | None:
    """The smallest amount for which largest first is wrong. None: it is right for ALL amounts.

    If there is a mistake at all, the smallest one is below the sum of the two largest coins.
    """
    coins = sorted(coins)
    fewest = [0]
    for amount in range(1, coins[-1] + coins[-2]):
        fewest.append(1 + min(fewest[amount - coin] for coin in coins if coin <= amount))
        if largest_first(coins, amount) > fewest[amount]:
            return amount
    return None


if __name__ == "__main__":
    currencies = {
        "euro": [1, 2, 5, 10, 20, 50, 100, 200],
        "dollar": [1, 5, 10, 25, 50, 100],
        "old British": [1, 3, 6, 12, 24, 30],
        "ours": [1, 3, 4],
        "powers of 2": [1, 2, 4, 8, 16, 32],
    }
    for name, coins in currencies.items():
        mistake = first_mistake(coins)
        print(f"{name}:", "always right" if mistake is None else f"wrong for {mistake}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn largest_first(coins: &[usize], mut amount: usize) -> usize {
    let mut count = 0;
    for coin in coins.iter().rev() {
        count += amount / coin;
        amount %= coin;
    }
    count
}

/// The smallest amount for which largest first is wrong. None: it is right for ALL amounts.
///
/// If there is a mistake at all, the smallest one is below the sum of the two largest coins.
fn first_mistake(coins: &[usize]) -> Option<usize> {
    let mut fewest = vec![0];
    for amount in 1..coins[coins.len() - 1] + coins[coins.len() - 2] {
        let fitting = coins.iter().filter(|&&coin| coin <= amount);
        fewest.push(1 + fitting.map(|coin| fewest[amount - coin]).min().unwrap());
        if largest_first(coins, amount) > fewest[amount] {
            return Some(amount);
        }
    }
    None
}

fn main() {
    let currencies: [(&str, &[usize]); 5] = [
        ("euro", &[1, 2, 5, 10, 20, 50, 100, 200]),
        ("dollar", &[1, 5, 10, 25, 50, 100]),
        ("old British", &[1, 3, 6, 12, 24, 30]),
        ("ours", &[1, 3, 4]),
        ("powers of 2", &[1, 2, 4, 8, 16, 32]),
    ];
    for (name, coins) in currencies {
        match first_mistake(coins) {
            None => println!("{name}: always right"),
            Some(amount) => println!("{name}: wrong for {amount}"),
        }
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
	"slices"
)

func largestFirst(coins []int, amount int) (count int) {
	for _, coin := range slices.Backward(coins) {
		count += amount / coin
		amount %= coin
	}
	return count
}

// firstMistake is the smallest amount for which largest first is wrong. 0: it is right for ALL amounts.
//
// If there is a mistake at all, the smallest one is below the sum of the two largest coins.
func firstMistake(coins []int) int {
	fewest := []int{0}
	for amount := 1; amount < coins[len(coins)-1]+coins[len(coins)-2]; amount++ {
		best := math.MaxInt
		for _, coin := range coins {
			if coin <= amount {
				best = min(best, 1+fewest[amount-coin])
			}
		}
		fewest = append(fewest, best)
		if largestFirst(coins, amount) > best {
			return amount
		}
	}
	return 0
}

func main() {
	currencies := []struct {
		name  string
		coins []int
	}{
		{"euro", []int{1, 2, 5, 10, 20, 50, 100, 200}},
		{"dollar", []int{1, 5, 10, 25, 50, 100}},
		{"old British", []int{1, 3, 6, 12, 24, 30}},
		{"ours", []int{1, 3, 4}},
		{"powers of 2", []int{1, 2, 4, 8, 16, 32}},
	}
	for _, c := range currencies {
		if mistake := firstMistake(c.coins); mistake == 0 {
			fmt.Println(c.name + ": always right")
		} else {
			fmt.Printf("%s: wrong for %d\n", c.name, mistake)
		}
	}
}
```

</div>
</div>

```text
euro: always right
dollar: always right
old British: wrong for 48
ours: wrong for 6
powers of 2: always right
```

## How to recognise it

When should you believe in greedy enough to begin a hunt?

- **All things count the same,** and you want many or few of them.
- **You can cut things into pieces.**
- **There is only one property that matters,** or you can say which rest is the best without calculating anything.

When should you give it up?

- **Two properties pull in different directions,** such as weight and value.
- **Two decisions have an effect on each other far away.**
- **The judge's best solutions look completely different each time,** and no order can be seen in them.

## Check yourself

<details class="check">
<summary>A country has coins of 1, 7 and 10. Break “the largest first” by hand.</summary>
<p>14. The rule takes 10 + 1 + 1 + 1 + 1, which are five coins. 7 + 7 are two.</p>
</details>

<details class="check">
<summary>A bag for 2 kg, and the rule “the lightest first”. Break it with only two things.</summary>
<p>1 kg for 1 euro, and 2 kg for 5 euros. The rule takes the light one, and then the good one does not fit any more.</p>
</details>

<details class="check">
<summary>The hunt goes through all examples with up to five things, and finds nothing. What do you know?</summary>
<p>That there is no counterexample with up to five things in the range that you searched. It is a good reason to look for a proof, and nothing more.</p>
</details>

<details class="check">
<summary>Why does the hunt begin with the smallest examples, and not with random ones?</summary>
<p>First, it misses nothing in its range. Second, the first find is as small as possible, and you understand it at a glance.</p>
</details>

<details class="check">
<summary>All things in the shop weigh the same. Can you break “the most valuable first”?</summary>
<p>No. Only one property is left. If a less valuable thing is in the bag instead of a more valuable one, swap the two, and the bag gets better.</p>
</details>

## Practice

Write one function `hunt(examples, rule, judge)`, and use it for all of them.

1. **The stalls.** No two neighbours, and as much rent as possible. Find the smallest counterexample for "the most expensive first", where the left one of two equal stalls comes first. Find another one for "every second stall, whichever half is better". (`1 2 2` and `2 1 1 2`)
2. **The bag.** It holds 4 kg. Break "the most valuable first", "the lightest first", and "the most euros per kilogram first". (Two or three things are enough for each.)
3. **Jumping.** `2 3 1 1 1` means: from the first field, you may jump at most 2 fields, from the second at most 3, and so on. You want to reach the end with few jumps. Test "always as far as possible", and "always to the field from which the *next* jump goes the furthest". (The first one breaks. The second one survives.)
4. **Fair sharing.** The largest first, always to the one who has less so far. The smallest example on which it fails has five numbers. Which ones? (2 2 2 3 3)
5. **Good money.** Coins of 1, a and b cents, with a < b ≤ 10. In how many of the 36 countries is "the largest first" always right? (19)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The judge is on the page Decisions Along a Line. All streets with three stalls and rents from 1 to 3 are <code>product(range(1, 4), repeat=3)</code>, from <code>itertools</code>.</p>
<p><strong>2.</strong> All things with 1 to 3 kg and 1 to 4 euros are enough. For all bags with two of them, <code>itertools</code> has <code>combinations_with_replacement</code>.</p>
<p><strong>3.</strong> The judge is a table: the fewest jumps to each field.</p>
<p><strong>4.</strong> The judge: which sums can one of the two get?</p>
<p><strong>5.</strong> Step 6 tells you how far you have to check.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from collections.abc import Callable, Iterable
from itertools import combinations_with_replacement, product


def hunt(examples: Iterable, rule: Callable, judge: Callable):
    """The first example on which the rule is worse than the judge. Give the small ones first."""
    return next((example for example in examples if rule(example) != judge(example)), None)


def rows(numbers: range, lengths: range) -> Iterable[tuple[int, ...]]:
    return (row for n in lengths for row in product(numbers, repeat=n))


def stalls(rent: tuple[int, ...]) -> int:  # 1. the judge: take it or leave it
    before = now = 0
    for r in rent:
        before, now = now, max(now, r + before)
    return now


def most_expensive_first(rent: tuple[int, ...]) -> int:
    taken: set[int] = set()
    for i in sorted(range(len(rent)), key=lambda i: -rent[i]):
        if i - 1 not in taken and i + 1 not in taken:
            taken.add(i)
    return sum(rent[i] for i in taken)


def every_second(rent: tuple[int, ...]) -> int:
    return max(sum(rent[::2]), sum(rent[1::2]))


LIMIT = 4  # 2. bags of 4 kg, with things of 1 to 3 kg and 1 to 4 euros


def bag(things: tuple[tuple[int, int], ...]) -> int:
    best = [0] * (LIMIT + 1)
    for kg, worth in things:
        for room in range(LIMIT, kg - 1, -1):
            best[room] = max(best[room], worth + best[room - kg])
    return best[LIMIT]


def pack(things: tuple[tuple[int, int], ...], rule: Callable) -> int:
    room, euros = LIMIT, 0
    for kg, worth in sorted(things, key=rule):
        if kg <= room:
            room, euros = room - kg, euros + worth
    return euros


def jumps(row: tuple[int, ...]) -> int:  # 3. the judge: the fewest jumps to the end
    fewest = [0] + [99] * (len(row) - 1)
    for i, far in enumerate(row):
        for j in range(i + 1, min(i + far, len(row) - 1) + 1):
            fewest[j] = min(fewest[j], fewest[i] + 1)
    return fewest[-1]


def jump(row: tuple[int, ...], look_ahead: bool) -> int:
    at = count = 0
    while at < len(row) - 1:
        fields = range(at + 1, min(at + row[at], len(row) - 1) + 1)  # where one jump can take me
        if fields[-1] == len(row) - 1 or not look_ahead:
            at = fields[-1]  # the end, or as far as possible
        else:
            at = max(fields, key=lambda j: j + row[j])  # from there, the next jump goes furthest
        count += 1
    return count


def share(numbers: tuple[int, ...]) -> int:  # 4. the judge: how much does the richer one get?
    sums = {0}
    for n in numbers:
        sums |= {s + n for s in sums}
    return min(max(s, sum(numbers) - s) for s in sums)


def poorer_first(numbers: tuple[int, ...]) -> int:
    a = b = 0
    for n in sorted(numbers, reverse=True):
        a, b = min(a, b) + n, max(a, b)
    return max(a, b)


def always_right(coins: tuple[int, ...]) -> bool:  # 5. as in the program above
    fewest = [0]
    for amount in range(1, coins[-1] + coins[-2]):
        fewest.append(1 + min(fewest[amount - c] for c in coins if c <= amount))
        rest, count = amount, 0
        for c in reversed(coins):
            count, rest = count + rest // c, rest % c
        if count > fewest[amount]:
            return False
    return True


if __name__ == "__main__":
    streets = list(rows(range(1, 4), range(1, 5)))
    print(hunt(streets, most_expensive_first, stalls), hunt(streets, every_second, stalls))  # (1, 2, 2) (2, 1, 1, 2)

    kinds = [(kg, worth) for kg in range(1, 4) for worth in range(1, 5)]
    bags = [b for n in range(1, 4) for b in combinations_with_replacement(kinds, n)]
    print(hunt(bags, lambda b: pack(b, lambda t: -t[1]), bag))  # the most valuable first
    print(hunt(bags, lambda b: pack(b, lambda t: t[0]), bag))  # the lightest first
    print(hunt(bags, lambda b: pack(b, lambda t: -t[1] / t[0]), bag))  # the most euros per kilogram first

    fields = list(rows(range(1, 4), range(1, 7)))
    print(hunt(fields, lambda row: jump(row, look_ahead=False), jumps))  # as far as possible
    print(hunt(fields, lambda row: jump(row, look_ahead=True), jumps))  # None: this one survives

    print(hunt((s for n in range(1, 6) for s in combinations_with_replacement(range(1, 4), n)), poorer_first, share))
    good = [(1, a, b) for b in range(3, 11) for a in range(2, b) if always_right((1, a, b))]
    print(len(good), "of 36:", *("-".join(map(str, coins)) for coins in good))
```

</details>
