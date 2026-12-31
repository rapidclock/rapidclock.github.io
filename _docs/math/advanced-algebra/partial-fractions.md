---
title: "Partial Fractions"
description: "How to take a fraction of two polynomials apart into simple pieces, and why that is worth doing. You learn to find the pieces by putting in the zeros of the bottom, to read each number as the strength of a pole, to divide first when the top is too heavy, to handle a repeated factor and a quadratic factor, and to use the pieces: sums collapse, series can be written down term by term, and each form of a formula has its own job."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/functions/rational-functions/
  - /math/advanced-algebra/sums-worth-knowing/
  - /math/advanced-algebra/infinite-geometric-series/
  - /math/advanced-algebra/polynomials-in-depth/
next:
  - /math/advanced-algebra/conic-sections/
---

## The problem

A rocket carries a probe with a mass of 1 kg from the ground to the height of the International Space Station, about 400 km. Leave aside the speed that the probe needs up there. How much energy does the lift alone take?

Work is force times distance. On the ground the probe weighs 9.81 newtons. So the first answer is

$$9.81 \ \text{N} \cdot 400 \ \text{km} = 3924 \ \text{kJ}$$

That is 3.92 megajoules. But the weight does not stay the same on the way up. Gravity falls off with the square of the distance from the centre of the Earth. The Earth has a radius of 6,371 km, so at the distance r from the centre the probe weighs

$$9.81 \cdot \left(\frac{6371}{r}\right)^2 \ \text{N}$$

At the top r is 6,771 km, and the weight is 8.685 N. With that weight for the whole way the answer is $$8.685 \cdot 400 = 3474$$ kJ.

The truth lies between 3,474 kJ and 3,924 kJ. That is a bound in the sense of lesson 5.10, and a loose one. To tighten it, cut the climb into four steps of 100 km. On each step the weight is at most what it is at the start of the step, and at least what it is at the end.

| Step | Weight at its start | Weight at its end |
| --- | --- | --- |
| 0 to 100 km | 9.810 N | 9.509 N |
| 100 to 200 km | 9.509 N | 9.222 N |
| 200 to 300 km | 9.222 N | 8.948 N |
| 300 to 400 km | 8.948 N | 8.685 N |

{% include figure.html name="pf-lift" caption="The weight of the probe on the way up, and the two staircases that hold it in. The upper staircase uses the weight at the start of each step, the lower one the weight at the end." %}

Add each column and multiply by 100 km. The upper bound is $$37.489 \cdot 100 = 3749$$ kJ, and the lower bound is $$36.364 \cdot 100 = 3636$$ kJ. Better, but still two numbers. With 400 steps of 1 km the bounds are 3,691.6 kJ and 3,692.8 kJ, at the price of 400 weights to work out. And for the next height the work starts again. Is there no formula?

Look at one step, from the distance a to the distance b from the centre. Write R for the radius of the Earth and g for 9.81, so that the weight at the distance r is $$\frac{gR^2}{r^2}$$. The work on the step lies between

$$gR^2 \cdot \frac{b - a}{b^2} \qquad\text{and}\qquad gR^2 \cdot \frac{b - a}{a^2}$$

Because a is less than b, the product $$ab$$ lies between $$a^2$$ and $$b^2$$. So the fraction $$\frac{b - a}{ab}$$ lies between the two bounds as well. And this fraction can be taken apart:

$$\frac{b - a}{ab} = \frac{b}{ab} - \frac{a}{ab} = \frac{1}{a} - \frac{1}{b}$$

Now add up the steps. Each step gives $$gR^2$$ times "one over its start, minus one over its end". The end of one step is the start of the next, so the sum collapses in the way of lesson 5.3. Only the very first and the very last term are left:

$$\begin{aligned} gR^2 \left(\frac{1}{R} - \frac{1}{R + h}\right) &= \frac{g\,R\,h}{R + h} \\[4pt] &= \frac{9.81 \cdot 6371 \cdot 400}{6771} \\[4pt] &= 3692.2 \ \text{kJ} \end{aligned}$$

Here h is the height of the climb. The result does not depend on the steps at all, and it lies inside the bounds of every cut: between 3,636 and 3,749, and between 3,691.6 and 3,692.8. The section "Why it works" shows that it is the exact answer. The lift takes 3.69 megajoules.

The whole calculation turned on one move. A single fraction, $$\frac{b - a}{ab}$$, was written as a difference of two simpler ones, and after that the sum did itself. Lesson 5.3 made the same move once, with $$\frac{1}{k(k+1)}$$. Both times the pieces could be seen with the naked eye. Usually they cannot. What are the simple pieces of

$$\frac{5x - 4}{x^2 - x - 2} \qquad\text{or of}\qquad \frac{6}{k\,(k + 1)(k + 2)}\ ?$$

**How do you take a fraction apart into simple pieces when you cannot see them?**

The method is called **partial fractions**. It is the working step behind sums like the one above and behind formulas for sequences. Later it is the working step behind the integrals of Stage 10 and the transforms of Stage 15. It is also a way of seeing: it shows what a fraction of two polynomials is made of.

## Building the idea

### Step 1: Adding fractions, run backwards

Adding two fractions takes no thought. Bring them to a common bottom and add the tops:

$$\begin{aligned} \frac{2}{x - 2} + \frac{3}{x + 1} &= \frac{2\,(x + 1) + 3\,(x - 2)}{(x - 2)(x + 1)} \\[4pt] &= \frac{5x - 4}{x^2 - x - 2} \end{aligned}$$

Now go the other way. Start from the fraction on the right and suppose that nobody has told you where it came from.

The first clue is the bottom. It factors: $$x^2 - x - 2 = (x - 2)(x + 1)$$. When fractions are added, the common bottom is the product of the single bottoms. So the pieces must have had the bottoms $$x - 2$$ and $$x + 1$$. Their tops are not known yet. Call them A and B and suppose that they are plain numbers. The section "Why it works" shows that numbers are enough.

$$\frac{5x - 4}{(x - 2)(x + 1)} = \frac{A}{x - 2} + \frac{B}{x + 1}$$

Multiply both sides by the bottom $$(x - 2)(x + 1)$$. All fractions are gone:

$$5x - 4 = A\,(x + 1) + B\,(x - 2)$$

This has to hold for every x. Sort the right side by powers of x: $$(A + B)\,x + (A - 2B)$$. Two polynomials agree for every x only if they have the same coefficients. So

$$A + B = 5 \qquad\text{and}\qquad A - 2B = -4$$

Subtract the second equation from the first: $$3B = 9$$. So $$B = 3$$ and $$A = 2$$. The pieces are found.

This way is called **comparing coefficients**. It always works. With many pieces it gets long, because it leads to as many equations as there are unknown numbers.

A word on names. A fraction of two polynomials is a rational function, as in lesson 3.7. Its simple pieces are its partial fractions. Papers say "expanding in partial fractions" or just "by partial fractions", and they expect you to do the step yourself.

### Step 2: Put in the zeros

There is a faster way. The equation

$$5x - 4 = A\,(x + 1) + B\,(x - 2)$$

holds for every x. So choose x to your own advantage. Put in $$x = 2$$, and the term with B drops out: $$6 = 3A$$, so $$A = 2$$. Put in $$x = -1$$, and the term with A drops out: $$-9 = -3B$$, so $$B = 3$$. Each zero of the bottom wipes out all pieces but one.

This can be done without writing the equation at all. To find the number over $$x - 2$$, cover the factor $$x - 2$$ in the bottom of the fraction with a finger, and put $$x = 2$$ into what you still see:

$$A = \frac{5 \cdot 2 - 4}{2 + 1} = 2 \qquad\qquad B = \frac{5 \cdot (-1) - 4}{-1 - 2} = 3$$

This is the **cover-up rule**. It works for every factor $$x - a$$ that occurs once in the bottom.

One doubt should be cleared up. The fraction has no value at $$x = 2$$, because its bottom is 0 there. Is it allowed to put in 2? Yes, because the number 2 goes into the equation between the two polynomials, and polynomials have values everywhere. The two sides agree wherever the fraction exists, which is at every x but two. By lesson 5.9 a polynomial of degree 1 that is not the zero polynomial has at most one zero. The difference of the two sides has far more zeros than that. So it is the zero polynomial, and the two sides agree at 2 and at −1 as well.

With three factors the gain is plain. Take

$$\frac{4x^2 - 5x - 3}{x\,(x - 1)(x + 3)} = \frac{A}{x} + \frac{B}{x - 1} + \frac{C}{x + 3}$$

Cover x and put in 0: $$A = \frac{-3}{(-1) \cdot 3} = 1$$. Cover $$x - 1$$ and put in 1: $$B = \frac{4 - 5 - 3}{1 \cdot 4} = -1$$. Cover $$x + 3$$ and put in −3: $$C = \frac{36 + 15 - 3}{(-3)(-4)} = 4$$. Three numbers in three lines, where comparing coefficients would have asked for three equations with three unknowns.

### Step 3: What the numbers mean

The numbers A and B are more than the result of a trick. Look at the function $$f(x) = \frac{5x - 4}{(x - 2)(x + 1)}$$ close to $$x = 2$$.

| x | f(x) | The piece 2 over (x − 2) | The piece 3 over (x + 1) |
| --- | --- | --- | --- |
| 2.1 | 20.97 | 20 | 0.97 |
| 2.01 | 201.00 | 200 | 1.00 |
| 2.001 | 2001.00 | 2000 | 1.00 |
| 1.99 | −199.00 | −200 | 1.00 |

Near 2 the function is the first piece plus something calm. The first piece does all the running. The second piece hardly moves: it stays near 1.

A place where the bottom of a fraction is 0 and the top is not is called a **pole**. Lesson 3.7 drew a vertical asymptote there. The number over $$x - a$$ tells how strongly the function runs away at the pole a. Here f runs away at 2 twice as strongly as $$\frac{1}{x - 2}$$, and at −1 three times as strongly as $$\frac{1}{x + 1}$$. Call this number the **strength** of the pole.

Now the cover-up rule makes sense. Close to the pole, everything in the fraction except the factor $$x - 2$$ hardly changes. It may as well be frozen at its value at the pole. That frozen value is the strength.

{% include figure.html name="pf-pieces" caption="The function and its two pieces. Near each pole one piece does the running and the other is almost level. Far from both poles all pieces are small." %}

So a rational function with single poles is a sum of copies of the curve of $$\frac{1}{x}$$ from lesson 3.7. Each copy is shifted to its pole and stretched by its strength. Partial fractions find the copies.

### Step 4: A top-heavy fraction: divide first

Try the method on $$f(x) = \frac{x^3 + 2}{x^2 - 1}$$. The bottom is $$(x - 1)(x + 1)$$. The cover-up rule gives

$$A = \frac{1 + 2}{1 + 1} = \frac{3}{2} \qquad\qquad B = \frac{-1 + 2}{-1 - 1} = -\frac{1}{2}$$

Now check with a value that was not used, $$x = 2$$. The fraction gives $$\frac{10}{3}$$. The pieces give $$\frac{3}{2} - \frac{1}{6} = \frac{4}{3}$$. That is wrong by 2. With $$x = 3$$ the fraction gives $$\frac{29}{8}$$ and the pieces give $$\frac{3}{4} - \frac{1}{8} = \frac{5}{8}$$. Wrong by 3. The pieces are off by exactly x.

The reason shows far out. Every simple piece dies away for large x, so a sum of them dies away too. But this fraction has the degree 3 on top and the degree 2 below, and by lesson 3.7 it grows like x. No sum of simple pieces can do that. Something is missing, and lesson 5.9 says what. Divide with remainder:

$$\begin{aligned} &x^3 + 2 = x \cdot (x^2 - 1) + (x + 2) \\[4pt] &\text{so}\quad \frac{x^3 + 2}{x^2 - 1} = x + \frac{x + 2}{x^2 - 1} \end{aligned}$$

The fraction that is left has a top of lower degree than its bottom. Such a fraction is called **proper**. Its pieces are found as before, and the numbers are the ones from above:

$$\frac{x^3 + 2}{x^2 - 1} = x + \frac{3/2}{x - 1} - \frac{1/2}{x + 1}$$

Notice that the cover-up rule gave the right strengths even for the top-heavy fraction. The strength of a pole is a matter of what happens close to the pole, and the part x is calm there. What the rule cannot give is the polynomial part.

{% include figure.html name="pf-improper" caption="Far out, the curve follows the line y = x, the polynomial part. The two simple pieces matter only near the poles." %}

The full form now has three kinds of parts, and each one answers a question about the function. The polynomial part says what the function does far out. The poles say where it runs away. The strengths say how hard.

### Step 5: A factor that occurs twice

Take $$\frac{x + 3}{(x - 1)^2}$$. The bottom has one zero, and it counts twice. Which pieces fit?

The piece $$\frac{A}{x - 1}$$ alone cannot be enough. Brought to the bottom $$(x - 1)^2$$, its top is $$A\,(x - 1)$$, which is 0 at $$x = 1$$. The top $$x + 3$$ is 4 there. The piece $$\frac{B}{(x - 1)^2}$$ alone cannot be enough either, because its top is a number and $$x + 3$$ is not. Both together work:

$$\frac{x + 3}{(x - 1)^2} = \frac{A}{x - 1} + \frac{B}{(x - 1)^2}$$

Multiply by $$(x - 1)^2$$: $$x + 3 = A\,(x - 1) + B$$. Put in the zero, $$x = 1$$: $$B = 4$$. For A, the zero is used up. Take any other value, or compare the coefficients of x: $$A = 1$$.

$$\frac{x + 3}{(x - 1)^2} = \frac{1}{x - 1} + \frac{4}{(x - 1)^2}$$

There is a shorter way to see it. Write the top in powers of $$x - 1$$: $$x + 3 = (x - 1) + 4$$. Then divide each part by $$(x - 1)^2$$.

The rule: **a factor that occurs m times needs m pieces, one for each power from 1 to m.** The cover-up rule finds the number over the highest power. The other numbers need other values of x.

{% include figure.html name="pf-double" caption="A single pole changes sign: the curve goes down on one side and up on the other. A double pole goes the same way on both sides, and far more steeply." %}

A pole of this kind is called a double pole. At the distance 0.01 from the pole, $$\frac{1}{x - 1}$$ is 100 and $$\frac{1}{(x - 1)^2}$$ is 10,000. So near a double pole the piece with the square does the running, and the other piece is a correction.

Counting gives a check on the form. A proper fraction with a bottom of degree 2 has a top with two coefficients, here 1 and 3. To match every such top, the form needs two unknown numbers. In general: **the form has as many unknown numbers as the degree of the bottom.**

### Step 6: A quadratic factor without zeros

The factor $$x^2 + 1$$ has no zero among the real numbers, so it cannot be split into factors of degree 1. It stays whole. Its piece gets a top of degree 1, with two unknown numbers, because the count of Step 5 asks for two:

$$\frac{3x^2 + 2x - 1}{(x - 1)(x^2 + 1)} = \frac{A}{x - 1} + \frac{Bx + C}{x^2 + 1}$$

The cover-up rule gives A at once: $$A = \frac{3 + 2 - 1}{1 + 1} = 2$$. Multiply the equation by the whole bottom:

$$3x^2 + 2x - 1 = 2\,(x^2 + 1) + (Bx + C)(x - 1)$$

Put in $$x = 0$$: $$-1 = 2 - C$$, so $$C = 3$$. Compare the coefficients of $$x^2$$: $$3 = 2 + B$$, so $$B = 1$$.

$$\frac{3x^2 + 2x - 1}{(x - 1)(x^2 + 1)} = \frac{2}{x - 1} + \frac{x + 3}{x^2 + 1}$$

Check with $$x = 2$$: the left side is $$\frac{12 + 4 - 1}{1 \cdot 5} = 3$$, and the right side is $$2 + \frac{5}{5} = 3$$.

Before you give a quadratic factor a piece of this kind, make sure that it has no zeros. The discriminant of lesson 1.8 decides. A factor like $$x^2 - 5x + 6$$ has zeros and must be split into $$(x - 2)(x - 3)$$ first. Stage 7 brings a new kind of number that gives $$x^2 + 1$$ two zeros as well, and then even this piece splits in two. Until then it stays whole.

### Step 7: The whole method and three checks

{% include figure.html name="pf-method" caption="Partial fractions in five moves. The first move is the one that gets forgotten." %}

The form in the third move depends on the factors of the bottom:

| Factor of the bottom | Its pieces |
| --- | --- |
| $$x - a$$, once | $$\dfrac{A}{x - a}$$ |
| $$x - a$$, m times | $$\dfrac{A_1}{x - a} + \dfrac{A_2}{(x - a)^2} + \dots + \dfrac{A_m}{(x - a)^m}$$ |
| $$x^2 + px + q$$ without zeros, once | $$\dfrac{Bx + C}{x^2 + px + q}$$ |
| $$x^2 + px + q$$ without zeros, m times | a piece with a top of degree 1 over each power from 1 to m |

Three checks cost little.

- **Count.** The form must hold as many unknown numbers as the degree of the bottom.
- **A fresh value.** Put a value of x that you did not use into both sides. This catches nearly every slip. Do not take 0 as the only test when the polynomial part has no constant term, because then 0 cannot see it.
- **Far out.** For large x, a piece $$\frac{A}{x - a}$$ looks like $$\frac{A}{x}$$, and the pieces over higher powers are far smaller. So when all factors are of the first degree, x times the fraction comes close to the sum of the numbers over the first powers. If the top is one degree lower than the bottom, that sum is the ratio of the leading coefficients. If the top is lower still, the sum is 0. For $$\frac{5x - 4}{x^2 - x - 2}$$: $$2 + 3 = 5$$. For the fraction with three factors in Step 2: $$1 - 1 + 4 = 4$$.

### Step 8: What the pieces are good for

**Sums collapse.** Add up

$$\frac{1}{1 \cdot 4} + \frac{1}{4 \cdot 7} + \frac{1}{7 \cdot 10} + \dots + \frac{1}{(3n - 2)(3n + 1)}$$

The variable is now called k, and the term is $$\frac{1}{(3k - 2)(3k + 1)}$$. Its pieces are $$\frac{A}{3k - 2} + \frac{B}{3k + 1}$$, so $$1 = A\,(3k + 1) + B\,(3k - 2)$$. The zero of the first factor is $$k = \frac{2}{3}$$, and it gives $$1 = 3A$$. The zero of the second is $$k = -\frac{1}{3}$$, and it gives $$1 = -3B$$.

$$\frac{1}{(3k - 2)(3k + 1)} = \frac{1}{3}\left(\frac{1}{3k - 2} - \frac{1}{3k + 1}\right)$$

The piece that is subtracted in one term is the piece that is added in the next: $$\frac{1}{4}$$, then $$\frac{1}{7}$$, then $$\frac{1}{10}$$. Only the first and the last piece are left:

$$\begin{aligned} \sum_{k=1}^{n} \frac{1}{(3k - 2)(3k + 1)} &= \frac{1}{3}\left(1 - \frac{1}{3n + 1}\right) \\[4pt] &= \frac{n}{3n + 1} \end{aligned}$$

For $$n = 3$$ that is $$\frac{3}{10}$$, and indeed $$\frac{1}{4} + \frac{1}{28} + \frac{1}{70} = 0.3$$. As n grows, the sum comes as close to $$\frac{1}{3}$$ as you like.

Not every split collapses so neatly. In lesson 5.3, the pieces of $$\frac{1}{k(k+2)}$$ were two steps apart, and two pieces were left at each end. Sometimes nothing cancels, and the pieces add up to the harmonic numbers of lesson 5.3 instead. That is still a gain, because a sum without a name has become a sum with one. Problem 8 is of that kind.

**Series can be written down.** Lesson 5.4 summed the geometric series: $$\frac{1}{1 - r} = 1 + r + r^2 + \dots$$ for every r between −1 and 1. Read it from left to right, with $$r = px$$:

$$\frac{A}{1 - px} = A + A\,p\,x + A\,p^2 x^2 + A\,p^3 x^3 + \dots$$

This holds as long as $$px$$ lies between −1 and 1, so for every x that is close enough to 0. More is not needed here, because the goal is the numbers in front of the powers and not the value of the sum. The number in front of $$x^n$$ is $$A\,p^n$$. So a fraction that has been split into pieces of this kind can be written as a series, and the number in front of every power is known. Take

$$\frac{1}{(1 - x)(1 - 2x)} = \frac{A}{1 - 2x} + \frac{B}{1 - x}$$

The factors are written as $$1 - px$$ here, which suits the series. The cover-up rule does not mind. The zero of $$1 - 2x$$ is $$\frac{1}{2}$$, so $$A = \frac{1}{1 - 1/2} = 2$$. The zero of $$1 - x$$ is 1, so $$B = \frac{1}{1 - 2} = -1$$. The number in front of $$x^n$$ is therefore

$$\begin{aligned} &2 \cdot 2^n - 1 = 2^{n+1} - 1 \\[4pt] &\text{that is}\quad 1,\ 3,\ 7,\ 15,\ 31,\ \dots \end{aligned}$$

Check the third one by multiplying the two series $$(1 + x + x^2 + \dots)(1 + 2x + 4x^2 + \dots)$$: the terms with $$x^2$$ are $$4x^2 + 2x^2 + x^2 = 7x^2$$. The paper at the end of this lesson is built on this idea.

**Each form has its job.** One function now has up to three forms. The form with one fraction shows the zeros, because they are the zeros of the top. The divided form shows the behaviour far out. The pieces show the poles and their strengths, and they are the form for adding up and, in Stage 10, for integrating. Example 3 shows a job for which the pieces are the wrong form.

## Why it works

**Why the pieces exist.** Take a proper fraction $$\frac{p(x)}{q(x)}$$, and let a be a zero of the bottom that occurs once. So $$q(x) = (x - a)\,r(x)$$ with $$r(a) \ne 0$$. Let A be the number that the cover-up rule gives, $$A = \frac{p(a)}{r(a)}$$. Now take the piece away and see what is left:

$$\frac{p(x)}{(x - a)\,r(x)} - \frac{A}{x - a} = \frac{p(x) - A\,r(x)}{(x - a)\,r(x)}$$

The new top $$p(x) - A\,r(x)$$ has the value $$p(a) - A\,r(a) = 0$$ at a. By the factor theorem of lesson 5.9 it contains the factor $$x - a$$, and this factor cancels against the one in the bottom. What is left is a proper fraction with the bottom $$r(x)$$. It has one pole fewer and a bottom of lower degree. Do the same with the next zero, and the next. After as many rounds as there are zeros, nothing is left. That is a proof by induction on the degree of the bottom, in the sense of lesson 5.5. For repeated factors and quadratic factors the idea is the same, with more to write. ∎

**Why there is only one answer.** Suppose a fraction had two different sets of pieces. Their difference would be a sum of pieces that is 0 for every x. But near a pole one of these pieces runs away while the others stay calm. That cannot add up to 0, unless the number over that piece is 0. At a double pole two pieces run away, but the one with the square is far larger close to the pole (Step 5). So its number must be 0 first, and then the same argument reaches the other one. So the numbers at all poles agree.

**Why the answer to the opening problem is exact.** On a step from a to b, two quantities lie between the same two bounds: the true work, by lesson 5.10, and the value $$gR^2\left(\frac{1}{a} - \frac{1}{b}\right)$$ that was used in its place. Added over all steps, the true work and the collapsed sum both lie between the lower and the upper staircase. How far apart are the staircases? With steps of the width d, their difference is

$$\sum gR^2\,d \left(\frac{1}{a^2} - \frac{1}{b^2}\right) = d \cdot \left(\frac{gR^2}{R^2} - \frac{gR^2}{(R + h)^2}\right)$$

because this sum collapses as well. In words: the gap is the width of a step times the loss of weight over the whole climb, $$9.810 - 8.685 = 1.125$$ N. For steps of 100 km that is 112.5 kJ, for steps of 1 km it is 1.125 kJ, and it can be made as small as you like. The true work and the collapsed sum always lie in the same stretch, and the stretch shrinks to nothing. The collapsed sum does not depend on the steps. So the two are the same number. Stage 10 makes a general tool of this argument and calls it the integral.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** If the form has slipped your mind, count: it needs as many unknown numbers as the degree of the bottom, and every power of every factor gets a piece. If the cover-up rule has slipped your mind, multiply the equation by the bottom and put in the zeros. That is all the rule does. If you wonder whether to divide first, think of far out: simple pieces die away, so they can only add up to a fraction that dies away. And end with a fresh value of x.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The pyramid numbers

Lesson 5.3 counted a pile of cannonballs in the shape of a pyramid with three sides. The piles with 1, 2, 3, 4 and 5 layers hold 1, 4, 10, 20 and 35 balls, and the pile with k layers holds $$\frac{k\,(k + 1)(k + 2)}{6}$$. In 1672 Christiaan Huygens tested the young Gottfried Wilhelm Leibniz with a sum of fractions of this family, and Leibniz went on to sums like this one:

$$1 + \frac{1}{4} + \frac{1}{10} + \frac{1}{20} + \frac{1}{35} + \dots$$

**Asked.** A formula for the sum of the first n terms, and the number that the sum comes close to.

**Plan.** The term is $$\frac{6}{k\,(k + 1)(k + 2)}$$. Split it into three pieces with the cover-up rule. Then write the pieces in columns, one column for each simple fraction, and add the columns.

**Work.** The form is $$\frac{A}{k} + \frac{B}{k + 1} + \frac{C}{k + 2}$$. Cover k and put in 0: $$A = \frac{6}{1 \cdot 2} = 3$$. Cover $$k + 1$$ and put in −1: $$B = \frac{6}{(-1) \cdot 1} = -6$$. Cover $$k + 2$$ and put in −2: $$C = \frac{6}{(-2)(-1)} = 3$$.

$$\frac{6}{k\,(k + 1)(k + 2)} = \frac{3}{k} - \frac{6}{k + 1} + \frac{3}{k + 2}$$

Check far out: the top is two degrees lower than the bottom, so the numbers must add up to 0, and $$3 - 6 + 3 = 0$$. Check with $$k = 1$$: $$3 - 3 + 1 = 1$$, the first term.

Now add. The term for k puts 3 into the column of $$\frac{1}{k}$$, then −6 into the next column and 3 into the one after that.

{% include figure.html name="pf-collapse" caption="The first five terms, split and written in columns. Every inner column gets 3, −6 and 3 and adds up to 0. Only the two columns at each end are left." %}

An inner column gets all three numbers, and they add up to 0. At the left end, the column of 1 holds only 3, and the column of $$\frac{1}{2}$$ holds $$-6 + 3 = -3$$. At the right end, the column of $$\frac{1}{n+1}$$ holds $$3 - 6 = -3$$, and the column of $$\frac{1}{n+2}$$ holds 3.

$$\begin{aligned} \sum_{k=1}^{n} \frac{6}{k\,(k + 1)(k + 2)} &= 3 - \frac{3}{2} - \frac{3}{n + 1} \\[4pt] &\quad {} + \frac{3}{n + 2} \\[4pt] &= \frac{3}{2} \\[4pt] &\quad {} - \frac{3}{(n + 1)(n + 2)} \end{aligned}$$

**Close.** For $$n = 1$$ the formula gives $$\frac{3}{2} - \frac{3}{6} = 1$$. For $$n = 2$$ it gives $$\frac{3}{2} - \frac{3}{12} = \frac{5}{4}$$, which is $$1 + \frac{1}{4}$$. For $$n = 5$$ it gives $$\frac{3}{2} - \frac{3}{42} = \frac{10}{7}$$, the value under the figure. ✓ The part that is subtracted shrinks towards 0 as n grows.

**Answer:** the first n terms add up to $$\frac{3}{2} - \frac{3}{(n + 1)(n + 2)}$$, and the sum comes as close to $$\frac{3}{2}$$ as you like. After 100 terms it is 1.4997.

### Example 2: All five moves

Take the function

$$f(x) = \frac{2x^3 - 3x^2 - 2x + 4}{x^3 - 2x^2 + x}$$

**Asked.** Its polynomial part and its partial fractions.

**Plan.** The five moves of Step 7, in their order.

**Work.**

<details class="check" markdown="1">
<summary>Your move: is the fraction top-heavy? If so, divide. Then open.</summary>

Top and bottom both have the degree 3, so the fraction is top-heavy. The leading terms give the quotient 2. Subtract twice the bottom from the top:

$$\begin{aligned} &2x^3 - 3x^2 - 2x + 4 - 2\,(x^3 - 2x^2 + x) \\[4pt] &\quad = x^2 - 4x + 4 \end{aligned}$$

So $$f(x) = 2 + \dfrac{x^2 - 4x + 4}{x^3 - 2x^2 + x}$$.

</details>

<details class="check" markdown="1">
<summary>Your move: factor the bottom and write the form. Then open.</summary>

$$x^3 - 2x^2 + x = x\,(x^2 - 2x + 1) = x\,(x - 1)^2$$. The factor x occurs once and the factor $$x - 1$$ twice:

$$\frac{x^2 - 4x + 4}{x\,(x - 1)^2} = \frac{A}{x} + \frac{B}{x - 1} + \frac{C}{(x - 1)^2}$$

Three unknown numbers for a bottom of degree 3. The count is right.

</details>

<details class="check" markdown="1">
<summary>Your move: find the three numbers. Then open.</summary>

Cover x and put in 0: $$A = \frac{4}{(-1)^2} = 4$$. Cover $$(x - 1)^2$$ and put in 1: $$C = \frac{1 - 4 + 4}{1} = 1$$. The number B stands over a lower power, and the cover-up rule cannot reach it. Put a third value into the equation, $$x = 2$$:

$$\frac{4 - 8 + 4}{2 \cdot 1} = \frac{4}{2} + \frac{B}{1} + \frac{1}{1} \qquad\text{so}\qquad 0 = 3 + B$$

and $$B = -3$$.

</details>

<details class="check" markdown="1">
<summary>Your move: check with a value that was not used. Then open.</summary>

Take $$x = -1$$. The function: $$f(-1) = \frac{-2 - 3 + 2 + 4}{-1 - 2 - 1} = -\frac{1}{4}$$. The parts: $$2 + \frac{4}{-1} - \frac{3}{-2} + \frac{1}{4} = 2 - 4 + 1.5 + 0.25 = -0.25$$. They agree.

</details>

**Close.** Check far out as well: the proper part has a top one degree lower than its bottom, with the leading coefficients 1 and 1. The numbers over the first powers are $$4 - 3 = 1$$. ✓

**Answer:** $$f(x) = 2 + \dfrac{4}{x} - \dfrac{3}{x - 1} + \dfrac{1}{(x - 1)^2}$$. Far out the function comes close to 2. It has a single pole at 0 and a double pole at 1.

### Example 3: A formula that loses its digits

Off the happy path. An engineer needs the energy to lift 1 kg by 10 m. She remembers the result of the opening problem in the form with the two pieces,

$$W = gR^2 \left(\frac{1}{R} - \frac{1}{R + h}\right)$$

and uses it with $$R = 6{,}371{,}000$$ m and $$gR^2 = 3.98184 \cdot 10^{14}$$ on a calculator that keeps 8 digits.

Here is the plan. Work it before you open the solution.

**Asked.** The energy for $$h = 10$$ m in joules, and whether the result can be trusted.

**Plan.** Work out the two pieces to 8 digits and subtract. Then compare with a rough value, and with the same formula written as one fraction, $$W = \frac{g\,R\,h}{R + h}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** To 8 digits,

$$\begin{aligned} &\frac{1}{6{,}371{,}000} = 1.5696123 \cdot 10^{-7} \\[4pt] &\frac{1}{6{,}371{,}010} = 1.5696098 \cdot 10^{-7} \end{aligned}$$

The difference is $$0.0000025 \cdot 10^{-7} = 2.5 \cdot 10^{-13}$$. Times $$3.98184 \cdot 10^{14}$$, that is 99.5 J.

**The wrong turn.** "The lift takes 99.5 J." A rough value says otherwise. With the weight on the ground, the lift takes $$9.81 \cdot 10 = 98.1$$ J, and the true value must be a little less than that, because the weight falls on the way up. A result above 98.1 J cannot be right.

*How to notice:* look at the two numbers that were subtracted. They are nearly equal. The first five digits, 1.5696, are the same in both and cancel. Of the last three, 123 minus 098 leaves 25. So of 8 digits only 2 are left. Each number was rounded in its last place, so the difference can be off by 1 in its last place: 25 give or take 1, which is 4%. This is the cancellation of lesson 5.10. The formula is right, and the arithmetic has thrown its digits away.

Now the form with one fraction:

$$\begin{aligned} W &= \frac{g\,R\,h}{R + h} = 98.1 \cdot \frac{6{,}371{,}000}{6{,}371{,}010} \\[4pt] &= 98.1 \cdot 0.9999984 = 98.0998 \ \text{J} \end{aligned}$$

Nothing is subtracted here, and no digit is lost.

**Check.** The true value lies between the two bounds of the opening problem. The upper bound is the weight on the ground times 10 m, 98.1 J. The lower bound uses the weight at the top, $$98.1 \cdot 0.9999984^2 = 98.0997$$ J. The value 98.0998 lies between them. ✓

**Answer:** 98.0998 J, which is 98.1 J for every practical purpose. The form with the two pieces gave 99.5 J on the same calculator.

The two forms say the same thing, and they are not equally good for every job. The pieces are the form for adding up the steps: without them there is no formula at all. The single fraction is the form for putting in numbers when the pieces are nearly equal.

</details>

## What people get wrong

- **Skipping the division.** A top-heavy fraction is split as if it were proper. The strengths come out right and the polynomial part is missing. *How to notice:* compare the degrees before anything else, and test the result with a fresh value of x that is not 0.
- **One piece for a squared factor.** $$\frac{x + 3}{(x - 1)^2}$$ is set equal to $$\frac{A}{(x - 1)^2}$$ alone. *How to notice:* count. A bottom of degree 2 needs two unknown numbers.
- **A plain number over a quadratic factor.** The piece over $$x^2 + 1$$ needs the top $$Bx + C$$. *How to notice:* count again, and the missing unknown shows.
- **Giving a quadratic factor a piece although it has zeros.** $$x^2 - 5x + 6$$ must be split into $$(x - 2)(x - 3)$$ first. *How to notice:* work out the discriminant before you write the form.
- **Using the cover-up rule on a lower power.** For $$(x - 1)^2$$ the rule gives the number over the square only. *How to notice:* if covering leaves a factor in the bottom that is 0 at the value you put in, the rule does not apply there.
- **Forgetting a factor in front of x.** For the factor $$3k - 2$$ the zero is $$\frac{2}{3}$$, and the piece is $$\frac{A}{3k - 2}$$, not $$\frac{A}{k - 2/3}$$. The two differ by a factor 3 in A. *How to notice:* a fresh value settles it.
- **Letting everything cancel.** In a sum of split terms, "all but the first and the last" is right only when the pieces are one step apart. *How to notice:* write out the first three and the last three terms, or use columns as in Example 1.
- **Trusting the pieces for arithmetic.** A difference of two nearly equal pieces loses digits. *How to notice:* compare the size of the result with the size of the pieces. If the result is thousands of times smaller, put the numbers into the single fraction.

## Your turn

Thirteen problems. Each solution is folded. Work the problem first, then open it.

### Warm-up

**1.** Split into partial fractions. Check each result with a value of x that you did not use.

- (a) $$\dfrac{7x - 1}{(x - 1)(x + 2)}$$
- (b) $$\dfrac{1}{x^2 - 9}$$
- (c) $$\dfrac{x + 5}{x^2 + x}$$
- (d) $$\dfrac{x^2 + 2}{x\,(x - 1)(x + 1)}$$

<details class="check" markdown="1">
<summary>Solution</summary>

All four are proper, and all factors occur once. The cover-up rule does the work.

(a) Cover $$x - 1$$ and put in 1: $$\frac{7 - 1}{1 + 2} = 2$$. Cover $$x + 2$$ and put in −2: $$\frac{-14 - 1}{-2 - 1} = 5$$.

(b) The bottom is $$(x - 3)(x + 3)$$. At 3: $$\frac{1}{3 + 3} = \frac{1}{6}$$. At −3: $$\frac{1}{-3 - 3} = -\frac{1}{6}$$.

(c) The bottom is $$x\,(x + 1)$$. At 0: $$\frac{5}{1} = 5$$. At −1: $$\frac{4}{-1} = -4$$.

(d) At 0: $$\frac{2}{(-1) \cdot 1} = -2$$. At 1: $$\frac{3}{1 \cdot 2} = \frac{3}{2}$$. At −1: $$\frac{3}{(-1)(-2)} = \frac{3}{2}$$.

**Check.** (a) At $$x = 0$$: the fraction is $$\frac{-1}{-2} = 0.5$$, and the pieces are $$-2 + 2.5 = 0.5$$. (b) At $$x = 0$$: $$-\frac{1}{9}$$, and $$-\frac{1}{18} - \frac{1}{18} = -\frac{1}{9}$$. (c) At $$x = 1$$: $$\frac{6}{2} = 3$$, and $$5 - 2 = 3$$. (d) At $$x = 2$$: $$\frac{6}{2 \cdot 1 \cdot 3} = 1$$, and $$-1 + \frac{3}{2} + \frac{1}{2} = 1$$. ✓ Far out, (a): $$2 + 5 = 7$$. (d): $$-2 + \frac{3}{2} + \frac{3}{2} = 1$$. ✓

**Answer:** (a) $$\dfrac{2}{x - 1} + \dfrac{5}{x + 2}$$. (b) $$\dfrac{1/6}{x - 3} - \dfrac{1/6}{x + 3}$$. (c) $$\dfrac{5}{x} - \dfrac{4}{x + 1}$$. (d) $$-\dfrac{2}{x} + \dfrac{3/2}{x - 1} + \dfrac{3/2}{x + 1}$$.

</details>

**2.** These fractions are top-heavy. Find the polynomial part and the partial fractions, and say what each function does far out.

- (a) $$\dfrac{2x + 1}{x - 3}$$
- (b) $$\dfrac{x^2 + 1}{x^2 - 1}$$
- (c) $$\dfrac{x^3}{x^2 - 4}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2x + 1 = 2\,(x - 3) + 7$$. So the function is $$2 + \frac{7}{x - 3}$$. Far out it comes close to 2.

(b) $$x^2 + 1 = 1 \cdot (x^2 - 1) + 2$$. The rest is $$\frac{2}{(x - 1)(x + 1)}$$, with $$\frac{2}{1 + 1} = 1$$ at 1 and $$\frac{2}{-1 - 1} = -1$$ at −1. The function is $$1 + \frac{1}{x - 1} - \frac{1}{x + 1}$$. Far out it comes close to 1.

(c) $$x^3 = x \cdot (x^2 - 4) + 4x$$. The rest is $$\frac{4x}{(x - 2)(x + 2)}$$, with $$\frac{8}{4} = 2$$ at 2 and $$\frac{-8}{-4} = 2$$ at −2. The function is $$x + \frac{2}{x - 2} + \frac{2}{x + 2}$$. Far out it follows the line $$y = x$$.

**Check.** (b) At $$x = 2$$: $$\frac{5}{3}$$, and $$1 + 1 - \frac{1}{3} = \frac{5}{3}$$. (c) At $$x = 3$$: $$\frac{27}{5} = 5.4$$, and $$3 + 2 + 0.4 = 5.4$$. ✓

**Answer:** (a) $$2 + \dfrac{7}{x - 3}$$. (b) $$1 + \dfrac{1}{x - 1} - \dfrac{1}{x + 1}$$. (c) $$x + \dfrac{2}{x - 2} + \dfrac{2}{x + 2}$$.

</details>

**3.** Repeated factors and quadratic factors.

- (a) Split $$\dfrac{3x - 1}{(x - 2)^2}$$.
- (b) Split $$\dfrac{1}{x^2\,(x + 1)}$$.
- (c) Split $$\dfrac{x^2 + 3}{x\,(x^2 + 1)}$$.
- (d) Write the form, without finding the numbers, for a proper fraction with the bottom $$(x - 1)^3 (x + 2)(x^2 + 4)^2$$. Count the unknown numbers.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write the top in powers of $$x - 2$$: $$3x - 1 = 3\,(x - 2) + 5$$. So the pieces are $$\frac{3}{x - 2} + \frac{5}{(x - 2)^2}$$.

(b) The form is $$\frac{A}{x} + \frac{B}{x^2} + \frac{C}{x + 1}$$. Cover $$x^2$$ and put in 0: $$B = \frac{1}{1} = 1$$. Cover $$x + 1$$ and put in −1: $$C = \frac{1}{(-1)^2} = 1$$. For A put in $$x = 1$$: $$\frac{1}{2} = A + 1 + \frac{1}{2}$$, so $$A = -1$$.

(c) $$x^2 + 1$$ has no zeros. The form is $$\frac{A}{x} + \frac{Bx + C}{x^2 + 1}$$. Cover x and put in 0: $$A = 3$$. Multiply out: $$x^2 + 3 = 3\,(x^2 + 1) + (Bx + C)\,x$$, so $$-2x^2 = Bx^2 + Cx$$. That gives $$B = -2$$ and $$C = 0$$.

(d) $$\dfrac{A_1}{x - 1} + \dfrac{A_2}{(x - 1)^2} + \dfrac{A_3}{(x - 1)^3} + \dfrac{D}{x + 2} + \dfrac{B_1 x + C_1}{x^2 + 4} + \dfrac{B_2 x + C_2}{(x^2 + 4)^2}$$. That is $$3 + 1 + 2 + 2 = 8$$ unknown numbers. The bottom has the degree $$3 + 1 + 4 = 8$$. The count is right.

**Check.** (a) At $$x = 3$$: $$\frac{8}{1} = 8$$, and $$3 + 5 = 8$$. (b) At $$x = 2$$: $$\frac{1}{12}$$, and $$-\frac{1}{2} + \frac{1}{4} + \frac{1}{3} = \frac{1}{12}$$. (c) At $$x = 1$$: $$\frac{4}{2} = 2$$, and $$3 - 1 = 2$$. ✓

**Answer:** (a) $$\dfrac{3}{x - 2} + \dfrac{5}{(x - 2)^2}$$. (b) $$-\dfrac{1}{x} + \dfrac{1}{x^2} + \dfrac{1}{x + 1}$$. (c) $$\dfrac{3}{x} - \dfrac{2x}{x^2 + 1}$$. (d) Six pieces with 8 unknown numbers.

</details>

**4.** Find a formula for each sum, and the number that the sum comes close to as n grows.

- (a) $$\displaystyle\sum_{k=1}^{n} \frac{1}{(2k - 1)(2k + 1)}$$
- (b) $$\displaystyle\sum_{k=1}^{n} \frac{1}{k\,(k + 3)}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The zeros are $$\frac{1}{2}$$ and $$-\frac{1}{2}$$. From $$1 = A\,(2k + 1) + B\,(2k - 1)$$: $$k = \frac{1}{2}$$ gives $$A = \frac{1}{2}$$, and $$k = -\frac{1}{2}$$ gives $$B = -\frac{1}{2}$$. The term is $$\frac{1}{2}\left(\frac{1}{2k - 1} - \frac{1}{2k + 1}\right)$$. The pieces are one step apart, so one is left at each end:

$$\frac{1}{2}\left(1 - \frac{1}{2n + 1}\right) = \frac{n}{2n + 1}$$

(b) At 0: $$\frac{1}{3}$$. At −3: $$-\frac{1}{3}$$. The term is $$\frac{1}{3}\left(\frac{1}{k} - \frac{1}{k + 3}\right)$$. The pieces are three steps apart, so three are left at each end:

$$\frac{1}{3}\left(1 + \frac{1}{2} + \frac{1}{3} - \frac{1}{n + 1} - \frac{1}{n + 2} - \frac{1}{n + 3}\right)$$

As n grows, the three pieces at the far end shrink to 0, and the sum comes close to $$\frac{1}{3} \cdot \frac{11}{6} = \frac{11}{18}$$.

**Check.** (a) For $$n = 3$$: $$\frac{1}{3} + \frac{1}{15} + \frac{1}{35} = \frac{45}{105} = \frac{3}{7}$$, and the formula gives $$\frac{3}{7}$$. (b) For $$n = 3$$: $$\frac{1}{4} + \frac{1}{10} + \frac{1}{18} = \frac{73}{180}$$, and the formula gives $$\frac{1}{3}\left(\frac{11}{6} - \frac{1}{4} - \frac{1}{5} - \frac{1}{6}\right) = \frac{73}{180}$$. ✓

**Answer:** (a) $$\dfrac{n}{2n + 1}$$, which comes close to $$\dfrac{1}{2}$$. (b) The formula above, which comes close to $$\dfrac{11}{18}$$.

</details>

**5.** Find the mistake. A student splits $$f(x) = \dfrac{x^2 + 3x + 1}{x^2 - 1}$$ and writes:

> The bottom is $$(x - 1)(x + 1)$$. Cover-up at 1: $$\frac{1 + 3 + 1}{2} = \frac{5}{2}$$. Cover-up at −1: $$\frac{1 - 3 + 1}{-2} = \frac{1}{2}$$. So $$f(x) = \frac{5/2}{x - 1} + \frac{1/2}{x + 1}$$.

Say what is wrong, how a check would have shown it, and give the right result.

<details class="check" markdown="1">
<summary>Solution</summary>

A check with $$x = 0$$ shows it: $$f(0) = \frac{1}{-1} = -1$$, and the pieces give $$-\frac{5}{2} + \frac{1}{2} = -2$$.

The fraction is top-heavy. Top and bottom both have the degree 2, and a sum of simple pieces dies away far out, while f comes close to 1. Divide first: $$x^2 + 3x + 1 = 1 \cdot (x^2 - 1) + (3x + 2)$$. The rest $$\frac{3x + 2}{x^2 - 1}$$ has the strengths $$\frac{5}{2}$$ and $$\frac{1}{2}$$, the numbers that the student found. So the two cover-ups were right, and only the polynomial part 1 was missing.

**Check.** At $$x = 0$$: $$1 - \frac{5}{2} + \frac{1}{2} = -1$$. At $$x = 2$$: $$f(2) = \frac{11}{3}$$, and $$1 + \frac{5}{2} + \frac{1}{6} = \frac{11}{3}$$. ✓

**Answer:** the division was skipped. $$f(x) = 1 + \dfrac{5/2}{x - 1} + \dfrac{1/2}{x + 1}$$.

</details>

### In the wild

**6.** A voltmeter is connected across a resistor of $$R = 100$$ kΩ. The meter itself has the resistance M, and resistor and meter together act like one resistor of

$$\frac{R\,M}{R + M}$$

- (a) Read this as a function of M and divide. Write it as R minus a shortfall.
- (b) Find the shortfall in percent of R for meters with 1 MΩ and with 10 MΩ. One megaohm is 1,000 kΩ.
- (c) How large must M be for a shortfall of less than 0.1%?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Top and bottom both have the degree 1 in M, so the fraction is top-heavy. $$R\,M = R\,(M + R) - R^2$$, so

$$\frac{R\,M}{R + M} = R - \frac{R^2}{M + R}$$

The pair always has less resistance than R alone. The shortfall is $$\frac{R^2}{M + R}$$, and as a fraction of R it is $$\frac{R}{M + R}$$.

(b) In kΩ: for $$M = 1000$$ the shortfall is $$\frac{100}{1100} = 9.1\%$$. For $$M = 10{,}000$$ it is $$\frac{100}{10{,}100} = 0.99\%$$.

(c) $$\frac{R}{M + R} < 0.001$$ means $$M + R > 1000\,R$$, so $$M > 999\,R = 99{,}900$$ kΩ. The meter needs about 100 MΩ.

**Check.** For $$M = 1000$$ the pair has $$\frac{100 \cdot 1000}{1100} = 90.9$$ kΩ, which is 9.1 below 100. ✓ As M grows, the shortfall dies away and the pair comes close to R, as it should: a meter that lets no current through changes nothing.

**Answer:** (a) $$R - \dfrac{R^2}{M + R}$$. (b) 9.1% and 0.99%. (c) More than 99.9 MΩ, a thousand times R.

</details>

**7.** The opening problem found the energy to lift 1 kg to the height h: $$W = \dfrac{g\,R\,h}{R + h}$$, with $$g = 9.81$$ N and $$R = 6371$$ km. With h in kilometres, W comes out in kilojoules.

- (a) Find W for the height of the satellites that stay over one place on the equator, 35,786 km.
- (b) Divide, with h as the variable. What does W come close to as h grows without bound? Say what that number means.
- (c) The school formula is $$g \cdot h$$. Up to which height is it too large by less than 1% of itself?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$W = \frac{9.81 \cdot 6371 \cdot 35{,}786}{42{,}157} = 53{,}054$$ kJ, about 53.1 megajoules.

(b) $$g\,R\,h = g\,R\,(h + R) - g\,R^2$$, so

$$W = g\,R - \frac{g\,R^2}{h + R}$$

As h grows, the fraction dies away, and W comes close to $$g\,R = 9.81 \cdot 6371 = 62{,}500$$ kJ. That is the energy to carry 1 kg away from the Earth for good: 62.5 megajoules. It is finite, although the way is endless. It equals the energy that the school formula gives for a lift of one Earth radius.

(c) The school value $$g\,h$$ is too large by $$g\,h - W = g\,h\left(1 - \frac{R}{R + h}\right) = g\,h \cdot \frac{h}{R + h}$$. As a fraction of $$g\,h$$ that is $$\frac{h}{R + h}$$. It is below 0.01 when $$h < 0.01\,(R + h)$$, so $$0.99\,h < 0.01\,R$$ and $$h < \frac{R}{99} = 64.4$$ km.

**Check.** (a) is below the limit of (b), and it is 85% of it. ✓ For (c), at $$h = 64.4$$: $$\frac{64.4}{6435.4} = 0.0100$$. ✓ For the 400 km of the opening the school value is too large by $$\frac{400}{6771} = 5.9\%$$, and $$3924 \cdot (1 - 0.059) = 3692$$. ✓

**Answer:** (a) 53.1 MJ. (b) 62.5 MJ, the energy to leave the Earth for good. (c) Up to about 64 km.

</details>

**8.** The sorting method quicksort picks one item of a list, compares every other item with it, and then sorts the smaller items and the larger items in the same way. For n items in random order, the average number of comparisons $$C_n$$ satisfies

$$\frac{C_n}{n + 1} = \sum_{k=1}^{n} \frac{2\,(k - 1)}{k\,(k + 1)}$$

Take that as given. It comes from a recurrence of the kind of lesson 5.6.

- (a) Split the term into partial fractions.
- (b) Write the sum with the harmonic number $$H_n = 1 + \frac{1}{2} + \dots + \frac{1}{n}$$ of lesson 5.3, and find a formula for $$C_n$$.
- (c) Check the formula for $$n = 1$$, 2 and 3. Three items need $$\frac{8}{3}$$ comparisons on average.
- (d) Find $$C_{1000}$$ with $$H_{1000} = 7.4855$$. Compare with a method that compares every item with every other.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Cover k and put in 0: $$\frac{2 \cdot (-1)}{1} = -2$$. Cover $$k + 1$$ and put in −1: $$\frac{2 \cdot (-2)}{-1} = 4$$.

$$\frac{2\,(k - 1)}{k\,(k + 1)} = \frac{4}{k + 1} - \frac{2}{k}$$

(b) Nothing cancels here, because the two numbers are not opposite. Add each kind by itself. The pieces $$\frac{2}{k}$$ add up to $$2H_n$$. The pieces $$\frac{4}{k + 1}$$ run from $$\frac{4}{2}$$ to $$\frac{4}{n + 1}$$. That is 4 times the harmonic number, without its first term and with one term more: $$4\left(H_n - 1 + \frac{1}{n + 1}\right)$$. Together:

$$\begin{aligned} \frac{C_n}{n + 1} &= 4H_n - 4 + \frac{4}{n + 1} - 2H_n \\[4pt] &= 2H_n - 4 + \frac{4}{n + 1} \end{aligned}$$

Multiply by $$n + 1$$: $$C_n = 2\,(n + 1)\,H_n - 4\,(n + 1) + 4 = 2\,(n + 1)\,H_n - 4n$$.

(c) $$n = 1$$: $$2 \cdot 2 \cdot 1 - 4 = 0$$. One item needs no comparison. $$n = 2$$: $$2 \cdot 3 \cdot \frac{3}{2} - 8 = 1$$. $$n = 3$$: $$2 \cdot 4 \cdot \frac{11}{6} - 12 = \frac{8}{3}$$.

(d) $$C_{1000} = 2 \cdot 1001 \cdot 7.4855 - 4000 = 10{,}986$$. Comparing every item with every other takes $$\frac{1000 \cdot 999}{2} = 499{,}500$$ comparisons. Quicksort needs about 2.2% of that.

**Check.** The far-out check on (a): the top is one degree lower than the bottom, and $$4 - 2 = 2$$, the leading coefficient of the top. ✓ The first terms of the sum: for $$k = 2$$ the term is $$\frac{2}{6} = \frac{1}{3}$$, and $$\frac{4}{3} - 1 = \frac{1}{3}$$. ✓

**Answer:** (a) $$\dfrac{4}{k + 1} - \dfrac{2}{k}$$. (b) $$C_n = 2\,(n + 1)\,H_n - 4n$$. (c) 0, 1 and $$\frac{8}{3}$$. (d) About 10,986 comparisons, against 499,500.

</details>

**9.** A function is known to be a fraction of two polynomials. It has exactly two poles, both single: one at 1 with the strength −1 and one at −2 with the strength −4.

- (a) Far out the function comes close to 1. Write it in parts and as one fraction, and find its zeros.
- (b) A colleague knows the poles and the strengths, and nothing about the behaviour far out. Can she find the function?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The parts are the polynomial part 1 and one piece for each pole:

$$f(x) = 1 - \frac{1}{x - 1} - \frac{4}{x + 2}$$

As one fraction, the bottom is $$(x - 1)(x + 2) = x^2 + x - 2$$ and the top is

$$(x^2 + x - 2) - (x + 2) - 4\,(x - 1) = x^2 - 4x$$

So $$f(x) = \frac{x^2 - 4x}{x^2 + x - 2}$$. The zeros are the zeros of the top, 0 and 4.

(b) No. The poles and their strengths fix the pieces, and any polynomial may stand in front of them. With the polynomial part 0 the function would be $$-\frac{1}{x - 1} - \frac{4}{x + 2} = \frac{-5x + 2}{x^2 + x - 2}$$, with one zero at 0.4. With the polynomial part x it would be another function again. All of them have the same poles with the same strengths.

**Check.** $$f(0) = 1 + 1 - 2 = 0$$ and $$f(4) = 1 - \frac{1}{3} - \frac{4}{6} = 0$$. ✓ Cover-up on the single fraction at 1: $$\frac{1 - 4}{1 + 2} = -1$$. At −2: $$\frac{4 + 8}{-2 - 1} = -4$$. ✓

**Answer:** (a) $$f(x) = 1 - \dfrac{1}{x - 1} - \dfrac{4}{x + 2} = \dfrac{x^2 - 4x}{x^2 + x - 2}$$, with the zeros 0 and 4. (b) It cannot be decided. The polynomial part is free.

</details>

**10.** One function, three forms:

$$\begin{aligned} g(x) &= \frac{x^2 + 4x}{x^2 - 4} \\[4pt] &= 1 + \frac{4x + 4}{x^2 - 4} \\[4pt] &= 1 + \frac{3}{x - 2} + \frac{1}{x + 2} \end{aligned}$$

For each question, say which form answers it fastest, and answer it.

- (a) Where is $$g(x) = 0$$?
- (b) Where is $$g(x) = 1$$?
- (c) What is $$g(1{,}000{,}000)$$ to six decimal places?
- (d) What is $$g(2.001)$$, roughly?
- (e) On which side of the pole at 2 is g negative?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The single fraction. Its top is $$x\,(x + 4)$$, so g is 0 at 0 and at −4.

(b) The divided form. g is 1 where the fraction $$\frac{4x + 4}{x^2 - 4}$$ is 0, at $$x = -1$$.

(c) The divided form. For a huge x the fraction is very nearly $$\frac{4x}{x^2} = \frac{4}{x}$$, so $$g = 1.000004$$.

(d) The pieces. The first piece is $$\frac{3}{0.001} = 3000$$. The second is close to $$\frac{1}{4}$$. So $$g(2.001)$$ is about 3001.25.

(e) The pieces. Close to 2 the piece $$\frac{3}{x - 2}$$ decides the sign. It is negative for x below 2. So g is negative just to the left of the pole.

**Check.** (b) $$g(-1) = \frac{1 - 4}{1 - 4} = 1$$. (d) The calculator gives $$g(2.001) = 3001.2499$$. (e) $$g(1.9) = \frac{3.61 + 7.6}{3.61 - 4} = -28.7$$. ✓

**Answer:** (a) 0 and −4, from the single fraction. (b) −1, from the divided form. (c) 1.000004, from the divided form. (d) About 3001.25, from the pieces. (e) On the left, from the pieces.

</details>

### Stretch

**11.** Two general facts and a use.

- (a) Show that for two different numbers a and b: $$\dfrac{1}{(x - a)(x - b)} = \dfrac{1}{a - b}\left(\dfrac{1}{x - a} - \dfrac{1}{x - b}\right)$$.
- (b) A proper fraction has the bottom $$(x - a_1)(x - a_2) \cdots (x - a_n)$$ with n different zeros. Show that its strengths add up to the coefficient of $$x^{n-1}$$ in the top. What follows when the top has a degree of $$n - 2$$ or less?
- (c) Use (b) to decide, without splitting, which of these two sums stays below a fixed number as n grows. Then find what that sum comes close to.

$$\sum_{k=1}^{n} \frac{3k + 1}{k\,(k + 1)(k + 2)} \qquad\qquad \sum_{k=1}^{n} \frac{k^2 + 1}{k\,(k + 1)(k + 2)}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Cover-up at a: $$\frac{1}{a - b}$$. Cover-up at b: $$\frac{1}{b - a} = -\frac{1}{a - b}$$. Or bring the right side to one bottom: its top is $$(x - b) - (x - a) = a - b$$, which cancels against the factor in front.

(b) Multiply the form by the whole bottom. The top is then equal to a sum with one term for each zero: the strength $$A_i$$ times the product of all factors but $$x - a_i$$. Each such product has $$n - 1$$ factors and starts with $$x^{n-1}$$. So the coefficient of $$x^{n-1}$$ on the right is $$A_1 + A_2 + \dots + A_n$$, and it must equal the coefficient of $$x^{n-1}$$ in the top. If the top has a degree of $$n - 2$$ or less, that coefficient is 0, and the strengths add up to 0.

(c) In the first sum the top has the degree 1 and the bottom the degree 3. The strengths add up to 0. In the column picture of Example 1, every inner column then adds up to 0, and only the columns at the two ends are left. The sum stays bounded.

In the second sum the top has the degree 2, and the strengths add up to 1. Every inner column $$\frac{1}{m}$$ then holds the number 1. The sum grows like the harmonic numbers, without bound.

For the value of the first sum, the strengths are needed after all. At 0: $$\frac{1}{1 \cdot 2} = \frac{1}{2}$$. At −1: $$\frac{-2}{(-1) \cdot 1} = 2$$. At −2: $$\frac{-5}{(-2)(-1)} = -\frac{5}{2}$$. The column of 1 holds $$\frac{1}{2}$$. The column of $$\frac{1}{2}$$ holds $$\frac{1}{2} + 2 = \frac{5}{2}$$. The columns at the far end shrink to 0. So the sum comes close to

$$\frac{1}{2} \cdot 1 + \frac{5}{2} \cdot \frac{1}{2} = \frac{7}{4}$$

**Check.** The strengths: $$\frac{1}{2} + 2 - \frac{5}{2} = 0$$. ✓ The first two terms of the first sum are $$\frac{4}{6}$$ and $$\frac{7}{24}$$, together 0.958, and after 2,000 terms the sum is 1.7485. ✓

**Answer:** (a) and (b) shown. With a top of degree $$n - 2$$ or less the strengths add up to 0. (c) The first sum stays bounded and comes close to $$\frac{7}{4}$$. The second grows without bound.

</details>

**12.** Lesson 5.5 met the Tower of Hanoi. The least number of moves for n discs follows the rule $$h_n = 2h_{n-1} + 1$$ with $$h_0 = 0$$. Get the formula for $$h_n$$ from a series. Write

$$H(x) = h_0 + h_1 x + h_2 x^2 + h_3 x^3 + \dots$$

- (a) Multiply the rule by $$x^n$$ and add up over all n from 1 on. Show that $$H(x) = 2x\,H(x) + \dfrac{x}{1 - x}$$.
- (b) Solve for $$H(x)$$, split it into partial fractions, and read off $$h_n$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The left sides add up to $$h_1 x + h_2 x^2 + \dots$$, which is $$H(x) - h_0 = H(x)$$. On the right, the terms $$2h_{n-1}x^n$$ add up to $$2x\,(h_0 + h_1 x + h_2 x^2 + \dots) = 2x\,H(x)$$. The terms $$1 \cdot x^n$$ add up to $$x + x^2 + x^3 + \dots = \frac{x}{1 - x}$$, a geometric series.

(b) $$H(x)\,(1 - 2x) = \frac{x}{1 - x}$$, so

$$H(x) = \frac{x}{(1 - x)(1 - 2x)} = \frac{A}{1 - 2x} + \frac{B}{1 - x}$$

Cover $$1 - 2x$$ and put in its zero $$\frac{1}{2}$$: $$A = \frac{1/2}{1 - 1/2} = 1$$. Cover $$1 - x$$ and put in 1: $$B = \frac{1}{1 - 2} = -1$$. Each piece is a geometric series. The number in front of $$x^n$$ is $$2^n$$ in the first and 1 in the second:

$$h_n = 2^n - 1$$

**Check.** The rule gives 0, 1, 3, 7, 15, and the formula gives $$1 - 1$$, $$2 - 1$$, $$4 - 1$$, $$8 - 1$$, $$16 - 1$$. ✓ It is the formula that lesson 5.5 proved by induction. Induction needed the formula to be guessed first. The series finds it.

**Answer:** $$H(x) = \dfrac{1}{1 - 2x} - \dfrac{1}{1 - x}$$ and $$h_n = 2^n - 1$$.

</details>

**13.** The sum of the inverse squares, $$1 + \frac{1}{4} + \frac{1}{9} + \frac{1}{16} + \dots$$, has terms $$\frac{1}{k \cdot k}$$. The bottom has one factor twice, so the term is a simple piece already, and nothing collapses. Lesson 5.3 showed that the sum stays below 2. Pin it down with neighbours that do collapse.

- (a) Show that $$\dfrac{1}{k^2} < \dfrac{1}{k^2 - \frac{1}{4}}$$, and split the fraction on the right.
- (b) Show that all terms from $$k = N + 1$$ on add up to less than $$\dfrac{1}{N + \frac{1}{2}}$$, and to more than $$\dfrac{1}{N + 1}$$.
- (c) The first five terms add up to 1.4636. Between which numbers does the whole sum lie?
- (d) How many terms must be added exactly so that the stretch of (b) is shorter than 0.001?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$k^2 - \frac{1}{4}$$ is positive and less than $$k^2$$, so its reciprocal is larger. And $$k^2 - \frac{1}{4} = \left(k - \frac{1}{2}\right)\left(k + \frac{1}{2}\right)$$. By problem 11 (a), with a difference of 1 between the two zeros:

$$\frac{1}{k^2 - \frac{1}{4}} = \frac{1}{k - \frac{1}{2}} - \frac{1}{k + \frac{1}{2}}$$

(b) Add these pieces from $$k = N + 1$$ on. They are one step apart and collapse. The first is $$\frac{1}{N + \frac{1}{2}}$$, and the ones at the far end shrink to 0. So the terms from $$N + 1$$ on add up to less than $$\frac{1}{N + \frac{1}{2}}$$.

From below: $$\frac{1}{k^2} > \frac{1}{k\,(k + 1)} = \frac{1}{k} - \frac{1}{k + 1}$$. These collapse too, and from $$k = N + 1$$ on they add up to $$\frac{1}{N + 1}$$.

(c) With $$N = 5$$: more than $$1.4636 + \frac{1}{6} = 1.6303$$ and less than $$1.4636 + \frac{1}{5.5} = 1.6454$$. Both numbers are rounded to four places here. Whoever has to guarantee them rounds outwards: 1.6302 and 1.6455.

{% include figure.html name="pf-squeeze" caption="The stretch that must hold the sum, for 2, 5 and 10 terms added exactly. The true value lies in all of them." %}

(d) The stretch has the length

$$\frac{1}{N + \frac{1}{2}} - \frac{1}{N + 1} = \frac{\frac{1}{2}}{\left(N + \frac{1}{2}\right)(N + 1)}$$

It is below 0.001 when $$\left(N + \frac{1}{2}\right)(N + 1) > 500$$. For $$N = 21$$ the product is 473, and for $$N = 22$$ it is 517.5. So 22 terms are enough.

**Check.** The exact value is known. Euler found it in 1734: it is $$\frac{\pi^2}{6} = 1.6449$$, and it lies between 1.6303 and 1.6454. ✓ Adding terms alone is far slower. After N terms the part that is still missing is about $$\frac{1}{N}$$, so an error below 0.001 would take about a thousand terms. The bounds get there with 22.

**Answer:** (a) $$\dfrac{1}{k - \frac{1}{2}} - \dfrac{1}{k + \frac{1}{2}}$$. (c) Between 1.6303 and 1.6454. (d) 22 terms.

</details>

## In a paper

Leonhard Euler, "Introductio in analysin infinitorum", volume 1, chapter 13, "About recurring series", Lausanne, 1748. The passages are quoted from the English translation by Ian Bruce.

Divide the top of a fraction of two polynomials by its bottom, starting with the constant terms, and you get a series in rising powers that never ends. Its numbers follow a fixed rule: each one is made from the few before it. Abraham de Moivre had called such series recurring. Lesson 5.6 called the rule a recurrence. Euler's book of 1748 became one of the most widely read textbooks of mathematics, and its chapter 13 asks for the general term of a recurring series: a formula for the number in front of the nth power. Euler writes z for the variable, and zz for its square. The chapter opens:

> For this kind of series, which De Moivre was accustomed to call recurring, I refer here to all series, which arise from the expansion of each fractional function by putting in place actual division.

After splitting the fraction, he says what has been gained:

> Therefore the partial fractions, which we have shown how to discover above, will give the partial series, of which the natures may be seen easily on account of the simplicity; but all partial series taken together produce the proposed recurring series, from which its nature will be understood completely.

Then the one fact that he needs about a simple piece:

> And indeed in the first place it is apparent the fraction $$\frac{A}{1 - pz}$$ gives the series $$A + Apz + Ap^2z^2 + Ap^3z^3 + \text{etc.}$$, the general term of which is $$Ap^nz^n$$

His second example asks:

> To find the general term of the recurring series, which arises from the fraction $$\frac{1 - z}{1 - 5z + 6zz}$$

**Read it with this lesson.**

- A "fractional function" is a rational function. "Resolved into its simple fractions" means split into partial fractions, and a "partial series" is the series of one piece.
- "Actual division" is the division of lesson 5.9 with the powers in rising order. There is a way to get the same numbers with less writing: call the series $$c_0 + c_1 z + c_2 z^2 + \dots$$, multiply it by the bottom, and compare with the top power by power.
- "The fraction $$\frac{A}{1 - pz}$$ gives the series" is the geometric series of Step 8.
- The "general term" is the formula for the nth number. Lesson 5.6 found such formulas by trying $$x^n$$. Euler needs no guess.
- Today the fraction is called the generating function of the sequence, and engineers who work with sampled signals use the same thing, with $$\tfrac{1}{z}$$ in the place of z, under the name z-transform. The step from the fraction to the formula is still done by partial fractions.

<details class="check" markdown="1">
<summary>Work it: divide out Euler's fraction, split it, and find the general term. Then do the same for a bottom with a repeated factor. Then open.</summary>

**Asked.**

- (a) The first six numbers of the series of $$\frac{1 - z}{1 - 5z + 6z^2}$$, and the rule that makes each number from the ones before.
- (b) The partial fractions of this fraction.
- (c) The general term, checked against (a).
- (d) Euler's fifth example is $$\frac{1}{(1 - z)^2 (1 + z)}$$. He gives the pieces $$\frac{1/2}{(1 - z)^2} + \frac{1/4}{1 - z} + \frac{1/4}{1 + z}$$. Confirm them, and find the general term. Lesson 5.4 showed in a problem that $$\frac{1}{(1 - z)^2} = 1 + 2z + 3z^2 + \dots$$

**Plan.** For (a), multiply the unknown series by the bottom and compare with the top. For (b), factor the bottom into factors of the form $$1 - pz$$ and use the cover-up rule. For (c), each piece is a geometric series.

**Work.**

(a) $$(1 - 5z + 6z^2)(c_0 + c_1 z + c_2 z^2 + \dots) = 1 - z$$. The constant terms: $$c_0 = 1$$. The terms with z: $$c_1 - 5c_0 = -1$$, so $$c_1 = 4$$. From $$z^2$$ on the right side has nothing, so $$c_n - 5c_{n-1} + 6c_{n-2} = 0$$. That is the rule: $$c_n = 5c_{n-1} - 6c_{n-2}$$. It is read off the bottom, as Euler says. The numbers:

$$\begin{aligned} &1, \quad 4, \quad 5 \cdot 4 - 6 \cdot 1 = 14, \\[4pt] &5 \cdot 14 - 6 \cdot 4 = 46, \quad 146, \quad 454 \end{aligned}$$

(b) $$1 - 5z + 6z^2 = (1 - 2z)(1 - 3z)$$. The form is $$\frac{A}{1 - 2z} + \frac{B}{1 - 3z}$$. Cover $$1 - 2z$$ and put in its zero $$\frac{1}{2}$$: $$A = \frac{1 - 1/2}{1 - 3/2} = -1$$. Cover $$1 - 3z$$ and put in $$\frac{1}{3}$$: $$B = \frac{1 - 1/3}{1 - 2/3} = 2$$.

$$\frac{1 - z}{1 - 5z + 6z^2} = \frac{2}{1 - 3z} - \frac{1}{1 - 2z}$$

(c) The first piece gives $$2 \cdot 3^n$$ in front of $$z^n$$, the second gives $$2^n$$. The general term is

$$c_n = 2 \cdot 3^n - 2^n$$

For n from 0 to 5: $$2 - 1 = 1$$, $$6 - 2 = 4$$, $$18 - 4 = 14$$, $$54 - 8 = 46$$, $$162 - 16 = 146$$, $$486 - 32 = 454$$. They are the numbers of (a), and the result that Euler prints.

(d) Cover $$(1 - z)^2$$ and put in 1: $$\frac{1}{1 + 1} = \frac{1}{2}$$. Cover $$1 + z$$ and put in −1: $$\frac{1}{(1 + 1)^2} = \frac{1}{4}$$. For the number over $$1 - z$$ put in $$z = 0$$: $$1 = \frac{1}{2} + B + \frac{1}{4}$$, so $$B = \frac{1}{4}$$. Euler's pieces are confirmed.

The piece with the square gives $$\frac{1}{2}(n + 1)$$ in front of $$z^n$$. The piece over $$1 - z$$ gives $$\frac{1}{4}$$. The piece over $$1 + z$$ gives $$\frac{1}{4}(-1)^n$$. Together:

$$c_n = \frac{n + 1}{2} + \frac{1}{4} + \frac{(-1)^n}{4} = \frac{2n + 3 + (-1)^n}{4}$$

That gives 1, 1, 2, 2, 3, 3, 4, 4: every whole number twice. Euler remarks that the rule of this series is plain to see without any calculation. The formula is the same that he prints.

**Check.** For (c), one more number from the rule: $$5 \cdot 454 - 6 \cdot 146 = 1394$$, and from the formula: $$2 \cdot 729 - 64 = 1394$$. ✓ For (d), multiply the bottom out: $$(1 - z)^2 (1 + z) = 1 - z - z^2 + z^3$$, so the rule is $$c_n = c_{n-1} + c_{n-2} - c_{n-3}$$, and $$3 + 3 - 2 = 4$$. ✓

**Answer:** (a) 1, 4, 14, 46, 146, 454, with $$c_n = 5c_{n-1} - 6c_{n-2}$$. (b) $$\frac{2}{1 - 3z} - \frac{1}{1 - 2z}$$. (c) $$c_n = 2 \cdot 3^n - 2^n$$. (d) $$c_n = \frac{2n + 3 + (-1)^n}{4}$$.

</details>

Part (d) fills a hole that lesson 5.6 left open. Its method of trying $$x^n$$ asked for two different solutions, and it was silent about two equal ones. Here is the answer. A factor that occurs twice in the bottom puts the factor $$n + 1$$ into the formula. That is where the terms of the form "n times a power" in the solution of a recurrence come from.

## In code

Optional. Nothing later depends on it.

The program finds the strengths for a bottom with different zeros by the cover-up rule, with exact fractions. It divides a fraction out into a series, in the way of the paper. And it works out the two staircases of the opening problem together with the collapsed sum.

```python
from fractions import Fraction as F


def value(coefficients, x):
    """Value of a polynomial at x. Coefficients, highest power first."""
    result = F(0)
    for c in coefficients:
        result = result * x + c
    return result


def cover_up(top, zeros):
    """The numbers A in top / ((x - z1)(x - z2) ...) = sum of A / (x - z).

    Works when all zeros are different and the fraction is not top-heavy.
    """
    strengths = []
    for z in zeros:
        rest = F(1)
        for other in zeros:
            if other != z:
                rest *= z - other
        strengths.append(value(top, z) / rest)
    return strengths


def series(top, bottom, count):
    """First coefficients of top / bottom as a series in powers of x.

    Both lists start with the constant term.
    """
    out = []
    for n in range(count):
        c = F(top[n]) if n < len(top) else F(0)
        for j in range(1, min(n, len(bottom) - 1) + 1):
            c -= bottom[j] * out[n - j]
        out.append(c / bottom[0])
    return out


def lift(steps, height=400.0, radius=6371.0, g=9.81):
    """Lower bound, collapsed sum and upper bound for the lift, in MJ."""
    d = height / steps
    r = [radius + k * d for k in range(steps + 1)]
    weight = [g * (radius / x) ** 2 for x in r]
    lower = sum(weight[1:]) * d / 1000
    upper = sum(weight[:-1]) * d / 1000
    middle = sum(g * radius**2 * d / (a * b) for a, b in zip(r, r[1:]))
    return lower, middle / 1000, upper


def text(numbers):
    return "  ".join(str(x) for x in numbers)


if __name__ == "__main__":
    print("(5x - 4) / ((x - 2)(x + 1)):", text(cover_up([5, -4], [2, -1])))
    print("6 / (k (k + 1)(k + 2)):     ", text(cover_up([6], [0, -1, -2])))
    print("series: ", text(series([1, -1], [1, -5, 6], 8)))
    print("formula:", text(2 * 3**n - 2**n for n in range(8)))
    for steps in (4, 40, 400):
        low, mid, up = lift(steps)
        print(f"{steps:4d} steps: {low:.4f} < {mid:.4f} < {up:.4f}")
```

```text
(5x - 4) / ((x - 2)(x + 1)): 2  3
6 / (k (k + 1)(k + 2)):      3  -6  3
series:  1  4  14  46  146  454  1394  4246
formula: 1  4  14  46  146  454  1394  4246
   4 steps: 3.6364 < 3.6922 < 3.7489
  40 steps: 3.6866 < 3.6922 < 3.6978
 400 steps: 3.6916 < 3.6922 < 3.6928
```

The first two lines are the strengths of Step 2 and of Example 1. The next two are Euler's series and his general term. In the last three the staircases close in, and the collapsed sum in the middle does not move.

**Task.** The function `cover_up` says that it works only for different zeros. Call it for $$\frac{x + 3}{(x - 1)^2}$$, with the zeros 1 and 1. What does it return, and why is that wrong? Then write a function that tests a result at one value of x, so that such an error cannot pass unseen.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def agrees(top, zeros, strengths, x):
    """Compare the fraction and its pieces at one test value x."""
    bottom = F(1)
    for z in zeros:
        bottom *= x - z
    pieces = sum(a / (x - z) for a, z in zip(strengths, zeros))
    return value(top, x) / bottom == pieces


for zeros in ([2, -1], [1, 1]):
    top = [5, -4] if zeros == [2, -1] else [1, 3]
    found = cover_up(top, zeros)
    print(zeros, "gives", text(found), "| agrees at x = 3:",
          agrees(top, zeros, found, F(3)))
```

```text
[2, -1] gives 2  3 | agrees at x = 3: True
[1, 1] gives 4  4 | agrees at x = 3: False
```

For the repeated zero the function returns 4 and 4, with no warning. It skips every factor that is equal to the one it has covered, so it covers the whole square and finds the number over the highest power twice. The right pieces are $$\frac{1}{x - 1} + \frac{4}{(x - 1)^2}$$, from Step 5. The test at $$x = 3$$ catches it: the fraction is $$\frac{6}{4}$$, and the two wrong pieces add up to $$\frac{4}{2} + \frac{4}{2} = 4$$. A check with a fresh value costs one line. A program needs it as much as a calculation by hand.

</details>
