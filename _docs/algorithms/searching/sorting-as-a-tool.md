---
title: Sorting as a Tool
kind: technique
description: You will hardly ever write a sort at work, and you will use one nearly every day. Learn to say what to sort by, how to sort by two things at once, what happens to equal ones, and why so many problems are half solved as soon as the list is in order.
level: Beginner
time: 45 min
prereqs:
  - /data-structures/foundations/cost/
next:
  - /algorithms/searching/merge-sort/
  - /algorithms/searching/quicksort/
  - /algorithms/lists/two-pointers/
  - /algorithms/lists/intervals/
---

## The problem

There was a race in town. This is what the timekeepers have written down, in the order in which they found time for it:

| Name | Club | Seconds |
| --- | --- | --- |
| Zoe | South | 74 |
| Eva | East | 71 |
| Mia | North | 74 |
| Ali | North | 80 |
| Ben | South | 71 |
| Tom | East | 69 |
| Ida | North | 71 |
| Ben | South | 83 |

And now everybody wants to know something else:

1. The newspaper wants the list of results. Fastest first, and by name if two are equally fast.
2. Each club wants to know who was its best runner.
3. The speaker asks which two times were closest to each other without being the same.
4. The judge asks whether somebody has started twice.

You can write a program with two loops inside each other for each of these questions, and compare everybody with everybody. With 8 runners, that is fine. A city marathon has 40,000, and that makes 800 million pairs. Four questions, four slow programs.

**All four become easy as soon as the list is in the right order.** After that, one pass from the beginning to the end is enough. So the question is not how to answer them. It is: *which* order?

## Building the idea

### Step 1: Sort with your hands

Before you hand over the work to a library, do it yourself once. Write the eight runners on cards, and sort them by time. Most people do it like this: take one card after the other, and push it into the right place among those in your hand.

```text
hand                         next card
74                           71   goes in front of the 74
71 74                        74   stays at the end
71 74 74                     80   stays at the end
71 74 74 80                  71   goes past 80, 74 and 74
71 71 74 74 80               69   goes past all five
69 71 71 74 74 80            71   goes past 80, 74 and 74
69 71 71 71 74 74 80         83   stays at the end
```

This is **insertion sort**. A card goes past every larger one that came before it. So the number of moves is the number of pairs that were in the wrong order, and here, there are 12.

That tells you two things. If the list is **nearly in order**, there is next to nothing to do. And if it is long and mixed up, half of all pairs are wrong, and with 40,000 runners, these are 400 million moves. For long lists, there are better ways, and [Merge Sort](/algorithms/searching/merge-sort/) and [Quicksort](/algorithms/searching/quicksort/) show them. Your library knows them all. **From here on, let it do the work.**

### Step 2: The key

The library can compare two numbers. But it does not know what it should do with two *runners*. You have to tell it what counts. The simplest way is a **key**: a small function that says for one thing what it should be sorted by.

```python
sorted(runs, key=lambda run: run.seconds)
```

Imagine that somebody writes the key on the back of each card. Then the sort turns all cards over, and from then on, it looks *only* at the backs. It never sees the names or the clubs. If something should count, it must stand on the back.

So you never sort “the runners”. You sort by *one property* of them, and the whole art is to say which one.

### Step 3: By two things at once

The newspaper wants the fastest first, and for the same time, by name. Two things on the back of the card? Why not:

```python
sorted(runs, key=lambda run: (run.seconds, run.name))
```

The key is now a pair, such as `(71, "Ben")`. Pairs are compared like words in a dictionary. The first part decides, and only if it is the same, the second one is asked. So Ben with 71 comes before Eva with 71, and both come after Tom with 69.

Two small things that you will need all the time:

- **The other way round.** For the largest number first, put a minus in front of it: `(-run.goals, run.name)`. That sorts by goals from the top, and by name from A.
- **An order of your own.** `S, M, L, XL` is not the order of the alphabet. So translate it: `{"S": 0, "M": 1, "L": 2, "XL": 3}[size]` is a perfectly good key.

### Step 4: And what about equal ones?

Sort the race by time only. Eva, Ben and Ida all have 71 on the back. Who comes first?

To the sort, they are the same. It could put them in any order and be right. But most libraries promise you more: **those with the same key stay in the order in which they were before.** Such a sort is called **stable**. Eva was in front of Ben on the list, and Ben in front of Ida, and so it stays.

What is that good for? You can sort twice. First by time, and then by club:

```text
by time    Tom 69  Eva 71  Ben 71  Ida 71  Zoe 74  Mia 74  Ali 80  Ben 83

by club    East             North                    South
           Tom 69  Eva 71   Ida 71  Mia 74  Ali 80   Ben 71  Zoe 74  Ben 83
```

The second sort knows nothing about times. Yet within each club, the times are in order, because nobody has destroyed the order of the first sort. So: **the less important thing first, and the most important one last.** That is what happens in a table on the screen when you click on one column and then on another one.

One warning. Not every sort promises this. In Python, `sorted` does. In Rust, `sort` does, and `sort_unstable` does not. In Go, `slices.SortFunc` does **not**, and you need `slices.SortStableFunc`.

### Step 5: One pass is enough now

Here is the reason why all this work pays off. In a sorted list, two things are true that were not true before:

- **Equal ones stand together.** So a group begins where something is different from the one before it.
- **The closest ones are neighbours.** If two times are closest to each other, nobody can stand in between.

And with that, the last three questions are answered by looking at each runner and at the one before:

| Question | Sort by | Then look for |
| --- | --- | --- |
| The best of each club | club, seconds, name | a club that differs from the one before: here stands its best |
| The smallest gap | seconds | the smallest difference between neighbours |
| Did somebody start twice? | name, club | two neighbours that are the same |

Look at the first line again. The key does two jobs at once. The club brings the group together, and the seconds put the right one at its front.

### Step 6: What does it cost?

Sorting takes about `n · log n` steps. For 40,000 runners, that is some 600,000, instead of 800 million. The pass afterwards takes another 40,000, and nobody will ever notice it. In Python, a million things are sorted in less than half a second.

So sorting is nearly free, and that is why it is worth a try so often. But there are three questions that you should ask first:

- **Do I need the order at all?** For the fastest runner alone, one pass is enough. For the ten fastest, it is a [heap](/data-structures/trees/heaps/).
- **Does the old order matter?** “Three days in a row” is gone after sorting. If you need the old places, sort the *positions* instead. You will see that below.
- **Do new ones keep coming in?** To sort again after each new one is a waste. Put them into a [heap](/data-structures/trees/heaps/) or a [balanced tree](/data-structures/trees/red-black-tree/).

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The best runner of each club |
| --- | --- |
| Key | `(club, seconds, name)` |
| What the order gives | each club stands together, with its fastest runner in front |
| One pass | whoever has another club than the one before is the best of that club |
| Equal ones | the name decides, so the result is always the same |
| Cost | `n · log n` for the sort, and `n` for the pass |

</div>

## What people get wrong

- **“To sort, I have to write a sort.”** You have to write a *key*. The rest is in the library, and it is faster than anything that you or I would write.
- **“Sorting is slow, so I avoid it.”** It is only a little slower than looking at everything a few times. Two loops inside each other are slow.
- **“To sort by club and by time, I sort by club first, because it is more important.”** With two sorts, it is the other way round. The *last* sort decides, so the most important thing comes last. With one key, the most important thing comes first.
- **“`sorted(names)` puts them in alphabetical order.”** In the order of the *characters*. All capital letters come before all small ones, so `Zoe` comes before `anna`. And `"10"` comes before `"9"`, because `1` comes before `9`. Use `str.lower` or `int` as the key.
- **“`runs.sort()` gives me the sorted list.”** In Python, it sorts the list itself and returns `None`. `sorted(runs)` returns a new one. In Rust and Go, `sort` changes the list as well.

## Try it yourself

{% include viz.html type="sort-cards" %}

1. Sort by time, like cards in your hand. Before each step, say how far the next card will go. In the end, compare the number of moves with Step 1.
2. Watch Mia. She has the same time as Zoe. Which sentence in the program makes sure that she stays behind?
3. Now take the method “swap the smallest to the front”. Read the last sentence. Who has been overtaken, and in which step did it happen?
4. Set the key to “two sorts: time, then club”. Try it with both methods. Why does it only work with one of them?
5. Set the key to “club and time, one key”. Does it still matter which method you take?

## In code

All four answers, and the sort by hand, which has to agree with the library.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from typing import NamedTuple


class Run(NamedTuple):
    name: str
    club: str
    seconds: int


RACE = [
    Run("Zoe", "South", 74), Run("Eva", "East", 71), Run("Mia", "North", 74),
    Run("Ali", "North", 80), Run("Ben", "South", 71), Run("Tom", "East", 69),
    Run("Ida", "North", 71), Run("Ben", "South", 83),
]


def by_hand(cards: list, key) -> tuple[list, int]:
    """Insertion sort: put each card into the right place, from the back."""
    hand, moves = [], 0
    for card in cards:
        place = len(hand)
        while place > 0 and key(hand[place - 1]) > key(card):
            place -= 1
            moves += 1
        hand.insert(place, card)
    return hand, moves


def names(runs) -> str:
    return " ".join(run.name for run in runs)


def result_list(runs: list[Run]) -> list[Run]:
    """The fastest first, and by name if two are equally fast."""
    return sorted(runs, key=lambda run: (run.seconds, run.name))


def best_of_each_club(runs: list[Run]) -> list[Run]:
    best: list[Run] = []
    for run in sorted(runs, key=lambda run: (run.club, run.seconds, run.name)):
        if not best or best[-1].club != run.club:  # a new club begins here
            best.append(run)
    return best


def smallest_gap(runs: list[Run]) -> tuple[int, str, str]:
    """The two runs with the smallest difference that is not 0."""
    order = result_list(runs)
    gaps = [
        (b.seconds - a.seconds, a.name, b.name)
        for a, b in zip(order, order[1:])
        if b.seconds > a.seconds
    ]
    return min(gaps)


def ran_twice(runs: list[Run]) -> list[str]:
    order = sorted((run.name, run.club) for run in runs)
    return [a[0] for a, b in zip(order, order[1:]) if a == b]


if __name__ == "__main__":
    print("results: ", names(result_list(RACE)))
    for run in best_of_each_club(RACE):
        print(f"best of {run.club}: {run.name}, {run.seconds}")
    gap, a, b = smallest_gap(RACE)
    print(f"gap:      {gap} seconds, {a} and {b}")
    print("twice:   ", *ran_twice(RACE))

    hand, moves = by_hand(RACE, lambda run: run.seconds)
    library = sorted(RACE, key=lambda run: run.seconds)
    print("by hand: ", names(hand), f"({moves} moves)")
    print("same as the library:", "yes" if hand == library else "no")
    print("once more:", by_hand(hand, lambda run: run.seconds)[1], "moves")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
#[derive(Clone, Copy, PartialEq)]
struct Run {
    name: &'static str,
    club: &'static str,
    seconds: u32,
}

const fn run(name: &'static str, club: &'static str, seconds: u32) -> Run {
    Run {
        name,
        club,
        seconds,
    }
}

const RACE: [Run; 8] = [
    run("Zoe", "South", 74),
    run("Eva", "East", 71),
    run("Mia", "North", 74),
    run("Ali", "North", 80),
    run("Ben", "South", 71),
    run("Tom", "East", 69),
    run("Ida", "North", 71),
    run("Ben", "South", 83),
];

/// Insertion sort: put each card into the right place, from the back.
fn by_hand<K: Ord>(cards: &[Run], key: impl Fn(&Run) -> K) -> (Vec<Run>, usize) {
    let (mut hand, mut moves) = (Vec::new(), 0);
    for card in cards {
        let mut place = hand.len();
        while place > 0 && key(&hand[place - 1]) > key(card) {
            place -= 1;
            moves += 1;
        }
        hand.insert(place, *card);
    }
    (hand, moves)
}

fn names(runs: &[Run]) -> String {
    runs.iter().map(|r| r.name).collect::<Vec<_>>().join(" ")
}

/// The fastest first, and by name if two are equally fast.
fn result_list(runs: &[Run]) -> Vec<Run> {
    let mut order = runs.to_vec();
    order.sort_by_key(|r| (r.seconds, r.name));
    order
}

fn best_of_each_club(runs: &[Run]) -> Vec<Run> {
    let mut order = runs.to_vec();
    order.sort_by_key(|r| (r.club, r.seconds, r.name));
    order.dedup_by(|b, a| a.club == b.club); // keeps the first one of each club
    order
}

/// The two runs with the smallest difference that is not 0.
fn smallest_gap(runs: &[Run]) -> Option<(u32, &'static str, &'static str)> {
    let order = result_list(runs);
    let gaps = order
        .windows(2)
        .map(|w| (w[1].seconds - w[0].seconds, w[0].name, w[1].name));
    gaps.filter(|gap| gap.0 > 0).min()
}

fn ran_twice(runs: &[Run]) -> Vec<&'static str> {
    let mut order: Vec<_> = runs.iter().map(|r| (r.name, r.club)).collect();
    order.sort();
    order
        .windows(2)
        .filter(|w| w[0] == w[1])
        .map(|w| w[0].0)
        .collect()
}

fn main() {
    println!("results:  {}", names(&result_list(&RACE)));
    for r in best_of_each_club(&RACE) {
        println!("best of {}: {}, {}", r.club, r.name, r.seconds);
    }
    if let Some((gap, a, b)) = smallest_gap(&RACE) {
        println!("gap:      {gap} seconds, {a} and {b}");
    }
    println!("twice:    {}", ran_twice(&RACE).join(" "));

    let (hand, moves) = by_hand(&RACE, |r| r.seconds);
    let mut library = RACE.to_vec();
    library.sort_by_key(|r| r.seconds);
    println!("by hand:  {} ({moves} moves)", names(&hand));
    println!(
        "same as the library: {}",
        if hand == library { "yes" } else { "no" }
    );
    println!("once more: {} moves", by_hand(&hand, |r| r.seconds).1);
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
	"strings"
)

type Run struct {
	name, club string
	seconds    int
}

var race = []Run{
	{"Zoe", "South", 74}, {"Eva", "East", 71}, {"Mia", "North", 74},
	{"Ali", "North", 80}, {"Ben", "South", 71}, {"Tom", "East", 69},
	{"Ida", "North", 71}, {"Ben", "South", 83},
}

func bySeconds(a, b Run) int { return cmp.Compare(a.seconds, b.seconds) }
func byName(a, b Run) int    { return cmp.Compare(a.name, b.name) }
func byClub(a, b Run) int    { return cmp.Compare(a.club, b.club) }

// byHand is insertion sort: put each card into the right place, from the back.
func byHand(cards []Run, compare func(a, b Run) int) ([]Run, int) {
	hand, moves := []Run{}, 0
	for _, card := range cards {
		place := len(hand)
		for place > 0 && compare(hand[place-1], card) > 0 {
			place--
			moves++
		}
		hand = slices.Insert(hand, place, card)
	}
	return hand, moves
}

func names(runs []Run) string {
	out := []string{}
	for _, run := range runs {
		out = append(out, run.name)
	}
	return strings.Join(out, " ")
}

// resultList: the fastest first, and by name if two are equally fast.
func resultList(runs []Run) []Run {
	return slices.SortedFunc(slices.Values(runs), func(a, b Run) int {
		return cmp.Or(bySeconds(a, b), byName(a, b)) // the first one that is not 0
	})
}

func bestOfEachClub(runs []Run) []Run {
	order := slices.SortedFunc(slices.Values(runs), func(a, b Run) int {
		return cmp.Or(byClub(a, b), bySeconds(a, b), byName(a, b))
	})
	// keeps the first one of each club
	return slices.CompactFunc(order, func(a, b Run) bool { return a.club == b.club })
}

// smallestGap: the two runs with the smallest difference that is not 0.
func smallestGap(runs []Run) (gap int, first, second string) {
	order := resultList(runs)
	for i := 1; i < len(order); i++ {
		between := order[i].seconds - order[i-1].seconds
		if between > 0 && (gap == 0 || between < gap) {
			gap, first, second = between, order[i-1].name, order[i].name
		}
	}
	return gap, first, second
}

func ranTwice(runs []Run) []string {
	order := slices.SortedFunc(slices.Values(runs), func(a, b Run) int {
		return cmp.Or(byName(a, b), byClub(a, b))
	})
	twice := []string{}
	for i := 1; i < len(order); i++ {
		if order[i].name == order[i-1].name && order[i].club == order[i-1].club {
			twice = append(twice, order[i].name)
		}
	}
	return twice
}

func main() {
	fmt.Println("results: ", names(resultList(race)))
	for _, run := range bestOfEachClub(race) {
		fmt.Printf("best of %s: %s, %d\n", run.club, run.name, run.seconds)
	}
	gap, a, b := smallestGap(race)
	fmt.Printf("gap:      %d seconds, %s and %s\n", gap, a, b)
	fmt.Println("twice:   ", strings.Join(ranTwice(race), " "))

	hand, moves := byHand(race, bySeconds)
	library := slices.Clone(race)
	slices.SortStableFunc(library, bySeconds)
	fmt.Printf("by hand:  %s (%d moves)\n", names(hand), moves)
	same := "no"
	if slices.Equal(hand, library) {
		same = "yes"
	}
	fmt.Println("same as the library:", same)
	_, moves = byHand(hand, bySeconds)
	fmt.Println("once more:", moves, "moves")
}
```

</div>
</div>

```text
results:  Tom Ben Eva Ida Mia Zoe Ali Ben
best of East: Tom, 69
best of North: Ida, 71
best of South: Ben, 71
gap:      2 seconds, Tom and Ben
twice:    Ben
by hand:  Tom Eva Ben Ida Zoe Mia Ali Ben (12 moves)
same as the library: yes
once more: 0 moves
```

`by_hand` uses `>` and not `>=`. With that one character, a card stops behind those with the same key, and so the sort is stable. That is why it gives exactly the same list as the library, with Eva, Ben and Ida in their old order.

And look at the last line. For a list that is in order already, insertion sort needs no moves at all. It only looks at each card once. That is why the libraries use it for short pieces and for lists that are nearly sorted.

## Put it to work

### Which place did I come in?

A shop has five offers for the same thing, and wants to write the place next to each price: the cheapest is number 1. Two offers with the same price share a place. **The list must stay in its order**, because it is on the screen.

If you sort the prices, you know them in order, but not to whom they belong. So do not sort the prices. **Sort the positions**, and use the prices as the key:

```text
position     0    1    2    3    4
price       30   10   20   10   50

positions, sorted by price:    1    3    2    0    4
their places:                  1    1    3    4    5
```

Position 1 is first, position 3 has the same price and shares its place, position 2 is third, and so on. Then write each place to where it belongs.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def ranks(prices: list[int]) -> list[int]:
    """The place of each price, in the order in which the prices came."""
    order = sorted(range(len(prices)), key=lambda i: prices[i])
    out = [0] * len(prices)
    for place, i in enumerate(order, start=1):
        before = order[place - 2]
        same = place > 1 and prices[before] == prices[i]
        out[i] = out[before] if same else place
    return out


if __name__ == "__main__":
    print(*ranks([30, 10, 20, 10, 50]))
    print(*ranks([7, 7, 7]))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The place of each price, in the order in which the prices came.
fn ranks(prices: &[i32]) -> Vec<usize> {
    let mut order: Vec<usize> = (0..prices.len()).collect();
    order.sort_by_key(|&i| prices[i]);
    let mut out = vec![0; prices.len()];
    for (at, &i) in order.iter().enumerate() {
        let same = at > 0 && prices[order[at - 1]] == prices[i];
        out[i] = if same { out[order[at - 1]] } else { at + 1 };
    }
    out
}

fn main() {
    for prices in [vec![30, 10, 20, 10, 50], vec![7, 7, 7]] {
        let words: Vec<String> = ranks(&prices).iter().map(|r| r.to_string()).collect();
        println!("{}", words.join(" "));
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
	"strings"
)

// ranks: the place of each price, in the order in which the prices came.
func ranks(prices []int) []int {
	order := make([]int, len(prices))
	for i := range order {
		order[i] = i
	}
	slices.SortFunc(order, func(i, j int) int { return cmp.Compare(prices[i], prices[j]) })
	out := make([]int, len(prices))
	for at, i := range order {
		out[i] = at + 1
		if at > 0 && prices[order[at-1]] == prices[i] {
			out[i] = out[order[at-1]]
		}
	}
	return out
}

func main() {
	offers := []int{30, 10, 20, 10, 50}
	allTheSame := []int{7, 7, 7}
	for _, prices := range [][]int{offers, allTheSame} {
		fmt.Println(strings.Trim(fmt.Sprint(ranks(prices)), "[]"))
	}
}
```

</div>
</div>

```text
4 1 3 1 5
1 1 1
```

This trick helps whenever somebody says “sort it, but I still need to know where each one was”.

### Where to put the letterbox

Five houses stand along a street, at 200, 10, 30, 0 and 20 metres. The post wants to put up one letterbox, so that all five together have to walk as little as possible. Where?

Nothing in that sounds like sorting. The first idea is the average, 52 metres. Try it: that makes 296 metres. The house at 200 pulls the letterbox towards itself, and all others pay for it.

Think in pairs instead. Take the two houses at the ends, at 0 and at 200. As long as the letterbox stands *anywhere between them*, the two walk 200 metres together, and it does not matter where. So these two are happy already. Forget them, and take the next two, at 10 and at 30. They only want it to be somewhere between them. What is left is the house in the middle, at 20. Put the letterbox in front of its door.

So: sort, and take **the middle one**. It is called the *median*.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def walk(houses: list[int], box: int) -> int:
    """All metres together, if everybody walks to the letterbox once."""
    return sum(abs(house - box) for house in houses)


def best_place(houses: list[int]) -> int:
    return sorted(houses)[len(houses) // 2]


def try_all(houses: list[int]) -> int:
    """The judge: the smallest sum of all places along the street."""
    return min(walk(houses, box) for box in range(min(houses), max(houses) + 1))


if __name__ == "__main__":
    houses = [200, 10, 30, 0, 20]
    average = sum(houses) // len(houses)
    print(f"average {average}: {walk(houses, average)} m")
    middle = best_place(houses)
    print(f"middle {middle}: {walk(houses, middle)} m")
    print(f"best of all places: {try_all(houses)} m")

    x, wrong = 1, 0
    for _ in range(500):
        street = []
        for _ in range(1 + x % 7):
            x = x * 48271 % 2147483647
            street.append(x % 60)
        wrong += walk(street, best_place(street)) != try_all(street)
    print(f"500 random streets, {wrong} wrong")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// All metres together, if everybody walks to the letterbox once.
fn walk(houses: &[i64], letterbox: i64) -> i64 {
    houses.iter().map(|house| (house - letterbox).abs()).sum()
}

fn best_place(houses: &[i64]) -> i64 {
    let mut order = houses.to_vec();
    order.sort();
    order[order.len() / 2]
}

/// The judge: the smallest sum of all places along the street.
fn try_all(houses: &[i64]) -> i64 {
    let (first, last) = (houses.iter().min().unwrap(), houses.iter().max().unwrap());
    (*first..=*last)
        .map(|place| walk(houses, place))
        .min()
        .unwrap()
}

fn main() {
    let houses = [200, 10, 30, 0, 20];
    let average = houses.iter().sum::<i64>() / houses.len() as i64;
    println!("average {average}: {} m", walk(&houses, average));
    let middle = best_place(&houses);
    println!("middle {middle}: {} m", walk(&houses, middle));
    println!("best of all places: {} m", try_all(&houses));

    let (mut x, mut wrong) = (1i64, 0);
    for _ in 0..500 {
        let mut street = Vec::new();
        for _ in 0..1 + x % 7 {
            x = x * 48271 % 2147483647;
            street.push(x % 60);
        }
        if walk(&street, best_place(&street)) != try_all(&street) {
            wrong += 1;
        }
    }
    println!("500 random streets, {wrong} wrong");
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

// walk: all metres together, if everybody walks to the letterbox once.
func walk(houses []int, box int) int {
	sum := 0
	for _, house := range houses {
		sum += max(house-box, box-house)
	}
	return sum
}

func bestPlace(houses []int) int {
	order := slices.Sorted(slices.Values(houses))
	return order[len(order)/2]
}

// tryAll is the judge: the smallest sum of all places along the street.
func tryAll(houses []int) int {
	best := walk(houses, houses[0])
	for box := slices.Min(houses); box <= slices.Max(houses); box++ {
		best = min(best, walk(houses, box))
	}
	return best
}

func main() {
	houses := []int{200, 10, 30, 0, 20}
	average := 0
	for _, house := range houses {
		average += house
	}
	average /= len(houses)
	fmt.Printf("average %d: %d m\n", average, walk(houses, average))
	middle := bestPlace(houses)
	fmt.Printf("middle %d: %d m\n", middle, walk(houses, middle))
	fmt.Printf("best of all places: %d m\n", tryAll(houses))

	x, wrong := 1, 0
	for range 500 {
		street := []int{}
		for range 1 + x%7 {
			x = x * 48271 % 2147483647
			street = append(street, x%60)
		}
		if walk(street, bestPlace(street)) != tryAll(street) {
			wrong++
		}
	}
	fmt.Printf("500 random streets, %d wrong\n", wrong)
}
```

</div>
</div>

```text
average 52: 296 m
middle 20: 220 m
best of all places: 220 m
500 random streets, 0 wrong
```

With an even number of houses, two are left in the middle, and every place between them is equally good.

## How to recognise it

| You read | What it means |
| --- | --- |
| “the closest two”, “the smallest difference” | After sorting, they are neighbours. |
| “twice”, “the same”, “for each group” | After sorting, they stand together. |
| “first by this, and then by that” | One key with two parts. |
| “the middle one”, “the best tenth”, “place number 5” | A position in the sorted list. |
| “at the same time”, “overlap” | Sort by the beginning: [Intervals](/algorithms/lists/intervals/). |
| “choose as many as possible”, “in the best order” | Often sort first, then a [greedy rule](/algorithms/greedy/from-zero/). |

**Change one sentence.** “Which two days had the most similar temperatures?” Sort, and compare the neighbours. “Which two *days in a row* had the most similar temperatures?” Now sorting would destroy the question. One pass over the list as it is, and you are finished.

**The question that decides.** Does the answer change if somebody shuffles the list? If not, you may sort it. If it does, the order is part of the question.

**You have met this before.** In [Binary Search](/algorithms/searching/binary-search/), somebody had sorted the list for you. If you search in a list often, sorting it yourself is the first step.

## Check yourself

<details class="check">
<summary>You want to know whether two people in a room have the same birthday. Name two ways that do not compare everybody with everybody.</summary>
<p>Sort the birthdays, and compare each with the one before it. Or put each one into a hash table, and stop when it is there already. The hash table needs one pass and extra memory. Sorting needs a little longer, and it can also tell you which two birthdays are <em>closest</em>.</p>
</details>

<details class="check">
<summary>Why does the best runner of each club need the club in the key, although nobody asked for the clubs in order?</summary>
<p>Because it brings the runners of a club together. Any order of the clubs would do. That they come from A to Z is a present.</p>
</details>

<details class="check">
<summary>A list is sorted by name. You need the largest amount first, and by name if the amounts are the same. How many sorts do you need, and what must be true?</summary>
<p>One, by the amount, with the largest first. The names are in order already, and a <strong>stable</strong> sort keeps them so for equal amounts. If the sort is not stable, use a key with two parts.</p>
</details>

<details class="check">
<summary>Why is the letterbox not at the average?</summary>
<p>The average balances the distances: far away houses pull harder. But here, each house only counts as “left” or “right” of the letterbox. If you move it one metre to the right, everybody on the left walks one metre more, and everybody on the right one metre less. So you stop where both sides have the same number of houses. How far away they are does not matter.</p>
</details>

<details class="check">
<summary>Insertion sort needs up to 400 million moves for 40,000 mixed-up runners. A colleague uses it for a list with 40,000 entries every minute, and it is quick. How can that be?</summary>
<p>The list is probably nearly in order, for example because only a few new entries have been added at the end since the last time. The number of moves is the number of pairs in the wrong order, and nothing else.</p>
</details>

## Practice

The expected results are in brackets.

1. **Long words first.** Sort words by their length, the longest first, and words with the same length from A to Z. (For `fig apple pear kiwi plum date`: apple, date, kiwi, pear, plum, fig)
2. **T-shirts.** Sort sizes from small to large. (For `L S XL M S`: S, S, M, L, XL)
3. **The most frequent one.** Which number occurs most often? Use sorting, and no hash table. (For 3, 1, 3, 2, 1, 3: the 3, three times)
4. **The quiet night.** A camera takes a photo whenever something moves. When was the longest pause, and how long was it? The times are in minutes since midnight, and mixed up. (For 815, 60, 1390, 540, 1200: 480 minutes, from 1:00)
5. **Two sorts.** Sort the race by club, and within each club by time. But you may only use keys with a single part. (Tom, Eva, Ida, Mia, Ali, Ben, Zoe, Ben)
6. **The goals.** What is the largest number `h`, so that a player has scored at least `h` goals in `h` different games? (For 1, 5, 0, 6, 3: the answer is 3, since there are three games with 3 goals or more)

<details class="check">
<summary>Hints</summary>
<ol>
<li>One key with two parts, and one of them has a minus.</li>
<li>Say for each size which number it has in the order.</li>
<li>After sorting, equal ones stand together. Count how long the current group is.</li>
<li>Between which two photos can the pause only be?</li>
<li>Which of the two sorts has the last word?</li>
<li>Sort the games, the best one first. What must be true for game number 3, so that <code>h</code> = 3 is possible?</li>
</ol>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program above.
if __name__ == "__main__":
    # 1. Long words first
    words = ["fig", "apple", "pear", "kiwi", "plum", "date"]
    print(1, *sorted(words, key=lambda word: (-len(word), word)))

    # 2. T-shirts
    place = {"S": 0, "M": 1, "L": 2, "XL": 3}
    print(2, *sorted(["L", "S", "XL", "M", "S"], key=lambda size: place[size]))

    # 3. The most frequent one
    order = sorted([3, 1, 3, 2, 1, 3])
    best = (0, 0)
    length = 0
    for i, number in enumerate(order):
        length = length + 1 if i > 0 and order[i - 1] == number else 1
        best = max(best, (length, number))
    print(3, f"{best[1]}, {best[0]} times")

    # 4. The quiet night: compare each photo with the one before it
    photos = sorted([815, 60, 1390, 540, 1200])  # minutes since midnight
    pause, begin = max((b - a, a) for a, b in zip(photos, photos[1:]))
    print(4, f"{pause} minutes, from {begin // 60}:{begin % 60:02}")

    # 5. Two sorts: the less important thing first
    order = sorted(RACE, key=lambda run: run.seconds)
    order = sorted(order, key=lambda run: run.club)
    print(5, names(order))
    print("  one sort with two parts:", names(
        sorted(RACE, key=lambda run: (run.club, run.seconds))
    ))

    # 6. The goals: with the best games first, game number h needs h goals
    goals = sorted([1, 5, 0, 6, 3], reverse=True)
    print(6, sum(1 for game, count in enumerate(goals, start=1) if count >= game))
```

</details>
