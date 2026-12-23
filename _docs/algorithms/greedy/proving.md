---
title: Why a Rule Always Works
kind: technique
description: You need no mathematics for this. Somebody brings their best plan, and you turn it into yours, step by step, without making it worse. There are only a few such arguments. Each of them fits into three sentences, and a handful of questions leads you to them.
level: Intermediate
time: 50 min
prereqs:
  - /algorithms/greedy/find-and-break/
next:
  - /algorithms/greedy/does-it-always-work/
---

## The problem

On the last page, two rules survived the hunt: "ends first" and "fewest conflicts". One of them is right. The other one is wrong, on a day that no test had found.

So what makes them different? Not the number of tests. It is a **reason**, and it has to hold for every day that there can ever be.

In books, such a reason is called a *proof*, and many people skip this part because the word sounds like formulas. It is nothing like that. It is an argument with a stubborn person who says: "I have a better plan than you." You do not know their plan. You have to convince them all the same.

People who are good at this seem to *feel* whether a rule is right, and we call that intuition. But it is the same argument. They have only made it so often that it has become fast. So you can train it.

## Building the idea

### Step 1: Somebody brings a plan

The meetings of the day are 8 to 11, 9 to 12, 11 to 14, 12 to 15, 13 to 16, 15 to 18 and 16 to 19.

```text
you ("ends first"):     8-11    11-14    15-18
somebody else:          9-12    13-16    16-19
```

Is their plan better? Do not count yet. Pretend that you cannot see how long it is. You want an argument that works against *any* plan.

### Step 2: The first difference

Go from left to right, to the first place where the two are different. You have 8 to 11, they have 9 to 12.

Offer them a swap: "Take my 8 to 11 instead of your 9 to 12." Will they lose anything?

- **Is their plan still possible?** Yes. You took the meeting that *ends first of all*, so yours ends no later than theirs. Whatever comes next in their plan still fits.
- **Is it worse?** No. One meeting for one meeting.

They have no reason to say no.

### Step 3: Again and again

```text
their plan at first:    9-12    13-16    16-19
swap the first:         8-11    13-16    16-19
swap the second:        8-11    11-14    16-19
swap the third:         8-11    11-14    15-18     this is your plan
```

They are holding *your* plan now. And on the whole way, it has never lost a meeting. So their plan was not better than yours.

Could they have had a fourth one at the end? No. After your last meeting, nothing fits any more, or you would have taken it. That is all. It is the complete proof.

### Step 4: The form to fill in

This argument is called the **swap**, or *exchange argument*. It always has the same four sentences:

<div class="callout callout-tip" markdown="1">

**The swap.** Take any best plan, and go to the first place where it is different from mine.

1. Put my choice there instead of theirs.
2. The plan is still **allowed**, because …
3. The plan is **not worse**, because …
4. What is left is the same problem, only smaller. So repeat it, until both plans are the same.

</div>

The work is in the two "because". And at least one of them has to be *your rule*. Look: "it still fits, because mine **ends first**". Exactly there, the rule was needed.

### Step 5: What it looks like when it fails

Now try the same with the coins 1, 3 and 4, and the rule "the largest first". Somebody pays 6 as 3 + 3. Swap their first coin for your 4. That makes 4 + 3 = 7. Not allowed. So they also have to change the second 3 into 1 + 1. Then it is 4 + 1 + 1, three coins instead of two. It is *worse*.

The proof breaks, and it breaks **exactly at the place where the rule is wrong**. That is the best thing about proofs: if they fail, they hand you the counterexample.

And "fewest conflicts"? Somebody has 3 to 6 and then 6 to 9, and you swap in 5 to 7. Now 6 to 9 no longer fits. "It is still allowed, because …" and there is nothing to say. *It has few conflicts* is no help here.

With euros, it works. Somebody pays 10 euros or more with nothing but 1s, 2s and 5s. Then they have two 5s, or 2 + 2 + 1, or 1 + 1, or 2 + 2 + 2. Two 5s can become a 10, 2 + 2 + 1 can become a 5, 1 + 1 can become a 2, and 2 + 2 + 2 can become 5 + 1. Each time, it gets *better*. If nothing of that is possible any more, they have at most 9 euros. So the best way always uses the ten.

### Step 6: Always ahead

There is a second argument, for problems where something grows step by step. Your car gets 400 km far. The stations are at 100, 250, 390, 510, 700, 790 and 950 km, and the goal is at 1,100. You always drive to the **last station that you can reach**: 390, then 790, then the goal.

Think of a race against somebody else.

- **After one stop,** nobody can be further than you are, because 390 is the last one that anybody can reach.
- **After two stops,** nobody can be further either. They started the second leg at your place or *behind* you, with the same tank.
- And so on. After the same number of stops, nobody is ever ahead of you.

So nobody arrives with fewer stops. This is called **staying ahead**. You do not swap anything. You show that nobody can overtake.

### Step 7: The ceiling

The third argument is the shortest one, if it works. Do not compare yourself with anybody. Find a **limit that nobody can beat**, and show that you reach it.

- 1,100 km with 400 km per tank: that takes at least three legs, so at least two stops. You have two. Done.
- How many rooms do you need, so that all six groups from [Greedy from Zero](/algorithms/greedy/from-zero/) can meet today? Between 14 and 15 o'clock, three of them are there at the same time: 8 to 17, 12 to 15 and 14 to 16. So nobody can do it with fewer than three rooms. Now the rule: go through the groups in the order in which they *begin*, and open a new room only if all others are taken. It uses three. Done.

The second one is even true for every day. When you open a third room, the other two are taken *at that moment*. So three groups are there at the same time, and nobody could do with less. (Here the order counts. If you go through them in the order in which they *end*, you may open too many: 0 to 1, 0 to 2, 2 to 3 and 1 to 4 would get three rooms instead of two.)

### Step 8: Which one?

Before all three, ask a question that is so simple that most people forget it: **is there a choice at all?** Sometimes, only one thing is possible. Then everybody has to do it, you too, and there is nothing to compare. This is called **forced**.

| Argument | It fits if | You show |
| --- | --- | --- |
| **Forced** | there is only one way to go on | everybody has to do the same |
| **The swap** | the solution is a selection, or an order | one more piece of mine makes your plan no worse |
| **Always ahead** | something grows from step to step, such as distance or time | after the same number of steps, nobody is further |
| **The ceiling** | there is a natural limit: the busiest moment, the total divided by the size | nobody can beat the limit, and I reach it |

### Step 9: The questions that write it for you

To read an argument is easy. To stand in front of an empty page is not. So do not look for beautiful sentences. Ask questions, and write down the answers. The answers *are* the argument.

Take the biscuits from [Greedy from Zero](/algorithms/greedy/from-zero/). Each child wants a biscuit of at least some size, and as many children as possible should be happy. **The rule:** always give a child the *smallest* biscuit that is enough. One of the children is Mia. The smallest biscuit that is enough for Mia is called B. Now somebody comes with another plan.

| The question | The answer |
| --- | --- |
| Is there a choice at all? | Yes. A larger biscuit would be enough for Mia, too |
| Where is my choice in their plan? | In their plan, Mia has another biscuit that is enough, X, or no biscuit that is enough. And B is with another child, or still in the box |
| I put my choice in. What goes out for it? | I give B to Mia, and X goes to the place where B was |
| Who notices? | Mia, and the child who had B. Nobody else |
| Is anybody worse off? | Not Mia, because B is enough. The other child now has X instead of B. But X was enough for Mia, and B is the **smallest one** that is enough. So X is not smaller than B, and this child is still happy |
| And if there was no X? | Then Mia is happy now, and the other child perhaps not any more. One for one, so not fewer children are happy than before |
| And now? | Mia and B are done. The same again with the other children, until their plan is my plan |

Now cover the left side, and read only the right one from top to bottom. It is complete. You have not needed a clever idea, only seven questions. And they do not speak of biscuits, so you can ask them about every other rule, too.

(By the way: is there anything in it about *which* child comes first? No. So the order of the children does not matter here at all. A good argument often tells you more than you have asked for.)

For the other two pictures, the questions are these:

- **Always ahead.** What does "ahead" mean here: further, earlier, more left over? Can anybody be ahead after the first step? If somebody is *not* ahead, can one single step change that?
- **The ceiling.** What can nobody avoid, whatever they do? Do I reach exactly that? (If you do not find it, look at the moments at which your rule had to begin something new: a new room, a new bag, a new trip. Why did it have to?)

The next page is a [workshop](/algorithms/greedy/does-it-always-work/) for these questions. It begins very gently: at first, only one sentence is missing.

### Step 10: Seen from another side

**A bet.** "I bet that nobody beats me. Bring me the best plan in the world. I will change it, one piece at a time, and after each change you may check that you have lost nothing. In the end you are holding my plan in your hands." If you can win this bet against *everybody*, your rule is right. If there is one single person against whom you get stuck, look at their plan closely. It is probably the counterexample.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | Is my rule right? |
| --- | --- |
| Compare with | any best plan, not only with one that you know |
| Forced? | is there a choice at all? If not, you are done |
| Swap | where is my choice in their plan? I put it in. Who notices? Still allowed, because … Not worse, because … |
| Or ahead | after the same number of steps, nobody is further, because … |
| Or ceiling | nobody can beat this limit, because … And I reach it |
| Check | one "because" has to be the rule itself |
| It fails | look at the place where it fails. There is the counterexample |

</div>

## What people get wrong

- **"Look, it works for this example."** An example can destroy a rule. It can never prove one.
- **"Let the best plan begin with my choice."** That is what you want to show, so you may not assume it. Begin with a plan that does *not*.
- **"I have to show that mine is the only best plan."** There may be many. It is enough that none is better.
- **"My proof works, but it never mentions the rule."** Then it would prove every other rule too, also the wrong ones. There is a mistake in it.
- **"It is obvious."** "The fewest conflicts first" was obvious, too.

## Try it yourself

{% include viz.html type="exchange" %}

1. Follow the three swaps. Each time, ask yourself both questions: still allowed? Not worse?
2. Enter the plan `9-12, 12-15, 16-19`. What changes?
3. Now try to win. Can you find any plan that does not turn into the greedy one?

## In code

A program cannot prove the rule for all days. But it can check **the proof**. For 500 random days, it takes *every* best plan, does the swaps, and checks after each one that the plan is still allowed. If your "because" is wrong, it stops here.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import combinations

Meeting = tuple[int, int]  # start, end


def ends_first(meetings: list[Meeting]) -> list[Meeting]:
    chosen, free_from = [], 0
    for start, end in sorted(meetings, key=lambda m: (m[1], m[0])):
        if start >= free_from:
            chosen.append((start, end))
            free_from = end
    return chosen


def is_valid(plan: list[Meeting]) -> bool:
    return all(before[1] <= after[0] for before, after in zip(plan, plan[1:]))


def show(plan: list[Meeting]) -> str:
    return " ".join(f"{start}-{end}" for start, end in plan)


def morph(plan: list[Meeting], greedy: list[Meeting], tell: bool = False) -> None:
    """Turns ANY best plan into the greedy one, one swap at a time, and checks each step."""
    for i in range(len(plan)):
        if plan[i] != greedy[i]:
            old, plan[i] = plan[i], greedy[i]
            assert is_valid(plan), "the swap broke the plan, so the proof is wrong"
            if tell:
                print(f"swap {old[0]}-{old[1]} for {greedy[i][0]}-{greedy[i][1]}: {show(plan)}")
    assert plan == greedy  # and nothing more would have fitted


if __name__ == "__main__":
    day = [(8, 11), (9, 12), (11, 14), (12, 15), (13, 16), (15, 18), (16, 19)]
    greedy, plan = ends_first(day), [(9, 12), (13, 16), (16, 19)]
    print("greedy:", show(greedy))
    print("another best plan:", show(plan))
    morph(plan, greedy, tell=True)

    x, morphed = 1, 0
    for _ in range(500):
        some = set()
        for _ in range(8):
            # home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647
            start = x // 1000 % 12
            some.add((start, start + 1 + x // 100000 % 5))
        greedy = ends_first(list(some))
        for plan in combinations(sorted(some), len(greedy)):
            if is_valid(list(plan)):
                morph(list(plan), greedy)
                morphed += 1
        # no valid plan is larger
        assert not any(is_valid(list(plan)) for plan in combinations(sorted(some), len(greedy) + 1))
    print(f"{morphed} best plans of 500 random days, and all of them could be turned into greedy")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeSet;

type Meeting = (u32, u32); // start, end

fn ends_first(meetings: &[Meeting]) -> Vec<Meeting> {
    let mut sorted = meetings.to_vec();
    sorted.sort_by_key(|m| (m.1, m.0));
    let (mut chosen, mut free_from) = (vec![], 0);
    for (start, end) in sorted {
        if start >= free_from {
            chosen.push((start, end));
            free_from = end;
        }
    }
    chosen
}

fn is_valid(plan: &[Meeting]) -> bool {
    plan.windows(2).all(|pair| pair[0].1 <= pair[1].0)
}

fn show(plan: &[Meeting]) -> String {
    let parts: Vec<String> = plan.iter().map(|(s, e)| format!("{s}-{e}")).collect();
    parts.join(" ")
}

/// Turns ANY best plan into the greedy one, one swap at a time, and checks each step.
fn morph(mut plan: Vec<Meeting>, greedy: &[Meeting], tell: bool) {
    for i in 0..plan.len() {
        if plan[i] != greedy[i] {
            let old = std::mem::replace(&mut plan[i], greedy[i]);
            assert!(
                is_valid(&plan),
                "the swap broke the plan, so the proof is wrong"
            );
            if tell {
                println!(
                    "swap {}-{} for {}-{}: {}",
                    old.0,
                    old.1,
                    greedy[i].0,
                    greedy[i].1,
                    show(&plan)
                );
            }
        }
    }
    assert_eq!(plan, greedy); // and nothing more would have fitted
}

/// All ways to pick `size` of the items, in order.
fn combinations(items: &[Meeting], size: usize) -> Vec<Vec<Meeting>> {
    if size == 0 {
        return vec![vec![]];
    }
    let mut all = vec![];
    for (i, &item) in items.iter().enumerate() {
        for mut rest in combinations(&items[i + 1..], size - 1) {
            rest.insert(0, item);
            all.push(rest);
        }
    }
    all
}

fn main() {
    let day = [
        (8, 11),
        (9, 12),
        (11, 14),
        (12, 15),
        (13, 16),
        (15, 18),
        (16, 19),
    ];
    let (greedy, plan) = (ends_first(&day), vec![(9, 12), (13, 16), (16, 19)]);
    println!("greedy: {}", show(&greedy));
    println!("another best plan: {}", show(&plan));
    morph(plan, &greedy, true);

    let (mut x, mut morphed) = (1u64, 0);
    for _ in 0..500 {
        let mut some = BTreeSet::new();
        for _ in 0..8 {
            // home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647;
            let start = (x / 1000 % 12) as u32;
            some.insert((start, start + 1 + (x / 100000 % 5) as u32));
        }
        let some: Vec<Meeting> = some.into_iter().collect();
        let greedy = ends_first(&some);
        for plan in combinations(&some, greedy.len()) {
            if is_valid(&plan) {
                morph(plan, &greedy, false);
                morphed += 1;
            }
        }
        // no valid plan is larger
        assert!(!combinations(&some, greedy.len() + 1)
            .iter()
            .any(|plan| is_valid(plan)));
    }
    println!(
        "{morphed} best plans of 500 random days, and all of them could be turned into greedy"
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
	"strings"
)

type meeting struct{ start, end int }

func endsFirst(meetings []meeting) (chosen []meeting) {
	sorted := slices.Clone(meetings)
	slices.SortFunc(sorted, func(a, b meeting) int { return cmp.Or(a.end-b.end, a.start-b.start) })
	freeFrom := 0
	for _, m := range sorted {
		if m.start >= freeFrom {
			chosen = append(chosen, m)
			freeFrom = m.end
		}
	}
	return chosen
}

func isValid(plan []meeting) bool {
	for i := 1; i < len(plan); i++ {
		if plan[i-1].end > plan[i].start {
			return false
		}
	}
	return true
}

func show(plan []meeting) string {
	var parts []string
	for _, m := range plan {
		parts = append(parts, fmt.Sprintf("%d-%d", m.start, m.end))
	}
	return strings.Join(parts, " ")
}

// morph turns ANY best plan into the greedy one, one swap at a time, and checks each step.
func morph(plan, greedy []meeting, tell bool) {
	for i := range plan {
		if plan[i] != greedy[i] {
			old := plan[i]
			plan[i] = greedy[i]
			if !isValid(plan) {
				panic("the swap broke the plan, so the proof is wrong")
			}
			if tell {
				fmt.Printf("swap %d-%d for %d-%d: %s\n", old.start, old.end, greedy[i].start, greedy[i].end, show(plan))
			}
		}
	}
	if !slices.Equal(plan, greedy) { // and nothing more would have fitted
		panic("not the greedy plan")
	}
}

// combinations returns all ways to pick size of the items, in order.
func combinations(items []meeting, size int) (all [][]meeting) {
	if size == 0 {
		return [][]meeting{nil}
	}
	for i, item := range items {
		for _, rest := range combinations(items[i+1:], size-1) {
			all = append(all, append([]meeting{item}, rest...))
		}
	}
	return all
}

func main() {
	day := []meeting{{8, 11}, {9, 12}, {11, 14}, {12, 15}, {13, 16}, {15, 18}, {16, 19}}
	greedy, plan := endsFirst(day), []meeting{{9, 12}, {13, 16}, {16, 19}}
	fmt.Println("greedy:", show(greedy))
	fmt.Println("another best plan:", show(plan))
	morph(plan, greedy, true)

	x, morphed := 1, 0
	for range 500 {
		var some []meeting
		for range 8 {
			// home-made random numbers, the same in all three languages
			x = x * 48271 % 2147483647
			start := x / 1000 % 12
			some = append(some, meeting{start, start + 1 + x/100000%5})
		}
		slices.SortFunc(some, func(a, b meeting) int { return cmp.Or(a.start-b.start, a.end-b.end) })
		some = slices.Compact(some)
		greedy := endsFirst(some)
		for _, plan := range combinations(some, len(greedy)) {
			if isValid(plan) {
				morph(plan, greedy, false)
				morphed++
			}
		}
		// no valid plan is larger
		if slices.ContainsFunc(combinations(some, len(greedy)+1), isValid) {
			panic("greedy is not the best")
		}
	}
	fmt.Printf("%d best plans of 500 random days, and all of them could be turned into greedy\n", morphed)
}
```

{% endraw %}

</div>
</div>

```text
greedy: 8-11 11-14 15-18
another best plan: 9-12 13-16 16-19
swap 9-12 for 8-11: 8-11 13-16 16-19
swap 13-16 for 11-14: 8-11 11-14 16-19
swap 16-19 for 15-18: 8-11 11-14 15-18
2441 best plans of 500 random days, and all of them could be turned into greedy
```

## Put it to work

### Nobody overtakes

The same idea for the race. The program goes through all plans that reach the goal, and compares them stop by stop.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import combinations


def furthest_first(stations: list[int], goal: int, tank: int) -> list[int] | None:
    """Drive on for as long as the next station (or the goal) is still in reach."""
    stops, at = [], 0
    for here, after in zip(stations, stations[1:] + [goal]):
        if here - at > tank:
            return None  # nobody can get here
        if after - at > tank:
            stops.append(here)
            at = here
    return stops if goal - at <= tank else None


def gets_there(stops: list[int], goal: int, tank: int) -> bool:
    places = [0, *stops, goal]
    return all(b - a <= tank for a, b in zip(places, places[1:]))


if __name__ == "__main__":
    stations, goal, tank = [100, 250, 390, 510, 700, 790, 950], 1100, 400
    greedy = furthest_first(stations, goal, tank)
    print("greedy stops at", *greedy)
    behind = compared = 0
    for count in range(len(stations) + 1):
        for plan in combinations(stations, count):
            if gets_there(list(plan), goal, tank):
                compared += 1
                assert len(plan) >= len(greedy)
                # after the same number of stops, is any other driver further than greedy?
                behind += any(theirs > ours for theirs, ours in zip(plan, greedy))
    print(f"{compared} plans reach the goal, {behind} of them were ever ahead of greedy")
    legs = -(-goal // tank)  # goal divided by tank, rounded up
    print("fewest stops anybody can do:", legs - 1, "or more")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Drive on for as long as the next station (or the goal) is still in reach.
fn furthest_first(stations: &[u32], goal: u32, tank: u32) -> Option<Vec<u32>> {
    let (mut stops, mut at) = (vec![], 0);
    for (i, &here) in stations.iter().enumerate() {
        let after = *stations.get(i + 1).unwrap_or(&goal);
        if here - at > tank {
            return None; // nobody can get here
        }
        if after - at > tank {
            stops.push(here);
            at = here;
        }
    }
    (goal - at <= tank).then_some(stops)
}

fn gets_there(stops: &[u32], goal: u32, tank: u32) -> bool {
    let places = [&[0], stops, &[goal]].concat();
    places.windows(2).all(|pair| pair[1] - pair[0] <= tank)
}

fn main() {
    let (stations, goal, tank) = ([100, 250, 390, 510, 700, 790, 950], 1100, 400);
    let greedy = furthest_first(&stations, goal, tank).unwrap();
    let words: Vec<String> = greedy.iter().map(|s| s.to_string()).collect();
    println!("greedy stops at {}", words.join(" "));
    let (mut behind, mut compared) = (0, 0);
    for set in 0..1 << stations.len() {
        let plan: Vec<u32> = (0..stations.len())
            .filter(|i| set >> i & 1 == 1)
            .map(|i| stations[i])
            .collect();
        if gets_there(&plan, goal, tank) {
            compared += 1;
            assert!(plan.len() >= greedy.len());
            // after the same number of stops, is any other driver further than greedy?
            behind += plan.iter().zip(&greedy).any(|(theirs, ours)| theirs > ours) as u32;
        }
    }
    println!("{compared} plans reach the goal, {behind} of them were ever ahead of greedy");
    println!(
        "fewest stops anybody can do: {} or more",
        goal.div_ceil(tank) - 1
    );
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

// furthestFirst drives on for as long as the next station (or the goal) is still in reach.
func furthestFirst(stations []int, goal, tank int) (stops []int, ok bool) {
	at := 0
	for i, here := range stations {
		after := goal
		if i+1 < len(stations) {
			after = stations[i+1]
		}
		if here-at > tank {
			return nil, false // nobody can get here
		}
		if after-at > tank {
			stops = append(stops, here)
			at = here
		}
	}
	return stops, goal-at <= tank
}

func getsThere(stops []int, goal, tank int) bool {
	at := 0
	for _, stop := range stops {
		if stop-at > tank {
			return false
		}
		at = stop
	}
	return goal-at <= tank
}

func main() {
	stations, goal, tank := []int{100, 250, 390, 510, 700, 790, 950}, 1100, 400
	greedy, _ := furthestFirst(stations, goal, tank)
	fmt.Println("greedy stops at", strings.Trim(fmt.Sprint(greedy), "[]"))
	behind, compared := 0, 0
	for set := range 1 << len(stations) {
		var plan []int
		for i, station := range stations {
			if set>>i&1 == 1 {
				plan = append(plan, station)
			}
		}
		if !getsThere(plan, goal, tank) {
			continue
		}
		compared++
		if len(plan) < len(greedy) {
			panic("greedy is not the best")
		}
		// after the same number of stops, is any other driver further than greedy?
		for i, ours := range greedy {
			if plan[i] > ours {
				behind++
				break
			}
		}
	}
	fmt.Printf("%d plans reach the goal, %d of them were ever ahead of greedy\n", compared, behind)
	legs := (goal + tank - 1) / tank // goal divided by tank, rounded up
	fmt.Println("fewest stops anybody can do:", legs-1, "or more")
}
```

</div>
</div>

```text
greedy stops at 390 790
60 plans reach the goal, 0 of them were ever ahead of greedy
fewest stops anybody can do: 2 or more
```

## How to recognise it

Which argument should you try first?

- **There is only one way to go on:** it is forced, and you are done.
- **The rule sorts things by something:** swap two *neighbours* in a plan that is in another order. The page [The Right Order](/algorithms/greedy/the-right-order/) is all about that.
- **The rule chooses some of the things:** swap the first one that is different.
- **The rule always goes "as far as possible" or "as late as possible":** always ahead.
- **The answer is a number of rooms, boats, stops or rounds:** look for a ceiling first. It is the quickest.

If all three fail at the same place, stop proving, and build a counterexample there.

## Check yourself

<details class="check">
<summary>Where exactly does the proof for the meetings use that you took the one that <em>ends first</em>?</summary>
<p>In “it is still allowed”. Because yours ends no later than theirs, their next meeting still fits.</p>
</details>

<details class="check">
<summary>Try to prove “whoever starts first”. Where does it break?</summary>
<p>At the same place. The one that starts first may end much later than theirs, and then their next meeting does not fit any more. With 8 to 17 against 9 to 12, you see it at once.</p>
</details>

<details class="check">
<summary>750 boxes, and a truck that carries 100. You have a plan with 8 trips. Is it the best one?</summary>
<p>Yes. 7 trips carry only 700 boxes, so nobody can do it with fewer than 8. That was a ceiling.</p>
</details>

<details class="check">
<summary>Somebody has three meetings too, but completely different ones. Is your proof wrong?</summary>
<p>No. You have only claimed that nobody has <em>more</em>.</p>
</details>

<details class="check">
<summary>In the race, why is it not enough to say “I drive as far as I can”?</summary>
<p>That is the rule, and not yet the reason. The reason is that somebody who starts behind you, with the same tank, cannot get further than you.</p>
</details>

## Practice

Write down the argument in words first. Then write the program, and let it check your argument.

If the page stays empty, do the [workshop](/algorithms/greedy/does-it-always-work/) first, and then come back. It leads you there in small steps.

1. **At the doctor's.** Four patients need 5, 1, 4 and 2 minutes. In which order is the *sum* of all waiting times the smallest, if you count until each one is finished? Show it by swapping two neighbours. (1 2 4 5, with 23)
2. **Skis.** Three people are 170, 182 and 165 cm tall, and there are skis of 168, 180 and 175 cm. Give everybody a pair, so that the sum of all differences is as small as possible. (10)
3. **No letter twice.** Cut `greedygrader` into as few pieces as possible, so that no piece contains a letter twice. (3)
4. **Rooms.** Write the program for the rooms of Step 7. It should also print the ceiling. (3 and 3)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Swap a long one with a shorter one directly after it. For whom does anything change?</p>
<p><strong>2.</strong> Small with small. Draw each difference as a line on a ruler.</p>
<p><strong>3.</strong> Make each piece as long as possible. Then it is a race.</p>
<p><strong>4.</strong> When do you open a new room, and what do you know about this moment?</p>
</details>

<details class="check">
<summary>The arguments</summary>
<p><strong>1. Swap.</strong> A patient with 5 minutes stands directly before one with 2. Swap them. Everybody before and after them notices nothing. The short one is finished 5 minutes earlier, and the long one 2 minutes later. That saves 3. So wherever a longer one stands directly before a shorter one, the order can be improved. Only the sorted order has no such place.</p>
<p><strong>2. Swap.</strong> Two people and two pairs of skis. The smaller person has the longer skis, and the taller one the shorter ones. Draw both differences as lines on a ruler, and look at any place on it. If one person and one pair of skis lie on its left, then both lines pass over this place, and after the swap, none does. At all other places, nothing changes. So it never gets worse.</p>
<p><strong>3. Always ahead.</strong> After the first piece, nobody is further, because the next letter would be a repetition. And whoever begins the second piece earlier cannot end it later than you do: it would contain your whole piece, and the letter that repeats.</p>
<p><strong>4. Ceiling.</strong> You open a third room only when two are taken at that moment. Then three groups are there at the same time, and everybody needs three rooms.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from itertools import permutations


def waiting(times: list[int]) -> int:
    total = clock = 0
    for time in times:
        clock += time
        total += clock
    return total


def swap_neighbours(times: list[int]) -> list[int]:  # 1. each swap makes the waiting shorter
    times = list(times)
    before = waiting(times)
    i = 0
    while i + 1 < len(times):
        if times[i] > times[i + 1]:
            times[i], times[i + 1] = times[i + 1], times[i]
            assert waiting(times) == before - (times[i + 1] - times[i])
            before = waiting(times)
            i = max(i - 1, 0)
        else:
            i += 1
    return times


def pairs(a: list[int], b: list[int]) -> int:  # 2. small with small
    return sum(abs(x - y) for x, y in zip(sorted(a), sorted(b)))


def pieces(text: str) -> list[str]:  # 3. as long as possible, without a letter twice
    found = [""]
    for letter in text:
        if letter in found[-1]:
            found.append("")
        found[-1] += letter
    return found


def rooms(meetings: list[tuple[int, int]]) -> tuple[int, int]:  # 4. rooms used, and a ceiling
    ends: list[int] = []
    for start, end in sorted(meetings):
        free = [i for i, e in enumerate(ends) if e <= start]
        if free:
            ends[free[0]] = end
        else:
            ends.append(end)
    most = max(sum(s <= t < e for s, e in meetings) for t, _ in meetings)
    return len(ends), most


if __name__ == "__main__":
    line = swap_neighbours([5, 1, 4, 2])
    print(line, waiting(line), min(waiting(list(p)) for p in permutations(line)))  # [1, 2, 4, 5] 23 23
    a, b = [170, 182, 165], [168, 180, 175]
    print(pairs(a, b), min(pairs_fixed for pairs_fixed in (
        sum(abs(x - y) for x, y in zip(a, p)) for p in permutations(b))))  # 10 10
    print(pieces("greedygrader"))  # ['gre', 'edygra', 'der']
    print(rooms([(8, 17), (9, 12), (11, 13), (12, 15), (14, 16), (15, 18)]))  # (3, 3)
```

</details>
