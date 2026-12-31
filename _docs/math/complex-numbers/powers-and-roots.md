---
title: "Powers and Roots"
description: "An animator wants a logo to grow to eight times its size and to turn by a quarter turn, in three equal steps. There are three ways to do it, and a calculator shows only one. This lesson finds all of them: a power repeats a movement, a root cuts it into equal parts, and the full turns that nobody sees give every number exactly n roots, spread evenly round a circle. With that you rebuild a bandstand from two of its posts, find the two boxes that can be folded from one sheet, average scratches in a rock that have no arrowhead, and load a centrifuge so that it does not shake."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/complex-numbers/eulers-formula/
  - /math/advanced-algebra/polynomials-in-depth/
next:
  - /math/complex-numbers/trigonometry-from-exponentials/
---

## The problem

An animator has two pictures of a logo. In the last picture the logo is eight times as large as in the first, and it is turned by a quarter turn to the left. In between, the logo has to move in three equal steps: every step enlarges by the same factor and turns by the same angle.

One step is a multiplication by some number z. Three steps are a multiplication by $$z^3$$. The whole movement is a multiplication by $$8i$$. So

$$z^3 = 8i$$

She does what everybody would do and divides the movement by three. The size has to be doubled in each step, because $$2^3 = 8$$. The angle has to grow by 30° in each step, because $$3 \cdot 30° = 90°$$. So $$z = 2e^{i\pi/6} = \sqrt3 + i$$, and the film is ready.

The director is not happy. "It hardly turns. I want more spin." The animator answers that the first and the last picture are fixed, and that the steps must be equal, so there is no choice.

But there is. Let every step turn by 150°. Three steps turn by 450°, and that is one full turn and 90°. The last picture is exactly the same.

{% include figure.html name="pow-logo" caption="Two films with the same first and last picture. Each step doubles the size. On the left a step turns by 30 degrees, on the right by 150 degrees." %}

So $$2e^{5\pi i/6} = -\sqrt3 + i$$ is a second solution of $$z^3 = 8i$$. A calculator would never have mentioned it.

**How many numbers have the cube 8i, how do you find them all, and how can you be sure that none is missing?**

## Building the idea

### Step 1: A power repeats a movement

Multiplying by z stretches by $$r = \lvert z \rvert$$ and turns by the argument θ. Multiplying by $$z^n$$ does this n times. So the size is multiplied by r, n times, and the angle grows by θ, n times:

$$\left(r\,e^{i\theta}\right)^n = r^n\,e^{in\theta}$$

For a number of size 1, written in parts, this is **De Moivre's formula**:

$$(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$$

It makes high powers easy. What is $$(1 + i)^{10}$$? Multiplying out would take ten brackets. In polar form $$1 + i = \sqrt2\,e^{i\pi/4}$$, so

$$(1 + i)^{10} = \left(\sqrt2\right)^{10} e^{10i\pi/4} = 32\,e^{5\pi i/2} = 32i$$

In the last step a full turn was dropped: $$\tfrac{5\pi}{2} = 2\pi + \tfrac{\pi}{2}$$. Keep an eye on this step. Everything else in this lesson comes from it.

{% include figure.html name="pow-spiral" caption="The powers of 1 + i. Each is turned by 45 degrees against the one before and is longer by the factor 1.41." %}

The rule also holds for negative n. $$z^{-1}$$ undoes the movement: size $$\tfrac1r$$, angle −θ.

### Step 2: A root cuts a movement into equal parts

An **n-th root** of w is a number z with $$z^n = w$$. In the picture: a movement which, done n times, gives the movement w.

Write $$w = R\,e^{i\varphi}$$ and look for $$z = r\,e^{i\theta}$$. By Step 1 the condition is

$$r^n\,e^{in\theta} = R\,e^{i\varphi}$$

Two numbers in polar form are equal if they have the same size and point in the same direction. The sizes give $$r^n = R$$. Both are positive real numbers, so there is exactly one solution, the ordinary root $$r = \sqrt[n]{R}$$. The sizes leave no choice.

The directions do. $$n\theta$$ does not have to be φ. It only has to be φ **up to full turns**:

$$n\theta = \varphi + 2\pi k \quad\text{for some whole number } k$$

That is the gap the animator overlooked. She set 3θ = 90°. She could also have set 3θ = 450° or 3θ = 810°.

### Step 3: Count them

Divide by n:

$$\theta = \frac{\varphi}{n} + k \cdot \frac{2\pi}{n}$$

For the logo this is $$30° + k \cdot 120°$$. Try the values of k one after another.

| k | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| θ | 30° | 150° | 270° | 390° | 510° |
| the same direction as | 30° | 150° | 270° | 30° | 150° |

At k = 3 the list starts again, because $$3 \cdot 120° = 360°$$. Negative k give nothing new either: k = −1 is −90°, which is 270°. So there are exactly three cube roots of 8i:

$$\begin{aligned} z_0 &= 2e^{i\pi/6} = \sqrt3 + i \\[4pt] z_1 &= 2e^{5\pi i/6} = -\sqrt3 + i \\[4pt] z_2 &= 2e^{3\pi i/2} = -2i \end{aligned}$$

The third one is easy to check in your head: $$(-2i)^3 = -8i^3 = 8i$$. For the film it means a turn by 270° to the left in each step, or by 90° to the right, which looks the same. The director has three films to choose from, and there is no fourth.

{% include figure.html name="pow-three" caption="The three cube roots of 8i. They lie on the circle of radius 2 and are a third of a full turn apart." %}

### Step 4: The general rule

Nothing in Step 3 depended on the number 3. **Every number except zero has exactly n different n-th roots:**

$$z_k = \sqrt[n]{R}\;e^{i(\varphi + 2\pi k)/n}, \qquad k = 0, 1, \dots, n - 1$$

They all have the same size. Neighbours are $$\tfrac{2\pi}{n}$$ apart. So they are the corners of a regular polygon with n corners around zero. (For w = 0 there is only one root, zero itself.)

You do not need to keep the formula in your head. Three moves are enough:

1. Take the ordinary root of the size.
2. Divide the angle by n. That is the first root.
3. Go on in steps of a full turn divided by n, until you are back.

You have known the case n = 2 since Stage 1. The square roots are half a turn apart, so they are z and −z. That is what "±" always meant.

### Step 5: The roots of 1

The simplest number is 1. Its size is 1 and its angle is 0. Its n-th roots are

$$1, \quad \omega, \quad \omega^2, \quad \dots, \quad \omega^{n-1} \qquad\text{with}\qquad \omega = e^{2\pi i/n}$$

They are called the **n-th roots of unity** (unity is an old word for one). The first of them is 1. The next, ω, is one n-th of a full turn. The others are its powers.

{% include figure.html name="pow-ngon" caption="The roots of 1 for n = 2, 3, 5 and 8. One corner is always at 1, and the corners are the powers of the first one after it." %}

Some of them you know as numbers. For n = 4 they are 1, i, −1, −i. For n = 3 they are 1 and

$$e^{2\pi i/3} = -\frac12 + \frac{\sqrt3}{2}\,i, \qquad e^{4\pi i/3} = -\frac12 - \frac{\sqrt3}{2}\,i$$

Think of them as a clock with n hours. Multiplying by ω moves the hand one hour on. After n hours it is back, so $$\omega^n = 1$$, and only the remainder counts: for n = 5, $$\omega^{17} = \omega^{15}\cdot\omega^2 = \omega^2$$.

The clock makes one root into all of them. If z is one n-th root of w, then so are $$z\omega, z\omega^2, \dots$$, because $$(z\omega^k)^n = z^n \cdot 1 = w$$. So whenever you find a single root by luck or by a calculator, turn it round the clock and you have them all. For 8i the lucky one is −2i.

### Step 6: The roots balance

Put equal weights at the corners of a regular polygon. The centre of gravity is the centre. In numbers:

$$1 + \omega + \omega^2 + \dots + \omega^{n-1} = 0 \qquad (n \geq 2)$$

There is a proof that you can see. Call the sum S and turn the whole picture by one hour. Every corner moves to the next one, so the set of corners is the same as before, and so is the sum. But a turn multiplies the sum by ω. So $$\omega S = S$$. A number that does not change when it is turned can only be zero.

{% include figure.html name="pow-balance" caption="The five roots of 1, as arrows from the centre and laid end to end. The chain closes, so the sum is zero." %}

This small fact works hard. It is the reason why a wheel with evenly spaced spokes runs smoothly, and why a grid with three wires, whose currents are a third of a turn apart, needs almost no current in the return wire. In Stage 17 it takes a signal apart into its frequencies.

It also has a practical twin. Take a regular polygon with the centre c instead of zero. Then its corners are $$c + z\omega^k$$, and their mean is c.

### Step 7: Roots solve equations

"Find all n-th roots of w" is the same task as "solve $$z^n - w = 0$$". So this polynomial has n different zeros, and by lesson 5.9 each zero gives a factor:

$$z^n - w = (z - z_0)(z - z_1)\cdots(z - z_{n-1})$$

If w is a real number, the zeros that are not real come in mirror pairs (lesson 7.2). Multiply the two factors of a pair, $$z_k = r\,e^{i\theta}$$ and $$r\,e^{-i\theta}$$:

$$\left(z - re^{i\theta}\right)\left(z - re^{-i\theta}\right) = z^2 - 2r\cos\theta\,z + r^2$$

The i is gone. For $$z^3 - 8$$ the zeros are 2 and $$2e^{\pm 2\pi i/3}$$. The pair gives $$z^2 - 2 \cdot 2 \cdot \left(-\tfrac12\right)z + 4$$, so

$$z^3 - 8 = (z - 2)(z^2 + 2z + 4)$$

You could have found that by dividing, as in lesson 5.9. The new part is that you can now do it for every n, for example for $$z^4 + 1$$, which has no real zero at all and still splits into two real factors. Problem 12 does it.

### Step 8: What the root sign means now

For a positive number, $$\sqrt9$$ has always meant one definite number, 3. For complex numbers one has to agree which of the n roots the sign should mean. The usual agreement is: write the angle of w between −π and π, and divide **this** angle by n. The result is called the **principal root**. It is what programs return.

The agreement has two consequences that surprise people.

**The principal cube root of −8 is not −2.** The angle of −8 is π, so the principal root has the angle 60°, and it is $$1 + \sqrt3\,i$$. The real root −2 is the second one in the list. Python answers `(-8) ** (1/3)` with $$1 + 1.732i$$, and it is right.

**The rule $$\sqrt{z}\sqrt{w} = \sqrt{zw}$$ breaks.** Lesson 7.1 warned of this, and here is the reason. Take z = w = −1. Both have the angle π, both principal roots have the angle $$\tfrac{\pi}{2}$$, and their product has the angle π, so it is −1. But zw = 1 has the angle 2π, which must first be written as 0. Half of 0 is 0, so the root is 1. The full turn that was dropped before halving has become half a turn after halving. What is true without exception is weaker: $$\sqrt z\sqrt w$$ is **one of the two** square roots of zw.

## Where the formula comes from

**The power rule, step by step.** For n = 1 there is nothing to show. If $$z^n = r^n e^{in\theta}$$ holds for some n, then

$$z^{n+1} = z^n \cdot z = r^n e^{in\theta} \cdot r\,e^{i\theta} = r^{n+1} e^{i(n+1)\theta}$$

because sizes multiply and angles add. So it holds for the next n too, and by induction (lesson 5.5) for all of them.

**Exactly n roots, no more and no fewer.** Every root has the size $$\sqrt[n]{R}$$ and an angle of the form $$\tfrac{\varphi + 2\pi k}{n}$$. Two whole numbers k and m give the same direction exactly when their angles differ by full turns:

$$\begin{aligned} &\frac{2\pi k}{n} - \frac{2\pi m}{n} = 2\pi \cdot (\text{whole number}) \\[4pt] &\Longleftrightarrow\quad k - m \text{ is a multiple of } n \end{aligned}$$

The numbers 0, 1, …, n − 1 are less than n apart, so they give n different directions. Every other k leaves one of these as its remainder after division by n, so it gives nothing new.

**The sum of the roots, once more.** The numbers $$1, \omega, \omega^2, \dots$$ are a geometric sequence with the factor ω. The formula of lesson 5.2 needs only the laws of arithmetic and a factor that is not 1, so it holds here as well:

$$1 + \omega + \dots + \omega^{n-1} = \frac{\omega^n - 1}{\omega - 1} = \frac{1 - 1}{\omega - 1} = 0$$

The same calculation with $$\omega^m$$ in place of ω gives the more general fact that Stage 17 will need: the sum of the m-th powers of all n-th roots of 1 is 0, unless m is a multiple of n. Then every term is 1, and the sum is n.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A root is a movement that has to be done n times. Take the n-th root of the size. For the angle, ask which angles arrive at the same place after n repetitions. One is the angle divided by n. The others are longer by a full turn divided by n, because n such extra pieces make a full turn, and nobody sees a full turn. Draw the first root, go round in equal steps, and stop when you are back. If you have drawn n corners of a regular polygon, you have them all.
</div>

## Worked by hand

### Example 1: The lost bandstand

In a park there was once a bandstand with eight equal sides and a post at each corner. Only two foundation stones are left. They belonged to neighbouring posts, and they are 3.00 m apart. The town wants to build it again on the old spot.

**Asked.** Where were the other six posts, where was the centre, and how wide was the bandstand?

**Plan.** Put the first stone at 0 and the second at 3. Seen from the centre c, the posts are one number times the eight roots of 1. So the second post is the first one, moved on by one hour of a clock with eight hours. That is an equation for c.

**Work.** One hour is $$\omega = e^{2\pi i/8} = \tfrac{1 + i}{\sqrt2} = 0.7071 + 0.7071i$$. Seen from the centre, the stones are at $$0 - c$$ and $$3 - c$$. So

$$3 - c = \omega\,(0 - c), \qquad\text{which gives}\qquad c = \frac{3}{1 - \omega}$$

With $$1 - \omega = 0.2929 - 0.7071i$$ and $$0.2929^2 + 0.7071^2 = 0.5858$$:

$$c = \frac{3\,(0.2929 + 0.7071i)}{0.5858} = 1.50 + 3.62i$$

For the other posts, walk round the outside. Every side is an arrow of length 3, and each is turned by 45° against the one before. So the sides are $$3, 3\omega, 3\omega^2, \dots$$ Add them up one after another, with $$3 \cdot 0.7071 = 2.12$$:

| side | 3 | 2.12 + 2.12i | 3i | −2.12 + 2.12i |
| --- | --- | --- | --- | --- |
| leads to | 3 | 5.12 + 2.12i | 5.12 + 5.12i | 3 + 7.24i |

| side | −3 | −2.12 − 2.12i | −3i | 2.12 − 2.12i |
| --- | --- | --- | --- | --- |
| leads to | 7.24i | −2.12 + 5.12i | −2.12 + 2.12i | 0 |

{% include figure.html name="pow-bandstand" caption="The two stones that are left, the six posts that were computed, and the centre. The second stone is the first one, turned by an eighth of a turn around the centre." %}

From the first side to the opposite one it is 7.24 m.

**Close.** The walk ends at 0. It has to: the eight sides are 3 times the eight roots of 1, and their sum is zero. A second check is the mean of all posts, which should be the centre. The real parts add up to 12, and $$\tfrac{12}{8} = 1.5$$. The imaginary parts add up to 28.96, and $$\tfrac{28.96}{8} = 3.62$$.

There is one thing the two stones cannot tell. The bandstand could also have stood on the other side of the line between them, with the centre at $$1.50 - 3.62i$$. Turning clockwise fits the stones just as well. Before anybody digs, look for a third stone or an old photo.

### Example 2: Two boxes from one sheet

From a square sheet of card, 12 cm by 12 cm, you cut a square with the side x from each corner. Then you fold up the sides and have an open box. It should hold 96 cm³. The base is a square with the side 12 − 2x, so

$$x\,(12 - 2x)^2 = 96$$

**Asked.** All x that solve the equation, and all boxes that can really be folded.

**Plan.** It is a cubic. Remove the square term and use the method of lesson 7.1. There, the cube root of a complex number had to be handed to you. Now you can find it yourself, and not only one.

**Work, first part.** Divide by 4 and multiply out: $$x(6 - x)^2 = 24$$, or $$x^3 - 12x^2 + 36x - 24 = 0$$. To remove the square term, put $$x = y + 4$$. After collecting, this leaves

$$y^3 = 12y + 8$$

Write $$y = u + v$$. By lesson 7.1 the two numbers must satisfy $$uv = \tfrac{12}{3} = 4$$ and $$u^3 + v^3 = 8$$. So $$u^3$$ and $$v^3$$ have the sum 8 and the product 64, and they solve $$t^2 - 8t + 64 = 0$$:

$$t = 4 \pm \sqrt{16 - 64} = 4 \pm 4\sqrt3\,i$$

**Your move.** Take $$u^3 = 4 + 4\sqrt3\,i$$. Find its three cube roots, the partner v for each, and the three values of y and x. Then decide which boxes exist. Then open.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work, second part.** The size of $$4 + 4\sqrt3\,i$$ is $$\sqrt{16 + 48} = 8$$. Its angle has the tangent √3, so it is 60°. The cube roots have the size 2 and the angles 20°, 140° and 260°.

The partner is $$v = \tfrac{4}{u}$$. It has the size $$\tfrac42 = 2$$ and the opposite angle. So v is the mirror image of u, and in the sum the imaginary parts cancel:

$$y = u + \overline{u} = 2\,\mathrm{Re}(u) = 4\cos\theta$$

| θ | y = 4 cos θ | x = y + 4 | side of the base, 12 − 2x |
| --- | --- | --- | --- |
| 20° | 3.7588 | 7.759 | −3.52 |
| 140° | −3.0642 | 0.936 | 10.13 |
| 260° | −0.6946 | 3.305 | 5.39 |

The first solution cannot be folded. Nobody can cut four squares of 7.8 cm from a sheet of 12 cm. The other two are real boxes: a flat one, 0.94 cm high, and a tall one, 3.31 cm high.

{% include figure.html name="pow-box" caption="The three cube roots on the circle of radius 2, each with its mirror image. The two add up to a real number, twice the real part. Each one gives a solution of the cubic." %}

**Close.** Put them in. $$0.936 \cdot 10.13^2 = 96.0$$ and $$3.305 \cdot 5.39^2 = 96.0$$. Now think of a program that knows only the principal root. It finds 20° and reports x = 7.76, the one solution that is useless. The boxes come from the roots that a calculator does not show.

</details>

### Example 3: Off the usual path. Scratches without an arrowhead

A glacier once moved over a rock and scratched it with the stones in its ice. A geologist measures the directions of four scratches, as angles from the east, counter-clockwise:

$$8°, \quad 171°, \quad 14°, \quad 176°$$

She wants to know along which line the ice moved.

**Asked.** The mean direction of the scratches.

Try it for ten minutes before you open the rest.

<details class="check" markdown="1">
<summary>The rest of the example</summary>

**The wrong turn.** The mean of the four numbers is $$\tfrac{369°}{4} = 92.25°$$. That is almost exactly north.

If you remember lesson 7.3, you distrust means of angles and average the arrows instead. The mean of the four numbers $$e^{i\theta}$$ is $$-0.006 + 0.152i$$. Its angle is 92.3°. North again.

**How to notice.** Draw the scratches. All four run nearly from east to west, and both answers point across them. The arrows gave a second warning: their mean has the size 0.15. Arrows that agree have a mean of size near 1. Here they have cancelled each other, and what is left is only the remainder of the cancelling.

The cause is that a scratch has **two names**. The scratch at 171° could just as well be called −9°, or 351°. As arrows, these point in opposite directions. The calculation has to use a number that is the same for both names.

{% include figure.html name="pow-axis" caption="Left: the four scratches with the names that were written down. As arrows, two of them point to the right and two to the left. Right: the squares of the four numbers. Now they lie close together." %}

**The way out.** The two names differ by half a turn. If you square a number, its angle is doubled, half a turn becomes a full turn, and the difference is gone. So: square, average, and take the root.

| θ | 8° | 171° | 14° | 176° |
| --- | --- | --- | --- | --- |
| 2θ | 16° | 342° | 28° | 352° |
| the square | 0.961 + 0.276i | 0.951 − 0.309i | 0.883 + 0.469i | 0.990 − 0.139i |

The mean of the squares is $$0.946 + 0.074i$$. Its size is 0.949 and its angle is 4.5°. The square roots have the angles 2.2° and 182.2°.

**Close.** Two answers, and they are the two names of one line. The ice moved along a line that is almost the line from west to east. Its eastern end points 2.2° to the north of east, and its western end 2.2° to the south of west. The size 0.949 says that the scratches agree well.

Nothing in the scratches says if the ice moved to the east or to the west. The root returns exactly the uncertainty that was in the data. For that question the geologist has to look at something else, such as the smooth and the rough side of the rock.

**The rule behind it.** If a direction has n names that are $$\tfrac1n$$ of a turn apart, use the n-th power to calculate and the n-th roots to answer. The paper at the end of this lesson does it with n = 4.

</details>

## What people get wrong

1. **Stopping after one root.** From $$z^4 = 16$$ follows z = 2, or perhaps z = ±2, and the solutions 2i and −2i are lost. *How to notice:* count. An equation $$z^n = w$$ has n solutions, unless w is 0.

2. **Dividing the size.** The cube root of $$8e^{i\pi/2}$$ is not $$\tfrac83e^{i\pi/6}$$. The angle is divided by 3, because angles add. The size needs the cube root, because sizes multiply. *How to notice:* cube your result. $$\left(\tfrac83\right)^3$$ is 19, not 8.

3. **Using the first angle as the step.** The cube roots of 8i are at 30°, 150° and 270°, not at 30°, 60° and 90°. The first root depends on w. The step is always a full turn divided by n. *How to notice:* the roots must be spread evenly round the whole circle, and there must be room for exactly n of them.

4. **Taking a power of a sum part by part.** $$(1 + i)^{10}$$ is not $$1^{10} + i^{10} = 0$$. *How to notice:* the size. A number of size 1.41 has a tenth power of size 32, and not of size 0.

5. **Undoing a power as if it kept everything.** From $$z^n = w^n$$ it does not follow that z = w. A power forgets which of the n roots it came from. *How to notice:* whenever you raise both sides to a power, you may gain solutions. Whenever you take a root, you may lose some. Test all n candidates in the original equation.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Work out the powers. (a) $$(1 + i)^8$$. (b) $$(\sqrt3 + i)^5$$. (c) $$\left(e^{i\pi/5}\right)^{10}$$. (d) $$\left(\tfrac{1 - i}{\sqrt2}\right)^{101}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Polar form first, then size to the power n and angle times n.

(a) $$\left(\sqrt2\right)^8 = 16$$, and $$8 \cdot 45° = 360°$$. The result is 16.

(b) The size is 2 and the angle is 30°. $$2^5 = 32$$ and $$5 \cdot 30° = 150°$$. So $$32\left(-\tfrac{\sqrt3}{2} + \tfrac12i\right) = -16\sqrt3 + 16i$$.

(c) $$10 \cdot \tfrac{\pi}{5} = 2\pi$$, a full turn: 1.

(d) The size is 1 and the angle is −45°. $$101 \cdot (-45°) = -4545°$$. Take out full turns: $$-4545° + 13 \cdot 360° = 135°$$. The result is $$\tfrac{-1 + i}{\sqrt2}$$. A quicker way: eight steps are a full turn, and 101 leaves the remainder 5 after division by 8. So only five steps of −45° count, and −225° is the same direction as 135°.

**Check.** For (a) without polar form: $$(1 + i)^2 = 2i$$, then $$(2i)^2 = -4$$, then $$(-4)^2 = 16$$.

**Answer:** (a) 16; (b) −16√3 + 16i; (c) 1; (d) (−1 + i)/√2

</details>

**2.** Find all roots and draw them. (a) The cube roots of −8. (b) The fourth roots of −4. (c) The square roots of $$-2i$$. (d) The sixth roots of 1.

<details class="check" markdown="1">
<summary>Solution</summary>

Root of the size, angle divided by n, then steps of a full turn divided by n.

(a) Size 2. The angle of −8 is 180°, so the first root is at 60°, and the steps are 120°: 60°, 180°, 300°. That gives $$1 + \sqrt3\,i$$, −2 and $$1 - \sqrt3\,i$$.

(b) Size $$\sqrt[4]{4} = \sqrt2$$. The first root is at 45°, and the steps are 90°: 45°, 135°, 225°, 315°. That gives $$1 + i$$, $$-1 + i$$, $$-1 - i$$ and $$1 - i$$.

(c) Size √2. The angle −90° is halved to −45°: $$1 - i$$. The other root is its opposite, $$-1 + i$$.

(d) Size 1, starting at 0° in steps of 60°: 1, $$\tfrac12 + \tfrac{\sqrt3}{2}i$$, $$-\tfrac12 + \tfrac{\sqrt3}{2}i$$, −1, $$-\tfrac12 - \tfrac{\sqrt3}{2}i$$, $$\tfrac12 - \tfrac{\sqrt3}{2}i$$.

**Check.** The sum of all n-th roots must be 0. (a) $$1 + 1 - 2 = 0$$, and the imaginary parts cancel. For (b): $$(1 + i)^4 = (2i)^2 = -4$$.

**Answer:** (a) −2, 1 ± √3 i; (b) ±1 ± i, all four signs; (c) 1 − i, −1 + i; (d) ±1, ½ ± (√3/2) i, −½ ± (√3/2) i

</details>

**3.** Let $$\omega = e^{2\pi i/5}$$. Simplify without a calculator. (a) $$\omega^{17}$$. (b) $$\overline{\omega^2}$$ as a power of ω. (c) $$\omega + \omega^2 + \omega^3 + \omega^4$$. (d) $$\omega \cdot \omega^2 \cdot \omega^3 \cdot \omega^4$$. (e) Do the powers of $$\omega^2$$ reach all five roots? Do the powers of $$\rho^2$$ with $$\rho = e^{2\pi i/6}$$ reach all six sixth roots?

<details class="check" markdown="1">
<summary>Solution</summary>

Think of a clock with five hours.

(a) 17 leaves the remainder 2 after division by 5: $$\omega^2$$.

(b) The mirror image of hour 2 is hour −2, which is hour 3: $$\omega^3$$.

(c) All five roots together give 0. The 1 is missing, so the sum is −1.

(d) The exponents add up to 10, two full rounds: 1.

(e) Go in steps of two hours: 0, 2, 4, 6 = 1, 3. All five are reached. On the clock with six hours the steps 0, 2, 4 lead back to 0. Only three are reached. The step 2 divides 6 and has no common factor with 5.

**Check.** For (c) with numbers: the real parts are $$2\cos 72° + 2\cos 144° = 0.618 - 1.618 = -1$$.

**Answer:** (a) ω²; (b) ω³; (c) −1; (d) 1; (e) yes for five, no for six (only three)

</details>

**4.** Find all solutions. (a) $$z^2 = 3 + 4i$$. (b) $$(z - 1)^4 = 16$$. (c) $$z^6 + 7z^3 - 8 = 0$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The size is 5 and the angle is 53.13°. The root has the size √5 and the angle 26.57°, whose tangent is 0.5. So $$z = 2 + i$$, and the second root is $$-2 - i$$.

(b) $$z - 1$$ is a fourth root of 16: 2, 2i, −2, −2i. Add 1: 3, $$1 + 2i$$, −1, $$1 - 2i$$.

(c) Put $$t = z^3$$. Then $$t^2 + 7t - 8 = (t + 8)(t - 1) = 0$$, so t = −8 or t = 1. Each has three cube roots. From −8: −2 and $$1 \pm \sqrt3\,i$$. From 1: 1 and $$-\tfrac12 \pm \tfrac{\sqrt3}{2}i$$. Six solutions for a polynomial of degree 6.

**Check.** (a) $$(2 + i)^2 = 4 - 1 + 4i = 3 + 4i$$. (c) For z = −2: $$64 - 56 - 8 = 0$$.

**Answer:** (a) ±(2 + i); (b) 3, −1, 1 ± 2i; (c) −2, 1 ± √3 i, 1, −½ ± (√3/2) i

</details>

**5.** Find the five fifth roots of $$100 + 100i$$, in polar form and as numbers with two decimals. One of them can be checked without a calculator. Which?

<details class="check" markdown="1">
<summary>Solution</summary>

The size is $$100\sqrt2 = 141.42$$, and the angle is 45°. The fifth root of the size is $$141.42^{0.2} = 2.692$$. The first angle is 9°, and the steps are 72°.

| angle | 9° | 81° | 153° | 225° | 297° |
| --- | --- | --- | --- | --- | --- |
| root | 2.66 + 0.42i | 0.42 + 2.66i | −2.40 + 1.22i | −1.90 − 1.90i | 1.22 − 2.40i |

The root at 225° has two equal parts, because it is a multiple of $$1 + i$$. Write it as $$-a(1 + i)$$. Then its fifth power is $$-a^5(1 + i)^5 = -a^5 \cdot (-4)(1 + i) = 4a^5(1 + i)$$. This is $$100(1 + i)$$ when $$a^5 = 25$$, so $$a = 1.904$$.

**Check.** The real parts must add up to zero: $$2.66 + 0.42 - 2.40 - 1.90 + 1.22 = 0.00$$.

**Answer:** size 2.692 at 9°, 81°, 153°, 225° and 297°. The one at 225° is −1.904 (1 + i), with 1.904⁵ = 25.

</details>

### In the wild

**6.** The stubborn mower. A robot mower has lost its compass. It drives 1 m, turns left by 50°, drives 1 m, turns left by 50°, and so on. It starts at 0 in the direction of the real axis.

(a) Write its place after n drives as a sum of powers, and find a short formula. (b) After how many drives is it back at the start for the first time, and how many full turns has it made by then? (c) What is the greatest distance from the start? (d) Another mower turns by exactly 1 radian each time. Does it ever come back exactly?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let $$u = e^{i \cdot 50°}$$, written with the angle in degrees for once. The drives are 1, u, u², …, so the place is a geometric sum:

$$1 + u + \dots + u^{n-1} = \frac{u^n - 1}{u - 1}$$

(b) This is 0 when $$u^n = 1$$, so when 50n is a multiple of 360. The smallest such number is $$1800 = 36 \cdot 50$$. After 36 drives the mower is back, and it has turned by 1800°, which is five full turns.

{% include figure.html name="pow-mower" caption="The path of the mower. After 36 drives it closes. All places lie on one circle through the start." %}

(c) The numerator $$u^n - 1$$ is a chord of the unit circle, so its size is at most 2. The denominator has the size $$2\sin 25° = 0.845$$. The greatest distance is $$\tfrac{2}{0.845} = 2.37$$ m. It is really reached, after 18 drives: $$18 \cdot 50° = 900°$$, which is two and a half turns, so $$u^{18} = -1$$.

(d) It would need $$n \cdot 1 = 2\pi k$$ with whole numbers n and k. Then $$\pi = \tfrac{n}{2k}$$ would be a fraction, and π is known to be irrational. So it never comes back exactly. It does come close: 44 radians are 7.003 turns, and after 44 drives it is only 1.8 cm away from the start.

**Check.** For (c): all places lie on a circle with the diameter 2.37 m. A drive is a chord of this circle that belongs to a turn by 50°, so its length must be $$2.37\sin 25° = 1.00$$ m.

**Answer:** (a) (uⁿ − 1)/(u − 1); (b) after 36 drives and 5 turns; (c) 2.37 m; (d) no, because π is irrational

</details>

**7.** Taking the message out. A simple satellite link sends one of only four numbers: $$1 + i$$, $$-1 + i$$, $$-1 - i$$ or $$1 - i$$. On the way, all of them are turned by the same unknown angle φ, and some noise is added. The receiver does not know what was sent, and it does not know φ.

(a) What is the fourth power of each of the four numbers? (b) What is the fourth power of a received number $$s\,e^{i\varphi}$$, without noise? (c) The receiver raises 100 received numbers to the fourth power and takes the mean: $$0.95 - 3.80i$$. What can φ be? (d) The first number of every message is agreed: it is always $$1 + i$$. The receiver got $$0.49 + 1.30i$$ for it. Find φ.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) They are the four fourth roots of −4 (Problem 2b). So every one of them gives −4. The fourth power wipes out the message, because the message only consisted of quarter turns.

(b) $$\left(s\,e^{i\varphi}\right)^4 = s^4 e^{4i\varphi} = -4e^{4i\varphi}$$. It is the same for all numbers. That is why the mean makes sense: the noise averages out, and 4φ remains.

(c) $$-4e^{4i\varphi} \approx 0.95 - 3.80i$$, so $$e^{4i\varphi}$$ points in the direction of $$-0.95 + 3.80i$$. That is the angle $$180° - \arctan\tfrac{3.80}{0.95} = 180° - 75.96° = 104.04°$$. So 4φ is 104.04° up to full turns, and φ is 26.0°, 116.0°, 206.0° or 296.0°.

(d) $$0.49 + 1.30i$$ has the angle 69.3°, and $$1 + i$$ has 45°. This single number suggests a turn by 24.3°. It is noisy, but it is good enough to choose among the four: φ = 26.0°.

**Check.** Take the fourth power of the first number by squaring twice: $$(0.49 + 1.30i)^2 = -1.450 + 1.274i$$, and its square is $$0.48 - 3.69i$$. That is near the mean of all hundred.

**Answer:** (a) −4 for all; (b) −4 $$e^{4i\varphi}$$; (c) 26.0°, 116.0°, 206.0° or 296.0°; (d) 26.0°

</details>

**8.** Loading a centrifuge. A laboratory centrifuge has 12 slots, evenly spaced round a circle and numbered 0 to 11. All tubes are equally heavy. If the tubes do not balance, the machine shakes and can be destroyed.

(a) Say in terms of the twelfth roots of 1 when a set of tubes is balanced. (b) Find balanced positions for 2, 3 and 4 tubes. (c) Find balanced positions for 5 tubes. (d) Find balanced positions for 7 tubes. (e) Which numbers of tubes from 1 to 12 cannot be balanced?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Slot k is at $$\omega^k$$ with $$\omega = e^{2\pi i/12}$$. The set is balanced when the sum of its $$\omega^k$$ is 0.

(b) Two tubes opposite each other: 0 and 6. Three in a triangle: 0, 4, 8. Four in a square: 0, 3, 6, 9. In each case the numbers are all the n-th roots of 1 for a smaller n, and their sum is 0.

(c) Balanced sets can be put together, as long as no slot is used twice. A triangle and a pair: 0, 4, 8 and 1, 7. The sum is 0 + 0. (The pair 2, 8 would not do, because slot 8 is taken.)

(d) All twelve slots together are balanced. Take the balanced five away from the full circle, and the remaining seven must be balanced: 2, 3, 5, 6, 9, 10, 11.

{% include figure.html name="pow-centrifuge" caption="Left: five tubes, a triangle and a pair. Right: the seven slots that are left over. Both are balanced." %}

(e) One tube cannot be balanced. So eleven cannot either, because the empty slot would be a "balanced" single one. The others can: 6 is a hexagon, 8 is the full circle without a square, 9 without a triangle, 10 without a pair, and 12 is the full circle.

**Check.** For (d), look for pieces: 3, 9 and 5, 11 are pairs, and 2, 6, 10 is a triangle. Seven tubes, all balanced.

**Answer:** (a) the sum of the $$\omega^k$$ is 0; (b) for example 0, 6; 0, 4, 8; 0, 3, 6, 9; (c) 0, 4, 8, 1, 7; (d) 2, 3, 5, 6, 9, 10, 11; (e) 1 and 11

</details>

**9.** Building a filter. A loudspeaker box sends the low tones to one speaker and the high tones to another. A well-known filter for this, named after Stephen Butterworth, is designed with roots. In suitable units, the rates s of the filter of order 3 must satisfy $$s^6 = 1$$. But only rates with a negative real part may be built in, because by lesson 7.5 the others would grow instead of dying out.

(a) Find the six solutions. (b) Which three can be used? (c) Multiply out $$(s - s_1)(s - s_2)(s - s_3)$$. (d) For the filter of order 2 the condition is $$s^4 = -1$$. Find the product for its two usable rates.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sixth roots of 1, at 0°, 60°, 120°, 180°, 240° and 300°.

(b) Those to the left of the imaginary axis: −1 and $$-\tfrac12 \pm \tfrac{\sqrt3}{2}i$$.

{% include figure.html name="pow-butter" caption="The rates for the filters of order 3 and order 2. Only the ones in the left half die out and can be used." %}

(c) The mirror pair has the sum −1 and the product 1, so it gives $$s^2 + s + 1$$. Together:

$$(s + 1)(s^2 + s + 1) = s^3 + 2s^2 + 2s + 1$$

(d) The fourth roots of −1 are at 45°, 135°, 225° and 315°. The usable ones are $$\tfrac{-1 \pm i}{\sqrt2}$$, with the sum −√2 and the product 1. The product is $$s^2 + \sqrt2\,s + 1 = s^2 + 1.414s + 1$$.

**Check.** The unused half is the mirror image: $$(s - 1)(s^2 - s + 1) = s^3 - 2s^2 + 2s - 1$$. The product of both halves must be $$s^6 - 1$$. For s = 2: $$21 \cdot 3 = 63 = 2^6 - 1$$.

The numbers 1, 2, 2, 1 and 1, 1.414, 1 are printed in the tables that every builder of filters uses. Now you know where they come from.

**Answer:** (a) the six sixth roots of 1; (b) −1 and −½ ± (√3/2) i; (c) s³ + 2s² + 2s + 1; (d) s² + 1.414 s + 1

</details>

**10.** Find the mistake. An engineer wants to know how a railway rail bends near a wheel. The depth of the rail at the distance x (in metres) from the wheel is built from terms $$e^{sx}$$. The stiffness of the rail and of the ground demand $$s^4 = -4$$. He writes:

> My calculator says $$(-4)^{1/4} = 1 + i$$. So the depth is described by $$e^{(1 + i)x}$$. At the wheel the rail is pressed down by 1 mm. Ten metres further on, the size is $$e^{10} = 22{,}026$$ times as large. That would be 22 m. The value −4 must have been measured wrongly.

The value −4 is right. Find the mistake, say how he could have noticed it, and find the right rates.

<details class="check" markdown="1">
<summary>Solution</summary>

He took one root and forgot the other three. $$s^4 = -4$$ has the solutions $$1 + i$$, $$-1 + i$$, $$-1 - i$$ and $$1 - i$$ (Problem 2b). The calculator returned the principal root, which has the smallest positive angle. It knows nothing about rails.

The equation allows all four rates. The situation must choose. Far from the wheel the rail is not moved at all, so only terms that die out are possible. Those are the rates with a negative real part: $$s = -1 + i$$ and $$s = -1 - i$$. Their size after 10 m is $$e^{-10} = 0.000045$$. The 1 mm has become 0.00005 mm.

He could have noticed it by counting: an equation of degree 4, and only one solution in his notes. And the result itself was a warning. When a sensible equation gives an absurd result, look first for a solution that was dropped, and only then doubt the measurement.

{% include figure.html name="pow-rail" caption="The depth of the rail near the wheel, built from the two rates that die out, and the curve of the rate that was used by mistake." %}

**Check.** The two rates together give curves of the form $$e^{-x}$$ times a mixture of cos x and sin x. For a rail pressed at one point the textbooks give $$e^{-x}(\cos x + \sin x)$$. It is 1 at the wheel, 0.51 at 1 m and 0.07 at 2 m. A little beyond 2.36 m it is slightly negative: there the rail rises a little above its place.

**Answer:** One root of four was used, and it is one that grows. The usable rates are −1 ± i.

</details>

### Stretch

**11.** The pentagon with ruler and compass. Let $$\omega = e^{2\pi i/5}$$ and $$x = \omega + \omega^4$$.

(a) Why is $$x = 2\cos 72°$$? (b) Show that $$x^2 + x = 1$$, and find cos 72° exactly. (c) What does the other solution of the quadratic mean? (d) Draw a regular pentagon in a circle of radius 10 cm, with nothing but a ruler and a pair of compasses.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\omega^4 = \omega^{-1}$$ is the mirror image of ω. The sum of a number and its mirror image is twice the real part.

(b) Square and use the clock with five hours:

$$x^2 = \omega^2 + 2\omega^5 + \omega^8 = \omega^2 + 2 + \omega^3$$

Add x: $$x^2 + x = 2 + (\omega + \omega^2 + \omega^3 + \omega^4) = 2 - 1 = 1$$. The bracket is −1 because all five roots add up to 0. So $$x = \tfrac{-1 + \sqrt5}{2} = 0.6180$$, since cos 72° is positive, and

$$\cos 72° = \frac{\sqrt5 - 1}{4} = 0.3090$$

(c) $$\tfrac{-1 - \sqrt5}{2} = -1.618$$ is $$\omega^2 + \omega^3 = 2\cos 144°$$. The calculation never said which of the roots ω is, so it finds the answer for ω² as well.

(d) A square root can be drawn with Pythagoras. Take a right triangle with the short sides 10 cm and 5 cm. Its longest side is $$\sqrt{125} = 5\sqrt5 = 11.18$$ cm. Take away 5 cm: 6.18 cm. Half of it is 3.09 cm, and that is $$10\cos 72°$$. Mark a corner on the circle. On the line from the centre to this corner, mark the point 3.09 cm from the centre. The line at a right angle through this point meets the circle in the two neighbouring corners. Take the distance to them, 11.76 cm, into the compasses and go round.

**Check.** The side of the pentagon is $$2 \cdot 10\sin 36° = 11.76$$ cm.

**Answer:** (a) mirror images add to twice the real part; (b) cos 72° = (√5 − 1)/4 = 0.3090; (c) it is 2 cos 144°; (d) by drawing √125 with a right triangle

</details>

**12.** Splitting what looks unsplittable. (a) Split $$z^4 + 1$$ into two real factors of degree 2. (b) Do the same with $$z^4 + 4$$. (c) Use (b) to prove that $$n^4 + 4$$ is not a prime number for any whole number n > 1. (d) Factor 10,004.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The zeros are the fourth roots of −1: size 1, angles ±45° and ±135°. A pair at the angle ±θ gives $$z^2 - 2\cos\theta\,z + 1$$:

$$z^4 + 1 = (z^2 - \sqrt2\,z + 1)(z^2 + \sqrt2\,z + 1)$$

(b) The zeros are $$1 \pm i$$ and $$-1 \pm i$$. The first pair has the sum 2 and the product 2, the second the sum −2 and the product 2:

$$z^4 + 4 = (z^2 - 2z + 2)(z^2 + 2z + 2)$$

(c) For a whole number n both brackets are whole numbers. Write them as $$(n - 1)^2 + 1$$ and $$(n + 1)^2 + 1$$. For n > 1 both are at least 2. So $$n^4 + 4$$ is a product of two whole numbers greater than 1, and it is not prime. (For n = 1 the first bracket is 1, and $$1 + 4 = 5$$ is prime.)

(d) $$10{,}004 = 10^4 + 4 = (9^2 + 1)(11^2 + 1) = 82 \cdot 122$$.

A question about whole numbers was answered by a walk through the complex numbers. The complex zeros showed where to cut, and in the result there is no trace of i.

**Check.** Multiply out (b): $$(z^2 + 2)^2 - (2z)^2 = z^4 + 4z^2 + 4 - 4z^2 = z^4 + 4$$.

**Answer:** (a) (z² − √2 z + 1)(z² + √2 z + 1); (b) (z² − 2z + 2)(z² + 2z + 2); (c) both factors are at least 2 for n > 1; (d) 82 · 122

</details>

**13.** A theorem about chords. The corners of a regular polygon with n corners lie on a circle of radius 1. Draw the lines from one corner to all the others. Prove that the product of their lengths is n.

(a) Check the claim for the hexagon with a ruler or by calculation. (b) Explain why $$1 + z + z^2 + \dots + z^{n-1} = (z - \omega)(z - \omega^2)\cdots(z - \omega^{n-1})$$. (c) Finish the proof.

<details class="check" markdown="1">
<summary>Solution</summary>

**The plan in words.** Distances are sizes of differences, $$\lvert 1 - \omega^k \rvert$$. A product of such differences is what you get when you put a number into a factored polynomial. So look for the polynomial whose zeros are all roots of 1 except 1 itself.

(a) From one corner of the hexagon the distances are 1, √3, 2, √3 and 1. The product is $$1 \cdot 3 \cdot 2 \cdot 1 = 6$$.

(b) The n-th roots of 1 are the zeros of $$z^n - 1$$, so $$z^n - 1 = (z - 1)(z - \omega)\cdots(z - \omega^{n-1})$$. The geometric sum gives $$z^n - 1 = (z - 1)(1 + z + \dots + z^{n-1})$$. Divide both by $$z - 1$$. The two quotients agree for all z except possibly z = 1. So their difference is a polynomial with infinitely many zeros. A polynomial that is not zero everywhere has at most as many zeros as its degree, because each zero splits off a factor (lesson 3.6). So the difference is zero everywhere, and the two agree at z = 1 too.

(c) Put z = 1. On the left stand n terms, each 1, so the value is n. On the right stands $$(1 - \omega)(1 - \omega^2)\cdots(1 - \omega^{n-1})$$. Take the size of both sides. The size of a product is the product of the sizes:

$$n = \lvert 1 - \omega \rvert \cdot \lvert 1 - \omega^2 \rvert \cdots \lvert 1 - \omega^{n-1} \rvert$$

These are the lengths of the lines from the corner 1 to all the others.

**Check.** For the triangle: √3 · √3 = 3. For the square: √2 · 2 · √2 = 4.

**Answer:** Put z = 1 into 1 + z + … + zⁿ⁻¹ = (z − ω)…(z − ωⁿ⁻¹) and take sizes.

</details>

## In a paper

F. Knöppel, K. Crane, U. Pinkall and P. Schröder, "Globally Optimal Direction Fields", ACM Transactions on Graphics 32 (SIGGRAPH), 2013.

Computer models of faces, cars and animals are covered with a net of small cells. Artists and engineers like cells with four corners, laid out like the streets of a well-planned town. To build such a net, a program first needs a small **cross** at every point of the surface. The arms of the cross say in which directions the lines of the net should run there. Neighbouring crosses should fit together smoothly.

Now you can see the difficulty. A cross with an arm at 10° also has arms at 100°, 190° and 280°. It has four names. To compare or to average crosses, all four have to count as the same. The authors solve this in one sentence:

> we represent n-direction fields by storing the nth power of a complex number at each vertex

A vertex is a corner of the net, and for crosses n is 4. Under their Figure 5 they give the reason:

> directions that differ in angle by some multiple of 2π/n become indistinguishable when raised to the nth power.

That is Example 3, with 4 in place of 2. To get the arms back, the paper takes the stored number $$u = b\,e^{i\varphi}$$ and computes "the nth roots"

$$b^{1/n}\,e^{i(\varphi/n + 2k\pi/n)}, \qquad k = 0, \dots, n - 1$$

This is the formula of Step 4, letter for letter.

**Do it by hand.** A point has three neighbours. Their crosses have arms at 12°, 78° and −7°. Which cross fits best in the middle?

The mean of the three angles is 27.7°. For a cross that is a bad answer. The second one has an arm at 78°, so it also has one at −12°, and all three crosses are nearly upright. Use fourth powers of numbers of size 1:

| arm | 12° | 78° | −7° |
| --- | --- | --- | --- |
| four times the angle | 48° | 312° | −28° |
| fourth power | 0.669 + 0.743i | 0.669 − 0.743i | 0.883 − 0.469i |

The mean is $$0.740 - 0.156i$$, with the size 0.757 and the angle −11.9°. A quarter of that is −3.0°. So the best cross has its arms at −3°, 87°, 177° and 267°.

{% include figure.html name="pow-cross" caption="Left: the three neighbouring crosses, and in the middle the one that was found. Right: their fourth powers on the unit circle, with the mean." %}

**How different are two crosses?** The paper measures $$\lvert u_1 - u_2 \rvert^2$$. If the crosses are turned against each other by Δ, their fourth powers are 4Δ apart, and

$$\lvert e^{4i\alpha} - e^{4i\beta} \rvert^2 = 2 - 2\cos 4\Delta$$

It is 0 for Δ = 0 and for Δ = 90°, and it is largest, 4, for Δ = 45°. That is what one would want from a measure for crosses. And if two crosses differ by exactly 45°, their fourth powers cancel, and the mean is 0. The number 0 has no direction. The method does not invent a compromise where none exists.

**Where the net must break.** Walk once round a point of the surface, and suppose that the stored number u turns by one full turn on the way. Then u is back where it was, and the crosses at the start and at the end are the same. But each single arm, followed step by step, has turned by only a quarter of a full turn. It has become its neighbour. At the point in the middle the net cannot have four regular corners. Three or five lines meet there. The paper calls such points singularities and shows, for example in its Figure 2, what they look like for arrows, lines and crosses. Look at the wire model of a face, and you will find them near the nose and the corners of the mouth.

**Read the claim closely.** The title says "globally optimal". Optimal always means: the best according to some measure. The paper's measure for smoothness has a knob, a number s that can be set between −1 and 1. Under Figure 3 the authors show one surface with two different results, for s = 0 and s = 1, and write that both "are global minimizers". One has straighter lines, the other has fewer singularities. So "globally optimal" does not mean that there is one best net. It means: once you have chosen what you want to measure, the method finds the best of all possibilities, and does not get stuck halfway like the methods before it. Whenever you read "optimal", look for the sentence that says according to what.

## In code

Optional. Nothing later depends on it.

The function `roots` is the three moves of Step 4. The program uses it on the numbers of this lesson, and it raises every root to the n-th power to check it. The last lines show the principal root, the only one that Python's `**` returns.

```python
"""Find all n-th roots of a complex number, and check them."""

import cmath
import math


def roots(w, n):
    """The root of the size, the angle over n, then steps of a full turn / n."""
    size = abs(w) ** (1 / n)
    first = cmath.phase(w) / n
    step = 2 * math.pi / n
    return [cmath.rect(size, first + k * step) for k in range(n)]


def show(name, w, n):
    print(f"{name}, n = {n}")
    for z in roots(w, n):
        angle = math.degrees(cmath.phase(z)) % 360
        ok = abs(z**n - w) < 1e-9 * max(1, abs(w))
        re, im = round(z.real, 4) + 0.0, round(z.imag, 4) + 0.0
        print(f"  {re:+8.4f} {im:+8.4f} i   at {angle:6.2f} degrees"
              f"   {'ok' if ok else 'WRONG'}")


def main():
    show("8i, the logo", 8j, 3)
    show("-4, the rail", -4, 4)
    show("4 + 4 * sqrt(3) i, the boxes", 4 + 4 * math.sqrt(3) * 1j, 3)
    principal = (-8) ** (1 / 3)
    print("Python's cube root of -8:"
          f" {principal.real:.4f} {principal.imag:+.4f} i")


if __name__ == "__main__":
    main()
```

```text
8i, the logo, n = 3
   +1.7321  +1.0000 i   at  30.00 degrees   ok
   -1.7321  +1.0000 i   at 150.00 degrees   ok
   +0.0000  -2.0000 i   at 270.00 degrees   ok
-4, the rail, n = 4
   +1.0000  +1.0000 i   at  45.00 degrees   ok
   -1.0000  +1.0000 i   at 135.00 degrees   ok
   -1.0000  -1.0000 i   at 225.00 degrees   ok
   +1.0000  -1.0000 i   at 315.00 degrees   ok
4 + 4 * sqrt(3) i, the boxes, n = 3
   +1.8794  +0.6840 i   at  20.00 degrees   ok
   -1.5321  +1.2856 i   at 140.00 degrees   ok
   -0.3473  -1.9696 i   at 260.00 degrees   ok
Python's cube root of -8: 1.0000 +1.7321 i
```

**Your turn.** Which loads can a centrifuge take? Write a function `balanced(n)` that returns all numbers of tubes from 1 to n which can be balanced in n slots. Let it try every set of slots, add up the roots of 1, and test if the size of the sum is below 0.000000001. (The test for exactly 0 would fail, because a computer rounds.) Run it for n = 6, 7, 10 and 12. Then look at the results and guess a rule.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from itertools import combinations


def balanced(n):
    """All numbers of tubes that can be balanced in n slots."""
    slots = [cmath.exp(2j * math.pi * k / n) for k in range(n)]
    good = []
    for k in range(1, n + 1):
        if any(abs(sum(tubes)) < 1e-9 for tubes in combinations(slots, k)):
            good.append(k)
    return good


for n in (6, 7, 10, 12):
    print(f"{n:2} slots: {balanced(n)}")
```

```text
 6 slots: [2, 3, 4, 6]
 7 slots: [7]
10 slots: [2, 4, 5, 6, 8, 10]
12 slots: [2, 3, 4, 5, 6, 7, 8, 9, 10, 12]
```

For 12 slots only 1 and 11 fail, as in Problem 8. For 7 slots nothing works except a full machine, because 7 is a prime number and there is no smaller polygon to use. For 10 slots, 3 tubes fail and 7 tubes fail, although 7 = 2 + 5: a pair and a pentagon always share a slot. The rule was proved by Gary Sivek in 2010: k tubes can be balanced in n slots exactly when both k and n − k are sums of prime divisors of n. A divisor may be used several times, and 0 counts as an empty sum. For n = 10 and k = 7, the other number is 3, and 3 is not a sum of twos and fives.

</details>
