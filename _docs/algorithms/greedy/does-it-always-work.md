---
title: Workshop, Does It Always Work?
description: "You have a simple rule, and it sounds good. Is it always right, whatever the numbers are? Seventeen exercises train the sense for this question. At first, only one sentence is missing. Later, somebody makes a mistake, and you find it. Then nobody tells you whether the rule is right at all. At the end, the page is empty, and you know what to write."
level: Intermediate
time: 120 min
kind: list
prereqs:
  - /algorithms/greedy/proving/
next:
  - /algorithms/greedy/intervals-and-reach/
---

People with experience seem to *feel* whether a rule always works. But they have no extra sense. First they try to break it. If it does not break, they know four pictures, and they try one after the other, faster than you can see. That can be trained, and this page is for nothing else.

You need no formulas. Imagine a friend at the kitchen table who does not believe you. If this friend stops shaking their head, you have it.

The help becomes less from station to station. Take one station a day, and have a pen at hand.

<p class="drill-score"></p>

## The card for this page

Copy these questions by hand before you start. They are the whole method.

<div class="recipe" markdown="1">

| | Ask yourself |
| --- | --- |
| Break it | Can you do better on the given example, by hand? What happens with one thing, two, three? With equal ones? With one gigantic one? |
| Forced | Is there only one possibility anyway? Then you are done |
| The swap | Somebody has another plan. Where is my choice in it? If I put it in, who notices? Is anybody worse off, and if so, why does it not matter for the whole plan? |
| Always ahead | What does "ahead" mean here? Can anybody be ahead after the first step? If somebody is not ahead, can one step change that? |
| The ceiling | What can nobody avoid? Do I reach exactly that? What would have to go wrong so that I do not, and why can it not happen? |
| Every "so" | And if not? |

</div>

There is a test for every argument. Take **your rule** out, and put a wrong rule in its place. Do the same words still sound right? Then they prove nothing, and something is missing. So look for the place where your rule has to help. And the rule alone is no reason yet. Say what it does to the *other* plan: "mine is the cheapest one, **so** theirs costs at least as much".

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

A shop has an offer. If you pay for two things, you get a third one for free. The free one has to be the cheapest of the three. You want all six things, for 8, 3, 7, 5, 2 and 6 euros, and you want to pay as little as possible.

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

Before you go on, scroll away from one of these two arguments, and tell it to your friend from memory, with H, L, X and Y in your own words. This is the first time that you say a whole argument yourself. In Station 4, you will do it all the time.

## Station 3: Somebody is wrong

This station trains your nose. There is a rule that sounds good, and an argument for it that sounds good, too. But the rule is **wrong**. So somewhere, there has to be a line in which something goes wrong.

Find the first one. Then use it, because every mistake tells you how to build an example in which the rule loses.

### 6. The stalls once more

You may never rent out two stalls side by side. They bring 4, 6, 1 and 5 euros, and you want as much money as possible.

**The rule:** always take the most expensive stall that is still allowed. Here, that is the 6 and then the 5. It is right for this row.

{% include drill.html id="stalls-flaw" %}

Now build an example in which the rule loses.

{% include viz.html type="break-it" game="stalls" %}

### 7. The torch at the bridge

Four people want to cross a bridge at night, as quickly as possible, but they have only one torch. At most two can go at the same time, and nobody goes without the torch. They need 1, 2, 5 and 10 minutes. Two people together walk as fast as the slower one.

**The rule:** the fastest one brings the others over, one after the other, and comes back with the torch each time. That takes 2 + 1 + 5 + 1 + 10 = 19 minutes.

{% include drill.html id="torch-flaw" %}

Now try to be faster. Can you find the way that takes only 17 minutes? And what is the smallest example in which the rule loses?

{% include viz.html type="break-it" game="torch" list="1, 2, 5, 10" %}

### 8. The meeting point

Five friends live along a street, at the numbers 1, 2, 3, 10 and 19. Where should they meet, so that they walk as few steps as possible in total?

**The rule:** at the average. (1 + 2 + 3 + 10 + 19) / 5 = 7, and they walk 6 + 5 + 4 + 3 + 12 = 30 steps.

{% include drill.html id="meet-flaw" %}

Break the average first. Then look for a better rule, and say it aloud. If it is the second one in the list, let the machine attack that one, too.

{% include viz.html type="break-it" game="meet" %}

<details class="check">
<summary>The right rule, and why it always works</summary>
<p>You stop at the <strong>middle person</strong>, here at number 3. They walk 2 + 1 + 0 + 7 + 16 = 26 steps.</p>
<p><strong>Why?</strong> Two people live on the left of this place, and two on the right. Move it a little to one side. Then two people save this little way. But three walk it more, because the middle person has to walk now as well. And the further you go, the fewer people live on the side to which you are going. So it never gets better again.</p>
<p>With seven people or 99, you say the same: equally many live on each side of the middle person, so with a step to one side, there is always one more who loses it than who saves it. With an even number, such as four, there are two in the middle. Then both of them are right, and so is every place between them.</p>
<p>There is also a second way to see it, a <strong>ceiling</strong>. Take the two who live furthest out, at 1 and 19. Wherever the meeting is, these two walk at least 18 steps together. The next two, at 2 and 10, walk at least 8. Nobody can avoid these 26 steps. And the middle person lives <em>between</em> the two of each pair, so each pair walks exactly that much, and not one step more. With more people, there are more pairs, always from the outside to the middle.</p>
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

1. It holds against **every** other plan. (A swap begins with *their* plan. *Always ahead* begins with the first step, and says why nobody can be ahead after it. The forced one and the ceiling begin with something that *nobody* can avoid.)
2. If you swap something, everybody who notices it is named, **and counted**.
3. With a wrong rule in the place of yours, the argument falls down.
4. There is no example in it, no wish, and nothing that is true only sometimes. At every "so", you have asked: and if not?

### 9. A row of lamps

Seven lamps hang in a row, and each one has a switch. The switch changes its own lamp **and all the lamps on the right of it**: what is on goes off, and what is off goes on.

```text
lamp   1  2  3  4  5  6  7
       ○  ○  ●  ○  ●  ●  ○

○ is off, ● is on
```

You want all of them to be on, and you want to press as few switches as possible.

**The rule:** go from left to right. Whenever you come to a lamp that is off, press its switch. That takes 5 presses: 1, 3, 4, 5 and 7.

<details class="check">
<summary>First hint</summary>
<p>Look only at lamp 1. Which switches can change it?</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>So what does <em>everybody</em> have to do with switch 1, sooner or later? And when that is settled, which switches can still change lamp 2?</p>
</details>

<details class="check">
<summary>One way to say it</summary>
<p><strong>Forced.</strong> Only switch 1 can change lamp 1, because every other switch acts further to the right. So if lamp 1 is off, everybody has to press switch 1, sooner or later. If it is on, nobody may. (To press a switch twice is the same as not to press it at all, so nobody does that.) Now switch 1 is settled, for everybody in the same way. After that, only switch 2 can still change lamp 2, so switch 2 is settled as well, and so on.</p>
<p>So everybody needs exactly the switches that I press, here 1, 3, 4, 5 and 7. They may press them in another order, but not one less. There was never a choice. Always ask first whether there is one at all, because this is the shortest argument of all.</p>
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
<p>Now somebody finds their next letter. It stands behind their last one, and their last one stands at my place or further to the right. So the new place is behind mine as well. I could take it too, and I take the <em>first</em> one that comes. So again, nobody stands further to the left than I do.</p>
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
<p>The first pair was as fast as S, and it still is. The second pair was as fast as T. Now it is X and Y, and both of them are at least as fast as T, because nobody but S can be <strong>slower than T</strong>. So this pair has not become slower, and perhaps it has become faster.</p>
<p>S and T are a pair now. Put them aside, and go on with the four others.</p>
<p>(You have found a <em>ceiling</em>? That works, too. Put everybody in a row, the fastest one first. The speed of a pair is the speed of its slower one, and the other one is at least as fast. So the first speed that counts is the second in the row at best, the next one is the fourth, and so on. It is the shop of exercise 3 once more.)</p>
</details>

## Station 5: Nobody tells you whether it is right

This is how it is in real life. Somebody has a rule, it sounds good, and they show you what it gives for one example. Nobody has checked whether that is the best. Is the rule always right? Some of these four rules are, and some are not.

First attack it for some minutes, and begin with the example that is in front of you. If it breaks, say what was wrong with the thought behind it. If it does not break, find the picture, and say why. Write down your verdict before you open anything.

### 12. Rising numbers

The numbers 3, 3, 2 and 5 stand in a row. You may make a number larger, and each 1 that you add costs one euro. In the end, each number has to be larger than the one before it. You want to pay as little as possible.

**The rule:** go from left to right, and raise each number only as far as you have to. That gives 3, 4, 5, 6, and it costs 5 euros.

<details class="check">
<summary>First hint</summary>
<p>Does the second 3 have to become a 4? Only if the first one stays a 3. Somebody may have raised that one, too. So it is not forced. But compare the two plans, number by number.</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>What does “ahead” mean here? Can one of their numbers ever be lower than yours at the same place?</p>
</details>

<details class="check">
<summary>The verdict, and why</summary>
<p><strong>Right.</strong> The picture is <em>always ahead</em>, and here, <em>ahead</em> means <strong>lower</strong>. At the first place, nobody is lower than I am, because I leave the number as it is, and nobody can make it smaller.</p>
<p>Now the next place. Their number has to be larger than the one before it, and that one is not lower than mine. So whatever is high enough for them would be high enough for me as well. And I take the <strong>lowest one that is high enough</strong>. So again, nobody is lower than I am.</p>
<p>And one last step, which is easy to forget: if each of their numbers is at least as large as mine, then they have paid at least as much as I have.</p>
</details>

### 13. One mechanic

Three machines are broken, and one mechanic repairs them, one after the other. As long as a machine is broken, it costs money every day. A costs 10 euros a day, and the repair takes 5 days. B costs 6 euros a day and takes 1 day. C costs 8 euros a day and takes 2 days.

**The rule:** first the machine that costs the most per day. So A, C, B. That costs 10 × 5 + 8 × 7 + 6 × 8 = 154 euros.

<details class="check">
<summary>First hint</summary>
<p>Two machines are enough to try it. What is good about beginning with the most expensive one? And what could be bad about it?</p>
</details>

<details class="check">
<summary>The verdict, and why</summary>
<p><strong>Wrong.</strong> In the order B, C, A, it costs only 6 × 1 + 8 × 3 + 10 × 8 = 110 euros. A small example is one machine for 2 euros a day that takes 3 days, and another one for 1 euro a day that takes 1 day. The rule pays 2 × 3 + 1 × 4 = 10 euros. The other order costs 1 × 1 + 2 × 4 = 9.</p>
<p><strong>Somebody was forgotten:</strong> all the others who have to wait while the expensive machine is being repaired. The rule looks only at the price, but the days matter as well. If there are two numbers and a rule uses only one of them, look at it very closely.</p>
<p>(There is a rule that is right. How you find it is the subject of <a href="/algorithms/greedy/the-right-order/">The Right Order</a>.)</p>
</details>

### 14. Bags of fruit

You have 4 apples, 2 pears and 3 plums, and you want to put all of them into bags. No bag may hold two of the same kind. You want as few bags as possible.

**The rule:** put one of each kind that is still there into the next bag. Go on like this, until nothing is left. That gives 4 bags.

<details class="check">
<summary>First hint</summary>
<p>What can nobody avoid? Look only at the apples.</p>
</details>

<details class="check">
<summary>The verdict, and why</summary>
<p><strong>Right.</strong> The picture is a <em>ceiling</em>. Look at the kind of which there are the most, here the apples. No two of them may be in the same bag, so nobody can do it with fewer than 4 bags. That is true for every plan, however clever it is.</p>
<p>And I reach exactly that. I put <strong>one of each kind that is still there</strong> into every bag, so after 4 bags, all the apples are gone. There was no kind with more than 4, so everything else is gone as well.</p>
</details>

### 15. Toast

Two slices of bread fit into the pan at the same time, and each *side* of a slice needs one minute. You want to fry three slices on both sides, as quickly as possible.

**The rule:** fill the pan, fry these slices until they are ready, and then take the next ones. That takes 4 minutes.

<details class="check">
<summary>First hint</summary>
<p>Tell the rule to your friend, slowly. At every “so” and every “has to”, the friend asks: and if not?</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>Does a slice have to stay in the pan until it is ready? And what do you count, slices or sides?</p>
</details>

<details class="check" markdown="1">
<summary>The verdict, and why</summary>

**Wrong.** Three minutes are enough.

| Minute | In the pan |
| --- | --- |
| 1 | slice A, first side, and slice B, first side |
| 2 | slice A, second side, and slice C, first side |
| 3 | slice B, second side, and slice C, second side |

Perhaps you had even found a "ceiling": *three slices, and only two fit, so the pan has to be filled twice, and each time takes two minutes.* It sounds very good. But **something was assumed, and nobody said it**: that a slice stays in the pan until it is ready. So a ceiling needs the same question as every other argument. Can really *nobody* avoid it?

The true ceiling counts sides. Three slices have 6 sides, and in one minute, at most 2 of them are fried. So nobody can do it in less than 3 minutes, and this plan reaches exactly that.

And with two or four slices, the rule is right. Whoever tries only these two examples never finds the mistake.

</details>

## Station 6: You get nothing

No rule, and no promise that there is one at all. There are hints, but try it without them for a while.

### 16. Fair games of chess

Eight people want to play chess, everybody at most once. Their strengths are 11, 4, 9, 1, 6, 3, 14 and 5. A game is fair if the two are **at most 2 apart**. How many fair games can there be at the same time?

Find a rule. Try to break it with three or four players. If you cannot break it, say why it always works.

Most people begin with this idea: "The two who are closest to each other play first." Was it yours, too?

{% include viz.html type="break-it" game="chess" list="11, 4, 9, 1, 6, 3, 14, 5" %}

<details class="check">
<summary>First hint</summary>
<p>Sort the players, and look only at the weakest one. Which of the others can be an opponent at all?</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>If the next one in the row is too strong for the weakest one, what about all the others? And if the next one is not too strong, why should they play with each other?</p>
</details>

<details class="check">
<summary>Third hint</summary>
<p>W is the weakest one, and N is the next one. In another plan, W and N do not play with each other. Then there are three cases: none of the two plays, only one of them plays, or both of them play with somebody else. In the last case, ask how strong these two opponents can be at most, and at least.</p>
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
<p>(You have begun with the strongest one? That is the same rule in a mirror, and just as right.)</p>
</details>

### 17. Ice creams with stars

The six ice creams of the first exercise are back, and you have 7 euros again. But now you know how much you like each of them.

| Price | 3 € | 1 € | 4 € | 2 € | 5 € | 7 € |
| --- | --- | --- | --- | --- | --- | --- |
| Stars | 6 | 2 | 7 | 1 | 3 | 8 |

This time, you do not want as many ice creams as possible. You want as many **stars** as possible.

Go back to the argument of exercise 1, and read it line by line with this new question. Which line dies? Then think of a better rule, and try to break that one, too.

{% include viz.html type="break-it" game="stars" list="3:6, 1:2, 4:7, 2:1, 5:3, 7:8" money="7" %}

<details class="check">
<summary>What has happened</summary>
<p>This line dies: “One ice cream for one ice cream, so they still have as many as before.” It is still true for the <em>number</em>. But they may give back 7 stars and get only 2 for it.</p>
<p>The cheapest first gets 2 + 1 + 6 = 9 stars. The one with the most stars first gets 8. The most stars per euro first gets 9 again. And the best is <strong>13</strong>, with 3 € and 4 €. All three rules break with two or three ice creams.</p>
<p>Now, three broken rules do not show that there is no fourth one. When may you stop looking? Here is a very good sign. You have 2 euros, and there are two kinds: one costs 1 € and has 2 stars, the other one costs 2 € and has 3 stars. Which kind should go first?</p>
<ul>
<li>If there is one of each, the one for 2 €. That gives 3 stars instead of 2.</li>
<li>If there are two of the cheap kind, the cheap one. That gives 4 stars instead of 3.</li>
</ul>
<p>The same two kinds, and once the one has to go first, once the other. So <strong>no order</strong> can be right for both, whatever clever number you calculate from price and stars. Now you know that you can stop looking.</p>
<p>That is not a failure. And do not throw the broken examples away. Each of them contains nearly the whole table that you need now. How to get it out is the subject of the <a href="/algorithms/greedy/the-whole-path/">second workshop</a>, later in this section.</p>
</details>

## How did it go?

| If this was hard | Then do this |
| --- | --- |
| to tell a reason from a wish | Station 1 again tomorrow, and write down your own words before you look |
| to see who notices a swap | Draw both plans, one below the other, and circle everything that has changed |
| to find the wrong line | Go through each line with the three questions of Station 3 |
| to begin on an empty page | Write down *their* plan first: "Somebody has …, and my choice is not in it." After this sentence, most of the others come by themselves |
| to say whether a rule is right at all | Station 5 again in a week. And make it a habit: first attack, then explain |
| to find a rule at all | Go back to [Find a Rule, Then Break It](/algorithms/greedy/find-and-break/) |

You are ready to go on if you have managed two of the exercises 9 to 11 without a hint, and if your verdict was right for at least three of the exercises 12 to 15.

And one more thing for the rest of this section. Every page from here on gives you a rule, and then the reason. **Cover the reason with your hand, and say your own one first.** That is the best training that there is.

<details class="check" markdown="1">
<summary>A program that checks all the right rules of this page</summary>

Every function returns two results: what the rule gets, and what a judge gets that tries everything. As soon as a rule loses on one of the small examples, the program stops. That is a hunt, and not a reason. The reasons are your arguments.

```python
from itertools import combinations, combinations_with_replacement
from itertools import permutations, product


def pairings(things: list) -> list[list[tuple]]:
    """All ways to put things into pairs. One may be left over."""
    if len(things) < 2:
        return [[]]
    first, *rest = things
    found = pairings(rest) if len(things) % 2 else []
    for i, partner in enumerate(rest):
        for others in pairings(rest[:i] + rest[i + 1:]):
            found.append([(first, partner), *others])
    return found


def ice_creams(prices: list[int], money: int) -> tuple[int, int]:
    # 1. the cheapest one first
    count, left = 0, money
    for price in sorted(prices):
        if price <= left:
            count, left = count + 1, left - price
    sizes = range(len(prices) + 1)
    plans = [some for size in sizes for some in combinations(prices, size)]
    return count, max(len(some) for some in plans if sum(some) <= money)


def lines(words: list[int], width: int) -> tuple[int, int]:
    # 2. as many words as possible on each line
    count, used = 0, width
    for word in words:
        if used + 1 + word > width:
            count, used = count + 1, word
        else:
            used += 1 + word
    # fewest[i]: lines for the first i words. The last line can begin anywhere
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
            rest = left[1:i] + left[i + 1:j] + left[j + 1:]
            best = min(best, left[0] + left[i] + judge(rest))
        return best

    paid = [price for i, price in enumerate(row) if i % 3 != 2]
    return sum(paid), judge(tuple(row))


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

    mine = sorted(guests, key=lambda guest: -guest[1])
    return last(mine), min(last(order) for order in permutations(guests))


def meeting_point(homes: list[int]) -> tuple[int, int]:
    # 8. at the middle person
    def steps(place: int) -> int:
        return sum(abs(home - place) for home in homes)

    middle = sorted(homes)[len(homes) // 2]
    places = range(min(homes), max(homes) + 1)
    return steps(middle), min(steps(place) for place in places)


def lamps(row: tuple[int, ...]) -> tuple[int, int]:
    # 9. from left to right
    presses = 0
    for lamp in row:
        presses += (lamp + presses) % 2 == 0  # it is off when you get there

    def all_on(plan: tuple[int, ...]) -> bool:
        return all((lamp + sum(plan[:i + 1])) % 2 for i, lamp in enumerate(row))

    plans = product((0, 1), repeat=len(row))
    return presses, min(sum(plan) for plan in plans if all_on(plan))


def hidden(word: str, text: str) -> tuple[bool, bool]:
    # 10. always the first place
    rest = iter(text)
    # each "in" goes on reading where the last one has stopped
    mine = all(letter in rest for letter in word)
    return mine, tuple(word) in combinations(text, len(word))


def runners(speeds: list[int]) -> tuple[int, int]:
    # 11. the two slowest together
    best = max(sum(map(min, plan)) for plan in pairings(speeds))
    return sum(sorted(speeds)[::2]), best


def rising(row: list[int]) -> tuple[int, int]:
    # 12. raise each number only as far as you have to
    mine: list[int] = []
    for number in row:
        mine.append(max(number, mine[-1] + 1) if mine else number)
    top = max(row) + len(row)

    def rises(plan: tuple[int, ...]) -> bool:
        return all(a < b for a, b in zip(plan, plan[1:]))

    plans = product(*(range(number, top + 1) for number in row))
    best = min(sum(plan) for plan in plans if rises(plan))
    return sum(mine) - sum(row), best - sum(row)


def bags(fruit: list[int]) -> tuple[int, int]:
    # 14. one of each kind into the next bag
    left, count = list(fruit), 0
    while any(left):
        left, count = [max(0, n - 1) for n in left], count + 1
    # the judge puts every piece into every bag, first with 1 bag, then with 2
    pieces = [kind for kind, n in enumerate(fruit) for _ in range(n)]
    for size in range(1, len(pieces) + 1):
        for places in product(range(size), repeat=len(pieces)):
            # is no kind twice in the same bag?
            if len(set(zip(pieces, places))) == len(pieces):
                return count, size
    return count, 0


def chess(players: list[int]) -> tuple[int, int]:
    # 16. the weakest one plays the next one, or nobody
    row, games, i = sorted(players), 0, 0
    while i + 1 < len(row):
        fair = row[i + 1] - row[i] <= 2
        games, i = games + fair, i + 1 + fair
    plans = pairings(row)
    return games, max(sum(abs(a - b) <= 2 for a, b in plan) for plan in plans)


if __name__ == "__main__":
    sign = "a very small boat sails across the wide bay".split()
    print("ice creams", ice_creams([3, 1, 4, 2, 5, 7], 7))
    print("sign", lines([len(word) for word in sign], 12))
    print("third is free", third_is_free([8, 3, 7, 5, 2, 6]))
    print("shelves", shelves([28, 12, 21, 9, 17, 6]))
    print("cook", cook([(2, 3), (4, 1), (1, 6), (3, 5)]))
    print("meeting point", meeting_point([1, 2, 3, 10, 19]))
    print("lamps", lamps((0, 0, 1, 0, 1, 1, 0)))
    print("secret", hidden("secret", "she sees the red coat"))
    print("runners", runners([9, 4, 7, 3, 8, 5]))
    print("rising", rising([3, 3, 2, 5]))
    print("bags", bags([4, 2, 3]))
    print("chess", chess([11, 4, 9, 1, 6, 3, 14, 5]))

    tried = 0
    for size in range(1, 7):
        for some in map(list, combinations_with_replacement(range(1, 6), size)):
            results = [ice_creams(some, 6), third_is_free(some)]
            results += [meeting_point(some), chess(some)]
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
    dishes = list(product((1, 2, 3), (1, 2, 4)))
    for some in combinations_with_replacement(dishes, 4):
        assert len(set(cook(list(some)))) == 1
        tried += 1
    for size in range(1, 5):
        for some in map(list, product(range(1, 5), repeat=size)):
            assert len(set(rising(some))) == 1
            tried += 1
    for some in map(list, product(range(3), repeat=3)):
        assert len(set(bags(some))) == 1
        tried += 1
    words, texts = product("abc", repeat=3), product("abc", repeat=6)
    for word, text in product(words, texts):
        assert len(set(hidden("".join(word), "".join(text)))) == 1
        tried += 1
    print(f"{tried} small examples, and no rule has ever lost")
```

It prints:

```text
ice creams (3, 3)
sign (4, 4)
third is free (23, 23)
shelves (34, 34)
cook (11, 11)
meeting point (26, 26)
lamps (5, 5)
secret (False, False)
runners (16, 16)
rising (5, 5)
bags (4, 4)
chess (3, 3)
23834 small examples, and no rule has ever lost
```

</details>
