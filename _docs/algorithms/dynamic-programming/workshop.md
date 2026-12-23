---
title: Workshop, From a Blank Page
kind: technique
description: You know the families. Now there is a problem without a label, and an empty page. This is the method that experts use, shown with all the wrong attempts, together with a list of what to do when the program gives nonsense.
level: Advanced
time: 70 min
prereqs:
  - /algorithms/dynamic-programming/recursive-and-iterative/
  - /algorithms/dynamic-programming/grids-and-sequences/
next:
  - /algorithms/greedy/from-zero/
---

## The problem

A spy writes A as 1, B as 2, and so on up to Z as 26. Then the numbers are written without any gaps. You find **11106**. In how many ways can it be read?

Nobody tells you which family this belongs to. Reading a finished solution is easy, and it teaches little, because the finished solution does not show how somebody *came to it*.

So on this page, you watch. Three problems from a blank page, with everything that goes wrong on the way. After that, it is your turn: two problems for which half of the work is done, and then six with an empty page.

## Building the idea

### The method

1. **Play.** Solve the smallest examples by hand.
2. **Name the first decision,** or the last one. What are the choices?
3. **Say what is left,** in one sentence. That is the note. Do the test with two histories.
4. **Count:** notes × choices. Is it affordable?
5. **Write the recursion.** Rule, stop, notebook.
6. **Write the judge.** The most stupid program that is certainly right. Compare the two on hundreds of tiny random examples.
7. **Only then** make it iterative, find the way back, or make it faster. After each change, ask the judge again.

It is always the same, so do not leave anything out, even if you believe that you see the solution at once.

### Step 1: Play

`11106`. One way is 1 1 10 6, which is AAJF. Another one is 11 10 6, which is KJF. What about 1 1 1 06? There is no letter 06. So there are 2.

You have learned two things that were not in the text: a letter never begins with 0, and after 26 it is over.

### Step 2: The first decision

You do not have to decide everything. *How long is the first letter?* One digit, or two. That is all.

### Step 3: What is left?

After the first letter, there is a shorter row of digits, and the same question. A colleague has to know only **where the next letter begins**. What was read before does not matter. Two histories: 1 1 and 11 both leave `106`. Same future, so the note is good.

> `ways(i)`: in how many ways can the digits from place `i` on be read?

### Step 4: Count

One note for each digit, two choices for each. A message of a million digits would be no problem.

### Step 5: Write it, and make mistakes

The first attempt:

```python
def recursive(digits):
    @cache
    def ways(i):
        if i == len(digits):
            return 0                      # nothing left, so nothing to read
        if i > len(digits):
            return 0                      # jumped over the end
        return ways(i + 1) + ways(i + 2)

    return ways(0)
```

It says 0. For everything. *Nothing left* is not "no way". It is one complete way, and you are at its end. So the stop has to be **1**.

The second attempt has the 1, and says 8 for `11106`. That sounds good, if you have not played before. But you have, and you know that it is 2.

### Step 6: The judge

What is wrong? Do not stare at the code. Write a second program that really builds every reading, one after the other. It is slow, and so simple that it must be right. Then let both of them run over all short numbers, and look for the **smallest** one on which they do not agree.

```python
for n in range(10_000):
    digits = str(n)
    if recursive(digits) != every_reading(digits):
        print("they disagree on", digits)
        break
```

Here you see why `ways` stands *inside* another function: every number gets a new notebook. If the problem is about lists, make small random ones, for example with `[random.randint(0, 5) for _ in range(6)]`.

It is `0`. The judge says 0 ways, your program says 1. There is no letter 0. So: if a digit is 0, no letter can begin there.

Now the smallest disagreement is `27`. The program takes it as one letter. So the second choice is allowed only up to 26.

After that, there is no disagreement any more, on thousands of examples. You did not have to be clever for this. You only needed a judge, and very small examples.

### Step 7: Tidy up

The rule looks at the next field and the one after it. So the loop runs from the end to the beginning, and two numbers are enough.

### When the result is nonsense

This list saves you hours. Look up what you see, and check the right side first.

| What you see | What it usually is |
| --- | --- |
| Always 0 when you count | The stop has to be 1, not 0 |
| The result is too good to be true | Something impossible is not marked as impossible, or a thing is used twice |
| Right for small examples, wrong for larger ones | The note is too small. Look for two histories with different futures |
| `RecursionError` at once, even for tiny examples | There is no stop, an argument does not get closer to it, or it jumps over it |
| Too slow, in spite of the notebook | Something is on the note that does not belong there. Print the number of notes |
| The recursion is right, the table is wrong | The order of the loops, or the size of the table |
| The number is right, the way back is not | Two choices are equally good, or you go back by a different rule |

### Read the size

Problems from contests and interviews tell you how large the input can be. That is a hint, and often the best one. About 100 million small steps are affordable in Rust or Go, and about 10 million in Python.

| Up to | You can afford | So think of |
| --- | --- | --- |
| 20 | 2ⁿ × n | [subsets](/algorithms/dynamic-programming/subsets/) |
| 500 | n³ | [ranges](/algorithms/dynamic-programming/ranges/) |
| 5,000 | n² | [two texts](/algorithms/dynamic-programming/grids-and-sequences/), [rising rows](/algorithms/dynamic-programming/along-a-line/) |
| 1,000,000 | n, or n × log n | a line with few choices, a [window](/algorithms/dynamic-programming/faster-and-smaller/), or [greedy](/algorithms/greedy/) |
| things × limit up to 100,000,000 | one field for each | [knapsacks](/algorithms/dynamic-programming/knapsack/) |
| 10¹⁸ | the number of digits | [digits](/algorithms/dynamic-programming/modes/), [doubling](/algorithms/dynamic-programming/faster-and-smaller/) |

### Seen from another side

**On the phone.** Some people get stuck at "find the state". Try this instead. Call a friend, and explain where you are *right now*, in the middle of the work, so that they can carry on. Write down exactly the sentence that you would say: "I have read the first two digits, and it goes on with the third." Cross out every word that they do not need. The numbers that are left are the note.

**From the program backwards.** Others prefer to begin with the question that they would ask. "If somebody could answer me *one* question about a smaller problem, which one would help me most?" That question is the function. Give it a name, and you are halfway there.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The secret message |
| --- | --- |
| Question | `ways(i)`: in how many ways can the digits from `i` on be read |
| Choices | the next letter has one digit or two |
| Rule | the sum of `ways(i + 1)` and, up to 26, `ways(i + 2)`. If the digit is 0, there is none |
| Stop | nothing left: 1 |
| Order | from the end to the beginning |
| Answer | `ways(0)` |
| Cost | `O(length)`, with two numbers of memory |

</div>

The seven lines of this card have a cousin. In the course 6.006 at MIT, they are taught as *SRTBOT*: subproblems, relate, topological order, base cases, original problem, time. If you like lectures, [that one](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) is excellent.

## What people get wrong

- **"I look for the right formula."** Look for the right *question*. If it is good, the formula writes itself.
- **"I try it with the example from the text."** That is one example, and the author chose it. Hundreds of tiny random ones find what you did not think of.
- **"I begin with the table, because the solution should have loops."** Then you have to find the rule and the order at the same time. First one, then the other.
- **"It is wrong, so I change something and look again."** Find the *smallest* example that is wrong, and do it by hand. It takes three minutes, and then you know why.
- **"I have seen this one before."** Perhaps. Do Step 1 all the same. A changed word in the text can make a different problem of it.

## Try it yourself

{% include viz.html type="dp-table" problem="decode" %}

1. Follow `11106`. Which fields become 0, and why?
2. Enter `111111`. Which famous row of numbers appears?
3. Enter `2101`. Where does the only way come from?

## In code

The judge comes first in the file. It is not a waste of time, it is the reason why you can trust the rest.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache


def every_reading(digits: str) -> int:
    """The judge: builds every reading as a text, and counts them."""
    readings, waiting = 0, [digits]
    while waiting:
        rest = waiting.pop()
        if not rest:
            readings += 1
        for size in (1, 2):
            if len(rest) >= size and rest[0] != "0" and int(rest[:size]) <= 26:
                waiting.append(rest[size:])
    return readings


def recursive(digits: str) -> int:
    @cache
    def ways(i: int) -> int:  # in how many ways can digits[i:] be read?
        if i == len(digits):
            return 1  # nothing left: one way, namely to stop
        if digits[i] == "0":
            return 0  # no letter begins with 0
        answer = ways(i + 1)
        if i + 1 < len(digits) and int(digits[i : i + 2]) <= 26:
            answer += ways(i + 2)
        return answer

    return ways(0)


def iterative(digits: str) -> int:
    after, after_two = 1, 0  # ways(i + 1) and ways(i + 2)
    for i in reversed(range(len(digits))):
        answer = 0
        if digits[i] != "0":
            answer = after
            if i + 1 < len(digits) and int(digits[i : i + 2]) <= 26:
                answer += after_two
        after, after_two = answer, after
    return after


if __name__ == "__main__":
    for digits in ("11106", "226", "06", "2101", "100"):
        assert every_reading(digits) == recursive(digits) == iterative(digits)
        print(f"ways to read {digits}:", iterative(digits))
    for digits in map(str, range(10_000)):
        assert every_reading(digits) == recursive(digits) == iterative(digits)
    print("all three agree on every number below 10000")
    print("40 ones:", iterative("1" * 40))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Can these digits be one letter? A is 1, Z is 26.
fn letter(digits: &[u8]) -> bool {
    let number = digits.iter().fold(0, |n, d| n * 10 + (d - b'0') as u32);
    digits[0] != b'0' && number <= 26
}

/// The judge: tries every reading, without a memory.
fn every_reading(digits: &[u8]) -> u64 {
    if digits.is_empty() {
        return 1;
    }
    let sizes = (1..=2).filter(|&size| size <= digits.len() && letter(&digits[..size]));
    sizes.map(|size| every_reading(&digits[size..])).sum()
}

/// In how many ways can digits[i..] be read?
fn recursive(digits: &[u8], i: usize, known: &mut [Option<u64>]) -> u64 {
    if i == digits.len() {
        return 1; // nothing left: one way, namely to stop
    }
    if digits[i] == b'0' {
        return 0; // no letter begins with 0
    }
    if let Some(answer) = known[i] {
        return answer;
    }
    let mut answer = recursive(digits, i + 1, known);
    if i + 1 < digits.len() && letter(&digits[i..i + 2]) {
        answer += recursive(digits, i + 2, known);
    }
    known[i] = Some(answer);
    answer
}

fn iterative(digits: &[u8]) -> u64 {
    let (mut after, mut after_two) = (1, 0); // ways(i + 1) and ways(i + 2)
    for i in (0..digits.len()).rev() {
        let mut answer = 0;
        if digits[i] != b'0' {
            answer = after;
            if i + 1 < digits.len() && letter(&digits[i..i + 2]) {
                answer += after_two;
            }
        }
        (after, after_two) = (answer, after);
    }
    after
}

fn main() {
    let all_three = |digits: &[u8]| {
        let ways = iterative(digits);
        assert_eq!(ways, every_reading(digits));
        assert_eq!(ways, recursive(digits, 0, &mut vec![None; digits.len()]));
        ways
    };
    for text in ["11106", "226", "06", "2101", "100"] {
        println!("ways to read {text}: {}", all_three(text.as_bytes()));
    }
    for number in 0..10_000 {
        all_three(number.to_string().as_bytes());
    }
    println!("all three agree on every number below 10000");
    println!("40 ones: {}", iterative(&[b'1'; 40]));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"strconv"
	"strings"
)

// letter: can these digits be one letter? A is 1, Z is 26.
func letter(digits string) bool {
	number, _ := strconv.Atoi(digits)
	return digits[0] != '0' && number <= 26
}

// everyReading is the judge: it tries every reading, without a memory.
func everyReading(digits string) (count int) {
	if digits == "" {
		return 1
	}
	for size := 1; size <= min(2, len(digits)); size++ {
		if letter(digits[:size]) {
			count += everyReading(digits[size:])
		}
	}
	return count
}

func recursive(digits string) int {
	known := map[int]int{len(digits): 1} // nothing left: one way, namely to stop
	var ways func(i int) int             // in how many ways can digits[i:] be read?
	ways = func(i int) int {
		if answer, ok := known[i]; ok {
			return answer
		}
		if digits[i] == '0' {
			return 0 // no letter begins with 0
		}
		answer := ways(i + 1)
		if i+1 < len(digits) && letter(digits[i:i+2]) {
			answer += ways(i + 2)
		}
		known[i] = answer
		return answer
	}
	return ways(0)
}

func iterative(digits string) int {
	after, afterTwo := 1, 0 // ways(i+1) and ways(i+2)
	for i := len(digits) - 1; i >= 0; i-- {
		answer := 0
		if digits[i] != '0' {
			answer = after
			if i+1 < len(digits) && letter(digits[i:i+2]) {
				answer += afterTwo
			}
		}
		after, afterTwo = answer, after
	}
	return after
}

func allThree(digits string) int {
	ways := iterative(digits)
	if ways != everyReading(digits) || ways != recursive(digits) {
		panic("they disagree")
	}
	return ways
}

func main() {
	for _, digits := range []string{"11106", "226", "06", "2101", "100"} {
		fmt.Printf("ways to read %s: %d\n", digits, allThree(digits))
	}
	for number := range 10_000 {
		allThree(strconv.Itoa(number))
	}
	fmt.Println("all three agree on every number below 10000")
	fmt.Println("40 ones:", iterative(strings.Repeat("1", 40)))
}
```

</div>
</div>

```text
ways to read 11106: 2
ways to read 226: 3
ways to read 06: 0
ways to read 2101: 1
ways to read 100: 0
all three agree on every number below 10000
40 ones: 165580141
```

## Put it to work

### Two people in the orchard

A square orchard, with some apples in every field. Two people walk from the top left to the bottom right, only right or down, and pick whatever they pass. Each apple can be picked only once. How many can they get together?

```text
0  0  0
0  2  1
1  2  0
```

**First attempt.** One person takes the best way, and the apples are gone. Then the second one takes the best way through what is left. The first one gets 2 + 2 = 4, the second one gets 1. That makes 5. By hand, you find **6**: one goes through the middle and to the right, for 2 + 1, and the other one along the left and lower side, for 1 + 2. The judge says that this idea is wrong in 95 of 300 random orchards. The best way for *one* cuts right through what two could have shared.

**Second attempt.** Both at once. The note is where the first one is, and where the second one is: two rows and two columns. That is right. But in an orchard of 100 × 100, it makes 100 million notes. That is slow, and in Python, they fill more than 10 gigabytes of memory.

**Third attempt.** Is there something on the note that you can work out? They take their steps *together*. After 7 steps, row and column add up to 7, for both of them. So the number of steps and the two rows are enough. That makes about 2 million.

And one trap: if both are in the same field, the apples count once.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache
from math import inf


def one_after_the_other(field: list[list[int]]) -> int:
    """The first one takes the best way, the second one the best way through what is left."""
    size, total = len(field), 0
    left = [row[:] for row in field]
    for _ in range(2):
        best = [[0] * (size + 1) for _ in range(size + 1)]
        for r in reversed(range(size)):
            for c in reversed(range(size)):
                best[r][c] = left[r][c] + max(best[r + 1][c], best[r][c + 1])
        total += best[0][0]
        r = c = 0
        while r < size and c < size:
            left[r][c] = 0
            if best[r + 1][c] > best[r][c + 1] or c == size - 1:
                r += 1
            else:
                c += 1
    return total


def recursive(field: list[list[int]]) -> float:
    size = len(field)

    @cache
    def most(step: int, a: int, b: int) -> float:  # both walk at once, and are now in rows a and b
        if max(a, b) >= size or max(step - a, step - b) >= size:
            return -inf  # one of them has left the field
        here = field[a][step - a] + (field[b][step - b] if a != b else 0)
        if step == 2 * size - 2:
            return here
        return here + max(most(step + 1, x, y) for x in (a, a + 1) for y in (b, b + 1))

    return most(0, 0, 0)


def iterative(field: list[list[int]]) -> float:
    size = len(field)
    after = [[0] * (size + 1) for _ in range(size + 1)]  # behind the last step
    for step in reversed(range(2 * size - 1)):
        now = [[-inf] * (size + 1) for _ in range(size + 1)]
        rows = range(max(0, step - size + 1), min(step, size - 1) + 1)
        for a in rows:
            for b in rows:
                here = field[a][step - a] + (field[b][step - b] if a != b else 0)
                now[a][b] = here + max(after[x][y] for x in (a, a + 1) for y in (b, b + 1))
        after = now
    return after[0][0]


if __name__ == "__main__":
    field = [[0, 0, 0], [0, 2, 1], [1, 2, 0]]
    print("one after the other:", one_after_the_other(field))
    assert recursive(field) == iterative(field)
    print("both at once:", iterative(field))
    x, worse = 1, 0
    for _ in range(300):
        some = [[0] * 5 for _ in range(5)]
        for r in range(5):
            for c in range(5):
                # home-made random numbers, the same in all three languages
                x = x * 48271 % 2147483647
                some[r][c] = (x >> 8) % 3
        assert recursive(some) == iterative(some)
        worse += one_after_the_other(some) < iterative(some)
    print("one after the other is worse in", worse, "of 300 random fields")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const NEVER: i32 = i32::MIN / 2;
type Field = Vec<Vec<i32>>;

/// The first one takes the best way, the second one the best way through what is left.
fn one_after_the_other(field: &Field) -> i32 {
    let size = field.len();
    let (mut left, mut total) = (field.clone(), 0);
    for _ in 0..2 {
        let mut best = vec![vec![0; size + 1]; size + 1];
        for r in (0..size).rev() {
            for c in (0..size).rev() {
                best[r][c] = left[r][c] + best[r + 1][c].max(best[r][c + 1]);
            }
        }
        total += best[0][0];
        let (mut r, mut c) = (0, 0);
        while r < size && c < size {
            left[r][c] = 0;
            if best[r + 1][c] > best[r][c + 1] || c == size - 1 {
                r += 1;
            } else {
                c += 1;
            }
        }
    }
    total
}

/// What both pick up now, in rows a and b after this many steps. None: outside of the field.
fn here(field: &Field, step: usize, a: usize, b: usize) -> Option<i32> {
    let first = *field.get(a)?.get(step.checked_sub(a)?)?;
    let second = *field.get(b)?.get(step.checked_sub(b)?)?;
    Some(if a == b { first } else { first + second })
}

/// Both walk at once, and are now in rows a and b.
fn recursive(
    field: &Field,
    step: usize,
    a: usize,
    b: usize,
    known: &mut [Vec<Vec<Option<i32>>>],
) -> i32 {
    let Some(picked) = here(field, step, a, b) else {
        return NEVER;
    };
    if step == 2 * field.len() - 2 {
        return picked;
    }
    if let Some(answer) = known[step][a][b] {
        return answer;
    }
    let mut later = NEVER;
    for (x, y) in [(a, b), (a + 1, b), (a, b + 1), (a + 1, b + 1)] {
        later = later.max(recursive(field, step + 1, x, y, known));
    }
    known[step][a][b] = Some(picked + later);
    picked + later
}

fn iterative(field: &Field) -> i32 {
    let size = field.len();
    let mut after = vec![vec![0; size + 1]; size + 1]; // behind the last step
    for step in (0..2 * size - 1).rev() {
        let mut now = vec![vec![NEVER; size + 1]; size + 1];
        for a in 0..size {
            for b in 0..size {
                if let Some(picked) = here(field, step, a, b) {
                    let later = after[a][b].max(after[a + 1][b]);
                    now[a][b] = picked + later.max(after[a][b + 1]).max(after[a + 1][b + 1]);
                }
            }
        }
        after = now;
    }
    after[0][0]
}

fn main() {
    let both = |field: &Field| {
        let size = field.len();
        let known = &mut vec![vec![vec![None; size]; size]; 2 * size];
        assert_eq!(recursive(field, 0, 0, 0, known), iterative(field));
        iterative(field)
    };
    let field = vec![vec![0, 0, 0], vec![0, 2, 1], vec![1, 2, 0]];
    println!("one after the other: {}", one_after_the_other(&field));
    println!("both at once: {}", both(&field));
    let (mut x, mut worse) = (1i64, 0);
    for _ in 0..300 {
        let mut some = vec![vec![0; 5]; 5];
        for cell in some.iter_mut().flatten() {
            // home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647;
            *cell = ((x >> 8) % 3) as i32;
        }
        worse += (one_after_the_other(&some) < both(&some)) as i32;
    }
    println!("one after the other is worse in {worse} of 300 random fields");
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
)

const never = math.MinInt32

func square(size, value int) [][]int {
	s := make([][]int, size)
	for i := range s {
		s[i] = slices.Repeat([]int{value}, size)
	}
	return s
}

// oneAfterTheOther: the first one takes the best way, the second one the best way through what is left.
func oneAfterTheOther(field [][]int) (total int) {
	size := len(field)
	left := square(size, 0)
	for r := range field {
		copy(left[r], field[r])
	}
	for range 2 {
		best := square(size+1, 0)
		for r := size - 1; r >= 0; r-- {
			for c := size - 1; c >= 0; c-- {
				best[r][c] = left[r][c] + max(best[r+1][c], best[r][c+1])
			}
		}
		total += best[0][0]
		for r, c := 0, 0; r < size && c < size; {
			left[r][c] = 0
			if best[r+1][c] > best[r][c+1] || c == size-1 {
				r++
			} else {
				c++
			}
		}
	}
	return total
}

// here: what both pick up now, in rows a and b after this many steps. never: outside of the field.
func here(field [][]int, step, a, b int) int {
	size := len(field)
	if max(a, b) >= size || max(step-a, step-b) >= size || min(step-a, step-b) < 0 {
		return never
	}
	if a == b {
		return field[a][step-a]
	}
	return field[a][step-a] + field[b][step-b]
}

func recursive(field [][]int) int {
	known := map[[3]int]int{}
	var most func(step, a, b int) int // both walk at once, and are now in rows a and b
	most = func(step, a, b int) int {
		picked := here(field, step, a, b)
		if picked == never || step == 2*len(field)-2 {
			return picked
		}
		key := [3]int{step, a, b}
		if answer, ok := known[key]; ok {
			return answer
		}
		later := max(most(step+1, a, b), most(step+1, a+1, b), most(step+1, a, b+1), most(step+1, a+1, b+1))
		known[key] = picked + later
		return picked + later
	}
	return most(0, 0, 0)
}

func iterative(field [][]int) int {
	size := len(field)
	after := square(size+1, 0) // behind the last step
	for step := 2*size - 2; step >= 0; step-- {
		now := square(size+1, never)
		for a := range size {
			for b := range size {
				if picked := here(field, step, a, b); picked != never {
					now[a][b] = picked + max(after[a][b], after[a+1][b], after[a][b+1], after[a+1][b+1])
				}
			}
		}
		after = now
	}
	return after[0][0]
}

func main() {
	field := [][]int{{0, 0, 0}, {0, 2, 1}, {1, 2, 0}}
	fmt.Println("one after the other:", oneAfterTheOther(field))
	fmt.Println("both at once:", iterative(field))
	x, worse := 1, 0
	for range 300 {
		some := square(5, 0)
		for r := range 5 {
			for c := range 5 {
				// home-made random numbers, the same in all three languages
				x = x * 48271 % 2147483647
				some[r][c] = (x >> 8) % 3
			}
		}
		if recursive(some) != iterative(some) || recursive(field) != iterative(field) {
			panic("they disagree")
		}
		if oneAfterTheOther(some) < iterative(some) {
			worse++
		}
	}
	fmt.Println("one after the other is worse in", worse, "of 300 random fields")
}
```

{% endraw %}

</div>
</div>

```text
one after the other: 5
both at once: 6
one after the other is worse in 95 of 300 random fields
```

### The reading plan

Seven chapters take **7, 2, 5, 10, 8, 3 and 4 hours**. You want to read them in order, in 3 days, so that the *longest day* is as short as possible.

**First attempt.** 39 hours in 3 days are 13 a day. So stop as soon as it would be more than 13. That gives 7 2, then 5, then 10, then 8 3, then 4. Five days.

**Second attempt.** Decide: *where does the last day begin?* Then the last day has a length, and in front of it, there are fewer chapters and one day less. The note: how many chapters, and how many days. The longest day is the *larger* one of the last day and the worst before it. Of all these, take the *smallest*.

**And a surprise.** There is a completely different way. *Guess* the answer. Could 20 hours be enough? Fill each day until nothing more fits, and count the days. Yes. 14 hours? No. 15? Yes. And because everything above a "yes" is also a "yes", you can use a binary search. This needs no table at all, only a greedy check. Keep it in mind: "make the largest as small as possible" often calls for guessing and checking.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache
from math import inf


def recursive(hours: list[int], days: int) -> float:
    @cache
    def longest_day(n: int, d: int) -> float:  # the first n chapters in d days: how long is the worst day?
        if d == 0:
            return 0 if n == 0 else inf
        return min(max(longest_day(k, d - 1), sum(hours[k:n])) for k in range(n + 1))

    return longest_day(len(hours), days)


def iterative(hours: list[int], days: int) -> tuple[float, list[list[int]]]:
    n = len(hours)
    upto = [0]
    for h in hours:
        upto.append(upto[-1] + h)  # prefix sums: each stretch by one subtraction
    longest = [[inf] * (n + 1) for _ in range(days + 1)]
    start = [[0] * (n + 1) for _ in range(days + 1)]
    longest[0][0] = 0
    for d in range(1, days + 1):
        for m in range(n + 1):
            longest[d][m], start[d][m] = min(
                (max(longest[d - 1][k], upto[m] - upto[k]), k) for k in range(m + 1)
            )
    plan, end = [], n
    for d in range(days, 0, -1):
        plan.append(hours[start[d][end] : end])
        end = start[d][end]
    return longest[days][n], plan[::-1]


def by_guessing(hours: list[int], days: int) -> int:
    """Quite different: guess the length of a day, and check it greedily."""

    def days_needed(most: int) -> int:
        count, today = 1, 0
        for h in hours:
            if today + h > most:
                count, today = count + 1, 0
            today += h
        return count

    low, high = max(hours), sum(hours)
    while low < high:
        middle = (low + high) // 2
        if days_needed(middle) <= days:
            high = middle
        else:
            low = middle + 1
    return low


if __name__ == "__main__":
    hours = [7, 2, 5, 10, 8, 3, 4]
    worst, plan = iterative(hours, 3)
    assert worst == recursive(hours, 3) == by_guessing(hours, 3)
    print("longest day:", worst, "hours")
    print("plan:", " | ".join(" ".join(map(str, day)) for day in plan))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const NEVER: u32 = u32::MAX / 2;

/// The first n chapters in d days: how long is the worst day?
fn recursive(hours: &[u32], n: usize, d: usize, known: &mut [Vec<Option<u32>>]) -> u32 {
    if d == 0 {
        return if n == 0 { 0 } else { NEVER };
    }
    if let Some(answer) = known[d][n] {
        return answer;
    }
    let mut best = NEVER;
    for k in 0..=n {
        let today: u32 = hours[k..n].iter().sum();
        best = best.min(recursive(hours, k, d - 1, known).max(today));
    }
    known[d][n] = Some(best);
    best
}

fn iterative(hours: &[u32], days: usize) -> (u32, Vec<Vec<u32>>) {
    let n = hours.len();
    let mut upto = vec![0];
    for h in hours {
        upto.push(upto.last().unwrap() + h); // prefix sums: each stretch by one subtraction
    }
    let mut longest = vec![vec![NEVER; n + 1]; days + 1];
    let mut start = vec![vec![0; n + 1]; days + 1];
    longest[0][0] = 0;
    for d in 1..=days {
        for m in 0..=n {
            let ways = (0..=m).map(|k| (longest[d - 1][k].max(upto[m] - upto[k]), k));
            (longest[d][m], start[d][m]) = ways.min().unwrap();
        }
    }
    let (mut plan, mut end) = (vec![], n);
    for d in (1..=days).rev() {
        plan.push(hours[start[d][end]..end].to_vec());
        end = start[d][end];
    }
    plan.reverse();
    (longest[days][n], plan)
}

/// Quite different: guess the length of a day, and check it greedily.
fn by_guessing(hours: &[u32], days: usize) -> u32 {
    let days_needed = |most: u32| {
        let (mut count, mut today) = (1, 0);
        for h in hours {
            if today + h > most {
                (count, today) = (count + 1, 0);
            }
            today += h;
        }
        count
    };
    let (mut low, mut high) = (*hours.iter().max().unwrap(), hours.iter().sum());
    while low < high {
        let middle = (low + high) / 2;
        if days_needed(middle) <= days {
            high = middle;
        } else {
            low = middle + 1;
        }
    }
    low
}

fn main() {
    let hours = [7, 2, 5, 10, 8, 3, 4];
    let (worst, plan) = iterative(&hours, 3);
    assert_eq!(worst, recursive(&hours, 7, 3, &mut vec![vec![None; 8]; 4]));
    assert_eq!(worst, by_guessing(&hours, 3));
    println!("longest day: {worst} hours");
    let day = |day: &Vec<u32>| {
        day.iter()
            .map(|h| h.to_string())
            .collect::<Vec<_>>()
            .join(" ")
    };
    println!(
        "plan: {}",
        plan.iter().map(day).collect::<Vec<_>>().join(" | ")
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
	"slices"
	"strings"
)

const never = math.MaxInt32

func sum(hours []int) (total int) {
	for _, h := range hours {
		total += h
	}
	return total
}

func recursive(hours []int, days int) int {
	known := map[[2]int]int{}
	var longestDay func(n, d int) int // the first n chapters in d days: how long is the worst day?
	longestDay = func(n, d int) int {
		if d == 0 {
			if n == 0 {
				return 0
			}
			return never
		}
		if answer, ok := known[[2]int{n, d}]; ok {
			return answer
		}
		best := never
		for k := 0; k <= n; k++ {
			best = min(best, max(longestDay(k, d-1), sum(hours[k:n])))
		}
		known[[2]int{n, d}] = best
		return best
	}
	return longestDay(len(hours), days)
}

func iterative(hours []int, days int) (int, [][]int) {
	n := len(hours)
	upto := []int{0}
	for i, h := range hours {
		upto = append(upto, upto[i]+h) // prefix sums: each stretch by one subtraction
	}
	longest, start := make([][]int, days+1), make([][]int, days+1)
	for d := range longest {
		longest[d], start[d] = slices.Repeat([]int{never}, n+1), make([]int, n+1)
	}
	longest[0][0] = 0
	for d := 1; d <= days; d++ {
		for m := 0; m <= n; m++ {
			for k := 0; k <= m; k++ {
				if worst := max(longest[d-1][k], upto[m]-upto[k]); worst < longest[d][m] {
					longest[d][m], start[d][m] = worst, k
				}
			}
		}
	}
	var plan [][]int
	for d, end := days, n; d > 0; d-- {
		plan = append(plan, hours[start[d][end]:end])
		end = start[d][end]
	}
	slices.Reverse(plan)
	return longest[days][n], plan
}

// byGuessing is quite different: guess the length of a day, and check it greedily.
func byGuessing(hours []int, days int) int {
	daysNeeded := func(most int) int {
		count, today := 1, 0
		for _, h := range hours {
			if today+h > most {
				count, today = count+1, 0
			}
			today += h
		}
		return count
	}
	low, high := slices.Max(hours), sum(hours)
	for low < high {
		middle := (low + high) / 2
		if daysNeeded(middle) <= days {
			high = middle
		} else {
			low = middle + 1
		}
	}
	return low
}

func main() {
	hours := []int{7, 2, 5, 10, 8, 3, 4}
	worst, plan := iterative(hours, 3)
	if worst != recursive(hours, 3) || worst != byGuessing(hours, 3) {
		panic("they disagree")
	}
	fmt.Println("longest day:", worst, "hours")
	var days []string
	for _, day := range plan {
		days = append(days, strings.Trim(fmt.Sprint(day), "[]"))
	}
	fmt.Println("plan:", strings.Join(days, " | "))
}
```

</div>
</div>

```text
longest day: 15 hours
plan: 7 2 5 | 10 | 8 3 4
```

## How to recognise it

You know the families now. If you do not see at once which one it is, go through these questions in this order:

1. **Can I describe a solution as a row of decisions?** If not, stop. It is something else.
2. **How large is the input?** Look at the table above.
3. **What is left after one decision?** One rest: a line, a bag, a grid. Two rests: ranges, or a tree. A set: subsets.
4. **Who decides?** Me: the best one. All count: plus. Chance: the average. An enemy: minus.
5. **Is there one choice that is always safe?** Then you do not need a table. The next section, [Greedy Algorithms](/algorithms/greedy/), is about exactly that.

## Check yourself

<details class="check">
<summary>Your program counts ways, and it says 0 for every input. Where do you look first?</summary>
<p>At the stop. Nothing left is one complete way, so it has to return 1.</p>
</details>

<details class="check">
<summary>The text of a problem says “at most 16 cities”. What do you think of?</summary>
<p>Subsets. 2¹⁶ is 65,536, times 16 places to stand at, times 16 places to go to. That is no problem.</p>
</details>

<details class="check">
<summary>Your program and the judge agree on all examples with 3 things, and disagree on one with 7. What do you do?</summary>
<p>Go through all examples with 4 things, then with 5, and take the first one that fails. The smaller it is, the easier you see it. Very often, the note is missing something.</p>
</details>

<details class="check">
<summary>200,000 numbers, and your rule needs <code>n²</code> steps. What now?</summary>
<p>That would be 40 billion. First make it right for small inputs. Then ask what each field looks for: a sum, a smallest one, a best one of all earlier ones? That is the page Faster and Smaller. Or perhaps a greedy choice is safe.</p>
</details>

<details class="check">
<summary>In the reading plan, why do you need “larger” and “smaller” in the same rule?</summary>
<p>Within one plan, the longest day counts, so take the larger one. Among all plans, you want the best, so take the smallest of these.</p>
</details>

## Practice

**With half of the card.** Two problems to warm up. Somebody has begun the card, and you finish it. Then write the program.

*The garden path.* A path is 2 metres wide and 7 metres long. You have slabs of 1 × 2 metres, which you may lay across or along, and square ones of 2 × 2 metres. In how many ways can you pave the path? (A path and its mirror image count as two ways, if they look different.)

<div class="recipe" markdown="1">

| Recipe card | The garden path |
| --- | --- |
| Question | `ways(n)`: in how many ways can you pave a path of `n` metres |
| Choices | what lies at the end: one slab across, two slabs along, or a square one |
| Rule | **?** |
| Stop | no path left: 1. One metre: 1 |
| Order | short paths before long ones |
| Answer | `ways(7)`, and that is **?** |

</div>

*The training plan.* On each of five days, you train hard, you train lightly, or you rest. Hard training brings 7, 8, 3, 9 and 7 points, and light training brings 3, 2, 4, 3 and 3. But you may only train hard on the first day, or if you have rested the day before. How many points can you get? (21)

<div class="recipe" markdown="1">

| Recipe card | The training plan |
| --- | --- |
| Question | `best(d, rested)`: the most points from day `d` on. `rested` says whether you may train hard |
| Choices | **?** |
| Rule | **?** |
| Stop | **?** |
| Order | **?** |
| Answer | **?** |

</div>

<details class="check" markdown="1">
<summary>The missing lines</summary>

**The garden path.** (Why is there never *one* slab along at the end, with something else beside it? Beside it, there is only a strip of 1 metre, and nothing but a second slab along fits into it.) One slab across leaves `n - 1` metres. Two slabs along leave `n - 2` metres, and so does a square one. Two different choices have the same rest, so it counts twice: `ways(n - 1) + 2 * ways(n - 2)`. That gives 1, 1, 3, 5, 11, 21, 43 and **85**.

**The training plan.** Whoever trains today, hard or lightly, cannot train hard tomorrow. So you cannot simply take the best of each day, and `rested` has to be on the note.

| Recipe card | The training plan |
| --- | --- |
| Choices | rest, train lightly, or train hard if `rested` is true |
| Rule | the largest of `best(d + 1, True)`, `light[d] + best(d + 1, False)` and `hard[d] + best(d + 1, False)` |
| Stop | after the last day: 0 |
| Order | later days before earlier ones |
| Answer | `best(0, True)`, because on the first day, you may train hard |

The best plan is: hard, lightly, rest, hard, lightly. That is 7 + 2 + 9 + 3 = 21. If you have got 20, you have begun with `best(0, False)`, and so you were not allowed to train hard on the first day.

```python
from functools import cache
from itertools import product


def ways(n: int) -> int:  # the garden path
    row = [1, 1]
    while len(row) <= n:
        row.append(row[-1] + 2 * row[-2])
    return row[n]


def most_points(hard: list[int], light: list[int]) -> int:  # the training plan
    @cache
    def best(d: int, rested: bool) -> int:
        if d == len(hard):
            return 0
        choices = [best(d + 1, True), light[d] + best(d + 1, False)]
        if rested:
            choices.append(hard[d] + best(d + 1, False))
        return max(choices)

    return best(0, True)


def judge(hard: list[int], light: list[int]) -> int:  # every plan for all days
    most = 0
    for plan in product(("rest", "light", "hard"), repeat=len(hard)):
        points, rested = 0, True
        for i, day in enumerate(plan):
            if day == "hard" and not rested:
                break  # this plan is not allowed
            points += {"rest": 0, "light": light[i], "hard": hard[i]}[day]
            rested = day == "rest"
        else:
            most = max(most, points)
    return most


if __name__ == "__main__":
    print([ways(n) for n in range(8)])  # [1, 1, 3, 5, 11, 21, 43, 85]
    print(most_points([7, 8, 3, 9, 7], [3, 2, 4, 3, 3]))  # 21
    for row in product((1, 2, 3), repeat=6):
        hard, light = list(row[:3]), list(row[3:])
        assert most_points(hard, light) == judge(hard, light)
```

</details>

**With an empty page.** No labels, and no card. Use the method, all seven steps. For each one, write a judge. In the solutions, you find two of them, for numbers 1 and 6.

1. **Two rows.** Ten players stand in two rows of five: `9 3 5 7 3` behind `5 8 1 4 5`. The number is how good a player is. Go from left to right and choose at most one from each pair. Two that you choose one after the other must not stand side by side in the same row. How good can the team be? (29)
2. **Reads the same both ways.** How few letters do you have to delete from `character`? (4)
3. **Copy and paste.** There is one A on the screen. You have two keys. One copies everything that is there, the other one pastes what you have copied. How few times do you have to press a key to get exactly 9? (6)
4. **Two eggs.** Up to some floor of a house with 100 floors, an egg survives the fall. Above it, it breaks. You have two eggs. How few tries are enough in the worst case? (14)
5. **At the dance.** Each of four people stays alone, or dances with exactly one of the others. In how many ways? (10)
6. **Two pillars.** You have blocks with the heights 1, 2, 3 and 6. Build two pillars of the same height, as high as possible. You do not have to use all of them. (6)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> What did you do in the last pair? Three modes.</p>
<p><strong>2.</strong> What do both ends say to each other? You have seen the other half of this problem already.</p>
<p><strong>3.</strong> The note: how many are on the screen, and how many are in the clipboard.</p>
<p><strong>4.</strong> You choose the floor. Then the worse case counts: the egg breaks, or it survives. For 100 floors, that is fast enough. If the house had a billion floors, you would turn the question round: how many floors can I decide with <code>t</code> tries and <code>e</code> eggs?</p>
<p><strong>5.</strong> What does the last person do? Alone, or with one of the <code>n - 1</code> others.</p>
<p><strong>6.</strong> Two heights are a large note. Only their difference matters. What is the answer in the field then?</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
import random
from functools import cache
from itertools import product
from math import inf


def two_rows(top: list[int], bottom: list[int]) -> int:  # 1. columns; mode: what was taken here
    none = up = down = 0
    for a, b in zip(top, bottom):
        none, up, down = max(none, up, down), a + max(none, down), b + max(none, up)
    return max(none, up, down)


def judge_rows(top: list[int], bottom: list[int]) -> int:  # 1. the judge: try everything
    best = 0
    for rows in product("-tb", repeat=len(top)):  # in each pair: nobody, top or bottom
        if all(x != y or x == "-" for x, y in zip(rows, rows[1:])):
            players = zip(rows, top, bottom)
            best = max(best, sum({"-": 0, "t": a, "b": b}[row] for row, a, b in players))
    return best


def least_deletions(text: str) -> int:  # 2. a range: keep the longest mirror text
    @cache
    def drop(i: int, j: int) -> int:
        if i >= j:
            return 0
        return drop(i + 1, j - 1) if text[i] == text[j] else 1 + min(drop(i + 1, j), drop(i, j - 1))

    return drop(0, len(text) - 1)


def copy_and_paste(n: int) -> int:  # 3. state: (letters on the screen, letters in the clipboard)
    @cache
    def keys(shown: int, copied: int) -> float:
        if shown == n:
            return 0
        if shown > n:
            return inf
        paste = 1 + keys(shown + copied, copied) if copied else inf
        copy = 1 + keys(shown, shown) if copied != shown else inf
        return min(paste, copy)

    return int(keys(1, 0))


@cache
def eggs(count: int, floors: int) -> int:  # 4. I choose the floor k. Then the worse case counts
    if floors == 0 or count == 1:
        return floors  # with one egg, you have to go up floor by floor
    return 1 + min(max(eggs(count - 1, k - 1), eggs(count, floors - k)) for k in range(1, floors + 1))


def eggs_turned(count: int, floors: int) -> int:  # 4. for huge houses
    # decide[e]: how many floors can be decided with e eggs? One try more: all the floors below,
    # if it breaks, all the floors above, if it survives, and 1 for the floor where you stand.
    decide, tries = [0] * (count + 1), 0
    while decide[count] < floors:
        tries += 1
        for e in range(count, 0, -1):
            decide[e] += decide[e - 1] + 1
    return tries


def partners(n: int) -> int:  # 5. a sum: the last one is alone, or pairs up with one of the others
    alone, before = 1, 1
    for k in range(2, n + 1):
        alone, before = alone + (k - 1) * before, alone
    return alone


def two_pillars(blocks: list[int]) -> int:  # 6. state: the DIFFERENCE of the two heights
    best = {0: 0}  # difference -> height of the lower pillar
    for block in blocks:
        new = dict(best)
        for diff, low in best.items():
            new[diff + block] = max(new.get(diff + block, 0), low)
            other = abs(diff - block)
            new[other] = max(new.get(other, 0), low + min(diff, block))
        best = new
    return best[0]


def judge_pillars(blocks: list[int]) -> int:  # 6. the judge: each block left (1), right (-1) or away (0)
    best = 0
    for sides in product((-1, 0, 1), repeat=len(blocks)):
        if sum(side * block for side, block in zip(sides, blocks)) == 0:
            best = max(best, sum(block for side, block in zip(sides, blocks) if side == 1))
    return best


if __name__ == "__main__":
    print(two_rows([9, 3, 5, 7, 3], [5, 8, 1, 4, 5]), least_deletions("character"))  # 29 4
    print(copy_and_paste(9), eggs(2, 100), eggs_turned(2, 10**9))  # 6 14 44721
    print(partners(4), two_pillars([1, 2, 3, 6]))  # 10 6
    for _ in range(300):
        a, b = [[random.randint(1, 9) for _ in range(5)] for _ in range(2)]
        assert two_rows(a, b) == judge_rows(a, b) and two_pillars(a) == judge_pillars(a)
```

</details>

If you want more after that, [AtCoder's Educational DP Contest](https://atcoder.jp/contests/dp) has 26 problems, from A to Z, that cover nearly every family of this section. You can solve most of them now. Only a few near the end (W, Y and Z) need tools that are not on these pages.
