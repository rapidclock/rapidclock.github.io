---
title: "Several Random Variables"
description: "Two radios go on a trip through the ice. Should both be switched on, or should the second one wait in the bag? Two random numbers together make a point on a map, and every question about them becomes a question about a region: a square, a triangle, a strip. You learn to read the shadows and the slices of such a map, to find the distribution of a sum, of the first and of the last of many. And you learn what must never be added up, such as nine-times-out-of-ten promises. In the paper a search machine asks a hundred computers at once and has to wait for the slowest."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/probability-and-statistics/continuous-distributions/
  - /math/multivariable-calculus/double-and-triple-integrals/
next:
  - /math/probability-and-statistics/the-normal-distribution-in-one-and-many-dimensions/
---

## The problem

Four people cross a stretch of ice on skis. It takes 15 days, and the radio is their only link to the world. In the cold a radio breaks after 10 days on the average, by a knock, by damp, by a loose contact. It can happen on any day, and an old radio is no worse than a new one. So they take two.

**Should both be switched on from the start? Or should the second one stay in the bag, switched off, until the first one breaks?**

A quick calculation says: 10 days and 10 days are 20 days, more than enough. You know by now what such a calculation with averages is worth. One radio alone holds out for 15 days with the chance $$e^{-15/10}$$ = 0.22. What do two radios give? And does it matter how they are used?

There are two random numbers here, X and Y, the lifetimes of the two radios. To answer the question we must look at both of them *at the same time*.

## Building the idea

### Step 1: A map for two numbers

Draw X to the right and Y upwards. One trip is then one *point*: the first radio lasts 7 days, the second 12, so the point is (7, 12). A thousand trips are a cloud of a thousand points. Where many of them lie, the map is dark.

How dark, that is the **joint density** f(x, y). It is a chance per day and per day, or per square of the map. A chance is now a *volume*: the density, added up over a region.

$$P\bigl((X,Y)\text{ in }R\bigr) = \iint_R f(x,y)\,dx\,dy$$

If X and Y are independent, chances are multiplied, and so are the densities. We assume that here: each radio breaks from causes of its own, and nothing ruins both at once. Both have the density $$\lambda e^{-\lambda t}$$ with λ = 1/10:

$$f(x,y) = f_X(x)\,f_Y(y) = \lambda^2 e^{-\lambda(x+y)}$$

Now the question of the trip is only a question of *fences*. Where on the map does the group lose its radio link before day 15?

- **Both on.** The link is lost if both have failed: x < 15 and y < 15. That is a *square*.
- **One in the bag.** The link is lost if the sum is too small: x + y < 15. That is a *triangle*, and it lies inside the square.

{% include figure.html name="sv-fence" caption="Each point is a trip. With both radios on, the trips in the square go wrong. With one of them in the bag it is only those in the triangle below the slanting line." %}

You see the answer before you have calculated anything. *The triangle is a part of the square*, so the spare in the bag is better. This does not even depend on the distribution. It depends only on one thing: that a radio in the bag does not age.

The numbers. For the square the integral falls apart into two equal factors, $$(1-e^{-1.5})^2$$ = 0.604. For the triangle add up strips. If the first radio lasts x days, the second must fail within the remaining 15 − x:

$$\begin{aligned} &P(X+Y<15) \\ &\quad= \int_0^{15}\lambda e^{-\lambda x}\bigl(1-e^{-\lambda(15-x)}\bigr)dx \\[4pt] &\quad= 1 - e^{-1.5} - 1.5\,e^{-1.5} = 0.442 \end{aligned}$$

So the link holds with 0.22 for one radio, 0.40 for two that are both on, and 0.56 for one with a spare in the bag. *Twenty days of average life for a trip of fifteen are only a little better than a coin.*

{% include viz.html type="function-plot" family="trips" %}

*Try it:* set the trip to 15 days and go through the three rules. Then ask: which trip length gives 90 per cent safety with the spare? And with both on?

### Step 2: Shadows and slices

A map holds more than its two single distributions. How do you get them back?

**The shadow.** To find the density of X alone, add up over all y:

$$f_X(x) = \int f(x,y)\,dy$$

This is the **marginal distribution**. The name comes from tables: there the sums stand in the margin. It is what you see if you press the map flat onto one axis.

**The slice.** Suppose that you already know X = x. Then only one line of the map is left. But the area under this line is not 1. It is the height of the shadow at this place, $$f_X(x)$$, and that can be smaller or larger than 1. So divide by it:

$$f(y\mid x) = \frac{f(x,y)}{f_X(x)}$$

This is the **conditional density**. It is "divide by the chance of the news" from [lesson 14.2](/math/probability-and-statistics/conditional-probability-and-bayes-rule/), for a strip that is infinitely thin.

{% include figure.html name="sv-map" caption="A map of two numbers that hang together. Above and on the right are its two shadows. The slice at one x is narrower than the shadow, and its middle lies elsewhere: the news about X says something about Y." %}

X and Y are independent if *all slices look the same*. Then each of them looks like the shadow, and f(x, y) is the product of the shadows. A quick test: look at the region where something can happen. If its slices do not all begin and end at the same places, as in a triangle, a circle or a square that stands on its corner, the two are dependent. The two shadows alone do not tell you this. Many different maps have the same shadows.

Slices also give a new way to find an average. *Average each slice, and then average the averages*, each with its weight:

$$E(Y) = E\bigl(E(Y\mid X)\bigr)$$

You have done it all along, when you split a case into "if it rains" and "if it does not".

### Step 3: The distribution of a sum

Two dice, all 36 cases in a square. Where is the sum 6? On a *diagonal*. Each diagonal is one value of the sum, and the number of its cells is the weight: 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1.

{% include figure.html name="sv-dice" caption="The sum of two dice is constant along each diagonal. Slide the cells of a diagonal down onto one place and you have the distribution of the sum." %}

Now for any weights, as long as X and Y are independent. If X takes the value x, then Y must supply the rest, z − x. Go along the diagonal and add up.

$$\begin{aligned} &P(X+Y=z) \\ &\qquad= \sum_x P(X=x)\,P(Y=z-x) \end{aligned}$$

And for independent numbers with densities:

$$f_{X+Y}(z) = \int f_X(x)\,f_Y(z-x)\,dx$$

This way of mixing two curves is called a **convolution**. For the radios both factors together are $$\lambda^2e^{-\lambda z}$$, the same everywhere along the diagonal. Along it x runs from 0 to z, and the integral is taken over x. So the density is $$\lambda^2z\,e^{-\lambda z}$$. It starts at 0: two radios hardly ever break on the first day.

Take independent numbers that are all evenly spread over the same range, and add them up. With one you have a rectangle, with two a tent, with three something round. (If the ranges differ, the tent gets a flat roof, as in Problem 6.)

{% include figure.html name="sv-tent" caption="One, two and three evenly spread numbers added up. For an extreme sum all of them must be extreme at the same time. In the middle there are many ways." %}

*A sum is smoother than its parts, and it prefers the middle.* The averages add, and for independent numbers the variances do too. For other things there is no such rule: not for the medians, not for the most frequent values, and not for the values that are exceeded once in ten times. Example 3 is about that.

### Step 4: The first and the last

Often it is not the sum that counts but the largest or the smallest. Everybody must be there before the bus leaves. The chain breaks at the weakest link.

Take n independent numbers that all have the same cumulative curve F. The *largest* is at most t if all of them are:

$$P(\max \le t) = F(t)^n$$

The *smallest* is larger than t if all of them are:

$$P(\min > t) = \bigl(1-F(t)\bigr)^n$$

Do not learn these two. Learn the question: *for which event must all of them agree?* There you may multiply. Both formulas need independence. If the numbers have different curves, multiply the different factors in place of the power.

The largest of many lives in the tail. If one part is late in 1 of 100 cases and you need 100 parts, then you wait in 1 − $$0.99^{100}$$ = 63 per cent of the cases. *What is rare for one is usual for a hundred.*

## Where the formula comes from

**The sum.** Go through the cumulative curve, as always. X + Y ≤ z is the region below a slanting line:

$$F_{X+Y}(z) = \int f_X(x)\,F_Y(z-x)\,dx$$

In words: X takes x, then Y may take at most the rest. Take the derivative with respect to z under the integral, and $$F_Y$$ becomes $$f_Y$$.

**The slice.** Take a strip of the width h at x. The chance to be in it is about $$f_X(x)\,h$$. The chance to be in it *and* have Y between a and b is about $$h\int_a^b f(x,y)\,dy$$. Divide. The h cancels, and you may let it go to 0. That is why it makes sense to say "given X = x", although X = x has the chance 0.

**The average of the averages.** Write E(Y) as a double integral and split f(x, y) into shadow times slice:

$$\begin{aligned} E(Y) &= \int\!\!\int y\,f_X(x)\,f(y\mid x)\,dy\,dx \\[4pt] &= \int f_X(x)\,E(Y\mid x)\,dx \end{aligned}$$

**Two Poisson numbers.** X has the average a, Y has b, and they are independent. For the sum k go along the diagonal:

$$\begin{aligned} P(X+Y=k) &= \sum_{i=0}^k \frac{e^{-a}a^i}{i!}\cdot\frac{e^{-b}b^{k-i}}{(k-i)!} \\[4pt] &= \frac{e^{-(a+b)}}{k!}\sum_{i=0}^k\binom ki a^ib^{k-i} \\[4pt] &= \frac{e^{-(a+b)}(a+b)^k}{k!} \end{aligned}$$

The last step is the binomial theorem. *The sum has a Poisson distribution again*, and it could not be otherwise. Rare events of two kinds together are just rare events. The bell has the same gift: the sum of two independent normal numbers is normal, with the squares of σ added. You saw it in [lesson 13.13](/math/multivariable-calculus/the-gaussian-integral/), where a round hill was looked at with the head turned.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw the square with X to the right and Y upwards. Mark the region that the question means. Then look at its shape. A diagonal strip is a sum, a square in the corner is a largest value, an L along both axes is a smallest one, a vertical line is "given X". Only after that ask for the density, and multiply only if the two are independent. Most mistakes with two random numbers are made by people who wrote an integral before they had drawn the region.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Are the rolls ready?

**Asked.** The baker takes the rolls out of the oven at some moment between 7:00 and 7:20. You pass by at some moment between 7:08 and 7:18. Both are evenly spread and have nothing to do with each other. How likely is it that you get rolls? And if you do, how long have they been out of the oven on the average?

**Plan.** Let the rolls come X minutes after seven, and let you come 8 + Y minutes after seven. The map is a rectangle, 20 wide and 10 high, and it is evenly grey. So a chance is only an area divided by 200. Draw the region X < 8 + Y.

**Work.** *The chance.* For a fixed y the rolls must come in the first 8 + y of the 20 minutes. Add up the strips:

$$\int_0^{10}(8+y)\,dy = 80+50 = 130$$

So the chance is 130/200 = 0.65.

{% include figure.html name="sv-rolls" caption="Left of the slanting line the rolls come before you do. The area is 130 of 200. The lines across are slices: each is a fixed moment at which you pass by." %}

*How old are the rolls?* The age is A = 8 + Y − X. Take a slice, a fixed y. There X is evenly spread between 0 and 8 + y, so the age is too, and on the average it is (8 + y)/2. Now average these averages. But the slices are not all equally heavy. *The slice y counts with its length*, 8 + y:

$$\begin{aligned} E(A) &= \frac{1}{130}\int_0^{10}(8+y)\cdot\frac{8+y}{2}\,dy \\[4pt] &= \frac{18^3-8^3}{6\cdot130} = \frac{5320}{780} = 6.8\text{ minutes} \end{aligned}$$

**Close.** Check with rough numbers: without the weights it would be the average of 4 and 9, so 6.5. The late visits count more, and so 6.8 is right. ✓ There is something else to see here. On the days with rolls, when did you pass by? The average of Y is $$\tfrac1{130}\int_0^{10}y(8+y)\,dy$$ = 733.3/130 = 5.6, not 5. *Your successes come from days on which you were late.* If you only remember the days with rolls, you will think that you usually come later than you do. And in the region X and Y are no longer independent, although nobody has told the baker about you.

### Example 2: Your move. The moving van

Three friends have promised to help you move. Each of them arrives at some moment between 8:00 and 9:00, evenly and independently of the others. Measure in hours after eight.

- (a) How likely is it that all three are there by 8:30?
- (b) When is the last one there on the average?
- (c) And the first one?
- (d) How long does the first one wait for the last one on the average?
- (e) You ask more friends. For how many does the last one come at 8:55 on the average?
- (f) Is the arrival of the first independent of the arrival of the last?

<details class="check" markdown="1">
<summary>Part (a): all by half past eight</summary>

Each with ½, and all of them must agree: (½)³ = 1/8.

</details>

<details class="check" markdown="1">
<summary>Part (b): the last one</summary>

P(last ≤ t) = t³, so the density is 3t². The average is $$\int_0^1t\cdot3t^2\,dt$$ = ¾. That is 8:45.

</details>

<details class="check" markdown="1">
<summary>Part (c): the first one</summary>

P(first > t) = (1 − t)³. The average is the area under the tails: $$\int_0^1(1-t)^3dt$$ = ¼. That is 8:15, as the mirror demands.

</details>

<details class="check" markdown="1">
<summary>Part (d): the wait</summary>

¾ − ¼ = ½ hour. *Averages may be subtracted, even though the first and the last hang together.*

</details>

<details class="check" markdown="1">
<summary>Part (e): more friends</summary>

For n friends the last one comes at $$\int_0^1t\cdot nt^{n-1}dt = \tfrac n{n+1}$$ on the average. 11/12 of an hour are 55 minutes, so n = 11. *Three points cut the hour into four equal parts on the average, and n points cut it into n + 1.*

</details>

<details class="check" markdown="1">
<summary>Part (f): independent?</summary>

No. The first cannot come after the last, so the region is a triangle. If the last one came at 8:30, the two others are spread evenly between 8:00 and 8:30, and the first of them comes at 8:10 on the average, not at 8:15.

</details>

### Example 3: Off the usual path. Ten promises

**Asked.** A firm is to move an office in ten steps, one after the other. For each step the foreman gives a time that will be kept in nine cases out of ten. From experience a step takes 5 days on the average with σ = 1, normally distributed, and the steps are independent. So the foreman says 6.3 days for each step. What time can the firm promise for the whole job, if it wants to keep it in nine cases out of ten?

**The wrong turn.** "Ten steps of 6.3 days are 63 days." Another one says: "Each step is on time with 0.9. All ten are on time with $$0.9^{10}$$ = 0.35. So we would break the promise in two cases out of three, and we need even more days." The first is far too careful. The second has calculated well and answered a different question.

**What went wrong.** The region. "Every step keeps its own limit" is a *box* with ten sides. "The total is at most 63" is the space under a *slanting* plane, and it is much larger. A step that takes one day longer is no harm if another one is finished a day earlier. The nine-in-ten value belongs to a tail, and ten tails do not happen all at once.

**How to notice.** Ask whether everything has to go wrong *at the same time* for the sum of the limits to be reached. If so, it is far too careful. For two steps draw the map: box or diagonal?

**The right way.** What adds is the average and the variance. The total has the average 50 and σ = √10 = 3.16, and it is a bell again. Nine out of ten lie below the average plus 1.28σ:

$$50 + 1.28\cdot3.16 = 54\text{ days}$$

The nine extra days in the first offer would have cost the firm the order.

{% include figure.html name="sv-ten" caption="The total time of ten steps. The promise of 54 days is kept nine times out of ten. The sum of the ten single promises, 63 days, lies four σ from the middle." %}

**Close.** Test the assumption, not only the calculation. If all ten steps are delayed by the same thing, a strike or a frost, then they *do* go wrong at the same time. If they hang together completely, the total has σ = 10, and the 63 days are exactly right. *As a rule the truth lies between 54 and 63, and what decides is how much the steps have in common.* The best question to the foreman is not "how long?" but "what could delay all of them?"

## What people get wrong

**Multiplying densities that hang together.** f(x, y) = $$f_{X}$$(x) · $$f_{Y}$$(y) holds for independent numbers only. *How to notice:* you have the two shadows and nothing else. Then you do not have the map.

**Overlooking a slanted fence.** f(x, y) = 2 on a triangle looks as if x and y had nothing to do with each other, since neither of them appears in it. *How to notice:* the limits belong to the formula. If the limit of y contains an x, the two are dependent.

**Adding up limits.** The sum of ten nine-in-ten values is not the nine-in-ten value of the sum. *How to notice:* you add numbers that are not averages, nor variances of independent parts. Then stop.

**Taking a sum for a multiple.** X + Y for two dice is not 2X. The first has a tent, the second only even numbers and a scatter that is larger. *How to notice:* are there two throws or one?

**Forgetting to rescale the slice.** A slice of the map has some area, but in general not 1. *How to notice:* add up your conditional density. If it does not give 1, divide.

**Averaging averages without weights.** *How to notice:* the slices have different lengths or masses, and your formula does not mention it. In Example 1 it gave 6.5 in place of 6.8.

**Thinking of the usual one when all are needed.** "Each part is on time in 99 of 100 cases" says little about a machine with 100 parts. *How to notice:* count how many must agree.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. For every problem draw the map first and mark the region.

### Warm-up

**1.** At the box office of a small cinema somebody notes for each customer the number of tickets X and the number of popcorn bags Y.

| | Y = 0 | Y = 1 |
| --- | --- | --- |
| X = 1 | 0.30 | 0.10 |
| X = 2 | 0.20 | 0.40 |

- (a) Find the two marginal distributions.
- (b) Are X and Y independent?
- (c) Find $$E(Y\mid X=1)$$ and $$E(Y\mid X=2)$$, and from them E(Y).
- (d) Find the distribution of X + Y.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Add up the rows: X = 1 has 0.40, X = 2 has 0.60. Add up the columns: 0.50 and 0.50.

(b) No. 0.40 · 0.50 = 0.20, but the table says 0.30.

(c) 0.10/0.40 = ¼ and 0.40/0.60 = ⅔. So E(Y) = 0.40 · ¼ + 0.60 · ⅔ = 0.10 + 0.40 = 0.50.

(d) Diagonals: the sum 1 has 0.30, the sum 2 has 0.10 + 0.20 = 0.30, the sum 3 has 0.40.

**Check.** E(X + Y) from (d): 0.30 + 0.60 + 1.20 = 2.10. From (a): 1.60 + 0.50 = 2.10. ✓

**Answer:** (a) 0.4, 0.6 and 0.5, 0.5. (b) No. (c) ¼, ⅔, 0.5. (d) 0.3, 0.3, 0.4.

</details>

**2.** A die with four sides (1 to 4) and one with six sides (1 to 6) are thrown together.

- (a) Find the distribution of the sum.
- (b) How likely is it that the four-sided die shows more than the other one?
- (c) How likely is it that the larger of the two numbers is exactly 4?

<details class="check" markdown="1">
<summary>Solution</summary>

A grid of 4 by 6, 24 cells.

(a) The diagonals from 2 to 10 have 1, 2, 3, 4, 4, 4, 3, 2, 1 cells.

(b) For the numbers 1, 2, 3, 4 on the small die there are 0, 1, 2, 3 lower ones on the other: 6/24 = ¼.

(c) At most 4: 16 cells. At most 3: 9 cells. So 7/24.

**Check.** (a) adds up to 24, and by symmetry the average is 6 = 2.5 + 3.5. ✓

**Answer:** (a) 1, 2, 3, 4, 4, 4, 3, 2, 1 of 24. (b) ¼. (c) 7/24.

</details>

**3.** On the unit square, x and y between 0 and 1, the density is f(x, y) = x + y.

- (a) Check that the volume is 1.
- (b) Find the density of X.
- (c) Are X and Y independent? The region is a square.
- (d) How likely is X + Y < 1?
- (e) Find $$E(Y\mid X=0)$$ and $$E(Y\mid X=1)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The average height of x + y over the square is ½ + ½ = 1, and the area is 1.

(b) $$\int_0^1(x+y)\,dy = x+\tfrac12$$.

(c) No. (x + ½)(y + ½) is not x + y. At the corner (0, 0) one gives ¼, the other 0. *A slanted region proves dependence, but a square one does not prove independence.*

(d) $$\int_0^1\!\int_0^{1-x}(x+y)\,dy\,dx = \int_0^1\Bigl(x(1-x)+\tfrac{(1-x)^2}2\Bigr)dx$$ = 1/6 + 1/6 = ⅓.

(e) The slice at 0 is y, enlarged to 2y. Its average is ⅔. The slice at 1 is 1 + y, with the area 3/2. Its average is $$\tfrac23\bigl(\tfrac12+\tfrac13\bigr)$$ = 5/9.

**Check.** In (e) the averages differ, so the two must be dependent, as (c) says. ✓

**Answer:** (b) x + ½. (c) No. (d) ⅓. (e) ⅔ and 5/9.

</details>

**4.** Over a small bridge 3 bicycles an hour come from the left and 2 from the right, on the average, all independently.

- (a) How likely is it that nobody comes within half an hour?
- (b) How likely are exactly four bicycles in an hour?
- (c) Four have come within an hour. How likely is it that all came from the left?
- (d) How likely is it that the next one comes from the left?

<details class="check" markdown="1">
<summary>Solution</summary>

Together they are events with 5 per hour, and the number has a Poisson distribution.

(a) $$e^{-2.5}$$ = 0.082.

(b) $$e^{-5}\cdot5^4/4!$$ = 0.006738 · 26.04 = 0.175.

(c) $$\frac{P(4\text{ left})\,P(0\text{ right})}{P(4)} = \frac{e^{-3}3^4/4!\cdot e^{-2}}{e^{-5}5^4/4!}$$ = (3/5)⁴ = 0.13.

(d) 3/5. (Problem 11 shows it properly.)

**Check.** (c) reads like this: each of the four bicycles comes from the left with ⅗, independently of the others. That fits (d). ✓

**Answer:** (a) 0.082. (b) 0.175. (c) 0.13. (d) 0.6.

</details>

**5.** True or false? Give a reason or a counterexample. X and Y are random numbers.

- (a) If you know the distribution of X and that of Y, you know the distribution of X + Y.
- (b) The median of a sum is the sum of the medians, if X and Y are independent.
- (c) The larger of two independent numbers has an average at least as large as each of the two averages.
- (d) If all slices $$f(y\mid x)$$ are the same curve, X and Y are independent.
- (e) If X and Y are independent, then X + Y and X − Y are independent.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. Take Y = X or Y = −X, with X evenly spread from −1 to 1. All shadows are the same, but one sum is 2X and the other is 0.

(b) False. For two radios each median is 6.9 days, which makes 13.9. The median of the sum is 16.8 days.

(c) True. The larger one is never below X, so its average is not below E(X). (It does not even need independence.)

(d) True. Then each slice is equal to the shadow, and f(x, y) = $$f_{X}$$(x) $$f_{Y}$$(y).

(e) False in general. For two dice, if the sum is 12, the difference must be 0. (For two bells with the same σ it is true.)

**Check.** (b): $$e^{-1.68}(1+1.68)$$ = 0.186 · 2.68 = 0.50. ✓

**Answer:** True: (c), (d). False: (a), (b), (e).

</details>

### In the wild

**6.** The shuttle to the airport leaves every 20 minutes, and you do not know when. The ride takes between 30 and 40 minutes, evenly spread and independent of the wait.

- (a) Sketch the density of the total time. Between which values is it level, and how high is it there?
- (b) How likely is it that you need more than 55 minutes?
- (c) How much time should you plan so that you are on time in 99 of 100 cases?
- (d) Find the average and the standard deviation of the total.
- (e) How does (c) compare with "worst wait plus worst ride"? Would you say the same with ten such changes on one journey?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum of two even numbers. The map is a rectangle, 20 wide and 10 high, and the total is constant along slanting lines.

(a) From 30 to 40 it rises, from 40 to 50 it is level at 1/20, from 50 to 60 it falls. On the level part each slanting line crosses the whole narrow side.

(b) A corner of the rectangle, a triangle with the legs 5 and 5: 12.5/200 = 0.0625.

(c) The corner must have 1 per cent of 200, so 2. A triangle with the legs 2 and 2 has that. So 60 − 2 = 58 minutes.

(d) 10 + 35 = 45. The variances: 400/12 + 100/12 = 41.7, so σ = 6.5.

(e) Only two minutes less than the worst case. With two parts the corner is still easily reached. With ten changes the corner has ten dimensions and is practically empty. There you plan with the average and the σ, as in Example 3.

**Check.** The area in (a): two triangles with ½ · 10 · 1/20 = ¼ each and the middle part with 10 · 1/20 = ½. Together 1. ✓

**Answer:** (a) From 40 to 50, 1/20. (b) 0.0625. (c) 58 minutes. (d) 45 and 6.5. (e) 2 minutes less.

</details>

**7.** A workshop drills holes with the diameter 20.05 ± 0.02 mm and turns pins with 20.00 ± 0.015 mm. The ± are standard deviations of independent normal distributions. (Table: below −1.6 lie 0.055, below −2 lie 0.023, below −3.09 lie 0.001, below −2.77 lie 0.003.)

- (a) A pin and a hole are taken from two boxes. How likely is it that the pin is too thick?
- (b) For the pin to slide it needs 0.01 mm of play. How often is that missing?
- (c) What should the average difference be, so that only one pair in a thousand does not go together at all?
- (d) Both parts are made on the same machine, and on warm days both become a little larger, with the correlation ½. Is that good or bad?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Pin thicker than hole" is a slanted fence on the map. So look at a single number, the play D = hole − pin.

D is normal with the average 0.05 and σ = √(0.02² + 0.015²) = 0.025.

(a) 0 lies 2σ below the average: 0.023.

(b) (0.01 − 0.05)/0.025 = −1.6. So 0.055.

(c) 3.09 · 0.025 = 0.077 mm.

(d) Good. Var(D) = 0.0004 + 0.000225 − 2 · ½ · 0.02 · 0.015 = 0.000325, so σ = 0.018. Now 0 lies 2.77σ below, and only 0.003 of the pairs fail. *A shared error cancels in a difference. In a sum it would do harm.*

**Check.** The variances are added although we subtract. Without that σ would be 0.013, smaller than each single one, and that cannot be for independent parts. ✓

**Answer:** (a) 0.023. (b) 0.055. (c) 0.077 mm. (d) Good, 0.003.

</details>

**8.** A dyke is built so that the highest water of a year goes over it with the chance 1/100. The years are independent.

- (a) How likely is at least one flood in the 30 years in which a family pays for its house?
- (b) And in 100 years?
- (c) The dyke is to hold for 100 years with 90 per cent certainty. How rare must a flood be in a single year?
- (d) In one year the highest water rises more than y metres above the 5-metre mark with the chance $$e^{-2y}$$. How high must the dyke be for (c)? How many more metres does it take each time to make a flood ten times as rare?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The highest of n years stays below" means that all n years agree. So take the n-th power.

(a) 1 − $$0.99^{30}$$ = 0.26. *One family in four.*

(b) 1 − $$0.99^{100}$$ = 0.63. The "flood of the century" is missing in 37 of 100 centuries.

(c) $$(1-p)^{100}$$ = 0.9, so 1 − p = $$0.9^{0.01}$$ = 0.99895 and p = 0.00105. Once in 950 years.

(d) $$e^{-2y}$$ = 0.00105 gives y = ½ · 6.86 = 3.4, so 8.4 metres. Ten times the safety adds ½ ln 10 = 1.15 metres, every time the same amount. *With such a tail the largest of many grows only like a logarithm.*

**Check.** Rough: 100 years with 1/950 each are about 0.105, near the 0.1 that is allowed. ✓

**Answer:** (a) 0.26. (b) 0.63. (c) Once in 950 years. (d) 8.4 m, 1.15 m each time.

</details>

**9.** At a market stall the number of customers N in a day has a Poisson distribution with the average 40. Each customer spends 12 on the average, with σ = 5, independently. S is what is in the till in the evening.

- (a) What is $$E(S\mid N=n)$$, and what is E(S)?
- (b) What is $$E(S^2\mid N=n)$$? From this find Var(S).
- (c) Which share of the variance comes from the number of customers?
- (d) The owner wants steadier income. Is it better to get everybody to spend exactly 12, or to have exactly 40 customers with orders in advance?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum with a random number of parts. Cut the map into slices with n fixed. In each slice you know everything.

(a) 12n, so E(S) = 12 · E(N) = 480.

(b) For fixed n the variance is 25n, so $$E(S^2\mid N=n)$$ = 25n + 144n². Average over n, with E(N²) = 40 + 40² = 1640:

$$\begin{aligned} E(S^2) &= 25\cdot40 + 144\cdot1640 = 237160 \\[4pt] \mathrm{Var}(S) &= 237160 - 480^2 = 6760 \end{aligned}$$

So σ = 82.

(c) The 6,760 consist of 25 · 40 = 1,000 and 144 · 40 = 5,760. The number of customers makes 85 per cent.

(d) The orders in advance. Then only the 1,000 are left, σ = 32. With equal orders 5,760 would remain, σ = 76.

**Check.** The rule behind it: the variance is the average of the variances inside the slices plus the variance of the slice averages. 25 · E(N) + 12² · Var(N) = 1,000 + 5,760. ✓

**Answer:** (a) 12n, 480. (b) 6,760, σ = 82. (c) 85 per cent. (d) Orders in advance.

</details>

**10.** Give each flat in a town a mark X for its size and a mark Y for its quiet, both evenly spread from 0 to 1 and independent. Flats with X + Y > 1 are gone before they are ever advertised. You see only the rest.

- (a) What is the density of the flats that you see?
- (b) A flat with the size mark x is on offer. What is its quiet mark on the average?
- (c) What do you believe about size and quiet after a month of looking? Is it true?
- (d) Compute the correlation among the flats that you see.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The word "only" marks a region. You do not live on the square but on a triangle.

(a) The triangle has the area ½, so the density is 2 on it.

{% include figure.html name="sv-flats" caption="The offers that you see lie below the slanting line. The larger the flat, the shorter the slice, and the lower its middle." %}

(b) The slice goes from 0 to 1 − x and is even. On the average (1 − x)/2.

(c) "The larger, the louder." Among the flats that you see that is true. In the town it is not. *The fence has made it, not the builders.*

(d) E(X) = $$\int_0^1x\cdot2(1-x)dx$$ = ⅓, and E(X²) = 1/6, so Var(X) = 1/6 − 1/9 = 1/18. E(XY) = $$\int_0^1 x(1-x)^2dx$$ = 1/12, so the covariance is 1/12 − 1/9 = −1/36. The correlation is −½.

**Check.** From (b): 0.1 more size means 0.05 less quiet, a slope of −½. With equal variances the slope is the correlation. ✓

**Answer:** (a) 2. (b) (1 − x)/2. (c) Only in the offers. (d) −½.

</details>

### Stretch

**11.** Private calls come at the rate λ = 1 per hour, business calls at μ = 3 per hour, all independently. X is the wait for the next private call, Y for the next business call.

- (a) Show that P(X < Y) = λ/(λ + μ).
- (b) Find the chance that the private call comes first *and* that it takes longer than t until the first call.
- (c) What does (b) tell you? It has been quiet for two hours. Is the next call more likely to be a private one now?
- (d) A list has a million names with weights. You want to draw one name with a chance in proportion to its weight, and you may go through the list only once. How do you do it with exponential random numbers?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Slices: if X = x, then Y must be larger, and that has $$e^{-\mu x}$$.

$$P(X<Y) = \int_0^\infty\lambda e^{-\lambda x}e^{-\mu x}dx = \frac{\lambda}{\lambda+\mu}$$

Here ¼.

(b) The same integral from t on: $$\frac{\lambda}{\lambda+\mu}\,e^{-(\lambda+\mu)t}$$.

(c) It is a product: the chance that it is private, times the chance that it takes longer than t. So *who* comes first and *when* are independent. After two quiet hours it is still ¼.

(d) For each name draw an exponential number whose rate is the weight. Keep the name with the smallest number so far. Why does it work for many names? Let name i run against the smallest number of all the others. This one is larger than t if all of them are, and the product of the tails $$e^{-w_jt}$$ is again such a tail, with the sum of their weights as the rate. So it is a race of two, and by (a) name i wins with its weight divided by the sum of all weights. *You need not know the sum in advance.*

**Check.** (b) for private and business together: $$e^{-(\lambda+\mu)t}$$, the chance that nobody has called. ✓

**Answer:** (a) ¼ here. (b) $$\tfrac14e^{-4t}$$. (c) No, still ¼. (d) Smallest exponential number wins.

</details>

**12.** A warehouse has one loading ramp. In 24 hours two lorries come, each at a random moment, independently of the other. Each needs the ramp for 1½ hours.

- (a) Draw the map and mark the region in which one of them has to wait.
- (b) How likely is that?
- (c) Now ten lorries come. How many pairs are too close to each other, on the average?
- (d) "The ramp is in use for only 15 of 24 hours. There is room enough." What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) X and Y are the two arrivals, and the map is a square with the side 24. Somebody waits if they differ by less than 1.5. That is a band along the diagonal.

{% include figure.html name="sv-ramp" caption="In the band the two lorries are less than one and a half hours apart. Outside it the ramp is free for both." %}

(b) What is left outside are two triangles with the legs 22.5. Together they make a square of the side 22.5: 1 − (22.5/24)² = 0.121.

(c) There are 45 pairs, and averages add: 45 · 0.121 = 5.4.

(d) Room enough, but not order enough. If the lorries come as they like, more than five pairs collide on an average day. Either give out times, or accept queues. *Being busy for 60 per cent of the time and being free when somebody comes are two different things.*

**Check.** For a short time d the chance is nearly 2d/24: the other one may come d before or d after. For 1.5 that gives 0.125, a little more than 0.121, since at the ends of the day one side is missing. ✓

**Answer:** (b) 0.121. (c) 5.4. (d) No, queues are normal.

</details>

**13.** Chestnuts fall on the roof of a car at the rate λ. X is the wait for the first one, Y the wait from the first to the second. Let S = X + Y be the time of the second and R = X/S the share of it that the first one took.

- (a) Express x and y by r and s, and find the factor $$\lvert\det J\rvert$$.
- (b) Find the joint density of R and S.
- (c) Are they independent? What is the distribution of R?
- (d) Say the result in one sentence, without formulas: the second chestnut fell at 15:00, and you began to listen at 14:00. When did the first one fall?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x = rs and y = s − rs. The matrix has the rows (s, r) and (−s, 1 − r), and its determinant is s(1 − r) + rs = s.

(b) $$\lambda^2e^{-\lambda(x+y)}\cdot s = \lambda^2s\,e^{-\lambda s}$$, for r between 0 and 1 and s > 0.

(c) It is a product of the known density of S and the constant 1. So yes: R is evenly spread between 0 and 1 and independent of S.

(d) At any moment between 14:00 and 15:00, all equally likely. *If you know when the last one came, the earlier ones are just points thrown at random onto the time before.*

**Check.** E(R) = ½: by symmetry X and Y have on the average the same share of the sum. ✓

**Answer:** (a) s. (b) $$\lambda^2se^{-\lambda s}$$. (c) Yes, evenly spread. (d) Anywhere in the hour.

</details>

## In a paper

Jeffrey Dean and Luiz André Barroso, "The tail at scale", *Communications of the ACM* 56(2), 74–80, 2013. When somebody types a question into a large search machine, no single computer knows the answer. The question goes to very many computers at once, each looks through its own part, and the answers are put together. *The question is done when the last computer is done.* So its time is the largest of many random numbers.

**Count along.** The authors begin with a thought experiment. A computer typically answers in 10 milliseconds, but in 1 of 100 cases it takes a second or more, because it is just cleaning up or helping somebody else.

> If a user request must collect responses from 100 such servers in parallel, then 63% of user requests will take more than one second

You know this number from Step 4. Then they show the times of a real service. In 99 of 100 cases a single computer at the bottom of the tree is done within 10 ms. For *all* of them together the median is 40 ms, and the value for 99 of 100 cases is 140 ms.

Their remedy is the radio in the bag. Every piece of data is stored on several computers. If the first one has not answered after a short time, ask a second one, and take whatever comes first.

**Work it.**

- (a) Check the 63 per cent. What does a service with 2,000 computers get, if each is slow in only 1 of 10,000 cases? And in 1 of 1,000?
- (b) Say that the real service asks 100 computers and that they are independent. How often is a single one slower than 40 ms? How often slower than 140 ms?
- (c) In the thought experiment, send a second copy to another computer after 10 ms. How often are both slow? What becomes of the 63 per cent?
- (d) In another table the authors give measurements. One copy: 10 per cent take longer than 38 ms, 1 per cent longer than 67 ms. Two copies, the second one sent 1 ms later: 1 per cent take longer than 42 ms, one in a thousand longer than 61 ms. What would two independent copies give?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 − $$0.99^{100}$$ = 0.634. 1 − $$0.9999^{2000}$$ = 0.181, "almost one in five" in the paper. 1 − $$0.999^{2000}$$ = 0.865.

(b) "All within 40 ms" has the chance ½, so for one computer it is $$0.5^{1/100}$$ = 0.9931. One in 145 is slower than 40 ms. For 140 ms: $$0.99^{1/100}$$ = 0.9999, so one in 10,000. *The whole shows you a part of the tail that you would hardly ever see in a single computer.*

(c) 1/100 · 1/100 = 1/10,000. And 1 − $$0.9999^{100}$$ = 0.01. *From 63 per cent down to one*, for about one extra question in a hundred.

(d) Both must be slow. For 1 per cent each copy needs 10 per cent, so the value would be between 38 and 39 ms. It is 42. For one in a thousand each needs √0.001 = 0.032. That lies about halfway between 38 and 67, near 53 ms. It is 61.

</details>

**What came out.** In a test in which 1,000 values were fetched from 100 computers, the time that is exceeded only once in a thousand cases fell from 1,800 ms to 74 ms, "while sending just 2% more requests". They made no computer faster. They only took care that a slow one does not matter.

**Read closely.** Three things.

*Where the independence is hidden.* In (d) the two copies help a little less than independent ones would. One reason may be the rule for cancelling: as soon as one copy is being worked on, the other one is called off, even if it would have been faster. The other reason would be that the copies are sometimes slow *together*. The authors name this condition, late in the text and in one sentence: the techniques are "effective only when the phenomena that causes variability does not tend to simultaneously affect multiple request replicas." If in one case out of ten the cause lies in the piece of data, which both copies have to read, both are slow in at least 0.1 · 0.01 = 0.001 of the cases. Then (c) gives not one per cent but about ten. *A spare helps only against what does not hit the spare.* Think of a snowstorm that breaks both radios.

*The same dependence as a friend.* Every computer has to clean up now and then. The natural idea is to let them do it at different times, so that not all are slow at once. The authors advise the opposite: all at the same moment. The map shows why. If each is busy for 1 per cent of the time, independently, 63 per cent of the questions meet at least one that is busy. If all are busy at the same time, it is 1 per cent. *When everybody is needed, it is good if the bad moments coincide. When one is enough, it is bad.*

*A difference of limits.* If you wait only for the fastest 95 per cent of the computers, the value for 99 of 100 questions falls from 140 to 70 ms. The authors conclude that "waiting for the slowest 5% of the requests to complete is responsible for half of the total 99%-percentile latency". As an answer to "what do we gain if we do not wait for them?" that is right. It does not say that in a slow question half of the time is spent on the last 5 per cent. The difference of two such limits is not the limit of the difference. That is Example 3 once more.

**Four things for a reader.** First, ask whether a system needs *all* of its parts or only *one*. Take the power of F, or the power of 1 − F. Second, an average says nothing about a system that waits for the last. Look for the 99 or 99.9 per cent value, and for the number of parts. Third, if a paper multiplies small chances, look for the sentence that promises independence. Often there is only one. Fourth, limits such as "99 per cent of the cases" can be neither added nor subtracted.

## In code

Optional. Nothing later depends on it.

The radios, the rolls, and a question that goes to 100 computers. A third of the program is about what happens if the two copies share a cause.

```python
import random


def trip(days=15, mean=10):
    """One trip: does the link hold with one radio, both on, or a spare?"""
    x, y = (random.expovariate(1 / mean) for _ in range(2))
    return x > days, max(x, y) > days, x + y > days


def rolls():
    """The age of the rolls in minutes, or None if they are not ready."""
    age = 8 + random.uniform(0, 10) - random.uniform(0, 20)
    return age if age > 0 else None


def slow(copies, shared=0.0, p=0.01):
    """Is a computer slow, although we take the fastest of the copies?"""
    if random.random() < shared:
        return random.random() < p
    return all(random.random() < p for _ in range(copies))


def question(copies, shared=0.0, n=100):
    """Does at least one of n computers keep us waiting?"""
    return any(slow(copies, shared) for _ in range(n))


if __name__ == "__main__":
    random.seed(15)
    trips = [trip() for _ in range(200_000)]
    print("one radio {:.3f}, both on {:.3f}, spare {:.3f}".format(
        *(sum(column) / len(trips) for column in zip(*trips))))
    ages = [rolls() for _ in range(200_000)]
    ready = [age for age in ages if age is not None]
    print(f"rolls: {len(ready) / len(ages):.3f},",
          f"{sum(ready) / len(ready):.2f} minutes old")
    for name, setup in (("one copy", (1, 0)), ("two copies", (2, 0)),
                        ("two copies, shared cause", (2, 0.1))):
        share = sum(question(*setup) for _ in range(20_000)) / 20_000
        print(f"{name}: {100 * share:.1f} per cent of the questions wait")
```

It prints:

```text
one radio 0.223, both on 0.397, spare 0.558
rolls: 0.649, 6.82 minutes old
one copy: 63.5 per cent of the questions wait
two copies: 0.9 per cent of the questions wait
two copies, shared cause: 10.5 per cent of the questions wait
```

**Your turn.** Test Problem 11. Draw many pairs of waits with the rates 1 and 3. How often is the private call the first one, and how often is it among the pairs in which the first call took longer than half an hour?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
pairs = [(random.expovariate(1), random.expovariate(3))
         for _ in range(400_000)]
late = [(x, y) for x, y in pairs if min(x, y) > 0.5]
for name, some in (("all", pairs), ("late", late)):
    first = sum(x < y for x, y in some) / len(some)
    print(f"{name}: {len(some)} pairs, private first in {first:.3f}")
```

```text
all: 400000 pairs, private first in 0.251
late: 54154 pairs, private first in 0.253
```

</details>
