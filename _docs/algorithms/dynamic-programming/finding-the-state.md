---
title: Finding the Subproblem
kind: technique
description: The hardest part of dynamic programming is a single question. What do I have to remember? Imagine that somebody takes over in the middle of the work, and that you may leave them one small note.
level: Beginner
time: 50 min
prereqs:
  - /algorithms/dynamic-programming/from-zero/
next:
  - /algorithms/dynamic-programming/recursive-and-iterative/
---

## The problem

You are at a flea market with a bag that holds **10 kg**. On the table are a radio (3 kg, worth 14 euros), a vase (2 kg, 9 euros), a lamp (6 kg, 30 euros) and some books (4 kg, 16 euros). What do you pack, so that it is worth as much as possible?

With the coins, it was easy to say what is left after one step: 5 cents. But what is left after you have packed the vase? "A bag with a vase in it, and three more things"? Then every combination of things is a question of its own, and no question ever comes back.

Finding a good way to say *what is left* is the whole art. Everything else is typing. This page gives you a test that tells you whether you have found it.

## Building the idea

### Step 1: Put the decisions in a row

"Which things?" is one large question. Break it into small ones. Walk along the table from left to right, and decide about each thing exactly once: take it, or leave it. You never come back to it.

```text
radio?  ──▶  vase?  ──▶  lamp?  ──▶  books?  ──▶  done
```

Nobody in the problem spoke of an order. You brought it in, so that there is a "so far" and a "from here on".

### Step 2: The phone rings

You have decided about the radio and the vase. Then your phone rings, and you have to go. A colleague takes over, and you may leave one note. What is on it?

The note must hold **everything that the rest of the work depends on, and nothing else**. This is called the **state**. Two mistakes are possible: too little, and too much. Let us make both.

### Step 3: Too little

The shortest note says only: *the lamp is next.* For each such note, the program keeps the best bag that it has seen.

Which bag is that? Radio and vase, 23 euros. The empty bag is worth 0, so it is thrown away. Then the lamp does not fit any more, and the books do. The program says 39 euros, but the lamp and the books together are worth **46**.

What went wrong? Two people came to the same note:

| Bag so far | Worth | The note | What they can still do |
| --- | --- | --- | --- |
| radio and vase | 23 | the lamp is next | only the books fit |
| empty | 0 | the lamp is next | the lamp **and** the books fit |

One note, but two different futures. The colleague would have to ask: "How much still fits?" As long as the colleague has to ask something, the note is not finished.

<div class="callout callout-tip" markdown="1">

**The test.** Take any two histories that lead to the same note. From there on, both must be able to do *exactly the same things*, with the same result. If you find a pair that cannot, write what makes the difference on the note.

</div>

### Step 4: Too much

So write down everything: *the lamp is next, and in the bag are the radio and the vase.* Now the colleague never asks anything, and the answer is right.

But nobody ever comes to the same note twice. Every bag has a note of its own. For 20 things and 40 kg, the program writes 208,900 notes. That is trying everything, with a lot of paper.

### Step 5: Just enough

What did the colleague want to know about the bag? Not *what* is in it. Only how much *still fits*. So the note says: *the lamp is next, and 5 kg are free.*

Now different histories meet. Suppose that you have taken one of these from a table with other things:

```text
2 kg and 1 kg,  worth 13  ──┐
                            ├──▶  "3 kg are free"  ──▶  the same future for both
3 kg,           worth 14  ──┘
```

Both can do exactly the same from here on. Then whatever the first one does, the second one does it too, and ends up one euro richer. So the 13 can be forgotten, **for good**. This is where all the time is saved: not by calculating faster, but by being allowed to forget.

For 20 things and 40 kg, 602 notes are enough, instead of 208,900.

### Step 6: The money stays off the note

Should the colleague know that the bag is worth 23 euros so far? It feels important. But it changes nothing about what they should do. They look for the most that can be *added*. Your 23 euros come on top, whatever happens.

If you write the money on the note, the bags with 13 and 14 euros get two different notes, and do not meet any more. So keep apart: the note is the **question**, and the money is the **answer**.

### Step 7: Count the notes before you write code

A note has two numbers. The next thing: 20 possibilities. The free room: 0 to 40 kg, which makes 41. So there are at most 20 × 41 = 820 notes, and with each of them you decide between two things.

You know how fast the program will be, and you have not written a line yet. If the number is too large, you need a better note, not better code.

### Step 8: When the rules look back

Four days of holiday. Each day you go swimming, hiking or reading. Each is a different amount of fun on each day, and you **never do the same thing two days in a row**.

First try: the note says *day 3 is next.* Do the test. Somebody who hiked yesterday may not hike today, and somebody who swam may. Two futures. So the note is too small, and what makes the difference is *yesterday*. Write it down: *day 3 is next, and yesterday was hiking.*

And the day before yesterday? It changes nothing about today. Leave it off.

### Step 9: Seen from another side

**A saved game.** Think of a computer game that you can save. What has to be in the file, so that you can go on tomorrow? Where you are, how much health you have, which keys. Not the way you walked, and not every monster you have met. The file is small, although millions of different evenings lead to it. A good state is a good saved game.

**A map.** Every note is a place, and every decision is a road to another place. If two travellers stand at the same place, they have the same roads ahead of them, wherever they came from. That is the same test again. Finding the state means drawing this map. After that, you only look for the best way through it.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The bag |
| --- | --- |
| Question | `best(i, room)`: the most euros from the things `i`, `i + 1` and so on, if `room` kg are free |
| Choices | leave thing `i`, or take it if it fits |
| Rule | the larger of `best(i + 1, room)` and `worth[i] + best(i + 1, room - kg[i])` |
| Stop | no more things: 0 |
| Order | later things before earlier ones |
| Answer | `best(0, 10)` |
| Cost | one question for each thing and each kg, two looks: `O(things × limit)` |

</div>

### A map of common notes

Most problems need one of these notes. Each has a page of its own.

| You decide about | The note says | Page |
| --- | --- | --- |
| one thing after the other | how far you are | [Decisions Along a Line](/algorithms/dynamic-programming/along-a-line/) |
| things, with a limit | how far you are, and how much is left | [Knapsacks](/algorithms/dynamic-programming/knapsack/) |
| a grid, or two texts | how far you are in both directions | [Grids and Two Sequences](/algorithms/dynamic-programming/grids-and-sequences/) |
| rules that look back | how far you are, and what mode you are in | [States That Switch](/algorithms/dynamic-programming/modes/) |
| where to cut, what to merge | from where to where | [Ranges](/algorithms/dynamic-programming/ranges/) |
| a tree | which node you are at | [Trees and Graphs Without Circles](/algorithms/dynamic-programming/trees-and-dags/) |
| the order of a few things | which ones are done | [Subsets](/algorithms/dynamic-programming/subsets/) |
| dice, or another player | the situation, and whose turn it is | [Counting, Chance and Games](/algorithms/dynamic-programming/counting-chance-games/) |

## What people get wrong

- **"The more on the note, the better."** The answer stays right, but every extra number multiplies the number of notes. Take off whatever changes nothing about the future.
- **"The best so far belongs on it."** That is the answer, not the question. See Step 6.
- **"I keep the best so far, and go on from there."** That was the note with too little on it. The best *past* is not always the start of the best *whole*.
- **"A state is always two numbers."** The coins needed one, the bag needs two, and two bags need three. The future decides, not the pattern.
- **"It gives the right answer for my example, so the state is right."** The note of Step 3 is right for many bags. Look for two histories with different futures, or compare with a program that tries everything.
- **"The list of the packed things must be in there, I want to know them at the end."** You will. Walk back through the finished table, as with the coins.

## Try it yourself

{% include viz.html type="state-lab" %}

1. Let a note remember **only the next thing**. In which step is the bag thrown away that would have won?
2. Let it remember **everything in the bag**. Do two roads ever lead to the same note?
3. Let it remember **the room that is left**. Find the note where 13 and 14 euros meet. Why may the 13 be forgotten?
4. Let all four things weigh the same: `2:9, 2:8, 2:14, 2:16`. Compare the number of notes again.

## In code

The same bag with all three notes. The last two functions differ only in what they use as the key of the notebook.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Item = tuple[int, int]  # kilograms, euros


def remember_too_little(items: list[Item], limit: int) -> tuple[int, int]:
    """One note for each i: the best bag so far, and nothing else. This is WRONG."""
    kilos, euros = 0, 0
    for kg, worth in items:
        if kilos + kg <= limit:  # it fits into the one bag that we kept
            kilos, euros = kilos + kg, euros + worth
    return euros, len(items) + 1


def remember_everything(items: list[Item], limit: int) -> tuple[int, int]:
    """One note for each list of things in the bag. Right, but nothing ever repeats."""
    notes: dict[tuple[int, tuple[int, ...]], int] = {}

    def best(i: int, packed: tuple[int, ...]) -> int:
        if i == len(items):
            return 0
        if (i, packed) not in notes:
            kg, worth = items[i]
            answer = best(i + 1, packed)
            if sum(items[p][0] for p in packed) + kg <= limit:
                answer = max(answer, worth + best(i + 1, packed + (i,)))
            notes[i, packed] = answer
        return notes[i, packed]

    return best(0, ()), len(notes)


def remember_the_room(items: list[Item], limit: int) -> tuple[int, int]:
    """One note for each pair: which item is next, and how many kilograms are free."""
    notes: dict[tuple[int, int], int] = {}

    def best(i: int, room: int) -> int:
        if i == len(items):
            return 0
        if (i, room) not in notes:
            kg, worth = items[i]
            answer = best(i + 1, room)
            if kg <= room:
                answer = max(answer, worth + best(i + 1, room - kg))
            notes[i, room] = answer
        return notes[i, room]

    return best(0, limit), len(notes)


if __name__ == "__main__":
    flea_market = [(3, 14), (2, 9), (6, 30), (4, 16)]
    many = [(2 + i * 5 % 9, 10 + i * 7 % 23) for i in range(20)]
    for name, items, limit in (("4 things, 10 kg", flea_market, 10), ("20 things, 40 kg", many, 40)):
        print(name)
        for remember in (remember_too_little, remember_everything, remember_the_room):
            euros, notes = remember(items, limit)
            print(f"  {remember.__name__.replace('_', ' ')}: {euros} euros, {notes} notes")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

type Item = (usize, u32); // kilograms, euros

/// One note for each i: the best bag so far, and nothing else. This is WRONG.
fn remember_too_little(items: &[Item], limit: usize) -> (u32, usize) {
    let (mut kilos, mut euros) = (0, 0);
    for &(kg, worth) in items {
        if kilos + kg <= limit {
            kilos += kg; // it fits into the one bag that we kept
            euros += worth;
        }
    }
    (euros, items.len() + 1)
}

/// One note for each list of things in the bag. Right, but nothing ever repeats.
fn remember_everything(items: &[Item], limit: usize) -> (u32, usize) {
    type Notes = HashMap<(usize, Vec<usize>), u32>;
    fn best(items: &[Item], limit: usize, i: usize, packed: Vec<usize>, notes: &mut Notes) -> u32 {
        if i == items.len() {
            return 0;
        }
        if let Some(&answer) = notes.get(&(i, packed.clone())) {
            return answer;
        }
        let (kg, worth) = items[i];
        let mut answer = best(items, limit, i + 1, packed.clone(), notes);
        let kilos: usize = packed.iter().map(|&p| items[p].0).sum();
        if kilos + kg <= limit {
            let mut more = packed.clone();
            more.push(i);
            answer = answer.max(worth + best(items, limit, i + 1, more, notes));
        }
        notes.insert((i, packed), answer);
        answer
    }
    let mut notes = HashMap::new();
    (best(items, limit, 0, vec![], &mut notes), notes.len())
}

/// One note for each pair: which item is next, and how many kilograms are free.
fn remember_the_room(items: &[Item], limit: usize) -> (u32, usize) {
    type Notes = HashMap<(usize, usize), u32>;
    fn best(items: &[Item], i: usize, room: usize, notes: &mut Notes) -> u32 {
        if i == items.len() {
            return 0;
        }
        if let Some(&answer) = notes.get(&(i, room)) {
            return answer;
        }
        let (kg, worth) = items[i];
        let mut answer = best(items, i + 1, room, notes);
        if kg <= room {
            answer = answer.max(worth + best(items, i + 1, room - kg, notes));
        }
        notes.insert((i, room), answer);
        answer
    }
    let mut notes = HashMap::new();
    (best(items, 0, limit, &mut notes), notes.len())
}

fn main() {
    let flea_market = vec![(3, 14), (2, 9), (6, 30), (4, 16)];
    let many = (0..20)
        .map(|i| (2 + i * 5 % 9, 10 + i as u32 * 7 % 23))
        .collect();
    for (name, items, limit) in [
        ("4 things, 10 kg", flea_market, 10),
        ("20 things, 40 kg", many, 40),
    ] {
        println!("{name}");
        let (euros, notes) = remember_too_little(&items, limit);
        println!("  remember too little: {euros} euros, {notes} notes");
        let (euros, notes) = remember_everything(&items, limit);
        println!("  remember everything: {euros} euros, {notes} notes");
        let (euros, notes) = remember_the_room(&items, limit);
        println!("  remember the room: {euros} euros, {notes} notes");
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import "fmt"

type item struct{ kg, worth int }

// rememberTooLittle keeps one note for each i: the best bag so far, and nothing else. This is WRONG.
func rememberTooLittle(items []item, limit int) (euros, notes int) {
	kilos := 0
	for _, it := range items {
		if kilos+it.kg <= limit { // it fits into the one bag that we kept
			kilos += it.kg
			euros += it.worth
		}
	}
	return euros, len(items) + 1
}

// rememberEverything keeps one note for each list of things in the bag. Right, but nothing ever repeats.
func rememberEverything(items []item, limit int) (euros, count int) {
	notes := map[string]int{}
	var best func(i int, packed []int) int
	best = func(i int, packed []int) int {
		if i == len(items) {
			return 0
		}
		key := fmt.Sprint(i, packed)
		if answer, ok := notes[key]; ok {
			return answer
		}
		kilos := 0
		for _, p := range packed {
			kilos += items[p].kg
		}
		answer := best(i+1, packed)
		if kilos+items[i].kg <= limit {
			more := append(append([]int{}, packed...), i)
			answer = max(answer, items[i].worth+best(i+1, more))
		}
		notes[key] = answer
		return answer
	}
	return best(0, nil), len(notes)
}

// rememberTheRoom keeps one note for each pair: which item is next, and how many kilograms are free.
func rememberTheRoom(items []item, limit int) (euros, count int) {
	notes := map[[2]int]int{}
	var best func(i, room int) int
	best = func(i, room int) int {
		if i == len(items) {
			return 0
		}
		if answer, ok := notes[[2]int{i, room}]; ok {
			return answer
		}
		answer := best(i+1, room)
		if items[i].kg <= room {
			answer = max(answer, items[i].worth+best(i+1, room-items[i].kg))
		}
		notes[[2]int{i, room}] = answer
		return answer
	}
	return best(0, limit), len(notes)
}

func main() {
	fleaMarket := []item{{3, 14}, {2, 9}, {6, 30}, {4, 16}}
	var many []item
	for i := range 20 {
		many = append(many, item{2 + i*5%9, 10 + i*7%23})
	}
	show := func(name string, euros, notes int) {
		fmt.Printf("  remember %s: %d euros, %d notes\n", name, euros, notes)
	}
	try := func(items []item, limit int) {
		euros, notes := rememberTooLittle(items, limit)
		show("too little", euros, notes)
		euros, notes = rememberEverything(items, limit)
		show("everything", euros, notes)
		euros, notes = rememberTheRoom(items, limit)
		show("the room", euros, notes)
	}
	fmt.Println("4 things, 10 kg")
	try(fleaMarket, 10)
	fmt.Println("20 things, 40 kg")
	try(many, 40)
}
```

{% endraw %}

</div>
</div>

```text
4 things, 10 kg
  remember too little: 39 euros, 5 notes
  remember everything: 46 euros, 14 notes
  remember the room: 46 euros, 14 notes
20 things, 40 kg
  remember too little: 175 euros, 21 notes
  remember everything: 235 euros, 208900 notes
  remember the room: 235 euros, 602 notes
```

With four things, no two bags that wait for the same thing weigh the same. So nothing meets, and both programs write 14 notes. With twenty things, the notebook with everything in it is about 350 times as large.

## Put it to work

### One thing more on the note

The holiday. *Yesterday* is on the note, because the rule asks for it. Whoever simply takes the most fun of each day gets 27. Hiking on day 1 stands in the way of hiking on day 2.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache

NOTHING = 0  # the "activity" of the day before the holiday


def recursive(fun: list[list[int]]) -> int:
    @cache
    def best(day: int, yesterday: int) -> int:  # the most fun from this day on
        if day == len(fun):
            return 0
        return max(
            fun[day][today - 1] + best(day + 1, today)
            for today in (1, 2, 3)
            if today != yesterday
        )

    return best(0, NOTHING)


def iterative(fun: list[list[int]]) -> int:
    best = [[0] * 4 for _ in range(len(fun) + 1)]
    for day in reversed(range(len(fun))):  # needs day + 1, so begin with the last day
        for yesterday in (0, 1, 2, 3):
            best[day][yesterday] = max(
                fun[day][today - 1] + best[day + 1][today]
                for today in (1, 2, 3)
                if today != yesterday
            )
    return best[0][NOTHING]


def most_fun_today(fun: list[list[int]]) -> int:
    total, yesterday = 0, NOTHING
    for day in fun:
        today = max((t for t in (1, 2, 3) if t != yesterday), key=lambda t: day[t - 1])
        total, yesterday = total + day[today - 1], today
    return total


if __name__ == "__main__":
    #       swim, hike, read
    fun = [[7, 9, 4], [3, 8, 1], [6, 9, 2], [4, 7, 6]]
    assert recursive(fun) == iterative(fun)
    print("the most fun each day:", most_fun_today(fun))
    print("with looking ahead:", iterative(fun))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const NOTHING: usize = 0; // the "activity" of the day before the holiday

/// The most fun from this day on.
fn recursive(
    fun: &[[u32; 3]],
    day: usize,
    yesterday: usize,
    known: &mut [[Option<u32>; 4]],
) -> u32 {
    if day == fun.len() {
        return 0;
    }
    if let Some(answer) = known[day][yesterday] {
        return answer;
    }
    let mut best = 0;
    for today in 1..=3 {
        if today != yesterday {
            best = best.max(fun[day][today - 1] + recursive(fun, day + 1, today, known));
        }
    }
    known[day][yesterday] = Some(best);
    best
}

fn iterative(fun: &[[u32; 3]]) -> u32 {
    let mut best = vec![[0; 4]; fun.len() + 1];
    for day in (0..fun.len()).rev() {
        // needs day + 1, so begin with the last day
        for yesterday in 0..=3 {
            let allowed = (1..=3).filter(|&today| today != yesterday);
            let totals = allowed.map(|today| fun[day][today - 1] + best[day + 1][today]);
            best[day][yesterday] = totals.max().unwrap();
        }
    }
    best[0][NOTHING]
}

fn most_fun_today(fun: &[[u32; 3]]) -> u32 {
    let (mut total, mut yesterday) = (0, NOTHING);
    for day in fun {
        let allowed = (1..=3).filter(|&today| today != yesterday);
        yesterday = allowed.max_by_key(|&today| day[today - 1]).unwrap();
        total += day[yesterday - 1];
    }
    total
}

fn main() {
    //         swim, hike, read
    let fun = [[7, 9, 4], [3, 8, 1], [6, 9, 2], [4, 7, 6]];
    let known = &mut vec![[None; 4]; fun.len()];
    assert_eq!(recursive(&fun, 0, NOTHING, known), iterative(&fun));
    println!("the most fun each day: {}", most_fun_today(&fun));
    println!("with looking ahead: {}", iterative(&fun));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import "fmt"

const nothing = 0 // the "activity" of the day before the holiday

func recursive(fun [][3]int) int {
	known := map[[2]int]int{}
	var best func(day, yesterday int) int // the most fun from this day on
	best = func(day, yesterday int) int {
		if day == len(fun) {
			return 0
		}
		key := [2]int{day, yesterday}
		if answer, ok := known[key]; ok {
			return answer
		}
		for today := 1; today <= 3; today++ {
			if today != yesterday {
				known[key] = max(known[key], fun[day][today-1]+best(day+1, today))
			}
		}
		return known[key]
	}
	return best(0, nothing)
}

func iterative(fun [][3]int) int {
	best := make([][4]int, len(fun)+1)
	for day := len(fun) - 1; day >= 0; day-- { // needs day + 1, so begin with the last day
		for yesterday := range 4 {
			for today := 1; today <= 3; today++ {
				if today != yesterday {
					best[day][yesterday] = max(best[day][yesterday], fun[day][today-1]+best[day+1][today])
				}
			}
		}
	}
	return best[0][nothing]
}

func mostFunToday(fun [][3]int) (total int) {
	yesterday := nothing
	for _, day := range fun {
		choice := nothing
		for today := 1; today <= 3; today++ {
			if today != yesterday && (choice == nothing || day[today-1] > day[choice-1]) {
				choice = today
			}
		}
		total, yesterday = total+day[choice-1], choice
	}
	return total
}

func main() {
	//              swim, hike, read
	fun := [][3]int{{7, 9, 4}, {3, 8, 1}, {6, 9, 2}, {4, 7, 6}}
	if recursive(fun) != iterative(fun) {
		panic("they disagree")
	}
	fmt.Println("the most fun each day:", mostFunToday(fun))
	fmt.Println("with looking ahead:", iterative(fun))
}
```

{% endraw %}

</div>
</div>

```text
the most fun each day: 27
with looking ahead: 28
```

### A decision can be large

Break a text into lines, so that the right margin looks as even as possible. A line has 6 places, and a space between two words takes one of them. A line with 5 empty places is much uglier than five lines with one empty place each, so the cost of a line is the *square* of its empty places. The last line costs nothing.

Here, one decision is a whole line: "the next line ends just before the word `j`". What does the colleague need to know after that? Only **where the next line begins**. One number. All lines above it are printed, and nothing about them matters.

You do not have to know where the first line should end, either. *Try every end*, and take the best. When you do not know the right choice, that is always the way out.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache
from math import inf


def cost(words: list[str], width: int, i: int, j: int) -> float:
    """How ugly is a line with the words i to j-1? The empty places, squared. The last line costs nothing."""
    free = width - len(" ".join(words[i:j]))
    if free < 0:
        return inf
    return 0 if j == len(words) else free**2


def recursive(words: list[str], width: int) -> float:
    @cache
    def ugly(i: int) -> float:  # the best for all words from i on, if a new line begins at i
        if i == len(words):
            return 0
        return min(cost(words, width, i, j) + ugly(j) for j in range(i + 1, len(words) + 1))

    return ugly(0)


def iterative(words: list[str], width: int) -> tuple[float, list[str]]:
    n = len(words)
    ugly, next_line = [inf] * n + [0], [n] * (n + 1)
    for i in reversed(range(n)):  # ugly[i] needs later ones, so begin at the end
        for j in range(i + 1, n + 1):
            total = cost(words, width, i, j) + ugly[j]
            if total < ugly[i]:
                ugly[i], next_line[i] = total, j
    lines, i = [], 0
    while i < n:
        lines.append(" ".join(words[i : next_line[i]]))
        i = next_line[i]
    return ugly[0], lines


def fill_each_line(words: list[str], width: int) -> list[str]:
    """What most programs do: put as much as possible into each line."""
    lines = [words[0]]
    for word in words[1:]:
        if len(lines[-1]) + 1 + len(word) <= width:
            lines[-1] += " " + word
        else:
            lines.append(word)
    return lines


if __name__ == "__main__":
    words, width = "The ox is clear".split(), 6
    ugly, lines = iterative(words, width)
    assert ugly == recursive(words, width)
    greedy = fill_each_line(words, width)
    greedy_ugly = sum((width - len(line)) ** 2 for line in greedy[:-1])
    print("fill each line:", " | ".join(greedy), "cost", greedy_ugly)
    print("look ahead:    ", " | ".join(lines), "cost", ugly)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const TOO_LONG: usize = usize::MAX / 2;

/// How ugly is a line with the words i to j-1? The empty places, squared. The last line costs nothing.
fn cost(words: &[&str], width: usize, i: usize, j: usize) -> usize {
    match width.checked_sub(words[i..j].join(" ").len()) {
        None => TOO_LONG,
        Some(_) if j == words.len() => 0,
        Some(free) => free * free,
    }
}

/// The best for all words from i on, if a new line begins at i.
fn recursive(words: &[&str], width: usize, i: usize, known: &mut [Option<usize>]) -> usize {
    if i == words.len() {
        return 0;
    }
    if let Some(answer) = known[i] {
        return answer;
    }
    let ends = i + 1..=words.len();
    let answer = ends
        .map(|j| cost(words, width, i, j) + recursive(words, width, j, known))
        .min()
        .unwrap();
    known[i] = Some(answer.min(TOO_LONG));
    answer.min(TOO_LONG)
}

fn iterative(words: &[&str], width: usize) -> (usize, Vec<String>) {
    let n = words.len();
    let (mut ugly, mut next_line) = (vec![TOO_LONG; n + 1], vec![n; n + 1]);
    ugly[n] = 0;
    for i in (0..n).rev() {
        // ugly[i] needs later ones, so begin at the end
        for j in i + 1..=n {
            let total = cost(words, width, i, j) + ugly[j];
            if total < ugly[i] {
                (ugly[i], next_line[i]) = (total, j);
            }
        }
    }
    let (mut lines, mut i) = (vec![], 0);
    while i < n {
        lines.push(words[i..next_line[i]].join(" "));
        i = next_line[i];
    }
    (ugly[0], lines)
}

/// What most programs do: put as much as possible into each line.
fn fill_each_line(words: &[&str], width: usize) -> Vec<String> {
    let mut lines = vec![words[0].to_string()];
    for word in &words[1..] {
        let line = lines.last_mut().unwrap();
        if line.len() + 1 + word.len() <= width {
            *line = format!("{line} {word}");
        } else {
            lines.push(word.to_string());
        }
    }
    lines
}

fn main() {
    let words: Vec<&str> = "The ox is clear".split(' ').collect();
    let width = 6;
    let (ugly, lines) = iterative(&words, width);
    assert_eq!(
        ugly,
        recursive(&words, width, 0, &mut vec![None; words.len()])
    );
    let greedy = fill_each_line(&words, width);
    let but_the_last = &greedy[..greedy.len() - 1];
    let greedy_ugly: usize = but_the_last.iter().map(|l| (width - l.len()).pow(2)).sum();
    println!("fill each line: {} cost {greedy_ugly}", greedy.join(" | "));
    println!("look ahead:     {} cost {ugly}", lines.join(" | "));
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

const tooLong = math.MaxInt32

// cost says how ugly a line with the words i to j-1 is: the empty places, squared. The last line costs nothing.
func cost(words []string, width, i, j int) int {
	free := width - len(strings.Join(words[i:j], " "))
	if free < 0 {
		return tooLong
	}
	if j == len(words) {
		return 0
	}
	return free * free
}

func recursive(words []string, width int) int {
	known := map[int]int{len(words): 0}
	var ugly func(i int) int // the best for all words from i on, if a new line begins at i
	ugly = func(i int) int {
		if answer, ok := known[i]; ok {
			return answer
		}
		best := tooLong
		for j := i + 1; j <= len(words); j++ {
			best = min(best, cost(words, width, i, j)+ugly(j))
		}
		known[i] = best
		return best
	}
	return ugly(0)
}

func iterative(words []string, width int) (int, []string) {
	n := len(words)
	ugly, nextLine := make([]int, n+1), make([]int, n+1)
	for i := n - 1; i >= 0; i-- { // ugly[i] needs later ones, so begin at the end
		ugly[i] = tooLong
		for j := i + 1; j <= n; j++ {
			if total := cost(words, width, i, j) + ugly[j]; total < ugly[i] {
				ugly[i], nextLine[i] = total, j
			}
		}
	}
	var lines []string
	for i := 0; i < n; i = nextLine[i] {
		lines = append(lines, strings.Join(words[i:nextLine[i]], " "))
	}
	return ugly[0], lines
}

// fillEachLine is what most programs do: put as much as possible into each line.
func fillEachLine(words []string, width int) []string {
	lines := []string{words[0]}
	for _, word := range words[1:] {
		last := len(lines) - 1
		if len(lines[last])+1+len(word) <= width {
			lines[last] += " " + word
		} else {
			lines = append(lines, word)
		}
	}
	return lines
}

func main() {
	words, width := strings.Fields("The ox is clear"), 6
	ugly, lines := iterative(words, width)
	if ugly != recursive(words, width) {
		panic("they disagree")
	}
	greedy, greedyUgly := fillEachLine(words, width), 0
	for _, line := range greedy[:len(greedy)-1] {
		greedyUgly += (width - len(line)) * (width - len(line))
	}
	fmt.Println("fill each line:", strings.Join(greedy, " | "), "cost", greedyUgly)
	fmt.Println("look ahead:    ", strings.Join(lines, " | "), "cost", ugly)
}
```

</div>
</div>

```text
fill each line: The ox | is | clear cost 16
look ahead:     The | ox is | clear cost 10
```

## How to recognise it

This is a procedure, and it works for every problem in this section:

1. **Put the decisions in a row.** Bring in an order if the problem has none.
2. **Stand in the middle.** Somebody takes over. What do they have to know?
3. **Begin with too little**, usually just "how far am I?"
4. **Look for two histories with the same note and different futures.** Found some? Add what makes the difference, and repeat this step.
5. **Take off what is not needed.** Often a sum is enough instead of a list, "yes or no" instead of a number, the last one instead of all.
6. **Count the notes.** Up to some ten million is fine.
7. **Ask the smallest question aloud, and answer it in words.** That is the stop, and it is not always 0. In how many ways can you pay nothing? One. How cheap is something impossible? Infinitely expensive. And sometimes the end still costs something, such as the way home, or letters that are left over.

It is not dynamic programming if step 4 never ends, and the note finally has to hold the whole history. A colleague who colours a map has to know the colours of nearly everything. Then use [backtracking](/algorithms/techniques/backtracking/).

## Check yourself

<details class="check">
<summary>Paying 6 cents with coins of 4, 3 and 1: name three histories that lead to the note “2 cents are left”.</summary>
<p>A single 4. A 3 and a 1. A 1 and a 3. Four 1s are another one. They all have the same future, so the answer for 2 cents is worked out once.</p>
</details>

<details class="check">
<summary>A new rule: at most 3 things in the bag. What do you add to the note, and how many notes are there at most, with 20 things and 40 kg?</summary>
<p>How many more things you may take: 0 to 3. That makes 20 × 41 × 4 = 3,280 notes at most.</p>
</details>

<details class="check">
<summary>The bag holds at most 10 kg and at most 20 litres. What is on the note?</summary>
<p>The next thing, the free kilograms, and the free litres. Two bags with the same free weight but different free space have different futures.</p>
</details>

<details class="check">
<summary>On holiday, you now want to do everything at most once within three days. What is on the note?</summary>
<p>The day, yesterday's activity, and that of the day before. The rule looks two days back, and so must the note.</p>
</details>

<details class="check">
<summary>Breaking lines: if one decision is only one word (“same line, or a new one?”), what is on the note then?</summary>
<p>The next word, and how many places are still free in the current line. The state depends on how you cut the work into decisions. Larger decisions often need a smaller note.</p>
</details>

## Practice

**Too little, too much, or just right?** In these four, the note has already been written. You only have to judge it. Do the test before you click: look for two histories with the same note and different futures. Then cross out one thing after the other, and ask whether anybody would miss it. And keep in mind that only what depends on **what you have done so far** belongs on the note. What is the same for everybody, such as a list of prices, stands in the problem.

*The stairs.*

{% include drill.html id="note-stairs" %}

*The petrol stations.*

{% include drill.html id="note-petrol" %}

*Five digits.*

{% include drill.html id="note-digits" %}

*The knight.*

{% include drill.html id="note-knight" %}

From now on, you write the note yourself. Look for two histories with the same note, and make sure that their futures are equal. Only then write the code.

**Only the note.** No code here. What does the colleague have to know?

1. A robot goes from the top left to the bottom right of a chessboard, only right and down, and collects coins.
2. The same robot may break through a wall, but only twice.
3. Is `applepie` a row of words from a dictionary?
4. A burglar goes along a street, and never breaks into two neighbouring houses.
5. You trade in wheat, one sack at a time: buy, sell, buy, sell. After a sale you rest for one day.

<details class="check">
<summary>Answers</summary>
<p><strong>1.</strong> The row and the column. Coins in the robot's bag do not matter for the rest of the way.</p>
<p><strong>2.</strong> The row, the column, and how many walls it may still break.</p>
<p><strong>3.</strong> Where the next word begins.</p>
<p><strong>4.</strong> The next house, and whether the one before it was robbed. Or only the next house that is allowed: whoever robs one jumps two houses ahead.</p>
<p><strong>5.</strong> The day, and one of three modes: I have a sack, I have none, I am resting.</p>
</details>

**With code.**

1. **Two bags.** The things from the flea market, and two bags of 5 kg each. (39)
2. **Not too many.** One bag of 10 kg, but only one thing. Then one bag of 9 kg with at most three things. (30 and 44)
3. **Stepping stones.** Stepping on the five stones costs 4, 9, 8, 7 and 5. You may leap over two of them, but not over two in a row. (17)
4. **The battery.** In each of six hours, you either work or charge. Work uses 40 % of the battery, and in the hours 1 to 6 it earns 5, 6, 3, 8, 7 and 2 euros. An hour of charging earns nothing, and the battery is full again. It is also full at the beginning. How much can you earn? (26)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Does the colleague know enough with “7 kg are free in total”?</p>
<p><strong>2.</strong> One more number, and it goes down with every thing you take.</p>
<p><strong>3.</strong> After a leap, the next leap is forbidden. That is a difference in the future.</p>
<p><strong>4.</strong> The hour and the charge. How many different charges are there at all?</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from functools import cache
from math import inf


def two_bags(items: list[tuple[int, int]], first: int, second: int) -> int:
    """1. State: (which item is next, room in bag 1, room in bag 2)."""

    @cache
    def best(i: int, a: int, b: int) -> int:
        if i == len(items):
            return 0
        kg, worth = items[i]
        answer = best(i + 1, a, b)
        if kg <= a:
            answer = max(answer, worth + best(i + 1, a - kg, b))
        if kg <= b:
            answer = max(answer, worth + best(i + 1, a, b - kg))
        return answer

    return best(0, first, second)


def at_most(items: list[tuple[int, int]], limit: int, count: int) -> int:
    """2. State: (item, room, how many more things you may take)."""

    @cache
    def best(i: int, room: int, more: int) -> int:
        if i == len(items) or more == 0:
            return 0
        kg, worth = items[i]
        take = worth + best(i + 1, room - kg, more - 1) if kg <= room else 0
        return max(best(i + 1, room, more), take)

    return best(0, limit, count)


def crossing(costs: list[int], leaps: int) -> float:
    """3. State: (stone, leaps left, did I leap over the stone before this one?)."""

    @cache
    def cheapest(i: int, left: int, leapt: bool) -> float:
        if i == len(costs):
            return 0
        step = costs[i] + cheapest(i + 1, left, False)
        leap = cheapest(i + 1, left - 1, True) if left and not leapt else inf
        return min(step, leap)

    return cheapest(0, leaps, False)


def battery(gain: list[int], use: int, full: int) -> int:
    """4. Each hour: work (earn, use charge) or charge up fully. State: (hour, charge)."""

    @cache
    def most(hour: int, charge: int) -> int:
        if hour == len(gain):
            return 0
        rest = most(hour + 1, full)
        return max(rest, gain[hour] + most(hour + 1, charge - use)) if charge >= use else rest

    return most(0, full)


if __name__ == "__main__":
    things = [(3, 14), (2, 9), (6, 30), (4, 16)]
    print(two_bags(things, 5, 5), at_most(things, 10, 1), at_most(things, 9, 3))  # 39 30 44
    print(crossing([4, 9, 8, 7, 5], 2))  # 17
    print(battery([5, 6, 3, 8, 7, 2], 40, 100))  # 26
```

</details>
