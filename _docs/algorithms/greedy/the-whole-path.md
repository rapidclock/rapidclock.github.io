---
title: Workshop, The Whole Path
description: "An unknown problem, and nobody tells you whether it is greedy, dynamic programming or neither. This page trains the whole path: find out which one it is and why, turn a broken rule into a table instead of starting again, and arrive at a solution that you can trust. From round to round, you get less help."
level: Advanced
time: 180 min
kind: list
prereqs:
  - /algorithms/greedy/which-one/
  - /algorithms/greedy/does-it-always-work/
next:
  - /algorithms/greedy/field-test/
---

You know both tools now, and you know the questions that tell them apart. But knowing the questions is one thing. Walking the whole path alone is another: from a text that you have never seen before to a solution that you can trust.

On this page, you walk it many times. First you only watch. Then come five rounds with eighteen problems, and in each round, you do more of it yourself. Take one round a day, and two days each for the last two.

<p class="drill-score"></p>

## The map

Nobody looks at a problem and simply *sees* that it is dynamic programming. People begin somewhere, and when they get stuck, they change over. There are two ways in. Take the one that you see first, because each of them leads over to the other one.

<div class="roads">
<div markdown="1">

<p class="road-name">“I see a simple rule.”</p>

1. Try to break it with two, three, four things.
   - It holds? Say why. **Greedy.**
   - And every other rule holds as well? **Neither.** There is nothing to decide.
2. It breaks. Is there another rule on your list?
   - Yes? Begin again with this one.
3. No rule is left. Ask questions 1 and 2 on the other side first. Twice yes? Then cross **the bridge**.
   - It leads to **a table**, and that is dynamic programming.

</div>
<div markdown="1">

<p class="road-name">“I see a decision.”</p>

1. Do I decide more than once, and does it matter what I choose?
   - No? **Neither.** Count, or simply try every possibility.
2. Is the rest always *smaller* after a choice?
   - No? **Neither.** Search in waves.
3. How many different rests are there?
   - At most some millions? **A table**, and that is dynamic programming.
4. There are far more. Is one choice always safe?
   - Yes? **Greedy.** No? **Neither.**

</div>
</div>

Three things on this map are easy to miss.

- **The bridge.** When your last rule breaks, do not throw it away. The broken example contains nearly the whole table, and this page shows you how to get it out.
- **You may go back.** Perhaps the same choice wins in every field of your table, and in the tables of other examples, too. Or all your rows look alike. Then there may be a rule behind it. Try to break it, and look for the reason. If you find one, you do not need the table any more.
- **It can also be neither.** That is not a failure. Most of the time, it means that something simpler is enough.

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

**First look at the old argument.** "Swap S and X." That is not allowed any more, so the argument is dead. This is a warning: look at the rule again. "The two highest go together." The 9 and a 7 do not stand side by side in the queue, so they cannot go together at all. One sentence more in the text, and the rule is gone.

**I see another rule.** "An empty place is a wasted place, so always two together." 2 and 7, 7 and 3, 9 and 4: that is 7 + 7 + 9 = 23.

**Try to break it.** Do this one yourself. And if you think of a better rule, such as "only if both want to go to the same floor", try to break that one, too.

{% include viz.html type="break-it" game="lift" %}

The box has four rules, and all of them break, with two or three people.

And now comes the moment on which everything depends. Most people throw their rule away, look at an empty page, and ask themselves: "So, what is on the note?" But they do not have to ask. The answer is lying right in front of them.

### The bridge

Take the queue 1, 2, 2. Put the two plans one below the other.

| | First trip | Still waiting | Floors |
| --- | --- | --- | --- |
| The rule | 1 and 2 | 2 | 2 + 2 = 4 |
| The better plan | 1 alone | 2, 2 | 1 + 2 = 3 |

Now you only have to read.

- **Where do the two plans go different ways for the first time?** At the first trip: one person, or two. These are the **choices**.
- **What is left after each of them?** The queue from some person on. So the **note** says how far you are: who is the first one who still waits? It is a single number, `i`. Nothing else is different about the two rests.
- **What about the floors that the lift has already gone?** They do not matter to anybody who is still waiting. So they are not on the note. The field holds the fewest floors for **everybody from person `i` on**.

That is the recipe card, and you have not invented anything. You have only compared two plans.

```text
floors(i) = the smaller one of

alone:     the floor of i
           + floors(i + 1)
together:  the higher of the two
           + floors(i + 2)

stop:   nobody waits: 0
        only one waits: alone
order:  from the end of the queue
```

Now fill in the table for our queue yourself, from right to left. Write the floors 2, 7, 7, 3, 9 and 4 on a piece of paper, a 0 behind the last one, and begin with the 4.

<details class="check" markdown="1">
<summary>The table</summary>

```text
floor:   2  7  7  3  9  4
best:   21 19 16 12  9  4  0
```

So 21 floors: the 2 alone, the two 7s together, the 3 alone, and then 9 and 4.

</details>

Here is the whole thing as a program, and the judge agrees.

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

    floors = (1, 2, 3, 4)
    small = [list(row) for n in range(1, 7) for row in product(floors, repeat=n)]
    assert all(lift(row) == lift_table(row)[0] == judge(row) for row in small)
    wrong = sum(always_two(row) != judge(row) for row in small)
    print(f"{len(small)} small queues, and the table is always right")
    print(f"the rule is wrong {wrong} times")
```

```text
always two together: 23
the table: [21, 19, 16, 12, 9, 4, 0]
5460 small queues, and the table is always right
the rule is wrong 641 times
```

### The bridge for every problem

<div class="recipe" markdown="1">

| The bridge | What you do |
| --- | --- |
| 1. Two plans | Take the *smallest* example in which the rule loses. Write down what the rule does, and below it, what is better |
| 2. The choices | Where do the two go different ways for the first time? What they do there are your choices. Is there anything else that somebody could do at this place? |
| 3. The note | What is left after each of them? Write down **how far you are**. Then add whatever else is **different** about the two rests: money, free or not, what came last. And then the test: can two *other* beginnings have the same note, but not the same future? Then something is still missing |
| 4. The number | What was paid or won until then does not go on the note. The field holds the best for the *rest* |
| 5. The rule | For each choice: what it costs or brings, and the field of its rest. The best one counts. Then the stop, the order, and the field with the answer |
| Holes? | Is the rest full of holes, this one gone and that one not? Then fix an order, and decide one after the other: with it, or without it |
| Everything? | Does the note still need *everything* that has happened? Then a table is only possible for about 20 things |

</div>

And why is a table always right? You do not have to look for a new reason each time, because it is always the same one: **every choice is tried, and whoever has the same note has the same future.** So there are only two things that you have to check. Is every choice on your list? And does the same note really mean the same future?

## Round 1: Which one, and why?

Five problems. Take two minutes for each, go down the map, and say your answer aloud before you look at the lines. You only get the point if the **reason** is right, too. Some of the lines have the right name with a wrong reason. That is luck, and luck does not help you with the next problem. And sometimes a table works, but something much simpler works as well. Then the simpler one counts. But always imagine a thousand things, and not only the few in the text.

### 1. An hour in the car

You have four podcasts of 40, 25, 15 and 35 minutes, and 60 minutes in the car. You want to fill the hour as well as possible, but no podcast may be cut off.

{% include drill.html id="which-podcasts" %}

### 2. Apples from your tree

Every morning, your tree gives you some apples. Some of them are good for this day only, others stay good for a few days or for a whole week, and you can see it when you pick them. You eat one apple a day. You want to eat as many as possible before they go bad.

{% include drill.html id="which-apples" %}

### 3. A bar of chocolate

A bar has 4 × 6 squares. You break it along a line, and you have two parts. Then you take one part, and break it along a line. You go on like this, until there are only single squares. You may never break two parts at the same time. How few breaks are enough?

{% include drill.html id="which-chocolate" %}

### 4. Numbers on a shelf

Books stand on a shelf, with the numbers 3, 8, 4, 5, 9, 6 and 7. You may take books out, but you may not move any. In the end, the numbers should rise from left to right. How few books have to go?

{% include drill.html id="which-books" %}

### 5. Two baskets

Three kinds of fruit trees stand along a road: `A C B B A B A A C B`. You have two baskets, and each of them is for one kind only. You begin at any tree, walk on, and pick from *every* tree. As soon as you come to a third kind, it is over. From how many trees can you pick?

{% include drill.html id="which-baskets" %}

## Round 2: Over the bridge

In these three problems, a rule has just been broken. Now you turn it into a table, with the card of the bridge: compare the two plans, read off the note, and write down the rule. Then write the program yourself, before you look at the solution. The program is worth the time, because from Round 4 on, you get much less help.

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

<details class="check">
<summary>The rule in words</summary>
<p>If thing <code>i</code> is <strong>not free</strong>, there is no choice. Pay for it, and the next one is free: its price + <code>best(i + 1, free)</code>.</p>
<p>If it <strong>is free</strong>, there are two choices, and the smaller one counts. Take it for nothing, and then the next one is <em>not</em> free: <code>best(i + 1, not free)</code>. Or pay for it all the same, and then the next one is: its price + <code>best(i + 1, free)</code>.</p>
<p>The stop: nothing is left, 0 euros. The order: from the end of the shelf. The answer: <code>best(0, not free)</code>.</p>
</details>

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
            euros = sum(price for price, yes in zip(prices, paid) if yes)
            best = min(best, euros)
    return best


if __name__ == "__main__":
    print(asking([3, 1, 6, 2, 9, 4]))  # 10: the 6 and the 9 are free
    kinds = (1, 2, 3)
    small = [list(row) for n in range(1, 8) for row in product(kinds, repeat=n)]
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

<details class="check">
<summary>The rule in words</summary>
<p><strong>Without</strong> number <code>i</code>: <code>best(i + 1, money)</code>. <strong>With</strong> it, if there is enough money: its stars + <code>best(i + 1, money - its price)</code>. The larger one counts.</p>
<p>The stop: no ice cream is left, 0 stars. The order: from the last ice cream to the first one. The answer: <code>best(0, 7)</code>.</p>
</details>

Now write it. With the six ice creams from above, you should get 13 stars.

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
        if price > left:
            return without
        return max(without, stars + best(i + 1, left - price))

    return best(0, money)


def judge(ice_creams: list[tuple[int, int]], money: int) -> int:
    most = 0
    for size in range(len(ice_creams) + 1):
        for some in combinations(ice_creams, size):
            if sum(price for price, _ in some) <= money:
                most = max(most, sum(stars for _, stars in some))
    return most


if __name__ == "__main__":
    print(most_stars([(3, 6), (1, 2), (4, 7), (2, 1), (5, 3), (7, 8)], 7))  # 13
    kinds = list(product((1, 2, 3), (1, 2, 3)))
    for some in combinations(kinds, 4):
        for money in range(9):
            assert most_stars(list(some), money) == judge(list(some), money)
```

</details>

### 8. The torch at the bridge

This one is from the first workshop, too. Four people need 1, 2, 5 and 10 minutes for a bridge, at most two can go at the same time, and nobody goes without the only torch. "The fastest one brings the others over" takes 19 minutes, and 17 are possible.

What is one choice here? A single crossing is too small, because in the middle of a plan, anybody can be anywhere. So take a whole **round**: it begins with everybody who is still here, and it ends when the fastest ones have come back with the torch.

| | One round | Still here |
| --- | --- | --- |
| The rule | 1 and 10 go over, 1 comes back | 1, 2, 5 |
| The better plan | 1 and 2 go over, 1 comes back, 5 and 10 go over, 2 comes back | 1, 2 |

(The rule may bring the slowest one over first. The sum stays the same.) For now, we allow only these two rounds. Whether they are enough is a question of its own.

{% include drill.html id="note-torch" %}

<details class="check">
<summary>The rule in words</summary>
<p><strong>One slow person goes:</strong> the slowest one goes over with the fastest one, and the fastest one comes back. That is their two times together, + <code>best(n - 1)</code>.</p>
<p><strong>Two slow ones go:</strong> the two fastest go over, and the fastest one comes back. Then the two slowest go over together, and the second fastest one comes back. That is the second fastest, the fastest, the slowest, and the second fastest once more, + <code>best(n - 2)</code>.</p>
<p>The smaller one counts. The stops: nobody, 0. One or two people simply go over, and nobody has to come back. The order: from few people to many.</p>
</details>

Now write it. For 1, 2, 5 and 10, you should get 17 minutes.

<details class="check" markdown="1">
<summary>A solution, with a judge</summary>

Why are these two rounds enough? Could there be a third one that is even better? This time, the reason is long, and it does not stand here. So be honest and say: I have not shown it. But a judge has tried all ways in which two go over and one comes back, for all small groups, and it has never found anything better.

```python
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


def judge(here: list[int], there: list[int]) -> int:
    # any two go over, and anybody who is there comes back
    if len(here) <= 2:
        return max(here)
    ways = []
    for i, j in combinations(range(len(here)), 2):
        stay = [here[k] for k in range(len(here)) if k not in (i, j)]
        over = there + [here[i], here[j]]
        for k, back in enumerate(over):
            others = over[:k] + over[k + 1:]
            rest = judge(stay + [back], others)
            ways.append(max(here[i], here[j]) + back + rest)
    return min(ways)


if __name__ == "__main__":
    print(minutes([1, 2, 5, 10]))  # 17
    for n in range(1, 6):
        for times in combinations_with_replacement(range(1, 6), n):
            assert minutes(list(times)) == judge(list(times), [])
```

</details>

## Round 3: Three machines

A machine shows a number, and it has a few buttons. You want to see another number, with as few presses as possible. You will meet three machines that look almost the same. Go down the map for each of them.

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

**2.** "Now the number is odd, so they have to take 1 away once more." This is not true any more. Taking 1 away from the 10 leads to a 9, and there, a new door is open that was closed at the 10: you can divide by 3. And so the last sentence falls as well, "with an even number, halving is always safe".

**3.** The two plans go different ways at the first step: one halves, and the other takes 1 away. After that, one stands at 5 and the other at 9. This number says how far they are, and nothing else is different. So the **number** is the note. The choices are: take 1 away, divide by 2, divide by 3.

```text
number   0 1 2 3 4 5 6 7 8 9 10
presses  0 1 2 2 3 4 3 4 4 3  4
```

</details>

### 11. The buttons +1, ×2 and −3

The last machine shows 11, and you want to see 20. It has the buttons +1, ×2 and −3. (Three presses are enough: 11, 22, 19, 20.)

{% include drill.html id="machine-back" %}

A search in waves is a short program. You need it again and again, whenever you can come back to a place where you have been before, so write it down by hand once.

```python
def fewest_presses(start: int, goal: int) -> int:
    wave = {start}  # everything that I reach with this many presses
    seen = {start}  # everything that I have reached so far
    presses = 0
    while goal not in wave:
        further = set()
        for n in wave:
            further |= {n + 1, 2 * n, n - 3}
        # what I have seen before, I had with fewer presses
        wave = further - seen
        seen |= wave
        presses += 1
    return presses


if __name__ == "__main__":
    print(fewest_presses(11, 20))  # 3
    print(fewest_presses(4, 7))  # 3
```

Why is it always right? Each wave holds *everything* that you can reach with so many presses, and not with fewer. So the first wave that contains the goal is the smallest number.

## Round 4: You get only the questions

From now on, there are no lines to choose from. There are only questions, in the right order. Write down your answer to each one before you read the next.

### 12. Cutting the cake

A cake has 3 × 4 squares. You cut it along its lines, until there are only single squares. The two horizontal lines cost 2 and 5, and the three vertical ones cost 4, 1 and 3. You always cut *one* part of the cake along *one* line, from edge to edge, and you pay the price of this line. So if the cake is already in three parts, a line that goes through all three of them has to be paid three times. How cheap can it be?

1. What does it cost to cut all horizontal lines first, and then all the vertical ones? And the other way round?
2. When do you pay for a line only once, and when several times?
3. For which line would you like to pay only once? Make a rule out of it, and try to break it with a smaller cake.
4. Look at one single place where a horizontal line and a vertical one cross. What happens there, in *every* plan?

<details class="check">
<summary>Hint for question 1</summary>
<p>31 and 36. The order matters, so there is something to decide.</p>
</details>

<details class="check">
<summary>Hint for question 4</summary>
<p>One of the two lines is cut first. What has it done to the other one at this place? This is something that nobody can avoid, so it smells of a ceiling.</p>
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
    lines = [(price, "h") for price in horizontal]
    lines += [(price, "v") for price in vertical]
    for price, direction in sorted(lines, reverse=True):
        if direction == "h":
            total, rows = total + price * columns, rows + 1
        else:
            total, columns = total + price * rows, columns + 1
    return total


def ceiling(horizontal: list[int], vertical: list[int]) -> int:
    # every line once, and at each crossing the cheaper one of the two once more
    crossings = sum(min(h, v) for h in horizontal for v in vertical)
    return sum(horizontal) + sum(vertical) + crossings


def judge(horizontal: list[int], vertical: list[int]) -> int:
    # a table over all pieces of cake
    @cache
    def cost(top: int, bottom: int, left: int, right: int) -> int:
        ways = []
        for i in range(top, bottom):
            above = cost(top, i, left, right)
            below = cost(i + 1, bottom, left, right)
            ways.append(horizontal[i] + above + below)
        for i in range(left, right):
            one = cost(top, bottom, left, i)
            other = cost(top, bottom, i + 1, right)
            ways.append(vertical[i] + one + other)
        return min(ways, default=0)

    return cost(0, len(horizontal), 0, len(vertical))


if __name__ == "__main__":
    print(cake([2, 5], [4, 1, 3]), ceiling([2, 5], [4, 1, 3]))  # 28 28
    small = [list(row) for n in range(4) for row in product((1, 2, 3), repeat=n)]
    for h, v in product(small, small):
        assert cake(h, v) == ceiling(h, v) == judge(h, v)
```

</details>

### 13. Two ice cream vans

Children live along a street, at the numbers 1, 2, 4, 9, 10 and 16. Two ice cream vans may stop wherever you like, and every child walks to the nearer one. How few steps do the children have to walk, all together?

1. What would you do with only *one* van? You have solved this in the first workshop. (If there are two children in the middle, take either of them.)
2. Which children go to the left van, and which to the right one? Can it happen that 1 and 9 go to the left one, and 2 goes to the right one?
3. So you only have to decide where the street is divided. Is there a rule for that, such as "where the gap is the largest"? Try to break it.
4. Go over the bridge. What are the choices, and what is left? And what has to be on the note if there are three vans, or ten?

{% include viz.html type="break-it" game="vans" %}

<details class="check">
<summary>Hint for question 2</summary>
<p>No, that cannot happen. Each van gets one piece of the street. Whoever lives between two children of the same van goes there as well.</p>
</details>

<details class="check">
<summary>Hint for question 4</summary>
<p>Decide only where the <em>first</em> group ends. After that, all children behind it are left, and one van less.</p>
</details>

<details class="check" markdown="1">
<summary>The answer, with a judge</summary>

With only **two** vans, there is one single decision. So "neither" is a good answer: divide the street at every possible place, and take the best. But that does not get you far with three vans, or ten.

Then it is **both**. Outside, there is a table, and inside, there is a rule.

- **Inside a group**, there is nothing to weigh up. The van stops at the middle child, and you know why.
- **Outside**, no rule survives, so it is a table. `best(i, vans)` holds the fewest steps for the children from number `i` on, with this many vans left. The choices are all the places where the first group can end. The stop: no children left, 0 steps. And if there are children but no vans, it is impossible.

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
        ends = range(i + 1, len(row) + 1)  # where can the first group end?
        return min(steps(row[i:j]) + best(j, left - 1) for j in ends)

    return int(best(0, count))


def judge(homes: list[int], count: int) -> int:
    # the vans at all possible places
    def walk(places: tuple[int, ...]) -> int:
        return sum(min(abs(home - van) for van in places) for home in homes)

    street = range(min(homes), max(homes) + count)
    return min(walk(places) for places in combinations(street, count))


if __name__ == "__main__":
    street = [1, 2, 4, 9, 10, 16]
    print([vans(street, count) for count in (1, 2, 3)])  # [28, 10, 4]
    for n in range(1, 6):
        for homes in combinations_with_replacement(range(1, 8), n):
            for count in (1, 2, 3):
                assert vans(list(homes), count) == judge(list(homes), count)
```

</details>

### 14. Brackets with jokers

A text has only the signs `(`, `)` and `*`. Every star may become a `(`, a `)`, or nothing at all. Can you choose the stars so that all brackets fit together, as in `(()())`? Take `(*(*)` and `(**(()`.

1. First without stars. You read from left to right. What do you have to remember?
2. Now there is a star, and you do not know what it will become. So which numbers are *possible* now? Write down all of them after each sign, for both texts.
3. This is a table already, and it solves the problem. But look at your rows. What do they all have in common?
4. So how much of the table do you really need?

<details class="check">
<summary>Hint for question 1</summary>
<p>Only how many brackets are open. It must never be less than 0, and at the end, it has to be 0.</p>
</details>

<details class="check">
<summary>Hint for question 2</summary>
<p>After <code>(</code> it is 1. After the star, it is 0, 1 or 2. After the next <code>(</code>, it is 1, 2 or 3.</p>
</details>

<details class="check" markdown="1">
<summary>The answer, with a judge</summary>

**First a table, and then a rule.** You may go back, as it says below the map: all rows look alike.

```text
(*(*)

     0
(    1
*    0 1 2
(    1 2 3
*    0 1 2 3 4
)    0 1 2 3

there is a 0: yes
```

```text
(**(()

     0
(    1
*    0 1 2
*    0 1 2 3
(    1 2 3 4
(    2 3 4 5
)    1 2 3 4

there is no 0: no
```

There is never a gap in these rows. A bracket moves all numbers by one, and a star makes the row one longer on both sides. (A −1 is left out, because it can never be repaired.) So it is enough to remember the **smallest** and the **largest** number. If the largest one falls below 0, there is one `)` too many. And if the smallest one is 0 at the end, it is possible.

You have not guessed this rule. You have read it off your table, and so you know why it is right.

```python
from itertools import product


def possible(text: str) -> list[list[int]]:
    # the table: how many brackets can be open after each character
    rows = [[0]]
    for character in text:
        steps = {"(": (1,), ")": (-1,), "*": (-1, 0, 1)}[character]
        numbers = {n + step for n in rows[-1] for step in steps}
        rows.append(sorted(n for n in numbers if n >= 0))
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

    choices = [("(", ")", "") if sign == "*" else (sign,) for sign in text]
    return any(works("".join(some)) for some in product(*choices))


if __name__ == "__main__":
    for text in ("(*(*)", "(**(()"):
        print(text, fits(text), possible(text))
    for n in range(1, 8):
        for some in product("()*", repeat=n):
            text = "".join(some)
            assert fits(text) == (0 in possible(text)[-1]) == judge(text)
```

</details>

## Round 5: You get only the text

This is how it looks out there. Take at least 20 minutes for each problem. At the end, you should have three things.

1. **A rule, a table, or something simpler.** The map helps you if you do not know how to begin.
2. **A reason.** For a rule, it comes from the [first workshop](/algorithms/greedy/does-it-always-work/). For a table: every choice is tried, and whoever has the same note has the same future.
3. **A judge that agrees with you.** It is slow and stupid, and it tries everything.

| What do you decide? | The judge tries |
| --- | --- |
| for each thing: yes or no | `product((True, False), repeat=n)` |
| an order | `permutations(things)` |
| where a row is cut | yes or no for each place between two neighbours |

And do not trust the example. **A wrong rule often gets the right number for it, too.** So even if your number is the one in the text, try to break your rule before you believe it.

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

**Why?** First, how long are the two numbers? Equally long, or one digit longer at most. If one is longer than that, take its first digit, and put it in front of the shorter number. There, it counts less.

And then **the swap**. Only the *places* count: ones, tens, hundreds. If a larger digit stands at a place that counts more than the place of a smaller digit, swap the two, and the sum becomes smaller. So the smallest digits stand at the places that count the most, the next ones behind them, and so on. Which of the two numbers gets which one does not matter, because the two places count the same.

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
    cuts = range(1, len(digits))
    return min(int(text[:cut]) + int(text[cut:]) for text in texts for cut in cuts)


if __name__ == "__main__":
    print(smallest_sum([6, 8, 4, 5, 2, 3]))  # 604
    for n in range(2, 6):
        for digits in combinations_with_replacement(range(1, 7), n):
            assert smallest_sum(list(digits)) == judge(list(digits))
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
question  1  2  3  4  5  6 end
best     27 27 18 14 14  7  0
```

It is **27**: 9 + 4 + 7 + 7, the questions 2, 3, 5 and 6. And why is it always right? Every choice is tried, and whoever comes to the same question has the same future, whatever happened before.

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
    most = 0
    for answered in product((False, True), repeat=len(questions)):
        points = sit_out = 0
        for (worth, rest), yes in zip(questions, answered):
            if yes and sit_out:
                break  # this one had to be left out
            points += worth if yes else 0
            sit_out = rest if yes else max(0, sit_out - 1)
        else:
            most = max(most, points)
    return most


if __name__ == "__main__":
    quiz = [(2, 2), (9, 0), (4, 1), (8, 3), (7, 0), (7, 3)]
    print(most_points(quiz))  # [27, 27, 18, 14, 14, 7, 0]
    kinds = list(product((1, 2, 3), (0, 1, 2)))
    for n in range(1, 5):
        for some in product(kinds, repeat=n):
            assert most_points(list(some))[0] == judge(list(some))
```

</details>

### 17. The news

Ann has news for the whole firm. Each person can only talk to one other person at a time, and a call takes one minute. Everybody calls only the people directly below them, one after the other, as soon as they know the news themselves.

```text
Ann
├── Ben
│   ├── Di
│   │   ├── Gus
│   │   └── Hal
│   ├── Ed
│   └── Fay
└── Cy
    └── Ida
        └── Jo
            └── Kim
                └── Lou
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

<details class="check">
<summary>Hint for the program</summary>
<p>Write the firm down as a dict: for each name, a list of the people directly below, such as <code>"Cy": ["Ida"]</code>. Your function gets a name, and it first asks itself about each name in this list.</p>
</details>

<details class="check" markdown="1">
<summary>The answer, with a judge</summary>

**A rule inside, and a recursion outside.** Outside, everybody asks the people directly below them, as in every [tree](/algorithms/dynamic-programming/trees-and-dags/). `minutes(person)` is the time from the moment at which this person knows the news, until everybody below knows it. The stop: nobody below, 0 minutes. (Nobody is asked twice here, so you do not even need a notebook. So whether you call it dynamic programming is a matter of taste.)

Inside, there is a rule: **first call the one who needs the longest.** It is the cook from the first workshop. A call takes one minute, like cooking, and what happens below goes on at the same time, like eating. So the same swap shows that it is always right.

Ben needs 3 minutes, and Cy needs 4. So Ann calls Cy first, and then Ben: 1 + 4 = 5 and 2 + 3 = 5. After **5 minutes**, everybody knows it. If she calls Ben first, because there are more people below Ben, it takes 6.

```python
from itertools import permutations, product

People = dict[str, list[str]]  # whom does everybody call?


def last(order) -> int:
    # the first call ends after 1 minute, the second one after 2, and so on
    return max((i + 1 + rest for i, rest in enumerate(order)), default=0)


def minutes(people: People, person: str) -> int:
    # from the moment at which this person knows it, until all below know it
    below = [minutes(people, other) for other in people.get(person, [])]
    below.sort(reverse=True)  # the one who needs the longest is called first
    return last(below)


def judge(people: People, person: str) -> int:
    # all orders of calls, at every person
    below = [judge(people, other) for other in people.get(person, [])]
    return min(last(order) for order in permutations(below))


if __name__ == "__main__":
    firm = {"Ann": ["Ben", "Cy"], "Ben": ["Di", "Ed", "Fay"]}
    firm |= {"Di": ["Gus", "Hal"], "Cy": ["Ida"], "Ida": ["Jo"]}
    firm |= {"Jo": ["Kim"], "Kim": ["Lou"]}
    print({name: minutes(firm, name) for name in ("Di", "Ben", "Cy", "Ann")})
    # every tree with up to 7 people: 1 is below 0, 2 is below 0 or 1, and so on
    for size in range(1, 8):
        for above in product(*(range(i) for i in range(1, size))):
            tree: People = {}
            for i, boss in enumerate(above, 1):
                tree.setdefault(str(boss), []).append(str(i))
            assert minutes(tree, "0") == judge(tree, "0")
```

</details>

### 18. Across the river

A farmer wants to cross a river with a wolf, a goat and a cabbage. In the boat, there is room for the farmer and *one* of the three. If the farmer is not there, the wolf eats the goat, and the goat eats the cabbage. The other two leave each other alone. How few times does the boat have to cross the river?

<details class="check">
<summary>First hint</summary>
<p>Do not guess, but go down the right side of the map. What has to be on the note? And is the rest always smaller after a crossing?</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>The note says who is still on this side, and where the farmer is. Now take the goat over, and bring it back again. Where are you?</p>
<p>For the program: Python does not let you put a set into another set. A <code>frozenset</code> is allowed, and so is a tuple of four times yes or no.</p>
</details>

<details class="check" markdown="1">
<summary>The answer</summary>

**Neither.** There are only 16 different notes, so it smells of a table. But you can come back to a note that you have had before, so the rest does not always get smaller, and there is no order in which you could fill the table. It is the third machine in other clothes, and the buttons are now "take the wolf", "take the goat", "take the cabbage" and "go alone".

So search in waves. It takes **7** crossings: goat over, back alone, wolf over, *goat back*, cabbage over, back alone, goat over. The surprise is in the middle. No rule such as "always bring over as much as possible" would ever take the goat back.

```python
THREE = {"wolf", "goat", "cabbage"}


def eaten(side: set[str]) -> bool:  # is it bad if they are alone?
    return {"wolf", "goat"} <= side or {"goat", "cabbage"} <= side


def crossings() -> int:
    # a note: who is on this side, and is the farmer here?
    start, goal = (frozenset(THREE), True), (frozenset(), False)
    wave, seen, count = {start}, {start}, 0
    while goal not in wave:
        further = set()
        for here, farmer_here in wave:
            with_farmer = here if farmer_here else THREE - here
            # alone, or with one of those who are on the same side
            for load in [set(), *({one} for one in with_farmer)]:
                new = here - load if farmer_here else here | load
                left_alone = new if farmer_here else THREE - new
                if not eaten(left_alone):
                    further.add((frozenset(new), not farmer_here))
        wave = further - seen
        seen |= wave
        count += 1
    return count


if __name__ == "__main__":
    print(crossings())  # 7
```

It needs no judge, because it is one: it tries everything.

</details>

## How did it go?

| You got stuck | Then go back to |
| --- | --- |
| at "which one, and why?" | the map above, and [Greedy, DP or Neither?](/algorithms/greedy/which-one/), Steps 1 to 3 |
| when it was neither of them | the third machine, and [Greedy, DP or Neither?](/algorithms/greedy/which-one/), Step 6 |
| when you had to find or break a rule | [Find a Rule, Then Break It](/algorithms/greedy/find-and-break/) |
| when you had to say why it always works | the [first workshop](/algorithms/greedy/does-it-always-work/) |
| at the note | the bridge above, and [Finding the Subproblem](/algorithms/dynamic-programming/finding-the-state/) |
| when the note was clear, but the program was not | [Recursive to Iterative and Back](/algorithms/dynamic-programming/recursive-and-iterative/) |

You are ready for the [field test](/algorithms/greedy/field-test/) if you have solved three of the four problems in Round 5 without opening an answer.

And here is a habit that is worth more than a hundred problems. When you have solved one, do not go on at once. Ask yourself: **which single sentence of the text would have to change, so that the other tool is the right one?** With the lift, it was "nobody may pass anybody". Whoever can answer this has not learned a solution. They have understood the problem.
