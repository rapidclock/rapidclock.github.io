---
title: Recursion from Zero
kind: technique
description: A function that calls itself looks like a trick. It is the ordinary way to handle anything that contains smaller things of its own kind. Learn to write one without following the calls in your head, to see why it ends, and to say what it costs.
level: Beginner
time: 45 min
prereqs:
  - /data-structures/foundations/cost/
next:
  - /data-structures/foundations/binary-numbers/
  - /data-structures/lists/stack/
  - /data-structures/trees/binary-tree/
  - /algorithms/searching/merge-sort/
  - /algorithms/dynamic-programming/from-zero/
---

## The problem

A shop sends bicycles by post, and the label on the box must say how heavy it is. This is the parts list:

| Part | Made of |
| --- | --- |
| bicycle | 1 frame, 2 wheels, 1 saddle |
| wheel | 1 rim, 1 tyre, 20 spokes, 1 hub |
| hub | 1 axle, 2 bearings |
| saddle | 1 seat, 4 screws |

The loose parts have been weighed: a frame has 3,000 grams, a rim 400, a tyre 350, a spoke 5, an axle 100, a bearing 25, a seat 300, a screw 25.

Write it with ordinary loops. One loop goes through the pieces of the bicycle. But a wheel is made of pieces as well, so you need a loop inside the loop. And the hub, one of *those* pieces, needs a third loop inside the second.

Three loops, and it works. Next month, the shop begins to build its bearings itself, from balls and two rings, and the program is wrong. The number of loops is fixed on the day you write them. **How deep it goes is only written in the data.**

So how do you write a program for something when you do not know how deep it is?

## Building the idea

### Step 1: A call is a person with a slip of paper

Begin with something that you have done a hundred times. One function calls another one.

```python
def area(width, height):
    return width * height

def price(width, height):
    return area(width, height) * 30
```

What does `price` do while `area` is working? It waits. It is not finished, and it has forgotten nothing. When the answer arrives, it goes on at the very same place, and multiplies by 30.

Here is a picture for that. A **function** is an instruction sheet on the wall. A **call** is a person who works through the sheet, with a slip of paper for notes. Both functions have a `width`, and they never get in each other's way, because they stand on two different slips.

### Step 2: Two people, the same sheet

Now the parts list. First say in one sentence what the sheet promises:

> `weight(part)` returns how many grams one piece of that part weighs.

For a bicycle, you need the weight of a frame, of a wheel and of a saddle. Who could tell you? Read the promise again. `weight` can.

```python
def weight(part):
    if part in GRAMS:  # a loose part: look it up
        return GRAMS[part]
    total = 0
    for count, piece in MADE_OF[part]:
        total += count * weight(piece)
    return total
```

One loop is enough, however deep the list goes.

But may a function call itself *before it is finished*? The **sheet** is finished, since it is only text. Who is not finished is the **person** working on the bicycle, and that person waits, just as `price` waited for `area`. Somebody else takes a new slip, walks up to the same sheet, and begins at the top. This is called **recursion**.

### Step 3: Watch it once

Here is the same function, made to say aloud what it does. A question mark is a call. Every step to the right means one more person who is waiting.

```text
bicycle?
    frame? 3000
    wheel?
        rim? 400
        tyre? 350
        spoke? 5
        hub?
            axle? 100
            bearing? 25
        hub: 150
    wheel: 1000
    saddle?
        seat? 300
        screw? 25
    saddle: 400
bicycle: 5400
```

Stop at the line `axle? 100`. Four people are at work at this moment:

| Who | On the slip | |
| --- | --- | --- |
| axle | nothing yet | finds its 100 in the table |
| hub | total 0 | waits for the axle |
| wheel | total 850 | waits for the hub |
| bicycle | total 3000 | waits for the wheel |

There are three variables called `total`, and none of them disturbs the others. The computer keeps the slips in a pile, the **call stack**. A new call goes on top, and the one that finishes first is always the one on top. The page on the [stack](/data-structures/lists/stack/) looks at that pile more closely.

### Step 4: Why it ends

Two things together make it end.

1. **There is a stop.** A loose part is answered without asking anybody. This is also called the **base case**.
2. **Every call gets closer to a stop.** A piece is always smaller than the thing it belongs to.

Take one of them away, and nobody ever gets an answer. Suppose somebody makes a mistake in the parts list, and now a hub contains a bicycle:

```text
RecursionError: maximum recursion depth exceeded
```

The stop is still there. But the calls run in a circle, from the bicycle to the wheel to the hub to the bicycle, and never get closer to it. Python gives up when about 1,000 calls are open. When you see this message, ask exactly two questions: *where is the stop?* And *does every call get closer to it?*

### Step 5: Trust it instead of following it

Twelve calls can still be followed. The calls for an airliner cannot, and they do not have to be. Three sentences are enough:

1. The stop is right. *A frame has 3,000 grams, as the table says.*
2. **If** the answers for the pieces are right, then the answer for the whole is right. *Count times weight, and everything added up.*
3. Every call gets closer to a stop.

Then all of it is right. The hub is right, because the axle and the bearing are. The wheel is right, because the hub is. The bicycle is right, because the wheel is. It is a row of dominoes: the first one falls, and each one knocks over the next.

So when you write such a function, **pretend that somebody else wrote it long ago, and that it has always worked**. Use it for the smaller pieces, and look only at the one level in front of you.

### Step 6: Before the call, or after it

These two functions differ only in the order of their last two lines:

```python
def down(n):
    if n == 0:
        return
    print(n)
    down(n - 1)

def up(n):
    if n == 0:
        return
    up(n - 1)
    print(n)
```

`down(3)` prints 3 2 1. What does `up(3)` print? Decide before you read on.

It prints **1 2 3**. The first call would like to print its 3, but that line stands below the call. So it has to wait until the call for 2 is over, and that one waits for the call for 1. Whoever asked first is the last to print.

> What stands **above** the call happens on the way in. What stands **below** it happens on the way out, when the answers are there.

In `weight`, the adding happens on the way out, because there is nothing to add before the answer has come. Several famous algorithms are little more than a good decision about this. [Quicksort](/algorithms/searching/quicksort/) does its work before the calls, and [merge sort](/algorithms/searching/merge-sort/) after them.

### Step 7: Count the calls

How much work is it? That depends on two things: how many calls each call makes, and how much smaller they are.

| Each call makes | Calls for `n` = 16 | Open at once | The calls grow like |
| --- | --- | --- | --- |
| one call with `n − 1` | 17 | 17 | `n` |
| one call with half of `n` | 5 | 5 | `log n` |
| two calls with half of `n` each | 31 | 5 | `n` |
| two calls with `n − 1` | 131,071 | 17 | `2ⁿ` |

The number of calls is the time. The number of calls that are open at once is the memory, because every open call keeps its slip.

Two shapes in [Counting the Cost](/data-structures/foundations/cost/) call themselves, and now they are no riddle any more. `split_and_combine` makes two calls with a half, and needs `n` steps of its own to combine them. This is what happens to 8 items:

```text
8                     8 steps to combine
4       4             4 + 4 steps
2   2   2   2         2 + 2 + 2 + 2 steps
1 1 1 1 1 1 1 1       nothing left to combine
```

Every row adds up to 8. There are three such rows, because 8 can be halved three times. That makes 24, and in general `n · log n`. The other shape, `every_subset`, is the last line of the table: each further item doubles the number of calls.

**Two calls are not a problem. Two calls on almost the same size are.**

### Step 8: When a loop is better

`down` makes a single call, and nothing is left to do after it. That is a loop in disguise: `for i in range(n, 0, -1): print(i)` says the same, and nobody has to wait. So write the loop.

Take care as well when the depth grows with the data. One call per item means that a list of 5,000 items is too deep for Python. Rust and Go go much deeper, and in the end they stop the program too. A depth like `log n` is never a problem: a billion items need only about 30 open calls.

If you do need the depth, keep the pile yourself, in an ordinary list. The function `without_calls` below does that.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The parts list |
| --- | --- |
| Promise | `weight(part)`: the weight of one piece, in grams |
| Stop | a loose part: look it up |
| Smaller | every piece that the part is made of |
| Put together | add up `count × weight(piece)` |
| Cost | 12 calls, at most 4 of them open at once |

</div>

Fill in this card before you write a line. If the promise does not fit into one sentence, the function is not ready to be written.

## What people get wrong

- **"A function cannot use itself before it is finished."** The text is finished. Only the call is not, and it waits.
- **"The inner call overwrites my variables."** Every call has its own. One thing needs care: if you hand on a *list*, both calls hold the same list, and what one of them adds, the other one sees.
- **"I have to follow all the calls to be sure."** Follow them once, with the tool below, to believe it. After that, check the three sentences of Step 5.
- **"The answer comes back by itself."** It comes back to the place of the call, and it is lost if nobody picks it up. The two most common mistakes are a line that only says `weight(piece)`, and a last line without `return`. In Python you then find a `None` where a number should be, or you read `unsupported operand type(s) for +: 'int' and 'NoneType'`.
- **"It is too deep, so I raise the limit."** Nearly always the stop is missing, or a call is not smaller. Look there first.
- **"Good programmers use recursion instead of loops."** For a plain row of things, the loop is shorter, faster, and never too deep.

## Try it yourself

{% include viz.html type="recursion" %}

1. Step through the parts list. Find the moment when four calls are open, and compare the slips with the table in Step 3.
2. Set **Part** to "wheel". How many calls will there be, and how many of them open at once? Decide before you run it.
3. Set **Function** to "down: print before the call", and then to "up: print after the call". Before each step, say what will be printed next.
4. Choose "work: two calls with a half". Compare the rows of the drawing with Step 7, and watch how low the pile stays.
5. Choose "ways: two calls with one less", and go from 3 to 4. What happens to the number of calls? And to the pile?
6. Choose "down, without a stop". Which of the two questions in Step 4 finds the mistake?

## In code

`explain` is `weight` with a few prints, and it wrote the text in Step 3. `without_calls` gets the same weight without recursion.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
MADE_OF = {
    "bicycle": [(1, "frame"), (2, "wheel"), (1, "saddle")],
    "wheel": [(1, "rim"), (1, "tyre"), (20, "spoke"), (1, "hub")],
    "hub": [(1, "axle"), (2, "bearing")],
    "saddle": [(1, "seat"), (4, "screw")],
}
GRAMS = {
    "frame": 3000, "rim": 400, "tyre": 350, "spoke": 5,
    "axle": 100, "bearing": 25, "seat": 300, "screw": 25,
}


def weight(part: str) -> int:
    """The weight of one piece, in grams."""
    if part in GRAMS:  # the stop: a loose part
        return GRAMS[part]
    total = 0
    for count, piece in MADE_OF[part]:
        total += count * weight(piece)
    return total


def explain(part: str, depth: int = 0) -> int:
    """The same function. It only says aloud what it is doing."""
    space = "    " * depth
    if part in GRAMS:
        print(f"{space}{part}? {GRAMS[part]}")
        return GRAMS[part]
    print(f"{space}{part}?")
    total = 0
    for count, piece in MADE_OF[part]:
        total += count * explain(piece, depth + 1)
    print(f"{space}{part}: {total}")
    return total


def without_calls(part: str) -> int:
    """The same answer from one loop that keeps the pile itself."""
    total = 0
    pile = [(1, part)]  # what still has to be weighed, and how many of it
    while pile:
        times, piece = pile.pop()
        if piece in GRAMS:
            total += times * GRAMS[piece]
        else:
            for count, smaller in MADE_OF[piece]:
                pile.append((times * count, smaller))
    return total


def down(n: int) -> None:
    if n == 0:
        return
    print(n, end=" ")  # before the call
    down(n - 1)


def up(n: int) -> None:
    if n == 0:
        return
    up(n - 1)
    print(n, end=" ")  # after the call


# Four shapes. Each function returns how many calls it took.
def one_less(n: int) -> int:
    return 1 if n == 0 else 1 + one_less(n - 1)


def one_half(n: int) -> int:
    return 1 if n == 1 else 1 + one_half(n // 2)


def two_halves(n: int) -> int:
    return 1 if n == 1 else 1 + two_halves(n // 2) + two_halves(n - n // 2)


def two_less(n: int) -> int:
    return 1 if n == 0 else 1 + two_less(n - 1) + two_less(n - 1)


if __name__ == "__main__":
    explain("bicycle")
    parts = list(MADE_OF) + list(GRAMS)
    agree = sum(weight(part) == without_calls(part) for part in parts)
    print(f"the loop with a pile agrees for {agree} of {len(parts)} parts")

    print("print, then call: ", end="")
    down(3)
    print("\ncall, then print: ", end="")
    up(3)
    print()

    for n in [4, 8, 16]:
        print(f"n = {n}: one less {one_less(n)}, half {one_half(n)}, two halves {two_halves(n)}, two less {two_less(n)}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn made_of(part: &str) -> &'static [(u32, &'static str)] {
    match part {
        "bicycle" => &[(1, "frame"), (2, "wheel"), (1, "saddle")],
        "wheel" => &[(1, "rim"), (1, "tyre"), (20, "spoke"), (1, "hub")],
        "hub" => &[(1, "axle"), (2, "bearing")],
        "saddle" => &[(1, "seat"), (4, "screw")],
        _ => &[],
    }
}

fn grams(part: &str) -> Option<u32> {
    match part {
        "frame" => Some(3000),
        "rim" => Some(400),
        "tyre" => Some(350),
        "spoke" => Some(5),
        "axle" => Some(100),
        "bearing" => Some(25),
        "seat" => Some(300),
        "screw" => Some(25),
        _ => None,
    }
}

/// The weight of one piece, in grams.
fn weight(part: &str) -> u32 {
    if let Some(g) = grams(part) {
        return g; // the stop: a loose part
    }
    let mut total = 0;
    for (count, piece) in made_of(part) {
        total += count * weight(piece);
    }
    total
}

/// The same function. It only says aloud what it is doing.
fn explain(part: &str, depth: usize) -> u32 {
    let space = "    ".repeat(depth);
    if let Some(g) = grams(part) {
        println!("{space}{part}? {g}");
        return g;
    }
    println!("{space}{part}?");
    let mut total = 0;
    for (count, piece) in made_of(part) {
        total += count * explain(piece, depth + 1);
    }
    println!("{space}{part}: {total}");
    total
}

/// The same answer from one loop that keeps the pile itself.
fn without_calls(part: &str) -> u32 {
    let mut total = 0;
    let mut pile = vec![(1, part)]; // what still has to be weighed, and how many of it
    while let Some((times, piece)) = pile.pop() {
        if let Some(g) = grams(piece) {
            total += times * g;
        } else {
            for (count, smaller) in made_of(piece) {
                pile.push((times * count, *smaller));
            }
        }
    }
    total
}

fn down(n: u32) {
    if n == 0 {
        return;
    }
    print!("{n} "); // before the call
    down(n - 1);
}

fn up(n: u32) {
    if n == 0 {
        return;
    }
    up(n - 1);
    print!("{n} "); // after the call
}

// Four shapes. Each function returns how many calls it took.
fn one_less(n: u32) -> u32 {
    if n == 0 {
        1
    } else {
        1 + one_less(n - 1)
    }
}

fn one_half(n: u32) -> u32 {
    if n == 1 {
        1
    } else {
        1 + one_half(n / 2)
    }
}

fn two_halves(n: u32) -> u32 {
    if n == 1 {
        1
    } else {
        1 + two_halves(n / 2) + two_halves(n - n / 2)
    }
}

fn two_less(n: u32) -> u32 {
    if n == 0 {
        1
    } else {
        1 + two_less(n - 1) + two_less(n - 1)
    }
}

fn main() {
    explain("bicycle", 0);
    let parts = [
        "bicycle", "wheel", "hub", "saddle", "frame", "rim", "tyre", "spoke", "axle", "bearing",
        "seat", "screw",
    ];
    let agree = parts
        .iter()
        .filter(|part| weight(part) == without_calls(part))
        .count();
    println!(
        "the loop with a pile agrees for {agree} of {} parts",
        parts.len()
    );

    print!("print, then call: ");
    down(3);
    print!("\ncall, then print: ");
    up(3);
    println!();

    for n in [4, 8, 16] {
        println!(
            "n = {n}: one less {}, half {}, two halves {}, two less {}",
            one_less(n),
            one_half(n),
            two_halves(n),
            two_less(n)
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
	"strings"
)

type piece struct {
	count int
	name  string
}

var madeOf = map[string][]piece{
	"bicycle": {
		{1, "frame"}, {2, "wheel"}, {1, "saddle"},
	},
	"wheel": {
		{1, "rim"}, {1, "tyre"}, {20, "spoke"}, {1, "hub"},
	},
	"hub": {
		{1, "axle"}, {2, "bearing"},
	},
	"saddle": {
		{1, "seat"}, {4, "screw"},
	},
}

var grams = map[string]int{
	"frame": 3000, "rim": 400, "tyre": 350, "spoke": 5,
	"axle": 100, "bearing": 25, "seat": 300, "screw": 25,
}

// weight returns the weight of one piece, in grams.
func weight(part string) int {
	if g, loose := grams[part]; loose {
		return g // the stop: a loose part
	}
	total := 0
	for _, p := range madeOf[part] {
		total += p.count * weight(p.name)
	}
	return total
}

// explain is the same function. It only says aloud what it is doing.
func explain(part string, depth int) int {
	space := strings.Repeat("    ", depth)
	if g, loose := grams[part]; loose {
		fmt.Printf("%s%s? %d\n", space, part, g)
		return g
	}
	fmt.Printf("%s%s?\n", space, part)
	total := 0
	for _, p := range madeOf[part] {
		total += p.count * explain(p.name, depth+1)
	}
	fmt.Printf("%s%s: %d\n", space, part, total)
	return total
}

// withoutCalls gets the same answer from one loop that keeps the pile itself.
func withoutCalls(part string) int {
	total := 0
	pile := []piece{ // what still has to be weighed, and how many of it
		{1, part},
	}
	for len(pile) > 0 {
		top := pile[len(pile)-1]
		pile = pile[:len(pile)-1]
		if g, loose := grams[top.name]; loose {
			total += top.count * g
			continue
		}
		for _, p := range madeOf[top.name] {
			pile = append(pile, piece{top.count * p.count, p.name})
		}
	}
	return total
}

func down(n int) {
	if n == 0 {
		return
	}
	fmt.Print(n, " ") // before the call
	down(n - 1)
}

func up(n int) {
	if n == 0 {
		return
	}
	up(n - 1)
	fmt.Print(n, " ") // after the call
}

// Four shapes. Each function returns how many calls it took.
func oneLess(n int) int {
	if n == 0 {
		return 1
	}
	return 1 + oneLess(n-1)
}

func oneHalf(n int) int {
	if n == 1 {
		return 1
	}
	return 1 + oneHalf(n/2)
}

func twoHalves(n int) int {
	if n == 1 {
		return 1
	}
	return 1 + twoHalves(n/2) + twoHalves(n-n/2)
}

func twoLess(n int) int {
	if n == 0 {
		return 1
	}
	return 1 + twoLess(n-1) + twoLess(n-1)
}

func main() {
	explain("bicycle", 0)
	parts := []string{
		"bicycle", "wheel", "hub", "saddle", "frame", "rim",
		"tyre", "spoke", "axle", "bearing", "seat", "screw",
	}
	agree := 0
	for _, part := range parts {
		if weight(part) == withoutCalls(part) {
			agree++
		}
	}
	fmt.Printf("the loop with a pile agrees for %d of %d parts\n", agree, len(parts))

	fmt.Print("print, then call: ")
	down(3)
	fmt.Print("\ncall, then print: ")
	up(3)
	fmt.Println()

	for _, n := range []int{4, 8, 16} {
		fmt.Printf("n = %d: one less %d, half %d, two halves %d, two less %d\n",
			n, oneLess(n), oneHalf(n), twoHalves(n), twoLess(n))
	}
}
```

</div>
</div>

```text
bicycle?
    frame? 3000
    wheel?
        rim? 400
        tyre? 350
        spoke? 5
        hub?
            axle? 100
            bearing? 25
        hub: 150
    wheel: 1000
    saddle?
        seat? 300
        screw? 25
    saddle: 400
bicycle: 5400
the loop with a pile agrees for 12 of 12 parts
print, then call: 3 2 1
call, then print: 1 2 3
n = 4: one less 5, half 3, two halves 7, two less 31
n = 8: one less 9, half 4, two halves 15, two less 511
n = 16: one less 17, half 5, two halves 31, two less 131071
```

Compare `weight` with `without_calls`. In the second one nobody waits, so nobody can multiply by the number of pieces when an answer comes back. The pile has to remember that number for each part. This is what the open calls did for you all the time: **they remembered what was still to be done.**

## Put it to work

### A puzzle that nobody can plan

There are three pegs. On peg A lies a tower of discs, the largest at the bottom. Move the tower to peg C, one disc at a time, and never put a larger disc on a smaller one.

Try it with four coins of different size. After a few moves, most people have lost the thread, because everything depends on everything. So do not plan. Fill in the card:

- **Promise:** `move(n, start, goal, spare)` moves the `n` smallest discs from `start` to `goal`.
- **Stop:** no discs, nothing to do.
- **Smaller:** `n − 1` discs.
- **Put together:** Disc `n` can only move when nothing lies on it, and when nothing smaller lies on its goal. So at that moment, everything above it must be on the spare peg. That is the same task with one disc fewer.

Why may the smaller discs ignore disc `n` completely? Because it is larger than all of them. They may lie on it whenever they like, as if it were the floor.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def move(n: int, start: str, goal: str, spare: str, plan: list[tuple[str, str]]) -> None:
    """Promise: afterwards, the plan also moves the n smallest discs from start to goal."""
    if n == 0:  # the stop: nothing to move
        return
    move(n - 1, start, spare, goal, plan)  # everything above disc n: out of the way
    plan.append((start, goal))  # disc n itself
    move(n - 1, spare, goal, start, plan)  # and everything back on top of it


def allowed(n: int, plan: list[tuple[str, str]]) -> bool:
    """Carry the plan out on real pegs, and watch for a larger disc on a smaller one."""
    pegs = {"A": list(range(n, 0, -1)), "B": [], "C": []}  # the last one lies on top
    for start, goal in plan:
        disc = pegs[start].pop()
        if pegs[goal] and pegs[goal][-1] < disc:
            return False
        pegs[goal].append(disc)
    return pegs["C"] == list(range(n, 0, -1))


if __name__ == "__main__":
    plan: list[tuple[str, str]] = []
    move(3, "A", "C", "B", plan)
    print("3 discs:", ", ".join(f"{start} to {goal}" for start, goal in plan))
    for n in [2, 3, 4, 10, 16]:
        plan = []
        move(n, "A", "C", "B", plan)
        print(f"{n} discs: {len(plan)} moves, allowed: {'yes' if allowed(n, plan) else 'no'}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Promise: afterwards, the plan also moves the n smallest discs from start to goal.
fn move_discs(n: usize, start: usize, goal: usize, spare: usize, plan: &mut Vec<(usize, usize)>) {
    if n == 0 {
        return; // the stop: nothing to move
    }
    move_discs(n - 1, start, spare, goal, plan); // everything above disc n: out of the way
    plan.push((start, goal)); // disc n itself
    move_discs(n - 1, spare, goal, start, plan); // and everything back on top of it
}

/// Carry the plan out on real pegs, and watch for a larger disc on a smaller one.
fn allowed(n: usize, plan: &[(usize, usize)]) -> bool {
    let tower: Vec<usize> = (1..=n).rev().collect(); // the last one lies on top
    let mut pegs = [tower.clone(), Vec::new(), Vec::new()];
    for &(start, goal) in plan {
        let Some(disc) = pegs[start].pop() else {
            return false;
        };
        if pegs[goal].last().is_some_and(|&top| top < disc) {
            return false;
        }
        pegs[goal].push(disc);
    }
    pegs[2] == tower
}

fn main() {
    const NAMES: [&str; 3] = ["A", "B", "C"];
    let mut plan = Vec::new();
    move_discs(3, 0, 2, 1, &mut plan);
    let words: Vec<String> = plan
        .iter()
        .map(|&(start, goal)| format!("{} to {}", NAMES[start], NAMES[goal]))
        .collect();
    println!("3 discs: {}", words.join(", "));
    for n in [2, 3, 4, 10, 16] {
        let mut plan = Vec::new();
        move_discs(n, 0, 2, 1, &mut plan);
        let answer = if allowed(n, &plan) { "yes" } else { "no" };
        println!("{n} discs: {} moves, allowed: {answer}", plan.len());
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"slices"
	"strings"
)

type step struct{ start, goal string }

// move promises: afterwards, the plan also moves the n smallest discs from start to goal.
func move(n int, start, goal, spare string, plan *[]step) {
	if n == 0 {
		return // the stop: nothing to move
	}
	move(n-1, start, spare, goal, plan)      // everything above disc n: out of the way
	*plan = append(*plan, step{start, goal}) // disc n itself
	move(n-1, spare, goal, start, plan)      // and everything back on top of it
}

// allowed carries the plan out on real pegs, and watches for a larger disc on a smaller one.
func allowed(n int, plan []step) bool {
	var tower []int // the last one lies on top
	for disc := n; disc > 0; disc-- {
		tower = append(tower, disc)
	}
	pegs := map[string][]int{"A": slices.Clone(tower)}
	for _, s := range plan {
		from, to := pegs[s.start], pegs[s.goal]
		disc := from[len(from)-1]
		if len(to) > 0 && to[len(to)-1] < disc {
			return false
		}
		pegs[s.start], pegs[s.goal] = from[:len(from)-1], append(to, disc)
	}
	return slices.Equal(pegs["C"], tower)
}

func main() {
	var plan []step
	move(3, "A", "C", "B", &plan)
	var words []string
	for _, s := range plan {
		words = append(words, s.start+" to "+s.goal)
	}
	fmt.Println("3 discs:", strings.Join(words, ", "))
	for _, n := range []int{2, 3, 4, 10, 16} {
		var plan []step
		move(n, "A", "C", "B", &plan)
		answer := "no"
		if allowed(n, plan) {
			answer = "yes"
		}
		fmt.Printf("%d discs: %d moves, allowed: %s\n", n, len(plan), answer)
	}
}
```

</div>
</div>

```text
3 discs: A to C, A to B, C to B, A to C, B to A, B to C, A to C
2 discs: 3 moves, allowed: yes
3 discs: 7 moves, allowed: yes
4 discs: 15 moves, allowed: yes
10 discs: 1023 moves, allowed: yes
16 discs: 65535 moves, allowed: yes
```

Three lines solve a puzzle that you could not plan, and the program checks every move on real pegs. Two calls with `n − 1` are the last line of the table in Step 7, so every further disc doubles the work. With 64 discs, at one move per second, you would need 585 billion years. That is not the fault of the program: disc `n` cannot move before all the others have moved out of its way, and back again afterwards.

### A discussion with replies

Under an article there are comments, replies to the comments, and replies to the replies. Print them with an indent. Behind every comment that has replies, print how many comments are hidden if you fold it up.

A comment has a list of replies, and every reply is a comment. The thing contains smaller things of its own kind, so the function has the same shape as the data. But there are two new questions. How does a reply know how far to the right it belongs? It cannot know that by itself, so somebody has to tell it: the depth goes **down**, as an argument. How does a comment know how many are below it? It asks its replies: the count comes **up**, as an answer.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass, field


@dataclass
class Comment:
    text: str
    replies: list["Comment"] = field(default_factory=list)


def show(comment: Comment, depth: int = 0) -> tuple[int, list[str]]:
    """How many comments there are from here on, this one included, and the lines to print."""
    below = 0
    lines: list[str] = []
    for reply in comment.replies:
        count, more = show(reply, depth + 1)  # the depth goes down as an argument
        below += count  # the count comes up as an answer
        lines += more
    note = f"  [{below} below]" if below else ""
    return below + 1, ["    " * depth + comment.text + note] + lines


if __name__ == "__main__":
    discussion = Comment("Ana: Which lock should I buy?", [
        Comment("Ben: A heavy one.", [
            Comment("Cem: How heavy?", [
                Comment("Ben: Two kilos."),
            ]),
        ]),
        Comment("Dee: Two cheap ones."),
        Comment("Eli: Take the bike inside.", [
            Comment("Ana: I live on the fourth floor."),
        ]),
    ])
    count, lines = show(discussion)
    print("\n".join(lines))
    print(f"{count} comments")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Comment {
    text: &'static str,
    replies: Vec<Comment>,
}

fn comment(text: &'static str, replies: Vec<Comment>) -> Comment {
    Comment { text, replies }
}

/// How many comments there are from here on, this one included, and the lines to print.
fn show(comment: &Comment, depth: usize) -> (usize, Vec<String>) {
    let mut below = 0;
    let mut lines = Vec::new();
    for reply in &comment.replies {
        let (count, more) = show(reply, depth + 1); // the depth goes down as an argument
        below += count; // the count comes up as an answer
        lines.extend(more);
    }
    let note = if below > 0 {
        format!("  [{below} below]")
    } else {
        String::new()
    };
    let mut all = vec![format!("{}{}{note}", "    ".repeat(depth), comment.text)];
    all.extend(lines);
    (below + 1, all)
}

fn main() {
    let discussion = comment(
        "Ana: Which lock should I buy?",
        vec![
            comment(
                "Ben: A heavy one.",
                vec![comment(
                    "Cem: How heavy?",
                    vec![comment("Ben: Two kilos.", vec![])],
                )],
            ),
            comment("Dee: Two cheap ones.", vec![]),
            comment(
                "Eli: Take the bike inside.",
                vec![comment("Ana: I live on the fourth floor.", vec![])],
            ),
        ],
    );
    let (count, lines) = show(&discussion, 0);
    println!("{}", lines.join("\n"));
    println!("{count} comments");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"strings"
)

type comment struct {
	text    string
	replies []comment
}

// show returns how many comments there are from here on, this one included, and the lines to print.
func show(c comment, depth int) (int, []string) {
	below := 0
	var lines []string
	for _, reply := range c.replies {
		count, more := show(reply, depth+1) // the depth goes down as an argument
		below += count                      // the count comes up as an answer
		lines = append(lines, more...)
	}
	line := strings.Repeat("    ", depth) + c.text
	if below > 0 {
		line += fmt.Sprintf("  [%d below]", below)
	}
	return below + 1, append([]string{line}, lines...)
}

func main() {
	discussion := comment{"Ana: Which lock should I buy?", []comment{
		{"Ben: A heavy one.", []comment{
			{"Cem: How heavy?", []comment{
				{"Ben: Two kilos.", nil},
			}},
		}},
		{"Dee: Two cheap ones.", nil},
		{"Eli: Take the bike inside.", []comment{
			{"Ana: I live on the fourth floor.", nil},
		}},
	}}
	count, lines := show(discussion, 0)
	fmt.Println(strings.Join(lines, "\n"))
	fmt.Printf("%d comments\n", count)
}
```

</div>
</div>

```text
Ana: Which lock should I buy?  [6 below]
    Ben: A heavy one.  [2 below]
        Cem: How heavy?  [1 below]
            Ben: Two kilos.
    Dee: Two cheap ones.
    Eli: Take the bike inside.  [1 below]
        Ana: I live on the fourth floor.
7 comments
```

The note belongs into the first line, but it is known only after all the calls. So `show` prints nothing. It collects the lines of its replies, and then puts its own line **in front of them**. Whenever a function has to know the end before it can write the beginning, let it return the text instead of printing it.

## How to recognise it

- **Something contains smaller things of the same kind.** Folders in folders, replies to replies, brackets in brackets, menus with submenus, [trees](/data-structures/trees/binary-tree/).
- **You cannot say how many loops you need**, because the depth is in the data.
- **"If somebody told me the answer for a slightly smaller one, I would be nearly done."** Say this sentence with every new problem. If you can finish it, you have found the function.
- **The two halves are the same task again**, as in [merge sort](/algorithms/searching/merge-sort/).
- **Make one choice, and the rest is the same question**, as in [backtracking](/algorithms/techniques/backtracking/).

Some things look similar and need something else:

| What you see | What to use |
| --- | --- |
| A plain row, one item after the other | A loop |
| The same smaller question is asked again and again | A notebook, see [Dynamic Programming from Zero](/algorithms/dynamic-programming/from-zero/) |
| The calls would be as deep as the data is long | A loop with a pile of its own, see [Stack](/data-structures/lists/stack/) |
| Things point back at each other in circles, like friends or web pages | A walk that remembers where it has been, see [BFS and DFS](/algorithms/graph/traversals-bfs-dfs/) |

## Check yourself

<details class="check">
<summary>The call for the hub is waiting for the axle. How many variables with the name <code>total</code> are there at this moment?</summary>
<p>Three: one each for the bicycle, the wheel and the hub. The call for the axle finds its answer in the table, and returns before it would create a <code>total</code>. Every call has its own slip, so the three do not disturb each other.</p>
</details>

<details class="check">
<summary>A function prints <code>n</code>, calls itself with <code>n - 1</code>, and then prints <code>n</code> again. It stops at 0. What does it print for 3?</summary>
<p>3 2 1 1 2 3. The numbers above the call come on the way in, the numbers below it on the way out.</p>
</details>

<details class="check">
<summary>"The largest item is the larger of the first item and the largest of the rest." This is right. Why is it a bad idea for a list of 10,000 items in Python?</summary>
<p>There is one open call for every item, so it stops with a <code>RecursionError</code>. Besides, <code>items[1:]</code> copies the rest of the list in every call, which makes the work grow like <code>n²</code>. A loop is better. If it has to be recursion, ask about the two <em>halves</em>: then only about 15 calls are open at once.</p>
</details>

<details class="check">
<summary>One function calls itself on both halves of a list, and does nothing else. Another one does the same, and also looks at every item of its list. Both make the same calls. Do they cost the same?</summary>
<p>No. There are about <code>2n</code> calls, so the first one is <code>O(n)</code>. The second one also has work to do in every call. That is <code>n</code> steps per row of the drawing, and there are <code>log n</code> rows, so it is <code>O(n log n)</code>.</p>
</details>

<details class="check">
<summary>Nobody has planned the moves of the puzzle. How can we be sure that <code>move</code> never puts a larger disc on a smaller one?</summary>
<p>Check one level only. While disc <code>n</code> moves, all smaller discs lie on the spare peg, so its goal holds only larger ones. And if the two calls for <code>n − 1</code> discs are right among themselves, disc <code>n</code> cannot spoil them, since it is larger than all of them. With no discs at all, nothing can go wrong. So it is right for 1, for 2, for 3, and so on.</p>
</details>

## Practice

Write the promise and the stop first. The expected results are in brackets.

1. **Digits.** Add up the digits of 4,815, without a loop, and without turning the number into text. (18)
2. **Backwards.** Turn `stressed` round, letter by letter. (`desserts`)
3. **How deep?** How many levels does a part have? A loose part has one. (bicycle 4, saddle 2, frame 1)
4. **How many of these?** How many bearings, spokes and screws are there in one bicycle? (4, 40 and 4)
5. **Lists in lists.** Add up all the numbers in `[1, [2, 3], [4, [5, [6]]]]`. (21)
6. **Half the work.** Work out 3 to the power of 13 with only five calls. (1,594,323)
7. **Pick and choose.** A pizza can have ham, olives and corn, any of them, all, or none. List all the possible pizzas. (8, and the first one is empty)
8. **Three broken ones.** What do these functions do instead of their job, and which part of the recipe card is wrong? (Repaired, `total([4, 5])` is 9, `length([7, 7])` is 2, and `halvings(8)` is 4.)

```python
def total(items):  # the sum of a list
    if not items:
        return 0
    items[0] + total(items[1:])

def length(items):  # how many items there are
    return 1 + length(items[1:])

def halvings(n):  # how often can n be halved until nothing is left?
    if n == 0:
        return 0
    return 1 + halvings(n - n // 2)
```

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> <code>n % 10</code> is the last digit, and <code>n // 10</code> is the number without it.</p>
<p><strong>2.</strong> If somebody has already turned round everything behind the first letter, where does the first letter go?</p>
<p><strong>3.</strong> Ask every piece how many levels it has. Which of the answers matters to you?</p>
<p><strong>4.</strong> <code>how_many(wanted, part)</code> has two stops: the part is the wanted one, or it is another loose part.</p>
<p><strong>5.</strong> <code>isinstance(item, list)</code> tells you whether something is a list. A number counts itself, and a list asks.</p>
<p><strong>6.</strong> 3¹³ is 3⁶ · 3⁶ · 3. Ask for 3⁶ <em>once</em>, and use the answer twice.</p>
<p><strong>7.</strong> Suppose you have all the pizzas without ham. What are the others?</p>
<p><strong>8.</strong> For the first one, look at what happens to the sum. For the second, ask about an empty list. For the third, try <code>n = 1</code>.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
MADE_OF = {
    "bicycle": [(1, "frame"), (2, "wheel"), (1, "saddle")],
    "wheel": [(1, "rim"), (1, "tyre"), (20, "spoke"), (1, "hub")],
    "hub": [(1, "axle"), (2, "bearing")],
    "saddle": [(1, "seat"), (4, "screw")],
}


def digits(n: int) -> int:  # 1. the last digit, and the sum of all the others
    if n < 10:
        return n
    return n % 10 + digits(n // 10)


def backwards(text: str) -> str:  # 2. everything behind the first letter, turned round, then the first letter
    if text == "":
        return ""
    return backwards(text[1:]) + text[0]


def levels(part: str) -> int:  # 3. one more than the deepest of its pieces
    if part not in MADE_OF:
        return 1
    return 1 + max(levels(piece) for _, piece in MADE_OF[part])


def how_many(wanted: str, part: str) -> int:  # 4. how many of the wanted piece are in one part
    if part == wanted:
        return 1
    if part not in MADE_OF:
        return 0
    return sum(count * how_many(wanted, piece) for count, piece in MADE_OF[part])


def add_up(items: list) -> int:  # 5. a number counts itself, a list asks for the sum of its items
    total = 0
    for item in items:
        total += add_up(item) if isinstance(item, list) else item
    return total


def power(x: int, n: int) -> int:  # 6. one call with half of n, and its answer is used twice
    if n == 0:
        return 1
    half = power(x, n // 2)
    return half * half * x if n % 2 == 1 else half * half


def choices(items: list[str]) -> list[list[str]]:  # 7. without the first one, and the same again with it
    if not items:
        return [[]]
    rest = choices(items[1:])
    return rest + [[items[0]] + choice for choice in rest]


def total(items: list[int]) -> int:  # 8a. the return in the last line was missing
    if not items:
        return 0
    return items[0] + total(items[1:])


def length(items: list) -> int:  # 8b. the stop was missing
    if not items:
        return 0
    return 1 + length(items[1:])


def halvings(n: int) -> int:  # 8c. n - n // 2 is still 1 when n is 1, so it never got to 0
    if n == 0:
        return 0
    return 1 + halvings(n // 2)


if __name__ == "__main__":
    print(digits(4815))
    print(backwards("stressed"))
    print(levels("bicycle"), levels("saddle"), levels("frame"))
    print(how_many("bearing", "bicycle"), how_many("spoke", "bicycle"), how_many("screw", "bicycle"))
    print(add_up([1, [2, 3], [4, [5, [6]]]]))
    print(power(3, 13))
    for choice in choices(["ham", "olives", "corn"]):
        print(choice)
    print(total([4, 5]), length([7, 7]), halvings(8))
```

In exercise 8, `total` works out the sum and throws it away. It returns `None`, and with two items or more it stops with a `TypeError`. `length` has no stop, because `[][1:]` is an empty list again. `halvings` has a stop and never reaches it: for `n = 1`, half of it is 0, and `1 − 0` is still 1.

</details>
