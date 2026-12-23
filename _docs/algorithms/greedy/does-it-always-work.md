---
title: Workshop, Does It Always Work?
description: "You have a simple rule, and it is right for the example. Is it right for every other input, too? Thirteen exercises train the sense for this question. At first, only one sentence is missing. Later, somebody makes a mistake, and you find it. At the end, the page is empty, and you know what to write."
level: Intermediate
time: 90 min
kind: list
prereqs:
  - /algorithms/greedy/proving/
next:
  - /algorithms/greedy/intervals-and-reach/
---

You have a rule, and it is right for the example. Is it right for every other input that there can ever be?

People with experience seem to *feel* this. But they have no extra sense. They know four pictures, and they try one after the other, faster than you can see. That can be trained, and this page is for nothing else.

You need no formulas. Imagine a friend at the kitchen table who does not believe you. If this friend stops shaking their head, you have it.

The help becomes less from station to station. Take one station a day, and have a pen at hand.

<p class="drill-score"></p>

## The card for this page

Copy these questions by hand before you start. They are the whole method.

<div class="recipe" markdown="1">

| The picture | Ask yourself |
| --- | --- |
| Forced | Is there only one possibility anyway? Then you are done |
| The swap | Somebody has another plan. Where is my choice in it? If I put it in, who notices? Why is nobody worse off? |
| Always ahead | What does "ahead" mean here? Can anybody be ahead after the first step? If somebody is not ahead, can one step change that? |
| The ceiling | What can nobody avoid? Do I reach exactly that? |

</div>

All four have one thing in common. Somewhere in the middle there is a "because", and behind it stands **your rule**. If the rule never appears, the same words would also prove every wrong rule. Then something is missing.

## Station 1: One sentence is missing

The three rules of this station are right. In each argument, only the most important words are missing. Say your own words aloud first, and only then look at the four answers. Read the wrong ones as well. They are wrong in different ways, and you will meet all of them again.

### 1. As many ice creams as possible

You have 7 euros. The ice creams cost 3, 1, 4, 2, 5 and 7 euros, and you want as many as possible.

**The rule:** always buy the cheapest one that is left. That gives three of them: 1 + 2 + 3.

{% include drill.html id="ice-why" %}

### 2. A narrow sign

You want to paint `a very small boat sails across the wide bay` on a sign. There is room for 12 letters on each line, and a space counts as a letter. No word may be broken. You want as few lines as possible.

**The rule:** put as many words as possible on each line.

```text
a very small
boat sails
across the
wide bay
```

{% include drill.html id="sign-why" %}

### 3. The third one is free

A shop has an offer. If you pay for two things, you get a third one for free. It must not cost more than any of these two. You want all six things: 8, 3, 7, 5, 2 and 6 euros.

**The rule:** begin with the most expensive ones, and always take the next three together. So 8, 7 and the 6 for free, then 5, 3 and the 2 for free. You pay 23 euros, and you save 8.

{% include drill.html id="third-why" %}

## Station 2: The sentences are in a mess

These two rules are right as well, and nothing is missing. But somebody has dropped the argument, and all the sentences lie on the floor. Before you begin, find the first one and the last one.

### 4. Suitcases on shelves

Six suitcases weigh 28, 12, 21, 9, 17 and 6 kg. Two of them go on each shelf. The shelf with the most weight should carry as little as possible.

**The rule:** the heaviest one with the lightest one, then the same again with the rest. That gives 28 + 6, 21 + 9 and 17 + 12, so no shelf carries more than 34 kg.

{% include drill.html id="shelves-order" %}

### 5. One cook and four guests

There is only one cook, and each guest wants something else. So the dishes are cooked one after the other, and everybody begins to eat as soon as their own dish is ready. When does the last one put down the fork? As early as possible, please.

| Guest | Ada | Bo | Cy | Di |
| --- | --- | --- | --- | --- |
| Minutes to cook | 2 | 4 | 1 | 3 |
| Minutes to eat | 3 | 1 | 6 | 5 |

**The rule:** whoever eats for the longest time is served first. So Cy, Di, Ada, Bo. The last one is finished after 11 minutes. In the order of the table, it would take 15.

{% include drill.html id="cook-order" %}

## Station 3: Somebody is wrong

This station trains your nose. There is a rule that sounds good, and an argument for it that sounds good, too. But the rule is **wrong**. So somewhere, there has to be a line that is not true.

Find the first one. Then use it, because every mistake tells you how to build an example in which the rule loses.

### 6. The stalls once more

You may never rent out two stalls side by side. They bring 4, 6, 1 and 5 euros, and you want as much money as possible.

**The rule:** always take the most expensive stall that is still allowed. Here, that is the 6 and then the 5. It is right for this row.

{% include drill.html id="stalls-flaw" %}

Now build an example. What do the *two* neighbours of the most expensive stall have to look like?

{% include viz.html type="break-it" game="stalls" %}

### 7. The torch at the bridge

Four people want to cross a bridge at night, but they have only one torch. At most two can go at the same time, and nobody goes without the torch. They need 1, 2, 5 and 10 minutes. Two people together walk as fast as the slower one.

**The rule:** the fastest one brings the others over, one after the other, and comes back with the torch each time. That takes 2 + 1 + 5 + 1 + 10 = 19 minutes.

{% include drill.html id="torch-flaw" %}

So let somebody wait on the other side who can bring the torch back. Can you find the way that takes only 17 minutes? And what is the smallest example in which the rule loses?

{% include viz.html type="break-it" game="torch" list="1, 2, 5, 10" %}

### 8. The meeting point

Five friends live along a street, at the numbers 1, 2, 3, 10 and 19. Where should they meet, so that they walk as few steps as possible, all together?

**The rule:** at the average. (1 + 2 + 3 + 10 + 19) / 5 = 7, and they walk 6 + 5 + 4 + 3 + 12 = 30 steps.

{% include drill.html id="meet-flaw" %}

This time, the mistake does even more for you. It hands you the right rule. Move the meeting point to the left as long as more people live on the left than on the right. Where do you stop?

Break the average first. Then say your new rule aloud. It is the second one in the list, so let the machine attack that one, too.

{% include viz.html type="break-it" game="meet" %}

<details class="check">
<summary>The right rule, and why it always works</summary>
<p>You stop at the <strong>middle person</strong>, here at number 3. They walk 2 + 1 + 0 + 7 + 16 = 26 steps.</p>
<p>The reason is a <strong>ceiling</strong>. Take the two who live furthest out, at 1 and 19. Wherever the meeting is, these two walk at least 18 steps together. The next two, at 2 and 10, walk at least 8. Nobody can avoid these 26 steps. And the middle person lives <em>between</em> the two of each pair, so each pair walks exactly that much, and not one step more.</p>
</details>

### What went wrong?

| The mistake | Here | How to find it |
| --- | --- | --- |
| **Somebody was forgotten** | a stall has *two* neighbours | Who notices the swap? Count them |
| **Something was assumed, and nobody said it** | "only somebody who has just arrived can go back" | At every "so" and "has to": and if not? |
| **The wrong thing was counted** | steps instead of people | What changes by one, and for how many? |

These three are behind most of the wrong rules that you will ever believe in. Read your own arguments with this table in your hand.

## Station 4: You get only the rule

Now you write everything yourself. The three rules are right. Begin with the card, and find out which picture fits.

Open a hint only when you have been stuck for some minutes, and never two at the same time. Then compare. Your argument may look completely different from the one on this page, and still be right. Check these four points:

1. It begins with **their** plan, and not with mine.
2. Everybody who notices the change is **named**.
3. The **rule** stands in it, behind a "because".
4. There is no example in it, no wish, and nothing that is true only sometimes.

### 9. A row of lamps

Seven lamps hang in a row, and each one has a switch. The switch changes its own lamp **and all the lamps on the right of it**: what is on goes off, and what is off goes on.

```text
lamp:    1    2    3    4    5    6    7
        off  off  on   off  on   on   off
```

You want all of them to be on, and you want to press as few switches as possible.

**The rule:** go from left to right. Whenever you come to a lamp that is off, press its switch. That takes 5 presses: 1, 3, 4, 5 and 7.

<details class="check">
<summary>First hint</summary>
<p>Look only at lamp 1. Which switches can change it?</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>So what does <em>everybody</em> have to do with switch 1? And when that is done, which switches can still change lamp 2?</p>
</details>

<details class="check">
<summary>One way to say it</summary>
<p><strong>Forced.</strong> Only switch 1 can change lamp 1, because every other switch acts further to the right. The lamp is off, so everybody has to press switch 1, and nobody can do without it. After that, lamp 1 is on, and nobody may touch switch 1 again. Now it is the same problem with six lamps, and lamp 2 depends on switch 2 alone.</p>
<p>So there is never a choice. The rule does the only thing that is possible, and nobody can have a better plan, because there is no other one. Always ask first whether there is a choice at all. It is the shortest argument of all.</p>
</details>

### 10. A hidden word

Is `planet` hidden in `a plain old lane with trees`? The letters have to stand in the right order, but there may be others between them.

**The rule:** read from left to right, and always take the *first* place where the next letter stands. It finds `planet`. But for `secret` in `she sees the red coat`, it finds an s, an e and a c, and then no r comes any more.

Can you believe this "no"? There are three times an s and five times an e in the text. Perhaps the rule has only taken the wrong ones.

<details class="check">
<summary>First hint</summary>
<p>Somebody says: “I have found it.” So their letters stand in certain places. Compare the places of the first letter, theirs and yours.</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>What does “ahead” mean here? Be careful, it is not “further to the right”. Who has more of the text left?</p>
</details>

<details class="check">
<summary>One way to say it</summary>
<p><strong>Always ahead</strong>, and <em>ahead</em> means further to the <strong>left</strong>, because then more of the text is left over. After the first letter, nobody stands further to the left than I do, because I have taken the first place that there is.</p>
<p>Now somebody finds their next letter. It stands behind their last one, and their last one is not further to the left than mine. So this place is behind mine as well. I could take it too, and I take the <em>first</em> one that comes. So again, nobody stands further to the left than I do.</p>
<p>So if anybody finds the whole word, I find it as well. And if I get stuck, nobody can find it. You can believe the “no”.</p>
</details>

### 11. Hand in hand

Six people run in pairs, hand in hand, so each pair is only as fast as the **slower** one of the two. Their speeds are 9, 4, 7, 3, 8 and 5. The speeds of the three pairs are added up, and this sum should be as large as possible.

**The rule:** the two slowest together, then the next two, and so on. That gives 3 + 5 + 8 = 16.

<details class="check">
<summary>First hint</summary>
<p>The slowest one of all counts in any case, whoever runs with them. So a fast partner would be wasted there. This is the idea. Now make a swap out of it.</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>Give them names. S is the slowest, and T is the second slowest. In another plan, S runs with X, and T with Y. Swap X and T. What is each of the two pairs worth before, and what is it worth after?</p>
</details>

<details class="check">
<summary>One way to say it</summary>
<p><strong>The swap.</strong> In another plan, the slowest one, S, runs with some X, and the second slowest, T, runs with some Y. I swap X and T. Only these two pairs notice it.</p>
<p>The first pair was as fast as S, and it still is. The second pair was as fast as T. Now it is X and Y, and both of them are at least as fast as T, because only S is <strong>slower than T</strong>. So this pair has not become slower, and perhaps it has become faster.</p>
<p>S and T are a pair now. Put them aside, and go on with the four others.</p>
</details>

## Station 5: You get nothing

No rule, no hint which picture it is, and no promise that there is a rule at all.

### 12. Fair games of chess

Eight people want to play chess, everybody at most once. Their strengths are 11, 4, 9, 1, 6, 3, 14 and 5. A game is fair if the two are **at most 2 apart**. How many fair games can there be at the same time?

Find a rule. Try to break it with three or four players. If you cannot break it, say why it always works.

Most people begin with this idea: "The two who are closest to each other play first." Was it yours, too?

{% include viz.html type="break-it" game="chess" %}

<details class="check">
<summary>First hint</summary>
<p>Sort the players, and look at the weakest one. Who can play with them at all?</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>If the next one in the row is too strong for the weakest one, what about all the others? And if the next one is not too strong, why should they play with each other?</p>
</details>

<details class="check">
<summary>Third hint</summary>
<p>W is the weakest one, and N is the next one. In another plan, W and N do not play with each other. Then there are three cases: none of the two plays, only one of them plays, or both of them play with somebody else.</p>
</details>

<details class="check">
<summary>The rule, and one way to say it</summary>
<p><strong>The rule:</strong> sort them. If the weakest one and the next one are at most 2 apart, they play. If not, the weakest one goes home. Then go on with the rest. In the row 1, 3, 4, 5, 6, 9, 11, 14, that gives <strong>3 games</strong>: 1 with 3, 4 with 5, and 9 with 11.</p>
<p>If N is too strong for W, all the others are too strong as well, because N is the <strong>next one</strong>. So W cannot play at all. That is <em>forced</em>.</p>
<p>If they are close enough, take any other plan, and make a <em>swap</em>:</p>
<ul>
<li>None of the two plays. Then let them play. That is one game more.</li>
<li>Only one of them plays, with some X. Then W and N play instead, and X goes home. One game for one game.</li>
<li>W plays with X, and N plays with Y. Now W and N play, and so do X and Y. Is this second game fair? X and Y are at least as strong as N. X is at most 2 above W, and Y is at most 2 above N. So both of them lie between N and N + 2, and they are at most 2 apart.</li>
</ul>
<p>In none of the three cases is a game lost.</p>
</details>

### 13. Ice creams with stars

The six ice creams of the first exercise are back, and you have 7 euros again. But now you know how much you like each of them.

| Price | 3 € | 1 € | 4 € | 2 € | 5 € | 7 € |
| --- | --- | --- | --- | --- | --- | --- |
| Stars | 6 | 2 | 7 | 1 | 3 | 8 |

This time, you do not want as many ice creams as possible. You want as many **stars** as possible.

Go back to the argument of exercise 1, and read it line by line with this new question. Which line dies? Then think of a better rule, and try to break that one, too.

{% include viz.html type="break-it" game="stars" list="3:6, 1:2, 4:7, 2:1, 5:3, 7:8" money="7" %}

<details class="check">
<summary>What has happened</summary>
<p>This line dies: “One ice cream for one ice cream, so they still have as many as before.” It is still true for the <em>number</em>. But they may give back 6 stars and get 1 star for it.</p>
<p>The cheapest first gets 2 + 1 + 6 = 9 stars. The one with the most stars first gets 8. The most stars per euro first gets 9 again. And the best is <strong>13</strong>, with 3 € and 4 €. All three rules break with two or three ice creams.</p>
<p>So no simple rule survives, and that is not a failure. In ten minutes, you have found out that you can stop looking for one. And do not throw the broken examples away. Each of them contains nearly the whole table that you need now. How to get it out is the subject of the <a href="/algorithms/greedy/the-whole-path/">second workshop</a>, later in this section.</p>
</details>

## How did it go?

| If this was hard | Then do this |
| --- | --- |
| to tell a reason from a wish | Station 1 again tomorrow, and write down your own words before you look |
| to see who notices a swap | Draw both plans, one below the other, and circle everything that has changed |
| to find the wrong line | Go through each line with the three questions of Station 3 |
| to begin on an empty page | Write down *their* plan first: "Somebody has …, and my choice is not in it." After this sentence, most of the others come by themselves |
| to find a rule at all | Go back to [Find a Rule, Then Break It](/algorithms/greedy/find-and-break/) |

You are ready to go on if you have managed two of the exercises 9 to 12 without a hint.

And one more thing for the rest of this section. Every page from here on gives you a rule, and then the reason. **Cover the reason with your hand, and say your own one first.** That is the best training that there is.

<details class="check" markdown="1">
<summary>A program that checks all the right rules of this page</summary>

Every function returns two results: what the rule gets, and what a judge gets that tries everything. If one of these rules were wrong, the program would stop.

```python
from itertools import combinations, combinations_with_replacement, permutations, product


def pairings(things: list) -> list[list[tuple]]:
    """All ways to put things into pairs. One may be left over."""
    if len(things) < 2:
        return [[]]
    first, *rest = things
    found = [[(first, rest[i]), *others] for i in range(len(rest)) for others in pairings(rest[:i] + rest[i + 1:])]
    return found + (pairings(rest) if len(things) % 2 else [])


def ice_creams(prices: list[int], money: int) -> tuple[int, int]:
    # 1. the cheapest one first
    count, left = 0, money
    for price in sorted(prices):
        if price <= left:
            count, left = count + 1, left - price
    sizes = range(len(prices) + 1)
    return count, max(size for size in sizes for some in combinations(prices, size) if sum(some) <= money)


def lines(words: list[int], width: int) -> tuple[int, int]:
    # 2. as many words as possible on each line
    count, used = 0, width
    for word in words:
        if used + 1 + word > width:
            count, used = count + 1, word
        else:
            used += 1 + word
    # fewest[i]: lines for the first i words, and the last line can begin anywhere
    fewest = [0]
    for i in range(1, len(words) + 1):
        starts = [j for j in range(i) if sum(words[j:i]) + i - j - 1 <= width]
        fewest.append(1 + min(fewest[j] for j in starts))
    return count, fewest[-1]


def third_is_free(prices: list[int]) -> tuple[int, int]:
    # 3. the next three together
    row = sorted(prices, reverse=True)

    def judge(left: tuple[int, ...]) -> int:
        if not left:
            return 0
        best = left[0] + judge(left[1:])
        for i, j in combinations(range(1, len(left)), 2):
            best = min(best, left[0] + left[i] + judge(left[1:i] + left[i + 1:j] + left[j + 1:]))
        return best

    return sum(price for i, price in enumerate(row) if i % 3 != 2), judge(tuple(row))


def shelves(cases: list[int]) -> tuple[int, int]:
    # 4. the heaviest with the lightest
    row = sorted(cases)
    mine = max(row[i] + row[-1 - i] for i in range(len(row) // 2))
    return mine, min(max(map(sum, plan)) for plan in pairings(row))


def cook(guests: list[tuple[int, int]]) -> tuple[int, int]:
    # 5. whoever eats longest is served first
    def last(order) -> int:
        clock = end = 0
        for cooking, eating in order:
            clock += cooking
            end = max(end, clock + eating)
        return end

    return last(sorted(guests, key=lambda g: -g[1])), min(last(order) for order in permutations(guests))


def meeting_point(homes: list[int]) -> tuple[int, int]:
    # 8. at the middle person
    def steps(place: int) -> int:
        return sum(abs(home - place) for home in homes)

    return steps(sorted(homes)[len(homes) // 2]), min(steps(place) for place in range(min(homes), max(homes) + 1))


def lamps(row: tuple[int, ...]) -> tuple[int, int]:
    # 9. from left to right
    presses = 0
    for lamp in row:
        presses += (lamp + presses) % 2 == 0  # it is off when you get there
    n = len(row)
    good = [on for on in product((0, 1), repeat=n) if all((row[i] + sum(on[:i + 1])) % 2 for i in range(n))]
    return presses, min(map(sum, good))


def hidden(word: str, text: str) -> tuple[bool, bool]:
    # 10. always the first place
    rest = iter(text)
    return all(letter in rest for letter in word), any("".join(some) == word for some in combinations(text, len(word)))


def runners(speeds: list[int]) -> tuple[int, int]:
    # 11. the two slowest together
    return sum(sorted(speeds)[::2]), max(sum(map(min, plan)) for plan in pairings(speeds))


def chess(players: list[int]) -> tuple[int, int]:
    # 12. the weakest one plays the next one, or nobody
    row, games, i = sorted(players), 0, 0
    while i + 1 < len(row):
        fair = row[i + 1] - row[i] <= 2
        games, i = games + fair, i + 1 + fair
    return games, max(sum(abs(a - b) <= 2 for a, b in plan) for plan in pairings(row))


if __name__ == "__main__":
    sign = "a very small boat sails across the wide bay".split()
    print(ice_creams([3, 1, 4, 2, 5, 7], 7), lines([len(word) for word in sign], 12))
    print(third_is_free([8, 3, 7, 5, 2, 6]), shelves([28, 12, 21, 9, 17, 6]), cook([(2, 3), (4, 1), (1, 6), (3, 5)]))
    print(meeting_point([1, 2, 3, 10, 19]), lamps((0, 0, 1, 0, 1, 1, 0)), runners([9, 4, 7, 3, 8, 5]))
    print(hidden("secret", "she sees the red coat"), chess([11, 4, 9, 1, 6, 3, 14, 5]))

    tried = 0
    for size in range(1, 7):
        for some in map(list, combinations_with_replacement(range(1, 6), size)):
            results = [ice_creams(some, 6), third_is_free(some), meeting_point(some), chess(some)]
            if size % 2 == 0:
                results += [shelves(some), runners(some)]
            assert all(rule == judge for rule, judge in results), some
            tried += len(results)
        for some in product((0, 1), repeat=size):
            assert len(set(lamps(some))) == 1
            tried += 1
    for some in product(range(1, 4), repeat=6):
        assert len(set(lines(list(some), 5))) == 1
        tried += 1
    for some in combinations_with_replacement(list(product((1, 2, 3), (1, 2, 4))), 4):
        assert len(set(cook(list(some)))) == 1
        tried += 1
    for word, text in product(product("abc", repeat=3), product("abc", repeat=6)):
        assert len(set(hidden("".join(word), "".join(text)))) == 1
        tried += 1
    print(f"{tried} small examples, and no rule has ever lost")
```

It prints:

```text
(3, 3) (4, 4)
(23, 23) (34, 34) (11, 11)
(26, 26) (5, 5) (16, 16)
(False, False) (3, 3)
23467 small examples, and no rule has ever lost
```

</details>
