---
title: "Rational Functions"
description: "A fraction with x in the bottom can do what no polynomial can: shoot off beside a finite number, level out far away, or have a single missing point. You learn to read all three off the formula, to sketch from them, and to use the curve that levels off, which describes practice, mixing, queues and growth on a limited supply."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/functions/polynomial-functions/
next:
  - /math/functions/functions-in-pieces/
---

## The problem

A help desk answers calls day and night, with one technician on duty at any time. A call takes six minutes on average, so the technician can handle 10 calls an hour. The calls do not come evenly. They come at random moments, and some take two minutes and some take twenty. So even on a day with fewer than 10 calls an hour, a caller sometimes finds the line busy and has to wait.

Queueing theory, the mathematics of waiting lines, has a formula for the simplest case of this kind. If on average λ calls come in per hour, week after week, then the average time that a caller spends in the long run, waiting and being helped together, is

$$W(\lambda) = \frac{60}{10 - \lambda} \ \text{minutes}$$

The letter λ is the Greek l, read "lambda". Take the formula on trust here. It holds for the long run at a steady rate, not for one day: a day that begins with an empty line is over before a long line has had the time to build up.

The manager looks at two months. In a quiet month 5 calls an hour came in, and a caller spent 12 minutes on average. In a busier month 8 calls an hour came in, and it was 30 minutes. "Three more calls an hour cost 18 minutes, so each extra call an hour costs 6 minutes," the manager says. "Next month we expect 9.5 calls an hour. That is one and a half more than in the busy month, so 39 minutes. And we still have some room, because 9.5 is less than 10."

The formula says $$W(9.5) = \frac{60}{0.5} = 120$$ minutes. That is two hours, three times the manager's figure. At 9.9 calls an hour, kept up for long enough, it would be $$\frac{60}{0.1} = 600$$ minutes, which is ten hours.

{% include figure.html name="ratio-desk" caption="The time a caller spends against the calls per hour. The straight line through the manager's two months is a fair summary between them. It misses everything that happens near 10." %}

The manager's line failed because this function does something that no line and no polynomial can do. It grows beyond every bound while its input comes close to an ordinary number, the one at which the formula would divide by zero.

**How do you read from a formula with x in the bottom of a fraction where the graph shoots off, where it levels out, and where it only has a gap?**

## Building the idea

### Step 1: What a rational function is

A **rational function** is one polynomial divided by another:

$$f(x) = \frac{p(x)}{q(x)}$$

The name comes from "ratio". The top p is the numerator and the bottom q is the denominator. Examples are $$\frac{1}{x}$$, $$\frac{x + 1}{x - 2}$$, $$\frac{60}{10 - \lambda}$$ and $$\frac{x^2 - 4}{x^2 - 2x - 3}$$. Every polynomial is a rational function too, with the bottom 1.

A polynomial accepts every number as its input. A rational function does not: **its domain is every number at which the bottom is not zero.** So the first thing to do with a rational function is to find the zeros of its bottom, and the tools for that are the tools of [lesson 3.6](/math/functions/polynomial-functions/).

The simplest rational function that is not a polynomial is $$f(x) = \frac{1}{x}$$.

| x | −100 | −10 | −1 | −0.1 | −0.01 | 0.01 | 0.1 | 1 | 10 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $$\frac{1}{x}$$ | −0.01 | −0.1 | −1 | −10 | −100 | 100 | 10 | 1 | 0.1 | 0.01 |

Two things happen in this table, and every rational function is made of these two.

- **Near 0** the outputs become large without bound, because a small number in the bottom makes a large fraction. On the right of 0 they are large and positive. On the left they are large and negative.
- **Far out,** in both directions, the outputs shrink towards 0, because a large number in the bottom makes a small fraction. They never become 0: one divided by a number is never zero.

{% include figure.html name="ratio-one-over-x" caption="The graph of 1/x. It comes as close to each axis as you like and meets neither." %}

A straight line that a graph comes as close to as you like, as you follow the graph outwards, is called an **asymptote** of the graph. The graph of $$\frac{1}{x}$$ has two. The y-axis is its **vertical asymptote** $$x = 0$$, and the x-axis is its **horizontal asymptote** $$y = 0$$. The graph is in two separate pieces, which are called its **branches**.

Papers write this behaviour with the arrow that [lesson 2.1](/math/reading-and-reasoning/reading-a-formula-aloud/) listed as "tends to":

| Written | Read aloud |
| --- | --- |
| $$\frac{1}{x} \to \infty$$ as $$x \to 0^+$$ | 1 over x tends to infinity as x goes to 0 from the right |
| $$\frac{1}{x} \to -\infty$$ as $$x \to 0^-$$ | 1 over x tends to minus infinity as x goes to 0 from the left |
| $$\frac{1}{x} \to 0$$ as $$x \to \pm\infty$$ | 1 over x tends to 0 as x goes to plus or minus infinity |

"From the right" means through numbers a little larger than 0, and "from the left" through numbers a little smaller. The sign ∞ is not a number. "Tends to ∞" is short for "becomes larger than any number you care to name, and stays larger". Stage 8 makes these sentences exact. Until then the tables carry the meaning.

### Step 2: Where the bottom is zero and the top is not

Take $$f(x) = \dfrac{x + 1}{x - 2}$$. The bottom is zero at 2. What happens near 2?

Near 2 the top is close to 3, and it hardly changes. So near 2 the function behaves like $$\dfrac{3}{x - 2}$$. In the language of [lesson 3.3](/math/functions/transformations/), that is the graph of $$\frac{1}{x}$$, moved 2 to the right and stretched by 3.

| x | 1.9 | 1.99 | 1.999 | 2.001 | 2.01 | 2.1 |
| --- | --- | --- | --- | --- | --- | --- |
| $$f(x)$$ | −29 | −299 | −2,999 | 3,001 | 301 | 31 |
| $$\dfrac{3}{x - 2}$$ | −30 | −300 | −3,000 | 3,000 | 300 | 30 |

The two rows differ by 1 everywhere, and that 1 matters less and less. This is the trick of lesson 3.6 again: near the place you care about, replace everything that hardly changes by a constant.

**If the bottom is zero at $$x = r$$ and the top is not, the graph has the vertical asymptote $$x = r$$.** The graph cannot cross this line, since r is not in the domain and there is no point of the graph above it.

Which way does the graph go on each side? The multiplicity of the zero of the bottom decides whether the two sides agree.

- **Odd multiplicity,** as in $$\dfrac{1}{x - r}$$: the bottom changes its sign at r, so one side goes up and the other goes down.
- **Even multiplicity,** as in $$\dfrac{1}{(x - r)^2}$$: the bottom has the same sign on both sides, so both sides go the same way.

{% include figure.html name="ratio-vertical" caption="The two ways of running along a vertical asymptote. A bottom that changes its sign sends the two sides opposite ways. A squared bottom sends them the same way." %}

The help desk has its vertical asymptote at $$\lambda = 10$$. The zero of the bottom is simple, and on the left of it the bottom is positive, so the time grows without bound as λ approaches 10 from below. On the right of 10 the formula gives negative times, which mean nothing. With more than 10 calls an hour the line simply grows all day. In the situation the domain is $$0 \le \lambda < 10$$.

### Step 3: Zeros and the sign chart

A fraction is zero exactly when its top is zero and its bottom is not. So **the zeros of a rational function are the zeros of its top,** as long as the bottom is not zero at the same place.

The sign of a fraction can change only where the top or the bottom changes its sign. So the sign chart of lesson 3.6 needs one addition: **mark the zeros of the top and the zeros of the bottom** on the number line. Between two neighbouring marks the sign is fixed, and one test value finds it.

For $$f(x) = \dfrac{x + 1}{x - 2}$$ the marks are the zero at −1 and the asymptote at 2.

| Piece | $$x < -1$$ | $$-1 < x < 2$$ | $$x > 2$$ |
| --- | --- | --- | --- |
| Test value | $$f(-2) = \frac{-1}{-4} = \frac{1}{4}$$ | $$f(0) = -\frac{1}{2}$$ | $$f(3) = 4$$ |
| Sign | + | − | + |

The chart also solves an inequality. $$\dfrac{x + 1}{x - 2} > 0$$ holds exactly for $$x < -1$$ or $$x > 2$$. With $$\ge$$ in place of $$>$$ the zero −1 belongs to the solution as well. The 2 never does, because the function has no value there.

<div class="callout callout-warn" markdown="1">
**Do not multiply an inequality by the bottom.** It is tempting to turn $$\frac{x + 1}{x - 2} > 0$$ into $$x + 1 > 0$$. But [lesson 1.5](/math/algebra-refresher/inequalities-and-absolute-value/) showed that multiplying by a negative number turns an inequality round, and you do not know the sign of $$x - 2$$. The short cut would give $$x > -1$$, which is wrong on the whole piece from −1 to 2. Use the chart.
</div>

### Step 4: Far out, compare the degrees

For large $$\lvert x \rvert$$ a polynomial behaves like its leading term (lesson 3.6, Step 3). The top and the bottom of a rational function are polynomials. So far out, the function behaves like **the ratio of the two leading terms.** That leaves three cases.

| Degrees | Example | Far out it behaves like | So |
| --- | --- | --- | --- |
| The bottom is higher | $$\dfrac{5x}{x^2 + 1}$$ | $$\dfrac{5x}{x^2} = \dfrac{5}{x}$$ | it settles towards 0: horizontal asymptote $$y = 0$$ |
| Equal | $$\dfrac{2x^2 - 1}{x^2 + 1}$$ | $$\dfrac{2x^2}{x^2} = 2$$ | it settles towards 2: horizontal asymptote $$y = 2$$ |
| The top is higher | $$\dfrac{x^3}{x^2 + 1}$$ | $$\dfrac{x^3}{x^2} = x$$ | it grows without bound: no horizontal asymptote |

In the middle case the asymptote is the ratio of the two leading coefficients. Test all three at $$x = 100$$: the first gives 0.049995 where $$\frac{5}{x}$$ gives 0.05, the second gives 1.9997, and the third gives 99.99 where x is 100.

{% include figure.html name="ratio-far" caption="The three cases. The bottom wins and the curve dies away, the degrees are equal and the curve settles at the ratio of the leading coefficients, or the top wins and the curve grows." %}

Two warnings belong here.

- **A horizontal asymptote describes the two far ends, and nothing else.** In between, the graph may cross it. The first curve in the figure crosses its asymptote $$y = 0$$ at the origin. Only a vertical asymptote can never be crossed.
- **"Far out" can be very far.** If the lower terms carry large numbers, the leading terms take over late. Problem 2 has a case in which $$x = 1{,}000$$ is not far enough.

### Step 5: Holes

What happens where the top and the bottom are zero at the same place? Take

$$f(x) = \frac{x^2 - 4}{x - 2}$$

At $$x = 2$$ the formula reads $$\frac{0}{0}$$, which has no value. The number 2 is not in the domain. Now factor the top:

$$f(x) = \frac{(x - 2)(x + 2)}{x - 2}$$

For every x other than 2, the factor $$(x - 2)$$ is a number that is not zero, and a number divided by itself is 1. So

$$f(x) = x + 2 \qquad \text{for } x \neq 2$$

The graph is the straight line $$y = x + 2$$ with one point taken out, the point $$(2, 4)$$. Such a missing point is called a **hole**, and it is drawn as an open circle. Nothing shoots off. Close to 2 the values are close to 4, on both sides.

Compare $$g(x) = \dfrac{x^2 - 3}{x - 2}$$. At 2 its top is 1, not 0, so Step 2 applies and the graph has a vertical asymptote. The two formulas differ by 1 in the top, and near 2 their graphs have nothing in common.

{% include figure.html name="ratio-hole" caption="The same bottom, two different tops. Where the top is zero as well, the graph only loses a point. Where it is not, the graph breaks apart." %}

**To tell which you have, factor the top and the bottom and cancel.**

- If the factor $$(x - r)$$ disappears from the bottom completely, the graph has a **hole** at $$x = r$$. Its height is the value of the cancelled formula at r.
- If a factor $$(x - r)$$ is left in the bottom after cancelling, the graph has a **vertical asymptote** at r. For example $$\dfrac{x - 2}{(x - 2)^2} = \dfrac{1}{x - 2}$$ for $$x \neq 2$$.

Two remarks about holes.

- The cancelled formula and the original are not the same function, because their domains differ ([lesson 3.1](/math/functions/what-a-function-is/)). Always write the "for $$x \neq r$$" next to the cancelled formula.
- $$\frac{0}{0}$$ is not 0, not 1 and not infinity. It tells you that the formula is silent at this place, and that you have to look next to it. Example 3 is about a question in which looking next to it is the whole point.

### Step 6: One fraction, moved and stretched

Take $$f(x) = \dfrac{2x + 1}{x - 3}$$. Rewrite the top so that the bottom appears in it: $$2x + 1 = 2\,(x - 3) + 7$$. Then split the fraction.

$$f(x) = \frac{2\,(x - 3) + 7}{x - 3} = 2 + \frac{7}{x - 3}$$

In the language of lesson 3.3 this is the graph of $$\frac{1}{x}$$, stretched by 7, moved 3 to the right and 2 up. The vertical asymptote is $$x = 3$$ and the horizontal one is $$y = 2$$. Both can be read off the first form as well: the bottom is zero at 3, and the ratio of the leading coefficients is $$\frac{2}{1}$$.

The second form shows one thing more: how far the function is from its horizontal asymptote. It is $$\frac{7}{x - 3}$$ away from 2, exactly. At $$x = 10$$ that is 1, at $$x = 73$$ it is 0.1, and at $$x = 703$$ it is 0.01. For $$x > 3$$ the distance is positive, so the right branch lies above the asymptote, and the left branch lies below it.

Every function of the form "line over line" can be rewritten like this (problem 12). Unless the top is only a multiple of the bottom, as in $$\frac{2x + 4}{x + 2}$$, the result always has the same shape:

$$y = \frac{a}{x - h} + k$$

{% include viz.html type="function-plot" family="rational" caption="Move h and k, and the two dashed lines carry the curve with them. Change a, and the branches move away from the corner or closer to it. Make a negative, and they change to the other two corners." %}

### Step 7: Curves that level off

Many quantities grow quickly at first and then level off: the members of the library in lesson 3.6, a skill with practice, the speed of a chemical reaction when you add more of the starting material. The simplest function that behaves like this is a rational one:

$$y = \frac{a\,x}{x + b} \qquad \text{for } x \ge 0, \text{ with } a > 0 \text{ and } b > 0$$

It is called a **saturation curve**. Four facts can be read off the formula.

1. **It starts at 0.** Put in $$x = 0$$.
2. **It levels off at a.** The degrees are equal and the ratio of the leading coefficients is $$\frac{a}{1}$$. The curve never reaches a: $$\frac{ax}{x + b} = a$$ would need $$x = x + b$$.
3. **It is at half of a when $$x = b$$.** Put in $$x = b$$: $$\frac{ab}{2b} = \frac{a}{2}$$. That is what b means, and it is the easiest way to find b on a graph.
4. **It starts as a straight line.** While x is much smaller than b, the bottom is nearly b, and $$y \approx \frac{a}{b}\,x$$: a line through the origin with the slope $$\frac{a}{b}$$.

{% include figure.html name="ratio-saturation" caption="A saturation curve. At first it follows a straight line, at the end it follows a constant, and b marks the place where it is halfway up." %}

So the curve has two regimes. For small x the output is proportional to the input, and doubling the input doubles the output. For large x the output hardly responds to the input at all. A paper that says "in the linear regime" or "at saturation" is telling you which end of this curve it is on.

How slowly does it level off? At the input x the curve has reached the share $$\frac{x}{x + b}$$ of its ceiling. Solve $$\frac{x}{x + b} = p$$ for x and you get $$x = \frac{p}{1 - p}\,b$$.

| Share of the ceiling | 50% | 75% | 90% | 95% | 99% |
| --- | --- | --- | --- | --- | --- |
| Input needed | b | 3b | 9b | 19b | 99b |

The first half costs b. The step from 90% to 99% costs 90b. Whenever a text says that such a curve "reaches" its ceiling, ask which percentage is meant.

The simplest case, $$a = 1$$ and $$b = 1$$, is $$\dfrac{x}{1 + x}$$. It maps every $$x \ge 0$$ into the interval $$[0, 1)$$: one half at 1, 0.9 at 9, and 0.99 at 99.

### Step 8: A sketch in six moves

Everything is in place to sketch a rational function from its formula.

1. **Factor** the top and the bottom. Cancel common factors and note each **hole**.
2. **Vertical asymptotes:** the zeros of what is left of the bottom, each with its multiplicity.
3. **Zeros:** the zeros of what is left of the top, except where move 1 found a hole. Add the **value at 0** if 0 is in the domain.
4. **Far out:** compare the degrees.
5. **Signs:** the zeros, the vertical asymptotes and the holes cut the number line into pieces. One test value per piece. (At a hole the sign can change only if the hole lies on the x-axis, as in problem 1(e).)
6. **Join up.** Each branch has to agree with the signs, run along its vertical asymptotes on the correct side, and settle into the far behaviour at the two ends.

One extra question is often worth a line: does the graph cross its horizontal asymptote $$y = k$$? Solve $$f(x) = k$$ and see.

As with polynomials, the sketch promises hills and valleys without placing them. Their exact positions wait for Stage 9, and a small table gets you close enough until then.

## Why it works

**Why the graph shoots off at a zero of the bottom.** One divided by a small number is a large number: if $$\lvert x - r \rvert$$ is less than 0.001, then $$\frac{1}{\lvert x - r \rvert}$$ is more than 1,000, and any bound you name is beaten by an x that is close enough to r. Near r the top stays close to the number $$p(r)$$, which is not zero, and the other factors of the bottom stay close to a number that is not zero. So the whole function behaves like a constant times $$\frac{1}{(x - r)^m}$$, where m is the multiplicity.

**Why the leading terms decide far out.** Divide the top and the bottom by the highest power of x that occurs in the bottom. That changes nothing in the value of the fraction.

$$\frac{3x^2 + 5}{2x^2 - x} = \frac{3 + \dfrac{5}{x^2}}{2 - \dfrac{1}{x}}$$

For large $$\lvert x \rvert$$ the two small fractions are as close to 0 as you like, so the whole expression is as close to $$\frac{3}{2}$$ as you like. At $$x = 1{,}000$$ it is 1.50075. If the bottom has the higher degree, the same division leaves only small fractions on top, and the function goes to 0. If the top has the higher degree, a power of x is left over on top, and the function grows.

**Why cancelling is allowed everywhere except at one place.** For $$x \neq r$$ the factor $$(x - r)$$ is a number other than 0, and dividing the top and the bottom by the same number other than 0 does not change a fraction. So the original and the cancelled formula give the same value at every such x. At $$x = r$$ the original gives nothing, whatever the cancelled formula does. The graphs agree everywhere except above r.

**Why a sign can only change at a mark.** The sign of a fraction is fixed by the signs of its top and its bottom. Each of them is a polynomial, and by lesson 3.6 a polynomial keeps its sign between two neighbouring zeros. The zeros of the top are the zeros of the function, and the zeros of the bottom are the asymptotes or the holes.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Everything comes from $$\frac{1}{x}$$: a small bottom makes a large value, and a large bottom makes a small one. A zero of the bottom alone gives an asymptote, a zero of the top alone gives a zero, and a zero of both needs factoring before you say anything. Far out, keep the leading terms only. If you forget which case gives which asymptote, put in $$x = 1{,}000$$. If you forget what b means in a saturation curve, put in $$x = b$$.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A sketch from the formula

Sketch the graph of $$f(x) = \dfrac{x^2 - 4}{x^2 - 2x - 3}$$.

**Asked.** A sketch that shows the holes, the asymptotes, the zeros, the value at 0, the signs and the far ends.

**Plan.** The six moves of Step 8, in order. Then ask whether the graph crosses its horizontal asymptote.

**Work.**

*1. Factor.* $$f(x) = \dfrac{(x - 2)(x + 2)}{(x - 3)(x + 1)}$$. No factor occurs on both sides, so nothing cancels and there are no holes.

*2. Vertical asymptotes.* $$x = -1$$ and $$x = 3$$. Both zeros of the bottom are simple, so at each of them the two sides go opposite ways.

*3. Zeros and the value at 0.* The zeros are −2 and 2. $$f(0) = \frac{-4}{-3} = \frac{4}{3}$$.

*4. Far out.* The degrees are equal, and both leading coefficients are 1. The horizontal asymptote is $$y = 1$$.

*5. Signs.* Four marks, −2, −1, 2 and 3, make five pieces.

| Piece | $$x < -2$$ | $$-2 < x < -1$$ | $$-1 < x < 2$$ | $$2 < x < 3$$ | $$x > 3$$ |
| --- | --- | --- | --- | --- | --- |
| Test value | $$f(-3) = \frac{5}{12}$$ | $$f(-1.5) \approx -0.78$$ | $$f(0) = \frac{4}{3}$$ | $$f(2.5) \approx -1.29$$ | $$f(4) = 2.4$$ |
| Sign | + | − | + | − | + |

*6. Join up.* Read the chart from left to right.

- Far left the graph is near $$y = 1$$. It is positive up to the zero at −2 and negative after it, so it runs down along the asymptote $$x = -1$$.
- Just right of −1 the sign is plus, so the middle branch comes down from far above. It passes $$\left(0, \frac{4}{3}\right)$$, crosses the axis at 2, is negative after that, and runs down along $$x = 3$$.
- Just right of 3 the sign is plus. The right branch comes down from far above and settles towards $$y = 1$$.

*Does it cross $$y = 1$$?* Solve $$f(x) = 1$$: $$x^2 - 4 = x^2 - 2x - 3$$, so $$2x = 1$$ and $$x = 0.5$$. The graph crosses its horizontal asymptote once, at $$(0.5, 1)$$, on the middle branch.

{% include figure.html name="ratio-sketch" caption="The sketch. Three branches, separated by the two vertical asymptotes. The middle branch crosses the horizontal asymptote, and the two outer branches settle towards it." %}

**Close.** *From which side do the outer branches come in?* $$f(10) = \frac{96}{77} \approx 1.25$$, so the right branch is above 1. $$f(-10) = \frac{96}{117} \approx 0.82$$, so the left branch is below 1. *Does the crossing make sense?* The middle branch comes from far above and leaves far below, so it has to pass every height once at least, the height 1 and the height 0 among them. It does, at 0.5 and at 2.

The graph has no holes, the vertical asymptotes $$x = -1$$ and $$x = 3$$, the horizontal asymptote $$y = 1$$, the zeros −2 and 2, and it passes through $$\left(0, \frac{4}{3}\right)$$. It crosses its horizontal asymptote at $$x = 0.5$$.

### Example 2: A drink that never gets to 80 per cent

A canteen has 10 litres of a fruit drink that is 20% juice. To make it stronger, the cook stirs in x litres of a concentrate that is 80% juice.

(a) Find a formula for the share of juice in the drink, $$c(x)$$. (b) How much concentrate makes it 50% juice? How much makes it 70%? (c) Can the drink reach 80%? (d) The formula has a zero and a vertical asymptote. Where are they, and what do they mean for the canteen?

**Asked.** A formula, two amounts, a yes or no with a reason, and a judgement about the domain.

**Plan.** A share is a part divided by the whole. Count the litres of juice and the litres of drink separately, and divide. Then use Steps 2 to 6 on the result.

<details class="check" markdown="1">
<summary>Your move: the formula, (a). Then open.</summary>

Juice: the 10 litres hold $$0.2 \times 10 = 2$$ litres, and the concentrate brings $$0.8x$$. Drink: $$10 + x$$ litres.

$$c(x) = \frac{2 + 0.8x}{10 + x} \qquad \text{for } x \ge 0$$

Test it with nothing added: $$c(0) = \frac{2}{10} = 0.2$$.

</details>

<details class="check" markdown="1">
<summary>Your move: the two amounts, (b). Then open.</summary>

*50%.* $$\frac{2 + 0.8x}{10 + x} = 0.5$$. Multiply by the bottom, which is positive for $$x \ge 0$$: $$2 + 0.8x = 5 + 0.5x$$, so $$0.3x = 3$$ and $$x = 10$$ litres.

*70%.* $$2 + 0.8x = 7 + 0.7x$$, so $$0.1x = 5$$ and $$x = 50$$ litres.

The first 30 points cost 10 litres. The next 20 points cost 40 litres more.

</details>

<details class="check" markdown="1">
<summary>Your move: can it reach 80%, (c)? Then open.</summary>

No. Far out, the function behaves like the ratio of the leading terms, $$\frac{0.8x}{x} = 0.8$$. That is a horizontal asymptote, and this one is never reached: $$2 + 0.8x = 8 + 0.8x$$ would need $$2 = 8$$.

The form of Step 6 shows how far away the drink stays. $$2 + 0.8x = 0.8\,(10 + x) - 6$$, so

$$c(x) = 0.8 - \frac{6}{10 + x}$$

The share is always $$\frac{6}{10 + x}$$ below 0.8. To come within one point, 79%, you need $$\frac{6}{10 + x} = 0.01$$, which is $$x = 590$$ litres.

It makes sense without the formula as well. A mix of a 20% drink and an 80% drink lies between 20% and 80%, and the ten weak litres never go away.

</details>

<details class="check" markdown="1">
<summary>Your move: the zero and the vertical asymptote, (d). Then open.</summary>

The top is zero at $$x = -2.5$$, and the bottom is zero at $$x = -10$$. Both are negative amounts of concentrate. You cannot add a negative amount, and taking drink out of the pot does not change its share of juice at all. So neither of them means anything. The domain in the situation is $$x \ge 0$$, and on it the function has no zero and no vertical asymptote.

</details>

{% include figure.html name="ratio-mix" caption="The share of juice against the litres of concentrate. The first litres do most of the work." %}

**Close.** *Put the answers back in:* $$c(10) = \frac{10}{20} = 0.5$$ and $$c(50) = \frac{42}{60} = 0.7$$. *Sense:* every value lies between 0.2 and 0.8, as a mixture must.

The share is $$c(x) = \frac{2 + 0.8x}{10 + x}$$. Ten litres of concentrate give 50% and fifty litres give 70%. The drink comes as close to 80% as you like and never gets there. The zero and the vertical asymptote lie at negative amounts and have no meaning.

### Example 3: The speed at one instant

A stone is dropped from a bridge, 60 metres above a river. After t seconds it has fallen $$s(t) = 4.9\,t^2$$ metres. How fast is it moving exactly 2 seconds after it was let go?

A speed is a distance divided by a time. Between second 2 and second t the stone falls $$s(t) - s(2)$$ metres in $$t - 2$$ seconds, so its average speed over that stretch is

$$A(t) = \frac{4.9\,t^2 - 19.6}{t - 2}$$

The question asks about one instant, so put in $$t = 2$$: in no time at all the stone falls no distance, and $$A(2) = \frac{0}{0}$$. Two students discuss what that means.

- Sam: "Zero divided by anything is zero. At that instant the stone is not moving."
- Kim: "You cannot divide by zero. So there is no such thing as the speed at an instant, only average speeds."

Who is right, and how fast is the stone?

Here is the plan. Work it before you open the solution.

**Plan.** A is a rational function, and 2 is a zero of its bottom. Find out which kind of gap it is, a hole or an asymptote, by factoring. Then look at the values next to the gap.

<details class="check" markdown="1">
<summary>Solution</summary>

Factor the top: $$4.9\,t^2 - 19.6 = 4.9\,(t^2 - 4) = 4.9\,(t - 2)(t + 2)$$. The factor $$(t - 2)$$ cancels completely.

$$A(t) = 4.9\,(t + 2) \qquad \text{for } t \neq 2$$

The gap is a hole, at the height $$4.9 \times 4 = 19.6$$. Now look at the average speeds over shorter and shorter stretches that begin or end at second 2.

| t | 3 | 2.5 | 2.1 | 2.01 | 1.99 | 1.9 |
| --- | --- | --- | --- | --- | --- | --- |
| $$A(t)$$ in m/s | 24.5 | 22.05 | 20.09 | 19.649 | 19.551 | 19.11 |

They close in on 19.6 from both sides. That number is what "the speed at second 2" means: the value that the average speeds settle on as the stretch of time shrinks. It is the height of the hole.

{% include figure.html name="ratio-speed" caption="The average speed between second 2 and second t. The formula has no value at t = 2, and the graph leaves no doubt about which value belongs there." %}

**The wrong turn.** Sam treats $$\frac{0}{0}$$ as the number 0. Kim is right that $$A(2)$$ does not exist, and then stops too early. Both read a formula at the one place where it is silent, when the answer is in what the formula says next to that place.

*How to notice:* Sam's answer fails a test of sense. Between 1.99 s and 2.01 s the stone falls $$4.9 \times (2.01^2 - 1.99^2) = 0.392$$ metres. Something that moves 39 cm in a fiftieth of a second is not standing still in the middle of it. Kim's answer fails a different test: the speedometer of a car shows a number at every instant, so a speed at an instant must mean something. Whenever a formula gives $$\frac{0}{0}$$, do not assign it a value and do not give up. Factor, cancel, and see whether the nearby values agree.

**Check.** Physics gives the speed of a falling body as 9.8 metres per second for every second of the fall. After 2 seconds that is $$9.8 \times 2 = 19.6$$ m/s.

**Answer:** neither. $$A(2)$$ has no value, but the average speeds over shorter and shorter stretches settle on 19.6 m/s, and that is the speed of the stone 2 seconds after it was let go.

</details>

This example is the door to calculus. "The value that the nearby values settle on" is called a limit, and Stage 8 is about it. The speed at an instant, found as the limit of average speeds, is called a derivative, and Stage 9 is about that. Every derivative begins as a fraction that reads $$\frac{0}{0}$$ at the one place you care about. When the fraction is a rational function, factoring and cancelling fills the hole, as it did here. For other functions Stage 8 has other tools.

## What people get wrong

- **Calling every zero of the bottom a vertical asymptote.** If the top is zero there too, it may be a hole. *How to notice:* put the number into the top before you say anything.
- **Cancelling and forgetting the hole.** $$\frac{x^2 - 4}{x - 2}$$ is not the function $$x + 2$$. *How to notice:* compare the domains. The cancelled formula accepts a number that the original refuses.
- **Cancelling terms instead of factors.** $$\frac{x + 3}{x + 5}$$ is not $$\frac{3}{5}$$. Only a factor of the whole top and of the whole bottom may be cancelled. *How to notice:* put in a number. At $$x = 1$$ the fraction is $$\frac{4}{6}$$.
- **Reading zeros off the bottom or asymptotes off the top.** *How to notice:* put the number you found back into the formula. At a zero the value has to come out as 0. At an asymptote you have to find yourself dividing by 0.
- **Believing that a graph can never cross an asymptote.** That is true of a vertical one and false of a horizontal one. *How to notice:* solve $$f(x) = k$$. Example 1 found a crossing.
- **"Putting in infinity".** $$\frac{\infty}{\infty}$$ is not a number, and it is not 1. *How to notice:* you wrote the sign ∞ inside a calculation. Keep the leading terms, or divide the top and the bottom by a power of x.
- **Saying that a saturation curve reaches its ceiling.** *How to notice:* ask how much input 99% needs. It is 99 times the input for 50%.
- **Carrying a straight line into the neighbourhood of an asymptote.** That was the manager's mistake. *How to notice:* ask what limits the system. Close to a limit, small changes of the input have large effects.
- **Multiplying an inequality by a bottom of unknown sign.** *How to notice:* test your answer with one number from each piece of the sign chart.

## Your turn

Thirteen problems. Factor first, every time, and write down where the function is not defined before you do anything else.

### Warm-up

**1.** For each function give the domain, the zeros, the vertical asymptotes and the holes. (a) $$\dfrac{x^2 - 9}{x - 3}$$ (b) $$\dfrac{5}{x^2 + 1}$$ (c) $$\dfrac{x + 2}{x^2 - 4}$$ (d) $$\dfrac{x}{x^2 - 5x + 6}$$ (e) $$\dfrac{x^2 - 2x + 1}{x - 1}$$ (f) $$\dfrac{x - 1}{x^2 - 2x + 1}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\frac{(x - 3)(x + 3)}{x - 3} = x + 3$$ for $$x \neq 3$$. Domain: all x except 3. Zero: −3. No vertical asymptote. Hole at $$(3, 6)$$.

(b) The bottom is at least 1 and never zero. Domain: all real numbers. The top is never zero, so there are no zeros. No vertical asymptotes and no holes.

(c) $$\frac{x + 2}{(x - 2)(x + 2)} = \frac{1}{x - 2}$$ for $$x \neq -2$$. Domain: all x except −2 and 2. No zeros. Vertical asymptote $$x = 2$$. Hole at $$\left(-2, -\frac{1}{4}\right)$$.

(d) $$\frac{x}{(x - 2)(x - 3)}$$. Nothing cancels. Domain: all x except 2 and 3. Zero: 0. Vertical asymptotes $$x = 2$$ and $$x = 3$$. No holes.

(e) $$\frac{(x - 1)^2}{x - 1} = x - 1$$ for $$x \neq 1$$. Domain: all x except 1. Hole at $$(1, 0)$$. The cancelled formula is zero at 1, but 1 is not in the domain, so the function has no zeros. The hole sits on the x-axis.

(f) $$\frac{x - 1}{(x - 1)^2} = \frac{1}{x - 1}$$ for $$x \neq 1$$. One factor is left in the bottom. Domain: all x except 1. No zeros. Vertical asymptote $$x = 1$$. No holes.

**Check.** Look next to each gap. (c) at $$x = -2.01$$: $$\frac{-0.01}{0.0401} \approx -0.249$$, close to $$-\frac{1}{4}$$: a hole. (f) at $$x = 1.01$$: $$\frac{0.01}{0.0001} = 100$$: an asymptote.

**Answer:** (a) $$x \neq 3$$, zero −3, hole $$(3, 6)$$. (b) all real numbers, nothing else. (c) $$x \neq \pm 2$$, asymptote $$x = 2$$, hole $$\left(-2, -\frac{1}{4}\right)$$. (d) $$x \neq 2, 3$$, zero 0, asymptotes $$x = 2$$ and $$x = 3$$. (e) $$x \neq 1$$, hole $$(1, 0)$$, no zeros. (f) $$x \neq 1$$, asymptote $$x = 1$$.

</details>

**2.** What does each function do far out? Then compute $$f(1{,}000)$$ and say whether 1,000 is far enough out to show it. (a) $$\dfrac{4x - 1}{2x + 7}$$ (b) $$\dfrac{x + 5}{x^2 - 1}$$ (c) $$\dfrac{3x^2 - x}{5 - x^2}$$ (d) $$\dfrac{x^3 + 1}{x^2 + 1}$$ (e) $$\dfrac{(2x - 1)(x + 3)}{(x + 1)(4x - 5)}$$ (f) $$\dfrac{7 - 2x^3}{x^3 + 100x^2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Equal degrees: $$\frac{4x}{2x} = 2$$. Horizontal asymptote $$y = 2$$. $$f(1{,}000) = \frac{3{,}999}{2{,}007} \approx 1.993$$. Far enough.

(b) The bottom is higher: $$\frac{x}{x^2} = \frac{1}{x}$$. Horizontal asymptote $$y = 0$$. $$f(1{,}000) \approx 0.001$$. Far enough.

(c) Equal degrees: $$\frac{3x^2}{-x^2} = -3$$. Horizontal asymptote $$y = -3$$. $$f(1{,}000) \approx -2.999$$. Far enough.

(d) The top is higher: $$\frac{x^3}{x^2} = x$$. No horizontal asymptote. The function grows without bound on the right and falls without bound on the left, close to the line $$y = x$$. $$f(1{,}000) \approx 999.999$$. Far enough.

(e) The leading term of the top is $$2x \cdot x = 2x^2$$ and that of the bottom is $$x \cdot 4x = 4x^2$$. Horizontal asymptote $$y = \frac{1}{2}$$. $$f(1{,}000) \approx 0.501$$. Far enough.

(f) Equal degrees: $$\frac{-2x^3}{x^3} = -2$$. Horizontal asymptote $$y = -2$$. But $$f(1{,}000) = \frac{-1{,}999{,}999{,}993}{1{,}100{,}000{,}000} \approx -1.818$$. Not far enough. The bottom is $$x^3\left(1 + \frac{100}{x}\right)$$, and at $$x = 1{,}000$$ the bracket is still 1.1. It needs an x that is much larger than 100: $$f(100{,}000) \approx -1.998$$.

**Check.** In (f), at $$x = 100$$ the two terms of the bottom are equal, $$100^3 = 100 \times 100^2$$, and the value is close to $$\frac{-2}{2} = -1$$. The function is only halfway to its asymptote there.

**Answer:** (a) towards 2. (b) towards 0. (c) towards −3. (d) no horizontal asymptote, it behaves like x. (e) towards $$\frac{1}{2}$$. (f) towards −2, but at 1,000 it is only at −1.818.

</details>

**3.** Rewrite each function in the form $$k + \dfrac{A}{x - h}$$. Give both asymptotes, and say how the graph comes from that of $$\frac{1}{x}$$. (a) $$\dfrac{3x + 5}{x + 1}$$ (b) $$\dfrac{x}{x + 1}$$ (c) $$\dfrac{3 - 4x}{x + 2}$$ (d) $$\dfrac{2x - 2}{2x + 1}$$

<details class="check" markdown="1">
<summary>Solution</summary>

Make the bottom appear in the top, then split.

(a) $$3x + 5 = 3\,(x + 1) + 2$$, so $$f(x) = 3 + \dfrac{2}{x + 1}$$. Asymptotes $$x = -1$$ and $$y = 3$$. Stretched by 2, moved 1 to the left and 3 up.

(b) $$x = (x + 1) - 1$$, so $$f(x) = 1 - \dfrac{1}{x + 1}$$. Asymptotes $$x = -1$$ and $$y = 1$$. Turned upside down, moved 1 to the left and 1 up.

(c) $$3 - 4x = -4\,(x + 2) + 11$$, so $$f(x) = -4 + \dfrac{11}{x + 2}$$. Asymptotes $$x = -2$$ and $$y = -4$$. Stretched by 11, moved 2 to the left and 4 down.

(d) $$2x - 2 = (2x + 1) - 3$$, so $$f(x) = 1 - \dfrac{3}{2x + 1} = 1 - \dfrac{1.5}{x + 0.5}$$. Asymptotes $$x = -0.5$$ and $$y = 1$$. Stretched by 1.5 and turned upside down, moved 0.5 to the left and 1 up.

**Check.** Put $$x = 0$$ into both forms. (a) $$5$$ and $$3 + 2$$. (b) $$0$$ and $$1 - 1$$. (c) $$1.5$$ and $$-4 + 5.5$$. (d) $$-2$$ and $$1 - 3$$. The horizontal asymptotes also agree with the ratios of the leading coefficients: 3, 1, −4 and $$\frac{2}{2}$$.

**Answer:** (a) $$3 + \frac{2}{x + 1}$$. (b) $$1 - \frac{1}{x + 1}$$. (c) $$-4 + \frac{11}{x + 2}$$. (d) $$1 - \frac{1.5}{x + 0.5}$$.

</details>

**4.** Sketch the graph of $$f(x) = \dfrac{2x}{x^2 - 1}$$ with the six moves. Does the graph cross its horizontal asymptote? For which x is $$f(x) \le 0$$?

<details class="check" markdown="1">
<summary>Solution</summary>

*1. Factor.* $$\dfrac{2x}{(x - 1)(x + 1)}$$. Nothing cancels: no holes.

*2. Vertical asymptotes.* $$x = -1$$ and $$x = 1$$, both simple.

*3. Zeros and the value at 0.* The only zero is 0, and so $$f(0) = 0$$.

*4. Far out.* The bottom has the higher degree: $$\frac{2x}{x^2} = \frac{2}{x}$$. Horizontal asymptote $$y = 0$$.

*5. Signs.* The marks −1, 0 and 1 make four pieces.

| Piece | $$x < -1$$ | $$-1 < x < 0$$ | $$0 < x < 1$$ | $$x > 1$$ |
| --- | --- | --- | --- | --- |
| Test value | $$f(-2) = -\frac{4}{3}$$ | $$f(-0.5) = \frac{4}{3}$$ | $$f(0.5) = -\frac{4}{3}$$ | $$f(2) = \frac{4}{3}$$ |
| Sign | − | + | − | + |

*6. Join up.* Far left the graph lies just below the x-axis and runs down along $$x = -1$$. The middle branch comes down from far above at −1, passes through the origin, and runs down along $$x = 1$$. The right branch comes down from far above at 1 and settles towards the x-axis from above.

*The crossing.* $$f(x) = 0$$ at $$x = 0$$. The graph crosses its horizontal asymptote at the origin.

*The inequality.* The chart shows a minus for $$x < -1$$ and for $$0 < x < 1$$. The sign ≤ also lets in the places where f is 0, so the zero 0 joins them. The marks −1 and 1 stay out, because f has no value there. So $$f(x) \le 0$$ for $$x < -1$$ or $$0 \le x < 1$$. Multiplying by the bottom would have given $$2x \le 0$$, which is wrong on two of the four pieces.

{% include figure.html name="ratio-sketch-4" caption="The sketch for problem 4." %}

**Check.** The test values come in pairs: $$f(-x) = \frac{-2x}{x^2 - 1} = -f(x)$$. The function is odd, as lesson 3.6 called it, so the graph must look the same after half a turn about the origin. The sketch does.

**Answer:** three branches, with the vertical asymptotes $$x = -1$$ and $$x = 1$$, the horizontal asymptote $$y = 0$$, and one zero at 0. The graph crosses its horizontal asymptote at the origin. $$f(x) \le 0$$ holds for $$x < -1$$ or $$0 \le x < 1$$.

</details>

**5.** The graph below belongs to a function of the form $$k + \dfrac{A}{x - h}$$. Find its formula, and write it as one fraction too.

{% include figure.html name="ratio-find" caption="The graph for problem 5. Its asymptotes are x = −1 and y = 2. It passes through (1, 0) and (0, −2)." %}

<details class="check" markdown="1">
<summary>Solution</summary>

The vertical asymptote gives $$h = -1$$, and the horizontal one gives $$k = 2$$. So $$f(x) = 2 + \dfrac{A}{x + 1}$$.

One point finds A. Use the zero: $$0 = 2 + \frac{A}{2}$$, so $$A = -4$$.

$$f(x) = 2 - \frac{4}{x + 1} = \frac{2\,(x + 1) - 4}{x + 1} = \frac{2x - 2}{x + 1}$$

**Check.** The second point was not used: $$f(0) = 2 - 4 = -2$$. It fits. The sign of A fits as well: with a negative A the right branch lies below the horizontal asymptote, as in the figure.

**Answer:** $$f(x) = 2 - \dfrac{4}{x + 1} = \dfrac{2x - 2}{x + 1}$$.

</details>

**6.** Two formulas differ by 1 in one place:

$$g(x) = \frac{x^2 + x - 6}{x - 2} \qquad h(x) = \frac{x^2 + x - 5}{x - 2}$$

(a) Compute both at 1.9, 1.99, 2.01 and 2.1. (b) Explain the difference with a factoring. (c) Write h as g plus one more term.

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| x | 1.9 | 1.99 | 2.01 | 2.1 |
| --- | --- | --- | --- | --- |
| $$g(x)$$ | 4.9 | 4.99 | 5.01 | 5.1 |
| $$h(x)$$ | −5.1 | −95.01 | 105.01 | 15.1 |

(b) $$x^2 + x - 6 = (x - 2)(x + 3)$$. The top of g is zero at 2, the factor cancels, and $$g(x) = x + 3$$ for $$x \neq 2$$: a line with a hole at $$(2, 5)$$. The top of h is 1 at $$x = 2$$, so nothing cancels, and h has the vertical asymptote $$x = 2$$.

(c) The top of h is the top of g plus 1.

$$\begin{aligned} &h(x) = \frac{(x^2 + x - 6) + 1}{x - 2} = x + 3 + \frac{1}{x - 2} \\[4pt] &\text{for } x \neq 2 \end{aligned}$$

So h is the line of g with a copy of $$\frac{1}{x}$$ added at 2.

**Check.** By (c), $$h(2.01) = 5.01 + \frac{1}{0.01} = 105.01$$ and $$h(1.9) = 4.9 - 10 = -5.1$$, as in the table.

**Answer:** g has a hole at $$(2, 5)$$ and stays near 5. h has a vertical asymptote at 2. The two differ by $$\frac{1}{x - 2}$$, which is small everywhere except near 2.

</details>

A hole is fragile. It needs the top to be zero at exactly the same place as the bottom. If the 6 in g were a measured number with the smallest error in it, the hole would turn into an asymptote.

### In the wild

**7.** A learner's typing speed after x weeks of daily practice is modelled by $$w(x) = \dfrac{80x}{x + 6}$$ words per minute.

(a) Which speed does the model say she will never pass? (b) When is she at half of it? (c) How fast is she after 12 weeks? (d) When does she reach 90% of the ceiling? (e) After 12 weeks she says: "Twelve weeks brought me to 53 words. So after 24 weeks I shall be at 107." What is wrong, and what does the model say? (f) By how much does her speed grow per week at the very start?

<details class="check" markdown="1">
<summary>Solution</summary>

This is the saturation curve $$\frac{ax}{x + b}$$ with $$a = 80$$ and $$b = 6$$.

(a) The ceiling is $$a = 80$$ words per minute.

(b) At $$x = b = 6$$ weeks: $$w(6) = \frac{480}{12} = 40$$.

(c) $$w(12) = \frac{960}{18} \approx 53.3$$ words per minute.

(d) 90% is reached at $$x = 9b = 54$$ weeks: $$w(54) = \frac{4{,}320}{60} = 72$$.

(e) She has treated the curve as a straight line through the origin: twice the weeks, twice the speed. That holds only at the start, while x is much smaller than 6. The model gives $$w(24) = \frac{1{,}920}{30} = 64$$. Her figure of 107 is above the ceiling of 80, which is the quickest way to see that it cannot be right.

(f) The starting slope is $$\frac{a}{b} = \frac{80}{6} \approx 13.3$$ words per minute per week.

**Check.** (f) against the formula: $$w(0.5) = \frac{40}{6.5} \approx 6.2$$, a little under $$13.3 \times 0.5 = 6.7$$. The line is a fair guide for the first days and already too high after half a week.

**Answer:** (a) 80 words per minute. (b) After 6 weeks. (c) About 53 words per minute. (d) After 54 weeks. (e) Doubling the time does not double the speed on a curve that levels off. The model says 64. (f) About 13 words per minute per week.

</details>

**8.** A leaf takes up carbon dioxide at a rate P that depends on the brightness I of the light. A biologist uses the model $$P(I) = \dfrac{a\,I}{I + b}$$ and measures $$P = 8$$ at $$I = 100$$ and $$P = 18$$ at $$I = 600$$. On the scale used, full sunlight is $$I = 2{,}000$$.

(a) Find a and b. (b) What rate does the model give for full sunlight? (c) A grower thinks of doubling the light in a greenhouse from 600 to 1,200. By how many per cent does the rate grow? (d) A second biologist has only the first measurement. Can a and b be found from it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each measurement gives an equation. Multiply each by its bottom.

$$8\,(100 + b) = 100a \qquad\qquad 18\,(600 + b) = 600a$$

Six times the first equation is $$4{,}800 + 48b = 600a$$. Set it equal to the second: $$4{,}800 + 48b = 10{,}800 + 18b$$, so $$30b = 6{,}000$$ and $$b = 200$$. Then $$100a = 8 \times 300$$, so $$a = 24$$.

(b) $$P(2{,}000) = \frac{48{,}000}{2{,}200} \approx 21.8$$.

(c) $$P(1{,}200) = \frac{28{,}800}{1{,}400} \approx 20.6$$. From 18 that is a gain of about 14%, for 100% more light.

(d) No. One measurement gives one equation, $$8\,(100 + b) = 100a$$, for two unknowns. $$a = 24$$ with $$b = 200$$ fits it, and so does $$a = 16$$ with $$b = 100$$, since $$\frac{16 \times 100}{200} = 8$$. The two curves pass through the same point and level off at different heights, 24 and 16.

**Check.** The second measurement: $$\frac{24 \times 600}{800} = 18$$. And b should be the brightness at half of the ceiling: $$P(200) = \frac{4{,}800}{400} = 12$$, which is half of 24.

**Answer:** (a) $$a = 24$$ and $$b = 200$$. (b) About 21.8, which is 91% of the ceiling. (c) About 14%. (d) It cannot be decided. One point does not fix a curve with two parameters.

</details>

**9.** A camera lens with the focal length 50 mm makes a sharp image of an object that is u millimetres in front of it at the distance v millimetres behind it, where $$\dfrac{1}{u} + \dfrac{1}{v} = \dfrac{1}{50}$$.

(a) Solve for v, and write the result in the form $$k + \dfrac{A}{u - h}$$. (b) Find v for objects at 100 mm, 150 mm, 1 m and 5 m. (c) What are the two asymptotes, and what does each one say about taking photographs? (d) The lens can be moved at most 6.25 mm away from the position in which very distant objects are sharp. How close can an object be and still be sharp? (e) What does the formula give for $$u = 25$$, and what could that mean?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\frac{1}{v} = \frac{1}{50} - \frac{1}{u} = \frac{u - 50}{50u}$$. Turn both sides upside down:

$$v(u) = \frac{50u}{u - 50}$$

The top is $$50u = 50\,(u - 50) + 2{,}500$$, so $$v(u) = 50 + \dfrac{2{,}500}{u - 50}$$.

(b) $$v(100) = 50 + 50 = 100$$ mm. $$v(150) = 50 + 25 = 75$$ mm. $$v(1{,}000) = 50 + \frac{2{,}500}{950} \approx 52.6$$ mm. $$v(5{,}000) = 50 + \frac{2{,}500}{4{,}950} \approx 50.5$$ mm.

(c) *Horizontal, $$v = 50$$.* For objects far away the image lies at the focal length. Everything from a few metres to the horizon is sharp at almost the same position of the lens. *Vertical, $$u = 50$$.* As the object comes towards the focal length, the image moves away without bound: $$v(55) = 550$$ mm and $$v(51) = 2{,}550$$ mm. No camera is that deep.

(d) The lens may be at most $$v = 56.25$$ mm from the sensor. The distance above the asymptote is $$\frac{2{,}500}{u - 50} = 6.25$$, so $$u - 50 = 400$$ and $$u = 450$$ mm. Closer objects cannot be made sharp.

(e) $$v(25) = 50 + \frac{2{,}500}{-25} = -50$$. A negative distance behind the lens is a distance in front of it. No image forms on the sensor. The light leaves the lens as if it came from a point 50 mm in front of it, on the side of the object. That is how a magnifying glass is used: you hold the object closer than the focal length and look through the lens at an enlarged image.

**Check.** Put (b) back into the lens equation: $$\frac{1}{150} + \frac{1}{75} = \frac{1}{150} + \frac{2}{150} = \frac{1}{50}$$. And (d): $$\frac{1}{450} + \frac{1}{56.25} = \frac{1}{450} + \frac{8}{450} = \frac{1}{50}$$.

**Answer:** (a) $$v = \frac{50u}{u - 50} = 50 + \frac{2{,}500}{u - 50}$$. (b) 100 mm, 75 mm, 52.6 mm and 50.5 mm. (c) Distant objects are sharp at 50 mm, and objects near 50 mm cannot be made sharp at all. (d) 450 mm. (e) −50 mm: the image is on the object's side of the lens, as with a magnifying glass.

</details>

**10.** A student wrote five statements about $$f(x) = \dfrac{x^2 - 9}{x^2 - 2x - 3}$$. Judge each one: right, wrong, or right with a wrong reason.

1. "The vertical asymptotes are $$x = 3$$ and $$x = -1$$, the zeros of the bottom."
2. "The zeros are 3 and −3, the zeros of the top."
3. "The horizontal asymptote is $$y = 1$$."
4. "The graph never meets the line $$y = 1$$, because a graph cannot cross its asymptote."
5. "$$f(0) = 3$$."

<details class="check" markdown="1">
<summary>Solution</summary>

Factor first, which the student did not do.

$$f(x) = \frac{(x - 3)(x + 3)}{(x - 3)(x + 1)} = \frac{x + 3}{x + 1} \qquad \text{for } x \neq 3$$

*Statement 1 is wrong.* At $$x = 3$$ the factor cancels completely, so there is a hole. Its height is $$\frac{6}{4} = 1.5$$. The only vertical asymptote is $$x = -1$$.

*Statement 2 is wrong.* 3 is not in the domain, so it cannot be a zero. The only zero is −3.

*Statement 3 is right.* The degrees are equal and both leading coefficients are 1.

*Statement 4 is right with a wrong reason.* $$\frac{x + 3}{x + 1} = 1$$ leads to $$x + 3 = x + 1$$, which has no solution, so the graph does not meet the line. But the reason given is false in general: Example 1 and problem 4 show graphs that cross their horizontal asymptotes. Whether a graph crosses has to be found by solving the equation.

*Statement 5 is right.* $$f(0) = \frac{-9}{-3} = 3$$.

**Check.** Next to the hole: $$f(3.01) = \frac{6.01}{4.01} \approx 1.499$$. The values stay near 1.5, so it is not an asymptote.

**Answer:** 1 wrong (hole at $$(3, 1.5)$$, one asymptote at −1). 2 wrong (the only zero is −3). 3 right. 4 right, but the reason is false. 5 right.

</details>

### Stretch

**11.** Let $$f(x) = \dfrac{x^2 + 1}{x}$$.

(a) Split the fraction into two terms. What does the function behave like far out, and what near 0? (b) Does it have zeros? (c) Show that $$f(x) \ge 2$$ for every $$x > 0$$, and find where it equals 2. (d) A rectangle has the area 1 m². Which shape gives it the shortest perimeter?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f(x) = x + \dfrac{1}{x}$$. Far out, $$\frac{1}{x}$$ is small and the graph comes as close as you like to the line $$y = x$$. A slanted line that a graph approaches in this way is called a **slant asymptote**, and it appears whenever the degree of the top is exactly one more than the degree of the bottom. Near 0, the term x is small and the function behaves like $$\frac{1}{x}$$: the vertical asymptote $$x = 0$$.

(b) No. The top $$x^2 + 1$$ is at least 1.

(c) For $$x > 0$$ look at the difference:

$$x + \frac{1}{x} - 2 = \frac{x^2 - 2x + 1}{x} = \frac{(x - 1)^2}{x}$$

The top is a square, so it is never negative, and the bottom is positive. The difference is at least 0, so $$f(x) \ge 2$$. It is 0 exactly when $$x = 1$$, and $$f(1) = 2$$.

(d) Call one side x metres. The other side is $$\frac{1}{x}$$, and the perimeter is $$2\left(x + \frac{1}{x}\right) = 2 f(x)$$. By (c) this is at least 4, with equality only for $$x = 1$$. The square has the shortest perimeter, 4 m.

**Check.** A few values: $$f(0.5) = 2.5$$, $$f(1) = 2$$, $$f(2) = 2.5$$, $$f(10) = 10.1$$. None is below 2, the two neighbours of 1 are equal, and at 10 the function is 0.1 above the line $$y = x$$.

**Answer:** (a) Like the line $$y = x$$ far out, like $$\frac{1}{x}$$ near 0. (b) No zeros. (c) $$f(x) - 2 = \frac{(x - 1)^2}{x} \ge 0$$ for $$x > 0$$, with equality at $$x = 1$$. (d) The square, with a perimeter of 4 m.

</details>

**12.** Take the general "line over line" $$f(x) = \dfrac{ax + b}{cx + d}$$ with $$c \neq 0$$.

(a) Show that $$f(x) = \dfrac{a}{c} + \dfrac{bc - ad}{c^2} \cdot \dfrac{1}{x + \frac{d}{c}}$$. (b) Read off both asymptotes. (c) What is f when $$ad - bc = 0$$? (d) Find the inverse function for $$ad - bc \neq 0$$. What has happened to the two asymptotes?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Make the bottom appear in the top: $$ax + b = \frac{a}{c}\,(cx + d) + b - \frac{ad}{c}$$. Split the fraction.

$$\begin{aligned} f(x) &= \frac{a}{c} + \frac{b - \frac{ad}{c}}{cx + d} \\[4pt] &= \frac{a}{c} + \frac{bc - ad}{c\,(cx + d)} \\[4pt] &= \frac{a}{c} + \frac{bc - ad}{c^2} \cdot \frac{1}{x + \frac{d}{c}} \end{aligned}$$

(b) The vertical asymptote is $$x = -\frac{d}{c}$$, the zero of the bottom. The horizontal asymptote is $$y = \frac{a}{c}$$, the ratio of the leading coefficients.

(c) The second term disappears, and $$f(x) = \frac{a}{c}$$ for $$x \neq -\frac{d}{c}$$: a constant with a hole. The top is then a multiple of the bottom, as in $$\frac{2x + 4}{x + 2} = 2$$.

(d) Solve $$y = \frac{ax + b}{cx + d}$$ for x, as in [lesson 3.5](/math/functions/inverse-functions/). $$y\,(cx + d) = ax + b$$, so $$x\,(cy - a) = b - dy$$ and

$$f^{-1}(y) = \frac{-dy + b}{cy - a}$$

It is again a line over a line. Its vertical asymptote is at $$\frac{a}{c}$$ and its horizontal one is at $$-\frac{d}{c}$$. The two asymptotes have changed places, as they must: an inverse swaps inputs and outputs, and its graph is the mirror image in the line $$y = x$$.

**Check.** With $$\frac{2x + 1}{x - 3}$$ from Step 6: $$a = 2$$, $$b = 1$$, $$c = 1$$, $$d = -3$$. The formula in (a) gives $$2 + \frac{1 + 6}{1} \cdot \frac{1}{x - 3} = 2 + \frac{7}{x - 3}$$, as before. The inverse is $$\frac{3y + 1}{y - 2}$$, and $$f(4) = 9$$ while $$f^{-1}(9) = \frac{28}{7} = 4$$.

**Answer:** (b) $$x = -\frac{d}{c}$$ and $$y = \frac{a}{c}$$. (c) The constant $$\frac{a}{c}$$ with a hole at $$-\frac{d}{c}$$. (d) $$f^{-1}(y) = \frac{-dy + b}{cy - a}$$, with the two asymptotes exchanged.

</details>

**13.** Back to the help desk. With a capacity of μ calls an hour ("mu") and λ calls coming in, the average time of a caller is $$W = \dfrac{1}{\mu - \lambda}$$ hours.

(a) With $$\mu = 10$$ and $$\lambda = 9.5$$ a caller spends 120 minutes. The manager can turn away 5% of the calls, or train the technician and raise the capacity by 5%. What does each do to the time? (b) In general, to which capacity $$\mu'$$ must the desk be raised to halve the time? Work it out for $$\lambda = 9.5$$ and for $$\lambda = 5$$. (c) The **load** is the share of the capacity that is used, $$\rho = \frac{\lambda}{\mu}$$ ("rho"). Show that $$W = \dfrac{1}{\mu} \cdot \dfrac{1}{1 - \rho}$$, and make a table for loads of 50%, 80%, 90%, 95% and 99%. (d) Why do well-run services plan for a load of about 80% and not 99%?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Turning away 5%:* $$\lambda = 9.5 \times 0.95 = 9.025$$, so $$W = \frac{60}{0.975} \approx 61.5$$ minutes. *Raising the capacity by 5%:* $$\mu = 10.5$$, so $$W = \frac{60}{1.0} = 60$$ minutes. Either change of 5% cuts the time by about half.

(b) Half the time means twice the bottom: $$\mu' - \lambda = 2\,(\mu - \lambda)$$, so $$\mu' = 2\mu - \lambda$$. For $$\lambda = 9.5$$: $$\mu' = 10.5$$, which is 5% more. For $$\lambda = 5$$: $$\mu' = 15$$, which is 50% more. The nearer the desk is to its asymptote, the more a small change achieves.

(c) Take μ out of the bottom: $$\mu - \lambda = \mu\left(1 - \frac{\lambda}{\mu}\right) = \mu\,(1 - \rho)$$. So

$$W = \frac{1}{\mu} \cdot \frac{1}{1 - \rho}$$

The first factor, $$\frac{1}{\mu}$$, is the time that one call takes by itself, 6 minutes here. The second factor says how many times longer a caller spends because of the line.

| Load ρ | 50% | 80% | 90% | 95% | 99% |
| --- | --- | --- | --- | --- | --- |
| $$\dfrac{1}{1 - \rho}$$ | 2 | 5 | 10 | 20 | 100 |
| Time at the desk, in minutes | 12 | 30 | 60 | 120 | 600 |

(d) As a function of the load, W has a vertical asymptote at $$\rho = 1$$. At 80% the curve is still fairly flat: a busy week with a tenth more calls moves the load to 88% and the factor from 5 to about 8. At 99% the same busy week takes the load past 100%, where the line never clears. The idle 20% is the price of staying on the flat part of the curve.

**Check.** The last row repeats the numbers of the lesson's opening: 12 minutes at 5 calls an hour, 30 at 8, 60 at 9, 120 at 9.5 and 600 at 9.9.

**Answer:** (a) About 61.5 minutes and 60 minutes, both about half of 120. (b) $$\mu' = 2\mu - \lambda$$: 5% more capacity at 9.5 calls an hour, 50% more at 5. (c) The time is the time of one call multiplied by $$\frac{1}{1 - \rho}$$: 2, 5, 10, 20 and 100 times. (d) Near a load of 100% a small rise in the calls makes the time explode, so room is left on purpose.

</details>

## In a paper

> $$\mu = \mu_{\max}\,\dfrac{S}{K_s + S}$$

Jacques Monod, "The Growth of Bacterial Cultures", *Annual Review of Microbiology*, 1949. The equation is given here in the notation that textbooks use today, where it is called the Monod equation. The paper asks how fast bacteria multiply when their food is scarce, and this formula is its answer.

Read it with Step 7. S is the concentration of the food, for example of a sugar. μ is the growth rate of the culture at an instant, as Example 3 found a speed at an instant: the mass that is being added per hour, divided by the mass that is there now. (Over a whole hour the culture gains more than this share, because the new cells grow as well. Stage 4 comes back to that.) The formula is a saturation curve with the ceiling $$a = \mu_{\max}$$ and the half-way point $$b = K_s$$. So without one calculation you know four things: the growth rate is 0 without food, it can never pass $$\mu_{\max}$$ however much food there is, it is at half of $$\mu_{\max}$$ when $$S = K_s$$, and for scarce food it is proportional to S with the factor $$\frac{\mu_{\max}}{K_s}$$.

Rebuild a curve by hand. The numbers here are an illustration of a realistic size for a gut bacterium that is fed with a sugar. They are not copied from the paper's tables. Take $$\mu_{\max} = 1.2$$ per hour and $$K_s = 4$$ milligrams per litre.

| Sugar S, in mg per litre | 0.4 | 1 | 4 | 20 | 100 | 400 |
| --- | --- | --- | --- | --- | --- | --- |
| Growth rate μ, per hour | 0.109 | 0.24 | 0.6 | 1.0 | 1.154 | 1.188 |

- **At saturation.** From 100 to 400 mg per litre the sugar grows fourfold and the growth rate by 3%. A culture in a rich broth grows at its top rate, and its rate tells you nothing about how much sugar is left.
- **In the linear regime.** For small S the rule of proportion gives $$\mu \approx \frac{1.2}{4}\,S = 0.3\,S$$. At $$S = 0.4$$ that is 0.12, against the exact 0.109. Here the growth rate measures the sugar.
- **The meaning of the constant.** $$K_s = 4$$ says where the change from one regime to the other takes place. A small $$K_s$$ belongs to an organism that still grows at half speed on very little food.

That is how to read any formula of the shape $$\frac{x}{K + x}$$ in a paper: find the ceiling, find the constant that sits next to the variable in the bottom, and you know the whole curve. The shape is among the most common in science. The speed of a reaction that an enzyme drives follows it, which [lesson 1.6](/math/algebra-refresher/lines/) met in the form of a straight line. So does the share of a surface that a gas covers, and the share of the receptors in a tissue that a drug occupies. The reason is always the same: something that does the work, a cell or an enzyme or a place on a surface, can be busy, and when all of them are busy, more supply changes nothing.

## In code

Optional. Nothing later depends on it.

Example 3 looked at the average speed next to the hole with a table of six values. A program can go much closer. It turns out that it should not.

```python
def average_speed(t):
    """Average speed of the stone between second 2 and second t."""
    return (4.9 * t * t - 19.6) / (t - 2)


def near(f, r, powers=(1, 3, 5, 7, 9, 11, 13, 15)):
    """The values of f at r + 10^-k, for a look at what happens next to r."""
    return [(k, f(r + 10.0 ** -k)) for k in powers]


if __name__ == "__main__":
    for k, value in near(average_speed, 2):
        print(k, round(value, 6))
```

It prints

```text
1 20.09
3 19.6049
5 19.600049
7 19.600001
9 19.6
11 19.60032
13 19.626667
15 16.0
```

Down to a distance of $$10^{-9}$$ the values close in on 19.6, as they should: the exact value at the distance d is $$19.6 + 4.9d$$. Closer than that they get worse, and at $$10^{-15}$$ the program says 16. Nothing is wrong with the mathematics. The computer keeps about 16 digits of every number. Next to the hole, the top of the fraction is the difference of two numbers that agree in nearly all of those digits, so only a few correct digits are left, and the division by a tiny bottom blows the error up. At $$t = 2$$ itself Python stops with `ZeroDivisionError`. The cancelled formula $$4.9\,(t + 2)$$ has none of this trouble. Cancel by hand before you compute.

Task: write `kind(f, r)`, which decides by looking next to r whether a function has a hole or a vertical asymptote there, and which gives the height of a hole. Compare the sizes of the values at the distance $$10^{-3}$$ with those at $$10^{-6}$$. Try it with g and h of problem 6, with the average speed, and with $$\frac{x - 2}{(x - 2)^2}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
def kind(f, r):
    """Tell a hole from a vertical asymptote at r by looking next to r."""
    wide = max(abs(f(r - 1e-3)), abs(f(r + 1e-3)))
    close = max(abs(f(r - 1e-6)), abs(f(r + 1e-6)))
    if close > 100 * wide:
        return "asymptote"
    height = (f(r - 1e-6) + f(r + 1e-6)) / 2
    return "hole at the height " + str(round(height, 3))


if __name__ == "__main__":
    print(kind(lambda x: (x * x + x - 6) / (x - 2), 2))
    print(kind(lambda x: (x * x + x - 5) / (x - 2), 2))
    print(kind(lambda t: (4.9 * t * t - 19.6) / (t - 2), 2))
    print(kind(lambda x: (x - 2) / (x - 2) ** 2, 2))
```

It prints

```text
hole at the height 5.0
asymptote
hole at the height 19.6
asymptote
```

Next to a hole the values hardly change when you go a thousand times closer. Next to a simple asymptote they grow a thousandfold. The program stays at the distance $$10^{-6}$$ on purpose, well away from the region in which the first program lost its digits. It is a test with numbers and no proof: a function could behave well at these two distances and badly closer in. The factoring is the proof.

</details>
