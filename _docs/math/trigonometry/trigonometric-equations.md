---
title: "Trigonometric Equations"
description: "A calculator gives one angle whose cosine is −0.3. The sea needs them all. A road to a tidal island opens twice and closes twice on one day, and each of those four times is a solution of one equation. You learn to find every solution of an equation with a sine, a cosine or a tangent in it: both angles within one period, then all the periods, then the ones inside the window that the question asks about. You bring harder equations to that form with a substitution, an identity or a factor, you learn which moves lose solutions and which invent them, you solve inequalities between the crossings, and you meet equations that no algebra solves."
level: Intermediate
time: 130 min
math: true
prereqs:
  - /math/trigonometry/inverse-trigonometric-functions/
  - /math/trigonometry/angle-sums/
next:
  - /math/trigonometry/any-triangle/
---

## The problem

A small island is joined to the mainland by a road that runs across the sea bed. At high tide the road lies under water, and at low tide cars can cross. Such roads exist, for example to Holy Island in the north of England and across the Passage du Gois in France. The island's office wants a notice board for today that says when the road is open.

Near this island the height of the water follows a cosine wave closely. With t in hours after midnight, the height in metres is

$$h(t) = 3.0 + 2.0\cos\bigl(28.8° \cdot (t - 1.5)\bigr)$$

High water, 5.0 m, was at 01:30. The angle grows by 28.8° an hour, so the wave repeats after 12.5 hours, since $$28.8° \cdot 12.5 = 360°$$. The road is dry while the water stands below 2.4 m.

So the road opens when the falling water reaches 2.4 m:

$$3.0 + 2.0\cos u = 2.4 \quad\text{so}\quad \cos u = -0.3$$

Here u stands for the angle $$28.8°\,(t - 1.5)$$. The calculator has a key for this, the inverse cosine of lesson 6.6: $$\arccos(-0.3) = 107.46°$$. The angle grows by 28.8° an hour, so that is $$\tfrac{107.46}{28.8} = 3.731$$ hours after high water, and

$$t = 1.5 + 3.731 = 5.231 \text{ hours}$$

which is 05:14. The board says: "Road open from 05:14."

A driver reads the board at half past ten and drives on. The water has been rising for more than two hours. It reached the road at 10:16, and by noon it stands at 4.07 m.

{% include figure.html name="teq-causeway" caption="The water height on one day, and the level of the road. The water passes that level four times. The calculator's answer is the first of them." %}

Nothing on the board was false. The water does pass 2.4 m at 05:14. It passes 2.4 m four times today: falling at 05:14, rising at 10:16, falling at 17:44 and rising at 22:46. It did so yesterday, and it will tomorrow. The equation $$\cos u = -0.3$$ has endlessly many solutions, and the calculator gave one.

That is not a fault of the calculator. Lesson 6.6 showed why an inverse function can return only one angle, and which one it picks. The fault is to take that one angle for the answer to the question. This lesson is about the full answer: how to find every solution of an equation that holds a sine, a cosine or a tangent, and how to choose the ones that the question is about.

## Building the idea

### Step 1: One value, many angles

Look at a cosine wave and at a level line across it.

{% include figure.html name="teq-crossings" caption="The cosine of u and the level −0.3. Within one period the wave passes the level twice, once on the way down and once on the way up. Every further period repeats the pair." %}

The solutions of $$\cos u = -0.3$$ are the places where the wave is on the line. There are many, and for two separate reasons.

- **The wave repeats.** The cosine has the period 360°. If u is a solution, then u + 360° is one, and u − 360°, and u + 720°. Each solution brings a whole chain of others with it, one in every period.
- **The wave comes back.** Inside one period the wave falls from 1 to −1 and rises again. On the way down it passes the level −0.3 once, and on the way up it passes it once more. So one period holds two solutions, and they are not a period apart.

This gives the plan for every equation in this lesson.

1. Find the solutions inside one period. There are usually two.
2. Add whole periods to each of them.
3. Keep the ones that the question asks about.

The calculator does a part of step 1. The rest is yours.

One way of writing will be used all the time. The chain "u, u + 360°, u − 360°, u + 720°, and so on" is written $$u + 360°\,k$$, where k stands for any whole number: positive, negative or zero. Such a chain is called a **family** of solutions. All the solutions together are the **solution set** of the equation.

### Step 2: The equation sin x = c

Start with the sine. On the unit circle, the sine of an angle is the height of its point (lesson 6.3). So $$\sin x = c$$ asks: which points of the circle have the height c? Draw the level line at the height c.

{% include figure.html name="teq-circles" caption="Three basic equations on the unit circle. A level line meets the circle in two points that are mirror images left and right. An upright line meets it in two points that are mirror images above and below. A line through the centre meets it in two opposite points." %}

For a height between −1 and 1 the line meets the circle in two points, and they are mirror images in the vertical axis. The calculator gives the angle of the right-hand point:

$$x_1 = \arcsin c$$

The mirror image of the angle $$x_1$$ in the vertical axis is $$180° - x_1$$. That is the mirror rule $$\sin(180° - x) = \sin x$$ of lesson 6.7. So the second point is at

$$x_2 = 180° - x_1$$

Each point stands for a whole family, because a full turn brings you back to it. All solutions of $$\sin x = c$$:

$$\begin{aligned} &x = x_1 + 360°\,k \\[4pt] &\text{or}\quad x = 180° - x_1 + 360°\,k \end{aligned}$$

Try $$\sin x = 0.8$$. The calculator says 53.13°. The second angle is $$180° - 53.13° = 126.87°$$. So the solutions are $$53.13° + 360°\,k$$ and $$126.87° + 360°\,k$$.

Try a negative value, $$\sin x = -0.3$$. The calculator says −17.46°, an angle below the axis. The second angle is $$180° - (-17.46°) = 197.46°$$. Between 0° and 360° the two solutions are 197.46° and $$-17.46° + 360° = 342.54°$$. The rule is the same for every sign. Only the picture changes: the line now lies below the centre.

Three heights are special.

- **c = 1.** The line touches the circle at the top. The two points have become one: $$x = 90° + 360°\,k$$. The rule agrees, since $$180° - 90° = 90°$$.
- **c = −1.** The line touches at the bottom: $$x = 270° + 360°\,k$$.
- **c = 0.** The line passes through the centre and meets the circle at 0° and at 180°. The two families fit into one: $$x = 180°\,k$$.

And for c above 1 or below −1 the line misses the circle. Then the equation has no solution at all. That is an answer too, and often a useful one. The water of the opening never reaches 5.2 m, and no amount of waiting changes that.

### Step 3: The equations cos x = c and tan x = c

**The cosine** of an angle is the x-coordinate of its point. So $$\cos x = c$$ asks for the points of the circle on an upright line, the middle picture above. The two points are mirror images in the horizontal axis: one at the angle $$x_1 = \arccos c$$ above the axis, and one equally far below it, at $$-x_1$$. All solutions of $$\cos x = c$$:

$$x = x_1 + 360°\,k \qquad\text{or}\qquad x = -x_1 + 360°\,k$$

For the opening: $$\cos u = -0.3$$ has the solutions $$107.46° + 360°\,k$$ and $$-107.46° + 360°\,k$$. Between 0° and 360° these are 107.46° and $$-107.46° + 360° = 252.54°$$. The first is the calculator's angle. The second is the one that the notice board left out.

**The tangent** of an angle is the slope of the line from the centre through its point (lesson 6.5). So $$\tan x = c$$ asks for the points of the circle on the line through the centre with the slope c. That line meets the circle in two points that lie opposite each other, half a turn apart. So the tangent needs one family only, with half the period:

$$x = x_1 + 180°\,k \qquad\text{with}\qquad x_1 = \arctan c$$

For $$\tan x = 2$$ the calculator says 63.43°, and the solutions are $$63.43° + 180°\,k$$: within one turn, 63.43° and 243.43°. A line through the centre can have any slope, so $$\tan x = c$$ has solutions for every number c.

| Equation | The calculator gives | The second angle | Add to each | Solutions exist for |
| --- | --- | --- | --- | --- |
| $$\sin x = c$$ | $$x_1 = \arcsin c$$ | $$180° - x_1$$ | $$360°\,k$$ | c from −1 to 1 |
| $$\cos x = c$$ | $$x_1 = \arccos c$$ | $$-x_1$$ | $$360°\,k$$ | c from −1 to 1 |
| $$\tan x = c$$ | $$x_1 = \arctan c$$ | none | $$180°\,k$$ | every c |

You do not have to learn the table. Draw the circle and the line, and read it off. In radians the periods are $$2\pi k$$ and $$\pi k$$.

<div class="callout callout-tip" markdown="1">
**Check every family once.** Put one member of each family back into the equation. $$\sin 126.87°$$ must give 0.8, and it does. A second angle that was built with the wrong mirror fails this test at once: $$\cos 72.54°$$ is 0.3 and not −0.3.
</div>

### Step 4: An angle in disguise

In the equation of the opening the cosine is not taken of the time t. It is taken of the angle $$u = 28.8°\,(t - 1.5)$$. Most equations from practice look like this: the unknown sits inside the angle, multiplied, shifted or both.

The way through is to work in two layers. First solve for the whole angle u, completely, with both families and all periods:

$$\begin{aligned} &u = 107.46° + 360°\,k \\[4pt] &\text{or}\quad u = -107.46° + 360°\,k \end{aligned}$$

Only then take off the disguise. From $$u = 28.8\,(t - 1.5)$$ comes $$t = 1.5 + \tfrac{u}{28.8}$$, and so

$$\begin{aligned} t &= 1.5 + \frac{107.46 + 360\,k}{28.8} = 5.231 + 12.5\,k \\[4pt] t &= 1.5 + \frac{-107.46 + 360\,k}{28.8} = -2.231 + 12.5\,k \end{aligned}$$

Look at what happened to the periods. The $$360°\,k$$ was divided by 28.8 together with everything else, and it became $$12.5\,k$$ hours. The period of the tide came out by itself.

The order of these two layers matters, and getting it wrong is the most common mistake in this whole subject. Take

$$\sin 3x = 0.5$$

The angle in disguise is $$u = 3x$$. By Step 2, $$u = 30° + 360°\,k$$ or $$u = 150° + 360°\,k$$. Divide by 3:

$$x = 10° + 120°\,k \qquad\text{or}\qquad x = 50° + 120°\,k$$

Between 0° and 360° that gives 10°, 130° and 250° from the first family and 50°, 170° and 290° from the second. Six solutions.

Now the wrong order. "The calculator gives 3x = 30°, so x = 10°. All solutions are x = 10° + 360° k." This finds one solution in the turn, or two with the second angle, where there are six. The periods were added to x, and they belong to u.

{% include figure.html name="teq-inner" caption="The wave sin 3x runs through three periods while x makes one turn. It meets the level 0.5 six times. Adding 360° to x after the division finds only the two that are ringed." %}

The rule: **add the periods to the angle that the function is taken of, and undo the disguise afterwards.**

### Step 5: The solutions that the question wants

An equation with a sine in it has endlessly many solutions. A question almost never wants them all. It wants the ones in a window: today, the first turn, the first four seconds. So the last step is to put every family through the window.

The notice board is for today, from t = 0 to t = 24. Take the first family, $$t = 5.231 + 12.5\,k$$. Which whole numbers k give a time in the window?

- k = 0 gives 5.231, and k = 1 gives 17.731. Both are in the window.
- k = 2 gives 30.231, which is tomorrow, and k = −1 gives −7.269, which was yesterday.

For the second family, $$t = -2.231 + 12.5\,k$$:

- k = 1 gives 10.269, and k = 2 gives 22.769.
- k = 0 gives −2.231. That was 21:46 yesterday. It is a true solution, and it lies outside the window.

Notice that the useful values of k were 0 and 1 in one family and 1 and 2 in the other. The number k is only a counter. Never assume that it starts at 0.

In clock times the four solutions are 05:14, 10:16, 17:44 and 22:46. The equation cannot say which of them open the road and which close it. It only says where the water is at 2.4 m. For the rest, look at the wave or test a moment in between. At 08:00 the angle is $$28.8° \cdot 6.5 = 187.2°$$ and the height is $$3.0 + 2.0\cos 187.2° = 1.02$$ m. The road is dry at 08:00, so it opened at 05:14 and closes at 10:16. Now the board can be written.

| Road opens | Road closes |
| --- | --- |
| 05:14 | 10:16 |
| 17:44 | 22:46 |

For tomorrow, add two periods, 25 hours, to each time. Every entry moves one hour later. The tide tables of real coasts shift from day to day in just this way.

**Counting without listing.** Sometimes the question is only how many. How many solutions has $$\sin 5x = 0.2$$ between 0° and 360°? While x makes one turn, the angle 5x makes five. Each turn of 5x holds two solutions. So there are ten. No calculator is needed for that.

### Step 6: Algebra first

Many equations do not yet say "a function of one angle equals a number". The aim is always to bring them to that form: to one basic equation, or to several. Three tools do most of the work.

**A quadratic in disguise.** Take

$$2\sin^2 x - \sin x - 1 = 0$$

The sine appears squared and plain, and nothing else appears. Write s for $$\sin x$$. Then this is the quadratic $$2s^2 - s - 1 = 0$$ of [lesson 1.8](/math/algebra-refresher/quadratics/), and it factors:

$$(2s + 1)(s - 1) = 0 \quad\text{so}\quad s = -\tfrac12 \ \text{ or }\ s = 1$$

That leaves two basic equations. $$\sin x = 1$$ gives $$x = 90° + 360°\,k$$. $$\sin x = -\tfrac12$$ gives $$x = -30° + 360°\,k$$ and $$x = 210° + 360°\,k$$. Within one turn: 90°, 210° and 330°.

If the quadratic gives a value of s outside the range from −1 to 1, that branch has no solutions, and you drop it.

**Two functions: use an identity to get one.** Take

$$2\cos^2 x + 3\sin x = 3$$

A cosine and a sine in one equation cannot be solved as they stand. The identity $$\cos^2 x = 1 - \sin^2 x$$ of lesson 6.7 turns everything into sines:

$$\begin{aligned} &2\,(1 - s^2) + 3s = 3 \\[4pt] &\text{so}\quad 2s^2 - 3s + 1 = 0 \\[4pt] &\text{so}\quad (2s - 1)(s - 1) = 0 \end{aligned}$$

So $$s = \tfrac12$$ or $$s = 1$$, and within one turn x is 30°, 150° or 90°.

**Two angles: use a formula to get one, then factor.** Take

$$\sin 2x = \sin x$$

The double-angle formula of lesson 6.8 writes the left side with the angle x alone. Then bring everything to one side and factor:

$$\begin{aligned} &2\sin x\cos x - \sin x = 0 \\[4pt] &\text{so}\quad \sin x\,(2\cos x - 1) = 0 \end{aligned}$$

A product is zero exactly when one of its factors is zero. So $$\sin x = 0$$, which gives $$x = 180°\,k$$, or $$\cos x = \tfrac12$$, which gives $$x = \pm 60° + 360°\,k$$. Within one turn: 0°, 60°, 180° and 300°.

All three tools serve one purpose: one function of one angle on the left, a number on the right.

### Step 7: Moves that lose solutions, and moves that invent them

Three steps of algebra are safe with a plain number and treacherous with an expression that holds the unknown. You met them in Stage 1. Here they are easier to overlook, because the danger sits inside a sine or a cosine, and a sine or a cosine is zero again and again. Each has a simple cure.

**Dividing loses solutions.** Take $$\sin 2x = \sin x$$ again, written as $$2\sin x\cos x = \sin x$$. It is tempting to divide both sides by $$\sin x$$. That leaves $$2\cos x = 1$$, and the solutions 60° and 300°. The solutions 0° and 180° are gone. They are exactly the angles at which $$\sin x$$ is zero, and there the division was not allowed.

The cure: do not divide by anything that holds the unknown. Bring it to one side and factor it out, as Step 6 did. A factor keeps its solutions, and a division throws them away.

There is one honest exception. You may divide by an expression when you can show that it is not zero at any solution. In $$\sin x = \cos x$$, suppose $$\cos x$$ were zero. Then $$\sin x$$ would be 1 or −1, and the equation would say that 1 or −1 equals 0. So $$\cos x$$ is not zero at a solution, and dividing by it is safe: $$\tan x = 1$$ and $$x = 45° + 180°\,k$$.

**Squaring invents solutions.** Take

$$\sin x + \cos x = 1$$

Square both sides. The left side becomes $$\sin^2 x + 2\sin x\cos x + \cos^2 x = 1 + \sin 2x$$. So $$\sin 2x = 0$$, which gives $$2x = 180°\,k$$ and

$$x = 90°\,k$$

Test the four angles of one turn in the equation as it was given.

| x | $$\sin x + \cos x$$ | A solution? |
| --- | --- | --- |
| 0° | 0 + 1 = 1 | yes |
| 90° | 1 + 0 = 1 | yes |
| 180° | 0 − 1 = −1 | no |
| 270° | −1 + 0 = −1 | no |

Half of the candidates are false. Squaring cannot tell 1 from −1, since both have the square 1. So the squared equation holds the solutions of $$\sin x + \cos x = 1$$ and also those of $$\sin x + \cos x = -1$$.

{% include figure.html name="teq-squared" caption="The wave sin x + cos x meets the level 1 at 0° and at 90°. The squared equation is also satisfied where the wave meets the level −1, at 180° and at 270°." %}

The cure: after squaring, list every candidate within one full period of the original equation, and test each of them in it. Add the periods only to those that pass. One test for a whole family is not enough when its step is shorter than that period: here $$x = 90°\,k$$ passes at k = 0 and fails at k = 2. The true solutions here are $$x = 360°\,k$$ and $$x = 90° + 360°\,k$$. Lesson 6.11 solves this kind of equation without squaring.

**Cancelling can land in a hole.** Take

$$\frac{\sin 2x}{\cos x} = 2$$

With $$\sin 2x = 2\sin x\cos x$$ the cosine cancels, and $$2\sin x = 2$$ is left: $$\sin x = 1$$ and x = 90°. Put that back. At 90° the cosine is zero, and the left side asks for a division by zero. The only candidate is a place where the equation has no meaning. So this equation has no solution.

The cure is the same as for squaring: every candidate goes back into the equation in the form in which it was given.

| Move | What it does | Cure |
| --- | --- | --- |
| Dividing by an expression that holds the unknown | loses the solutions at which the expression is zero | factor it out |
| Squaring both sides | adds the solutions of the equation with the opposite sign | test every candidate of one full period in the original |
| Cancelling, or multiplying by a denominator | can add places where the original is not defined | test every candidate in the original |

### Step 8: The same function on both sides

Sometimes an equation has a sine on each side, or a cosine on each side. Step 2 already holds the answer. If $$\sin A = \sin B$$, then A is one of the angles whose sine is $$\sin B$$, and those are B and its mirror image:

| Equation | It means |
| --- | --- |
| $$\sin A = \sin B$$ | $$A = B + 360°\,k$$ or $$A = 180° - B + 360°\,k$$ |
| $$\cos A = \cos B$$ | $$A = B + 360°\,k$$ or $$A = -B + 360°\,k$$ |
| $$\tan A = \tan B$$ | $$A = B + 180°\,k$$ |

The functions are gone, and plain equations for the angles are left. Take $$\cos 3x = \cos x$$:

$$\begin{aligned} 3x &= x + 360°\,k \quad\text{so}\quad x = 180°\,k \\[4pt] 3x &= -x + 360°\,k \quad\text{so}\quad x = 90°\,k \end{aligned}$$

The second family already holds the first, so the solutions are $$x = 90°\,k$$.

A sine on one side and a cosine on the other can be brought to this form with the complement rule, $$\cos x = \sin(90° - x)$$. Take $$\sin 2x = \cos x$$, which is $$\sin 2x = \sin(90° - x)$$:

$$\begin{aligned} 2x &= 90° - x + 360°\,k \\[4pt] &\quad \text{so}\quad x = 30° + 120°\,k \\[4pt] 2x &= 180° - (90° - x) + 360°\,k \\[4pt] &\quad \text{so}\quad x = 90° + 360°\,k \end{aligned}$$

Within one turn: 30°, 150° and 270° from the first family, and 90° from the second. Step 6's way gives the same four: $$\cos x\,(2\sin x - 1) = 0$$ holds for 90° and 270°, and for 30° and 150°. Two roads to one answer are a good check.

Equations of this kind say when two waves agree. Problem 13 uses one to find the waves that a row of samples cannot tell apart.

### Step 9: Inequalities, between the crossings

The road of the opening is open while the water stands below 2.4 m. That is an inequality:

$$3.0 + 2.0\cos u < 2.4 \quad\text{so}\quad \cos u < -0.3$$

The work is nearly done. The solutions of the equation $$\cos u = -0.3$$ are the crossings, and they cut the line of angles into stretches. Inside a stretch the wave cannot change sides. To get from below the level to above it, the wave would have to pass the level, and every place where it does so is already marked. So it is enough to test one angle in each stretch.

One period has the crossings 107.46° and 252.54°. Between them lies 180°, where the cosine is −1. That is below −0.3, so the whole stretch between the crossings belongs to the answer. In the other stretch lies 0°, where the cosine is 1. That stretch does not belong. So

$$107.46° + 360°\,k < u < 252.54° + 360°\,k$$

In clock times: from 05:14 to 10:16, and from 17:44 to 22:46. Each open stretch lasts $$\tfrac{252.54 - 107.46}{28.8} = 5.04$$ hours, which is 40.3% of the time.

{% include figure.html name="teq-ineq" caption="Solving sin x > 0.5. The crossings at 30° and 150° cut the period into two stretches. One test point in each decides. On the circle the answer is the arc above the level line." %}

The method in three moves: solve the equation, mark the crossings, test one point in every stretch. For $$\sin x > 0.5$$ the crossings are 30° and 150°. The test point 90° has the sine 1, so the answer is $$30° < x < 150°$$, with $$360°\,k$$ added to both ends.

Two things need care.

- **The ends of a stretch must stand in rising order.** The solutions of $$\cos x > -0.3$$ lie in the other stretch, and it runs across 0°: from −107.46° to 107.46°. Written with positive angles it runs from 252.54° to 467.46°. "From 252.54° to 107.46°" is not a stretch.
- **A tangent changes sides at its jumps as well.** The tangent jumps from large positive to large negative values at 90° and at 270° (lesson 6.5). So for an inequality with a tangent the jumps are marked along with the crossings. $$\tan x > 1$$ holds from 45° to 90°, and again from 225° to 270°.

### Step 10: When no algebra helps

Here is an equation that looks harmless:

$$\cos x = x$$

The unknown stands inside a cosine and also outside. No identity, no substitution and no factoring brings this to a basic equation. Nobody has found a formula for its solution that uses only the functions of this course.

One thing first. The right side is a plain number, so the x inside the cosine must be a plain number too. That means radians (lesson 6.1). With degrees the equation would be a different one.

An equation without a formula can still be solved, as far as you like. Lesson 4.5 gave the method: sketch, bracket, halve.

- **Sketch.** Draw $$y = \cos x$$ and $$y = x$$. Between 0 and 1 the line rises from 0 to 1 and the cosine falls from 1 to 0.54, so they cross once there. To the right of 1 the line is above 1, and to the left of −1 it is below −1, out of the cosine's reach. Between −1 and 0 the line is negative and the cosine is positive. So there is exactly one solution.
- **Bracket.** At x = 0.7 the cosine is 0.7648, larger than x. At x = 0.8 it is 0.6967, smaller than x. The solution lies between 0.7 and 0.8.
- **Halve.** At 0.75 the cosine is 0.7317, smaller than x, so the solution lies between 0.7 and 0.75. At 0.725 it is 0.7485, larger, so between 0.725 and 0.75. Each halving cuts the doubt in two.

This equation also has a quicker way. Start with any number and press the cosine key again and again, with the calculator set to radians:

$$\begin{aligned} 1 \ &\to\ 0.5403 \ \to\ 0.8576 \ \to\ 0.6543 \\[4pt] &\to\ 0.7935 \ \to\ 0.7014 \ \to\ \dots \ \to\ 0.7391 \end{aligned}$$

The numbers close in on 0.7391 from both sides. A number that the cosine sends to itself is a solution of $$\cos x = x$$. It is a fixed point, in the language of lesson 5.6, and the picture is the staircase of that lesson.

{% include figure.html name="teq-fixed" caption="The equation cos x = x, with x in radians. The curve and the line cross once. Pressing the cosine key again and again walks round the crossing in a shrinking spiral." %}

So $$x \approx 0.7391$$. As an angle that is 42.35°.

The sketch is the part to keep. Before any equation of this mixed kind is solved by numbers, a sketch says how many solutions to look for, and roughly where. Problem 12 has an equation of this kind with seven of them.

## Where the formula comes from

Steps 2 and 3 read the solutions off a picture: a line meets the circle in two points. A proof should show that these two families are all the solutions, without leaning on the drawing. It needs one formula from lesson 6.8 and one fact about zeros.

**The fact.** A point of the unit circle has the height 0 only at $$(1, 0)$$ and at $$(-1, 0)$$, so $$\sin u = 0$$ exactly when $$u = 180°\,k$$. Its x-coordinate is 0 only at the top and at the bottom, so $$\cos u = 0$$ exactly when $$u = 90° + 180°\,k$$.

**The formula.** Lesson 6.8 added the formulas for $$\sin(P + Q)$$ and $$\sin(P - Q)$$. Subtract them this time. The terms $$\sin P\cos Q$$ cancel, and what is left is

$$\sin(P + Q) - \sin(P - Q) = 2\cos P\sin Q$$

Now choose P and Q so that P + Q is x and P − Q is a. That needs $$P = \tfrac{x + a}{2}$$ and $$Q = \tfrac{x - a}{2}$$. So

$$\sin x - \sin a = 2\cos\frac{x + a}{2}\,\sin\frac{x - a}{2}$$

A difference of two sines has become a product.

**The proof.** Let c be a number from −1 to 1, and let $$a = \arcsin c$$, so that $$\sin a = c$$. Then $$\sin x = c$$ says $$\sin x - \sin a = 0$$, and by the formula that is a product equal to zero. A product is zero exactly when a factor is zero.

- $$\sin\tfrac{x - a}{2} = 0$$ exactly when $$\tfrac{x - a}{2} = 180°\,k$$, which is $$x = a + 360°\,k$$.
- $$\cos\tfrac{x + a}{2} = 0$$ exactly when $$\tfrac{x + a}{2} = 90° + 180°\,k$$, which is $$x = 180° - a + 360°\,k$$.

Those are the two families of Step 2, and there is no third factor that could hide another solution.

**The cosine** goes the same way. Subtracting the two sum formulas for the cosine gives $$\cos x - \cos a = -2\sin\tfrac{x + a}{2}\sin\tfrac{x - a}{2}$$. The product is zero when $$x = a + 360°\,k$$ or when $$x = -a + 360°\,k$$.

**The tangent.** Let $$\tan x = \tan a$$, where both tangents exist, so that neither cosine is zero. Multiply $$\tfrac{\sin x}{\cos x} = \tfrac{\sin a}{\cos a}$$ by both cosines:

$$\begin{aligned} &\sin x\cos a - \cos x\sin a = 0 \\[4pt] &\text{which is}\quad \sin(x - a) = 0 \end{aligned}$$

by the difference formula. So $$x - a = 180°\,k$$. One family, with the period 180°.

<div class="callout callout-tip" markdown="1">
**Look at the method of this proof.** It solved an equation by turning a difference into a product and reading off the zeros of the factors. Step 6 did the same with $$\sin 2x - \sin x$$. A product equal to zero is the most useful form an equation can have. Lesson 6.11 turns sums of waves into products, and hears the result.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A wiper passes a camera

Behind the windscreen of a car sits a camera that watches the road for the driver's assistance systems. In rain a wiper blade sweeps through its view. Measured from its parked position, the angle of the blade is close to

$$\theta(t) = 55° - 55°\cos(240° \cdot t)$$

with t in seconds. The blade swings between 0° and 110°, and one sweep there and back takes 1.5 seconds. The camera looks through the glass at the place where the blade stands at 75°.

- (a) Find every time in the first 4 seconds at which the blade passes the camera.
- (b) How long are the gaps between one pass and the next?
- (c) For what share of the time is the blade beyond the camera, at more than 75°?
- (d) The camera is moved to the place where the blade turns round, at 110°. What changes?

**Asked.** All times in a window at which a wave is at a given level, and the stretches in which it is above the level.

**Plan.** Bring the equation to the form "cosine of an angle equals a number". Call the angle $$u = 240°\,t$$. Solve for u with both families and all periods, then divide by 240 and pick the times in the window. For (c), test one point between the crossings.

**Work.** (a) Set $$\theta = 75°$$:

$$55 - 55\cos u = 75 \quad\text{so}\quad \cos u = -\frac{20}{55} = -0.3636$$

The calculator gives $$\arccos(-0.3636) = 111.32°$$. By Step 3, $$u = 111.32° + 360°\,k$$ or $$u = -111.32° + 360°\,k$$. Divide by 240:

$$t = 0.4638 + 1.5\,k \qquad\text{or}\qquad t = -0.4638 + 1.5\,k$$

Now the window from 0 to 4. The first family gives 0.464, 1.964 and 3.464 for k = 0, 1 and 2. The second family gives 1.036 and 2.536 for k = 1 and 2. Its k = 0 is negative, and its k = 3 is 4.036, just outside. In order:

$$0.464 \quad 1.036 \quad 1.964 \quad 2.536 \quad 3.464 \ \text{ seconds}$$

(b) From 0.464 to 1.036 is 0.572 s. From 1.036 to 1.964 is 0.928 s. Then 0.572 s again. A short gap and a long gap take turns, and together they make one sweep: $$0.572 + 0.928 = 1.5$$ s.

{% include figure.html name="teq-wiper" caption="The angle of the wiper blade against time, and the level of the camera. The blade passes the camera on the way out and again on the way back, so the passes come in pairs: a short gap, then a long one." %}

(c) The blade is beyond the camera when $$\cos u < -0.3636$$. One period has the crossings 111.32° and $$360° - 111.32° = 248.68°$$. The test point 180° lies between them, and there θ is 110°, which is more than 75°. So the stretch between the crossings is the answer, and its share of the period is

$$\frac{248.68 - 111.32}{360} = \frac{137.36}{360} = 0.382$$

About 38% of the time.

(d) Now $$55 - 55\cos u = 110$$, so $$\cos u = -1$$. The level line touches the wave at its lowest point, and the two families become one: $$u = 180° + 360°\,k$$ and $$t = 0.75 + 1.5\,k$$. The blade arrives once per sweep, at even gaps of 1.5 s, and it never goes beyond the camera.

**Close.** Put one time back. At t = 0.4638 the angle u is 111.31°, its cosine is −0.3634, and $$\theta = 55 + 55 \cdot 0.3634 = 74.99°$$. The uneven rhythm of (b) is the mark of the two families. One family holds the passes on the way out, and the other the passes on the way back. Software that expected the blade at even gaps of 0.75 s would look for it at the wrong moments, except with the camera at the middle of the sweep.

**Answer:** (a) 0.464 s, 1.036 s, 1.964 s, 2.536 s and 3.464 s. (b) 0.572 s and 0.928 s in turn. (c) About 38%. (d) One pass per sweep, at 0.75 s, 2.25 s and so on.

### Example 2: Where a sound can be cut

An audio editor cuts a recording only at a moment when the wave is at zero. A cut at any other place leaves a jump in the wave, and a jump is heard as a click. A recording holds a tone of 220 Hz and its octave, 440 Hz, equally loud:

$$\begin{aligned} &s(t) = \cos u + \cos 2u \\[4pt] &\text{with}\quad u = 360° \cdot 220 \cdot t \end{aligned}$$

With t in milliseconds, u grows by 79.2° per millisecond.

- (a) Find every angle u at which the wave is zero.
- (b) Give the possible cuts within the first period as times.
- (c) At one of these places the wave only touches zero and does not pass through. Which one, and how can you tell without a drawing?
- (d) The 220 Hz tone alone is zero twice in each period. How often is the sum?

**Asked.** All zeros of a sum of two cosines whose angles differ.

**Plan.** Two angles, u and 2u, stand in the way. The double-angle formula $$\cos 2u = 2\cos^2 u - 1$$ leaves one angle, and then the equation is a quadratic in $$\cos u$$.

**Work.** (a) Write c for $$\cos u$$:

$$\begin{aligned} &c + 2c^2 - 1 = 0 \\[4pt] &\text{so}\quad (2c - 1)(c + 1) = 0 \\[4pt] &\text{so}\quad c = \tfrac12 \ \text{ or }\ c = -1 \end{aligned}$$

Your move: solve the two basic equations for u. Turn the solutions of one period into times. For (c), look at the two factors and ask which of them can change its sign. Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

$$\cos u = \tfrac12$$ gives $$u = 60° + 360°\,k$$ or $$u = -60° + 360°\,k$$. $$\cos u = -1$$ gives the single family $$u = 180° + 360°\,k$$. Within one period, from 0° to 360°, the zeros are at 60°, 180° and 300°.

(b) Divide by 79.2. The period is $$\tfrac{360}{79.2} = 4.545$$ ms, and the zeros are at

$$\begin{aligned} &\frac{60}{79.2} = 0.758 \\[4pt] &\frac{180}{79.2} = 2.273 \\[4pt] &\frac{300}{79.2} = 3.788 \ \text{ milliseconds} \end{aligned}$$

(c) In factored form the wave is $$s = (2c - 1)(c + 1)$$. The factor $$c + 1$$ is never negative, because a cosine is never below −1. It is zero at 180° and positive on both sides. Near 180° the other factor is close to $$2 \cdot (-1) - 1 = -3$$. So the wave is negative just before 180° and negative just after: it comes up to zero and turns back. At 60° and at 300° the factor $$2c - 1$$ is zero, and it does change its sign there, so the wave passes through.

{% include figure.html name="teq-octave" caption="A tone and its octave, added. Within one period the sum passes through zero at 60° and at 300°, and it touches zero from below at 180°." %}

(d) Three times: two crossings and one touch.

</details>

**Close.** Check the zeros in the wave as it was given. At 60°: $$\cos 60° + \cos 120° = 0.5 - 0.5 = 0$$. At 180°: $$\cos 180° + \cos 360° = -1 + 1 = 0$$. And the touch: at 170° the sum is $$-0.9848 + 0.9397 = -0.045$$, and at 190° it is the same. All three places are safe for a cut, since the wave is at zero there.

**Answer:** (a) $$u = \pm 60° + 360°\,k$$ and $$u = 180° + 360°\,k$$. (b) At 0.758 ms, 2.273 ms and 3.788 ms. (c) At 2.273 ms, where the factor $$c + 1$$ is zero. (d) Three times.

### Example 3: Off the usual path. A weight comes back to where it started

A weight hangs on a spring. It is pulled 4 cm below its place of rest and then let go with a push downwards. From then on its distance below the place of rest, in centimetres, is

$$x(t) = 3\sin u + 4\cos u \qquad\text{with}\qquad u = 720° \cdot t$$

and t in seconds: two swings per second. At t = 0 the distance is 4, as it should be.

- (a) Find every time in the first second after the start at which the weight is again 4 cm below its place of rest.
- (b) How often per swing does it pass that height?
- (c) Solving this by squaring produces more candidates than solutions. Where is the weight at the false ones?

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** All solutions of $$3\sin u + 4\cos u = 4$$, turned into times.

**Plan.** A sine and a cosine of the same angle, both to the first power. No identity of Step 6 removes one of them directly. So put the cosine alone on one side and square, which lets $$\cos^2 u = 1 - \sin^2 u$$ do its work. Squaring can invent solutions (Step 7), so every candidate must be tested.

**Work.** (a) Write s for $$\sin u$$ and c for $$\cos u$$. From $$4c = 4 - 3s$$, squared:

$$\begin{aligned} 16\,(1 - s^2) &= 16 - 24s + 9s^2 \\[4pt] 25s^2 - 24s &= 0 \\[4pt] s\,(25s - 24) &= 0 \end{aligned}$$

So $$s = 0$$ or $$s = 0.96$$. Each value of the sine belongs to two angles within one turn:

| Candidate u | $$\sin u$$ | $$\cos u$$ | $$3\sin u + 4\cos u$$ | Passes? |
| --- | --- | --- | --- | --- |
| 0° | 0 | 1 | 4 | yes |
| 180° | 0 | −1 | −4 | no |
| 73.74° | 0.96 | 0.28 | 2.88 + 1.12 = 4 | yes |
| 106.26° | 0.96 | −0.28 | 2.88 − 1.12 = 1.76 | no |

Two families pass: $$u = 360°\,k$$ and $$u = 73.74° + 360°\,k$$. Divide by 720:

$$t = 0.5\,k \qquad\text{or}\qquad t = 0.1024 + 0.5\,k$$

In the first second after the start: 0.102 s, 0.5 s, 0.602 s and 1 s.

(b) Twice per swing. Once it comes back up through that height, 0.102 s after the start, and once it arrives there from above, at the end of the swing.

(c) At $$u = 180°$$, which is t = 0.25 s, the distance is −4: the weight is 4 cm above its place of rest. At $$u = 106.26°$$, which is t = 0.148 s, it is 1.76 cm below. Neither is the height that was asked for. The squared equation $$(4c)^2 = (4 - 3s)^2$$ also holds when $$4c = -(4 - 3s)$$, and the two false candidates are the solutions of that other equation.

{% include figure.html name="teq-spring" caption="The motion of the weight and the level 4 cm. The wave meets the level twice in each swing. The two false candidates lie on the mirror wave 3 sin u − 4 cos u, which the squaring let in." %}

**Check.** There is a second road, and it needs no squaring. It reads the sum formula of lesson 6.8 from right to left. For that the numbers in front of the sine and the cosine must be the cosine and the sine of one angle, so their squares must add up to 1. The squares of 3 and 4 add up to 25. So take out the factor 5: $$3\sin u + 4\cos u = 5\,(0.6\sin u + 0.8\cos u)$$. Now 0.6 and 0.8 are the cosine and the sine of 53.13°, and by the sum formula the bracket is $$\sin(u + 53.13°)$$. So the equation says

$$5\sin(u + 53.13°) = 4 \quad\text{so}\quad \sin(u + 53.13°) = 0.8$$

By Step 2 the angle $$u + 53.13°$$ is $$53.13° + 360°\,k$$ or $$126.87° + 360°\,k$$. So u is $$360°\,k$$ or $$73.74° + 360°\,k$$: the same two families, with nothing to weed out. This form also shows the motion. The weight swings 5 cm each way. The push carries it from 4 cm down to 5 cm, and on the way back it passes 4 cm again. Lesson 6.11 makes a method of this.

**The wrong turn.** Keeping all four candidates: "the weight is at 4 cm four times in each swing, at 0.102 s, 0.148 s, 0.25 s and 0.5 s." The algebra was right in every line. The squaring let in two families that do not solve the equation, and no test was made.

*How to notice:* count before you trust a list. A single wave meets a level at most twice in each period (Step 1), so four meetings per swing cannot be right. And test: at 0.25 s, half a swing after the start, the weight must be on the other side of its place of rest.

**Answer:** (a) At 0.102 s, 0.5 s, 0.602 s and 1 s. (b) Twice. (c) 4 cm above the place of rest at 0.25 s, and 1.76 cm below it at 0.148 s.

</details>

## What people get wrong

- **Stopping at the calculator's angle.** *How to notice:* sketch the wave and the level. If the level lies between the lowest and the highest value, the wave meets it twice in every period.
- **Building the second angle with the wrong mirror.** For a sine the second angle is 180° − x, and for a cosine it is −x. *How to notice:* put the second angle back into the equation. With the wrong mirror the sign of the result is wrong.
- **Adding the periods too late.** From $$\sin 3x = 0.5$$ to x = 10°, and then "+ 360° k". *How to notice:* count. While x makes one turn, 3x makes three, so there must be six solutions in the turn.
- **Giving the tangent the period 360°.** *How to notice:* the line through the centre meets the circle twice, half a turn apart. Half of the solutions are missing otherwise.
- **Dividing by sin x or cos x.** *How to notice:* before you divide, ask whether the divisor can be zero. If it can, factor.
- **Squaring, and not testing.** *How to notice:* the moment you square, write "test" in the margin. Then test every candidate within one period of the original equation, not one for each family.
- **Letting k start at 0.** *How to notice:* try k = −1 and the next k beyond your last one. A family can enter the window at any k.
- **Solving an inequality by solving the equation only.** The crossings are the ends of the stretches, and they do not say which stretches count. *How to notice:* you have not tested a point.
- **A mixed equation in the wrong unit.** In $$\cos x = x$$ the x is a number, so the angle is in radians. *How to notice:* with the calculator set to degrees, pressing the cosine key again and again ends at 0.99985, which is not 0.7391.
- **Reading "no solution" as a failure.** $$\sin x = 1.2$$ has no solution, and saying so is the correct and complete answer.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find all solutions. Then list the ones from 0° up to, and not including, 360°.

- (a) $$\sin x = \tfrac{\sqrt3}{2}$$
- (b) $$\cos x = -\tfrac12$$
- (c) $$\tan x = -1$$
- (d) $$\sin x = -0.6$$
- (e) $$\cos x = 1.2$$
- (f) $$\sin x = -1$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The calculator's angle, or the table of lesson 6.3, gives 60°. The second angle is $$180° - 60° = 120°$$. So $$x = 60° + 360°\,k$$ or $$x = 120° + 360°\,k$$. In the turn: 60° and 120°.

(b) $$\arccos(-\tfrac12) = 120°$$, and the second angle is −120°. So $$x = \pm 120° + 360°\,k$$. In the turn: 120° and $$-120° + 360° = 240°$$.

(c) $$\arctan(-1) = -45°$$, and a tangent has one family with the period 180°: $$x = -45° + 180°\,k$$. In the turn: 135° and 315°, for k = 1 and k = 2.

(d) The calculator gives −36.87°. The second angle is $$180° + 36.87° = 216.87°$$. So $$x = -36.87° + 360°\,k$$ or $$x = 216.87° + 360°\,k$$. In the turn: 216.87° and 323.13°.

(e) No solution. A cosine is never larger than 1.

(f) The level line touches the circle at the bottom. One family: $$x = 270° + 360°\,k$$, which can also be written $$-90° + 360°\,k$$. In the turn: 270°.

**Check.** Put the second angle of each back. $$\sin 120° = 0.866$$, which is $$\tfrac{\sqrt3}{2}$$. $$\cos 240° = -0.5$$. $$\tan 315° = -1$$. $$\sin 216.87° = -0.6$$. In (c), k = 0 gives −45°, which is outside the turn: the counter did not start at 0.

**Answer:** (a) 60° and 120°. (b) 120° and 240°. (c) 135° and 315°. (d) 216.87° and 323.13°. (e) None. (f) 270°. Add $$360°\,k$$ to each for all solutions, and in (c) $$180°\,k$$ to 135°.

</details>

**2.** The unknown sits inside the angle.

- (a) $$\sin 2x = 0.5$$. Find all solutions, and the ones from 0° to 360°.
- (b) $$\cos(3x - 30°) = 0$$. Find the solutions from 0° to 180°.
- (c) $$\tan\tfrac{x}{2} = 1$$. Find the solutions from 0° to 720°.
- (d) $$2\cos(x + 20°) = 1$$. Find the solutions from 0° to 360°.
- (e) Without solving: how many solutions has $$\sin 4x = -0.9$$ from 0° to 360°? And $$\cos\tfrac{x}{3} = 0.5$$?

<details class="check" markdown="1">
<summary>Solution</summary>

In each part, solve for the whole angle first, with its periods, and undo the disguise last.

(a) $$2x = 30° + 360°\,k$$ or $$2x = 150° + 360°\,k$$. Divide by 2: $$x = 15° + 180°\,k$$ or $$x = 75° + 180°\,k$$. From 0° to 360°: 15°, 195°, 75° and 255°.

(b) A cosine is zero at $$90° + 180°\,k$$. So $$3x - 30° = 90° + 180°\,k$$, which gives $$3x = 120° + 180°\,k$$ and $$x = 40° + 60°\,k$$. From 0° to 180°: 40°, 100° and 160°.

(c) $$\tfrac{x}{2} = 45° + 180°\,k$$, so $$x = 90° + 360°\,k$$. From 0° to 720°: 90° and 450°. Halving the angle has doubled the period.

(d) $$\cos(x + 20°) = \tfrac12$$, so $$x + 20° = 60° + 360°\,k$$ or $$x + 20° = -60° + 360°\,k$$. Then $$x = 40° + 360°\,k$$ or $$x = -80° + 360°\,k$$. From 0° to 360°: 40° and 280°.

(e) While x makes one turn, 4x makes four, and each turn of 4x holds two solutions: eight. For the second equation, $$\tfrac{x}{3}$$ only goes from 0° to 120° while x makes its turn. On that stretch the cosine falls from 1 to −0.5 and passes 0.5 once, at $$\tfrac{x}{3} = 60°$$. One solution, x = 180°.

**Check.** (a) $$\sin(2 \cdot 255°) = \sin 510° = \sin 150° = 0.5$$. (b) $$3 \cdot 160° - 30° = 450°$$, and $$\cos 450° = \cos 90° = 0$$. (c) $$\tan 225° = 1$$. (d) $$2\cos 300° = 1$$.

**Answer:** (a) 15°, 75°, 195° and 255°. (b) 40°, 100° and 160°. (c) 90° and 450°. (d) 40° and 280°. (e) Eight, and one.

</details>

**3.** Bring each equation to basic equations, and give the solutions from 0° up to, and not including, 360°.

- (a) $$2\cos^2 x - \cos x - 1 = 0$$
- (b) $$\sin^2 x = \sin x$$
- (c) $$2\sin^2 x + 3\cos x = 3$$
- (d) $$\tan^2 x = 3$$
- (e) $$\cos 2x = \sin x$$
- (f) $$2\sin^2 x - 5\sin x + 2 = 0$$

<details class="check" markdown="1">
<summary>Solution</summary>

Write s for $$\sin x$$ and c for $$\cos x$$.

(a) $$(2c + 1)(c - 1) = 0$$, so $$c = -\tfrac12$$ or $$c = 1$$. Solutions: 120°, 240° and 0°.

(b) Bring everything to one side: $$s^2 - s = 0$$, so $$s\,(s - 1) = 0$$. Then $$s = 0$$, which gives 0° and 180°, or $$s = 1$$, which gives 90°. Dividing by $$\sin x$$ would have lost 0° and 180°.

(c) Replace $$\sin^2 x$$ by $$1 - c^2$$: $$2 - 2c^2 + 3c = 3$$, so $$2c^2 - 3c + 1 = 0$$ and $$(2c - 1)(c - 1) = 0$$. Then $$c = \tfrac12$$, which gives 60° and 300°, or $$c = 1$$, which gives 0°.

(d) $$\tan x = \sqrt3$$ or $$\tan x = -\sqrt3$$. The first gives $$60° + 180°\,k$$: 60° and 240°. The second gives $$-60° + 180°\,k$$: 120° and 300°. A square has two roots, and each needs its own equation.

(e) Use the form of the double angle that holds only sines, $$\cos 2x = 1 - 2s^2$$: $$1 - 2s^2 = s$$, so $$2s^2 + s - 1 = 0$$ and $$(2s - 1)(s + 1) = 0$$. Then $$s = \tfrac12$$, which gives 30° and 150°, or $$s = -1$$, which gives 270°.

(f) $$(2s - 1)(s - 2) = 0$$, so $$s = \tfrac12$$ or $$s = 2$$. A sine cannot be 2, so that branch is empty. Solutions: 30° and 150°.

**Check.** One value from each part, in the equation as given. (a) At 120°: $$2 \cdot 0.25 + 0.5 - 1 = 0$$. (c) At 60°: $$2 \cdot 0.75 + 1.5 = 3$$. (e) At 270°: $$\cos 540° = \cos 180° = -1$$, and $$\sin 270° = -1$$. (f) At 150°: $$2 \cdot 0.25 - 2.5 + 2 = 0$$.

**Answer:** (a) 0°, 120° and 240°. (b) 0°, 90° and 180°. (c) 0°, 60° and 300°. (d) 60°, 120°, 240° and 300°. (e) 30°, 150° and 270°. (f) 30° and 150°.

</details>

**4.** Give the solutions from 0° up to, and not including, 360°.

- (a) $$\sin 3x = \sin x$$
- (b) $$\cos 2x = \cos(x + 30°)$$
- (c) $$3\sin x = \cos x$$
- (d) $$\tan 2x = \tan(x + 40°)$$
- (e) $$\sin x - \cos x = 1$$. Square both sides, and do not forget what squaring asks for.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By Step 8, $$3x = x + 360°\,k$$, which gives $$x = 180°\,k$$, or $$3x = 180° - x + 360°\,k$$, which gives $$x = 45° + 90°\,k$$. In the turn: 0° and 180° from the first family, and 45°, 135°, 225° and 315° from the second.

(b) $$2x = x + 30° + 360°\,k$$, which gives $$x = 30° + 360°\,k$$, or $$2x = -(x + 30°) + 360°\,k$$, which gives $$3x = -30° + 360°\,k$$ and $$x = -10° + 120°\,k$$. In the turn: 30° from the first family, and 110°, 230° and 350° from the second.

(c) The 3 in front spoils the complement rule, so make a tangent. At a solution the cosine cannot be zero, because the left side would then be 3 or −3 and not 0. So dividing by $$\cos x$$ is safe: $$3\tan x = 1$$, so $$\tan x = \tfrac13$$ and $$x = 18.43° + 180°\,k$$. In the turn: 18.43° and 198.43°.

(d) $$2x = x + 40° + 180°\,k$$, so $$x = 40° + 180°\,k$$. In the turn: 40° and 220°. Both tangents exist there: for x = 40° both sides are $$\tan 80°$$.

(e) Squared: $$\sin^2 x - 2\sin x\cos x + \cos^2 x = 1$$, so $$1 - \sin 2x = 1$$ and $$\sin 2x = 0$$. Then $$x = 90°\,k$$: the candidates 0°, 90°, 180° and 270°. Now the test in the original equation:

| x | $$\sin x - \cos x$$ | A solution? |
| --- | --- | --- |
| 0° | 0 − 1 = −1 | no |
| 90° | 1 − 0 = 1 | yes |
| 180° | 0 + 1 = 1 | yes |
| 270° | −1 − 0 = −1 | no |

**Check.** (a) $$\sin 135° = 0.7071$$ and $$\sin 405° = \sin 45° = 0.7071$$. (b) At 110°: $$\cos 220° = -0.766$$ and $$\cos 140° = -0.766$$. (d) At 220°: $$\tan 440° = \tan 80°$$ and $$\tan 260° = \tan 80°$$, since a tangent repeats every 180°.

**Answer:** (a) 0°, 45°, 135°, 180°, 225° and 315°. (b) 30°, 110°, 230° and 350°. (c) 18.43° and 198.43°. (d) 40° and 220°. (e) 90° and 180°.

</details>

**5.** Solve each inequality for x from 0° to 360°.

- (a) $$\sin x \ge \tfrac12$$
- (b) $$\cos x < -0.2$$
- (c) $$\tan x < 1$$
- (d) $$2\sin^2 x < 1$$
- (e) $$\sin 2x > 0$$

<details class="check" markdown="1">
<summary>Solution</summary>

Each time: solve the equation, mark the crossings, test one point in every stretch.

(a) Crossings at 30° and 150°. The test point 90° has the sine 1. So $$30° \le x \le 150°$$. The ends belong to the answer, because the sign is "at least".

(b) $$\arccos(-0.2) = 101.54°$$, and the second crossing is at $$360° - 101.54° = 258.46°$$. The test point 180° has the cosine −1. So $$101.54° < x < 258.46°$$.

(c) The equation $$\tan x = 1$$ has the solutions 45° and 225°. The tangent jumps at 90° and at 270°, and those are marked as well. Test points: $$\tan 20° = 0.36$$, which passes. $$\tan 60° = 1.73$$, which fails. $$\tan 120° = -1.73$$, which passes. $$\tan 240° = 1.73$$, which fails. $$\tan 300° = -1.73$$, which passes. So x lies from 0° to 45°, or from 90° to 225°, or from 270° to 360°, without 45°, 90°, 225° and 270° themselves. The crossings 45° and 225° end a stretch, and so do the jumps.

(d) The inequality says $$\sin^2 x < \tfrac12$$. The equation $$\sin^2 x = \tfrac12$$ means $$\sin x = \pm 0.7071$$, with the crossings 45°, 135°, 225° and 315°. Test points: at 0°, $$2\sin^2 x$$ is 0, which passes. At 90° it is 2, which fails. At 180° it passes, and at 270° it fails. So x lies from 0° to 45°, or from 135° to 225°, or from 315° to 360°, without the crossings themselves.

(e) $$\sin 2x = 0$$ at $$x = 90°\,k$$: the crossings 0°, 90°, 180°, 270° and 360°. Test points: $$\sin 90° = 1$$ at x = 45°, which passes. $$\sin 270° = -1$$ at x = 135°, which fails. Then the pattern repeats. So $$0° < x < 90°$$ or $$180° < x < 270°$$.

**Check.** (d) can be done a second way. By lesson 6.8, $$2\sin^2 x = 1 - \cos 2x$$, so the inequality says $$\cos 2x > 0$$. At x = 0° that is true, and at x = 90° it is false, as found. In (b) the stretch is $$258.46° - 101.54° = 156.92°$$ long, less than half a turn, as it should be for a level below zero.

**Answer:** (a) $$30° \le x \le 150°$$. (b) $$101.54° < x < 258.46°$$. (c) From 0° to 45°, from 90° to 225° and from 270° to 360°. (d) From 0° to 45°, from 135° to 225° and from 315° to 360°. (e) $$0° < x < 90°$$ or $$180° < x < 270°$$.

</details>

### In the wild

**6.** Lesson 6.4 fitted a sine wave to the length of the day in Berlin. With d for the number of the day in the year, the length in hours is close to

$$\begin{aligned} &L(d) = 12.24 + 4.59\sin u \\[4pt] &\text{with}\quad u = \frac{360°}{365}\,(d - 80) \end{aligned}$$

- (a) On which days is the day 14 hours long?
- (b) For how many days of the year is it longer than 14 hours?
- (c) On which days is it 8 hours long, and for how many days is it shorter than that?
- (d) On which days is it 17 hours long?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$12.24 + 4.59\sin u = 14$$ gives $$\sin u = \tfrac{1.76}{4.59} = 0.38344$$. The calculator says 22.55°, and the second angle is $$180° - 22.55° = 157.45°$$. Undo the disguise with $$d = 80 + \tfrac{365}{360}\,u$$:

$$\begin{aligned} d &= 80 + \frac{365}{360} \cdot 22.55 = 102.86 \\[4pt] d &= 80 + \frac{365}{360} \cdot 157.45 = 239.64 \end{aligned}$$

Adding 360° to u adds 365 to d, which is the same day one year later. So within the year there are two days: day 103, which is 13 April, and day 240, which is 28 August.

(b) Between the two crossings lies u = 90°, the longest day, so the days between them are the long ones: $$239.64 - 102.86 = 136.8$$, about 137 days.

(c) $$\sin u = \tfrac{8 - 12.24}{4.59} = -0.92375$$. The calculator says −67.48°, and the second angle is $$180° + 67.48° = 247.48°$$:

$$\begin{aligned} d &= 80 + \frac{365}{360} \cdot (-67.48) = 11.58 \\[4pt] d &= 80 + \frac{365}{360} \cdot 247.48 = 330.92 \end{aligned}$$

So the day is 8 hours long about 12 January and about 27 November. The short days lie between the second crossing and the first one of the next year: from day 330.92 to day $$11.58 + 365 = 376.58$$. That is 45.7 days, about 46, and the stretch runs across the turn of the year.

(d) $$\sin u = \tfrac{17 - 12.24}{4.59} = 1.037$$. No solution: in this model the longest day has $$12.24 + 4.59 = 16.83$$ hours.

**Check.** The two days of (a) should lie equally far from the longest day, which the model puts at u = 90°, day $$80 + 91.25 = 171.25$$. And they do: $$171.25 - 102.86 = 68.39$$ and $$239.64 - 171.25 = 68.39$$. Put day 102.86 back: u is 22.55°, and $$12.24 + 4.59 \cdot 0.3835 = 14.00$$ hours.

**Answer:** (a) About 13 April and 28 August. (b) About 137 days. (c) About 12 January and 27 November, and about 46 days. (d) Never.

</details>

**7.** An amplifier can put out at most 12 volts, upwards or downwards. A guitar tone of 440 Hz is turned up so far that the amplifier is asked for

$$\begin{aligned} &v(t) = 15\sin u \ \text{ volts} \\[4pt] &\text{with}\quad u = 360° \cdot 440 \cdot t \end{aligned}$$

Wherever the wave asks for more than 12 V, or less than −12 V, the output stays flat at the limit. The wave is clipped, and the tone sounds harsh. With t in milliseconds, u grows by 158.4° per millisecond.

- (a) During which stretches of the first period is the wave clipped? Give them as angles and as times.
- (b) What share of the time is that?
- (c) Does the share change when the guitarist plays a higher note at the same loudness?
- (d) The volume is turned down until the amplifier is asked for 12.5 V at the peaks. What share is clipped now? At which amplitude does the clipping end?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The wave is clipped where $$15\sin u > 12$$ or $$15\sin u < -12$$, that is, where the sine is above 0.8 or below −0.8.

The equation $$\sin u = 0.8$$ has the solutions 53.13° and 126.87° in the first turn. The test point 90° has the sine 1, so the wave is clipped at the top from 53.13° to 126.87°. The equation $$\sin u = -0.8$$ has the solutions $$180° + 53.13° = 233.13°$$ and $$360° - 53.13° = 306.87°$$, and the test point 270° has the sine −1. So the wave is clipped at the bottom from 233.13° to 306.87°.

Divide by 158.4 for the times: from 0.335 ms to 0.801 ms, and from 1.472 ms to 1.937 ms. The period is $$\tfrac{360}{158.4} = 2.273$$ ms.

(b) Each stretch is $$126.87° - 53.13° = 73.74°$$ long, and there are two:

$$\frac{2 \cdot 73.74}{360} = 0.41$$

The wave is clipped for 41% of the time.

(c) No. The share was found from angles alone. A higher note runs through its 360° in a shorter time, and the same share of that time is clipped.

(d) Now the limit is reached where the sine is $$\tfrac{12}{12.5} = 0.96$$. $$\arcsin 0.96 = 73.74°$$, and the second angle is 106.26°. Each stretch is $$106.26° - 73.74° = 32.52°$$ long, and the share is $$\tfrac{2 \cdot 32.52}{360} = 0.181$$, about 18%. The clipping ends when the amplitude is 12 V. Then the equation is $$\sin u = 1$$, the two crossings have become one touch at 90°, and the stretch between them has the length zero.

**Check.** At 90° the wave asks for 15 V, more than 12, so the first stretch must hold 90°: it does. The two stretches are half a period apart, as the symmetry $$\sin(u + 180°) = -\sin u$$ demands: $$233.13° - 53.13° = 180°$$.

**Answer:** (a) From 53.13° to 126.87° and from 233.13° to 306.87°: from 0.335 ms to 0.801 ms and from 1.472 ms to 1.937 ms. (b) 41%. (c) No. (d) About 18%, and it ends at 12 V.

</details>

**8.** A diffraction grating is a sheet of glass with fine parallel lines on it. A laser beam that goes straight through it comes out as several beams. Beam number m leaves at the angle θ from the straight direction, where

$$d\sin\theta = m\,\lambda$$

Here d is the distance from one line to the next, λ is the wavelength of the light, and m is any whole number. In these directions the light waves from neighbouring lines arrive exactly m wavelengths apart, and so they add up. A grating has 600 lines per millimetre, so d = 1666.7 nm. A green laser pointer has λ = 532 nm.

- (a) Find every beam: its number m and its angle.
- (b) How many beams leave the grating?
- (c) The beams fall on a wall 2.0 m behind the grating. How far from the spot of the straight beam are the spots of the beams 1, 2 and 3?
- (d) A red laser with λ = 650 nm takes the place of the green one. How many beams are there now?
- (e) How many lines per millimetre must a grating have so that the green laser gets no side beams at all?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Divide by d: $$\sin\theta = m \cdot \tfrac{532}{1666.7} = 0.3192\,m$$. Each whole number m gives a basic equation, and it has a solution only while its right side lies between −1 and 1.

| m | $$\sin\theta$$ | θ |
| --- | --- | --- |
| 0 | 0 | 0° |
| 1 | 0.3192 | 18.61° |
| 2 | 0.6384 | 39.67° |
| 3 | 0.9576 | 73.26° |
| 4 | 1.2768 | none |

Negative m gives the same angles on the other side: −18.61°, −39.67° and −73.26°. The second angle of Step 2, 180° − θ, points back towards the laser, so it is not a beam behind the grating.

(b) Seven: m from −3 to 3.

{% include figure.html name="teq-grating" caption="A green laser beam behind a grating with 600 lines per millimetre. Every whole number m with a sine between −1 and 1 gives a beam. The fourth would need a sine of 1.28." %}

(c) A spot lies at the distance $$2.0\tan\theta$$ from the middle: $$2.0 \cdot 0.3367 = 0.67$$ m, $$2.0 \cdot 0.8293 = 1.66$$ m and $$2.0 \cdot 3.3247 = 6.65$$ m. The third beam leaves so flat that it hits the wall far to the side.

(d) Now $$\sin\theta = m \cdot \tfrac{650}{1666.7} = 0.39\,m$$. For m = 1 the angle is 22.95°, and for m = 2 the sine is 0.78 and the angle 51.26°. For m = 3 the sine would be 1.17. So five beams: m from −2 to 2.

(e) The first side beam needs $$\tfrac{\lambda}{d} \le 1$$. It is gone when d is smaller than the wavelength, 532 nm. That takes more than $$\tfrac{1{,}000{,}000}{532} = 1880$$ lines per millimetre.

**Check.** The largest m is the largest whole number below $$\tfrac{d}{\lambda}$$. For green that is $$\tfrac{1666.7}{532} = 3.13$$, so 3. For red it is $$\tfrac{1666.7}{650} = 2.56$$, so 2. Red light is bent more than green at the same m, 22.95° against 18.61°. That is why a grating spreads white light into colours.

**Answer:** (a) m = 0, ±1, ±2 and ±3, at 0°, ±18.61°, ±39.67° and ±73.26°. (b) Seven. (c) 0.67 m, 1.66 m and 6.65 m. (d) Five. (e) More than 1880.

</details>

**9.** A laser distance meter does not time a flash of light. It lets the brightness of its beam rise and fall in a steady wave, and it compares the wave that comes back from the wall with the wave that it sends. In the air this wave of brightness is 30 m long. For a wall at the distance d the light travels 2d metres, there and back. So the returning wave is behind the outgoing one by the angle

$$\frac{360° \cdot 2d}{30} = 24° \cdot d$$

with d in metres. The meter can only compare the shapes of the two waves, so it reads this delay as an angle between 0° and 360°. Full turns are lost.

- (a) The meter reads 126°. Find every distance that fits.
- (b) To choose among them, the meter measures again with a slower wave of brightness that is 300 m long. This time it reads 49°, and a reading on the slow wave can be wrong by up to 2° either way. The meter is built for walls up to 100 m away. Which distances in that range fit the second reading?
- (c) How far away is the wall?
- (d) Why does the meter not use the slow wave alone? Take it that a reading on either wave can be wrong by 2°.
- (e) How wrong could the slow reading be before the meter picks a wrong distance?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The true delay is 126° plus an unknown number of full turns:

$$24\,d = 126 + 360\,k \quad\text{so}\quad d = 5.25 + 15\,k$$

A distance is not negative, so k is 0, 1, 2 and so on: 5.25 m, 20.25 m, 35.25 m, 50.25 m, and further in steps of 15 m.

(b) For the slow wave the delay is $$\tfrac{360° \cdot 2d}{300} = 2.4° \cdot d$$. A reading between 47° and 51° means a distance between $$\tfrac{47}{2.4} = 19.58$$ m and $$\tfrac{51}{2.4} = 21.25$$ m. The slow wave loses its full turns too, but one turn of it is 150 m, more than the meter can reach.

(c) Only one candidate of (a) lies in the window of (b): 20.25 m.

{% include figure.html name="teq-range" caption="The fast wave leaves a row of candidates, 15 m apart, each known very finely. The slow wave gives one rough window. Together they leave one distance." %}

(d) An error of 2° on the slow wave is $$\tfrac{2}{2.4} = 0.83$$ m. On the fast wave it is $$\tfrac{2}{24} = 0.083$$ m, ten times finer. The fast wave measures finely and cannot say which turn it is in. The slow wave says which turn, and measures roughly. Each does the half that the other cannot.

(e) The candidates are 15 m apart, so the slow reading must point within 7.5 m of the true distance. On the slow wave 7.5 m is $$7.5 \cdot 2.4 = 18°$$. An error of 2° is far inside that.

**Check.** At 20.25 m the delay on the fast wave is $$24 \cdot 20.25 = 486°$$, which is one full turn and 126°. On the slow wave it is $$2.4 \cdot 20.25 = 48.6°$$, which the meter read as 49°.

**Answer:** (a) $$d = 5.25 + 15\,k$$ metres, for k = 0, 1, 2 and so on. (b) From 19.58 m to 21.25 m. (c) 20.25 m. (d) The slow wave alone is ten times coarser. (e) By up to 18°.

</details>

**10.** A worker drags a crate of 40 kg across a concrete floor by a rope that rises at the angle θ. Pulling a little upwards helps: it takes some weight off the floor, and the friction becomes smaller. The floor carries the weight of the crate, 392.4 N, less the upward part of the pull, and the friction is 0.75 times what the floor carries. The forward part of the pull has to match the friction: $$F\cos\theta = 0.75\,(392.4 - F\sin\theta)$$. Solve this for F, and the pull that keeps the crate moving is

$$F(\theta) = \frac{294.3}{\cos\theta + 0.75\sin\theta} \ \text{ newtons}$$

for θ from 0° to 90°.

- (a) How large is the pull with a level rope? And with a rope that points straight up?
- (b) At which angles is the pull 245.25 N, which is 294.3 divided by 1.2? Put the cosine alone on one side and square.
- (c) For which angles is the pull smaller than 245.25 N?
- (d) Show with a formula of lesson 6.8 that $$\cos\theta + 0.75\sin\theta = 1.25\cos(\theta - 36.87°)$$. Which angle needs the smallest pull, and how large is that pull?
- (e) Solve (b) again, starting from the form in (d).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At 0° the bottom is 1, and the pull is 294.3 N. At 90° the bottom is 0.75, and the pull is $$\tfrac{294.3}{0.75} = 392.4$$ N. That is the full weight: the worker is lifting the crate.

(b) The pull is 245.25 N when the bottom is 1.2. With s for $$\sin\theta$$ and c for $$\cos\theta$$: $$c = 1.2 - 0.75s$$. Squared, with $$c^2 = 1 - s^2$$:

$$\begin{aligned} &1 - s^2 = 1.44 - 1.8s + 0.5625s^2 \\[4pt] &\text{so}\quad 1.5625s^2 - 1.8s + 0.44 = 0 \end{aligned}$$

The formula for a quadratic gives

$$\begin{aligned} &s = \frac{1.8 \pm \sqrt{3.24 - 2.75}}{3.125} = \frac{1.8 \pm 0.7}{3.125} \\[4pt] &\text{so}\quad s = 0.8 \ \text{ or }\ s = 0.352 \end{aligned}$$

Between 0° and 90° these are θ = 53.13° and θ = 20.61°. There was a squaring, so both are tested. At 53.13°: $$0.6 + 0.75 \cdot 0.8 = 1.2$$. At 20.61°: $$0.936 + 0.75 \cdot 0.352 = 0.936 + 0.264 = 1.2$$. Both pass.

(c) The pull is smaller where the bottom is larger than 1.2. Test an angle between the crossings, 36.87°: $$0.8 + 0.75 \cdot 0.6 = 1.25$$. That is larger. At 0° the bottom is 1, which is smaller. So the pull is below 245.25 N for $$20.61° < \theta < 53.13°$$.

(d) The difference formula for the cosine, with $$\cos 36.87° = 0.8$$ and $$\sin 36.87° = 0.6$$:

$$\begin{aligned} &1.25\cos(\theta - 36.87°) \\[4pt] &\quad = 1.25\,(0.8\cos\theta + 0.6\sin\theta) \\[4pt] &\quad = \cos\theta + 0.75\sin\theta \end{aligned}$$

A cosine is largest, 1, when its angle is 0°. So the bottom is largest at θ = 36.87°, where it is 1.25, and the smallest pull is $$\tfrac{294.3}{1.25} = 235.4$$ N. The tangent of 36.87° is 0.75, the friction number itself.

(e) $$1.25\cos(\theta - 36.87°) = 1.2$$ gives $$\cos(\theta - 36.87°) = 0.96$$. The calculator says 16.26°, and by Step 3 the angle $$\theta - 36.87°$$ is 16.26° or −16.26°. So θ is 53.13° or 20.61°. No squaring, and nothing to weed out.

**Check.** The two answers of (b) lie equally far on either side of the best angle: $$53.13° - 36.87° = 16.26°$$ and $$36.87° - 20.61° = 16.26°$$. The squared equation has two more solutions between 0° and 180°, the mirror angles 126.87° and 159.39°. They fail the test: at 126.87° the bottom is $$-0.6 + 0.6 = 0$$. They also lie outside the range of the problem.

**Answer:** (a) 294.3 N and 392.4 N. (b) At 20.61° and at 53.13°. (c) Between those two angles. (d) At 36.87°, with 235.4 N. (e) The same two angles.

</details>

### Stretch

**11.** Find the mistake. Each of these four solutions is wrong. For each one, find a number that shows it, name the wrong move, and give the right answer for x from 0° up to, and not including, 360°.

- (a) "$$\cos 2x = 0.5$$. The calculator gives 2x = 60°, so x = 30°. The second angle is −30°. All solutions: $$x = \pm 30° + 360°\,k$$. In the turn: 30° and 330°."
- (b) "$$2\sin x\cos x = \cos x$$. Divide by $$\cos x$$: $$2\sin x = 1$$. In the turn: 30° and 150°."
- (c) "$$\cos x - \sin x = 1$$. Square: $$1 - \sin 2x = 1$$, so $$\sin 2x = 0$$. In the turn: 0°, 90°, 180° and 270°."
- (d) "$$\cos x > 0.5$$. The crossings are 60° and 300°, so $$60° < x < 300°$$."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Try x = 150°: $$\cos 300° = 0.5$$, so 150° is a solution, and it is not on the list. The periods were added after the division. Right: $$2x = \pm 60° + 360°\,k$$, so $$x = \pm 30° + 180°\,k$$. In the turn: 30°, 150°, 210° and 330°.

(b) Try x = 90°: both sides are 0, so 90° is a solution, and it is not on the list. Dividing by $$\cos x$$ lost the angles at which the cosine is zero. Right: $$\cos x\,(2\sin x - 1) = 0$$. In the turn: 90° and 270° from the first factor, 30° and 150° from the second.

(c) Try x = 90°: $$\cos 90° - \sin 90° = -1$$, which is not 1. The squaring invented solutions, and nothing was tested. Test all four: 0° gives 1, 90° gives −1, 180° gives −1 and 270° gives $$0 + 1 = 1$$. Right: 0° and 270°.

(d) Try x = 180°: its cosine is −1, which is not above 0.5. The crossings are right, and the wrong stretch was taken. No point was tested. Right: the stretch that holds 0°, which is from 0° to 60° together with the stretch from 300° to 360°.

**Check.** Count for (a): while x makes one turn, 2x makes two, so there must be four solutions. For (d): the cosine is above 0.5 for a third of the turn, 120°, and below it for two thirds. The wrong answer was 240° long.

**Answer:** (a) 30°, 150°, 210° and 330°. (b) 30°, 90°, 150° and 270°. (c) 0° and 270°. (d) From 0° to 60° and from 300° to 360°, without 60° and 300° themselves.

</details>

**12.** Equations that no algebra solves. All angles in this problem are in radians.

- (a) How many solutions has $$\sin x = \tfrac{x}{10}$$? Decide with a sketch and a few values, without finding the solutions.
- (b) Find the smallest positive solution to two decimals by halving.
- (c) Kepler's equation, from 1609, ties the place E of a planet on its orbit to the time M that has passed since it was nearest the Sun: $$E - e\sin E = M$$. Both are given as angles, and e says how far the orbit is from a circle. For Mercury e = 0.2056. Find E for M = 1 by starting with E = 1 and repeating $$E \to 1 + 0.2056\sin E$$.
- (d) Why would (c) go wrong with E in degrees?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The line $$y = \tfrac{x}{10}$$ rises slowly and reaches the height 1 at x = 10. Beyond x = 10 it is above every value of the sine, so all positive solutions lie between 0 and 10.

On that stretch the sine has two arches above the axis: from 0 to $$\pi = 3.14$$, and from $$2\pi = 6.28$$ to $$3\pi = 9.42$$. The next would begin at $$4\pi = 12.57$$, too far out. Between the arches the sine is negative and the line is positive, so nothing happens there.

- First arch. Near 0 the sine is close to x itself, far above $$\tfrac{x}{10}$$. At the end of the arch the sine is 0 and the line is at 0.31. So they cross once.
- Second arch. At its start the sine is 0 and the line is at 0.63: the line is above. At the top, x = 7.85, the sine is 1 and the line is at 0.79: the sine is above. At the end the sine is 0 again and the line is at 0.94. So they cross twice.

That makes three positive solutions. Both sides change their sign when x does, so each has a negative partner. And x = 0 is a solution. Seven in all.

{% include figure.html name="teq-count" caption="The sine and the line x/10. The line leaves the range of the sine at x = 10 and at x = −10. Between those it meets the wave seven times." %}

(b) Let $$f(x) = \sin x - \tfrac{x}{10}$$. It is positive early in the first arch and negative at its end.

| x | $$\sin x$$ | $$\tfrac{x}{10}$$ | f(x) |
| --- | --- | --- | --- |
| 2.8 | 0.3350 | 0.2800 | positive |
| 2.9 | 0.2392 | 0.2900 | negative |
| 2.85 | 0.2875 | 0.2850 | positive |
| 2.875 | 0.2634 | 0.2875 | negative |
| 2.86 | 0.2779 | 0.2860 | negative |

The solution lies between 2.85 and 2.86, and much nearer to 2.85, where the two columns almost agree. To two decimals it is 2.85.

(c) Each line feeds the last value of E back in.

| E | $$\sin E$$ | $$1 + 0.2056\sin E$$ |
| --- | --- | --- |
| 1 | 0.8415 | 1.1730 |
| 1.1730 | 0.9219 | 1.1895 |
| 1.1895 | 0.9282 | 1.1908 |
| 1.1908 | 0.9287 | 1.1909 |
| 1.1909 | 0.9287 | 1.1909 |

The value no longer moves: E = 1.1909, which is 68.23°. The planet is ahead of the evenly growing angle M, 57.30°, because it moves fastest when it is near the Sun.

(d) The equation adds a number, $$e\sin E$$, to an angle. That only makes sense when the angle is a plain number too, and that is the radian (lesson 6.1). With E in degrees the correction would have to be turned into degrees first: $$0.2056 \cdot 57.30° = 11.78°$$ in place of 0.2056.

**Check.** (c) Put the answer back: $$1.1909 - 0.2056 \cdot 0.9287 = 1.1909 - 0.1909 = 1.0000$$. (a) The other two positive solutions can be found like (b): the sine is below the line at 7.0 and above it at 7.1, and above at 8.4 and below at 8.5.

**Answer:** (a) Seven. (b) 2.85. (c) E = 1.1909, or 68.23°. (d) A number is added to the angle, so the angle must be a number: radians.

</details>

**13.** Lesson 6.4 met a wave of 7 Hz that left the same samples as a wave of 1 Hz, turned upside down. Now find every wave that does such a thing. A sensor takes 8 samples a second, sample number n at the time $$t = \tfrac{n}{8}$$ seconds. A wave $$\sin(360° \cdot f \cdot t)$$ of the frequency f then leaves the samples

$$\sin(45° \cdot f \cdot n) \qquad\text{for } n = 0, 1, 2, 3, \dots$$

The wave of 1 Hz leaves the samples $$\sin(45°\,n)$$.

- (a) For which frequencies f is sample number 1 the same as for the 1 Hz wave? Use Step 8. There are two families.
- (b) One equal sample is not enough. Test f = 3 and f = 9 at n = 2.
- (c) Show that one of the two families gives the same samples for every n, and that the other does not.
- (d) Find all frequencies whose samples are those of the 1 Hz wave turned upside down, $$-\sin(45°\,n)$$, for every n.
- (e) Which frequencies below 4 Hz leave exactly the samples of the 1 Hz wave? What does that say about a row of samples?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sin(45°\,f) = \sin 45°$$. By Step 8, either $$45f = 45 + 360\,k$$, which gives $$f = 1 + 8\,k$$, or $$45f = 180 - 45 + 360\,k$$, which gives $$f = 3 + 8\,k$$. So f is 1, 9, 17 and so on, or 3, 11, 19 and so on.

(b) At n = 2 the 1 Hz wave has the sample $$\sin 90° = 1$$. For f = 3 the sample is $$\sin 270° = -1$$: not equal. For f = 9 it is $$\sin 810° = \sin 90° = 1$$: equal.

(c) Take $$f = 1 + 8k$$. Then

$$\begin{aligned} &\sin\bigl(45°\,n\,(1 + 8k)\bigr) \\[4pt] &\quad = \sin(45°\,n + 360°\,nk) = \sin(45°\,n) \end{aligned}$$

because nk is a whole number, and whole turns change nothing. So this family agrees at every sample. For $$f = 3 + 8k$$ the same step leaves $$\sin(135°\,n)$$, and at n = 2 that is −1 where the 1 Hz wave has 1. The mirror family agrees at n = 1 and fails at n = 2.

(d) The samples are to be $$-\sin(45°\,n) = \sin(-45°\,n)$$. As in (c), the family that works for every n is the one in which the angles differ by whole turns: $$45f = -45 + 360\,k$$, so $$f = -1 + 8\,k$$. That is 7 Hz, 15 Hz, 23 Hz and so on. The mirror family, $$45f = 180 + 45 + 360\,k$$, gives $$f = 5 + 8\,k$$. It agrees at n = 1 and fails at n = 2, where $$\sin 450° = 1$$ and −1 is needed. The 7 Hz wave of lesson 6.4 is the first of the true ones.

(e) Among the frequencies $$1 + 8k$$ only f = 1 is below 4. So if the wave is known to be slower than 4 Hz, half the sampling rate, the samples fit one frequency only. That is Shannon's theorem of lesson 6.4 in a small case. Without that knowledge the samples fit endlessly many waves, 9 Hz and 17 Hz among them. A recorder therefore removes everything above half its sampling rate before it takes the samples.

**Check.** For f = 7 and n = 3: $$\sin(45° \cdot 21) = \sin 945° = \sin 225° = -0.7071$$, and $$-\sin 135° = -0.7071$$. For f = 9 and n = 3: $$\sin 1215° = \sin 135° = 0.7071$$.

**Answer:** (a) $$f = 1 + 8k$$ or $$f = 3 + 8k$$. (b) f = 3 fails, f = 9 passes. (c) $$f = 1 + 8k$$ works for every n. (d) $$f = 7 + 8k$$: 7 Hz, 15 Hz, 23 Hz and so on. (e) Only 1 Hz.

</details>

## In a paper

M. Boyer, G. Brassard, P. Høyer and A. Tapp, "Tight bounds on quantum searching", 1996, printed in Fortschritte der Physik in 1998.

Think of a table with N entries in no order, of which one is the entry you want. An ordinary program has to look at the entries one after another, and on average it looks at half of them. In 1996 Lov Grover described a method for a quantum computer that needs only about $$\sqrt N$$ steps. The paper of Boyer and his colleagues, from the same year, asks exactly how many, and its answer is a trigonometric equation of the kind in this lesson.

You need no quantum physics to follow its sums. You need this much. The machine holds one number for every entry of the table, called an amplitude. When the machine is read, it names one entry, and the chance that it names a given entry is the square of that entry's amplitude. The paper writes k for the amplitude of the wanted entry and ℓ for the amplitude of each of the others. At the start all are equal, $$k_0 = \ell_0 = \tfrac{1}{\sqrt N}$$. One step of the method, which the paper calls an iteration, changes them by its rule (1):

$$\begin{aligned} k_{j+1} &= \frac{N - 2}{N}\,k_j + \frac{2\,(N - 1)}{N}\,\ell_j \\[4pt] \ell_{j+1} &= \frac{N - 2}{N}\,\ell_j - \frac{2}{N}\,k_j \end{aligned}$$

The rule has the look of the turning rule of lesson 6.8: each new number is a mix of the two old ones. The paper then solves it:

> Let angle θ be defined so that sin²θ = 1/N. It is straightforward to verify by mathematical induction that

$$\begin{aligned} k_j &= \sin\bigl((2j + 1)\,\theta\bigr) \\[4pt] \ell_j &= \frac{1}{\sqrt{N - 1}}\cos\bigl((2j + 1)\,\theta\bigr) \end{aligned}$$

That is the paper's equation (2). So after j steps the chance of success is $$\sin^2\bigl((2j + 1)\theta\bigr)$$. Each step adds 2θ to an angle, and the chance is the square of its sine.

**Work it for a small table.** Take N = 16. Then $$\sin\theta = \tfrac14$$ and θ = 14.4775°.

| Steps j | Angle $$(2j + 1)\,\theta$$ | Chance of success |
| --- | --- | --- |
| 0 | 14.48° | 0.0625 |
| 1 | 43.43° | 0.473 |
| 2 | 72.39° | 0.908 |
| 3 | 101.34° | 0.961 |
| 4 | 130.30° | 0.582 |
| 5 | 159.25° | 0.125 |
| 6 | 188.21° | 0.020 |

Check the second row with rule (1) itself. $$k_0 = \ell_0 = 0.25$$, so

$$\begin{aligned} k_1 &= \tfrac{14}{16} \cdot 0.25 + \tfrac{30}{16} \cdot 0.25 = 0.6875 \\[4pt] \ell_1 &= \tfrac{14}{16} \cdot 0.25 - \tfrac{2}{16} \cdot 0.25 = 0.1875 \end{aligned}$$

and $$0.6875^2 = 0.473$$. The formula and the rule agree.

Now read the table. The chance climbs to 96% after three steps. Then it falls. After six steps it is 2%, worse than a blind guess, which has the chance $$\tfrac{1}{16}$$. The paper says so in its second section:

> This is correct, but one must be careful in using his algorithm because the probability of success does not increase monotonically with the number of iterations.

{% include figure.html name="teq-grover" caption="The chance of finding the wanted entry among 16, against the number of steps. The dots are the whole numbers of steps. The curve is sin² of an angle that grows by 2θ = 28.96° per step." %}

**The equation.** When is success certain? The paper answers in radians:

> It follows from equation (2) that kₘ = 1 when (2m + 1)θ = π/2, which happens when m = (π − 2θ)/4θ.

That is one solution of $$\sin^2\bigl((2m + 1)\theta\bigr) = 1$$. By Step 2 of this lesson the sine is 1 or −1 when the angle is $$90° + 180°\,n$$, so all solutions are

$$m = \frac{90° + 180°\,n}{2\theta} - \frac12$$

For N = 16 that is $$m = 2.61 + 6.22\,n$$: the chance peaks near 2.6 steps, again near 8.8 steps, and again near 15.0. A number of steps has to be whole, and the paper takes the whole part of $$\tfrac{\pi}{4\theta}$$, which in degrees is $$\tfrac{45°}{14.4775°} = 3.11$$. So three steps, as the table found. Every later peak costs much more work and gains almost nothing: nine steps give 99% in place of 96%, for three times the work. Here the first solution is the one that the question wants, and the task is to stop at it.

**The paper's large example.** For a table of $$N = 2^{20}$$ entries, about a million, $$\sin\theta = \tfrac{1}{1024}$$ and θ = 0.055953°. Then $$\tfrac{45}{0.055953} = 804.2$$, and the paper reports:

> In this case, we achieve almost certainty of success after 804 iterations.

After 804 steps the angle is $$1609 \cdot 0.055953° = 90.03°$$. Suppose the machine runs twice as long, 1608 steps. Then the angle is $$3217 \cdot 0.055953° = 180.00°$$, and the chance of success is close to zero. Twice the work, and nothing is found.

The paper draws one more consequence. If four entries of the table are wanted in place of one, the angle is given by $$\sin^2\theta = \tfrac{4}{N}$$, so $$\sin\theta = \tfrac{1}{512}$$ and θ = 0.111906°, twice as large. After the same 804 steps the angle is $$1609 \cdot 0.111906° = 180.057°$$, and the chance of success is $$\sin^2 0.057° = 0.00000099$$, less than one in a million. A user who does not know how many entries are wanted cannot know when to stop. The second half of the paper builds a method for that case. Its Lemma 2 gives the average chance when the number of steps is picked at random below m:

$$P_m = \frac12 - \frac{\sin(4m\theta)}{4m\,\sin(2\theta)}$$

The proof lowers the power of $$\sin^2$$ with the formula of lesson 6.8. Then it adds up the cosines with a closed formula, its Lemma 1, which is a relative of the sum of sines in problem 13 of that lesson. Try it on the table: for N = 16 and m = 4 the average of the first four chances is $$\tfrac{0.0625 + 0.473 + 0.908 + 0.961}{4} = 0.601$$, and the formula gives $$\tfrac12 + \tfrac{0.7841}{16 \cdot 0.4841} = 0.601$$.

## In code

Optional. Nothing later depends on it.

```python
"""Every time a tide passes a level: the notice board of a tidal road."""
import math

MEAN, SWING = 3.0, 2.0      # metres
PERIOD, HIGH = 12.5, 1.5    # hours: one tide, and the time of high water
ROAD = 2.4                  # metres


def crossings(level, start, end):
    """Return (time, rising) for every time the water passes the level."""
    c = (level - MEAN) / SWING
    if abs(c) > 1:
        return []                        # the water never gets there
    first = math.degrees(math.acos(c))   # the calculator's angle
    found = []
    for angle, rising in ((first, False), (-first, True)):
        k = math.floor((start - HIGH) / PERIOD) - 1
        while True:
            t = HIGH + (angle + 360 * k) * PERIOD / 360
            if t >= end:
                break
            if t >= start:
                found.append((t, rising))
            k += 1
    return sorted(found)


def clock(t):
    """Hours after midnight of day 1, as a day and a clock time."""
    minutes = round(t * 60)
    day, rest = divmod(minutes, 24 * 60)
    return f"day {day + 1}  {rest // 60:02d}:{rest % 60:02d}"


if __name__ == "__main__":
    for t, rising in crossings(ROAD, 0, 48):
        print(clock(t), "closes" if rising else "opens")
    print(len(crossings(5.2, 0, 48)), "crossings of 5.2 m")
```

```text
day 1  05:14 opens
day 1  10:16 closes
day 1  17:44 opens
day 1  22:46 closes
day 2  06:14 opens
day 2  11:16 closes
day 2  18:44 opens
day 2  23:46 closes
0 crossings of 5.2 m
```

The function does by rule what Steps 3 to 5 did by hand. It takes the calculator's angle and its mirror image, adds whole periods to each, and keeps the times in the window. The times of day 2 are one hour later than those of day 1, because two tides take 25 hours.

**Your turn.** Check the paper's formula against its own rule. Write a function that starts with $$k = \ell = \tfrac{1}{\sqrt N}$$, applies rule (1) again and again, and collects the chance $$k^2$$ after each step. Print the chances for N = 16 and 0 to 6 steps beside $$\sin^2\bigl((2j + 1)\theta\bigr)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def chances(n, steps):
    """The chance of success after 0, 1, ... steps, by the paper's rule (1)."""
    k = ell = 1 / math.sqrt(n)
    result = []
    for _ in range(steps + 1):
        result.append(k * k)
        k, ell = (((n - 2) * k + 2 * (n - 1) * ell) / n,
                  ((n - 2) * ell - 2 * k) / n)
    return result


theta = math.asin(1 / math.sqrt(16))
for j, chance in enumerate(chances(16, 6)):
    formula = math.sin((2 * j + 1) * theta) ** 2
    print(j, f"{chance:.4f} {formula:.4f}")
```

```text
0 0.0625 0.0625
1 0.4727 0.4727
2 0.9084 0.9084
3 0.9613 0.9613
4 0.5817 0.5817
5 0.1255 0.1255
6 0.0204 0.0204
```

The two columns agree in every row. The first comes from additions and multiplications alone, and the second from one sine.

</details>
