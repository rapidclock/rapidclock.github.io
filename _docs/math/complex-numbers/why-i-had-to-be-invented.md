---
title: "Why i Had to Be Invented"
description: "A wooden ball floats, so it sits at some depth. The formula for that depth asks for the square root of a negative number, for every ball that floats. This lesson follows the people who met that wall in the sixteenth century and went through it. You see why a quadratic never forced the question and a cubic does, follow the equation whose plain solution 4 can only be reached through the square root of −1, and learn the one new rule that makes it work. Then you compute with i, solve every quadratic, read what a complex solution still says about a real question, and see why the new numbers cannot be avoided."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/algebra-refresher/quadratics/
  - /math/advanced-algebra/polynomials-in-depth/
  - /math/trigonometry/trigonometric-equations/
next:
  - /math/complex-numbers/arithmetic-with-complex-numbers/
---

## The problem

A ball of wood floats in a pond. Its radius is 10 cm, and the wood has 0.6 times the density of water. How deep does the ball sit?

The rule of Archimedes answers the first half. A floating body pushes aside as much water as it weighs. This ball weighs as much as 0.6 of its own volume of water, so exactly 0.6 of its volume is below the water line.

The second half is geometry. Measure every length in radii, so that the ball has the radius 1, and let h be the depth of its lowest point below the water line. Problem 7 of [lesson 3.6](/math/functions/polynomial-functions/) had a tank in the shape of a ball. Filled to the depth h, it held the fraction $$\tfrac{h^2\,(3 - h)}{4}$$ of a full tank. The part of a ball below a level has the same shape whether the water is inside or outside. So the depth of the floating ball has to satisfy

$$\begin{aligned} &\frac{h^2\,(3 - h)}{4} = 0.6 \\[4pt] &\text{which is}\quad h^3 - 3h^2 + 2.4 = 0 \end{aligned}$$

{% include figure.html name="whyi-ball" caption="The floating ball, seen from the side. The depth h is measured from the water line down to the lowest point. The length y is measured from the centre of the ball up to the water line." %}

A table of values finds the depth quickly.

| h | 0 | 1 | 1.1 | 1.13 | 1.14 | 1.2 | 2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| h³ − 3h² + 2.4 | 2.4 | 0.4 | 0.101 | 0.012 | −0.017 | −0.192 | −1.6 |

The sign changes between 1.13 and 1.14. The ball sits about 11.3 cm deep, and the water line runs 1.3 cm above its middle. That is plausible for a ball that is a little heavier than half its volume of water.

A table answers the question for one ball. A formula would answer it for every density at once, as the formula of [lesson 1.8](/math/algebra-refresher/quadratics/) does for every quadratic. There is such a formula for cubic equations. Scipione del Ferro found it, Niccolò Tartaglia found it again, and Girolamo Cardano printed it in 1545, in a book called *Ars Magna*, "The Great Art". It wants the equation without a square term, in the form $$x^3 = px + q$$. In today's notation,

$$\begin{aligned} &x = \sqrt[3]{\frac{q}{2} + \sqrt{D}} + \sqrt[3]{\frac{q}{2} - \sqrt{D}} \\[4pt] &\text{with}\quad D = \left(\frac{q}{2}\right)^2 - \left(\frac{p}{3}\right)^3 \end{aligned}$$

The square term of the ball's equation goes away when the depth is measured from the centre of the ball. Put $$h = y + 1$$, so that y is the height of the water line above the centre.

$$\begin{aligned} &(y + 1)^3 - 3\,(y + 1)^2 + 2.4 \\[4pt] &\quad = y^3 + 3y^2 + 3y + 1 - 3y^2 - 6y - 3 \\[4pt] &\quad {} + 2.4 \\[4pt] &\quad = y^3 - 3y + 0.4 \end{aligned}$$

So the equation is $$y^3 = 3y - 0.4$$, with $$p = 3$$ and $$q = -0.4$$. The number under the square root is

$$D = (-0.2)^2 - 1^3 = 0.04 - 1 = -0.96$$

The formula asks for the square root of −0.96. No number has a negative square, and a calculator stops with an error. Lesson 1.8 drew the conclusion for quadratics: a negative number under the root means that there is no solution.

But the ball floats. It sits at some depth, and the table has found it.

It gets stranger. For a ball of density s the equation is $$y^3 = 3y + (2 - 4s)$$, and the number under the root is $$D = (1 - 2s)^2 - 1 = -4s\,(1 - s)$$.

| density s | D | the ball |
| --- | --- | --- |
| 0.1 | −0.36 | floats high |
| 0.5 | −1 | floats, half under water |
| 0.6 | −0.96 | floats |
| 0.9 | −0.36 | floats low |
| 1.2 | 0.96 | sinks |

For every density between 0 and 1 the number is negative. The formula stops for every ball that floats. It runs without trouble only for a ball that sinks, and there it returns $$y = -2.08$$, a "water line" outside the ball. The formula seems to work exactly where the question has no answer, and to fail exactly where it has one.

**What does a correct formula mean when it sends you through the square root of a negative number on the way to an answer that plainly exists? And what happens when you go through?**

## Building the idea

### Step 1: A dead end that was honest

First look at where the square root of a negative number had turned up before, and what it meant there.

In the same book Cardano sets this problem: divide 10 into two parts whose product is 40. Call one part x. The other is $$10 - x$$, and

$$x\,(10 - x) = 40 \qquad\text{so}\qquad x^2 - 10x + 40 = 0$$

The formula of lesson 1.8 gives $$x = 5 \pm \sqrt{25 - 40} = 5 \pm \sqrt{-15}$$.

{% include figure.html name="whyi-hill" caption="The product of the two parts of 10, for every way of dividing. The largest product is 25, for two equal parts. The level 40 lies above the whole curve." %}

The picture shows why the formula stops. The product $$x\,(10 - x)$$ is largest for two equal parts, and then it is 25. This is the inequality of [lesson 5.10](/math/advanced-algebra/inequalities-as-tools/): two numbers with a fixed sum have their largest product when they are equal. No two parts of 10 have the product 40. The question has no answer, and the negative number under the root says so.

For more than three thousand years of solving quadratics this was the whole story. The square root of a negative number was a signal, and an honest one: stop, there is nothing to find. Nobody had a reason to ask more of it.

### Step 2: A cubic cannot dodge

A cubic is different, and the difference can be seen without any formula.

Take $$x^3 - 15x - 4$$. For a large positive x the term $$x^3$$ outgrows the rest, and the value is large and positive. For a large negative x it is large and negative. [Lesson 3.6](/math/functions/polynomial-functions/) called this the end behaviour of an odd degree: one arm of the graph goes down and the other goes up. The graph has no jumps, so somewhere it must cross the axis.

{% include figure.html name="whyi-two-cubics" caption="Two cubics. The left one crosses the axis once. The right one has a hill above the axis and a valley below it, and it crosses three times. No cubic can stay on one side of the axis." %}

So every cubic equation with real coefficients has at least one real solution. By [lesson 5.9](/math/advanced-algebra/polynomials-in-depth/) it has at most three.

For a quadratic, "no solution" is one of the possible answers. For a cubic it never is. If a formula for cubics produces the square root of a negative number, that root cannot be the old signal.

### Step 3: The formula where it behaves

Here is the formula at work on Cardano's own example. In the words of his time, a cube and six "things" are equal to 20:

$$x^3 + 6x = 20 \qquad\text{which is}\qquad x^3 = -6x + 20$$

So $$p = -6$$ and $$q = 20$$, and $$D = 10^2 - (-2)^3 = 100 + 8 = 108$$. The formula gives

$$x = \sqrt[3]{10 + \sqrt{108}} + \sqrt[3]{10 - \sqrt{108}}$$

With $$\sqrt{108} = 10.3923$$ this is $$\sqrt[3]{20.3923} + \sqrt[3]{-0.3923} = 2.7321 - 0.7321 = 2.0000$$. And 2 is a solution: $$8 + 12 = 20$$.

Is it exactly 2? The two cube roots can be found exactly. Cube the number $$1 + \sqrt{3}$$ with the binomial formula of [lesson 5.8](/math/advanced-algebra/binomial-theorem/):

$$\begin{aligned} (1 + \sqrt{3})^3 &= 1 + 3\sqrt{3} + 3 \cdot 3 + 3\sqrt{3} \\[4pt] &= 10 + 6\sqrt{3} \\[4pt] &= 10 + \sqrt{108} \end{aligned}$$

The last step uses $$6\sqrt{3} = \sqrt{36 \cdot 3}$$. So the first cube root is $$1 + \sqrt{3}$$. In the same way the second is $$1 - \sqrt{3}$$, and

$$x = (1 + \sqrt{3}) + (1 - \sqrt{3}) = 2$$

Look at what the $$\sqrt{3}$$ does. The equation does not contain it, and neither does the answer. It appears on the way, in two numbers that differ only in the sign before the root, and it cancels when they are added. Keep this in mind for Step 5.

### Step 4: The formula where it breaks

In 1572, twenty-seven years after Cardano's book, the engineer Rafael Bombelli printed his study of this equation:

$$x^3 = 15x + 4$$

Here $$p = 15$$ and $$q = 4$$, so $$D = 2^2 - 5^3 = 4 - 125 = -121$$, and the formula gives

$$x = \sqrt[3]{2 + \sqrt{-121}} + \sqrt[3]{2 - \sqrt{-121}}$$

By the old reading, the negative number under the root would say that there is no solution. But 4 is a solution: $$64 = 60 + 4$$. Divide $$x^3 - 15x - 4$$ by $$x - 4$$, as in lesson 5.9, and the rest appears too:

$$x^3 - 15x - 4 = (x - 4)(x^2 + 4x + 1)$$

The quadratic has the zeros $$x = -2 \pm \sqrt{3}$$.

This equation has three real solutions: 4, −0.268 and −3.732. They are the three crossings in the right half of the figure of Step 2. And the formula, which found the single solution of Step 3 without trouble, shows a negative number under its root exactly here.

The floating ball is the same case. Its cubic has three crossings as well, and one of them is the depth.

{% include figure.html name="whyi-ball-cubic" caption="The cubic of the floating ball of density 0.6. It crosses the axis three times. Only the crossing between 0 and 2 is a depth, because the ball is two radii tall." %}

This is not an accident of two examples. The section [Where the formula comes from](#where-the-formula-comes-from) proves that D is negative exactly when the cubic has three different real solutions. A cubic with one real solution gets it from the formula at once. A cubic with three, which should be the best case, is the one the formula seems unable to handle. People later called it the irreducible case.

### Step 5: Go through with it

Bombelli had an idea that he himself called a wild thought. In Step 3 the two cube roots were $$1 + \sqrt{3}$$ and $$1 - \sqrt{3}$$: the same two numbers, joined once by a plus and once by a minus. Perhaps the same happens here, and

$$\begin{aligned} &\sqrt[3]{2 + \sqrt{-121}} = a + b\sqrt{-1} \\[4pt] &\text{and}\quad \sqrt[3]{2 - \sqrt{-121}} = a - b\sqrt{-1} \end{aligned}$$

for two ordinary numbers a and b. Then the sum would be 2a, and the roots of negative numbers would cancel as $$\sqrt{3}$$ did.

To test the thought, one has to calculate with $$\sqrt{-1}$$. Nothing is known about it except what its name promises: its square is −1. That is no less than is known about $$\sqrt{3}$$ when you compute with it by hand. In Step 3 the only fact used was that its square is 3. So treat $$\sqrt{-1}$$ in the same way, as a symbol that obeys the ordinary rules of algebra and whose square may be replaced by −1.

First, $$\sqrt{-121} = 11\sqrt{-1}$$, because $$\left(11\sqrt{-1}\right)^2 = 121 \cdot (-1) = -121$$. Now try $$a = 2$$ and $$b = 1$$.

$$\begin{aligned} \left(2 + \sqrt{-1}\right)^2 &= 4 + 4\sqrt{-1} + \left(\sqrt{-1}\right)^2 \\[4pt] &= 4 + 4\sqrt{-1} - 1 = 3 + 4\sqrt{-1} \\[4pt] \left(2 + \sqrt{-1}\right)^3 &= \left(3 + 4\sqrt{-1}\right)\left(2 + \sqrt{-1}\right) \\[4pt] &= 6 + 3\sqrt{-1} + 8\sqrt{-1} + 4\left(\sqrt{-1}\right)^2 \\[4pt] &= 6 + 11\sqrt{-1} - 4 = 2 + 11\sqrt{-1} \end{aligned}$$

That is $$2 + \sqrt{-121}$$. The same lines with a minus sign give $$\left(2 - \sqrt{-1}\right)^3 = 2 - 11\sqrt{-1}$$. So the two cube roots are $$2 + \sqrt{-1}$$ and $$2 - \sqrt{-1}$$, and the formula says

$$x = \left(2 + \sqrt{-1}\right) + \left(2 - \sqrt{-1}\right) = 4$$

The formula was right. It reaches the plain solution 4 on a path that leaves the numbers of the number line and comes back to them.

{% include figure.html name="whyi-bridge" caption="The equation and its solution are both on the number line. The formula's path between them is not. It goes through numbers with a part that is a multiple of the square root of −1, and that part cancels at the end." %}

The numbers 2 and 1 can be found by a short search. Cubing $$a + b\sqrt{-1}$$ in general gives $$a^3 - 3ab^2$$ without the root and $$3a^2b - b^3$$ times the root. The first part must be 2, so $$a\,(a^2 - 3b^2) = 2$$, and among whole numbers a has to divide 2. Try $$a = 2$$. It asks for $$4 - 3b^2 = 1$$, which gives $$b = 1$$. Then the second part is $$3 \cdot 4 \cdot 1 - 1 = 11$$, as it must be.

The negative number under the root did not mean "no solution" here. It meant: three real solutions, and the way to them leads through numbers of a new kind.

### Step 6: A name and the rules

Two hundred years after Bombelli, Leonhard Euler gave $$\sqrt{-1}$$ the short name that is still used.

$$i^2 = -1$$

A number of the form $$a + bi$$, with real numbers a and b, is called a **complex number**. The word is meant in its old sense of "made of parts". The number a is its **real part**, and the number b is its **imaginary part**. Note that the imaginary part is the real number b, without the i. The word "imaginary" was a dismissal when René Descartes used it in 1637, and it stuck, as "negative" and "irrational" had stuck before it.

A real number is a complex number with $$b = 0$$, so nothing changes for the numbers you know. A number like 3i, with $$a = 0$$, is called purely imaginary.

**How to calculate.** Treat i as a letter, and replace $$i^2$$ by −1 wherever it turns up.

$$\begin{aligned} (3 + 2i) + (1 - 5i) &= 4 - 3i \\[4pt] (3 + 2i)(1 - 5i) &= 3 - 15i + 2i - 10i^2 \\[4pt] &= 3 - 13i + 10 \\[4pt] &= 13 - 13i \end{aligned}$$

**Powers of i.** $$i^3 = i^2 \cdot i = -i$$ and $$i^4 = (i^2)^2 = (-1)^2 = 1$$. After that the values repeat: $$i^5 = i^4 \cdot i = i$$, and so on.

{% include figure.html name="whyi-cycle" caption="The powers of i run through four values and start again. A power of i depends only on the remainder that its exponent leaves when it is divided by 4." %}

For example, $$i^{23} = i^{20} \cdot i^3 = 1 \cdot (-i) = -i$$, because 23 leaves the remainder 3.

**When two complex numbers are equal.** $$a + bi = c + di$$ holds only when $$a = c$$ and $$b = d$$. If b and d were different, the equation could be solved for i, and i would be the real number $$\tfrac{a - c}{d - b}$$, whose square cannot be −1. So one equation between complex numbers is worth two equations between real numbers. Bombelli's search in Step 5 used that: the parts without the root had to agree, and the parts with the root had to agree.

**Roots of negative numbers.** For a positive number k, $$\left(\sqrt{k}\,i\right)^2 = k \cdot i^2 = -k$$. So −k has the two square roots $$\sqrt{k}\,i$$ and $$-\sqrt{k}\,i$$, and $$\sqrt{-k}$$ stands for the first one: $$\sqrt{-121} = 11i$$, and $$\sqrt{-0.96} = 0.9798i$$.

**One old rule breaks.** For positive numbers, $$\sqrt{a} \cdot \sqrt{b} = \sqrt{ab}$$. For two negative numbers this is false:

$$\begin{aligned} &\sqrt{-4} \cdot \sqrt{-9} = 2i \cdot 3i = 6i^2 = -6 \\[4pt] &\text{but}\quad \sqrt{(-4)(-9)} = \sqrt{36} = 6 \end{aligned}$$

So write every root of a negative number with i first, and calculate after that.

### Step 7: The quadratic is repaired on the way

The new numbers were invented for the cubic. They also settle the quadratic.

The equation $$x^2 = -9$$ has the solutions $$3i$$ and $$-3i$$, because $$(-3i)^2 = 9i^2 = -9$$ as well. And the formula of lesson 1.8 needs no change. For Cardano's problem of Step 1:

$$\begin{aligned} &x^2 - 10x + 40 = 0 \\[4pt] &\text{gives}\quad x = 5 \pm \sqrt{-15} = 5 \pm \sqrt{15}\,i \end{aligned}$$

Check it as Cardano did in 1545, by adding and multiplying the two parts. The sum is $$(5 + \sqrt{15}\,i) + (5 - \sqrt{15}\,i) = 10$$. For the product, use $$(u + v)(u - v) = u^2 - v^2$$:

$$\begin{aligned} &\left(5 + \sqrt{15}\,i\right)\left(5 - \sqrt{15}\,i\right) \\[4pt] &\quad = 25 - \left(\sqrt{15}\,i\right)^2 = 25 - (-15) = 40 \end{aligned}$$

Both conditions hold. So with complex numbers every quadratic equation has two solutions, or one that counts twice.

Was Step 1 wrong, then? No. There are no two real parts of 10 with the product 40, and there never will be. The complex solutions answer a wider question than the one that was asked. What decides is the meaning of the unknown. A length, a time or a number of pieces has to be real, and then a complex solution still means "there is no such length". Example 2 shows that it can say more than that all the same.

When a quadratic with real coefficients has a negative number under its root, its two solutions always come as such a pair, $$a + bi$$ and $$a - bi$$, because the formula puts the root once with a plus and once with a minus. The lesson calls this a **mirror pair** until lesson 7.2 gives it its usual name.

Now the cubic of Step 3 can be finished. Dividing by $$x - 2$$ leaves a quadratic without real zeros:

$$x^3 + 6x - 20 = (x - 2)(x^2 + 2x + 10)$$

The quadratic has the zeros $$x = -1 \pm 3i$$. So this cubic has three solutions after all: 2, $$-1 + 3i$$ and $$-1 - 3i$$. Lesson 5.9 said that the zeros of a cubic add up to minus the coefficient of $$x^2$$, which is 0 here, and that this counts "also the zeros of the new kind". It does: $$2 + (-1 + 3i) + (-1 - 3i) = 0$$.

### Step 8: What kind of thing is i?

It is fair to be uneasy. A symbol was given a property that no number has, and the calculation worked. Is that mathematics, or a trick?

It helps to see that this has happened three times before.

| new numbers | an equation that had no solution before | what people called them |
| --- | --- | --- |
| fractions | 4x = 3 | "broken" numbers |
| negative numbers | x + 5 = 3 | "false" solutions, as late as Descartes |
| irrational numbers | x² = 2 | numbers "without a ratio" |
| complex numbers | x² = −1 | "impossible", "imaginary" |

Every time the pattern was the same. An equation has no solution among the numbers at hand. One new number is added that solves it, together with everything that adding and multiplying make out of it. The laws of arithmetic are kept. And the new numbers earn their place by results that can be checked without them. That 4 solves $$x^3 = 15x + 4$$ can be checked by a child: $$64 = 60 + 4$$.

Not every invention passes this test. Try to add a number w with $$0 \cdot w = 1$$, so that dividing by zero becomes possible. Then $$1 + 1 = 0 \cdot w + 0 \cdot w = (0 + 0) \cdot w = 0 \cdot w = 1$$. The new number has broken the old arithmetic, and it has to go.

Why is i safe? Because everything about it can be said with real numbers alone. Take pairs (a, b) of real numbers. Add them part by part, and multiply them by the rule $$(a, b)\,(c, d) = (ac - bd,\; ad + bc)$$. That is what multiplying out $$(a + bi)(c + di)$$ gives. The usual laws can now be checked by multiplying out real numbers, and no symbol without a meaning is left. In these pairs i is (0, 1), and the rule gives $$(0, 1)\,(0, 1) = (-1, 0)$$, which is the number −1. So the complex numbers can only go wrong if the real numbers do.

A negative number is not a number of apples either. It became ordinary when it got a picture, the number line, on which −3 is simply a place. The complex numbers get their picture in lesson 7.3, and it is a plane. In lesson 7.4 the number i turns out to be a quarter turn of that plane. Two quarter turns make a half turn, which sends every number to its opposite, and that is the meaning of $$i^2 = -1$$.

Each extension also costs something. With the negative numbers, "multiplying by 2 makes larger" stopped being true. The complex numbers cost two things.

- **The order.** Every real number is positive, negative or zero, and a square is never negative. If i were positive, then $$i \cdot i = -1$$ would be positive. If i were negative, then $$-i$$ would be positive, and $$(-i)(-i) = i^2 = -1$$ would be positive again. So i is neither. Complex numbers cannot be put in an order that fits their arithmetic, and "larger" and "smaller" mean nothing for them.
- **The root rule** $$\sqrt{a}\sqrt{b} = \sqrt{ab}$$, as Step 6 showed.

One thing was gained that no earlier extension had. The square roots of i, the cube roots of $$2 + 11i$$ and the solutions of every polynomial equation are complex numbers again. Problem 11 finds the square roots of i, lesson 7.6 finds all roots, and lesson 7.10 states the general fact. Solving polynomial equations never asks for a further kind of number.

## Where the formula comes from

**Removing the square term.** In $$x^3 + bx^2 + cx + d = 0$$, put $$x = y - \tfrac{b}{3}$$. The cube contributes $$-b\,y^2$$ and the square term contributes $$+b\,y^2$$, so the squares cancel and an equation of the form $$y^3 = py + q$$ is left. For the ball, $$b = -3$$, and the substitution was $$h = y + 1$$.

**A sum of two parts.** By the binomial formula of lesson 5.8,

$$\begin{aligned} (u + v)^3 &= u^3 + 3u^2v + 3uv^2 + v^3 \\[4pt] &= u^3 + v^3 + 3uv\,(u + v) \end{aligned}$$

Lesson 5.8 showed this as a cube with the side $$u + v$$ that is cut into eight blocks: two cubes, and six blocks that have the volume $$3uv\,(u + v)$$ together.

Write x for the sum $$u + v$$. Then the line says

$$x^3 = 3uv \cdot x + (u^3 + v^3)$$

Compare this with $$x^3 = px + q$$. The sum $$x = u + v$$ is a solution as soon as u and v satisfy two conditions:

$$3uv = p \qquad\text{and}\qquad u^3 + v^3 = q$$

The first condition gives the product of the two cubes: $$u^3 v^3 = \left(\tfrac{p}{3}\right)^3$$. The second gives their sum. Two numbers with a known sum and a known product are the two solutions of a quadratic equation, by lesson 1.8:

$$\begin{aligned} &t^2 - q\,t + \left(\frac{p}{3}\right)^3 = 0 \\[4pt] &\text{so}\quad t = \frac{q}{2} \pm \sqrt{\left(\frac{q}{2}\right)^2 - \left(\frac{p}{3}\right)^3} \end{aligned}$$

One of these numbers is $$u^3$$ and the other is $$v^3$$. Taking cube roots and adding gives the formula. Every step used only the laws of arithmetic, so the derivation holds for complex numbers too.

One condition must not be lost: $$uv = \tfrac{p}{3}$$. Among the complex numbers every number has three cube roots, as lesson 7.6 will show, and the formula needs a pair whose product is $$\tfrac{p}{3}$$. Bombelli's pair passes: $$(2 + i)(2 - i) = 4 - i^2 = 5 = \tfrac{15}{3}$$.

**When D is negative.** Take real numbers p and q with $$D < 0$$. Then $$\left(\tfrac{p}{3}\right)^3$$ is larger than a square, so p is positive. Put $$r = \sqrt{p/3}$$ and try $$x = 2r\cos\theta$$. Problem 3 of [lesson 6.8](/math/trigonometry/angle-sums/) found $$\cos 3\theta = 4\cos^3\theta - 3\cos\theta$$, and so

$$\begin{aligned} x^3 - px &= 8r^3\cos^3\theta - 3r^2 \cdot 2r\cos\theta \\[4pt] &= 2r^3\,(4\cos^3\theta - 3\cos\theta) = 2r^3\cos 3\theta \end{aligned}$$

The equation $$x^3 - px = q$$ becomes

$$\cos 3\theta = \frac{q/2}{r^3}$$

The condition $$D < 0$$ says $$\left(\tfrac{q}{2}\right)^2 < r^6$$, which means that the right side lies strictly between −1 and 1. Then [lesson 6.9](/math/trigonometry/trigonometric-equations/) finds an angle α between 0° and 180° with that cosine. All angles 3θ are $$\pm\alpha + 360°\,k$$. The minus sign gives the same cosines as the plus sign, so it adds no new x. The plus sign gives three values of θ in one turn:

$$\theta = \frac{\alpha}{3}, \qquad \frac{\alpha}{3} + 120°, \qquad \frac{\alpha}{3} + 240°$$

The first angle lies between 0° and 60°. So the three cosines fall between 0.5 and 1, between −1 and −0.5, and between −0.5 and 0.5, and the three numbers $$2r\cos\theta$$ are different. So the cubic has three different real solutions, and since it cannot have more, these are all.

**When D is positive.** Then the two cube roots are real numbers u and v, and they are different. The formula gives the real solution $$x_0 = u + v$$. Dividing the cubic by $$x - x_0$$ leaves $$x^2 + x_0\,x + (x_0^2 - p)$$, and with $$p = 3uv$$ its discriminant is

$$x_0^2 - 4\,(x_0^2 - p) = 12uv - 3\,(u + v)^2 = -3\,(u - v)^2$$

That is negative. So the other two solutions are a mirror pair of complex numbers, and the cubic crosses the axis once. For $$D = 0$$ the two cube roots are equal, the discriminant is zero, and the cubic touches the axis at a double solution.

| D | real solutions | what the formula does |
| --- | --- | --- |
| positive | one, and a mirror pair of complex ones | stays among the real numbers |
| zero | two, one of them double (only the solution 0 when p and q are both 0) | stays among the real numbers |
| negative | three different ones | passes through complex numbers |

**It cannot be avoided.** One might hope for a cleverer formula that reaches three real solutions with real roots only. In 1843 Pierre Wantzel proved that there is none. If a cubic with whole-number coefficients has three real solutions and none of them is a rational number, then no expression built from whole numbers with the four operations and real roots of any kind is equal to one of them. The cosine route above stays real, but an angle divided by three is not a root. So i was not a matter of taste. The formula for the cubic needs it.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Write x as a sum $$u + v$$ and cube it: $$x^3 = 3uv\,x + (u^3 + v^3)$$. Match the two pieces with p and q. Then $$u^3$$ and $$v^3$$ have a known sum and a known product, and a quadratic finds them. The formula is these three lines.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A ball of oak

A ball of dense oak with a radius of 10 cm floats in water. The wood has 0.876096 times the density of water. The odd digits are chosen so that the arithmetic can be done exactly, as Bombelli chose his equation. How deep does the ball sit?

**Asked.** The depth h of the lowest point below the water line, in radii, with $$0 \le h \le 2$$.

**Plan.** Set up the cubic for the depth as in the opening. Move the origin to the centre of the ball to remove the square term. Apply the formula. It will ask for cube roots of complex numbers. Lesson 7.6 shows how to find them. Here one is given, and it is enough to check it by cubing. Add the pair, go back to h, and test the result in the first equation.

**Work.** The fraction under water must be 0.876096:

$$\begin{aligned} &\frac{h^2\,(3 - h)}{4} = 0.876096 \\[4pt] &\text{so}\quad h^3 - 3h^2 + 3.504384 = 0 \end{aligned}$$

With $$h = y + 1$$ the opening found $$y^3 = 3y + (2 - 4s)$$ for the density s. Here $$2 - 4s = -1.504384$$, so

$$\begin{aligned} &y^3 = 3y - 1.504384 \\[4pt] &\text{with}\quad p = 3, \quad q = -1.504384 \end{aligned}$$

Then $$\tfrac{q}{2} = -0.752192$$ and

$$\begin{aligned} D &= (-0.752192)^2 - 1^3 \\[4pt] &= 0.565793 - 1 \\[4pt] &= -0.434207 \end{aligned}$$

D is negative, so three real solutions are to be expected. Its square root is $$\sqrt{0.434207}\,i = 0.658944\,i$$, and the formula reads

$$\begin{aligned} y &= \sqrt[3]{-0.752192 + 0.658944\,i} \\[4pt] &\quad {} + \sqrt[3]{-0.752192 - 0.658944\,i} \end{aligned}$$

The number offered as a cube root is $$0.28 + 0.96\,i$$. Cube it in two steps.

$$\begin{aligned} &(0.28 + 0.96\,i)^2 \\[4pt] &\quad = 0.0784 + 0.5376\,i + 0.9216\,i^2 \\[4pt] &\quad = -0.8432 + 0.5376\,i \\[4pt] &(-0.8432 + 0.5376\,i)(0.28 + 0.96\,i) \\[4pt] &\quad = -0.236096 - 0.809472\,i + 0.150528\,i \\[4pt] &\quad {} + 0.516096\,i^2 \\[4pt] &\quad = -0.752192 - 0.658944\,i \end{aligned}$$

That is the second number under the cube roots. The same lines with $$-0.96$$ give the first. So the pair of cube roots is $$0.28 - 0.96\,i$$ and $$0.28 + 0.96\,i$$. Their product has to be $$\tfrac{p}{3} = 1$$:

$$\begin{aligned} &(0.28 - 0.96\,i)(0.28 + 0.96\,i) \\[4pt] &\quad = 0.0784 + 0.9216 = 1 \end{aligned}$$

It is. Now add:

$$\begin{aligned} y &= (0.28 - 0.96\,i) + (0.28 + 0.96\,i) = 0.56 \\[4pt] h &= y + 1 = 1.56 \end{aligned}$$

**Close.** The ball sits 15.6 cm deep, and the water line is 5.6 cm above its centre. Test it in the first equation, where no complex number appears:

$$\begin{aligned} \frac{1.56^2 \cdot (3 - 1.56)}{4} &= \frac{2.4336 \cdot 1.44}{4} \\[4pt] &= \frac{3.504384}{4} \\[4pt] &= 0.876096 \end{aligned}$$

The other two solutions come from dividing by $$y - 0.56$$:

$$\begin{aligned} &y^3 - 3y + 1.504384 \\[4pt] &\quad = (y - 0.56)(y^2 + 0.56\,y - 2.6864) \end{aligned}$$

The quadratic has the zeros 1.3828 and −1.9428. They give $$h = 2.3828$$ and $$h = -0.9428$$, which are not depths of a ball that is two radii tall. The cubic has three real solutions, the situation picks one, and the formula reached it through two complex numbers whose imaginary parts cancelled.

### Example 2: Running for a bus

A bus stands at a stop, and its door is 20 m ahead of a woman who runs towards it at 6 m/s. At this moment the bus pulls away. It gains 1 m/s of speed in every second, so after t seconds it has moved $$0.5\,t^2$$ metres. When does she reach the door?

**Asked.** The time t at which her position equals the position of the door. Then, what the solutions say about the chase.

**Plan.** After t seconds she has run $$6t$$ metres, and the door is at $$20 + 0.5\,t^2$$ metres. Set the two equal, solve the quadratic, and ask what the solutions mean for a quantity that is a time.

**Work.** Your move: write the equation in the form $$t^2 + \ldots = 0$$ and solve it with the formula of lesson 1.8. Then open.

<details class="check" markdown="1">
<summary>The solutions</summary>

$$6t = 20 + 0.5\,t^2 \qquad\text{so}\qquad t^2 - 12t + 40 = 0$$

$$\begin{aligned} t &= \frac{12 \pm \sqrt{144 - 160}}{2} = \frac{12 \pm \sqrt{-16}}{2} \\[4pt] &= \frac{12 \pm 4i}{2} = 6 \pm 2i \end{aligned}$$

</details>

The unknown is a time, and a time is a real number. So there is no moment at which she is at the door. She does not catch the bus.

The solutions say more than that. Your move: the gap between her and the door after t seconds is $$g(t) = 20 + 0.5\,t^2 - 6t$$. Complete the square, and compare the result with $$6 \pm 2i$$. Then open.

<details class="check" markdown="1">
<summary>The gap</summary>

$$\begin{aligned} g(t) &= 0.5\,(t^2 - 12t + 40) \\[4pt] &= 0.5\,\big((t - 6)^2 + 4\big) \\[4pt] &= 0.5\,(t - 6)^2 + 2 \end{aligned}$$

The gap is smallest after 6 seconds, and then it is 2 m. Both numbers are in the solutions. The real part, 6, is the moment of the nearest approach. The imaginary part, 2, gives the smallest gap after squaring and multiplying by the leading coefficient: $$0.5 \cdot 2^2 = 2$$.

</details>

{% include figure.html name="whyi-chase" caption="The gap between the runner and the door of the bus. It never reaches zero. The lowest point of the curve lies at the real part of the complex solutions, and its height comes from their imaginary part." %}

**Close.** She gets within 2 m after 6 s, and after that the bus pulls away. Check the solution $$6 + 2i$$ in the equation:

$$\begin{aligned} &(6 + 2i)^2 - 12\,(6 + 2i) + 40 \\[4pt] &\quad = (32 + 24i) - (72 + 24i) + 40 = 0 \end{aligned}$$

This reading works for every quadratic. If $$a\,x^2 + bx + c$$ has the solutions $$m \pm n\,i$$, then it is $$a\,\big((x - m)^2 + n^2\big)$$. Its graph comes closest to the axis at $$x = m$$, and its value there is $$a\,n^2$$. A pair of complex solutions is the exact description of a near miss.

How fast would she have to run? For a speed v the equation is $$t^2 - 2vt + 40 = 0$$, and its discriminant $$4v^2 - 160$$ is zero for $$v = \sqrt{40} = 6.32$$ m/s. At that speed the two complex solutions meet in one real solution, $$t = 6.32$$ s, and she just touches the door. For a higher speed they separate into two real times.

### Example 3: Off the usual path. The ball of the opening

Go back to the ball with the density 0.6. Its equation is $$y^3 = 3y - 0.4$$, and by Step 6 the formula now reads

$$y = \sqrt[3]{-0.2 + 0.9798\,i} + \sqrt[3]{-0.2 - 0.9798\,i}$$

In Example 1 a cube root was handed over. Here none is, and trying whole numbers or simple decimals for a and b leads nowhere. Find the depth all the same. A hint: the proof in "Where the formula comes from" got three real solutions out of a cosine.

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The solution of $$y^3 - 3y = -0.4$$ with $$-1 \le y \le 1$$, because the water line must cross the ball. Then $$h = y + 1$$.

**Plan.** Here $$p = 3$$, so $$r = \sqrt{p/3} = 1$$, and the substitution of the proof is $$y = 2\cos\theta$$. It turns the left side into $$2\cos 3\theta$$. Solve $$\cos 3\theta = -0.2$$ for all its angles, as in lesson 6.9, get the three values of y, and choose the one in the range.

**Work.** The calculator gives $$\arccos(-0.2) = 101.537°$$. So $$3\theta = 101.537° + 360°\,k$$. The other family, $$-101.537° + 360°\,k$$, leads to the same three cosines. Dividing by 3:

$$\theta = 33.846°, \qquad 153.846°, \qquad 273.846°$$

| θ | y = 2 cos θ | h = y + 1 |
| --- | --- | --- |
| 33.846° | 1.6611 | 2.6611 |
| 153.846° | −1.7952 | −0.7952 |
| 273.846° | 0.1341 | 1.1341 |

Only the last one lies in the range. The ball sits 11.34 cm deep, which is what the table of the opening found.

{% include figure.html name="whyi-three" caption="Three points on a circle of radius 2, a third of a turn apart. Their distances to the right or left of the centre are the three solutions y. Only one of them falls inside the ball, between −1 and 1." %}

**The wrong turn.** Most people stop at the first angle. From $$3\theta = 101.537°$$ they get $$\theta = 33.846°$$ and $$y = 1.661$$, and so a depth of 26.6 cm for a ball that is 20 cm tall. It is the mistake of lesson 6.9, adding the full turns after the division, and here it produces a real answer that looks fine on paper. Three checks expose it. The cubic has three solutions, so you must hold three before you choose. The depth has to lie between 0 and 2. And a ball of density 0.6 should be a little more than half under water.

**Close.** Test the depth in the first equation: $$\tfrac{1.1341^2 \cdot (3 - 1.1341)}{4} = \tfrac{1.2862 \cdot 1.8659}{4} = 0.6000$$.

The formula was not wrong here either. Take $$0.06707 - 0.99775\,i$$. Cubing it as in Example 1 gives $$-0.2000 + 0.9798\,i$$, and its mirror number gives $$-0.2000 - 0.9798\,i$$. The two add up to $$0.1341$$.

Where do these two decimals come from? They are $$\cos 273.846°$$ and $$\sin 273.846°$$. The cube root of the complex number was found by dividing an angle by three. Lesson 7.4 explains why multiplying complex numbers adds angles, and lesson 7.6 makes a method for every root out of it. The formula of 1545 and the cosine route are one calculation in two notations.

</details>

## What people get wrong

- **Reading the negative number under the cubic's root as "no solution".** For a quadratic it means that. For a cubic it means three real solutions. *How to notice:* a cubic always has a real solution. Make a short table of values and look for the sign changes.
- **Squaring a multiple of i without the sign.** $$(3i)^2$$ is −9, and it is not 9. *How to notice:* say it in words. The square of an imaginary number is negative, which is the reason these numbers exist.
- **Multiplying roots of negative numbers under one root.** $$\sqrt{-4}\cdot\sqrt{-9}$$ is −6, not $$\sqrt{36} = 6$$. *How to notice:* write each root with i before anything else. Two factors i give a minus sign.
- **Forgetting the middle term.** $$(2 + 3i)^2$$ is $$4 + 12i - 9 = -5 + 12i$$, and it is not $$4 - 9$$. *How to notice:* a square of a sum has three terms, as in lesson 1.3.
- **Calling 2i the imaginary part of 3 + 2i.** The imaginary part is the real number 2. *How to notice:* both parts of a complex number can be marked on an ordinary ruler.
- **Giving one square root.** $$x^2 = -9$$ has the solutions 3i and −3i. *How to notice:* a quadratic has two solutions. Check the second by squaring it.
- **Taking a complex solution as an answer to a real question.** No rectangle has the sides $$5 \pm \sqrt{15}\,i$$. *How to notice:* ask what the unknown stands for. Then read the real part and the imaginary part as in Example 2.
- **Comparing complex numbers.** "Is $$3 + 2i$$ larger than $$1 + 5i$$?" has no answer. *How to notice:* Step 8 showed that even i is neither positive nor negative.
- **Using the cubic formula on the wrong form.** The formula of this lesson is for $$x^3 = px + q$$. For $$x^3 + 6x = 20$$ that means $$p = -6$$. *How to notice:* test the result in the equation as it was first written.
- **Stopping at the first solution of a cubic.** The formula and the calculator's arccosine each hand over one solution, and it need not be the one the situation asks for. *How to notice:* find all three, and then use the range of the unknown.
- **Leaving the shift in.** The formula solves for y, and the question asked for $$h = y + 1$$. *How to notice:* write down what each letter measures before you start.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Write each result in the form $$a + bi$$.

- (a) $$i^7$$
- (b) $$i^{102}$$
- (c) $$(3i)^2$$
- (d) $$(-2i)^3$$
- (e) $$(2 + 5i) + (4 - 7i)$$
- (f) $$(2 + 5i)(4 - 7i)$$
- (g) $$(1 + i)^2$$
- (h) $$(1 - 2i)^3$$
- (i) $$\sqrt{-50}$$
- (j) $$\sqrt{-8}\cdot\sqrt{-2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 7 leaves the remainder 3 when it is divided by 4, so $$i^7 = i^3 = -i$$.

(b) 102 leaves the remainder 2, so $$i^{102} = i^2 = -1$$.

(c) $$(3i)^2 = 9i^2 = -9$$.

(d) $$(-2i)^3 = -8\,i^3 = -8 \cdot (-i) = 8i$$.

(e) Add the real parts and the imaginary parts: $$6 - 2i$$.

(f) $$8 - 14i + 20i - 35i^2 = 8 + 6i + 35 = 43 + 6i$$.

(g) $$1 + 2i + i^2 = 2i$$.

(h) First the square: $$(1 - 2i)^2 = 1 - 4i + 4i^2 = -3 - 4i$$. Then $$(-3 - 4i)(1 - 2i) = -3 + 6i - 4i + 8i^2 = -11 + 2i$$.

(i) $$\sqrt{50}\,i = 5\sqrt{2}\,i$$, which is about $$7.071\,i$$.

(j) Write both roots with i first: $$\sqrt{8}\,i \cdot \sqrt{2}\,i = \sqrt{16}\,i^2 = -4$$.

**Check.** For (h), the general cube of Step 5 gives $$a^3 - 3ab^2 = 1 - 12 = -11$$ and $$3a^2b - b^3 = -6 + 8 = 2$$ for $$a = 1$$ and $$b = -2$$. It agrees. For (g), squaring once more gives $$(2i)^2 = -4$$, and $$(1 + i)^4 = -4$$ is a real number, which fits the cycle of four.

**Answer:** (a) $$-i$$. (b) −1. (c) −9. (d) $$8i$$. (e) $$6 - 2i$$. (f) $$43 + 6i$$. (g) $$2i$$. (h) $$-11 + 2i$$. (i) $$5\sqrt{2}\,i$$. (j) −4.

</details>

**2.** Solve each equation, and check the solutions of (b) by putting one of them into the equation.

- (a) $$x^2 + 49 = 0$$
- (b) $$x^2 - 6x + 13 = 0$$
- (c) $$2x^2 + 2x + 5 = 0$$
- (d) $$x^2 + 5 = 2x$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x^2 = -49$$, so $$x = 7i$$ or $$x = -7i$$.

(b) $$x = \tfrac{6 \pm \sqrt{36 - 52}}{2} = \tfrac{6 \pm 4i}{2} = 3 \pm 2i$$.

(c) $$x = \tfrac{-2 \pm \sqrt{4 - 40}}{4} = \tfrac{-2 \pm 6i}{4} = -0.5 \pm 1.5i$$.

(d) In standard form, $$x^2 - 2x + 5 = 0$$, and $$x = \tfrac{2 \pm \sqrt{4 - 20}}{2} = 1 \pm 2i$$.

**Check.** For (b), put in $$3 + 2i$$. Its square is $$9 + 12i - 4 = 5 + 12i$$, and $$(5 + 12i) - 6\,(3 + 2i) + 13 = 5 + 12i - 18 - 12i + 13 = 0$$. For (c), the sum of the two solutions is −1 and their product is $$0.25 + 2.25 = 2.5$$. These are $$-\tfrac{2}{2}$$ and $$\tfrac{5}{2}$$, as the coefficients demand.

**Answer:** (a) $$\pm 7i$$. (b) $$3 \pm 2i$$. (c) $$-0.5 \pm 1.5i$$. (d) $$1 \pm 2i$$.

</details>

**3.** Take the equation $$x^3 = 9x + 28$$.

- (a) Find D and solve the equation with the formula.
- (b) Find the other two solutions.
- (c) Add the three solutions, and multiply them. What should come out?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$p = 9$$ and $$q = 28$$, so $$D = 14^2 - 3^3 = 196 - 27 = 169$$ and $$\sqrt{D} = 13$$. Then

$$x = \sqrt[3]{14 + 13} + \sqrt[3]{14 - 13} = 3 + 1 = 4$$

(b) Divide by $$x - 4$$: $$x^3 - 9x - 28 = (x - 4)(x^2 + 4x + 7)$$. The quadratic gives $$x = \tfrac{-4 \pm \sqrt{16 - 28}}{2} = -2 \pm \sqrt{3}\,i$$.

(c) The sum is $$4 + (-2 + \sqrt{3}\,i) + (-2 - \sqrt{3}\,i) = 0$$. The product of the mirror pair is $$4 + 3 = 7$$, and times 4 that is 28. By lesson 5.9 the sum must be minus the coefficient of $$x^2$$, which is 0, and the product must be minus the constant term of $$x^3 - 9x - 28$$, which is 28.

**Check.** $$4^3 = 64$$ and $$9 \cdot 4 + 28 = 64$$. D is positive, and the cubic has one real solution and a mirror pair, as the table in "Where the formula comes from" says.

**Answer:** (a) $$D = 169$$ and $$x = 4$$. (b) $$-2 \pm \sqrt{3}\,i$$. (c) Sum 0 and product 28.

</details>

**4.** Take the equation $$x^3 = 30x + 36$$.

- (a) Find D, and write down what the formula gives.
- (b) Show that $$3 + i$$ is a cube root of $$18 + 26i$$. Which number goes with it as the second cube root, and why is this the right pair?
- (c) Find the solution that the formula gives, and test it.
- (d) Find the other two solutions. How many of the three are real?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$p = 30$$ and $$q = 36$$, so $$D = 18^2 - 10^3 = 324 - 1000 = -676$$ and $$\sqrt{D} = 26i$$. The formula gives

$$x = \sqrt[3]{18 + 26i} + \sqrt[3]{18 - 26i}$$

(b) $$(3 + i)^2 = 9 + 6i - 1 = 8 + 6i$$, and $$(8 + 6i)(3 + i) = 24 + 8i + 18i + 6i^2 = 18 + 26i$$. The mirror number $$3 - i$$ is a cube root of $$18 - 26i$$. The pair is right because its product is $$(3 + i)(3 - i) = 9 + 1 = 10$$, which is $$\tfrac{p}{3}$$.

(c) $$x = (3 + i) + (3 - i) = 6$$. Test: $$6^3 = 216$$ and $$30 \cdot 6 + 36 = 216$$.

(d) $$x^3 - 30x - 36 = (x - 6)(x^2 + 6x + 6)$$, and the quadratic gives $$x = -3 \pm \sqrt{3}$$, which is −1.268 or −4.732. All three solutions are real.

**Check.** The three solutions add up to $$6 - 3 - 3 = 0$$. D is negative, so three different real solutions were to be expected.

**Answer:** (a) $$D = -676$$. (b) $$3 - i$$, because the product of the pair is $$10 = \tfrac{p}{3}$$. (c) $$x = 6$$. (d) $$-3 \pm \sqrt{3}$$, and all three are real.

</details>

### In the wild

**5.** The tank of lesson 3.6 has the shape of a ball with a radius of 1 m. Its gauge reports that the tank is 12.3904% full.

- (a) Set up the equation for the depth h of the liquid, and bring it to the form $$y^3 = py + q$$.
- (b) Find D. One of the cube roots that the formula needs is $$-0.28 + 0.96\,i$$. Check that, and find the depth.
- (c) On another day the gauge reports 87.6096%. Find the depth without solving another cubic.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{h^2\,(3 - h)}{4} = 0.123904$$, so $$h^3 - 3h^2 + 0.495616 = 0$$. With $$h = y + 1$$, as in the opening, this is $$y^3 = 3y + (2 - 4 \cdot 0.123904)$$:

$$y^3 = 3y + 1.504384$$

(b) $$\tfrac{q}{2} = 0.752192$$ and $$D = 0.565793 - 1 = -0.434207$$, so $$\sqrt{D} = 0.658944\,i$$. Cube the offered number:

$$\begin{aligned} &(-0.28 + 0.96\,i)^2 \\[4pt] &\quad = 0.0784 - 0.5376\,i - 0.9216 \\[4pt] &\quad = -0.8432 - 0.5376\,i \\[4pt] &(-0.8432 - 0.5376\,i)(-0.28 + 0.96\,i) \\[4pt] &\quad = 0.236096 - 0.809472\,i + 0.150528\,i \\[4pt] &\quad {} + 0.516096 \\[4pt] &\quad = 0.752192 - 0.658944\,i \end{aligned}$$

That is $$\tfrac{q}{2} - \sqrt{D}$$. Its mirror number $$-0.28 - 0.96\,i$$ is a cube root of $$\tfrac{q}{2} + \sqrt{D}$$, and the product of the pair is $$0.0784 + 0.9216 = 1 = \tfrac{p}{3}$$. So

$$\begin{aligned} &y = (-0.28 + 0.96\,i) + (-0.28 - 0.96\,i) \\[4pt] &\quad = -0.56 \\[4pt] &\text{and}\quad h = 0.44 \end{aligned}$$

The liquid stands 0.44 m deep.

(c) A tank that is 87.6096% full is 12.3904% empty, and the empty part at the top has the same shape as the liquid of part (b), upside down. It is 0.44 m high. So the depth is $$2 - 0.44 = 1.56$$ m. This is the ball of Example 1.

**Check.** $$\tfrac{0.44^2 \cdot 2.56}{4} = \tfrac{0.1936 \cdot 2.56}{4} = 0.123904$$. The depth is less than a quarter of the height for an eighth of the volume, which fits lesson 3.6: the bottom of a ball holds little.

**Answer:** (a) $$y^3 = 3y + 1.504384$$. (b) $$D = -0.434207$$, and the depth is 0.44 m. (c) 1.56 m.

</details>

**6.** A car drives at 20 m/s when a fallen tree comes into view, 45 m ahead. The driver brakes at once, and the car loses 5 m/s of speed in every second. After t seconds of braking it has covered $$20t - 2.5\,t^2$$ metres.

- (a) Solve the equation for the moment at which the car reaches the tree.
- (b) What do the solutions say? Read the real part and the imaginary part as in Example 2.
- (c) From which distance would the car just touch the tree?
- (d) Suppose the tree is 30 m ahead. Solve again, and say what each solution means.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$20t - 2.5\,t^2 = 45$$ gives $$t^2 - 8t + 18 = 0$$, and

$$t = \frac{8 \pm \sqrt{64 - 72}}{2} = 4 \pm \sqrt{2}\,i$$

(b) The times are complex, so the car never reaches the tree. The gap is $$45 - 20t + 2.5\,t^2 = 2.5\,\big((t - 4)^2 + 2\big)$$. The real part, 4, is the moment at which the gap is smallest, and the imaginary part gives that gap: $$2.5 \cdot \left(\sqrt{2}\right)^2 = 5$$ m. After 4 s the speed is $$20 - 5 \cdot 4 = 0$$. So the car stands still after 4 s, with 5 m to spare.

(c) The two solutions meet when the discriminant is zero. For a distance d the equation is $$t^2 - 8t + \tfrac{d}{2.5} = 0$$, and $$64 - \tfrac{4d}{2.5} = 0$$ gives $$d = 40$$ m.

(d) $$t^2 - 8t + 12 = 0$$ has the solutions $$t = 2$$ and $$t = 6$$. The car hits the tree after 2 s, at a speed of $$20 - 10 = 10$$ m/s. The solution 6 belongs to a car that passes through the tree, stops after 4 s and rolls backwards, which the formula describes and the road does not.

**Check.** The braking distance from 20 m/s is $$20 \cdot 4 - 2.5 \cdot 16 = 40$$ m, which agrees with (c), and $$45 - 40 = 5$$ m agrees with (b). For (a), the sum of the solutions is 8 and their product is $$16 + 2 = 18$$.

**Answer:** (a) $$t = 4 \pm \sqrt{2}\,i$$. (b) The car stops after 4 s, 5 m before the tree. (c) 40 m. (d) It hits the tree after 2 s, and the solution 6 s has no meaning on the road.

</details>

**7.** Find the mistake in each line, and give the right result.

- (a) $$1 = \sqrt{1} = \sqrt{(-1)(-1)} = \sqrt{-1}\cdot\sqrt{-1} = i \cdot i = -1$$
- (b) "$$x^2 + 4 = 0$$, so $$x = \sqrt{-4} = 2i$$ is the solution."
- (c) $$(2 + 3i)^2 = 4 + 9i^2 = -5$$
- (d) "For $$x^3 = 15x + 4$$ the number D is −121. It is negative, so the equation has no real solution."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The third equals sign is wrong. The rule $$\sqrt{ab} = \sqrt{a}\,\sqrt{b}$$ holds for positive numbers, and it fails when both are negative. Everything before that sign is 1, and everything after it is −1.

(b) One solution is missing. $$(-2i)^2 = 4i^2 = -4$$ as well, so the solutions are $$2i$$ and $$-2i$$.

(c) The middle term is missing. $$(2 + 3i)^2 = 4 + 12i + 9i^2 = -5 + 12i$$.

(d) The rule for quadratics was used on a cubic. A cubic always has a real solution, and a negative D means that it has three. Here they are 4, $$-2 + \sqrt{3}$$ and $$-2 - \sqrt{3}$$.

**Check.** For (c), multiply out $$(2 + 3i)(2 + 3i) = 4 + 6i + 6i + 9i^2$$, which has two middle terms. For (d), $$4^3 = 64 = 15 \cdot 4 + 4$$.

**Answer:** (a) The step $$\sqrt{(-1)(-1)} = \sqrt{-1}\cdot\sqrt{-1}$$. (b) The solutions are $$\pm 2i$$. (c) $$-5 + 12i$$. (d) It has three real solutions.

</details>

**8.** A crate has the inner sides x, $$x + 3$$ and $$x + 6$$, measured in decimetres, and it has to hold 10 litres. One litre is one cubic decimetre.

- (a) Set up the equation, and remove the square term with $$x = y - 3$$.
- (b) Find D and write down what the formula gives.
- (c) Show that $$-1 + \sqrt{2}\,i$$ is a cube root of $$5 + \sqrt{2}\,i$$, and find the solution that the formula gives with it. Is it the side of a crate?
- (d) Find the other solutions, and answer the question.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x\,(x + 3)(x + 6) = 10$$. With $$x = y - 3$$ the three sides are $$y - 3$$, y and $$y + 3$$, and $$(y - 3)(y + 3)\,y = y^3 - 9y$$. So

$$y^3 = 9y + 10$$

(b) $$p = 9$$ and $$q = 10$$, so $$D = 25 - 27 = -2$$ and $$\sqrt{D} = \sqrt{2}\,i$$. The formula gives

$$y = \sqrt[3]{5 + \sqrt{2}\,i} + \sqrt[3]{5 - \sqrt{2}\,i}$$

(c) $$\left(-1 + \sqrt{2}\,i\right)^2 = 1 - 2\sqrt{2}\,i - 2 = -1 - 2\sqrt{2}\,i$$, and

$$\begin{aligned} &\left(-1 - 2\sqrt{2}\,i\right)\left(-1 + \sqrt{2}\,i\right) \\[4pt] &\quad = 1 - \sqrt{2}\,i + 2\sqrt{2}\,i - 4i^2 = 5 + \sqrt{2}\,i \end{aligned}$$

The mirror number is a cube root of $$5 - \sqrt{2}\,i$$, and the product of the pair is $$1 + 2 = 3 = \tfrac{p}{3}$$. So $$y = -2$$ and $$x = -5$$. A side of −5 dm is not the side of a crate.

(d) Divide by $$y + 2$$: $$y^3 - 9y - 10 = (y + 2)(y^2 - 2y - 5)$$, and the quadratic gives $$y = 1 \pm \sqrt{6}$$, which is 3.449 or −1.449. Then x is 0.449 or −4.449. Only one of the three solutions is positive. The crate has the sides 0.449 dm, 3.449 dm and 6.449 dm.

**Check.** $$0.449 \cdot 3.449 \cdot 6.449 = 9.99$$, which is 10 up to the rounding of the sides. The formula was correct and still gave a solution that the situation cannot use. With a negative D there are three real solutions, and all three have to be looked at.

**Answer:** (a) $$y^3 = 9y + 10$$. (b) $$D = -2$$. (c) $$y = -2$$ and $$x = -5$$, which is not a side. (d) $$x = \sqrt{6} - 2 = 0.449$$ dm.

</details>

**9.** In the programming language Python, the line `print((-8) ** (1 / 3))` asks for the cube root of −8. It prints

```text
(1.0000000000000002+1.7320508075688772j)
```

Python writes j for i. The decimals are $$\sqrt{3}$$, up to the rounding of the machine, so the program says that the cube root of −8 is $$1 + \sqrt{3}\,i$$.

- (a) Is that a cube root of −8? Check by cubing.
- (b) Find all solutions of $$x^3 = -8$$.
- (c) A programmer codes the formula for $$x^3 = -6x + 20$$ of Step 3 with this operation. The program takes $$\sqrt[3]{20.3923} = 2.7321$$, and for $$\sqrt[3]{-0.3923}$$ it takes $$0.3660 + 0.6340\,i$$. The sum is not a solution. What went wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\left(1 + \sqrt{3}\,i\right)^2 = 1 + 2\sqrt{3}\,i - 3 = -2 + 2\sqrt{3}\,i$$, and

$$\begin{aligned} &\left(-2 + 2\sqrt{3}\,i\right)\left(1 + \sqrt{3}\,i\right) \\[4pt] &\quad = -2 - 2\sqrt{3}\,i + 2\sqrt{3}\,i + 6i^2 = -8 \end{aligned}$$

So it is a cube root of −8, and so is −2.

(b) $$x^3 + 8 = (x + 2)(x^2 - 2x + 4)$$, and the quadratic gives $$x = 1 \pm \sqrt{3}\,i$$. The equation has three solutions: −2, $$1 + \sqrt{3}\,i$$ and $$1 - \sqrt{3}\,i$$. Among the complex numbers, −8 has three cube roots, and the program returns one that is not real.

(c) Both numbers are cube roots of the right numbers. The condition that was lost is the product of the pair, which has to be $$\tfrac{p}{3} = -2$$. The pair of Step 3 has it: $$(1 + \sqrt{3})(1 - \sqrt{3}) = 1 - 3 = -2$$. The program's pair has the product

$$2.7321 \cdot (0.3660 + 0.6340\,i) = 1.000 + 1.732\,i$$

So its sum $$3.0981 + 0.6340\,i$$ solves nothing. The second cube root has to be the real one, −0.7321.

**Check.** The three cube roots of −8 add up to $$-2 + 1 + 1 = 0$$, as the zeros of $$x^3 + 8$$ must, because it has no square term. For (c), the right pair gives $$2.7321 - 0.7321 = 2$$.

**Answer:** (a) Yes. (b) −2 and $$1 \pm \sqrt{3}\,i$$. (c) The two cube roots do not have the product $$\tfrac{p}{3} = -2$$. The second one must be −0.7321.

</details>

### Stretch

**10.** An angle of 60° cannot be divided into three equal parts with a ruler and a pair of compasses. This problem shows the equation behind that fact.

- (a) Use $$\cos 3\theta = 4\cos^3\theta - 3\cos\theta$$ with $$\theta = 20°$$ to show that $$x = 2\cos 20°$$ solves $$x^3 = 3x + 1$$.
- (b) Find D, and write down what the formula gives.
- (c) Find all three solutions with the cosine route, to four decimals, and add them.
- (d) Does the equation have a rational solution? What does Wantzel's result then say about $$\cos 20°$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With $$c = \cos 20°$$, the identity says $$4c^3 - 3c = \cos 60° = \tfrac{1}{2}$$. Multiply by 2: $$8c^3 - 6c = 1$$. With $$x = 2c$$ this is $$x^3 - 3x = 1$$.

(b) $$p = 3$$ and $$q = 1$$, so $$D = \tfrac{1}{4} - 1 = -\tfrac{3}{4}$$ and $$\sqrt{D} = \tfrac{\sqrt{3}}{2}\,i$$. The formula gives

$$x = \sqrt[3]{\tfrac{1}{2} + \tfrac{\sqrt{3}}{2}\,i} + \sqrt[3]{\tfrac{1}{2} - \tfrac{\sqrt{3}}{2}\,i}$$

(c) With $$x = 2\cos\theta$$ the equation is $$2\cos 3\theta = 1$$, so $$3\theta = 60° + 360°\,k$$, and θ is 20°, 140° or 260°.

$$\begin{aligned} 2\cos 20° &= 1.8794 \\[4pt] 2\cos 140° &= -1.5321 \\[4pt] 2\cos 260° &= -0.3473 \end{aligned}$$

Their sum is $$1.8794 - 1.5321 - 0.3473 = 0$$.

(d) By lesson 5.9 a rational solution of $$x^3 - 3x - 1 = 0$$ would have to be 1 or −1. But $$1 - 3 - 1 = -3$$ and $$-1 + 3 - 1 = 1$$. So there is none. The equation has three real solutions and no rational one, and by Wantzel's result none of them can be written with real roots. So $$\cos 20°$$ cannot be written with whole numbers, the four operations and real roots, although $$\cos 60°$$ is simply one half.

**Check.** $$1.8794^3 - 3 \cdot 1.8794 = 6.6383 - 5.6382 = 1.0001$$, which is 1 up to the rounding. The sum of the solutions is 0, as it must be without a square term.

**Answer:** (b) $$D = -\tfrac{3}{4}$$. (c) 1.8794, −1.5321 and −0.3473, with the sum 0. (d) No, and so $$\cos 20°$$ cannot be written with real roots.

</details>

**11.** Does the square root of i need yet another kind of number? Find out.

- (a) Find all complex numbers $$z = a + bi$$ with $$z^2 = i$$. Square z, and compare real and imaginary parts.
- (b) Find all complex numbers with $$z^2 = -5 + 12i$$.
- (c) Check that $$-i$$ is a cube root of i.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(a + bi)^2 = a^2 - b^2 + 2ab\,i$$. This is equal to $$0 + 1 \cdot i$$ when

$$a^2 - b^2 = 0 \qquad\text{and}\qquad 2ab = 1$$

The first equation gives $$b = a$$ or $$b = -a$$. With $$b = -a$$ the second would read $$-2a^2 = 1$$, which no real a satisfies. With $$b = a$$ it reads $$2a^2 = 1$$, so $$a = \pm\tfrac{1}{\sqrt{2}}$$. The two square roots of i are

$$z = \frac{1 + i}{\sqrt{2}} \qquad\text{and}\qquad z = -\frac{1 + i}{\sqrt{2}}$$

(b) Now $$a^2 - b^2 = -5$$ and $$2ab = 12$$. Put $$b = \tfrac{6}{a}$$ into the first equation and multiply by $$a^2$$:

$$a^4 + 5a^2 - 36 = 0 \qquad\text{so}\qquad (a^2 - 4)(a^2 + 9) = 0$$

The number a is real, so $$a^2 = 4$$. Then $$a = 2$$ with $$b = 3$$, or $$a = -2$$ with $$b = -3$$. The two square roots are $$2 + 3i$$ and $$-2 - 3i$$.

(c) $$(-i)^3 = -i^3 = -(-i) = i$$.

**Check.** For (a), $$\left(\tfrac{1 + i}{\sqrt{2}}\right)^2 = \tfrac{2i}{2} = i$$, by problem 1 (g). For (b), $$(2 + 3i)^2 = 4 + 12i - 9 = -5 + 12i$$. In both cases the roots are ordinary complex numbers. No new kind of number was needed.

**Answer:** (a) $$\pm\tfrac{1 + i}{\sqrt{2}}$$. (b) $$\pm(2 + 3i)$$. (c) $$(-i)^3 = i$$.

</details>

**12.** Three short proofs.

- (a) Show that the sum and the product of a mirror pair $$a + bi$$ and $$a - bi$$ are real, and write down the quadratic equation with real coefficients that has the pair as its solutions.
- (b) Show: if $$(a + bi)^3 = A + Bi$$, then $$(a - bi)^3 = A - Bi$$. What does that mean for the two cube roots in the formula when D is negative?
- (c) For the floating ball of density s, show that $$D = -4s\,(1 - s)$$. For which densities is D zero, and what does the ball do then?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sum is $$2a$$. The product is $$a^2 - (bi)^2 = a^2 + b^2$$. Both are real. Two numbers with the sum $$2a$$ and the product $$a^2 + b^2$$ are the solutions of

$$x^2 - 2a\,x + (a^2 + b^2) = 0$$

(b) By Step 5, $$(a + bi)^3 = (a^3 - 3ab^2) + (3a^2b - b^3)\,i$$. Replace b by −b. The first bracket contains b only as $$b^2$$ and does not change. In the second bracket every term has an odd power of b, so it changes its sign. So the cube of the mirror number is the mirror number of the cube.

When D is negative, the two numbers under the cube roots are a mirror pair, $$\tfrac{q}{2} \pm \sqrt{-D}\,i$$. If $$a + bi$$ is a cube root of the first, then $$a - bi$$ is a cube root of the second. By (a) their sum $$2a$$ is real. Their product $$a^2 + b^2$$ is a positive real number whose cube is $$\left(\tfrac{q}{2}\right)^2 - D = \left(\tfrac{p}{3}\right)^3$$, so the product is $$\tfrac{p}{3}$$, as the formula requires. The imaginary parts always cancel.

(c) The equation is $$y^3 = 3y + (2 - 4s)$$, so $$\tfrac{q}{2} = 1 - 2s$$ and $$\tfrac{p}{3} = 1$$:

$$\begin{aligned} D &= (1 - 2s)^2 - 1 \\[4pt] &= 1 - 4s + 4s^2 - 1 \\[4pt] &= -4s\,(1 - s) \end{aligned}$$

D is zero for $$s = 0$$ and for $$s = 1$$. For $$s = 0$$ the equation $$y^3 = 3y + 2$$ is $$(y + 1)^2 (y - 2) = 0$$, with the double solution $$y = -1$$: the ball weighs nothing and touches the water at its lowest point. For $$s = 1$$ the equation $$y^3 = 3y - 2$$ is $$(y - 1)^2 (y + 2) = 0$$, with the double solution $$y = 1$$: the ball is as heavy as water and floats just under the surface. Between the two, D is negative.

**Check.** For (b), Bombelli's numbers: $$(2 + i)^3 = 2 + 11i$$ and $$(2 - i)^3 = 2 - 11i$$, with the product $$(2 + i)(2 - i) = 5 = \tfrac{15}{3}$$. For (c), $$s = 0.6$$ gives $$-4 \cdot 0.6 \cdot 0.4 = -0.96$$, as in the opening.

**Answer:** (a) Sum $$2a$$, product $$a^2 + b^2$$, equation $$x^2 - 2a\,x + (a^2 + b^2) = 0$$. (b) The two cube roots can be taken as a mirror pair, so their sum is real. (c) D is zero for $$s = 0$$ and $$s = 1$$, where the ball just touches the surface from above or from below.

</details>

**13.** Some of these questions have one answer, some have two, and one has none. Say which, and give the answers.

- (a) The equation $$x^2 + bx + c = 0$$ has real coefficients, and $$2 - 3i$$ is one of its solutions. Find b and c.
- (b) A number z satisfies $$z^2 = -16$$. What is $$z^3$$? What is $$z^4$$?
- (c) A cubic with real coefficients has the solutions 1 and $$2 + i$$. What is the third solution?
- (d) Which is larger, $$3 + 2i$$ or $$1 + 5i$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) One answer. The coefficients are real and one solution is not, so the two solutions are a mirror pair, and the other one is $$2 + 3i$$. Their sum is 4 and their product is $$4 + 9 = 13$$. So $$b = -4$$ and $$c = 13$$.

(b) Two answers for the cube and one for the fourth power. z is $$4i$$ or $$-4i$$. Then $$z^3 = 64\,i^3 = -64i$$ or $$z^3 = -64\,i^3 = 64i$$. In both cases $$z^4 = (z^2)^2 = 256$$.

(c) One answer. Dividing the cubic by $$x - 1$$ leaves a quadratic with real coefficients. $$2 + i$$ is a solution of it, and so is its mirror number. The third solution is $$2 - i$$.

(d) No answer. Complex numbers have no order. The two numbers are different, and that is all that can be said with "larger" and "smaller". Lesson 7.3 gives every complex number a size, its distance from zero, and sizes can be compared.

**Check.** For (a), put in $$2 - 3i$$: its square is $$4 - 12i - 9 = -5 - 12i$$, and $$(-5 - 12i) - 4\,(2 - 3i) + 13 = 0$$. For (c), the cubic is $$(x - 1)(x^2 - 4x + 5)$$, and $$(2 + i)^2 - 4\,(2 + i) + 5 = 3 + 4i - 8 - 4i + 5 = 0$$.

**Answer:** (a) $$b = -4$$ and $$c = 13$$. (b) $$z^3$$ is $$64i$$ or $$-64i$$, and $$z^4 = 256$$. (c) $$2 - i$$. (d) The question has no answer.

</details>

## In a paper

J. Kopp, "Efficient numerical diagonalization of Hermitian 3 × 3 matrices", International Journal of Modern Physics C, volume 19, 2008.

Many calculations in physics start from a square table of nine numbers, a matrix, and need three special numbers that belong to it. Stage 12 explains what they are. The paper names two uses: the axes around which a solid body spins freely, and the author's own work, the way neutrinos change their kind as they pass through matter. Its first sentence reads:

> A very common problem in science is the numerical diagonalization of symmetric or hermitian 3×3 matrices.

A program may need these three numbers for millions of tables, so speed counts. The three numbers are the solutions of a cubic equation, and for the tables in question the paper recalls that this cubic "must have three real roots". So apart from ties this is the irreducible case, every single time, and the fastest method that the paper tests is the formula of this lesson.

The paper first brings its cubic to the form $$x^3 - 3x = t$$, its equation (25). That is the equation of the floating ball, with $$t = 2 - 4s$$. Then it says:

> It is easy to check that a solution to Eq. (25) is then given by

$$x = \frac{1}{u} + u \qquad\text{with}\qquad u = \sqrt[3]{\frac{t}{2} \pm \sqrt{\frac{t^2}{4} - 1}}$$

Check it, as the sentence invites. This is the sum of two parts, $$u + v$$, with $$v = \tfrac{1}{u}$$, so that $$uv = 1$$. The line of "Where the formula comes from" gives

$$\begin{aligned} &\left(u + \tfrac{1}{u}\right)^3 = u^3 + \tfrac{1}{u^3} + 3\left(u + \tfrac{1}{u}\right) \\[4pt] &\text{so}\quad x^3 - 3x = u^3 + \frac{1}{u^3} \end{aligned}$$

This has to be t. Multiply $$u^3 + \tfrac{1}{u^3} = t$$ by $$u^3$$, and a quadratic for $$u^3$$ appears: $$(u^3)^2 - t\,u^3 + 1 = 0$$. Its solutions are $$\tfrac{t}{2} \pm \sqrt{\tfrac{t^2}{4} - 1}$$. The paper's two lines are the formula of 1545 for $$p = 3$$.

The next sentence is about how many values come out.

> There is a sixfold ambiguity in u (two choices for the sign of the square root and three solutions for the complex cube root), but it reduces to the expected threefold ambiguity in x.

Rebuild it for the ball of the opening, with $$t = -0.4$$. The two signs give $$u^3 = -0.2 + 0.9798\,i$$ or $$u^3 = -0.2 - 0.9798\,i$$. Each of them has three cube roots. Example 3 contains the three for the plus sign: the numbers $$\cos\theta + i\sin\theta$$ for its three angles.

| u | 1/u | x = u + 1/u |
| --- | --- | --- |
| 0.8305 + 0.5570 i | 0.8305 − 0.5570 i | 1.6611 |
| −0.8976 + 0.4408 i | −0.8976 − 0.4408 i | −1.7952 |
| 0.0671 − 0.9977 i | 0.0671 + 0.9977 i | 0.1341 |

For each of these numbers $$a^2 + b^2 = 1$$, so by problem 12 (a) the product of u and its mirror number is 1, and the mirror number is $$\tfrac{1}{u}$$. The three numbers in the middle column are the cube roots for the minus sign. Choosing the other sign only swaps u and $$\tfrac{1}{u}$$, and the sum stays the same. Six values of u form three pairs, and three values of x are left. They are the three solutions of Example 3.

Then the paper turns to speed:

> To achieve optimal performance, we would like to avoid complex arithmetic as far as possible.

It shows that t always lies between −2 and 2 for its tables, as $$2 - 4s$$ does for a ball that floats. Then it writes u with an angle φ and arrives at $$x = 2\cos\varphi$$ and the same with the angle moved by a third of a turn in each direction. That is the cosine route. So a program of 2008 for neutrinos does what Example 3 did by hand. It knows that the formula passes through complex numbers, and it walks the same path with cosines because they are quicker.

One more passage is worth reading, because it shows that a correct formula can still give a wrong number in a machine. The paper builds a table whose three numbers are about $$10^{40}$$, $$10^{20}$$ and 1, and reports:

> However, Cardano's method yields 10⁴⁰, 5 · 10¹⁹, and −5·10¹⁹.

The largest comes out right, and the other two are lost. The paper gives the reason in one estimate: the error of each result is about the machine's precision times the largest of the three numbers. A machine that keeps 16 digits has a precision of about $$10^{-16}$$, and

$$10^{-16} \cdot 10^{40} = 10^{24}$$

Both small numbers are far below that margin, so the formula cannot see them. It is the cancellation of [lesson 6.14](/math/trigonometry/small-angles/) on a grand scale: small results that are left over when huge, nearly equal numbers are subtracted. The paper's advice is to use the fast formula and to fall back on a slower method when the three numbers are of very different size.

## In code

Optional. Nothing later depends on it.

The program applies the formula to the floating ball without avoiding anything. It takes the square root of the negative number, takes a cube root of the complex result, and forms all three pairs. For every density it prints the three solutions, the one that is a depth, and whether the imaginary parts cancelled. The last lines run the formula for a ball that sinks.

```python
"""How deep does a ball float? The formula of 1545, with complex numbers."""
import cmath
import math

TURN = complex(-0.5, math.sqrt(3) / 2)  # a cube root of 1 that is not 1


def solutions(s):
    """The three solutions h of h^3 - 3h^2 + 4s = 0 for the density s."""
    half_q = 1 - 2 * s
    root = cmath.sqrt(half_q**2 - 1)  # the root that stops a calculator
    u = (half_q + root) ** (1 / 3)  # one of the three cube roots
    found = []
    for k in range(3):
        u_k = u * TURN**k  # the three cube roots, one after the other
        v_k = 1 / u_k  # the partner: u times v must be p / 3 = 1
        found.append(u_k + v_k + 1)  # y = u + v, and h = y + 1
    return found


def depth(s):
    """The solution that is a depth: between 0 and 2 radii."""
    for h in solutions(s):
        if abs(h.imag) < 1e-9 and 0 <= h.real <= 2:
            return h.real
    raise ValueError("this ball does not float")


if __name__ == "__main__":
    print("density   the three solutions         depth   imaginary")
    for s in (0.1, 0.3, 0.5, 0.6, 0.876096, 0.9):
        found = solutions(s)
        low, mid, high = sorted(h.real for h in found)
        gone = all(abs(h.imag) < 1e-9 for h in found)
        print(
            f"{s:<8}  {low:7.4f} {mid:7.4f} {high:7.4f}"
            f"   {depth(s):.4f}  {'cancels' if gone else 'stays'}"
        )
    print("a ball that sinks, density 1.2:")
    for h in solutions(1.2):
        print(f"  {h.real:7.4f} {round(h.imag, 4) + 0.0:+.4f}i")
```

```text
density   the three solutions         depth   imaginary
0.1       -0.3458  0.3916  2.9542   0.3916  cancels
0.3       -0.5790  0.7265  2.8525   0.7265  cancels
0.5       -0.7321  1.0000  2.7321   1.0000  cancels
0.6       -0.7952  1.1341  2.6611   1.1341  cancels
0.876096  -0.9428  1.5600  2.3828   1.5600  cancels
0.9       -0.9542  1.6084  2.3458   1.6084  cancels
a ball that sinks, density 1.2:
   2.0421 -0.5076i
  -1.0841 +0.0000i
   2.0421 +0.5076i
```

For every ball that floats there are three real solutions, and the middle one is the depth. The row for 0.6 holds the three numbers of Example 3, and the row for 0.876096 holds those of Example 1. For the ball that sinks, D is positive, and the formula gives one real solution and a mirror pair, as the table in "Where the formula comes from" says. The real one, −1.0841, is the $$y = -2.08$$ of the opening with 1 added.

**Your turn.** Write a function `depth_by_cosine(s)` that follows the cosine route of Example 3 and uses no complex number. Print both depths for a tank that is 10%, 20% and so on up to 90% full. Add a column that tests the symmetry of problem 5: the depths for s and for 1 − s should add up to 2.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def depth_by_cosine(s):
    """The depth without complex numbers: y = 2 cos t, cos 3t = 1 - 2s."""
    alpha = math.acos(1 - 2 * s)
    for k in range(3):
        h = 2 * math.cos((alpha + 2 * math.pi * k) / 3) + 1
        if 0 <= h <= 2:
            return h
    raise ValueError("this ball does not float")


print("full   formula  cosine   depth(s) + depth(1 - s)")
for percent in range(10, 100, 10):
    s = percent / 100
    both = depth(s) + depth(1 - s)
    print(
        f"{percent:3d}%   {depth(s):.4f}   {depth_by_cosine(s):.4f}"
        f"   {both:.4f}"
    )
```

```text
full   formula  cosine   depth(s) + depth(1 - s)
 10%   0.3916   0.3916   2.0000
 20%   0.5743   0.5743   2.0000
 30%   0.7265   0.7265   2.0000
 40%   0.8659   0.8659   2.0000
 50%   1.0000   1.0000   2.0000
 60%   1.1341   1.1341   2.0000
 70%   1.2735   1.2735   2.0000
 80%   1.4257   1.4257   2.0000
 90%   1.6084   1.6084   2.0000
```

The two columns agree in every digit shown. The formula with complex numbers and the route with cosines are the same calculation. The depth grows quickly at first and slowly in the middle: the first 10% of the volume fill 0.39 of a radius, and the step from 40% to 50% needs only 0.13. That is the shape of a ball, narrow at the bottom and wide in the middle.

</details>
