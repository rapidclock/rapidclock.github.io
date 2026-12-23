---
title: Intervals
description: Meetings, bookings, opening hours, ranges of addresses. Sort them by their start, and questions about overlaps take one pass. Or forget the intervals and look only at their ends.
level: Intermediate
time: 35 min
prereqs:
  - /algorithms/searching/merge-sort/
  - /algorithms/lists/two-pointers/
next:
  - /algorithms/greedy/from-zero/
  - /data-structures/trees/avl-tree/
---

## The problem

Six meetings are planned for today:

```text
    9–11    13–15    10–12    14–17    8–9    13–14
```

When is anybody in a meeting at all? How many rooms are needed? Is there half an hour in which everyone is free?

All these questions are about **overlaps**. Comparing each one with each other one is possible. But that does not even give the answer. If the first overlaps with the second, and the second with the third, all three belong together, although the first and the third never touch.

There are two ideas for this, and together they solve nearly every problem with intervals.

## Building the idea

### Step 1: Say what the ends mean

Do 8–9 and 9–11 overlap? If the first ends at 9 and the second begins at 9, one room is enough for both.

The simplest convention: an interval goes **from its start up to, but without, its end**. 8–9 are the minutes from 8:00 to 8:59. Then its length is `end − start`, and neighbours touch without overlapping. Whenever you work with intervals, clear this up first. Most mistakes come from here, and not from the algorithm.

### Step 2: When do two overlap?

It is easier to ask the opposite. They do **not** overlap if one ends before the other begins. So they overlap if:

```text
    a.start < b.end    and    b.start < a.end
```

These two comparisons cover all cases: partly, one inside the other, or exactly equal.

### Step 3: First idea: sort by start

```text
    8–9    9–11    10–12    13–14    13–15    14–17
```

Now go through from the left, and keep the piece that you are working on. The next one either begins **before that piece has ended, or just then**. Then it belongs to it, and the piece perhaps gets longer. Or it begins later. Then there is a gap. And because all others begin even later, **the piece is finished for good**.

```text
    8–9, 9–11, 10–12          → 8–12
    13–14, 13–15, 14–17       → 13–17
```

After sorting, a single pass is enough, since only the last piece is still open.

### Step 4: Second idea: only the ends count

How many rooms are needed? As many as there are meetings **at the same time**, at the busiest moment.

Forget the meetings. Look only at the moments when something changes. At each start, one more is running. At each end, one fewer:

```text
    8    9    9    10    11    12    13    13    14    14    15    17
    +1   −1   +1   +1    −1    −1    +1    +1    −1    +1    −1    −1
    1    0    1    2     1     0     1     2     1     2     1     0
```

The largest number is 2, so two rooms are enough. This is called a **sweep**: a line goes over the time, and stops only where something happens.

At the same time, **ends come before starts**. Otherwise, at 14 o'clock three meetings would be running for a moment, and you would book one room too many.

You may recognise the [difference array](/algorithms/lists/prefix-sums/) here. It is the same, but without a place for every minute.

### Step 5: Which idea for which question?

- *Merge, gaps, is anything overlapping at all?* Sort by start, one pass.
- *How many at once, when is it busiest?* Sweep over the ends.
- *How many are running at 3 o'clock?*, and that a thousand times? Two binary searches. See [below](#how-many-are-running-at-3-oclock).
- *What is the largest number that fits without overlaps?* Sort by **end**. Why that is right is explained in [Greedy from Zero](/algorithms/greedy/from-zero/).
- *Two calendars, both sorted?* One finger in each, as with [two pointers](/algorithms/lists/two-pointers/).

## What people get wrong

- **"When merging, the new end is the end of the next one."** Not if the next one lies *inside*. 8–17 and 9–10 give 8–17, and not 8–10. Take the larger of the two.
- **"Neighbours in the list overlap, or nobody does."** Only after sorting.
- **"Sort by end, that is just as good."** For merging, it is not. A later one could reach back over many pieces.
- **"I need an array with a place for every minute."** For a day, that works. For a year in milliseconds, it does not.
- **"A meeting from 14 to 14."** What is that supposed to mean? Refuse such input at the door.

## Try it yourself

{% include viz.html type="intervals" %}

1. Run it. After sorting, only the last result can still change. Why?
2. Set the list to `8-17, 9-10, 11-12`. What happens to the end?
3. Go back to the first list (`9-11, 13-15, 10-12, 14-17, 8-9, 13-14`), and choose **How many at the same time?**. What comes first at 9?
4. Add an interval so that three rooms are needed.

## Operations and their cost

| Question | Time |
| --- | --- |
| Compare all pairs | `O(n²)` |
| Merge, or find gaps | `O(n log n)` for sorting, then one pass |
| Most at the same time | `O(n log n)` |
| Both of two sorted lists | `O(n + m)`, no sorting |
| Add one to a finished, sorted list | `O(n)`, or `O(log n)` to find the place |
| How many are running at 3 o'clock, again and again | `O(log n)` per question, after sorting once |

## Build it by hand

### Build 1: Merge

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Interval = tuple[int, int]  # from, and up to but without


def merge(intervals: list[Interval]) -> list[Interval]:
    out: list[Interval] = []
    for start, end in sorted(intervals):
        if out and start <= out[-1][1]:  # begins before the last one has ended, or just then
            out[-1] = (out[-1][0], max(out[-1][1], end))
        else:
            out.append((start, end))
    return out
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Interval = (i64, i64); // from, and up to but without

fn merge(intervals: &[Interval]) -> Vec<Interval> {
    let mut sorted = intervals.to_vec();
    sorted.sort();
    let mut out: Vec<Interval> = Vec::new();
    for (start, end) in sorted {
        match out.last_mut() {
            // begins before the last one has ended, or just then
            Some(last) if start <= last.1 => last.1 = last.1.max(end),
            _ => out.push((start, end)),
        }
    }
    out
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Interval goes from start up to, but without, end.
type Interval struct{ start, end int }

func merge(intervals []Interval) (out []Interval) {
	sorted := slices.SortedFunc(slices.Values(intervals), func(a, b Interval) int {
		return cmp.Compare(a.start, b.start)
	})
	for _, next := range sorted {
		if n := len(out); n > 0 && next.start <= out[n-1].end {
			out[n-1].end = max(out[n-1].end, next.end) // begins before the last one has ended
		} else {
			out = append(out, next)
		}
	}
	return out
}
```

</div>
</div>

`<=` merges those that only touch, so 8–9 and 9–11 become one piece. If you want to keep them apart, use `<`.

### Build 2: How many at once?

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def most_at_once(intervals: list[Interval]) -> int:
    events = [(start, 1) for start, _ in intervals] + [(end, -1) for _, end in intervals]
    now = most = 0
    for _, change in sorted(events):  # at the same time, -1 comes before +1
        now += change
        most = max(most, now)
    return most
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn most_at_once(intervals: &[Interval]) -> i64 {
    let mut events: Vec<(i64, i64)> = intervals
        .iter()
        .flat_map(|&(start, end)| [(start, 1), (end, -1)])
        .collect();
    events.sort(); // at the same time, -1 comes before +1
    let (mut now, mut most) = (0, 0);
    for (_, change) in events {
        now += change;
        most = most.max(now);
    }
    most
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func mostAtOnce(intervals []Interval) (most int) {
	type event struct{ time, change int }
	var events []event
	for _, v := range intervals {
		events = append(events, event{v.start, 1}, event{v.end, -1})
	}
	slices.SortFunc(events, func(a, b event) int { // at the same time, -1 comes before +1
		return cmp.Or(cmp.Compare(a.time, b.time), cmp.Compare(a.change, b.change))
	})
	now := 0
	for _, e := range events {
		now += e.change
		most = max(most, now)
	}
	return most
}
```

</div>
</div>

Pairs are sorted by time, and then by the change. Since −1 is smaller than +1, the ends come first all by themselves. That is elegant, but it is easy to overlook. So there is a comment.

### Build 3: Two calendars

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def in_both(a: list[Interval], b: list[Interval]) -> list[Interval]:
    """Both sorted, and without overlaps of their own. When are both at the same time?"""
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        start, end = max(a[i][0], b[j][0]), min(a[i][1], b[j][1])
        if start < end:
            out.append((start, end))
        if a[i][1] < b[j][1]:  # whoever ends first cannot meet anyone else
            i += 1
        else:
            j += 1
    return out
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Both sorted, and without overlaps of their own. When are both at the same time?
fn in_both(a: &[Interval], b: &[Interval]) -> Vec<Interval> {
    let (mut out, mut i, mut j) = (Vec::new(), 0, 0);
    while i < a.len() && j < b.len() {
        let (start, end) = (a[i].0.max(b[j].0), a[i].1.min(b[j].1));
        if start < end {
            out.push((start, end));
        }
        if a[i].1 < b[j].1 {
            i += 1; // whoever ends first cannot meet anyone else
        } else {
            j += 1;
        }
    }
    out
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// inBoth: both sorted, and without overlaps of their own. When are both at the same time?
func inBoth(a, b []Interval) (out []Interval) {
	i, j := 0, 0
	for i < len(a) && j < len(b) {
		start, end := max(a[i].start, b[j].start), min(a[i].end, b[j].end)
		if start < end {
			out = append(out, Interval{start, end})
		}
		if a[i].end < b[j].end { // whoever ends first cannot meet anyone else
			i++
		} else {
			j++
		}
	}
	return out
}
```

</div>
</div>

### Check it

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def show(intervals: list[Interval]) -> str:
    return " ".join(f"{start}-{end}" for start, end in intervals)

meetings = [(9, 11), (13, 15), (10, 12), (14, 17), (8, 9), (13, 14)]
print("merged:", show(merge(meetings)))
print("at most", most_at_once(meetings), "at once")
print("both:", show(in_both([(8, 12), (13, 17)], [(9, 10), (11, 14), (16, 18)])))

x = 1
for _ in range(300):  # compare with asking about every hour
    some = []
    for _ in range(6):
        x = x * 48271 % 2147483647
        some.append((x // 1024 % 20, x // 1024 % 20 + 1 + x % 5))
    open_at = [sum(start <= hour < end for start, end in some) for hour in range(30)]
    assert most_at_once(some) == max(open_at)
    merged = [any(start <= hour < end for start, end in merge(some)) for hour in range(30)]
    assert merged == [count > 0 for count in open_at]
print("right for 300 random days")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let show = |intervals: Vec<Interval>| {
    intervals
        .iter()
        .map(|(a, b)| format!("{a}-{b}"))
        .collect::<Vec<_>>()
        .join(" ")
};
let meetings = [(9, 11), (13, 15), (10, 12), (14, 17), (8, 9), (13, 14)];
println!("merged: {}", show(merge(&meetings)));
println!("at most {} at once", most_at_once(&meetings));
println!(
    "both: {}",
    show(in_both(
        &[(8, 12), (13, 17)],
        &[(9, 10), (11, 14), (16, 18)]
    ))
);

let mut x = 1;
for _ in 0..300 {
    let mut some = Vec::new(); // compare with asking about every hour
    for _ in 0..6 {
        x = x * 48271 % 2147483647;
        some.push((x / 1024 % 20, x / 1024 % 20 + 1 + x % 5));
    }
    let merged = merge(&some);
    let open = |list: &[Interval], hour| {
        list.iter()
            .filter(|(start, end)| (*start..*end).contains(&hour))
            .count() as i64
    };
    assert_eq!(
        Some(most_at_once(&some)),
        (0..30).map(|hour| open(&some, hour)).max()
    );
    assert!((0..30).all(|hour| (open(&some, hour) > 0) == (open(&merged, hour) == 1)));
}
println!("right for 300 random days");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
show := func(intervals []Interval) string {
	var out []string
	for _, v := range intervals {
		out = append(out, fmt.Sprintf("%d-%d", v.start, v.end))
	}
	return strings.Join(out, " ")
}
meetings := []Interval{{9, 11}, {13, 15}, {10, 12}, {14, 17}, {8, 9}, {13, 14}}
fmt.Println("merged:", show(merge(meetings)))
fmt.Println("at most", mostAtOnce(meetings), "at once")
fmt.Println("both:", show(inBoth([]Interval{{8, 12}, {13, 17}}, []Interval{{9, 10}, {11, 14}, {16, 18}})))

x := 1
for range 300 { // compare with asking about every hour
	var some []Interval
	for range 6 {
		x = x * 48271 % 2147483647
		some = append(some, Interval{x / 1024 % 20, x/1024%20 + 1 + x%5})
	}
	open := func(list []Interval, hour int) (count int) {
		for _, v := range list {
			if v.start <= hour && hour < v.end {
				count++
			}
		}
		return count
	}
	most := 0
	for hour := range 30 {
		most = max(most, open(some, hour))
		if (open(some, hour) > 0) != (open(merge(some), hour) == 1) {
			panic("wrong merge")
		}
	}
	if mostAtOnce(some) != most {
		panic("wrong count")
	}
}
fmt.Println("right for 300 random days")
```

</div>
</div>
{% endraw %}

```text
merged: 8-12 13-17
at most 2 at once
both: 9-10 11-12 13-14 16-17
right for 300 random days
```

The random test asks for every single hour. That is slow and simple, and it is the best way to check such programs.

**Break it on purpose.**

**Break 1: take the end of the next one.**

```text
AssertionError
```

The first example is still right, because no meeting lies inside another one. The random days find it.

**Break 2: let the starts come first.**

```text
at most 3 at once
```

At 14 o'clock, for a moment, three meetings are running: one that is ending, one that is beginning, and one in the middle. You would pay for a third room that is never used.

**Break 3: do not sort.** With the meetings in the order from above, `merge` gives 9–11 and 13–17. The hour from 8 to 9 is gone, and so is the one from 11 to 12. They came after 13–15, and since they begin before 15, they were taken for a part of it. The method depends completely on nobody coming later who begins earlier.

## Implementation

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Interval = tuple[int, int]  # from, and up to but without


def merge(intervals: list[Interval]) -> list[Interval]:
    out: list[Interval] = []
    for start, end in sorted(intervals):
        if out and start <= out[-1][1]:  # begins before the last one has ended, or just then
            out[-1] = (out[-1][0], max(out[-1][1], end))
        else:
            out.append((start, end))
    return out


def most_at_once(intervals: list[Interval]) -> int:
    events = [(start, 1) for start, _ in intervals] + [(end, -1) for _, end in intervals]
    now = most = 0
    for _, change in sorted(events):  # at the same time, -1 comes before +1
        now += change
        most = max(most, now)
    return most


def in_both(a: list[Interval], b: list[Interval]) -> list[Interval]:
    """Both sorted, and without overlaps of their own. When are both at the same time?"""
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        start, end = max(a[i][0], b[j][0]), min(a[i][1], b[j][1])
        if start < end:
            out.append((start, end))
        if a[i][1] < b[j][1]:  # whoever ends first cannot meet anyone else
            i += 1
        else:
            j += 1
    return out


if __name__ == "__main__":
    def show(intervals: list[Interval]) -> str:
        return " ".join(f"{start}-{end}" for start, end in intervals)

    meetings = [(9, 11), (13, 15), (10, 12), (14, 17), (8, 9), (13, 14)]
    print("merged:", show(merge(meetings)))
    print("at most", most_at_once(meetings), "at once")
    print("both:", show(in_both([(8, 12), (13, 17)], [(9, 10), (11, 14), (16, 18)])))

    x = 1
    for _ in range(300):  # compare with asking about every hour
        some = []
        for _ in range(6):
            x = x * 48271 % 2147483647
            some.append((x // 1024 % 20, x // 1024 % 20 + 1 + x % 5))
        open_at = [sum(start <= hour < end for start, end in some) for hour in range(30)]
        assert most_at_once(some) == max(open_at)
        merged = [any(start <= hour < end for start, end in merge(some)) for hour in range(30)]
        assert merged == [count > 0 for count in open_at]
    print("right for 300 random days")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Interval = (i64, i64); // from, and up to but without

fn merge(intervals: &[Interval]) -> Vec<Interval> {
    let mut sorted = intervals.to_vec();
    sorted.sort();
    let mut out: Vec<Interval> = Vec::new();
    for (start, end) in sorted {
        match out.last_mut() {
            // begins before the last one has ended, or just then
            Some(last) if start <= last.1 => last.1 = last.1.max(end),
            _ => out.push((start, end)),
        }
    }
    out
}

fn most_at_once(intervals: &[Interval]) -> i64 {
    let mut events: Vec<(i64, i64)> = intervals
        .iter()
        .flat_map(|&(start, end)| [(start, 1), (end, -1)])
        .collect();
    events.sort(); // at the same time, -1 comes before +1
    let (mut now, mut most) = (0, 0);
    for (_, change) in events {
        now += change;
        most = most.max(now);
    }
    most
}

/// Both sorted, and without overlaps of their own. When are both at the same time?
fn in_both(a: &[Interval], b: &[Interval]) -> Vec<Interval> {
    let (mut out, mut i, mut j) = (Vec::new(), 0, 0);
    while i < a.len() && j < b.len() {
        let (start, end) = (a[i].0.max(b[j].0), a[i].1.min(b[j].1));
        if start < end {
            out.push((start, end));
        }
        if a[i].1 < b[j].1 {
            i += 1; // whoever ends first cannot meet anyone else
        } else {
            j += 1;
        }
    }
    out
}

fn main() {
    let show = |intervals: Vec<Interval>| {
        intervals
            .iter()
            .map(|(a, b)| format!("{a}-{b}"))
            .collect::<Vec<_>>()
            .join(" ")
    };
    let meetings = [(9, 11), (13, 15), (10, 12), (14, 17), (8, 9), (13, 14)];
    println!("merged: {}", show(merge(&meetings)));
    println!("at most {} at once", most_at_once(&meetings));
    println!(
        "both: {}",
        show(in_both(
            &[(8, 12), (13, 17)],
            &[(9, 10), (11, 14), (16, 18)]
        ))
    );

    let mut x = 1;
    for _ in 0..300 {
        let mut some = Vec::new(); // compare with asking about every hour
        for _ in 0..6 {
            x = x * 48271 % 2147483647;
            some.push((x / 1024 % 20, x / 1024 % 20 + 1 + x % 5));
        }
        let merged = merge(&some);
        let open = |list: &[Interval], hour| {
            list.iter()
                .filter(|(start, end)| (*start..*end).contains(&hour))
                .count() as i64
        };
        assert_eq!(
            Some(most_at_once(&some)),
            (0..30).map(|hour| open(&some, hour)).max()
        );
        assert!((0..30).all(|hour| (open(&some, hour) > 0) == (open(&merged, hour) == 1)));
    }
    println!("right for 300 random days");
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

// Interval goes from start up to, but without, end.
type Interval struct{ start, end int }

func merge(intervals []Interval) (out []Interval) {
	sorted := slices.SortedFunc(slices.Values(intervals), func(a, b Interval) int {
		return cmp.Compare(a.start, b.start)
	})
	for _, next := range sorted {
		if n := len(out); n > 0 && next.start <= out[n-1].end {
			out[n-1].end = max(out[n-1].end, next.end) // begins before the last one has ended
		} else {
			out = append(out, next)
		}
	}
	return out
}

func mostAtOnce(intervals []Interval) (most int) {
	type event struct{ time, change int }
	var events []event
	for _, v := range intervals {
		events = append(events, event{v.start, 1}, event{v.end, -1})
	}
	slices.SortFunc(events, func(a, b event) int { // at the same time, -1 comes before +1
		return cmp.Or(cmp.Compare(a.time, b.time), cmp.Compare(a.change, b.change))
	})
	now := 0
	for _, e := range events {
		now += e.change
		most = max(most, now)
	}
	return most
}

// inBoth: both sorted, and without overlaps of their own. When are both at the same time?
func inBoth(a, b []Interval) (out []Interval) {
	i, j := 0, 0
	for i < len(a) && j < len(b) {
		start, end := max(a[i].start, b[j].start), min(a[i].end, b[j].end)
		if start < end {
			out = append(out, Interval{start, end})
		}
		if a[i].end < b[j].end { // whoever ends first cannot meet anyone else
			i++
		} else {
			j++
		}
	}
	return out
}

func main() {
	show := func(intervals []Interval) string {
		var out []string
		for _, v := range intervals {
			out = append(out, fmt.Sprintf("%d-%d", v.start, v.end))
		}
		return strings.Join(out, " ")
	}
	meetings := []Interval{{9, 11}, {13, 15}, {10, 12}, {14, 17}, {8, 9}, {13, 14}}
	fmt.Println("merged:", show(merge(meetings)))
	fmt.Println("at most", mostAtOnce(meetings), "at once")
	fmt.Println("both:", show(inBoth([]Interval{{8, 12}, {13, 17}}, []Interval{{9, 10}, {11, 14}, {16, 18}})))

	x := 1
	for range 300 { // compare with asking about every hour
		var some []Interval
		for range 6 {
			x = x * 48271 % 2147483647
			some = append(some, Interval{x / 1024 % 20, x/1024%20 + 1 + x%5})
		}
		open := func(list []Interval, hour int) (count int) {
			for _, v := range list {
				if v.start <= hour && hour < v.end {
					count++
				}
			}
			return count
		}
		most := 0
		for hour := range 30 {
			most = max(most, open(some, hour))
			if (open(some, hour) > 0) != (open(merge(some), hour) == 1) {
				panic("wrong merge")
			}
		}
		if mostAtOnce(some) != most {
			panic("wrong count")
		}
	}
	fmt.Println("right for 300 random days")
}
```

</div>
</div>
{% endraw %}

## In your standard library

Nothing in particular. In Rust there is `a..b`, a *half-open* range that has just the convention from Step 1, with `contains` and `is_empty`. In Python, `range(a, b)` is the same. For times, use the types of the library (`datetime`, `time.Time`), and pay attention to time zones and the change of the clocks.

PostgreSQL has range types and can refuse overlapping bookings by itself: `EXCLUDE USING gist (room WITH =, during WITH &&)`. If two people book in the same second, only the database can do this safely.

## Put it to work

### When does everyone have time?

*Three people have calendars. Find all gaps of at least 30 minutes between 8 and 18 o'clock.*

It does not matter **who** is busy. So throw all meetings together, and look for the gaps. That is merging, but we collect what lies *between* the pieces.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def clock(minutes: int) -> str:
    return f"{minutes // 60}:{minutes % 60:02}"


def minutes(text: str) -> int:
    hours, rest = text.split(":")
    return int(hours) * 60 + int(rest)


def free_for_all(calendars: list[str], opens: int, closes: int, length: int) -> list[str]:
    """Gaps of at least this length in which nobody has anything."""
    busy = []
    for calendar in calendars:
        for meeting in calendar.split():
            start, end = meeting.split("-")
            busy.append((minutes(start), minutes(end)))
    gaps, free_from = [], opens
    for start, end in sorted(busy) + [(closes, closes)]:  # the evening ends the last gap
        start = min(start, closes)  # what happens after closing time does not matter
        if start - free_from >= length:
            gaps.append(f"{clock(free_from)}-{clock(start)}")
        free_from = max(free_from, end)
    return gaps


if __name__ == "__main__":
    ana = "9:00-10:30 12:00-13:00 16:00-18:00"
    ben = "8:00-9:30 11:30-12:30 14:30-15:00"
    cy = "10:00-11:00 12:15-14:00"
    print(*free_for_all([ana, ben, cy], opens=8 * 60, closes=18 * 60, length=30))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn clock(minutes: u32) -> String {
    format!("{}:{:02}", minutes / 60, minutes % 60)
}

fn minutes(text: &str) -> Option<u32> {
    let (hours, rest) = text.split_once(':')?;
    Some(hours.parse::<u32>().ok()? * 60 + rest.parse::<u32>().ok()?)
}

/// Gaps of at least this length in which nobody has anything.
fn free_for_all(calendars: &[&str], opens: u32, closes: u32, length: u32) -> Vec<String> {
    let meetings = calendars.iter().flat_map(|calendar| calendar.split(' '));
    let times = meetings.filter_map(|meeting| meeting.split_once('-'));
    let mut busy: Vec<(u32, u32)> = times
        .filter_map(|(start, end)| Some((minutes(start)?, minutes(end)?)))
        .collect();
    busy.sort();
    busy.push((closes, closes)); // the evening ends the last gap
    let (mut gaps, mut free_from) = (Vec::new(), opens);
    for (start, end) in busy {
        let start = start.min(closes); // what happens after closing time does not matter
        if start >= free_from + length {
            gaps.push(format!("{}-{}", clock(free_from), clock(start)));
        }
        free_from = free_from.max(end);
    }
    gaps
}

fn main() {
    let ana = "9:00-10:30 12:00-13:00 16:00-18:00";
    let ben = "8:00-9:30 11:30-12:30 14:30-15:00";
    let cy = "10:00-11:00 12:15-14:00";
    println!(
        "{}",
        free_for_all(&[ana, ben, cy], 8 * 60, 18 * 60, 30).join(" ")
    );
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

func clock(minutes int) string { return fmt.Sprintf("%d:%02d", minutes/60, minutes%60) }

// freeForAll: gaps of at least this length in which nobody has anything.
func freeForAll(calendars []string, opens, closes, length int) (gaps []string) {
	type interval struct{ start, end int }
	var busy []interval
	for _, meeting := range strings.Fields(strings.Join(calendars, " ")) {
		var h1, m1, h2, m2 int
		fmt.Sscanf(meeting, "%d:%d-%d:%d", &h1, &m1, &h2, &m2)
		busy = append(busy, interval{h1*60 + m1, h2*60 + m2})
	}
	slices.SortFunc(busy, func(a, b interval) int { return cmp.Compare(a.start, b.start) })
	freeFrom := opens
	for _, next := range append(busy, interval{closes, closes}) { // the evening ends the last gap
		start := min(next.start, closes) // what happens after closing time does not matter
		if start-freeFrom >= length {
			gaps = append(gaps, clock(freeFrom)+"-"+clock(start))
		}
		freeFrom = max(freeFrom, next.end)
	}
	return gaps
}

func main() {
	ana := "9:00-10:30 12:00-13:00 16:00-18:00"
	ben := "8:00-9:30 11:30-12:30 14:30-15:00"
	cy := "10:00-11:00 12:15-14:00"
	fmt.Println(strings.Join(freeForAll([]string{ana, ben, cy}, 8*60, 18*60, 30), " "))
}
```

</div>
</div>

```text
11:00-11:30 14:00-14:30 15:00-16:00
```

The small trick at the end: add one more meeting that begins when the day ends. Then the last gap needs no special case.

### Who gets which room?

*We know that two rooms are enough. But which course goes into which room?*

Go through the courses by their start. Before each one, take back the rooms that have become free by now. If there is one, use it. If not, open a new one.

Which room becomes free first? That is a question for a [heap](/data-structures/trees/heaps/).

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq


def give_rooms(courses: list[tuple[str, int, int]]) -> dict[str, int]:
    """Gives each course a room number. Uses as few rooms as possible."""
    room_of: dict[str, int] = {}
    in_use: list[tuple[int, int]] = []  # a heap of (when it becomes free, room)
    free: list[int] = []  # a heap of room numbers, so that the lowest is used first
    rooms = 0
    for name, start, end in sorted(courses, key=lambda course: course[1]):
        while in_use and in_use[0][0] <= start:
            heapq.heappush(free, heapq.heappop(in_use)[1])
        if not free:
            rooms += 1
            free = [rooms]
        room_of[name] = heapq.heappop(free)
        heapq.heappush(in_use, (end, room_of[name]))
    return room_of


if __name__ == "__main__":
    courses = [("yoga", 9, 11), ("dance", 13, 15), ("chess", 10, 12), ("choir", 14, 17), ("tea", 8, 9), ("maths", 13, 14)]
    for name, room in give_rooms(courses).items():
        print(f"{name}: room {room}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::BinaryHeap;

/// Gives each course a room number. Uses as few rooms as possible.
fn give_rooms<'a>(courses: &[(&'a str, u32, u32)]) -> Vec<(&'a str, u32)> {
    let mut courses = courses.to_vec();
    courses.sort_by_key(|course| course.1);
    let mut in_use = BinaryHeap::new(); // (when it becomes free, room)
    let mut free = BinaryHeap::new(); // room numbers, so that the lowest is used first
    let (mut rooms, mut room_of) = (0, Vec::new());
    for (name, start, end) in courses {
        while let Some(&Reverse((until, room))) = in_use.peek() {
            if until > start {
                break;
            }
            in_use.pop();
            free.push(Reverse(room));
        }
        let room = free.pop().map_or_else(
            || {
                rooms += 1;
                rooms
            },
            |Reverse(room)| room,
        );
        in_use.push(Reverse((end, room)));
        room_of.push((name, room));
    }
    room_of
}

fn main() {
    let courses = [
        ("yoga", 9, 11),
        ("dance", 13, 15),
        ("chess", 10, 12),
        ("choir", 14, 17),
        ("tea", 8, 9),
        ("maths", 13, 14),
    ];
    for (name, room) in give_rooms(&courses) {
        println!("{name}: room {room}");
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
)

type Course struct {
	name       string
	start, end int
	room       int
}

// giveRooms gives each course a room number. Uses as few rooms as possible.
// With a few dozen rooms, looking through all of them is quick enough. With
// thousands, use a heap, as in the other two languages.
func giveRooms(courses []Course) {
	slices.SortStableFunc(courses, func(a, b Course) int { return cmp.Compare(a.start, b.start) })
	var freeFrom []int // for each room
	for i := range courses {
		c := &courses[i]
		room := slices.IndexFunc(freeFrom, func(time int) bool { return time <= c.start })
		if room < 0 {
			room = len(freeFrom)
			freeFrom = append(freeFrom, 0)
		}
		freeFrom[room], c.room = c.end, room+1
	}
}

func main() {
	courses := []Course{
		{"yoga", 9, 11, 0}, {"dance", 13, 15, 0}, {"chess", 10, 12, 0},
		{"choir", 14, 17, 0}, {"tea", 8, 9, 0}, {"maths", 13, 14, 0},
	}
	giveRooms(courses)
	for _, c := range courses {
		fmt.Printf("%s: room %d\n", c.name, c.room)
	}
}
```

</div>
</div>

```text
tea: room 1
yoga: room 1
chess: room 2
dance: room 1
maths: room 2
choir: room 2
```

This never uses more rooms than necessary. A new one is only opened if all others are in use at that very moment. So that many courses really do run at the same time, and nobody could do it with fewer.

### How many are running at 3 o'clock?

*A thousand people ask, each about another moment: how many meetings are running then?*

You do not have to know which ones. All meetings that have begun by then, minus all that are over by then: the rest is running. So sort all the starts, and sort all the ends, each **for itself**. Then each question is answered by two [binary searches](/algorithms/searching/binary-search/).

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from bisect import bisect_right


class Running:
    """How many intervals are running at a certain moment?"""

    def __init__(self, intervals: list[tuple[int, int]]) -> None:
        self.starts = sorted(start for start, _ in intervals)
        self.ends = sorted(end for _, end in intervals)

    def at(self, time: int) -> int:
        begun = bisect_right(self.starts, time)  # how many starts up to now, now included?
        over = bisect_right(self.ends, time)
        return begun - over


if __name__ == "__main__":
    running = Running([(9, 11), (13, 15), (10, 12), (14, 17), (8, 9), (13, 14)])
    for hour in (7, 9, 10, 12, 14, 16):
        print(f"at {hour} o'clock: {running.at(hour)}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// How many intervals are running at a certain moment?
struct Running {
    starts: Vec<i64>,
    ends: Vec<i64>,
}

impl Running {
    fn new(intervals: &[(i64, i64)]) -> Self {
        let mut starts: Vec<i64> = intervals.iter().map(|interval| interval.0).collect();
        let mut ends: Vec<i64> = intervals.iter().map(|interval| interval.1).collect();
        starts.sort();
        ends.sort();
        Running { starts, ends }
    }

    fn at(&self, time: i64) -> usize {
        // how many starts up to now, now included?
        let begun = self.starts.partition_point(|&start| start <= time);
        let over = self.ends.partition_point(|&end| end <= time);
        begun - over
    }
}

fn main() {
    let running = Running::new(&[(9, 11), (13, 15), (10, 12), (14, 17), (8, 9), (13, 14)]);
    for hour in [7, 9, 10, 12, 14, 16] {
        println!("at {hour} o'clock: {}", running.at(hour));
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
	"sort"
)

// Running says how many intervals are running at a certain moment.
type Running struct{ starts, ends []int }

func NewRunning(intervals [][2]int) *Running {
	r := &Running{}
	for _, interval := range intervals {
		r.starts = append(r.starts, interval[0])
		r.ends = append(r.ends, interval[1])
	}
	slices.Sort(r.starts)
	slices.Sort(r.ends)
	return r
}

func (r *Running) At(time int) int {
	begun := sort.SearchInts(r.starts, time+1) // how many starts up to now, now included?
	over := sort.SearchInts(r.ends, time+1)
	return begun - over
}

func main() {
	running := NewRunning([][2]int{{9, 11}, {13, 15}, {10, 12}, {14, 17}, {8, 9}, {13, 14}})
	for _, hour := range []int{7, 9, 10, 12, 14, 16} {
		fmt.Printf("at %d o'clock: %d\n", hour, running.At(hour))
	}
}
```

</div>
</div>
{% endraw %}

```text
at 7 o'clock: 0
at 9 o'clock: 1
at 10 o'clock: 2
at 12 o'clock: 0
at 14 o'clock: 2
at 16 o'clock: 1
```

At 14 o'clock, all six have begun, and four are over. So two are running. It does not matter that a start and its end are torn apart when sorting. They are only counted.

If you want to know *which* ones are running, this is not enough. That is what an [interval tree](/data-structures/trees/avl-tree/) is for.

## Where it is used

- **Calendars and bookings**: rooms, cars, holiday homes, operating theatres.
- **Memory.** An allocator merges free pieces that lie side by side.
- **Compilers** give variables to the few registers of the processor. Two variables that are never needed at the same time can share one.
- **Networks and files.** Which parts of a download have arrived?
- **Biology**: where do genes overlap?
- **Billing**: at how many moments were more than 100 calls running?

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- All intervals are known, and there is one question about all of them.
- Merging, gaps, the busiest moment, giving out rooms.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- They come and go, and there are questions in between. Use a tree, as on the page about [AVL trees](/data-structures/trees/avl-tree/).
- Few fixed places, such as the 24 hours of a day. An array is simpler.
- Rectangles on a map. That needs the sweep *and* a tree.

</div>
</div>

## Drawbacks

- **It must be sorted**, and with every new interval again.
- **The ends are treacherous**: with or without? In which time zone?
- **The sweep only says *how many***, and not *which ones*. If you need that, carry a set along.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| "*Which* ones are running at 3 o'clock?", many times | [Interval tree](/data-structures/trees/avl-tree/) | It names them. For the number alone, two binary searches are enough. |
| Small whole numbers as times | [Difference array](/algorithms/lists/prefix-sums/) | No sorting. |
| As many as possible without overlaps | [Greedy](/algorithms/greedy/from-zero/), sorted by end | A different order. |
| The most *valuable* selection | [Dynamic programming](/algorithms/dynamic-programming/along-a-line/) | Greedy fails with values. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "from … to …", for each thing | Two numbers that belong together. |
| "at the same time", "how many do we need at the peak?" | Count +1 at each start, and −1 at each end. |
| "is there a gap?", "does it overlap?" | Sort by start, and look at the neighbour. |

**Change one sentence.** "How many rooms do all these courses need?" That is the busiest moment. "There is only one room. How many courses fit?" That is a [greedy rule](/algorithms/greedy/intervals-and-reach/), sorted by the *end*. "Which ones bring the most money?" That is [dynamic programming](/algorithms/dynamic-programming/along-a-line/).

**The question that decides.** Does anything change *between* two of these moments? No. So only the starts and the ends count, and there are only twice as many as things.

## Check yourself

<details class="check">
<summary>Do 3–7 and 7–9 overlap?</summary>
<p>Not with our convention: the first one goes up to, but without, 7.</p>
</details>

<details class="check">
<summary>After sorting by start, the current piece ends at 12. The next one is 10–11. What happens?</summary>
<p>It lies completely inside. The piece still ends at 12.</p>
</details>

<details class="check">
<summary>Why is a piece finished as soon as the next interval begins after its end?</summary>
<p>All others begin even later. Nobody can reach it any more.</p>
</details>

<details class="check">
<summary>How do you find out quickly whether any two of 10,000 bookings overlap?</summary>
<p>Sort by start, and compare each one only with the next. If any two overlap, two neighbours do as well.</p>
</details>

<details class="check">
<summary>The sweep says 4 at 10:30. What do you know about the number of rooms?</summary>
<p>At least 4 are needed. If nowhere else is more going on, 4 are also enough.</p>
</details>

## Practice

The expected results are in brackets. An interval ends *before* its last number, as on the whole page: 9–10 and 10–11 do not overlap.

1. **Can one person attend all?** Given a list of meetings, yes or no? (13–14, 9–10, 10–11: yes. 9–11, 10–12: no)
2. **Add one.** The list is sorted and without overlaps. Insert a new interval, and merge if necessary. Without sorting again. (1–2, 3–5, 6–7, 8–10, 12–16 and the new one 4–8 give 1–2, 3–10, 12–16)
3. **How long in total?** For how many minutes was at least one light on? (0–30, 20–50 and 60–70: 60 minutes)
4. **As few as possible removed.** How many meetings have to be cancelled, so that no two overlap? (1–2, 2–3, 3–4, 1–3: one. 1–10, 2–3, 4–5, 6–7: one)
5. **The ends of the busiest time.** From when to when were the most visitors in the museum? (9–12, 10–13, 12–14, 10–11: from 10 to 11, with three. 8–9, 9–10: from 8 to 10, with one)
6. **The room that is used the most.** With `give_rooms`: in which room do the most courses take place? (Add a seventh course from 17 to 18. Then it is room 1, with 4 of them)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Sort, and compare neighbours.</p>
<p><strong>2.</strong> Three parts: those that end before, those that touch (merge), and the rest.</p>
<p><strong>3.</strong> Merge, and add up the lengths.</p>
<p><strong>4.</strong> Sort by end, and always keep the one that ends first and does not overlap with the last one kept. The others are cancelled. Why this is right: whoever ends first leaves the most time for the rest.</p>
<p><strong>5.</strong> First find the largest number with one sweep. Then sweep again: each time the number is reached, it lasts until it drops again. There can be several such times. Work out all changes of one moment together, so that 8–9 and 9–10 become one time from 8 to 10.</p>
<p><strong>6.</strong> Count the courses per room.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def can_attend_all(meetings: list[Interval]) -> bool:  # 1. compare neighbours
    meetings = sorted(meetings)
    return all(a[1] <= b[0] for a, b in zip(meetings, meetings[1:]))


def insert(intervals: list[Interval], new: Interval) -> list[Interval]:  # 2.
    before = [i for i in intervals if i[1] < new[0]]
    after = [i for i in intervals if i[0] > new[1]]
    touching = intervals[len(before) : len(intervals) - len(after)]
    start = min([new[0]] + [i[0] for i in touching])
    end = max([new[1]] + [i[1] for i in touching])
    return before + [(start, end)] + after


def minutes(lights: list[Interval]) -> int:  # 3.
    return sum(end - start for start, end in merge(lights))


def cancelled(meetings: list[Interval]) -> int:  # 4. keep who ends first
    kept, free_from = 0, float("-inf")
    for start, end in sorted(meetings, key=lambda meeting: meeting[1]):
        if start >= free_from:
            kept, free_from = kept + 1, end
    return len(meetings) - kept


def busiest(visits: list[Interval]) -> tuple[int, list[Interval]]:  # 5.
    changes: dict[int, int] = {}
    for start, end in visits:
        changes[start] = changes.get(start, 0) + 1
        changes[end] = changes.get(end, 0) - 1  # all of one moment together
    most, now, times = most_at_once(visits), 0, []
    begin = None
    for time in sorted(changes):
        now += changes[time]
        if now == most and begin is None:
            begin = time
        elif now < most and begin is not None:
            times.append((begin, time))
            begin = None
    return most, times


if __name__ == "__main__":
    print(can_attend_all([(13, 14), (9, 10), (10, 11)]), end=" ")
    print(can_attend_all([(9, 11), (10, 12)]))
    print(insert([(1, 2), (3, 5), (6, 7), (8, 10), (12, 16)], (4, 8)))
    print(minutes([(0, 30), (20, 50), (60, 70)]))
    print(cancelled([(1, 2), (2, 3), (3, 4), (1, 3)]), end=" ")
    print(cancelled([(1, 10), (2, 3), (4, 5), (6, 7)]))
    print(busiest([(9, 12), (10, 13), (12, 14), (10, 11)]), end=" ")
    print(busiest([(8, 9), (9, 10)]))
```

This goes below the program from [Who gets which room?](#who-gets-which-room), in place of its last part.

```python
# Goes below the program from "Who gets which room?".
from collections import Counter

if __name__ == "__main__":  # 6. count the rooms
    courses = [("yoga", 9, 11), ("dance", 13, 15), ("chess", 10, 12)]
    courses += [("choir", 14, 17), ("tea", 8, 9), ("maths", 13, 14)]
    courses += [("film", 17, 18)]
    print(Counter(give_rooms(courses).values()).most_common(1))
```

</details>
