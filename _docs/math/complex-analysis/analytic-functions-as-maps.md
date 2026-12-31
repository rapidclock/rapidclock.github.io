---
title: "Analytic Functions as Maps"
description: "A hot water pipe has sunk in its wrapping: one centimetre of wool below, five above. More heat gets out below, less above. Does it cancel out? With circles that share no centre no formula fits, until a map moves the pipe back into the middle. This lesson shows that every function with a slope hands you two solutions of the law of resting heat for nothing, and that a map with a slope carries solutions from a hard shape to an easy one and back. You learn how to find such a map, what it keeps and what it changes. With it you decide how far a wind gauge must stand off a silo, how deep a pipe lies under the snow, and how much of a village's water has come through a polluted stretch of river. A trodden cable, leaves in a yard, a dyke at high water and a family tree in a disc follow. The paper twists a picture that contains itself, in the way of Escher, and you check its two numbers."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/complex-analysis/differentiating-a-complex-function/
  - /math/complex-numbers/functions-of-a-complex-number/
  - /math/vector-calculus/divergence-curl-and-the-laplacian/
next:
  - /math/complex-analysis/integrals-along-a-path/
---

## The problem

Dara has bought an old house. In the cellar a hot water pipe runs along the wall, thirty metres of it, inside a wider tube. The space between the two is filled with wool. When it was built, the pipe lay exactly in the middle, with three centimetres of wool on every side.

That was forty years ago. The small feet that held the pipe have crumbled, and the pipe has sunk. Now there is **one** centimetre of wool below it and **five** centimetres above it.

{% include figure.html name="mp-pipe" caption="The pipe in its tube, seen from the end. The pipe has the radius 2 cm, the tube 5 cm. The middle of the pipe lies 2 cm below the middle of the tube." %}

"Does it matter?" asks Dara. "Below it loses more heat, above it loses less. In the end that cancels out, or not?"

Make your guess before you read on: *does the sunk pipe lose the same heat, 5 % more, 30 % more, or twice as much?*

With the pipe in the middle the question is a small exercise. Everything looks the same all round, so only the distance from the centre counts. Now nothing looks the same all round. There are two circles, and they have no common centre. The heat does not run along straight lines any more. Which way does it take?

Here is an idea that sounds too good to be true. *What if there were a map that moves the pipe back into the middle, and the heat did not notice?* Then we could solve the easy problem, look at the map, and read off the answer to the hard one.

**Which maps does the heat not notice, and how do you find the one that you need?**

## Building the idea

### Step 1: The pipe in the middle

First the easy problem. The pipe is hot, 60 degrees. The outside of the tube is at 20 degrees. The pipe lies in the middle, and r is the distance from the centre.

Through every circle round the pipe the same heat must flow, for none is made and none gets lost on the way. A circle twice as long needs only half of the flow on each centimetre. So the slope of the temperature gets smaller like 1/r, and what has the slope 1/r is a logarithm (lesson 10.4):

$$T(r) = a - b\,\ln r$$

The heat that gets out of one metre of pipe is K · 2πr · b/r, where K says how well the wool conducts. The r cancels, as it must. And b follows from the two temperatures: $$60 - 20 = b\,\ln\tfrac52$$. Together:

$$q = \frac{2\pi K\,(60-20)}{\ln\frac{5}{2}}$$

For wool K is about 0.04 watts per metre and degree. That makes 11.0 watts for each metre of pipe.

Look at the formula once more. *Only the ratio 5 : 2 is in it.* Take both circles twice as large, and the pipe loses the same. That is worth remembering, for in a moment one number like this will decide everything.

### Step 2: Every function with a slope brings two solutions

What does the temperature obey when nothing is round? Heat at rest asks the neighbours: every place has the mean of the places around it. In lessons 15.10 and 16.3 this became Laplace's equation,

$$T_{xx} + T_{yy} = 0$$

Now take *any* function f = u + iv that has a slope in the sense of lesson 18.1. Then $$u_x = v_y$$ and $$u_y = -v_x$$. Differentiate the first by x and the second by y:

$$u_{xx} = v_{yx}, \qquad u_{yy} = -v_{xy}$$

The order of the two derivatives does not matter (lesson 13.2). So the sum is 0. **The real part of f obeys Laplace's equation.** In the same way the imaginary part does. Nobody had heat in mind when z² was invented, and yet:

| f | real part | imaginary part |
| --- | --- | --- |
| $$z^2$$ | $$x^2-y^2$$ | $$2xy$$ |
| $$e^z$$ | $$e^x\cos y$$ | $$e^x\sin y$$ |
| $$\ln z$$ | $$\ln r$$ | θ |

Each of these six is the temperature of some plate at rest. The last line is our pipe: ln r is the temperature, up to a and b. A function with $$u_{xx}+u_{yy}=0$$ is called a **harmonic function**, and v is called its **harmonic conjugate**. That is a long name. We say *partner*.

What is the partner good for? Look at the lines on which u is fixed and the lines on which v is fixed. On the second sheet these are upright and level lines, and they cross at right angles. The map keeps angles wherever its slope is not 0 (lesson 7.11). So they cross at right angles on the first sheet, too. But heat flows straight downhill, at right angles to the lines of equal temperature. So **if u is the temperature, the heat runs along the lines on which v is fixed.** Round the pipe in the middle these are the rays θ = const, as they should be.

{% include figure.html name="mp-pair" caption="The real part and the imaginary part of z². On each solid line x² − y² is fixed, on each dashed line 2xy. They cross at right angles, except in the middle. If the solid lines are lines of equal temperature, the heat runs along the dashed ones." %}

Even more: v counts. Between the lines v = 1 and v = 2 there flows as much heat as between v = 5 and v = 6. The derivation of this is short and comes below. Round the pipe v runs from 0 to 2π, and that is where the 2π in the formula for q comes from.

*Does every harmonic u have a partner?* In a region without holes, yes. We look for a v whose slopes are $$v_x = -u_y$$ and $$v_y = u_x$$. By lesson 16.1 a field is the uphill field of some height if its two cross slopes agree, that is, if $$(-u_y)_y = (u_x)_x$$. And this is Laplace's equation. That answers a question from Problem 12 of the last lesson: the lucky functions, the ones that are the real part of something, are the harmonic ones. With a hole you must be careful: the partner of ln r is the angle θ, and after a walk round the pipe it does not come back to its old value. We shall meet this in Example 3.

### Step 3: Carry a solution to another sheet

Now the main thought. It takes three lines.

Suppose that U is a resting temperature on the second sheet, where the shape is easy. And suppose that w = f(z) is a map with a slope that takes our hard shape to the easy one. Give each point z the temperature of its image:

$$T(z) = U\bigl(f(z)\bigr)$$

Is T a resting temperature on the first sheet? U has a partner V, at least in a small piece round each point, so U is the real part of a function F with a slope. Then F(f(z)) has a slope as well, for the chain rule holds as ever (lesson 18.1). And T is its real part. *So T obeys Laplace's equation.*

If T also has the right values on the rims, it is *the* answer, for there is no second one. Suppose that two resting temperatures had the same values on all rims. Their difference obeys Laplace's equation, too, and it is 0 on the rims. Inside, no place can be the highest or the lowest one (lesson 16.3). So the difference is 0 everywhere. (If the region goes on for ever, one must add that the temperature does not grow without limit far away.)

> **The heat does not notice a map that has a slope.** Solve the problem where it is easy, and carry the answer back.

Compare this with a map that has no slope. Squeeze the plane upright to one half. A pipe in the middle becomes an egg, the circles of equal temperature become eggs, and it looks like a perfectly good picture of heat round an egg. It is wrong. Between two eggs of this kind the gap is twice as wide at the sides as at the top, and the heat *would* notice.

### Step 4: What has to be right

A map is quickly written down. Before you trust the answer, look at three things.

**The map needs a slope at every place of the region,** here at every place in the wool. A formula in which z and $$\bar z$$ are mixed, or a place where it divides by 0, spoils everything. (With $$\bar z$$ alone it is only a mirror and then a map with a slope. The heat does not mind a mirror.)

**The region has to go to the region, not only the rim to the rim.** This is forgotten most often. If a map brings both circles where you want them, but sends some place in the wool to infinity, it is useless. So test one point from the inside.

**Count how often the picture is covered.** The function z² takes z and −z to the same place. Such a map still gives a right temperature, if it fits on the rims. But one walk round the pipe on the first sheet has become two walks on the second. So the pipe on the first sheet loses twice as much as the ring on the second sheet, and whoever forgets this is wrong by a factor of 2. With a map that takes different places to different places you need not think about it.

And what happens where the slope is **0**? There is nothing to turn and to stretch. For z² at the place 0 the change is not 2z·h, for that is 0. It is h². And h² has twice the angle of h. If the first piece of the change that is not 0 is $$c\,h^3$$, angles are three times as large.

{% include figure.html name="mp-angles" caption="Two paths that meet at 40 degrees, and what z² makes of them. Above, they meet at 1 + i: the angle stays 40 degrees. Below, they meet at 0, where the slope of z² is 0: the angle becomes 80 degrees." %}

The temperature does not mind. But at such a place the lines do not cross at right angles, and no heat flows there at all. On the *rim* of a region it can be a gift: if a yard has a corner of 90 degrees, z² opens it to a straight wall. Problem 7 lives on that.

### Step 5: A map that puts the pipe into the middle

What must the map do? It must turn both circles into circles round 0. A point w lies on a circle round 0 when $$\lvert w\rvert$$ is fixed. So we look for a function whose *size* is the same all along the tube, and the same all along the pipe.

Try the simplest fraction there is:

$$\begin{aligned} w &= \frac{z-p}{z-q} \\[8pt] \lvert w\rvert &= \frac{\text{distance from } z \text{ to } p}{\text{distance from } z \text{ to } q} \end{aligned}$$

The places where the distance to p is half of the distance to q, for example, form a circle. (You can see it without calculating. $$\frac{z-p}{z-q} = 1 + \frac{q-p}{z-q}$$, so this map consists of a shift, one over z, a turn with a stretch and another shift. Each of them turns circles and lines into circles and lines, by Problem 13 of lesson 7.11. So the way back does so, too.) Such a map is called a **Möbius transformation**; in general it is $$\frac{az+b}{cz+d}$$.

Now choose p and q. Put 0 into the middle of the tube, and turn the picture so that the pipe has sunk to the right. Then the tube is the circle with $$\lvert z\rvert$$ = 5. The pipe has its middle at 2 and the radius 2, so it runs through 0 and 4.

*The tube.* The points 5 and −5 must have the same ratio of distances:

$$\frac{5-p}{q-5} = \frac{5+p}{q+5} \quad\Longrightarrow\quad pq = 25$$

*The pipe.* The points 0 and 4 must have the same ratio:

$$\frac{p}{q} = \frac{4-p}{q-4} \quad\Longrightarrow\quad 2pq = 4\,(p+q)$$

So p + q = 12.5 and pq = 25. That is a quadratic equation, and its solutions are **p = 2.5 and q = 10**. Look where they lie: p inside the pipe, q outside the tube. In the wool the map has a slope and no bad place.

$$w = \frac{z-2.5}{z-10}$$

{% include figure.html name="mp-ratio" caption="The tube, the pipe and the two points p and q. From every place on the tube it is twice as far to q as to p. From every place on the pipe it is four times as far." %}

We have used only two points of each circle. That is enough. The places with a fixed ratio form a circle, and because p and q lie on the real axis, this circle is its own mirror image in the axis. So the two places where it cuts the axis are the ends of a diameter, and there is only one circle with a given diameter. Who does not trust this may test other places:

| place | distance to p | distance to q | ratio |
| --- | --- | --- | --- |
| 5i | 5.59 | 11.18 | 0.5 |
| 3 + 4i | 4.03 | 8.06 | 0.5 |
| −5 | 7.5 | 15 | 0.5 |
| 2 + 2i | 2.06 | 8.25 | 0.25 |
| 4 | 1.5 | 6 | 0.25 |

The tube has become the circle $$\lvert w\rvert$$ = ½, and the pipe the circle $$\lvert w\rvert$$ = ¼. *Both have their centre at 0.* The pipe is back in the middle.

{% include figure.html name="mp-net" caption="Left, the sunk pipe. Right, its picture under the map, with the pipe in the middle. There the lines of equal temperature are circles and the heat runs along rays. The map carries both back to the left." %}

### Step 6: Read off the answer

On the second sheet we have a pipe in the middle, with the ratio of radii $$\tfrac12 : \tfrac14 = 2$$. The temperatures are the old ones. And the heat, all in all, is the old one as well, because the way round the pipe on the second sheet is 2π in v, and v is counted the same way on both sheets. So Step 1 gives

$$q = \frac{2\pi K\cdot40}{\ln 2} = 14.5 \text{ watts per metre}$$

instead of 11.0. The quotient is $$\frac{\ln 2.5}{\ln 2} = 1.32$$. **The sunk pipe loses 32 % more.** It does not cancel out at all.

With thirty metres that is 435 watts instead of 329. In a winter of 200 days the difference is about 500 kilowatt hours. A few new feet under the pipe cost less.

And the temperature at every place comes for nothing:

$$T(z) = 20 + 40\cdot\frac{\ln\bigl(0.5\,/\,\lvert w\rvert\bigr)}{\ln 2}$$

In the middle of the thin side, at z = 4.5, the size of w is $$\tfrac{2}{5.5}$$, and it is 38.4 degrees. In the middle of the thick side, at −2.5, it is 32.9 degrees.

{% include viz.html type="function-plot" family="sleeve" caption="The pipe in its tube on the left, and what the map makes of it on the right. The tube has the radius 5." %}

*Try it:* let the pipe with the radius 2 sink from 0 to 2.8. Up to 1 the loss grows by less than 6 %. Then it climbs faster and faster. Watch the ring on the right: the lower the pipe, the thinner the ring.

### Step 7: What the map keeps and what it changes

The heat did not notice the map. But a ruler would. It pays to keep two lists.

| kept | changed |
| --- | --- |
| angles, where the slope is not 0 | lengths and areas |
| temperatures of matching places | the middle of a circle |
| the total heat | the heat on each centimetre |

*The middle.* The middle of the pipe is 2. It goes to $$\tfrac{-0.5}{-8} = 0.0625$$, and not to 0. The place that goes to 0 is p = 2.5.

*The heat on each centimetre.* A small step on the first sheet becomes $$\lvert f'(z)\rvert$$ times as long on the second. The same difference of temperature then lies on a longer way, so the slope of T is $$\lvert f'(z)\rvert$$ times that of U. At the thin side of the tube the flow is 9 times as strong as at the thick side. (With $$f'(z) = -\tfrac{7.5}{(z-10)^2}$$ you find 0.3 at z = 5 and 0.033 at z = −5.)

That has a consequence. We said that the outside of the tube is at 20 degrees everywhere. A real tube hangs in air, and where nine times the heat comes out, it will be warmer. Such a rim, on which not the temperature is given but a law like "the more flow, the warmer", is *not* kept by the map: the law gets the factor $$\lvert f'\rvert$$, which is different from place to place. So our 32 % is the answer to the question as we asked it, with an outside that is kept at 20 degrees. With a layer of air round the tube the loss rises less.

*How many such maps are there?* More than you would think. **Every region of the plane without a hole can be taken to the round disc, one to one and with all angles kept, however ragged its rim; only the whole plane itself cannot.** Riemann stated this in 1851. His proof had a gap, and it took half a century to close it. So in principle the trick works for every shape without a hole. For a ring there is one condition: the ratio of the two radii on the second sheet, the 2 of our pipe, is its fingerprint. Problem 13 shows why no map can change it.

## Where the formula comes from

Three things were used and not proved: how the ratio 2 comes from 5, 2 and 2 in general, what happens to a source, and why v counts the heat.

### One number for two circles

Let the tube have the radius R, the pipe the radius r, and let the middle of the pipe be shifted by d. As in Step 5 the conditions are

$$pq = R^2, \qquad (p-d)(q-d) = r^2$$

(The second one is the first one, for a circle round d.) Multiply the second out and use the first: $$p + q = \tfrac{R^2+d^2-r^2}{d}$$.

On the tube, at z = R, the size of w is

$$\frac{R-p}{q-R} = \frac{R-p}{R^2/p-R} = \frac{p}{R}$$

and on the pipe, in the same way, $$\frac{p-d}{r}$$. The ratio of the radii is therefore

$$k = \frac{p\,r}{R\,(p-d)}$$

Take q in place of p. The product of the two expressions is $$\frac{pq\,r^2}{R^2\,(p-d)(q-d)} = 1$$. So with q we get exactly 1/k. Now add them:

$$\begin{aligned} k+\frac1k &= \frac rR\left(\frac{p}{p-d}+\frac{q}{q-d}\right) \\[8pt] &= \frac rR\cdot\frac{2pq-d\,(p+q)}{(p-d)(q-d)} \end{aligned}$$

Put in the three values, and p and q are gone:

$$k+\frac1k = \frac{R^2+r^2-d^2}{R\,r}$$

For Dara's pipe the right side is $$\tfrac{25+4-4}{10} = 2.5$$, and that is 2 + ½ ✓. With d = 0 it is $$\tfrac Rr+\tfrac rR$$, so k = R/r ✓.

### The map in second derivatives

There is a second way to see that T obeys Laplace's equation. It is longer, but it says more. By the chain rule in several variables (lesson 13.4) $$T_x = U_u\,u_x+U_v\,v_x$$. Differentiate once more, do the same with y, and add. The terms with $$U_{uv}$$ have the factor $$u_xv_x+u_yv_y$$, and this is 0 by Cauchy-Riemann. The terms with $$U_u$$ and $$U_v$$ have the factors $$u_{xx}+u_{yy}$$ and $$v_{xx}+v_{yy}$$, and these are 0, too. What is left is

$$T_{xx}+T_{yy} = \lvert f'(z)\rvert^2\,\bigl(U_{uu}+U_{vv}\bigr)$$

because $$u_x^2+u_y^2 = u_x^2+v_x^2 = \lvert f'\rvert^2$$. If the right bracket is 0, the left side is 0. And if it is not 0, because there is a **source** of heat in the wool, you now know what the map does to it: its strength on each square centimetre gets the factor $$\lvert f'\rvert^2$$. That is just the factor by which areas grow, so the total strength of the source is kept.

### Why v counts the heat

Walk along a path from a place A to a place B. How much heat crosses your path, from left to right or from right to left? On a small step (dx, dy) it is K times the slope of T across the step, that is, $$K\,(T_y\,dx - T_x\,dy)$$ from the left to the right (lesson 16.2). Let T = u with the partner v. Then $$u_y = -v_x$$ and $$u_x = v_y$$, and this is

$$-K\,(v_x\,dx+v_y\,dy) = -K\,dv$$

Add up the steps. **The heat that crosses the path is K times the change of v, whatever way the path takes.** (The minus sign says that it goes from left to right when v falls.) And a map with a slope carries u and v together, so the change of v between two matching places is the same on both sheets. That is why the total heat is kept.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Everything here comes from two sentences. *A function with a slope has two harmonic parts*, because Cauchy-Riemann differentiated once more is Laplace. *A chain of functions with slopes has a slope*, so a solution can be carried over. Then ask what shape would be easy, write down a map with one or two free numbers, and choose them so that the rims fit.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How far must the wind gauge stand off?

Yuki wants to know whether a small wind turbine would pay on the farm. For a year a gauge is to write down the wind at half the height of the silo. The silo is there anyway, round, with a radius of 3 metres. So Yuki plans to screw an arm to its wall, 1.5 metres long, and to put the gauge at the end.

"The wind has to go round the silo," says a neighbour. "Your gauge will show anything but the wind."

**Asked.** What does the gauge show if the wind has the speed 1 and comes from the west, and the arm points to the west, to the south, or in between? How long must the arm be if 10 % is good enough?

**Plan.** Where air streams without whirls and nothing is made or lost, its velocity is the uphill field of a height φ that obeys Laplace's equation (lesson 16.3). So φ is the real part of some function with a slope. Its partner is fixed along each line that the air follows. The wall of the silo must be such a line, for no air goes through it. So look for a map that turns the outside of the circle into something past which the wind blows *as if nothing were there*. What does not disturb the wind? A thin flat plate that points into the wind.

**Work.** Which map makes a flat plate out of a circle? z plus something over z. On the wall $$z = 3e^{i\theta}$$, and

$$w = z+\frac9z = 3e^{i\theta}+3e^{-i\theta} = 6\cos\theta$$

is real. The circle has been pressed flat to the plate from −6 to 6 ✓. Far away $$\tfrac9z$$ is tiny and w is nearly z, so there it is the undisturbed wind ✓. On the second sheet the air simply runs along the level lines. The map carries them back.

{% include figure.html name="mp-silo" caption="The wind round the silo, seen from above. The lines are the ways of the air. Three places for the gauge are marked, each 1.5 metres from the wall. Where the lines are close together the air is fast." %}

The wind on the second sheet has the speed 1 everywhere. On the first sheet it gets the factor $$\lvert f'\rvert$$ (Step 7):

$$\text{speed} = \left\lvert 1-\frac{9}{z^2}\right\rvert$$

At the end of the arm the distance from the centre is 4.5, and 9/4.5² = 0.444. So $$\tfrac{9}{z^2}$$ is an arrow of the length 0.444, and it turns twice as fast as z, the other way.

| arm points | $$9/z^2$$ | speed |
| --- | --- | --- |
| to the west, into the wind | 0.444 | 0.56 |
| half-way between, 45° | ±0.444i | 1.09 |
| to the south, at the side | −0.444 | 1.44 |

*The same wind, and the gauge shows 0.56 or 1.44.* The power of a turbine goes with the cube of the speed (lesson 8.8). Somebody who believes the gauge at the side expects 1.44³ = 3.0 times the electricity.

How long must the arm be? The size of $$\tfrac{9}{z^2}$$ is 9/r². It changes the speed by at most that. So 9/r² ≤ 0.1, which means r ≥ 9.5. **The arm would have to be 6.5 metres long**, more than the silo is wide. Yuki puts the gauge on a mast on the open field.

**Close.** Is there a direction in which even the short arm is right? The size of 1 − s is 1 when $$1-2\lvert s\rvert\cos2\theta+\lvert s\rvert^2 = 1$$, so cos 2θ = 0.222 and θ = 38.6°. But the wind turns, and the arm does not. And now the limit of all this. In front of the silo the picture is good, and at its sides it is a fair guide. **Behind it, the picture is false.** Real air does not follow the wall round to the back. It tears off and leaves a band of whirls. Our air has no friction, so it does not know that. *An answer from a map is as good as the law that was carried over.*

### Example 2: Your move. How deep is the pipe?

It is a cold night, and the field is white. Ola lets a small aircraft with a heat camera fly over it. Somewhere below runs an old pipe with hot water from the power station to the village, and nobody has the plans any more. On the picture there is a faint warm stripe.

{% include figure.html name="mp-stripe" caption="The ground in a cut, with the pipe. The lines show how the heat gets to the surface. Above, how much of it comes out at each place. The stripe is measured where the curve has half of its height." %}

The surface of the ground is the real axis, and depth is counted downwards, so a place at the depth t has the imaginary part −t. All lengths are in centimetres. The pipe has the radius r, and its middle has the depth h. Snow and air keep the surface near 0 degrees.

- (a) Show that $$w = \frac{z+ic}{z-ic}$$ has the size 1 on the whole surface, for every real c.
- (b) A pipe with r = 10 lies at h = 26. Choose c so that $$\lvert w\rvert$$ is the same at its highest and at its lowest point. How large is it?
- (c) The pipe is 40 degrees warmer than the surface. Damp soil conducts with K = 1.5 watts per metre and degree. How much does one kilometre lose?
- (d) At each place x of the surface the outflow is proportional to $$\lvert w'/w\rvert$$. Find it. How wide is the stripe, measured where the outflow is half as strong as in the middle?
- (e) On Ola's picture the stripe is 1.5 metres wide. The pipe is known to be 20 centimetres thick. How deep is its middle? And if it were 40 centimetres thick?
- (f) Which part of the heat comes out within the stripe?

<details class="check" markdown="1">
<summary>Part (a): the surface</summary>

For a real z the numbers z + ic and z − ic are mirror images of each other, so they have the same size. The quotient has the size 1. In words: every place on the surface is as far from −ic as from ic.

**Answer:** Mirror images have the same size.

</details>

<details class="check" markdown="1">
<summary>Part (b): the pipe</summary>

The highest point is −16i, the lowest −36i. The sizes are $$\tfrac{c-16}{c+16}$$ and $$\tfrac{36-c}{36+c}$$. Set them equal and multiply out: (c − 16)(36 + c) = (36 − c)(c + 16). The terms with c alone cancel, and c² = 16 · 36 = 576, **c = 24**. Then $$\lvert w\rvert$$ = 8/40 = 1/5.

Test the side, z = 10 − 26i: $$\lvert 10-2i\rvert$$ = 10.20 and $$\lvert 10-50i\rvert$$ = 50.99, quotient 0.2 ✓. In general c² = (h − r)(h + r) = h² − r².

**Answer:** c = 24, and $$\lvert w\rvert$$ = 1/5.

</details>

<details class="check" markdown="1">
<summary>Part (c): the loss</summary>

On the second sheet there is a ring from 1/5 to 1, so the ratio is 5:

$$q = \frac{2\pi\cdot1.5\cdot40}{\ln5} = 234 \text{ watts per metre}$$

One kilometre loses 234 kilowatts. The soil goes on for ever to the sides and downwards, and still the answer is finite, because the surface is near.

**Answer:** 234 kilowatts.

</details>

<details class="check" markdown="1">
<summary>Part (d): the width of the stripe</summary>

ln w = ln(z + ic) − ln(z − ic), and its slope is w′/w:

$$\frac{1}{z+ic}-\frac{1}{z-ic} = \frac{-2ic}{z^2+c^2}$$

On the surface its size is $$\tfrac{2c}{x^2+c^2}$$. In the middle that is 2/c. Half of it, 1/c, is reached when x² + c² = 2c², so at x = c and x = −c. **The stripe is 2c wide**, here 48 centimetres.

**Answer:** $$\tfrac{2c}{x^2+c^2}$$, and the width 2c.

</details>

<details class="check" markdown="1">
<summary>Part (e): the depth</summary>

2c = 150, so c = 75. With r = 10: h = √(75² + 10²) = 75.7 centimetres. With r = 20: √(75² + 20²) = 77.6 centimetres. *The thickness hardly matters.* Half of the width of the stripe is nearly the depth.

**Answer:** 76 centimetres, or 78 with the thick pipe.

</details>

<details class="check" markdown="1">
<summary>Part (f): the heat within the stripe</summary>

The partner counts the heat. It is the angle of w, so add up the outflow: $$\int_{-c}^{c}\tfrac{2c}{x^2+c^2}\,dx = 4\arctan1 = \pi$$. On the whole surface it is 2π. So it is half.

**Answer:** Exactly half.

</details>

**Close.** *Is this honest?* A surface at exactly 0 degrees would show no stripe at all. The camera sees the tiny surplus that is needed to push the heat out into the cold air, and that surplus is proportional to the outflow. As long as it is small against the 40 degrees of the pipe, the picture stands. What would mislead Ola? Two pipes side by side, which make a wider stripe and so seem to lie deeper. And a pipe with good insulation: then the ring of insulation, not the soil, decides how warm the ground gets. *But the width of the stripe still tells the depth*, for it does not contain the temperature.

### Example 3: Off the usual path. The village well and the poisoned bank

A village takes its water from a well that is 60 metres from a river. The river is straight, and it feeds the ground water: nearly all of the water in the well has seeped in through the river bed. Now an old rubbish tip has been found. It has poisoned the bed of the river on a stretch of 80 metres. Harper works for the water office and has to say today how much of the well's water comes through this stretch.

{% include figure.html name="mp-well" caption="The river on the left, the well on the right, and the ways of the water in between. The poisoned stretch reaches from 20 metres on one side of the nearest place to 60 metres on the other." %}

**Asked.** The river is the imaginary axis, and the well is at 60. The stretch goes from −20i to 60i. Which part of the water comes through it?

**The wrong turn.** Harper knows the lesson. The height of the ground water obeys Laplace's equation, it is the same all along the river, and at the well it falls like a logarithm. That is the pipe under the field once more, turned on its side:

$$w = \frac{z-60}{z+60}$$

has the size 1 on the river and is 0 at the well. The partner is the angle of w, and the partner counts the water. So Harper lets a program calculate the angle at both ends of the stretch.

At 60i: $$w = \frac{60i-60}{60i+60} = i$$, the angle is 90°. At −20i: $$w = \frac{-20i-60}{-20i+60} = -0.8-0.6i$$, the angle is −143.1°.

The difference is 233.1 degrees out of 360. "**65 per cent**," writes Harper, and picks up the telephone to have the well closed.

**What went wrong.** The angle of a complex number is not one number, and the program must choose. It takes the one between −180° and 180°. So it has a **seam** where w is negative and real, and there the angle jumps from 180° to −180°. Where on the map is this seam? w is negative on the straight line from −60 to 60. *It crosses the river at 0, right in front of the well, in the middle of the stretch.* On the way along the bank, from −20i up to 60i, w moves from −143.1° *down* to −180°, comes in at 180° on the other side, and goes on down to 90°. That is 36.9° and 90°, together 126.9°.

**How to notice.** Ask the same program about other stretches, for which you know what must come out.

| stretch | program | true |
| --- | --- | --- |
| from −1 to 1 | 98.9 % | 1.1 % |
| from −20 to 20 | 79.5 % | 20.5 % |
| from −60 to 60 | 50 % | 50 % |

Two metres of river, and nearly all of the water? *And the longer the stretch, the less water comes through it.* A share can only grow with the stretch.

**The right way.** Let the angle run along with you, step by step, and never let it jump. Or move the seam to a place where it does not disturb. The number −w is w turned by half a round, and that changes no difference of angles. On the river

$$-w = \frac{60-iy}{60+iy}$$

Its angle is $$-2\arctan\frac{y}{60}$$, and this has no jump for any y. So the share of a stretch from y₁ to y₂ is

$$\frac{1}{180^\circ}\left(\arctan\frac{y_2}{60}-\arctan\frac{y_1}{60}\right)$$

Here this is (45° + 18.4°)/180° = **35 per cent**.

**Close.** Look at the two angles. 45° and 18.4° are what somebody standing at the well would measure between the shortest way to the river and the two ends of the stretch. So the rule needs no computer: *stand at the well, measure under which angle you see the stretch, and divide by 180 degrees.* On the map it takes a set square. The whole river fills 180° and brings 100 % ✓. And if the well stood twice as far away, it would see the stretch under 36°, and a fifth of the water would come from there.

A partner with a seam is nothing to be afraid of. It is the sign that something flows out of the hole, here the water that is pumped. But whoever subtracts two values of it must know where the seam runs.

## What people get wrong

1. **"The middle goes to the middle."** Circles go to circles, so one thinks that their centres match. *How to notice:* take the two ends of a diameter. Under 1/z the circle through 1 and 5 goes to the circle through 1 and 0.2, with the centre 0.6. But 1/3 is not 0.6 (Problem 4).
2. **Taking over the strength of the flow.** Temperatures of matching places are equal, so one writes down the same flow. *How to notice:* the slope of a temperature has a length in it, and lengths are not kept. The flow needs the factor $$\lvert f'\rvert$$. On the tube round the sunk pipe it is 9 times as large at one place as at another.
3. **Any smooth function has a partner.** Somebody looks for the f with the real part x² + y². *How to notice:* Laplace first. Here $$u_{xx}+u_{yy} = 4$$, so there is no partner, and there is a source.
4. **Subtracting angles over a seam.** As in Example 3. *How to notice:* test with a tiny stretch. Its share must be tiny, too.
5. **The rims fit, so the map fits.** One over z takes the circle with the radius 2 to the circle with the radius ½, so one expects that the inside goes to the inside. It goes to the outside, and the middle goes to infinity. *How to notice:* take one place inside the region and see where it lands. Then find the places where w becomes infinite, and check that none of them lies in the region.
6. **Carrying over a law that is not Laplace.** Cooling with time, a ball in the ground, a plate that bends: a map in the plane does not help, or it changes the equation. *How to notice:* say the law in one sentence. "Each place has the mean of its neighbours, in a plane" is carried over. Nothing else is, without a check (Problem 10).
7. **"It keeps angles, so it keeps shapes."** Small ones, yes. A large square may turn into a lens with two corners, as in the paper below. *How to notice:* compare $$\lvert f'\rvert$$ at both ends of the shape. And look for places where f′ = 0 or where there is no f′: there even angles change.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Some questions about angles.

- (a) Two paths cross at 1 + i at an angle of 30°. At which angle do their images cross under z²? How much larger are small shapes there, and by which angle are they turned?
- (b) Two paths leave the point 0 at an angle of 30° to each other. At which angle do their images leave under z²? And under z³?
- (c) At which places does f(z) = z³ − 3z not keep angles? What does it do to them there?
- (d) At which places does eᶻ not keep angles?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The slope 2z is 2 + 2i there, and not 0. So the angle stays **30°**. The size of 2 + 2i is 2.83 and its angle 45°: small shapes become **2.83 times** as large and are turned by **45°** to the left.

(b) At 0 the slope is 0. The image of a small step h is h², with twice the angle, so **60°**. Under z³ it is h³, so **90°**.

(c) f′(z) = 3z² − 3 is 0 at **1 and −1**. Put z = 1 + h: (1 + h)³ − 3(1 + h) = −2 + 3h² + h³. The first piece of the change is 3h². So angles are **doubled**. At −1 the change is −3h² + h³, and it is the same.

(d) The slope is eᶻ, and that is never 0. **Nowhere.**

**Check.** For (c) go from 1 to the east and to the north, by 0.1: f(1.1) = −1.969, that is +0.031, and f(1 + 0.1i) = −2.03 − 0.001i, that is −0.03. Steps with 90° between them have become steps in opposite directions ✓.

**Answer:** (a) 30°, 2.83 times, turned by 45°. (b) 60° and 90°. (c) At 1 and −1, angles are doubled. (d) Nowhere.

</details>

**2.** The map $$w = \dfrac{z-i}{z+i}$$ is one of the most used maps of all.

- (a) Where do 0, 1, −1 and i go? Where does a point go that is very far away?
- (b) What becomes of the real axis? Give a reason that needs no calculation.
- (c) What becomes of the upper half of the plane? And of the lower half?
- (d) Find the way back: z as a function of w.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0 goes to −i/i = **−1**. 1 goes to $$\frac{1-i}{1+i} = \frac{(1-i)^2}{2} =$$ **−i**. −1 goes to the mirror image of that, **i**. And i goes to **0**. Far away z − i and z + i are nearly the same, so w is nearly **1**.

(b) $$\lvert w\rvert$$ is the distance from i divided by the distance from −i. For a real z both are the same. So the real axis becomes **the circle with the radius 1 round 0**. (Only the point 1 is missing. The axis reaches it at infinity.)

(c) i goes to 0, which is inside the circle. All places of the upper half are nearer to i than to −i, so $$\lvert w\rvert$$ < 1: the upper half goes to the **inside**, the lower half to the **outside**.

(d) w(z + i) = z − i, so z(w − 1) = −i − iw, and

$$z = i\,\frac{1+w}{1-w}$$

**Check.** The way back at w = −i: $$i\cdot\frac{1-i}{1+i} = i\cdot(-i) = 1$$ ✓.

**Answer:** (a) −1, −i, i, 0, and nearly 1. (b) The circle with the radius 1. (c) The inside, the outside. (d) $$z = i\,\tfrac{1+w}{1-w}$$.

</details>

**3.** Which of these are the real part of a function with a slope? If so, find the partner and the function.

- (a) x² − y² − 4y
- (b) x² + y²
- (c) $$e^{-x}\cos y$$
- (d) x³ − 3xy²
- (e) ln(x² + y²), in the plane without 0

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$u_{xx}+u_{yy} = 2-2 = 0$$ ✓. The partner needs $$v_y = u_x = 2x$$ and $$v_x = -u_y = 2y+4$$. From the first, v = 2xy + something with x alone. From the second, this something is 4x. So **v = 2xy + 4x**, and f = z² + 4iz.

(b) 2 + 2 = 4. **No.**

(c) $$u_{xx} = e^{-x}\cos y$$ and $$u_{yy} = -e^{-x}\cos y$$ ✓. It is the real part of $$e^{-z} = e^{-x}(\cos y - i\sin y)$$. The partner is $$\mathbf{-e^{-x}\sin y}$$.

(d) 6x − 6x = 0 ✓. It is the real part of z³, and the partner is **3x²y − y³**.

(e) It is 2 ln r, the real part of 2 ln z. It is harmonic. The partner is **2θ**, twice the angle, and it has a seam: after one round about 0 it has grown by 4π. In a region that does not run round 0 all is well.

**Check.** (a) at z = 1 + i: (1 + i)² + 4i(1 + i) = 2i + 4i − 4 = −4 + 6i. And u = 1 − 1 − 4 = −4, v = 2 + 4 = 6 ✓.

**Answer:** (a) z² + 4iz. (b) No. (c) $$e^{-z}$$. (d) z³. (e) 2 ln z, but the partner 2θ has a seam.

</details>

**4.** A circle has the centre 3 and the radius 2. Send it through $$w = \tfrac1z$$.

- (a) The circle cuts the real axis at two places, and there at right angles. Where do these two places go?
- (b) Why must the image be a circle again, and why does it cut the real axis at right angles? Find its centre and its radius.
- (c) Where does the old centre go? Which place goes to the new centre?
- (d) Cut the old circle upright through its centre 3. Which part of the new circle belongs to the left half, and why is it so much more than a half?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 goes to 1, and 5 goes to **0.2**.

(b) One over z turns circles that do not pass through 0 into circles. It keeps the angle, and it takes the real axis to itself. So 0.2 and 1 are the ends of a diameter: **centre 0.6, radius 0.4**.

(c) 3 goes to **1/3**, and not to 0.6. The place that goes to 0.6 is 1/0.6 = **5/3**.

(d) The left half runs from 3 + 2i over 1 to 3 − 2i. Its image runs from 0.23 − 0.15i over 1 to 0.23 + 0.15i. Seen from the new centre 0.6, that is **315 of the 360 degrees**. The left half is nearer to 0, and there the slope is large. It has the size 1/$$\lvert z\rvert^2$$, which is 1 at z = 1 and only 0.04 at z = 5. What is near 0 is enlarged, what is far away shrinks.

**Check.** Take a place on the circle that is not on the axis: 3 + 2i. It goes to $$\frac{3-2i}{13} = 0.2308-0.1538i$$. Its distance from 0.6 is √(0.3692² + 0.1538²) = 0.4 ✓.

**Answer:** (a) 1 and 0.2. (b) Centre 0.6, radius 0.4. (c) To 1/3; 5/3 goes to the new centre. (d) 315° of the 360°, the part round 1, because one over z enlarges what is near 0.

</details>

**5.** Another pipe has the radius 2, its tube the radius 9, and the middle of the pipe is shifted by 5.

- (a) How thick is the wool at the thinnest and at the thickest place?
- (b) Find p and q as in Step 5.
- (c) Find the ratio k of the two circles on the second sheet, first with p and q, then with the formula for k + 1/k.
- (d) By how many per cent does it lose more than in the middle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 9 − 5 − 2 = **2** and 9 + 5 − 2 = **12**.

(b) pq = 81, and (p − 5)(q − 5) = 4. Multiply out: 81 − 5(p + q) + 25 = 4, so p + q = 20.4. The quadratic equation t² − 20.4t + 81 = 0 has the solutions 10.2 ± √(104.04 − 81) = 10.2 ± 4.8. So **p = 5.4, q = 15**.

(c) On the tube $$\lvert w\rvert$$ = 5.4/9 = 0.6. On the pipe $$\lvert w\rvert$$ = (5.4 − 5)/2 = 0.2. So **k = 3**. With the formula: $$\frac{81+4-25}{18} = \frac{60}{18} = 3+\frac13$$ ✓.

(d) $$\frac{\ln4.5}{\ln3} = 1.369$$, so **37 per cent** more.

**Check.** p must lie inside the pipe, which runs from 3 to 7 ✓, and q outside of the tube ✓.

**Answer:** (a) 2 and 12. (b) 5.4 and 15. (c) 3. (d) 37 %.

</details>

### In the wild

**6.** Somebody has stepped on an aerial cable. In lesson 16.7 you saw such a cable: a wire in the middle, a braid round it, plastic in between. The number on the cable is proportional to the logarithm of the ratio of the two radii. This one is a thick cable from a radio mast, and 50 ohms are printed on it. The braid has the radius 5 millimetres, the wire 1.5 millimetres. Now the wire is 1.5 millimetres out of the middle.

- (a) What has a map to do with the voltage in a cable?
- (b) How many ohms has the cable at this place?
- (c) Where the number changes from 50 to Z, the part $$\frac{Z-50}{Z+50}$$ of the signal is thrown back. How much is it?
- (d) The maker allows at most 2 per cent fewer ohms. How far may the wire be out of the middle?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two circles that do not share their centre, and a quantity that depends only on ln k. It is Dara's pipe.

(a) Between wire and braid there is no charge. So the voltage obeys Laplace's equation, and it is the same all round the wire and all round the braid. The map makes the wire central.

(b) $$k+\frac1k = \frac{25+2.25-2.25}{7.5} = \frac{10}{3}$$, so k = 3. In the middle it was 5/1.5 = 3.333. Therefore Z = 50 · ln 3/ln 3.333 = **45.6 ohms**.

(c) (45.6 − 50)/(45.6 + 50) = −0.046. **4.6 per cent** of the signal come back, upside down. It is a faint echo. On an old television such an echo stood as a ghost beside the picture.

(d) ln k may fall to 0.98 · ln 3.333 = 1.1799, so k = 3.254 and k + 1/k = 3.561. Then d² = 25 + 2.25 − 7.5 · 3.561 = 0.54, and d = **0.73 millimetres**. That is quite a lot, half of the radius of the wire. *Near the middle a small shift does nearly nothing.*

**Check.** Put d = 0 into the formula: 27.25/7.5 = 3.633 = 3.333 + 0.3 ✓.

**Answer:** (b) 45.6 ohms. (c) 4.6 %. (d) 0.73 mm.

</details>

**7.** Zuri sweeps the yard. The leaves always lie in the same corner, and at the outer edge of the house there is never one. The picture shows both, seen from above. Air without whirls follows the walls.

{% include figure.html name="mp-corners" caption="Left, the wind in an inner corner of 90 degrees. Right, the wind round the outer edge of the house, where the air has 270 degrees of space." %}

- (a) The inner corner fills the angles from 0° to 90°. Show that w = z² opens it to a straight wall. How does the speed of the air depend on the distance r from the corner?
- (b) Four metres from the corner the wind has 2 metres per second. How fast is it 1 metre from the corner, and how fast 25 centimetres from it?
- (c) At the outer edge the air has the angles from 0° to 270°. Which power of z opens it to a straight wall? How does the speed depend on r now?
- (d) Four metres from the edge the wind has 2 metres per second. How fast is it at 50 centimetres, and at 6.25 centimetres?
- (e) Give the rule for a corner with the angle α. What does it say about the end of a thin slit in a metal sheet through which a current flows, where α = 360°?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A corner on the rim of a region. A power of z multiplies all angles at 0, so it can open the corner. (This is the gift of Step 4.)

(a) The wall at 0° has the angle 0° afterwards, too. The wall at 90° gets 180°. Together they are the real axis, a straight wall ✓. On the second sheet the wind has the same speed everywhere. On the first sheet it gets the factor $$\lvert f'\rvert$$ = 2r. **The speed grows in proportion to r**, and in the corner it is 0.

(b) A quarter of the distance, a quarter of the speed: **0.5 metres per second**. At 25 centimetres it is **0.125 metres per second**. What is blown in there stays there.

(c) 270° must become 180°. The exponent is 180/270 = **2/3**. The slope of $$z^{2/3}$$ has the size $$\tfrac23r^{-1/3}$$. **The speed falls with the third root of r**, so towards the edge it grows without limit.

(d) An eighth of the distance: the third root of 8 is 2, so **4 metres per second**. 6.25 centimetres is 1/64 of four metres: **8 metres per second**. No leaf stays there, and the paint goes first at the edge.

(e) The exponent is 180°/α = π/α, and the speed goes with $$r^{\pi/\alpha-1}$$. For α = 360° this is $$1/\sqrt r$$: near the end of the slit the current gets as dense as you like. There the sheet burns through first, and the slit grows. The pull in a plate with a crack grows with the same power $$1/\sqrt r$$. That is why cracks run on, and why people drill a small round hole at the end of a crack to hold it up: a round rim has no corner.

**Check.** For a straight wall α = 180°, the exponent is 1, and the speed does not depend on r ✓. In reality the speed at the edge has a limit. The air has friction, and it tears off at the edge. But the direction of the advice stays right.

**Answer:** (a) In proportion to r. (b) 0.5 and 0.125 m/s. (c) $$z^{2/3}$$, as $$r^{-1/3}$$. (d) 4 and 8 m/s. (e) $$r^{\pi/\alpha-1}$$; as $$1/\sqrt r$$, without limit.

</details>

**8.** High water. A dyke stands on sand, and its foot is 20 metres wide. The water is 3 metres deep on one side, on the other side the meadow is dry. The dyke is tight. But the water presses through the sand below it, and behind the dyke small craters open from which water and sand well up. Take the map

$$z = 10\cos w, \qquad w = u+iv$$

{% include figure.html name="mp-dyke" caption="The ground below the dyke, in a cut. The water enters the sand on the left, below the river, and comes out on the right. The lines are its ways." %}

- (a) Where does z go when w is real and runs from 0 to π? Where is z for u = 0 and v from 0 upwards, and where for u = π?
- (b) Let the pressure be measured as a height: 3 metres on the ground below the river, 0 on the meadow. Why is it 3u/π? How high is it below the middle of the dyke, and 5 metres to the left and to the right of the middle?
- (c) On the meadow at the place x > 10 the water comes up. The slope of the pressure height there is $$\frac{3}{\pi\sqrt{x^2-100}}$$. Derive it.
- (d) Sand is lifted when this slope reaches 1. On which strip of the meadow does that happen? Where do you put the sandbags?
- (e) Somebody wants to lay a tight plastic sheet over the craters. What does the map say to that?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Water in the ground runs downhill, and none is lost, so its height obeys Laplace's equation. The rim consists of pieces: two with a given height, and one, the foot of the dyke, that is tight.

(a) cos runs from 1 to −1, so z runs from **10 to −10**: that is the foot of the dyke. For u = 0, $$\cos(iv) = \cosh v$$, and z = 10 cosh v ≥ 10: the **meadow**. For u = π, z = −10 cosh v ≤ −10: the **ground below the river**.

(b) On the second sheet the region is a strip between u = 0 and u = π, with 0 on one side and 3 on the other. There the height is a straight line, 3u/π. On the tight foot v = 0 is fixed. This is a line along which the water runs, so no water goes through it ✓. Below the middle z = 0, cos u = 0, u = π/2: **1.5 metres**. At z = 5, cos u = ½, u = π/3: **1 metre**. At z = −5: **2 metres**. This water lifts the dyke from below.

(c) The slope of z with respect to w is −10 sin w. So w has, with respect to z, a slope of the size $$\frac{1}{\lvert10\sin w\rvert}$$, and $$(10\sin w)^2 = 100-(10\cos w)^2 = 100-z^2$$. For x > 10 the size is $$\frac{1}{\sqrt{x^2-100}}$$. Times 3/π, because the height is 3u/π ✓.

(d) $$\sqrt{x^2-100} \le \frac3\pi = 0.955$$, so x² ≤ 100.91 and x ≤ 10.045. **A strip of 5 centimetres, directly at the foot of the dyke.** At the foot itself the slope is without limit. That is where the craters are, and that is where the weight belongs: right against the foot, and not somewhere on the meadow.

(e) The sheet is tight. So it only makes the foot of the dyke wider, and *at its edge the slope is without limit again*. The craters move to the edge of the sheet. Right is a weight that lets the water through and holds the sand: coarse gravel on a cloth, or a ring of sandbags in which the water may rise until it presses back.

**Check.** With a foot that is twice as wide, 40 metres, the strip is √(400 + 0.91) − 20 = 0.023 metres, half as wide. So a wider dyke helps, but it does not remove the danger at the foot.

**Answer:** (a) The foot; the meadow; the ground below the river. (b) 1.5, 2 and 1 metres. (d) On a strip of 5 centimetres at the foot, there. (e) The craters move to its edge.

</details>

**9.** A family tree with 600 names does not fit on a telephone. In 1994 two researchers, John Lamping and Ramana Rao, drew such trees in a round disc. Near the middle the names are large, near the rim tiny, and whoever is tapped glides into the middle. The map behind the tap is

$$w = \frac{z-a}{1-\bar a z}$$

where a is the place that was tapped. The disc has the radius 1.

{% include figure.html name="mp-tree" caption="The same tree before and after a tap on the marked person. Nobody gets lost, and at every branching the angles stay as they are." %}

- (a) Show that $$\lvert w\rvert$$ = 1 for every z on the rim.
- (b) Somebody taps on a = 0.6. Where do these people go: the one who was in the middle, the one at 0.6, the one at 0.9, and the one at −0.6?
- (c) By which factor does the picture of the tapped person grow? By which factor does the one that was in the middle shrink?
- (d) After that somebody taps on the person who now stands at 0.5. Where did this person stand at the very beginning?
- (e) Which tap undoes the first one?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A Möbius transformation that takes the disc to itself. It has one free number, the place that shall come into the middle.

(a) On the rim $$z\bar z = 1$$. Write the denominator as $$z\bar z-\bar az = z\,(\bar z-\bar a)$$. Its size is $$\lvert z\rvert\cdot\lvert\bar z-\bar a\rvert = \lvert z-a\rvert$$, the same as the size of the numerator ✓.

(b) 0 goes to **−0.6**. 0.6 goes to **0**. 0.9 goes to 0.3/0.46 = **0.652**. −0.6 goes to −1.2/1.36 = **−0.882**.

(c) By the quotient rule $$w' = \frac{1-\lvert a\rvert^2}{(1-\bar az)^2}$$. At z = a it is $$\frac{1}{1-\lvert a\rvert^2} = \frac{1}{0.64} =$$ **1.56**. At z = 0 it is **0.64**.

(d) Go back: w(1 − 0.6z) = z − 0.6 gives $$z = \frac{w+0.6}{1+0.6w} = \frac{1.1}{1.3} =$$ **0.846**.

(e) The way back in (d) is the same map with **a = −0.6**. The person that was in the middle stands at −0.6 now. So one taps on this person, and everything is as it was.

**Check.** 0.846 under the first map: (0.846 − 0.6)/(1 − 0.508) = 0.246/0.492 = 0.5 ✓.

**Answer:** (b) To −0.6, 0, 0.652 and −0.882. (c) 1.56 and 0.64. (d) At 0.846. (e) A tap on the person who was in the middle at first, now at −0.6.

</details>

**10.** A colleague has learned this lesson and now wants to solve everything with a map. For each task say whether a map with a slope carries the solution over, and what has to be watched.

- (a) The voltage between two parallel round wires.
- (b) How warm the soil is round a hot *ball* that is buried in it.
- (c) The way of a steady electric current through a metal sheet with a round hole.
- (d) How the temperature in the wool round Dara's pipe changes during the first minutes after the heating has been switched on.
- (e) The resting temperature in a round tube with wool in which a wire gives off heat.
- (f) The height of a soap skin in a wire frame that is bent only a little.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The question is always: *in a plane, and Laplace's equation?*

(a) **Yes.** Between the wires there is no charge, and along the wires nothing changes, so a cut is enough. Watch: the region is the *outside* of two circles, and the point infinity belongs to it. One of p and q lies in each wire.

(b) **No.** A ball needs three dimensions. A cut through the ball does not have the same law, because heat also leaves the plane of the cut. Round a ball the temperature falls with 1/r and not with a logarithm.

(c) **Yes.** It is the silo again. Watch: at the sides of the hole the current is twice as dense as far away.

(d) **No, not directly.** Here $$T_t = D\,(T_{xx}+T_{yy})$$, and the bracket gets the factor $$\lvert f'\rvert^2$$. On the second sheet the law would have another D at every place.

(e) **Yes, with care.** The source gets the factor $$\lvert f'\rvert^2$$ for each square centimetre, but a wire is thin, and its total strength is kept. So: the same strength at the matching place. If the wire is not in the middle, the map of Problem 9 brings it there.

(f) **Yes.** If the skin is nearly flat, each place is at the mean height of its neighbours. If it is bent strongly, no longer.

**Check.** For (c): the speed at the side of the silo wall is $$\lvert 1-9/(3i)^2\rvert$$ = $$\lvert 1+1\rvert$$ = 2 ✓.

**Answer:** Yes: (a), (c), (e) with the same total source, (f) if it is nearly flat. No: (b), (d).

</details>

### Stretch

**11.** Five old stones stand in a field. Were they once a circle? A surveyor has their places in metres:

A = 7 + i, B = 5 + 5i, C = 2 + 6i, D = −1 − 3i, E = −3 + 2i.

- (a) Show that $$w = \frac{(z-a)(b-c)}{(z-c)(b-a)}$$ takes a to 0, b to 1 and c to infinity.
- (b) Why do a, b, c and z lie on one circle (or one line) exactly when w is real?
- (c) Calculate w for D. Is D on the circle through A, B and C?
- (d) Calculate w for E. By how much does E stand off the circle? Use the slope of the map.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At z = a the numerator is 0. At z = b numerator and denominator are (b − a)(b − c), up to the order of the factors, so w = 1. At z = c the denominator is 0.

(b) A Möbius transformation takes the circle through a, b, c to a circle or a line through 0, 1 and infinity. A circle does not reach infinity. So it is the line through 0 and 1, the real axis. If z is on the circle, w is on the real axis. And the way back is a Möbius transformation as well, so if w is real, z is on the circle.

(c) z − a = −8 − 4i, z − c = −3 − 9i, b − c = 3 − i, b − a = −2 + 4i.

$$\begin{aligned} w &= \frac{(-8-4i)(3-i)}{(-3-9i)(-2+4i)} \\[8pt] &= \frac{-28-4i}{42+6i} = -\frac23 \end{aligned}$$

It is real. **D is on the circle.**

(d) z − a = −10 + i and z − c = −5 − 4i:

$$\begin{aligned} w &= \frac{(-10+i)(3-i)}{(-5-4i)(-2+4i)} \\[8pt] &= \frac{-29+13i}{26-12i} \\[8pt] &= -1.110-0.012i \end{aligned}$$

Not real, but nearly. The real axis is 0.012 away on the second sheet. A small distance there is $$\lvert w'\rvert$$ times the one in the field. By the quotient rule

$$\begin{aligned} \lvert w'\rvert &= \frac{\lvert a-c\rvert\,\lvert b-c\rvert}{\lvert b-a\rvert\,\lvert z-c\rvert^2} \\[8pt] &= \frac{7.07\cdot3.16}{4.47\cdot41} = 0.122 \end{aligned}$$

So E stands 0.012/0.122 = **0.1 metres** off the circle. In four thousand years a stone may do that.

**Check.** The circle has the centre 2 + i and the radius 5: A is 5 away, B is $$\lvert 3+4i\rvert$$ = 5, C is 5, D is $$\lvert -3-4i\rvert$$ = 5 ✓. And E is $$\lvert -5+i\rvert$$ = √26 = 5.099 ✓, 10 centimetres too far. *The four numbers of a circle were never needed.*

**Answer:** (c) w = −2/3, yes. (d) w = −1.110 − 0.012i, about 10 centimetres.

</details>

**12.** A beetle sits on a round table. It runs about without any aim, a little in this direction, a little in that, until it falls off the edge. One half of the edge faces the window. The beetle starts on the straight line from the middle towards the window, at 60 % of the way from the middle to the edge. What is the chance that it falls off on the window side?

- (a) Let P(z) be this chance for a start at z. Why does P obey Laplace's equation, and which values does it have on the edge?
- (b) How large is P in the middle? And how large would it be in the middle for an arc that is a part s of the edge?
- (c) Let the table have the radius 1 and the window side reach from −i over 1 to i. Use the map of Problem 9 to bring the beetle into the middle. Where do i and −i go?
- (d) Which chance does this give? And for a start at 90 % of the way?
- (e) A round plate is kept at 1 degree on one half of its rim and at 0 degrees on the other. What do you know about it now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From z the beetle goes a small step in some direction, and all directions are equally likely. After that its chance is P of the new place. So P(z) is the mean of P over the places around it. That is Laplace's equation (lesson 16.3). On the window side P = 1, on the other side P = 0.

(b) In the middle all directions are alike, so P = **½**, and for an arc it is the part **s**.

(c) $$w(i) = \frac{i-0.6}{1-0.6i} = \frac{(i-0.6)(1+0.6i)}{1.36} = \frac{-1.2+0.64i}{1.36}$$

This is **−0.882 + 0.471i**, or (−15 + 8i)/17. And −i goes to the mirror image, −0.882 − 0.471i.

(d) The angle of w(i) is 180° − arctan(8/15) = 151.9°. The window side now reaches from −151.9° to 151.9°, that is 303.9° of 360°: **84.4 per cent**. For 0.9: $$w(i) = \frac{-1.8+0.19i}{1.81}$$, with the angle 174.0°, so **96.7 per cent**.

(e) Temperature and chance obey the same law and have the same values on the rim. So they are the same function: at 60 % of the way towards the warm half it is **0.844 degrees**. *Whoever has solved one has solved the other.* The program below turns this round and measures temperatures with beetles.

**Check.** For a = 0, w(i) = i, the angle is 90°, and 180/360 = ½ ✓. For a near 1 the chance goes to 1 ✓.

**Answer:** (b) ½ and s. (c) To (−15 ± 8i)/17. (d) 84.4 % and 96.7 %. (e) The temperature at each place.

</details>

**13.** The fingerprint of a ring.

- (a) A map with a slope takes the ring 1 < $$\lvert z\rvert$$ < k to the ring 1 < $$\lvert w\rvert$$ < K, one to one, inner rim to inner rim and outer to outer. Let the inner rims have the temperature 1 and the outer ones 0. Compare the total heat, and show that K = k.
- (b) Three pipes: radius 2 in a tube of 5, shifted by 2. Radius 5 in 18, shifted by 7. Radius 3 in 14, shifted by 10. Which two can be turned into each other by a map?
- (c) A small shift d changes ln k only a little. Show that $$\ln k \approx \ln\frac Rr - \frac{d^2}{R^2-r^2}$$. (Hint: how does k + 1/k change when ln k changes a little?)
- (d) Dara wants to lift the pipe back and asks how exact one has to be. How far may it be out of the middle if the loss may be 5 % larger than the smallest one? Use (c), and compare with the exact formula.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The map carries the temperature over, and it keeps the total heat, because v is carried along. On the first sheet the heat is 2πK₀/ln k (with K₀ for the material), on the second 2πK₀/ln K. They are equal, so ln k = ln K. *A ring can be bent, but its number stays.* A thin ring does not become a thick one.

(b) The first has k + 1/k = 2.5, k = 2. The second: $$\frac{324+25-49}{90} = \frac{300}{90}$$, k = 3. The third: $$\frac{196+9-100}{42} = 2.5$$, k = 2. So **the first and the third**. The fingerprints agree, and both can be taken to the same ring.

(c) Let s = ln k. Then k + 1/k = $$e^s+e^{-s}$$, and its slope is $$e^s-e^{-s} = k-\frac1k$$. In the middle k = R/r, and k − 1/k = $$\frac{R^2-r^2}{Rr}$$. The shift lowers the sum k + 1/k by $$\frac{d^2}{Rr}$$. So ln k falls by

$$\frac{d^2}{Rr}\cdot\frac{Rr}{R^2-r^2} = \frac{d^2}{R^2-r^2}$$

(d) ln k may fall from 0.9163 to 0.9163/1.05 = 0.8727, that is by 0.0436. So d² = 21 · 0.0436 = 0.916 and d = **0.96 centimetres**. The exact formula: k = 2.393, k + 1/k = 2.811, d² = 29 − 28.11 = 0.89, d = **0.94 centimetres**. *Nine millimetres are good enough, a whole centimetre is just too much (5.7 %).* The loss begins like a parabola: a small shift costs almost nothing, and that is why nobody noticed for forty years.

**Check.** For d = 2 the rule gives ln k = 0.916 − 0.190 = 0.726, the truth is 0.693. For large shifts the rule is too kind.

**Answer:** (b) The first and the third. (d) 0.96 cm by the rule, 0.94 cm exactly.

</details>

## In a paper

Bart de Smit, "The Droste-effect and the exponential transform", *Bridges 2005: Renaissance Banff*, pages 169 to 178.

**The task.** On a tin of cocoa of the firm Droste a nurse carries a tray with a tin of cocoa, and on this tin is a nurse. A picture that contains itself is called a *Droste picture* in the Netherlands. In 1956 M. C. Escher drew one that is twisted: walk once round its middle, and you arrive one picture deeper (lesson 7.11, Problem 12). De Smit explains the mathematics of this to people who know nothing of complex numbers, and shows that it works with every such picture. His own example is a cruise ship with a swimming pool, and in the pool floats a toy ship that is the cruise ship.

**The idea.** De Smit counts what belongs to such a picture: "only the scaling factor and the center remain as 'intrinsic properties'". Take the logarithm about the centre. An enlargement becomes a shift to the side, a turn becomes a shift upwards. So the picture becomes a **wallpaper**, which repeats in two directions. Now roll the wallpaper up again. But nobody forces you to roll it straight. *Roll it up slantwise, so that one repeat upwards and one repeat to the side together make one round.* That is the twist.

All three steps are maps with a slope: a logarithm, a multiplication by a number α, an exponential. De Smit says why this matters: "This property makes conformal maps especially suitable for manipulating images because details are preserved." No portrait on the way gets a wry face.

{% include figure.html name="mp-droste" caption="Left, a picture that contains itself, 16 times smaller. Middle, its logarithm: a wallpaper. The dashed arrow is one repeat to the side together with one round. Right, the wallpaper rolled up along this arrow. Follow the outer frame once round, and you are one frame deeper." %}

And with this the promise of the last lesson is kept. There the power 1 + ½i had a seam: after one round its value had shrunk to $$e^{-\pi} = 0.043$$. Now use this power to *ask*. Each place w of an empty sheet takes the colour that the old picture has at the place $$w^{1+0.5i}$$. After one round it asks at a place that is 23.1 times nearer to the centre. *If the picture contains itself, 23.1 times smaller, the colour there is the same.* The seam is still there, and nobody can see it. (Whoever wants to carry the picture along, and not to ask, needs the way back, the power 1/(1 + ½i).)

**Count along.** The ship contains itself about 227 times smaller. How wide is one repeat of the wallpaper, and what does the twist do? With L = ln 227 = 5.425 the wallpaper repeats after 5.425 to the side and after 2π = 6.283 upwards. The slanted arrow $$2\pi i+L$$ must become $$2\pi i$$, so

$$\alpha = \frac{2\pi i}{2\pi i+L} = \frac{1}{1-\frac{iL}{2\pi}} = \frac{1}{1-0.863i}$$

The other repeat, L, is still a repeat. It goes to

$$\begin{aligned} \alpha L &= \frac{5.425\,(1+0.863i)}{1+0.745} \\[8pt] &= 3.108+2.6835i \end{aligned}$$

The exponential makes of it an enlargement by $$e^{3.108} = 22.4$$ and a turn by 2.6835 radians, 153.8°. The paper says that the twisted ship has a symmetry which "is a rotation by 154 degrees and scaling by a factor of about 22" ✓.

**Work it.** Now the nurse. De Smit measures on the tin that "this factor is about 6.5". Twist her, too. How much does the picture repeat itself now, and by which angle is it turned?

<details class="check" markdown="1">
<summary>Solution</summary>

L = ln 6.5 = 1.872, and L/2π = 0.2979. The square of this is 0.0888.

$$\begin{aligned} \alpha L &= \frac{1.872\,(1+0.2979i)}{1.0888} \\[8pt] &= 1.719+0.512i \end{aligned}$$

$$e^{1.719} = 5.58$$, and 0.512 radians are **29.3°**. So the twisted nurse contains herself 5.58 times smaller and turned by 29.3°.

**Check.** One round and one repeat together must close: α(L + 2πi) = 2πi. Here α = (1 + 0.2979i)/1.0888 = 0.918 + 0.274i. The real part is 0.918 · 1.872 − 0.274 · 6.283 = 0.00 ✓, the imaginary part 0.274 · 1.872 + 0.918 · 6.283 = 6.28 ✓.

**Answer:** 5.58 times smaller, turned by 29.3°.

</details>

**What came out.** A picture for the exhibition, a film in which the ship twists slowly, and a recipe for everybody. Note *how* the computer colours the new picture. De Smit takes care to name two ways. In a **pull-back** each point of the new sheet asks where it goes on the old one, and takes the colour from there. That always works. In a **push-forward** the colours are carried along, and "it does not accept all pictures": if two places land on the same point, they must have the same colour. When the wallpaper is rolled up along the slanted arrow, both ends of the arrow land on the same point, and this is why the arrow must be a repeat of the pattern.

**Read closely.** Three things.

*The tile.* In the paper a square tile that looks the same after half a turn is pushed through z². "Since the transformation is conformal and the angles in the tile are 90 degrees, the push-forward is a 2-gon with 90 degree angles." A figure with *two* corners of 90 degrees? Calculate it, with the corners ±1 ± i. The corners 1 + i and −1 − i both go to 2i, the other two to −2i. The side from 1 − i to 1 + i, z = 1 + iy, goes to 1 − y² + 2iy: a parabola. And at the corners the slope is 2z, not 0, so the right angles stay. It is a lens of two parabolas.

{% include figure.html name="mp-tile" caption="A tile that looks the same after half a turn, and what z² makes of it: a lens with two corners of 90 degrees. The mark is on the tile twice, and in the lens once." %}

But one angle does not stay: the one in the middle, where the slope is 0. Did the paper overlook that? No. Two pages earlier it says that squaring is a conformal map "on the entire plane without the center of the circle". *Read what is taken out.*

*The rolled carpet.* To explain the push-forward the author lets you roll up a carpet and look into the tube. The lines round the tube become circles. Then comes the sentence: "This process does not really produce a conformal transformation". Why not? Hold the tube, with the radius 1, before your eye. A line at the depth t is seen as a circle with the radius 1/t. A small square of the carpet with the side s, at the depth t, is seen with the width s/t. Its height is what 1/t loses on the way from t to t + s, about s/t². So it is t times as wide as high. At the depth 1 it is a square, at the depth 4 a strip. The exponential takes $$e^{-t}$$ in place of 1/t. There width and height are both $$s\,e^{-t}$$, at every depth.

{% include figure.html name="mp-tube" caption="A chessboard carpet, rolled up. Left, as you see it in the tube: further in, the squares become flat. Right, with the exponential: they stay squares." %}

*"No more than one way."* The paper says of conformal maps: "if you know what a conformal transformation does on a small section of the image, then there can be no more than one way to continue this transformation." That is a strong sentence, and it is true; a later lesson of this stage explains why. But read it slowly. It does not say that there *is* a way. And the way may matter: continue the logarithm from 1 round the point 0 and back to 1, and it comes home with another value.

**Four things for a reader.**

- "Intrinsic" is a useful word. Ask of every picture in a paper what would still be true if it were drawn differently. Here two numbers are left: a centre and a factor.
- Recalculate one number that is given in passing. The 154 degrees need one line, and after that you know that you have understood α.
- An author who writes "does not really" has noticed something. Find out what.
- A paper without formulas can be exact. This one is, because each step says which map it is and in which direction it is used.

## In code

Optional. Nothing later depends on it.

Is the answer of Step 6 right? A second opinion should come from somebody who knows nothing of maps. By Problem 12 a temperature is a chance: let beetles run about in the wool without any aim, and count how many reach the pipe before they reach the tube. The program need not follow them step by step. *In a round piece of wool a beetle that starts in the middle leaves at every place of the rim with the same chance.* So take the largest circle round the beetle that touches nothing, and put it on a random place of this circle.

```python
"""Moves a sunk pipe into the middle, and lets beetles check the answer."""
import cmath
import math
import random


def middle(R, r, d):
    """The points p and q, and the ratio k, for a pipe that is shifted by d."""
    total = (R * R + d * d - r * r) / d
    p = (total - math.sqrt(total * total - 4 * R * R)) / 2
    return p, R * R / p, p * r / (R * (p - d))


def walk(z, room, rng, near=1e-4):
    """Run without any aim until a rim is reached.

    room(z) is the distance to the nearest rim. Inside a circle of this size
    nothing can happen, so jump straight to a random place on it.
    """
    while (size := room(z)) > near:
        z += size * cmath.exp(2j * math.pi * rng.random())
    return z


if __name__ == "__main__":
    R, r = 5, 2
    print("shift   p      q       k     loss, compared with the middle")
    for d in (0.5, 1, 2, 2.8):
        p, q, k = middle(R, r, d)
        print(f"{d:4.1f} {p:6.3f} {q:7.3f} {k:6.3f} {math.log(R / r) / math.log(k):7.2f}")

    d = 2
    p, q, k = middle(R, r, d)
    rng = random.Random(1802)
    runs = 10_000

    def room(z):
        return min(R - abs(z), abs(z - d) - r)

    print()
    print("place      by the map   by 10,000 beetles")
    for z in (4.5, -2.5, 2 + 3j):
        size = abs((z - p) / (z - q))
        by_map = 20 + 40 * math.log(p / R / size) / math.log(k)
        hot = sum(abs(walk(z, room, rng) - d) < r + 0.01 for _ in range(runs))
        print(f"{complex(z):<9.3g}   {by_map:6.1f}      {20 + 40 * hot / runs:6.1f}")
```

It prints:

```text
shift   p      q       k     loss, compared with the middle
 0.5  0.597  41.903  2.470    1.01
 1.0  1.202  20.798  2.380    1.06
 2.0  2.500  10.000  2.000    1.32
 2.8  3.916   6.384  1.403    2.70

place      by the map   by 10,000 beetles
4.5+0j        38.4        38.3
-2.5+0j       32.9        33.2
2+3j          39.6        40.0
```

In the first table the loss hardly moves up to a shift of 1, and at 2.8, with 2 millimetres of wool left, it is 2.7 times as large. In the second table the beetles agree with the map. With 10,000 of them, one half of a degree is what chance alone may do (lesson 14.10). *The function `walk` does not know which shape the wool has. It only asks how far away the nearest rim is.* Give it another `room`, for a square box or for three pipes, and it still works, where no simple map is known. The map gives the answer at once, exactly, and shows how it depends on the shift. The beetles are slow, rough and fit everywhere.

**Your turn.** Use `walk` for the beetle on the round table of Problem 12, and compare with the map: for the starts 0.6 and 0.9, for 0.6i, and for −0.3 + 0.5i. Guess the third one first.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def chance(a):
    """The part of the rim that the window side fills, seen from a."""
    w = [(z - a) / (1 - a.conjugate() * z) for z in (-1j, 1j)]
    return (cmath.phase(w[1] / w[0]) % (2 * math.pi)) / (2 * math.pi)


print("start        by the map   by 10,000 beetles")
rng = random.Random(1802)
for a in (0.6 + 0j, 0.9 + 0j, 0.6j, -0.3 + 0.5j):
    ends = [walk(a, lambda z: 1 - abs(z), rng) for _ in range(10_000)]
    seen = sum(z.real > 0 for z in ends) / 10_000
    print(f"{a:<11.2g}     {chance(a):.3f}          {seen:.3f}")
```

```text
start        by the map   by 10,000 beetles
0.6+0j          0.844          0.845
0.9+0j          0.967          0.965
0+0.6j          0.500          0.499
-0.3+0.5j       0.265          0.262
```

The start 0.6i lies on the line between the two halves. By symmetry the chance is one half, and it is. For the last start the angle has to be taken from −i to i on the right side; the remainder after whole rounds (`%`) sees to that. It is the seam of Example 3, and the program must know where it runs.

</details>
