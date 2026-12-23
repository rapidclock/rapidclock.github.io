---
title: Stack
description: Last in, first out, the simplest rule there is and the one your programs already run on. Match brackets, evaluate arithmetic, and turn recursion that crashes into a loop that does not.
level: Beginner
time: 30 min
prereqs:
  - /data-structures/foundations/dynamic-array/
next:
  - /algorithms/lists/monotonic-stack/
  - /data-structures/trees/binary-tree/
  - /algorithms/graph/traversals-bfs-dfs/
---

## The problem

Your editor underlines a bracket in red. How did it know?

Start with the obvious idea: count. In `f(a[0])` there are two brackets that open and two that close, so it is fine. In `f(a[0)` there are two and one, so something is missing. Now try this one:

```text
f ( a [ 0 ) ]
```

One round pair and one square pair. The counts are perfect, and the text is nonsense. **Counting knows how many are open. It does not know which one was opened last**, and that is the one that must be closed next.

So the question is: how do you remember a set of unfinished things, when the only one that matters is the most recent?

## Building the idea

### Step 1: A pile of plates

Put plates on a pile. You can only add to the top, and you can only take from the top. The last plate you put down is the first one you pick up. This is called **last in, first out**, and the pile is a **stack**. Adding is called *push* and taking is called *pop*.

Now read `f(a[0])` with a pile beside you. Every opening bracket goes on the pile. Every closing bracket must match the one on top, which then comes off.

| Read | Pile, top on the right | |
| --- | --- | --- |
| `(` | `(` | |
| `[` | `( [` | |
| `]` | `(` | matches the top |
| `)` | | matches the top |

At the end the pile is empty, so all is well. With `f(a[0)]`, the `)` arrives while `[` is on top. They do not match, and you know both where the trouble is and which bracket it ran into.

Why is the top always the right one to compare with? Because things inside other things must finish first. A bracket opened inside another one has to be closed before the outer one can be. **Whenever things are nested, the last to start is the first to finish**, and a stack is the memory for exactly that.

### Step 2: An array already is one

You do not need a new structure. A [dynamic array](/data-structures/foundations/dynamic-array/) is fast at its end, so let the end be the top. Push is `append`, and pop is removing the last item. Nothing ever moves.

The one mistake to avoid is using the *front* as the top. It works, and every push then shifts the whole pile.

So why give it a name, if it is just an array? Because the name is a promise. When you call something a stack, you tell the reader that nobody will look in the middle. Then the order of everything in it means something: what is below was started earlier and is still waiting.

### Step 3: You have been using one all along

What happens when `a()` calls `b()`, and `b()` calls `c()`? When `c` finishes, the program returns to `b`, exactly where it left off. When `b` finishes, it returns to `a`. Last called, first finished.

The computer keeps a pile, the **call stack**. Each call puts a **frame** on top with its local variables and the place to return to, and returning takes that frame off. ([Recursion from Zero](/data-structures/foundations/recursion/) shows this pile at work.) This is why each call of a recursive function has its own `i`: each one has its own frame. It is also what you are reading when a program crashes and prints a *stack trace*.

The call stack has a limited size. A recursion that goes too deep fills it, and that is a **stack overflow**. The way out follows directly: if recursion is only a stack that the language manages for you, you can **manage one yourself**, in ordinary memory, where there is room for millions.

### Step 4: Let each plate carry a note

Here is a request that sounds hard. You have a stack of numbers. At any moment, say what the **smallest** number in it is, without searching.

One variable called `smallest` is easy to keep up to date while pushing. But suppose the smallest is popped. What is the smallest now? You would have to search.

Use what a stack promises. While a plate is on the pile, everything *below* it stays exactly as it was. So when you put a plate down, work out the smallest of this plate and everything under it, and write that on the plate. The note can never go out of date.

| Push | Note on it |
| --- | --- |
| 5 | 5 |
| 3 | 3 |
| 8 | 3 |

Pop the 8 and the 3, and the top plate says 5. Correct, with no search. The same trick works for the largest, the sum, or anything else you can work out from the new item and the note below it.

## What people get wrong

- **"A stack is too simple to be worth learning."** The structure is. Seeing that a problem *is* a stack is the skill. The clue is always some form of "go back to the most recent unfinished thing".
- **"Recursion and a stack are two different techniques."** They are the same one. Anything written one way can be written the other.
- **"Pop from an empty stack just gives nothing."** In Python and in the Go code here it stops the program. In Rust it gives `None`. Check first, since for bracket matching an empty stack is precisely one of the errors you are looking for.
- **"When the text ends without an error, it is correct."** Not if the stack still holds something. Forgetting to look at what is left is the most common bug here.

## Try it yourself

{% include viz.html type="stack" %}

1. Run it as it is and compare with the table in Step 1.
2. Change the text to `f(a[0)]` and run again. Find the frame where counting would have been fooled.
3. Try `((a)` and `a)`. These are the two other ways to be wrong.
4. Set **Task** to "Calculate". Watch the `(` act as a wall, and see why the `*` has to wait for it.
5. Type `20 - 6 - 4`. The first minus is settled when the second arrives. What answer would you get if it waited?

## Operations and their cost

| Operation | Time | Why |
| --- | --- | --- |
| Push | `O(1)` amortised | Appending to a dynamic array. |
| Pop, look at the top | `O(1)` | The end of the array is known. |
| Smallest so far | `O(1)` | It is written on the top item. Costs one extra slot per item. |
| Anything not on top | `O(n)` | You must take off everything above it, and that is the deal you accepted. |

## Build it by hand

### Build 1: A stack that knows its smallest

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from typing import Any  # a stack may hold anything


class Stack:
    def __init__(self) -> None:
        self.items: list[Any] = []  # the END of the list is the top
        self.lows: list[Any] = []  # lows[i]: the smallest of items[0..i]

    def push(self, item: Any) -> None:
        low = item if not self.lows else min(item, self.lows[-1])
        self.items.append(item)
        self.lows.append(low)

    def pop(self) -> Any:
        self.lows.pop()
        return self.items.pop()

    def top(self) -> Any:
        return self.items[-1]

    def smallest(self) -> Any:
        return self.lows[-1]

    def empty(self) -> bool:
        return not self.items
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
#[derive(Default)]
struct Stack<T> {
    items: Vec<T>, // the END of the vector is the top
    lows: Vec<T>,  // lows[i]: the smallest of items[0..=i]
}

impl<T: Copy + Ord + Default> Stack<T> {
    fn push(&mut self, item: T) {
        let low = self.lows.last().map_or(item, |&low| low.min(item));
        self.items.push(item);
        self.lows.push(low);
    }

    fn pop(&mut self) -> Option<T> {
        self.lows.pop();
        self.items.pop()
    }

    fn top(&self) -> Option<T> {
        self.items.last().copied()
    }

    fn smallest(&self) -> Option<T> {
        self.lows.last().copied()
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Stack[T any] struct {
	less  func(a, b T) bool
	items []T // the END of the slice is the top
	lows  []T // lows[i]: the smallest of items[0..i]
}

func (s *Stack[T]) Push(item T) {
	low := item
	if n := len(s.lows); n > 0 && s.less(s.lows[n-1], item) {
		low = s.lows[n-1]
	}
	s.items = append(s.items, item)
	s.lows = append(s.lows, low)
}

func (s *Stack[T]) Pop() T {
	top := s.Top()
	s.items = s.items[:len(s.items)-1]
	s.lows = s.lows[:len(s.lows)-1]
	return top
}

func (s *Stack[T]) Top() T      { return s.items[len(s.items)-1] }
func (s *Stack[T]) Smallest() T { return s.lows[len(s.lows)-1] }
func (s *Stack[T]) Empty() bool { return len(s.items) == 0 }
```

</div>
</div>

There are two arrays that grow and shrink together. In the second, each entry needs only the new item and the entry below it. That is Step 4.

### Build 2: Match the brackets

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
CLOSES = {")": "(", "]": "[", "}": "{"}


def first_problem(text: str) -> str:
    opened = Stack()  # (position, bracket) of every bracket still open
    for i, ch in enumerate(text):
        if ch in "([{":
            opened.push((i, ch))
        elif ch in CLOSES:
            if opened.empty():
                return f"{ch} at {i} closes nothing"
            at, bracket = opened.pop()
            if bracket != CLOSES[ch]:
                return f"{ch} at {i} tries to close {bracket} from {at}"
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn opener(close: char) -> Option<char> {
    match close {
        ')' => Some('('),
        ']' => Some('['),
        '}' => Some('{'),
        _ => None,
    }
}

fn first_problem(text: &str) -> String {
    let mut opened = Stack::default(); // (position, bracket) of every one still open
    for (i, ch) in text.chars().enumerate() {
        if "([{".contains(ch) {
            opened.push((i, ch));
        } else if let Some(wanted) = opener(ch) {
            match opened.pop() {
                None => return format!("{ch} at {i} closes nothing"),
                Some((at, bracket)) if bracket != wanted => {
                    return format!("{ch} at {i} tries to close {bracket} from {at}");
                }
                Some(_) => {}
            }
        }
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type bracket struct {
	at int
	ch rune
}

var closes = map[rune]rune{')': '(', ']': '[', '}': '{'}

func firstProblem(text string) string {
	// every bracket still open
	opened := Stack[bracket]{less: func(a, b bracket) bool { return a.at < b.at }}
	for i, ch := range text {
		if strings.ContainsRune("([{", ch) {
			opened.Push(bracket{i, ch})
		} else if wanted, ok := closes[ch]; ok {
			if opened.Empty() {
				return fmt.Sprintf("%c at %d closes nothing", ch, i)
			}
			if b := opened.Pop(); b.ch != wanted {
				return fmt.Sprintf("%c at %d tries to close %c from %d", ch, i, b.ch, b.at)
			}
		}
	}
```

</div>
</div>

What goes on the stack? Not only the bracket but also its **position**. The program does not need the position to find an error. The person reading the message does. Always push whatever you will want to know when you come back.

### Build 3: What is left over

This is the end of `first_problem`, after the loop. When the text is over, the pile has to be empty.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
if not opened.empty():
    at, bracket = opened.pop()
    return f"{bracket} at {at} is never closed"
return "ok"
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
    match opened.pop() {
        Some((at, bracket)) => format!("{bracket} at {at} is never closed"),
        None => "ok".to_string(),
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
	if !opened.Empty() {
		b := opened.Pop()
		return fmt.Sprintf("%c at %d is never closed", b.ch, b.at)
	}
	return "ok"
}
```

</div>
</div>

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
s = Stack()
for n in [5, 3, 8]:
    s.push(n)
    print(f"push {n}   top {s.top()}  smallest {s.smallest()}")
while not s.empty():
    low = s.smallest()
    print(f"pop {s.pop()}    smallest was {low}")

for text in ["f(a[0], {1})", "f(a[0)", "f(a[0]", "f(a))"]:
    print(f"{text:<14} {first_problem(text)}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut s = Stack::default();
for n in [5, 3, 8] {
    s.push(n);
    println!(
        "push {n}   top {}  smallest {}",
        s.top().unwrap(),
        s.smallest().unwrap()
    );
}
while let Some(low) = s.smallest() {
    println!("pop {}    smallest was {low}", s.pop().unwrap());
}

for text in ["f(a[0], {1})", "f(a[0)", "f(a[0]", "f(a))"] {
    println!("{text:<14} {}", first_problem(text));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
s := Stack[int]{less: func(a, b int) bool { return a < b }}
for _, n := range []int{5, 3, 8} {
	s.Push(n)
	fmt.Printf("push %d   top %d  smallest %d\n", n, s.Top(), s.Smallest())
}
for !s.Empty() {
	low := s.Smallest()
	fmt.Printf("pop %d    smallest was %d\n", s.Pop(), low)
}

for _, text := range []string{"f(a[0], {1})", "f(a[0)", "f(a[0]", "f(a))"} {
	fmt.Printf("%-14s %s\n", text, firstProblem(text))
}
```

</div>
</div>

```text
push 5   top 5  smallest 5
push 3   top 3  smallest 3
push 8   top 8  smallest 3
pop 8    smallest was 3
pop 3    smallest was 3
pop 5    smallest was 5
f(a[0], {1})   ok
f(a[0)         ) at 5 tries to close [ from 3
f(a[0]         ( at 1 is never closed
f(a))          ) at 4 closes nothing
```

**Break it on purpose.**

**Break 1: forget what is left.** Remove the final check, so that the function always ends with `ok`.

```text
f(a[0]         ok
```

A missing bracket at the end of the file is accepted. This is the error people make most, when typing and when writing the checker.

**Break 2: only count.** Compare nothing: when something closes, just pop.

```text
f(a[0)         ( at 1 is never closed
```

It still finds *a* problem, and the wrong one. The square bracket was swallowed by the round one, and now the round one takes the blame.

**Break 3: keep one variable for the smallest.** Update it when pushing, and leave it alone when popping.

```text
pop 8    smallest was 3
pop 3    smallest was 3
pop 5    smallest was 3
```

After the 8 and the 3 are gone, only the 5 is left, and the program still says that the smallest is 3.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from typing import Any  # a stack may hold anything


class Stack:
    def __init__(self) -> None:
        self.items: list[Any] = []  # the END of the list is the top
        self.lows: list[Any] = []  # lows[i]: the smallest of items[0..i]

    def push(self, item: Any) -> None:
        low = item if not self.lows else min(item, self.lows[-1])
        self.items.append(item)
        self.lows.append(low)

    def pop(self) -> Any:
        self.lows.pop()
        return self.items.pop()

    def top(self) -> Any:
        return self.items[-1]

    def smallest(self) -> Any:
        return self.lows[-1]

    def empty(self) -> bool:
        return not self.items


CLOSES = {")": "(", "]": "[", "}": "{"}


def first_problem(text: str) -> str:
    opened = Stack()  # (position, bracket) of every bracket still open
    for i, ch in enumerate(text):
        if ch in "([{":
            opened.push((i, ch))
        elif ch in CLOSES:
            if opened.empty():
                return f"{ch} at {i} closes nothing"
            at, bracket = opened.pop()
            if bracket != CLOSES[ch]:
                return f"{ch} at {i} tries to close {bracket} from {at}"
    if not opened.empty():
        at, bracket = opened.pop()
        return f"{bracket} at {at} is never closed"
    return "ok"


if __name__ == "__main__":
    s = Stack()
    for n in [5, 3, 8]:
        s.push(n)
        print(f"push {n}   top {s.top()}  smallest {s.smallest()}")
    while not s.empty():
        low = s.smallest()
        print(f"pop {s.pop()}    smallest was {low}")

    for text in ["f(a[0], {1})", "f(a[0)", "f(a[0]", "f(a))"]:
        print(f"{text:<14} {first_problem(text)}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
#[derive(Default)]
struct Stack<T> {
    items: Vec<T>, // the END of the vector is the top
    lows: Vec<T>,  // lows[i]: the smallest of items[0..=i]
}

impl<T: Copy + Ord + Default> Stack<T> {
    fn push(&mut self, item: T) {
        let low = self.lows.last().map_or(item, |&low| low.min(item));
        self.items.push(item);
        self.lows.push(low);
    }

    fn pop(&mut self) -> Option<T> {
        self.lows.pop();
        self.items.pop()
    }

    fn top(&self) -> Option<T> {
        self.items.last().copied()
    }

    fn smallest(&self) -> Option<T> {
        self.lows.last().copied()
    }
}

fn opener(close: char) -> Option<char> {
    match close {
        ')' => Some('('),
        ']' => Some('['),
        '}' => Some('{'),
        _ => None,
    }
}

fn first_problem(text: &str) -> String {
    let mut opened = Stack::default(); // (position, bracket) of every one still open
    for (i, ch) in text.chars().enumerate() {
        if "([{".contains(ch) {
            opened.push((i, ch));
        } else if let Some(wanted) = opener(ch) {
            match opened.pop() {
                None => return format!("{ch} at {i} closes nothing"),
                Some((at, bracket)) if bracket != wanted => {
                    return format!("{ch} at {i} tries to close {bracket} from {at}");
                }
                Some(_) => {}
            }
        }
    }
    match opened.pop() {
        Some((at, bracket)) => format!("{bracket} at {at} is never closed"),
        None => "ok".to_string(),
    }
}

fn main() {
    let mut s = Stack::default();
    for n in [5, 3, 8] {
        s.push(n);
        println!(
            "push {n}   top {}  smallest {}",
            s.top().unwrap(),
            s.smallest().unwrap()
        );
    }
    while let Some(low) = s.smallest() {
        println!("pop {}    smallest was {low}", s.pop().unwrap());
    }

    for text in ["f(a[0], {1})", "f(a[0)", "f(a[0]", "f(a))"] {
        println!("{text:<14} {}", first_problem(text));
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

type Stack[T any] struct {
	less  func(a, b T) bool
	items []T // the END of the slice is the top
	lows  []T // lows[i]: the smallest of items[0..i]
}

func (s *Stack[T]) Push(item T) {
	low := item
	if n := len(s.lows); n > 0 && s.less(s.lows[n-1], item) {
		low = s.lows[n-1]
	}
	s.items = append(s.items, item)
	s.lows = append(s.lows, low)
}

func (s *Stack[T]) Pop() T {
	top := s.Top()
	s.items = s.items[:len(s.items)-1]
	s.lows = s.lows[:len(s.lows)-1]
	return top
}

func (s *Stack[T]) Top() T      { return s.items[len(s.items)-1] }
func (s *Stack[T]) Smallest() T { return s.lows[len(s.lows)-1] }
func (s *Stack[T]) Empty() bool { return len(s.items) == 0 }

type bracket struct {
	at int
	ch rune
}

var closes = map[rune]rune{')': '(', ']': '[', '}': '{'}

func firstProblem(text string) string {
	// every bracket still open
	opened := Stack[bracket]{less: func(a, b bracket) bool { return a.at < b.at }}
	for i, ch := range text {
		if strings.ContainsRune("([{", ch) {
			opened.Push(bracket{i, ch})
		} else if wanted, ok := closes[ch]; ok {
			if opened.Empty() {
				return fmt.Sprintf("%c at %d closes nothing", ch, i)
			}
			if b := opened.Pop(); b.ch != wanted {
				return fmt.Sprintf("%c at %d tries to close %c from %d", ch, i, b.ch, b.at)
			}
		}
	}
	if !opened.Empty() {
		b := opened.Pop()
		return fmt.Sprintf("%c at %d is never closed", b.ch, b.at)
	}
	return "ok"
}

func main() {
	s := Stack[int]{less: func(a, b int) bool { return a < b }}
	for _, n := range []int{5, 3, 8} {
		s.Push(n)
		fmt.Printf("push %d   top %d  smallest %d\n", n, s.Top(), s.Smallest())
	}
	for !s.Empty() {
		low := s.Smallest()
		fmt.Printf("pop %d    smallest was %d\n", s.Pop(), low)
	}

	for _, text := range []string{"f(a[0], {1})", "f(a[0)", "f(a[0]", "f(a))"} {
		fmt.Printf("%-14s %s\n", text, firstProblem(text))
	}
}
```

</div>
</div>

## In your standard library

Use the ordinary array type in all three languages.

| | Python `list` | Rust `Vec` | Go slice |
| --- | --- | --- | --- |
| Push | `s.append(x)` | `s.push(x)` | `s = append(s, x)` |
| Pop | `s.pop()` | `s.pop()`, gives an `Option` | `x := s[len(s)-1]; s = s[:len(s)-1]` |
| Top | `s[-1]` | `s.last()` | `s[len(s)-1]` |
| Empty? | `not s` | `s.is_empty()` | `len(s) == 0` |
| On an empty stack | `IndexError` | `None` | Panic |

After `s = s[:len(s)-1]` in Go, the popped value is still in the block behind the slice. If it holds a pointer to something large, set the slot to `nil` first.

## Put it to work

### A calculator

*Work out `2 + 3 * 4`, given as text. The answer is 14 and not 20.*

Reading from the left, you meet `2 + 3` and want to add. You must not, because a `*` is coming and it goes first. But you cannot know that until you see it. So keep the unfinished business on two stacks: the **values**, and the **operators still waiting** for their turn.

When a new operator arrives, look at the one on top of the waiting pile. If that one binds at least as tightly, it can go now: take two values, apply it, and put the result back. **Then look at the next one below, and ask again.** When nobody below may go any more, the new one goes on top. Here is `10 - 2 * 3 + 4`:

| Read | Values | Waiting | What happens |
| --- | --- | --- | --- |
| `10` | 10 | | |
| `-` | 10 | `-` | Nobody is waiting, so it waits |
| `2` | 10 2 | `-` | |
| `*` | 10 2 | `- *` | `-` binds less tightly, so `*` goes on top |
| `3` | 10 2 3 | `- *` | |
| `+` | 10 6 | `-` | `*` binds more tightly, so it goes now: 2 × 3 |
| | 4 | | `-` binds as tightly and came first: 10 − 6 |
| | 4 | `+` | Nobody is left, so `+` waits |
| `4` | 4 4 | `+` | |
| end | 8 | | Everybody who still waits goes now: 4 + 4 |

The `+` set off two calculations, one after the other. That is why the program says `while` at that place, and not `if`.

An open bracket is a wall. It lies on the waiting pile too, but it has rank 0, lower than every operator, so nothing reaches past it until it closes.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import operator
import re

RANK = {"+": 1, "-": 1, "*": 2, "/": 2}
APPLY = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}


def evaluate(text: str) -> float:
    values: list[float] = []
    waiting: list[str] = []  # operators and "(" whose turn has not come

    def settle() -> None:  # it uses the two piles of `evaluate`
        b, a = values.pop(), values.pop()  # the right-hand side was pushed last
        values.append(APPLY[waiting.pop()](a, b))

    for token in re.findall(r"\d+|[-+*/()]", text):  # cut the text into numbers and signs
        if token.isdigit():
            values.append(int(token))
        elif token == "(":
            waiting.append(token)
        elif token == ")":
            while waiting[-1] != "(":
                settle()
            waiting.pop()
        else:
            while waiting and RANK.get(waiting[-1], 0) >= RANK[token]:  # 0 is for "("
                settle()  # it binds at least as tightly, and it came first
            waiting.append(token)
    while waiting:
        settle()
    return values[0]


if __name__ == "__main__":
    for text in ["2 + 3 * 4", "10 - 2 * 3 + 4", "(2 + 3) * 4", "20 - 6 - 4", "18 / (1 + 2) * 5"]:
        print(f"{text} = {evaluate(text):g}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn rank(op: char) -> u8 {
    match op {
        '+' | '-' => 1,
        '*' | '/' => 2,
        _ => 0, // an open bracket: nothing may reach past it
    }
}

fn settle(values: &mut Vec<f64>, op: char) {
    let b = values.pop().unwrap(); // the right-hand side was pushed last
    let a = values.pop().unwrap();
    values.push(match op {
        '+' => a + b,
        '-' => a - b,
        '*' => a * b,
        _ => a / b,
    });
}

fn evaluate(text: &str) -> f64 {
    let mut values = Vec::new();
    let mut waiting = Vec::new(); // operators and '(' whose turn has not come
    let mut chars = text.chars().peekable();
    while let Some(ch) = chars.next() {
        match ch {
            '0'..='9' => {
                let mut n = ch.to_digit(10).unwrap();
                while let Some(d) = chars.peek().and_then(|c| c.to_digit(10)) {
                    n = n * 10 + d;
                    chars.next();
                }
                values.push(f64::from(n));
            }
            '(' => waiting.push(ch),
            ')' => {
                while let Some(op) = waiting.pop().filter(|&op| op != '(') {
                    settle(&mut values, op);
                }
            }
            '+' | '-' | '*' | '/' => {
                while let Some(op) = waiting.pop_if(|op| rank(*op) >= rank(ch)) {
                    settle(&mut values, op); // it binds as tightly, and it came first
                }
                waiting.push(ch);
            }
            _ => {}
        }
    }
    while let Some(op) = waiting.pop() {
        settle(&mut values, op);
    }
    values[0]
}

fn main() {
    for text in [
        "2 + 3 * 4",
        "10 - 2 * 3 + 4",
        "(2 + 3) * 4",
        "20 - 6 - 4",
        "18 / (1 + 2) * 5",
    ] {
        println!("{text} = {}", evaluate(text));
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"regexp"
	"strconv"
)

var rank = map[string]int{"+": 1, "-": 1, "*": 2, "/": 2} // "(" ranks 0
var apply = map[string]func(a, b float64) float64{
	"+": func(a, b float64) float64 { return a + b },
	"-": func(a, b float64) float64 { return a - b },
	"*": func(a, b float64) float64 { return a * b },
	"/": func(a, b float64) float64 { return a / b },
}
var tokens = regexp.MustCompile(`\d+|[-+*/()]`)

func evaluate(text string) float64 {
	var values []float64
	var waiting []string // operators and "(" whose turn has not come
	top := func() string { return waiting[len(waiting)-1] }

	settle := func() {
		n := len(values)
		values[n-2] = apply[top()](values[n-2], values[n-1])
		values = values[:n-1]
		waiting = waiting[:len(waiting)-1]
	}

	for _, token := range tokens.FindAllString(text, -1) {
		switch token {
		case "(":
			waiting = append(waiting, token)
		case ")":
			for top() != "(" {
				settle()
			}
			waiting = waiting[:len(waiting)-1]
		case "+", "-", "*", "/":
			for len(waiting) > 0 && rank[top()] >= rank[token] {
				settle() // it binds at least as tightly, and it came first
			}
			waiting = append(waiting, token)
		default:
			n, _ := strconv.Atoi(token)
			values = append(values, float64(n))
		}
	}
	for len(waiting) > 0 {
		settle()
	}
	return values[0]
}

func main() {
	for _, text := range []string{"2 + 3 * 4", "10 - 2 * 3 + 4", "(2 + 3) * 4", "20 - 6 - 4", "18 / (1 + 2) * 5"} {
		fmt.Printf("%s = %g\n", text, evaluate(text))
	}
}
```

</div>
</div>

```text
2 + 3 * 4 = 14
10 - 2 * 3 + 4 = 8
(2 + 3) * 4 = 20
20 - 6 - 4 = 10
18 / (1 + 2) * 5 = 30
```

Two details decide everything. With `>=`, equal operators run from left to right, so 20 − 6 − 4 is 10. With `>` it would be 20 − (6 − 4) = 18. And when you take two values, the **second one off the pile is the left-hand side**. Mix them up, and only `-` and `/` will tell you.

This method is Dijkstra's **shunting-yard algorithm**. Spreadsheets and query languages use it or a close relative.

### Recursion that does not crash

*Add up the sizes of all files in a folder and its subfolders.*

Folders contain folders, so recursion is the natural way to say it. It also has a limit. Python stopped this recursive version at 499 levels. Real folders are not that deep, but the same code is used on parsed JSON from strangers, and a stranger can send 100,000 opening brackets.

Replace the call stack with your own. "Call yourself on the subfolder" turns into "put the subfolder on the to-do pile".

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Folder = dict  # name -> size of a file, or another Folder


def total_recursive(folder: Folder) -> int:
    return sum(total_recursive(x) if isinstance(x, dict) else x for x in folder.values())


def total(folder: Folder) -> int:
    size = 0
    todo = [folder]  # what the call stack was remembering for us
    while todo:
        for item in todo.pop().values():
            if isinstance(item, dict):
                todo.append(item)
            else:
                size += item
    return size


if __name__ == "__main__":
    home = {"notes.txt": 3, "photos": {"cat.png": 40, "old": {"dog.png": 25}}}
    print("recursive:", total_recursive(home), " stack:", total(home))

    deep: Folder = {"end.txt": 7}
    for _ in range(100_000):
        deep = {"sub": deep}
    print("100,000 levels deep:", total(deep))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
enum Item {
    File(u64),
    Folder(Vec<Item>),
}
use Item::{File, Folder};

fn total_recursive(folder: &[Item]) -> u64 {
    folder
        .iter()
        .map(|item| match item {
            File(size) => *size,
            Folder(inner) => total_recursive(inner),
        })
        .sum()
}

/// Takes the folders apart as it goes, so freeing them needs no recursion either.
fn total(folder: Vec<Item>) -> u64 {
    let mut size = 0;
    let mut todo = vec![folder]; // what the call stack was remembering for us
    while let Some(folder) = todo.pop() {
        for item in folder {
            match item {
                File(n) => size += n,
                Folder(inner) => todo.push(inner),
            }
        }
    }
    size
}

fn main() {
    let home = vec![File(3), Folder(vec![File(40), Folder(vec![File(25)])])];
    println!(
        "recursive: {}  stack: {}",
        total_recursive(&home),
        total(home)
    );

    let mut deep = vec![File(7)];
    for _ in 0..100_000 {
        deep = vec![Folder(deep)];
    }
    println!("100,000 levels deep: {}", total(deep));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type Folder struct {
	files   []int // sizes
	folders []*Folder
}

func totalRecursive(f *Folder) int {
	size := 0
	for _, n := range f.files {
		size += n
	}
	for _, inner := range f.folders {
		size += totalRecursive(inner)
	}
	return size
}

func total(f *Folder) int {
	size := 0
	todo := []*Folder{f} // what the call stack was remembering for us
	for len(todo) > 0 {
		folder := todo[len(todo)-1]
		todo = todo[:len(todo)-1]
		for _, n := range folder.files {
			size += n
		}
		todo = append(todo, folder.folders...)
	}
	return size
}

func main() {
	old := &Folder{files: []int{25}}
	photos := &Folder{files: []int{40}, folders: []*Folder{old}}
	home := &Folder{files: []int{3}, folders: []*Folder{photos}}
	fmt.Println("recursive:", totalRecursive(home), " stack:", total(home))

	deep := &Folder{files: []int{7}}
	for range 100_000 {
		deep = &Folder{folders: []*Folder{deep}}
	}
	fmt.Println("100,000 levels deep:", total(deep))
}
```

</div>
</div>

```text
recursive: 68  stack: 68
100,000 levels deep: 7
```

The loop visits the folders in a different order, which does not matter for a sum. Sometimes you need the results of the children *before* you can handle the parent. Then take the parent off, put it back **first**, with a mark that says "second visit", and put its children on top of it. The children come off before it does. When the marked parent turns up again, all of them are done. [Tree Traversals](/algorithms/tree/traversals/#step-6-the-children-first-without-recursion) works that out in full.

## Where it is used

- **Every running program.** Function calls, local variables and return addresses, as in Step 3.
- **Compilers and parsers.** HTML, JSON and source code are all nested, and nested things are read with a stack.
- **Virtual machines.** Python, Java and WebAssembly run on *stack machines*. To add, an instruction takes the top two values and pushes the result. Run `dis.dis("a + b * c")` in Python to see it.
- **Undo.** Each action goes on a pile, and undo takes the last one off. Redo is a second pile that catches what undo removes.
- **Search that backs up.** [Depth-first search](/algorithms/graph/traversals-bfs-dfs/) and [backtracking](/algorithms/techniques/backtracking/) go as deep as they can and return to the latest open choice.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Things are nested inside each other.
- You need to come back to the most recent unfinished thing.
- A recursion might go too deep.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- The oldest should go first. That is a [queue](/data-structures/lists/linked-list/circular-ring-buffer/).
- The most important should go first. That is a [heap](/data-structures/trees/heaps/).
- You need to look at items in the middle.

</div>
</div>

## Drawbacks

- **The oldest item can wait for ever.** If work keeps arriving, what is at the bottom is never reached. Do not use one to hold customer requests.
- **It only gives you the top.** If you catch yourself looping over a stack, you probably want a different structure.
- **Your own stack is harder to read than recursion.** Use it when depth is a real risk, not on principle.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| First in, first out | [Queue](/data-structures/lists/linked-list/circular-ring-buffer/) | Fair to those who have waited longest. |
| Both ends | Deque | Fast at the front as well. |
| The largest or smallest next | [Heap](/data-structures/trees/heaps/) | Order by value, not by time. |
| Depth is small and known | Plain recursion | The language keeps the stack for you. |
| The next larger item to the right of each one | [Monotonic Stack](/algorithms/lists/monotonic-stack/) | A stack with one extra rule. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "the most recent one that is still open" | Brackets, folders, function calls. |
| "inside it, there can be the same thing again" | Something begins before the last one has ended. |
| "take back the last step", "go back" | The newest one goes first. |

**Change one sentence.** "Does every `(` have a `)`?" With one kind of bracket, a *counter* is enough. "Are `(` and `[` closed in the right order?" Now you must know *which* one is open, and that needs a stack.

**The question that decides.** What began last, does it end first? If yes, it is a stack. If what began *first* ends first, it is a [queue](/data-structures/lists/linked-list/circular-ring-buffer/).

## Check yourself

<details class="check">
<summary>You push 1, 2, 3, pop once, push 4, and then pop everything. What comes out, in order?</summary>
<p>3, then 4, 2, 1.</p>
</details>

<details class="check">
<summary>Can the numbers 1, 2, 3 (pushed in that order, with pops in between whenever you like) come out as 3, 1, 2?</summary>
<p>No. If 3 comes out first, then 1 and 2 are both still on the stack with 2 above 1, so 2 must come before 1.</p>
</details>

<details class="check">
<summary>Is <code>{ [ ] }</code> correct? What about <code>{ [ } ]</code>? What would counting say?</summary>
<p>The first is correct and the second is not: when <code>}</code> arrives, <code>[</code> is on top. Counting accepts both.</p>
</details>

<details class="check">
<summary>In the calculator, what goes wrong if you take the first value off the stack as the left-hand side?</summary>
<p>20 − 6 becomes 6 − 20. Plus and times give the same answer either way, so tests that only use those will not catch it.</p>
</details>

<details class="check">
<summary>Why can the note "smallest of everything from here down" never go out of date?</summary>
<p>Nothing below an item can change while the item is there. To touch what is below, you have to pop the item first, and then its note is gone too.</p>
</details>

## Practice

The expected results are in brackets.

1. **Tidy a path.** Turn `/home/../usr/./bin//tools` into `/usr/bin/tools`. (And `/../a/` becomes `/a`, because above the top there is nothing.)
2. **Backspaces.** In `ab#c`, a `#` deletes the letter before it. Do two such strings give the same text? (`ab#c` and `axx##c` do, `a##c` and `#c` do, `a#c` and `ac` do not)
3. **Undo and redo.** Add both to a text field. What must happen to redo when the user types something new? (Type a, b and c. Undo twice, and type x. The text is `ax`, and a redo changes nothing.)
4. **Decode.** Turn `3[a2[b]]` into `abbabbabb`. (And `12[a]c` into twelve times `a` and a `c`)
5. **Minus signs.** Let the calculator accept `-3 * (-2 + 5)`. (−9. And `2 / -3 * 4` is −2.67)
6. **Folder sizes for each folder.** Print the total size of *every* folder, not only the top one, without recursion. (For `home` from the problem above: `old` 25, `photos` 65, `home` 68)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Split at <code>/</code>. Ignore empty parts and <code>.</code>, pop on <code>..</code> if there is anything to pop, and push the rest.</p>
<p><strong>2.</strong> A stack for each. For <code>O(1)</code> memory, read both from the right and count the <code>#</code>s.</p>
<p><strong>3.</strong> Undo moves an action to the redo stack. Something new empties the redo stack, because those actions belonged to a past that no longer exists.</p>
<p><strong>4.</strong> At <code>[</code>, push the text so far and the count, and start afresh. At <code>]</code>, pop them and join.</p>
<p><strong>5.</strong> A minus where a number should be is a different operator, with a higher rank and one operand. You need to know whether you are expecting a number or an operator.</p>
<p><strong>6.</strong> A folder's total is known only after all its children are done. Push it a second time under its children with a "finish" mark, and add its total to its parent when it comes up again.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from __future__ import annotations

import operator
import re


def tidy(path: str) -> str:  # 1. a stack of the folders on the way
    folders: list[str] = []
    for part in path.split("/"):
        if part == "..":
            if folders:
                folders.pop()
        elif part not in ("", "."):
            folders.append(part)
    return "/" + "/".join(folders)


def typed(keys: str) -> list[str]:  # 2. what is left at the end
    text: list[str] = []
    for key in keys:
        if key != "#":
            text.append(key)
        elif text:
            text.pop()
    return text


class TextField:  # 3. two stacks, and something new empties the second one
    def __init__(self) -> None:
        self.done: list[str] = []
        self.undone: list[str] = []

    def type(self, letter: str) -> None:
        self.done.append(letter)
        self.undone.clear()

    def undo(self) -> None:
        if self.done:
            self.undone.append(self.done.pop())

    def redo(self) -> None:
        if self.undone:
            self.done.append(self.undone.pop())


def decode(text: str) -> str:  # 4. at "[", put away what you have so far
    waiting: list[tuple[str, int]] = []
    so_far, count = "", 0
    for ch in text:
        if ch.isdigit():
            count = 10 * count + int(ch)  # 12 is a 1, and then a 2
        elif ch == "[":
            waiting.append((so_far, count))
            so_far, count = "", 0
        elif ch == "]":
            before, times = waiting.pop()
            so_far = before + times * so_far
        else:
            so_far += ch
    return so_far


# 5. "~" is the minus of a number
RANK = {"+": 1, "-": 1, "*": 2, "/": 2, "~": 3}
APPLY = {
    "+": operator.add, "-": operator.sub,
    "*": operator.mul, "/": operator.truediv,
}


def evaluate(text: str) -> float:
    values: list[float] = []
    waiting: list[str] = []
    expect_number = True  # at the beginning, after an operator and after "("

    def settle() -> None:
        sign = waiting.pop()
        b = values.pop()
        values.append(-b if sign == "~" else APPLY[sign](values.pop(), b))

    for token in re.findall(r"\d+|[-+*/()]", text):
        if token.isdigit():
            values.append(int(token))
            expect_number = False
        elif token == "-" and expect_number:
            waiting.append("~")  # nobody can go yet: its number has not come
        elif token == "(":
            waiting.append(token)
            expect_number = True
        elif token == ")":
            while waiting[-1] != "(":
                settle()
            waiting.pop()
            expect_number = False
        else:
            while waiting and RANK.get(waiting[-1], 0) >= RANK[token]:
                settle()
            waiting.append(token)
            expect_number = True
    while waiting:
        settle()
    return values[0]


# 6. twice each
def all_totals(name: str, folder: dict) -> list[tuple[str, int]]:
    out = []
    totals = [0]  # the last one belongs to the folder we are in
    todo = [(name, folder, False)]
    while todo:
        name, folder, finished = todo.pop()
        if finished:
            size = totals.pop()
            totals[-1] += size  # it counts for its parent, too
            out.append((name, size))
            continue
        todo.append((name, folder, True))  # again, after everything inside
        totals.append(0)
        for item, content in folder.items():
            if isinstance(content, dict):
                todo.append((item, content, False))
            else:
                totals[-1] += content
    return out


if __name__ == "__main__":
    print(tidy("/home/../usr/./bin//tools"), tidy("/../a/"))
    for a, b in (("ab#c", "axx##c"), ("a##c", "#c"), ("a#c", "ac")):
        print(typed(a) == typed(b), end=" ")
    print()
    field = TextField()
    for letter in "abc":
        field.type(letter)
    field.undo()
    field.undo()
    field.type("x")
    field.redo()
    print("".join(field.done))
    print(decode("3[a2[b]]"), decode("12[a]c"))
    print(evaluate("-3 * (-2 + 5)"), round(evaluate("2 / -3 * 4"), 2))
    home = {"notes.txt": 3, "photos": {"cat.png": 40, "old": {"dog.png": 25}}}
    print(all_totals("home", home))
```

In exercise 5, the minus in front of a number goes on the pile without settling anybody. Its own number has not arrived yet, so nothing can be worked out.

In exercise 6, a second pile holds the totals. The folder you are in is on top. When it comes up for the second time, everything inside it has been added, and it hands its total down to its parent.

</details>
