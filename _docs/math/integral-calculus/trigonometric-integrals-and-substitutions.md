---
title: "Trigonometric Integrals and Substitutions"
description: "The moon covers half of the sun, and a solar plant still gives 61 per cent of its power. The reason is an area under a root. You learn to see a root such as √(a² − x²) as the side of a right triangle, to give its angle a name, and to integrate the squares, powers and products of waves that remain. Then you find where a map ends, how long a tent pole must be, why the slow half of a turn decides how long it takes, and what a very wide neural network does with the angle between two inputs."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/integral-calculus/integration-by-parts/
  - /math/integral-calculus/substitution/
  - /math/trigonometry/angle-sums/
  - /math/trigonometry/tangent-and-reciprocal-functions/
next:
  - /math/integral-calculus/integrating-rational-functions/
---

## The problem

"Tomorrow at 11:20 the moon will cover half of the sun," writes a newspaper. The operator of a solar plant that gives 40 megawatts at this hour plans for 20 and orders the other 20 elsewhere. The next day is cloudless. At 11:20 the plant gives 24.4 megawatts.

The plant is not broken, and the newspaper is not wrong. Astronomers measure an eclipse by the *diameter*: half of it is covered. But light comes from an *area*.

Seen from here, sun and moon are two discs of nearly the same size. Take the radius of each as 1. If the moon has moved in over half of the diameter, then the two centres are one radius apart. The covered part is a lens between two arcs. Measure x from the centre of the sun towards the centre of the moon. By symmetry the line x = ½ cuts the lens into two equal caps. The right one is a piece of the sun. It reaches from x = ½ to the edge of the sun at x = 1, and at each x from the lower arc −√(1 − x²) up to the upper arc √(1 − x²). So a cap is twice the area under the arc, and the whole covered area is

$$A = 4\int_{1/2}^1 \sqrt{1 - x^2}\,dx$$

{% include figure.html name="tr-eclipse" caption="The sun and the moon when half of the diameter is covered. The lens consists of two equal caps, and a cap is twice the area under an arc." %}

And now you are stuck. The table has 1/√(1 − x²) but not the root itself. For a substitution an x would have to stand in front. You could draw the arc on squared paper and count. But the next eclipse will have other numbers, and roots of this kind stand in thousands of formulas: wherever a distance is calculated with Pythagoras.

And that is the way out. A root like this *comes from* a right triangle. So put the triangle back.

## Building the idea

### Step 1: Give the angle a name

Take a point on the arc. Its distance from the centre is 1. Across it is x, and its height is √(1 − x²). These are the three sides of a right triangle. Let θ be the angle between the radius and the *vertical*. Then

$$x = \sin\theta \qquad\qquad \sqrt{1 - x^2} = \cos\theta$$

The root is gone. It was a side of the triangle all the time, and with the angle as the ruler this side has a simple name. By [lesson 10.5](/math/integral-calculus/substitution/) the ruler needs its width and its limits. dx = cos θ dθ. And x = ½ is θ = π/6, x = 1 is θ = π/2. So

$$\int_{1/2}^1 \sqrt{1 - x^2}\,dx = \int_{\pi/6}^{\pi/2} \cos\theta \cdot \cos\theta\,d\theta$$

This is called a **trigonometric substitution**. It exchanges a root for a square of a wave. Is that better?

### Step 2: The square of a wave

It is, because waves have something that roots do not have: their squares are waves again. [Lesson 6.8](/math/trigonometry/angle-sums/) found

$$\begin{aligned} \cos^2\theta &= \tfrac12\,(1 + \cos 2\theta) \\[4pt] \sin^2\theta &= \tfrac12\,(1 - \cos 2\theta) \end{aligned}$$

You can see why without a formula. cos² and sin² have the same shape, one is the other moved by a quarter turn, and together they are always 1. So each of them swings around ½, and it swings twice in a full turn, because the square makes hills out of the valleys.

{% include figure.html name="tr-squares" caption="The squares of cosine and sine. Together they are 1 at every place. Each one swings around one half, twice in a turn." %}

This "around ½" is worth a lot by itself. *Over full periods the mean of a squared wave is ½.* The power of an alternating current goes with the square of the voltage. That is why a socket whose voltage swings up to 325 volts heats like a battery of 325/√2 = 230 volts.

Now the integral is easy. A line stands inside the cosine:

$$\begin{aligned} \int \cos^2\theta\,d\theta &= \frac\theta2 + \frac{\sin 2\theta}{4} + C \\[4pt] &= \tfrac12\,(\theta + \sin\theta\cos\theta) + C \end{aligned}$$

(sin 2θ = 2 sin θ cos θ gave the last form, which is the useful one.) From π/6 to π/2:

$$\tfrac12\left(\tfrac\pi2 + 0\right) - \tfrac12\left(\tfrac\pi6 + \tfrac12 \cdot \tfrac{\sqrt3}{2}\right) = 0.3071$$

Four times this is 1.228. The whole sun has the area π. So 1.228/3.1416 = 39.1 per cent are covered, 60.9 per cent shine, and 0.609 · 40 is 24.4 megawatts. ✓

### Step 3: What the two terms mean

Go back to x. θ = arcsin x and cos θ = √(1 − x²), so from 0 to x

$$\int_0^x \sqrt{1 - s^2}\,ds = \tfrac12\arcsin x + \tfrac12\,x\sqrt{1 - x^2}$$

A formula with two terms wants to be seen as two pieces. The second is a triangle: base x, height √(1 − x²). The first is a sector of the circle with the angle θ, and a sector of the unit circle has the area ½θ. The strip under the arc *is* a sector and a triangle. You could have found the integral with a pair of compasses.

{% include figure.html name="tr-sector" caption="The area under the arc from 0 to x. A straight line from the centre cuts it into a sector and a triangle, and these are the two terms of the formula." %}

With a radius a everything grows by a²:

$$\begin{aligned} & \int \sqrt{a^2 - x^2}\,dx \\[4pt] &\quad = \frac{a^2}{2}\arcsin\frac xa + \frac x2\sqrt{a^2 - x^2} + C \end{aligned}$$

Now every eclipse is one line. If the share m of the diameter is covered, half of the distance between the centres is 1 − m, and that is where the caps begin:

| diameter covered | 25 % | 50 % | 75 % | 90 % |
| --- | --- | --- | --- | --- |
| area covered | 14 % | 39 % | 69 % | 87 % |

### Step 4: Powers and products of waves

Other roots will lead to cos³θ, sin²θ cos²θ and the like. There are only three cases.

**An odd power: keep one factor back.** It serves as the width of a new ruler. The even rest becomes the other wave, by sin² + cos² = 1:

$$\begin{aligned} \int \cos^3\theta\,d\theta &= \int (1 - \sin^2\theta)\,\cos\theta\,d\theta \\[4pt] &= \sin\theta - \tfrac13\sin^3\theta + C \end{aligned}$$

**Even powers only: halve them with Step 2, as often as needed.** cos⁴θ is the square of ½(1 + cos 2θ):

$$\begin{aligned} \cos^4\theta &= \tfrac14\,(1 + 2\cos 2\theta + \cos^2 2\theta) \\[4pt] &= \tfrac38 + \tfrac12\cos 2\theta + \tfrac18\cos 4\theta \end{aligned}$$

Each term is easy, and you can read off the mean: ⅜.

**Two waves with different frequencies: make a sum.** The formulas of Step 8 in lesson 6.8 turn sin 3θ cos θ into ½(sin 4θ + sin 2θ). A product of two different waves has the mean 0 over a common full period. Only a wave with its own likeness gives ½. Problem 9 makes a measuring instrument of this.

Tangents are at home here too: tan²θ = 1/cos²θ − 1, and 1/cos²θ is the derivative of tan θ.

### Step 5: Three roots, three triangles

There are only three ways to put a square under a root with another one.

- **√(a² − x²).** Under the root something is taken from a². So a is the longest side, the hypotenuse. x is one of the others and the root the third.
- **√(a² + x²).** The root itself is the hypotenuse. a and x are the two short sides.
- **√(x² − a²).** Now x is the hypotenuse, a and the root are the short sides.

Give the angle a name, and the root becomes a single function:

| root | put | root becomes |
| --- | --- | --- |
| √(a² − x²) | x = a sin θ | a cos θ |
| √(a² + x²) | x = a tan θ | a/cos θ |
| √(x² − a²) | x = a/cos θ | a tan θ |

{% include figure.html name="tr-triangles" caption="One triangle for each kind of root. Always ask first: which of the three sides is the longest?" %}

Do not learn the table. Draw the triangle, and read it off. The width dx comes from differentiating the middle column.

In the visual, choose one of the three roots and move x. On the left is the triangle. On the right the area under the root is cut into strips of *equal angle*. See how their widths change. At an end where the root rises or falls straight up and down, they become narrow by themselves.

{% include viz.html type="function-plot" family="triangle" caption="A root as the side of a triangle, and the area under it in strips of equal angle." %}

### Step 6: The way back

After integrating you have a function of θ. There are two ways home.

**With limits, do not go home.** Move the limits to the angle, as in Step 1, and put in numbers.

**Without limits, use the triangle.** Example:

$$\int \frac{dx}{x^2\sqrt{4 - x^2}}$$

2 is the hypotenuse. x = 2 sin θ, dx = 2 cos θ dθ, and the root is 2 cos θ. The two cosines cancel:

$$\begin{aligned} \int \frac{2\cos\theta\,d\theta}{4\sin^2\theta \cdot 2\cos\theta} &= \frac14\int\frac{d\theta}{\sin^2\theta} \\[4pt] &= -\frac14\,\frac{\cos\theta}{\sin\theta} + C \end{aligned}$$

Now look at the triangle. The sine is x/2 and the cosine is √(4 − x²)/2. So the quotient is √(4 − x²)/x, and the result is

$$-\frac{\sqrt{4 - x^2}}{4x} + C$$

No arcsine is left, although an angle was used on the way. That happens often. The angle was scaffolding.

### Step 7: One over cosine

A plus under the root leads to 1/cos θ, and this integral needs an idea. Somebody noticed that the functions 1/cos θ and tan θ produce each other: the derivative of tan θ is 1/cos²θ, and that of 1/cos θ is tan θ/cos θ. So take their *sum* w = 1/cos θ + tan θ. Its derivative is

$$w' = \frac{\tan\theta}{\cos\theta} + \frac{1}{\cos^2\theta} = \frac{1}{\cos\theta} \cdot w$$

The sum grows at the rate 1/cos θ, measured by itself. In other words, 1/cos θ = w′/w, and that is the derivative of a logarithm:

$$\int \frac{d\theta}{\cos\theta} = \ln\left\lvert\frac{1}{\cos\theta} + \tan\theta\right\rvert + C$$

With this you can redeem a debt. Problem 5 of lesson 10.5 showed a wrong way to $$\displaystyle\int\sqrt{1 + x^2}\,dx$$. Here is the right one. x = tan θ, the root is 1/cos θ, dx = dθ/cos²θ. So K = ∫ dθ/cos³θ is needed. By parts, with u = 1/cos θ and v = tan θ:

$$\begin{aligned} K &= \frac{\tan\theta}{\cos\theta} - \int \frac{\tan^2\theta}{\cos\theta}\,d\theta \\[4pt] &= \frac{\tan\theta}{\cos\theta} - K + \int \frac{d\theta}{\cos\theta} \end{aligned}$$

K has come back, as in Step 5 of [lesson 10.6](/math/integral-calculus/integration-by-parts/). Solve for K, and read x and the root off the triangle:

$$\begin{aligned} & \int \sqrt{1 + x^2}\,dx \\[4pt] &\quad = \tfrac12\,x\sqrt{1 + x^2} \\[4pt] &\qquad + \tfrac12\ln\bigl(x + \sqrt{1 + x^2}\bigr) + C \end{aligned}$$

You will need it whenever the length of a parabola is wanted, as in Example 2 below. (There is a shorter way for those who like [hyperbolic functions](/math/complex-numbers/hyperbolic-functions/). See below.)

### Step 8: Half the angle

What if sine and cosine stand in a denominator, as in 1/(5 + 3 cos θ)? No triangle is in sight, and no factor to keep back. As long as the function is a fraction of sines, cosines and numbers, without a root, there is a tool that always works: use as a ruler the tangent of *half* the angle, $$t = \tan\tfrac\theta2$$. Then

$$\begin{aligned} \cos\theta &= \frac{1 - t^2}{1 + t^2} \qquad \sin\theta = \frac{2t}{1 + t^2} \\[4pt] d\theta &= \frac{2\,dt}{1 + t^2} \end{aligned}$$

Everything becomes a fraction of polynomials in t. The waves are gone. For the example:

$$\begin{aligned} & \int \frac{d\theta}{5 + 3\cos\theta} \\[4pt] &\quad = \int \frac{2\,dt}{5(1 + t^2) + 3(1 - t^2)} \\[4pt] &\quad = \int \frac{dt}{4 + t^2} = \tfrac12\arctan\frac t2 + C \end{aligned}$$

From 0 to π/2, t runs from 0 to 1, and the value is ½ arctan ½ = 0.232. (Between 1/8 and 1/5 of π/2, so between 0.196 and 0.314 ✓.) This is the **half-angle substitution**. It is a heavy tool. Use it when nothing simpler works, and keep one thing in mind: at θ = 180° t is infinite. Example 3 is about somebody who forgot this.

### Step 9: Before the triangle, and after it

**Look before you draw.** $$\displaystyle\int x\sqrt{1 - x^2}\,dx$$ needs no triangle. The x in front is the derivative of the inside, up to a factor: −⅓$$(1-x^2)^{3/2}$$. One line.

**A line under the root belongs into the square.** In √(5 + 4x − x²) no triangle can be seen. Complete the square: 5 + 4x − x² = 9 − (x − 2)². With s = x − 2 it is √(9 − s²), and the hypotenuse is 3.

**And some roots stay.** $$\sqrt{1 - k^2\sin^2\theta}$$ looks as harmless as the others. The length of an ellipse leads to it, and one over it to the time that a pendulum needs. In the nineteenth century it was proved that neither has an antiderivative made of the functions of this track. Such an integral is called an **elliptic integral**. It has a value, but no formula. You can bound it (Problem 13), calculate it by adding strips (lesson 10.9), or be clever like Gauss (Problem 12).

## Where the formula comes from

**Why one may write √(cos²θ) = cos θ.** One may not, in general. A root is never negative, a cosine often is. The correct statement is $$\sqrt{\cos^2\theta} = \lvert\cos\theta\rvert$$. In a trigonometric substitution you choose the stretch of angles yourself. For x = a sin θ take θ from −90° to 90°. There every x between −a and a appears exactly once, and the cosine is nowhere negative. For x = a tan θ it is the same stretch. For x = a/cos θ with x ≥ a take 0° to 90°, where the tangent is not negative. So the absolute value may be dropped *because of the choice*, and not because of a rule.

**The root by parts.** To see that nothing depends on the triangle, take I = ∫ √(1 − x²) · 1 dx by parts. The bracket is x√(1 − x²), and what remains is ∫ x²/√(1 − x²) dx. Write x² = 1 − (1 − x²). Then the remaining integral is arcsin x − I. So I = x√(1 − x²) + arcsin x − I, and that is Step 3 again.

**The root with a plus, by hyperbolic functions.** cosh²u − sinh²u = 1. So with x = sinh u the root √(1 + x²) is cosh u, and dx = cosh u du. The square is halved as before, cosh²u = ½(1 + cosh 2u), and the integral is ½(u + sinh u cosh u). Lesson 7.8 found the way back, u = ln(x + √(1 + x²)). The formula of Step 7 stands there without 1/cos³.

**Half the angle, from a picture.** Take the unit circle and the point (−1, 0). Draw a line through it with the slope t. It meets the circle in a second point, (cos θ, sin θ). An angle at the edge of a circle is half of the angle at the centre over the same arc. So the slope is $$t = \tan\tfrac\theta2$$. Put the line y = t(x + 1) into x² + y² = 1. One solution is x = −1, and the other is x = (1 − t²)/(1 + t²). That is cos θ. The height is y = t(x + 1) = 2t/(1 + t²). And θ = 2 arctan t gives dθ = 2 dt/(1 + t²). When θ goes to 180°, the second point runs into the first, and the line becomes vertical.

{% include figure.html name="tr-half" caption="Every line through the point on the left meets the circle once more. Its slope is a number that names the second point, without sine and cosine." %}

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw a right triangle so that the root is one of its sides. The longest side is the one from which something is taken, or the root itself if a plus stands under it. Name an angle, read off x, the root and dx. Everything else is the square of a wave, and a squared wave swings around ½.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Where the map ends

On many maps of the world Greenland looks nearly as large as Africa, although fourteen of it would fit in. Problem 7 of [lesson 6.5](/math/trigonometry/tangent-and-reciprocal-functions/) explained it: Mercator's map stretches everything at the latitude φ by 1/cos φ, from east to west because it must, and from south to north by the same factor so that shapes stay right. That lesson could say how *strongly* the map stretches at a place. It could not say *where* a place is drawn.

**Asked.** A map of the world is 1 metre wide. How far above the equator are 30°, 60° and 80° drawn? At which latitude does a square map end, one that reaches half a metre up?

**Plan.** The equator is 2πR long and becomes 1 metre, so on the map R = 1/(2π) metres = 15.92 centimetres. A small step dφ to the north is R dφ long and is stretched by 1/cos φ. Add up all steps:

$$y = R\int_0^\varphi \frac{ds}{\cos s} = R\,\ln\left(\frac{1}{\cos\varphi} + \tan\varphi\right)$$

At 0 the logarithm is ln 1 = 0, and up to 90° everything is positive.

**Work.** For 60°: 1/cos 60° = 2 and tan 60° = 1.7321, and ln 3.7321 = 1.3170. Times 15.92 this is 21.0 centimetres.

| latitude | 30° | 60° | 80° |
| --- | --- | --- | --- |
| 1/cos φ + tan φ | 1.7321 | 3.7321 | 11.430 |
| logarithm | 0.5493 | 1.3170 | 2.4362 |
| height, cm | 8.7 | 21.0 | 38.8 |

For the square map y = 50 centimetres, so the logarithm has to be 50/15.92 = π. That leads to 1/cos φ + tan φ = e^π = 23.14. The two numbers are the hypotenuse and a side of a triangle whose other side is 1. If their sum is S, their difference is 1/S, because (1/cos φ)² − tan²φ = 1. So tan φ = ½(S − 1/S) = 11.55, and φ = 85.05°.

**Close.** That is why many maps in browsers end at 85.05° north and south. Nobody chose this number. It is the latitude at which the world becomes a square. Check 60° with coarse strips of 10°: 0.17453 times the sum of 1/cos φ at 5°, 15°, …, 55° is 1.3126, against 1.3170 ✓. In 1599 Edward Wright published a table for sailors that was made in just this way, by adding up 1/cos φ in small steps. The logarithm was not yet invented.

{% include figure.html name="tr-mercator" caption="Where the map draws each parallel of latitude. Equal steps on the globe become longer and longer steps on the map. A square map ends at 85.05 degrees." %}

### Example 2: Your move. A pole for a tent

You sew a tent. In the middle it is 1.2 metres high, on the ground 2.8 metres wide, and the pole bends into an arch that is close to a parabola, y = 1.2 − cx². Poles are sold by length.

- (a) Find c. How long is a small piece of the pole above dx? Write the length of the pole as an integral.
- (b) Give the slope a name, u, and show that the length is $$\tfrac{2.8}{2s}\left(s\sqrt{1 + s^2} + \ln\bigl(s + \sqrt{1 + s^2}\bigr)\right)$$ with s = 12/7.
- (c) How long must the pole be?
- (d) Builders of flat bridges use the rule: length = width · (1 + (8/3)(height/width)²). Try it. Where does it come from, and why is it no good for a tent?

<details class="check" markdown="1">
<summary>Part (a): a small piece</summary>

At x = 1.4 the height is 0: c = 1.2/1.96 = 0.6122. A small piece goes dx across and y′ dx down. By Pythagoras its length is √(1 + y′²) dx, with y′ = −2cx. So

$$L = 2\int_0^{1.4}\sqrt{1 + (2cx)^2}\,dx$$

</details>

<details class="check" markdown="1">
<summary>Part (b): the slope as the ruler</summary>

u = 2cx, dx = du/(2c). At the ground u = 2 · 1.2/1.4 = 12/7. That is s, four times the height over the width. So

$$L = \frac{2}{2c}\int_0^s \sqrt{1 + u^2}\,du$$

and 1/c = 1.96/1.2 = 1.4 · 2/s = 2.8/s. Step 7 has the integral, with the factor ½.

</details>

<details class="check" markdown="1">
<summary>Part (c): the length</summary>

√(1 + s²) = √(1 + 2.9388) = 1.9846. The bracket: 1.7143 · 1.9846 = 3.4022, and ln(3.6989) = 1.3080, together 4.7102. Times 2.8/3.4286 = 0.81667: L = 3.85 metres.

Two straight poles from the ground to the top would need 2√(1.4² + 1.2²) = 3.69 metres. An arch needs a little more ✓.

</details>

<details class="check" markdown="1">
<summary>Part (d): the rule for flat arches</summary>

The rule gives 2.8 · (1 + 2.6667 · 0.18367) = 4.17 metres, 32 centimetres too much. It comes from √(1 + u²) ≈ 1 + ½u², lesson 9.9. The mean of u² from 0 to s is s²/3, so L ≈ 2.8 · (1 + s²/6), and with s = 4 · height/width this is the rule. But the tangent rule is good only for small u. Here the slope goes up to 1.7. For a bridge with s = 0.3 the error is less than a tenth of a per cent.

</details>

### Example 3: Off the usual path. A turn that takes no time

A bucket hangs in a well 12 metres deep. Each turn of the crank lifts it by half a metre. Pushing the crank down is easy, pulling it up is not, and so the crank turns with the speed

$$\omega(\theta) = 2 + \cos\theta \quad\text{radians per second}$$

where θ is measured from the place at which it goes best. How long does it take to lift the bucket?

**Asked.** The time for one turn, $$T = \displaystyle\int_0^{2\pi}\frac{d\theta}{2 + \cos\theta}$$, and then the time for 24 turns.

**The wrong turn.** "The mean of 2 + cos θ is 2. So a turn takes 2π/2 = 3.14 seconds." A colleague is more careful and uses Step 8:

$$\int \frac{d\theta}{2 + \cos\theta} = \int \frac{2\,dt}{3 + t^2} = \frac{2}{\sqrt3}\arctan\frac{t}{\sqrt3}$$

At θ = 0, t = tan 0 = 0. At θ = 2π, t = tan π = 0. "So T is 0."

**How to notice.** The function lies between ⅓ and 1. So T lies between 2.09 and 6.28 seconds, and 0 is impossible. (The same estimate allows the 3.14. That answer needs a second look.)

**What went wrong.** The antiderivative is right *on each stretch without 180°*. At θ = 180° the ruler t runs off to +∞ and comes back from −∞. The antiderivative jumps there from +π/√3 to −π/√3, and the fundamental theorem does not reach across a jump. In lesson 10.5 you learned to cut where a ruler turns or breaks.

{% include figure.html name="tr-jump" caption="The time since the start of the turn. The formula with the half angle is right up to 180 degrees and falls back there. Whoever subtracts only the two ends gets 0." %}

**Work.** Cut at 180°. Both halves take the same time, by symmetry. In the first one t goes from 0 to ∞, and the arctangent goes to π/2:

$$T = 2 \cdot \frac{2}{\sqrt3} \cdot \frac\pi2 = \frac{2\pi}{\sqrt3} = 3.63 \text{ seconds}$$

24 turns take 87 seconds.

**Close.** Why is it more than 3.14? The mean of 2 + cos θ over the *angle* is 2. But the crank spends more *time* in the slow half. The mean speed that counts is 2π/3.63 = 1.73, and that is √3. It is the same as with a car that drives one half of the way slowly and the other half fast. Check with the four values at 0°, 90°, 180° and 270°: 1/3, 1/2, 1, 1/2 have the mean 0.583, times 2π that is 3.67 ✓. Do this also when a program gives you the antiderivative. Programs have fallen into this gap too.

## What people get wrong

**Forgetting the width.** "x = sin θ, so ∫ √(1 − x²) dx = ∫ cos θ dθ." **How to notice:** the area under the quarter circle comes out as 1 instead of 0.785. dx is cos θ dθ and not dθ.

**Keeping the old limits.** **How to notice:** an angle from 0 to 2 in a problem in which x went from 0 to 2.

**Dropping the absolute value.** **How to notice:** the integral of a root comes out as 0 or negative.

**Drawing the wrong triangle.** Somebody puts x = a sin θ into √(a² + x²) and gets a√(1 + sin²θ), which is worse than before. **How to notice:** the root does not disappear. Ask again which side is the longest.

**A triangle where a plain ruler would do.** **How to notice:** an x (or x³, x⁵) stands in front of the root. Try the inside first.

**Leaving the result in θ.** **How to notice:** the question had an x. Use the triangle.

**Half the angle across 180°.** **How to notice:** estimate with the smallest and the largest value of the function.

**A mean over the wrong thing.** The mean of 1/f is not 1 over the mean of f. **How to notice:** ask "mean per what?", as in lesson 10.5.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Powers and products. Say first which of the three cases of Step 4 it is.

- (a) $$\displaystyle\int \sin^2 3x\,dx$$
- (b) $$\displaystyle\int \sin^3 x\,dx$$
- (c) $$\displaystyle\int \sin^2 x\,\cos^3 x\,dx$$
- (d) $$\displaystyle\int \sin^2 x\,\cos^2 x\,dx$$
- (e) $$\displaystyle\int \tan^2 x\,dx$$
- (f) $$\displaystyle\int \cos 5x\,\cos 2x\,dx$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Even: ½(1 − cos 6x). So x/2 − (sin 6x)/12 + C.

(b) Odd: keep one sine back. ∫(1 − cos²x) sin x dx = −cos x + ⅓ cos³x + C.

(c) The cosine has the odd power, so keep one cosine: ∫ sin²x (1 − sin²x) cos x dx = ⅓ sin³x − ⅕ sin⁵x + C.

(d) Both even. sin x cos x = ½ sin 2x, so the product is ¼ sin²2x = ⅛(1 − cos 4x). That gives x/8 − (sin 4x)/32 + C.

(e) 1/cos²x − 1. So tan x − x + C.

(f) A product of two waves: ½(cos 3x + cos 7x). So (sin 3x)/6 + (sin 7x)/14 + C.

**Check.** Differentiate (b): sin x − cos²x sin x = sin x (1 − cos²x) = sin³x ✓. And the means: (a) has the term x/2, so the mean is ½. (d) has x/8, so the mean of sin²cos² is ⅛. (b), (c) and (f) have no term with x alone, so their means over full periods are 0.

**Answer:** (a) x/2 − (sin 6x)/12. (b) −cos x + ⅓ cos³x. (c) ⅓ sin³x − ⅕ sin⁵x. (d) x/8 − (sin 4x)/32. (e) tan x − x. (f) (sin 3x)/6 + (sin 7x)/14. Each with + C.

</details>

**2.** Draw the triangle, name the longest side, and integrate. Give the result in x.

- (a) $$\displaystyle\int \frac{dx}{\sqrt{16 - x^2}}$$
- (b) $$\displaystyle\int \sqrt{9 - x^2}\,dx$$
- (c) $$\displaystyle\int \frac{dx}{(x^2 + 4)^{3/2}}$$
- (d) $$\displaystyle\int \frac{dx}{\sqrt{x^2 + 9}}$$
- (e) $$\displaystyle\int \frac{dx}{x^2\sqrt{x^2 - 1}}$$ for x > 1

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 4 is the longest. x = 4 sin θ, dx = 4 cos θ dθ, the root is 4 cos θ. ∫ dθ = θ = arcsin(x/4) + C.

(b) 3 is the longest. 9 ∫cos²θ dθ = (9/2)(θ + sin θ cos θ) = (9/2) arcsin(x/3) + ½ x √(9 − x²) + C.

(c) The root is the longest. x = 2 tan θ, dx = 2 dθ/cos²θ, and the denominator is 8/cos³θ. ¼ ∫ cos θ dθ = ¼ sin θ. In the triangle the sine is x/√(x² + 4). So x/(4√(x² + 4)) + C.

(d) Again the root. x = 3 tan θ: ∫ dθ/cos θ = ln(1/cos θ + tan θ) = ln((√(x² + 9) + x)/3). The 3 only adds a constant: ln(x + √(x² + 9)) + C.

(e) x is the longest. x = 1/cos θ, dx = tan θ/cos θ dθ, the root is tan θ. ∫ cos θ dθ = sin θ = √(x² − 1)/x + C.

**Check.** (c) for very large x tends to ¼. So the whole area to the right of 0 under 1/$$(x^2+4)^{3/2}$$ is ¼. A rough look: the height is ⅛ at 0 and has fallen to a third of it at x = 2. ⅛ times 2 is ¼ ✓.

**Answer:** (a) arcsin(x/4). (b) (9/2) arcsin(x/3) + ½ x √(9 − x²). (c) x/(4√(x² + 4)). (d) ln(x + √(x² + 9)). (e) √(x² − 1)/x. Each with + C.

</details>

**3.** With limits. Two of these need no calculation at all.

- (a) $$\displaystyle\int_0^\pi \sin^2 x\,dx$$
- (b) $$\displaystyle\int_0^2 \sqrt{4 - x^2}\,dx$$
- (c) $$\displaystyle\int_0^1 \frac{dx}{(1 + x^2)^2}$$
- (d) $$\displaystyle\int_0^{\pi/2} \cos^4 x\,dx$$
- (e) $$\displaystyle\int_0^{2\pi} \sin 3x\,\sin 5x\,dx$$ and $$\displaystyle\int_0^{2\pi} \sin 3x\,\sin 3x\,dx$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From 0 to π is a full period of sin². Mean ½ times width π: π/2 = 1.571.

(b) A quarter of a circle with the radius 2: ¼ · 4π = π.

(c) x = tan θ: 1/(1 + x²)² = cos⁴θ and dx = dθ/cos²θ. So $$\displaystyle\int_0^{\pi/4}\cos^2\theta\,d\theta = \tfrac12\left(\tfrac\pi4 + \tfrac12\right) = 0.643$$.

(d) By Step 4 cos⁴ = ⅜ + ½ cos 2x + ⅛ cos 4x. From 0 to π/2 the wave cos 4x goes through a full period and cos 2x through half of one, from its top to its lowest point. Both give 0. (Half a period of a *sine* would not.) So ⅜ · π/2 = 0.589.

(e) The first is ½(cos 2x − cos 8x), and over full periods that is 0. The second is a squared wave: ½ · 2π = π.

**Check.** (c): the function falls from 1 to ¼ on a width of 1. An area of 0.64 is a mean height of 0.64 ✓.

**Answer:** (a) 1.571. (b) π. (c) 0.643. (d) 0.589. (e) 0 and π.

</details>

**4.** Look before you draw. In only one of these is a triangle the natural tool. Which one? Solve them all.

- (a) $$\displaystyle\int x^3\sqrt{1 - x^2}\,dx$$
- (b) $$\displaystyle\int \frac{dx}{\sqrt{6x - x^2}}$$
- (c) $$\displaystyle\int \frac{dx}{x^2 + 4x + 13}$$
- (d) $$\displaystyle\int \frac{\cos x}{1 + \sin^2 x}\,dx$$
- (e) $$\displaystyle\int \frac{\sqrt{x^2 - 25}}{x}\,dx$$ for x > 5

<details class="check" markdown="1">
<summary>Solution</summary>

(a) An odd power stands in front. u = 1 − x², x dx = −½ du, and the other x² is 1 − u: −½ ∫(1 − u)√u du = −⅓ $$u^{3/2}$$ + ⅕ $$u^{5/2}$$. So −⅓$$(1-x^2)^{3/2}$$ + ⅕$$(1-x^2)^{5/2}$$ + C.

(b) Complete the square: 6x − x² = 9 − (x − 3)². With s = (x − 3)/3 it is the table: arcsin((x − 3)/3) + C.

(c) (x + 2)² + 9. The table again: ⅓ arctan((x + 2)/3) + C.

(d) u = sin x: arctan(sin x) + C.

(e) This one. x is the longest side: x = 5/cos θ, the root is 5 tan θ, dx = 5 tan θ/cos θ dθ. So 5 ∫tan²θ dθ = 5 tan θ − 5θ. From the triangle: √(x² − 25) − 5 arccos(5/x) + C. (It can be done without a triangle, if you take the whole root as the ruler u. Then x dx = u du and dx/x = u du/(u² + 25), so there remains ∫ u²/(u² + 25) du = u − 5 arctan(u/5). In the triangle you see that this is the same angle.)

**Check.** (e) for large x: the function tends to 1, so the integral must grow like x. √(x² − 25) does, and the arccos stays below π/2 ✓.

**Answer:** (e) is the one for the triangle. (a) −⅓$$(1-x^2)^{3/2}$$ + ⅕$$(1-x^2)^{5/2}$$. (b) arcsin((x − 3)/3). (c) ⅓ arctan((x + 2)/3). (d) arctan(sin x). (e) √(x² − 25) − 5 arccos(5/x). Each with + C.

</details>

**5.** Five workings from a notebook. Which are right? Name the mistake in the others and correct it.

- (a) $$\displaystyle\int_0^{2\pi} \sqrt{1 - \cos^2 x}\,dx = \int_0^{2\pi} \sin x\,dx = 0$$
- (b) With x = 2 tan θ: $$\displaystyle\int_0^2 \frac{dx}{\sqrt{4 + x^2}} = \int_0^2 \frac{d\theta}{\cos\theta}$$
- (c) "One book gives ½ sin²x for ∫ sin x cos x dx, the second −½ cos²x and the third −¼ cos 2x. At most one can be right."
- (d) With x = 1/cos θ and x > 1: $$\displaystyle\int \frac{dx}{\sqrt{x^2 - 1}} = \int \frac{d\theta}{\cos\theta} = \ln\bigl(x + \sqrt{x^2 - 1}\bigr) + C$$
- (e) $$\displaystyle\int \sin^2 x\,dx = \tfrac13\sin^3 x + C$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Wrong. The root is $$\lvert\sin x\rvert$$. A positive function cannot have the integral 0. The right value is 2 · 2 = 4.

(b) Wrong limits. x = 2 is tan θ = 1, θ = π/4. $$\displaystyle\int_0^{\pi/4}\frac{d\theta}{\cos\theta} = \ln(\sqrt2 + 1) = 0.881$$. (With the limit 2 the integral would even run over 90°, where 1/cos θ is infinite.)

(c) All three are right. −½ cos²x = ½ sin²x − ½, and −¼ cos 2x = ½ sin²x − ¼. They differ by constants.

(d) Right. dx = tan θ/cos θ dθ, and the root is tan θ.

(e) Wrong. For the power rule a cos x would have to stand beside it as the width. Halve the square instead: ½(x − sin x cos x) + C.

**Check.** (e) by its derivative: ⅓ · 3 sin²x · cos x. The surplus cos x shows the mistake.

**Answer:** (d) is right, and so are all three results in (c). Only its last sentence is wrong. (a) 4. (b) 0.881. (e) ½(x − sin x cos x).

</details>

### In the wild

**6.** *A window under water.* An aquarium has a round window with the radius r = 0.3 metres. Its centre is h = 4 metres below the surface. At the depth z, water presses with 9,810 · z newtons on each square metre.

- (a) Cut the window into horizontal strips. At the height y above the centre a strip is how wide, and what is the pressure there? Write the force as an integral from −r to r.
- (b) Split the integral into two. One of them is 0. Why? What is the force?
- (c) The window hangs from a hinge at its top and has a latch at its lowest point. Pressure is greater further down. So take the moments about the hinge: each strip counts with its distance r − y. Which integral is new, and what is its value? Which force does the latch hold?
- (d) An apprentice says: "Half of the force on the hinge, half on the latch." How wrong is that? When would it be very wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Width 2√(r² − y²), pressure 9,810 (h − y):

$$F = 9{,}810\int_{-r}^{r} (h - y)\cdot 2\sqrt{r^2 - y^2}\,dy$$

{% include figure.html name="tr-window" caption="One strip of the window, and the pressure on it. The strips above the centre get less than the mean, those below get more by the same amount." %}

(b) The part with y is odd: what the upper half lacks, the lower half has too much. The rest is h times the area of the circle. F = 9,810 · 4 · π · 0.09 = 11,095 newtons, the weight of more than a tonne. *The force is the area times the pressure at the centre.*

(c) (h − y)(r − y) = hr − (h + r)y + y². The middle part gives 0 again. New is ∫ y² · 2√(r² − y²) dy. With y = r sin θ it is 2r⁴ ∫ sin²θ cos²θ dθ from −π/2 to π/2, and the mean of sin²cos² is ⅛ (Problem 1). So it is 2r⁴ · π/8 = πr⁴/4 = 0.006362. The moment is 9,810 · (4 · 0.3 · 0.28274 + 0.006362) = 3,391 newton metres. Divided by the distance 0.6 metres, the latch holds 5,651 newtons.

(d) Half would be 5,547. It is wrong by 2 per cent, on the unsafe side. The excess is r/(4h) of the half. If the window stood right below the surface, h = r, the latch would hold 25 per cent more than half.

**Check.** The force acts r²/(4h) = 5.6 millimetres below the centre. (300 + 5.6)/600 · 11,095 = 5,651 ✓.

**Answer:** (b) 11,095 newtons. (c) πr⁴/4, 5,651 newtons. (d) 2 per cent too little.

</details>

**7.** *How long should a light strip be?* A strip of lamps hangs a metres above a desk. A piece of the strip of the length dx shines like a small lamp with J dx candela. A lamp with that strength at the distance r gives J dx/r² lux on a surface that faces it. If the light comes in at a slant, this is multiplied by the cosine of the angle.

- (a) Take the point of the desk right below the middle of the strip. Show that a piece at the distance x from the middle gives $$\tfrac{J\,a\,dx}{(x^2 + a^2)^{3/2}}$$ lux.
- (b) Let the strip reach L metres to each side. Find the sum of all pieces. Where in the picture do you see the angle that appears?
- (c) J = 150 candela per metre, a = 0.5 metres, L = 0.3 metres. How bright is it? And how bright under an endless strip?
- (d) How long must the strip be so that the point gets 90 per cent of what an endless strip gives?
- (e) How does the brightness fall with the height a if the strip is very long? And if it is very short?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) r = √(x² + a²). The cosine between the light and the vertical is a/r. So J dx/r² · a/r = J a dx/r³ ✓.

(b) x = a tan θ, where θ is the angle at the point of the desk between the vertical and the line to the piece. dx = a dθ/cos²θ, r = a/cos θ:

$$\begin{aligned} E &= \int \frac{J\,a \cdot a\,\cos^3\theta}{a^3\cos^2\theta}\,d\theta = \frac Ja\int\cos\theta\,d\theta \\[4pt] &= \frac{2J}{a}\sin\alpha \end{aligned}$$

α is the angle to the end of the strip, sin α = L/√(L² + a²).

(c) sin α = 0.3/√0.34 = 0.5145. E = 600 · 0.5145 = 309 lux. Endless: sin α = 1, 600 lux.

(d) sin α = 0.9, so tan α = 0.9/√(1 − 0.81) = 2.065, L = 2.065 a = 1.03 metres to each side. Two metres of strip for a desk lamp, and all the rest of an endless one would bring only a tenth.

(e) Very long: 2J/a, twice as high means half as bright. Very short: sin α ≈ L/a, so E ≈ 2JL/a², the law for a single lamp of the strength 2JL. Near the strip you see a line, from far away a point.

**Check.** (c) with everything in one point: 150 · 0.6/0.25 = 360 lux. The real strip gives less, because its ends are further away and shine at a slant ✓.

**Answer:** (b) (2J/a) sin α. (c) 309 and 600 lux. (d) About 1.03 m to each side. (e) Like 1/a and like 1/a².

</details>

**8.** *How long are the roots?* A botanist washes the roots of a young wheat plant, spreads them on a tray and lays a net of lines over it, in squares of the side s = 2 centimetres. The roots lie in all directions. Along the whole tangle a root crosses a line of the net 213 times, upright and level lines together. She writes down the total length at once. How?

{% include figure.html name="tr-net" caption="Roots on a net of squares. Every dot is a crossing. The longer the roots, the more dots." %}

- (a) A straight piece of the length l lies at the angle θ to the level lines. On average, how many upright lines does it cross? How many level ones?
- (b) Find the mean of $$\lvert\cos\theta\rvert$$ over all directions.
- (c) Show that the total length is about (π/4) · N · s, where N is the number of crossings. How long are the roots?
- (d) A handbook uses the factor 11/14. Why?
- (e) By how much is the method wrong if somebody has combed the roots parallel to the lines? And if they all lie at 45°?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The piece reaches $$l\,\lvert\cos\theta\rvert$$ across, and upright lines stand s apart. So on average it crosses $$\tfrac{l}{s}\lvert\cos\theta\rvert$$ of them, and $$\tfrac ls\lvert\sin\theta\rvert$$ level ones.

(b) From −90° to 90° the cosine is positive and has the integral 2 on a width of π. The other half turn repeats this. The mean is 2/π = 0.637.

(c) The mean of $$\lvert\sin\theta\rvert$$ is the same. All pieces together: N = (l/s) · 4/π with l for the total length. So l = (π/4) N s = 0.7854 · 213 · 2 = 335 centimetres, more than three metres of root for a plant as tall as a hand.

(d) 11/14 = 0.7857. That is π/4 with π ≈ 22/7.

(e) Combed parallel to the level lines: only upright ones are crossed, N = l/s, and the formula gives 0.785 l, 21 per cent too little. At 45°: N = √2 l/s, and it gives 1.11 l, 11 per cent too much. Turn the net a few times and take the mean.

**Check.** Take a circle with the diameter d much larger than s. It has the length πd and crosses each upright line that meets it twice, 2d/s crossings, and the same number of level ones: N = 4d/s. The formula: (π/4)(4d/s)s = πd ✓.

**Answer:** (b) 2/π. (c) 335 cm. (d) 22/7 for π. (e) −21 per cent, + 11 per cent.

</details>

**9.** *A whisper in a noisy hall.* A sensor looks for a weak lamp in bright surroundings. The lamp flickers 130 times a second, and its light gives the sensor a voltage of A sin(2π · 130 t). On top of it come 2,000 millivolts from the daylight, constant, and a hum of 100 sin(2π · 50 t) millivolts from the mains. A is 1 millivolt. An electronic circuit multiplies the whole signal by sin(2π · 130 t) and takes the mean over a time T.

- (a) What does the lamp contribute to this mean, if T is a whole number of its periods?
- (b) Write the part of the hum as a sum of two waves. Which frequencies do they have?
- (c) T = 0.1 seconds. Show that the daylight and the hum contribute exactly 0. What does the circuit show?
- (d) Somebody saves time and takes T = 0.03 seconds, in the dark, so without the 2,000 millivolts. The lamp alone now gives 0.51. What does the hum add? Which A will be reported?
- (e) Now T is made very long, but chosen carelessly. How large can the error of the hum be at most, as a formula in T? How long must T be so that it is surely below 1 per cent of 0.5?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A times the mean of a squared wave: A/2 = 0.5 millivolts.

(b) 100 · sin(2π 130 t) sin(2π 50 t) = 50 cos(2π 80 t) − 50 cos(2π 180 t). The difference and the sum of the frequencies.

(c) In 0.1 seconds there are 13 periods of 130, 8 of 80 and 18 of 180. All are whole numbers, so all three means are 0: the daylight times the reference wave, and both parts of the hum. The circuit shows 0.5, and A = 1 is found, although the hum is a hundred times and the daylight two thousand times as strong.

(d) The mean of cos(2πft) from 0 to T is sin(2πfT)/(2πfT). For f = 80: 2πfT = 15.080, the sine 0.5878, the quotient 0.03898. For f = 180: 33.929, 0.5878, 0.01732. The hum adds 50 · (0.03898 − 0.01732) = 1.08. With 0.51 the circuit shows 1.59 and reports A = 3.2 millivolts, three times too much.

(e) $$\lvert\sin\rvert$$ is at most 1, so the two terms are at most 50/(2π · 80 T) and 50/(2π · 180 T), together 0.144/T millivolts, if T is in seconds. The error falls like 1/T. To be sure of 1 per cent of 0.5 one needs T = 29 seconds. A well-chosen tenth of a second is better than 29 careless ones.

**Check.** Units in (e): 50 mV divided by (1/s · s) is mV ✓.

**Answer:** (a) 0.5 mV. (b) 80 and 180 per second. (c) 0.5, so A = 1. (d) + 1.08, A = 3.2. (e) At most 0.144/T millivolts, so it falls like 1/T; 29 seconds.

</details>

**10.** *The exact time of a swing.* Lesson 8.5 used a formula for the period of a pendulum that swings widely, and promised a proof. Here is the first half of it. A pendulum of the length L is let go at the angle θ₀. By the conservation of energy, at the angle θ it moves with

$$\frac{d\theta}{dt} = \sqrt{\frac{2g}{L}\,(\cos\theta - \cos\theta_0)}$$

- (a) Write the time for a quarter of the period as an integral over θ. What is unpleasant about it at the end θ₀?
- (b) Let $$k = \sin\tfrac{\theta_0}{2}$$. Show that cos θ − cos θ₀ = 2(k² − sin²(θ/2)).
- (c) A root k² − (…)² wants a sine: put sin(θ/2) = k sin φ. Show that

$$T = 4\sqrt{\frac Lg}\int_0^{\pi/2}\frac{d\varphi}{\sqrt{1 - k^2\sin^2\varphi}}$$

- (d) For small swings use 1/√(1 − z) ≈ 1 + z/2, and find the rule T ≈ T₀(1 + θ₀²/16) of lesson 6.14 again.
- (e) For θ₀ = 60° estimate the integral with three strips and their midpoints, 15°, 45° and 75°. Compare T/T₀ with the value 1/0.9318084 = 1.0732 that lesson 8.5 leads to.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Time is way over speed: $$\tfrac T4 = \displaystyle\sqrt{\frac{L}{2g}}\int_0^{\theta_0}\frac{d\theta}{\sqrt{\cos\theta - \cos\theta_0}}$$. At θ₀ the pendulum stands still for a moment, and the function becomes infinite. No sum with strips of equal width gets on well with that.

(b) cos θ = 1 − 2 sin²(θ/2), and the same for θ₀. Subtract.

(c) The root is √2 · k cos φ. From ½ cos(θ/2) dθ = k cos φ dφ comes dθ = 2k cos φ dφ/cos(θ/2). The k cos φ cancels, and cos(θ/2) = √(1 − k² sin²φ). Together √(L/2g) · 2/√2 = √(L/g). θ = θ₀ is sin φ = 1, φ = π/2. ✓ The infinite place is gone. It belonged to the ruler and not to the pendulum.

(d) The integral is about $$\displaystyle\int_0^{\pi/2}\left(1 + \tfrac{k^2}{2}\sin^2\varphi\right)d\varphi = \tfrac\pi2\left(1 + \tfrac{k^2}{4}\right)$$, because the mean of sin² is ½. With T₀ = 2π√(L/g) and k ≈ θ₀/2 this is T₀(1 + θ₀²/16) ✓.

(e) k² = 0.25. The three values are 1.00848, 1.06904, 1.14202, their mean is 1.07318. T/T₀ is the mean of the function, so T/T₀ = 1.0732. Three strips are enough for five figures.

**Check.** For k = 0 the integral is π/2 and T = 2π√(L/g) ✓.

**Answer:** (c) as shown. (d) k²/4 = θ₀²/16. (e) 1.0732, the same.

</details>

### Stretch

**11.** *A product for π.* Let $$C_n = \displaystyle\int_0^{\pi/2}\cos^n\theta\,d\theta$$.

- (a) Show by parts, with u = cosⁿ⁻¹θ, that Cₙ = ((n − 1)/n) Cₙ₋₂ for n ≥ 2.
- (b) Find C₀ and C₁, and from them C₅, C₆ and C₇.
- (c) Why is C₇ < C₆ < C₅? What does this say about π?
- (d) Show that for every m the number π/2 lies between

$$W_m = \frac{2 \cdot 2}{1 \cdot 3} \cdot \frac{4 \cdot 4}{3 \cdot 5} \cdots \frac{2m \cdot 2m}{(2m - 1)(2m + 1)}$$

and Wₘ · (2m + 1)/(2m). What follows for m → ∞?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) v = sin θ. The bracket cosⁿ⁻¹θ sin θ is 0 at both ends. There remains (n − 1) ∫ cosⁿ⁻²θ sin²θ dθ = (n − 1)(Cₙ₋₂ − Cₙ). Solve for Cₙ.

(b) C₀ = π/2 and C₁ = 1. C₅ = (4/5)(2/3) = 8/15. C₆ = (5/6)(3/4)(1/2) · π/2 = (5/16) · π/2. C₇ = (6/7) · 8/15 = 16/35.

(c) Between 0 and π/2 the cosine lies between 0 and 1. So each further factor makes the function smaller. 16/35 < (5/16) · π/2 < 8/15, and times 16/5: 1.4629 < π/2 < 1.7067.

(d) The even ones contain π/2, the odd ones do not:

$$\begin{aligned} C_{2m} &= \frac{1 \cdot 3 \cdots (2m - 1)}{2 \cdot 4 \cdots 2m} \cdot \frac\pi2 \\[4pt] C_{2m+1} &= \frac{2 \cdot 4 \cdots 2m}{3 \cdot 5 \cdots (2m + 1)} \end{aligned}$$

Divide: C₂ₘ/C₂ₘ₊₁ = (π/2)/Wₘ. This quotient is larger than 1, because C₂ₘ is the larger one. And it is smaller than C₂ₘ₋₁/C₂ₘ₊₁ = (2m + 1)/(2m), by (a). So π/2 lies between Wₘ and Wₘ(2m + 1)/(2m). The two bounds close in on each other, and Wₘ → π/2.

**Check.** W₁ = 1.333, W₂ = 1.422, W₃ = 1.463, W₅₀ = 1.563. The target is 1.571. It is a slow way to π, but in Stage 11 this product (it is called **Wallis' product**) supplies the constant in the formula for n!.

**Answer:** (b) 8/15, 5π/32, 16/35. (d) Wₘ → π/2.

</details>

**12.** *The discovery of Gauss.* The second half of the pendulum. For positive a and b let

$$I(a, b) = \int_0^{\pi/2}\frac{d\varphi}{\sqrt{a^2\cos^2\varphi + b^2\sin^2\varphi}}$$

- (a) Put x = b tan φ and show that $$I(a, b) = \displaystyle\int_0^\infty\frac{dx}{\sqrt{(x^2 + a^2)(x^2 + b^2)}}$$.
- (b) Now the idea. Take the ruler t = ½(x − ab/x). Show that t² + ab = ¼(x + ab/x)², and that t² + ¼(a + b)² = (x² + a²)(x² + b²)/(4x²).
- (c) While x runs from 0 to ∞, what does t do? Conclude that $$I(a, b) = I\left(\tfrac{a + b}{2}, \sqrt{ab}\right)$$.
- (d) So the integral does not change if a and b are replaced by their two means. Conclude that I(a, b) = π/(2M), where M is the arithmetic-geometric mean of lesson 8.5.
- (e) Write the integral of Problem 10 as an I, and finish the proof of $$T = \tfrac{T_0}{M(1,\,\cos(\theta_0/2))}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) dx = b dφ/cos²φ. x² + b² = b²/cos²φ, and x² + a² = (a² cos²φ + b² sin²φ)/cos²φ. The root of the product is b√(a² cos²φ + b² sin²φ)/cos²φ. Divide: b and cos²φ cancel ✓.

(b) First: ¼(x² − 2ab + a²b²/x²) + ab = ¼(x² + 2ab + a²b²/x²) ✓. Second: ¼(x² − 2ab + a²b²/x² + a² + 2ab + b²) = ¼(x² + a² + b² + a²b²/x²), and (x² + a²)(x² + b²)/x² is x² + a² + b² + a²b²/x² ✓.

(c) t rises from −∞ to ∞. Its width is dt = ½(1 + ab/x²) dx = (1/(2x))(x + ab/x) dx. Write A = (a + b)/2 and G = √(ab). By (b) the root of (t² + A²)(t² + G²) is the root of (x² + a²)(x² + b²), divided by 2x, times ½(x + ab/x). So

$$\begin{aligned} & \frac{dt}{\sqrt{(t^2 + A^2)(t^2 + G^2)}} \\[4pt] &\quad = \frac{2\,dx}{\sqrt{(x^2 + a^2)(x^2 + b^2)}} \end{aligned}$$

On the right the sum from 0 to ∞ is 2 I(a, b). On the left t runs over the *whole* line, and that is twice the half line, 2 I(A, G). So I(a, b) = I(A, G) ✓.

(d) Repeat it. The two numbers close in on M, and I never changes. If a is the larger of the two, the root lies between b and a for every φ. So I lies between (π/2)/a and (π/2)/b, at every step. Both of these go to (π/2)/M, and I stands still between them. So I = (π/2)/M.

(e) 1 − k² sin²φ = cos²φ + (1 − k²) sin²φ. So a = 1 and b = √(1 − k²) = cos(θ₀/2). T = 4√(L/g) · π/(2M) = 2π√(L/g)/M = T₀/M ✓.

**Check.** For 60°: M(1, 0.8660) after one step is about (0.9330, 0.9306), after two steps 0.9318 in both places. 1/0.9318 = 1.0732 ✓.

**Answer:** (c) t runs over the whole line, so the factor 2 stands on both sides. (d) π/(2M). (e) a = 1, b = cos(θ₀/2).

</details>

**13.** *A fence around an oval.* A flower bed has the shape of an ellipse, 60 metres long and 40 metres wide. How much fence does it need?

- (a) With x = 30 cos θ and y = 20 sin θ show that the length is $$4\displaystyle\int_0^{\pi/2}\sqrt{900\sin^2\theta + 400\cos^2\theta}\,d\theta$$.
- (b) There is no formula for it. But the mean of a root is at most the root of the mean (lesson 5.10). Which upper bound follows?
- (c) For fixed θ, sin²θ and cos²θ are two weights with the sum 1. Conclude that the root is at least 30 sin²θ + 20 cos²θ. Which lower bound follows?
- (d) Improve the result with two strips, midpoints 22.5° and 67.5°.
- (e) How good are the two bounds for an ellipse that is almost a line, 60 metres long and 0 wide?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) dx = −30 sin θ dθ, dy = 20 cos θ dθ. By Pythagoras a small piece has the length √(900 sin²θ + 400 cos²θ) dθ. A quarter turn is a quarter of the fence.

(b) The mean of sin² and of cos² is ½. So the mean under the root is 650, and the length is at most 2π√650 = 160.2 metres.

(c) The mean of squares is at least the square of the mean, also with weights: 900 w + 400(1 − w) ≥ (30w + 20(1 − w))². Take the root, then the mean over θ: ½(30 + 20) = 25. So the length is at least 2π · 25 = 157.1 metres.

(d) At 22.5° sin² = 0.14645: √(131.80 + 341.42) = 21.754. At 67.5°: √(768.20 + 58.58) = 28.754. The mean is 25.254, times 2π: 158.7 metres. (The exact value is 158.65.)

(e) The fence would run forwards and back, 120 metres. The bounds with a = 30 and b = 0 are 2π · 15 = 94.2 and 2π√450 = 133.3. True, but far apart. They are good only if the two half-axes are not too different.

**Check.** For a circle, a = b, both bounds are 2πa ✓.

**Answer:** (b) 160.2 m. (c) 157.1 m. (d) 158.7 m. (e) 94.2 and 133.3 around the true 120.

</details>

## In a paper

Y. Cho and L. K. Saul, "Kernel Methods for Deep Learning", *Advances in Neural Information Processing Systems* 22, 2009. The question behind it: what does a layer of a neural network do to the *likeness* of two inputs?

**One layer.** An input is a list of numbers, an arrow x. A unit of the layer has a list of weights w of the same length. It calculates the dot product w · x, passes it on if it is positive, and gives 0 otherwise. Programmers call this a ramp. Now take very many units whose weights are drawn at random from the bell curve. Send in x, then y. For each unit multiply its two answers, and take the mean over all units. The paper doubles this mean and calls it k₁(x, y). If only "answered or not" is counted, 1 or 0, it is called k₀.

**The result.** The paper finds that the lengths of the arrows simply come out in front, and that all the rest depends on the angle θ between them:

$$k_n(x, y) = \frac1\pi\,\lvert x\rvert^n\,\lvert y\rvert^n\,J_n(\theta)$$

$$J_0 = \pi - \theta \qquad J_1 = \sin\theta + (\pi - \theta)\cos\theta$$

It adds a remark about k₁:

> Interestingly, though, the n = 1 arc-cosine kernel is highly nonlinear, also satisfying k1(x, −x) = 0 for all inputs x.

The way there is in the appendix. It turns the average over all weights into an integral over a single angle, and then it needs

$$\int_0^{\pi/2}\frac{d\psi}{1 - \cos\theta\,\cos\psi} = \frac{\pi - \theta}{\sin\theta}$$

About this formula, its number (17), the paper says:

> The following result can be derived by contour integration in the complex plane [25]

Contour integration is the subject of Stage 18. Many readers will stop here. You need not. A cosine in the denominator is Step 8.

**What to picture.** However many numbers the inputs have, the two arrows lie in one plane, and only the shadow of w on this plane matters. Its direction φ is completely random. This is the merit of the bell curve: the heights $$e^{-w_1^2/2} \cdot e^{-w_2^2/2} \cdots$$ multiply to $$e^{-\lvert w\rvert^2/2}$$, and in this only the length of w occurs. No direction is preferred. Let x point to 0 and y to θ. A unit answers x if its direction is less than 90° away from x, and the same for y.

{% include figure.html name="tr-units" caption="Directions of the weights. Each input is answered by half of all directions. Both are answered only in the overlap, and it gets narrower by one degree with every degree between the inputs." %}

**Work it.** Let x and y have the length 1.

- (a) Which share of all units answers both inputs? Compare with k₀.
- (b) A unit with the direction φ and the length r answers x with r cos φ and y with r cos(φ − θ). Show that over the overlap $$\displaystyle\int\cos\varphi\,\cos(\varphi - \theta)\,d\varphi = \tfrac12 J_1$$. (The mean over the lengths supplies the factor 2: it is $$\displaystyle\int_0^\infty r^2 \cdot r\,e^{-r^2/2}\,dr$$. The first r² comes from the two answers. The r beside the bell is the length of the ring on which all shadows of this length lie, as with the seeds in lesson 10.5.) Put everything together to k₁.
- (c) Prove formula (17) with the half angle. Why is there no trouble with 180° here?
- (d) Calculate k₁ for equal inputs, for a right angle and for opposite ones, and compare with cos θ. What does the layer do to a right angle?
- (e) Put layers on top of each other. The angle after a layer is given by cos θ′ = J₁(θ)/π. Start with 90° and go through three layers. Show that the angle gets smaller at every layer, for every start between 0 and 180°.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Directions from θ − 90° to 90°. That is a width of π − θ out of 2π. The share is (π − θ)/(2π), and doubled it is 1 − θ/π = J₀/π ✓.

(b) A product of two waves makes a sum: ½(cos θ + cos(2φ − θ)). From θ − π/2 to π/2:

$$\begin{aligned} & \tfrac12(\pi - \theta)\cos\theta + \tfrac14\Bigl[\sin(2\varphi - \theta)\Bigr]_{\theta - \pi/2}^{\pi/2} \\[4pt] &\quad = \tfrac12(\pi - \theta)\cos\theta + \tfrac14\bigl(\sin\theta + \sin\theta\bigr) \\[4pt] &\quad = \tfrac12 J_1 \end{aligned}$$

With s = ½r² the integral over the lengths is ∫ 2s e⁻ˢ ds = 2. The mean over all directions has the factor 1/(2π), and the paper doubles: 2 · (1/(2π)) · 2 · ½J₁ = J₁/π ✓. The appendix needs half a page for this, because it does it for all n at once.

(c) Write c for cos θ. With t = tan(ψ/2)

$$\begin{aligned} & \int_0^{\pi/2}\frac{d\psi}{1 - c\cos\psi} \\[4pt] &\quad = \int_0^1\frac{2\,dt}{(1 + t^2) - c\,(1 - t^2)} \\[4pt] &\quad = \int_0^1\frac{2\,dt}{(1 - c) + (1 + c)\,t^2} \end{aligned}$$

By the table this is $$\tfrac{2}{\sqrt{1 - c^2}}\arctan\left(t\,\sqrt{\tfrac{1 + c}{1 - c}}\right)$$ from 0 to 1. The first root is sin θ. The second is 1/tan(θ/2), which is the tangent of π/2 − θ/2. So the arctangent is ½(π − θ), and the result is (π − θ)/sin θ ✓. ψ stays below 90°, and t between 0 and 1.

(d)

| θ | 0° | 90° | 180° |
| --- | --- | --- | --- |
| k₁ | 1 | 1/π = 0.318 | 0 |
| cos θ | 1 | 0 | −1 |

Arrows at a right angle have nothing in common. After the layer their likeness is 0.318, and that belongs to the angle 71.4°. Opposite inputs come out at 90°.

(e) 90° → 71.4° → 60.4° → 52.8°. The new cosine minus the old one is

$$\begin{aligned} & \tfrac1\pi\,\bigl(\sin\theta + (\pi - \theta)\cos\theta\bigr) - \cos\theta \\[4pt] &\quad = \tfrac1\pi\,(\sin\theta - \theta\cos\theta) \end{aligned}$$

At 0 the top is 0, and its derivative is θ sin θ, which is positive up to 180°. So the cosine always grows, and the angle always shrinks.

**Check.** (c) for θ = 90°: 1/(1 − 0) from 0 to π/2 is π/2, and (π − π/2)/1 is π/2 too ✓.

**Answer:** (a) (π − θ)/(2π). (c) as shown. (d) 1, 0.318, 0; the right angle becomes 71.4°. (e) 71.4°, 60.4°, 52.8°, always smaller.

</details>

**Four things for a reader.** First, "can be derived by" followed by a method you do not know is not a wall. It names *one* way. Ask what kind of integral it is, and try your own tools. Second, before you follow an integral over a hundred weights, ask how many of them matter. Here it was a plane, then an angle. Third, part (e) is a fact about deep networks that the paper does not dwell on: with random weights and ramps, each layer makes different inputs more alike. After 32 layers even arrows at a right angle are only 13° apart. This is one reason why very deep networks are hard to start, and why later designs lead the input around the layers. Fourth, all this holds for infinitely many units. The program shows how far 100 of them are from it.

{% include figure.html name="tr-depth" caption="The angle between two inputs after each layer of random ramps. Every start leads towards 0. Steps on the left, crawling on the right." %}

## In code

Optional. Nothing later depends on it.

The program builds the layer with random weights and compares the likeness of two inputs with the formula, once with 100 units and once with 40,000. The inputs have ten numbers each.

```python
import math
import random


def alike(theta):
    """The formula for the ramp: 1 for equal inputs, 0 for opposite ones."""
    return (math.sin(theta) + (math.pi - theta) * math.cos(theta)) / math.pi


def layer(x, y, units):
    """Twice the mean product of the outputs of many random units."""
    total = 0.0
    for _ in range(units):
        w = [random.gauss(0, 1) for _ in x]
        a = sum(p * q for p, q in zip(w, x))
        b = sum(p * q for p, q in zip(w, y))
        if a > 0 and b > 0:
            total += a * b
    return 2 * total / units


if __name__ == "__main__":
    random.seed(3)
    size = 10
    x = [1.0] + [0.0] * (size - 1)
    print("angle   100 units   40,000 units   formula   cosine")
    for degrees in (0, 45, 90, 135, 180):
        theta = math.radians(degrees)
        y = [math.cos(theta), math.sin(theta)] + [0.0] * (size - 2)
        few, many = layer(x, y, 100), layer(x, y, 40_000)
        print(f"{degrees:5d}{few:12.3f}{many:15.3f}"
              f"{alike(theta):10.3f}{math.cos(theta):9.3f}")
```

```text
angle   100 units   40,000 units   formula   cosine
    0       0.840          1.005     1.000    1.000
   45       0.927          0.745     0.755    0.707
   90       0.228          0.318     0.318    0.000
  135       0.031          0.048     0.048   -0.707
  180       0.000          0.000     0.000   -1.000
```

**Your turn.** Put layers on top of each other with the formula. Start with 90, 20 and 5 degrees and print the angles after 1, 2, 4, 8, 16 and 32 layers. How fast do small angles shrink?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def next_angle(theta):
    return math.acos(min(1.0, alike(theta)))


print("layers   from 90   from 20   from 5 degrees")
angles = [math.radians(d) for d in (90, 20, 5)]
for depth in range(33):
    if depth in (0, 1, 2, 4, 8, 16, 32):
        row = "".join(f"{math.degrees(t):10.2f}" for t in angles)
        print(f"{depth:6d}{row}")
    angles = [next_angle(t) for t in angles]
```

```text
layers   from 90   from 20   from 5 degrees
     0     90.00     20.00      5.00
     1     71.44     19.24      4.95
     2     60.41     18.54      4.91
     4     47.08     17.28      4.82
     8     33.44     15.22      4.65
    16     21.65     12.32      4.35
    32     12.91      8.95      3.85
```

Slowly. For a small angle the loss in one layer is about θ²/(3π), in radians. That is a square, so small angles lose very little. The angle falls like 1 over the number of layers, and not like a power of a half.

</details>
