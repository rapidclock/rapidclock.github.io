---
title: Workshop, The Whole Path
description: "An unknown problem, and nobody tells you whether it is greedy, dynamic programming or neither. This page trains the whole path: find out which one it is and why, turn a broken rule into a table instead of starting again, and arrive at a solution that you can trust. From round to round, you get less help."
level: Advanced
time: 120 min
kind: list
prereqs:
  - /algorithms/greedy/which-one/
  - /algorithms/greedy/does-it-always-work/
next:
  - /algorithms/greedy/field-test/
---

You know both tools now, and you know the questions that tell them apart. But knowing the questions is one thing. Walking the whole path alone is another: from a text that you have never seen before to a solution that you can trust.

On this page, you walk it many times. First you only watch. Then come five rounds with seventeen problems, and in each round, you do more of it yourself. Take one round a day.

<p class="drill-score"></p>

## The map

Nobody looks at a problem and simply *sees* that it is dynamic programming. People begin somewhere, and when they get stuck, they change over. There are two ways in, and it does not matter which one you take first.

```text
"I see a simple rule."               "I see a decision."
         │                                    │
 Try to break it with               What is left after it?
 two, three, four things.           How many different rests?
    │              │                    │             │
 it holds      it breaks               few       far too many
    │              │                    │             │
 Say why.     THE BRIDGE ─────────►  A TABLE     Is one choice
    │                                   │        always safe?
    ▼                                   ▼          │       │
  GREEDY                               DP         yes      no
                                                   ▼       ▼
                                                GREEDY  NEITHER
```

Three things on this map are easy to miss.

- **The bridge.** When your rule breaks, do not throw it away. The broken example contains nearly the whole table, and this page shows you how to get it out.
- **You may go back.** If the same choice wins in every field of your table, there is a rule behind it. Find the reason, and you do not need the table any more.
- **It can also be neither.** Either there is nothing to decide, or what is left after a decision does not get smaller.

And look at the clock. If you are stuck on one of the two ways for five minutes, change to the other one. Whatever you have found out by then will help you there.

## Watch it once: a lift for two

### First version: you may choose who goes together

A small lift has room for **two people**. It starts on the ground floor, goes up, and comes back empty. A trip costs as many floors as its *highest* stop. Six people want to go to the floors 2, 7, 7, 3, 9 and 4, and you may decide who goes together. How few floors are enough?

**I see a rule.** One trip has to go to floor 9, and it costs 9 in any case. So the second place in it is free. Who should get it? The one who would be the most expensive otherwise. So the two highest go together, then the next two: 9 and 7, 7 and 4, 3 and 2. That makes 9 + 7 + 3 = 19.

**Try to break it.** 1, 2, 2: the two 2s go together, then the 1. That is 3, and every other way costs more. 1, 1, 5: that is 5 + 1 = 6, and nothing is better. It holds.

**Say why.** H is the highest one, and S is the second highest. In another plan, H goes with some X, and S with some Y. Swap S and X. The trip with H still costs H. The other trip has cost S, and now it carries X and Y, and both of them go **no higher than S**. So nothing has become more expensive. (If H or S went alone in their plan, it is the same, only with one person less.)

That is greedy, and it is finished. It took three minutes.

### Second version: one sentence more

Now the six people stand in a queue, and **nobody may pass anybody**. The first one gets in, alone or together with the second one, and then it goes on with the next. The queue is 2, 7, 7, 3, 9, 4.

**First look at the old argument.** "Swap S and X." That is not allowed any more. The text has one sentence more, and the argument is dead. So the rule is dead as well.

**I see another rule.** "An empty place is a wasted place, so always two together." 2 and 7, 7 and 3, 9 and 4: that is 7 + 7 + 9 = 23.

**Try to break it.** Do this one yourself. And if you think of a better rule, such as "only if both want to go to the same floor", try to break that one, too.

{% include viz.html type="break-it" game="lift" %}

All four rules break, with two or three people.

And now comes the moment on which everything depends. Most people throw their rule away, look at an empty page, and ask themselves: "So, what is on the note?" But they do not have to ask. The answer is lying right in front of them.

### The bridge

Take the queue 1, 2, 2. Put the two plans one below the other.

| | First trip | Still waiting | Floors |
| --- | --- | --- | --- |
| The rule | 1 and 2 | 2 | 2 + 2 = 4 |
| The better plan | 1 alone | 2, 2 | 1 + 2 = 3 |

Now you only have to read.

- **Where do the two plans go different ways for the first time?** At the first trip: one person, or two. These are the **choices**.
- **What is different about the rest?** Which person is the first one who still waits. This goes on the **note**. It is a single number, `i`.
- **What about the floors that the lift has already gone?** They do not matter to anybody who is still waiting. So they are not on the note. The field holds the fewest floors for **everybody from person `i` on**.

That is the recipe card, and you have not invented anything. You have only compared two plans.

```text
floors(i) = the smaller one of these two:
   alone:      the floor of i         + floors(i + 1)
   together:   the higher one of both + floors(i + 2)

stop:    nobody is waiting: 0. Only one is: alone.
order:   from the end of the queue
```

For our queue, the table looks like this. Fill it in yourself, from right to left, before you look at the numbers.

```text
person i:       0    1    2    3    4    5    nobody
floor:          2    7    7    3    9    4
floors(i):     21   19   16   12    9    4    0
```

So 21 floors: the 2 alone, the two 7s together, the 3 alone, and then 9 and 4. And the judge agrees.

```python
from functools import cache
from itertools import product


def lift(floors: list[int]) -> int:  # recursive: exactly the lines above
    @cache
    def best(i: int) -> int:  # the fewest floors for everybody from i on
        if i == len(floors):
            return 0
        alone = floors[i] + best(i + 1)
        if i + 1 == len(floors):
            return alone
        return min(alone, max(floors[i], floors[i + 1]) + best(i + 2))

    return best(0)


def lift_table(floors: list[int]) -> list[int]:
    # iterative: from the end of the queue
    best = [0] * (len(floors) + 1)
    for i in reversed(range(len(floors))):
        best[i] = floors[i] + best[i + 1]
        if i + 1 < len(floors):
            best[i] = min(best[i], max(floors[i], floors[i + 1]) + best[i + 2])
    return best


def judge(floors: list[int]) -> int:  # every way to make ones and twos
    if len(floors) < 2:
        return sum(floors)
    alone, together = floors[0], max(floors[0], floors[1])
    return min(alone + judge(floors[1:]), together + judge(floors[2:]))


def always_two(floors: list[int]) -> int:
    return sum(max(floors[i:i + 2]) for i in range(0, len(floors), 2))


if __name__ == "__main__":
    queue = [2, 7, 7, 3, 9, 4]
    print("always two together:", always_two(queue))
    print("the table:", lift_table(queue))

    small = [list(row) for n in range(1, 7) for row in product((1, 2, 3, 4), repeat=n)]
    assert all(lift(row) == lift_table(row)[0] == judge(row) for row in small)
    wrong = sum(always_two(row) != judge(row) for row in small)
    print(f"{len(small)} small queues: the table is always right, the rule is wrong {wrong} times")
```

```text
always two together: 23
the table: [21, 19, 16, 12, 9, 4, 0]
5460 small queues: the table is always right, the rule is wrong 641 times
```

### The bridge for every problem

<div class="recipe" markdown="1">

| The bridge | What you do |
| --- | --- |
| 1. Two plans | Take the *smallest* example in which the rule loses. Write down what the rule does, and below it, what is better |
| 2. The choices | Where do the two go different ways for the first time? What they do there are your choices. Is there anything else that somebody could do at this place? |
| 3. The note | What is left after each of them? Whatever is **different** about the two rests goes on the note, and nothing else |
| 4. The number | What was paid or won until then does not go on the note. The field holds the best for the *rest* |
| 5. Holes | Is the rest full of holes, this one gone and that one not? Then fix an order, and decide one after the other: with it, or without it |
| 6. Everything | Does the note still need *everything* that has happened? Then a table is only possible for about 20 things |

</div>

## Round 1: Which one, and why?

Five problems. Take two minutes for each, and say your answer aloud before you look at the lines. You only get the point if the **reason** is right, too. Some of the lines have the right name with a wrong reason. That is luck, and luck does not help you with the next problem.

### 1. An hour in the car

You have four podcasts of 40, 35, 25 and 10 minutes, and 60 minutes in the car. You want to fill the hour as well as possible, but no podcast may be cut off.

{% include drill.html id="which-podcasts" %}

### 2. Apples from your tree

Every morning, your tree gives you some apples. Some of them are good for this day only, others stay good for a few days or for a whole week, and you can see it when you pick them. You eat one apple a day. You want to eat as many as possible before they go bad.

{% include drill.html id="which-apples" %}

### 3. A bar of chocolate

A bar has 4 × 6 pieces. You take one piece of it, and break it along a line. You go on like this, until there are only single pieces. You may never break two pieces at the same time. How few breaks are enough?

{% include drill.html id="which-chocolate" %}

### 4. Numbers on a shelf

Books stand on a shelf, with the numbers 3, 8, 4, 5, 9, 6 and 7. You may take books out, but you may not move any. In the end, the numbers should rise from left to right. How few books have to go?

{% include drill.html id="which-books" %}

### 5. Two baskets

Three kinds of fruit trees stand along a road: `A C B B A B A A C B`. You have two baskets, and each of them is for one kind only. You begin at any tree, walk on, and pick from *every* tree. As soon as you come to a third kind, it is over. From how many trees can you pick?

{% include drill.html id="which-baskets" %}

## Round 2: Over the bridge

In these three problems, a rule has just been broken. Now you turn it into a table: compare the two plans, read off the note, and then write the program yourself, before you look at the solution.

### 6. The next one is free

Prices on a shelf, from left to right: 3, 1, 6, 2, 9 and 4 euros. For each thing that you pay for, you may take the **next one on the shelf** for free. You need all six things. How little can you pay?

**The rule:** whenever something is free, take it. That costs 3 + 6 + 9 = 18 euros.

{% include viz.html type="break-it" game="free" list="3, 1, 6, 2, 9, 4" %}

The smallest example in which the rule loses is 1, 1, 2. Here are the two plans.

| | 1 | 1 | 2 | Euros |
| --- | --- | --- | --- | --- |
| The rule | paid | free | paid | 3 |
| The better plan | paid | paid, although it is free | free | 2 |

{% include drill.html id="note-free" %}

Now write it, first as a function that asks itself, and then as a loop. You should get 10 euros.

<details class="check" markdown="1">
<summary>A solution, with a judge</summary>

The loop only ever needs the two fields of the next thing. So two numbers are enough.

```python
from functools import cache
from itertools import product


def asking(prices: list[int]) -> int:  # recursive
    @cache
    def best(i: int, free: bool) -> int:
        # the least money for everything from i on
        if i == len(prices):
            return 0
        pay = prices[i] + best(i + 1, True)
        return min(pay, best(i + 1, False)) if free else pay

    return best(0, False)  # the first thing on the shelf is not free


def loop(prices: list[int]) -> int:
    # iterative: the same two fields for each thing, from the end
    not_free = free = 0
    for price in reversed(prices):
        pay = price + free
        not_free, free = pay, min(pay, not_free)
    return not_free


def judge(prices: list[int]) -> int:  # all ways to pay for some of the things
    n, best = len(prices), sum(prices)
    for paid in product((True, False), repeat=n):
        if all(paid[i] or (i > 0 and paid[i - 1]) for i in range(n)):
            best = min(best, sum(price for price, yes in zip(prices, paid) if yes))
    return best


if __name__ == "__main__":
    print(asking([3, 1, 6, 2, 9, 4]))  # 10: the 6 and the 9 are free
    small = [list(row) for n in range(1, 8) for row in product((1, 2, 3), repeat=n)]
    assert all(asking(row) == loop(row) == judge(row) for row in small)
```

</details>

### 7. Ice creams with stars

You know this one from the [first workshop](/algorithms/greedy/does-it-always-work/). You have 7 euros. The ice creams cost 3, 1, 4, 2, 5 and 7 euros, and they have 6, 2, 7, 1, 3 and 8 stars. "The cheapest one first" has lost, and the smallest example was this one: 1 € with 1 star, 2 € with 2 stars, and 2 euros in your pocket.

| | First one | What is left | Stars |
| --- | --- | --- | --- |
| The rule | taken | the second one, and 1 euro | 1 |
| The better plan | not taken | the second one, and 2 euros | 2 |

{% include drill.html id="note-stars" %}

<details class="check" markdown="1">
<summary>A solution, with a judge</summary>

```python
from functools import cache
from itertools import combinations, product


def most_stars(ice_creams: list[tuple[int, int]], money: int) -> int:
    # every ice cream is (euros, stars)
    @cache
    def best(i: int, left: int) -> int:
        # the most stars with the ice creams from number i on
        if i == len(ice_creams):
            return 0
        price, stars = ice_creams[i]
        without = best(i + 1, left)
        return without if price > left else max(without, stars + best(i + 1, left - price))

    return best(0, money)


def judge(ice_creams: list[tuple[int, int]], money: int) -> int:
    sizes = range(len(ice_creams) + 1)
    selections = [some for size in sizes for some in combinations(ice_creams, size)]
    return max(sum(s for _, s in some) for some in selections if sum(p for p, _ in some) <= money)


if __name__ == "__main__":
    print(most_stars([(3, 6), (1, 2), (4, 7), (2, 1), (5, 3), (7, 8)], 7))  # 13
    kinds = list(product((1, 2, 3), (1, 2, 3)))
    small = [list(some) for some in combinations(kinds, 4)]
    assert all(most_stars(some, money) == judge(some, money) for some in small for money in range(9))
```

</details>

### 8. The torch at the bridge

This one is from the first workshop, too. Four people need 1, 2, 5 and 10 minutes for a bridge, at most two can go at the same time, and nobody goes without the only torch. "The fastest one brings the others over" takes 19 minutes, and 17 are possible.

Compare the two plans at a moment when the torch is back, and the people who are still here are not the same.

| | First | Still here |
| --- | --- | --- |
| The rule | 1 and 10 go over, 1 comes back | 1, 2, 5 |
| The better plan | 1 and 2 go over, 1 comes back, 5 and 10 go over, 2 comes back | 1, 2 |

(The rule may bring the slowest one over first. The sum stays the same.)

{% include drill.html id="note-torch" %}

What are the stops? Then write it.

<details class="check" markdown="1">
<summary>A solution, with a judge</summary>

The stops are nobody, one person and two people. One or two people simply go over, and nobody has to come back.

```python
import heapq
from itertools import combinations, combinations_with_replacement


def minutes(times: list[int]) -> int:
    t = [0, *sorted(times)]  # t[1] is the fastest one
    best = [0] + t[1:3]  # nobody, one person, two people
    for n in range(3, len(t)):
        # the fastest one brings number n over, and comes back
        one_slow = t[n] + t[1] + best[n - 1]
        # the two slowest go together
        two_slow = t[2] + t[1] + t[n] + t[2] + best[n - 2]
        best.append(min(one_slow, two_slow))
    return best[len(times)]


def judge(times: list[int]) -> int:
    # every way of crossing, always the quickest state first
    everybody = frozenset(range(len(times)))
    queue, seen, tie = [(0, 0, everybody, True)], set(), 0
    while queue:
        clock, _, here, torch_here = heapq.heappop(queue)
        if not here:
            return clock
        if (here, torch_here) in seen:
            continue
        seen.add((here, torch_here))
        side = here if torch_here else everybody - here
        for who in [*combinations(side, 1), *combinations(side, 2)]:
            tie += 1
            now_here = here - set(who) if torch_here else here | set(who)
            heapq.heappush(queue, (clock + max(times[p] for p in who), tie, now_here, not torch_here))
    raise ValueError("nobody can cross")


if __name__ == "__main__":
    print(minutes([1, 2, 5, 10]))  # 17
    small = [list(some) for n in range(1, 6) for some in combinations_with_replacement(range(1, 6), n)]
    assert all(minutes(times) == judge(times) for times in small)
```

</details>

## Round 3: One machine, three answers

A machine shows a number, and it has a few buttons. You want to see another number, with as few presses as possible. You will meet three machines that look almost the same.

### 9. The buttons +1 and ×2

The machine shows 0, and you want 22. "Double whenever you can" gives 1, 2, 4, 8, 16, and then you have to press +1 six times. Together, that is 11 presses.

Here is a trick that often helps: **begin at the end.** Where can the 22 have come from? From 21 with +1, or from 11 with ×2.

**The rule, from the end:** if the number is even, halve it. If it is odd, take 1 away. That gives 22, 11, 10, 5, 4, 2, 1, 0. Only 7 presses.

{% include drill.html id="machine-why" %}

### 10. One more button: ×3

The new machine has +1, ×2 and ×3. The rule grows with it: from the end, divide by 3 if you can, otherwise by 2, and otherwise take 1 away.

1. Break it.
2. Which sentence of the argument from exercise 9 has died?
3. Go over the bridge, and fill in the table up to 10 by hand.

{% include viz.html type="break-it" game="machine" %}

<details class="check" markdown="1">
<summary>What has happened</summary>

**1.** The rule loses for the first time at 10. It goes 10, 5, 4, 2, 1, 0, and that is 5 presses. But 10, 9, 3, 1, 0 are only 4.

**2.** "With an even number, halving is always safe." Taking 1 away from the 10 leads to a 9, and there, a new door is open that was closed at the 10.

**3.** The two plans go different ways at the first step: one halves, and the other takes 1 away. After that, one stands at 5 and the other at 9. Nothing else is different, so the **number** is the note. The choices are: take 1 away, divide by 2, divide by 3.

```text
number:     0   1   2   3   4   5   6   7   8   9   10
presses:    0   1   2   2   3   4   3   4   4   3    4
```

</details>

### 11. The buttons ×2 and −3

The last machine shows 4, and you want to see 7. It has only two buttons, ×2 and −3. (It can be done with four presses: 4, 8, 5, 10, 7.)

{% include drill.html id="machine-back" %}

## Round 4: You get only the questions

From now on, there are no lines to choose from. There are only questions, in the right order. Write down your answer to each one before you read the next.

### 12. Cutting the cake

A cake has 3 × 4 pieces. You cut it along its lines, until there are only single pieces. The two horizontal lines cost 2 and 5, and the three vertical ones cost 4, 1 and 3. You always cut *one* piece of cake along *one* line, from edge to edge, and you pay the price of this line. So if the cake is already in three parts, a line that goes through all three of them has to be paid three times. How cheap can it be?

1. What does it cost to cut all horizontal lines first, and then all the vertical ones? And the other way round?
2. When do you pay for a line only once, and when several times?
3. For which line would you like to pay only once? Make a rule out of it, and try to break it with a smaller cake.
4. Look at one single place where a horizontal line and a vertical one cross. What happens there, in *every* plan?

<details class="check">
<summary>First hint</summary>
<p>For question 1: 31 and 36. The order matters, so there is something to decide.</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>For question 4: one of the two lines is cut first. What has it done to the other one at this place? This is something that nobody can avoid, so it smells of a ceiling.</p>
</details>

<details class="check" markdown="1">
<summary>The answer, with a judge</summary>

**Greedy.** Cut the most expensive line first: 5, 4, 3, 2, 1. That costs 5 + 2 × 4 + 2 × 3 + 3 × 2 + 3 × 1 = **28**.

**Why? A ceiling.** Every line has to be paid at least once: 2 + 5 + 4 + 1 + 3 = 15. And wherever two lines cross, one of them is cut first. It divides the other one at this place, so the other one has to be paid once more. Nobody can avoid that, at none of the six crossings. At best, it is the **cheaper** one of the two that is divided. For the line of 2, these are 2, 1 and 2, and for the line of 5, they are 4, 1 and 3. That makes 13 more. So nobody pays less than 28.

And with the rule, it is always the cheaper one that is divided, because the more expensive one was cut first.

(If you have made a table, "for each rectangle, which line first?", it is right as well. That is a problem from [Ranges](/algorithms/dynamic-programming/ranges/). It is slower, but it makes a good judge.)

```python
from functools import cache
from itertools import product


def cake(horizontal: list[int], vertical: list[int]) -> int:
    # the most expensive line first
    total, rows, columns = 0, 1, 1
    lines = [(price, "h") for price in horizontal] + [(price, "v") for price in vertical]
    for price, direction in sorted(lines, reverse=True):
        if direction == "h":
            total, rows = total + price * columns, rows + 1
        else:
            total, columns = total + price * rows, columns + 1
    return total


def ceiling(horizontal: list[int], vertical: list[int]) -> int:
    # every line once, and at each crossing the cheaper one of the two once more
    return sum(horizontal) + sum(vertical) + sum(min(h, v) for h in horizontal for v in vertical)


def judge(horizontal: list[int], vertical: list[int]) -> int:
    # a table over all pieces of cake
    @cache
    def cost(top: int, bottom: int, left: int, right: int) -> int:
        ways = []
        for i in range(top, bottom):
            ways.append(horizontal[i] + cost(top, i, left, right) + cost(i + 1, bottom, left, right))
        for i in range(left, right):
            ways.append(vertical[i] + cost(top, bottom, left, i) + cost(top, bottom, i + 1, right))
        return min(ways, default=0)

    return cost(0, len(horizontal), 0, len(vertical))


if __name__ == "__main__":
    print(cake([2, 5], [4, 1, 3]), ceiling([2, 5], [4, 1, 3]))  # 28 28
    prices = [list(row) for n in range(4) for row in product((1, 2, 3), repeat=n)]
    assert all(cake(h, v) == ceiling(h, v) == judge(h, v) for h in prices for v in prices)
```

</details>

### 13. Two ice cream vans

Children live along a street, at the numbers 1, 2, 4, 9, 10 and 16. Two ice cream vans may stop wherever you like, and every child walks to the nearer one. How few steps do the children have to walk, all together?

1. What would you do with only *one* van? You have solved this in the first workshop.
2. Which children go to the left van, and which to the right one? Can it happen that 1 and 9 go to the left one, and 2 goes to the right one?
3. So you only have to decide where the street is divided. Is there a rule for that, such as "where the gap is the largest"? Try to break it.
4. Go over the bridge. What are the choices, and what is left? And what has to be on the note if there are three vans, or ten?

{% include viz.html type="break-it" game="vans" %}

<details class="check">
<summary>First hint</summary>
<p>For question 2: no. Each van gets one piece of the street. Whoever lives between two children of the same van goes there as well.</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>For question 4: decide only where the <em>first</em> group ends. After that, all children behind it are left, and one van less.</p>
</details>

<details class="check" markdown="1">
<summary>The answer, with a judge</summary>

**Both.** Outside, there is a table, and inside, there is a rule.

- **Inside a group**, there is nothing to weigh up. The van stops at the middle child, and you know why.
- **Outside**, no rule survives, so it is a table. `best(i, vans)` holds the fewest steps for the children from number `i` on, with so many vans. The choices are all the places where the first group can end. The stop: no children left, 0 steps. And if there are children but no vans, it is impossible.

With two vans, the groups are 1, 2, 4 and 9, 10, 16. That makes 3 + 7 = **10** steps. The largest gap lies before the last child, and with this division, they would walk 16 steps.

```python
from functools import cache
from itertools import combinations, combinations_with_replacement


def steps(children: tuple[int, ...]) -> int:  # one van, at the middle child
    middle = children[len(children) // 2]
    return sum(abs(home - middle) for home in children)


def vans(homes: list[int], count: int) -> int:
    row = tuple(sorted(homes))

    @cache
    def best(i: int, left: int) -> float:
        # the fewest steps for the children from i on, with this many vans
        if i == len(row):
            return 0
        if left == 0:
            return float("inf")  # somebody has no van
        return min(steps(row[i:j]) + best(j, left - 1) for j in range(i + 1, len(row) + 1))

    return int(best(0, count))


def judge(homes: list[int], count: int) -> int:
    # the vans at all possible places
    places = range(min(homes), max(homes) + count)
    return min(sum(min(abs(h - van) for van in some) for h in homes) for some in combinations(places, count))


if __name__ == "__main__":
    street = [1, 2, 4, 9, 10, 16]
    print([vans(street, count) for count in (1, 2, 3)])  # [28, 10, 4]
    small = [list(row) for n in range(1, 6) for row in combinations_with_replacement(range(1, 8), n)]
    assert all(vans(row, count) == judge(row, count) for row in small for count in (1, 2, 3))
```

</details>

### 14. Brackets with jokers

A text has only the signs `(`, `)` and `*`. Every star may become a `(`, a `)`, or nothing at all. Can you choose the stars so that all brackets fit together, as in `(()())`? Take `(*(*)` and `(**(()`.

1. First without stars. You read from left to right. What do you have to remember?
2. Now there is a star, and you do not know what it will become. So which numbers are *possible* now? Write down all of them after each sign, for both texts.
3. This is a table already, and it solves the problem. But look at your rows. What do they all have in common?
4. So how much of the table do you really need?

<details class="check">
<summary>First hint</summary>
<p>For question 1: only how many brackets are open. It must never be less than 0, and at the end, it has to be 0.</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>For question 2: after <code>(</code> it is 1. After the star, it is 0, 1 or 2. After the next <code>(</code>, it is 1, 2 or 3.</p>
</details>

<details class="check" markdown="1">
<summary>The answer, with a judge</summary>

**First a table, and then a rule.** This is the way back on the map.

```text
(*(*)                 (**(()

     0                     0
(    1                (    1
*    0 1 2            *    0 1 2
(    1 2 3            *    0 1 2 3
*    0 1 2 3 4        (    1 2 3 4
)    0 1 2 3          (    2 3 4 5
                      )    1 2 3 4

there is a 0: yes     there is no 0: no
```

There is never a gap in these rows. A bracket moves all numbers by one, and a star makes the row one longer on both sides. (If there would be a −1, it is left out.) So it is enough to remember the **smallest** and the **largest** number. If the largest one falls below 0, there is one `)` too many. And if the smallest one is 0 at the end, it is possible.

You have not guessed this rule. You have read it off your table, and so you know why it is right.

```python
from itertools import product


def possible(text: str) -> list[list[int]]:
    # the table: how many brackets can be open after each character
    rows = [[0]]
    for character in text:
        steps = {"(": (1,), ")": (-1,), "*": (-1, 0, 1)}[character]
        rows.append(sorted({n + step for n in rows[-1] for step in steps if n + step >= 0}))
    return rows


def fits(text: str) -> bool:
    # the rule: only the smallest and the largest of these numbers
    fewest = most = 0
    for character in text:
        fewest += 1 if character == "(" else -1
        most += -1 if character == ")" else 1
        if most < 0:
            return False  # one closing bracket too many, whatever the stars are
        fewest = max(fewest, 0)
    return fewest == 0


def judge(text: str) -> bool:  # every star is tried as every sign
    def works(brackets: str) -> bool:
        while "()" in brackets:
            brackets = brackets.replace("()", "")
        return not brackets

    choices = [("(", ")", "") if character == "*" else (character,) for character in text]
    return any(works("".join(some)) for some in product(*choices))


if __name__ == "__main__":
    for text in ("(*(*)", "(**(()"):
        print(text, fits(text), possible(text))
    texts = ["".join(some) for n in range(1, 8) for some in product("()*", repeat=n)]
    assert all(fits(text) == (0 in possible(text)[-1]) == judge(text) for text in texts)
```

</details>

## Round 5: You get only the text

This is how it looks out there. Take at least 20 minutes for each problem. At the end, you should have three things: a rule or a table, a reason, and a judge that agrees with you.

### 15. Two numbers

Make two numbers out of the digits 6, 8, 4, 5, 2 and 3. Use every digit once. The sum of the two numbers should be as small as possible.

<details class="check">
<summary>First hint</summary>
<p>Try it with the digits 1, 2 and 3 first, and then with 1, 2, 3 and 4. Where do the small digits go?</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>A digit at the front counts 100 times as much as one at the end. Take a plan in which a larger digit stands at a place that counts more than the place of a smaller one, and swap the two.</p>
</details>

<details class="check" markdown="1">
<summary>The answer, with a judge</summary>

**Greedy.** Sort the digits, and give them to the two numbers in turn: 2 4 6 and 3 5 8. The sum is 246 + 358 = **604**.

**Why? The swap.** Only the *places* count: ones, tens, hundreds. If a larger digit stands at a place that counts more than the place of a smaller digit, swap the two, and the sum becomes smaller. So the two smallest digits stand at the two front places, the next two behind them, and so on. Which of the two numbers gets which one does not matter, because the two places count the same.

And both numbers should be equally long, or differ by one digit. If one is longer than that, take its first digit, and put it in front of the shorter number. There, it counts less.

```python
from itertools import combinations_with_replacement, permutations


def smallest_sum(digits: list[int]) -> int:
    numbers = [0, 0]
    # the small digits to the front, in turn
    for i, digit in enumerate(sorted(digits)):
        numbers[i % 2] = 10 * numbers[i % 2] + digit
    return sum(numbers)


def judge(digits: list[int]) -> int:  # every order, cut at every place
    texts = {"".join(map(str, order)) for order in permutations(digits)}
    return min(int(text[:cut]) + int(text[cut:]) for text in texts for cut in range(1, len(text)))


if __name__ == "__main__":
    print(smallest_sum([6, 8, 4, 5, 2, 3]))  # 604
    small = [list(some) for n in range(2, 6) for some in combinations_with_replacement(range(1, 7), n)]
    assert all(smallest_sum(digits) == judge(digits) for digits in small)
```

</details>

### 16. The quiz

There are six questions in a quiz, one after the other. Before it starts, you can see how many points each of them brings. But they are hard work. After each answer, you have to sit out some of the next questions. You may also pass on a question, and that costs nothing.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Points | 2 | 9 | 4 | 8 | 7 | 7 |
| Then sit out | 2 | 0 | 1 | 3 | 0 | 3 |

How many points can you get?

<details class="check">
<summary>First hint</summary>
<p>Two rules come to mind: “answer every question that you are allowed to answer” gives 10 points here, and “always the one with the most points” gives 17. The best is 27. Break both rules with two or three questions.</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>Two questions are enough for the first rule. Question 1 brings 1 point, and then you sit out one. Question 2 brings 2 points. Put the two plans one below the other. What is different about the rest?</p>
</details>

<details class="check" markdown="1">
<summary>The answer, with a judge</summary>

**Dynamic programming.** One plan answers question 1, and then nothing is left. The other one passes, and then question 2 is left. So the choices are *answer* or *pass*, and the only thing that is different is **which question comes next**. How many points you have so far does not matter for the rest.

`best(i)` holds the most points from question `i` on. Pass: `best(i + 1)`. Answer: the points of `i`, plus `best` of the first question after the ones that you sit out. The larger one counts. The stop: after the last question, 0. The order: from the end.

```text
question:      1    2    3    4    5    6    end
best(i):      27   27   18   14   14    7    0
```

It is **27**: 9 + 4 + 7 + 7, the questions 2, 3, 5 and 6.

```python
from itertools import product


def most_points(questions: list[tuple[int, int]]) -> list[int]:
    # every question is (points, how many you sit out)
    n = len(questions)
    best = [0] * (n + 1)  # best[i]: the most points from question i on
    for i in reversed(range(n)):
        points, rest = questions[i]
        best[i] = max(best[i + 1], points + best[min(n, i + 1 + rest)])
    return best


def judge(questions: list[tuple[int, int]]) -> int:
    # all ways to answer some of the questions
    n, most = len(questions), 0
    for answered in product((False, True), repeat=n):
        if not any(answered[i] and any(answered[i + 1:i + 1 + questions[i][1]]) for i in range(n)):
            most = max(most, sum(points for (points, _), yes in zip(questions, answered) if yes))
    return most


if __name__ == "__main__":
    quiz = [(2, 2), (9, 0), (4, 1), (8, 3), (7, 0), (7, 3)]
    print(most_points(quiz))  # [27, 27, 18, 14, 14, 7, 0]
    kinds = list(product((1, 2, 3), (0, 1, 2)))
    small = [list(some) for n in range(1, 5) for some in product(kinds, repeat=n)]
    assert all(most_points(some)[0] == judge(some) for some in small)
```

</details>

### 17. The news

Ann has news for the whole firm. Each person can only talk to one other person at a time, and a call takes one minute. Everybody calls only the people directly below them, one after the other, as soon as they know the news themselves.

```text
Ann ─┬─ Ben ─┬─ Di ─┬─ Gus
     │       │      └─ Hal
     │       ├─ Ed
     │       └─ Fay
     │
     └─ Cy ─── Ida ─── Jo ─── Kim ─── Lou
```

In which order should they call, so that everybody knows it as early as possible? How many minutes does it take?

<details class="check">
<summary>First hint</summary>
<p>What does a single person decide? Only the order of their own calls. And what do they have to know about the people below them to do that?</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>Suppose that Ann knows this: when Ben has the news, it takes 3 more minutes until everybody below Ben has it. For Cy, it takes 4. Whom does she call first?</p>
</details>

<details class="check">
<summary>Third hint</summary>
<p>You know this argument. There was a cook with four guests, and some of them ate for a long time.</p>
</details>

<details class="check" markdown="1">
<summary>The answer, with a judge</summary>

**Both, once more.** Outside, there is a table over the [tree](/algorithms/dynamic-programming/trees-and-dags/). `minutes(person)` is the time from the moment at which this person knows the news, until everybody below knows it. The stop: nobody below, 0 minutes.

Inside, there is a rule: **first call the one who needs the longest.** It is the cook from the first workshop. A call takes one minute, like cooking, and what happens below goes on at the same time, like eating. So the same swap shows that it is always right.

Ben needs 3 minutes, and Cy needs 4. So Ann calls Cy first, and then Ben: 1 + 4 = 5 and 2 + 3 = 5. After **5 minutes**, everybody knows it. If she calls Ben first, because there are more people below Ben, it takes 6.

```python
from itertools import permutations, product

People = dict[str, list[str]]  # whom does everybody call?


def minutes(people: People, person: str) -> int:
    """From the moment at which this person knows it, until everybody below knows it."""
    below = sorted((minutes(people, other) for other in people.get(person, [])), reverse=True)
    return max((call + rest for call, rest in enumerate(below, 1)), default=0)


def judge(people: People, person: str) -> int:
    # all orders of calls, at every person
    below = [judge(people, other) for other in people.get(person, [])]
    return min(max((call + rest for call, rest in enumerate(order, 1)), default=0) for order in permutations(below))


if __name__ == "__main__":
    firm = {"Ann": ["Ben", "Cy"], "Ben": ["Di", "Ed", "Fay"], "Di": ["Gus", "Hal"],
            "Cy": ["Ida"], "Ida": ["Jo"], "Jo": ["Kim"], "Kim": ["Lou"]}
    print({name: minutes(firm, name) for name in ("Di", "Ben", "Cy", "Ann")})
    # every tree with up to 7 people: person 1 is below 0, person 2 below 0 or 1, and so on
    for size in range(1, 8):
        for above in product(*(range(i) for i in range(1, size))):
            tree: People = {}
            for i, boss in enumerate(above, 1):
                tree.setdefault(str(boss), []).append(str(i))
            assert minutes(tree, "0") == judge(tree, "0")
```

</details>

## How did it go?

| You got stuck | Then go back to |
| --- | --- |
| at "which one, and why?" | the three questions in [Greedy, DP or Neither?](/algorithms/greedy/which-one/), Steps 1 to 3 |
| when you had to find or break a rule | [Find a Rule, Then Break It](/algorithms/greedy/find-and-break/) |
| when you had to say why it always works | the [first workshop](/algorithms/greedy/does-it-always-work/) |
| at the note | the bridge above, and [Finding the Subproblem](/algorithms/dynamic-programming/finding-the-state/) |
| when the note was clear, but the program was not | [Recursive to Iterative and Back](/algorithms/dynamic-programming/recursive-and-iterative/) |

You are ready for the [field test](/algorithms/greedy/field-test/) if you have solved two of the three problems in Round 5 without opening an answer.

And here is a habit that is worth more than a hundred problems. When you have solved one, do not go on at once. Ask yourself: **which single sentence of the text would have to change, so that the other tool is the right one?** With the lift, it was "nobody may pass anybody". Whoever can answer this has not learned a solution. They have understood the problem.
