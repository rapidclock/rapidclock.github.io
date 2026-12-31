---
title: "Computing Limits"
description: "A table can suggest a limit. Algebra can find it exactly and say why. You learn the limit laws and the conditions under which they may be used, how to remove a zero over a zero by factoring, by multiplying with the partner of a root and by a common denominator, how to trap a function between two walls, and why the sine of x divided by x goes to 1. On the way you repair Einstein's formula for the energy of motion, which a computer gets wrong by 2% for an ordinary car, and you watch four products of something huge and something tiny in one blow of a hammer come out as 0, 2, 4 and without bound. The paper is the text on computer arithmetic that every programmer is told to read."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/limits-and-continuity/limits-from-tables-and-graphs/
  - /math/algebra-refresher/algebraic-fractions-and-roots/
  - /math/trigonometry/small-angles/
next:
  - /math/limits-and-continuity/limits-at-infinity-and-infinite-limits/
---

## The problem

Since Newton, the energy of a moving body has been $$\tfrac12 mv^2$$. In 1905 Einstein replaced it by

$$E = mc^2\,(\gamma - 1) \qquad\text{with}\qquad \gamma = \frac{1}{\sqrt{1 - \dfrac{v^2}{c^2}}}$$

Here c is the speed of light, 299,792,458 m/s, and γ is the factor that lesson 1.9 met. Every textbook says that for slow things the new formula "becomes" the old one. Test that on a car of 1,200 kg at 30 m/s.

Newton gives $$\tfrac12 \cdot 1200 \cdot 30^2 = 540{,}000$$ joules.

For Einstein's formula you need $$\tfrac{v^2}{c^2}$$, which is 0.000 000 000 000 010 014. A pocket calculator with ten digits cannot tell 1 minus this number from 1. It finds γ = 1 and an energy of 0 joules. A computer works with sixteen digits and gives 550,796 joules, which is 2% more than Newton. Let the car roll at 3 m/s, and the computer gives 23,948 joules where Newton gives 5,400.

Here is the computer's energy divided by Newton's, from high speeds down to low ones.

| speed | quotient | speed | quotient |
| --- | --- | --- | --- |
| 30,000 km/s | 1.0076 | 3 km/s | 1.0000006 |
| 3,000 km/s | 1.000075 | 300 m/s | 1.000036 |
| 300 km/s | 1.00000075 | 30 m/s | 1.0200 |
| 30 km/s | 1.00000001 | 3 m/s | 4.4347 |

{% include figure.html name="cmp-energy" caption="Einstein's energy of motion divided by Newton's, as a computer with sixteen digits works it out. Each dot is one speed." %}

Coming down from high speeds, the quotient closes in on 1, as the textbooks promise. Below 30 km/s it moves away again. You know the reason from lesson 8.2: near the place the formula subtracts two numbers that agree in nearly all their digits, and what is left is rounding. So the table cannot settle the question. Its best rows lie in the middle, and no row is a proof.

There is a practical side as well. A program that follows both a space probe and a car needs one formula that is right for both.

**How do you find a limit exactly and with a reason, without a table? And what do you do with a formula that is right on paper and wrong in the machine?**

## Building the idea

### Step 1: What needs no work, and why

Most limits are found by putting the number in. Take $$p(x) = 3x^2 - 5x + 2$$ near x = 2. Its value there is $$12 - 10 + 2 = 4$$, and its limit there is 4 as well.

After lesson 8.2 that deserves a reason, because a limit does not look at the place itself. The reason is a short list of rules, the **limit laws**. Suppose that f has the limit L and g has the limit M at the same place a. Then:

| law | what it says | condition |
| --- | --- | --- |
| sum | f + g has the limit L + M | |
| difference | f − g has the limit L − M | |
| constant multiple | c · f has the limit c · L | |
| product | f · g has the limit L · M | |
| quotient | f / g has the limit L / M | M is not 0 |
| power | fⁿ has the limit Lⁿ | n is a positive whole number |
| root | √f has the limit √L | L is positive |

In words: if the inputs near a bring f close to L and g close to M, then they bring f + g close to L + M, and so on down the list. The section on where the formula comes from shows why the laws hold. Two limits are needed to start, and both are plain: a constant c has the limit c, and the function x has the limit a at the place a.

Now build the polynomial from these. At the place 2, x has the limit 2. By the product law $$x^2$$ has the limit 4, and by the constant multiple $$3x^2$$ has the limit 12 and $$5x$$ has the limit 10. By the difference and the sum, p has the limit $$12 - 10 + 2 = 4$$. Nothing in this depended on the numbers, so:

> For a polynomial, the limit at every place is the value there. For a quotient of two polynomials the same is true at every place where the bottom is not 0.

The other building blocks of Stages 3 to 6 behave in the same way. For a root, an exponential, a logarithm, a sine and a cosine, the limit is the value at every place where the function is defined on both sides. For the root and the sine, Problem 12 proves it. For the exponential and the logarithm, take it from their graphs for now, which run on without a break. Later in this stage the property gets a name and a closer look. It is a property that a function has or has not: the functions in pieces of lesson 3.8 can lack it at a joint.

So the first move with every limit is to put the number in.

$$\begin{aligned} &\lim_{x \to 2} \frac{x^2 + 1}{x - 5} = \frac{5}{-3} = -\frac53 \\[4pt] &\lim_{x \to 0} \sqrt{9 + x}\,\cos x = 3 \cdot 1 = 3 \end{aligned}$$

If a number comes out and no law was used against its condition, you are done. The rest of this lesson is about the cases in which this first move fails.

### Step 2: A zero over a zero: change the function, keep the limit

Try

$$\lim_{x \to 3} \frac{x^2 - x - 6}{x^2 - 9}$$

Putting 3 in gives $$\tfrac{0}{0}$$. The quotient law is silent, because its condition fails.

Now use the fact that made the first step look doubtful. The limit never looks at the place itself. So you may exchange the function for any other function that agrees with it at every x near 3, except at 3. If you can find one that has a value at 3, Step 1 finishes the work.

Factoring finds it. The top is $$(x - 3)(x + 2)$$ and the bottom is $$(x - 3)(x + 3)$$. For every x other than 3 the common factor may be cancelled:

$$\begin{aligned} &\frac{x^2 - x - 6}{x^2 - 9} = \frac{(x - 3)(x + 2)}{(x - 3)(x + 3)} = \frac{x + 2}{x + 3} \\[4pt] &\text{for } x \ne 3 \end{aligned}$$

The function on the right has the value $$\tfrac56$$ at 3, and by Step 1 its limit there is $$\tfrac56$$. The function on the left agrees with it everywhere near 3 except at 3. So its limit is the same:

$$\lim_{x \to 3} \frac{x^2 - x - 6}{x^2 - 9} = \frac56$$

One row of a table is a cheap check. At x = 3.01 the original fraction is $$\tfrac{0.0501}{0.0601} = 0.8336$$, and $$\tfrac56 = 0.8333$$.

The words "for x ≠ 3" are part of the line. The two functions are not the same function: one has a hole at 3 and the other has not. They have the same limit.

With polynomials this always works. By the factor theorem of lesson 5.9, a polynomial that is 0 at a has the factor $$(x - a)$$. So if the top and the bottom are both 0 at a, both hold this factor, and it can be cancelled. After that, one of three things has happened.

- **A number comes out.** That is the limit.
- **The bottom is still 0 and the top is not.** Then there is no limit: the values pass every bound. The same fraction shows it at x = −3, where the top is 6 and the bottom is 0.
- **It is still 0 over 0.** Then the factor was there more than once. Cancel again.

{% include figure.html name="cmp-hole" caption="The fraction of this step. At x = 3 a factor cancels, and the graph has only a hole. At x = −3 nothing cancels, and the values run away." %}

### Step 3: Roots: multiply by the partner

Back to the two energies. Write u for $$\tfrac{v^2}{c^2}$$. Then $$mv^2 = mc^2 u$$, and the question of the opening is the limit of

$$\frac{E}{mv^2} = \frac{\gamma - 1}{u} = \frac{1}{u}\left(\frac{1}{\sqrt{1 - u}} - 1\right)$$

as u goes to 0. Newton's formula is right for slow things exactly if this limit is $$\tfrac12$$.

At u = 0 the expression reads $$\tfrac{0}{0}$$, and there is no polynomial to factor. The tool for roots is from lesson 1.9. A difference $$A - B$$ has the partner $$A + B$$, and their product $$A^2 - B^2$$ has no root left in it.

First write the bracket as one fraction. Then multiply its top and its bottom by the partner of the top, $$1 + \sqrt{1 - u}$$:

$$\begin{aligned} \frac{1}{\sqrt{1 - u}} - 1 &= \frac{1 - \sqrt{1 - u}}{\sqrt{1 - u}} \\[4pt] &= \frac{1 - (1 - u)}{\sqrt{1 - u}\,\left(1 + \sqrt{1 - u}\right)} \\[4pt] &= \frac{u}{\sqrt{1 - u}\,\left(1 + \sqrt{1 - u}\right)} \end{aligned}$$

The top has become u, the very thing that stands below the line in the quotient. Cancel it, for u ≠ 0:

$$\frac{\gamma - 1}{u} = \frac{1}{\sqrt{1 - u}\,\left(1 + \sqrt{1 - u}\right)} \qquad \text{for } u \ne 0$$

Now put u = 0, which Step 1 allows, because the bottom is $$1 \cdot 2$$ there and not 0:

$$\lim_{u \to 0} \frac{\gamma - 1}{u} = \frac{1}{1 \cdot (1 + 1)} = \frac12$$

So Einstein's energy divided by $$mv^2$$ has the limit $$\tfrac12$$. The textbooks are right, and now there is a proof where there was a table with good rows and bad rows.

The same line repairs the machine. Multiply it by $$mv^2$$:

$$E = \frac{mv^2}{\sqrt{1 - u}\,\left(1 + \sqrt{1 - u}\right)}$$

This is Einstein's formula in another dress. It is exact for every speed below that of light, and for slow bodies it contains no difference of two nearly equal numbers. (Close to the speed of light 1 − u is one. There you would write it as $$\tfrac{(c - v)(c + v)}{c^2}$$.) For the car at 30 m/s the computer now gives 540,000.000000004 joules. The last digit is Einstein's true correction to Newton, four billionths of a joule.

It is no accident that the proof and the repair are the same piece of algebra. The zero on top of the fraction is a difference of two nearly equal things. The rewriting carries out that subtraction with letters, exactly, before any number is rounded.

A third tool belongs here: a difference of two fractions is brought over a common denominator. For h ≠ 0,

$$\frac1h\left(\frac{1}{2 + h} - \frac12\right) = \frac1h \cdot \frac{2 - (2 + h)}{2\,(2 + h)} = \frac{-1}{2\,(2 + h)}$$

and at h = 0 the bottom is 4, so the limit is $$-\tfrac14$$.

| what stands in the way | tool | what it does |
| --- | --- | --- |
| polynomials that are both 0 at a | factor and cancel | removes the common factor x − a |
| a difference with a root | multiply by the partner | turns the difference into one without a root |
| a difference of fractions | common denominator | carries out the subtraction with letters |
| a bracket to a power | multiply out | lets the leading terms cancel |

### Step 4: When nothing cancels: two walls

Problem 11 of lesson 8.2 met the function $$x\,\sin\tfrac{\pi}{x}$$ near 0. No algebra removes the sine, and the product law cannot be used, because $$\sin\tfrac{\pi}{x}$$ has no limit at 0. Still the limit exists. A sine lies between −1 and 1, so the product lies between $$-\lvert x \rvert$$ and $$\lvert x \rvert$$. Both of these go to 0, and the product is shut in between them.

{% include figure.html name="cmp-squeeze" caption="The swings never leave the space between the two walls, and at 0 the walls meet." %}

This is a rule of its own. People call it the **squeeze theorem**.

> Suppose that $$g(x) \le f(x) \le h(x)$$ for all x near a, except perhaps at a. If g and h have the same limit L at a, then f has the limit L at a as well.

You have used the idea twice already. In lesson 8.1 an area was shut in between a sum that was too small and a sum that was too large. In lesson 8.2 it was the swings of this function.

One consequence is worth carrying as a rule of thumb, **zero times bounded is zero**: if f goes to 0, and g stays between −B and B near the place for some fixed number B, then f · g goes to 0. The factor g need not have a limit. It only has to stay in a fixed range.

The walls must meet. From $$-1 \le \sin\tfrac{\pi}{x} \le 1$$ nothing follows for the sine itself, because the walls −1 and 1 stay two apart.

### Step 5: The sine of a small angle

The most important zero over zero that has nothing to cancel is

$$\lim_{x \to 0} \frac{\sin x}{x}$$

with x in radians. Tables point to 1: Problem 12 of lesson 8.2 had 0.993347 at x = 0.2 and 0.998334 at x = 0.1.

The walls were built in lesson 6.14. On the unit circle a triangle lies inside a slice of the disc, and the slice lies inside a larger triangle. Comparing the three areas gave, for every x between 0 and $$\tfrac{\pi}{2}$$,

$$\cos x < \frac{\sin x}{x} < 1$$

For negative x the same line holds, because neither $$\cos x$$ nor $$\tfrac{\sin x}{x}$$ changes when x is replaced by −x. The upper wall is the constant 1. The lower wall is $$\cos x$$, which has the limit $$\cos 0 = 1$$ by Step 1. The walls meet, and the squeeze theorem gives

$$\lim_{x \to 0} \frac{\sin x}{x} = 1$$

{% include figure.html name="cmp-cage" caption="The quotient runs between the cosine and the line at the height 1. At x = 0 it has no value, and the walls leave it one place to go." %}

Several limits come out of this one by algebra, and it pays to know how.

**The tangent.** $$\tfrac{\tan x}{x} = \tfrac{\sin x}{x} \cdot \tfrac{1}{\cos x}$$, and by the product law the limit is $$1 \cdot 1 = 1$$.

**The cosine.** For $$\tfrac{1 - \cos x}{x^2}$$ the partner trick of Step 3 works, with $$1 + \cos x$$ as the partner, because $$1 - \cos^2 x = \sin^2 x$$:

$$\frac{1 - \cos x}{x^2} = \frac{\sin^2 x}{x^2\,(1 + \cos x)} = \left(\frac{\sin x}{x}\right)^2 \cdot \frac{1}{1 + \cos x}$$

The first factor goes to 1 and the second to $$\tfrac12$$, so the limit is $$\tfrac12$$.

**Another angle inside.** In $$\tfrac{\sin 3x}{x}$$ the angle of the sine and the bottom do not match. Make them match:

$$\frac{\sin 3x}{x} = 3 \cdot \frac{\sin 3x}{3x}$$

Now rename: put u = 3x. When x goes to 0, so does u, and u is not 0 as long as x is not. So the fraction on the right is $$\tfrac{\sin u}{u}$$ with u going to 0, and the limit is $$3 \cdot 1 = 3$$.

**Two sines.** In the same way $$\tfrac{\sin ax}{\sin bx} = \tfrac{a}{b} \cdot \tfrac{\sin ax}{ax} \cdot \tfrac{bx}{\sin bx}$$, which has the limit $$\tfrac{a}{b}$$, as long as neither a nor b is 0.

### Step 6: What the laws do not say

Every law begins with "if f has the limit L and g has the limit M". When one of these limits is missing, or when M = 0 stands below a line, the law says nothing at all. It does not say that there is no limit. Three cases are worth knowing.

**A number over zero.** If the top goes to a number other than 0 and the bottom goes to 0, there is no limit, and you know how it fails: the values pass every bound. The signs of top and bottom tell you in which direction, on each side. Lesson 8.4 is about this.

**Forms that can be anything.** If both factors of a product have limits, the product law gives the answer. If one factor goes to 0 and the other passes every bound, it gives nothing, and the product can do whatever it likes. All four of these are "something small times something huge" at the place 0:

| product | simplified, for x ≠ 0 | at 0 |
| --- | --- | --- |
| $$x \cdot \tfrac1x$$ | 1 | limit 1 |
| $$5x \cdot \tfrac1x$$ | 5 | limit 5 |
| $$x^2 \cdot \tfrac1x$$ | x | limit 0 |
| $$x \cdot \tfrac{1}{x^2}$$ | $$\tfrac1x$$ | no limit |

The same is true of a difference of two things that both pass every bound, and of a zero over a zero. People call these **indeterminate forms**. The cure is always the same: do the algebra first, and take the limit afterwards. Example 3 walks into this trap.

**The laws do not run backwards.** A sum can have a limit when its parts have none. Take $$\sin\tfrac{\pi}{x}$$ and $$-\sin\tfrac{\pi}{x}$$. Neither has a limit at 0, and their sum is 0 for every x. So from "f + g has a limit" nothing follows for f alone.

Here is the whole routine of this lesson.

1. Put the number in. If a number comes out, and no bottom was 0, that is the limit. The exception is a rule written in pieces, at a joint or at a place with a value of its own. There, work out each side with its own piece (lesson 8.2).
2. A zero over a zero: rewrite. Factor, multiply by the partner, use a common denominator, or lead it back to $$\tfrac{\sin u}{u}$$. Then go back to 1.
3. A number other than 0 over zero: there is no limit. Look at the signs on both sides.
4. A part without a limit times a part that goes to 0: look for two walls.
5. Check the result with one row of a table.

## Where the formula comes from

**The sentence behind every law.** Lesson 8.2 said what a limit is: f has the limit L at a when the values f(x) come as close to L as you like for all x near enough to a that are not a. "As close as you like" means: name any tolerance, however small, and the values are within it once x is near enough.

Every law is proved by answering one question. Someone names a tolerance for the result. Which tolerances must you ask of f and of g so that the result keeps its own?

**The exchange.** The sentence speaks only of inputs "that are not a". So if two functions agree at every x near a except at a, the sentence for one is word for word the sentence for the other. They have the same limit, or both have none. This is all that stands behind "cancel, then put the number in".

**The sum.** The distance of $$f + g$$ from $$L + M$$ is the size of

$$(f + g) - (L + M) = (f - L) + (g - M)$$

By the triangle inequality of lesson 5.10 the size of a sum is at most the sum of the sizes. So ask f to be within half the tolerance of L, and g within half the tolerance of M. Each wish is granted once x is near enough to a. Take the stricter of the two "near enough", and the sum is within the whole tolerance. For the difference and for the constant multiple the argument is the same.

**The product.** Think of f and g as the sides of a rectangle. The target is the rectangle with the sides L and M. The product law says: if the sides are nearly right, the area is nearly right. How wrong can the area be?

{% include figure.html name="cmp-strips" caption="The area f · g against the area L · M. What they differ by is two thin strips." %}

The picture shows the difference as two strips, and algebra agrees. Subtract $$L \cdot g$$ and add it again:

$$f \cdot g - L \cdot M = (f - L) \cdot g + L \cdot (g - M)$$

This is the add-and-subtract move that lesson 5.10 promised would come back. The strip $$L \cdot (g - M)$$ has a fixed side L and a side that you may ask to be as thin as you like. The strip $$(f - L) \cdot g$$ is as thin as you like, and its long side g is not fixed, but it cannot be large: once g is within 1 of M, its size is at most $$\lvert M \rvert + 1$$. So both strips can be pushed below half the tolerance, and the area is within the whole tolerance.

Try it with numbers. Let L = 3 and M = 4, and let the tolerance for the product be 0.01. Ask f to be within 0.001 of 3 and g to be within 0.0016 of 4. The worst case is $$3.001 \cdot 4.0016 = 12.0088$$, which is within 0.01 of 12.

**The quotient.** It is enough to deal with $$\tfrac1g$$, because $$\tfrac{f}{g} = f \cdot \tfrac1g$$ and the product law does the rest. Bring the difference over a common denominator:

$$\frac1g - \frac1M = \frac{M - g}{g \cdot M}$$

The top is as small as you like. The danger is the bottom: if g could come near 0, the fraction could be huge. Here the condition M ≠ 0 is used. Once g is within $$\tfrac{\lvert M \rvert}{2}$$ of M, its size is at least $$\tfrac{\lvert M \rvert}{2}$$, and the bottom is at least $$\tfrac{M^2}{2}$$ in size. A top that is as small as you like over a bottom that stays away from 0 is as small as you like. With M = 0 there is no safe distance from 0 to stand on, and the law has nothing to say.

**The squeeze.** Suppose $$g \le f \le h$$ near a, and g and h both have the limit L. Name a tolerance t. Near enough to a, both g and h are within t of L, so

$$L - t < g(x) \le f(x) \le h(x) < L + t$$

and f is within t of L as well. The proof is one line, which is why the method is so safe. All the work lies in finding the walls.

**Renaming the variable.** Step 5 put u = 3x and read $$\tfrac{\sin 3x}{3x}$$ as $$\tfrac{\sin u}{u}$$. The rule behind it has a condition. If the inner function u(x) goes to b as x goes to a, and F(u) has the limit L as u goes to b, then F(u(x)) has the limit L, provided that u(x) is not equal to b for x near a. The proviso is there because the limit of F at b says nothing about F at b itself. For u = 3x it holds: 3x is 0 only at x = 0. When F has its value at b as its limit there, as every function of Step 1 has, the proviso can be dropped. That is how the root law comes out of the others: the root is such a function at every positive place.

Later in this stage the sentence about tolerances is written in symbols, and these proofs are gone through again with every "near enough" made exact. Nothing in them will change.

<div class="callout callout-tip" markdown="1">

**Rebuild, do not memorise.** For the sum, split the tolerance in half. For the product, draw the rectangle and its two strips. For the quotient, keep the bottom away from 0, and you see why the condition is there. For the squeeze, put two walls and a tolerance on one line. And when a formula reads zero over zero because two nearly equal things are subtracted, carry out the subtraction with letters before any number goes in.

</div>

## Worked by hand

### Example 1: Zinc on a steel ball

A workshop coats steel balls with zinc. The balls are knobs for a railing and have a radius of 3 cm. The layer of zinc is 0.05 mm thick, and zinc is paid for by weight: one cubic centimetre weighs 7.14 g. The foreman reckons with a rule: the volume of the zinc is the surface of the ball times the thickness of the layer.

**Asked.** The volume of a ball of radius r is $$V(r) = \tfrac43\pi r^3$$. Find the limit of $$\tfrac{V(r) - V(3)}{r - 3}$$ as r goes to 3. It is the volume of zinc for each centimetre of thickness, for a layer that is very thin. Then find the zinc for this layer, by the limit and exactly.

**Plan.** At r = 3 the fraction reads $$\tfrac00$$. Top and bottom are polynomials, so the factor $$r - 3$$ is in both. Find it, cancel it, and put 3 in.

**Work.** The top is $$\tfrac43\pi\,(r^3 - 27)$$. The scheme of lesson 5.9 with c = 3 turns the coefficients 1, 0, 0, −27 into 1, 3, 9 and the remainder 0:

$$r^3 - 27 = (r - 3)(r^2 + 3r + 9)$$

Multiply out to be sure: $$r^3 + 3r^2 + 9r - 3r^2 - 9r - 27 = r^3 - 27$$. So, for r ≠ 3,

$$\frac{V(r) - V(3)}{r - 3} = \tfrac43\pi\,(r^2 + 3r + 9)$$

The right side is a polynomial, and its limit at 3 is its value there:

$$\tfrac43\pi\,(9 + 9 + 9) = 36\pi \approx 113.10$$

in cubic centimetres for each centimetre of thickness. One row as a check, with $$\tfrac43\pi = 4.18879$$: for r = 3.01 the bracket is $$9.0601 + 9.03 + 9 = 27.0901$$, and $$4.18879 \cdot 27.0901 = 113.475$$. That is close to 113.10 and a little above it, as it should be for a radius a little above 3.

**Close.** The surface of a ball is $$4\pi r^2$$, which is $$36\pi$$ for r = 3. The limit is the surface of the ball. That is the foreman's rule, and the limit says in which sense the rule is right: it gives the zinc for each unit of thickness more and more exactly as the layer gets thinner.

{% include figure.html name="cmp-tank" caption="A thin layer on a ball is nearly a flat sheet with the area of the ball's surface." %}

For the layer of 0.005 cm the rule gives $$113.10 \cdot 0.005 = 0.5655$$ cubic centimetres. The exact volume uses the bracket at r = 3.005, which is $$9.030025 + 9.015 + 9 = 27.045025$$:

$$\begin{aligned} &4.18879 \cdot 27.045025 \cdot 0.005 \\[4pt] &\quad = 0.5664 \text{ cubic centimetres} \end{aligned}$$

The rule is short by one part in 600. Either way the zinc on one knob weighs 4.04 g. You can see from the bracket how good the rule is in general: $$r^2 + 3r + 9$$ stands where the rule has 27, and for a radius of $$3 + t$$ it is larger by about 9t. So the rule is short by about the fraction $$\tfrac{t}{3}$$, the thickness divided by the radius.

### Example 2: Your move. A tape on a slope

A surveyor lays a steel tape of s = 30 m along a slope. One end lies h metres higher than the other. The map needs the level distance, which by Pythagoras is $$\sqrt{s^2 - h^2}$$. So from every tape length the surveyor must take off the correction

$$c = s - \sqrt{s^2 - h^2}$$

{% include figure.html name="cmp-tape" caption="The tape lies along the slope. The map wants the level distance, which is shorter by c." %}

The field book has a rule for it: $$c = \tfrac{h^2}{2s}$$.

**Asked.** (a) Find the limit of $$\tfrac{c}{h^2}$$ as h goes to 0, and say what it has to do with the rule. (b) For h = 0.6 m, work out c three ways: straight from the formula on a calculator that keeps eight digits, from a rewritten formula, and from the rule. (c) How good is the rule for h = 3 m and for h = 6 m? Is it ever too large?

**Plan.** For small h the root is nearly s, and c is a difference of two nearly equal numbers. Carry out the subtraction with letters: multiply by the partner of $$s - \sqrt{s^2 - h^2}$$. Try each part before you open it.

<details class="check" markdown="1">
<summary>(a) The limit</summary>

Multiply and divide by the partner $$s + \sqrt{s^2 - h^2}$$. The top becomes $$s^2 - (s^2 - h^2) = h^2$$:

$$c = \frac{h^2}{s + \sqrt{s^2 - h^2}}$$

This holds for every h from −s to s, and nothing was cancelled yet. Now divide by $$h^2$$, for h ≠ 0:

$$\frac{c}{h^2} = \frac{1}{s + \sqrt{s^2 - h^2}}$$

At h = 0 the bottom is $$s + s = 2s$$, which is not 0. So the limit is $$\tfrac{1}{2s}$$, and for s = 30 it is $$\tfrac{1}{60}$$.

The rule $$c = \tfrac{h^2}{2s}$$ replaces the quotient $$\tfrac{c}{h^2}$$ by its limit. It is the more exact, the smaller h is.

</details>

<details class="check" markdown="1">
<summary>(b) Three ways for h = 0.6</summary>

Under the root stands $$900 - 0.36 = 899.64$$, and the calculator shows 29.993999.

Straight from the formula: $$30 - 29.993999 = 0.006001$$. Eight digits went in and four came out, and the last of the four cannot be trusted, because the root was rounded in its last place.

Rewritten: $$\tfrac{0.36}{30 + 29.993999} = \tfrac{0.36}{59.993999} = 0.0060006002$$. The true value is 0.0060006001. Seven digits are right, and the eighth is off by one. The rounding of the root now sits in the eighth digit of a sum, where it does almost no harm.

The rule: $$\tfrac{0.36}{60} = 0.006$$.

So the correction is 6.0006 mm. The rule gives 6 mm, and it is off by less than a thousandth of a millimetre. The formula as it was first written is good to about a thousandth of a millimetre as well, on this calculator. With a rise of 6 cm it would keep only two digits.

</details>

<details class="check" markdown="1">
<summary>(c) How far the rule can be trusted</summary>

For h = 3: the root of 891 is 29.849623, so c = 0.150377 m. The rule gives $$\tfrac{9}{60} = 0.15$$ m. It is 0.38 mm short.

For h = 6: the root of 864 is 29.393877, so c = 0.606123 m. The rule gives $$\tfrac{36}{60} = 0.6$$ m. It is 6.1 mm short.

The rise was doubled, and the error grew 16 times, which is 2⁴. A rule with an error of this kind is very good on a gentle slope and turns bad quickly on a steep one.

The rule is never too large. Compare the bottoms: the exact formula has $$s + \sqrt{s^2 - h^2}$$, which is less than 2s whenever h is not 0. A smaller bottom makes a larger fraction, so the true correction is always more than the rule says.

</details>

**Close.** The rewritten formula did three things at once. It gave the limit with a proof. It gave a way to calculate that loses no digits. And it showed on which side the rule errs, which no table of values can prove.

### Example 3: Off the usual path. A blow that takes no time

A puck of 0.5 kg lies still on smooth ice, and a hammer hits it. Physics books describe a blow as "a very large force for a very short time". A student models it with a constant force F that acts for the time τ. The hammer always delivers the same push: force times time is 2 newton seconds, so $$F = \tfrac{2}{\tau}$$. The report then says:

> "For an ideal blow, τ goes to 0. The puck has no time to move during the blow, so the distance d that it covers under the force goes to 0. The work done by the hammer is force times distance, so it is F · 0 = 0. An ideal blow passes no energy to the puck."

The puck slides away at 4 metres per second.

**Asked.** Where is the mistake? Find the limits of d and of the work as τ goes to 0.

**Plan.** The report has taken the limit of one factor and then multiplied. Write every quantity as a function of τ first. Take the limit of the finished product afterwards.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** Force is mass times acceleration, so the puck gains speed at the rate $$\tfrac{F}{0.5} = \tfrac{4}{\tau}$$ metres per second in each second. After the time τ its speed is $$\tfrac{4}{\tau} \cdot \tau = 4$$ m/s, whatever τ is. During the blow the speed rises evenly from 0 to 4, so its average is 2 m/s, and

$$d = 2\tau$$

That goes to 0, as the report says. Now the work, as one expression:

$$F \cdot d = \frac{2}{\tau} \cdot 2\tau = 4 \qquad \text{for every } \tau \ne 0$$

| τ in seconds | 0.1 | 0.05 | 0.025 | 0.001 |
| --- | --- | --- | --- | --- |
| force F in newtons | 20 | 40 | 80 | 2,000 |
| distance d in metres | 0.2 | 0.1 | 0.05 | 0.002 |
| work F · d in joules | 4 | 4 | 4 | 4 |

The work is 4 joules for every τ, so its limit is 4 joules.

{% include figure.html name="cmp-hammer" caption="Three blows that deliver the same push. The force doubles and the time halves." %}

**The wrong turn** was the step "F · 0". The product law needs a limit for each factor. The distance has one, 0. The force has none: it passes every bound. So the law says nothing, and the report filled the silence with "anything times 0 is 0". That is true of numbers. By Step 4 it is also true of a factor that stays in a fixed range. It is not true of a factor that passes every bound.

A product of something that grows without bound and something that goes to 0 can come out as anything. This one blow shows it four times:

| product | as a function of τ | as τ goes to 0 |
| --- | --- | --- |
| F · τ, the push | 2 | limit 2 |
| F · d, the work | 4 | limit 4 |
| F · d² | 8τ | limit 0 |
| F² · d | 8 / τ | no limit |

**Close.** Check the 4 joules from the other end. A body of mass m with the speed v has the energy $$\tfrac12 mv^2$$, and $$\tfrac12 \cdot 0.5 \cdot 4^2 = 4$$ joules. The puck has what the hammer gave. A real blow of a hammer lasts about a thousandth of a second, which is the last column of the table: 2,000 newtons, about the weight of 200 kg, along 2 mm. "An infinite force for no time" is short for this limit, in which the push stays 2 and the work stays 4.

**Answer:** The distance goes to 0 and the work goes to 4 joules. The report multiplied 0 by a factor that passes every bound.

</details>

## What people get wrong

- **"Zero over zero is 0." Or 1. Or "does not exist".** It is none of these. It is a sign that the limit has not been found yet and that the expression must be rewritten. *How to notice:* you wrote a result right after the line with $$\tfrac00$$, and the expression in front of you had not changed.
- **Cancelling and then forgetting where you came from.** After cancelling, $$\tfrac{x^2 - x - 6}{x^2 - 9}$$ has become $$\tfrac{x + 2}{x + 3}$$, and it is tempting to say that the first fraction "is $$\tfrac56$$ at 3". It has no value at 3. Its limit there is $$\tfrac56$$. *How to notice:* the words "for x ≠ 3" are missing beside the line on which you cancelled.
- **Cancelling terms.** In $$\tfrac{x^2 - x - 6}{x^2 - 9}$$ the two x² may not be struck out. Only factors of the whole top and the whole bottom cancel. *How to notice:* put the same number into both versions. At x = 4 the fraction is $$\tfrac67$$, and with the x² struck out it would be $$\tfrac{-10}{-9}$$.
- **Using the quotient law when the bottom goes to 0.** "The top goes to 6 and the bottom to 0, so the limit is $$\tfrac60$$, which is infinite", or "which is 0". The law does not apply, and there is no limit. *How to notice:* before every use of the quotient law, say the limit of the bottom aloud.
- **"The top goes to 0, so the fraction goes to 0."** Not if the bottom goes to 0 as well. Problem 8 is about this one. *How to notice:* you looked at the top alone.
- **Reading $$\tfrac{\sin 3x}{x}$$ as 1.** You may read off 1 for "sine of something small over something small" only when the two small things are the same expression. Otherwise make them match first. *How to notice:* one row. At x = 0.1 it is $$\tfrac{\sin 0.3}{0.1} = 2.955$$.
- **Degrees.** The limit 1 belongs to radians. With x in degrees, $$\tfrac{\sin x}{x}$$ goes to $$\tfrac{\pi}{180} = 0.01745$$. *How to notice:* your calculator shows 0.01745 for the sine of 1.
- **Walls that do not meet.** From $$-1 \le \sin\tfrac{\pi}{x} \le 1$$ nothing follows at 0. A squeeze needs both walls to have the same limit. *How to notice:* work out the limit of each wall before you write the conclusion.
- **Calculating with the word "infinite".** "Infinite minus infinite is 0", "0 times infinite is 0". Example 3 did the second. *How to notice:* a factor or a term in your line has no limit, and you used a law all the same.
- **Half a partner.** Multiplying the top by $$1 + \sqrt{1 - u}$$ and leaving the bottom alone changes the value. The partner goes on top and below, so that all you did was multiply by 1. *How to notice:* put a number in before and after.
- **Trusting the formula in the machine.** A formula can be right on paper and useless near a zero over zero, as in the opening. *How to notice:* the results get worse when you move closer, or they change when you calculate with fewer digits.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find each limit, or show that there is none. Say which tool you used.

- (a) $$\lim\limits_{x \to -1}\,(2x^3 - x + 4)$$
- (b) $$\lim\limits_{x \to 2} \dfrac{x^2 + 4}{x + 1}$$
- (c) $$\lim\limits_{x \to 4} \dfrac{x^2 - 2x - 8}{x - 4}$$
- (d) $$\lim\limits_{x \to 1} \dfrac{x^2 + x - 2}{x^2 - 1}$$
- (e) $$\lim\limits_{h \to 0} \dfrac1h\left(\dfrac{1}{4 + h} - \dfrac14\right)$$
- (f) $$\lim\limits_{x \to 9} \dfrac{x - 9}{\sqrt{x} - 3}$$
- (g) $$\lim\limits_{x \to 3} \dfrac{x^2 - 9}{(x - 3)^2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A polynomial. Put the number in: $$-2 + 1 + 4 = 3$$.

(b) The bottom is 3 at x = 2, not 0. Put the number in: $$\tfrac83$$.

(c) It reads $$\tfrac00$$. Factor: $$x^2 - 2x - 8 = (x - 4)(x + 2)$$. For x ≠ 4 the fraction is $$x + 2$$, and the limit is 6.

(d) It reads $$\tfrac00$$. The top is $$(x - 1)(x + 2)$$ and the bottom is $$(x - 1)(x + 1)$$. For x ≠ 1 the fraction is $$\tfrac{x + 2}{x + 1}$$, and the limit is $$\tfrac32$$.

(e) Common denominator: the bracket is $$\tfrac{4 - (4 + h)}{4\,(4 + h)} = \tfrac{-h}{4\,(4 + h)}$$. Divided by h, for h ≠ 0, that is $$\tfrac{-1}{4\,(4 + h)}$$, and the limit is $$-\tfrac{1}{16}$$.

(f) It reads $$\tfrac00$$. Multiply top and bottom by the partner $$\sqrt{x} + 3$$. The bottom becomes $$x - 9$$ and cancels against the top, for x ≠ 9. What is left is $$\sqrt{x} + 3$$, and the limit is 6. You can also see the top as $$(\sqrt{x} - 3)(\sqrt{x} + 3)$$ and cancel at once.

(g) It reads $$\tfrac00$$. The top is $$(x - 3)(x + 3)$$, and one factor cancels: for x ≠ 3 the fraction is $$\tfrac{x + 3}{x - 3}$$. Now the top goes to 6 and the bottom to 0. There is no limit. Just right of 3 the values are large and positive, just left of 3 they are large and negative.

**Check.** (c) At x = 4.01 the top is $$16.0801 - 8.02 - 8 = 0.0601$$, and $$\tfrac{0.0601}{0.01} = 6.01$$. (e) At h = 0.01: $$\tfrac{1}{4.01} = 0.249377$$, and $$\tfrac{0.249377 - 0.25}{0.01} = -0.0623$$, near $$-\tfrac{1}{16} = -0.0625$$. (g) At x = 3.01 the value is 601, and at x = 2.99 it is −599.

**Answer:** (a) 3. (b) $$\tfrac83$$. (c) 6. (d) $$\tfrac32$$. (e) $$-\tfrac{1}{16}$$. (f) 6. (g) No limit.

</details>

**2.** Find the limits at 0. The angles are in radians, except in (d).

- (a) $$\dfrac{\sin 5x}{x}$$
- (b) $$\dfrac{\tan 2x}{\sin 3x}$$
- (c) $$\dfrac{1 - \cos 3x}{x^2}$$
- (d) The sine of x degrees, divided by x
- (e) $$\dfrac{\tan x - \sin x}{x^3}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{\sin 5x}{x} = 5 \cdot \tfrac{\sin 5x}{5x}$$. With u = 5x the fraction is $$\tfrac{\sin u}{u}$$, and u goes to 0 and is not 0. The limit is 5.

(b) Give each function the bottom that suits it:

$$\frac{\tan 2x}{\sin 3x} = \frac{\tan 2x}{2x} \cdot \frac{3x}{\sin 3x} \cdot \frac{2x}{3x}$$

The first two factors go to 1, and the last is $$\tfrac23$$ for every x ≠ 0. The limit is $$\tfrac23$$.

(c) With u = 3x, $$x^2 = \tfrac{u^2}{9}$$, so the fraction is $$9 \cdot \tfrac{1 - \cos u}{u^2}$$. By Step 5 the limit is $$9 \cdot \tfrac12 = \tfrac92$$.

(d) An angle of x degrees is $$\tfrac{\pi x}{180}$$ radians. So the quotient is $$\tfrac{\pi}{180} \cdot \tfrac{\sin u}{u}$$ with $$u = \tfrac{\pi x}{180}$$, and the limit is $$\tfrac{\pi}{180} \approx 0.01745$$.

(e) Take $$\tan x$$ out of the top: $$\tan x - \sin x = \tan x\,(1 - \cos x)$$, because $$\tan x \cos x = \sin x$$. Then

$$\frac{\tan x - \sin x}{x^3} = \frac{\tan x}{x} \cdot \frac{1 - \cos x}{x^2}$$

and the limit is $$1 \cdot \tfrac12 = \tfrac12$$.

**Check.** One row each, at x = 0.1. (a) $$\tfrac{\sin 0.5}{0.1} = 4.794$$. (b) $$\tfrac{0.20271}{0.29552} = 0.6859$$. (c) $$\tfrac{1 - 0.955336}{0.01} = 4.4664$$. (e) $$\tfrac{0.1003347 - 0.0998334}{0.001} = 0.5013$$. At x = 0.01 the four values are 4.9979, then 0.66686, then 4.49966, then 0.50001.

**Answer:** (a) 5. (b) $$\tfrac23$$. (c) $$\tfrac92$$. (d) $$\tfrac{\pi}{180}$$. (e) $$\tfrac12$$.

</details>

**3.** True or false? Here f and g are functions and a is a place. If a statement is true, give the reason from the laws. If it is false, give an example against it.

- (a) If f has a limit at a and g has none, then f + g has none.
- (b) If f has a limit at a and g has none, then f · g has none.
- (c) If f(x) is less than g(x) for every x other than a, and both have limits at a, then the limit of f is less than the limit of g.
- (d) If f² has the limit 9 at a, then f has the limit 3 or the limit −3.
- (e) If f has the limit 0 at a, and g(x) stays between −5 and 5, then f · g has the limit 0.
- (f) If $$\tfrac{f}{g}$$ has a limit at a, and g has the limit 0 there, then f has the limit 0.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. Suppose f + g had a limit. Then g, which is $$(f + g) - f$$, would have one by the difference law. It has none.

(b) False. Take f(x) = x and $$g(x) = \sin\tfrac{\pi}{x}$$ at the place 0. The product has the limit 0 by Step 4. The statement becomes true if the limit of f is not 0, because then g is $$\tfrac{f \cdot g}{f}$$ and the quotient law would give it a limit.

(c) False. Take f(x) = 0 and g(x) = x² at the place 0. For every x other than 0, f is less than g. Both limits are 0. What is true is "less than or equal": a limit can close a gap that every single input leaves open.

(d) False. Let f(x) be 3 to the right of a and −3 to the left of a. Then f² is 9 everywhere near a, and f has no limit at a. What is true: the size of f has the limit 3, by the root law, because the root of f² is the size of f.

(e) True. The product lies between $$-5\,\lvert f(x) \rvert$$ and $$5\,\lvert f(x) \rvert$$. Both walls go to 0. This is "zero times bounded".

(f) True. Write f as $$\tfrac{f}{g} \cdot g$$. Both factors have limits, K and 0, and the product law gives $$K \cdot 0 = 0$$.

**Check.** Statement (f) in a case you know: $$\tfrac{x^2 - x - 6}{x^2 - 9}$$ has the limit $$\tfrac56$$ at 3, its bottom goes to 0 there, and its top does too. Read (f) the other way round: when the bottom goes to 0 and the top does not, there can be no limit. That is why every quotient in this lesson that was worth a closer look read zero over zero.

**Answer:** (a) true, (b) false, (c) false, (d) false, (e) true, (f) true.

</details>

**4.** Of a function f you know only this. For every x,

$$4 - (x - 2)^2 \le f(x) \le 4 + (x - 2)^2$$

Sketch the two walls first. Then find each of these, or show with two examples that it cannot be decided.

- (a) the limit of f at 2
- (b) the value f(2)
- (c) the limit of f at 3
- (d) the limit of $$\dfrac{f(x) - 4}{x - 2}$$ at 2

<details class="check" markdown="1">
<summary>Solution</summary>

The walls are two parabolas that touch at the point (2, 4). One opens downwards and one upwards.

(a) Both walls are polynomials with the value 4 at x = 2, so both have the limit 4 there. By the squeeze theorem, f has the limit 4.

(b) The line holds for every x, and so for x = 2: $$4 \le f(2) \le 4$$. So f(2) = 4. Had the line been given only for x ≠ 2, the value could not be decided, and the limit would still be 4.

(c) This cannot be decided. At 3 the walls are at 3 and at 5, and they do not meet. The function f(x) = 4 fits between the walls and has the limit 4 at 3. The function $$f(x) = 4 + (x - 2)^2$$ fits as well, because it is the upper wall, and it has the limit 5 at 3. A third function that fits has no limit at 3 at all: $$4 + (x - 2)^2 \sin\tfrac{\pi}{x - 3}$$, with the value 4 at 3.

(d) Take 4 away from all three parts: $$-(x - 2)^2 \le f(x) - 4 \le (x - 2)^2$$. So the size of $$f(x) - 4$$ is at most $$(x - 2)^2$$, and for x ≠ 2 the size of the quotient is at most $$\lvert x - 2 \rvert$$:

$$-\lvert x - 2 \rvert \le \frac{f(x) - 4}{x - 2} \le \lvert x - 2 \rvert$$

Both walls go to 0, so the limit is 0. In the language of lesson 8.1: the average rates of change of f between 2 and a neighbour go to 0. The graph of f is level at the point (2, 4), whatever else f does.

**Check.** Try (d) on the upper wall itself: $$\tfrac{(x - 2)^2}{x - 2} = x - 2$$, which goes to 0.

**Answer:** (a) 4. (b) 4. (c) Cannot be decided. (d) 0.

</details>

### In the wild

**5.** A drop of water leaves the nozzle of a fountain straight upwards at 12 metres per second. After t seconds it is at the height

$$h(t) = 12t - 5t^2$$

in metres above the nozzle. Its speed at a moment is the limit of its average speeds, as in lesson 8.1.

- (a) Find the speed at t = 0.4 s, as the limit of $$\tfrac{h(t) - h(0.4)}{t - 0.4}$$.
- (b) The drop is highest at t = 1.2 s. Find its speed there in the same way.
- (c) A classmate says about (b): "I had zero over zero, and then I got zero. So something went wrong, and there is no limit." Answer.
- (d) Find the speed at t = 2.4 s, when the drop is back at the height of the nozzle.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$h(0.4) = 4.8 - 0.8 = 4$$. The top is $$12t - 5t^2 - 4 = -(5t^2 - 12t + 4)$$. It is 0 at t = 0.4, so $$t - 0.4$$ is a factor: $$5t^2 - 12t + 4 = (t - 0.4)(5t - 10)$$. For t ≠ 0.4 the quotient is $$-(5t - 10) = 10 - 5t$$, and the limit is $$10 - 2 = 8$$ metres per second.

(b) $$h(1.2) = 14.4 - 7.2 = 7.2$$. The top is $$12t - 5t^2 - 7.2 = -5\,(t^2 - 2.4t + 1.44) = -5\,(t - 1.2)^2$$. For t ≠ 1.2 the quotient is $$-5\,(t - 1.2)$$, and the limit is 0.

(c) "Zero over zero" is what the expression reads before any work. It is not a result. The 0 at the end is a result, the limit, and it is a number like any other. It says that at its highest point the drop stands still for an instant. The averages say the same: from 1.2 s to 1.3 s the drop falls 0.05 m, which is 0.5 metres per second, and from 1.2 s to 1.21 s the average is 0.05 metres per second.

(d) $$h(2.4) = 28.8 - 28.8 = 0$$. The top is $$12t - 5t^2 = -5t\,(t - 2.4)$$. For t ≠ 2.4 the quotient is $$-5t$$, and the limit is −12. The drop comes back as fast as it left, and the minus sign says that it is moving downwards.

**Check.** (a) One row: $$h(0.41) = 4.92 - 0.8405 = 4.0795$$, and $$\tfrac{0.0795}{0.01} = 7.95$$. The formula $$10 - 5t$$ gives 7.95 as well.

**Answer:** (a) 8 metres per second, upwards. (b) 0. (c) The limit exists and is 0. (d) 12 metres per second, downwards.

</details>

**6.** At the height h above the ground, the Earth pulls on every kilogram with the force

$$g(h) = \frac{g_0 R^2}{(R + h)^2}$$

Here $$g_0 = 9.81$$ newtons is the pull on the ground, and R = 6,371,000 m is the radius of the Earth. The formula treats the Earth as a ball that does not turn.

- (a) Find the limit of $$\tfrac{g(h) - g_0}{h}$$ as h goes to 0. What does the number say?
- (b) A calculator with ten digits shows g(1) = 9.809996920. What does it give for the quotient with h = 1, and how many digits of that are right? Find a formula for the quotient that does not have this trouble.
- (c) Estimate the pull on the top of Mount Everest, 8,849 m, with the limit of part (a). The formula gives 9.78281. A climber weighs 70 kg at sea level on a scale with a spring. What does the scale show at the top?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Common denominator:

$$\begin{aligned} g(h) - g_0 &= g_0 \cdot \frac{R^2 - (R + h)^2}{(R + h)^2} \\[4pt] &= -g_0 \cdot \frac{h\,(2R + h)}{(R + h)^2} \end{aligned}$$

because $$(R + h)^2 - R^2 = 2Rh + h^2$$. Divide by h, for h ≠ 0:

$$\frac{g(h) - g_0}{h} = -g_0 \cdot \frac{2R + h}{(R + h)^2}$$

At h = 0 the bottom is R², not 0. The limit is

$$-\frac{2g_0}{R} = -\frac{19.62}{6{,}371{,}000} = -3.08 \cdot 10^{-6}$$

Near the ground the pull on a kilogram falls by about 3 millionths of a newton for every metre that you climb.

(b) $$9.809996920 - 9.81 = -0.000003080$$. Ten digits went in, and four come out: $$-3.080 \cdot 10^{-6}$$. Six digits are lost, and the calculator cannot say whether the quotient is 3.0796 or 3.0804 millionths. The formula of part (a) has no subtraction of nearly equal numbers. With h = 1 it reads $$-9.81 \cdot \tfrac{12{,}742{,}001}{6{,}371{,}001^2}$$ and gives $$-3.079579 \cdot 10^{-6}$$ with all the digits of the calculator.

(c) The limit says that for small h the change in the pull is about $$-3.0796 \cdot 10^{-6} \cdot h$$. For h = 8,849 that is −0.02725, so the estimate is $$9.81 - 0.02725 = 9.78275$$. The formula gives 9.78281. The estimate of the change is 0.2% too large in size, and h is not small any more: it is more than a thousandth of R.

The scale shows a weight in proportion to the pull. The pull has dropped by $$\tfrac{0.02719}{9.81} = 0.277\%$$, and 0.277% of 70 kg is 0.19 kg. The scale shows 69.81 kg.

**Check.** A row far from the limit must differ from it a little, and in the right direction. For h = 1,000 the formula of part (b) gives $$-3.0789 \cdot 10^{-6}$$. That is a little smaller in size than the limit, as it should be, because the pull changes more slowly higher up.

**Answer:** (a) $$-\tfrac{2g_0}{R} = -3.08 \cdot 10^{-6}$$ newtons for each metre. (b) $$-3.080 \cdot 10^{-6}$$, with four digits left of ten. Use $$-g_0\,\tfrac{2R + h}{(R + h)^2}$$. (c) About 9.7828 newtons, and the scale shows 69.81 kg.

</details>

**7.** A ray of light that enters a block of glass is bent. If it meets the surface at the angle θ₁ to the upright, it goes on inside the glass at the angle θ₂ to the upright, and

$$\sin\theta_1 = n\,\sin\theta_2 \qquad\text{with } n = 1.50$$

- (a) Work out θ₂ and the quotient $$\tfrac{\theta_2}{\theta_1}$$ for θ₁ = 30°, 10° and 1°.
- (b) Find the limit of $$\tfrac{\theta_2}{\theta_1}$$ as θ₁ goes to 0, with a reason.
- (c) Lesson 6.14 looked at a coin on the floor of a pool, for which n = 1.33. It found that the coin seems to lie at the depth $$D \cdot \tfrac{\tan\theta_2}{\tan\theta_1}$$, where D is the true depth, and it used the small-angle rules to say that from straight above this is three quarters of D. Make that exact: find the limit of $$\tfrac{\tan\theta_2}{\tan\theta_1}$$ as θ₁ goes to 0. In which sense is "three quarters" right?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For 30°: $$\sin\theta_2 = \tfrac{0.5}{1.5} = 0.333333$$, so θ₂ = 19.471° and the quotient is 0.64904. For 10°: $$\tfrac{0.173648}{1.5} = 0.115765$$, so θ₂ = 6.6478° and the quotient is 0.66478. For 1°: $$\tfrac{0.0174524}{1.5} = 0.0116349$$, so θ₂ = 0.666648° and the quotient is 0.666648.

(b) A quotient of two angles is the same in degrees and in radians, so work in radians. Give each angle its sine:

$$\frac{\theta_2}{\theta_1} = \frac{\theta_2}{\sin\theta_2} \cdot \frac{\sin\theta_2}{\sin\theta_1} \cdot \frac{\sin\theta_1}{\theta_1}$$

The middle factor is $$\tfrac1n$$ for every angle, by the law. The last factor goes to 1. For the first factor you need that θ₂ goes to 0 and is not 0. It is not 0 as long as θ₁ is not. And it lies between 0 and θ₁, because its sine is smaller than that of θ₁ and the sine rises on this stretch. So θ₂ is squeezed to 0, and the first factor goes to 1 as well. The limit is

$$\frac1n = \frac{1}{1.5} = 0.66667$$

(c) Write each tangent as sine over cosine:

$$\frac{\tan\theta_2}{\tan\theta_1} = \frac{\sin\theta_2}{\sin\theta_1} \cdot \frac{\cos\theta_1}{\cos\theta_2} = \frac1n \cdot \frac{\cos\theta_1}{\cos\theta_2}$$

Both cosines go to 1. The limit is $$\tfrac1n$$ again, which is 0.752 for water. "Three quarters" is this limit, rounded. The one ray with the angle 0 shows a direction and no depth. To judge a depth, an eye needs rays that come in at slightly different angles, so the depth that you see is never exactly $$\tfrac{D}{n}$$. It is as close to it as you like for a view that is steep enough, and that is all that "seen from straight above" can mean.

**Check.** The rows of part (a) rise towards 0.66667: 0.64904, then 0.66478, then 0.666648. For part (c), in the glass and with the angles 1° and 0.666648°: $$\tfrac{0.0116357}{0.0174551} = 0.66661$$, a little below $$\tfrac{1}{1.5}$$.

**Answer:** (a) 19.471°, 6.6478° and 0.666648°, with the quotients 0.64904, 0.66478 and 0.666648. (b) $$\tfrac1n = 0.66667$$. (c) $$\tfrac1n$$ again, so the depth seen from above is $$\tfrac{D}{n}$$ as a limit.

</details>

**8.** Find the mistake. A student hands in three limits at 0, each with the same reason.

- (i) $$\dfrac{\cos x - 1}{x}$$: "The top goes to 0, so the limit is 0."
- (ii) $$\dfrac{\cos x - 1}{x^2}$$: "The top goes to 0, so the limit is 0."
- (iii) $$\dfrac{\cos x - 1}{x^3}$$: "The top goes to 0, so the limit is 0."

The marker has ticked (i) as correct. Mark all three. For each one, say whether the result is right and whether the reason is right, and give a reason that holds.

<details class="check" markdown="1">
<summary>Solution</summary>

The reason is wrong all three times. A top that goes to 0 settles nothing when the bottom goes to 0 as well. The three tops are the same, and the three limits are not, so the top alone cannot decide.

What decides is how fast the top goes to 0 against the bottom. Step 5 found that $$\tfrac{1 - \cos x}{x^2}$$ has the limit $$\tfrac12$$. Lead each quotient back to it.

(i) $$\tfrac{\cos x - 1}{x} = -x \cdot \tfrac{1 - \cos x}{x^2}$$. By the product law the limit is $$-0 \cdot \tfrac12 = 0$$. The result 0 is right, and the student was lucky.

(ii) $$\tfrac{\cos x - 1}{x^2} = -\tfrac{1 - \cos x}{x^2}$$, and the limit is $$-\tfrac12$$. The result 0 is wrong.

(iii) Suppose that this quotient had a limit K. Multiply it by x, which has the limit 0. The product is the quotient of (ii), and by the product law it would have the limit $$K \cdot 0 = 0$$. But its limit is $$-\tfrac12$$. So there is no limit K. The values pass every bound, like $$-\tfrac{1}{2x}$$.

**Check.** At x = 0.1 the top is −0.0049958, and the three quotients are −0.04996, then −0.49958, then −4.9958. At x = 0.01 the top is −0.0000499996, and they are −0.0050000, then −0.4999958, then −49.9996. The first shrinks, the second settles, the third grows.

**Answer:** (i) Result right, reason wrong: the limit is 0 because the quotient is −x times something with the limit $$\tfrac12$$. (ii) Wrong: the limit is $$-\tfrac12$$. (iii) Wrong: there is no limit.

</details>

**9.** After a tablet with the dose D is swallowed, the amount of the drug in the blood at the time t is often modelled by

$$A(t) = D \cdot \frac{k_a}{k_a - k_e}\left(e^{-k_e t} - e^{-k_a t}\right)$$

Here $$k_a$$ is the rate at which the gut passes the drug on to the blood, and $$k_e$$ is the rate at which the body clears it. A hospital's program fits both rates to each patient. For one patient it stops with the message "division by zero".

- (a) What did the fit find for this patient? Take D = 100 mg, $$k_e = 0.2$$ per hour and t = 3 hours, and work out A for $$k_a$$ = 0.3, 0.21 and 0.201, and for 0.19 and 0.199.
- (b) Find the limit of A as $$k_a$$ goes to $$k_e$$, as a formula and as a number. You may use the limit $$\tfrac{e^u - 1}{u} \to 1$$ as u goes to 0, which lesson 4.2 gave as the mark of the number e.
- (c) What should the program do? Think also of a patient with $$k_a = 0.2001$$ and a machine that keeps eight digits: $$e^{-0.6} = 0.54881164$$ and $$e^{-0.6003} = 0.54864702$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The fit found equal rates, $$k_a = k_e$$, and the formula reads $$\tfrac00$$. One cell by hand, for $$k_a = 0.3$$: the bracket is $$e^{-0.6} - e^{-0.9} = 0.548812 - 0.406570 = 0.142242$$, the factor in front is $$100 \cdot \tfrac{0.3}{0.1} = 300$$, and $$300 \cdot 0.142242 = 42.67$$.

| $$k_a$$ | 0.3 | 0.21 | 0.201 | 0.199 | 0.19 |
| --- | --- | --- | --- | --- | --- |
| A in mg | 42.67 | 34.06 | 33.04 | 32.81 | 31.76 |

Both sides close in on a number near 32.9.

(b) Write $$k_a = k_e + \delta$$, so that δ is the small difference of the rates. Take the common factor out of the bracket:

$$e^{-k_e t} - e^{-(k_e + \delta)t} = e^{-k_e t}\left(1 - e^{-\delta t}\right)$$

Then

$$A = D\,(k_e + \delta)\,e^{-k_e t} \cdot \frac{1 - e^{-\delta t}}{\delta}$$

In the last fraction put $$u = -\delta t$$. Then $$\delta = -\tfrac{u}{t}$$, and the fraction is $$t \cdot \tfrac{e^u - 1}{u}$$. As δ goes to 0, u goes to 0 and is not 0, so the fraction goes to t. The other factors go to $$D\,k_e\,e^{-k_e t}$$. So

$$\begin{aligned} \lim_{k_a \to k_e} A &= D\,k_e\,t\,e^{-k_e t} \\[4pt] &= 100 \cdot 0.2 \cdot 3 \cdot 0.548812 \\[4pt] &= 32.93 \text{ mg} \end{aligned}$$

(c) For equal rates the program should use the formula $$D\,k\,t\,e^{-kt}$$. It should do so for nearly equal rates as well. With $$k_a = 0.2001$$ the eight-digit machine finds the bracket $$0.54881164 - 0.54864702 = 0.00016462$$, which has five digits, and then $$100 \cdot \tfrac{0.2001}{0.0001} \cdot 0.00016462 = 32.9405$$. The true amount is 32.9402. Three of the eight digits were lost, and the nearer the two rates are, the more are lost.

**Check.** The limit 32.93 lies between the neighbours 32.81 and 33.04 of the table. And it makes sense as a formula: at t = 0 it gives 0, and for large t the factor $$e^{-kt}$$ pulls it back to 0, as a drug in the blood should behave.

**Answer:** (a) Equal rates. The amounts are 42.67, 34.06 and 33.04 mg from above and 31.76 and 32.81 mg from below. (b) $$D\,k_e\,t\,e^{-k_e t} = 32.93$$ mg. (c) Switch to the formula of the limit when the rates are equal or nearly equal.

</details>

**10.** Eight loudspeakers hang in a row and play the same tone. Straight ahead their sound waves arrive in step. In a direction to the side, the wave of each speaker arrives a little after that of its neighbour, later by the phase angle φ. Adding the eight waves gives a sound that is stronger than that of one speaker by the factor

$$L(\varphi) = \frac{\sin 4\varphi}{\sin\frac{\varphi}{2}}$$

{% include figure.html name="cmp-array" caption="The size of the factor L for a row of eight loudspeakers, against the phase angle between neighbours." %}

- (a) Straight ahead, φ = 0, and the formula has no value. Find the limit there. Why is it the number you would expect?
- (b) Work out L for φ = 0.1 and φ = 0.01.
- (c) Find the smallest positive φ for which the row is silent. Is a limit needed there?
- (d) At φ = 2π the formula reads zero over zero again. Find the limit there, and say what it means for the listeners. The phase angle in the direction θ from straight ahead is $$\varphi = 2\pi \cdot \tfrac{d}{\lambda} \cdot \sin\theta$$, where d is the distance between neighbouring speakers and λ is the wavelength of the tone. The speakers hang 0.5 m apart, and sound travels 343 metres in a second. For which tones can φ reach 2π?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Give each sine the bottom that suits it:

$$\frac{\sin 4\varphi}{\sin\frac{\varphi}{2}} = \frac{\sin 4\varphi}{4\varphi} \cdot \frac{\frac{\varphi}{2}}{\sin\frac{\varphi}{2}} \cdot \frac{4\varphi}{\frac{\varphi}{2}}$$

The first two factors go to 1 and the last is 8. The limit is 8. Straight ahead the eight waves are in step, and eight equal waves in step add to eight times one wave.

(b) For φ = 0.1: $$\tfrac{\sin 0.4}{\sin 0.05} = \tfrac{0.389418}{0.0499792} = 7.7916$$. For φ = 0.01: $$\tfrac{0.0399893}{0.00499998} = 7.9979$$.

(c) The top is 0 when 4φ is a multiple of π. The first positive case is $$\varphi = \tfrac{\pi}{4} = 0.7854$$. The bottom there is $$\sin\tfrac{\pi}{8} = 0.3827$$, which is not 0. So L has the value 0 there, and no limit is needed: the number can be put in.

(d) Put $$\varphi = 2\pi + u$$. The top is $$\sin(8\pi + 4u) = \sin 4u$$, because 8π is four full turns. The bottom is $$\sin\left(\pi + \tfrac{u}{2}\right) = -\sin\tfrac{u}{2}$$, because half a turn changes the sign of a sine. So near 2π

$$L = -\frac{\sin 4u}{\sin\frac{u}{2}}$$

and by part (a) the limit is −8. Its size is 8: in this direction the row is as loud as straight ahead. The waves of neighbours are a whole swing apart there, and so they are in step again. The row then sends a second full beam to the side, where nobody planned one.

The largest φ that any direction offers belongs to sin θ = 1 and is $$2\pi \cdot \tfrac{d}{\lambda}$$. It reaches 2π when d is at least λ, so when the wavelength is 0.5 m or less. Such tones have $$\tfrac{343}{0.5} = 686$$ swings per second or more. For high tones the speakers must hang closer together.

**Check.** The values of part (b) come near 8 from below, and the figure shows the same top. For part (d): at φ = 2π + 0.1 a calculator gives L = −7.7916, the value of part (b) with the sign changed.

**Answer:** (a) 8. (b) 7.7916 and 7.9979. (c) $$\varphi = \tfrac{\pi}{4}$$, by putting the number in. (d) −8, a second beam of full strength, for tones of 686 swings per second and above.

</details>

### Stretch

**11.** A pattern, and how far it reaches.

- (a) Find $$\lim\limits_{x \to 2} \dfrac{x^4 - 16}{x - 2}$$.
- (b) Let n be a whole number, 1 or more, and let a be any number. Show that $$\lim\limits_{x \to a} \dfrac{x^n - a^n}{x - a} = n\,a^{n - 1}$$. The formula for the geometric sum of lesson 5.2 helps, read from right to left.
- (c) Does the same pattern give the right limit for n = −1 and for n = ½? Take a positive a, and work the two limits out with the tools of this lesson.
- (d) Say in the language of lesson 8.1 what these limits are.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The scheme of lesson 5.9 with c = 2 turns the coefficients 1, 0, 0, 0, −16 into 1, 2, 4, 8 and the remainder 0. So $$x^4 - 16 = (x - 2)(x^3 + 2x^2 + 4x + 8)$$, and for x ≠ 2 the quotient is the second bracket. Its limit at 2 is $$8 + 8 + 8 + 8 = 32$$.

(b) Part (a) shows the pattern. In general,

$$\begin{aligned} &x^n - a^n = (x - a) \\[4pt] &\quad \cdot \left(x^{n-1} + x^{n-2}a + x^{n-3}a^2 + \dots + a^{n-1}\right) \end{aligned}$$

Multiply out to see it: x times the long bracket gives $$x^n + x^{n-1}a + \dots + x\,a^{n-1}$$, and −a times it gives $$-x^{n-1}a - \dots - a^n$$. All the terms between the first and the last cancel in pairs. This is the geometric sum formula of lesson 5.2 with the ratio $$\tfrac{a}{x}$$, cleared of fractions.

For x ≠ a the quotient is the long bracket. It has n terms, and each of them is a product of powers of x and of a in which the exponents add up to n − 1. By the product law each term has the limit $$a^{n-1}$$, and by the sum law the bracket has the limit $$n\,a^{n-1}$$.

(c) For n = −1, bring the top over a common denominator:

$$\frac{\frac1x - \frac1a}{x - a} = \frac{a - x}{x\,a\,(x - a)} = -\frac{1}{x\,a} \qquad \text{for } x \ne a$$

The limit is $$-\tfrac{1}{a^2}$$. The pattern says $$(-1) \cdot a^{-2}$$, which is the same.

For n = ½, multiply by the partner:

$$\begin{aligned} &\frac{\sqrt{x} - \sqrt{a}}{x - a} = \frac{x - a}{(x - a)\left(\sqrt{x} + \sqrt{a}\right)} \\[4pt] &\quad = \frac{1}{\sqrt{x} + \sqrt{a}} \\[4pt] &\text{for } x \ne a \end{aligned}$$

The limit is $$\tfrac{1}{2\sqrt{a}}$$. The pattern says $$\tfrac12\,a^{-1/2}$$, which is the same.

(d) The quotient is the average rate of change of the function $$x^n$$ between a and x, and the slope of the line through two points of its graph. The limit is the rate of change at a, and the slope of the tangent there. Lesson 8.1 promised a rule for it. The pattern holds for every exponent, and the stage on derivatives proves that.

**Check.** (a) One row: $$2.01^4 = 16.32240801$$, and $$\tfrac{0.32240801}{0.01} = 32.24$$. (c) With a = 4 and x = 4.01: $$\sqrt{4.01} = 2.0024984$$, so the quotient is 0.24984, near $$\tfrac{1}{2 \cdot 2} = 0.25$$.

**Answer:** (a) 32. (b) Shown. (c) Yes: $$-\tfrac{1}{a^2}$$ and $$\tfrac{1}{2\sqrt{a}}$$, as the pattern says. (d) The rate of change of $$x^n$$ at a.

</details>

**12.** Step 1 claimed that a root and a sine have their value as their limit. Prove it.

- (a) Let a be positive. Show that $$\lvert \sqrt{x} - \sqrt{a} \rvert \le \dfrac{\lvert x - a \rvert}{\sqrt{a}}$$ for every x that is not negative. Conclude that $$\sqrt{x}$$ has the limit $$\sqrt{a}$$ at a.
- (b) Why does part (a) say nothing for a = 0? Show from the sentence about tolerances that $$\sqrt{x}$$ has the limit 0 from the right at 0.
- (c) Show that $$\lvert \sin x - \sin a \rvert \le \lvert x - a \rvert$$ for all x and a. Use the formula for a difference of two sines from lesson 6.9, and the fact that the size of $$\sin u$$ is never more than the size of u. Conclude.
- (d) Get the same for the cosine without new work.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiply and divide by the partner:

$$\sqrt{x} - \sqrt{a} = \frac{x - a}{\sqrt{x} + \sqrt{a}}$$

The bottom is at least $$\sqrt{a}$$, because $$\sqrt{x}$$ is not negative. A smaller bottom makes a larger fraction, so the size of the left side is at most $$\tfrac{\lvert x - a \rvert}{\sqrt{a}}$$. Call this bound w(x). Then

$$-w(x) \le \sqrt{x} - \sqrt{a} \le w(x)$$

and both walls go to 0 as x goes to a, because $$\sqrt{a}$$ is a fixed number that is not 0. By the squeeze theorem $$\sqrt{x} - \sqrt{a}$$ goes to 0, and by the sum law $$\sqrt{x}$$ goes to $$\sqrt{a}$$.

(b) For a = 0 the bound divides by 0. Go back to the sentence. Name a tolerance t. For every x between 0 and t², the root of x is between 0 and t, because the root rises. So the root is within t of 0 for all positive x near enough to 0. That is the limit 0 from the right. From the left there is nothing to ask, because the root is not defined there.

(c) The formula of lesson 6.9 is

$$\sin x - \sin a = 2\cos\frac{x + a}{2}\,\sin\frac{x - a}{2}$$

A cosine has a size of at most 1. For the sine, lesson 6.14 showed that $$\sin u < u$$ for u between 0 and $$\tfrac{\pi}{2}$$. For larger u, $$\sin u$$ is at most 1 and u is more than 1.5. For negative u, both sides change their sign. So the size of $$\sin u$$ is at most the size of u, for every u. Together:

$$\lvert \sin x - \sin a \rvert \le 2 \cdot 1 \cdot \frac{\lvert x - a \rvert}{2} = \lvert x - a \rvert$$

The walls $$-\lvert x - a \rvert$$ and $$\lvert x - a \rvert$$ go to 0, and as in part (a) the sine has the limit $$\sin a$$ at a.

(d) $$\cos x = \sin\left(\tfrac{\pi}{2} - x\right)$$. By part (c), with the angles $$\tfrac{\pi}{2} - x$$ and $$\tfrac{\pi}{2} - a$$, whose difference has the size $$\lvert x - a \rvert$$:

$$\lvert \cos x - \cos a \rvert \le \lvert x - a \rvert$$

and the cosine has the limit $$\cos a$$ at a.

**Check.** Try the bounds with numbers. For a = 4 and x = 4.1: $$\sqrt{4.1} - 2 = 0.0248$$, and the bound is $$\tfrac{0.1}{2} = 0.05$$. For a = 1 and x = 1.1: $$\sin 1.1 - \sin 1 = 0.8912 - 0.8415 = 0.0497$$, and the bound is 0.1.

**Answer:** Shown. The bounds are $$\tfrac{\lvert x - a \rvert}{\sqrt{a}}$$ for the root and $$\lvert x - a \rvert$$ for the sine and the cosine.

</details>

**13.** A circle in the reasoning. Problem 7 of lesson 8.1 drew polygons with n corners inside and outside a circle of radius 1. Their areas are $$\tfrac n2 \sin\tfrac{2\pi}{n}$$ and $$n\tan\tfrac{\pi}{n}$$. With $$\tfrac{\sin x}{x} \to 1$$ the inner areas went to π, and that looked like a proof that the disc has the area π.

- (a) Show that the outer areas go to π as well. The disc lies between the polygons for every n. Why does that fix its area?
- (b) Now look at how lesson 6.14 got the walls $$\cos x < \tfrac{\sin x}{x} < 1$$. It compared three areas, and for the slice of the disc it used that "the whole disc has the area π". What is wrong with the proof that the disc has the area π?
- (c) Repair it. The angle x, in radians, is the length of the arc that it cuts from the unit circle, and π is half the length of the whole circle. Use two facts about lengths. A straight line is the shortest way between two points. And of two paths between the same two points that bend the same way, the inner one is shorter. Show from the figure that $$\sin x < x < \tan x$$ for x between 0 and $$\tfrac{\pi}{2}$$, without the area of any slice.

{% include figure.html name="cmp-arc" caption="An arc of the unit circle with the angle x. The touching lines at A and at P meet at S." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put $$w = \tfrac{\pi}{n}$$. Then $$n = \tfrac{\pi}{w}$$ and the outer area is $$\pi \cdot \tfrac{\tan w}{w}$$. As n grows, w goes to 0 and is not 0, and by Step 5 the area goes to π. Now call the area of the disc A. For every n,

$$\tfrac n2 \sin\tfrac{2\pi}{n} \le A \le n\tan\tfrac{\pi}{n}$$

A does not depend on n. If A were less than π, the inner areas, which go to π, would pass it sooner or later. If A were more than π, the outer areas would fall below it. So A is π. This is the squeeze with a constant in the middle, and it is the step that Archimedes took in lesson 5.3 when he showed that an area "can be neither greater nor less".

(b) The proof runs in a circle. It proves that the disc has the area π from the limit of $$\tfrac{\sin x}{x}$$. That limit came from the walls. The walls came from the area of a slice, and the area of the slice was taken from the area of the whole disc. So the result was used on the way to itself. Nothing false was said. But nothing was proved either.

(c) In the figure, O is the centre, A is the point (1, 0), and P is the point of the circle at the angle x. The arc from A to P has the length x.

The left inequality. The line from P straight down to OA has the length $$\sin x$$. It is the shortest way from P to the line OA, so it is at most as long as the straight line from P to A. That line is shorter than the arc from P to A, because a straight line is the shortest way between two points. So $$\sin x < x$$.

The right inequality. The touching line at A is upright. The ray from O through P meets it at T, and $$AT = \tan x$$. The touching line at P meets AT at a point S. Go from A to P by way of S: this path and the arc join the same two points and bend the same way, and the arc is the inner one. So

$$x < AS + SP$$

At P the touching line stands at a right angle to the radius, so SPT is a triangle with its right angle at P. Its longest side is ST, and so $$SP < ST$$. Together:

$$x < AS + SP < AS + ST = AT = \tan x$$

Now divide $$\sin x < x$$ by x, and divide $$x < \tan x$$ by x and multiply by $$\cos x$$. That gives $$\cos x < \tfrac{\sin x}{x} < 1$$ with no area in it. The limit of Step 5 stands on lengths alone, and with it part (a) is a proof that the disc of radius 1 has the area π, half the length of its edge.

**Check.** With x = 1: $$\sin 1 = 0.8415$$ and $$\tan 1 = 1.5574$$, and 1 lies between them. In the figure, $$AS = SP = \tan\tfrac{x}{2}$$, which is 0.5463 for x = 1. The path by way of S has the length 1.0926, between the arc 1 and the 1.5574 of AT.

**Answer:** (a) $$\pi \cdot \tfrac{\tan w}{w}$$ goes to π, and a constant between two walls with the same limit is that limit. (b) The area of the disc was used to prove the walls. (c) $$\sin x < x$$ by the shortest way, and $$x < \tan x$$ by the path through S.

</details>

## In a paper

David Goldberg, *What Every Computer Scientist Should Know About Floating-Point Arithmetic*, ACM Computing Surveys, March 1991. The quotations are from the edited reprint in the Numerical Computation Guide of Sun Microsystems.

A computer keeps a fixed number of digits of every number, and rounds after every step. Goldberg's paper is the text that programmers are sent to when their sums come out wrong. Its section "Cancellation" is this lesson, seen from inside the machine. To make things visible, the paper works on a toy machine that keeps three decimal digits.

> Catastrophic cancellation occurs when the operands are subject to rounding errors.

The example that follows uses the expression under the root of the quadratic formula:

> consider b = 3.34, a = 1.22, and c = 2.28. The exact value of b² − 4ac is .0292. But b² rounds to 11.2 and 4ac rounds to 11.1, hence the final answer is .1 which is an error by 70 ulps

An "ulp" is a unit in the last place that the machine keeps. Then comes the sentence that explains the opening of this lesson:

> The subtraction did not introduce any error, but rather exposed the error introduced in the earlier multiplications.

And the cure:

> A formula that exhibits catastrophic cancellation can sometimes be rearranged to eliminate the problem.

The paper shows it on the quadratic formula, its formula (4):

$$\begin{aligned} &r_1 = \frac{-b + \sqrt{b^2 - 4ac}}{2a} \\[4pt] &r_2 = \frac{-b - \sqrt{b^2 - 4ac}}{2a} \end{aligned}$$

When b² is much larger than ac, the root is nearly the size of b, and for a positive b the top of r₁ is a difference of two nearly equal numbers. The paper's advice is to "multiply the numerator and denominator of r₁ by" the partner $$-b - \sqrt{b^2 - 4ac}$$, and likewise for r₂, to obtain its formula (5):

$$\begin{aligned} &r_1 = \frac{2c}{-b - \sqrt{b^2 - 4ac}} \\[4pt] &r_2 = \frac{2c}{-b + \sqrt{b^2 - 4ac}} \end{aligned}$$

That is Step 3 of this lesson.

**Do it by hand.**

1. Redo the example on the toy machine. Work out b² and 4ac exactly, round each to three digits, and subtract. How large is the result against the true .0292?
2. Carry out the multiplication that leads from formula (4) to formula (5).
3. Take the equation $$ax^2 + 5x - 3 = 0$$ and let a go to 0. For a = 0 it is the equation of a line with the solution 0.6. What does formula (4) read for r₁ at a = 0? Find the limit of r₁ as a goes to 0 from formula (5). Work out r₁ and r₂ for a = 1, 0.1, 0.01 and 0.001. What happens to r₂?
4. Later the paper computes $$\ln(1 + x)$$ for small x by a trick, and explains it with the function $$\mu(x) = \tfrac{\ln(1 + x)}{x}$$, of which it says: "µ is almost constant, since ln(1 + x) ≈ x". Say this in the language of limits, and prove it from the limit $$\tfrac{e^u - 1}{u} \to 1$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(1) $$b^2 = 3.34^2 = 11.1556$$, which rounds to 11.2. And $$4ac = 4 \cdot 1.22 \cdot 2.28 = 11.1264$$, which rounds to 11.1. The machine finds $$11.2 - 11.1 = 0.1$$. The true value is $$11.1556 - 11.1264 = 0.0292$$. The result is more than three times too large, and yet each product was right to three digits and the subtraction was exact.

(2) Write D for $$b^2 - 4ac$$. The top becomes $$\left(-b + \sqrt{D}\right)\left(-b - \sqrt{D}\right) = b^2 - D = 4ac$$. So

$$r_1 = \frac{4ac}{2a\left(-b - \sqrt{b^2 - 4ac}\right)} = \frac{2c}{-b - \sqrt{b^2 - 4ac}}$$

The a has cancelled, which needs a ≠ 0.

(3) With b = 5 and c = −3 the root is $$\sqrt{25 + 12a}$$. At a = 0, formula (4) reads $$\tfrac{-5 + 5}{0} = \tfrac00$$ for r₁. Formula (5) is $$r_1 = \tfrac{-6}{-5 - \sqrt{25 + 12a}} = \tfrac{6}{5 + \sqrt{25 + 12a}}$$. Its bottom is 10 at a = 0, so the limit is 0.6. The root of the line is the limit of the small root of the parabola.

| a | 1 | 0.1 | 0.01 | 0.001 |
| --- | --- | --- | --- | --- |
| r₁ | 0.541381 | 0.592968 | 0.599282 | 0.599928 |
| r₂ | −5.541 | −50.59 | −500.6 | −5,000.6 |

The other root has no limit. It runs off beyond every bound, and at a = 0 it is gone: a line has one zero. On a computer with sixteen digits, formula (4) gives r₁ = 0.59996 for a = 10⁻¹², then 0.444 for a = 10⁻¹⁵, and 0 for a = 10⁻¹⁶. Formula (5) gives 0.6 every time.

(4) "Almost constant near 0" says that µ has a limit at 0, and "since ln(1 + x) ≈ x" says that the limit is 1. At 0 itself µ reads $$\tfrac00$$. For the proof put $$u = \ln(1 + x)$$. Then $$x = e^u - 1$$, and

$$\mu = \frac{u}{e^u - 1}$$

As x goes to 0, u goes to $$\ln 1 = 0$$, and u is not 0 as long as x is not. The quotient $$\tfrac{e^u - 1}{u}$$ goes to 1, and by the quotient law so does its reciprocal.

That is why the trick works. The machine cannot form 1 + x without rounding it. So it works out µ at the slightly wrong place where the sum is exact. A function with a limit changes very little near the place, so the value of µ there is as good as the right one.

</details>

**Read the claims closely.**

- **"sometimes".** The paper does not promise that every cancellation can be rearranged away. It names one that cannot, in the same quadratic formula: of the difference b² − 4ac it says that this cancellation "cannot be eliminated by a simple rearrangement of the formula". There is a reason. When b² is nearly 4ac, the two roots nearly agree, and a tiny change in a coefficient moves them a great deal. Rounding b² or 4ac acts like such a change, and no way of writing the formula avoids it. In the paper's own example the true roots are −1.299 and −1.439, and with the machine's 0.1 under the root they come out as −1.239 and −1.498. The paper takes the given numbers as exact, and its cure is to work out b² − 4ac, and only that, with twice as many digits. In the example this gives .0292 and the true roots. If the coefficients are measured and rounded themselves, even that does not help. Then the answer depends on digits that nobody gave you.
- **Formula (5) is not "the good formula".** Read on in the paper: "Therefore, use formula (5) for computing r₁ and (4) for r₂. On the other hand, if b < 0, use (4) for computing r₁ and (5) for r₂." For a negative b the difference of nearly equal numbers sits in the other root. Someone who replaces (4) by (5) everywhere has moved the disease, not cured it. The rule that holds is the one of Step 3: find where two nearly equal numbers are subtracted, and rewrite that place.
- **"70 ulps".** The reprint carries a footnote by its editor at this spot: "700, not 70. Since .1 − .0292 = .0708, the error in terms of ulp(0.0292) is 708 ulps." Both counts can be defended. The error is 0.0708. Counted in units of the last place of the machine's answer .100, it is 70.8. Counted in units of the last place of the true answer .0292, it is 708. A count of errors needs its unit said, and the relative error has no such trouble: $$\tfrac{0.0708}{0.0292}$$ is 242%.
- **What the limit adds.** The paper is about machines, and it never uses the word "limit" in this section. (In a later one it does. There $$\tfrac{\sin x}{x}$$ and $$\tfrac{1 - \cos x}{x}$$, which go to 1 and to 0, explain why a computer answers $$\tfrac00$$ with "not a number".) But each of its repairs is the removal of a hole: a zero over a zero in r₁ as a goes to 0, and in µ as x goes to 0. When you meet a formula that loses digits, ask which limit it is hiding. The algebra that finds the limit is the algebra that repairs the formula.

## In code

Optional. Nothing later depends on it.

The program works out the energy of the opening for a car of 1,200 kg, once as the textbooks write it and once in the rewritten form of Step 3, and divides each by Newton's value.

```python
import math

C = 299_792_458.0  # the speed of light in metres per second


def energy_plain(m, v):
    """Einstein's energy of motion, as the textbooks write it."""
    u = v * v / (C * C)
    return m * C * C * (1 / math.sqrt(1 - u) - 1)


def energy_rewritten(m, v):
    """The same energy after the partner trick of Step 3."""
    u = v * v / (C * C)
    root = math.sqrt(1 - u)
    return m * v * v / (root * (1 + root))


if __name__ == "__main__":
    m = 1200.0
    print("  speed in m/s    plain / Newton    rewritten / Newton")
    for v in (3e7, 3e6, 3e5, 3e4, 3e3, 300.0, 30.0, 3.0):
        newton = 0.5 * m * v * v
        plain = energy_plain(m, v) / newton
        better = energy_rewritten(m, v) / newton
        print(f"{v:14,.0f}  {plain:16.10f}  {better:20.12f}")
```

```text
  speed in m/s    plain / Newton    rewritten / Newton
    30,000,000      1.0075736153        1.007573615275
     3,000,000      1.0000751101        1.000075110147
       300,000      1.0000007512        1.000000751039
        30,000      1.0000000133        1.000000007510
         3,000      1.0000005898        1.000000000075
           300      1.0000360678        1.000000000001
            30      1.0199924417        1.000000000000
             3      4.4347497464        1.000000000000
```

The right column is what the mathematics says: the quotient comes down to 1 and stays there. The left column agrees with it to ten places at 30,000 km/s and to eight places at 30 km/s. Below that it has fewer right digits with every row, and in the last row none.

**Your turn.** The paper's Theorem 4 computes $$\ln(1 + x)$$ like this: if the machine's sum 1 + x is equal to 1, the result is x. Otherwise it is $$x \cdot \tfrac{\ln(w)}{w - 1}$$, where w is the machine's sum 1 + x. Write this as a function. Compare it with `math.log(1 + x)` and with the library function `math.log1p(x)` for x = 10⁻⁵, 10⁻¹⁰, 10⁻¹⁵ and 10⁻¹⁷. Which column is right? For small x the true value is very close to $$x - \tfrac{x^2}{2}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
import math


def log_trick(x):
    """ln(1 + x) by the formula of Theorem 4."""
    w = 1 + x
    if w == 1:
        return x
    return x * math.log(w) / (w - 1)


print("    x     log(1 + x)          the trick           log1p")
for x in (1e-5, 1e-10, 1e-15, 1e-17):
    plain = math.log(1 + x)
    print(f"{x:.0e}  {plain:.12e}  {log_trick(x):.12e}  {math.log1p(x):.12e}")
```

```text
    x     log(1 + x)          the trick           log1p
1e-05  9.999950000399e-06  9.999950000333e-06  9.999950000333e-06
1e-10  1.000000082690e-10  9.999999999500e-11  9.999999999500e-11
1e-15  1.110223024625e-15  1.000000000000e-15  1.000000000000e-15
1e-17  0.000000000000e+00  1.000000000000e-17  1.000000000000e-17
```

For x = 10⁻¹⁰ the true value is $$10^{-10} - \tfrac12 \cdot 10^{-20}$$, which is 9.9999999995 · 10⁻¹¹. The trick and the library function show it. The plain formula is wrong from the eighth digit on. At 10⁻¹⁵ it is 11% too large, and at 10⁻¹⁷ it gives 0, because the machine's 1 + x is 1 there. The trick loses nothing, although it works with the same rounded sum. It divides by the same wrong amount that the logarithm was given.

</details>
