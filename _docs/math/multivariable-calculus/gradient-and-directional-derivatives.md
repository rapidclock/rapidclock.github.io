---
title: "The Gradient and Directional Derivatives"
description: "Two friends on skis measure a slope towards the east and towards the north. Both numbers look harmless, and the slope they stand on is not. You learn to get the slope in every direction from two numbers, to find the steepest one and its strength, and to see why it always crosses the contour lines at a right angle. With that you follow a bacterium to the sugar, find out by how much a plumb line misses the centre of the Earth, and learn when the steepest way depends on nothing but the choice of units. In the paper somebody asks a neural network whether it cares about stripes."
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/multivariable-calculus/partial-derivatives/
  - /math/linear-algebra/dot-product-length-and-projection/
next:
  - /math/multivariable-calculus/chain-rule-in-several-variables/
---

## The problem

Two friends climb a mountain on skis, in fog. They know a rule: most slabs of snow break loose where the ground is steeper than 30 degrees. So they want to know how steep it is where they stand.

One of them goes 10 metres to the east, measured level, and finds that the ground has risen by 3.6 metres. The slope is 0.36, and that is an angle of 20 degrees. The other goes 10 metres to the north. There the ground has risen by 4.8 metres. That is 0.48, or 26 degrees.

"Both under 30," they say. "We are fine."

Their skis have a second rule. The skins under them, which stop them from sliding back, hold up to a slope of about 0.30. More than that, and they slip.

**Are the two friends fine? How steep is the ground, in truth? In which directions can they go on without slipping? And which way would the snow slide?**

(In real life an angle is only the first of many questions about snow. Here it is the one that calculus answers.)

## Building the idea

### Step 1: Try one more direction

Near the place where they stand, the ground is nearly a flat tilted board. That is the tangent plane of the last lesson. Every metre to the east brings 0.36 metres of height, every metre to the north brings 0.48, and the two effects add.

So go 3 metres to the east and 4 metres to the north. The rise is

$$3 \cdot 0.36 + 4 \cdot 0.48 = 1.08 + 1.92 = 3.00$$

metres. And how far have they walked, measured level? By Pythagoras 5 metres, not 7. The slope in this direction is 3.00 : 5 = 0.60. That is an angle of 31 degrees.

*The two friends are not fine.* Both have measured correctly, and both have looked the wrong way. The steepest direction lay between them.

### Step 2: The slope in any direction

To say a direction, give an arrow of length 1, a unit vector $$\mathbf u = (u_1, u_2)$$. For the direction above it is (3, 4) divided by 5, so (0.6, 0.8). One metre along it is 0.6 metres to the east and 0.8 metres to the north. The rise on this one metre is the slope in the direction $$\mathbf u$$:

$$D_{\mathbf u}f = f_x\,u_1 + f_y\,u_2$$

It is called the **directional derivative** of f in the direction $$\mathbf u$$. The two partial derivatives are special cases: for $$\mathbf u = (1, 0)$$ you get $$f_x$$, for (0, 1) you get $$f_y$$.

For the slope with 0.36 and 0.48, here are all eight directions of the compass. North-east, for example, is (0.707, 0.707), and 0.36 · 0.707 + 0.48 · 0.707 = 0.594.

| | slope | | slope |
| --- | --- | --- | --- |
| north | 0.480 | south | −0.480 |
| north-east | 0.594 | south-west | −0.594 |
| east | 0.360 | west | −0.360 |
| south-east | −0.085 | north-west | 0.085 |

Two numbers were measured, and you know the slope in every direction. Look at the pairs: *in the opposite direction the slope is the same with a minus sign.* And look at the directions south-east and north-west: there it is almost level.

### Step 3: It is a dot product

You know this kind of sum from lesson 12.2. It is the dot product of the arrow $$\mathbf u$$ with an arrow made of the two partial derivatives. This second arrow gets a name of its own. It is the **gradient** of f:

$$\nabla f = \begin{pmatrix} f_x \\ f_y \end{pmatrix}, \qquad D_{\mathbf u}f = \nabla f \cdot \mathbf u$$

The sign ∇ is read "nabla" or "del". Some papers write grad f. For the ski slope, ∇f = (0.36, 0.48).

Now use the other face of the dot product, the one with the angle φ between the two arrows. The arrow $$\mathbf u$$ has the length 1, so

$$D_{\mathbf u}f = \lvert\nabla f\rvert\,\cos\varphi$$

Everything about slopes is in this line.

- **Steepest up:** the cosine is largest for φ = 0. So *the gradient points in the direction of the steepest rise, and its length is the slope in that direction.*
- **Level:** the cosine is 0 for φ = 90°. At a right angle to the gradient you neither rise nor fall.
- **Steepest down:** for φ = 180° the slope is $$-\lvert\nabla f\rvert$$. Snow and water go along −∇f.

{% include figure.html name="mg-rose" caption="The slope in every direction, drawn from the point where the friends stand. The length of a ray to the upper ring is how much it rises in this direction, the length to the dashed ring how much it falls. At a right angle to the gradient both are 0." %}

### Step 4: Answer the friends

The length of the gradient is

$$\lvert\nabla f\rvert = \sqrt{0.36^2 + 0.48^2} = 0.60$$

so the ground has a slope of 0.60, or 31 degrees. No direction is steeper. The steepest way up goes to (0.36, 0.48), that is 3 parts east and 4 parts north. The snow would slide the other way, to the south-west by south.

And the skins? They need a slope of at most 0.30:

$$\begin{aligned} 0.60 \cdot \cos\varphi &= 0.30 \\[2pt] \cos\varphi &= 0.5 \\[2pt] \varphi &= 60° \end{aligned}$$

So the friends must stay at least 60 degrees away from the steepest direction. They have two ways to climb at the limit, one on each side. That is why a track up a steep slope is a zigzag. *Half the slope means twice the way*, and it does not depend on how steep the mountain is.

{% include figure.html name="mg-ski" caption="The slope from above, with a contour line for every metre of height. The gradient crosses the lines at a right angle. The two tracks at 60 degrees to it need twice as long from line to line." %}

### Step 5: Gradient and contour lines

A contour line is a way on which the height stays the same. So along it the slope is 0, and by the second fact above it stands at a right angle to the gradient:

**The gradient crosses the contour lines at a right angle, towards the greater values.**

In lesson 9.8 you used this for a shore and for the rain, and it was owed to you.

The length can be seen, too. If the next line is a short way off, in the direction of the gradient, then the slope is large:

$$\lvert\nabla f\rvert \approx \frac{\text{step from line to line}}{\text{distance between the lines}}$$

{% include figure.html name="mg-lines" caption="A map of two hills with some gradients. Each arrow stands at a right angle to its line. Where the lines are close together, the arrow is long. On the pass and on the tops there is no arrow." %}

*The gradient is an arrow in the map.* It has two components, one for east and one for north, and none for up. It does not climb into the air. It tells you which way to turn before you start climbing.

It also says nothing about far away. Follow the arrows in the figure with a ruler: most of them do not point at a summit. The gradient knows the ground under your feet and nothing else.

Now move a point through the landscapes, turn the direction, and compare the slope with the length of the gradient. In the pass, find the place with no gradient at all.

{% include viz.html type="function-plot" family="fallline" %}

### Step 6: Three letters, and a million

Nothing in Step 3 needed the number of letters to be two. For f(x, y, z) the gradient has three components, for a neural network with a million weights it has a million, and the slope in the direction $$\mathbf u$$ is still $$\nabla f \cdot \mathbf u$$.

With three letters the place of the contour lines is taken by level surfaces. *The gradient stands at a right angle to the level surface.* So you can find the normal vector of a curved surface without any effort: write the surface as F(x, y, z) = c, and take ∇F. For the ball x² + y² + z² = 25, ∇F = (2x, 2y, 2z). It points straight away from the centre, as it should. (Look whether ∇F is the zero arrow somewhere. For the double cone x² + y² − z² = 0 it is zero at the tip, and there is no normal vector there.)

For a surface given as z = f(x, y), write F = z − f(x, y) = 0. Then

$$\nabla F = (-f_x,\ -f_y,\ 1)$$

is the arrow that stands upright on the ground. For the friends it is (−0.36, −0.48, 1). It leans away from the mountain.

In physics, many things flow against a gradient. Heat goes from warm to cold, by the steepest way: its flow is −k∇T, where k says how well the material conducts. Air is pushed against the gradient of the pressure. Water goes against the gradient of the height.

### Step 7: Per metre or per second

There is a second way to use the dot product. Somebody moves with the velocity $$\mathbf v$$, in metres per second. In a second the height changes by

$$\nabla f \cdot \mathbf v$$

This is a change *per second*. A directional derivative is a change *per metre*. The formula looks the same, and the difference is the length of the arrow. With an arrow of length 1 you ask about the ground. With the velocity you ask about the trip.

So before you multiply, ask which question it is. If it is about the ground, the arrow must first be divided by its length. With (3, 4) instead of (0.6, 0.8), the friends would have found a slope of 3.00, a wall of 72 degrees.

## Where the formula comes from

**Any direction.** Go from the point (a, b) a short way h in the direction $$\mathbf u$$. Then x changes by hu₁ and y by hu₂. In the last lesson you proved that for a differentiable function

$$\begin{aligned} &f(a + hu_1, b + hu_2) - f(a, b) \\[2pt] &\quad= f_x\,hu_1 + f_y\,hu_2 + \varepsilon\,hu_1 + \delta\,hu_2 \end{aligned}$$

where ε and δ go to 0 with h. Divide by h and let h go to 0. What remains on the right is $$f_xu_1 + f_yu_2$$. On the left stands the slope of the slice in this direction. That is all.

*The word differentiable is needed.* There are functions with a slope in every direction for which the formula is wrong (Problem 12).

**The steepest one.** By the inequality of Cauchy and Schwarz from lesson 12.2, $$\nabla f \cdot \mathbf u$$ is at most $$\lvert\nabla f\rvert$$ times 1, and equality holds only if $$\mathbf u$$ points along ∇f. If ∇f is the zero arrow, all slopes are 0, and no direction is the steepest.

**The right angle.** Let a point travel along a contour line, and let $$\mathbf r(t)$$ be its place at the time t. The height f stays at c. In a short time h it moves by nearly $$h\,\mathbf r'(t)$$, so the change of the height is nearly $$h\,\nabla f \cdot \mathbf r'(t)$$, with an error that is small even compared with h. But the change is 0. So

$$\nabla f \cdot \mathbf r'(t) = 0$$

The velocity along the line and the gradient stand at a right angle. The same argument holds on a level surface, for every curve in it. That is why ∇f is at a right angle to the whole surface.

**The length.** Go from a contour line in the direction of ∇f to the next one, over the distance d. If the ground is nearly a flat board, the height changes by $$\lvert\nabla f\rvert\,d$$, and this is the step between the lines.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Think of a tilted board. One metre east brings $$f_x$$, one metre north brings $$f_y$$, and a slanted metre brings a bit of both, $$f_xu_1 + f_yu_2$$. That is a dot product, and a dot product is length times cosine. From the cosine you read off everything: greatest along the gradient, zero across it, negative behind it. Level means contour line, so the gradient crosses the contour lines at a right angle.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A nose that has no left and right

Some bacteria swim to where the sugar is. They are two thousandths of a millimetre long, far too short to notice that it is sweeter on the left side than on the right. How do they find the way?

A crumb of sugar lies at the origin. All distances are in micrometres, thousandths of a millimetre. The concentration around it falls with the distance r:

$$c(x, y) = \frac{600}{r}, \qquad r = \sqrt{x^2 + y^2}$$

A bacterium is at (30, 40). It swims at 20 micrometres per second.

**Asked.** In which direction does it get sweeter fastest, and how fast? What does the bacterium taste when it swims to the west, and when it swims to the north-west? How can it find the sugar with this?

**Plan.** Find the gradient with the chain rule. The bacterium has a velocity, so the change per second is $$\nabla c \cdot \mathbf v$$ (Step 7).

**Work.** Start with the distance itself. By Problem 1 of the last lesson

$$\nabla r = \left(\frac xr,\ \frac yr\right)$$

This is worth remembering: *the gradient of a distance is an arrow of length 1 that points straight away.* Of course it is. One metre further away makes the distance one metre longer, and no direction does more.

Now 600/r has the derivative −600/r² by r, so

$$\nabla c = -\frac{600}{r^2}\left(\frac xr,\ \frac yr\right)$$

Here r = 50, and 600/2500 = 0.24. The arrow is −0.24 · (0.6, 0.8) = (−0.144, −0.192). It points at the crumb, and it gets sweeter by 0.24 for each micrometre.

To the west the velocity is (−20, 0):

$$\nabla c \cdot \mathbf v = 0.144 \cdot 20 = 2.88 \text{ per second}$$

To the north-west it is (−14.14, 14.14):

$$2.036 - 2.715 = -0.68 \text{ per second}$$

So to the west it gets sweeter, and to the north-west a little less sweet.

*The bacterium does not know the gradient. It knows one number*, the change along its own way, by comparing what it tastes now with what it tasted a few seconds ago. That is enough. If the number is positive, it keeps swimming for longer. If it is negative, it soon stops, tumbles about, and sets off in a new direction that is left to chance. Exactly half of all directions are good ones, those within 90 degrees of the gradient. Since the good stretches last longer than the bad ones, the bacterium gets to the sugar in the end, on a drunken path. Under the microscope this has been watched since 1972.

**Close.** Test the 2.88. After one second to the west it is at (10, 40), where r = 41.2 and c = 14.55. Before, c was 12. The change is 2.55, a bit less than 2.88, because 20 is not a small step when the crumb is 50 away. The sign and the size are right.

### Example 2: Your move. The plumb line that misses the centre

"A plumb line points to the centre of the Earth." On a ball it would. But the Earth is a little flat. Cut it through the poles, and you see an ellipse:

$$F(x, z) = \frac{x^2}{a^2} + \frac{z^2}{b^2} = 1$$

with a = 6,378 kilometres to the equator and b = 6,357 kilometres to the pole. A plumb line hangs at a right angle to the surface of calm water. Do each part before you open it.

- (a) Find ∇F. What does it have to do with the plumb line?
- (b) Take the place that lies exactly at 45 degrees as seen from the centre, so x = z. Which angle does the plumb line make with the plane of the equator?
- (c) Think of the plumb line as extended down into the Earth. By how many kilometres does it miss the centre?
- (d) At which places does it hit the centre?

<details class="check" markdown="1">
<summary>Part (a): the gradient</summary>

$$\nabla F = \left(\frac{2x}{a^2},\ \frac{2z}{b^2}\right)$$

The surface is a level line of F. So ∇F stands at a right angle to it, and that is the direction of the plumb line (upwards). The arrow from the centre to the place is (x, z). For a place where x and z are both different from 0, the two have the same direction only if a² and b² do the same to both components, that is, only if a = b.

</details>

<details class="check" markdown="1">
<summary>Part (b): the angle</summary>

The slope of ∇F is

$$\frac{2z/b^2}{2x/a^2} = \frac{a^2}{b^2}\cdot\frac zx = \left(\frac{6378}{6357}\right)^2 = 1.00662$$

and its arctangent is 45.19 degrees. The plumb line is steeper than the line to the centre by 0.19 degrees.

This angle, and not the angle at the centre, is the latitude that is printed on a map.

</details>

<details class="check" markdown="1">
<summary>Part (c): the miss</summary>

The place is about 6,367 kilometres from the centre. The two lines part from each other at the angle 0.19° = 0.0033 in radians. So the plumb line passes the centre at the distance

$$6367 \cdot \sin 0.19° \approx 6367 \cdot 0.0033 = 21$$

kilometres.

{% include figure.html name="mg-plumb" caption="A quarter of an Earth that is far too flat. The gradient stands on the surface at a right angle. Extended downwards it misses the centre." %}

</details>

<details class="check" markdown="1">
<summary>Part (d): where it hits</summary>

At the poles, where x = 0, and on the equator, where z = 0. Then one component is zero in both arrows, and they have the same direction. Everywhere else it misses.

**Check.** For a = b the factor a²/b² is 1, and it hits everywhere. That is the ball.

</details>

### Example 3: Off the usual path. The best next loaf

A bakery bakes a loaf at 200 degrees for 30 minutes. Testers give it points. By small trials the bakers have found that one more degree brings 0.4 points and one more minute 0.3 points. Now they want to improve the bread as fast as possible, and somebody remembers a word from school: *go in the direction of the gradient*.

**Asked.** In which proportion should they change the temperature and the time?

**The wrong turn.** The first baker writes ∇Q = (0.4, 0.3). "For every 4 degrees, 3 minutes." The second baker has an oven with a clock that counts seconds. One second brings 0.3 : 60 = 0.005 points. So ∇Q = (0.4, 0.005). "For every 4 degrees, 0.05 *seconds*. So leave the time alone." The third thinks in hours. An hour brings 18 points, ∇Q = (0.4, 18), and so for every 4 degrees it should be 180 *hours*.

All three have the same oven and the same bread.

**What went wrong.** The steepest direction is the one with the greatest rise *for a step of length 1*. On a mountain, a step of 1 metre is as long to the east as to the north. But how long is a step of 3 degrees and 4 minutes? √(3² + 4²) = 5 of what? When the axes carry different units, there is no length, no right angle, and so no steepest direction. Each of the three has drawn the same map, but on a sheet of rubber that is stretched in another way. The contour lines are stretched along with the sheet. The right angle is not.

{% include figure.html name="mg-bread" caption="The points for the bread, twice. On the right the time axis is stretched to three times its length. In each picture the solid arrow stands at a right angle to the contour line. The dashed arrow on the right is the arrow of the left picture, carried over. They lead to different loaves." %}

**How to notice.** Look at the units of the components. If they differ (points per degree, points per minute), the *signs* of the components have a meaning, each *component* has a meaning, and the direction has none. Or change a unit and see whether the advice changes.

**The right way.** First say which changes count as equally large. The bakers agree that 10 degrees and 5 minutes are both "one notch". Measure in notches: 4 points per notch of temperature, 1.5 points per notch of time. The steepest direction is (4, 1.5), so for every 10 degrees go up by 0.375 notches of time, that is 1.9 minutes. It is an answer to an honest question: *what helps most, if one notch here costs as much as one notch there?*

Three things do not depend on the sheet: the contour lines, the sign of each rate, and the points that a certain loaf gets.

**Close.** Let the points be Q = 90 − 0.01(T − 220)² − 0.01(t − 45)². Then at (200, 30) the rates are 0.02 · 20 = 0.4 and 0.02 · 15 = 0.3, as measured, and the best loaf is at 220 degrees and 45 minutes. The first baker's arrow (4, 3) points straight at it. Was this baker right after all? It was luck. In degrees and minutes the contour lines of this Q are circles, and in a circle the right angle leads to the centre. *The best units are those that make the rings round.* This thought comes back in lesson 13.9, where it decides how fast a machine learns.

## What people get wrong

- **Forgetting to make the arrow short.** The direction is given as (3, 4), and someone multiplies with (3, 4). *How to notice:* no slope can be larger than $$\lvert\nabla f\rvert$$. If yours is, the arrow was not of length 1. But a smaller number proves nothing: on the ski slope (1, −1) gives −0.12 in place of −0.085. The sure test is the arrow itself. The squares of its components must add up to 1.
- **"The gradient points up the mountain, into the air."** It lies in the plane of the inputs and has as many components as there are letters. *How to notice:* count the components. A function of two letters has a gradient with two.
- **"The gradient points at the summit."** It points where it is steepest *here*. *How to notice:* follow it with a ruler on a map with long ovals. It misses the middle.
- **"The steepest direction is the axis with the larger partial derivative."** In the problem of this page neither axis was steep, and the ground was. *How to notice:* calculate $$\sqrt{f_x^2 + f_y^2}$$ before you call a place harmless.
- **Adding slopes without the length.** Going north-east one adds 0.36 + 0.48 = 0.84. *How to notice:* the way to the north-east is √2 metres long for one metre east and one metre north. Divide.
- **Trusting a steepest direction between unlike things.** Degrees and minutes, euros and hours. *How to notice:* change one unit. If the direction turns, it was a property of the units.
- **"The gradient is 0, so this is the top."** ∇f = 0 says only that all slopes are 0 *at this place*. It can be a top, a hollow, a pass or a flat piece. *How to notice:* go a small step in several directions, and look at the second-order terms (lesson 13.7).

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the gradient, and its value at the given point.

- (a) f = x²y at (1, 3)
- (b) f = ln(x² + y²) at (3, 4)
- (c) $$f = e^{x - 2y}$$ at (2, 1)
- (d) f = xyz at (1, 2, 3)
- (e) f = 3x − 5y + 7 anywhere

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (2xy, x²), at (1, 3): (6, 1).

(b) (2x, 2y)/(x² + y²), at (3, 4): (6, 8)/25 = (0.24, 0.32).

(c) $$e^{x - 2y}$$ · (1, −2), at (2, 1): (1, −2), because $$e^0 = 1$$.

(d) (yz, xz, xy), at (1, 2, 3): (6, 3, 2).

(e) (3, −5), the same everywhere. A flat board has one slope.

**Check.** (b): ln r² = 2 ln r has the slope 2/r away from the origin. At r = 5 that is 0.4, and √(0.24² + 0.32²) = 0.4.

**Answer:** (a) (6, 1). (b) (0.24, 0.32). (c) (1, −2). (d) (6, 3, 2). (e) (3, −5).

</details>

**2.** Let f = x² + 3xy, and stand at (1, 2).

- (a) What is the slope in the direction (3, 4)?
- (b) What is it in the direction (1, −1)?
- (c) How large is the greatest slope, and in which direction?
- (d) In which directions is it level?

<details class="check" markdown="1">
<summary>Solution</summary>

∇f = (2x + 3y, 3x), and at (1, 2) this is (8, 3).

(a) The unit vector is (0.6, 0.8). The slope is 8 · 0.6 + 3 · 0.8 = 7.2.

(b) The unit vector is (1, −1)/√2. The slope is (8 − 3)/√2 = 3.54.

(c) √(64 + 9) = 8.54, in the direction (8, 3).

(d) At a right angle to (8, 3): (3, −8) and (−3, 8).

**Check.** Take a small step of 0.01 along (0.6, 0.8): f(1.006, 2.008) = 7.0722, and f(1, 2) = 7. The rise of 0.0722 on 0.01 is a slope of 7.22.

**Answer:** (a) 7.2. (b) 3.54. (c) 8.54 in the direction (8, 3). (d) (3, −8) and (−3, 8).

</details>

**3.** The map shows a hill with a line for every 10 metres of height. The squares of the grid are 50 metres wide. At P, Q and R, say in which direction the gradient points, and estimate its length. A spring comes out of the ground at Q. Where does the water go first?

{% include figure.html name="mg-read" caption="A hill with a steep side and a gentle side. The lines are 10 metres of height apart, and a square is 50 metres wide." %}

<details class="check" markdown="1">
<summary>Solution</summary>

*P:* the higher lines are to the right, so the gradient points to the east. The lines are 20 metres apart here: 10 : 20 = 0.5.

*Q:* the higher lines are to the left, so it points to the west. The lines are 50 metres apart: 10 : 50 = 0.2.

*R:* the line runs level from left to right in the map, and the higher ground is below it. So the gradient points to the south. Straight down, the next line is about 40 metres away: 10 : 40 = 0.25. (The exact value is 0.29. The line bends away, and the ground gets flatter on the way.)

The water at Q goes against the gradient, to the east.

**Check.** The arrows at P and Q point at each other, and the one at R points to the hill as well. The top is between them.

**Answer:** P: east, 0.5. Q: west, 0.2. R: south, about 0.25 to 0.3. The water runs to the east.

</details>

**4.** True or false? Give a reason or an example.

- (a) If the slope to the east is 3 and to the north 4, then in some direction the slope is 6.
- (b) If the slope to the east is 3 and to the north 4, then in some direction the slope is 0.
- (c) The gradient of f + g is the sum of the gradients.
- (d) If ∇f is the zero arrow at a point, f has a highest or lowest value there.
- (e) Two contour lines of different heights can touch at a point.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. The greatest slope is √(9 + 16) = 5.

(b) True: in the direction (4, −3), or (−4, 3).

(c) True. Each partial derivative of a sum is the sum of the partial derivatives.

(d) False. xy has the gradient (y, x), which is zero at the origin, and there is a pass.

(e) False. At the point of contact f would have two values.

**Check.** (b): 3 · 4 + 4 · (−3) = 0.

**Answer:** (a) False. (b) True. (c) True. (d) False. (e) False.

</details>

**5.** A robot on a slope can measure the slope only in the direction in which it stands. Facing east, it reads 2.0 per cent. It turns by 45 degrees, faces north-east, and reads 3.0 per cent. What are the steepest slope and its direction?

<details class="check" markdown="1">
<summary>Solution</summary>

Let the gradient be (p, q) in per cent. The first reading says p = 2. The second says (p + q)/√2 = 3, so p + q = 4.243 and q = 2.243.

The length is √(4 + 5.03) = 3.005. The direction has the tangent 2.243 : 2 = 1.12, so 48.3 degrees from east towards north.

So the robot was almost looking the right way with its second reading.

**Check.** From 48.3 to 45 degrees there are 3.3 degrees, and 3.005 · cos 3.3° = 3.000.

**Answer:** 3.0 per cent, at 48 degrees from east towards north.

</details>

### In the wild

**6.** People who tour on skis measure the slope on the map. Their map has the scale 1 : 25,000, so 1 millimetre is 25 metres. The contour lines are 20 metres of height apart.

- (a) How far apart are the lines on the map where the ground has 30 degrees? Where it has 45?
- (b) At one place the lines are 1.0 millimetre apart. How steep is it?
- (c) A track crosses lines that are 1.25 millimetres apart. Along the track there are 2.5 millimetres from line to line. How steep is the track, and which angle does it make with the gradient?
- (d) The map shows nowhere more than 28 degrees. Why is that no promise?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The way for 20 metres of height is 20 : tan 30° = 34.6 metres, on the map 1.39 millimetres. For 45 degrees it is 20 metres, 0.8 millimetres.

(b) 25 metres for 20 metres of height: slope 0.8, and that is 38.7 degrees.

(c) 62.5 metres for 20 metres of height: slope 0.32. The gradient has the length 20 : 31.25 = 0.64. So cos φ = 0.5, φ = 60 degrees.

(d) The lines show only what happens over 20 metres of height. A steep step that is 10 metres high can lie between two lines and leave no trace, if the ground above and below it is flatter. *A map shows slopes averaged from line to line.*

**Check.** (c) without the slopes: 1.25 : 2.5 = 0.5 is the cosine at once.

**Answer:** (a) 1.39 and 0.8 millimetres. (b) 38.7 degrees. (c) 0.32, at 60 degrees to the gradient. (d) Steps between two lines do not show.

</details>

**7.** In the corner of a room mould grows on the ceiling. Three sensors in the concrete of the ceiling measure 14.0 degrees at A, 13.2 degrees at B, 10 centimetres to the right of A, and 14.6 degrees at C, 10 centimetres above A in the plan. The concrete conducts heat with k = 2 watts per metre and degree.

- (a) Find the gradient of the temperature at A, with its unit.
- (b) The heat flow is q = −k∇T. Find it, and its strength in watts per square metre.
- (c) Mould can grow below 12 degrees. How far from A is the nearest place with 12 degrees, and in which direction, if the temperature goes on like this?
- (d) A fourth sensor, 10 centimetres to the right and 10 centimetres up, shows 13.5 degrees. What do you conclude?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) To the right: (13.2 − 14.0) : 0.1 = −8. Upwards: (14.6 − 14.0) : 0.1 = 6. So ∇T = (−8, 6) degrees per metre.

(b) q = −2 · (−8, 6) = (16, −12). Its length is 20 watts per square metre. The heat goes to the right and down, to the cold.

(c) The gradient has the length 10 degrees per metre. For 2 degrees one needs 0.2 metres, against the gradient: in the direction (0.8, −0.6). So 16 centimetres to the right and 12 down.

(d) A flat board would give 14.0 − 0.8 + 0.6 = 13.8. The sensor shows 0.3 less. So the temperature is not a flat board over 10 centimetres. The gradient changes from place to place, and the answer in (c), which goes 20 centimetres far, is only rough.

**Check.** (c): 14.0 − 8 · 0.16 + 6 · (−0.12) = 14.0 − 1.28 − 0.72 = 12.0.

**Answer:** (a) (−8, 6) degrees per metre. (b) (16, −12), 20 W/m². (c) 20 cm away, in the direction (0.8, −0.6). (d) The field bends, and (c) is only an estimate.

</details>

**8.** In lesson 9.9 somebody changed a picture a little, each pixel by at most ε, and a network took it for something else. Say that the error of the network has the gradient g = (0.3, −0.1, 0.2) with respect to three pixels.

- (a) Each pixel may change by at most 0.05. Which change makes the error rise most? By how much?
- (b) Now the *length* of the change may be at most 0.0866, which is the length of the change in (a). Which change is best now, and what does it bring? Why is it not allowed in (a)?
- (c) Which of the two is "the direction of steepest rise"?
- (d) A picture has n pixels, and every component of g has the size γ. How much does the error rise in (a)? Why are large pictures easier to attack?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rise is 0.3s₁ − 0.1s₂ + 0.2s₃. Each term can be pushed on its own, as far as is allowed, with the sign of its rate: s = (0.05, −0.05, 0.05). The rise is 0.05 · (0.3 + 0.1 + 0.2) = 0.030.

(b) Along g. The length of g is √0.14 = 0.374, so the rise is 0.0866 · 0.374 = 0.0324. The change is g · 0.0866/0.374 = (0.069, −0.023, 0.046). Its first component is larger than 0.05.

(c) Both are, each for its own idea of "a step of equal size". Example 3 again: first say how a step is measured. If the *largest* change of a pixel counts, the best step is the list of signs. If the length counts, it is the gradient.

(d) ε · n · γ. If γ stays the same, it grows with the number of pixels, although no pixel changes by more than ε. (If γ gets smaller in larger pictures, it grows more slowly. It still grows as long as nγ does.) A million tiny pushes in the right direction add up.

**Check.** In (a), the length of the step is 0.05 · √3 = 0.0866.

**Answer:** (a) (0.05, −0.05, 0.05), rise 0.030. (b) (0.069, −0.023, 0.046), rise 0.0324; one pixel changes by more than 0.05. (c) Both, it depends on the measure of a step. (d) εnγ.

</details>

**9.** How does a computer draw the shadows on a map of mountains? It lets a light shine from the north-west, at a height of 45 degrees. The arrow to the light is s = (−0.5, 0.5, 0.707), with x to the east and y to the north. The brightness of a piece of ground is n · s, where n is the unit normal vector of the ground.

- (a) Write n · s with $$f_x$$ and $$f_y$$.
- (b) How bright is level ground?
- (c) Slope A has the gradient (0.5, −0.5), slope B has (−0.5, 0.5). Which of them faces the light? How bright are they?
- (d) Turn such a map upside down, and people see valleys as ridges. Why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The normal vector is (−$$f_{x}$$, −$$f_{y}$$, 1), divided by its length:

$$\mathbf n \cdot \mathbf s = \frac{0.5f_x - 0.5f_y + 0.707}{\sqrt{1 + f_x^2 + f_y^2}}$$

(b) 0.707.

(c) A: (0.25 + 0.25 + 0.707) : √1.5 = 1.207 : 1.225 = 0.986. B: (−0.5 + 0.707) : 1.225 = 0.169. The ground at A *rises* to the south-east, so it faces the north-west, where the light is. A is bright and B is dark.

(d) Our eyes take it for granted that light comes from above. On the map the light comes from the upper left. Upside down it comes from the lower right, and the bright side of a ridge looks like the bright side of a valley. That is also why the light on maps comes from the north-west, where in Europe the sun never stands at noon.

**Check.** B at the limit: ground that faces exactly away from the light and is steeper than 45 degrees gets a negative number. The computer then draws black.

**Answer:** (a) See above. (b) 0.707. (c) A faces the light: 0.986. B: 0.169. (d) The eye expects light from above.

</details>

**10.** Three farms want to be joined by a data cable. A is at (0, 0), B at (8, 0), and C at (4, 10), in kilometres. All cables run straight to one box at P.

- (a) Write the length of all cables as a sum of three distances. What is the gradient of each?
- (b) At the best place the gradient is the zero arrow. What does that say about the three directions?
- (c) Find P on the line of symmetry x = 4, and the length of the cables.
- (d) Compare with the box at the middle between A and B, and with the box at the average of the three farms.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) L = r₁ + r₂ + r₃, the distances from P to A, B and C. By Example 1 the gradient of each is an arrow of length 1 that points away from the farm.

(b) Three arrows of length 1 add up to zero. Laid end to end they close to a triangle with equal sides. So any two of them make an angle of 120 degrees. *The cables meet at 120 degrees.*

One warning. A distance has no gradient at its own zero point, just as $$\lvert x\rvert$$ has no slope at 0. So the farms themselves are not covered by this rule, and one has to test them separately. With the box at A the cables are 8 + 10.77 = 18.77 kilometres long. If the triangle has an angle of 120 degrees or more, the farm at that corner *is* the best place.

(c) The cables to A and B make 60 degrees with the line of symmetry. So 4 : y = tan 60° = 1.732 and y = 2.309. The two are 4 : sin 60° = 4.619 long each, the third is 10 − 2.309 = 7.691. Together 16.93 kilometres.

(d) At (4, 0): 4 + 4 + 10 = 18. At the average (4, 3.33): 2 · √(16 + 11.11) + 6.67 = 10.41 + 6.67 = 17.08. The average is not the best place for a sum of distances. (It is the best for the sum of the *squares*, by lesson 12.13.)

{% include figure.html name="mg-farms" caption="The best place for the box. The three arrows of length 1 add up to zero, so they meet at 120 degrees." %}

**Check.** y = 2.2: 2 · 4.565 + 7.8 = 16.930. y = 2.4: 2 · 4.665 + 7.6 = 16.930. Both are a little more than at 2.309, where it is 16.928.

**Answer:** (a) Three arrows of length 1, away from the farms. (b) 120 degrees between any two. (c) (4, 2.31), 16.93 km. (d) 18 and 17.08 km.

</details>

### Stretch

**11.** An ellipse is the set of all points whose distances to two foci have a fixed sum, r₁ + r₂ = 10.

- (a) Use the gradient of r₁ + r₂ to show that the normal vector at a point P of the ellipse halves the angle between the lines from P to the two foci. (Hint: what does the sum of two arrows of length 1 do?)
- (b) What does that mean for sound that starts at one focus?
- (c) The foci are at (−3, 0) and (3, 0), and P is (3, 3.2). Check that P is on the ellipse, find the two arrows of length 1, and compare the direction of their sum with the gradient of x²/25 + y²/16.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The ellipse is a level line of f = r₁ + r₂. So the normal vector is ∇f = u₁ + u₂, where u₁ and u₂ are arrows of length 1 pointing away from the foci. Two arrows of equal length span a rhombus, and the diagonal of a rhombus halves the angle.

(b) A ray from the first focus arrives at P in the direction u₁. It is reflected so that it leaves at the same angle on the other side of the normal. That is the direction −u₂, straight to the second focus. All the sound from one focus meets in the other. This is the room that carries a whisper, from lesson 5.12.

(c) r₁ = √(36 + 10.24) = 6.8, and r₂ = 3.2, together 10. u₁ = (6, 3.2)/6.8 = (0.882, 0.471), and u₂ = (0, 1). The sum is (0.882, 1.471). The other gradient is (6/25, 6.4/16) = (0.24, 0.4). The quotients: 0.882 : 1.471 = 0.6 and 0.24 : 0.4 = 0.6. The same direction.

{% include figure.html name="mg-ellipse" caption="Two arrows of length 1 pointing away from the foci. Their sum halves the angle between them, and it stands at a right angle to the ellipse." %}

**Check.** Two different formulas for the same curve have gradients of different lengths, but of one direction. That must be so, since both are normal to it.

**Answer:** (a) The sum of two unit arrows halves the angle. (b) It meets in the other focus. (c) Both have the quotient 0.6.

</details>

**12.** Let f(x, y) = x²y/(x² + y²), and f(0, 0) = 0.

- (a) Find the slope at the origin in the direction (cos θ, sin θ), from the definition.
- (b) Find ∇f at the origin.
- (c) Compare with ∇f · u. Which condition is missing?
- (d) Is f continuous at the origin?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the ray, x = r cos θ and y = r sin θ. Then f = r³cos²θ sin θ/r² = r cos²θ sin θ. So the slope is cos²θ sin θ. It exists in every direction.

(b) θ = 0 gives 0, θ = 90° gives 0. So ∇f = (0, 0).

(c) The formula says 0 for every direction. But for θ = 45° the slope is 0.354. The formula is wrong, because f is not differentiable at the origin. No plane touches the surface there. It is a crumpled piece of paper that is straight along every ray.

(d) Yes. The size of f is at most r, so it goes to 0 with r.

**Check.** At (0.1, 0.1), f = 0.001/0.02 = 0.05, and the way is 0.1414. The slope is 0.354.

**Answer:** (a) cos²θ sin θ. (b) (0, 0). (c) They disagree; f is not differentiable. (d) Yes.

</details>

**13.** Rain falls into a hollow with the shape h = x² + 2y². A drop runs down along −∇h all the way.

- (a) Show that its path y(x) satisfies dy/dx = 2y/x.
- (b) Solve this equation (lesson 10.15). Which curves are the paths?
- (c) A drop starts at (4, 2). Write down its path. By how many degrees does its first direction differ from the straight way to the lowest point?
- (d) From which direction do nearly all drops arrive at the bottom? Explain it with the curvatures.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The direction is −(2x, 4y), so dy/dx = 4y/(2x) = 2y/x.

(b) dy/y = 2 dx/x, so ln y = 2 ln x + const, and y = kx². The paths are parabolas. (And the y-axis, for drops that start on it.)

(c) 2 = 16k, so k = 1/8 and y = x²/8. The first direction is (−8, −8), at 45 degrees. The straight way is (−4, −2), at 26.6 degrees. The difference is 18.4 degrees.

(d) A parabola y = kx² arrives flat along the x-axis. In the direction of y the hollow is twice as steep, so y dies out faster. What is left is the slow direction. The drop first falls into the valley, and then runs along it.

{% include figure.html name="mg-drops" caption="Paths of rain drops in the hollow. They cross every contour line at a right angle, and nearly all of them end along the x-axis." %}

This is the picture of a learning machine that runs down a long valley. It comes back in lesson 13.9.

**Check.** At (4, 2) the parabola has the slope x/4 = 1, which is 45 degrees.

**Answer:** (a) 4y/(2x). (b) y = kx², and the y-axis. (c) y = x²/8, 18.4 degrees. (d) Along the x-axis, the direction of the smaller curvature.

</details>

## In a paper

Been Kim, Martin Wattenberg, Justin Gilmer, Carrie Cai, James Wexler, Fernanda Viegas and Rory Sayres, "Interpretability Beyond Feature Attribution: Quantitative Testing with Concept Activation Vectors (TCAV)", Proceedings of the 35th International Conference on Machine Learning (2018).

A network looks at a photo and says "zebra". Does it care about the stripes? The network knows no word for stripes. It has pixels, and inside it has lists of numbers, the activations. One can ask how the answer changes with a single pixel, by a partial derivative. But no human asks about pixel (112, 87).

**The idea.** A concept is a *direction*. The authors collect photos of striped things and photos of other things, and look at the lists of numbers that a layer of the network makes of them. Then they separate the two groups with a flat border, and take its normal vector v, the one that points to the side of the striped photos. (With the other one all signs would be turned round.) They call it a "concept activation vector", a CAV. If the list of a zebra photo is moved a little along v, does the network become more certain that it sees a zebra? That is a slope in a direction. With h for the function that makes the certainty for class k out of the activations, their equation (1) reads, in our signs,

$$S = \lim_{\varepsilon \to 0} \frac{h(\mathbf f + \varepsilon\mathbf v) - h(\mathbf f)}{\varepsilon} = \nabla h(\mathbf f) \cdot \mathbf v$$

They say what kind of number this is:

> It is not a per-feature metric (e.g., unlike per-pixel saliency maps) but a per-concept scalar quantity computed on a whole input or sets of inputs.

Note that the paper asks for "a unit CAV vector". You know why.

**From one photo to all of them.** The slope belongs to one photo, for the gradient changes from place to place. For all photos of a class they count: the TCAV score is

> the fraction of k-class inputs whose l-layer activation vector was positively influenced by concept C

A score of 1 means that for every zebra photo, more stripes make it more of a zebra.

**Count along.** Let a layer have only three numbers (a, b, c), and let the certainty for "zebra" be

$$h(a, b, c) = 4a - b^2 + 0.01c$$

The gradient is (4, −2b, 0.01). Say the CAV for *striped* is (0.6, 0.8, 0). Then the slope is

$$S = 4 \cdot 0.6 - 2b \cdot 0.8 = 2.4 - 1.6b$$

Four zebra photos have b = 0, 1, 1.4 and 2. The slopes are 2.4, 0.8, 0.16 and −0.8. Three of four are positive, and the score is 0.75.

**Work it.** (a) A second concept, *grass*, has the CAV (0, 0, 1). Find its slope and its score. Which concept has the higher score? Which one matters more? (b) For the concept *dotted* the CAV is (0, 1, 0). What is its score on the four photos? (c) In which direction would the certainty rise fastest, at the photo with b = 1? Is that a concept? (d) Somebody forgets to bring the CAV for *striped* to length 1 and uses (6, 8, 0). What happens to the slopes, and what to the score?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) S = 0.01 for every photo. All four are positive, so the score is 1.00. *Grass* has the higher score, but its slope is 0.01 where *striped* has up to 2.4. If the three numbers of the layer vary by about the same amount, a step along *grass* changes nothing that anybody would notice. (If c ran over thousands, it would be otherwise. This is Example 3 again.) The score says how *often* the sign is positive. It does not say how *much* the concept does.

(b) S = −2b: 0, −2, −2.8, −4. None is positive, so the score is 0. (For b = 0 the slope is 0, and that does not count as positive.) A score of 0 is a strong statement: more dots make it less of a zebra, or at least not more.

(c) Along the gradient (4, −2, 0.01). It is a direction, but no human concept belongs to it. That is the difference between "what does the network react to most" and "does it react to what I have in mind".

(d) All slopes become ten times as large. The signs stay, and so does the score. For the score the length does not matter. For comparing slopes it does.

</details>

**What came out.** On photos of dumb-bells, the concept *arms* mattered for the network: it had learned from pictures in which somebody was lifting them. For a network that grades an eye disease from pictures of the retina, the method showed that a sign of a later stage had a high score for stage 1 as well. The network often took stage 1 for stage 2. The paper reports:

> Given this, the doctor said she would like to tell the model to de-emphasize the importance of HMA for level 1.

(HMA are bleedings and bulges in the small blood vessels.) And in a test with 50 people, maps that show the influence of single pixels told which of two concepts was more important "only 52% of the time (random chance is 50% for two options)".

**Read closely.** The authors know the weak point of counting signs. They write that the score "only depends on the sign" of S, and that "one could also use a different metric that considers the magnitude". They also warn that *any* set of photos has a CAV:

> After all, using a randomly chosen set of images will still produce a CAV.

So they repeat the calculation, "typically 500" times, against other random photos, and throw away concepts whose score does not stay away from 0.5.

One more thing you can see with this page. The normal vector of a border is in general not the arrow from the middle of one group to the middle of the other. It depends on how the groups are spread out. And it depends on units: multiply one activation by 10 and its weight in the next layer by 0.1, and the network stays the same, but "at a right angle to the border" is now another direction (Example 3). The slope of a *fixed* change does not care. Which change is called "more striped" does.

**Four things for a reader.**

- "Sensitivity to X" in a paper is most often a partial or a directional derivative. Ask: in which direction, at which point, with which length of the arrow?
- A gradient belongs to one input. When a paper speaks about a whole class, ask how the many gradients were put together. By their mean, by their size, by their signs?
- A score that counts signs can be 1 for something that hardly matters. Look for the size.
- Between activations or weights with different scales, no direction is "natural". Look for what the authors took as a step of length 1.

## In code

Optional. Nothing later depends on it.

The gradient of any function, by small steps, and what follows from it: the slope in every direction, and a walk that keeps a fixed angle to the gradient.

```python
import math


def gradient(f, p, h=1e-5):
    """The list of the partial derivatives of f at p, by small steps."""
    out = []
    for i in range(len(p)):
        up, down = list(p), list(p)
        up[i] += h
        down[i] -= h
        out.append((f(*up) - f(*down)) / (2 * h))
    return out


def slope(f, p, arrow):
    """The slope of f at p in the direction of the arrow."""
    length = math.hypot(*arrow)
    return sum(g * a for g, a in zip(gradient(f, p), arrow)) / length


def heading(f, p, turn):
    """Unit arrow at this angle (degrees) to the gradient, two letters."""
    gx, gy = gradient(f, p)
    angle = math.atan2(gy, gx) + math.radians(turn)
    return math.cos(angle), math.sin(angle)


def ground(x, y):
    """A long hill, 100 metres high."""
    return 100 - (x / 20) ** 2 - (y / 10) ** 2


if __name__ == "__main__":
    p = (-60, -40)
    print("height", ground(*p), " gradient",
          [round(g, 3) for g in gradient(ground, p)])
    compass = {"N": (0, 1), "NE": (1, 1), "E": (1, 0), "SE": (1, -1),
               "S": (0, -1), "SW": (-1, -1), "W": (-1, 0), "NW": (-1, 1)}
    for name, arrow in compass.items():
        print(f"{name:>3} {slope(ground, p, arrow):7.3f}")
    print()
    for turn, name in ((0, "steepest way up"), (60, "60 degrees off")):
        x, y, metres = *p, 0
        while ground(x, y) < 95:
            ux, uy = heading(ground, (x, y), turn)
            x, y, metres = x + ux, y + uy, metres + 1
        print(f"{name}: {metres} metres to reach 95")
```

It prints:

```text
height 75.0  gradient [0.3, 0.8]
  N   0.800
 NE   0.778
  E   0.300
 SE  -0.354
  S  -0.800
 SW  -0.778
  W  -0.300
 NW   0.354

steepest way up: 37 metres to reach 95
60 degrees off: 88 metres to reach 95
```

The slanted way takes a little more than twice as long as the steepest one. With the cosine of 60 degrees you would expect 74 metres. But the slanted way winds around the hill and comes over flatter ground.

**Your turn.** Walk around the hill at a right angle to the gradient, and you should stay at the same height. Try it with steps of 8, 4, 2 and 1 metres. What goes wrong, and how can you repair it?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def lap(step, better):
    """Once around the hill at a right angle to the gradient."""
    x, y, turned = 0.0, -50.0, 0.0
    while turned < 2 * math.pi:
        ux, uy = heading(ground, (x, y), -90)
        if better:
            middle = (x + step / 2 * ux, y + step / 2 * uy)
            ux, uy = heading(ground, middle, -90)
        new = x + step * ux, y + step * uy
        change = math.atan2(new[1], new[0]) - math.atan2(y, x)
        turned += abs((change + math.pi) % (2 * math.pi) - math.pi)
        x, y = new
    return ground(x, y)


print("start at", ground(0, -50))
print("step   plain lap   lap with a look ahead")
for step in (8, 4, 2, 1):
    print(f"{step:4}{lap(step, False):12.3f}{lap(step, True):14.4f}")
```

It prints:

```text
start at 75.0
step   plain lap   lap with a look ahead
   8      54.603       74.9689
   4      65.611       74.9961
   2      70.497       74.9995
   1      72.797       74.9999
```

A straight step along the tangent leaves the curved line on the outside, and on a hill the outside is lower. Every step loses a little height, and no step wins it back. With half the step, half of the loss remains. *The direction was right at the start of each step and wrong at its end.*

The repair looks ahead: go half a step, ask for the direction *there*, come back, and use that direction for the whole step. Now half the step leaves about an eighth of the loss. You know this trick as the midpoint rule from lesson 10.9.

</details>
