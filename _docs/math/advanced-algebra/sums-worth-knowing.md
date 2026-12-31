---
title: "Sums Worth Knowing"
description: "How a formula for a sum is found, and the handful of sums that come back again and again. You learn the one idea behind all of them, a sum of steps collapses to last minus first, and use it to derive the sums of k and of k squared, to collapse fractions, to see the geometric sum in a new light, to judge the size of a sum at a glance, and to check any formula that somebody claims."
level: Intermediate
time: 120 min
math: true
prereqs:
  - /math/advanced-algebra/arithmetic-and-geometric-sequences/
next:
  - /math/advanced-algebra/infinite-geometric-series/
---

## The problem

A greengrocer stacks oranges in a pyramid with a square base. The top layer is one orange. It rests on a layer of 2 by 2 oranges, that one on a layer of 3 by 3, and so on down.

A crate with 1,000 oranges has arrived. How many layers can the pyramid have, and how many oranges are left over? And for the town festival the pyramid is to have 30 layers. How many oranges must be ordered?

The layers hold 1, 4, 9, 16, 25, … oranges. You know two ways to add a long list, and both fail here.

"Pair the ends" (lesson 5.2) needs pairs that are all equal. With ten layers the pairs are 1 + 100 = 101, then 4 + 81 = 85, then 9 + 64 = 73. They are not equal, because the list does not go up by a fixed step. The steps are 3, 5, 7, 9.

"Multiply and subtract" needs a fixed ratio. The ratios are 4, then 2.25, then 1.78.

You could add the squares one by one until the total passes 1,000. For 30 layers that is tedious, for 3,000 it is hopeless, and it tells you nothing about how the total grows with the number of layers. The formulas of lesson 5.2 did all that. But somebody had to find those formulas first, and for this list nobody has given you one.

**How do you find a formula for a sum when no trick for it is known?**

## Building the idea

### Step 1: A sum of steps collapses

On a holiday you write down the reading of the car's distance counter every evening.

| Evening | Reading in km | Driven that day |
| --- | --- | --- |
| Sunday, before the trip | 23,412 | |
| Monday | 23,530 | 118 |
| Tuesday, a day of rest | 23,530 | 0 |
| Wednesday | 23,795 | 265 |
| Thursday | 23,871 | 76 |
| Friday | 24,103 | 232 |

How far did you drive altogether? You can add the third column: 118 + 0 + 265 + 76 + 232 = 691 km. Nobody does that. Everybody subtracts the first reading from the last: 24,103 − 23,412 = 691 km.

{% include figure.html name="sums-telescope" caption="Each day's distance is the step between two readings. The steps add up to the distance between the first reading and the last, whatever happened in between." %}

It is worth seeing why the two agree. Call the readings $$b_0, b_1, \dots, b_5$$. Each day's distance is a difference of two neighbours, and the total is

$$\begin{aligned} &(b_1 - b_0) + (b_2 - b_1) + (b_3 - b_2) \\[4pt] &\quad {} + (b_4 - b_3) + (b_5 - b_4) \end{aligned}$$

Every reading between the ends appears twice, once with a plus and once with a minus. Monday's reading is added in the first bracket and taken away in the second. Only the two ends have no partner.

$$\sum_{k=1}^{n} \left(b_k - b_{k-1}\right) = b_n - b_0$$

In words: **a sum of steps is the last value minus the first.** Such a sum is called a **telescoping sum**, because it collapses like a pocket telescope that is pushed together.

Now read the rule from right to left. It says something that is much more useful:

<div class="callout callout-tip" markdown="1">
**The method of this lesson.** To add up a list $$a_1, a_2, \dots, a_n$$, look for a counter: a sequence b whose steps are the list, $$b_k - b_{k-1} = a_k$$. Then the sum is $$b_n - b_0$$, and no adding is needed.
</div>

### Step 2: Turn it round. Start from a counter

How do you find a counter for a given list? There is no rule that produces one. So do it the other way round: take a counter that you know, work out its steps, and see which list you have just learnt to add.

Take the squares, $$b_k = k^2$$. The step from one square to the next is

$$(k+1)^2 - k^2 = k^2 + 2k + 1 - k^2 = 2k + 1$$

{% include figure.html name="sums-border" caption="Going from one square to the next adds a border: two strips of k and one corner." %}

The steps of the squares are 1, 3, 5, 7, …: the odd numbers. So a sum of odd numbers collapses to a difference of two squares. For the first n odd numbers, k runs from 0 to n − 1:

$$\sum_{k=0}^{n-1} (2k+1) = n^2 - 0^2 = n^2$$

Lesson 5.2 found this by pairing the ends. Here it needed no pairing and no idea at all. You started from the answer and looked at what it was the answer to.

It does not matter whether you write a step as $$b_k - b_{k-1}$$ or as $$b_{k+1} - b_k$$. What matters is the pattern: every value between the ends appears once with a plus and once with a minus. If you are not sure which terms are left, write out the first two brackets and the last two and look.

### Step 3: The sum of k, from the squares

The same line gives more. Read it as a statement about every k and add it up for k from 1 to n.

$$(k+1)^2 - k^2 = 2k + 1$$

On the left the sum collapses: $$(2^2 - 1^2) + (3^2 - 2^2) + \dots + ((n+1)^2 - n^2) = (n+1)^2 - 1$$.

On the right, the rules of lesson 5.1 split the sum: two times the sum of k, plus n ones.

$$(n+1)^2 - 1 = 2\sum_{k=1}^{n} k + n$$

The sum that you want appears once in this equation, and everything else is known. Solve for it.

$$\begin{aligned} &2\sum_{k=1}^{n} k = n^2 + 2n + 1 - 1 - n = n^2 + n \\[4pt] &\text{so}\quad \sum_{k=1}^{n} k = \frac{n(n+1)}{2} \end{aligned}$$

It is the formula of lesson 5.2, found by a second road. Test the equation with n = 10: the left side is $$11^2 - 1 = 120$$, and the right side is $$2 \cdot 55 + 10 = 120$$.

Look at what happened. The steps of the squares are one power lower than the squares. So adding up the steps of the squares gave an equation for the sum of the first powers. To get at the sum of the squares, go **one power higher**.

### Step 4: The sum of the squares, from the cubes

Multiply out $$(k+1)^3 = (k+1)(k^2 + 2k + 1)$$ as in lesson 1.3, and take away $$k^3$$.

$$(k+1)^3 - k^3 = 3k^2 + 3k + 1$$

Add this up for k from 1 to n. The left side collapses to $$(n+1)^3 - 1$$. On the right there are three sums: three times the sum of the squares, which is wanted, three times the sum of k, which Step 3 gave, and n ones. Write Q for the sum of the squares.

$$(n+1)^3 - 1 = 3Q + \frac{3n(n+1)}{2} + n$$

Solve for Q. Move the known parts to the left. It helps to see that $$(n+1)^3 - 1 - n$$ is $$(n+1)^3 - (n+1)$$, so that every part has the factor $$n+1$$.

$$\begin{aligned} 3Q &= (n+1)\left[(n+1)^2 - 1 - \frac{3n}{2}\right] \\[4pt] &= (n+1)\left[n^2 + \frac{n}{2}\right] \\[4pt] &= \frac{n(n+1)(2n+1)}{2} \end{aligned}$$

$$\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}$$

Never trust a formula that you have just derived before you have tested it on cases that you can add in your head.

{% include figure.html name="sums-pyramid" caption="The first four layers and the running totals 1, 5, 14, 30. A formula for the pyramid must give these four numbers." %}

For n = 1 the formula gives $$\tfrac{1 \cdot 2 \cdot 3}{6} = 1$$. For n = 2 it gives $$\tfrac{2 \cdot 3 \cdot 5}{6} = 5$$, for n = 3 it gives $$\tfrac{3 \cdot 4 \cdot 7}{6} = 14$$, and for n = 4 it gives $$\tfrac{4 \cdot 5 \cdot 9}{6} = 30$$.

Now the greengrocer. The festival pyramid with 30 layers needs

$$\frac{30 \cdot 31 \cdot 61}{6} = 9{,}455 \text{ oranges}$$

For the crate you need the largest n with $$\tfrac{n(n+1)(2n+1)}{6} \le 1{,}000$$. Do not try to solve that for n exactly. Guess and test: n = 12 gives 650, n = 13 gives $$\tfrac{13 \cdot 14 \cdot 27}{6} = 819$$, and n = 14 gives $$\tfrac{14 \cdot 15 \cdot 29}{6} = 1{,}015$$. Fourteen layers need 15 oranges more than the crate holds. So the pyramid has 13 layers, and 181 oranges are left over. Step 5 shows how to make the first guess a good one.

The road does not end here. The step of the fourth powers gives the sum of the cubes, the fifth powers give the fourth, and each time all the lower sums are already known. The sum of the cubes turns out to have a surprising form, which you will check in problem 5:

$$\sum_{k=1}^{n} k^3 = \left(\frac{n(n+1)}{2}\right)^2$$

### Step 5: How big is it? The leading term

Often you do not need a sum to the last digit. You need to know how big it is and how it grows. Multiply the two formulas out.

$$\sum_{k=1}^{n} k = \frac{n^2}{2} + \frac{n}{2} \qquad\qquad \sum_{k=1}^{n} k^2 = \frac{n^3}{3} + \frac{n^2}{2} + \frac{n}{6}$$

For a large n the first part outweighs the others. Take n = 1,000 in the sum of the squares. The three parts are 333,333,333 and 500,000 and 167. The first part alone is off by 0.15%. It is called the **leading term**.

$$\begin{aligned} &\sum_{k=1}^{n} k \approx \frac{n^2}{2} \\[4pt] &\sum_{k=1}^{n} k^2 \approx \frac{n^3}{3} \\[4pt] &\sum_{k=1}^{n} k^3 \approx \frac{n^4}{4} \end{aligned}$$

Adding up raises the power by one and divides by the new power. For any whole power p:

$$\sum_{k=1}^{n} k^p \approx \frac{n^{p+1}}{p+1}$$

{% include figure.html name="sums-leading" caption="The sum of the squares up to 8 as the area of eight bars of width 1. The area under the curve is the leading term. The corners that stick out above the curve are the rest." %}

The figure shows where the leading term comes from and what it leaves out. Each bar has the width 1 and the height $$k^2$$, so the sum is the area of the bars. The curve $$y = x^2$$ passes through the top right corner of every bar. The area under it from 0 to n is $$\tfrac{n^3}{3}$$. Stage 10 shows why, and the paper at the end of this lesson found it 2,200 years ago. What the bars have more than the curve is a row of corners. Each corner is nearly a triangle of width 1, as high as the step from one bar to the next. By Step 1 these steps add up to the height of the last bar, $$n^2$$. A triangle is half of its box, so all the corners together are about $$\tfrac{n^2}{2}$$, and that is the second term of the formula.

Three uses.

**A first guess.** For the crate, $$\tfrac{n^3}{3} = 1{,}000$$ gives $$n = \sqrt[3]{3{,}000} \approx 14.4$$. The true sum is a little larger than its leading term, so the true n is a little smaller: test 14 and 13.

**Scaling.** If n doubles, the sum of k grows by a factor of about $$2^2 = 4$$, and the sum of the squares by about $$2^3 = 8$$. A pyramid with twice as many layers needs eight times the oranges. Exactly: 100 layers need 338,350 and 200 layers need 2,686,700, which is 7.94 times as many.

**Knowing when it is good enough.** In the sum of the squares the second term is to the first as $$\tfrac{n^2}{2}$$ is to $$\tfrac{n^3}{3}$$, which is $$\tfrac{3}{2n}$$. For n = 1,000 that is 0.15%. For n = 10 it is 15%, and the leading term is a rough guide and no more.

### Step 6: Fractions that telescope

Here is a sum of a different kind.

$$\frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \dots + \frac{1}{n(n+1)}$$

The terms are $$\tfrac12, \tfrac16, \tfrac1{12}, \tfrac1{20}$$, and the running totals are $$\tfrac12, \tfrac23, \tfrac34, \tfrac45$$. That looks like a rule. To prove it, find the counter.

Mark the numbers $$1, \tfrac12, \tfrac13, \tfrac14, \dots$$ on a ruler. The gap between two neighbours is

$$\frac{1}{k} - \frac{1}{k+1} = \frac{(k+1) - k}{k(k+1)} = \frac{1}{k(k+1)}$$

So the terms of the sum are the gaps between the marks. Adding the gaps from the mark 1 to the mark $$\tfrac{1}{n+1}$$ gives the distance between those two marks.

$$\begin{aligned} &\left(1 - \frac12\right) + \left(\frac12 - \frac13\right) + \dots \\[4pt] &\quad {} + \left(\frac1n - \frac{1}{n+1}\right) \\[4pt] &\quad = 1 - \frac{1}{n+1} = \frac{n}{n+1} \end{aligned}$$

With 99 terms the sum is $$\tfrac{99}{100}$$. With a million terms it is still short of 1, and it stays short for ever, because the marks never reach 0.

The move that made it work was to split one fraction into a difference of two simpler ones. Lesson 5.11 turns that into a method, partial fractions. Here the readings go down, so what is left is the first minus the last. Do not learn that as a second rule. Write out the brackets and look.

### Step 7: The geometric sum is a telescope too

What are the steps of the powers of 2? From $$2^k$$ to $$2^{k+1}$$ the step is $$2^{k+1} - 2^k = 2^k$$. Each power of 2 is its own step. So the powers of 2 add up to a difference of two of them.

$$1 + 2 + 4 + \dots + 2^{n-1} = 2^n - 2^0 = 2^n - 1$$

For any ratio r the step is $$r^{k+1} - r^k = (r-1)\,r^k$$: the term itself, times the fixed number $$r - 1$$. Add the steps for k from 0 to n − 1.

$$\begin{aligned} &(r-1)\sum_{k=0}^{n-1} r^k = r^n - 1 \\[4pt] &\text{so}\quad \sum_{k=0}^{n-1} r^k = \frac{r^n - 1}{r - 1} \quad (r \ne 1) \end{aligned}$$

That is the formula of lesson 5.2. "Multiply by r and subtract" was a telescope all along, seen from the side of the whole sum where this is seen term by term.

You now have a list of counters and their steps. Read from left to right, it is a table of differences. Read from right to left, it is a table of sums.

| Counter | Its step, from k to k + 1 |
| --- | --- |
| $$k$$ | $$1$$ |
| $$k^2$$ | $$2k + 1$$ |
| $$k^3$$ | $$3k^2 + 3k + 1$$ |
| $$r^k$$ | $$(r-1)\,r^k$$ |
| $$-\dfrac{1}{k}$$ | $$\dfrac{1}{k(k+1)}$$ |

### Step 8: A sum without a formula

Try the method on a list that looks simpler than all the others.

$$H_n = 1 + \frac12 + \frac13 + \dots + \frac1n$$

These are the **harmonic numbers**: $$H_1 = 1$$, $$H_2 = 1.5$$, $$H_3 \approx 1.833$$, $$H_4 \approx 2.083$$. No counter in the table has the step $$\tfrac1k$$, and none will turn up. There is no formula of the kind that this lesson has found so far. A fraction built from powers of n either settles on a value or grows at least as fast as n, and $$H_n$$ does neither, as you are about to see.

When a sum has no formula, the useful question changes from "what is it" to "between which bounds does it lie". Put the terms in groups that end at 2, 4, 8, 16, …

{% include figure.html name="sums-harmonic" caption="The terms of the harmonic sum in groups that double in length. Each group after the first adds more than one half." %}

$$H_8 = 1 + \frac12 + \underbrace{\frac13 + \frac14}_{\text{more than } 2 \cdot \frac14} + \underbrace{\frac15 + \frac16 + \frac17 + \frac18}_{\text{more than } 4 \cdot \frac18}$$

Each group holds twice as many terms as the one before, and its smallest term is half as large. The first group is $$\tfrac12$$ itself, and every later group adds more than $$\tfrac12$$.

$$H_{2^m} \ge 1 + \frac{m}{2}$$

Two things follow. The harmonic numbers pass every bound: to pass 100, take m = 198. And they do it very slowly. To see that, bound the groups from above. The four terms from $$\tfrac15$$ to $$\tfrac18$$ are all below $$\tfrac14$$, so together they add less than 1, and it is the same for every group. So a doubling of n adds more than $$\tfrac12$$ and less than 1, however large n already is. A quantity that goes up by the same amount at every doubling is a logarithm (lesson 4.3), so $$H_n$$ must behave much like one. Indeed, for a large n

$$H_n \approx \ln n + 0.5772$$

and Stage 10 shows where that comes from. For example $$H_{1000} \approx 7.485$$, and $$\ln 1000 + 0.5772 = 6.908 + 0.577 = 7.485$$.

The harmonic numbers turn up wherever something is shared out as "a half, a third, a quarter": in the stack of blocks of problem 7, in the mean number of purchases that it takes to collect every picture of a set, and in the mean running time of quicksort, a sorting method in wide use.

Here is the whole lesson as one table.

| Sum | Value | Grows like |
| --- | --- | --- |
| $$\sum_{k=1}^{n} 1$$ | $$n$$ | $$n$$ |
| $$\sum_{k=1}^{n} k$$ | $$\dfrac{n(n+1)}{2}$$ | $$\dfrac{n^2}{2}$$ |
| $$\sum_{k=1}^{n} k^2$$ | $$\dfrac{n(n+1)(2n+1)}{6}$$ | $$\dfrac{n^3}{3}$$ |
| $$\sum_{k=1}^{n} k^3$$ | $$\left(\dfrac{n(n+1)}{2}\right)^2$$ | $$\dfrac{n^4}{4}$$ |
| $$\sum_{k=1}^{n} (2k-1)$$ | $$n^2$$ | $$n^2$$ |
| $$\sum_{k=0}^{n-1} r^k$$ | $$\dfrac{r^n - 1}{r - 1}$$ | $$\dfrac{r^n}{r-1}$$ if r is above 1 |
| $$\sum_{k=1}^{n} \dfrac{1}{k(k+1)}$$ | $$\dfrac{n}{n+1}$$ | settles on 1 |
| $$\sum_{k=1}^{n} \dfrac{1}{k}$$ | no formula | $$\ln n$$ |

## Why it works

Adding up and taking steps undo each other.

Start with any sequence b and form its steps. Add the steps up, and you are back at b, apart from where it started. That was the distance counter.

Start with any list a and form its running totals $$S_1, S_2, S_3, \dots$$ The step from one total to the next is the term that was just added: $$S_n - S_{n-1} = a_n$$. So the running totals are a counter for the list, and they are the only one that starts at 0. To find a formula for a sum and to find a sequence with given steps are the same task.

This gives a test for any formula $$F(n)$$ that is claimed for a sum $$a_1 + \dots + a_n$$. It needs two checks:

- the start: $$F(1) = a_1$$, or $$F(0) = 0$$ if you test the step from n = 1 on,
- the step: $$F(n) - F(n-1) = a_n$$ for every n.

If both hold, the formula is right for every n, because the sum of the steps of F collapses to $$F(n) - F(0)$$. The test does not care how the formula was found. A guess from four cases is as good as a derivation once it has passed. Lesson 5.5 makes a method of proof out of this.

It also explains the pattern of the powers. The step of $$k^p$$ starts with $$p\,k^{p-1}$$: one power lower, with the old power as a factor. So a sum of $$k^{p-1}$$ must start with $$\tfrac{n^p}{p}$$: one power higher, divided by the new power. Steps lower the power by one, and sums raise it by one.

You will meet this pair again in Stages 9 and 10 under other names. There the steps become infinitely small. The step of a function becomes its derivative, the sum becomes the integral, and "a sum of steps is the last value minus the first" becomes the fundamental theorem of calculus. Whoever understands the distance counter has understood the centre of calculus.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** If you are not sure about the formula for the squares, there are two ways out. Rebuild it: write $$(k+1)^3 - k^3 = 3k^2 + 3k + 1$$, add it up, and solve. That takes five lines. Or test what you remember: it must give 1 for n = 1 and 5 for n = 2, and its step must be $$n^2$$.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A pile of cannonballs

Beside an old fortress gun lies a pile of cannonballs in the shape of a pyramid with three sides. The top layer is one ball. The layer below is a triangle with 2 balls along each edge, the next a triangle with 3 along each edge, and so on. The pile has 12 layers.

(a) How many balls are in the pile? (b) Find a formula for n layers.

**Asked.** A total over the layers, where each layer is a total itself.

**Plan.** A triangle with k balls along the edge has rows of 1, 2, …, k balls, so it holds $$\tfrac{k(k+1)}{2}$$ of them. Write that as powers of k, split the sum by the rules of lesson 5.1, and use the two formulas.

**Work.**

(a) Layer k holds $$\tfrac{k(k+1)}{2} = \tfrac12\,(k^2 + k)$$ balls.

$$\begin{aligned} \sum_{k=1}^{12} \frac{k^2 + k}{2} &= \frac12\left(\sum_{k=1}^{12} k^2 + \sum_{k=1}^{12} k\right) \\[4pt] &= \frac12\left(\frac{12 \cdot 13 \cdot 25}{6} + \frac{12 \cdot 13}{2}\right) \end{aligned}$$

$$= \frac12\,(650 + 78) = 364$$

(b) The same with n. Both formulas have the factor $$n(n+1)$$, so take it out before you multiply anything.

$$\begin{aligned} &\frac12\left(\frac{n(n+1)(2n+1)}{6} + \frac{n(n+1)}{2}\right) \\[4pt] &\quad = \frac{n(n+1)}{12}\,\big((2n+1) + 3\big) \\[4pt] &\quad = \frac{n(n+1)(n+2)}{6} \end{aligned}$$

**Close.** Three checks, each of a different kind.

The formula with n = 12 gives $$\tfrac{12 \cdot 13 \cdot 14}{6} = 364$$, as in (a).

Small cases: one layer is 1 ball, two layers are 1 + 3 = 4, three layers are 1 + 3 + 6 = 10. The formula gives $$\tfrac{1 \cdot 2 \cdot 3}{6} = 1$$, $$\tfrac{2 \cdot 3 \cdot 4}{6} = 4$$ and $$\tfrac{3 \cdot 4 \cdot 5}{6} = 10$$.

The step test: the difference between n layers and n − 1 layers must be layer n.

$$\begin{aligned} &\frac{n(n+1)(n+2)}{6} - \frac{(n-1)\,n\,(n+1)}{6} \\[4pt] &\quad = \frac{n(n+1)}{6}\,\big((n+2) - (n-1)\big) \\[4pt] &\quad = \frac{n(n+1)}{2} \end{aligned}$$

That is layer n, for every n. With the start it proves the formula.

Look at the three formulas in a row: n, then $$\tfrac{n(n+1)}{2}$$, then $$\tfrac{n(n+1)(n+2)}{6}$$. Each is the sum of the one before. Guess the next one, $$\tfrac{n(n+1)(n+2)(n+3)}{24}$$, and prove it with the step test. In lesson 5.7 the same products come back as numbers of choices.

**Answer:** (a) 364 balls. (b) $$\tfrac{n(n+1)(n+2)}{6}$$ balls in n layers.

### Example 2: The squares on a board

A game board is ruled into 8 by 8 small squares. How many squares of every size can you find on it, with sides along the lines? And how many on a board of n by n?

**Asked.** A count of things of different sizes.

**Plan.** Sort the squares by the length k of their side. Count the places where a square of side k can lie. Add over k.

**Work.**

<details class="check" markdown="1">
<summary>Your move: in how many places can a square of side 2 lie? And one of side k? Then open.</summary>

A square of side 2 covers two columns that lie side by side. Its left column can be column 1, 2, …, 7: seven places across. In the same way there are seven places down. That makes $$7 \cdot 7 = 49$$ places.

A square of side k has $$8 - k + 1 = 9 - k$$ places across and as many down: $$(9 - k)^2$$ places.

{% include figure.html name="sums-board" caption="Three of the squares, with sides 2, 3 and 5, and the number of places for each size." %}

</details>

<details class="check" markdown="1">
<summary>Your move: write the total as a sum and work it out. Which rule of lesson 5.1 turns it into a sum that you know? Then open.</summary>

$$\sum_{k=1}^{8} (9-k)^2 = 64 + 49 + 36 + \dots + 1$$

Read from right to left this is $$1 + 4 + \dots + 64$$. That is the reversal of lesson 5.1: put $$j = 9 - k$$, and j runs from 8 down to 1.

$$\sum_{j=1}^{8} j^2 = \frac{8 \cdot 9 \cdot 17}{6} = 204$$

On a board of n by n a square of side k has $$(n + 1 - k)^2$$ places, and the same reversal gives $$\tfrac{n(n+1)(2n+1)}{6}$$.

</details>

**Close.** Test the formula on a board that you can count with a finger. A board of 2 by 2 has 4 small squares and 1 large one, and $$\tfrac{2 \cdot 3 \cdot 5}{6} = 5$$. A board of 3 by 3 has 9 + 4 + 1 = 14.

The number of squares on a board is the number of oranges in a pyramid. That is no accident of the formula: a layer of the pyramid with j oranges along its edge and the squares with $$j^2$$ places are counted by the same sum.

**Answer:** 204 squares on the board of 8 by 8, and $$\tfrac{n(n+1)(2n+1)}{6}$$ on a board of n by n.

### Example 3: Off the happy path. The pyramid without a top

For a play, a stage designer builds a stepped pyramid out of wooden boxes of one size. A full pyramid would have 30 layers, with k by k boxes in layer k, counted from the top. The actors need a platform, so the top ten layers are left out. The top layer that is built is layer 11.

The assistant orders boxes: "Twenty layers, so n = 20. That makes $$\tfrac{20 \cdot 21 \cdot 41}{6} = 2{,}870$$ boxes."

Is the order right? If not, how many boxes are needed?

Here is the plan. Work it before you open the solution.

**Plan.** Write the sum with its true limits. Compare them with the limits that the formula is made for. Then cut the sum, as in lesson 5.1.

<details class="check" markdown="1">
<summary>Solution</summary>

**The wrong turn.** The formula $$\tfrac{n(n+1)(2n+1)}{6}$$ adds the squares from 1 to n. The assistant counted the layers and put the count in for n. That adds the layers 1 to 20: a pyramid with its top and without its ten largest layers.

*How to notice:* compare the answer with single terms. The bottom layer alone has $$30^2 = 900$$ boxes. The bottom three have 900 + 841 + 784 = 2,525. Seventeen more layers, the smallest with 121 boxes, cannot fit into the 345 boxes that are left of 2,870.

**The true sum.** The layers are 11 to 30. Cut the sum from 1 to 30 at 10:

$$\sum_{k=11}^{30} k^2 = \sum_{k=1}^{30} k^2 - \sum_{k=1}^{10} k^2 = 9{,}455 - 385 = 9{,}070$$

**Check.** A second route: shift the index so that it starts at 1. Put $$k = j + 10$$, and j runs from 1 to 20.

$$\begin{aligned} \sum_{j=1}^{20} (j+10)^2 &= \sum_{j=1}^{20} j^2 + 20\sum_{j=1}^{20} j + \sum_{j=1}^{20} 100 \\[4pt] &= 2{,}870 + 4{,}200 + 2{,}000 = 9{,}070 \end{aligned}$$

The two routes agree. The second one also shows what the assistant's number is: the first of three parts. The other two parts are what it costs to start at layer 11.

And a check of size: 9,070 boxes in 20 layers are 453.5 a layer on average, which lies between the smallest layer, 121, and the largest, 900.

**Answer:** the order is wrong. The pyramid needs 9,070 boxes, more than three times the 2,870 that were ordered. A sum formula belongs to its limits. Before you put a number in for n, say from where to where the formula adds.

</details>

## What people get wrong

- **A formula for 1 to n is used on a sum with other limits.** The count of the terms is put in for n. *How to notice:* compare the result with the largest term, or with the last two or three terms added by hand.
- **"The sum of the squares is the square of the sum."** For n = 2 the first is 5 and the second is 9. *How to notice:* test n = 2. The rule is true for no power, with one surprise: the sum of the cubes is the square of the sum of k. That is a fact to check with the step test, and no law.
- **A telescoping sum is closed with "first minus last" without a look at the terms.** If the two fractions are two places apart, two terms are left at each end (problem 11). *How to notice:* write out the first three brackets and the last two, and cross out the pairs.
- **A pattern in three cases is taken for a formula.** *How to notice:* a pattern is a guess until it has passed the step test for every n.
- **The formula for the cannonballs is used for the oranges.** $$\tfrac{n(n+1)(n+2)}{6}$$ and $$\tfrac{n(n+1)(2n+1)}{6}$$ look alike. *How to notice:* n = 2 must give 1 + 4 = 5 for the squares.
- **The leading term is used for a small n.** For n = 8 it gives 171 where the sum is 204. *How to notice:* work out the next term, $$\tfrac{n^2}{2}$$, and see whether it matters for your purpose.
- **"The terms shrink to nothing, so the sum settles."** The terms of the harmonic sum shrink to nothing, and the sum passes every bound. *How to notice:* group the terms and bound each group. Lesson 5.4 takes this up.
- **A shifted index with the old limits.** After $$k = j + 10$$ the sum runs over j from 1 to 20, and no longer from 11 to 30. *How to notice:* put the first and the last value of the new index into the term. They must give the first and the last term of the old sum.

## Your turn

Thirteen problems. Each solution is folded. Work the problem first, then open it.

### Warm-up

**1.** Work out with the formulas of the table.

(a) $$1 + 2 + 3 + \dots + 200$$ (b) $$1^2 + 2^2 + \dots + 20^2$$ (c) $$\sum_{k=1}^{15} (k^2 + 3k)$$ (d) $$1^3 + 2^3 + \dots + 10^3$$ (e) $$\sum_{k=1}^{n} (6k^2 - 2k)$$, as simple as you can make it

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{200 \cdot 201}{2} = 20{,}100$$.

(b) $$\tfrac{20 \cdot 21 \cdot 41}{6} = 2{,}870$$.

(c) Split the sum and take the 3 out: $$\tfrac{15 \cdot 16 \cdot 31}{6} + 3 \cdot \tfrac{15 \cdot 16}{2} = 1{,}240 + 360 = 1{,}600$$.

(d) The square of the sum of k: $$\left(\tfrac{10 \cdot 11}{2}\right)^2 = 55^2 = 3{,}025$$.

(e) $$6 \cdot \tfrac{n(n+1)(2n+1)}{6} - 2 \cdot \tfrac{n(n+1)}{2} = n(n+1)(2n+1) - n(n+1) = n(n+1) \cdot 2n = 2n^2(n+1)$$.

**Check.** For (e) put in n = 1 and n = 2. The sum is $$6 - 2 = 4$$, and then $$4 + (24 - 4) = 24$$. The formula gives $$2 \cdot 1 \cdot 2 = 4$$ and $$2 \cdot 4 \cdot 3 = 24$$. For (d), the first three cubes are 1 + 8 + 27 = 36, and $$(1 + 2 + 3)^2 = 36$$.

**Answer:** (a) 20,100. (b) 2,870. (c) 1,600. (d) 3,025. (e) $$2n^2(n+1)$$.

</details>

**2.** Each of these sums collapses. Write out the first two terms and the last one, cross out, and give the value.

(a) $$\sum_{k=1}^{20} \left(\sqrt{k+1} - \sqrt{k}\right)$$ (b) $$\sum_{k=1}^{99} \log_{10} \frac{k+1}{k}$$ (c) $$\sum_{k=1}^{49} \frac{1}{k(k+1)}$$ (d) $$\sum_{k=1}^{n} \left(3^k - 3^{k-1}\right)$$. What does (d) tell you about $$1 + 3 + 9 + \dots + 3^{n-1}$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(\sqrt2 - \sqrt1) + (\sqrt3 - \sqrt2) + \dots + (\sqrt{21} - \sqrt{20}) = \sqrt{21} - 1 \approx 3.583$$.

(b) A logarithm of a quotient is a difference (lesson 4.4): $$\log_{10}(k+1) - \log_{10} k$$. The sum is $$(\log 2 - \log 1) + (\log 3 - \log 2) + \dots + (\log 100 - \log 99) = \log_{10} 100 - \log_{10} 1 = 2$$.

(c) By Step 6 with n = 49: $$1 - \tfrac{1}{50} = \tfrac{49}{50}$$.

(d) $$(3 - 1) + (9 - 3) + \dots + (3^n - 3^{n-1}) = 3^n - 1$$. Each term is $$3^k - 3^{k-1} = 3^{k-1}(3 - 1) = 2 \cdot 3^{k-1}$$. So twice the sum $$1 + 3 + \dots + 3^{n-1}$$ is $$3^n - 1$$, and the sum is $$\tfrac{3^n - 1}{2}$$.

**Check.** (b) another way: a sum of logarithms is the logarithm of the product, and the product $$\tfrac21 \cdot \tfrac32 \cdot \tfrac43 \cdots \tfrac{100}{99}$$ collapses to 100. (d) with n = 3: 1 + 3 + 9 = 13, and $$\tfrac{27 - 1}{2} = 13$$.

**Answer:** (a) $$\sqrt{21} - 1 \approx 3.583$$. (b) 2. (c) $$\tfrac{49}{50}$$. (d) $$3^n - 1$$, so the geometric sum is $$\tfrac{3^n - 1}{2}$$, as the formula of Step 7 says.

</details>

**3.** These sums do not run from 1 to n in steps of 1. Bring each into a form that the table covers.

(a) $$11 + 12 + 13 + \dots + 40$$ (b) $$51^2 + 52^2 + \dots + 100^2$$ (c) $$2^2 + 4^2 + 6^2 + \dots + 40^2$$ (d) $$1^2 + 3^2 + 5^2 + \dots + 39^2$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Cut: the sum to 40 minus the sum to 10. $$\tfrac{40 \cdot 41}{2} - \tfrac{10 \cdot 11}{2} = 820 - 55 = 765$$.

(b) Cut: $$\tfrac{100 \cdot 101 \cdot 201}{6} - \tfrac{50 \cdot 51 \cdot 101}{6} = 338{,}350 - 42{,}925 = 295{,}425$$.

(c) The terms are $$(2k)^2 = 4k^2$$ for k from 1 to 20. Take the 4 out: $$4 \cdot \tfrac{20 \cdot 21 \cdot 41}{6} = 4 \cdot 2{,}870 = 11{,}480$$.

(d) The odd squares are all the squares up to 40 without the even ones: $$\tfrac{40 \cdot 41 \cdot 81}{6} - 11{,}480 = 22{,}140 - 11{,}480 = 10{,}660$$.

**Check.** (a) is arithmetic, so lesson 5.2 gives it as well: 30 terms with the mean $$\tfrac{11 + 40}{2} = 25.5$$, and $$30 \cdot 25.5 = 765$$. In (c) and (d) the even squares must be a little more than half of all, because each even square is larger than the odd square before it: 11,480 against 10,660.

**Answer:** (a) 765. (b) 295,425. (c) 11,480. (d) 10,660.

</details>

**4.** Estimate with the leading term.

(a) Estimate $$1^2 + 2^2 + \dots + 150^2$$. Then find the exact value. By what share of it is the estimate off?

(b) A fraud check compares every invoice of a month with every other one. With n invoices that takes $$1 + 2 + \dots + (n-1)$$ comparisons. For 2,000 invoices the check runs for 3 seconds. Estimate the time for 20,000 invoices.

(c) The leading term of $$1 + 2 + \dots + n$$ is $$\tfrac{n^2}{2}$$. By what share of the sum is it off for n = 9, for n = 99 and for n = 999?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{150^3}{3} = 1{,}125{,}000$$. Exactly: $$\tfrac{150 \cdot 151 \cdot 301}{6} = 1{,}136{,}275$$. The estimate is 11,275 too small, which is 0.99% of the sum. Step 5 predicted $$\tfrac{3}{2 \cdot 150} = 1\%$$.

(b) The number of comparisons grows like $$\tfrac{n^2}{2}$$. Ten times the invoices means about $$10^2 = 100$$ times the comparisons: about 300 seconds, which is 5 minutes.

(c) The sum is $$\tfrac{n^2}{2} + \tfrac{n}{2}$$, so the leading term is short by $$\tfrac{n}{2}$$. As a share of the sum that is

$$\frac{n/2}{n(n+1)/2} = \frac{1}{n+1}$$

For n = 9 that is 10%, for n = 99 it is 1%, and for n = 999 it is 0.1%.

**Check.** (b) exactly: the comparisons are $$\tfrac{1999 \cdot 2000}{2} = 1{,}999{,}000$$ and $$\tfrac{19999 \cdot 20000}{2} = 199{,}990{,}000$$. The ratio is 100.05, and the estimate of 100 is good enough for any plan.

**Answer:** (a) about 1,125,000. The exact sum is 1,136,275, and the estimate is 0.99% short. (b) About 5 minutes. (c) 10%, 1% and 0.1%.

</details>

**5.** Three formulas are claimed. Test each one with the two checks of "Why it works": the start and the step. Which claims are true?

(a) $$1^3 + 2^3 + \dots + n^3 = \left(\tfrac{n(n+1)}{2}\right)^2$$

(b) $$1^2 + 2^2 + \dots + n^2 = \tfrac{n^3}{3} + \tfrac{n^2}{2}$$

(c) $$1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + n(n+1) = \tfrac{n(n+1)(n+2)}{3}$$

<details class="check" markdown="1">
<summary>Solution</summary>

Call the claimed formula $$F(n)$$.

(a) Start: $$F(1) = 1$$, and the first term is 1. Step:

$$\begin{aligned} &F(n) - F(n-1) \\[4pt] &\quad = \frac{n^2(n+1)^2}{4} - \frac{(n-1)^2 n^2}{4} \\[4pt] &\quad = \frac{n^2}{4}\left((n+1)^2 - (n-1)^2\right) = \frac{n^2}{4} \cdot 4n \\[4pt] &\quad = n^3 \end{aligned}$$

Both checks pass. The claim is true for every n.

(b) Start: $$F(1) = \tfrac13 + \tfrac12 = \tfrac56$$, and the first term is 1. The claim is false. (The other start, $$F(0) = 0$$, holds here. Whoever begins there finds the fault in the step.) The step shows what is missing:

$$\begin{aligned} F(n) - F(n-1) &= \frac{n^3 - (n-1)^3}{3} \\[4pt] &\quad {} + \frac{n^2 - (n-1)^2}{2} \\[4pt] &= \frac{3n^2 - 3n + 1}{3} \\[4pt] &\quad {} + \frac{2n - 1}{2} \\[4pt] &= n^2 - \frac16 \end{aligned}$$

Every step is too small by $$\tfrac16$$. After n steps the formula is short by $$\tfrac{n}{6}$$, and that is the third term of the true formula.

(c) Start: $$F(1) = \tfrac{1 \cdot 2 \cdot 3}{3} = 2$$, and the first term is $$1 \cdot 2 = 2$$. Step:

$$\begin{aligned} &F(n) - F(n-1) \\[4pt] &\quad = \frac{n(n+1)}{3}\,\big((n+2) - (n-1)\big) \\[4pt] &\quad = n(n+1) \end{aligned}$$

Both checks pass. The claim is true.

**Check.** (c) with n = 3: 2 + 6 + 12 = 20, and $$\tfrac{3 \cdot 4 \cdot 5}{3} = 20$$. (b) with n = 2: the sum is 5, and the claimed formula gives $$\tfrac83 + 2 = 4\tfrac23$$, short by $$\tfrac26$$ as predicted.

**Answer:** (a) and (c) are true. (b) is false: it is the true formula without its last term $$\tfrac{n}{6}$$.

</details>

### In the wild

**6.** A machine costs 66,000 dollars. After 10 years it will be sold for 11,000. The books must spread the loss of 55,000 over the ten years. One accepted method is called "sum of the years' digits": the amounts written off in the years 1 to 10 are in the proportion 10 : 9 : 8 : … : 1, the largest first.

(a) How much is written off in year 1, and how much in year 10? (b) What is the machine worth in the books after 4 years? Compare with the simple method that writes off the same amount every year. (c) For a machine with a life of n years, which share of the whole loss falls into the first year?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The parts add up to $$10 + 9 + \dots + 1 = \tfrac{10 \cdot 11}{2} = 55$$. One part is $$\tfrac{55{,}000}{55} = 1{,}000$$ dollars. Year 1 has 10 parts, 10,000 dollars, and year 10 has one part, 1,000 dollars.

(b) In four years $$10 + 9 + 8 + 7 = 34$$ parts are written off, 34,000 dollars. The book value is $$66{,}000 - 34{,}000 = 32{,}000$$ dollars. The simple method writes off 5,500 a year and gives $$66{,}000 - 22{,}000 = 44{,}000$$ dollars.

(c) The first year has n parts out of $$\tfrac{n(n+1)}{2}$$:

$$\frac{n}{n(n+1)/2} = \frac{2}{n+1}$$

For 10 years that is $$\tfrac{2}{11} \approx 18\%$$, against 10% for the simple method.

**Check.** After 10 years all 55 parts are written off: $$66{,}000 - 55{,}000 = 11{,}000$$, the selling price. And the yearly amounts fall by a fixed 1,000, so they are arithmetic, with the mean $$\tfrac{10{,}000 + 1{,}000}{2} = 5{,}500$$: the same as the simple method's yearly amount, as it must be.

**Answer:** (a) 10,000 dollars and 1,000 dollars. (b) 32,000 dollars, against 44,000 with equal amounts. (c) $$\tfrac{2}{n+1}$$ of the loss. The name of the method is the sum $$1 + 2 + \dots + n$$.

</details>

**7.** Flat blocks of one size are stacked at the edge of a table, one block on each level, so that the stack reaches out as far as it can without falling. The balance point of lesson 5.1 leads to a simple rule, which you may take as given: counted from the top, block k may stick out over what lies below it by $$\tfrac{1}{2k}$$ of a block's length.

{% include figure.html name="sums-blocks" caption="Four blocks at the limit of balance. From the top they stick out by 1/2, 1/4, 1/6 and 1/8 of a length over the block below, the lowest over the table." %}

(a) How far does the top block of a stack of four reach beyond the edge of the table? (b) How many blocks are needed for a reach of 2 lengths? Use the estimate of Step 8. (c) Is there a largest reach? How many blocks does a reach of 5 lengths take?

<details class="check" markdown="1">
<summary>Solution</summary>

The reach of n blocks is $$\tfrac12 + \tfrac14 + \dots + \tfrac{1}{2n} = \tfrac12 H_n$$.

(a) $$\tfrac12\left(1 + \tfrac12 + \tfrac13 + \tfrac14\right) = \tfrac12 \cdot \tfrac{25}{12} = \tfrac{25}{24} \approx 1.04$$ lengths. That is more than one length: no part of the top block is above the table.

(b) The reach is 2 when $$H_n = 4$$. With $$H_n \approx \ln n + 0.5772$$:

$$\ln n = 3.4228 \qquad\text{so}\qquad n = e^{3.4228} \approx 30.7$$

So 31 blocks. Added up term by term, $$H_{30} \approx 3.995$$ and $$H_{31} \approx 4.027$$: 30 blocks are just too few.

(c) There is no largest reach, because the harmonic numbers pass every bound. But the price is high. A reach of 5 lengths needs $$H_n = 10$$:

$$n = e^{10 - 0.5772} = e^{9.4228} \approx 12{,}367 \text{ blocks}$$

**Check.** The grouping bound of Step 8 gives the same picture without the logarithm: $$H_{2^m} \ge 1 + \tfrac{m}{2}$$ reaches 10 at m = 18, so $$2^{18} = 262{,}144$$ blocks are surely enough. The bound is generous, and the true number, 12,367, lies below it as it must.

**Answer:** (a) $$\tfrac{25}{24}$$ of a length. (b) 31 blocks. (c) No. Any reach is possible, but each further length takes about $$e^2 \approx 7.4$$ times as many blocks. Five lengths take about 12,367.

</details>

**8.** Many people sort a hand of cards like this: take the cards one at a time, and push each one into its place among the cards that are already in order. A program can sort a list in the same way. In the worst case the list arrives in exactly the wrong order, and item k has to be moved past all $$k - 1$$ items before it.

(a) How many moves does the worst case take for 1,000 items? (b) For a million items? How long is that on a machine that makes $$10^8$$ moves a second? (c) Another method needs about $$n \log_2 n$$ moves. How long does it take for a million items? (d) The list becomes ten times as long, ten million items. By what factor does each method's time grow?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sum_{k=1}^{1000} (k - 1) = 0 + 1 + \dots + 999 = \tfrac{999 \cdot 1000}{2} = 499{,}500$$ moves.

(b) $$\tfrac{999{,}999 \cdot 1{,}000{,}000}{2} = 499{,}999{,}500{,}000$$, about $$5 \cdot 10^{11}$$ moves. At $$10^8$$ a second that is 5,000 seconds, about 83 minutes.

(c) $$\log_2 10^6 = \tfrac{6}{\log_{10} 2} \approx 19.93$$, so about $$1.99 \cdot 10^7$$ moves: 0.2 seconds.

(d) The first method grows like $$\tfrac{n^2}{2}$$: a factor of $$10^2 = 100$$, from 83 minutes to almost 6 days. For the second, $$\log_2 10^7 \approx 23.25$$, and the factor is $$10 \cdot \tfrac{23.25}{19.93} \approx 11.7$$: from 0.2 seconds to 2.3 seconds.

**Check.** The sum in (a) runs to 999 and not to 1,000, because the first item moves past nothing. The leading term $$\tfrac{n^2}{2} = 500{,}000$$ is off by 0.1%, as problem 4(c) says for n = 999.

**Answer:** (a) 499,500. (b) About $$5 \cdot 10^{11}$$ moves, 83 minutes. (c) About $$2 \cdot 10^7$$ moves, 0.2 seconds. (d) A factor of 100 against a factor of about 11.7. The sum $$1 + 2 + \dots + n$$ is why a method that handles a thousand items with ease can be useless for a million.

</details>

**9.** A fair die shows each of its faces 1 to 6 equally often in the long run.

(a) What is the mean of the numbers shown? (b) What is the mean of their squares? (c) The variance is the mean of the squared distances from the mean. By the shortcut of lesson 5.1 it is the mean of the squares minus the square of the mean. Find it, and the standard deviation, its square root. (Here you divide by 6 and not by 5. The $$n - 1$$ of lesson 5.1 is for a sample, and the six faces are the whole die.) (d) Do the same for a die with n faces, numbered 1 to n. Simplify the variance as far as you can, and give it for a die with 20 faces.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{1 + 2 + \dots + 6}{6} = \tfrac{21}{6} = 3.5$$.

(b) $$\tfrac{1 + 4 + \dots + 36}{6} = \tfrac{91}{6} \approx 15.17$$.

(c) $$\tfrac{91}{6} - 3.5^2 = \tfrac{182}{12} - \tfrac{147}{12} = \tfrac{35}{12} \approx 2.917$$. The standard deviation is $$\sqrt{2.917} \approx 1.71$$.

(d) The mean is $$\tfrac{1}{n} \cdot \tfrac{n(n+1)}{2} = \tfrac{n+1}{2}$$. The mean of the squares is $$\tfrac{1}{n} \cdot \tfrac{n(n+1)(2n+1)}{6} = \tfrac{(n+1)(2n+1)}{6}$$. Take out the factor $$n + 1$$:

$$\begin{aligned} &\frac{(n+1)(2n+1)}{6} - \frac{(n+1)^2}{4} \\[4pt] &\quad = \frac{n+1}{12}\,\big(2(2n+1) - 3(n+1)\big) \\[4pt] &\quad = \frac{(n+1)(n-1)}{12} = \frac{n^2 - 1}{12} \end{aligned}$$

For 20 faces: $$\tfrac{399}{12} = 33.25$$, and the standard deviation is about 5.77.

**Check.** The general formula with n = 6 gives $$\tfrac{35}{12}$$, as in (c). With n = 1 it gives 0: a die with one face has no spread. And (c) directly: the squared distances from 3.5 are 6.25, 2.25, 0.25, 0.25, 2.25, 6.25, with the mean $$\tfrac{17.5}{6} \approx 2.917$$.

**Answer:** (a) 3.5. (b) $$\tfrac{91}{6}$$. (c) $$\tfrac{35}{12} \approx 2.92$$, standard deviation 1.71. (d) $$\tfrac{n^2 - 1}{12}$$, which is 33.25 for 20 faces. The 12 in this formula is the 12 that engineers know from the noise of rounding: a value rounded to steps of the size q carries an error with the variance $$\tfrac{q^2}{12}$$.

</details>

**10.** (a) At a meeting everybody shakes hands once with everybody else. There are 66 handshakes. How many people are at the meeting?

(b) At a dinner everybody clinks glasses once with everybody else. A guest says: "I counted. It was exactly 100 clinks." How many people are at the dinner?

<details class="check" markdown="1">
<summary>Solution</summary>

Let the people arrive one by one. The first shakes no hand, the second one hand, and person k shakes $$k - 1$$ hands. With n people that makes

$$0 + 1 + 2 + \dots + (n-1) = \frac{(n-1)\,n}{2}$$

(a) $$\tfrac{n(n-1)}{2} = 66$$ gives $$n^2 - n - 132 = 0$$, which factors as $$(n - 12)(n + 11) = 0$$. A number of people is positive: n = 12.

(b) $$\tfrac{n(n-1)}{2} = 100$$ gives $$n^2 - n - 200 = 0$$ and

$$n = \frac{1 + \sqrt{801}}{2} \approx 14.65$$

That is no whole number. With 14 people there are 91 clinks, with 15 there are 105. The number 100 is not in the list 0, 1, 3, 6, 10, …, 91, 105, … at all.

So the story does not hold as told, and the number of people cannot be decided. Either the count is wrong, or not everybody clinked with everybody. If the count is right and no pair clinked twice, there were at least 15 people, because 14 can produce 91 clinks at most, and at least 5 pairs left each other out.

**Check.** (a): $$\tfrac{12 \cdot 11}{2} = 66$$. (b): $$\tfrac{14 \cdot 13}{2} = 91$$ and $$\tfrac{15 \cdot 14}{2} = 105$$.

**Answer:** (a) 12 people. (b) It cannot be decided. No number of people gives exactly 100, so something in the story is wrong. When an equation for a count has no whole solution, do not round. Question what you were told.

</details>

### Stretch

**11.** Find the mistake. A solution reads:

"Since $$\tfrac{1}{k(k+2)} = \tfrac12\left(\tfrac1k - \tfrac{1}{k+2}\right)$$, the sum telescopes, and only the first and the last term are left:

$$\sum_{k=1}^{50} \frac{1}{k(k+2)} = \frac12\left(1 - \frac{1}{52}\right) \approx 0.490$$"

(a) Is the splitting of the fraction right? (b) Without finding the mistake, show that 0.490 cannot be the answer. (c) Find the mistake and the true value.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes. $$\tfrac1k - \tfrac{1}{k+2} = \tfrac{(k+2) - k}{k(k+2)} = \tfrac{2}{k(k+2)}$$, and half of that is the term.

(b) All terms are positive, so the sum is larger than any part of it. The first three terms are $$\tfrac13 + \tfrac18 + \tfrac1{15} = 0.525$$. That is already more than 0.490.

(c) Write out the brackets, without the factor $$\tfrac12$$:

$$\begin{aligned} &\left(1 - \frac13\right) + \left(\frac12 - \frac14\right) + \left(\frac13 - \frac15\right) \\[4pt] &\quad {} + \left(\frac14 - \frac16\right) + \dots \\[4pt] &\dots + \left(\frac1{49} - \frac1{51}\right) + \left(\frac1{50} - \frac1{52}\right) \end{aligned}$$

The $$\tfrac13$$ that is taken away in the first bracket comes back in the third, and not in the second. The partner of each term is two brackets away. So two terms are left at the start, 1 and $$\tfrac12$$, and two at the end, $$\tfrac{1}{51}$$ and $$\tfrac{1}{52}$$.

$$\begin{aligned} \sum_{k=1}^{50} \frac{1}{k(k+2)} &= \frac12\left(1 + \frac12 - \frac{1}{51} - \frac{1}{52}\right) \\[4pt] &= \frac{3875}{5304} \\[4pt] &\approx 0.731 \end{aligned}$$

The mistake was to use "first minus last" as a rule and not to look at which terms have a partner.

**Check.** Here the counter is not $$\tfrac1k$$ alone. The term is half the step of $$b_k = -\tfrac1k - \tfrac{1}{k+1}$$, because $$b_{k+1} - b_k = \tfrac1k - \tfrac{1}{k+2}$$. Then "last minus first" holds again: $$\tfrac12\,(b_{51} - b_1) = \tfrac12\left(-\tfrac1{51} - \tfrac1{52} + 1 + \tfrac12\right)$$, the same value.

**Answer:** (a) The splitting is right. (b) The first three terms alone give 0.525. (c) Two terms are left at each end. The sum is $$\tfrac{3875}{5304} \approx 0.731$$.

</details>

**12.** The sum of the inverse squares, $$1 + \tfrac14 + \tfrac19 + \tfrac1{16} + \dots + \tfrac{1}{n^2}$$, has no simple formula. Bound it with a sum that telescopes.

(a) Show that $$\tfrac{1}{k^2} < \tfrac{1}{(k-1)\,k}$$ for every k from 2 on. (b) Use (a) and Step 6 to show that the sum is less than $$2 - \tfrac1n$$ for every n from 2 on. (c) Added up term by term, the sum is 1.5498 for n = 10 and 1.6439 for n = 1,000. What can you say about the sum for n = 1,000,000,000, and what can you not say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For k from 2 on, $$k - 1$$ is positive and smaller than k. So $$(k-1)\,k < k \cdot k$$, and a smaller positive denominator makes a larger fraction (lesson 1.5).

(b) Keep the first term and bound all the others by (a):

$$\sum_{k=1}^{n} \frac{1}{k^2} < 1 + \sum_{k=2}^{n} \frac{1}{(k-1)\,k}$$

The sum on the right is the sum of Step 6 with the index moved by one: $$\tfrac{1}{1 \cdot 2} + \tfrac{1}{2 \cdot 3} + \dots + \tfrac{1}{(n-1)\,n} = 1 - \tfrac1n$$. So the whole is less than $$2 - \tfrac1n$$.

(c) The sum grows with every term, so for a thousand million terms it is more than 1.6439. By (b) it is less than 2. That is all that (b) gives. It does not say which number between 1.6439 and 2 the sum comes near, or whether it comes near any number. You can get more out of (a) if you use it later: for the terms after the thousandth alone it gives less than $$\tfrac{1}{1000}$$, so the sum stays below 1.645. Lesson 5.11 comes back to this.

It does settle, on 1.6449…, and the value is $$\tfrac{\pi^2}{6}$$. Leonhard Euler found that in 1734, and why a sum of fractions should know about circles is a story for Stage 17.

**Check.** The bound with n = 10 says "less than 1.9", and the sum is 1.5498. With n = 2 it says "less than 1.5", and the sum is 1.25.

**Answer:** (b) follows from (a) and the collapsing sum. (c) The sum lies between 1.6439 and 2 for every larger n. The bound proves a ceiling. It does not find the value.

</details>

**13.** A school warns its families by a telephone chain. The head teacher calls 2 families. In the next round each of them calls 2 new families, and so on. A family that is reached in round k is called "k calls away". The head teacher is 0 calls away, and the chain has 10 rounds.

(a) How many members does the chain have altogether, with the head teacher? (b) To find how many calls away a member of the chain is on average, you need $$\sum_{k=1}^{10} k \cdot 2^k$$. Find a counter for the terms $$k \cdot 2^k$$: try $$b_k = (k + c) \cdot 2^k$$ and choose the number c so that the step from $$b_k$$ to $$b_{k+1}$$ is $$k \cdot 2^k$$. (c) Give a formula for $$\sum_{k=1}^{n} k \cdot 2^k$$ and the value for n = 10. (d) Find the mean. What does it tell you about where the members of the chain are?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Round k reaches $$2^k$$ families. With the head teacher as round 0: $$1 + 2 + 4 + \dots + 2^{10} = 2^{11} - 1 = 2{,}047$$.

(b) Work out the step of the trial counter.

$$\begin{aligned} b_{k+1} - b_k &= (k + 1 + c) \cdot 2^{k+1} \\[4pt] &\quad {} - (k + c) \cdot 2^k \\[4pt] &= 2^k\,\big(2k + 2 + 2c - k - c\big) \\[4pt] &= 2^k\,(k + 2 + c) \end{aligned}$$

This is $$k \cdot 2^k$$ when $$2 + c = 0$$. So $$c = -2$$ and $$b_k = (k - 2) \cdot 2^k$$.

(c) The steps for k from 1 to n add up to the last value minus the first, $$b_{n+1} - b_1$$.

$$\begin{aligned} \sum_{k=1}^{n} k \cdot 2^k &= (n - 1) \cdot 2^{n+1} - (1 - 2) \cdot 2 \\[4pt] &= (n-1) \cdot 2^{n+1} + 2 \end{aligned}$$

For n = 10: $$9 \cdot 2{,}048 + 2 = 18{,}434$$.

(d) The $$2^k$$ members of round k are k calls away each, so the total of all distances is 18,434, and the mean is

$$\frac{18{,}434}{2{,}047} \approx 9.005$$

The chain is 10 rounds deep, and its members are 9 calls away on average. Almost everybody sits in the last rounds: the last round alone has 1,024 of the 2,047 members, and the last two have 1,536.

**Check.** The formula with n = 1 gives $$0 + 2 = 2$$, and the sum is $$1 \cdot 2 = 2$$. With n = 2 it gives $$8 + 2 = 10$$, and the sum is $$2 + 8 = 10$$. The step test was (b) itself.

**Answer:** (a) 2,047. (b) $$c = -2$$. (c) $$(n-1) \cdot 2^{n+1} + 2$$, which is 18,434 for n = 10. (d) About 9.005 calls. With a doubling, the mean depth is almost the full depth less one, because the last round holds half of everything. You can find a counter by trying a form with an open number in it and letting the step decide the number.

</details>

## In a paper

In the third century BC, Archimedes of Syracuse wrote the book "On Spirals". The quotations here are from the English edition by T. L. Heath, "The Works of Archimedes", Cambridge University Press, 1897. Heath keeps the statements of Archimedes and writes them with the letters and signs of today. Archimedes had no such signs and wrote everything in words.

In the letter that opens the book he defines a curve and announces what he has found:

> If a straight line of which one extremity remains fixed be made to revolve at a uniform rate in a plane until it returns to the position from which it started, and if, at the same time as the straight line revolves, a point move at a uniform rate along the straight line, starting from the fixed extremity, the point will describe a spiral in the plane. I say then that the area bounded by the spiral and the straight line which has returned to the position from which it started is a third part of the circle described with the fixed point as centre and with radius the length traversed by the point along the straight line during the one revolution.

To prove it he first needs a sum. It is his Proposition 10:

> If $$A_1, A_2, A_3, \dots A_n$$ be n lines forming an ascending arithmetical progression in which the common difference is equal to $$A_1$$, the least term, then
>
> $$\begin{aligned} &(n+1)\,A_n^{\,2} + A_1\,(A_1 + A_2 + \dots + A_n) \\[4pt] &\quad = 3\,(A_1^{\,2} + A_2^{\,2} + \dots + A_n^{\,2}) \end{aligned}$$

A corollary follows it. In today's words: n times the square on the longest line is less than three times the sum of all the squares, and more than three times the sum of the squares without the last.

Read it with this lesson.

- **"lines"** are lengths, and the square of a line is the area of the square built on it. The proposition is a statement about areas that can be laid side by side.
- **"an ascending arithmetical progression in which the common difference is equal to the least term"** is an arithmetic sequence that starts with its own step: $$A_k = k \cdot A_1$$. With $$A_1 = 1$$ the lines are 1, 2, 3, …, n.
- **There is no formula for the sum of the squares alone.** There is an equation in which that sum appears once, beside a sum that was known. It has the shape of the equation in Step 4.
- **"a third part"** is the 3 in the leading term $$\tfrac{n^3}{3}$$.

How does a sum of squares get into a spiral? Cut the full turn into n equal slices, like a cake. While the line sweeps through slice k, the point moves from $$\tfrac{k-1}{n}$$ of the way out to $$\tfrac{k}{n}$$ of the way. So within slice k, the area inside the spiral contains a slice of a circle with the radius $$\tfrac{k-1}{n} R$$, and it lies inside a slice of a circle with the radius $$\tfrac{k}{n} R$$. Here R is the radius of the large circle. A slice that is one n-th of a circle with the radius ρ has the area $$\tfrac{\pi \rho^2}{n}$$.

{% include figure.html name="sums-spiral" caption="One turn of the spiral, cut into 12 slices. In each slice a piece of a circle fits inside the spiral. The radii of the pieces go up in equal steps, so their areas go up like the squares." %}

<details class="check" markdown="1">
<summary>Work it: (a) Check Proposition 10 for the lines 1, 2, 3, 4, 5, and for the lines 2, 4, 6. (b) Put in the lines 1, 2, …, n and solve for the sum of the squares. (c) Prove the corollary for these lines from the formula of Step 5. (d) Add up the inner slices and the outer slices, each as a share of the large circle. Give both shares for n = 10 and n = 100. Why must the area inside the spiral be exactly a third of the circle? Then open.</summary>

(a) For 1 to 5: the left side is $$6 \cdot 25 + 1 \cdot 15 = 165$$, and the right side is $$3 \cdot (1 + 4 + 9 + 16 + 25) = 3 \cdot 55 = 165$$. For 2, 4, 6: here n = 3 and $$A_1 = 2$$. The left side is $$4 \cdot 36 + 2 \cdot 12 = 168$$, and the right side is $$3 \cdot (4 + 16 + 36) = 168$$.

(b) With $$A_k = k$$ the proposition reads

$$(n+1)\,n^2 + \frac{n(n+1)}{2} = 3\sum_{k=1}^{n} k^2$$

The left side is $$n(n+1)\left(n + \tfrac12\right) = \tfrac{n(n+1)(2n+1)}{2}$$. Divide by 3:

$$\sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}$$

It is the formula of Step 4, proved more than two thousand years before the notation in which you have just derived it.

(c) With the lines 1 to n, "n times the square on the longest line" is $$n \cdot n^2 = n^3$$. Three times the sum of all the squares is

$$3\left(\frac{n^3}{3} + \frac{n^2}{2} + \frac{n}{6}\right) = n^3 + \frac{3n^2}{2} + \frac{n}{2}$$

and that is more than $$n^3$$. The sum without the last square is smaller by $$n^2$$, so three times it is

$$n^3 + \frac{3n^2}{2} + \frac{n}{2} - 3n^2 = n^3 - \frac{3n^2}{2} + \frac{n}{2}$$

and that is less than $$n^3$$, because $$\tfrac{3n^2}{2}$$ is more than $$\tfrac{n}{2}$$ for every n from 1 on. In short:

$$\sum_{k=1}^{n-1} k^2 \;<\; \frac{n^3}{3} \;<\; \sum_{k=1}^{n} k^2$$

The leading term lies between the two sums. Step 5 said "about". The corollary says on which side, for every n.

(d) The inner slice k has the radius $$\tfrac{k-1}{n} R$$ and the area $$\tfrac{\pi R^2}{n} \cdot \tfrac{(k-1)^2}{n^2}$$. As a share of the circle $$\pi R^2$$, all inner slices together are

$$\frac{0^2 + 1^2 + \dots + (n-1)^2}{n^3}$$

and all outer slices together are $$\tfrac{1^2 + 2^2 + \dots + n^2}{n^3}$$.

| n | Inner slices | Outer slices |
| --- | --- | --- |
| 10 | $$\tfrac{285}{1000} = 0.285$$ | $$\tfrac{385}{1000} = 0.385$$ |
| 100 | $$\tfrac{328{,}350}{1{,}000{,}000} = 0.32835$$ | $$\tfrac{338{,}350}{1{,}000{,}000} = 0.33835$$ |

The share of the spiral lies between the two columns, for every n. By the corollary, divided by $$n^3$$, the number $$\tfrac13$$ lies between the two columns as well, for every n. And the columns differ by the last slice, $$\tfrac{n^2}{n^3} = \tfrac1n$$.

So the share of the spiral and the number $$\tfrac13$$ differ by less than $$\tfrac1n$$, for every n: by less than a tenth, less than a hundredth, less than any number that you can name. Two fixed numbers of which that is true are the same number. The area inside the spiral is one third of the circle.

That last step is the heart of the proof, and Archimedes makes it with full care: he shows that the area can be neither greater nor less than a third. Stage 8 gives the step its modern name, the limit, and Stage 10 turns the whole argument, slices and sums and the squeeze between them, into the integral.

</details>

## In code

Optional. Nothing later depends on it.

The formulas beside the loops that they replace.

```python
from fractions import Fraction


def sum_k(n):
    """1 + 2 + ... + n."""
    return n * (n + 1) // 2


def sum_k2(n):
    """1 + 4 + 9 + ... + n squared."""
    return n * (n + 1) * (2 * n + 1) // 6


def harmonic(n):
    """1 + 1/2 + 1/3 + ... + 1/n. There is no formula, so it is a loop."""
    return sum(1 / k for k in range(1, n + 1))


if __name__ == "__main__":
    print(sum_k2(30), sum(k * k for k in range(1, 31)))
    print(sum_k2(13), sum_k2(14))
    print(sum_k2(30) - sum_k2(10), sum_k2(20))
    print(sum_k2(1000), round(1000**3 / 3))
    print(sum(Fraction(1, k * (k + 1)) for k in range(1, 100)))
    print(round(harmonic(1000), 3), round(harmonic(10**6), 3))
```

```text
9455 9455
819 1015
9070 2870
333833500 333333333
99/100
7.485 14.393
```

The first line is the festival pyramid, by the formula and by a loop. The second is the crate: 13 layers fit and 14 do not. The third is the pyramid without a top, beside the assistant's number. The fourth is a sum beside its leading term. The fifth is the collapsing sum of Step 6, kept as an exact fraction. The last line shows how slowly the harmonic numbers grow: a thousand times as many terms add about 6.9, which is ln 1000.

**Task.** Write `step_check(formula, term)`, which tests a claimed sum formula in the way of "Why it works": the formula must give 0 for n = 0, and its step from n − 1 to n must be the term, here for n up to 50. Try it on the three claims of problem 5 and on the formula of problem 13. Why is a pass for n up to 50 no proof, while the same test done with algebra is one?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def step_check(formula, term, upto=50):
    """True if formula(0) is 0 and each step of formula is the term."""
    steps = all(formula(n) - formula(n - 1) == term(n)
                for n in range(1, upto + 1))
    return formula(0) == 0 and steps


if __name__ == "__main__":
    print(step_check(lambda n: sum_k(n) ** 2, lambda n: n**3))
    print(step_check(lambda n: Fraction(n**3, 3) + Fraction(n * n, 2),
                     lambda n: n * n))
    print(step_check(lambda n: n * (n + 1) * (n + 2) // 3,
                     lambda n: n * (n + 1)))
    print(step_check(lambda n: (n - 1) * 2 ** (n + 1) + 2,
                     lambda n: n * 2**n))
```

```text
True
False
True
True
```

The fractions keep the second test exact. With ordinary division, rounding could make a true formula fail or a false one pass.

The program tests fifty values of n. A formula could pass for all of them and fail at n = 51. The algebra of problem 5 works with the letter n, so it covers every n at once. A program can find a wrong formula. Only the algebra proves a right one.

</details>
