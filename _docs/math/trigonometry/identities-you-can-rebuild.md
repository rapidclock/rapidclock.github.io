---
title: "Identities You Can Rebuild"
description: "Two formulas that look different can say the same thing. A formula sheet lists dozens of trigonometric identities with signs that nobody remembers for long. Here they all come from one equation and a few pictures on the unit circle: the circle's own equation, three mirrors and three turns. You learn to rebuild any of them in seconds, to use them to change the form of an expression, to decide whether two formulas are the same, and to see what an identity does not give you."
level: Intermediate
time: 130 min
math: true
prereqs:
  - /math/trigonometry/inverse-trigonometric-functions/
  - /math/trigonometry/sine-waves/
next:
  - /math/trigonometry/angle-sums/
---

## The problem

Lesson 6.6 used the declination of the Sun, δ. It is the angle of the Sun above the equator of the sky, and it swings between 23.44° in June and −23.44° in December. Engineers who plan solar panels need it for every day of the year. The documentation of pvlib, a widely used open-source program library for solar energy, gives a formula for it. The page was read for this lesson in December 2026. It says:

> Declination can be expressed using either sine or cosine:

and then, with n for the number of the day in the year, 1 for 1 January:

$$\begin{aligned} \delta &= 23.45° \sin\!\left(\frac{360°}{365}\,(n + 284)\right) \\[4pt] &= -23.45° \cos\!\left(\frac{360°}{365}\,(n + 10)\right) \end{aligned}$$

The page writes the full turn as 2π. Here it is 360°, and nothing else is changed. The page credits the formula to a paper by P. I. Cooper from 1969, by way of a standard textbook of solar engineering.

Look at the two sides. One has a sine and the other a cosine. One has a plus sign in front and the other a minus sign. One adds 284 to the day and the other adds 10. And between them stands an equals sign. Is it right?

Try day 100, the 10th of April.

- **Left.** $$\tfrac{360°}{365} \cdot 384 = 378.74°$$, and $$\sin 378.74° = 0.3213$$. So $$\delta = 23.45° \cdot 0.3213 = 7.53°$$.
- **Right.** $$\tfrac{360°}{365} \cdot 110 = 108.49°$$, and $$\cos 108.49° = -0.3171$$. So $$\delta = -23.45° \cdot (-0.3171) = 7.44°$$.

Close, and not equal. Here are more days.

| Day n | Date | Left side | Right side |
| --- | --- | --- | --- |
| 1 | 1 January | −23.01° | −23.03° |
| 50 | 19 February | −11.93° | −12.02° |
| 100 | 10 April | 7.53° | 7.44° |
| 172 | 21 June | 23.45° | 23.45° |
| 266 | 23 September | −1.01° | −0.91° |
| 355 | 21 December | −23.45° | −23.45° |

The two columns agree to the last digit on some days and differ by a tenth of a degree on others. What is going on? Is one side a rounded copy of the other? Is the equals sign a slip? Could the two drift further apart on a day that the table does not show?

Testing cannot answer that. You could work through all 365 days and still not know **why** the columns behave as they do, and for the next pair of formulas you would have to start again.

{% include figure.html name="idn-decl" caption="The left-hand formula over one year. On this scale the right-hand formula lies on top of it. The question is whether they are the same curve." %}

The tools that settle such a question in three lines are **identities**: statements such as $$\sin(x + 360°) = \sin x$$ that hold for every angle. Lessons 6.2 to 6.6 have shown you about twenty of them, one at a time. Nobody keeps twenty formulas and their signs in memory for long, and a wrong sign is the most common mistake in all of trigonometry. This lesson shows that they are one equation and a few pictures on the unit circle. With the pictures you can rebuild any of them in seconds. Then it shows what identities are for: to turn one form of an expression into another, and to decide whether two formulas say the same thing.

## Building the idea

### Step 1: An identity holds for every angle

Compare two statements.

$$\sin\theta = 0.5 \qquad\qquad \sin(\theta + 360°) = \sin\theta$$

The first is true for some angles, 30° and 150° among them, and false for all others. It is an **equation**, and it asks a question: for which angles? Lesson 6.9 is about that. The second is true for every angle. It is an **identity**, and it asks nothing. It says that its two sides are two ways of writing the same thing, so that you may always put one in the place of the other.

How do you tell which kind a statement is? Take the claim $$\sin 2\theta = 2 \sin\theta$$.

| θ | 0° | 180° | 360° | 30° |
| --- | --- | --- | --- | --- |
| sin 2θ | 0 | 0 | 0 | 0.866 |
| 2 sin θ | 0 | 0 | 0 | 1 |

Three angles agree, and the fourth does not. That settles it: one angle at which the two sides differ shows that a statement is not an identity. It is a counterexample, in the sense of [lesson 2.6](/math/reading-and-reasoning/direct-proof-and-counterexample/). The other direction does not work. No number of agreeing angles shows that a statement **is** an identity. That takes a reason which covers all angles at once. On the unit circle the reasons are pictures.

One piece of small print belongs to "every angle": it means every angle at which both sides have a value. $$\tan\theta = \tfrac{\sin\theta}{\cos\theta}$$ is an identity, and it says nothing at 90°.

### Step 2: The circle's own equation

By lesson 6.3 the angle θ belongs to a point P on the unit circle, and its coordinates are $$x = \cos\theta$$ and $$y = \sin\theta$$. Every point of that circle is at the distance 1 from the centre. By Pythagoras, as in [lesson 5.12](/math/advanced-algebra/conic-sections/), that means $$x^2 + y^2 = 1$$. Put the two names in:

$$\cos^2\theta + \sin^2\theta = 1$$

Here $$\sin^2\theta$$ is the usual way of writing $$(\sin\theta)^2$$. Lesson 6.2 found this for the angles of a right triangle. Now it holds for every angle, because the point is on the circle wherever it is. At 130° the point lies in quadrant two, at $$(-0.6428, 0.7660)$$. The x is negative, and its square does not care: $$0.4132 + 0.5868 = 1.0000$$.

{% include figure.html name="idn-pythagoras" caption="The point of 130° and the right triangle under it. Its two short sides are 0.6428 and 0.7660 long, and its long side is the radius, 1." %}

This is the **Pythagorean identity**. Two more forms come from it by division. Divide every term by $$\cos^2\theta$$, or by $$\sin^2\theta$$:

$$\tan^2\theta + 1 = \sec^2\theta \qquad\qquad 1 + \cot^2\theta = \csc^2\theta$$

Lesson 6.5 read these two off one triangle in three sizes. Each holds wherever its functions have values. At 130°: $$\tan 130° = -1.192$$ and $$\sec 130° = -1.556$$, and both $$1 + 1.192^2$$ and $$1.556^2$$ are 2.421.

You will use the first form all the time in the shapes

$$\sin^2\theta = 1 - \cos^2\theta \qquad\qquad \cos^2\theta = 1 - \sin^2\theta$$

They turn the square of one function into the other function. Note that they give squares. Step 8 comes back to that.

### Step 3: Three mirrors

Take a point $$P = (x, y)$$ on the circle, with the angle θ, and reflect it. A mirror image of a point on the circle is again on the circle, so it has an angle of its own. Its coordinates are the old ones, swapped or with a changed sign. Each mirror gives a pair of identities.

**The mirror in the x-axis: θ becomes −θ.** The image is $$(x, -y)$$. It is the point that you reach by turning the same amount the other way.

$$\cos(-\theta) = \cos\theta \qquad\qquad \sin(-\theta) = -\sin\theta$$

The cosine is an even function, and the sine is an odd one. The tangent, a sine divided by a cosine, is odd as well.

**The mirror in the y-axis: θ becomes 180° − θ.** The image is $$(-x, y)$$. It is the point that you reach by turning θ backwards from the direction of 180°.

$$\begin{aligned} &\sin(180° - \theta) = \sin\theta \\[4pt] &\cos(180° - \theta) = -\cos\theta \end{aligned}$$

**The mirror in the diagonal y = x: θ becomes 90° − θ.** The image is $$(y, x)$$. This mirror swaps the two axes. So an angle that was counted from the x-axis towards the y-axis is afterwards counted from the y-axis towards the x-axis.

$$\sin(90° - \theta) = \cos\theta \qquad\qquad \cos(90° - \theta) = \sin\theta$$

This is the complement rule of lesson 6.2, now for every angle.

{% include figure.html name="idn-mirrors" caption="The point of 35° and its three mirror images. Each image has the same two numbers as coordinates, 0.8192 and 0.5736, swapped or with one sign changed." %}

With θ = 35° the point is $$(0.8192, 0.5736)$$.

| Mirror | New angle | New point | Read off |
| --- | --- | --- | --- |
| x-axis | −35° | (0.8192, −0.5736) | sin(−35°) = −0.5736 |
| y-axis | 145° | (−0.8192, 0.5736) | cos 145° = −0.8192 |
| diagonal | 55° | (0.5736, 0.8192) | sin 55° = 0.8192 |

### Step 4: Three turns

Now turn the point round the centre.

**A full turn: θ becomes θ + 360°.** The point comes back to itself, and nothing changes. The same holds for any whole number of full turns, forwards or backwards.

**Half a turn: θ becomes θ + 180°.** The point goes to the opposite side of the circle, to $$(-x, -y)$$.

$$\begin{aligned} &\sin(\theta + 180°) = -\sin\theta \\[4pt] &\cos(\theta + 180°) = -\cos\theta \end{aligned}$$

The two minus signs cancel in the quotient, so $$\tan(\theta + 180°) = \tan\theta$$. That is the period of the tangent from lesson 6.5. Half a turn backwards, θ − 180°, ends at the same point, because the two differ by a full turn.

**A quarter turn: θ becomes θ + 90°.** Think of the right triangle under the point, with the side x along the x-axis and the side y standing up. Turn it by 90° round the centre. The side that lay along the x-axis now stands up along the y-axis, so the new height is the old x. The side that stood up now lies along the negative x-axis, so the new x is the old y with a minus sign. The point goes to $$(-y, x)$$.

$$\begin{aligned} &\cos(\theta + 90°) = -\sin\theta \\[4pt] &\sin(\theta + 90°) = \cos\theta \end{aligned}$$

**A quarter turn back: θ becomes θ − 90°.** The same triangle turned the other way gives $$(y, -x)$$.

$$\begin{aligned} &\cos(\theta - 90°) = \sin\theta \\[4pt] &\sin(\theta - 90°) = -\cos\theta \end{aligned}$$

{% include figure.html name="idn-turns" caption="The point of 35° turned by a quarter turn and by half a turn. The triangle under the point is carried along. After a quarter turn its two short sides have changed places." %}

On a graph a turn is a shift. $$\sin(\theta + 90°) = \cos\theta$$ says, by the rules of [lesson 3.3](/math/functions/transformations/), that the cosine curve is the sine curve moved 90° to the left. The two waves have the same shape and are a quarter of a period apart. Lesson 6.4 called that a phase of 90°.

{% include figure.html name="idn-shift" caption="The sine and the cosine. Move the sine curve 90° to the left, and it lies on the cosine curve. Move it 180°, and it lies on its own mirror image." %}

### Step 5: Rebuilding any of them in ten seconds

That makes about twenty formulas already, and there are more of the same kind: what is $$\sin(270° - \theta)$$? Do not look it up, and do not try to remember it. Rebuild it.

1. **Think of θ as a small angle, about 20°.** Its point lies far to the right and a little up. So $$\cos\theta$$ is large, 0.94, and $$\sin\theta$$ is small, 0.34.
2. **Find the point of the new angle.** 270° − 20° is 250°. That point lies near the bottom of the circle, a little to the left.
3. **Read its coordinate, by size and by sign.** The height of that point is large and negative. Large means cos θ, and negative means a minus sign.

$$\sin(270° - \theta) = -\cos\theta$$

The x of that point is small and negative, so $$\cos(270° - \theta) = -\sin\theta$$ comes with it for nothing. A calculator agrees: $$\sin 250° = -0.9397$$, and $$\cos 20° = 0.9397$$.

{% include figure.html name="idn-rebuild" caption="The test with a small angle. The point of 20° is far right and a little up. The point of 250° is far down and a little left, so its height is minus the cosine of 20°." %}

Why can one angle decide a question about all angles? Because the answer was never open to more than four cases. An angle such as 270° − θ comes from θ by the mirrors and turns of Steps 3 and 4. Each of them swaps the two coordinates or changes a sign, and does nothing else. So the answer has to be one of $$\sin\theta$$, $$-\sin\theta$$, $$\cos\theta$$ and $$-\cos\theta$$. At 20° these four are 0.34, −0.34, 0.94 and −0.94, and they cannot be mixed up.

You will notice a pattern after a few of these. With 90° and 270° the sine and the cosine change places, because the new point lies near the y-axis. With 180° and 360° they keep their places, because it lies near the x-axis. The sign is whatever the picture shows.

| Angle | Its sine | Its cosine |
| --- | --- | --- |
| −θ | −sin θ | cos θ |
| 90° − θ | cos θ | sin θ |
| 90° + θ | cos θ | −sin θ |
| 180° − θ | sin θ | −cos θ |
| 180° + θ | −sin θ | −cos θ |
| 270° − θ | −cos θ | −sin θ |
| 270° + θ | −cos θ | sin θ |
| 360° − θ | −sin θ | cos θ |

The table is here so that you can check yourself. Cover it, and rebuild three of its lines.

### Step 6: The two formulas of the library

Now the opening takes three lines.

**The left side.** The number 284 is 365 − 81. So

$$\frac{360°}{365}\,(n + 284) = \frac{360°}{365}\,(n - 81) + 360°$$

A full turn changes nothing in a sine. The left side is $$23.45° \sin\!\left(\tfrac{360°}{365}(n - 81)\right)$$. It is a sine wave that starts on day 81, the 22nd of March, close to the start of spring. Counting 284 days forwards and counting 81 days back end on the same day of the year.

**The right side.** By Step 4, $$\sin(x - 90°) = -\cos x$$. So a minus cosine is a sine a quarter of a turn late. A quarter of a turn is a quarter of the year, $$\tfrac{365}{4} = 91.25$$ days:

$$\begin{aligned} &-\cos\!\left(\frac{360°}{365}\,(n + 10)\right) \\[4pt] &\quad = \sin\!\left(\frac{360°}{365}\,(n + 10) - 90°\right) \\[4pt] &\quad = \sin\!\left(\frac{360°}{365}\,(n - 81.25)\right) \end{aligned}$$

The right side is $$23.45° \sin\!\left(\tfrac{360°}{365}(n - 81.25)\right)$$.

**The verdict.** Both sides are the same sine wave, with the same height and the same period. One starts on day 81 and the other on day 81.25. The right side is the left side six hours later. So the equals sign is not exact, and now you know how inexact it is without testing a single day. By lesson 6.4 a sine wave changes fastest on its midline, at the rate Aω. Here that is $$23.45° \cdot \tfrac{2\pi}{365} = 0.40°$$ a day, so in a quarter of a day the declination changes by 0.10° at most. That is the gap of the table. It is widest in late March and late September, where the wave is steepest, and it vanishes in June and December, where the wave is flat.

A tenth of a degree is a fifth of the width of the Sun's disc. And both sides are a simple model of the Sun: on 23 September, at the start of autumn, the true declination is close to 0°, and both formulas miss it by about a degree. For planning solar panels the two sides are as good as equal. A reader who needs to know that, and not to hope it, needs the two identities.

### Step 7: Changing the form of an expression

Most of the work with identities is of one kind: an expression is given, and another form of it is wanted, because it is shorter, or easier to compute, or easier to compare with something else. A few moves do nearly all of it.

- **Write everything with sines and cosines.** The other four functions are quotients of these two.
- **Bring fractions to a common denominator.**
- **Look for $$\sin^2\theta + \cos^2\theta$$,** and replace it by 1.
- **Look for $$1 - \cos^2\theta$$ and $$1 - \sin^2\theta$$.** They are $$\sin^2\theta$$ and $$\cos^2\theta$$, and they are also differences of squares, so $$1 - \cos^2\theta = (1 - \cos\theta)(1 + \cos\theta)$$.

Two short ones.

$$\begin{aligned} (\sin\theta + \cos\theta)^2 &= \sin^2\theta + 2\sin\theta\cos\theta \\[4pt] &\quad {} + \cos^2\theta \\[4pt] &= 1 + 2\sin\theta\cos\theta \end{aligned}$$

$$\begin{aligned} \sec\theta - \cos\theta &= \frac{1}{\cos\theta} - \frac{\cos^2\theta}{\cos\theta} \\[4pt] &\quad = \frac{1 - \cos^2\theta}{\cos\theta} \\[4pt] &= \frac{\sin^2\theta}{\cos\theta} = \sin\theta\tan\theta \end{aligned}$$

When the task is to show that two given expressions are equal, there is a rule of the game. **Work on one side until it turns into the other, or work on each side by itself until the two meet.** Do not write the claim down and then do the same thing to both of its sides. The reason is a matter of logic. From a false statement you can reach a true one: square both sides of $$-1 = 1$$, and you get $$1 = 1$$. So arriving at something true proves nothing about the place where you started.

### Step 8: What an identity does not give you

Three limits, each of which is the cause of real mistakes.

**It does not give a sign after a square root.** From the Pythagorean identity, $$\cos^2\theta = 1 - \sin^2\theta$$ for every angle. Take the root on both sides, and the result is

$$\sqrt{1 - \sin^2\theta} = \lvert\cos\theta\rvert$$

with the bars of the absolute value. A square root is never negative, and a cosine often is. The identity gives the size of the cosine. The sign has to come from somewhere else, usually from the quadrant. Lesson 6.6 said the same about its triangles.

**It says nothing where a side has no value.** $$\tan\theta \cdot \cot\theta = 1$$ is an identity. At 0° the cotangent has no value, so the left side has none, although the right side is 1. In the same way $$\tfrac{\sin^2\theta}{\sin\theta} = \sin\theta$$ holds except at 0° and 180°, where the left side is 0 divided by 0. On paper such holes are small print. In a program they are divisions by zero.

**It does not let you take the sine apart.** The sine is a function, and its brackets are not the brackets of a product. $$\sin 2\theta$$ is not $$2\sin\theta$$, as Step 1 showed. $$\sin(\theta + 90°)$$ is $$\cos\theta$$, and not $$\sin\theta + \sin 90°$$. What $$\sin(\alpha + \beta)$$ is for two angles of any size is the subject of lesson 6.8.

## Where the formula comes from

**The mirrors.** Why does the mirror in the x-axis send the angle θ to −θ? The angle is the turn from the positive x-axis to the point. The mirror leaves that axis where it is and turns every counter-clockwise turn into a clockwise one of the same size. The mirror in the y-axis sends the positive x-axis to the negative one, the direction of 180°, and also reverses the sense of turning. So the image is reached from 180° by turning θ backwards: 180° − θ. The mirror in the diagonal sends the positive x-axis to the positive y-axis, the direction of 90°, and reverses the sense: 90° − θ.

**Two mirrors make a turn.** Reflect first in the x-axis and then in the diagonal. The point $$(x, y)$$ goes to $$(x, -y)$$ and then to $$(-y, x)$$, the quarter turn of Step 4. In angles: θ goes to −θ, and then to $$90° - (-\theta) = \theta + 90°$$. So the quarter-turn identities follow from two mirror identities:

$$\sin(\theta + 90°) = \sin(90° - (-\theta)) = \cos(-\theta) = \cos\theta$$

In the same way the two mirrors in the axes, one after the other, make half a turn. Problem 12 takes this further. It means that the three mirrors are enough, and the turns come from them.

**The two other Pythagorean forms.** Divide $$\cos^2\theta + \sin^2\theta = 1$$ by $$\cos^2\theta$$, term by term: $$1 + \tfrac{\sin^2\theta}{\cos^2\theta} = \tfrac{1}{\cos^2\theta}$$. The quotient is $$\tan^2\theta$$, and the right side is $$\sec^2\theta$$. The division is allowed where $$\cos\theta$$ is not 0, and those are the angles where the tangent and the secant have values.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Keep four things. The point of θ is $$(\cos\theta, \sin\theta)$$, and it lies on the circle $$x^2 + y^2 = 1$$. A mirror swaps the coordinates or changes one sign. A quarter turn sends $$(x, y)$$ to $$(-y, x)$$. And when in doubt, try it with 20°.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A third filter that lets light through

A polarising filter, as in sunglasses, lets through the light that swings along one direction, its axis. The light of a lamp swings in all directions, and a first filter lets half of it through. That light now swings along the axis of the filter. If it meets a second filter whose axis is turned by the angle θ against the first, the fraction $$\cos^2\theta$$ of it passes. The French engineer Étienne-Louis Malus found this rule in 1809.

- (a) Two filters are crossed, with their axes at 90°. How much of the lamp's light passes?
- (b) A third filter is put **between** the two, with its axis at the angle θ to the first. Find a formula for the fraction that passes now.
- (c) At which angle θ does the most light pass, and how much is that?

**Asked.** The fraction of the light behind the last filter, as a formula in θ, and its largest value.

**Plan.** Multiply the fractions, filter by filter. Between the middle filter and the last one the angle is 90° − θ. A cosine of 90° − θ is a sine, by the mirror in the diagonal. For the largest value use that $$\cos^2\theta$$ and $$\sin^2\theta$$ always add up to 1.

{% include figure.html name="idn-polar" caption="Three filters in a row. The axis of the middle one is turned by θ against the first, and the axis of the last one by 90° − θ against the middle one." %}

**Work.** (a) $$\tfrac{1}{2} \cos^2 90° = 0$$. Nothing passes.

(b) The first filter passes $$\tfrac{1}{2}$$. The middle one passes the fraction $$\cos^2\theta$$ of that, and the light behind it swings along the middle axis. The last one passes the fraction $$\cos^2(90° - \theta)$$ of that.

$$\frac{1}{2} \cdot \cos^2\theta \cdot \cos^2(90° - \theta) = \frac{1}{2} \cos^2\theta \, \sin^2\theta$$

| θ | 0° | 15° | 30° | 45° | 60° | 75° | 90° |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cos² θ | 1 | 0.933 | 0.75 | 0.5 | 0.25 | 0.067 | 0 |
| sin² θ | 0 | 0.067 | 0.25 | 0.5 | 0.75 | 0.933 | 1 |
| Fraction | 0 | 0.031 | 0.094 | 0.125 | 0.094 | 0.031 | 0 |

(c) The two numbers $$\cos^2\theta$$ and $$\sin^2\theta$$ are not negative, and their sum is 1 at every angle. By [lesson 5.10](/math/advanced-algebra/inequalities-as-tools/) the product of two numbers with a fixed sum is largest when the two are equal. So the best is $$\cos^2\theta = \sin^2\theta = \tfrac{1}{2}$$, at 45°, and the fraction is $$\tfrac{1}{2} \cdot \tfrac{1}{2} \cdot \tfrac{1}{2} = \tfrac{1}{8}$$.

**Close.** The table agrees: 0.125 at 45° is its largest entry. It is symmetric, and it has to be: putting 90° − θ in the place of θ swaps the two factors and leaves the product alone. And the result is strange enough to check against the question. A filter only ever blocks light. Yet with a third filter in the middle, an eighth of the light gets through two filters that let nothing through by themselves. The middle filter turns the direction in which the light swings, and that is the whole effect.

**Answer:** (a) Nothing. (b) $$\tfrac{1}{2} \cos^2\theta \sin^2\theta$$. (c) At 45°, and then one eighth of the lamp's light passes.

### Example 2: One value, two recipes

Show that

$$\frac{1 - \cos\theta}{\sin\theta} = \frac{\sin\theta}{1 + \cos\theta}$$

for every angle at which both sides have a value. Then work out both sides for θ = 0.001° on a calculator that shows 10 digits.

**Asked.** A proof that the two sides are equal, and two numbers.

**Plan.** The left side holds $$1 - \cos\theta$$. Its partner is $$1 + \cos\theta$$, because the product of the two is $$1 - \cos^2\theta$$, and that is $$\sin^2\theta$$. So multiply the top and the bottom of the left side by $$1 + \cos\theta$$, and work on that side only.

**Work.**

$$\begin{aligned} \frac{1 - \cos\theta}{\sin\theta} &= \frac{(1 - \cos\theta)(1 + \cos\theta)}{\sin\theta\,(1 + \cos\theta)} \\[4pt] &= \frac{1 - \cos^2\theta}{\sin\theta\,(1 + \cos\theta)} \\[4pt] &= \frac{\sin^2\theta}{\sin\theta\,(1 + \cos\theta)} = \frac{\sin\theta}{1 + \cos\theta} \end{aligned}$$

Two steps need a condition. Multiplying the top and the bottom by $$1 + \cos\theta$$ is allowed where that is not 0. Cancelling $$\sin\theta$$ is allowed where that is not 0.

A test with an angle that is not special, 50°: the left side is $$\tfrac{1 - 0.6428}{0.7660} = 0.4663$$, and the right side is $$\tfrac{0.7660}{1.6428} = 0.4663$$.

Your move: at which angles does each side have no value? Then work out both sides for 0.001°. The calculator shows $$\cos 0.001° = 0.9999999998$$ and $$\sin 0.001° = 0.00001745329252$$. Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

**The holes.** The left side has no value where $$\sin\theta = 0$$: at 0°, at 180°, and at every multiple of 180°. The right side has no value where $$\cos\theta = -1$$: at 180° and every full turn from it. So the two sides are not alike at 0°. There the left side is 0 divided by 0, and the right side is $$\tfrac{0}{2} = 0$$. The right side fills a hole of the left side. At 180° neither has a value, and near 180° both grow beyond all bounds.

**The numbers.**

$$\begin{aligned} &\text{left: } \frac{1 - 0.9999999998}{0.00001745329252} \\[4pt] &\quad = \frac{0.0000000002}{0.00001745329252} = 1.146 \cdot 10^{-5} \end{aligned}$$

$$\text{right: } \frac{0.00001745329252}{1.9999999998} = 8.727 \cdot 10^{-6}$$

The two sides of an identity, and the two results differ by 31%. The right one is correct. The left one took the difference of two numbers that agree in their first nine digits, and what was left of ten digits was a single one. (Does your own calculator give 8.727 · 10⁻⁶ on the left as well? Then it keeps a few hidden digits beyond the ten that it shows. At 0.00001° most of them have run out too.) That is the trap of [lesson 5.11](/math/advanced-algebra/partial-fractions/), where a formula lost its digits in the same way.

</details>

**Close.** As mathematics the two sides are equal. As recipes for a calculation they are not. Near 0° the right side is the good one. Near 180° it is the other way round: there $$1 + \cos\theta$$ is the difference of two nearly equal numbers, and the left side is safe. This is what identities are for in practice. They let you choose the form that suits the numbers you have.

{% include figure.html name="idn-holes" caption="Both sides of Example 2 as one curve. At 0° the left side has a hole, and the right side has the value 0. At 180° and at −180° neither side has a value." %}

**Answer:** The proof is the chain above. At 0.001° the left side gives 1.146 · 10⁻⁵ on a ten-digit calculator and the right side gives 8.727 · 10⁻⁶, which is correct.

### Example 3: Off the usual path. A tracker that turns back at noon

A sun tracker turns a solar panel after the Sun. For every moment of the day its program knows the compass bearing A of the Sun: 90° is east, 180° is south and 270° is west. By lesson 6.3 the direction to the Sun then has the east part $$\sin A$$ and the north part $$\cos A$$. To save memory, an early version of the program stored only one number for each moment, $$c = \cos A$$. A later programmer needed the other part and wrote one line, with the comment "identity":

$$s = \sqrt{1 - c^2}$$

The line was tested at 9 in the morning, with the Sun at A = 120°, and at noon, with A = 180°. It passed.

- (a) Check the line for A = 120°.
- (b) At 3 in the afternoon the Sun stands at A = 240°. What does the line give, and where does the panel point?
- (c) The programmer's reason was: "Square both sides. That gives $$\sin^2 A = 1 - \cos^2 A$$, the Pythagorean identity. So the line is an identity." What is wrong with that?
- (d) For which bearings is the line right?
- (e) The same program holds the angle i between the Sun's rays and the line that stands at right angles to the panel. That angle lies between 0° and 180°. For it the program computes $$\sin i = \sqrt{1 - \cos^2 i}$$. Is this line wrong as well?

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$c = \cos 120° = -0.5$$, so $$s = \sqrt{1 - 0.25} = \sqrt{0.75} = 0.866$$. And $$\sin 120° = 0.866$$. Correct.

(b) $$c = \cos 240° = -0.5$$. That is the same number as in the morning, so the line gives $$s = 0.866$$ again. But $$\sin 240° = -0.866$$. The program works with the north part −0.5 and the east part +0.866, and that is the direction of the bearing 120°, south-east. The Sun is in the south-west. After noon the panel turns back, hour by hour, towards the place where the Sun was in the morning.

{% include figure.html name="idn-tracker" caption="The Sun at 9 in the morning and at 3 in the afternoon. The two bearings have the same cosine. The line of the program gives both of them the same positive east part, so in the afternoon the panel looks at the mirror image of the Sun in the north-south line." %}

(c) The argument starts at the claim and arrives at something true. By Step 7 that proves nothing. Squaring throws the sign away: the claim $$s = -\sqrt{1 - c^2}$$ would have passed the same test. Read in the right direction, from the known identity to the claim, the chain breaks at the root. From $$\sin^2 A = 1 - \cos^2 A$$ follows $$\lvert\sin A\rvert = \sqrt{1 - \cos^2 A}$$, and no more.

(d) Where the sine is not negative: for bearings from 0° to 180°. That is the Sun in the eastern half of the sky, from sunrise to noon. Both tests were taken from that half.

(e) No. An angle between 0° and 180° has a sine that is never negative, so for it the root **is** the sine. It is the same line of code, right in one place and wrong in the other. The difference lies in the range of the angle.

**Check.** The true direction at 240° is $$(-0.866, -0.5)$$, as east and north parts, and the program's is $$(0.866, -0.5)$$. For both, $$0.75 + 0.25 = 1$$. So testing the result with the Pythagorean identity cannot catch this mistake. A point and its mirror image lie on the same circle.

**The wrong turn.** The wrong turn is the comment "identity". $$\sqrt{1 - \cos^2 A} = \sin A$$ is not one. It fails for every angle whose sine is negative, and that is half of the circle.

*How to notice:* before you believe that two expressions are equal, compare what each of them can be. A square root is never negative. A sine is negative on half of the circle. When the two ranges differ, the statement is not an identity, and then you have to ask from which range your own angles come. And test with one angle from each quadrant, not with the convenient ones.

**Answer:** (a) 0.866, which is correct. (b) 0.866 again, where −0.866 is right, and the panel points south-east, on the bearing 120°. (c) It runs from the claim to a truth, and squaring loses the sign. (d) For bearings from 0° to 180°. (e) No, because the sine of an angle between 0° and 180° is never negative.

</details>

## What people get wrong

- **A few agreeing angles taken for a proof.** *How to notice:* test an angle that is not special, such as 50°, and one from each quadrant. Then look for the reason.
- **$$\sqrt{1 - \sin^2\theta}$$ written as $$\cos\theta$$.** It is the size of the cosine. *How to notice:* ask whether each side can be negative.
- **$$\sin(\theta - 90°)$$ taken for $$\sin(90° - \theta)$$.** The two are opposite, because the sine is odd. *How to notice:* put in 0°. One is −1 and the other is 1.
- **A sign of a shift taken from memory.** *How to notice:* run the test with 20° of Step 5. It takes ten seconds.
- **The sine taken apart like a product.** $$\sin 2\theta$$ is not $$2\sin\theta$$. *How to notice:* try 30°.
- **The same thing done to both sides of a claim.** *How to notice:* read your chain from the bottom to the top. Squaring, and multiplying by something that can be 0, cannot be undone.
- **A factor cancelled that can be 0.** *How to notice:* write beside each cancelling where the factor is 0. Those angles are holes.
- **$$\sin^2\theta$$ read as $$\sin(\theta^2)$$.** It is $$(\sin\theta)^2$$. *How to notice:* work out both for 30°. Only the power −1 is an exception, as lesson 6.6 said.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Rebuild each one from the circle, and write it with $$\sin\theta$$, $$\cos\theta$$, $$\tan\theta$$ or $$\cot\theta$$.

- (a) $$\sin(180° + \theta)$$
- (b) $$\cos(360° - \theta)$$
- (c) $$\sin(\theta - 90°)$$
- (d) $$\cos(270° + \theta)$$
- (e) $$\tan(180° - \theta)$$
- (f) $$\cos(\theta - 180°)$$
- (g) $$\sin(450° + \theta)$$
- (h) $$\tan(90° + \theta)$$

<details class="check" markdown="1">
<summary>Solution</summary>

Take θ = 20°, so that the cosine is large and the sine small, and look where the new point lies.

| | New angle | Its point lies | Result |
| --- | --- | --- | --- |
| (a) | 200° | far left, a little down | −sin θ |
| (b) | 340° | far right, a little down | cos θ |
| (c) | −70° | far down, a little right | −cos θ |
| (d) | 290° | far down, a little right | sin θ |
| (e) | 160° | far left, a little up | −tan θ |
| (f) | −160° | far left, a little down | −cos θ |
| (g) | 470°, the same as 110° | far up, a little left | cos θ |
| (h) | 110° | far up, a little left | −cot θ |

For (e) the sine keeps its sign and the cosine changes it, so the quotient changes its sign. For (h) the sine of 110° is $$\cos\theta$$ and its cosine is $$-\sin\theta$$, so the quotient is $$-\tfrac{\cos\theta}{\sin\theta}$$.

**Check.** With the calculator: $$\cos 290° = 0.3420 = \sin 20°$$ for (d), and $$\tan 110° = -2.747$$, which is $$-\cot 20°$$, for (h).

**Answer:** (a) −sin θ. (b) cos θ. (c) −cos θ. (d) sin θ. (e) −tan θ. (f) −cos θ. (g) cos θ. (h) −cot θ.

</details>

**2.** You are given $$\sin 20° = 0.3420$$ and $$\cos 20° = 0.9397$$, and nothing else. Find these without a trigonometric key.

- (a) $$\sin 160°$$
- (b) $$\cos 200°$$
- (c) $$\sin 110°$$
- (d) $$\cos 290°$$
- (e) $$\sin(-70°)$$
- (f) $$\tan 250°$$
- (g) $$\cos 1100°$$
- (h) $$\sin 340°$$

<details class="check" markdown="1">
<summary>Solution</summary>

Write each angle as a quarter-turn angle plus or minus 20°.

(a) $$160° = 180° - 20°$$, the mirror in the y-axis: 0.3420.

(b) $$200° = 180° + 20°$$, half a turn: −0.9397.

(c) $$110° = 90° + 20°$$, a quarter turn: the sine is $$\cos 20° = 0.9397$$.

(d) $$290° = 270° + 20°$$: the cosine is $$\sin 20° = 0.3420$$.

(e) $$\sin(-70°) = -\sin 70° = -\sin(90° - 20°) = -\cos 20° = -0.9397$$.

(f) $$250° = 180° + 70°$$, and the tangent has the period 180°, so this is $$\tan 70° = \cot 20° = \tfrac{0.9397}{0.3420} = 2.75$$.

(g) $$1100° = 3 \cdot 360° + 20°$$: 0.9397.

(h) $$340° = 360° - 20°$$, the mirror in the x-axis: −0.3420.

**Check.** The signs fit the quadrants: 160° is in quadrant two, where a sine is positive, and 200° in quadrant three, where a cosine is negative. And $$0.3420^2 + 0.9397^2 = 0.1170 + 0.8830 = 1.0000$$.

**Answer:** (a) 0.3420. (b) −0.9397. (c) 0.9397. (d) 0.3420. (e) −0.9397. (f) 2.75. (g) 0.9397. (h) −0.3420.

</details>

**3.** Write each expression in the shortest form you can find.

- (a) $$\dfrac{1 - \sin^2\theta}{\cos\theta}$$
- (b) $$\sin\theta \cot\theta$$
- (c) $$\sin^4\theta - \cos^4\theta$$, as an expression without fourth powers
- (d) $$(\sin\theta + \cos\theta)^2 + (\sin\theta - \cos\theta)^2$$
- (e) $$\dfrac{\cos\theta}{1 - \sin\theta} - \tan\theta$$
- (f) $$\sin^2(90° - \theta) + \sin^2(180° - \theta)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The top is $$\cos^2\theta$$, so the quotient is $$\cos\theta$$.

(b) $$\sin\theta \cdot \tfrac{\cos\theta}{\sin\theta} = \cos\theta$$.

(c) A difference of squares, and its second factor is 1:

$$(\sin^2\theta - \cos^2\theta)(\sin^2\theta + \cos^2\theta) = \sin^2\theta - \cos^2\theta$$

(d) The two squares are $$1 + 2\sin\theta\cos\theta$$ and $$1 - 2\sin\theta\cos\theta$$, by Step 7. Their sum is 2.

(e) Multiply the top and the bottom of the fraction by $$1 + \sin\theta$$:

$$\begin{aligned} \frac{\cos\theta\,(1 + \sin\theta)}{1 - \sin^2\theta} &= \frac{\cos\theta\,(1 + \sin\theta)}{\cos^2\theta} \\[4pt] &= \frac{1 + \sin\theta}{\cos\theta} \\[4pt] &= \sec\theta + \tan\theta \end{aligned}$$

Take $$\tan\theta$$ away, and $$\sec\theta$$ is left.

(f) $$\sin(90° - \theta) = \cos\theta$$ and $$\sin(180° - \theta) = \sin\theta$$. So this is $$\cos^2\theta + \sin^2\theta = 1$$.

**Check.** With θ = 40°: for (e), $$\tfrac{0.7660}{1 - 0.6428} - 0.8391 = 1.305$$, and $$\sec 40° = 1.305$$. Each result holds where the first form has a value: in (a) and (e) not where $$\cos\theta = 0$$, and in (b) not where $$\sin\theta = 0$$.

**Answer:** (a) cos θ. (b) cos θ. (c) sin² θ − cos² θ. (d) 2. (e) sec θ. (f) 1.

</details>

**4.** Identity or not? Give a reason for each identity and a counterexample for each of the others.

- (a) $$\cos(\theta + 90°) = \cos\theta + \cos 90°$$
- (b) $$\cos^2\theta - \sin^2\theta = 1 - 2\sin^2\theta$$
- (c) $$\sin\theta + \cos\theta = 1$$
- (d) $$\sqrt{\cos^2\theta} = \cos\theta$$
- (e) $$(1 + \tan^2\theta)\cos^2\theta = 1$$
- (f) $$\sin(\theta + 180°) = \sin(\theta - 180°)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Not an identity. At 0° the left side is $$\cos 90° = 0$$, and the right side is $$1 + 0 = 1$$.

(b) An identity. Replace $$\cos^2\theta$$ by $$1 - \sin^2\theta$$: the left side becomes $$1 - \sin^2\theta - \sin^2\theta$$.

(c) Not an identity. It holds at 0° and at 90°, and at 45° the left side is 1.414.

(d) Not an identity. At 180° the left side is $$\sqrt{1} = 1$$, and the right side is −1. The left side is $$\lvert\cos\theta\rvert$$.

(e) An identity, wherever the tangent has a value. $$1 + \tan^2\theta$$ is $$\sec^2\theta$$, and $$\sec^2\theta \cos^2\theta = 1$$.

(f) An identity. The two angles differ by 360°, so they have the same point.

**Check.** The three identities at 40°: for (b) both sides are 0.1736, for (e) $$1.7041 \cdot 0.5868 = 1.0000$$, and for (f) both sides are $$\sin 220° = -0.6428$$. A test does not prove them. It guards against a slip in the reasons.

**Answer:** (b), (e) and (f) are identities. (a) fails at 0°, (c) at 45° and (d) at 180°.

</details>

**5.** Prove each identity. Work on one side only.

- (a) $$\tan\theta + \cot\theta = \sec\theta \csc\theta$$
- (b) $$\dfrac{1}{1 - \sin\theta} + \dfrac{1}{1 + \sin\theta} = 2\sec^2\theta$$
- (c) $$\dfrac{1 - \tan^2\theta}{1 + \tan^2\theta} = \cos^2\theta - \sin^2\theta$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Sines and cosines, then a common denominator:

$$\begin{aligned} \tan\theta + \cot\theta &= \frac{\sin\theta}{\cos\theta} + \frac{\cos\theta}{\sin\theta} = \frac{\sin^2\theta + \cos^2\theta}{\sin\theta\cos\theta} \\[4pt] &= \frac{1}{\sin\theta\cos\theta} = \sec\theta\csc\theta \end{aligned}$$

(b) A common denominator, which is a difference of squares:

$$\begin{aligned} &\frac{(1 + \sin\theta) + (1 - \sin\theta)}{(1 - \sin\theta)(1 + \sin\theta)} = \frac{2}{1 - \sin^2\theta} \\[4pt] &\quad = \frac{2}{\cos^2\theta} = 2\sec^2\theta \end{aligned}$$

(c) The bottom is $$\sec^2\theta$$, and dividing by it is multiplying by $$\cos^2\theta$$:

$$\begin{aligned} \frac{1 - \tan^2\theta}{1 + \tan^2\theta} &= (1 - \tan^2\theta)\cos^2\theta \\[4pt] &= \cos^2\theta - \frac{\sin^2\theta}{\cos^2\theta}\cos^2\theta \\[4pt] &= \cos^2\theta - \sin^2\theta \end{aligned}$$

**Check.** At 40°: (a) $$0.8391 + 1.1918 = 2.031$$ and $$1.3054 \cdot 1.5557 = 2.031$$. (b) Both sides are 3.408. (c) Both sides are 0.1736.

**Answer:** The three chains above.

</details>

### In the wild

**6.** Five harbour offices give a formula for the height h of the water, in metres, at the same pier. The time t is in hours after midnight. In this simplified example the tide has a period of exactly 12 hours.

- A: $$h = 2.1 + 1.4 \sin(30° \cdot t)$$
- B: $$h = 2.1 + 1.4 \cos(30° \cdot (t - 3))$$
- C: $$h = 2.1 - 1.4 \sin(30° \cdot (t - 6))$$
- D: $$h = 2.1 + 1.4 \cos(30° \cdot (t + 3))$$
- E: $$h = 2.1 + 1.4 \sin(30° \cdot (t + 12))$$

- (a) Which formulas say the same as A?
- (b) Work out A and any formula that differs from it for t = 2.
- (c) Write each formula that differs as a sine with a plus sign in front. What does it describe?

<details class="check" markdown="1">
<summary>Solution</summary>

Write x for $$30° \cdot t$$. Three hours are then 90°, six hours 180° and twelve hours 360°.

(a) B is $$\cos(x - 90°) = \sin x$$, a quarter turn back. The same as A.

C is $$-\sin(x - 180°) = -(-\sin x) = \sin x$$. The same as A.

D is $$\cos(x + 90°) = -\sin x$$. Not the same: $$h = 2.1 - 1.4\sin x$$.

E is $$\sin(x + 360°) = \sin x$$. The same as A.

(b) At t = 2, x is 60°. A: $$2.1 + 1.4 \cdot 0.8660 = 3.31$$ m. D: $$2.1 + 1.4 \cos 150° = 2.1 - 1.4 \cdot 0.8660 = 0.89$$ m.

(c) $$-\sin x = \sin(x - 180°)$$, so D is $$h = 2.1 + 1.4 \sin(30° \cdot (t - 6))$$. That is the tide of A six hours late: high water where A has low water. Either D belongs to another pier, or somebody wrote t + 3 where t − 3 was meant.

**Check.** A and D are mirror images in the mean level, so their two values must add up to twice 2.1: $$3.31 + 0.89 = 4.20$$.

**Answer:** (a) B, C and E. (b) A gives 3.31 m and D gives 0.89 m. (c) D is $$h = 2.1 + 1.4 \sin(30° \cdot (t - 6))$$, the same tide six hours late.

</details>

**7.** In an engine a crank of the length r turns round a shaft at the origin. A rod of the length l joins the end of the crank to a piston, which can only slide along the x-axis. When the crank stands at the angle θ, the piston is at

$$x(\theta) = r\cos\theta + \sqrt{l^2 - r^2\sin^2\theta}$$

{% include figure.html name="idn-crank" caption="The crank, the rod and the piston. The end of the crank is at the height r sin θ above the axis, and the rod bridges that height." %}

- (a) Where does the formula come from? Use the figure.
- (b) Take r = 40 mm and l = 140 mm. Find x for 0°, 60°, 90° and 180°.
- (c) Show that $$x(-\theta) = x(\theta)$$. Which identities do you use, and what does the result mean for the piston?
- (d) The piston moves between 100 mm and 180 mm. At which crank angle is it in the middle, at 140 mm?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The end of the crank is at $$(r\cos\theta, r\sin\theta)$$. The rod runs from there to the piston on the axis. It is the hypotenuse of a right triangle with the upright side $$r\sin\theta$$, so by Pythagoras its level side is $$\sqrt{l^2 - r^2\sin^2\theta}$$. The piston lies that far to the right of the point below the end of the crank. Here the positive root is the right one, because the piston is on the right of the crank by the way the engine is built.

(b)

| θ | r cos θ | Level side of the rod | x |
| --- | --- | --- | --- |
| 0° | 40 | 140 | 180 mm |
| 60° | 20 | √18,400 = 135.65 | 155.65 mm |
| 90° | 0 | √18,000 = 134.16 | 134.16 mm |
| 180° | −40 | 140 | 100 mm |

(c) $$\cos(-\theta) = \cos\theta$$. And $$\sin(-\theta) = -\sin\theta$$, so $$\sin^2(-\theta) = \sin^2\theta$$. Both parts of the formula are unchanged. At 0° the crank points straight at the piston. The piston is at the same place when the crank is θ before that position and θ after it: the way back is the way out, run backwards.

(d) Set $$x = 140$$ and bring the first term over: $$140 - 40\cos\theta = \sqrt{19{,}600 - 1{,}600\sin^2\theta}$$. Both sides are positive, so squaring loses nothing here. Replace $$\sin^2\theta$$ by $$1 - \cos^2\theta$$ on the right:

$$\begin{aligned} &19{,}600 - 11{,}200\cos\theta + 1{,}600\cos^2\theta \\[4pt] &\quad = 18{,}000 + 1{,}600\cos^2\theta \end{aligned}$$

The squares cancel, and $$11{,}200\cos\theta = 1{,}600$$. So $$\cos\theta = \tfrac{1}{7}$$, and $$\theta = \arccos\tfrac{1}{7} = 81.79°$$. On the way back it is −81.79°, by (c).

**Check.** At that angle $$r\cos\theta = \tfrac{40}{7} = 5.71$$ and $$\sin^2\theta = 1 - \tfrac{1}{49} = 0.9796$$. The level side is $$\sqrt{19{,}600 - 1{,}567.4} = 134.29$$, and $$5.71 + 134.29 = 140.00$$. The middle of the stroke comes at 81.79° and not at 90°, half-way from 0° to 180°. The reason is the rod. At 90° it is tilted, so it reaches only 134.16 mm along the axis instead of its full 140 mm.

**Answer:** (a) Pythagoras in the triangle under the rod. (b) 180 mm, 155.65 mm, 134.16 mm and 100 mm. (c) The cosine is even and the square of the sine is even, so the piston passes each place twice in a turn, at θ and at −θ. (d) At 81.79°.

</details>

**8.** In an alternating-current supply the voltage and the current are two sine waves of the same frequency. In a motor the current runs behind the voltage by a phase φ. In a capacitor it runs ahead. The supply line has to carry the apparent power S, volts times amperes, measured in kVA. Of that, only $$P = S\cos\varphi$$ does work, in kW. The rest, $$Q = S\sin\varphi$$, in kvar, flows back and forth. Q is counted as positive when the current is behind and as negative when it is ahead. The number $$\cos\varphi$$ is called the power factor.

- (a) A workshop draws P = 80 kW at the power factor 0.8. Find S, and the size of Q.
- (b) Show that $$S^2 = P^2 + Q^2$$ for every φ.
- (c) What does the power factor not tell you?
- (d) The current is behind. A bank of capacitors that adds −60 kvar is installed. Find the new Q, the new S and the new power factor. The current in the line is in proportion to S. By how much does it fall?
- (e) Suppose the current was ahead, and the same bank is installed. Find S and the power factor then.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$S = \tfrac{P}{\cos\varphi} = \tfrac{80}{0.8} = 100$$ kVA. From $$\sin^2\varphi = 1 - 0.8^2 = 0.36$$ the sine is 0.6 or −0.6, so Q has the size $$100 \cdot 0.6 = 60$$ kvar.

(b) Put the two definitions in:

$$\begin{aligned} P^2 + Q^2 &= S^2\cos^2\varphi + S^2\sin^2\varphi \\[4pt] &= S^2(\cos^2\varphi + \sin^2\varphi) \\[4pt] &= S^2 \end{aligned}$$

It is the Pythagorean identity, multiplied by S².

(c) The sign of Q. A cosine is even, so $$\cos\varphi = 0.8$$ fits φ = 36.87° and φ = −36.87°. The power factor cannot say whether the current is behind or ahead. That is why electricians always add the word: "0.8 lagging" or "0.8 leading".

(d) $$Q = 60 - 60 = 0$$. Then $$S = P = 80$$ kVA and the power factor is 1. The current falls from 100 to 80 parts, by 20%, for the same work.

(e) $$Q = -60 - 60 = -120$$ kvar. $$S = \sqrt{80^2 + 120^2} = \sqrt{20{,}800} = 144.2$$ kVA, and the power factor is $$\tfrac{80}{144.2} = 0.555$$. The current rises by 44%.

{% include figure.html name="idn-power" caption="The two triangles that fit the power factor 0.8. They are mirror images. The same bank of capacitors closes one of them to a flat line and doubles the height of the other." %}

**Check.** In (a), $$80^2 + 60^2 = 10{,}000 = 100^2$$. In (d) and (e) the work P stays at 80 kW, as it must: a capacitor does no work.

**Answer:** (a) 100 kVA and 60 kvar. (b) The Pythagorean identity times S². (c) The sign of Q, which is whether the current is behind or ahead. (d) 0 kvar, 80 kVA, power factor 1, and 20% less current. (e) 144.2 kVA and the power factor 0.555.

</details>

**9.** An oscilloscope can draw one signal against another. At every moment the spot on its screen is at the point $$(x, y)$$, where x is the value of the first signal and y the value of the second. Both signals have the same frequency, and t stands for the angle that grows with time. The first signal is $$x = 3\cos t$$. For each second signal, find an equation between x and y that has no t in it, and say what the screen shows.

- (a) $$y = 3\sin t$$
- (b) $$y = 2\sin t$$
- (c) $$y = 3\cos(t - 90°)$$
- (d) $$y = 3\cos(t + 180°)$$
- (e) $$y = 3\cos t$$

<details class="check" markdown="1">
<summary>Solution</summary>

The Pythagorean identity removes the t: get $$\cos t$$ and $$\sin t$$ by themselves, square and add.

(a) $$\cos t = \tfrac{x}{3}$$ and $$\sin t = \tfrac{y}{3}$$, so $$\tfrac{x^2}{9} + \tfrac{y^2}{9} = 1$$, which is $$x^2 + y^2 = 9$$. A circle with the radius 3.

(b) $$\tfrac{x^2}{9} + \tfrac{y^2}{4} = 1$$. An ellipse of [lesson 5.12](/math/advanced-algebra/conic-sections/), 6 wide and 4 high.

(c) $$\cos(t - 90°) = \sin t$$, so this is (a) again. A circle.

(d) $$\cos(t + 180°) = -\cos t$$, so $$y = -x$$. The spot runs to and fro on a straight line that falls to the right, between $$(-3, 3)$$ and $$(3, -3)$$.

(e) $$y = x$$. A straight line that rises to the right, between $$(-3, -3)$$ and $$(3, 3)$$.

{% include figure.html name="idn-scope" caption="What the screen shows for a second signal with the same height that is 0°, 90° and 180° late, and for a lower signal that is 90° late." %}

**Check.** Take t = 60° in (c): $$x = 1.5$$ and $$y = 3\cos(-30°) = 2.598$$, and $$1.5^2 + 2.598^2 = 9.00$$. The picture tells the phase: a rising line means that the two signals are in step, a circle means a quarter of a period apart, and a falling line means half a period apart. Technicians read a phase off the screen in this way. One thing the circle does not tell: whether the second signal is behind or ahead. $$y = 3\cos(t + 90°) = -3\sin t$$ gives $$x^2 + y^2 = 9$$ too, and only the sense in which the spot runs round is different.

**Answer:** (a) $$x^2 + y^2 = 9$$, a circle. (b) $$\tfrac{x^2}{9} + \tfrac{y^2}{4} = 1$$, an ellipse. (c) The circle of (a). (d) $$y = -x$$, a falling line. (e) $$y = x$$, a rising line.

</details>

**10.** A trolley of 0.5 kg on a level track is held by a spring with the stiffness k = 200 N/m. It swings to and fro, 0.03 m to each side. Its position, measured from the place of rest, is $$x = 0.03\cos(20t)$$ metres, with t in seconds and the angle in radians. The calculus stages will show that its velocity is then $$v = -0.6\sin(20t)$$ metres a second. The energy of the motion is $$\tfrac{1}{2}mv^2$$, and the energy stored in the spring is $$\tfrac{1}{2}kx^2$$, both in joules.

- (a) Find the two energies at t = 0 and at t = 0.05 s.
- (b) Show that their sum is the same at every moment.
- (c) How fast is the trolley when it is at x = 0.01 m? What can the formula not tell you?

<details class="check" markdown="1">
<summary>Solution</summary>

With the numbers, $$\tfrac{1}{2}mv^2 = 0.25v^2$$ and $$\tfrac{1}{2}kx^2 = 100x^2$$.

(a) At t = 0: $$x = 0.03$$ and $$v = 0$$. The motion has no energy, and the spring holds $$100 \cdot 0.0009 = 0.09$$ J.

At t = 0.05 the angle is 1 radian. $$x = 0.03\cos 1 = 0.01621$$ m and $$v = -0.6\sin 1 = -0.5049$$ m/s. The motion has $$0.25 \cdot 0.5049^2 = 0.0637$$ J, and the spring holds $$100 \cdot 0.01621^2 = 0.0263$$ J. Together 0.0900 J.

(b) Put the two formulas in:

$$\begin{aligned} &0.25 \cdot 0.36\sin^2(20t) + 100 \cdot 0.0009\cos^2(20t) \\[4pt] &\quad = 0.09\sin^2(20t) + 0.09\cos^2(20t) = 0.09 \text{ J} \end{aligned}$$

The two energies are a $$\sin^2$$ and a $$\cos^2$$ with the same factor. What one loses the other gains.

(c) The spring holds $$100 \cdot 0.0001 = 0.01$$ J, so the motion has 0.08 J. $$0.25v^2 = 0.08$$ gives $$v^2 = 0.32$$ and a speed of 0.566 m/s. The sign of v stays open. The trolley passes this place in both directions, and the energy is the same both times.

**Check.** The largest speed should be reached at x = 0, with all 0.09 J in the motion: $$0.25v^2 = 0.09$$ gives 0.6 m/s, and that is the factor in front of the sine.

**Answer:** (a) 0 J and 0.09 J at the start, then 0.0637 J and 0.0263 J. (b) The sum is 0.09 J at every moment. (c) 0.566 m/s. The direction of the motion cannot be told.

</details>

### Stretch

**11.** Find the mistake. A student wants to write a cosine as a sine and reasons like this.

"By the complement rule, $$\cos\theta = \sin(90° - \theta)$$. A wave looks the same from both ends, so I may turn the difference round: $$\sin(90° - \theta) = \sin(\theta - 90°)$$. So $$\cos\theta = \sin(\theta - 90°)$$. The cosine curve is the sine curve moved 90° to the right."

- (a) Test the result at 0°.
- (b) Which step is wrong? Give the right version of it.
- (c) What is the right conclusion?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\cos 0° = 1$$, and $$\sin(0° - 90°) = \sin(-90°) = -1$$. The result is false.

(b) The second step. $$90° - \theta$$ is the negative of $$\theta - 90°$$, and the sine is odd:

$$\sin(90° - \theta) = \sin(-(\theta - 90°)) = -\sin(\theta - 90°)$$

Turning a difference round costs a minus sign in a sine. In a cosine it costs nothing, because the cosine is even. The student's feeling was right for the wrong function.

(c) $$\cos\theta = -\sin(\theta - 90°)$$. Or, without the minus sign, $$\cos\theta = \sin(\theta + 90°)$$: the cosine curve is the sine curve moved 90° to the **left**.

**Check.** At 0°: $$-\sin(-90°) = 1$$ and $$\sin 90° = 1$$, and both are $$\cos 0°$$. At 60°: $$\sin 150° = 0.5 = \cos 60°$$.

**Answer:** (a) It gives 1 = −1. (b) The second step: $$\sin(90° - \theta) = -\sin(\theta - 90°)$$, because the sine is odd. (c) $$\cos\theta = \sin(\theta + 90°)$$, a shift to the left.

</details>

**12.** Two mirrors make a turn. Work with a point $$(x, y)$$ on the unit circle and its angle θ.

- (a) Reflect in the y-axis and then in the diagonal y = x. Where does the point go, and what happens to the angle?
- (b) Do the same in the other order.
- (c) Reflect in the x-axis and then in the y-axis. Does the order matter here?
- (d) Derive $$\cos(\theta + 90°) = -\sin\theta$$ from the mirror identities of Step 3 alone.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(x, y)$$ goes to $$(-x, y)$$ and then to $$(y, -x)$$. The angle goes from θ to 180° − θ and then to $$90° - (180° - \theta) = \theta - 90°$$. A quarter turn back.

(b) $$(x, y)$$ goes to $$(y, x)$$ and then to $$(-y, x)$$. The angle goes from θ to 90° − θ and then to $$180° - (90° - \theta) = \theta + 90°$$. A quarter turn. The order matters.

(c) $$(x, y)$$ goes to $$(x, -y)$$ and then to $$(-x, -y)$$. The angle goes to −θ and then to $$180° - (-\theta) = \theta + 180°$$. In the other order the point goes to $$(-x, y)$$ and then to $$(-x, -y)$$, the same place. The angle goes to 180° − θ and then to θ − 180°, which differs from θ + 180° by a full turn. Half a turn either way, so here the order does not matter.

(d) $$\cos(\theta + 90°) = \cos(90° - (-\theta)) = \sin(-\theta) = -\sin\theta$$. The first step only rewrites the angle, the second is the mirror in the diagonal, and the third is the mirror in the x-axis.

**Check.** With the point of 35°, $$(0.8192, 0.5736)$$: (a) gives $$(0.5736, -0.8192)$$, and that is the point of −55°. (b) gives $$(-0.5736, 0.8192)$$, the point of 125°.

**Answer:** (a) To $$(y, -x)$$, a quarter turn back. (b) To $$(-y, x)$$, a quarter turn. (c) To $$(-x, -y)$$ in both orders, half a turn. (d) The chain above.

</details>

**13.** Sums that fall into pairs.

- (a) Show that $$\sin^2\theta + \sin^2(90° - \theta) = 1$$ and that $$\sin^2\theta + \sin^2(\theta + 90°) = 1$$.
- (b) Find $$\sin^2 1° + \sin^2 2° + \sin^2 3° + \dots + \sin^2 89°$$.
- (c) Lesson 6.4 took the mean of $$\sin^2$$ over the twelve angles 0°, 30°, 60°, up to 330°, and found 0.5 by calculation. Show without a calculator that it is exactly one half.
- (d) Find $$\tan 1° \cdot \tan 2° \cdot \tan 3° \cdots \tan 89°$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sin(90° - \theta) = \cos\theta$$ and $$\sin(\theta + 90°) = \cos\theta$$. Both sums are $$\sin^2\theta + \cos^2\theta = 1$$.

(b) Pair 1° with 89°, 2° with 88°, and so on to 44° with 46°. By (a) each pair adds up to 1, and there are 44 pairs. The angle 45° is left over, and $$\sin^2 45° = \tfrac{1}{2}$$. The sum is 44.5.

(c) Pair each angle with the angle 90° further on: 0° with 90°, 30° with 120°, 60° with 150°, 180° with 270°, 210° with 300°, and 240° with 330°. By (a) each pair adds up to 1. Six pairs give 6, and the mean of twelve values is $$\tfrac{6}{12} = \tfrac{1}{2}$$.

(d) Pair in the same way as in (b): $$\tan(90° - \theta) = \cot\theta$$, so $$\tan\theta \cdot \tan(90° - \theta) = 1$$. The 44 pairs give 1, and $$\tan 45° = 1$$. The product is 1.

**Check.** For (b): 89 values, each between 0 and 1, with the sum 44.5. That is a mean of one half, which fits (c). For (d): the first factor, $$\tan 1° = 0.01746$$, and the last, $$\tan 89° = 57.29$$, multiply to 1.000.

**Answer:** (a) Both follow from the Pythagorean identity. (b) 44.5. (c) Six pairs that each add up to 1. (d) 1.

</details>

## In a paper

I. Loshchilov and F. Hutter, "SGDR: Stochastic Gradient Descent with Warm Restarts", International Conference on Learning Representations, 2017.

A neural network is trained in many small steps, each of which changes its numbers a little in the direction that lowers the error. The size of the step is called the learning rate, η. It is common to begin with large steps and to make them smaller as the training goes on. This paper lets the learning rate fall along a cosine, then jumps back to the start and lets it fall again. It calls each jump a warm restart and each stretch between two jumps a run.

> Within the i-th run, we decay the learning rate with a cosine annealing for each batch as follows:

$$\eta_t = \eta^i_{min} + \frac{1}{2}\left(\eta^i_{max} - \eta^i_{min}\right)\left(1 + \cos\!\left(\frac{T_{cur}}{T_i}\,\pi\right)\right)$$

Here $$T_i$$ is the length of run i, counted in passes through the training data, and $$T_{cur}$$ is how much of the run is over. So the fraction $$\tfrac{T_{cur}}{T_i}$$ goes from 0 to 1 in a run, and the angle goes from 0 to π. That is half a period of a cosine, from its top to its bottom. The paper reads the end of a run off the formula itself:

> Once $$T_{cur} = T_i$$, the cos function will output −1 and thus $$\eta_t = \eta^i_{min}$$.

Work it through with the values of the paper's first figure, $$\eta_{max} = 0.05$$ and $$\eta_{min} = 0$$.

| Part of the run that is over | 0 | ¼ | ½ | ¾ | 1 |
| --- | --- | --- | --- | --- | --- |
| The angle | 0 | π/4 | π/2 | 3π/4 | π |
| Its cosine | 1 | 0.7071 | 0 | −0.7071 | −1 |
| ½ (1 + cos) | 1 | 0.8536 | 0.5 | 0.1464 | 0 |
| Learning rate | 0.05 | 0.0427 | 0.025 | 0.0073 | 0 |

Two things in the table are identities at work.

After a quarter of the run the rate has given up only 15% of its range, and in the last quarter it has only 15% left to give. The values at ¼ and at ¾ add up to exactly 1. That is the mirror in the y-axis: the two angles add up to π, and $$\cos(\pi - x) = -\cos x$$, so the two cosines cancel in the sum. The same holds for any two moments that are equally far from the middle of the run. The schedule stays high for a while, falls fastest in the middle, and lands gently. Lesson 6.4 said where a sine wave is steepest: on its midline.

The paper also suggests "to start with an initially small $$T_i$$ and increase it by a factor of $$T_{mult}$$ at every restart". One setting in its figure is $$T_0 = 10$$ and $$T_{mult} = 2$$. Then the runs last 10, 20 and 40 passes, and the restarts come after 10, 30 and 70 passes. At pass 25 the second run is 15 passes old, three quarters of its 20. The table gives the rate 0.0073.

{% include figure.html name="idn-sgdr" caption="The schedule for the first 70 passes: three runs of 10, 20 and 40 passes. Each run is half a cosine wave, stretched to the length of the run." %}

Note what the picture is not. It is not a periodic function, because the runs get longer. Each piece is the same half wave, drawn with a different period. To read such a formula you need the values of the cosine at the quarter points, and one mirror.

## In code

Optional. Nothing later depends on it.

```python
"""Test claimed identities at random angles, and watch a true one fail."""
import math
import random


def agree(left, right, trials=1000, seed=1):
    """True when both sides agree at many random angles, in radians."""
    rng = random.Random(seed)
    for _ in range(trials):
        x = rng.uniform(-10, 10)
        a, b = left(x), right(x)
        if abs(a - b) > 1e-9 * max(1.0, abs(a), abs(b)):
            return False
    return True


def root(x):
    """The square root that an identity seems to offer."""
    return math.sqrt(1 - math.cos(x) ** 2)


CLAIMS = [
    ("sin(x + pi/2) = cos x", lambda x: math.sin(x + math.pi / 2), math.cos),
    ("sin(x - pi/2) = cos x", lambda x: math.sin(x - math.pi / 2), math.cos),
    ("sin 2x = 2 sin x", lambda x: math.sin(2 * x), lambda x: 2 * math.sin(x)),
    ("sqrt(1 - cos^2 x) = sin x", root, math.sin),
    ("sqrt(1 - cos^2 x) = |sin x|", root, lambda x: abs(math.sin(x))),
]

if __name__ == "__main__":
    for name, one, other in CLAIMS:
        print(f"{name:28} {agree(one, other)}")
    x = 1e-8
    print((1 - math.cos(x)) / math.sin(x), math.sin(x) / (1 + math.cos(x)))
```

```text
sin(x + pi/2) = cos x        True
sin(x - pi/2) = cos x        False
sin 2x = 2 sin x             False
sqrt(1 - cos^2 x) = sin x    False
sqrt(1 - cos^2 x) = |sin x|  True
0.0 5e-09
```

A thousand random angles are a far better test than five special ones, and they are still not a proof. They do sort the five claims correctly. The last line is Example 2 with a smaller angle and sixteen digits: the left-hand form gives 0, and the right-hand form gives the correct value.

**Your turn.** Write the two sides of the formula of the opening as functions of the day n. Print the largest gap between them over the days 1 to 365, and the day on which it occurs.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def sine_form(n):
    """The left side of the library's formula, in degrees."""
    return 23.45 * math.sin(2 * math.pi * (n + 284) / 365)


def cosine_form(n):
    """The right side of the library's formula, in degrees."""
    return -23.45 * math.cos(2 * math.pi * (n + 10) / 365)


gap, day = max((abs(sine_form(n) - cosine_form(n)), n) for n in range(1, 366))
print(f"{gap:.4f} degrees on day {day}")
```

```text
0.1009 degrees on day 81
```

Day 81 is where the left-hand wave crosses its midline, as Step 6 said, and the gap is the tenth of a degree that Step 6 found without a program.

</details>
