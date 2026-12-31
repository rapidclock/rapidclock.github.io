---
title: "Counting"
description: "How to count things without listing them. You learn to multiply the choices of a thing that is made in stages, to add cases and to subtract what is not wanted, to count orders with factorials, to divide when every thing was counted several times, to decide whether order matters and whether repeats are allowed, and to catch a count that took something twice."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/advanced-algebra/sum-and-product-notation/
  - /math/reading-and-reasoning/sets-and-intervals/
  - /math/exponentials-and-logarithms/logarithms/
next:
  - /math/advanced-algebra/binomial-theorem/
---

## The problem

The side door of a workshop opens with a keypad. The code is four presses on the digit keys 0 to 9, and the keypad does not lock after a wrong try.

How safe is that? Each press has 10 choices, which gives $$10 \cdot 10 \cdot 10 \cdot 10 = 10{,}000$$ codes. At one code every 2 seconds, trying them all takes 20,000 seconds, about five and a half hours. Nobody stands at a door that long.

But keys wear. After a year the keys 2, 5, 7 and 9 are shiny from use, and the others look new. Now a stranger knows which digits the code has. Only their order is missing. How many codes are left?

At a second door only three keys are worn: 2, 5 and 7. One of them is pressed twice. Is this door easier to open than the first, or harder?

{% include figure.html name="cnt-keypad" caption="Worn keys give away the digits of a code and leave only their order open." %}

Here are two quick guesses about the second door. "Fewer keys to know, so fewer codes to try." And: "Three keys and four presses make $$3 \cdot 3 \cdot 3 \cdot 3 = 81$$ codes." Both are wrong. The first door has 24 codes left, and the second door has 36. The code with the repeated digit is the safer one.

For 24 codes you could write them all down and count. For the tickets of a lottery, the orders of a pack of cards or the positions on a chessboard you cannot. Those are counted by reasoning about how each thing is made.

**How do you count things without listing them, and how do you make sure that each one is counted exactly once?**

## Building the idea

### Step 1: Count the choices, not the things

Think of a code as something that is made in stages: the first press, then the second, then the third, then the fourth. Every stage has 10 choices, whatever was pressed before. So there are $$10 \cdot 10 \cdot 10 \cdot 10 = 10^4$$ codes.

A tree shows why the numbers are multiplied. Take a smaller keypad with the keys 1, 2 and 3 and a code of two presses. Each of the 3 first presses splits into 3 second presses, and every path through the tree is one code.

{% include figure.html name="cnt-tree" caption="Left, every first press has the same three second presses. Right, the keys on offer change from branch to branch, but there are always two of them." %}

The right-hand tree is the important one. If the two presses must differ, the second press has other keys on offer after a 1 than after a 2. But in every case there are two of them, and that is all that the count needs: $$3 \cdot 2 = 6$$.

> **The product rule.** If a thing is made in stages, and stage 1 can be done in $$n_1$$ ways, stage 2 in $$n_2$$ ways whatever was chosen in stage 1, and so on up to stage k, then the number of things is $$n_1 \cdot n_2 \cdots n_k$$.

Two conditions hide in that sentence, and most wrong counts break one of them.

- **The number of choices at a stage must not depend on the earlier choices.** What the choices are may depend on them. How many there are may not.
- **Every thing must be made in exactly one way.** If two different runs through the stages end at the same thing, that thing is counted twice.

Three counts by the rule:

- A byte has 8 bits, and each is 0 or 1. So there are $$2^8 = 256$$ bytes.
- An airport code has three letters, such as LHR. There are $$26^3 = 17{,}576$$ of them.
- A shop sells a bicycle in 4 frame sizes, 5 colours and with or without mudguards. That makes $$4 \cdot 5 \cdot 2 = 40$$ different bicycles to keep in stock.

And a case where the rule does not apply as it stands. How many codes of two presses on the keys 0 to 9 have a second digit that is higher than the first? After a 0 there are 9 choices, after a 1 there are 8, and after a 9 there are none. The number of choices depends on the first press, so there is no single number to multiply by. Step 5 counts these codes another way.

### Step 2: "And then" multiplies, "or" adds

Stages that follow each other multiply. Cases that exclude each other add.

A code that begins with 7: the first press is fixed, and the other three are free, so there are $$10^3 = 1000$$. A code that begins with 7 or with 8: the two cases cannot happen together, so there are $$1000 + 1000 = 2000$$.

> **The sum rule.** If every thing belongs to exactly one of several cases, the number of things is the sum of the numbers in the cases.

The words "exactly one" matter. How many codes begin with 7 or end with 7? There are 1000 that begin with 7 and 1000 that end with 7. But the sum 2000 counts a code such as 7-3-1-7 twice, once in each case. The codes that do both number $$10 \cdot 10 = 100$$, because only the two middle presses are free. Take them away once:

$$1000 + 1000 - 100 = 1900$$

In the words of lesson 2.2: the number of things in $$A \cup B$$ is the number in A, plus the number in B, minus the number in $$A \cap B$$.

The sum rule has a mirror image that is used even more. Often the unwanted things are easier to count than the wanted ones.

How many codes contain at least one 7? "At least one" covers one 7, two, three or four of them, in all possible places, and the direct count needs four cases. The opposite is simple. A code with no 7 at all has 9 choices at every press. So

$$10^4 - 9^4 = 10{,}000 - 6561 = 3439$$

codes contain a 7. **All, minus those without**: remember this move whenever a problem says "at least one".

### Step 3: Putting things in order

Now the first door. The code uses the keys 2, 5, 7 and 9, each once. Make it in stages. The first press has 4 choices. The second has 3, because one key is used up. The third has 2, and the last has 1.

$$4 \cdot 3 \cdot 2 \cdot 1 = 24$$

At 2 seconds a code, the door is open in at most 48 seconds.

The product of the whole numbers from 1 to n was named in lesson 5.1: n factorial, written $$n!$$. It counts the orders in which n different things can be put in a row. Such an order is called a **permutation**.

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $$n!$$ | 1 | 2 | 6 | 24 | 120 | 720 | 5,040 | 40,320 | 362,880 | 3,628,800 |

Factorials grow faster than any power. In $$2^n$$ every step multiplies by 2. In $$n!$$ the step from $$(n-1)!$$ multiplies by n, and n keeps growing. So $$20!$$ is already about $$2.43 \times 10^{18}$$, and the 52 cards of a pack can lie in $$52! \approx 8.07 \times 10^{67}$$ orders. If eight thousand million people had each shuffled a pack once a second since the universe began, they would have made about $$3.5 \times 10^{27}$$ shuffles. That is nowhere near enough to have met every order.

One convention: $$0! = 1$$. There is exactly one way to put no things in a row, which is to leave the row empty. The convention also keeps the formulas of the next steps working at their edges.

### Step 4: Choosing some, in order

Eight runners are in a final. In how many ways can gold, silver and bronze be given? Gold has 8 choices, silver 7, bronze 6.

$$8 \cdot 7 \cdot 6 = 336$$

This is a factorial that stops early. It takes the first 3 factors of $$8!$$ and leaves out $$5 \cdot 4 \cdot 3 \cdot 2 \cdot 1$$, so it can be written with two factorials:

$$8 \cdot 7 \cdot 6 = \frac{8!}{5!}$$

In general, the number of ways to choose k things out of n **in order**, each at most once, is

$$n\,(n-1)\,(n-2) \cdots (n-k+1) = \frac{n!}{(n-k)!}$$

The product has k factors. Count them when you write one down: the last factor is $$n - k + 1$$, and not $$n - k$$.

How many door codes have four different digits? $$10 \cdot 9 \cdot 8 \cdot 7 = 5040$$, which is a little more than half of the 10,000.

### Step 5: When order does not matter, divide

An ice-cream stand has 5 flavours, A to E. You take 3 scoops, all different.

On a cone the order matters: top, middle, bottom. By Step 4 there are $$5 \cdot 4 \cdot 3 = 60$$ cones.

In a cup the scoops lie side by side, and only the choice of flavours counts. The cones A-B-C, A-C-B, B-A-C and so on all give the same cup. How many cones give one cup? As many as there are orders of its three flavours: $$3! = 6$$. So the 60 cones fall into groups of 6, and each group is one cup.

$$\frac{60}{6} = 10 \text{ cups}$$

{% include figure.html name="cnt-divide" caption="Count with an order first, because that is easy. Then divide by the number of times each group was counted." %}

A choice of k things out of n in which order does not matter is called a **combination**. The number of them is written $$\binom{n}{k}$$ and read "n choose k".

$$\binom{n}{k} = \frac{n\,(n-1) \cdots (n-k+1)}{k!} = \frac{n!}{k!\,(n-k)!}$$

The top counts the choices in order. The $$k!$$ below takes the order out again.

> **The division rule.** If a count takes every thing exactly m times, divide it by m.

A shepherd who counts the legs in the field and divides by 4 uses this rule. It works because every sheep has the same number of legs.

<div class="callout callout-warn" markdown="1">

**The rule needs "every thing exactly m times".** If some things are counted 6 times and others 3 times, there is nothing to divide by. Step 6 meets such a case.

</div>

Four things to know about $$\binom{n}{k}$$:

- **Cancel before you multiply.** $$\binom{20}{4} = \tfrac{20 \cdot 19 \cdot 18 \cdot 17}{4 \cdot 3 \cdot 2 \cdot 1}$$. The 4 goes into 20 five times, and $$3 \cdot 2$$ goes into 18 three times. What is left is $$5 \cdot 19 \cdot 3 \cdot 17 = 4845$$. The result is always a whole number, because it counts something.
- **Choosing which to take is choosing which to leave.** Picking 7 of 9 people for a team is the same as picking the 2 who stay out. So $$\binom{9}{7} = \binom{9}{2} = 36$$, and in general $$\binom{n}{k} = \binom{n}{n-k}$$. Use the smaller of the two.
- **The edges.** $$\binom{n}{0} = 1$$: there is one way to take nothing. $$\binom{n}{n} = 1$$ and $$\binom{n}{1} = n$$.
- **Pairs.** $$\binom{n}{2} = \tfrac{n(n-1)}{2}$$ is the number of pairs among n things: handshakes in a room, matches in a league where each team meets each other once, cables between n machines.

This settles the question that Step 1 left open. A code of two presses with the second digit higher than the first is a choice of 2 different digits, since their order is then forced. There are $$\binom{10}{2} = 45$$ of them.

And it shows what a lottery is. A ticket of "6 out of 49" is a choice of 6 numbers in which order does not matter.

$$\begin{aligned} \binom{49}{6} &= \frac{49 \cdot 48 \cdot 47 \cdot 46 \cdot 45 \cdot 44}{6!} \\[4pt] &= \frac{10{,}068{,}347{,}520}{720} \\[4pt] &= 13{,}983{,}816 \end{aligned}$$

### Step 6: When a thing may be taken again

Back to the ice cream, and now a flavour may be taken more than once.

On a cone this is Step 1: each of the 3 scoops has 5 choices, so there are $$5^3 = 125$$ cones.

In a cup, try the division rule: $$\tfrac{125}{6}$$ is not a whole number. Something is wrong, and the warning above says what. The cup with flavours A, B, C comes from 6 cones. The cup A, A, B comes from only 3: A-A-B, A-B-A and B-A-A. The cup A, A, A comes from 1. The cones do not fall into groups of equal size, so there is nothing to divide by.

A different idea is needed. Describe a cup by a row of signs. Go through the flavours from A to E. Write a star for every scoop of the flavour, and a bar whenever you move on to the next flavour.

{% include figure.html name="cnt-stars" caption="Every cup is a row of three stars and four bars, and every such row is a cup." %}

A cup has 3 stars, one for each scoop. It has 4 bars, one fewer than the flavours, because 4 walls make 5 sections. So a cup is a row of 7 signs, and the row is fixed as soon as you say which 3 of its 7 places hold the stars.

$$\binom{7}{3} = \frac{7 \cdot 6 \cdot 5}{3 \cdot 2 \cdot 1} = 35 \text{ cups}$$

In general a choice of k things out of n kinds is a row of k stars and $$n - 1$$ bars. The row has $$n + k - 1$$ places, and you choose which k of them hold the stars. So k things out of n kinds, where order does not matter and a kind may be taken again, can be chosen in $$\binom{n+k-1}{k}$$ ways. The method goes by the name **stars and bars**.

The count can be tested by cases. Three different flavours: 10 cups. Two alike and one other: 5 choices for the double and 4 for the single, 20 cups. All three alike: 5 cups. And $$10 + 20 + 5 = 35$$.

Now all four kinds of choice are on the table. Here they are for k = 3 scoops out of n = 5 flavours.

| | A flavour at most once | A flavour may repeat |
| --- | --- | --- |
| **Order matters** (cone) | $$\tfrac{n!}{(n-k)!} = 60$$ | $$n^k = 125$$ |
| **Order does not matter** (cup) | $$\tbinom{n}{k} = 10$$ | $$\tbinom{n+k-1}{k} = 35$$ |

So a counting problem starts with two questions. **Does the order matter? May a thing be used again?** The words of the problem seldom say so outright. A test for the first question: swap two of the choices. If that gives a different outcome, order matters.

### Step 7: Things that look alike

The second door. Its code uses the keys 2, 5 and 7, and one of them twice.

Suppose for a moment that the doubled key is the 5. Then the code is an order of the four digits 2, 5, 5, 7. Four different things would have $$4! = 24$$ orders. But the two 5s cannot be told apart.

Paint one 5 blue and the other red. The painted digits are four different things with 24 orders. Now wash the paint off. Each code turns up twice among the 24, once with the blue 5 first and once with the red 5 first. By the division rule there are $$\tfrac{24}{2} = 12$$ codes.

{% include figure.html name="cnt-same" caption="Make the like things different, count, and divide by the number of ways to swap them among themselves." %}

The doubled key can be the 2, the 5 or the 7. These are three cases that exclude each other, and each has 12 codes.

$$3 \cdot 12 = 36$$

So the second door has 36 possible codes against 24 for the first. A code with a repeated digit gives away less, because the worn keys do not say which key is pressed twice.

In general: n things in a row, of which a are alike, b others are alike, and so on, have

$$\frac{n!}{a!\;b! \cdots}$$

different orders. The word LEVEL has 5 letters with two L and two E, so its letters can be put in $$\tfrac{5!}{2!\,2!} = 30$$ orders.

This formula holds $$\binom{n}{k}$$ as a special case. A row of k ones and $$n - k$$ zeros has $$\tfrac{n!}{k!\,(n-k)!}$$ orders. Seen the other way, such a row is fixed by choosing which k of its n places hold the ones. Both views give the same number, as they must.

### Step 8: Yes or no, n times

One more family of things is counted by the product rule, and it turns up everywhere.

A set has n elements. How many subsets does it have? Make a subset in n stages: for each element, decide whether it is in or out. Two choices, n times:

$$2^n \text{ subsets}$$

Lesson 2.2 asked for this number in a problem. The empty set and the whole set are among the $$2^n$$.

Write 1 for "in" and 0 for "out", and a subset becomes a word of n bits. So there are $$2^n$$ words of n bits, and the words with exactly k ones are the subsets with exactly k elements. There are $$\binom{n}{k}$$ of them.

{% include figure.html name="cnt-subsets" caption="The sixteen words of four bits, sorted by their number of ones. The columns are the numbers 4 choose 0 to 4 choose 4." %}

Sort all the words by their number of ones, and count the same collection in two ways. All at once: $$2^n$$. Column by column: $$\binom{n}{0} + \binom{n}{1} + \dots + \binom{n}{n}$$. Both count the same words, so

$$\sum_{k=0}^{n} \binom{n}{k} = 2^n$$

No algebra was needed. **Counting one collection in two ways** gives an equation for free, and lesson 5.8 uses the trick again.

The same numbers count routes. A courier has to go 6 blocks east and 4 blocks north through a grid of streets. A shortest route is a word of 10 letters, 6 of them E and 4 of them N. Choose the places of the N:

$$\binom{10}{4} = \frac{10 \cdot 9 \cdot 8 \cdot 7}{4 \cdot 3 \cdot 2 \cdot 1} = 210 \text{ routes}$$

{% include figure.html name="cnt-grid" caption="One of the 210 shortest routes from S to G. The crossing C comes back in problem 12." %}

Subsets of a given size, bit words with a given number of ones, and routes through a grid look like three problems. They are one problem, because each thing of one kind matches exactly one thing of the others. Matching a new problem to one that is already counted is the fastest way to count.

## Why it works

Every count in this lesson came from two moves. **Multiply** the choices of the stages. **Divide** when each thing was counted the same number of times. Adding cases and subtracting the unwanted are bookkeeping around these two.

What makes a count right? Behind the product rule stands a matching: each run through the stages makes one thing. The count is right when the matching is a bijection (lesson 3.5), which means two things. Every thing is made by some run, so that nothing is missed. And the matching is one-to-one: no thing is made by two runs, so that nothing is taken twice. Almost every wrong count fails the second half. Example 3 shows the most common way.

The division rule repairs a matching that is many to one, as long as it is evenly so. Sixty cones match ten cups, six to each. When the groups are uneven, as with repeated flavours, division fails, and a new matching has to be found. Stars and bars is such a matching: cups on one side, rows of signs on the other, one to one.

Because a wrong count looks as tidy as a right one, check every count. There are two cheap checks.

- **A small case.** Shrink the problem until you can list everything, and compare the list with the formula. In Step 1 ten keys became three, and four presses became two, for that reason.
- **A second route.** Count again by cases, or by the opposite, and see whether the numbers agree. The 35 cups were confirmed as $$10 + 20 + 5$$.

<div class="callout callout-tip" markdown="1">

**Rebuild, do not memorise.** The table of Step 6 is one idea used four times. Stages multiply: that gives $$n^k$$, and $$n\,(n-1) \cdots (n-k+1)$$ when things are used up. Dividing by the $$k!$$ orders gives $$\binom{n}{k}$$. And a cup with repeats is a row of stars and bars, which is a choice of places again. If you forget a formula, make the thing in stages and ask what was counted twice.

</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A sample that finds nothing

A batch of 20 pump housings has come from the foundry. Three of them have a hairline crack, which nobody knows yet. The inspector takes 4 housings from the batch and tests them.

(a) How many different samples are there? (b) How many of them contain no cracked housing, and what share of all samples is that? (c) How many contain exactly one? (d) How large must the sample be so that fewer than 10% of the possible samples miss all three cracked housings?

**Asked.** Four counts of samples, the last one with the size of the sample as the unknown.

**Plan.** A sample is a choice of housings in which order does not matter and nothing is taken twice: a combination. For (b) choose only among the 17 sound housings. For (c) make the sample in two stages, the cracked housing and then the sound ones. For (d) write the share of the blind samples as a formula in the size k.

**Work.**

(a) All samples of 4 out of 20:

$$\binom{20}{4} = \frac{20 \cdot 19 \cdot 18 \cdot 17}{4 \cdot 3 \cdot 2 \cdot 1} = 4845$$

(b) Samples from the 17 sound housings only:

$$\binom{17}{4} = \frac{17 \cdot 16 \cdot 15 \cdot 14}{4 \cdot 3 \cdot 2 \cdot 1} = 2380$$

The share is $$\tfrac{2380}{4845} \approx 0.491$$. Almost half of all possible samples find nothing.

(c) Stage 1: choose the cracked housing, 3 ways. Stage 2: choose 3 of the 17 sound ones, $$\binom{17}{3} = 680$$ ways. Every sample with exactly one cracked housing is made in exactly one way, so the product rule applies: $$3 \cdot 680 = 2040$$.

(d) For a sample of k housings the share that misses every crack is $$\binom{17}{k}$$ divided by $$\binom{20}{k}$$. Write both with factorials. The $$k!$$ cancels. For the rest, peel three factors off the larger factorials: $$20! = 20 \cdot 19 \cdot 18 \cdot 17!$$, and in the same way $$(20-k)! = (20-k)(19-k)(18-k) \cdot (17-k)!$$. Then $$17!$$ and $$(17-k)!$$ cancel too:

$$\begin{aligned} \frac{\binom{17}{k}}{\binom{20}{k}} &= \frac{17!}{(17-k)!} \cdot \frac{(20-k)!}{20!} \\[4pt] &= \frac{(20-k)(19-k)(18-k)}{20 \cdot 19 \cdot 18} \end{aligned}$$

The bottom is 6840. For k = 4 the top is $$16 \cdot 15 \cdot 14 = 3360$$, and $$\tfrac{3360}{6840} \approx 0.491$$, as in (b). Now try larger samples.

| Sample size k | 4 | 6 | 8 | 10 | 11 |
| --- | --- | --- | --- | --- | --- |
| Top of the fraction | 3,360 | 2,184 | 1,320 | 720 | 504 |
| Share that finds nothing | 49.1% | 31.9% | 19.3% | 10.5% | 7.4% |

The share drops below 10% at k = 11.

**Close.** Check (a) to (c) by a second route. Sort all samples by their number of cracked housings: none, one, two or three.

$$\begin{aligned} &2380 + 2040 + \binom{3}{2}\binom{17}{2} + \binom{3}{3}\binom{17}{1} \\[4pt] &\quad = 2380 + 2040 + 408 + 17 \\[4pt] &\quad = 4845 \end{aligned}$$

The four cases add up to all samples, so no sample was missed and none was taken twice.

The formula of (d) has a reading of its own. Think of the three cracks as sitting on 3 of the 20 housings. A sample of k misses them when all 3 lie among the $$20 - k$$ housings that were not tested: $$\binom{20-k}{3}$$ out of $$\binom{20}{3}$$ ways. That is the same fraction, found by another matching.

If every sample is as likely as every other, a share of the samples is a chance. Stage 14 builds on that.

**Answer:** (a) 4,845 samples. (b) 2,380 of them, about 49%, contain no cracked housing. (c) 2,040 contain exactly one. (d) 11 housings, more than half of the batch. A small sample says little about a batch with few faults.

### Example 2: Six talks in one afternoon

A conference has six talks for one afternoon, to be given one after the other.

(a) In how many orders can the talks be given? (b) In how many of them is the keynote the first talk? (c) Two of the talks are by the same speaker, who does not want to give them directly one after the other. How many orders allow that? (d) One talk is an introduction to a topic and another talk builds on it. In how many orders does the introduction come some time before the talk that builds on it?

**Asked.** Four counts of orders, three of them with a condition.

**Plan.** All orders are a factorial. For (b) fix one place and order the rest. For (c) count the opposite, the orders in which the two talks are neighbours, and subtract. For (d) pair every order with its mirror.

**Work.**

<details class="check" markdown="1">
<summary>Your move: (a) and (b). Then open.</summary>

(a) Six different talks in a row: $$6! = 720$$ orders.

(b) The keynote takes the first place. The other five talks fill the other five places in $$5! = 120$$ orders.

</details>

<details class="check" markdown="1">
<summary>Your move: (c). Count the orders in which the two talks are neighbours. Hint: tie the two talks together and treat them as one. Then open.</summary>

Tie the speaker's two talks into one block. The block and the other four talks are 5 things, with $$5! = 120$$ orders. Inside the block the two talks can stand in 2 orders. By the product rule the two talks are neighbours in $$120 \cdot 2 = 240$$ orders.

All, minus those: $$720 - 240 = 480$$ orders keep the two talks apart.

</details>

<details class="check" markdown="1">
<summary>Your move: (d). Hint: take any order and swap the two talks. What happens to the condition? Then open.</summary>

Take any order in which the introduction comes first, and swap the two talks while every other talk stays in its place. That gives an order in which the introduction comes second. Swapping again leads back. So the 720 orders fall into pairs, and in each pair exactly one order is allowed.

$$\frac{720}{2} = 360$$

</details>

**Close.** Check (c) and (d) on a small case that can be listed: three talks A, B and C, with A and B as the special pair. The six orders are ABC, ACB, BAC, BCA, CAB and CBA.

For (c) the method gives $$3! - 2! \cdot 2 = 2$$, and the list has two orders with A and B apart: ACB and BCA. For (d) the method gives $$\tfrac{3!}{2} = 3$$, and the list has three orders with A before B: ABC, ACB and CAB.

**Answer:** (a) 720. (b) 120. (c) 480. (d) 360.

### Example 3: Off the happy path. A count that is larger than everything

A firm has 12 people who can sit on a review panel: 7 engineers and 5 designers. A panel has 4 members, and it must have at least one designer.

An analyst counts: "First I pick the designer who makes sure of the condition: 5 ways. Then I fill the other three seats with any of the remaining 11 people: $$\binom{11}{3} = 165$$ ways. By the product rule there are $$5 \cdot 165 = 825$$ panels."

Is that right? If not, find the mistake and the true number.

Here is the plan. Work it before you open the solution.

**Asked.** Whether 825 is the number of panels with at least one designer, and the right number if it is not.

**Plan.** Test the answer against something you know for certain: the number of all panels. Then check the two conditions of the product rule. Count the panels by the opposite, and confirm the result by cases.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** All panels of 4 out of 12, with or without designers:

$$\binom{12}{4} = \frac{12 \cdot 11 \cdot 10 \cdot 9}{4 \cdot 3 \cdot 2 \cdot 1} = 495$$

The analyst's 825 is larger than the number of all panels. So it cannot be right.

**The wrong turn.** The second condition of the product rule: every thing must be made in exactly one way. Take the panel of the designers Dana and Dev and the engineers Eli and Eve. The analyst's method makes it twice. Once Dana is "the designer" and Dev is one of the other three. Once Dev is "the designer" and Dana is one of the other three.

{% include figure.html name="cnt-overcount" caption="A panel with two designers is made twice. A panel with three would be made three times." %}

A panel with j designers is counted j times. The counting is uneven, so the division rule cannot repair it either.

The right count goes by the opposite. A panel without any designer is a choice of 4 of the 7 engineers: $$\binom{7}{4} = \binom{7}{3} = 35$$. All, minus those:

$$495 - 35 = 460$$

*How to notice:* compare a count with the total whenever you know the total. And be wary of every plan that says "first pick one to satisfy the condition, then fill up freely". The one that was picked first can turn up again among the rest.

**Check.** Count by the number j of designers on the panel, from 1 to 4.

$$\begin{aligned} &\binom51\binom73 + \binom52\binom72 + \binom53\binom71 \\[4pt] &\quad {} + \binom54\binom70 \\[4pt] &\quad = 175 + 210 + 70 + 5 \\[4pt] &\quad = 460 \end{aligned}$$

The same four cases explain the analyst's number. If a panel with j designers is counted j times, the total is

$$\begin{aligned} &1 \cdot 175 + 2 \cdot 210 + 3 \cdot 70 + 4 \cdot 5 \\[4pt] &\quad = 175 + 420 + 210 + 20 = 825 \end{aligned}$$

That is the analyst's 825, to the last panel. The mistake is fully accounted for.

**Answer:** No. The method counts a panel once for every designer on it. There are 460 panels with at least one designer: all 495, minus the 35 with engineers only.

</details>

## What people get wrong

- **A "combination lock" is taken for a combination.** Its code 3-7-1 is not the code 1-7-3. In the language of this lesson a code is a choice in order, with repeats. *How to notice:* swap two of the choices. If the outcome changes, order matters, whatever the thing is called.
- **Adding where the stages follow each other, or multiplying cases.** *How to notice:* say the count in words. "First this, and then that" multiplies. "Either this kind or that kind" adds.
- **A sum of cases that overlap.** Codes that begin or end with 7 are not 2000. *How to notice:* look for a thing that fits both cases. If you find one, subtract the overlap once.
- **"First pick one that satisfies the condition, then fill up freely."** This counts a thing once for every way to name the special one. *How to notice:* the count is larger than it should be. Compare it with the total, or use "all, minus those without".
- **Dividing by $$k!$$ when repeats are allowed.** $$\tfrac{125}{6}$$ is not a whole number. *How to notice:* a count that is a fraction is wrong. A count that is whole can still be wrong, so also ask whether every thing was really counted equally often.
- **One factor too many or too few.** $$10 \cdot 9 \cdot 8 \cdot 7$$ has four factors for four choices. *How to notice:* count the factors. The last one is $$n - k + 1$$.
- **A restriction on one place is forgotten.** A number of four digits cannot begin with 0, but a door code can. *How to notice:* start with the stage that has a restriction, and read the problem again for words like "number", "first" and "different".

## Your turn

Thirteen problems. Each solution is folded. Work the problem first, then open it.

### Warm-up

**1.** Work out by hand. (a) $$7!$$ (b) $$\tfrac{10!}{7!}$$ (c) $$\binom{9}{2}$$ (d) $$\binom{9}{7}$$ (e) $$\binom{30}{3}$$ (f) The number of different orders of the letters of the word COFFEE.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$7! = 7 \cdot 720 = 5040$$.

(b) Do not work out the two factorials. Everything from 7 down cancels: $$\tfrac{10!}{7!} = 10 \cdot 9 \cdot 8 = 720$$.

(c) $$\binom{9}{2} = \tfrac{9 \cdot 8}{2} = 36$$.

(d) Choosing 7 to take is choosing 2 to leave: $$\binom{9}{7} = \binom{9}{2} = 36$$.

(e) $$\binom{30}{3} = \tfrac{30 \cdot 29 \cdot 28}{3 \cdot 2 \cdot 1}$$. The 6 goes into 30 five times: $$5 \cdot 29 \cdot 28 = 4060$$.

(f) Six letters, with two F and two E: $$\tfrac{6!}{2!\,2!} = \tfrac{720}{4} = 180$$.

**Check.** (b) is $$6!$$ by chance, since $$10 \cdot 9 \cdot 8 = 720$$. (e) is a whole number, as a count must be.

**Answer:** (a) 5,040. (b) 720. (c) 36. (d) 36. (e) 4,060. (f) 180.

</details>

**2.** For each count, say whether order matters and whether a thing may be used again. Then count.

(a) The PINs of 6 digits for a banking app. (b) A club of 15 members elects a chair, a treasurer and a secretary, three different people. (c) The same club sends 3 of its members to a meeting. (d) A baker fills a box with 6 rolls and has 4 kinds of roll. (e) Seven different books are put on a shelf. (f) Each of the 15 club members shakes hands with each other member once.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Order matters, and a digit may repeat: $$10^6 = 1{,}000{,}000$$.

(b) Order matters, because the three posts differ. Nobody holds two posts: $$15 \cdot 14 \cdot 13 = 2730$$.

(c) Order does not matter, no repeats: $$\binom{15}{3} = \tfrac{15 \cdot 14 \cdot 13}{6} = 455$$.

(d) Order does not matter, and a kind may repeat. Stars and bars with k = 6 rolls and n = 4 kinds: $$\binom{4 + 6 - 1}{6} = \binom{9}{6} = \binom{9}{3} = 84$$.

(e) Order matters, no repeats, and all seven are used: $$7! = 5040$$.

(f) A handshake is a pair, and order does not matter: $$\binom{15}{2} = \tfrac{15 \cdot 14}{2} = 105$$.

**Check.** (b) and (c) choose the same three people, once with posts and once without. The three posts can be shared out among three people in $$3! = 6$$ ways, and $$455 \cdot 6 = 2730$$.

**Answer:** (a) 1,000,000. (b) 2,730. (c) 455. (d) 84. (e) 5,040. (f) 105.

</details>

**3.** Two codes that nature and people settled on.

(a) The genetic code is written with four letters, the bases A, C, G and U. A word of the code has three letters. How many words are there? (b) The words have to name 20 amino acids and a sign for "stop". Why would words of two letters not have been enough? (c) A Braille cell has 6 positions, and each holds a raised dot or none. How many different cells are there, and how many have at least one dot? (d) A warehouse wants to label 1,000 kinds of goods with words made of the letters A to Z, all of the same length. How long must the words be?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Three stages with 4 choices each: $$4^3 = 64$$ words.

(b) Words of two letters number $$4^2 = 16$$. That is fewer than the 21 things to be named. Three letters are the shortest length that is enough: $$16 < 21 \le 64$$. With 64 words for 21 meanings, most amino acids have several words.

(c) Six positions with 2 choices each: $$2^6 = 64$$ cells. One of them has no dot at all, so $$64 - 1 = 63$$ have at least one.

(d) Words of length k number $$26^k$$. Since $$26^2 = 676 < 1000$$ and $$26^3 = 17{,}576 \ge 1000$$, the words need 3 letters.

**Check.** (d) with a logarithm (lesson 4.3): $$k \ge \log_{26} 1000 = \tfrac{\ln 1000}{\ln 26} \approx 2.12$$, so k = 3.

**Answer:** (a) 64. (b) Two letters give only 16 words for 21 meanings. (c) 64 cells, 63 with a dot. (d) 3 letters.

</details>

**4.** Find the mistake. "How many numbers from 1000 to 9999 have four different digits? There are 10 choices for the first digit, 9 for the second, 8 for the third and 7 for the fourth. So there are $$10 \cdot 9 \cdot 8 \cdot 7 = 5040$$ such numbers."

<details class="check" markdown="1">
<summary>Solution</summary>

A number from 1000 to 9999 cannot begin with 0. The first digit has 9 choices, and not 10.

Then the second digit has 9 choices again: any digit but the first, and 0 is now allowed. The third has 8 and the fourth has 7.

$$9 \cdot 9 \cdot 8 \cdot 7 = 4536$$

The 5,040 is the number of door codes with four different digits. A door code may begin with 0, and a number may not.

*How to notice:* start with the place that has a restriction. Then test a small case: numbers from 10 to 99 with two different digits. The wrong method gives $$10 \cdot 9 = 90$$, but there are only 90 numbers from 10 to 99 in all, and 11, 22 and the like do not qualify.

**Check.** By the opposite: of the 5,040 codes, those that begin with 0 number $$9 \cdot 8 \cdot 7 = 504$$, and $$5040 - 504 = 4536$$. And the small case: $$9 \cdot 9 = 81$$, which is 90 minus the nine numbers 11, 22, up to 99.

**Answer:** The first digit cannot be 0. There are 4,536 such numbers, not 5,040.

</details>

### In the wild

**5.** Back to the worn keypads of the opening. A code is four presses.

(a) At a third door exactly two keys are worn, 3 and 8. How many codes use both of these keys and no other? (b) And with a single worn key? (c) Put the results for one, two, three and four worn keys side by side. Which kind of code leaves a stranger the most to try? (d) Check the four numbers against the total of 10,000 codes.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each of the four presses is a 3 or an 8: $$2^4 = 16$$ codes. Two of them are not allowed, 3-3-3-3 and 8-8-8-8, because they leave one of the worn keys unused. All, minus those: $$16 - 2 = 14$$.

A second route, by cases. One key three times and the other once: 2 choices for the single key and 4 places for it, 8 codes. Both keys twice: choose the 2 places of the 3s, $$\binom{4}{2} = 6$$ codes. And $$8 + 6 = 14$$.

(b) One code. The same key four times.

(c)

| Worn keys | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Codes that fit | 1 | 14 | 36 | 24 |

A code with three different digits, one of them twice, leaves the most: 36.

(d) Sort all 10,000 codes by the number of different digits they use. For each number, choose which keys are used, and multiply by the codes that fit those keys.

$$\begin{aligned} &\binom{10}{1} \cdot 1 + \binom{10}{2} \cdot 14 + \binom{10}{3} \cdot 36 + \binom{10}{4} \cdot 24 \\[4pt] &\qquad = 10 + 630 + 4320 + 5040 = 10{,}000 \end{aligned}$$

**Check.** Part (d) is the check. Every code uses 1, 2, 3 or 4 different digits, so the four cases must add up to $$10^4$$, and they do.

**Answer:** (a) 14. (b) 1. (c) Three different digits, with 36 codes. (d) The four cases add up to 10,000. Even so, a worn keypad turns five and a half hours of trying into 72 seconds at most. The cure is to change the code before the wear shows.

</details>

**6.** A firm has 12 offices. It wants a direct data line between every two of them.

(a) How many lines are needed? (b) A 13th office opens. How many lines does it add? (c) The budget allows 1,000 lines at most. How many offices can be linked in this way? (d) The cheaper plan links every office to one central office only. How many lines is that for 12 offices, and what is given up?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A line is a pair of offices: $$\binom{12}{2} = \tfrac{12 \cdot 11}{2} = 66$$.

(b) The new office needs one line to each of the 12 others: 12 lines, 78 in all.

(c) Find the largest n with $$\tfrac{n(n-1)}{2} \le 1000$$, that is $$n(n-1) \le 2000$$. Since $$45 \cdot 44 = 1980$$ and $$46 \cdot 45 = 2070$$, the answer is 45 offices, with 990 lines.

(d) One line for each office except the central one: 11 lines. Given up: every message between two other offices passes through the centre, and when the centre fails, nothing is linked to anything.

**Check.** (b) $$\binom{13}{2} = \tfrac{13 \cdot 12}{2} = 78 = 66 + 12$$. The number of pairs grows like $$\tfrac{n^2}{2}$$: twice the offices need about four times the lines.

**Answer:** (a) 66. (b) 12 more. (c) 45 offices. (d) 11 lines, at the price of a single point of failure.

</details>

**7.** A van has to visit 10 addresses, each once. The planner's program finds the shortest tour by trying every order of the addresses, at a million orders a second.

(a) How many orders are there, and how long does the program need? (b) How long does it need for 15 addresses, and for 20? (c) The firm buys a computer that is 1,000 times as fast. The program is allowed 15 days. How many addresses can it handle now? (d) A colleague points out that a tour and the same tour driven backwards are equally long, so only half of the orders need to be tried. How much does that help?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$10! = 3{,}628{,}800$$ orders. At a million a second that is 3.6 seconds.

(b) $$15! \approx 1.31 \times 10^{12}$$ orders take $$1.31 \times 10^{6}$$ seconds, which is about 15 days. $$20! \approx 2.43 \times 10^{18}$$ orders take $$2.43 \times 10^{12}$$ seconds. A year has about $$3.16 \times 10^7$$ seconds, so that is about 77,000 years.

(c) Fifteen days are $$15 \cdot 86{,}400 \approx 1.3 \times 10^6$$ seconds. At $$10^9$$ orders a second the new computer tries about $$1.3 \times 10^{15}$$ orders in that time. Compare with the factorials: $$16! \approx 2.09 \times 10^{13}$$, $$17! \approx 3.56 \times 10^{14}$$ and $$18! \approx 6.40 \times 10^{15}$$. So 17 addresses can be done, and 18 cannot. A thousand times the speed buys two more addresses.

(d) It halves the work. Going from 17 to 18 addresses multiplies the work by 18. So halving does not even pay for one more address.

**Check.** (c) by another route. The old computer needed about 15 days for 15 addresses. The step from 15 to 17 addresses multiplies the work by $$16 \cdot 17 = 272$$, which is less than the 1,000 that the new computer gains. The step to 18 multiplies it by $$272 \cdot 18 = 4896$$, which is more.

**Answer:** (a) 3,628,800 orders, 3.6 seconds. (b) About 15 days, and about 77,000 years. (c) 17 addresses. (d) Hardly at all. Trying every order is hopeless beyond a handful of addresses, however fast the computer, and real planning programs do not work that way.

</details>

**8.** A program has 12 switches for optional features. Each switch is on or off. One test run takes 2 minutes and tests one setting of all the switches.

(a) How many settings are there, and how long does it take to test them all? (b) How many settings have exactly three switches on? (c) The team decides to test only the settings with at most three switches on. How many runs is that, and how long do they take? (d) The next version has 30 switches. Answer (a) again. How many settings have at most two switches on?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2^{12} = 4096$$ settings. At 2 minutes each that is 8,192 minutes, about 5.7 days.

(b) Choose the three switches that are on: $$\binom{12}{3} = \tfrac{12 \cdot 11 \cdot 10}{6} = 220$$.

(c) None, one, two or three switches on:

$$\begin{aligned} &\binom{12}{0} + \binom{12}{1} + \binom{12}{2} + \binom{12}{3} \\[4pt] &\quad = 1 + 12 + 66 + 220 = 299 \end{aligned}$$

That is 598 minutes, about 10 hours.

(d) $$2^{30} = 1{,}073{,}741{,}824$$ settings. At 2 minutes each that is about 4,080 years. With at most two switches on: $$1 + 30 + \binom{30}{2} = 1 + 30 + 435 = 466$$ settings, which take 932 minutes, about 15.5 hours.

**Check.** (a) and (d) with lesson 4.1: $$2^{10} = 1024 \approx 10^3$$, so $$2^{30} \approx 10^9$$, and $$2 \times 10^9$$ minutes at about 526,000 minutes a year is about 4,000 years.

**Answer:** (a) 4,096 settings, 5.7 days. (b) 220. (c) 299 runs, about 10 hours. (d) About $$1.07 \times 10^9$$ settings and 4,080 years. At most two switches on: 466. Every new switch doubles the full test, and it adds only a few dozen runs to the test of small settings. That is why test plans cover the small settings and give up on the full list.

</details>

**9.** Six people are to be split into two teams of three for a quiz.

(a) In how many ways can that be done? Say what you would have to know to answer. (b) Give the number for each reading of the question. (c) The six people are split into three pairs instead. Answer (a) and (b) again.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) It cannot be decided as it stands. The question does not say whether the two teams can be told apart. If they have names or different tasks, such as "team Red" and "team Blue", then swapping the two teams gives a different split. If they are just two teams, it gives the same split.

(b) Teams with names: choose the three for team Red, and the rest are team Blue. $$\binom{6}{3} = 20$$.

Teams without names: each split was counted twice, once for each way to call one of the teams "Red". $$\tfrac{20}{2} = 10$$.

(c) Pairs with names, such as tables 1, 2 and 3: choose the pair for table 1, then the pair for table 2. $$\binom{6}{2} \cdot \binom{4}{2} = 15 \cdot 6 = 90$$.

Pairs without names: the three pairs can be given to the three tables in $$3! = 6$$ ways, so each split was counted 6 times. $$\tfrac{90}{6} = 15$$.

**Check.** A small case that can be listed: four people A, B, C, D in two pairs without names. The method gives $$\binom{4}{2} \div 2 = 3$$, and the list is AB with CD, AC with BD, AD with BC.

**Answer:** (a) It depends on whether the teams have names. (b) 20 with names, 10 without. (c) 90 with names, 15 without. "Does the order matter?" has to be asked of the groups too, and not only of the people.

</details>

**10.** A sensor sends each reading as a word of 7 bits. Noise on the line can flip bits: a 0 arrives as a 1, or a 1 as a 0.

(a) How many different words of 7 bits are there? (b) A word was sent. How many words differ from it in exactly one place? In exactly two places? (c) How many words differ from it in at most two places, the word itself included? (d) List the number of words that differ from it in exactly k places, for k = 0 to 7. Why must these numbers add up to the answer of (a)? (e) How many words differ from it in an even number of places?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2^7 = 128$$.

(b) A word that differs in exactly one place is fixed by the place: 7 words. For two places choose the pair of places: $$\binom{7}{2} = 21$$ words.

(c) $$1 + 7 + 21 = 29$$.

(d) Choose the k places that differ: $$\binom{7}{k}$$.

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Words | 1 | 7 | 21 | 35 | 35 | 21 | 7 | 1 |

Every word of 7 bits differs from the sent word in some number of places from 0 to 7, and in only one such number. So the eight cases hold every word exactly once, and their sum is 128. This is the equation of Step 8 with n = 7.

(e) $$1 + 21 + 35 + 7 = 64$$, exactly half of all words.

**Check.** $$1 + 7 + 21 + 35 + 35 + 21 + 7 + 1 = 128$$. The row reads the same from both ends, because $$\binom{7}{k} = \binom{7}{7-k}$$.

**Answer:** (a) 128. (b) 7 and 21. (c) 29. (d) 1, 7, 21, 35, 35, 21, 7, 1. (e) 64. The paper lab of this stage builds a code on counts like these: if the words in use are far enough apart, a flipped bit can be found and put right.

</details>

### Stretch

**11.** A firm has bought 10 servers of the same model and shares them out among its 4 data centres.

(a) In how many ways can that be done, if only the number of servers in each data centre counts? (b) In how many of these ways does every data centre get at least one server? (c) And at least two? List these ways to check. (d) Now the servers are told apart, each by its serial number. In how many ways can they be shared out, with no condition?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Stars and bars: 10 stars for the servers and 3 bars between the 4 data centres. Choose the places of the bars among 13 places.

$$\binom{13}{3} = \frac{13 \cdot 12 \cdot 11}{6} = 286$$

(b) Give every data centre one server first. That uses 4, and the other 6 are shared out freely: 6 stars and 3 bars.

$$\binom{9}{3} = \frac{9 \cdot 8 \cdot 7}{6} = 84$$

Is that not the mistake of Example 3, first satisfy the condition and then fill up freely? No, because the servers are alike. Handing one to each data centre can be done in one way only, and afterwards nobody can say which server of a centre was the first one. So every allowed sharing is made exactly once: take one server away from each centre, and you are back at the one sharing of the other 6 that it came from. If the servers were told apart, as in (d), the same plan would count a sharing again for every way to name the "first" servers.

(c) Give every data centre two first. That uses 8, and 2 are left: 2 stars and 3 bars, $$\binom{5}{3} = 10$$.

The list: both spare servers go to the same data centre, 4 ways. Or they go to two different ones, $$\binom{4}{2} = 6$$ ways. And $$4 + 6 = 10$$.

(d) Now make the sharing in 10 stages, one for each server. Each server has 4 choices: $$4^{10} = 1{,}048{,}576$$.

**Check.** A small case for (a): 2 servers and 2 data centres. Stars and bars gives $$\binom{3}{1} = 3$$, and the list is 2 and 0, 1 and 1, 0 and 2.

**Answer:** (a) 286. (b) 84. (c) 10. (d) 1,048,576. Whether the things are alike or told apart changes the count from 286 to more than a million. Ask that question before any other.

</details>

**12.** The courier of Step 8 goes from S to G, 6 blocks east and 4 blocks north, by a shortest route. The crossing C lies 3 blocks east and 2 blocks north of S.

(a) How many shortest routes pass through C? (b) Roadworks close the crossing C. How many shortest routes are left? (c) What share of all shortest routes passes through C? (d) How many shortest routes are there in a grid of a blocks east and b blocks north?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Make such a route in two stages. From S to C: 3 east and 2 north, a word of 5 letters with 2 N, so $$\binom{5}{2} = 10$$ routes. From C to G: 3 more east and 2 more north, again $$\binom{5}{2} = 10$$ routes. Every route through C is made in exactly one way, so there are $$10 \cdot 10 = 100$$.

(b) All, minus those through C: $$210 - 100 = 110$$.

(c) $$\tfrac{100}{210} \approx 0.476$$, a little less than half.

(d) A route is a word of $$a + b$$ letters with b letters N: $$\binom{a+b}{b}$$, which is the same number as $$\binom{a+b}{a}$$.

**Check.** A small case: a grid of 2 blocks east and 2 north, with C in the middle. All routes: $$\binom{4}{2} = 6$$. Through the middle: $$\binom{2}{1} \cdot \binom{2}{1} = 4$$. The other two are the routes along the edges, east-east-north-north and north-north-east-east, and they do miss the middle.

**Answer:** (a) 100. (b) 110. (c) About 48%. (d) $$\binom{a+b}{a}$$.

</details>

**13.** Two equations about $$\binom{n}{k}$$, each to be shown by counting one collection in two ways.

(a) A club has n members, and one of them is the founder. Count the committees of k members in two ways, all at once and sorted by whether the founder is on the committee, and so show that

$$\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$$

(b) Check the equation for n = 7 and k = 3, and then prove it with factorials. (c) Count the committees of k members that have one of their members as chair in two ways, and so show that $$k \binom{n}{k} = n \binom{n-1}{k-1}$$. Check it for n = 7 and k = 3.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) All committees of k out of n: $$\binom{n}{k}$$.

Now sort them. A committee with the founder needs $$k - 1$$ more members from the other $$n - 1$$ people: $$\binom{n-1}{k-1}$$ committees. A committee without the founder takes all k members from the other $$n - 1$$ people: $$\binom{n-1}{k}$$ committees. Every committee is of exactly one of the two kinds. By the sum rule the two numbers add up to all committees.

(b) $$\binom{7}{3} = 35$$, and $$\binom{6}{2} + \binom{6}{3} = 15 + 20 = 35$$.

With factorials, bring both fractions to the bottom $$k!\,(n-k)!$$. The first needs a factor k on top and bottom, and the second a factor $$n - k$$.

$$\begin{aligned} &\frac{(n-1)!}{(k-1)!\,(n-k)!} + \frac{(n-1)!}{k!\,(n-k-1)!} \\[4pt] &\quad = \frac{(n-1)!\,\bigl(k + (n-k)\bigr)}{k!\,(n-k)!} \\[4pt] &\quad = \frac{n!}{k!\,(n-k)!} \end{aligned}$$

(c) First the committee, then its chair: $$\binom{n}{k}$$ committees, and k choices of chair in each. First the chair, then the rest of the committee: n choices of chair, and $$\binom{n-1}{k-1}$$ ways to add $$k - 1$$ members from the others. Both count the same collection.

For n = 7 and k = 3: $$3 \cdot 35 = 105$$ and $$7 \cdot 15 = 105$$.

**Check.** The story in (a) needs k to be at least 1 and at most $$n - 1$$. At the edges the equation still holds if a choice of more things than there are counts as 0 ways.

**Answer:** Both equations hold, and each has a proof without any algebra. The first one says that every $$\binom{n}{k}$$ is the sum of two numbers from the row before. Lesson 5.8 builds a whole triangle of numbers on that.

</details>

## In a paper

Claude E. Shannon, "Programming a Computer for Playing Chess", Philosophical Magazine, series 7, volume 41, 1950, pages 256 to 275.

No computer had played a game of chess when this paper was written. Shannon asks how one could be made to, and he begins by counting. First he looks at a machine that plays perfectly by following every possible game to its end:

> In typical chess positions there will be of the order of 30 legal moves. […] Thus a move for White and then one for Black gives about $$10^3$$ possibilities. A typical game lasts about 40 moves to resignation of one party. […] However, even at this figure there will be $$10^{120}$$ variations to be calculated from the initial position. A machine operating at the rate of one variation per micro-second would require over $$10^{90}$$ years to calculate the first move!

Then he looks at a machine that keeps a list of every position with the right move beside it:

> The number of possible positions, of the general order of $$64!/32!\,(8!)^2(2!)^6$$, or roughly $$10^{43}$$, naturally makes such a design unfeasible.

**Read it with this lesson.**

- "A move" in chess talk is a move by White together with Black's reply. A "variation" is one whole line of play, a run through the stages of the game.
- "Of the order of", "about", "roughly", "of the general order of": the paper counts to the nearest power of ten and says so. Its argument needs no more.
- In $$64!/32!\,(8!)^2(2!)^6$$ everything after the stroke is the bottom of the fraction.
- The two counts close two roads. What is left is a machine that looks a few moves ahead and then judges the position, and the rest of the paper designs one. Chess programs have been built that way ever since.

{% include figure.html name="cnt-chess" caption="The squares of the board as a row of 64 places, sorted by what stands on them. Like things can be swapped without changing the position." %}

<details class="check" markdown="1">
<summary>Work it: (a) Where does the "about 10 to the power 3" come from? (b) Rebuild the number of variations. (c) Work out the time yourself, and compare it with the paper's. (d) Explain the formula for the positions with Step 7. (e) Find its size, with these logarithms to base 10: 89.10 for 64!, 35.42 for 32!, 4.61 for 8! and 0.30 for 2. (f) What does the formula leave out, and what does it count that cannot happen? Does the conclusion depend on it? (g) Elsewhere the paper stores a position as 64 numbers, one for each square, and says that 256 bits are enough. Check that. Then open.</summary>

(a) The product rule: about 30 moves for White, and then about 30 replies for Black. $$30 \cdot 30 = 900$$, which is about $$10^3$$.

(b) A game of 40 moves is 40 stages, each with about $$10^3$$ choices. By the product rule and the laws of powers, $$(10^3)^{40} = 10^{120}$$.

(c) A microsecond is $$10^{-6}$$ seconds, so the machine needs $$10^{120} \cdot 10^{-6} = 10^{114}$$ seconds. A year has about $$3.16 \times 10^7$$ seconds.

$$\frac{10^{114}}{3.16 \times 10^{7}} \approx 3 \times 10^{106} \text{ years}$$

The paper says "over $$10^{90}$$ years". That is true, and far on the safe side: the figure worked out here is more than $$10^{16}$$ times as large. Nothing depends on the difference. The universe is about $$1.4 \times 10^{10}$$ years old.

(d) Take the starting set of 32 pieces and put it on the 64 squares in any way. A position is then a row of 64 places, as in the picture: 32 are empty, 8 hold white pawns, 8 hold black pawns, and so on. That is a word of 64 letters in which many letters are alike, and Step 7 counts such words: $$64!$$ orders, divided by the number of ways to swap like things among themselves. The 32 empty squares give $$32!$$. The pawns give $$8!$$ for each colour. Rooks, knights and bishops come in pairs, two of each kind for each colour, which makes six pairs and the factor $$(2!)^6$$. The kings and queens are single and give no factor. The count of places agrees: $$32 + 8 + 8 + 12 + 4 = 64$$.

(e) A logarithm turns the fraction into a sum (lesson 4.4).

$$89.10 - 35.42 - 2 \cdot 4.61 - 6 \cdot 0.30 = 42.66$$

So the number is $$10^{42.66} \approx 4.6 \times 10^{42}$$. "Roughly $$10^{43}$$" is a fair name for it.

(f) Left out: every position with fewer than 32 pieces on the board, which means every position after a capture, and positions in which a pawn has been turned into another piece. Counted although it cannot happen: pawns on the first or last row, two kings side by side, two bishops of one colour on squares of the same colour, and much more. The words "of the general order of" cover both.

The conclusion does not depend on it. A computer study by John Tromp from 2021 estimates the number of positions that a game can really reach at about $$4.8 \times 10^{44}$$. That is about a hundred times the value of the paper's formula. A list of $$10^{43}$$ entries is out of reach, and so is a list a hundred times as long.

(g) A square is empty, or it holds one of 6 kinds of white piece or one of 6 kinds of black piece. That makes 13 states. Three bits tell only $$2^3 = 8$$ states apart, and four bits tell $$2^4 = 16$$ apart, so a square needs 4 bits, and 64 squares need $$64 \cdot 4 = 256$$ bits. The paper adds that this is "not the most efficient encoding". All rows of 64 such numbers together are $$13^{64}$$ in number, and $$\log_2 13^{64} = 64 \cdot \log_2 13 \approx 236.8$$. So 237 bits would do, if the 64 numbers were packed into one large number.

**Check.** Later the paper uses the same product for a machine that looks three moves ahead: $$(10^3)^3 = 10^9$$ positions. At a microsecond each that is 1,000 seconds, which is 16 minutes and 40 seconds. The paper says "more than 16 minutes".

**Answer:** (a) $$30 \cdot 30$$. (b) $$(10^3)^{40}$$. (c) About $$3 \times 10^{106}$$ years, so "over $$10^{90}$$" holds with room to spare. (d) Orders of 64 things, many of them alike. (e) About $$4.6 \times 10^{42}$$. (f) It leaves out positions after captures and counts positions that cannot arise, and the conclusion stands either way. (g) 13 states need 4 bits, and $$64 \cdot 4 = 256$$.

</details>

## In code

Optional. Nothing later depends on it.

A computer can do what this lesson avoids: list the things and count them. For small numbers that is a check on every formula. The program lists the four kinds of choice of Step 6 and the codes that fit a set of worn keys.

```python
from itertools import combinations, combinations_with_replacement
from itertools import permutations, product
from math import comb, factorial


def four_cases(n, k):
    """Count the four kinds of choice by listing them."""
    things = range(n)
    return (
        len(list(product(things, repeat=k))),
        len(list(permutations(things, k))),
        len(list(combinations(things, k))),
        len(list(combinations_with_replacement(things, k))),
    )


def by_formula(n, k):
    """The same four numbers by the formulas of Step 6."""
    return (
        n**k,
        factorial(n) // factorial(n - k),
        comb(n, k),
        comb(n + k - 1, k),
    )


def codes_using(keys, presses=4):
    """The codes that use every one of the keys and no other key."""
    return [c for c in product(keys, repeat=presses) if set(c) == set(keys)]


if __name__ == "__main__":
    print(four_cases(5, 3), by_formula(5, 3))
    print(len(codes_using("2579")), len(codes_using("257")))
    print(["".join(c) for c in codes_using("257")[:5]])
```

```text
(125, 60, 10, 35) (125, 60, 10, 35)
24 36
['2257', '2275', '2527', '2557', '2572']
```

**Task.** Confirm problem 5 by listing. For 1, 2, 3 and 4 worn keys, print the number of codes that fit, and the number of all codes with that many different digits. Then print the total.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
total = 0
for worn in range(1, 5):
    fit = len(codes_using("0123456789"[:worn]))
    total += comb(10, worn) * fit
    print(worn, fit, comb(10, worn) * fit)
print(total)
```

```text
1 1 10
2 14 630
3 36 4320
4 24 5040
10000
```

The codes that fit do not depend on which keys are worn, only on how many. So one set of keys of each size is enough, and $$\binom{10}{\text{worn}}$$ counts the sets.

</details>
