---
title: Recursive to Iterative and Back
kind: technique
description: A recursion with a notebook and a table with loops are one thought in two spellings. Five moves turn the first into the second, almost without thinking, and the same moves backwards explain any table that you find.
level: Beginner
time: 55 min
prereqs:
  - /algorithms/dynamic-programming/finding-the-state/
next:
  - /algorithms/dynamic-programming/along-a-line/
---

## The problem

Your recursion with a notebook is right. Then somebody asks for 5,000 cents instead of 6, and Python stops with a `RecursionError`: too many calls are waiting inside each other. You need the version with loops.

Or the other way round. You find three lines of loops that somebody else has written, with `t[i][j]` and `t[i-1][j-1]`, and nobody knows why they work.

Many people think up the two versions separately, and get lost twice. That is not necessary. They are **the same thought, spelled differently**, and there is a dictionary for the translation.

## Building the idea

### Step 1: Put them side by side

The bag from the last page, first as a recursion:

```python
@cache
def best(i, room):
    if i == n:
        return 0
    kg, worth = items[i]
    answer = best(i + 1, room)
    if kg <= room:
        answer = max(answer, worth + best(i + 1, room - kg))
    return answer

best(0, limit)
```

And as a table:

```python
best = [[0] * (limit + 1) for _ in range(n + 1)]
for i in reversed(range(n)):
    for room in range(limit + 1):
        kg, worth = items[i]
        answer = best[i + 1][room]
        if kg <= room:
            answer = max(answer, worth + best[i + 1][room - kg])
        best[i][room] = answer

best[0][limit]
```

Look at the middle. The lines are the same ones. Only the brackets have changed.

### Step 2: The dictionary

| In the recursion | In the table |
| --- | --- |
| the function `best(…)` | the table `best[…]` |
| each argument | an axis: `i` is the row, `room` is the column |
| all values that an argument can have | how long the axis is |
| the stop, `i == n` | fields that are filled before the loops begin |
| a call, `best(i + 1, room)` | a look, `best[i + 1][room]` |
| `return answer` | `best[i][room] = answer` |
| the first call, `best(0, limit)` | the field that you read at the end |
| *the order comes by itself* | **you must find the order** |

Every line but the last is copying.

### Step 3: The five moves

1. **Table.** One axis for each argument, as long as the values that it can have. `i` goes from 0 to `n`, which makes `n + 1` rows. `room` goes from 0 to `limit`, which makes `limit + 1` columns.
2. **Stop.** Write the answers of the smallest questions into it. Here the last row is 0. If the loops come past such a field later, keep the `if` for the stop in the body too. Otherwise the answer is overwritten, and nothing complains.
3. **Loops.** One around the other, one for each argument.
4. **Body.** Copy it. Round brackets become square ones, and `return` becomes an assignment.
5. **Order.** Find out in which direction each loop has to run. This is the only move that needs thought.

### Step 4: The order

A field may be read only after it has been written. In the recursion, this happens by itself: a call waits until the answer is there. A loop does not wait for anybody.

So look at the calls, and at what happens to each argument in them:

| In the calls, the argument | The loop runs | Example |
| --- | --- | --- |
| gets **larger**: `i + 1` | **backwards**, from large to small | the bag, `i` |
| gets **smaller**: `rest - coin` | **forwards**, from small to large | the coins, `rest` |
| does what it likes, but the *outer* one always changes | as you like | the bag, `room` |

Draw it once, and it stays with you. Take one field, and draw an arrow to each field that it asks:

```text
              room   0  1  2  3  4  5  6  7  8  9 10
the radio     i=0    .  .  .  .  .  .  .  .  .  .  ■    asks two fields
the vase      i=1    .  .  .  .  .  .  .  ▼  .  .  ▼    in the row below it
the lamp      i=2    .  .  .  .  .  .  .  .  .  .  .
the books     i=3    .  .  .  .  .  .  .  .  .  .  .
nothing left  i=4    0  0  0  0  0  0  0  0  0  0  0    ready from the beginning
```

All arrows point to the next `i`, one row further down in the picture. So the lowest row must be ready first. The loop begins with the last `i`, and goes back to 0. It runs *against the arrows*. Within a row, no field asks another one, so there you are free.

### Step 5: The wrong order does not complain

Let `i` run forwards instead, from 0 to 3. No error. The program says 14 euros instead of 46, because every field reads zeros that nobody has filled in yet.

There are two ways to protect yourself:

- **Begin with `None`** instead of 0 in all fields that are not a stop. Whoever reads too early now gets an error, not a wrong number. When everything works, change it back.
- **Ask the recursion.** It has written its answers down in an order that *works*. For 6 cents, `list(notebook)` gives `1, 2, 3, 4, 5, 6`. Look at such a list for a small example, and you see how the loop has to run.

### Step 6: Two ends at once

Now a harder one. Delete as few letters as possible from a word, so that what is left reads the same from both sides. From `character` you can keep `carac`, 5 letters.

What is on the note? The piece of the word that is still open: from letter `i` to letter `j`. If its two ends are equal, keep both. If not, one of them has to go, so try both.

```python
@cache
def longest(i, j):
    if i > j:
        return 0
    if i == j:
        return 1
    if word[i] == word[j]:
        return 2 + longest(i + 1, j - 1)
    return max(longest(i + 1, j), longest(i, j - 1))
```

Only the order needs thought. In the calls, `i` gets larger, so its loop runs backwards. `j` gets smaller, so its loop runs forwards:

```python
for i in reversed(range(n)):
    longest[i][i] = 1
    for j in range(i + 1, n):
        if word[i] == word[j]:
            longest[i][j] = 2 + longest[i + 1][j - 1]
        else:
            longest[i][j] = max(longest[i + 1][j], longest[i][j - 1])
```

```text
     c  h  a  r  a  c  t  e  r
  c  1  1  1  1  3  5  5  5 [5]    the answer: longest(0, 8)
  h  ·  1  1  1  3  3  3  3  3
  a  ·  ·  1  1  3  3  3  3  3
  r  ·  ·  ·  1  1  1  1  1  3
  a  ·  ·  ·  ·  1  1  1  1  1
  c  ·  ·  ·  ·  ·  1  1  1  1
  t  ·  ·  ·  ·  ·  ·  1  1  1
  e  ·  ·  ·  ·  ·  ·  ·  1  1
  r  ·  ·  ·  ·  ·  ·  ·  ·  1    begin down here
```

Each field asks its left neighbour, the one below, and the one diagonally between them. The answer is at the *top right*. It is always where the first call points, and that can be anywhere.

You could also fill in all pieces of length 1 first, then all of length 2, and so on. Shorter pieces before longer ones: this always works if the note says "from here to there".

### Step 7: And back again

You find this, and nobody can tell you what it does:

```python
t = [1] + [0] * n
for i in range(1, n + 1):
    for c in (4, 3, 1):
        if c <= i:
            t[i] += t[i - c]
print(t[n])
```

Do the moves backwards. The table becomes a function, its index the argument. The start values become the stop. **Throw the loop over `i` away**, since a recursion finds its own order. In the body, square brackets become round. The field that is read at the end becomes the first call.

```python
@cache
def t(i):
    if i == 0:
        return 1
    return sum(t(i - c) for c in (4, 3, 1) if c <= i)

print(t(n))
```

Now read it aloud. "There is one way to pay nothing. Otherwise, try every coin, and add up the ways for what is left." It counts the *orders* in which `n` cents can be paid. That sentence was hidden in the loops, and it was missing in the program. So whenever a table is a mystery to you, turn it back into a recursion, and say in one sentence what `t(i)` means.

Not every loop disappears: `for c in …` is no loop over questions. It goes through the *choices*, and stays in both versions.

### Step 8: Is your recursion ready?

Many people write their first attempt like this, and wonder where to put the notebook:

```python
def go(i, room, euros):
    global record
    if i == n:
        record = max(record, euros)
        return
    ...
```

It carries the money along, and returns nothing. There is nothing to write down, and with `euros` as an argument, hardly any question comes back. A recursion can be translated only if

1. it **returns** its answer, and does not collect it somewhere else;
2. the answer depends on **nothing but the arguments**;
3. the arguments are only what the [note](/algorithms/dynamic-programming/finding-the-state/) needs.

The repair is always the same. Do not carry "how much so far" *down*. Return "how much can still be added" *up*. `go(i, room, euros)` becomes `best(i, room)`.

### Step 9: From the front, or from the back?

You will meet two kinds of tables, and they look like opposites.

- `best(i, room)`: the most from the things `i` **and later**. The stop is behind the last thing, the loop runs backwards, and the answer is in row 0. This is how a recursion likes to think: "What can still happen?"
- `best(n, room)`: the most from the **first `n`** things. The stop is "no things at all", the loop runs forwards, and the answer is in the last row. This is how most tables in books are written: "What could have happened so far?"

One is the mirror image of the other. Both decide about each thing once, and both give 46. The first looks at the *first* decision, the second at the *last* one. Take what you find easier to say. From the next page on, tables will mostly run from the front.

One thing to watch out for: in the second kind, `n` is no longer the number of *all* things. It is an argument, and says how many of them you look at. And since Python begins to count at 0, thing number `n` is `items[n - 1]`.

### Step 10: Seen from another side

**A kitchen.** In a restaurant, somebody orders soup. The cook needs stock, sends for it, and that person needs carrots. Everything begins with the *order*, and only what is needed gets made. That is recursion. For a buffet, everything is prepared in advance: first the carrots, then the stock, then the soup. Nobody asks, but somebody must have made a **plan**: what comes before what? Those are the loops. The soup is the same.

### Which one when?

| | Recursion with a notebook | Table with loops |
| --- | --- | --- |
| Order | comes by itself | you have to find it |
| What is worked out | only what is asked for | everything |
| Limit | how deep calls may wait. In Python about 1,000 | only the memory |
| Speed | somewhat slower for each question | fast |
| Saving memory | hardly possible | often one row is enough, see [Faster and Smaller](/algorithms/dynamic-programming/faster-and-smaller/) |
| Good for | finding the rule, and for strange or sparse questions | the finished program |

The best way for beginners and experts alike: **think in recursion, check it on small examples, and translate it only if you need to.**

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | Recursion to loops |
| --- | --- |
| Arguments | become the axes, as long as the values they can have |
| Stop | becomes fields that are filled first |
| Calls | become looks: `f(i + 1)` is `f[i + 1]` |
| Return | becomes an assignment |
| Order | an argument that grows in the calls: the loop runs backwards. One that shrinks: forwards |
| First call | becomes the field that you read at the end |
| And back | read this card from the right to the left, throw the loops over the arguments away, and add a notebook |

</div>

## What people get wrong

- **"The version with loops is another algorithm."** It asks the same questions, and has the same rule. Only the order is written down.
- **"Loops make it fast."** The *notebook* makes it fast. Loops only save the calls, which is a small factor. A recursion that forgets needs 34,000 years.
- **"A loop always runs from 0 to the end."** It runs against the arrows. For the bag, that was from the last thing back to the first.
- **"The answer is in the last field."** It is where the first call points: in row 0, at the top right, or it is the largest number of the whole table.
- **"Row 0 is the stop."** The stop is where the recursion stops. For the bag, that is row `n`, one more than there are things.
- **"If the order is wrong, I will notice."** You will not. See Step 5.

## Try it yourself

{% include viz.html type="dp-table" problem="bag" %}

1. Choose **With a loop**. Which row comes first? What does a field in it look at?
2. Choose **By asking**. It is the same table, but in which order do the fields fill up? How many are never asked for?

And the text with two ends:

{% include viz.html type="dp-table" problem="mirror" %}

1. Run both loops: **i backwards, j forwards** and **short ranges first**. The orders are different, and the numbers are the same. Why may both of them do it?
2. Choose a word of your own. Where does a 1 come from, and where a jump of 2?

## In code

Both problems in both spellings. Compare the two functions of each pair line by line. In Rust and Go, there is no `@cache`, so there you see the notebook itself.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache

Item = tuple[int, int]  # kilograms, euros


def bag_recursive(items: list[Item], limit: int) -> int:
    @cache
    def best(i: int, room: int) -> int:
        if i == len(items):
            return 0
        kg, worth = items[i]
        answer = best(i + 1, room)
        if kg <= room:
            answer = max(answer, worth + best(i + 1, room - kg))
        return answer

    return best(0, limit)


def bag_iterative(items: list[Item], limit: int) -> int:
    best = [[0] * (limit + 1) for _ in range(len(items) + 1)]
    for i in reversed(range(len(items))):  # best[i] needs best[i + 1]: backwards
        for room in range(limit + 1):  # any order, since it needs only the row i + 1
            kg, worth = items[i]
            answer = best[i + 1][room]
            if kg <= room:
                answer = max(answer, worth + best[i + 1][room - kg])
            best[i][room] = answer
    return best[0][limit]


def mirror_recursive(word: str) -> int:
    """The longest text that reads the same both ways, if you may delete letters."""

    @cache
    def longest(i: int, j: int) -> int:  # within the letters from i to j
        if i > j:
            return 0
        if i == j:
            return 1
        if word[i] == word[j]:
            return 2 + longest(i + 1, j - 1)
        return max(longest(i + 1, j), longest(i, j - 1))

    return longest(0, len(word) - 1)


def mirror_iterative(word: str) -> int:
    n = len(word)
    longest = [[0] * n for _ in range(n + 1)]  # 0 is right for every i > j
    for i in reversed(range(n)):  # needs i + 1: backwards
        longest[i][i] = 1
        for j in range(i + 1, n):  # needs j - 1: forwards
            if word[i] == word[j]:
                longest[i][j] = 2 + longest[i + 1][j - 1]
            else:
                longest[i][j] = max(longest[i + 1][j], longest[i][j - 1])
    return longest[0][n - 1]


if __name__ == "__main__":
    flea_market = [(3, 14), (2, 9), (6, 30), (4, 16)]
    print("bag:", bag_recursive(flea_market, 10), bag_iterative(flea_market, 10))
    print("mirror:", mirror_recursive("character"), mirror_iterative("character"))
    x = 1
    for _ in range(200):
        # home-made random numbers, the same in all three languages
        dice = [(x := x * 48271 % 2147483647) >> 8 for _ in range(16)]
        items = [(1 + a % 9, b % 50) for a, b in zip(dice[:8], dice[8:])]
        assert bag_recursive(items, 20) == bag_iterative(items, 20)
        word = "".join("abc"[d % 3] for d in dice)
        assert mirror_recursive(word) == mirror_iterative(word)
    print("both ways agree on 200 random bags and 200 random words")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Item = (usize, u32); // kilograms, euros
type Known = Vec<Vec<Option<u32>>>;

fn bag_recursive(items: &[Item], i: usize, room: usize, known: &mut Known) -> u32 {
    if i == items.len() {
        return 0;
    }
    if let Some(answer) = known[i][room] {
        return answer;
    }
    let (kg, worth) = items[i];
    let mut answer = bag_recursive(items, i + 1, room, known);
    if kg <= room {
        answer = answer.max(worth + bag_recursive(items, i + 1, room - kg, known));
    }
    known[i][room] = Some(answer);
    answer
}

fn bag_iterative(items: &[Item], limit: usize) -> u32 {
    let mut best = vec![vec![0; limit + 1]; items.len() + 1];
    for i in (0..items.len()).rev() {
        // best[i] needs best[i + 1]: backwards
        for room in 0..=limit {
            // any order, since it needs only the row i + 1
            let (kg, worth) = items[i];
            let mut answer = best[i + 1][room];
            if kg <= room {
                answer = answer.max(worth + best[i + 1][room - kg]);
            }
            best[i][room] = answer;
        }
    }
    best[0][limit]
}

/// The longest text within word[i..end] that reads the same both ways, if you may delete letters.
fn mirror_recursive(word: &[u8], i: usize, end: usize, known: &mut Known) -> u32 {
    if i >= end {
        return 0;
    }
    if i + 1 == end {
        return 1;
    }
    if let Some(answer) = known[i][end] {
        return answer;
    }
    let answer = if word[i] == word[end - 1] {
        2 + mirror_recursive(word, i + 1, end - 1, known)
    } else {
        let without_first = mirror_recursive(word, i + 1, end, known);
        without_first.max(mirror_recursive(word, i, end - 1, known))
    };
    known[i][end] = Some(answer);
    answer
}

fn mirror_iterative(word: &[u8]) -> u32 {
    let n = word.len();
    let mut longest = vec![vec![0; n + 1]; n + 1]; // 0 is right for every empty piece
    for i in (0..n).rev() {
        // needs i + 1: backwards
        longest[i][i + 1] = 1;
        for end in i + 2..=n {
            // needs end - 1: forwards
            longest[i][end] = if word[i] == word[end - 1] {
                2 + longest[i + 1][end - 1]
            } else {
                longest[i + 1][end].max(longest[i][end - 1])
            };
        }
    }
    longest[0][n]
}

fn main() {
    let bag = |items: &[Item], limit| {
        let known = &mut vec![vec![None; limit + 1]; items.len()];
        bag_recursive(items, 0, limit, known)
    };
    let mirror = |word: &[u8]| {
        let known = &mut vec![vec![None; word.len() + 1]; word.len()];
        mirror_recursive(word, 0, word.len(), known)
    };
    let flea_market = [(3, 14), (2, 9), (6, 30), (4, 16)];
    println!(
        "bag: {} {}",
        bag(&flea_market, 10),
        bag_iterative(&flea_market, 10)
    );
    println!(
        "mirror: {} {}",
        mirror(b"character"),
        mirror_iterative(b"character")
    );
    let mut x = 1u64;
    for _ in 0..200 {
        let mut roll = || {
            // home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647;
            (x >> 8) as usize
        };
        let dice: Vec<usize> = (0..16).map(|_| roll()).collect();
        let items: Vec<Item> = (0..8)
            .map(|i| (1 + dice[i] % 9, dice[i + 8] as u32 % 50))
            .collect();
        assert_eq!(bag(&items, 20), bag_iterative(&items, 20));
        let word: Vec<u8> = dice.iter().map(|d| b"abc"[d % 3]).collect();
        assert_eq!(mirror(&word), mirror_iterative(&word));
    }
    println!("both ways agree on 200 random bags and 200 random words");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import "fmt"

type item struct{ kg, worth int }

func bagRecursive(items []item, limit int) int {
	known := map[[2]int]int{}
	var best func(i, room int) int
	best = func(i, room int) int {
		if i == len(items) {
			return 0
		}
		if answer, ok := known[[2]int{i, room}]; ok {
			return answer
		}
		answer := best(i+1, room)
		if items[i].kg <= room {
			answer = max(answer, items[i].worth+best(i+1, room-items[i].kg))
		}
		known[[2]int{i, room}] = answer
		return answer
	}
	return best(0, limit)
}

// table makes a field of zeros.
func table(rows, columns int) [][]int {
	t := make([][]int, rows)
	for i := range t {
		t[i] = make([]int, columns)
	}
	return t
}

func bagIterative(items []item, limit int) int {
	best := table(len(items)+1, limit+1)
	for i := len(items) - 1; i >= 0; i-- { // best[i] needs best[i+1]: backwards
		for room := range limit + 1 { // any order, since it needs only the row i+1
			answer := best[i+1][room]
			if items[i].kg <= room {
				answer = max(answer, items[i].worth+best[i+1][room-items[i].kg])
			}
			best[i][room] = answer
		}
	}
	return best[0][limit]
}

// mirrorRecursive: the longest text that reads the same both ways, if you may delete letters.
func mirrorRecursive(word string) int {
	known := map[[2]int]int{}
	var longest func(i, j int) int // within the letters from i to j
	longest = func(i, j int) int {
		if i > j {
			return 0
		}
		if i == j {
			return 1
		}
		if answer, ok := known[[2]int{i, j}]; ok {
			return answer
		}
		var answer int
		if word[i] == word[j] {
			answer = 2 + longest(i+1, j-1)
		} else {
			answer = max(longest(i+1, j), longest(i, j-1))
		}
		known[[2]int{i, j}] = answer
		return answer
	}
	return longest(0, len(word)-1)
}

func mirrorIterative(word string) int {
	n := len(word)
	longest := table(n+1, n)      // 0 is right for every i > j
	for i := n - 1; i >= 0; i-- { // needs i+1: backwards
		longest[i][i] = 1
		for j := i + 1; j < n; j++ { // needs j-1: forwards
			if word[i] == word[j] {
				longest[i][j] = 2 + longest[i+1][j-1]
			} else {
				longest[i][j] = max(longest[i+1][j], longest[i][j-1])
			}
		}
	}
	return longest[0][n-1]
}

func main() {
	fleaMarket := []item{{3, 14}, {2, 9}, {6, 30}, {4, 16}}
	fmt.Println("bag:", bagRecursive(fleaMarket, 10), bagIterative(fleaMarket, 10))
	fmt.Println("mirror:", mirrorRecursive("character"), mirrorIterative("character"))
	x := 1
	for range 200 {
		var dice [16]int
		for i := range dice {
			// home-made random numbers, the same in all three languages
			x = x * 48271 % 2147483647
			dice[i] = x >> 8
		}
		var items []item
		word := ""
		for i := range 8 {
			items = append(items, item{1 + dice[i]%9, dice[i+8] % 50})
		}
		for _, d := range dice {
			word += string("abc"[d%3])
		}
		if bagRecursive(items, 20) != bagIterative(items, 20) || mirrorRecursive(word) != mirrorIterative(word) {
			panic("they disagree")
		}
	}
	fmt.Println("both ways agree on 200 random bags and 200 random words")
}
```

{% endraw %}

</div>
</div>

```text
bag: 46 46
mirror: 5 5
both ways agree on 200 random bags and 200 random words
```

## Put it to work

### Two more spellings

Sometimes neither of the two is comfortable. Then there are two more ways, shown here with the coins.

**Push instead of pull.** Usually a field *collects* from the finished ones. It can also be the other way: each finished field *tells* the later ones about itself. "I am 3 cents, I need one coin. So you, 7 cents, can be done with two." This is helpful if it is easier to say where you can go from here than where you came from.

**Your own list of waiting questions.** Write the recursion as a loop, and keep the waiting questions in a list of your own. Then there is no limit for the depth, and you still do not have to know the order.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from math import inf

COINS = [4, 3, 1]


def pull(amount: int) -> list[float]:
    """The usual table: each amount collects from the smaller ones."""
    fewest = [0] + [inf] * amount
    for rest in range(1, amount + 1):
        for coin in COINS:
            if coin <= rest:
                fewest[rest] = min(fewest[rest], fewest[rest - coin] + 1)
    return fewest


def push(amount: int) -> list[float]:
    """The other way: each finished amount tells the larger ones about itself."""
    fewest = [0] + [inf] * amount
    for paid in range(amount + 1):
        for coin in COINS:
            if paid + coin <= amount:
                fewest[paid + coin] = min(fewest[paid + coin], fewest[paid] + 1)
    return fewest


def own_stack(amount: int) -> dict[int, float]:
    """The recursion itself, but with a list in place of the call stack."""
    known: dict[int, float] = {0: 0}
    waiting = [amount]
    while waiting:
        rest = waiting[-1]  # look at the last question, but leave it there
        missing = [rest - c for c in COINS if c <= rest and rest - c not in known]
        if missing:
            waiting.extend(missing)  # first these, then come back to `rest`
        else:
            if rest not in known:
                known[rest] = min(known[rest - c] + 1 for c in COINS if c <= rest)
            waiting.pop()
    return known


if __name__ == "__main__":
    print("pull: ", *pull(8))
    print("push: ", *push(8))
    known = own_stack(8)
    print("stack:", *(known[rest] for rest in range(9)))
    print("100000 cents:", own_stack(100_000)[100_000], pull(100_000)[-1], push(100_000)[-1])
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

const COINS: [usize; 3] = [4, 3, 1];
const NEVER: u32 = u32::MAX / 2;

/// The usual table: each amount collects from the smaller ones.
fn pull(amount: usize) -> Vec<u32> {
    let mut fewest = vec![NEVER; amount + 1];
    fewest[0] = 0;
    for rest in 1..=amount {
        for coin in COINS {
            if coin <= rest {
                fewest[rest] = fewest[rest].min(fewest[rest - coin] + 1);
            }
        }
    }
    fewest
}

/// The other way: each finished amount tells the larger ones about itself.
fn push(amount: usize) -> Vec<u32> {
    let mut fewest = vec![NEVER; amount + 1];
    fewest[0] = 0;
    for paid in 0..=amount {
        for coin in COINS {
            if paid + coin <= amount {
                fewest[paid + coin] = fewest[paid + coin].min(fewest[paid] + 1);
            }
        }
    }
    fewest
}

/// The recursion itself, but with a Vec in place of the call stack.
fn own_stack(amount: usize) -> HashMap<usize, u32> {
    let mut known = HashMap::from([(0, 0)]);
    let mut waiting = vec![amount];
    while let Some(&rest) = waiting.last() {
        // look at the last question, but leave it there
        let smaller = COINS.iter().filter(|&&c| c <= rest).map(|c| rest - c);
        let missing: Vec<usize> = smaller.clone().filter(|s| !known.contains_key(s)).collect();
        if missing.is_empty() {
            if !known.contains_key(&rest) {
                let answer = smaller.map(|s| known[&s] + 1).min().unwrap();
                known.insert(rest, answer);
            }
            waiting.pop();
        } else {
            waiting.extend(missing); // first these, then come back to `rest`
        }
    }
    known
}

fn show(items: impl IntoIterator<Item = u32>) -> String {
    let words: Vec<String> = items.into_iter().map(|i| i.to_string()).collect();
    words.join(" ")
}

fn main() {
    println!("pull:  {}", show(pull(8)));
    println!("push:  {}", show(push(8)));
    let known = own_stack(8);
    println!("stack: {}", show((0..=8).map(|rest| known[&rest])));
    let n = 100_000;
    println!(
        "100000 cents: {} {} {}",
        own_stack(n)[&n],
        pull(n)[n],
        push(n)[n]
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

var coins = []int{4, 3, 1}

// pull is the usual table: each amount collects from the smaller ones.
func pull(amount int) []int {
	fewest := make([]int, amount+1)
	for rest := 1; rest <= amount; rest++ {
		fewest[rest] = math.MaxInt32
		for _, coin := range coins {
			if coin <= rest {
				fewest[rest] = min(fewest[rest], fewest[rest-coin]+1)
			}
		}
	}
	return fewest
}

// push is the other way: each finished amount tells the larger ones about itself.
func push(amount int) []int {
	fewest := make([]int, amount+1)
	for i := 1; i <= amount; i++ {
		fewest[i] = math.MaxInt32
	}
	for paid := 0; paid <= amount; paid++ {
		for _, coin := range coins {
			if paid+coin <= amount {
				fewest[paid+coin] = min(fewest[paid+coin], fewest[paid]+1)
			}
		}
	}
	return fewest
}

// ownStack is the recursion itself, but with a slice in place of the call stack.
func ownStack(amount int) map[int]int {
	known := map[int]int{0: 0}
	waiting := []int{amount}
	for len(waiting) > 0 {
		rest := waiting[len(waiting)-1] // look at the last question, but leave it there
		best, missing := math.MaxInt32, false
		for _, coin := range coins {
			if coin > rest {
				continue
			}
			if answer, ok := known[rest-coin]; ok {
				best = min(best, answer+1)
			} else {
				waiting = append(waiting, rest-coin) // first these, then come back to rest
				missing = true
			}
		}
		if !missing {
			if rest > 0 {
				known[rest] = best
			}
			waiting = waiting[:len(waiting)-1]
		}
	}
	return known
}

func show(items []int) string { return strings.Trim(fmt.Sprint(items), "[]") }

func main() {
	fmt.Println("pull: ", show(pull(8)))
	fmt.Println("push: ", show(push(8)))
	known, inOrder := ownStack(8), []int{}
	for rest := range 9 {
		inOrder = append(inOrder, known[rest])
	}
	fmt.Println("stack:", show(inOrder))
	n := 100_000
	fmt.Println("100000 cents:", ownStack(n)[n], pull(n)[n], push(n)[n])
}
```

</div>
</div>

```text
pull:  0 1 2 1 1 2 2 2 2
push:  0 1 2 1 1 2 2 2 2
stack: 0 1 2 1 1 2 2 2 2
100000 cents: 25000 25000 25000
```

For 100,000 cents, the recursion of the first page would have to wait 25,000 calls deep.

## How to recognise it

Whether you need the translation at all:

- **Python says `RecursionError`,** or a program in Rust ends with "stack overflow": translate, or use a list of your own.
- **You need only a small part of a huge table:** stay with the recursion.
- **You cannot find an order,** because an argument sometimes grows and sometimes shrinks: stay with the recursion. If it goes round in circles, it was no dynamic programming, but a [shortest way](/algorithms/graph/dijkstra/).
- **You want to save memory:** translate.

## Check yourself

<details class="check">
<summary><code>f(i)</code> calls <code>f(i + 1)</code> and <code>f(i + 2)</code>, and stops at <code>i ≥ n</code> with 0. How does the loop run, how long is the table, and where is the answer?</summary>
<p>Backwards, from <code>n - 1</code> to 0. The table needs <code>n + 2</code> fields, because the last question looks two further. The answer is in <code>f[0]</code>.</p>
</details>

<details class="check">
<summary><code>f(i, j)</code> calls <code>f(i - 1, j)</code> and <code>f(i, j + 1)</code>. In which directions do the loops run?</summary>
<p><code>i</code> gets smaller in the calls, so its loop runs forwards. <code>j</code> gets larger, so its loop runs backwards.</p>
</details>

<details class="check">
<summary><code>f(i, j)</code> calls <code>f(i - 1, j + 1)</code> and <code>f(i, j - 1)</code>. Now <code>j</code> does both. What now?</summary>
<p>Let <code>i</code> be the outer loop, running forwards. Then the whole row <code>i - 1</code> is ready, and <code>j + 1</code> in it is no problem. Within a row, only <code>j - 1</code> matters, so <code>j</code> runs forwards as well. The other way round, with <code>j</code> outside, it does not work.</p>
</details>

<details class="check">
<summary>Your table would have 50 million fields, but the recursion asks for only a few thousand of them. What do you do?</summary>
<p>Keep the recursion. A notebook holds only what was asked for.</p>
</details>

<details class="check">
<summary>The loops give 14 instead of 46, without any error. What do you look at first?</summary>
<p>At the directions of the loops. Fill the table with <code>None</code> at the beginning, and the first field that is read too early shows itself.</p>
</details>

## Practice

**1. Into a table.** How many ways are there through a grid, only right and down? Translate it with the five moves. (28)

```python
@cache
def ways(x, y):
    if x == 6 and y == 2:
        return 1
    if x == 7 or y == 3:
        return 0
    return ways(x + 1, y) + ways(x, y + 1)

ways(0, 0)
```

**2. Into a recursion.** Then say in one sentence what `t(i)` means. (89 for `n = 10`)

```python
t = [1, 1] + [0] * n
for i in range(2, n + 1):
    t[i] = t[i - 1] + t[i - 2]
```

**3. Into a recursion, with two arguments.** Again with one sentence for `t(i, j)`. What does it find for `garden` and `danger`? (2)

```python
t = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
for i in range(1, len(a) + 1):
    for j in range(1, len(b) + 1):
        if a[i - 1] == b[j - 1]:
            t[i][j] = t[i - 1][j - 1] + 1
        else:
            t[i][j] = max(t[i - 1][j], t[i][j - 1])
```

**4. Better not.** Take a number. If it is even, halve it. If not, take three times the number, plus 1. Go on until you reach 1. Which start below 1,000 takes the most steps? Write it with a notebook, and explain why loops would be a bad idea. (871, with 178 steps)

**5. Push.** Write exercise 1 so that each field gives its number to its neighbours. (28)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Both arguments get larger. How large must the table be, if <code>x == 7</code> is asked for too? And the 1 lies in the middle of the fields that your loops go through, so do not let them overwrite it.</p>
<p><strong>2.</strong> Two fields are filled before the loop begins. That makes two stops.</p>
<p><strong>3.</strong> The start values are all zero. Which of them are read without ever being written? They are the stop.</p>
<p><strong>4.</strong> From 27, the numbers climb up to 9,232 before they come down.</p>
<p><strong>5.</strong> The first field begins with 1. Every field is finished when the loop comes to it.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from functools import cache


def paths_rec(w: int, h: int) -> int:  # 1. as it is given
    @cache
    def ways(x: int, y: int) -> int:
        if x == w - 1 and y == h - 1:
            return 1
        if x == w or y == h:
            return 0
        return ways(x + 1, y) + ways(x, y + 1)

    return ways(0, 0)


def paths_iter(w: int, h: int) -> int:  # both arguments grow, so both loops run backwards
    ways = [[0] * (h + 1) for _ in range(w + 1)]
    for x in reversed(range(w)):
        for y in reversed(range(h)):
            if x == w - 1 and y == h - 1:
                ways[x][y] = 1  # the stop lies inside the loops, so it needs its `if` here too
            else:
                ways[x][y] = ways[x + 1][y] + ways[x][y + 1]
    return ways[0][0]


def climb_iter(n: int) -> int:  # 2. as it is given
    ways = [1, 1] + [0] * n
    for i in range(2, n + 1):
        ways[i] = ways[i - 1] + ways[i - 2]
    return ways[n]


@cache
def climb_rec(i: int) -> int:  # in how many ways can you climb i steps, one or two at a time?
    return 1 if i <= 1 else climb_rec(i - 1) + climb_rec(i - 2)


def common_rec(a: str, b: str) -> int:  # 3. from table to recursion
    @cache
    def common(i: int, j: int) -> int:
        """How many letters have the first i of `a` and the first j of `b` in common, in the same order?"""
        if i == 0 or j == 0:
            return 0
        if a[i - 1] == b[j - 1]:
            return common(i - 1, j - 1) + 1
        return max(common(i - 1, j), common(i, j - 1))

    return common(len(a), len(b))


def push_paths(w: int, h: int) -> int:  # 5. each field gives its number to its two neighbours
    ways = [[0] * (h + 1) for _ in range(w + 1)]
    ways[0][0] = 1
    for x in range(w):
        for y in range(h):
            ways[x + 1][y] += ways[x][y]
            ways[x][y + 1] += ways[x][y]
    return ways[w - 1][h - 1]


def collatz(limit: int) -> tuple[int, int]:  # 4. no simple order: keep the recursion
    @cache
    def steps(n: int) -> int:
        return 0 if n == 1 else 1 + steps(n // 2 if n % 2 == 0 else 3 * n + 1)

    best = max(range(1, limit), key=steps)
    return best, steps(best)


if __name__ == "__main__":
    print(paths_rec(7, 3), paths_iter(7, 3), push_paths(7, 3))  # 28 28 28
    print(climb_iter(10), climb_rec(10))  # 89 89
    print(common_rec("garden", "danger"))  # 2
    print(collatz(1000))  # (871, 178)
```

</details>
