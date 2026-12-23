---
title: The Right Order
kind: technique
description: Four jobs, 24 orders, and one of them is the cheapest. You do not have to guess the rule for sorting. Compare only two neighbours, calculate when it pays to swap them, and the rule falls out by itself.
level: Intermediate
time: 45 min
prereqs:
  - /algorithms/greedy/proving/
next:
  - /algorithms/greedy/heaps-and-regret/
---

## The problem

You repair things. Four customers are waiting. Each job takes some hours, and for every hour that a customer has to wait until their job is *finished*, you lose some money.

| Job | Hours | Euros lost per hour of waiting |
| --- | --- | --- |
| roof | 5 | 10 |
| sink | 1 | 1 |
| door | 2 | 6 |
| lamp | 3 | 5 |

In which order do you work? The shortest first costs you **159** euros. The most expensive first costs **153**. The best of all 24 orders costs **143**: door, roof, lamp, sink. By what is that sorted?

Every job has *two* properties here, and they pull in different directions. On an [earlier page](/algorithms/greedy/find-and-break/), that was a warning. But for orders, there is a way out, and you do not even need an idea for it.

## Building the idea

### Step 1: Look at two neighbours only

Take any order, and in it two jobs X and Y that come directly after each other. Swap them. For whom does anything change?

- Everybody **before** them: nothing.
- Everybody **after** them: nothing, because X and Y together take the same time in both orders.
- Only X and Y themselves notice.

```text
…  door  │  roof   sink  │  lamp  …
…  door  │  sink   roof  │  lamp  …         the lamp begins at the same time
```

So you can forget the whole rest, and calculate with two jobs.

### Step 2: Calculate

- **X first:** then Y has to wait until X is finished. That costs `hours of X × euros of Y`.
- **Y first:** then X has to wait. That costs `hours of Y × euros of X`.

(Each of them also waits for its own hours of work. That is the same in both orders, so leave it out.)

Whatever is cheaper goes first. For the roof and the sink:

```text
roof first:     the sink waits 5 hours, at 1 euro each      =    5
sink first:     the roof waits 1 hour,  at 10 euros each    =   10
```

So the roof goes first, although it takes five times as long.

### Step 3: Read the rule off

X goes before Y if

```text
hours of X × euros of Y   <   hours of Y × euros of X
```

Divide both sides by the hours of X and by the hours of Y. Then everything about X stands on one side, and everything about Y on the other:

```text
euros of Y            euros of X
──────────     <      ──────────
hours of Y            hours of X
```

That is the whole rule: **the most euros per hour of work first.** Nobody had to guess it. It fell out of the comparison of two neighbours.

The door has 6/2 = 3, the roof 10/5 = 2, the lamp 5/3 = 1.67, and the sink 1. Sorted, that gives door, roof, lamp, sink: **143**.

### Step 4: And this is already the proof

Suppose somebody has another order, and says that it is the best. If it is not sorted by this rule, then somewhere two *neighbours* stand the wrong way round. Swap them, and it gets cheaper. So it was not the best one.

Only one order has no such pair, the sorted one. (If two jobs have the same quotient, it makes no difference which of them comes first.)

### Step 5: When may you do that?

Two things have to be true.

1. **A swap is noticed only by the two neighbours.** If you have to drive from customer to customer, that is no longer so. Then the way to the next one depends on who came before, and the swap changes things for others. That is a [round trip](/algorithms/dynamic-programming/subsets/), and no sorting helps.
2. **The comparison does not contradict itself.** If X goes before Y, and Y before Z, then X must go before Z. If every job gets a *number of its own*, like the euros per hour, that is always the case. If you can only compare in pairs, check it.

### Step 6: Those who give, and those who take

In a game, there are five tasks. For each one you need a certain amount of energy to *begin*, and afterwards you have more or less than before.

| Needs | Then |
| --- | --- |
| 9 | -6 |
| 5 | -1 |
| 3 | +4 |
| 7 | +2 |
| 8 | -2 |

You want to do all of them, and begin with as little energy as possible. In which order?

**First those that give you energy, the easiest one first.** After each of them you are stronger, so no other order gets you further.

**And those that cost energy?** Here is a beautiful trick. Let the film run **backwards**. Then every loss becomes a gain. Somebody who has 3 left after the task "needs 9, costs 6" had 9 before it. Backwards, this task needs 3, and gives 6. And for those that give, you know the rule: the easiest one first. In the film that runs forwards, that is the *last* one. So sort by `need - cost`, and the largest goes first.

```text
3 +4      7 +2      8 -2      5 -1      9 -6          enough to begin with: 6
```

You get the same rule if you swap two neighbours, with a little more calculating. Try it.

### Step 7: A collection of orders

| What should be small, or large | The order |
| --- | --- |
| The sum of all waiting times | the shortest first |
| Waiting costs different amounts | the most euros per hour of work first |
| The *worst* delay | the earliest deadline first |
| As many as possible in time | no order alone, see [Changing Your Mind Cheaply](/algorithms/greedy/heaps-and-regret/) |
| Wash, then dry, with one machine each | first all loads that wash faster than they dry, the shortest wash in front. Then the others, the shortest dry at the very end |
| Fill a bottle with parts of cans | the most euros per litre first |
| The largest number out of 3, 30 and 34 | `a` before `b` if `ab` is larger than `ba` |

### Step 8: Seen from another side

**A staircase.** At the beginning, you lose 10 + 1 + 6 + 5 = 22 euros in every hour. After each finished job, it is less. Draw that, and what you pay is the *area* under the stairs:

```text
22 ┤██████
   │██████
16 ┤██████┐
   │██████│████████████████
   │██████│████████████████
 6 ┤██████│████████████████┐
   │██████│████████████████│██████████
 1 ┤██████│████████████████│██████████│███
   └──────┴────────────────┴──────────┴───
   0      2                7         10  11   hours

   22 × 2    +    16 × 5    +    6 × 3  +  1 × 1   =  143
```

You want a small area. So come down as **steeply** as possible at the beginning. And how steep is a job? It is the euros that it takes off, divided by the hours that it needs. The rule is a picture of its own: the steepest step first.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | Who comes first? |
| --- | --- |
| Rule | the most euros per hour of work first |
| How to find it | two neighbours X and Y: what does each of the two orders cost? Rearrange it, until X stands on one side, and Y on the other |
| Why it is safe | everybody else notices nothing. Every pair that stands the wrong way round can be improved |
| What is left | nothing. Sort once |
| Tested | on 300 random queues against all 120 orders |
| Cost | sorting, `O(n log n)` |

</div>

## What people get wrong

- **"The shortest first."** Right if everybody waits equally impatiently. Here it costs 159.
- **"The most expensive first."** Then a large job stops everybody else. 153.
- **"Then I take the difference of the two."** Also 153. And you can see that something is wrong with it: *hours minus euros* has no meaning. If the units do not fit together, be suspicious.
- **"I compare 6/2 and 10/5 as decimal numbers."** That may go wrong by a tiny bit, when two of them are nearly equal. Multiply crosswise instead: compare `6 × 5` with `10 × 2`.
- **"A comparison for sorting may be anything."** If it contradicts itself, the result is an accident. Some languages stop with an error in that case.

## Try it yourself

{% include viz.html type="swap-lab" %}

1. Before each swap, calculate both possibilities yourself.
2. Enter `2:3, 1:3, 4:3`. All are equally impatient. What does the rule turn into?
3. Enter `2:1, 2:5, 2:3`. And now?
4. Find two different jobs for which the order makes no difference.

## In code

Four rules against all orders. The last line counts how often each one was wrong.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import permutations

Job = tuple[str, int, int]  # name, hours, euros per hour of waiting


def cost(order: list[Job]) -> int:
    """Each customer waits until their own job is done, and we pay for the waiting."""
    clock = total = 0
    for _, hours, rate in order:
        clock += hours
        total += clock * rate
    return total


def names(order: list[Job]) -> str:
    return " ".join(name for name, _, _ in order)


RULES = {
    "shortest first": lambda job: job[1],
    "most expensive first": lambda job: -job[2],
    "largest difference first": lambda job: job[1] - job[2],
    "euros per hour of work": lambda job: -job[2] / job[1],
}

if __name__ == "__main__":
    jobs = [("roof", 5, 10), ("sink", 1, 1), ("door", 2, 6), ("lamp", 3, 5)]
    best = min(permutations(jobs), key=cost)
    print(f"best of all 24 orders: {names(best)}, {cost(best)} euros")
    for rule, key in RULES.items():
        order = sorted(jobs, key=key)
        print(f"{rule}: {names(order)}, {cost(order)} euros")

    x, wrong = 1, {rule: 0 for rule in RULES}
    for _ in range(300):
        some = []
        for _ in range(5):
            # home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647
            some.append(("", 1 + x // 1000 % 9, 1 + x // 100000 % 9))
        best = min(map(cost, permutations(some)))
        for rule, key in RULES.items():
            wrong[rule] += cost(sorted(some, key=key)) > best
    print("wrong in 300 random queues:", *wrong.values())
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Ordering;

#[derive(Clone, Copy)]
struct Job {
    name: &'static str,
    hours: i64,
    rate: i64, // euros per hour of waiting
}

/// Each customer waits until their own job is done, and we pay for the waiting.
fn cost(order: &[Job]) -> i64 {
    let (mut clock, mut total) = (0, 0);
    for job in order {
        clock += job.hours;
        total += clock * job.rate;
    }
    total
}

/// Calls `visit` with each order of the jobs.
fn permutations(jobs: &mut Vec<Job>, from: usize, visit: &mut dyn FnMut(&[Job])) {
    if from == jobs.len() {
        return visit(jobs);
    }
    for i in from..jobs.len() {
        jobs.swap(from, i);
        permutations(jobs, from + 1, visit);
        jobs.swap(from, i);
    }
}

fn best_order(jobs: &[Job]) -> Vec<Job> {
    let mut best = jobs.to_vec();
    permutations(&mut jobs.to_vec(), 0, &mut |order| {
        if cost(order) < cost(&best) {
            best = order.to_vec();
        }
    });
    best
}

fn names(order: &[Job]) -> String {
    let names: Vec<&str> = order.iter().map(|job| job.name).collect();
    names.join(" ")
}

type Rule = fn(&Job, &Job) -> Ordering;

const RULES: [(&str, Rule); 4] = [
    ("shortest first", |a, b| a.hours.cmp(&b.hours)),
    ("most expensive first", |a, b| b.rate.cmp(&a.rate)),
    ("largest difference first", |a, b| {
        (a.hours - a.rate).cmp(&(b.hours - b.rate))
    }),
    // a.rate / a.hours against b.rate / b.hours, without a division
    ("euros per hour of work", |a, b| {
        (b.rate * a.hours).cmp(&(a.rate * b.hours))
    }),
];

fn main() {
    let job = |name, hours, rate| Job { name, hours, rate };
    let jobs = [
        job("roof", 5, 10),
        job("sink", 1, 1),
        job("door", 2, 6),
        job("lamp", 3, 5),
    ];
    let best = best_order(&jobs);
    println!(
        "best of all 24 orders: {}, {} euros",
        names(&best),
        cost(&best)
    );
    for (name, rule) in RULES {
        let mut order = jobs.to_vec();
        order.sort_by(rule);
        println!("{name}: {}, {} euros", names(&order), cost(&order));
    }

    let (mut x, mut wrong) = (1i64, [0; 4]);
    for _ in 0..300 {
        let mut some = vec![];
        for _ in 0..5 {
            // home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647;
            some.push(job("", 1 + x / 1000 % 9, 1 + x / 100000 % 9));
        }
        let best = cost(&best_order(&some));
        for (i, (_, rule)) in RULES.iter().enumerate() {
            let mut order = some.clone();
            order.sort_by(rule);
            wrong[i] += (cost(&order) > best) as u32;
        }
    }
    let wrong: Vec<String> = wrong.iter().map(|w| w.to_string()).collect();
    println!("wrong in 300 random queues: {}", wrong.join(" "));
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

type job struct {
	name        string
	hours, rate int // the rate: euros per hour of waiting
}

// cost: each customer waits until their own job is done, and we pay for the waiting.
func cost(order []job) (total int) {
	clock := 0
	for _, j := range order {
		clock += j.hours
		total += clock * j.rate
	}
	return total
}

// permutations calls visit with each order of the jobs.
func permutations(jobs []job, from int, visit func([]job)) {
	if from == len(jobs) {
		visit(jobs)
	}
	for i := from; i < len(jobs); i++ {
		jobs[from], jobs[i] = jobs[i], jobs[from]
		permutations(jobs, from+1, visit)
		jobs[from], jobs[i] = jobs[i], jobs[from]
	}
}

func bestOrder(jobs []job) []job {
	best := slices.Clone(jobs)
	permutations(slices.Clone(jobs), 0, func(order []job) {
		if cost(order) < cost(best) {
			best = slices.Clone(order)
		}
	})
	return best
}

func names(order []job) string {
	var names []string
	for _, j := range order {
		names = append(names, j.name)
	}
	return strings.Join(names, " ")
}

var rules = []struct {
	name    string
	compare func(a, b job) int
}{
	{"shortest first", func(a, b job) int { return a.hours - b.hours }},
	{"most expensive first", func(a, b job) int { return b.rate - a.rate }},
	{"largest difference first", func(a, b job) int { return (a.hours - a.rate) - (b.hours - b.rate) }},
	// a.rate / a.hours against b.rate / b.hours, without a division
	{"euros per hour of work", func(a, b job) int { return b.rate*a.hours - a.rate*b.hours }},
}

func main() {
	jobs := []job{{"roof", 5, 10}, {"sink", 1, 1}, {"door", 2, 6}, {"lamp", 3, 5}}
	best := bestOrder(jobs)
	fmt.Printf("best of all 24 orders: %s, %d euros\n", names(best), cost(best))
	for _, r := range rules {
		order := slices.Clone(jobs)
		slices.SortStableFunc(order, r.compare)
		fmt.Printf("%s: %s, %d euros\n", r.name, names(order), cost(order))
	}

	x, wrong := 1, make([]int, len(rules))
	for range 300 {
		var some []job
		for range 5 {
			// home-made random numbers, the same in all three languages
			x = x * 48271 % 2147483647
			some = append(some, job{"", 1 + x/1000%9, 1 + x/100000%9})
		}
		best := cost(bestOrder(some))
		for i, r := range rules {
			order := slices.Clone(some)
			slices.SortStableFunc(order, r.compare)
			if cost(order) > best {
				wrong[i]++
			}
		}
	}
	fmt.Println("wrong in 300 random queues:", strings.Trim(fmt.Sprint(wrong), "[]"))
}
```

{% endraw %}

</div>
</div>

```text
best of all 24 orders: door roof lamp sink, 143 euros
shortest first: sink door lamp roof, 159 euros
most expensive first: roof door lamp sink, 153 euros
largest difference first: roof door lamp sink, 153 euros
euros per hour of work: door roof lamp sink, 143 euros
wrong in 300 random queues: 265 256 130 0
```

## Put it to work

### Enough energy for everything

The rule is compared with all 120 orders, for many random games.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import permutations

Quest = tuple[int, int]  # energy needed to begin, energy lost or won


def survives(energy: int, order: list[Quest]) -> bool:
    for need, change in order:
        if energy < need:
            return False
        energy += change
        if energy < 0:
            return False
    return True


def good_order(quests: list[Quest]) -> list[Quest]:
    """First what gives energy, easiest first. Then what costs energy, by need + change, largest first."""
    gains = sorted((q for q in quests if q[1] >= 0), key=lambda q: q[0])
    losses = sorted((q for q in quests if q[1] < 0), key=lambda q: -(q[0] + q[1]))
    return gains + losses


if __name__ == "__main__":
    quests = [(9, -6), (5, -1), (3, 4), (7, 2), (8, -2)]
    print("order:", *(f"{need}{change:+}" for need, change in good_order(quests)))
    for energy in range(3, 9):
        possible = survives(energy, good_order(quests))
        assert possible == any(survives(energy, order) for order in permutations(quests))
        if possible:
            print("enough to begin with:", energy)
            break
    x = 1
    for _ in range(300):
        some = []
        for _ in range(5):
            # home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647
            need = x // 1000 % 12
            some.append((need, x // 100000 % 14 - min(need, 7)))
        for energy in range(0, 20, 3):
            by_rule = survives(energy, good_order(some))
            assert by_rule == any(survives(energy, order) for order in permutations(some))
    print("the rule finds an order whenever there is one, 300 times")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Quest = (i32, i32); // energy needed to begin, energy lost or won

fn survives(mut energy: i32, order: &[Quest]) -> bool {
    order.iter().all(|&(need, change)| {
        let can_begin = energy >= need;
        energy += change;
        can_begin && energy >= 0
    })
}

/// First what gives energy, easiest first. Then what costs energy, by need + change, largest first.
fn good_order(quests: &[Quest]) -> Vec<Quest> {
    let (mut gains, mut losses): (Vec<Quest>, Vec<Quest>) = quests.iter().partition(|q| q.1 >= 0);
    gains.sort_by_key(|q| q.0);
    losses.sort_by_key(|q| -(q.0 + q.1));
    [gains, losses].concat()
}

/// The judge: is there any order that works?
fn any_order(energy: i32, quests: &mut Vec<Quest>, from: usize) -> bool {
    if from == quests.len() {
        return survives(energy, quests);
    }
    (from..quests.len()).any(|i| {
        quests.swap(from, i);
        let works = any_order(energy, quests, from + 1);
        quests.swap(from, i);
        works
    })
}

fn main() {
    let mut quests = vec![(9, -6), (5, -1), (3, 4), (7, 2), (8, -2)];
    let order = good_order(&quests);
    let words: Vec<String> = order
        .iter()
        .map(|(need, change)| format!("{need}{change:+}"))
        .collect();
    println!("order: {}", words.join(" "));
    for energy in 3..9 {
        let possible = survives(energy, &order);
        assert_eq!(possible, any_order(energy, &mut quests, 0));
        if possible {
            println!("enough to begin with: {energy}");
            break;
        }
    }
    let mut x = 1i64;
    for _ in 0..300 {
        let mut some = vec![];
        for _ in 0..5 {
            // home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647;
            let need = (x / 1000 % 12) as i32;
            some.push((need, (x / 100000 % 14) as i32 - need.min(7)));
        }
        for energy in (0..20).step_by(3) {
            assert_eq!(
                survives(energy, &good_order(&some)),
                any_order(energy, &mut some, 0)
            );
        }
    }
    println!("the rule finds an order whenever there is one, 300 times");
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
)

type quest struct{ need, change int } // energy needed to begin, energy lost or won

func survives(energy int, order []quest) bool {
	for _, q := range order {
		if energy < q.need || energy+q.change < 0 {
			return false
		}
		energy += q.change
	}
	return true
}

// goodOrder: first what gives energy, easiest first. Then what costs energy, by need + change, largest first.
func goodOrder(quests []quest) []quest {
	var gains, losses []quest
	for _, q := range quests {
		if q.change >= 0 {
			gains = append(gains, q)
		} else {
			losses = append(losses, q)
		}
	}
	slices.SortFunc(gains, func(a, b quest) int { return a.need - b.need })
	slices.SortFunc(losses, func(a, b quest) int { return (b.need + b.change) - (a.need + a.change) })
	return append(gains, losses...)
}

// anyOrder is the judge: is there any order that works?
func anyOrder(energy int, quests []quest, from int) bool {
	if from == len(quests) {
		return survives(energy, quests)
	}
	for i := from; i < len(quests); i++ {
		quests[from], quests[i] = quests[i], quests[from]
		works := anyOrder(energy, quests, from+1)
		quests[from], quests[i] = quests[i], quests[from]
		if works {
			return true
		}
	}
	return false
}

func check(energy int, quests []quest) bool {
	possible := survives(energy, goodOrder(quests))
	if possible != anyOrder(energy, quests, 0) {
		panic("the rule missed an order")
	}
	return possible
}

func main() {
	quests := []quest{{9, -6}, {5, -1}, {3, 4}, {7, 2}, {8, -2}}
	fmt.Print("order:")
	for _, q := range goodOrder(quests) {
		fmt.Printf(" %d%+d", q.need, q.change)
	}
	fmt.Println()
	for energy := 3; energy < 9; energy++ {
		if check(energy, quests) {
			fmt.Println("enough to begin with:", energy)
			break
		}
	}
	x := 1
	for range 300 {
		var some []quest
		for range 5 {
			// home-made random numbers, the same in all three languages
			x = x * 48271 % 2147483647
			need := x / 1000 % 12
			some = append(some, quest{need, x/100000%14 - min(need, 7)})
		}
		for energy := 0; energy < 20; energy += 3 {
			check(energy, some)
		}
	}
	fmt.Println("the rule finds an order whenever there is one, 300 times")
}
```

{% endraw %}

</div>
</div>

```text
order: 3+4 7+2 8-2 5-1 9-6
enough to begin with: 6
the rule finds an order whenever there is one, 300 times
```

## How to recognise it

- **The answer is an order.** Everything has to be done, and only the sequence is open.
- **"Sum of the waiting times", "worst delay", "finished as early as possible".**
- **What a job costs depends only on when it begins,** and not on *which* job came directly before it.

Then do not guess. Take two neighbours, and calculate.

## Check yourself

<details class="check">
<summary>One job takes 4 hours at 12 euros, another one 1 hour at 2 euros. Which one goes first?</summary>
<p>The long one: 12/4 = 3 against 2/1 = 2. Check it: the short one waits 4 hours, which costs 8. The other way round, the long one waits 1 hour, which costs 12.</p>
</details>

<details class="check">
<summary>Why may you ignore all other jobs when you compare two neighbours?</summary>
<p>Those before them are finished already. Those after them begin at the same time, because both jobs together take equally long in either order.</p>
</details>

<details class="check">
<summary>Now it takes time to drive from one customer to the next. Why does the trick fail?</summary>
<p>After a swap, the ways to the jobs before and after them are different. The others notice it. That is a round trip, and it needs subsets.</p>
</details>

<details class="check">
<summary>Two tasks cost energy: “needs 10, costs 2” and “needs 9, costs 8”. Which one goes first?</summary>
<p>Need minus cost is 8 for the first one, and 1 for the second one. So the first one goes first. With 11 you get through: 11, then 9, then 1. The other way round, you would need 18.</p>
</details>

<details class="check">
<summary>For the largest number: does 3 or 30 come first?</summary>
<p>330 is larger than 303, so the 3.</p>
</details>

## Practice

For each one, compare two neighbours first. What do the two orders cost? The solutions begin with the reasons.

1. **The largest number.** Put 3, 30, 34, 5 and 9 next to each other, so that the number is as large as possible. (9534330)
2. **The worst delay.** Jobs with hours and deadline: 3 due at 6, 2 due at 8, 1 due at 9, 4 due at 9, 3 due at 14, 2 due at 15. How late is the latest one, in the best order? (1)
3. **Laundry.** Five loads are washed first, then dried. Minutes: 3 and 6, 5 and 2, 1 and 2, 6 and 6, 7 and 5. There is one machine for each. When is everything finished at the earliest? (24)
4. **Olive oil.** You may take 7 litres home, from three cans: 4 litres for 20 euros, 2 litres for 18, 5 litres for 15. You may take a part of a can. How much is your bottle worth? (41)
5. **Flowers.** Two friends together want four flowers for 2, 5, 6 and 3 euros. The first flower that a person buys costs the normal price, the second one twice as much, the third one three times. How cheap can it get? (21)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Compare the two texts <code>ab</code> and <code>ba</code>. In Python, <code>functools.cmp_to_key</code> makes a sorting rule out of a comparison.</p>
<p><strong>2.</strong> Two neighbours, and the one with the later deadline is first. What happens to the worst delay of the two if you swap them?</p>
<p><strong>3.</strong> “The shortest wash first” needs 27 minutes, “the longest dry first” 25. Make two groups: the loads that wash faster than they dry, and the others. The first group fills up the pile in front of the dryer, and the second one uses it up. So which group goes first?</p>
<p><strong>4.</strong> Everything can be cut, so there is no gap in the bag.</p>
<p><strong>5.</strong> The most expensive ones should get the smallest factor. How many flowers can have the factor 1?</p>
</details>

<details class="check" markdown="1">
<summary>Solutions, and the reasons</summary>

1. **The largest number.** `ab` and `ba` are equally long, so you can simply compare them. And this never contradicts itself. Write each number again and again without an end: 343434…, 333333…, 303030…. The larger row goes first, so every number has a value of its own.
2. **The worst delay.** Two neighbours, and the one with the later deadline is first. Swap them. The one with the earlier deadline is finished earlier now. The other one is now finished when *both* are done. But before the swap, it was the one with the *earlier* deadline that was finished at this moment, and that was an even longer delay. So the worst delay does not grow.
3. **Laundry.** Two loads. If X goes first, X is drying while Y is being washed, and the two overlap for as long as the *shorter* one of them takes. The more overlap, the better. So X goes first if the smaller one of "dry X" and "wash Y" is larger than the smaller one of "dry Y" and "wash X". The two groups are this rule, sorted. It is known as Johnson's rule.
4. **Olive oil.** Suppose that there is still some better oil in a can, and some cheaper oil in the bottle. Swap one spoonful, and the bottle is worth more.
5. **Flowers.** Only two flowers can have the factor 1, and only two more the factor 2. If a more expensive one has the larger factor, swap the factors, and it gets cheaper.

```python
from functools import cmp_to_key
from itertools import permutations


def largest_number(numbers: list[int]) -> str:  # 1. a before b if ab > ba
    words = [str(n) for n in numbers]
    words.sort(key=cmp_to_key(lambda a, b: (b + a > a + b) - (b + a < a + b)))
    return "".join(words)


def latest(jobs: list[tuple[int, int]]) -> int:  # 2. jobs: hours, due. The worst delay
    clock, worst = 0, 0
    for hours, due in sorted(jobs, key=lambda job: job[1]):
        clock += hours
        worst = max(worst, clock - due)
    return worst


def laundry(loads: list[tuple[int, int]]) -> int:  # 3. washing, then drying (Johnson's rule)
    first = sorted((w, d) for w, d in loads if w < d)
    last = sorted(((w, d) for w, d in loads if w >= d), key=lambda load: -load[1])
    return finished(first + last)


def finished(loads: list[tuple[int, int]]) -> int:
    washer = dryer = 0
    for wash, dry in loads:
        washer += wash
        dryer = max(dryer, washer) + dry
    return dryer


def olive_oil(cans: list[tuple[int, int]], bottle: int) -> float:  # 4. litres, euros: any part of a can
    worth = 0.0
    for litres, euros in sorted(cans, key=lambda can: -can[1] / can[0]):
        part = min(litres, bottle)
        worth += euros * part / litres
        bottle -= part
    return worth


def flowers(prices: list[int], friends: int) -> int:  # 5. each friend's 2nd flower costs double, and so on
    prices = sorted(prices, reverse=True)
    return sum(price * (1 + i // friends) for i, price in enumerate(prices))


if __name__ == "__main__":
    print(largest_number([3, 30, 34, 5, 9]))  # 9534330
    print(latest([(3, 6), (2, 8), (1, 9), (4, 9), (3, 14), (2, 15)]))  # 1
    loads = [(3, 6), (5, 2), (1, 2), (6, 6), (7, 5)]
    print(laundry(loads), min(finished(list(p)) for p in permutations(loads)))  # 24 24
    print(olive_oil([(4, 20), (2, 18), (5, 15)], 7))  # 41.0
    print(flowers([2, 5, 6, 3], 2))  # 21
```

</details>
