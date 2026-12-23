---
title: Intervals and Reach
kind: technique
description: Meetings, boards, shifts, jumps. Along a line, two ideas solve nearly everything. Do what cannot be avoided, and do it as late as possible, or go as far as you can. The rest is choosing the right order.
level: Intermediate
time: 45 min
prereqs:
  - /algorithms/greedy/proving/
next:
  - /algorithms/greedy/the-right-order/
---

## The problem

Six boards lie on a wall, partly on top of each other. A nail holds every board that it goes through, however many there are. How few nails do you need?

```text
1 ───────────────── 6
    2 ─────── 4
        3 ─────── 5
                5 ─────────────── 9
                            8 ─────────────── 12
                                        11 ─────────── 14
```

Most people begin at the place where the most boards meet. That sounds clever, and here it even works. In general, it is wrong. The right rule does not look for the crowd. It looks for the board that is **most urgent**.

## Building the idea

### Step 1: What cannot be avoided?

Every board needs a nail. So look at the one that **ends first**: the board from 2 to 4. It needs a nail somewhere between 2 and 4, no matter what else you plan.

Where exactly? At 2, at 3, or at 4? No other board ends before 4. So every board that a nail at 2 or 3 goes through is still there at 4. The other way round is not true. A board could begin only at 4. So **4 is at least as good as every other place**, and you will never regret it.

The nail at 4 holds three boards: 1 to 6, 2 to 4 and 3 to 5.

### Step 2: The next one

Forget the boards that are held. Which of the others ends first? 5 to 9. So the next nail goes to **9**, and it also holds 8 to 12. What is left is 11 to 14, with a nail at **14**. Three nails.

And it cannot be done with fewer. There is a [ceiling](/algorithms/greedy/proving/): the boards 2 to 4, 5 to 9 and 11 to 14 do not touch each other anywhere, so no nail can hold two of them.

> **Do what cannot be avoided, and do it as late as possible.**

### Step 3: No gaps

A shop has to be open from **8 to 20**. These people offer to come: 8 to 11, 8 to 10, 9 to 13, 10 to 15, 12 to 16, 14 to 20, and 17 to 20. How few of them do you need, without any gap?

What cannot be avoided? Somebody has to be there at 8. Two people can do that, and you take the one who **stays longer**: 8 to 11.

Now somebody has to take over by 11 at the latest. Two people could: 9 to 13, and 10 to 15. Again, take the one who stays longer. And by 15, there are 12 to 16 and 14 to 20. That makes three.

The rule: **of all who begin in time, take the one who stays longest.** Why is it right? It is a race. After each person, nobody else's plan is ever further than yours.

### Step 4: A wave

You cross a river on stones. On each stone is written how far you can jump from there *at most*: `2 3 1 1 4 1 1 0`. How few jumps does it take to the last one?

"Always as far as possible" takes you to the stones 2, 3, 4 and 7. That is four jumps, and three are enough. So this rule is dead.

Let us ask dynamic programming. For each stone, look back at all the stones that can reach it:

```text
stone:           0   1   2   3   4   5   6   7
longest jump:    2   3   1   1   4   1   1   0
fewest jumps:    0   1   1   2   2   3   3   3
```

Look at the last row for a while. **It never goes down.** So it consists of blocks: with one jump you can stand on stone 1 or 2, with two on 3 or 4, with three on 5 to 7. If you know where each block ends, you know everything.

So do not decide *where* you jump. Keep a **wave**: all stones that you can be on after one jump. While you walk through them, remember how far one more jump could take you from any of them. When the wave is used up, that is the end of the next one.

```text
0 jumps:    stone  0                 from here, one more jump gets to 2
1 jump:     stones 1 to 2            from here, one more jump gets to 4
2 jumps:    stones 3 to 4            from here, one more jump gets to 7
3 jumps:    stones 5 to 7            the goal is in it
```

The whole table has shrunk to two numbers: the end of this wave, and the end of the next one.

This is a trick for experts, and it works more often than you would think. **Write the slow table first, print it, and look for a pattern.** Rows that only go up are an invitation to be greedy.

### Step 5: One failure rules out many

Five filling stations stand in a ring. They have 4, 2, 1, 5 and 3 litres. The way to the next one takes 3, 2, 3, 2 and 5 litres. Your tank is empty. At which station do you begin, if you want to get round?

You could try all of them, and drive one round each time. But begin at station 0, and look what happens:

```text
station        in the tank when you arrive        filled up        needed to go on
   0                      0                           4                  3
   1                      1                           3                  2
   2                      1                           2                  3          stuck
```

You get stuck on the way to station 3. Would it have been better to begin at station 1 or 2? No. When you came there, your tank was empty or *better* than empty. If you did not make it with that, nobody makes it with less.

So one failure removes stations 0, 1 and 2 at once. Begin again at the next station, number 3, with an empty tank. From there, you get to the end of the row.

And will you get past stations 0, 1 and 2 as well, at the end of the round? Yes, if there is enough petrol in the whole ring. Here, it is 15 litres for ways of 15. So whatever was missing on the first part is left over on the second one. That is why you walk along the row only once.

### Step 6: By what do I sort?

These questions look alike, and have different answers. It is worth keeping the table.

| Question | Sort by | Rule |
| --- | --- | --- |
| As many meetings as possible in one room | the end | take the next one that fits |
| As few nails as possible | the end | a nail at the *end* of the first board without one |
| As few people as possible, no gaps | the beginning | of all who begin in time, the one who stays longest |
| As few rooms as possible | the beginning | open a new one only if all are taken |
| Join everything that overlaps | the beginning | make the last one longer, or begin a new one, see [Intervals](/algorithms/lists/intervals/) |
| As much *money* as possible in one room | the end | no rule: [take it or leave it](/algorithms/dynamic-programming/along-a-line/) |

### Step 7: Seen from another side

**The lazy one wins.** Imagine somebody who does nothing until they *have to*. They walk along the wall from left to right with a hammer. At every board that begins, they shrug. Only when a board is about to end, and has no nail yet, they have to do something. They put a nail in, and are lucky: by now, as many boards as possible have begun, and all of them are held at the same time.

On the stones, it is the same. The lazy one does not count a jump until the wave is used up. *Wait until you are forced to act, and then do what lets you wait the longest.* If a problem lies on a line, try this first.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The nails | The jumps |
| --- | --- | --- |
| Rule | a nail at the end of the board that ends first and is not held yet | when the wave is used up, jump, up to the furthest place seen |
| Why it is safe | every board that is hit earlier is still there at its end | after the same number of jumps, nobody is further |
| What is left | the boards without a nail | the same question from the next wave on |
| Tested | against a ceiling: boards that do not touch | on 2,000 paths, against the table |
| Cost | sorting, `O(n log n)` | `O(n)` |

</div>

## What people get wrong

- **"The place with the most boards first."** Take the boards 1 to 2, 1 to 5, 2 to 6, 4 to 9, 5 to 8 and 8 to 9. The crowd is at 5, with four boards. After that, 1 to 2 and 8 to 9 need a nail each, which makes three. Two are enough, at 2 and at 8.
- **"The longest shift first."** For 8 to 14, the shift from 9 to 13 is the longest. Then you need two more for the rest. 8 to 11 and 11 to 14 would have been enough.
- **"Always jump as far as you can."** What counts is how far the *next* jump goes from there.
- **"By the beginning or by the end, that hardly matters."** It decides whether the rule is right. See Step 6.
- **"Do 8 to 11 and 11 to 13 collide?"** Rooms: no. Nails: yes, a nail at 11 holds both. Decide it before you write `<` or `<=`.

## Try it yourself

{% include viz.html type="reach" %}

1. Solve it **with a table**. Read the last row aloud. Do you see the blocks?
2. Now the **greedy** way. When exactly is a jump counted?
3. Enter `3, 2, 1, 0, 4`. How does the wave notice that nobody can get across?
4. Find numbers for which every stone needs a wave of its own.

## In code

The nails, and the shifts without a gap.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Interval = tuple[int, int]  # both ends belong to it


def nails(boards: list[Interval]) -> list[int]:
    """The fewest points so that every interval has one in it."""
    points: list[int] = []
    for left, right in sorted(boards, key=lambda b: b[1]):
        if not points or points[-1] < left:  # the last nail misses this board
            points.append(right)  # as late as this board allows
    return points


def cover(shifts: list[Interval], start: int, goal: int) -> list[Interval] | None:
    """The fewest intervals that leave no gap between start and goal."""
    shifts, chosen, i = sorted(shifts), [], 0
    while start < goal:
        best = None
        while i < len(shifts) and shifts[i][0] <= start:  # all that begin in time
            if best is None or shifts[i][1] > best[1]:
                best = shifts[i]
            i += 1
        if best is None or best[1] <= start:
            return None  # a gap that nobody can fill
        chosen.append(best)
        start = best[1]
    return chosen


def show(intervals: list[Interval]) -> str:
    return " ".join(f"{a}-{b}" for a, b in intervals)


if __name__ == "__main__":
    print("nails at", *nails([(1, 6), (2, 4), (5, 9), (8, 12), (11, 14), (3, 5)]))
    shifts = [(8, 11), (8, 10), (9, 13), (10, 15), (12, 16), (14, 20), (17, 20)]
    print("cover 8 to 20:", show(cover(shifts, 8, 20)))
    print("without 14-20:", cover([s for s in shifts if s != (14, 20)], 8, 20) or "there is a gap")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Interval = (u32, u32); // both ends belong to it

/// The fewest points so that every interval has one in it.
fn nails(boards: &[Interval]) -> Vec<u32> {
    let mut sorted = boards.to_vec();
    sorted.sort_by_key(|b| b.1);
    let mut points: Vec<u32> = vec![];
    for (left, right) in sorted {
        if points.last().is_none_or(|&last| last < left) {
            // the last nail misses this board
            points.push(right); // as late as this board allows
        }
    }
    points
}

/// The fewest intervals that leave no gap between start and goal.
fn cover(shifts: &[Interval], mut start: u32, goal: u32) -> Option<Vec<Interval>> {
    let (mut sorted, mut chosen, mut i) = (shifts.to_vec(), vec![], 0);
    sorted.sort();
    while start < goal {
        let mut best = (0, start);
        while i < sorted.len() && sorted[i].0 <= start {
            // all that begin in time
            if sorted[i].1 > best.1 {
                best = sorted[i];
            }
            i += 1;
        }
        if best.1 == start {
            return None; // a gap that nobody can fill
        }
        chosen.push(best);
        start = best.1;
    }
    Some(chosen)
}

fn show(plan: Option<Vec<Interval>>) -> String {
    let Some(plan) = plan else {
        return "there is a gap".to_string();
    };
    let parts: Vec<String> = plan.iter().map(|(a, b)| format!("{a}-{b}")).collect();
    parts.join(" ")
}

fn main() {
    let points = nails(&[(1, 6), (2, 4), (5, 9), (8, 12), (11, 14), (3, 5)]);
    let points: Vec<String> = points.iter().map(|p| p.to_string()).collect();
    println!("nails at {}", points.join(" "));
    let mut shifts = vec![
        (8, 11),
        (8, 10),
        (9, 13),
        (10, 15),
        (12, 16),
        (14, 20),
        (17, 20),
    ];
    println!("cover 8 to 20: {}", show(cover(&shifts, 8, 20)));
    shifts.retain(|&s| s != (14, 20));
    println!("without 14-20: {}", show(cover(&shifts, 8, 20)));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import (
	"fmt"
	"slices"
	"strings"
)

type interval struct{ left, right int } // both ends belong to it

// nails returns the fewest points so that every interval has one in it.
func nails(boards []interval) (points []int) {
	sorted := slices.Clone(boards)
	slices.SortFunc(sorted, func(a, b interval) int { return a.right - b.right })
	for _, b := range sorted {
		if len(points) == 0 || points[len(points)-1] < b.left { // the last nail misses this board
			points = append(points, b.right) // as late as this board allows
		}
	}
	return points
}

// cover returns the fewest intervals that leave no gap between start and goal, or nil.
func cover(shifts []interval, start, goal int) (chosen []interval) {
	sorted, i := slices.Clone(shifts), 0
	slices.SortFunc(sorted, func(a, b interval) int { return a.left - b.left })
	for start < goal {
		best := interval{right: start}
		for ; i < len(sorted) && sorted[i].left <= start; i++ { // all that begin in time
			if sorted[i].right > best.right {
				best = sorted[i]
			}
		}
		if best.right == start {
			return nil // a gap that nobody can fill
		}
		chosen = append(chosen, best)
		start = best.right
	}
	return chosen
}

func show(plan []interval) string {
	if plan == nil {
		return "there is a gap"
	}
	var parts []string
	for _, s := range plan {
		parts = append(parts, fmt.Sprintf("%d-%d", s.left, s.right))
	}
	return strings.Join(parts, " ")
}

func main() {
	points := nails([]interval{{1, 6}, {2, 4}, {5, 9}, {8, 12}, {11, 14}, {3, 5}})
	fmt.Println("nails at", strings.Trim(fmt.Sprint(points), "[]"))
	shifts := []interval{{8, 11}, {8, 10}, {9, 13}, {10, 15}, {12, 16}, {14, 20}, {17, 20}}
	fmt.Println("cover 8 to 20:", show(cover(shifts, 8, 20)))
	shifts = slices.DeleteFunc(shifts, func(s interval) bool { return s == interval{14, 20} })
	fmt.Println("without 14-20:", show(cover(shifts, 8, 20)))
}
```

{% endraw %}

</div>
</div>

```text
nails at 4 9 14
cover 8 to 20: 8-11 10-15 14-20
without 14-20: there is a gap
```

## Put it to work

### Jumps, and a ring of filling stations

The first function is the table that looks back, the second one is the wave. They are compared on 2,000 random paths.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def fewest_jumps_table(jumps: list[int]) -> int | None:
    """The dynamic program: for each stone, look at all the stones that reach it."""
    table = [0]
    for here in range(1, len(jumps)):
        ways = [table[j] for j in range(here) if j + jumps[j] >= here and table[j] is not None]
        table.append(1 + min(ways) if ways else None)
    return table[-1]


def fewest_jumps(jumps: list[int]) -> int | None:
    """One number is enough: how far could one more jump take me?"""
    count = end = furthest = 0  # with `count` jumps I can stand anywhere up to `end`
    for here in range(len(jumps) - 1):
        furthest = max(furthest, here + jumps[here])
        if here == end:  # all the stones of this wave are used up
            if furthest == here:
                return None
            count, end = count + 1, furthest
    return count


def start_of_the_ring(petrol: list[int], needed: list[int]) -> int | None:
    """Drive round a ring of stations. Where to start, with an empty tank?"""
    if sum(petrol) < sum(needed):
        return None
    start = tank = 0
    for here in range(len(petrol)):
        tank += petrol[here] - needed[here]
        if tank < 0:  # stuck: nobody who starts between `start` and here gets past here
            start, tank = here + 1, 0
    return start


if __name__ == "__main__":
    for jumps in ([2, 3, 1, 1, 4, 1, 1, 0], [3, 2, 1, 0, 4]):
        count = fewest_jumps(jumps)
        assert count == fewest_jumps_table(jumps)
        print(*jumps, "->", "nobody gets across" if count is None else f"{count} jumps")
    print("start at station", start_of_the_ring([4, 2, 1, 5, 3], [3, 2, 3, 2, 5]))
    x = 1
    for _ in range(2000):
        jumps = []
        for _ in range(12):
            # home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647
            jumps.append(x // 1000 % 4)
        assert fewest_jumps(jumps) == fewest_jumps_table(jumps)
    print("the wave and the table agree on 2000 random paths")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The dynamic program: for each stone, look at all the stones that reach it.
fn fewest_jumps_table(jumps: &[usize]) -> Option<u32> {
    let mut table = vec![Some(0)];
    for here in 1..jumps.len() {
        let ways = (0..here)
            .filter(|&j| j + jumps[j] >= here)
            .filter_map(|j| table[j]);
        table.push(ways.min().map(|fewest| fewest + 1));
    }
    table[jumps.len() - 1]
}

/// One number is enough: how far could one more jump take me?
fn fewest_jumps(jumps: &[usize]) -> Option<u32> {
    let (mut count, mut end, mut furthest) = (0, 0, 0); // with `count` jumps I can stand up to `end`
    for here in 0..jumps.len() - 1 {
        furthest = furthest.max(here + jumps[here]);
        if here == end {
            // all the stones of this wave are used up
            if furthest == here {
                return None;
            }
            count += 1;
            end = furthest;
        }
    }
    Some(count)
}

/// Drive round a ring of stations. Where to start, with an empty tank?
fn start_of_the_ring(petrol: &[i32], needed: &[i32]) -> Option<usize> {
    if petrol.iter().sum::<i32>() < needed.iter().sum() {
        return None;
    }
    let (mut start, mut tank) = (0, 0);
    for here in 0..petrol.len() {
        tank += petrol[here] - needed[here];
        if tank < 0 {
            // stuck: nobody who starts between `start` and here gets past here
            (start, tank) = (here + 1, 0);
        }
    }
    Some(start)
}

fn main() {
    for jumps in [vec![2, 3, 1, 1, 4, 1, 1, 0], vec![3, 2, 1, 0, 4]] {
        let words: Vec<String> = jumps.iter().map(|j| j.to_string()).collect();
        let count = fewest_jumps(&jumps);
        assert_eq!(count, fewest_jumps_table(&jumps));
        let answer = count.map_or("nobody gets across".to_string(), |c| format!("{c} jumps"));
        println!("{} -> {answer}", words.join(" "));
    }
    let start = start_of_the_ring(&[4, 2, 1, 5, 3], &[3, 2, 3, 2, 5]);
    println!("start at station {}", start.unwrap());
    let mut x = 1u64;
    for _ in 0..2000 {
        let mut jumps = vec![];
        for _ in 0..12 {
            // home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647;
            jumps.push((x / 1000 % 4) as usize);
        }
        assert_eq!(fewest_jumps(&jumps), fewest_jumps_table(&jumps));
    }
    println!("the wave and the table agree on 2000 random paths");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import (
	"fmt"
	"strings"
)

const never = -1

// fewestJumpsTable is the dynamic program: for each stone, look at all the stones that reach it.
func fewestJumpsTable(jumps []int) int {
	table := make([]int, len(jumps))
	for here := 1; here < len(jumps); here++ {
		table[here] = never
		for j := range here {
			if j+jumps[j] >= here && table[j] != never && (table[here] == never || table[j]+1 < table[here]) {
				table[here] = table[j] + 1
			}
		}
	}
	return table[len(jumps)-1]
}

// fewestJumps needs one number only: how far could one more jump take me?
func fewestJumps(jumps []int) int {
	count, end, furthest := 0, 0, 0 // with count jumps I can stand anywhere up to end
	for here := range len(jumps) - 1 {
		furthest = max(furthest, here+jumps[here])
		if here == end { // all the stones of this wave are used up
			if furthest == here {
				return never
			}
			count, end = count+1, furthest
		}
	}
	return count
}

// startOfTheRing drives round a ring of stations. Where to start, with an empty tank?
func startOfTheRing(petrol, needed []int) int {
	start, tank, total := 0, 0, 0
	for here := range petrol {
		tank += petrol[here] - needed[here]
		total += petrol[here] - needed[here]
		if tank < 0 { // stuck: nobody who starts between start and here gets past here
			start, tank = here+1, 0
		}
	}
	if total < 0 {
		return never
	}
	return start
}

func main() {
	for _, jumps := range [][]int{{2, 3, 1, 1, 4, 1, 1, 0}, {3, 2, 1, 0, 4}} {
		count := fewestJumps(jumps)
		if count != fewestJumpsTable(jumps) {
			panic("they disagree")
		}
		answer := "nobody gets across"
		if count != never {
			answer = fmt.Sprint(count, " jumps")
		}
		fmt.Println(strings.Trim(fmt.Sprint(jumps), "[]"), "->", answer)
	}
	fmt.Println("start at station", startOfTheRing([]int{4, 2, 1, 5, 3}, []int{3, 2, 3, 2, 5}))
	x := 1
	for range 2000 {
		var jumps []int
		for range 12 {
			// home-made random numbers, the same in all three languages
			x = x * 48271 % 2147483647
			jumps = append(jumps, x/1000%4)
		}
		if fewestJumps(jumps) != fewestJumpsTable(jumps) {
			panic("they disagree")
		}
	}
	fmt.Println("the wave and the table agree on 2000 random paths")
}
```

{% endraw %}

</div>
</div>

```text
2 3 1 1 4 1 1 0 -> 3 jumps
3 2 1 0 4 -> nobody gets across
start at station 3
the wave and the table agree on 2000 random paths
```

## How to recognise it

- **Things with a beginning and an end** on a line: times, places, lengths.
- **"As few as possible, so that every … is hit"** or "so that there is no gap".
- **"How far do I get?"**, "can I reach the end?", "how few steps?"
- **All things count the same.** As soon as one is worth more than another, look again.

## Check yourself

<details class="check">
<summary>A seventh board lies from 4 to 10. How many nails do you need now?</summary>
<p>Still three. The nail at 4 holds it as well.</p>
</details>

<details class="check">
<summary>Where in the argument for the nails is it important that the board ends <em>first</em>?</summary>
<p>If another board ended before 4, it could be hit at 2 or 3, but not at 4. Because none does, 4 is as good as all the others.</p>
</details>

<details class="check">
<summary>The person from 8 to 11 is ill. Whom does the rule take now?</summary>
<p>8 to 10, then of all who begin by 10 the one who stays longest: 10 to 15. Then 14 to 20. It is still three.</p>
</details>

<details class="check">
<summary>In a larger ring, you begin at station 0, and get stuck on the way from station 5 to station 6. Could station 3 have been the right one to begin?</summary>
<p>No. You came through station 3 with something in the tank, or at least with nothing missing, and it was not enough. With an empty tank at station 3, it is even less.</p>
</details>

<details class="check">
<summary>The row “fewest jumps” never goes down. Why is that so?</summary>
<p>If you can get to stone 5 with three jumps, you can also stop a little earlier with the last one. So stone 4 never needs more than stone 5.</p>
</details>

## Practice

First say what cannot be avoided, or why nobody can overtake you. The solutions begin with the reasons.

1. **Every letter in one piece.** Cut `banana-split` into as many pieces as possible, so that no letter occurs in two different pieces. How long are they? (1 5 1 1 1 1 1 1)
2. **Can you get there?** Jumps as above: `2 0 1 1 0`, and `2 1 0 3`. (yes, no)
3. **Water for the garden.** A garden bed goes from 0 to 7. At each metre there is a tap, and it waters 1, 2, 1, 0, 2, 1, 0 and 1 metres to both sides. How few taps must be open? (3)
4. **Rooms.** How many rooms do the six groups from [Greedy from Zero](/algorithms/greedy/from-zero/) need, if you only count how many are there at the same time? (3)
5. **Street lamps.** Houses stand at 1, 2, 6, 7, 11 and 20. A lamp lights 3 metres to both sides, and may stand anywhere. How few are enough? (3)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The first piece has to go to the <em>last</em> b. But other letters are on the way, and they may go further.</p>
<p><strong>2.</strong> One number is enough: the furthest stone that anybody can reach.</p>
<p><strong>3.</strong> These are the shifts without a gap.</p>
<p><strong>4.</strong> Walk along the day. At each beginning, one more. At each end, one less.</p>
<p><strong>5.</strong> The first house that is dark needs a lamp. As far to the right as it allows.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions, and the reasons</summary>

1. **Letters.** What cannot be avoided: the first piece goes at least to the last place of its first letter, and to the last place of every other letter that is in it by then. As soon as nothing pulls it further, cut. If you cut later, you only lose pieces.
2. **Jumps.** Whoever can reach a stone can also stop on every stone before it. So one number says everything, namely the furthest stone so far.
3. **Taps.** Somebody has to water the first dry place. Of all the taps that do, take the one whose water goes the furthest. After the same number of taps, nobody is further.
4. **Rooms.** At the fullest moment, every group that is there needs a room of its own. That is the ceiling. And you reach it, because a new room is opened only if all others are taken.
5. **Lamps.** The first dark house needs a lamp, at most 3 metres to its right. Put it exactly there. Whatever a lamp further to the left could do for the other dark houses, this one does as well.

```python
def label_pieces(text: str) -> list[int]:  # 1. each letter in one piece only
    last = {letter: i for i, letter in enumerate(text)}
    sizes, start, end = [], 0, 0
    for i, letter in enumerate(text):
        end = max(end, last[letter])
        if i == end:
            sizes.append(i + 1 - start)
            start = i + 1
    return sizes


def can_reach(jumps: list[int]) -> bool:  # 2.
    furthest = 0
    for here, jump in enumerate(jumps):
        if here > furthest:
            return False
        furthest = max(furthest, here + jump)
    return True


def taps(reach: list[int]) -> int | None:  # 3. tap i waters i - reach[i] to i + reach[i]
    n = len(reach) - 1
    far = [0] * (n + 1)
    for i, r in enumerate(reach):
        left = max(0, i - r)
        far[left] = max(far[left], min(n, i + r))
    count = end = furthest = 0
    for here in range(n):
        furthest = max(furthest, far[here])
        if here == end:
            if furthest == here:
                return None
            count, end = count + 1, furthest
    return count


def rooms(meetings: list[tuple[int, int]]) -> int:  # 4. how many at the same time, at worst?
    events = sorted([(s, 1) for s, _ in meetings] + [(e, -1) for _, e in meetings])
    now = most = 0
    for _, change in events:
        now += change
        most = max(most, now)
    return most


def lamps(houses: list[int], reach: int) -> int:  # 5. a lamp as far to the right as the first dark house allows
    count, lit = 0, -1
    for house in sorted(houses):
        if house > lit:
            count, lit = count + 1, house + 2 * reach
    return count


if __name__ == "__main__":
    print(label_pieces("banana-split"))  # [1, 5, 1, 1, 1, 1, 1, 1]
    print(can_reach([2, 0, 1, 1, 0]), can_reach([2, 1, 0, 3]))  # True False
    print(taps([1, 2, 1, 0, 2, 1, 0, 1]))  # 3
    print(rooms([(8, 17), (9, 12), (11, 13), (12, 15), (14, 16), (15, 18)]))  # 3
    print(lamps([1, 2, 6, 7, 11, 20], 3))  # 3
```

</details>
