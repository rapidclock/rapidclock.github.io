---
title: "The Unit Circle"
description: "Sine and cosine for every angle, as the two coordinates of a point that goes round a circle of radius 1. You learn to give the sign from the quarter of the circle and the size from the reference angle, to read the symmetries as mirror images, to know the exact values at the special angles, and to find the second angle that a calculator does not show."
level: Intermediate
time: 130 min
math: true
prereqs:
  - /math/trigonometry/right-triangles/
  - /math/trigonometry/angles-and-radians/
next:
  - /math/trigonometry/sine-waves/
---

## The problem

A big wheel at a fairground has a radius of 50 m. Its axle is 55 m above the ground, and one turn takes 30 minutes, so a cabin moves through 12° every minute. Start the clock when a cabin is level with the axle and on its way up. Where is the cabin after 4 minutes, after 11 minutes and after 20 minutes?

After 4 minutes it has turned through 48°. The spoke to the cabin, the level line through the axle and the upright line under the cabin make a right triangle with the hypotenuse 50 m, and lesson 6.2 does the rest: the cabin is $$50 \cdot \sin 48^\circ = 37.2$$ m above the axle and $$50 \cdot \cos 48^\circ = 33.5$$ m to the side of it.

After 11 minutes it has turned through 132°. No right triangle has an angle of 132°. So you draw again. The cabin is past the top, and its spoke makes $$180^\circ - 132^\circ = 48^\circ$$ with the level line on the other side. The triangle gives 37.2 m and 33.5 m once more, and you add in words that the 33.5 m are now to the left.

After 20 minutes it has turned through 240°. A third drawing: the spoke points down and to the left, $$240^\circ - 180^\circ = 60^\circ$$ below the level line. The triangle gives 43.3 m and 25.0 m, and you add in words: below the axle, and to the left.

{% include figure.html name="uc-wheel" caption="The cabin after 4, 11 and 20 minutes. Each position needs its own triangle, and the words left and below have to be added by hand." %}

Three moments took three drawings and three decisions about left, right, above and below. A program that draws the wheel, or a formula for the height at any time, cannot work like that. It needs one rule that takes the angle 132° or 240°, or 1,000° after many turns, and gives the position with the right signs.

**What are the sine and the cosine of an angle beyond 90°, and how do you find them?**

## Building the idea

### Step 1: A point that goes round

Take the simplest wheel: a circle of radius 1 with its centre at the origin of a coordinate system. It is called the **unit circle**. A point starts at $$(1, 0)$$, on the right, and moves along the circle.

An angle θ tells the point how far to go. The agreement is the same everywhere in mathematics:

- the angle is measured from the positive x-axis;
- a positive angle turns counter-clockwise, and a negative angle turns clockwise;
- an angle may be larger than a full turn. The point then goes round more than once.

Call the point that is reached $$P(\theta)$$. Every angle has exactly one point. A point has many angles: 240°, 600° and −120° all end at the same place, because they differ by full turns.

### Step 2: Cosine and sine are the two coordinates

Here is the definition that this lesson is about.

$$\begin{aligned} \cos\theta &= \text{the x-coordinate of } P(\theta) \\[4pt] \sin\theta &= \text{the y-coordinate of } P(\theta) \end{aligned}$$

{% include figure.html name="uc-define" caption="The point that belongs to the angle θ on the unit circle. Its x-coordinate is the cosine and its y-coordinate is the sine. On the right, the same for an angle beyond 90°: the x-coordinate is negative." %}

For an angle between 0° and 90° this is the old definition. Drop a line from the point straight down to the x-axis. It makes a right triangle with the hypotenuse 1, the radius. Its level side is x and its upright side is y. By lesson 6.2 the cosine is adjacent by hypotenuse, $$\tfrac{x}{1} = x$$, and the sine is opposite by hypotenuse, $$\tfrac{y}{1} = y$$. Nothing that you learned there changes.

For every other angle the definition is new, and it needs no triangle. The point is somewhere on the circle, it has two coordinates, and those are the cosine and the sine. A coordinate can be negative, and so the signs come by themselves.

On a circle of radius r every length is r times as large, by the enlargement of lesson 6.2. So the point at the angle θ on a circle of radius r around the origin is

$$(r \cos\theta,\; r \sin\theta)$$

That one line is the rule that the wheel was missing.

### Step 3: The four points on the axes

Four angles can be read off without any work, because their points lie on the axes.

| Angle | 0° | 90° | 180° | 270° | 360° |
| --- | --- | --- | --- | --- | --- |
| Point | (1, 0) | (0, 1) | (−1, 0) | (0, −1) | (1, 0) |
| cos | 1 | 0 | −1 | 0 | 1 |
| sin | 0 | 1 | 0 | −1 | 0 |

A triangle could not give these. At 90° the triangle of lesson 6.2 has folded flat into a line. On the circle there is nothing special about that angle: the point is at the top.

The table shows the range as well. No point of the unit circle is further than 1 from either axis, so **sine and cosine always lie between −1 and 1**, and they reach both ends.

### Step 4: The sign comes from the quarter

The axes cut the plane into four quarters, the **quadrants**. They are numbered counter-clockwise, starting at the upper right. The signs of the coordinates in each are known from any map.

| Quadrant | Angles | cos (x) | sin (y) |
| --- | --- | --- | --- |
| first | 0° to 90° | + | + |
| second | 90° to 180° | − | + |
| third | 180° to 270° | − | − |
| fourth | 270° to 360° | + | − |

There is nothing to memorise in this table. The cosine is an x-coordinate, so it is positive on the right half of the circle and negative on the left half. The sine is a y-coordinate, so it is positive on the upper half and negative on the lower half.

### Step 5: The size comes from the reference angle

Look at the point for 150°. It sits in the second quadrant, as far above the x-axis and as far from the y-axis as the point for 30°. The two are mirror images in the y-axis. So the coordinates of the point for 150° have the same sizes as those for 30°, and only the signs differ.

The **reference angle** of an angle is the acute angle between its radius and the x-axis. For 150° it is $$180^\circ - 150^\circ = 30^\circ$$.

{% include figure.html name="uc-signs" caption="Three angles and their reference angles, drawn in colour. The reference angle is always measured to the x-axis, the nearer half of it, and never to the y-axis." %}

That gives a method of two moves for any angle.

1. **Sign.** In which quadrant is the point? Read off the signs of x and y.
2. **Size.** What is the reference angle? Take its sine and cosine as in lesson 6.2.

| Angle | Quadrant | Reference angle | cos | sin |
| --- | --- | --- | --- | --- |
| 150° | second | 180° − 150° = 30° | −cos 30° = −0.866 | sin 30° = 0.5 |
| 240° | third | 240° − 180° = 60° | −cos 60° = −0.5 | −sin 60° = −0.866 |
| 315° | fourth | 360° − 315° = 45° | cos 45° = 0.707 | −sin 45° = −0.707 |

The wheel after 20 minutes is the second row. The cabin at 240° is at

$$(50 \cdot (-0.5),\; 50 \cdot (-0.866)) = (-25.0, -43.3)$$

To the left and below, with no words needed.

An angle outside 0° to 360° is first brought into that range by adding or taking away full turns: 1,000° is $$1{,}000^\circ - 720^\circ = 280^\circ$$, and −130° is $$-130^\circ + 360^\circ = 230^\circ$$.

### Step 6: Symmetries are mirror images

Draw the point for an angle θ, and with it the three points that you get by mirroring in the axes. The four points are the corners of a rectangle. They have the same coordinates up to the signs.

{% include figure.html name="uc-mirror" caption="A point and its three mirror images. The four angles share one reference angle, and their sines and cosines differ only in sign." %}

Each mirror image belongs to an angle, and so each gives a rule that holds for every θ.

| New angle | What it does to the point | cos | sin |
| --- | --- | --- | --- |
| −θ | mirror in the x-axis | cos θ | −sin θ |
| 180° − θ | mirror in the y-axis | −cos θ | sin θ |
| θ + 180° | half a turn | −cos θ | −sin θ |
| θ + 360° | a full turn | cos θ | sin θ |
| 90° − θ | mirror in the diagonal, x and y swap | sin θ | cos θ |
| θ + 90° | a quarter turn | −sin θ | cos θ |

The first four are the rectangle. The fifth is the complement rule of lesson 6.2, which now holds for every angle. The last one says that a quarter turn moves the point $$(x, y)$$ to $$(-y, x)$$. "Where the formula comes from", below, shows why.

Do not learn the table by heart. Draw a small circle, mark a point at about 30° and its image, and read the signs from the sketch. That takes five seconds, and it does not fail under pressure.

The row for a full turn has a name. A function that repeats after a fixed step is **periodic**, and the smallest such step is its **period**. Sine and cosine have the period 360°. Lesson 6.4 lives on that.

### Step 7: The special angles all the way round

Lesson 6.2 found exact values for 30°, 45° and 60°. With the two moves of Step 5 they give exact values for sixteen angles of the full turn.

{% include figure.html name="uc-special" caption="The sixteen special angles. The coordinates are written out in the first quadrant. Every other point is a mirror image of one of those." %}

| Angle | 0° | 30° | 45° | 60° | 90° | 120° | 135° | 150° | 180° |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Radians | 0 | π/6 | π/4 | π/3 | π/2 | 2π/3 | 3π/4 | 5π/6 | π |
| cos | 1 | √3/2 | √2/2 | 1/2 | 0 | −1/2 | −√2/2 | −√3/2 | −1 |
| sin | 0 | 1/2 | √2/2 | √3/2 | 1 | √3/2 | √2/2 | 1/2 | 0 |

The lower half of the circle has the same cosines and the opposite sines, by the mirror in the x-axis. Here $$\tfrac{\sqrt 2}{2}$$ is the $$\tfrac{1}{\sqrt 2}$$ of lesson 6.2 in another form, about 0.707, and $$\tfrac{\sqrt 3}{2}$$ is about 0.866.

Only three sizes ever appear: 0.5, 0.707 and 0.866, with 0 and 1 at the axes. There is a pattern that rebuilds the first row of sines:

$$\begin{aligned} &\sin 0^\circ,\ \sin 30^\circ,\ \sin 45^\circ,\ \sin 60^\circ,\ \sin 90^\circ \; \\[4pt] &\quad =\; \frac{\sqrt 0}{2},\ \frac{\sqrt 1}{2},\ \frac{\sqrt 2}{2},\ \frac{\sqrt 3}{2},\ \frac{\sqrt 4}{2} \end{aligned}$$

The cosines are the same list backwards.

### Step 8: The angle as a length on the circle

Lesson 6.1 measured an angle in radians: the arc divided by the radius. On the unit circle the radius is 1, so the angle in radians is the length of the arc itself. That gives a second way to read $$P(\theta)$$: start at $$(1, 0)$$ and walk the distance θ along the circle, counter-clockwise.

{% include figure.html name="uc-wrap" caption="The number line wound around the unit circle. The numbers 1 to 6 are lengths of arc from the point (1, 0). A full turn has the length 2π, about 6.28." %}

Now the input of sine and cosine is a plain number, with no degree sign and no triangle in sight. That is how they appear in almost every formula from here on: $$\sin t$$ with a time t, $$\cos(2\pi x)$$ with a position x. The number 2 is an arc of length 2, which is 114.6°, in the second quadrant:

$$\sin 2 = 0.909 \qquad\qquad \cos 2 = -0.416$$

**When an angle has no degree sign, it is in radians.** The sine of 2° is 0.035, a different number. A calculator in the wrong mode gives one for the other and does not warn you.

### Step 9: One value, two angles

Go the other way. The sine of an angle is 0.5. What is the angle?

The sine is the height of the point. Draw the level line at the height 0.5. It cuts the circle twice: on the right at 30°, and on the left at $$180^\circ - 30^\circ = 150^\circ$$. Both angles have the sine 0.5, and with full turns added there are endlessly many more.

A calculator shows one of them. The key $$\sin^{-1}$$ always answers with an angle between −90° and 90°, on the right half of the circle, and the key $$\cos^{-1}$$ with an angle between 0° and 180°, on the upper half. The other angle is yours to find, with the mirror images of Step 6:

- the second angle with the same sine is $$180^\circ - \theta$$;
- the second angle with the same cosine is $$-\theta$$, which is the same point as $$360^\circ - \theta$$.

Which of the two is wanted, or both, is decided by the problem and never by the calculator. Lesson 6.6 takes up the inverse functions in full, and lesson 6.9 solves equations of this kind.

## Where the formula comes from

**Sine squared plus cosine squared is 1, for every angle.** The point $$(\cos\theta, \sin\theta)$$ lies on the unit circle, so its distance from the origin is 1. By Pythagoras' theorem that distance is $$\sqrt{x^2 + y^2}$$. So

$$\cos^2\theta + \sin^2\theta = 1$$

Lesson 6.2 proved this for acute angles from a triangle. Here it is the statement that the point is on the circle, and it holds all the way round.

**Why the reference angle works.** Mirroring in the y-axis sends a point $$(x, y)$$ to $$(-x, y)$$. It sends the radius at the angle θ, measured from the positive x-axis, to the radius that makes the same angle with the negative x-axis. That radius is at $$180^\circ - \theta$$. So $$P(180^\circ - \theta) = (-\cos\theta, \sin\theta)$$. The mirror in the x-axis sends $$(x, y)$$ to $$(x, -y)$$ and the angle θ to −θ. Half a turn is both mirrors, one after the other. Every angle is reached from an acute one by these moves, and none of them changes the size of a coordinate.

**Why a quarter turn sends (x, y) to (−y, x).** Take the right triangle under the point $$P(\theta)$$, with the level side x and the upright side y, and turn the whole picture by 90° counter-clockwise around the origin. The level side now stands upright and has the length x. The upright side now lies level, pointing to the left, with the length y. So the turned point is y to the left and x up: it is $$(-y, x)$$. In the other quarters x or y is negative, and nothing changes. The quarter turn carries the direction "right" to "up" and the direction "up" to "left". So a step of x to the right becomes a step of x up, and a step of y up becomes a step of y to the left, and a negative step goes the opposite way before the turn and after it. In symbols,

$$\begin{aligned} &\cos(\theta + 90^\circ) = -\sin\theta \\[4pt] &\sin(\theta + 90^\circ) = \cos\theta \end{aligned}$$

**Why 90° − θ swaps x and y.** The angle $$90^\circ - \theta$$ is the angle −θ followed by a quarter turn. The point of −θ is $$(x, -y)$$. The quarter turn sends it to $$(-(-y), x)$$, which is $$(y, x)$$. So the complement rule of lesson 6.2 holds for every angle.

**The tangent on the circle.** Lesson 6.2 found $$\tan\theta = \tfrac{\sin\theta}{\cos\theta}$$. On the circle that is $$\tfrac{y}{x}$$, rise by run: the slope of the line from the origin through the point. Take this as the definition for every angle. It has no value at 90° and at 270°, where x is 0 and the line is vertical. Lesson 6.5 is about the tangent.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw the circle. Cosine is across and sine is up. The sign is the sign of the coordinate in that quarter, and the size is that of the reference angle, measured to the x-axis. For a symmetry rule, mark a point near 30° and its image, and read off what happened to x and y.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The wheel, three minutes before the end of the turn

Where is the cabin of the opening after 27 minutes, and how high is it above the ground? Then give one formula for its height at any time.

**Asked.** The position of the cabin relative to the axle and its height above the ground at 27 minutes, and the height after t minutes.

**Plan.** The angle is 12° for each minute. The cabin is the point at that angle on a circle of radius 50 m around the axle, so its position is $$(50 \cos\theta, 50 \sin\theta)$$. Find the sign from the quadrant and the size from the reference angle. The axle is 55 m up.

**Work.** The angle is $$27 \cdot 12^\circ = 324^\circ$$. That is in the fourth quadrant: x is positive and y is negative. The reference angle is $$360^\circ - 324^\circ = 36^\circ$$.

$$\begin{aligned} &\cos 324^\circ = \cos 36^\circ = 0.809 \\[4pt] &\sin 324^\circ = -\sin 36^\circ = -0.588 \end{aligned}$$

$$\begin{aligned} &x = 50 \cdot 0.809 = 40.5 \text{ m} \\[4pt] &y = 50 \cdot (-0.588) = -29.4 \text{ m} \end{aligned}$$

The cabin is 40.5 m to the right of the axle and 29.4 m below it. Its height above the ground is $$55 - 29.4 = 25.6$$ m.

For any time t in minutes the angle is $$12^\circ \cdot t$$, and the height in metres is

$$h(t) = 55 + 50 \cdot \sin(12^\circ \cdot t)$$

**Close.** Does the position make sense? At 27 minutes the cabin is three minutes short of a full turn. It is coming up again on the right, a little below the level of the axle. Right and below: the signs agree. The formula gives 92.2 m at 4 minutes and 92.2 m at 11 minutes. The two angles, 48° and 132°, are mirror images in the y-axis, so the heights must be equal. And a wrong mode would show here: $$\sin 324$$ in radians is −0.404.

**Answer:** 40.5 m to the right of the axle and 29.4 m below it, 25.6 m above the ground. The height after t minutes is $$55 + 50 \sin(12^\circ \cdot t)$$ metres.

### Example 2: A course on a chart

A ship leaves port and sails 120 km on the bearing 220°. A **bearing** is the angle that sailors and pilots use: it is measured from north, clockwise, and it is written with three digits, so that 70° is 070°. How far south and how far west of the port is the ship?

**Asked.** The position of the ship, with east as the x-direction and north as the y-direction.

**Plan.** The unit circle measures from east, counter-clockwise. The bearing measures from north, clockwise. So first turn the bearing into an angle of the usual kind. North is at 90°, and the bearing goes backwards from there, so $$\theta = 90^\circ - \text{bearing}$$. Then the position is $$(120 \cos\theta, 120 \sin\theta)$$.

{% include figure.html name="uc-bearing" caption="The same direction measured in two ways. The bearing 220° runs clockwise from north. The angle −130° runs clockwise from east." %}

**Work.**

$$\theta = 90^\circ - 220^\circ = -130^\circ$$

Your move: find the quadrant, the reference angle and the two coordinates. Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

The angle −130° ends where $$-130^\circ + 360^\circ = 230^\circ$$ ends: in the third quadrant, where both coordinates are negative. The reference angle is $$230^\circ - 180^\circ = 50^\circ$$.

$$\begin{aligned} x &= 120 \cdot (-\cos 50^\circ) \\[4pt] &= 120 \cdot (-0.6428) \\[4pt] &= -77.1 \text{ km} \end{aligned}$$

$$\begin{aligned} y &= 120 \cdot (-\sin 50^\circ) \\[4pt] &= 120 \cdot (-0.7660) \\[4pt] &= -91.9 \text{ km} \end{aligned}$$

</details>

**Close.** South-west is the bearing 225°. The bearing 220° is a little more to the south than that, so the ship should be further south than west. It is: 91.9 km against 77.1 km. Pythagoras: $$\sqrt{77.1^2 + 91.9^2} = 120.0$$ km.

**Answer:** 91.9 km south and 77.1 km west of the port.

### Example 3: Off the usual path. How long is the view good?

On the wheel of the opening, for how many minutes of each turn is the cabin more than 85 m above the ground?

The height is $$55 + 50 \sin\theta$$, with $$\theta = 12^\circ \cdot t$$. So the cabin is above 85 m when $$50 \sin\theta$$ is more than 30, which means $$\sin\theta > 0.6$$. A calculator turns 0.6 into one angle. Decide what that angle tells you, and what it does not. Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

The calculator gives $$\sin^{-1}(0.6) = 36.87^\circ$$. That is where the cabin passes 85 m on its way up.

The sine is the height of the point on the unit circle. The level line at the height 0.6 cuts the circle a second time, on the left, at the mirror image:

$$180^\circ - 36.87^\circ = 143.13^\circ$$

That is where the cabin passes 85 m on its way down. Between the two angles the point is above the line.

{% include figure.html name="uc-two-angles" caption="The level line at the height 0.6 cuts the unit circle twice. The sine is larger than 0.6 on the arc between the two points." %}

The arc is $$143.13^\circ - 36.87^\circ = 106.26^\circ$$ long. At 12° a minute that takes

$$\frac{106.26}{12} = 8.9 \text{ minutes}$$

**Check.** The cabin is above the level of the axle for half of the turn, 15 minutes, and it is at the very top for an instant. Being above 85 m, which is 30 m over the axle, has to take less than 15 minutes and more than nothing. In times: it passes 85 m at $$\tfrac{36.87}{12} = 3.1$$ minutes and again at $$\tfrac{143.13}{12} = 11.9$$ minutes. The formula of Example 1 gives $$55 + 50 \sin 143.13^\circ = 85.0$$ m there.

**The wrong turn.** The calculator showed one angle, and the pull is to work with that one alone: "above 85 m from 36.87° to the top at 90°, which is 53.13°, so 4.4 minutes." That counts the way up and forgets the way down. It gives half the true time.

*How to notice:* a level line across a circle cuts it in two points, or it touches it, or it misses it. When you go from a sine or a cosine back to an angle, draw the line and count the crossings before you trust the calculator.

**Answer:** about 8.9 minutes of the 30, from 3.1 to 11.9 minutes after the start.

</details>

## What people get wrong

- **The sign forgotten.** "cos 120° = cos 60° = 0.5." The size is right and the sign is wrong. *How to notice:* say the quadrant first. At 120° the point is on the left half, so the cosine is negative.
- **The reference angle measured to the y-axis.** "120° is 30° past the top, so sin 120° = sin 30°." *How to notice:* the reference angle is the gap to the x-axis: 180° − 120° = 60°. A point at 120° is high up, so its sine is large, 0.866 and not 0.5.
- **Cosine and sine the wrong way round.** *How to notice:* at 0° the point is (1, 0). The cosine of 0° is 1, so the cosine is the first coordinate.
- **The calculator's angle taken for the only one.** Example 3. *How to notice:* draw the line across the circle.
- **Degrees and radians mixed.** $$\sin 2$$ is 0.909, and $$\sin 2^\circ$$ is 0.035. *How to notice:* no degree sign means radians. Test your calculator with $$\sin 90^\circ = 1$$.
- **180° − θ confused with θ + 180°.** The first is a mirror image and keeps the sine. The second is half a turn and changes both signs. *How to notice:* sketch a point near 30° and move it.
- **A sine or cosine outside −1 to 1.** *How to notice:* the point is on a circle of radius 1. It cannot be further than 1 from an axis.
- **$$\sin^2\theta$$ read as the sine of θ².** It is the square of the sine: $$\sin^2 30^\circ = 0.5^2 = 0.25$$.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Give the exact value, without a calculator.

- (a) sin 150°
- (b) cos 225°
- (c) sin 300°
- (d) cos(−60°)
- (e) $$\sin\tfrac{7\pi}{6}$$
- (f) $$\cos\tfrac{11\pi}{6}$$
- (g) sin 810°

<details class="check" markdown="1">
<summary>Solution</summary>

| | Angle | Quadrant | Reference angle | Value |
| --- | --- | --- | --- | --- |
| (a) | 150° | second, sine + | 30° | 1/2 |
| (b) | 225° | third, cosine − | 45° | −√2/2 |
| (c) | 300° | fourth, sine − | 60° | −√3/2 |
| (d) | −60° | fourth, cosine + | 60° | 1/2 |
| (e) | 7π/6 = 210° | third, sine − | 30° | −1/2 |
| (f) | 11π/6 = 330° | fourth, cosine + | 30° | √3/2 |
| (g) | 810° − 720° = 90° | on the axis, at the top | | 1 |

**Check.** As decimals: 0.5, −0.707, −0.866, 0.5, −0.5, 0.866 and 1. A calculator in the right mode agrees with each.

**Answer:** (a) 1/2. (b) −√2/2. (c) −√3/2. (d) 1/2. (e) −1/2. (f) √3/2. (g) 1.

</details>

**2.** In which quadrant does each angle end, and what are the signs of its cosine and its sine? Decide without a calculator.

- (a) 100°
- (b) 200°
- (c) 350°
- (d) −100°
- (e) 4, in radians
- (f) 1,000°

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Second quadrant: cosine −, sine +.

(b) Third quadrant: cosine −, sine −.

(c) Fourth quadrant: cosine +, sine −.

(d) −100° ends where 260° ends. Third quadrant: cosine −, sine −.

(e) Half a turn is π ≈ 3.14 and three quarters of a turn are $$\tfrac{3\pi}{2} \approx 4.71$$. The number 4 lies between them. Third quadrant: cosine −, sine −.

(f) $$1{,}000^\circ - 720^\circ = 280^\circ$$. Fourth quadrant: cosine +, sine −.

**Check.** With a calculator: $$\cos 4 = -0.654$$ and $$\sin 4 = -0.757$$, both negative. $$\cos 1{,}000^\circ = 0.174$$ and $$\sin 1{,}000^\circ = -0.985$$.

**Answer:** (a) second: −, +. (b) third: −, −. (c) fourth: +, −. (d) third: −, −. (e) third: −, −. (f) fourth: +, −.

</details>

**3.** From one of the two to the other.

- (a) $$\sin\theta = 0.28$$, and θ is in the second quadrant. What is $$\cos\theta$$?
- (b) $$\cos\theta = 0.6$$, and nothing else is known. What is $$\sin\theta$$?
- (c) Which further fact would settle (b)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\cos^2\theta = 1 - 0.28^2 = 1 - 0.0784 = 0.9216$$, so the cosine is 0.96 or −0.96. In the second quadrant the cosine is negative: $$\cos\theta = -0.96$$.

(b) $$\sin^2\theta = 1 - 0.36 = 0.64$$, so the sine is 0.8 or −0.8. It cannot be decided. The upright line at $$x = 0.6$$ cuts the circle twice, once above the x-axis and once below it.

(c) Anything that says on which side of the x-axis the point lies: the quadrant, or the sign of the sine, or a range such as "θ is between 180° and 360°", which gives −0.8.

**Check.** (a) $$0.28^2 + 0.96^2 = 0.0784 + 0.9216 = 1$$. The angle is about 163.7°, and a calculator gives $$\cos 163.7^\circ = -0.960$$.

**Answer:** (a) −0.96. (b) 0.8 or −0.8: not decided by what is given. (c) The quadrant or the sign of the sine.

</details>

**4.** Write each as plus or minus the sine or cosine of an acute angle, and then give the value to three decimals.

- (a) sin 200°
- (b) cos 310°
- (c) sin(−75°)
- (d) $$\cos 3$$, with the angle in radians

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Third quadrant, reference angle 20°: $$\sin 200^\circ = -\sin 20^\circ = -0.342$$.

(b) Fourth quadrant, reference angle 50°: $$\cos 310^\circ = \cos 50^\circ = 0.643$$.

(c) Mirror in the x-axis: $$\sin(-75^\circ) = -\sin 75^\circ = -0.966$$.

(d) The number 3 is a little less than π ≈ 3.1416, so the point is in the second quadrant, close to $$(-1, 0)$$. The reference angle is $$\pi - 3 = 0.1416$$ rad. So $$\cos 3 = -\cos 0.1416 = -0.990$$.

**Check.** A calculator gives the same four values directly. For (d) the answer had to be close to −1, because the point is close to $$(-1, 0)$$.

**Answer:** (a) −sin 20° = −0.342. (b) cos 50° = 0.643. (c) −sin 75° = −0.966. (d) −cos 0.1416 = −0.990.

</details>

### In the wild

**5.** The minute hand of a station clock is 12 cm long. Put the origin at the centre of the dial, with x to the right and y up.

- (a) The hand points straight up on the hour and turns clockwise, 6° a minute. Give its angle in the usual sense, m minutes after the hour.
- (b) Where is the tip of the hand at 20 minutes past?
- (c) Where is it at 50 minutes past? Compare with (b).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Straight up is 90°. Clockwise is the negative direction, so $$\theta = 90^\circ - 6^\circ \cdot m$$.

(b) $$\theta = 90^\circ - 120^\circ = -30^\circ$$. Fourth quadrant, reference angle 30°.

$$\begin{aligned} &x = 12 \cos 30^\circ = 10.39 \text{ cm} \\[4pt] &y = -12 \sin 30^\circ = -6.00 \text{ cm} \end{aligned}$$

(c) $$\theta = 90^\circ - 300^\circ = -210^\circ$$, which ends where 150° ends. Second quadrant, reference angle 30°.

$$\begin{aligned} &x = -12 \cos 30^\circ = -10.39 \text{ cm} \\[4pt] &y = 12 \sin 30^\circ = 6.00 \text{ cm} \end{aligned}$$

Both coordinates have changed their signs. The two moments are 30 minutes apart, which is half a turn of the hand.

**Check.** At 20 past, the hand points at the 4 on the dial: to the right and a little down. At 50 past, it points at the 10: to the left and a little up.

**Answer:** (a) 90° − 6°·m. (b) (10.39, −6.00) cm. (c) (−10.39, 6.00) cm, the opposite point.

</details>

**6.** A survey drone flies 2.0 km on the bearing 070° and then 3.0 km on the bearing 200°. Bearings are measured from north, clockwise, as in Example 2.

- (a) Show that a leg of the length d on the bearing β moves the drone $$d \sin\beta$$ to the east and $$d \cos\beta$$ to the north.
- (b) Where is the drone in the end, relative to its start?
- (c) How far is it from its start in a straight line?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The usual angle is $$\theta = 90^\circ - \beta$$, as in Example 2. The move to the east is $$d \cos\theta$$ and the move to the north is $$d \sin\theta$$. By the mirror in the diagonal, Step 6, $$\cos(90^\circ - \beta) = \sin\beta$$ and $$\sin(90^\circ - \beta) = \cos\beta$$, for every angle. So with a bearing the two functions change places.

(b)

| Leg | East | North |
| --- | --- | --- |
| 2.0 km on 070° | 2.0 · sin 70° = 1.879 | 2.0 · cos 70° = 0.684 |
| 3.0 km on 200° | 3.0 · sin 200° = −1.026 | 3.0 · cos 200° = −2.819 |
| together | 0.853 | −2.135 |

The drone is 0.85 km east and 2.14 km south of its start.

(c) $$\sqrt{0.853^2 + 2.135^2} = 2.30$$ km.

**Check.** The bearing 200° is 20° past south, towards the west. So the second leg has to go mostly south and a little west: −2.819 and −1.026. The distance from the start cannot be more than $$2.0 + 3.0 = 5$$ km or less than $$3.0 - 2.0 = 1$$ km, by the triangle inequality of lesson 5.10, and 2.30 km lies between.

**Answer:** (b) 0.85 km east and 2.14 km south. (c) 2.30 km.

</details>

**7.** A wind turbine has three blades, each 40 m long from the hub to the tip, set 120° apart. The hub is 90 m above the ground. At one moment the first blade points to the right and 45° below the level line.

- (a) Give the angles of the three blades in the usual sense.
- (b) How high is each tip above the ground?
- (c) Add the three sines. Add the three cosines.
- (d) Explain without a calculation why (c) comes out the same at every moment.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) −45°, and then 120° more twice: 75° and 195°.

(b) The height of a tip is $$90 + 40 \sin\theta$$.

| Blade at | −45° | 75° | 195° |
| --- | --- | --- | --- |
| sin | −0.7071 | 0.9659 | −0.2588 |
| cos | 0.7071 | 0.2588 | −0.9659 |
| Height of the tip in m | 61.7 | 128.6 | 79.6 |

(c) $$-0.7071 + 0.9659 - 0.2588 = 0$$ and $$0.7071 + 0.2588 - 0.9659 = 0$$.

(d) Think of the three tips as three equal weights on the circle, and of their balance point. Its coordinates are the averages of the three cosines and of the three sines. Now turn the rotor by 120°. Each tip moves to where the next one was, so the picture looks the same, and the balance point must be where it was. The only point that stays in place when everything turns by 120° around the hub is the hub itself. So both averages are 0, and so are both sums.

**Check.** The average height of the three tips must be the height of the hub: $$\tfrac{61.7 + 128.6 + 79.6}{3} = 90.0$$ m.

This fact carries the electricity grid. The three wires of a power line carry currents that rise and fall like the heights of these three tips, a third of a turn apart. As long as the three are equally strong, as the blades are equally long, they add up to zero at every instant, and no fourth wire is needed to bring the current back. That is why the lines between the pylons come in threes. In a street the loads are uneven, and there a fourth wire carries the rest.

**Answer:** (a) −45°, 75° and 195°. (b) 61.7 m, 128.6 m and 79.6 m. (c) Both sums are 0. (d) A turn by 120° leaves the rotor looking the same, so its balance point is the hub.

</details>

**8.** On a computer screen the origin is in the upper left corner, x runs to the right and y runs **down**. A game shows a ship at the centre of the screen, the pixel (400, 300). A shot travels 150 pixels in the direction 60°, counter-clockwise from the right as the player sees it.

- (a) At which pixel does the shot end?
- (b) A programmer writes $$y = 300 + 150 \sin 60^\circ$$. Where does the shot appear now, and in which direction has it gone for the player?
- (c) A moon circles the ship at the distance 150 pixels. It starts on the right and moves 10° counter-clockwise in every frame. Where is it after 20 frames?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) To the right is still to the right: $$x = 400 + 150 \cos 60^\circ = 400 + 75 = 475$$. Up on the screen means a smaller y, so the sine is subtracted: $$y = 300 - 150 \sin 60^\circ = 300 - 129.9 = 170.1$$.

(b) $$y = 300 + 129.9 = 429.9$$. The shot ends at (475, 429.9), which is to the right and **below** the ship. For the player it has gone in the direction −60°. With the plus sign every angle is mirrored in the x-axis, and every counter-clockwise turn is drawn clockwise.

(c) The angle is $$20 \cdot 10^\circ = 200^\circ$$: third quadrant, reference angle 20°.

$$\begin{aligned} x &= 400 - 150 \cos 20^\circ = 400 - 141.0 = 259.0 \\[4pt] y &= 300 + 150 \sin 20^\circ = 300 + 51.3 = 351.3 \end{aligned}$$

**Check.** (c) At 200° the moon is to the left of the ship and a little below it, as the player sees it. On this screen that means x under 400 and y over 300.

**Answer:** (a) (475, 170.1). (b) (475, 429.9), the direction −60° for the player. (c) (259.0, 351.3).

</details>

**9.** A round steel plate is to get five bolt holes, equally spaced on a circle of diameter 120 mm around its centre. The first hole is straight above the centre. The drilling machine wants x and y for each hole, measured from the centre.

- (a) Give the angles and the coordinates of the five holes.
- (b) After drilling, the distance between two neighbouring holes is checked with a caliper. What should it read?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The radius is 60 mm. A fifth of a turn is 72°. Starting at 90°, the angles are 90°, 162°, 234°, 306° and 378°, and 378° ends where 18° ends.

| Hole | Angle | Reference angle | x in mm | y in mm |
| --- | --- | --- | --- | --- |
| 1 | 90° | | 0 | 60.00 |
| 2 | 162° | 18° | −57.06 | 18.54 |
| 3 | 234° | 54° | −35.27 | −48.54 |
| 4 | 306° | 54° | 35.27 | −48.54 |
| 5 | 18° | 18° | 57.06 | 18.54 |

Only two reference angles are needed: $$60 \cos 18^\circ = 57.06$$, $$60 \sin 18^\circ = 18.54$$, $$60 \cos 54^\circ = 35.27$$ and $$60 \sin 54^\circ = 48.54$$.

(b) Two neighbouring holes and the centre make a triangle with two sides of 60 mm and the angle 72° between them. Cut it in half through the centre. Each half is a right triangle with the hypotenuse 60 mm and the angle 36°, and half the distance is opposite to that angle.

$$2 \cdot 60 \cdot \sin 36^\circ = 70.53 \text{ mm}$$

**Check.** (a) The holes are placed like the blades of problem 7, so the x-coordinates must add to 0 and so must the y-coordinates: $$-57.06 - 35.27 + 35.27 + 57.06 = 0$$ and $$60 + 18.54 - 48.54 - 48.54 + 18.54 = 0$$. (b) From the coordinates of holes 1 and 2: $$\sqrt{57.06^2 + (60 - 18.54)^2} = 70.53$$ mm.

**Answer:** (a) (0, 60.00), (−57.06, 18.54), (−35.27, −48.54), (35.27, −48.54) and (57.06, 18.54), in mm. (b) 70.53 mm.

</details>

**10.** On the wheel of the opening you board at the lowest point, not level with the axle. Let α be the angle through which the wheel has turned since you boarded.

- (a) Show that your height above the ground is $$55 - 50 \cos\alpha$$ metres.
- (b) How high are you 4, 11 and 20 minutes after boarding?
- (c) Test the formula at two moments where you know the answer.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The lowest point of the circle is at −90°. After a turn through α the cabin is at the usual angle $$\theta = \alpha - 90^\circ$$, and its height is $$55 + 50 \sin(\alpha - 90^\circ)$$.

The quarter-turn rule of Step 6 says $$\cos(\theta + 90^\circ) = -\sin\theta$$ for every θ. Put $$\theta = \alpha - 90^\circ$$. Then $$\cos\alpha = -\sin(\alpha - 90^\circ)$$, so $$\sin(\alpha - 90^\circ) = -\cos\alpha$$. The height is $$55 - 50 \cos\alpha$$.

(b) The angles are 48°, 132° and 240°.

$$55 - 50 \cos 48^\circ = 55 - 33.5 = 21.5 \text{ m}$$

$$55 - 50 \cos 132^\circ = 55 + 33.5 = 88.5 \text{ m}$$

$$55 - 50 \cos 240^\circ = 55 + 25.0 = 80.0 \text{ m}$$

(c) At boarding, $$\alpha = 0$$: $$55 - 50 = 5$$ m, the lowest point of a wheel whose axle is 55 m up and whose radius is 50 m. After half a turn, $$\alpha = 180^\circ$$: $$55 + 50 = 105$$ m, the top.

**Check.** (b) After 20 minutes you are two thirds of the way round, on the way down, and still well above the axle. 80.0 m fits.

**Answer:** (b) 21.5 m, 88.5 m and 80.0 m. (c) 5 m at boarding and 105 m at the top.

</details>

### Stretch

**11.** Find the mistakes. A robot arm is 0.80 m long. Its base is at the origin and it points in the direction 120°. A note says:

> The reference angle is 120° − 90° = 30°. So the tip of the arm is at x = 0.80 · cos 30° = 0.69 m and y = 0.80 · sin 30° = 0.40 m.

- (a) What is wrong? There are two mistakes.
- (b) Where is the tip?
- (c) Which rough check would have shown that the note is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First, the reference angle is measured to the x-axis, not to the y-axis. It is $$180^\circ - 120^\circ = 60^\circ$$. Second, 120° is in the second quadrant, where x is negative. The note has no sign at all.

(b) $$x = -0.80 \cos 60^\circ = -0.40$$ m and $$y = 0.80 \sin 60^\circ = 0.69$$ m.

(c) At 120° the arm points steeply up and a little to the left. So x must be negative, and y must be larger in size than x. The note has the arm pointing to the right and lying flat, as if it were at 30°.

**Check.** The length of the arm: $$\sqrt{0.40^2 + 0.69^2} = 0.80$$ m. This check passes for the wrong note too, so it is not enough alone. The sketch is what catches the mistake.

**Answer:** (a) The reference angle was taken to the wrong axis, and the sign of x is missing. (b) (−0.40, 0.69) m.

</details>

**12.** Find each sum without adding up the terms. A sketch of the circle is the only tool.

- (a) $$\sin 1^\circ + \sin 2^\circ + \sin 3^\circ + \dots + \sin 359^\circ$$
- (b) $$\cos 0^\circ + \cos 1^\circ + \cos 2^\circ + \dots + \cos 359^\circ$$
- (c) $$\sin^2 1^\circ + \sin^2 2^\circ + \dots + \sin^2 89^\circ$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Pair each angle θ with $$360^\circ - \theta$$, its mirror image in the x-axis: $$\sin(360^\circ - \theta) = -\sin\theta$$. So 1° cancels 359°, 2° cancels 358°, and so on up to 179° and 181°. The angle 180° is left without a partner, and $$\sin 180^\circ = 0$$. The sum is 0.

(b) Pair each angle θ from 0° to 179° with $$\theta + 180^\circ$$, the opposite point: $$\cos(\theta + 180^\circ) = -\cos\theta$$. Every pair cancels, and nothing is left over. The sum is 0.

(c) Pair θ with its complement: $$\sin(90^\circ - \theta) = \cos\theta$$, so

$$\sin^2\theta + \sin^2(90^\circ - \theta) = \sin^2\theta + \cos^2\theta = 1$$

The angles 1° to 44° pair with 89° down to 46°. That makes 44 pairs, each worth 1. The angle 45° is its own complement and is left over: $$\sin^2 45^\circ = \tfrac{1}{2}$$. The sum is 44.5.

**Check.** (c) There are 89 terms, each between 0 and 1, and the sine squared is as often below one half as above it. So the sum should be near $$\tfrac{89}{2} = 44.5$$. A short program that adds the 89 terms gives 44.5.

**Answer:** (a) 0. (b) 0. (c) 44.5.

</details>

**13.** The distance between two points of the unit circle. Let A be the point at the angle α and B the point at the angle β.

{% include figure.html name="uc-chord" caption="Two points of the unit circle and the chord between them. Turning the whole picture does not change the length of the chord." %}

- (a) Use the distance formula on the coordinates to show that $$d^2 = 2 - 2\,(\cos\alpha \cos\beta + \sin\alpha \sin\beta)$$.
- (b) For α = 75° and β = 15° the chord can be found without any of that. How long is it, and what does that say about $$\cos 75^\circ \cos 15^\circ + \sin 75^\circ \sin 15^\circ$$?
- (c) Test your result on α = 130° and β = 70° with a calculator.
- (d) The length of the chord depends only on the angle between the two radii, and not on where they are. Use this to find a short name for $$\cos\alpha \cos\beta + \sin\alpha \sin\beta$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The points are $$A = (\cos\alpha, \sin\alpha)$$ and $$B = (\cos\beta, \sin\beta)$$.

$$d^2 = (\cos\alpha - \cos\beta)^2 + (\sin\alpha - \sin\beta)^2$$

Multiply out the two squares and sort the terms.

$$\begin{aligned} d^2 &= (\cos^2\alpha + \sin^2\alpha) + (\cos^2\beta + \sin^2\beta) \\[4pt] &\quad {} - 2 \cos\alpha \cos\beta - 2 \sin\alpha \sin\beta \end{aligned}$$

Each of the first two brackets is 1. That leaves $$2 - 2\,(\cos\alpha \cos\beta + \sin\alpha \sin\beta)$$.

(b) The two radii are 60° apart and both have the length 1. A triangle with two equal sides and an angle of 60° between them has three equal sides, so the chord is 1 long. Then $$1 = 2 - 2\,(\dots)$$, and the bracket is $$\tfrac{1}{2}$$.

$$\cos 75^\circ \cos 15^\circ + \sin 75^\circ \sin 15^\circ = \tfrac{1}{2}$$

(c) These radii are 60° apart as well, so the answer should be $$\tfrac{1}{2}$$ again.

$$\begin{aligned} &(-0.6428) \cdot 0.3420 + 0.7660 \cdot 0.9397 \\[4pt] &\quad = -0.2198 + 0.7198 = 0.5000 \end{aligned}$$

(d) Turn the whole picture clockwise by β. The chord keeps its length. Point B lands on $$(1, 0)$$, at the angle 0°, and point A lands at the angle $$\alpha - \beta$$. For these two points the bracket is

$$\cos(\alpha - \beta) \cdot 1 + \sin(\alpha - \beta) \cdot 0 = \cos(\alpha - \beta)$$

The chord is the same before and after the turn, so the bracket is the same too:

$$\cos\alpha \cos\beta + \sin\alpha \sin\beta = \cos(\alpha - \beta)$$

In (b) and (c) the difference was 60°, and $$\cos 60^\circ = \tfrac{1}{2}$$.

**Check.** Try a case that is known: α = 90° and β = 30°. The left side is $$0 \cdot 0.866 + 1 \cdot 0.5 = 0.5$$, and the right side is $$\cos 60^\circ = 0.5$$. And with β = α the left side is $$\cos^2\alpha + \sin^2\alpha = 1$$, and the right side is $$\cos 0^\circ = 1$$.

You have just found the first of the angle formulas. Lesson 6.8 starts from this line and gets all the others out of it.

**Answer:** (b) The chord is 1, so the expression is 1/2. (c) 0.5000. (d) It is the cosine of the difference, cos(α − β).

</details>

## In a paper

G. E. P. Box and M. E. Muller, "A Note on the Generation of Random Normal Deviates", The Annals of Mathematical Statistics, volume 29, 1958, pages 610 and 611.

Simulations need random numbers, and very often they need them to follow the bell-shaped curve of the normal distribution: many values near 0, few far out. A computer can easily make numbers that are spread evenly between 0 and 1. This note of two pages shows how to turn two of those into two normal ones. Variants of its method are still used today, for example to give a neural network its random starting weights.

In today's notation the method is this. Take two numbers $$U_1$$ and $$U_2$$, each drawn evenly between 0 and 1. Then

$$\begin{aligned} &X_1 = \sqrt{-2 \ln U_1}\;\cos(2\pi U_2) \\[4pt] &X_2 = \sqrt{-2 \ln U_1}\;\sin(2\pi U_2) \end{aligned}$$

are two independent numbers from the normal distribution with the mean 0 and the spread 1.

After this lesson the two formulas can be read as a picture. The pair $$(X_1, X_2)$$ is a point of the plane, written as in Step 2: $$(r \cos\theta, r \sin\theta)$$.

- **The angle is $$\theta = 2\pi U_2$$, in radians.** The number $$U_2$$ is a share of a full turn. Because every share is as likely as any other, the point is as likely to lie in one direction as in any other.
- **The distance from the origin is $$r = \sqrt{-2 \ln U_1}$$.** The logarithm of a number between 0 and 1 is negative, by lesson 4.3, so the root is taken of a positive number. A value of $$U_1$$ near 1 gives a point near the origin, and a value near 0 gives a point far out.

Work one pair by hand: $$U_1 = 0.3$$ and $$U_2 = 0.7$$.

$$r = \sqrt{-2 \ln 0.3} = \sqrt{2.408} = 1.552$$

The angle is 0.7 of a turn, $$0.7 \cdot 360^\circ = 252^\circ$$. That is in the third quadrant, with the reference angle 72°.

$$\begin{aligned} X_1 &= 1.552 \cdot (-\cos 72^\circ) \\[4pt] &= 1.552 \cdot (-0.309) \\[4pt] &= -0.480 \end{aligned}$$

$$\begin{aligned} X_2 &= 1.552 \cdot (-\sin 72^\circ) \\[4pt] &= 1.552 \cdot (-0.951) \\[4pt] &= -1.476 \end{aligned}$$

Three things can be checked with what you know.

**The point is on its circle.** $$X_1^2 + X_2^2 = r^2 \cos^2\theta + r^2 \sin^2\theta = r^2$$. In numbers: $$0.480^2 + 1.476^2 = 2.409$$, and $$r^2$$ was 2.408.

**The signs are fair.** $$U_2$$ below 0.25 puts the point in the first quadrant, between 0.25 and 0.5 in the second, and so on. Each quadrant gets a quarter of the cases, so each of the two numbers is positive half of the time, whatever the sign of the other.

**How often the point is far out.** The distance is more than 2 when $$-2 \ln U_1 > 4$$, which means $$U_1 < e^{-2} = 0.135$$. So 13.5% of the points lie further than 2 from the origin, and by the same step only $$e^{-4.5}$$, about 1.1%, lie further than 3.

What this lesson cannot yet show is why exactly this distance, with its logarithm, makes each of the two numbers follow the normal curve. That needs the calculus of two variables in Stage 13 and probability in Stage 14. But the reading of the formula as a random direction and a random distance is the heart of the method, and it is all unit circle.

One practical point is not in the formula. If $$U_1$$ happens to be exactly 0, its logarithm does not exist. Programs avoid that, for example by using $$1 - U_1$$ when their random numbers can be 0 and cannot be 1.

## In code

Optional. Nothing later depends on it.

```python
"""The unit circle: a point for every angle."""

import math


def point(degrees, radius=1.0):
    """Coordinates of the point at an angle on a circle round the origin."""
    angle = math.radians(degrees)
    return radius * math.cos(angle), radius * math.sin(angle)


def by_reference(degrees):
    """Cosine and sine from the quadrant and the reference angle."""
    turn = degrees % 360
    if turn <= 90:
        ref, sign_x, sign_y = turn, 1, 1
    elif turn <= 180:
        ref, sign_x, sign_y = 180 - turn, -1, 1
    elif turn <= 270:
        ref, sign_x, sign_y = turn - 180, -1, -1
    else:
        ref, sign_x, sign_y = 360 - turn, 1, -1
    x, y = point(ref)
    return sign_x * x, sign_y * y


if __name__ == "__main__":
    for minutes in (4, 11, 20, 27):
        x, y = point(12 * minutes, 50)
        print(f"{minutes:2d} {12 * minutes:3d} {x:6.1f} {y:6.1f} {55 + y:5.1f}")
    worst = 0.0
    for degrees in range(-720, 721):
        x, y = point(degrees)
        rx, ry = by_reference(degrees)
        worst = max(worst, abs(x - rx), abs(y - ry))
    print(worst < 1e-12)
```

```text
 4  48   33.5   37.2  92.2
11 132  -33.5   37.2  92.2
20 240  -25.0  -43.3  11.7
27 324   40.5  -29.4  25.6
True
```

The four lines are the wheel: minutes, angle, x and y from the axle, and the height above the ground. `by_reference` is the method of Step 5, written out, and the last line says that it agrees with the library for every whole angle from −720° to 720°. In Python, `-130 % 360` is 230, so the operator `%` brings any angle into the range from 0 to 360.

**Your turn.** Write the method of Box and Muller as a function of $$U_1$$ and $$U_2$$ that uses `point`. Check the pair that was worked by hand. Then make 10,000 points and count how many lie further than 2 from the origin.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def box_muller(u1, u2):
    """Two normal numbers from two numbers between 0 and 1."""
    return point(360 * u2, math.sqrt(-2 * math.log(u1)))


first, second = box_muller(0.3, 0.7)
print(f"{first:.3f} {second:.3f}")
random.seed(1)
far = 0
for _ in range(10000):
    x, y = box_muller(1 - random.random(), random.random())
    far += math.hypot(x, y) > 2
print(far / 10000)
```

```text
-0.480 -1.476
0.1378
```

The share is close to the 13.5% of the paper section. With another seed it comes out a little different, and with more points it comes closer.

</details>
