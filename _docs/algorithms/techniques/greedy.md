---
title: Greedy Algorithms
description: Take what looks best right now, and never change your mind. That is quick, simple, and often wrong. Learn which rule is the right one, how to prove it in three sentences, and how to find a counterexample in three minutes.
level: Intermediate
time: 45 min
prereqs:
  - /algorithms/lists/intervals/
  - /data-structures/trees/heaps/
next:
  - /algorithms/techniques/dynamic-programming/
  - /algorithms/graph/minimum-spanning-tree/
---

## The problem

There is one meeting room, and there are six requests:

```text
    8–17    9–12    11–13    12–15    14–16    15–18
```

As many meetings as possible shall take place. Which ones do you accept?

There are 64 selections, so you could try them all. With 60 requests, there would be a billion billion.

A person would do it differently: accept one, then the next one that still fits, and so on. That is quick. But **which one first**? The one that starts first? Then you take 8–17, and the room is taken for the whole day. The shortest one? That sounds sensible. Let us see.

## Building the idea

### Step 1: Take the best one, and stick to it

A greedy algorithm follows one rule. It takes the best one according to this rule, and never takes it back. No trying, no undoing, and no looking ahead. After sorting, a single pass is enough.

So everything depends on the rule.

### Step 2: Three rules that sound sensible

**Starts first.** 8–17 is taken, and nothing else fits. One meeting.

**Shortest first.** 11–13 and 14–16, two hours each. Then nothing fits any more. Two meetings.

**Ends first.** 9–12, then 12–15, then 15–18. Three meetings!

All three sound convincing. Two are wrong. **You cannot tell from how a rule sounds.**

### Step 3: Find the counterexample

Before you try to prove a rule, try to break it. Make it as hard as possible for it, with a tiny example:

- *Starts first*: one that begins early and never ends.
- *Shortest first*: a short one that overlaps with two long ones. It takes the place of both.

Two or three items are usually enough. If you find nothing in three minutes, the rule may be right. Even better: let the computer look for it. On this page, a program tries 1,000 random days.

### Step 4: Why "ends first" is right

The proof has a form that you can use again and again. It is called the **exchange argument**.

Suppose somebody comes along with a perfect plan. Look at the first meeting in it. Yours is the one that ends first of all. Theirs ends at the same time or **later**. So take their first meeting out of the plan, and put yours in. Does it fit? Yes: it is finished no later than theirs was, so nothing that comes afterwards is disturbed. The plan still has just as many meetings.

So there is a perfect plan that begins with *your* choice. For the rest of the day, the same argument applies again. In the end, the perfect plan has become yours.

In one sentence: **my choice leaves at least as much room as any other.** If you can say this about a rule, it is right.

### Step 5: When it goes wrong

Now each meeting pays rent for the room, and you want as much **money** as possible. "Ends first" does not look at the money at all. "Highest rent first" can take a meeting for 100 euros that blocks two for 70.

No rule works here. The exchange argument breaks down, since your choice may leave more room but bring less money. This is the border: on the other side of it, there is [dynamic programming](/algorithms/techniques/dynamic-programming/).

The most famous example is making change. With our coins, 1, 2, 5, 10, "the largest that fits" is always the best. With coins of 1, 3 and 4 cents, it gives 4 + 1 + 1 for 6 cents. But 3 + 3 is better. **Whether greed works depends on the numbers**, and not only on the kind of problem.

### Step 6: Wrong, but good

Sometimes the perfect answer is out of reach, because it would take years. Then a greedy rule can be useful even though it is wrong, if you know **how wrong it can be at most**. You will see an example below: sharing out work to machines, never more than a third longer than the best possible.

## What people get wrong

- **"It works on my five examples."** Then you have five examples. Look for a counterexample, or prove it.
- **"It is so simple, it has to be wrong."** Sometimes it is right. The shortest path, the cheapest network and the best code are all found greedily.
- **"If the first rule is wrong, the method is wrong."** Perhaps you sorted by the wrong thing.
- **"The best at each step gives the best in total."** That is exactly what has to be proved.

## Try it yourself

{% include viz.html type="greedy" %}

1. Choose **starts first**, then **is shortest**, then **ends first**. How many meetings does each one get?
2. Find a day on which "is shortest" is right.
3. Find three meetings for which "is shortest" is wrong. Two are not enough. Why?
4. Try to beat "ends first". You will not succeed. But try it, since it shows you the proof.

## Operations and their cost

| Problem | Rule | Time |
| --- | --- | --- |
| As many meetings as possible | Ends first | `O(n log n)`, for sorting |
| Shortest code for letters | Join the two rarest | `O(n log n)`, with a heap |
| [Cheapest network](/algorithms/graph/minimum-spanning-tree/) | Cheapest line that connects something new | `O(m log m)` |
| [Shortest path](/algorithms/graph/dijkstra/) | Nearest place that is not finished | `O(m log n)` |
| Share work between machines | Longest first, to whoever is free | `O(n log n)`, not perfect |

For comparison: trying every selection takes `2ⁿ` steps.

## Build it by hand

### Build 1: As many meetings as possible

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def most_meetings(meetings: list[Meeting]) -> list[Meeting]:
    """As many as possible, without overlaps."""
    chosen: list[Meeting] = []
    for start, end in sorted(meetings, key=lambda meeting: meeting[1]):  # ends first
        if not chosen or start >= chosen[-1][1]:
            chosen.append((start, end))
    return chosen
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// As many as possible, without overlaps.
fn most_meetings(meetings: &[Meeting]) -> Vec<Meeting> {
    let mut sorted = meetings.to_vec();
    sorted.sort_by_key(|&(_, end)| end); // ends first
    let mut chosen: Vec<Meeting> = Vec::new();
    for (start, end) in sorted {
        if chosen.last().is_none_or(|last| start >= last.1) {
            chosen.push((start, end));
        }
    }
    chosen
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// mostMeetings: as many as possible, without overlaps.
func mostMeetings(meetings []Meeting) (chosen []Meeting) {
	sorted := slices.SortedFunc(slices.Values(meetings), func(a, b Meeting) int {
		return cmp.Compare(a.end, b.end) // ends first
	})
	for _, m := range sorted {
		if n := len(chosen); n == 0 || m.start >= chosen[n-1].end {
			chosen = append(chosen, m)
		}
	}
	return chosen
}
```

</div>
</div>

Since they are sorted by their end, only the last chosen one can be in the way.

### Build 2: Any rule

To compare rules, we need a version that works with each of them. Now it has to compare with all chosen ones.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def by_rule(meetings: list[Meeting], rule) -> list[Meeting]:
    """Takes them in the order of the rule, whenever one still fits."""
    chosen: list[Meeting] = []
    for start, end in sorted(meetings, key=rule):
        if all(end <= s or e <= start for s, e in chosen):
            chosen.append((start, end))
    return sorted(chosen)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Takes them in the order of the rule, whenever one still fits.
fn by_rule(meetings: &[Meeting], rule: fn(&Meeting) -> (i64, i64)) -> Vec<Meeting> {
    let mut sorted = meetings.to_vec();
    sorted.sort_by_key(rule);
    let mut chosen: Vec<Meeting> = Vec::new();
    for (start, end) in sorted {
        if chosen.iter().all(|&(s, e)| end <= s || e <= start) {
            chosen.push((start, end));
        }
    }
    chosen.sort();
    chosen
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// byRule takes them in the order of the rule, whenever one still fits.
func byRule(meetings []Meeting, rule func(Meeting) [2]int) (chosen []Meeting) {
	byKey := func(key func(Meeting) [2]int) func(a, b Meeting) int {
		return func(a, b Meeting) int {
			x, y := key(a), key(b)
			return slices.Compare(x[:], y[:])
		}
	}
	for _, m := range slices.SortedStableFunc(slices.Values(meetings), byKey(rule)) {
		clash := func(c Meeting) bool { return m.start < c.end && c.start < m.end }
		if !slices.ContainsFunc(chosen, clash) {
			chosen = append(chosen, m)
		}
	}
	slices.SortFunc(chosen, byKey(func(m Meeting) [2]int { return [2]int{m.start, m.end} }))
	return chosen
}
```

</div>
</div>

### Build 3: The judge

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def best_of_all(meetings: list[Meeting]) -> int:
    """Tries every selection. Slow, but nobody can doubt it."""
    for size in range(len(meetings), 0, -1):
        for some in combinations(sorted(meetings), size):
            if all(a[1] <= b[0] for a, b in zip(some, some[1:])):
                return size
    return 0
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Tries every selection. Slow, but nobody can doubt it.
fn best_of_all(meetings: &[Meeting]) -> usize {
    let mut sorted = meetings.to_vec();
    sorted.sort();
    let selections = (0u32..1 << sorted.len()).map(|bits| {
        (0..sorted.len())
            .filter(|i| bits >> i & 1 == 1)
            .map(|i| sorted[i])
            .collect::<Vec<_>>()
    });
    let fits = |some: &Vec<Meeting>| some.windows(2).all(|pair| pair[0].1 <= pair[1].0);
    selections
        .filter(fits)
        .map(|some| some.len())
        .max()
        .unwrap_or(0)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// bestOfAll tries every selection. Slow, but nobody can doubt it.
func bestOfAll(meetings []Meeting) (best int) {
	sorted := slices.SortedFunc(slices.Values(meetings), func(a, b Meeting) int {
		return cmp.Or(cmp.Compare(a.start, b.start), cmp.Compare(a.end, b.end))
	})
	for bits := range 1 << len(sorted) {
		size, until := 0, 0
		for i, m := range sorted {
			if bits>>i&1 == 0 {
				continue
			}
			if m.start < until {
				size = -1
				break
			}
			size, until = size+1, m.end
		}
		best = max(best, size)
	}
	return best
}
```

</div>
</div>

It is slow and simple, and it tries everything. That is what makes it useful: nobody has to believe a proof as long as the judge agrees. **Write such a judge for every greedy algorithm.** It takes ten lines and has saved many people from embarrassment.

### Check it

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
meetings = [(8, 17), (9, 12), (11, 13), (12, 15), (14, 16), (15, 18)]
rules = {
    "ends first": lambda m: (m[1], m[0]),
    "starts first": lambda m: (m[0], m[1]),
    "shortest first": lambda m: (m[1] - m[0], m[0]),
}
for name, rule in rules.items():
    print(f"{name}:", *(f"{start}-{end}" for start, end in by_rule(meetings, rule)))

x, wrong = 1, dict.fromkeys(rules, 0)
for _ in range(1000):
    some = []
    for _ in range(8):
        x = x * 48271 % 2147483647
        some.append((x // 1024 % 20, x // 1024 % 20 + 1 + x % 7))
    best = best_of_all(some)
    assert len(most_meetings(some)) == best
    for name, rule in rules.items():
        wrong[name] += len(by_rule(some, rule)) < best
print("not the best, in 1000 random days:", *(f"{name} {n}," for name, n in wrong.items()))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let meetings = [(8, 17), (9, 12), (11, 13), (12, 15), (14, 16), (15, 18)];
let rules: [(&str, fn(&Meeting) -> (i64, i64)); 3] = [
    ("ends first", |m| (m.1, m.0)),
    ("starts first", |m| (m.0, m.1)),
    ("shortest first", |m| (m.1 - m.0, m.0)),
];
for (name, rule) in rules {
    let chosen = by_rule(&meetings, rule);
    let chosen: Vec<String> = chosen.iter().map(|(a, b)| format!("{a}-{b}")).collect();
    println!("{name}: {}", chosen.join(" "));
}

let (mut x, mut wrong) = (1i64, [0; 3]);
for _ in 0..1000 {
    let mut some = Vec::new();
    for _ in 0..8 {
        x = x * 48271 % 2147483647;
        some.push((x / 1024 % 20, x / 1024 % 20 + 1 + x % 7));
    }
    let best = best_of_all(&some);
    assert_eq!(most_meetings(&some).len(), best);
    for (count, (_, rule)) in wrong.iter_mut().zip(rules) {
        *count += (by_rule(&some, rule).len() < best) as i32;
    }
}
let wrong: Vec<String> = rules
    .iter()
    .zip(wrong)
    .map(|(r, n)| format!("{} {n},", r.0))
    .collect();
println!("not the best, in 1000 random days: {}", wrong.join(" "));
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
meetings := []Meeting{{8, 17}, {9, 12}, {11, 13}, {12, 15}, {14, 16}, {15, 18}}
names := []string{"ends first", "starts first", "shortest first"}
rules := []func(Meeting) [2]int{
	func(m Meeting) [2]int { return [2]int{m.end, m.start} },
	func(m Meeting) [2]int { return [2]int{m.start, m.end} },
	func(m Meeting) [2]int { return [2]int{m.end - m.start, m.start} },
}
for i, rule := range rules {
	fmt.Print(names[i], ":")
	for _, m := range byRule(meetings, rule) {
		fmt.Printf(" %d-%d", m.start, m.end)
	}
	fmt.Println()
}

x, wrong := 1, make([]int, len(rules))
for range 1000 {
	var some []Meeting
	for range 8 {
		x = x * 48271 % 2147483647
		some = append(some, Meeting{x / 1024 % 20, x/1024%20 + 1 + x%7})
	}
	best := bestOfAll(some)
	if len(mostMeetings(some)) != best {
		panic("wrong")
	}
	for i, rule := range rules {
		if len(byRule(some, rule)) < best {
			wrong[i]++
		}
	}
}
var out []string
for i, name := range names {
	out = append(out, fmt.Sprintf("%s %d,", name, wrong[i]))
}
fmt.Println("not the best, in 1000 random days:", strings.Join(out, " "))
```

</div>
</div>
{% endraw %}

```text
ends first: 9-12 12-15 15-18
starts first: 8-17
shortest first: 11-13 14-16
not the best, in 1000 random days: ends first 0, starts first 205, shortest first 30,
```

Look at "shortest first": it is wrong on only 30 of 1,000 days. If you had tested it with ten examples, you would probably have believed it.

**Break it on purpose.**

**Break 1: `>` in place of `>=`.** Then a meeting may not begin exactly when the last one ends.

```text
AssertionError
```

In our example, only two meetings would be left: 9–12 and 14–16.

**Break 2: largest coin first, with 1, 3 and 4.** Write it down in five lines and try 6. Then try all amounts up to 100, and compare with the table from the page about [dynamic programming](/algorithms/techniques/dynamic-programming/). It is wrong for 24 of 101 amounts.

**Break 3: count money and not meetings.** Give each meeting a price, and let the judge add up the prices. No rule survives: not the end, not the price, and not the price per hour.

## Implementation

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import combinations

Meeting = tuple[int, int]  # from, and up to but without


def most_meetings(meetings: list[Meeting]) -> list[Meeting]:
    """As many as possible, without overlaps."""
    chosen: list[Meeting] = []
    for start, end in sorted(meetings, key=lambda meeting: meeting[1]):  # ends first
        if not chosen or start >= chosen[-1][1]:
            chosen.append((start, end))
    return chosen


def by_rule(meetings: list[Meeting], rule) -> list[Meeting]:
    """Takes them in the order of the rule, whenever one still fits."""
    chosen: list[Meeting] = []
    for start, end in sorted(meetings, key=rule):
        if all(end <= s or e <= start for s, e in chosen):
            chosen.append((start, end))
    return sorted(chosen)


def best_of_all(meetings: list[Meeting]) -> int:
    """Tries every selection. Slow, but nobody can doubt it."""
    for size in range(len(meetings), 0, -1):
        for some in combinations(sorted(meetings), size):
            if all(a[1] <= b[0] for a, b in zip(some, some[1:])):
                return size
    return 0


if __name__ == "__main__":
    meetings = [(8, 17), (9, 12), (11, 13), (12, 15), (14, 16), (15, 18)]
    rules = {
        "ends first": lambda m: (m[1], m[0]),
        "starts first": lambda m: (m[0], m[1]),
        "shortest first": lambda m: (m[1] - m[0], m[0]),
    }
    for name, rule in rules.items():
        print(f"{name}:", *(f"{start}-{end}" for start, end in by_rule(meetings, rule)))

    x, wrong = 1, dict.fromkeys(rules, 0)
    for _ in range(1000):
        some = []
        for _ in range(8):
            x = x * 48271 % 2147483647
            some.append((x // 1024 % 20, x // 1024 % 20 + 1 + x % 7))
        best = best_of_all(some)
        assert len(most_meetings(some)) == best
        for name, rule in rules.items():
            wrong[name] += len(by_rule(some, rule)) < best
    print("not the best, in 1000 random days:", *(f"{name} {n}," for name, n in wrong.items()))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Meeting = (i64, i64); // from, and up to but without

/// As many as possible, without overlaps.
fn most_meetings(meetings: &[Meeting]) -> Vec<Meeting> {
    let mut sorted = meetings.to_vec();
    sorted.sort_by_key(|&(_, end)| end); // ends first
    let mut chosen: Vec<Meeting> = Vec::new();
    for (start, end) in sorted {
        if chosen.last().is_none_or(|last| start >= last.1) {
            chosen.push((start, end));
        }
    }
    chosen
}

/// Takes them in the order of the rule, whenever one still fits.
fn by_rule(meetings: &[Meeting], rule: fn(&Meeting) -> (i64, i64)) -> Vec<Meeting> {
    let mut sorted = meetings.to_vec();
    sorted.sort_by_key(rule);
    let mut chosen: Vec<Meeting> = Vec::new();
    for (start, end) in sorted {
        if chosen.iter().all(|&(s, e)| end <= s || e <= start) {
            chosen.push((start, end));
        }
    }
    chosen.sort();
    chosen
}

/// Tries every selection. Slow, but nobody can doubt it.
fn best_of_all(meetings: &[Meeting]) -> usize {
    let mut sorted = meetings.to_vec();
    sorted.sort();
    let selections = (0u32..1 << sorted.len()).map(|bits| {
        (0..sorted.len())
            .filter(|i| bits >> i & 1 == 1)
            .map(|i| sorted[i])
            .collect::<Vec<_>>()
    });
    let fits = |some: &Vec<Meeting>| some.windows(2).all(|pair| pair[0].1 <= pair[1].0);
    selections
        .filter(fits)
        .map(|some| some.len())
        .max()
        .unwrap_or(0)
}

fn main() {
    let meetings = [(8, 17), (9, 12), (11, 13), (12, 15), (14, 16), (15, 18)];
    let rules: [(&str, fn(&Meeting) -> (i64, i64)); 3] = [
        ("ends first", |m| (m.1, m.0)),
        ("starts first", |m| (m.0, m.1)),
        ("shortest first", |m| (m.1 - m.0, m.0)),
    ];
    for (name, rule) in rules {
        let chosen = by_rule(&meetings, rule);
        let chosen: Vec<String> = chosen.iter().map(|(a, b)| format!("{a}-{b}")).collect();
        println!("{name}: {}", chosen.join(" "));
    }

    let (mut x, mut wrong) = (1i64, [0; 3]);
    for _ in 0..1000 {
        let mut some = Vec::new();
        for _ in 0..8 {
            x = x * 48271 % 2147483647;
            some.push((x / 1024 % 20, x / 1024 % 20 + 1 + x % 7));
        }
        let best = best_of_all(&some);
        assert_eq!(most_meetings(&some).len(), best);
        for (count, (_, rule)) in wrong.iter_mut().zip(rules) {
            *count += (by_rule(&some, rule).len() < best) as i32;
        }
    }
    let wrong: Vec<String> = rules
        .iter()
        .zip(wrong)
        .map(|(r, n)| format!("{} {n},", r.0))
        .collect();
    println!("not the best, in 1000 random days: {}", wrong.join(" "));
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

// Meeting goes from start up to, but without, end.
type Meeting struct{ start, end int }

// mostMeetings: as many as possible, without overlaps.
func mostMeetings(meetings []Meeting) (chosen []Meeting) {
	sorted := slices.SortedFunc(slices.Values(meetings), func(a, b Meeting) int {
		return cmp.Compare(a.end, b.end) // ends first
	})
	for _, m := range sorted {
		if n := len(chosen); n == 0 || m.start >= chosen[n-1].end {
			chosen = append(chosen, m)
		}
	}
	return chosen
}


// byRule takes them in the order of the rule, whenever one still fits.
func byRule(meetings []Meeting, rule func(Meeting) [2]int) (chosen []Meeting) {
	byKey := func(key func(Meeting) [2]int) func(a, b Meeting) int {
		return func(a, b Meeting) int {
			x, y := key(a), key(b)
			return slices.Compare(x[:], y[:])
		}
	}
	for _, m := range slices.SortedStableFunc(slices.Values(meetings), byKey(rule)) {
		clash := func(c Meeting) bool { return m.start < c.end && c.start < m.end }
		if !slices.ContainsFunc(chosen, clash) {
			chosen = append(chosen, m)
		}
	}
	slices.SortFunc(chosen, byKey(func(m Meeting) [2]int { return [2]int{m.start, m.end} }))
	return chosen
}


// bestOfAll tries every selection. Slow, but nobody can doubt it.
func bestOfAll(meetings []Meeting) (best int) {
	sorted := slices.SortedFunc(slices.Values(meetings), func(a, b Meeting) int {
		return cmp.Or(cmp.Compare(a.start, b.start), cmp.Compare(a.end, b.end))
	})
	for bits := range 1 << len(sorted) {
		size, until := 0, 0
		for i, m := range sorted {
			if bits>>i&1 == 0 {
				continue
			}
			if m.start < until {
				size = -1
				break
			}
			size, until = size+1, m.end
		}
		best = max(best, size)
	}
	return best
}


func main() {
	meetings := []Meeting{{8, 17}, {9, 12}, {11, 13}, {12, 15}, {14, 16}, {15, 18}}
	names := []string{"ends first", "starts first", "shortest first"}
	rules := []func(Meeting) [2]int{
		func(m Meeting) [2]int { return [2]int{m.end, m.start} },
		func(m Meeting) [2]int { return [2]int{m.start, m.end} },
		func(m Meeting) [2]int { return [2]int{m.end - m.start, m.start} },
	}
	for i, rule := range rules {
		fmt.Print(names[i], ":")
		for _, m := range byRule(meetings, rule) {
			fmt.Printf(" %d-%d", m.start, m.end)
		}
		fmt.Println()
	}

	x, wrong := 1, make([]int, len(rules))
	for range 1000 {
		var some []Meeting
		for range 8 {
			x = x * 48271 % 2147483647
			some = append(some, Meeting{x / 1024 % 20, x/1024%20 + 1 + x%7})
		}
		best := bestOfAll(some)
		if len(mostMeetings(some)) != best {
			panic("wrong")
		}
		for i, rule := range rules {
			if len(byRule(some, rule)) < best {
				wrong[i]++
			}
		}
	}
	var out []string
	for i, name := range names {
		out = append(out, fmt.Sprintf("%s %d,", name, wrong[i]))
	}
	fmt.Println("not the best, in 1000 random days:", strings.Join(out, " "))
}
```

</div>
</div>
{% endraw %}

## In your standard library

Greedy algorithms consist mostly of sorting and heaps, and you have both:

| | Sort by a key | Always take the smallest |
| --- | --- | --- |
| Python | `sorted(items, key=…)` | `heapq` |
| Rust | `sort_by_key` | `BinaryHeap` with `Reverse` |
| Go | `slices.SortFunc` | `container/heap` |

## Put it to work

### Fewer bits for frequent letters

*A text consists of only a few letters, and some of them occur very often. How do you store it in as few bits as possible?*

Give short codes to frequent letters and long ones to rare ones. But the codes must not be mixed up: if `a` is `0`, then no other code may begin with `0`. That can be drawn as a tree, with the letters at the ends.

In 1951, David Huffman was a student and had the choice between an exam and this problem. He found the solution: **look for the two rarest letters and join them** into one. From now on, treat them as one letter that is as frequent as both together. Repeat.

Why is that right? The two rarest letters should have the longest codes. If somebody has a better tree in which they are not at the very bottom, exchange them with those that are. It cannot get worse. There it is again, the exchange argument.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq
from collections import Counter


def codes_for(text: str) -> dict[str, str]:
    """Frequent letters get short codes. No code is the beginning of another one."""
    heap = [(count, i, letter) for i, (letter, count) in enumerate(sorted(Counter(text).items()))]
    heapq.heapify(heap)
    number = len(heap)  # so that equal counts never have to compare the trees
    while len(heap) > 1:
        rare, _, left = heapq.heappop(heap)  # always join the two rarest
        next_rare, _, right = heapq.heappop(heap)
        heapq.heappush(heap, (rare + next_rare, number, (left, right)))
        number += 1

    codes: dict[str, str] = {}

    def walk(tree, code: str) -> None:
        if isinstance(tree, str):
            codes[tree] = code or "0"
        else:
            walk(tree[0], code + "0")
            walk(tree[1], code + "1")

    walk(heap[0][2], "")
    return codes


def decode(bits: str, codes: dict[str, str]) -> str:
    letter_of = {code: letter for letter, code in codes.items()}
    out, current = "", ""
    for bit in bits:
        current += bit
        if current in letter_of:  # can only be this one: no other code begins like that
            out, current = out + letter_of[current], ""
    return out


if __name__ == "__main__":
    text = "abracadabra"
    codes = codes_for(text)
    for letter, code in sorted(codes.items()):
        print(f"{letter} occurs {text.count(letter)} times: {code}")
    bits = "".join(codes[letter] for letter in text)
    print(f"{len(bits)} bits: {bits}")
    print(f"3 bits for each letter would be {3 * len(text)}")
    assert decode(bits, codes) == text
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::{BTreeMap, BinaryHeap};

enum Tree {
    Letter(char),
    Both(Box<Tree>, Box<Tree>),
}

fn walk(tree: &Tree, code: String, codes: &mut BTreeMap<char, String>) {
    match tree {
        Tree::Letter(c) => {
            codes.insert(
                *c,
                if code.is_empty() {
                    "0".to_string()
                } else {
                    code
                },
            );
        }
        Tree::Both(left, right) => {
            walk(left, format!("{code}0"), codes);
            walk(right, format!("{code}1"), codes);
        }
    }
}

/// Frequent letters get short codes. No code is the beginning of another one.
fn codes_for(text: &str) -> BTreeMap<char, String> {
    let mut counts = BTreeMap::new();
    for c in text.chars() {
        *counts.entry(c).or_insert(0) += 1;
    }
    let mut trees: Vec<Option<Tree>> = Vec::new(); // the heap only knows their numbers
    let mut heap = BinaryHeap::new();
    for (c, count) in counts {
        heap.push(Reverse((count, trees.len())));
        trees.push(Some(Tree::Letter(c)));
    }
    let mut codes = BTreeMap::new();
    while let Some(Reverse((rare, left))) = heap.pop() {
        let Some(Reverse((next_rare, right))) = heap.pop() else {
            walk(&trees[left].take().unwrap(), String::new(), &mut codes);
            break;
        };
        heap.push(Reverse((rare + next_rare, trees.len()))); // always join the two rarest
        let both = Tree::Both(
            trees[left].take().unwrap().into(),
            trees[right].take().unwrap().into(),
        );
        trees.push(Some(both));
    }
    codes
}

fn decode(bits: &str, codes: &BTreeMap<char, String>) -> String {
    let (mut out, mut from) = (String::new(), 0);
    for to in 1..=bits.len() {
        // can only be this one: no other code begins like that
        if let Some((letter, _)) = codes.iter().find(|(_, code)| **code == bits[from..to]) {
            out.push(*letter);
            from = to;
        }
    }
    out
}

fn main() {
    let text = "abracadabra";
    let codes = codes_for(text);
    for (letter, code) in &codes {
        println!(
            "{letter} occurs {} times: {code}",
            text.matches(*letter).count()
        );
    }
    let bits: String = text.chars().map(|letter| codes[&letter].as_str()).collect();
    println!("{} bits: {bits}", bits.len());
    println!("3 bits for each letter would be {}", 3 * text.len());
    assert_eq!(decode(&bits, &codes), text);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"cmp"
	"container/heap"
	"fmt"
	"maps"
	"slices"
	"strings"
)

type Tree struct {
	count, number int
	letter        rune
	left, right   *Tree
}

// Rarest is a heap with the rarest tree on top.
type Rarest []*Tree

func (h Rarest) Len() int { return len(h) }
func (h Rarest) Less(i, j int) bool {
	return cmp.Or(cmp.Compare(h[i].count, h[j].count), cmp.Compare(h[i].number, h[j].number)) < 0
}
func (h Rarest) Swap(i, j int) { h[i], h[j] = h[j], h[i] }
func (h *Rarest) Push(x any)   { *h = append(*h, x.(*Tree)) }
func (h *Rarest) Pop() any {
	last := (*h)[len(*h)-1]
	*h = (*h)[:len(*h)-1]
	return last
}

// codesFor: frequent letters get short codes. No code is the beginning of another one.
func codesFor(text string) map[rune]string {
	counts := map[rune]int{}
	for _, c := range text {
		counts[c]++
	}
	var rarest Rarest
	for i, c := range slices.Sorted(maps.Keys(counts)) {
		rarest = append(rarest, &Tree{count: counts[c], number: i, letter: c})
	}
	heap.Init(&rarest)
	for number := len(rarest); len(rarest) > 1; number++ {
		left, right := heap.Pop(&rarest).(*Tree), heap.Pop(&rarest).(*Tree)
		both := &Tree{count: left.count + right.count, number: number, left: left, right: right}
		heap.Push(&rarest, both) // always join the two rarest
	}
	codes := map[rune]string{}
	var walk func(tree *Tree, code string)
	walk = func(tree *Tree, code string) {
		if tree.left == nil {
			codes[tree.letter] = cmp.Or(code, "0")
			return
		}
		walk(tree.left, code+"0")
		walk(tree.right, code+"1")
	}
	walk(rarest[0], "")
	return codes
}

func decode(bits string, codes map[rune]string) string {
	letterOf := map[string]rune{}
	for letter, code := range codes {
		letterOf[code] = letter
	}
	var out strings.Builder
	from := 0
	for to := 1; to <= len(bits); to++ {
		if letter, ok := letterOf[bits[from:to]]; ok { // no other code begins like that
			out.WriteRune(letter)
			from = to
		}
	}
	return out.String()
}

func main() {
	text := "abracadabra"
	codes := codesFor(text)
	for _, letter := range slices.Sorted(maps.Keys(codes)) {
		count := strings.Count(text, string(letter))
		fmt.Printf("%c occurs %d times: %s\n", letter, count, codes[letter])
	}
	var bits strings.Builder
	for _, letter := range text {
		bits.WriteString(codes[letter])
	}
	fmt.Printf("%d bits: %s\n", bits.Len(), bits.String())
	fmt.Println("3 bits for each letter would be", 3*len(text))
	if decode(bits.String(), codes) != text {
		panic("wrong")
	}
}
```

</div>
</div>

```text
a occurs 5 times: 0
b occurs 2 times: 110
c occurs 1 times: 100
d occurs 1 times: 101
r occurs 2 times: 111
23 bits: 01101110100010101101110
3 bits for each letter would be 33
```

23 bits, and not 33. No code for single letters can be better. `gzip`, PNG, JPEG and MP3 all use it as their last step.

Python's `Counter` and `heapq` do most of the work. The number next to each count is there for equal counts: otherwise, Python would try to compare the trees.

### Share out the work

*Several machines, and a list of jobs of different lengths. When is everything finished at the earliest?*

Finding the perfect answer is hopelessly slow for many jobs. The simple rule: give each job to the machine that is free first. And a good idea: take the **longest jobs first**. The short ones fill the gaps at the end.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq


def share_out(jobs: list[int], machines: int) -> int:
    """Each job goes to the machine that is free first. When is everything done?"""
    busy_until = [0] * machines
    for job in jobs:
        heapq.heappush(busy_until, heapq.heappop(busy_until) + job)
    return max(busy_until)


def best_possible(jobs: list[int], machines: int) -> int:
    """Tries every distribution. Only for a few jobs."""
    best = sum(jobs)

    def decide(i: int, load: list[int]) -> None:
        nonlocal best
        if max(load) >= best:
            return  # cannot get better any more
        if i == len(jobs):
            best = max(load)
            return
        for m in range(machines):
            load[m] += jobs[i]
            decide(i + 1, load)
            load[m] -= jobs[i]

    decide(0, [0] * machines)
    return best


if __name__ == "__main__":
    jobs = [2, 3, 2, 3, 2]
    print("in this order: done after", share_out(jobs, 2))
    print("longest first: done after", share_out(sorted(jobs, reverse=True), 2))
    print("best possible: done after", best_possible(jobs, 2))

    for longest_first in (False, True):
        x, best_days, worst = 1, 0, 0.0
        for _ in range(500):
            jobs = [(x := x * 48271 % 2147483647) % 30 + 1 for _ in range(8)]
            order = sorted(jobs, reverse=True) if longest_first else jobs
            found, best = share_out(order, 3), best_possible(jobs, 3)
            best_days += found == best
            worst = max(worst, found / best)
        name = "longest first" if longest_first else "as they come"
        print(f"500 random days, {name}: {best_days} times the best, at worst {worst:.2f} times as long")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::BinaryHeap;

/// Each job goes to the machine that is free first. When is everything done?
fn share_out(jobs: &[u64], machines: usize) -> u64 {
    let mut busy_until = BinaryHeap::from(vec![Reverse(0); machines]);
    for job in jobs {
        let Reverse(time) = busy_until.pop().unwrap();
        busy_until.push(Reverse(time + job));
    }
    busy_until
        .into_iter()
        .map(|Reverse(time)| time)
        .max()
        .unwrap()
}

/// Tries every distribution. Only for a few jobs.
fn best_possible(jobs: &[u64], load: &mut [u64], best: &mut u64) {
    let longest = *load.iter().max().unwrap();
    if longest >= *best {
        return; // cannot get better any more
    }
    let Some((job, rest)) = jobs.split_first() else {
        *best = longest;
        return;
    };
    for m in 0..load.len() {
        load[m] += job;
        best_possible(rest, load, best);
        load[m] -= job;
    }
}

fn main() {
    let mut jobs = vec![2, 3, 2, 3, 2];
    println!("in this order: done after {}", share_out(&jobs, 2));
    jobs.sort_by(|a, b| b.cmp(a));
    println!("longest first: done after {}", share_out(&jobs, 2));
    let mut best = jobs.iter().sum();
    best_possible(&jobs, &mut [0; 2], &mut best);
    println!("best possible: done after {best}");

    for (name, longest_first) in [("as they come", false), ("longest first", true)] {
        let (mut x, mut best_days, mut worst) = (1u64, 0, 0f64);
        for _ in 0..500 {
            let mut next = || {
                x = x * 48271 % 2147483647;
                x % 30 + 1
            };
            let mut jobs: Vec<u64> = (0..8).map(|_| next()).collect();
            if longest_first {
                jobs.sort_by(|a, b| b.cmp(a));
            }
            let (found, mut best) = (share_out(&jobs, 3), jobs.iter().sum());
            best_possible(&jobs, &mut [0; 3], &mut best);
            best_days += (found == best) as u32;
            worst = worst.max(found as f64 / best as f64);
        }
        println!("500 random days, {name}: {best_days} times the best, at worst {worst:.2} times as long");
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
)

// shareOut: each job goes to the machine that is free first. When is everything done?
// With thousands of machines, keep them in a heap.
func shareOut(jobs []int, machines int) int {
	busyUntil := make([]int, machines)
	for _, job := range jobs {
		first := slices.Index(busyUntil, slices.Min(busyUntil))
		busyUntil[first] += job
	}
	return slices.Max(busyUntil)
}

// bestPossible tries every distribution. Only for a few jobs.
func bestPossible(jobs []int, machines int) int {
	best, load := 1<<62, make([]int, machines)
	var decide func(i int)
	decide = func(i int) {
		if slices.Max(load) >= best {
			return // cannot get better any more
		}
		if i == len(jobs) {
			best = slices.Max(load)
			return
		}
		for m := range load {
			load[m] += jobs[i]
			decide(i + 1)
			load[m] -= jobs[i]
		}
	}
	decide(0)
	return best
}

func main() {
	longestFirst := func(jobs []int) []int {
		sorted := slices.Sorted(slices.Values(jobs))
		slices.Reverse(sorted)
		return sorted
	}
	jobs := []int{2, 3, 2, 3, 2}
	fmt.Println("in this order: done after", shareOut(jobs, 2))
	fmt.Println("longest first: done after", shareOut(longestFirst(jobs), 2))
	fmt.Println("best possible: done after", bestPossible(jobs, 2))

	for _, name := range []string{"as they come", "longest first"} {
		x, bestDays, worst := 1, 0, 0.0
		for range 500 {
			jobs := make([]int, 8)
			for i := range jobs {
				x = x * 48271 % 2147483647
				jobs[i] = x%30 + 1
			}
			best := bestPossible(jobs, 3)
			if name == "longest first" {
				jobs = longestFirst(jobs)
			}
			found := shareOut(jobs, 3)
			if found == best {
				bestDays++
			}
			worst = max(worst, float64(found)/float64(best))
		}
		fmt.Printf("500 random days, %s: %d times the best, at worst %.2f times as long\n", name, bestDays, worst)
	}
}
```

</div>
</div>

```text
in this order: done after 6
longest first: done after 7
best possible: done after 6
500 random days, as they come: 33 times the best, at worst 1.59 times as long
500 random days, longest first: 226 times the best, at worst 1.15 times as long
```

The first lines are honest. For this example, "longest first" gives 7, and the best is 6. It is wrong!

But look at the 500 random days. In whatever order they come, the result is up to 59 % longer than the best possible. Longest first, it is never more than 15 % longer. This is a proven limit: with this rule, it can **never** be more than a third longer than the best. For most purposes, that is good enough, and it takes a millisecond.

## Where it is used

- **Compression**: Huffman codes, almost everywhere.
- **Networks**: shortest paths, and the cheapest set of cables.
- **Operating systems** give the processor to whoever has had the least of it so far.
- **Clusters.** Kubernetes puts each new program on the machine that fits best at this moment, and does not move it afterwards.
- **Caches** throw out what has not been used for the longest time.
- **Machine learning.** Decision trees always choose the question that helps most right now.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- You can prove with an exchange that your choice does no harm.
- Decisions have to be made at once, without knowing the future.
- Nearly perfect is good enough, and you know the limit.
- As a first version, to compare others with.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- A choice that is good now can spoil something later. [Dynamic programming](/algorithms/techniques/dynamic-programming/).
- You found a counterexample. Then no optimism helps.
- Many rules that contradict each other. [Backtracking](/algorithms/techniques/backtracking/), or a solver.

</div>
</div>

## Drawbacks

- **It is wrong without telling you.** No error message, only a result that could have been better.
- **Small changes to the problem break it.** From "as many as possible" to "as much money as possible" is one word.
- **The proof is the hard part**, and not the program.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Meetings with prices | [Dynamic programming](/algorithms/techniques/dp-patterns/) | Compares "with" and "without" for each one. |
| Change with any coins | [Dynamic programming](/algorithms/techniques/dynamic-programming/) | Always right. |
| Few items, many rules | [Backtracking](/algorithms/techniques/backtracking/) | Can take back decisions. |
| Hard and large | Greedy first, then improve by small exchanges | Known as local search. |

## Check yourself

<details class="check">
<summary>Why is "ends first" better than "starts first"?</summary>
<p>What counts is how much of the day is left afterwards. That depends on the end, and not on the start.</p>
</details>

<details class="check">
<summary>What are the steps of an exchange argument?</summary>
<p>Take any perfect solution. Exchange its first choice for yours. Show that it still fits and is just as good. Repeat this for the rest.</p>
</details>

<details class="check">
<summary>Coins of 1, 5 and 8. Find an amount for which "largest first" is wrong.</summary>
<p>10: that gives 8 + 1 + 1, but 5 + 5 is better.</p>
</details>

<details class="check">
<summary>In a Huffman tree, can the most frequent letter have a longer code than a rarer one?</summary>
<p>No. If you exchanged them, the text would be shorter. (With equal counts, it does not matter.)</p>
</details>

<details class="check">
<summary>A rule was right in 970 of 1,000 random tests. What do you know?</summary>
<p>That it is wrong. One counterexample is enough. It may still be useful, but you should say so.</p>
</details>

## Practice

1. **Petrol stations.** You can drive 400 km on one tank. The stations are at 150, 300, 420, 700, 900. How few stops do you need for 1,100 km?
2. **Biscuits for children.** Each child wants a biscuit of a certain size, at least. How many can you make happy?
3. **As few cancellations as possible**, so that no two meetings overlap.
4. **Can you get to the end?** Each number in a list says how far you may jump from there at most.
5. **The largest number.** Put the numbers 3, 30, 34, 5, 9 together so that the result is as large as possible.
6. **Deadlines.** Each job takes one day and has a deadline and a price. Which ones do you take?

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Drive as far as you can, and stop at the last possible station. Then exchange: any other plan has stopped earlier.</p>
<p><strong>2.</strong> Sort both. Give the smallest biscuit that is enough to the child that wants the least.</p>
<p><strong>3.</strong> The number of all, minus as many as possible.</p>
<p><strong>4.</strong> Remember the furthest place that you can reach so far.</p>
<p><strong>5.</strong> Compare <code>a + b</code> with <code>b + a</code> as text. 3 comes before 30, since 330 is more than 303.</p>
<p><strong>6.</strong> By deadline. If there are more jobs than days, throw out the one with the lowest price: a heap.</p>
</details>
