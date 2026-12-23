---
title: Changing Your Mind Cheaply
kind: technique
description: Greedy never looks back. But there is a clever way in between. Say yes for now, and keep everything at hand so that you can give up the worst decision later. A heap makes that cheap, and many problems become easy that look like dynamic programming.
level: Intermediate
time: 45 min
prereqs:
  - /algorithms/greedy/the-right-order/
  - /data-structures/trees/heaps/
next:
  - /algorithms/greedy/graphs-and-matroids/
---

## The problem

You build furniture. Five orders are on the table, and you can work on only one at a time:

| Days of work | Must be ready on day |
| --- | --- |
| 3 | 4 |
| 4 | 8 |
| 2 | 9 |
| 2 | 10 |
| 5 | 13 |

All of them count the same. As many as possible should be ready in time.

The simple rule: go through them by deadline, and refuse whatever does not fit any more. You accept 3, 4 and 2 days, and are busy until day 9. The next one would be ready on day 11, too late. The last one on day 14, too late. That makes **three**.

It is possible to do **four**. The mistake was not the fourth order. It was the *second* one, long ago, and nobody could have known that at the time.

## Building the idea

### Step 1: In which order would you work?

Suppose that you have decided *which* orders to accept. Then you work on them by deadline, the earliest first. You know why: if two neighbours stand the other way round, you can [swap them](/algorithms/greedy/the-right-order/), and nothing gets worse.

So go through the list by deadline. That part of the simple rule was right.

### Step 2: Say yes for now

Now the trick. When an order comes, **accept it in any case**. If it is too much, one has to go. But not necessarily the new one. All of them count the same, so give up the one that **costs the most time**.

```text
3 days, due on 4      accept it       busy until 3        3
4 days, due on 8      accept it       busy until 7        3 4
2 days, due on 9      accept it       busy until 9        3 4 2
2 days, due on 10     accept it       busy until 11       3 4 2 2      too late
                      give up the 4   busy until 7        3 2 2
5 days, due on 13     accept it       busy until 12       3 2 2 5
```

Look at the fourth line. Before it, you had three orders and were busy until day 9. After it, you still have three, but you are finished on day **7**. You have gained nothing, and lost nothing, and there is more time for what comes next. That is why the last one fits in now.

### Step 3: Why is that right?

At every moment, two things are true:

1. **Nobody has more orders** than you, of those that have been on the table so far.
2. Among all who have equally many, **nobody is finished earlier** than you.

It is a race, as in [Always ahead](/algorithms/greedy/proving/), but with two numbers. If the new order fits, you have one more, and nobody can do better. If it does not fit, you throw out the longest one. Then you have as many as before, in the shortest time that is possible with that number.

If you give up an order, you will never need it again. For it costs more time than each of those that you have kept, and none is worth more than another.

### Step 4: The tool

You need only one thing quickly: *the longest one that I have accepted*. That is what a [heap](/data-structures/trees/heaps/) is for. Put each order in. If it gets too late, take out the top one.

```python
for days, due in sorted(orders, key=lambda o: o[1]):
    heapq.heappush(accepted, -days)
    clock += days
    if clock > due:
        clock += heapq.heappop(accepted)     # the longest one, and it is negative
```

Every order goes in once, and out at most once. The table that does the same needs a field for each order *and* each day.

### Step 5: Between greedy and dynamic programming

| | What it remembers | What it can take back |
| --- | --- | --- |
| Dynamic programming | the best for *every* note | everything, because it has tried everything |
| Greedy with regret | one plan, and a heap | the *worst* decision so far |
| Greedy | one plan | nothing |

So you keep only one plan. But you keep it in such a way that the most expensive mistake lies on top.

### Step 6: "Then I did it back there"

The same idea in the other direction. You drive 100 km, and there are 10 litres in the tank. One litre is enough for one kilometre. The stations are at 10 km (60 litres), 20 km (30), 30 km (30) and 60 km (40). How rarely do you have to stop?

Where should you stop? You do not know, so *do not decide*. Drive past every station, and only write down how much there was. When the tank is empty, say: "Then I filled up back there, at the largest one." That is allowed, because you did come past it.

- With 10 litres, you get to km 10, and past the first station. Then the tank is empty. The largest one so far was 60 litres. So now you can get to km 70.
- You come past the stations with 30, 30 and 40. At km 70, the tank is empty. The largest one that is left had 40. That is enough for the goal.

Two stops, at 10 and at 60. **Decide as late as possible, and then take the best of everything that you have passed.**

### Step 7: Always the two smallest

One more problem in which a heap is the whole algorithm, this time without regret. Five planks, 8, 4, 6, 12 and 3 dm long, are glued together into one. Each time, you glue two of them, and it costs as much as the new plank is long.

You know this from [Ranges](/algorithms/dynamic-programming/ranges/), where only *neighbours* could be joined. Here, you may take any two. Look at the tree:

```text
                 33
          ┌──────┴──────┐
         13             20
       ┌──┴──┐       ┌──┴──┐
       6     7       8    12
           ┌─┴─┐
           3   4
```

Each plank is paid once for every joint *above* it. The 3 and the 4 hang three levels deep, the others two. So the small ones should hang deep. And the two smallest ones can always hang side by side at the very bottom. If something larger hung there, you would swap it with a smaller one, and it would get cheaper.

So: glue the **two smallest**, put the result back, and repeat. 7 + 13 + 20 + 33 = **73**.

The same method gives the letters of a text codes of different length, short ones for the frequent letters. It is called *Huffman coding*, and there is a piece of it in nearly every zip file.

### Step 8: Seen from another side

**The coach.** A coach has a bus with a limited number of seats, and people keep applying. They do not say no to anybody. Everybody gets a seat at first. When the bus is too full, the one who helps the team least goes home. At the end, exactly the right people are on the bus. And at no time did the coach have to know who else would come.

That is the difference to the simple rule. It decides about each person *when they arrive*, at the moment when you know the least.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The orders | The planks |
| --- | --- | --- |
| Rule | by deadline. Accept, and if it is too much, give up the longest | glue the two smallest |
| Why it is safe | nobody has more orders, and nobody with as many is finished earlier | the two smallest may always hang deepest, side by side |
| What is left | the next order, with this plan | the same problem with one plank less |
| Tested | on 1,000 random lists against the table | against the tree with all orders |
| Cost | `O(n log n)` | `O(n log n)` |

</div>

## What people get wrong

- **"It does not fit, so I refuse it."** Perhaps an older one is the problem.
- **"What if the new one is the longest itself?"** Then it goes at once. That is why you put it in *first*, and check afterwards. You do not need a special case.
- **"If I may take things back, it is dynamic programming."** No. You keep a single plan, and not one for each note.
- **"It also works if the orders bring different amounts of money."** Not any more. Then there are two properties, time and money, and "the worst one" is no longer clear. Take a [knapsack](/algorithms/dynamic-programming/knapsack/), with time as the limit.
- **"It works if all orders take *one* day and bring different amounts."** Yes, it does. There is only one property again, the money. That is exercise 2.

## Try it yourself

{% include viz.html type="regret-heap" %}

1. Before each order, say what will happen: accept, or give up which one?
2. Enter `2:2, 3:4`. Which one is given up, and when?
3. Change the last order to 7 days. How many are ready in time now?
4. Find a list in which an order is given up *twice*.

## In code

The orders, with the table as the judge.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq
from functools import cache

Order = tuple[int, int]  # days of work, day on which it must be ready


def most_orders(orders: list[Order], tell: bool = False) -> int:
    """By deadline. If one does not fit, give up the longest one accepted so far."""
    accepted: list[int] = []  # a heap with the longest on top: the numbers are negated
    clock = 0
    for days, due in sorted(orders, key=lambda o: o[1]):
        heapq.heappush(accepted, -days)
        clock += days
        note = ""
        if clock > due:
            longest = -heapq.heappop(accepted)
            clock -= longest
            note = f", too late: give up the one of {longest} days"
        if tell:
            print(f"{days} days, due on {due}{note}. Accepted {len(accepted)}, busy until {clock}")
    return len(accepted)


def most_orders_table(orders: list[Order]) -> int:
    """The judge: with or without each one. The state needs the clock."""
    orders = sorted(orders, key=lambda o: o[1])

    @cache
    def most(i: int, clock: int) -> int:
        if i == len(orders):
            return 0
        days, due = orders[i]
        without = most(i + 1, clock)
        return max(without, 1 + most(i + 1, clock + days)) if clock + days <= due else without

    return most(0, 0)


if __name__ == "__main__":
    print(most_orders([(3, 4), (4, 8), (2, 9), (2, 10), (5, 13)], tell=True), "orders")
    x = 1
    for _ in range(1000):
        some = []
        for _ in range(8):
            x = x * 48271 % 2147483647
            some.append((1 + x // 1000 % 9, 1 + x // 100000 % 25))
        assert most_orders(some) == most_orders_table(some)
    print("the heap and the table agree on 1000 random lists")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BinaryHeap, HashMap};

type Order = (u32, u32); // days of work, day on which it must be ready

/// By deadline. If one does not fit, give up the longest one accepted so far.
fn most_orders(orders: &[Order], tell: bool) -> usize {
    let mut sorted = orders.to_vec();
    sorted.sort_by_key(|o| o.1);
    let (mut accepted, mut clock) = (BinaryHeap::new(), 0); // the longest is on top
    for (days, due) in sorted {
        accepted.push(days);
        clock += days;
        let mut note = String::new();
        if clock > due {
            let longest = accepted.pop().unwrap();
            clock -= longest;
            note = format!(", too late: give up the one of {longest} days");
        }
        if tell {
            println!(
                "{days} days, due on {due}{note}. Accepted {}, busy until {clock}",
                accepted.len()
            );
        }
    }
    accepted.len()
}

/// The judge: with or without each one. The state needs the clock.
fn most_orders_table(
    sorted: &[Order],
    i: usize,
    clock: u32,
    known: &mut HashMap<(usize, u32), usize>,
) -> usize {
    if i == sorted.len() {
        return 0;
    }
    if let Some(&answer) = known.get(&(i, clock)) {
        return answer;
    }
    let (days, due) = sorted[i];
    let mut answer = most_orders_table(sorted, i + 1, clock, known);
    if clock + days <= due {
        answer = answer.max(1 + most_orders_table(sorted, i + 1, clock + days, known));
    }
    known.insert((i, clock), answer);
    answer
}

fn main() {
    let count = most_orders(&[(3, 4), (4, 8), (2, 9), (2, 10), (5, 13)], true);
    println!("{count} orders");
    let mut x = 1u64;
    for _ in 0..1000 {
        let mut some = vec![];
        for _ in 0..8 {
            x = x * 48271 % 2147483647;
            some.push((1 + (x / 1000 % 9) as u32, 1 + (x / 100000 % 25) as u32));
        }
        some.sort_by_key(|o| o.1);
        assert_eq!(
            most_orders(&some, false),
            most_orders_table(&some, 0, 0, &mut HashMap::new())
        );
    }
    println!("the heap and the table agree on 1000 random lists");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import (
	"container/heap"
	"fmt"
	"slices"
)

type order struct{ days, due int } // days of work, day on which it must be ready

type maxHeap []int // the longest is on top

func (h maxHeap) Len() int           { return len(h) }
func (h maxHeap) Less(i, j int) bool { return h[i] > h[j] }
func (h maxHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *maxHeap) Push(x any)        { *h = append(*h, x.(int)) }
func (h *maxHeap) Pop() any {
	last := len(*h) - 1
	x := (*h)[last]
	*h = (*h)[:last]
	return x
}

func byDeadline(orders []order) []order {
	sorted := slices.Clone(orders)
	slices.SortStableFunc(sorted, func(a, b order) int { return a.due - b.due })
	return sorted
}

// mostOrders goes by deadline. If one does not fit, give up the longest one accepted so far.
func mostOrders(orders []order, tell bool) int {
	accepted, clock := &maxHeap{}, 0
	for _, o := range byDeadline(orders) {
		heap.Push(accepted, o.days)
		clock += o.days
		note := ""
		if clock > o.due {
			longest := heap.Pop(accepted).(int)
			clock -= longest
			note = fmt.Sprintf(", too late: give up the one of %d days", longest)
		}
		if tell {
			fmt.Printf("%d days, due on %d%s. Accepted %d, busy until %d\n", o.days, o.due, note, accepted.Len(), clock)
		}
	}
	return accepted.Len()
}

// mostOrdersTable is the judge: with or without each one. The state needs the clock.
func mostOrdersTable(orders []order) int {
	sorted := byDeadline(orders)
	known := map[[2]int]int{}
	var most func(i, clock int) int
	most = func(i, clock int) int {
		if i == len(sorted) {
			return 0
		}
		if answer, ok := known[[2]int{i, clock}]; ok {
			return answer
		}
		answer := most(i+1, clock)
		if after := clock + sorted[i].days; after <= sorted[i].due {
			answer = max(answer, 1+most(i+1, after))
		}
		known[[2]int{i, clock}] = answer
		return answer
	}
	return most(0, 0)
}

func main() {
	fmt.Println(mostOrders([]order{{3, 4}, {4, 8}, {2, 9}, {2, 10}, {5, 13}}, true), "orders")
	x := 1
	for range 1000 {
		var some []order
		for range 8 {
			x = x * 48271 % 2147483647
			some = append(some, order{1 + x/1000%9, 1 + x/100000%25})
		}
		if mostOrders(some, false) != mostOrdersTable(some) {
			panic("they disagree")
		}
	}
	fmt.Println("the heap and the table agree on 1000 random lists")
}
```

{% endraw %}

</div>
</div>

```text
3 days, due on 4. Accepted 1, busy until 3
4 days, due on 8. Accepted 2, busy until 7
2 days, due on 9. Accepted 3, busy until 9
2 days, due on 10, too late: give up the one of 4 days. Accepted 3, busy until 7
5 days, due on 13. Accepted 4, busy until 12
4 orders
the heap and the table agree on 1000 random lists
```

## Put it to work

### Glue planks, and drive past stations

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq


def join_cost(planks: list[int], tell: bool = False) -> int:
    """Glue all the planks into one. Each joint costs the length of the new plank."""
    heap = list(planks)
    heapq.heapify(heap)
    total = 0
    while len(heap) > 1:
        a, b = heapq.heappop(heap), heapq.heappop(heap)
        if tell:
            print(f"{a} + {b} = {a + b}")
        total += a + b
        heapq.heappush(heap, a + b)
    return total


def fewest_refuels(stations: list[tuple[int, int]], tank: int, goal: int) -> list[int] | None:
    """Drive past the stations and remember them. Out of petrol? Then you HAD filled up at the largest."""
    passed: list[tuple[int, int]] = []
    stops = []
    for place, litres in stations + [(goal, 0)]:
        while tank < place:
            if not passed:
                return None
            most, where = heapq.heappop(passed)
            tank -= most  # the numbers in the heap are negated
            stops.append(where)
        heapq.heappush(passed, (-litres, place))
    return sorted(stops)


if __name__ == "__main__":
    print("planks:", join_cost([8, 4, 6, 12, 3], tell=True))
    stations = [(10, 60), (20, 30), (30, 30), (60, 40)]
    print("refuel at", *fewest_refuels(stations, 10, 100))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::BinaryHeap;

/// Glue all the planks into one. Each joint costs the length of the new plank.
fn join_cost(planks: &[u32], tell: bool) -> u32 {
    let mut heap: BinaryHeap<Reverse<u32>> = planks.iter().copied().map(Reverse).collect();
    let mut total = 0;
    while let (Some(Reverse(a)), Some(Reverse(b))) = (heap.pop(), heap.pop()) {
        if tell {
            println!("{a} + {b} = {}", a + b);
        }
        total += a + b;
        heap.push(Reverse(a + b));
        if heap.len() == 1 {
            break;
        }
    }
    total
}

/// Drive past the stations and remember them. Out of petrol? Then you HAD filled up at the largest.
fn fewest_refuels(stations: &[(u32, u32)], mut tank: u32, goal: u32) -> Option<Vec<u32>> {
    let (mut passed, mut stops) = (BinaryHeap::new(), vec![]);
    for &(place, litres) in stations.iter().chain(&[(goal, 0)]) {
        while tank < place {
            let (most, Reverse(where_)) = passed.pop()?;
            tank += most;
            stops.push(where_);
        }
        passed.push((litres, Reverse(place)));
    }
    stops.sort();
    Some(stops)
}

fn main() {
    println!("planks: {}", join_cost(&[8, 4, 6, 12, 3], true));
    let stops = fewest_refuels(&[(10, 60), (20, 30), (30, 30), (60, 40)], 10, 100).unwrap();
    let stops: Vec<String> = stops.iter().map(|s| s.to_string()).collect();
    println!("refuel at {}", stops.join(" "));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import (
	"container/heap"
	"fmt"
	"slices"
	"strings"
)

// A minHeap keeps the item with the smallest key on top.
type item struct{ key, value int }
type minHeap []item

func (h minHeap) Len() int           { return len(h) }
func (h minHeap) Less(i, j int) bool { return h[i].key < h[j].key }
func (h minHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *minHeap) Push(x any)        { *h = append(*h, x.(item)) }
func (h *minHeap) Pop() any {
	last := len(*h) - 1
	x := (*h)[last]
	*h = (*h)[:last]
	return x
}

// joinCost glues all the planks into one. Each joint costs the length of the new plank.
func joinCost(planks []int, tell bool) (total int) {
	h := &minHeap{}
	for _, plank := range planks {
		heap.Push(h, item{key: plank})
	}
	for h.Len() > 1 {
		a, b := heap.Pop(h).(item).key, heap.Pop(h).(item).key
		if tell {
			fmt.Printf("%d + %d = %d\n", a, b, a+b)
		}
		total += a + b
		heap.Push(h, item{key: a + b})
	}
	return total
}

type station struct{ place, litres int }

// fewestRefuels drives past the stations and remembers them.
// Out of petrol? Then you HAD filled up at the largest.
func fewestRefuels(stations []station, tank, goal int) (stops []int, ok bool) {
	passed := &minHeap{}
	for _, s := range append(slices.Clone(stations), station{goal, 0}) {
		for tank < s.place {
			if passed.Len() == 0 {
				return nil, false
			}
			largest := heap.Pop(passed).(item)
			tank -= largest.key // the keys are negated, so that the largest is on top
			stops = append(stops, largest.value)
		}
		heap.Push(passed, item{-s.litres, s.place})
	}
	slices.Sort(stops)
	return stops, true
}

func main() {
	fmt.Println("planks:", joinCost([]int{8, 4, 6, 12, 3}, true))
	stops, _ := fewestRefuels([]station{{10, 60}, {20, 30}, {30, 30}, {60, 40}}, 10, 100)
	fmt.Println("refuel at", strings.Trim(fmt.Sprint(stops), "[]"))
}
```

{% endraw %}

</div>
</div>

```text
3 + 4 = 7
6 + 7 = 13
8 + 12 = 20
13 + 20 = 33
planks: 73
refuel at 10 60
```

## How to recognise it

- **Things arrive one after the other,** and only later do you know which decision was a bad one.
- **There is a limit:** time, seats, bricks, petrol. When it is exceeded, *something* has to go.
- **It is clear what "the worst one" is.** The things differ in only one respect that matters.
- **"Always the smallest two", "always the largest so far"**: whenever the rule needs the next smallest or largest thing and new ones are added, think of a heap.

## Check yourself

<details class="check">
<summary>A sixth order comes: 1 day of work, due on day 13. Is it accepted, and does another one have to go?</summary>
<p>It is accepted. You are busy until day 12, and then until day 13. Nobody has to go, so it makes five.</p>
</details>

<details class="check">
<summary>Why may you give up the <em>longest</em> one, and not, for example, the one with the latest deadline?</summary>
<p>After that, the only thing that matters for the future is on which day you are finished. The longest one takes off the most.</p>
</details>

<details class="check">
<summary>Four planks of 1 dm each. What does it cost to glue them into one?</summary>
<p>1 + 1 = 2, 1 + 1 = 2, 2 + 2 = 4. Together 8.</p>
</details>

<details class="check">
<summary>The planks lie in a row, and only neighbours may be glued. Can you still always take the two smallest?</summary>
<p>No, they may not be neighbours. And “the two smallest neighbours” is wrong as well. That is dynamic programming on ranges.</p>
</details>

<details class="check">
<summary>You drive past all the stations, the tank is empty, and the heap is empty too. What does that mean?</summary>
<p>You have already used every station that you could reach. Nobody can get any further.</p>
</details>

## Practice

What is accepted for now, and what is given up when it gets too much?

1. **Bricks and ladders.** Seven houses stand in a row, 4, 2, 7, 6, 9, 14 and 12 metres high. You walk over the roofs. Down is free. To go up by `m` metres, you need `m` bricks, or one ladder of any length. You have 5 bricks and 1 ladder. Up to which house do you get, if the first one is number 0? (4)
2. **One day each.** Every job takes one day, and has a last day and a price: 1 and 30, 2 and 50, 2 and 40, 3 and 10, 3 and 20. How much can you earn? (110)
3. **Mix the letters.** Put the letters of `banana` in an order in which no letter stands next to itself. Then try `aaab`. (`anaban`, and it is not possible)
4. **One a day.** On each day, you may buy one share, sell one, or do nothing. You may hold as many as you like. Prices: 10 5 4 7 9 12 6 2 10. How much can you earn? (20)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Give every climb a ladder. If you have used too many, take one back where it helped least, and pay with bricks.</p>
<p><strong>2.</strong> By the last day. With three jobs up to day 2, one of them has to go.</p>
<p><strong>3.</strong> Always take the letter of which the most are left, but not the one from just now.</p>
<p><strong>4.</strong> Sell today to the cheapest day before. If a better day comes later, it must be possible to take the sale back. Put today's price into the heap a second time, and see what happens.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
import heapq


def ladders(heights: list[int], bricks: int, ladders: int) -> int:  # 1. ladders for the largest climbs
    climbs: list[int] = []
    for i, (a, b) in enumerate(zip(heights, heights[1:])):
        if b > a:
            heapq.heappush(climbs, b - a)  # give this climb a ladder
            if len(climbs) > ladders:
                bricks -= heapq.heappop(climbs)  # and take one back where it helps least
            if bricks < 0:
                return i
    return len(heights) - 1


def paid_jobs(jobs: list[tuple[int, int]]) -> int:  # 2. one day each: last day, euros
    kept: list[int] = []
    for due, euros in sorted(jobs):
        heapq.heappush(kept, euros)
        if len(kept) > due:
            heapq.heappop(kept)
    return sum(kept)


def rearrange(text: str) -> str | None:  # 3. never the same letter twice in a row
    heap = [(-text.count(letter), letter) for letter in sorted(set(text))]
    heapq.heapify(heap)
    result, waiting = "", None
    while heap:
        count, letter = heapq.heappop(heap)
        result += letter
        if waiting:
            heapq.heappush(heap, waiting)
        waiting = (count + 1, letter) if count + 1 < 0 else None
    return result if len(result) == len(text) else None


def two_trades(prices: list[int]) -> int:  # 4. buy one or sell one per day, any number of them
    seen: list[int] = []
    profit = 0
    for price in prices:
        heapq.heappush(seen, price)
        if seen[0] < price:
            profit += price - heapq.heappop(seen)
            heapq.heappush(seen, price)  # so that this sale can be taken back
    return profit


if __name__ == "__main__":
    print(ladders([4, 2, 7, 6, 9, 14, 12], bricks=5, ladders=1))  # 4
    print(paid_jobs([(1, 30), (2, 50), (2, 40), (3, 10), (3, 20)]))  # 110
    print(rearrange("banana"), rearrange("aaab"))  # anaban None
    print(two_trades([10, 5, 4, 7, 9, 12, 6, 2, 10]))  # 20
```

</details>
