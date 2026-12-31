---
title: "Polar Coordinates and Parametric Curves"
description: "The turning laser of a robot vacuum cleaner reports a direction and a distance, and from four such readings nobody can tell whether it faces a flat wall. Written as x and y, the answer is plain. This lesson is about describing the same point and the same curve in more than one way. You learn to move between polar and rectangular form for points and for equations, to write a line by its distance and the direction of its nearest point, and to describe a line, a circle, an ellipse and a thrown ball by a parameter that says when as well as where. The examples are the pickup pattern of a stage microphone, a free kick over a wall, and what the laser reads from a round pillar. The paper is the 1972 work that finds straight lines in a picture by letting every dot vote."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/trigonometry/adding-waves/
  - /math/trigonometry/vectors-in-the-plane/
next:
  - /math/trigonometry/small-angles/
---

## The problem

A robot vacuum cleaner finds its way with a small laser that turns on top of it. For every whole degree of the turn, the laser measures how far away the nearest thing is. One turn gives 360 readings, and each reading is a direction and a distance.

The robot stands still. At four directions it reads:

| direction | 0° | 20° | 40° | 60° |
| --- | --- | --- | --- | --- |
| distance | 2.00 m | 2.13 m | 2.61 m | 4.00 m |

Is the robot looking at a flat wall, at a curved wall, or at four separate things? The numbers do not say. The distances grow, and they grow faster and faster. They would do the same for a wall that bends away.

Now write the same four spots down in another way: how far ahead of the robot, and how far to its left. Lesson 6.12 did this for an arrow. The part ahead is the distance times the cosine of the direction, and the part to the left is the distance times the sine.

| direction | 0° | 20° | 40° | 60° |
| --- | --- | --- | --- | --- |
| ahead | 2.00 m | 2.00 m | 2.00 m | 2.00 m |
| to the left | 0.00 m | 0.73 m | 1.68 m | 3.46 m |

All four spots are 2.00 m ahead. It is a flat wall, square to the direction 0°, and the robot stands 2 m in front of it.

{% include figure.html name="pol-scan" caption="Seen from above. The laser reads four distances that grow unevenly. The four spots lie on one straight wall, 2 m ahead." %}

Nothing was measured a second time. The same four spots were written down in a second way, and in the second way the question answers itself.

Neither way is the better one. The laser turns about one point, so it can only speak in directions and distances. A map of a room is drawn in steps along and across, because walls are straight and rooms have corners. Each description is natural for one job and clumsy for the other, and somebody has to translate.

There is a second thing that a description can leave out. The equation of the wall says where the wall is, and a wall stays where it is. A robot that drives across the room is in a new place at every moment. An equation in x and y for its path would say where it passes and never when. Two robots whose paths cross may collide, or they may pass the crossing a minute apart. To tell, the description needs a clock.

This lesson is about choosing the description. After it you can do the following:

- convert a point between polar form and rectangular form, in every quarter of the plane
- say when two polar descriptions name the same point, and handle directions that pass 360°
- turn an equation in r and θ into an equation in x and y, and back
- write any straight line by its distance and the direction of its nearest point
- describe a line, a circle, an ellipse and a thrown ball by a parameter, and remove the parameter again
- tell whether two paths cross, and whether the two things that move on them meet

## Building the idea

### Step 1: Two addresses for one point

A point in the plane needs two numbers. So far the two numbers have been x and y: go x along the first axis, then y along the second. These are the **rectangular coordinates** of the point. Their grid is made of two sets of straight lines, like the streets of a planned city.

The laser uses two other numbers for the same point: turn to the direction θ, then go the distance r. These are the **polar coordinates** of the point, written (r, θ). The point they are measured from is called the **pole**. The direction θ is counted from the positive x-axis, counter-clockwise, as every angle since lesson 6.3. The grid of polar coordinates is made of circles around the pole and rays out of it, like a dartboard or a radar screen.

{% include figure.html name="pol-grid" caption="One point with two addresses. Left: 3 along and 4 up. Right: turn to 53.13° and go 5. The grids differ, the point is the same." %}

Lesson 6.12 has done the translation already, for arrows. Draw the arrow from the pole to the point. Its components are x and y, its length is r, and its direction is θ. So the rules of lesson 6.12 are the rules here.

From polar to rectangular:

$$x = r\,\cos\theta \qquad y = r\,\sin\theta$$

From rectangular to polar:

$$r = \sqrt{x^2 + y^2} \qquad \theta = \operatorname{atan2}(y, x)$$

The function atan2 of lesson 6.6 looks at the signs of x and y and returns the direction in the right quarter, between −180° and 180°. By hand, find the plain arctangent of the sizes and then place the angle in the quarter where the point lies.

The four readings of the opening, translated:

| reading (r, θ) | $$x = r\cos\theta$$ | $$y = r\sin\theta$$ |
| --- | --- | --- |
| (2.00, 0°) | 2.00 | 0.00 |
| (2.13, 20°) | $$2.13 \cdot 0.93969 = 2.00$$ | $$2.13 \cdot 0.34202 = 0.73$$ |
| (2.61, 40°) | $$2.61 \cdot 0.76604 = 2.00$$ | $$2.61 \cdot 0.64279 = 1.68$$ |
| (4.00, 60°) | $$4.00 \cdot 0.5 = 2.00$$ | $$4.00 \cdot 0.86603 = 3.46$$ |

Now the other way. The map of the room says that the charger of the robot is at (−1.5, 2.0), in metres. To drive there, the robot needs a direction and a distance:

$$r = \sqrt{1.5^2 + 2.0^2} = \sqrt{6.25} = 2.5$$

The point lies in the second quarter, to the left and ahead. The plain arctangent of $$\tfrac{2.0}{1.5} = 1.3333$$ is 53.13°, so θ = 180° − 53.13° = 126.87°. The robot turns to 126.87° and drives 2.5 m.

So nothing new has to be computed in this step. What is new is the point of view. Lesson 6.12 treated length and direction as a second description of an arrow. Here they are coordinates in their own right, with a grid of their own, and soon with equations of their own.

**When each one is natural.** Polar coordinates fit whatever turns about a centre or spreads out from one: a radar, a turning laser, a loudspeaker, an antenna, a wheel, a planet around the Sun. Rectangular coordinates fit whatever is lined up along straight edges: a room, a street map, a screen made of rows and columns of dots.

### Step 2: One point, many names

In rectangular coordinates every point has exactly one address. Polar coordinates are less tidy, in three ways.

**A full turn changes nothing.** Turn to 30° and go 2, or turn to 390° and go 2, or turn to −330° and go 2. All three end at the same point. Any whole number of full turns may be added to θ.

**A negative distance means walking backwards.** The address (−2, 210°) says: face the direction 210° and go 2 backwards. Backwards from 210° is the direction 30°. So (−2, 210°) is the point (2, 30°) once more. In general, (−r, θ) and (r, θ + 180°) are the same point.

**The pole has no direction.** With r = 0 the point is the pole, whatever θ is.

{% include figure.html name="pol-names" caption="Three ways to reach one point. Turn to 30° and go 2. Turn once more around, to 390°, and go 2. Or face 210° and go 2 backwards." %}

The formulas of Step 1 take all of this in their stride. For (−2, 210°):

$$\begin{aligned} x &= -2\,\cos 210° = -2 \cdot (-0.86603) = 1.732 \\[4pt] y &= -2\,\sin 210° = -2 \cdot (-0.5) = 1.000 \end{aligned}$$

and (2, 30°) gives the same two numbers.

To compare polar addresses, people agree on one **standard name** for each point: r is not negative, and θ lies between −180° and 180°, with 180° itself allowed. This is the name that atan2 returns. Some fields use 0° to 360° instead. A compass does, and so does the robot's laser.

| address | the same point with r ≥ 0 | standard name |
| --- | --- | --- |
| (2, 390°) | (2, 390°) | (2, 30°) |
| (−2, 210°) | (2, 390°) | (2, 30°) |
| (3, 500°) | (3, 500°) | (3, 140°) |
| (−2, 100°) | (2, 280°) | (2, −80°) |
| (4, −270°) | (4, −270°) | (4, 90°) |

Why spend a step on this? Because the many names cause real mistakes in real programs.

**Directions that are close can have numbers that are far apart.** The directions 359° and 1° differ by 2°. A program that subtracts the numbers gets 358° and turns the robot almost all the way around. The difference of two directions has to be brought back into the range from −180° to 180°: add or subtract 360° until it fits. From 350° to 20° is a turn of 20° − 350° = −330°, which is the same as +30°.

**Directions cannot be averaged as numbers.** A weather vane points to 350°, then to 10°. The plain mean of the two numbers is 180°, due south. The wind came from the north the whole time. Problem 6 shows how the mean of directions is taken.

**A curve can come back through a negative r.** Steps 4 and 5 and Example 1 meet equations where r turns negative for some directions. The points are still there. They lie on the opposite side of the pole.

### Step 3: Turn in polar form, slide in rectangular form

Each kind of coordinates makes some moves easy and others hard.

**Turning about the pole is an addition.** Turn the whole picture by 25° about the pole. Every point keeps its distance, and every direction grows by 25°: the point (r, θ) goes to (r, θ + 25°). In rectangular coordinates the same turn is the turning rule of lesson 6.8, with two cosines, two sines and four products for every point. When the robot turns on the spot by 25° to the left, the room turns the other way as seen from the robot: every direction in its list of readings gets smaller by 25°, and no distance changes at all.

**Stretching away from the pole is a multiplication.** Make the picture three times as large, seen from the pole: (r, θ) goes to (3r, θ).

So in polar form a turn adds to the angle and a stretch multiplies the distance. Stage 7 builds a whole arithmetic on this pair of facts.

**Sliding is easy only in rectangular form.** Move every point 2 to the right: (x, y) goes to (x + 2, y). In polar form both r and θ change, each in a different way for each point. For the same reason, **polar addresses cannot be added or subtracted number by number**. Lesson 6.12 said it for arrows: lengths do not add, and directions do not add.

Take two readings of the laser, (5, 20°) and (5, 80°). How far apart are the two spots? Subtracting the addresses gives (0, 60°), which means nothing. There are two honest ways.

- Go through x and y, and use the distance of lesson 6.12.
- Or look at the triangle that the pole makes with the two spots. Two sides are the distances, 5 and 5. The angle between them is the difference of the directions, 60°. The third side follows from the law of cosines of lesson 6.10:

$$\begin{aligned} d^2 &= r_1^2 + r_2^2 - 2\,r_1 r_2\,\cos(\theta_2 - \theta_1) \\[4pt] &= 25 + 25 - 50 \cdot 0.5 \\[4pt] &= 25 \end{aligned}$$

So the spots are 5 m apart. With two sides of 5 and an angle of 60° between them, the triangle has three equal sides.

**The polar grid is coarse far out.** One degree of turn moves the laser's spot along an arc. Lesson 6.1 gave the length of an arc: the radius times the angle in radians. One degree is 0.017453 rad.

| distance of the thing | 2 m | 8 m |
| --- | --- | --- |
| gap between two readings | $$2 \cdot 0.017453 = 0.035$$ m | $$8 \cdot 0.017453 = 0.140$$ m |

At 8 m the readings are 14 cm apart. The leg of a chair, 3 cm wide, can stand between two rays and stay unseen. It gets worse when a wall is seen at a slant. On the wall of the opening, the spot at the direction θ sits at the height $$y = 2\,\tan\theta$$.

| direction | 0° | 30° | 60° | 80° |
| --- | --- | --- | --- | --- |
| gap on the wall to the next reading | 0.035 m | 0.047 m | 0.144 m | 1.285 m |

{% include figure.html name="pol-fan" caption="Rays at equal steps of direction, here every 10°. On the wall the spots lie closer together straight ahead and further and further apart to the side." %}

Near 80° the next reading lands more than a metre further along the wall. Equal steps of the angle are not equal steps on the thing that is measured. Every instrument that turns has this property, and so does every picture that is stored by direction and distance.

### Step 4: A curve in polar form: a distance for every direction

An equation in x and y picks out the points of a curve. An equation in r and θ does the same. Its most common form is

$$r = f(\theta)$$

which reads: for every direction, here is the distance. One turn of the laser is exactly such a list. A polar equation describes a shape the way the shape looks from the pole.

**A circle around the pole.** The equation r = 3 says: in every direction, go 3. That is the circle of radius 3 around the pole. In rectangular form the same circle is $$x^2 + y^2 = 9$$, and solved for y it falls into two halves, $$y = \pm\sqrt{9 - x^2}$$. In polar form it is one short line.

**A ray.** The equation θ = 30° leaves r free. All points in the direction 30° belong to it. With negative r allowed, the points behind the pole belong to it as well, and the ray becomes a whole straight line through the pole.

**The wall of the opening.** Its readings were 2.00, 2.13, 2.61 and 4.00. These are $$\tfrac{2}{\cos\theta}$$ for the four directions. So the wall has the polar equation

$$r = \frac{2}{\cos\theta}$$

Multiply both sides by cos θ, and it says $$r\,\cos\theta = 2$$. By Step 1 the left side is x. The equation is x = 2, a line square to the x-axis. The translation of the opening can be done once for the whole wall, in place of spot by spot.

**A recipe for translating equations.** Three replacements do nearly all the work:

$$r\,\cos\theta = x \qquad r\,\sin\theta = y \qquad r^2 = x^2 + y^2$$

Often an equation has to be multiplied by r first, so that these groups appear.

**A circle through the pole.** Take $$r = 4\,\cos\theta$$ and make a table, as for any new function.

| θ | 0° | 30° | 60° | 90° | 120° | 150° | 180° |
| --- | --- | --- | --- | --- | --- | --- | --- |
| r | 4 | 3.464 | 2 | 0 | −2 | −3.464 | −4 |
| x | 4 | 3 | 1 | 0 | 1 | 3 | 4 |
| y | 0 | 1.732 | 1.732 | 0 | −1.732 | −1.732 | 0 |

From 0° to 90° the distance shrinks from 4 to 0, and the curve runs from (4, 0) into the pole. Past 90° the cosine is negative, so r is negative, and Step 2 says where the points are: behind the pole. At 120° the address (−2, 120°) is the point (2, 300°), below the x-axis. The points for 90° to 180° complete the curve on the lower side. By 180° the curve is closed, and from 180° to 360° it is drawn a second time.

The points look like a circle, and the recipe proves it. Multiply $$r = 4\cos\theta$$ by r:

$$r^2 = 4\,r\,\cos\theta \quad\text{so}\quad x^2 + y^2 = 4x$$

Bring 4x to the left and complete the square, as in lesson 5.12:

$$(x - 2)^2 + y^2 = 4$$

A circle with centre (2, 0) and radius 2. It passes through the pole, and its diameter along the x-axis has the length 4.

There is a picture behind the formula. Problem 13 of lesson 6.12 proved that a point on a circle sees a diameter under a right angle. Take the diameter from the pole to (4, 0) and any point P on the circle. The triangle pole, P, (4, 0) has its right angle at P. Its hypotenuse is 4, and the side from the pole to P is next to the angle θ. So that side is $$4\cos\theta$$.

{% include figure.html name="pol-curves" caption="Left: the points of the table for r = 4 cos θ, with the right-angled triangle that explains the formula. Right: the spiral r = 0.5 θ, with θ in radians. Each full turn moves it outwards by the same amount." %}

**A spiral.** Let the distance grow in step with the angle: $$r = a\,\theta$$, with θ in radians and not stopped at one turn. Each full turn adds 2π to θ, so it adds $$2\pi a$$ to r. The curve winds outwards, and neighbouring turns are always the same distance apart. The track of a compact disc is such a spiral. The groove of a record, a rolled-up carpet and a roll of tape come close to it. In rectangular form this curve has no usable equation at all. Problem 8 measures the length of the track of a compact disc.

The spiral shows one more thing. In the equation $$r = a\,\theta$$ the angle is used as a number, and a says by how much r grows for each radian. So θ has to be put in in radians, as in the arc length of lesson 6.1. Put in in degrees, the same a would give a spiral 57 times as wide.

### Step 5: A straight line seen from a point

The wall of the opening was square to the direction 0°. A wall may stand any way. What does the laser read then?

Every straight line that misses the pole has one point that is nearest to the pole. Let that point be at the distance d, in the direction α. The line is square to the direction α there, as lesson 6.12 found for the nearest point of any line. So a line is settled by two numbers: **how far away its nearest point is, and in which direction**.

{% include figure.html name="pol-line" caption="A wall, its nearest point N at the distance d in the direction α, and another point P of the wall at the distance r in the direction θ. The triangle has its right angle at N." %}

Take any other point P of the line, with the polar address (r, θ). The pole, the nearest point N and P make a triangle with a right angle at N. The angle at the pole is the difference of the two directions, θ − α. The side d lies next to that angle, and r is the hypotenuse. So

$$d = r\,\cos(\theta - \alpha) \quad\text{and}\quad r = \frac{d}{\cos(\theta - \alpha)}$$

This is the polar equation of a straight line. It gives what the laser reads for the directions less than 90° to either side of α. In the other directions the laser looks away from the wall. There the cosine is negative, and so is r: by Step 2 the formula names a point of the same wall, behind the laser. At exactly 90° the ray runs parallel to the wall and never meets it, so there is no r.

Try it on a wall with d = 2 and α = 30°.

| direction θ | 0° | 30° | 60° | 90° | 100° |
| --- | --- | --- | --- | --- | --- |
| θ − α | −30° | 0° | 30° | 60° | 70° |
| r | 2.309 | 2.000 | 2.309 | 4.000 | 5.848 |

The readings are smallest at 30° and grow equally to both sides of it. A row of readings with this pattern is a flat wall, and the smallest reading tells where it is. For the opening, α was 0°.

Now translate to x and y. The formula for the cosine of a difference, from lesson 6.8, opens the bracket:

$$\begin{aligned} &r\,\cos\theta\,\cos\alpha + r\,\sin\theta\,\sin\alpha = d \\[4pt] &\text{so}\quad x\,\cos\alpha + y\,\sin\alpha = d \end{aligned}$$

This is the **normal form** of the line. A direction square to a line is called a **normal** of the line, and α is the direction of the normal. For the wall of the table:

$$0.86603\,x + 0.5\,y = 2 \quad\text{which is}\quad y = 4 - 1.732\,x$$

Lesson 6.12 gives the normal form a meaning. The numbers $$(\cos\alpha, \sin\alpha)$$ are the unit vector $$\hat{n}$$ in the direction of the normal. The left side is the dot product of the point (x, y) with that unit vector, and Step 6 of lesson 6.12 called this the shadow of the point on the normal. So the equation says: **all points of the line throw the same shadow d on the normal.** They differ only in how far they lie along the line.

Three things follow, and each is used in practice.

**Every line has a normal form.** The slope form y = mx + c of lesson 1.6 fails for a line that runs straight up, because that line has no slope, and it works badly for lines that are nearly as steep, because their slope and their intercept are huge. The normal form has no such trouble. For the wall of the opening it is $$x\cos 0° + y\sin 0° = 2$$. A line through the pole has one too. Its nearest point is the pole itself, which has no direction, so take for α either of the two directions square to the line, and d = 0. For the line y = x that is $$x\cos 135° + y\sin 135° = 0$$.

**The distance of the line is in the equation.** The robot is at the pole, so it is d = 2 m from the wall. Nothing has to be computed.

**The distance of any other point comes almost free.** A chair stands at (1, 1). Its shadow on the normal is $$1 \cdot 0.86603 + 1 \cdot 0.5 = 1.366$$. The wall is at 2. So the chair is 2 − 1.366 = 0.634 m in front of the wall, on the side of the robot. For a point behind the wall the shadow would be larger than 2.

<div class="callout callout-tip" markdown="1">

**From the usual form to the normal form.** Bring the equation into the shape ax + by = c and divide it by $$\sqrt{a^2 + b^2}$$, the length of the vector (a, b). For 3x + 4y = 10 the length is 5, and the equation becomes 0.6x + 0.8y = 2. So d = 2, and the normal points along (0.6, 0.8), in the direction 53.13°. If the right side comes out negative, multiply the equation by −1 first. That turns the normal around, so that it points from the pole towards the line.

</div>

### Step 6: A curve with a clock

Now the robot drives. It starts at the point (0.5, 0.2) and moves with the velocity (0.24, 0.18), in metres a second. Lesson 6.12 wrote down where such a mover is after t seconds: the start plus t times the velocity.

$$x = 0.5 + 0.24\,t \qquad y = 0.2 + 0.18\,t$$

| t, seconds | 0 | 1 | 2 | 5 |
| --- | --- | --- | --- | --- |
| x | 0.50 | 0.74 | 0.98 | 1.70 |
| y | 0.20 | 0.38 | 0.56 | 1.10 |

Both coordinates depend on a third quantity, here the time. Such a third quantity is called a **parameter**, and the pair of formulas is a **parametric description** of the curve. The curve itself is the set of all the points. The parametric description says more than the curve does. It also says when each point is reached.

{% include figure.html name="pol-path" caption="Left: the robot's position after every second, on its way to the wall. Right: the points between A and B for a few values of the fraction s. Outside the range from 0 to 1 the points lie beyond the ends." %}

Three kinds of questions can now be answered.

**Where is it at a given time?** Put the time in. After 5 s the robot is at (1.70, 1.10).

**When is it at a given place?** The wall of the opening is at x = 2. Use the formula for x alone: $$0.5 + 0.24\,t = 2$$ gives t = 6.25 s. The formula for y then says where on the wall: $$y = 0.2 + 0.18 \cdot 6.25 = 1.325$$.

**Which way, and how fast?** The numbers in front of t are the velocity, (0.24, 0.18). Its length is $$\sqrt{0.24^2 + 0.18^2} = 0.30$$ m/s.

**Removing the parameter.** Solve the first formula for t and put the result into the second:

$$\begin{aligned} &t = \frac{x - 0.5}{0.24} \\[4pt] &\text{so}\quad y = 0.2 + 0.18 \cdot \frac{x - 0.5}{0.24} \\[4pt] &\quad = 0.75\,x - 0.175 \end{aligned}$$

This is the equation of the path, a line of lesson 1.6 with the slope 0.75. It says where the robot passes. The timetable is gone. A robot that crawls along this line, one that races along it, and one that drives the other way all have the same path equation.

**A parameter does not have to be a time.** Take two points, A = (1, 2) and B = (9, 6). The arrow from A to B is (8, 4). Start at A and go the fraction s of that arrow:

$$x = 1 + 8s \qquad y = 2 + 4s$$

| s | 0 | 0.25 | 0.5 | 1 | 1.5 |
| --- | --- | --- | --- | --- | --- |
| point | (1, 2) | (3, 3) | (5, 4) | (9, 6) | (13, 8) |

At s = 0 the point is A, at s = 1 it is B, and at s = 0.5 it is the midpoint. Values of s between 0 and 1 give the points between A and B. Values outside give the points on the line beyond the two ends. The same thing can be written as a mixture of the two points:

$$P = (1 - s)\,A + s\,B$$

For s = 0.25 it takes three quarters of A and one quarter of B. This mixture is called **linear interpolation**. An animation program uses it to make the pictures between two drawn positions. A screen uses it to fade one colour into another. Anyone who reads a value between two lines of a table uses it.

**The graph of a function is a special case.** For y = f(x), let x itself be the parameter: x = t, y = f(t). A parametric curve can do things that no graph of a function can do. It can run straight up, turn back, and cross itself. The test of lesson 3.1, that no upright line meets the graph twice, does not bind it.

### Step 7: Circles and ellipses

Lesson 6.3 defined cosine and sine by a point that goes round the unit circle: at the angle t the point is (cos t, sin t). Read with today's words, that is a parametric description of the unit circle, with the angle as the parameter. Stretch it to the radius R and move the centre to $$(c_x, c_y)$$:

$$x = c_x + R\,\cos t \qquad y = c_y + R\,\sin t$$

As t runs from 0° to 360°, the point goes around the circle once. It starts at the rightmost point and runs counter-clockwise.

This description has two advantages over the equation $$(x - c_x)^2 + (y - c_y)^2 = R^2$$.

**One formula covers the whole circle.** Solved for y, the equation breaks into an upper and a lower half, and at the left and right ends both halves run straight up.

**Equal steps of t are equal steps along the circle.** A program that draws a circle takes t = 0°, 5°, 10° and so on, works out the 72 points and joins them with short straight strokes. A plotter and a milling machine move the same way. With equal steps of x in place of t, the points would crowd together at the top and leave wide gaps at the sides.

**With time in it.** Let the angle grow steadily with the time, as in lesson 6.4: after t seconds it is ωt. The point $$(R\cos\omega t,\ R\sin\omega t)$$ goes around at a steady speed. Each of its coordinates alone is a wave of lesson 6.4. The two waves together, a quarter period apart, are a circle.

**Another start, another direction.** The tip of the second hand of a clock starts at the top and runs clockwise, 6° every second. With the centre of the clock as the origin and a hand of the length L, after t seconds the tip is at

$$x = L\,\sin(6°\,t) \qquad y = L\,\cos(6°\,t)$$

Test it. At t = 0 the tip is at (0, L), the top. At t = 15 it is at (L, 0), the 3 on the dial. Sine and cosine have changed places. That is all it takes to start at the top and to run clockwise.

**The ellipse.** Lesson 5.12 made an ellipse by stretching a circle. Do it to the parametric description: give the two coordinates different sizes.

$$x = a\,\cos t \qquad y = b\,\sin t$$

To remove the parameter, solve for the cosine and the sine, $$\cos t = \tfrac{x}{a}$$ and $$\sin t = \tfrac{y}{b}$$, and use that their squares add up to 1:

$$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$$

This is the equation of the ellipse from lesson 5.12, with the half axes a and b. For a = 4 and b = 2:

| t | 0° | 45° | 90° | 135° | 200° |
| --- | --- | --- | --- | --- | --- |
| x | 4 | 2.828 | 0 | −2.828 | −3.759 |
| y | 0 | 1.414 | 2 | 1.414 | −0.684 |

{% include figure.html name="pol-ellipse" caption="The point of the circle at t = 45°, and the point of the ellipse that it becomes when all heights are halved. The ellipse point lies in the direction 26.57°, not 45°." %}

**The parameter of an ellipse is not the direction of the point.** At t = 45° the point is (2.828, 1.414). Seen from the centre, it lies in the direction

$$\arctan\frac{1.414}{2.828} = \arctan 0.5 = 26.57°$$

The parameter t is the angle of the point on the circle before the squeeze. Squeezing the heights moves every point to a flatter direction. Only on the axes, at 0°, 90°, 180° and 270°, do the two angles agree.

The screen pictures of lessons 6.7 and 6.11 were parametric curves: $$x = \sin t$$ on one axis, $$y = \sin(t + \delta)$$ on the other, and the time as the parameter. A line, a circle or a tilted ellipse appeared, and the time itself was nowhere to be seen on the screen.

### Step 8: A thrown ball

A thrown ball is the classic case in which the parameter does real work, because two different things happen at once.

**Sideways, nothing happens.** Leave the air out of it. Then nothing pushes the ball forwards or backwards once it has left the hand, and it keeps the sideways speed that it had.

**Up and down, gravity pulls.** Every falling body, heavy or light, loses height in the same way: after t seconds it is $$\tfrac{1}{2}\,g\,t^2$$ lower than it would have been without gravity, with g = 9.81 m/s². So the loss is $$4.905\,t^2$$ metres. This is a fact of measurement, and it is taken on trust here. The calculus stages derive it.

The two motions do not disturb each other. Problem 8 of lesson 6.12 met the same thing: the time that the swimmer needed to cross the river did not depend on the current. So a ball that starts at $$(x_0, y_0)$$ with the velocity $$(v_x, v_y)$$ is, after t seconds, at

$$x = x_0 + v_x\,t \qquad y = y_0 + v_y\,t - \tfrac{1}{2}\,g\,t^2$$

A ball leaves a hand 1.5 m above the ground, at 15 m/s and at 36.87° above the level. By lesson 6.12 the components of that velocity are $$15\cos 36.87° = 12$$ and $$15\sin 36.87° = 9$$. Count x from the thrower's feet.

$$x = 12\,t \qquad y = 1.5 + 9\,t - 4.905\,t^2$$

| t, seconds | 0 | 0.5 | 1.0 | 1.5 | 2.0 |
| --- | --- | --- | --- | --- | --- |
| x, metres | 0 | 6 | 12 | 18 | 24 |
| y, metres | 1.50 | 4.77 | 5.60 | 3.96 | −0.12 |

{% include figure.html name="pol-ball" caption="The ball after every quarter of a second. Sideways the dots are equally far apart. Up and down they are not." %}

**When does it land?** On the ground y = 0. That is a quadratic equation for t, and lesson 1.8 solves it:

$$\begin{aligned} &4.905\,t^2 - 9\,t - 1.5 = 0 \\[4pt] &\text{so}\quad t = \frac{9 \pm \sqrt{81 + 29.43}}{9.81} = \frac{9 \pm 10.5086}{9.81} \end{aligned}$$

The two solutions are 1.9886 s and −0.1538 s. The negative one lies before the throw and is dropped. The ball lands after 1.99 s.

**Where does it land?** Put that time into the formula for x: $$12 \cdot 1.9886 = 23.86$$ m from the thrower.

**How high does it get?** The height is a quadratic in t that opens downwards. Lesson 1.8 puts its top at $$t = \tfrac{9}{9.81} = 0.9174$$ s. Then

$$\begin{aligned} y &= 1.5 + 9 \cdot 0.9174 - 4.905 \cdot 0.9174^2 \\[4pt] &= 1.5 + 8.257 - 4.128 \\[4pt] &= 5.63 \end{aligned}$$

metres, at $$x = 12 \cdot 0.9174 = 11.01$$ m. The table agrees: at 1.0 s the ball is at 5.60 m and already on its way down.

**What is the shape of the path?** Remove the parameter. From the first formula, $$t = \tfrac{x}{12}$$:

$$\begin{aligned} y &= 1.5 + 9 \cdot \frac{x}{12} - 4.905 \cdot \frac{x^2}{144} \\[4pt] &= 1.5 + 0.75\,x - 0.034063\,x^2 \end{aligned}$$

A quadratic in x, so the path is a parabola of lesson 5.12. For a ball thrown at the speed v and the angle α, the same steps give

$$y = y_0 + x\,\tan\alpha - \frac{g\,x^2}{2\,v^2\cos^2\alpha}$$

Lesson 6.5 handed you this formula for a basketball, with $$\sec^2\alpha$$ in place of one over the squared cosine. Now you know where it comes from.

Each form has its use. The parametric form answers every question about time, and it gives the place for a time. It works even for a ball thrown straight up, where $$\cos\alpha = 0$$ and the path equation has no meaning. The path equation gives the height above a chosen spot in one step. Example 2 needs both.

### Step 9: One path, many timetables

**The same curve has many parametric descriptions.** All four of the following trace the unit circle:

| description | start | direction | one round takes |
| --- | --- | --- | --- |
| $$(\cos t,\ \sin t)$$ | (1, 0) | counter-clockwise | 360° of t |
| $$(\cos 2t,\ \sin 2t)$$ | (1, 0) | counter-clockwise | 180° of t |
| $$(\cos t,\ -\sin t)$$ | (1, 0) | clockwise | 360° of t |
| $$(\sin t,\ \cos t)$$ | (0, 1) | clockwise | 360° of t |

The robot's line of Step 6 can be described by the seconds driven, or by the metres driven. With the unit vector (0.8, 0.6) along the path and u for the metres, it is $$(0.5 + 0.8u,\ 0.2 + 0.6u)$$. The path is one and the same. A parametric description is a timetable for a path, and a path can be driven to many timetables.

**The range of the parameter belongs to the description.** The point (cos t, sin t) with t from 0° to 180° traces the upper half of the circle only. And the description $$x = t^2,\ y = t^2$$ gives y = x when the parameter is removed, but x is a square and cannot be negative. The curve is only the half of that line that starts at the origin. An equation that is left after the parameter has gone may hold for more points than the curve has.

**Crossing is not meeting.** A second robot, B, starts at (2.9, 0.5) with the velocity (−0.2, 0.1). The first robot, A, drives as in Step 6.

$$\begin{aligned} &A:\ (0.5 + 0.24\,t,\ \ 0.2 + 0.18\,t) \\[4pt] &B:\ (2.9 - 0.2\,t,\ \ 0.5 + 0.1\,t) \end{aligned}$$

Do the two paths cross? A path does not care about the clock. A may be at the crossing at one time and B at another. So each path gets a parameter of its own, t for A and s for B, and the question is whether some pair of values gives the same point:

$$\begin{aligned} &0.5 + 0.24\,t = 2.9 - 0.2\,s \\[4pt] &0.2 + 0.18\,t = 0.5 + 0.1\,s \end{aligned}$$

Two equations for two unknowns, as in lesson 1.7. The second gives $$s = 1.8\,t - 3$$. Put into the first:

$$0.5 + 0.24\,t = 2.9 - 0.36\,t + 0.6 \quad\text{so}\quad 0.6\,t = 3.0$$

So t = 5 and s = 6. The paths cross at the point (1.7, 1.1). A is there after 5 s and B after 6 s.

Do the two robots meet? Now one clock rules both, and the same t must work in both coordinates. The x-coordinates agree when $$0.44\,t = 2.4$$, at t = 5.45 s. The y-coordinates agree when $$0.08\,t = 0.3$$, at t = 3.75 s. No single time does both, so the two centres are never at the same point.

{% include figure.html name="pol-cross" caption="The two paths cross at (1.7, 1.1). Robot A passes the crossing after 5 s, robot B after 6 s. The marks show both robots at 5.4 s, when they are closest." %}

That does not make the crossing safe. Robots are not points. The arrow from A to B at the time t is $$(2.4 - 0.44\,t,\ 0.3 - 0.08\,t)$$, and the square of its length is

$$\begin{aligned} &(2.4 - 0.44\,t)^2 + (0.3 - 0.08\,t)^2 \\[4pt] &\quad = 0.2\,t^2 - 2.16\,t + 5.85 \end{aligned}$$

This quadratic is smallest at $$t = \tfrac{2.16}{0.4} = 5.4$$ s, and its value there is 0.018. So the centres come as close as $$\sqrt{0.018} = 0.134$$ m. Two robots that are each 0.35 m across will bump into each other. Problem 10 of lesson 6.12 found the nearest approach of a ship to a rock in the same way.

So there are three questions, and each needs its own set-up: do the paths cross (two parameters), do the movers meet (one parameter, both coordinates), and how close do they come (one parameter, the distance).

**A polar curve is a parametric curve.** Take $$r = f(\theta)$$ and translate each point by Step 1:

$$x = f(\theta)\,\cos\theta \qquad y = f(\theta)\,\sin\theta$$

The direction θ is the parameter. This is how the readings of the laser become points on a map, and how a program draws a polar curve. For the spiral $$r = 0.5\,\theta$$ of Step 4, the point at θ = π is $$(0.5\pi\cos\pi,\ 0.5\pi\sin\pi) = (-1.571,\ 0)$$.

**Motions add.** A parametric description gives a vector for every value of the parameter, and vectors add. So a complicated motion can be built from simple ones. A pebble in the tyre of a rolling wheel moves with the hub in a straight line, and at the same time it goes around the hub in a circle. Its path is the sum of the two, and problem 12 follows it.

## Where the formula comes from

**The translation of a point.** Lesson 6.3 defined $$\cos\theta$$ and $$\sin\theta$$ as the coordinates of the point at the distance 1 in the direction θ. A point r times as far away in the same direction has r times those coordinates. That is $$x = r\cos\theta$$ and $$y = r\sin\theta$$. For a negative r the formulas give the point on the opposite side of the pole, and that agrees with Step 2, because $$\cos(\theta + 180°) = -\cos\theta$$ and $$\sin(\theta + 180°) = -\sin\theta$$ by lesson 6.7.

**The line.** Step 5 used a right-angled triangle. Its picture shows P on one side of the nearest point. A proof with vectors needs no picture and covers every point of the line at once. Let $$\hat{n} = (\cos\alpha, \sin\alpha)$$ be the unit vector towards the nearest point N. Then $$N = d\,\hat{n}$$. A point P lies on the line exactly when the arrow from N to P is square to $$\hat{n}$$, and lesson 6.12 writes that with a dot product:

$$(P - N)\cdot\hat{n} = 0 \quad\text{so}\quad P\cdot\hat{n} = N\cdot\hat{n} = d\,\hat{n}\cdot\hat{n} = d$$

With P = (x, y) the left side is $$x\cos\alpha + y\sin\alpha$$, and that is the normal form. With P in polar form, the dot product is the length of P times the length of $$\hat{n}$$ times the cosine of the angle between them, $$r \cdot 1 \cdot \cos(\theta - \alpha)$$, and that is the polar form. One line of algebra gives both.

**The ellipse, in both directions.** Step 7 showed that every point $$(a\cos t,\ b\sin t)$$ satisfies the equation of the ellipse. The other direction is needed as well: is every point of the ellipse reached? Take a point (x, y) with $$\tfrac{x^2}{a^2} + \tfrac{y^2}{b^2} = 1$$. Then the point $$\left(\tfrac{x}{a}, \tfrac{y}{b}\right)$$ has the distance 1 from the origin. It lies on the unit circle, so by lesson 6.3 it is (cos t, sin t) for exactly one angle t in a full turn. So $$x = a\cos t$$ and $$y = b\sin t$$. Every point of the ellipse is reached, once in every round.

**The time in the air.** Throw from the ground, so $$y_0 = 0$$, at the speed v and the angle α. The height is

$$y = v\sin\alpha\cdot t - \tfrac{1}{2}\,g\,t^2 = t\left(v\sin\alpha - \tfrac{1}{2}\,g\,t\right)$$

It is zero at t = 0, the throw, and at $$t = \tfrac{2v\sin\alpha}{g}$$, the landing. Lesson 6.8 took this time on trust and built the range of a jet of water on it. In that time the ball moves sideways by

$$x = v\cos\alpha\cdot\frac{2v\sin\alpha}{g} = \frac{v^2\sin 2\alpha}{g}$$

with the double angle of lesson 6.8. The one thing still taken on trust is the term $$\tfrac{1}{2}gt^2$$ itself.

<div class="callout callout-tip" markdown="1">

**What the proofs show about the method.** Each fact was proved in the description in which it is short. The circle through the pole became plain in x and y, after completing the square. The line became plain with a dot product. The ellipse became plain on the unit circle. Changing the description is an honest step in a proof and in a calculation, as long as every point is carried over, the range of the parameter included.

</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The deaf side of a microphone

On a stage, small loudspeakers on the floor play the band back to the singer. If the singer's microphone hears one of them, the sound goes round in a loop and the hall howls. So a stage microphone is built to hear well from the front and badly from some other direction. Its data sheet shows this as a polar curve. The pole is the microphone, θ is the direction that a sound comes from, counted from the front, and r is the share of the sound pressure that the microphone picks up. From the front, r = 1.

Two designs are common:

$$\begin{aligned} \text{cardioid:}\quad r &= 0.5 + 0.5\,\cos\theta \\[4pt] \text{supercardioid:}\quad r &= 0.37 + 0.63\,\cos\theta \end{aligned}$$

How much weaker does each one hear a sound from the side and from behind? In which direction is each one deaf? And where should the loudspeaker stand?

{% include figure.html name="pol-mic" caption="The two curves as a data sheet draws them. The front of the microphone points to the right. For the supercardioid the small lobe at the back is the part where r is negative, drawn by its size." %}

**Asked.** Values of r for some directions, the directions with r = 0, and a reading of the result.

**Plan.** A polar curve is read like a table: put a direction in, get a distance out. A share of a pressure is an amplitude, and for amplitudes lesson 4.7 gave the level in decibels as $$20\,\log_{10}$$ of the share. The deaf direction is a solution of r = 0, an equation of lesson 6.9.

**Work.** The cosines of 45° and 135° are 0.70711 and −0.70711.

| direction θ | 0° | 45° | 90° | 135° | 180° |
| --- | --- | --- | --- | --- | --- |
| cardioid, r | 1 | 0.854 | 0.5 | 0.146 | 0 |
| in decibels | 0 | −1.4 | −6.0 | −16.7 | silent |
| supercardioid, r | 1 | 0.815 | 0.37 | −0.0755 | −0.26 |
| in decibels | 0 | −1.8 | −8.6 | −22.4 | −11.7 |

The cardioid is deaf where $$0.5 + 0.5\cos\theta = 0$$, so $$\cos\theta = -1$$ and θ = 180°. That is straight behind it.

For the supercardioid:

$$\begin{aligned} &0.37 + 0.63\,\cos\theta = 0 \\[4pt] &\text{so}\quad \cos\theta = -\frac{0.37}{0.63} = -0.5873 \end{aligned}$$

The arccosine gives θ = 125.97°, and by lesson 6.9 the direction −125.97° solves the equation as well. A microphone is round about its own axis, so in space the deaf directions form a cone, about 126° away from the front.

Behind that cone r is negative. At 180° it is −0.26. Step 2 says how to read a negative r. The size, 0.26, is what counts for the loudness: the microphone does hear a sound from straight behind, at about a quarter of the pressure, which is −11.7 dB. The sign says that the signal comes out upside down, as in lesson 6.11: the membrane moves the opposite way. A data sheet draws the size of r in the true direction, and that makes the small lobe at the back of the figure. Plotted strictly by the rule of Step 2, the same points would form a small loop inside the large one.

**Close.** With a cardioid the loudspeaker belongs straight behind the microphone, at 180°. With a supercardioid that is the wrong place. There it is heard at 0.26, where the cardioid hears nothing. For a supercardioid the loudspeakers go off to the sides and behind, about 126° from the front. In return the supercardioid shuts out more from the side, 0.37 against 0.5 at 90°. One polar curve holds all of this, and that is the reason microphones, loudspeakers and antennas are described in this form.

### Example 2: A free kick over the wall

A free kick is taken 20 m in front of the goal line. The defenders stand in a wall 9.15 m from the ball, and when they jump they reach 2.30 m. The bar of the goal is 2.44 m above the ground. The player kicks the ball at 17 m/s and at 27° above the ground, straight towards the goal. Leave the air and the spin of the ball out, and treat the ball as a point. Does it pass over the wall and under the bar?

{% include figure.html name="pol-kick" caption="The path of the ball, with the wall and the goal. The ball is highest a little behind the wall and is coming down when it reaches the goal line." %}

**Asked.** The height of the ball at two places, x = 9.15 m and x = 20 m.

**Plan.** Use the description of Step 8, with x counted from the ball along the ground and y upwards. For each place the formula for x gives the time, and the formula for y gives the height at that time.

**Work.** The components of the velocity are

$$\begin{aligned} v_x &= 17\,\cos 27° = 17 \cdot 0.89101 = 15.147 \\[4pt] v_y &= 17\,\sin 27° = 17 \cdot 0.45399 = 7.7178 \end{aligned}$$

so the ball is at

$$x = 15.147\,t \qquad y = 7.7178\,t - 4.905\,t^2$$

At the wall, $$15.147\,t = 9.15$$ gives t = 0.60408 s. Then

$$\begin{aligned} y &= 7.7178 \cdot 0.60408 - 4.905 \cdot 0.60408^2 \\[4pt] &= 4.6622 - 1.7899 \\[4pt] &= 2.872 \end{aligned}$$

metres. The ball clears the wall by 0.57 m.

Your move: find the time at which the ball reaches the goal line, and its height there. Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

At the goal line, $$15.147\,t = 20$$ gives t = 1.3204 s. Then

$$\begin{aligned} y &= 7.7178 \cdot 1.3204 - 4.905 \cdot 1.3204^2 \\[4pt] &= 10.1906 - 8.5517 \\[4pt] &= 1.639 \end{aligned}$$

metres. The ball crosses the line 1.64 m above the ground, 0.80 m under the bar.

The top of the path lies between the two places. The height is a quadratic in t with its top at $$t = \tfrac{7.7178}{9.81} = 0.78673$$ s. At that time

$$\begin{aligned} x &= 15.147 \cdot 0.78673 = 11.92 \\[4pt] y &= 7.7178 \cdot 0.78673 - 4.905 \cdot 0.78673^2 \\[4pt] &= 6.0718 - 3.0359 = 3.036 \end{aligned}$$

So the ball is highest 2.8 m behind the wall, at 3.04 m, and it is falling when it reaches the goal.

</details>

**Check.** Use the path equation of Step 8, which does not go through the time: $$y = x\,\tan 27° - \tfrac{4.905}{15.147^2}\,x^2 = 0.50953\,x - 0.021379\,x^2$$. At x = 20 it gives $$10.1906 - 8.5516 = 1.639$$ m.

**Close.** The kick goes in, if the keeper does not reach it. The keeper has 1.32 s. Would a harder kick be better? Repeat the two checks for other speeds and for every angle up to 45° in steps of 0.1°:

| speed | angles that clear the wall and stay under the bar | time to the goal line |
| --- | --- | --- |
| 17 m/s | 23.6° to 29.8° | about 1.3 s |
| 20 m/s | 20.8° to 22.2° | about 1.1 s |
| 25 m/s | none | |

A slow kick has a window of angles about 6° wide, and it gives the keeper time. At 20 m/s the window is 1.4° wide. At 25 m/s there is no such angle at all: a ball that is steep enough to clear the wall has not come down far enough at the goal. This is why players put spin on the ball. With the right spin the air pushes the ball downwards, and that is outside the two formulas of Step 8.

Why stop at 45°? Above it there is a second window, the high lob. At 17 m/s it runs from 67.2° to 68.6°, and even at 25 m/s a kick at 80.7° comes down under the bar. These solutions are true and useless: the ball is in the air for 3 to 5 seconds, and the keeper walks over and catches it.

### Example 3: Off the usual path. What the laser reads from a round pillar

A round pillar with the radius 0.5 m stands in the room. Its centre is at C = (3, 1), in metres, and the robot is at the pole. What distance does the laser read in the direction 20°? What does it read in the direction 30°? And in which directions does it see the pillar at all?

This is not a straight wall, so Step 5 does not help. The unusual part is the question itself: it asks for the first point on a ray, and the equations of a line and of a circle know nothing about first or last.

{% include figure.html name="pol-pillar" caption="The ray at 20° enters the pillar at the distance that the laser reads and would leave it further back. The ray at 30° misses. The two dashed rays just touch the pillar." %}

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The nearest point at which a ray from the pole meets a circle, as a distance along the ray.

**Plan.** Describe the ray by a parameter. Let $$\hat{u} = (\cos\theta, \sin\theta)$$ be the unit vector in the direction of the ray. The points of the ray are $$P = t\,\hat{u}$$ with t ≥ 0. Because $$\hat{u}$$ has the length 1, the parameter t is the distance from the pole. So t is exactly what the laser reads, and it is the polar r of the point. The point lies on the pillar when its distance from C is 0.5. With the rules for dot products of lesson 6.12:

$$\lvert t\,\hat{u} - C\rvert^2 = t^2 - 2\,t\,(C\cdot\hat{u}) + \lvert C\rvert^2 = 0.25$$

That is a quadratic equation for t. Here $$\lvert C\rvert^2 = 9 + 1 = 10$$, so

$$t^2 - 2\,(C\cdot\hat{u})\,t + 9.75 = 0$$

**Work.** For 20° the unit vector is (0.93969, 0.34202), and

$$C\cdot\hat{u} = 3 \cdot 0.93969 + 1 \cdot 0.34202 = 3.1611$$

The equation is $$t^2 - 6.3222\,t + 9.75 = 0$$. By lesson 1.8,

$$\begin{aligned} t &= \frac{6.3222 \pm \sqrt{6.3222^2 - 39}}{2} \\[4pt] &= \frac{6.3222 \pm \sqrt{0.9702}}{2} \\[4pt] &= \frac{6.3222 \pm 0.9850}{2} \end{aligned}$$

The two solutions are 2.669 and 3.654. The ray enters the pillar after 2.669 m and would leave it after 3.654 m. The laser sees the first of the two: it reads 2.669 m.

For 30° the unit vector is $$\left(\tfrac{\sqrt{3}}{2}, \tfrac{1}{2}\right)$$, so twice the dot product is exactly $$3\sqrt{3} + 1 = 6.19615$$. Under the root stands

$$6.19615^2 - 39 = 38.3923 - 39 = -0.6077$$

A negative number has no square root, so there is no solution. The ray misses the pillar, and the laser reads whatever lies behind.

The ray hits when the number under the root is not negative: $$(C\cdot\hat{u})^2 \geq 9.75$$. For a ray towards the pillar the dot product is positive, so $$C\cdot\hat{u} \geq 3.1225$$. By lesson 6.12 the dot product is the length of C times the cosine of the angle between C and the ray. The length of C is $$\sqrt{10} = 3.1623$$, and C lies in the direction $$\arctan\tfrac{1}{3} = 18.4°$$. So the condition is

$$\cos(\theta - 18.4°) \geq \frac{3.1225}{3.1623} = 0.9874$$

and the arccosine of 0.9874 is 9.1°. The laser sees the pillar in the directions from 18.4° − 9.1° = 9.3° to 18.4° + 9.1° = 27.5°. With one reading for every whole degree, those are the 18 readings from 10° to 27°.

**Check.** The point that was found is $$2.669 \cdot (0.93969,\ 0.34202) = (2.508,\ 0.913)$$. Its distance from C is $$\sqrt{0.492^2 + 0.087^2} = \sqrt{0.2496} = 0.4996$$, the radius of the pillar up to the rounding. The range of directions can be checked with a picture: the two rays that just touch the pillar make a right angle with a radius, so each lies $$\arcsin\tfrac{0.5}{3.1623} = \arcsin 0.15811 = 9.10°$$ to the side of the direction of C.

**The wrong turn.** There are two. The first is to take the solution with the plus sign, 3.654 m, because the formula is usually written with the plus first. That puts the spot on the far side of the pillar, where no light gets. The second is to forget that a ray has a start. In the direction 200°, straight away from the pillar, the unit vector is (−0.93969, −0.34202) and the equation becomes $$t^2 + 6.3222\,t + 9.75 = 0$$, with the solutions −2.669 and −3.654. The whole line through the pole does meet the pillar, but behind the robot. A program that accepts a negative t reports a pillar at 2.669 m in the direction 200°, where there is nothing.

*How to notice:* say in words what each solution of the quadratic means before you choose. Then test the formula on a direction that points away from the thing.

**Answer:** 2.669 m in the direction 20°. Nothing in the direction 30°. The pillar is seen from 9.3° to 27.5°, in 18 readings.

A program that draws a scene with light and shadow does this calculation for every dot of the picture, with a sphere in place of the circle. A game does it to find out what a shot hits.

</details>

## What people get wrong

- **Taking the direction from a plain arctangent.** For (−4, 4) it gives −45°, the direction of the opposite point. *How to notice:* name the quarter from the signs of x and y first. Use atan2, or correct the arctangent by 180°.
- **Adding or subtracting polar addresses number by number.** (3, 40°) plus (4, 130°) is not (7, 170°). *How to notice:* go through x and y, or draw the triangle and use the law of cosines. Problem 11 does it for these two.
- **Subtracting or averaging directions as plain numbers.** From 350° to 10° is a turn of 20°, and the mean of the two directions is 0°, not 180°. *How to notice:* check with a pair of directions on either side of north.
- **Throwing away a negative r.** A formula that gives r = −2 at 120° still gives a point. It lies at (2, 300°). *How to notice:* convert to x and y, where the sign takes care of itself.
- **Losing or gaining the pole.** Multiplying an equation by r adds the solution r = 0, and dividing by r can remove it. *How to notice:* check separately whether the pole lies on the curve.
- **Mixing up the direction of a line and the direction of its normal.** In $$x\cos\alpha + y\sin\alpha = d$$ the angle α points from the pole to the line. The line itself runs at α + 90°. *How to notice:* test with α = 0°. The equation is x = d, a line that runs straight up.
- **Taking the parameter of an ellipse for the direction of the point.** On $$(4\cos t,\ 2\sin t)$$ the point for t = 45° lies in the direction 26.57°. *How to notice:* compute y over x for the point.
- **Using one parameter to find where two paths cross.** That asks whether the movers meet, and the answer is usually no. *How to notice:* two paths need two letters, and then there are two equations for two unknowns.
- **Forgetting the range of the parameter.** After the parameter is removed, the equation may describe a whole line or a whole circle where the curve is only a part. *How to notice:* put the first and the last value of the parameter in and mark the two end points.
- **Keeping a solution that lies outside the range.** A negative time, or a distance behind the start of a ray, solves the equation and answers a different question. *How to notice:* say what each solution means.
- **Using degrees where the angle is a number.** In $$r = a\,\theta$$, in the length of an arc, and in every program, the angle is in radians. *How to notice:* a full turn must come out as 6.283, not as 360.
- **Expecting equal steps of the parameter to be equal steps on the curve.** They are for a circle. They are not for an ellipse, for a thrown ball, or for a laser on a slanted wall. *How to notice:* work out three neighbouring points and compare the gaps.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Translate each point into the other form. For the polar form, give r ≥ 0 and θ between −180° and 180°.

- (a) (6, 60°)
- (b) (4, 225°)
- (c) (2.5, −90°)
- (d) (−3, 40°)
- (e) x = −7, y = 24
- (f) x = 5, y = −5
- (g) x = −2, y = −7
- (h) x = 0, y = −3

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(6\,\cos 60°,\ 6\,\sin 60°) = (3.000,\ 5.196)$$.

(b) $$(4\,\cos 225°,\ 4\,\sin 225°) = (-2.828,\ -2.828)$$. The direction 225° lies in the third quarter, so both coordinates are negative.

(c) $$(2.5\,\cos(-90°),\ 2.5\,\sin(-90°)) = (0,\ -2.5)$$. Straight down.

(d) $$(-3\,\cos 40°,\ -3\,\sin 40°) = (-2.298,\ -1.928)$$. The negative r puts the point opposite the direction 40°, in the third quarter.

(e) $$r = \sqrt{49 + 576} = 25$$. The point lies in the second quarter. The plain arctangent of $$\tfrac{24}{7} = 3.4286$$ is 73.74°, so θ = 180° − 73.74° = 106.26°.

(f) $$r = \sqrt{25 + 25} = 7.071$$. The point lies in the fourth quarter, and θ = −45°.

(g) $$r = \sqrt{4 + 49} = 7.280$$. The point lies in the third quarter. The plain arctangent of $$\tfrac{7}{2} = 3.5$$ is 74.05°, so θ = −180° + 74.05° = −105.95°.

(h) r = 3 and θ = −90°. The plain arctangent has nothing to say here, because it would divide by x = 0. The picture says it at once: the point lies straight below the pole.

**Check.** Go back from two answers. For (e): $$25\,\cos 106.26° = -7.00$$ and $$25\,\sin 106.26° = 24.00$$. For (d): the same point has the address (3, 220°), and $$3\,\cos 220° = -2.298$$.

**Answer:** (a) (3.000, 5.196). (b) (−2.828, −2.828). (c) (0, −2.5). (d) (−2.298, −1.928). (e) (25, 106.26°). (f) (7.071, −45°). (g) (7.280, −105.95°). (h) (3, −90°).

</details>

**2.** Names, turns and distances.

- (a) Give the standard name, with r ≥ 0 and θ between −180° and 180°: (3, 500°), (−2, 100°), (4, −270°), (−5, −30°).
- (b) Which of these four addresses name the point (2, 70°)? (−2, 250°), (2, −290°), (2, 250°), (−2, −110°).
- (c) The robot faces the direction 350° and has to face 20°. Which turn is the shortest? And from 10° to 280°? Count a turn to the left as positive.
- (d) The laser reads (4, 25°) for one leg of a table and (7, 85°) for another. How far apart are the legs?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take full turns off the angle first, and turn a negative r around by adding 180°.

- (3, 500°): 500° − 360° = 140°. The name is (3, 140°).
- (−2, 100°): the same point is (2, 280°), and 280° − 360° = −80°. The name is (2, −80°).
- (4, −270°): −270° + 360° = 90°. The name is (4, 90°).
- (−5, −30°): the same point is (5, 150°). That is the name.

(b) Bring each one to its standard name.

- (−2, 250°) is (2, 430°), which is (2, 70°). Yes.
- (2, −290°) is (2, 70°). Yes.
- (2, 250°) is (2, −110°). No. It is the point opposite (2, 70°).
- (−2, −110°) is (2, 70°). Yes.

(c) From 350° to 20°: 20° − 350° = −330°. That is outside the range from −180° to 180°, so add 360°: +30°, a turn of 30° to the left. From 10° to 280°: 280° − 10° = 270°. Take 360° off: −90°, a quarter turn to the right.

(d) The two legs and the pole make a triangle with the sides 4 and 7 and the angle 85° − 25° = 60° between them. By the law of cosines,

$$\begin{aligned} &d^2 = 16 + 49 - 2 \cdot 4 \cdot 7 \cdot \cos 60° = 65 - 28 \\[4pt] &\quad = 37 \\[4pt] &\text{so}\quad d = 6.083 \end{aligned}$$

**Check.** Do (d) through x and y. The legs are at $$(4\cos 25°,\ 4\sin 25°) = (3.625,\ 1.690)$$ and $$(7\cos 85°,\ 7\sin 85°) = (0.610,\ 6.973)$$. The differences are 3.015 and −5.283, and $$\sqrt{3.015^2 + 5.283^2} = \sqrt{37.00} = 6.083$$.

**Answer:** (a) (3, 140°), (2, −80°), (4, 90°), (5, 150°). (b) The first, the second and the fourth. (c) 30° to the left, and 90° to the right. (d) 6.083 m.

</details>

**3.** Translate each equation into the other form and say what curve it is.

- (a) r = 5
- (b) r = 6 sin θ
- (c) $$r = \dfrac{4}{\sin\theta}$$
- (d) $$r\,(2\cos\theta + 3\sin\theta) = 12$$
- (e) $$x^2 + y^2 = 8x$$, into polar form
- (f) $$y = \sqrt{3}\,x$$, into polar form
- (g) 5x + 12y = 39, into the normal form and then into polar form. How far is this line from the pole?
- (h) x = −4, into the normal form and then into polar form

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$r^2 = 25$$, so $$x^2 + y^2 = 25$$. A circle around the pole with the radius 5.

(b) Multiply by r: $$r^2 = 6\,r\,\sin\theta$$, so $$x^2 + y^2 = 6y$$. Complete the square: $$x^2 + (y - 3)^2 = 9$$. A circle with the centre (0, 3) and the radius 3. It passes through the pole.

(c) Multiply by sin θ: $$r\,\sin\theta = 4$$, so y = 4. A line parallel to the x-axis.

(d) Multiply out: $$2\,r\cos\theta + 3\,r\sin\theta = 12$$, so 2x + 3y = 12. A straight line.

(e) $$r^2 = 8\,r\,\cos\theta$$. Divide by r: $$r = 8\cos\theta$$. The division throws away r = 0, but the pole is still on the curve, because $$8\cos 90° = 0$$. It is the circle with the centre (4, 0) and the radius 4.

(f) $$\tfrac{y}{x} = \sqrt{3}$$ is $$\tan\theta = \sqrt{3}$$, so θ = 60°. With negative r allowed, this one equation covers the whole line through the pole.

(g) The vector (5, 12) has the length 13. Divide the equation by 13:

$$\tfrac{5}{13}\,x + \tfrac{12}{13}\,y = 3$$

So d = 3, and the normal points along (5, 12), in the direction $$\arctan\tfrac{12}{5} = \arctan 2.4 = 67.38°$$. The polar form is

$$r = \frac{3}{\cos(\theta - 67.38°)}$$

The line is 3 away from the pole.

(h) The right side must not be negative, so multiply by −1 first: −x = 4. That is $$x\cos 180° + y\sin 180° = 4$$, so d = 4 and α = 180°. The nearest point lies to the left of the pole, as it should. The polar form is $$r = \dfrac{4}{\cos(\theta - 180°)} = -\dfrac{4}{\cos\theta}$$.

**Check.** Test (g) in two directions. At θ = 0° the formula gives $$r = \tfrac{3}{\cos 67.38°} = \tfrac{3}{5/13} = 7.8$$. That is the point (7.8, 0), and $$5 \cdot 7.8 = 39$$. At θ = 90° it gives $$r = \tfrac{3}{\cos 22.62°} = \tfrac{3}{12/13} = 3.25$$. That is the point (0, 3.25), and $$12 \cdot 3.25 = 39$$.

**Answer:** (a) $$x^2 + y^2 = 25$$, a circle. (b) $$x^2 + (y-3)^2 = 9$$, a circle through the pole. (c) y = 4, a line. (d) 2x + 3y = 12, a line. (e) $$r = 8\cos\theta$$. (f) θ = 60°. (g) d = 3 and α = 67.38°, with $$r = \tfrac{3}{\cos(\theta - 67.38°)}$$. (h) d = 4 and α = 180°, with $$r = -\tfrac{4}{\cos\theta}$$.

</details>

**4.** Parametric descriptions.

- (a) A point moves by $$x = 4 - 2t,\ y = 1 + 3t$$. Where is it at t = 0, 1 and 2? What is its speed? Remove the parameter. When and where does it cross the x-axis?
- (b) Describe the circle with the centre (2, −1) and the radius 3 by a parameter. Which point belongs to t = 120°?
- (c) Describe the same circle so that the point starts at the top and runs clockwise.
- (d) For the ellipse $$x = 5\cos t,\ y = 2\sin t$$, find the point for t = 30°. Check that it satisfies the equation of the ellipse. In which direction from the centre does it lie?
- (e) Describe the segment from A = (−2, 5) to B = (10, −1) by a parameter s that runs from 0 to 1. Which point lies one third of the way from A to B? Where does the segment cross the x-axis?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The points are (4, 1), (2, 4) and (0, 7). The velocity is (−2, 3), and its length is $$\sqrt{4 + 9} = 3.606$$. From the first formula $$t = \tfrac{4 - x}{2}$$, so

$$y = 1 + 3 \cdot \frac{4 - x}{2} = 7 - 1.5\,x$$

On the x-axis y = 0, so $$1 + 3t = 0$$ and $$t = -\tfrac{1}{3}$$. Then $$x = 4 + \tfrac{2}{3} = 4.667$$. The point was on the x-axis a third of a time unit before t = 0.

(b) $$x = 2 + 3\cos t,\ y = -1 + 3\sin t$$. For t = 120°: $$x = 2 + 3 \cdot (-0.5) = 0.5$$ and $$y = -1 + 3 \cdot 0.86603 = 1.598$$.

(c) Change the places of sine and cosine, as for the hand of the clock in Step 7: $$x = 2 + 3\sin t,\ y = -1 + 3\cos t$$. At t = 0° the point is (2, 2), the top. At t = 90° it is (5, −1), the rightmost point. From the top to the right is clockwise.

(d) $$x = 5 \cdot 0.86603 = 4.330$$ and $$y = 2 \cdot 0.5 = 1.000$$. In the equation: $$\tfrac{4.330^2}{25} + \tfrac{1^2}{4} = 0.750 + 0.250 = 1$$. The direction is $$\arctan\tfrac{1}{4.330} = \arctan 0.2309 = 13.00°$$. That is far from 30°.

(e) The arrow from A to B is (12, −6). So $$x = -2 + 12s,\ y = 5 - 6s$$. For $$s = \tfrac{1}{3}$$ the point is (2, 3). On the x-axis $$5 - 6s = 0$$, so $$s = \tfrac{5}{6}$$ and $$x = -2 + 10 = 8$$. The value of s lies between 0 and 1, so the crossing at (8, 0) is on the segment.

**Check.** For (b): the point (0.5, 1.598) must be 3 away from the centre. $$(0.5 - 2)^2 + (1.598 + 1)^2 = 2.25 + 6.75 = 9.00$$. For (a): the three points must satisfy y = 7 − 1.5x. For (2, 4): $$7 - 3 = 4$$.

**Answer:** (a) (4, 1), (2, 4), (0, 7). Speed 3.606. Path y = 7 − 1.5x. It crosses the x-axis at $$t = -\tfrac{1}{3}$$, at (4.667, 0). (b) $$x = 2 + 3\cos t,\ y = -1 + 3\sin t$$, and the point (0.5, 1.598). (c) $$x = 2 + 3\sin t,\ y = -1 + 3\cos t$$. (d) (4.330, 1.000), in the direction 13.00°. (e) $$x = -2 + 12s,\ y = 5 - 6s$$. One third of the way: (2, 3). Crossing at (8, 0).

</details>

**5.** A ball is thrown steeply. After t seconds it is at $$x = 5t,\ y = 1.2 + 12t - 4.905\,t^2$$, in metres.

- (a) At what speed and at what angle was it thrown, and from which height?
- (b) When and where does it land?
- (c) When is it highest, and how high?
- (d) Find the equation of the path. A branch hangs 7.5 m above the ground, 4 m in front of the thrower. Does the ball pass over it or under it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The velocity at the start is (5, 12). Its length is $$\sqrt{25 + 144} = 13$$ m/s, and its direction is $$\arctan\tfrac{12}{5} = 67.38°$$ above the level. At t = 0 the height is 1.2 m.

(b) On the ground y = 0:

$$\begin{aligned} &4.905\,t^2 - 12\,t - 1.2 = 0 \\[4pt] &t = \frac{12 + \sqrt{144 + 23.544}}{9.81} = \frac{12 + 12.9439}{9.81} \\[4pt] &\quad = 2.5427 \end{aligned}$$

The solution with the minus sign is negative and lies before the throw. The ball lands after 2.54 s, at $$x = 5 \cdot 2.5427 = 12.71$$ m.

(c) The top of the quadratic is at $$t = \tfrac{12}{9.81} = 1.2232$$ s. There

$$\begin{aligned} y &= 1.2 + 12 \cdot 1.2232 - 4.905 \cdot 1.2232^2 \\[4pt] &= 1.2 + 14.678 - 7.339 \\[4pt] &= 8.539 \end{aligned}$$

metres.

(d) From the first formula $$t = \tfrac{x}{5}$$:

$$\begin{aligned} y &= 1.2 + 12 \cdot \frac{x}{5} - 4.905 \cdot \frac{x^2}{25} \\[4pt] &= 1.2 + 2.4\,x - 0.1962\,x^2 \end{aligned}$$

At x = 4 the height is $$1.2 + 9.6 - 0.1962 \cdot 16 = 1.2 + 9.6 - 3.139 = 7.661$$ m. The ball passes over the branch, with 0.16 m to spare.

**Check.** The ball should be at the height of the hand again when twice the time to the top has passed, at $$2 \cdot 1.2232 = 2.4464$$ s. There $$12 \cdot 2.4464 - 4.905 \cdot 2.4464^2 = 29.357 - 29.356 = 0.00$$, so y = 1.2. The landing a little later, at 2.5427 s, fits.

**Answer:** (a) 13 m/s at 67.38°, from 1.2 m. (b) After 2.54 s, 12.71 m away. (c) After 1.22 s, at 8.54 m. (d) $$y = 1.2 + 2.4x - 0.1962x^2$$. Over the branch, by 0.16 m.

</details>

### In the wild

**6.** A weather station notes every ten minutes where the wind comes from, as a compass direction counted from north through east. Four readings in a row are 350°, 5°, 15° and 30°.

- (a) Take the plain mean of the four numbers. Why can that not be the mean direction?
- (b) Find the mean direction properly. Give each reading an arrow of the length 1, add the four arrows, and take the direction of the sum. For a compass direction, lesson 6.12 gave the part towards east as the sine and the part towards north as the cosine.
- (c) Find the mean in a second way: write 350° as −10° and take the plain mean. When is this shortcut safe?
- (d) The wind speeds at the four readings were 2, 4, 6 and 12 m/s. Find the mean wind as a vector: its speed and its direction. Compare its speed with the mean of the four speeds.
- (e) The wind blows from 90° for an hour and then from 270° for an hour, at the same speed. What are the mean vector and the mean of the speeds? What does their quotient tell?

{% include figure.html name="pol-wind" caption="The four readings as arrows of length 1, put tip to tail. The sum points to 10°. The plain mean of the four numbers points to 100°." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{350 + 5 + 15 + 30}{4} = 100°$$, a little south of east. All four readings lie within 30° of north. The number 350 stands for a direction just to the left of north, and the mean treats it as if it were far away on the other side.

(b) The parts of the four arrows:

| reading | 350° | 5° | 15° | 30° | sum |
| --- | --- | --- | --- | --- | --- |
| east, sin | −0.1736 | 0.0872 | 0.2588 | 0.5000 | 0.6724 |
| north, cos | 0.9848 | 0.9962 | 0.9659 | 0.8660 | 3.8129 |

The sum points to $$\arctan\tfrac{0.6724}{3.8129} = \arctan 0.17635 = 10.00°$$. Both parts are positive, so the direction lies between north and east, and no correction is needed.

(c) $$\tfrac{-10 + 5 + 15 + 30}{4} = 10°$$. The shortcut is safe when all the directions lie close together and are written so that no jump of 360° falls between them. Here it even agrees exactly, because the four directions lie evenly about 10°: two are 5° away from it and two are 20° away, one on each side. In general the two means differ a little.

(d) Multiply each arrow by its speed.

| reading | 350° at 2 | 5° at 4 | 15° at 6 | 30° at 12 | sum |
| --- | --- | --- | --- | --- | --- |
| east | −0.347 | 0.349 | 1.553 | 6.000 | 7.555 |
| north | 1.970 | 3.985 | 5.796 | 10.392 | 22.143 |

A quarter of the sum is the mean vector, (1.889, 5.536). Its length is $$\sqrt{1.889^2 + 5.536^2} = \sqrt{34.216} = 5.849$$ m/s, and its direction is $$\arctan\tfrac{1.889}{5.536} = \arctan 0.3412 = 18.84°$$. The mean of the four speeds is $$\tfrac{2 + 4 + 6 + 12}{4} = 6.0$$ m/s. The mean vector is shorter, as the triangle inequality of lesson 6.12 demands: arrows that do not point the same way add up to less than the sum of their lengths. The direction is pulled towards 30°, where the wind was strongest.

(e) The two arrows are opposite and equal, so the mean vector is zero, and it has no direction. The mean of the speeds is the speed itself. The quotient of the two, here 0, says how steady the wind was. In (d) it is $$\tfrac{5.849}{6.0} = 0.975$$, a steady wind. Weather services report this quotient for that reason.

**Check.** The answer of (b) can be tested with the sum itself. If the mean direction is 10°, the four arrows are 20°, 5°, 5° and 20° away from it, and the length of the sum must be $$2\cos 20° + 2\cos 5° = 1.8794 + 1.9924 = 3.872$$. From the table: $$\sqrt{0.6724^2 + 3.8129^2} = \sqrt{14.990} = 3.872$$.

**Answer:** (a) 100°, which points away from every reading. (b) 10.00°. (c) 10°. Safe for directions that lie close together, with no jump between them. (d) 5.85 m/s from 18.84°, against a mean speed of 6.0 m/s. (e) Zero, with no direction, against the full speed. The quotient measures how steady the wind is.

</details>

**7.** A radar for air traffic reports every aircraft as a distance and a compass direction. Distances are in nautical miles, NM. Aircraft A is 40 NM away in the direction 30°. Aircraft B is 43 NM away in the direction 36°. Both fly at the same height, and at the same height two aircraft have to stay at least 5 NM apart.

- (a) Find the distance between A and B with the law of cosines.
- (b) Find it again through the parts towards east and towards north. Which part of the separation is larger?
- (c) The beam of the radar is 1.5° wide. Two aircraft at the same distance that are closer together than the width of the beam show as one mark. How wide is the beam at 40 NM, and at 200 NM?
- (d) The radar measures a distance to within 0.05 NM and a direction to within 0.1°. How large is the uncertainty across the line of sight at 40 NM and at 200 NM? Compare it with the uncertainty along the line of sight.

{% include figure.html name="pol-radar" caption="The screen of the radar, with rings of equal distance. A and B are 3 NM apart in distance and 6° apart in direction. The wedge is the beam, 1.5° wide." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The radar, A and B make a triangle with the sides 40 and 43 and the angle 36° − 30° = 6° between them.

$$\begin{aligned} d^2 &= 40^2 + 43^2 - 2 \cdot 40 \cdot 43 \cdot \cos 6° \\[4pt] &= 3449 - 3440 \cdot 0.99452 \\[4pt] &= 3449 - 3421.15 = 27.85 \end{aligned}$$

So d = 5.28 NM. The two aircraft are just far enough apart.

(b) With east as the sine and north as the cosine:

$$\begin{aligned} A &= (40\,\sin 30°,\ 40\,\cos 30°) = (20.000,\ 34.641) \\[4pt] B &= (43\,\sin 36°,\ 43\,\cos 36°) = (25.275,\ 34.788) \end{aligned}$$

The arrow from A to B is (5.275, 0.147), and its length is $$\sqrt{27.826 + 0.022} = 5.28$$ NM. Nearly all of the separation is towards east. The two aircraft are almost equally far north.

(c) An arc is the radius times the angle in radians, and 1.5° is 0.02618 rad. At 40 NM the beam is $$40 \cdot 0.02618 = 1.05$$ NM wide. At 200 NM it is $$200 \cdot 0.02618 = 5.24$$ NM wide. Far out, the beam is wider than the required separation, so the direction alone can no longer tell two such aircraft apart.

(d) 0.1° is 0.001745 rad. Across the line of sight the uncertainty is $$40 \cdot 0.001745 = 0.070$$ NM at 40 NM and $$200 \cdot 0.001745 = 0.349$$ NM at 200 NM. Along the line of sight it is 0.05 NM at every distance. So at 40 NM the two are about equal, and at 200 NM the position is known seven times better along the ray than across it.

**Check.** (a) and (b) reach 5.28 NM on two roads. A rough picture agrees as well: the difference in direction alone makes an arc of about $$41.5 \cdot 6° \cdot 0.017453 = 4.35$$ NM, and the difference in distance is 3 NM. At a right angle to each other these give $$\sqrt{4.35^2 + 3^2} = 5.28$$ NM.

**Answer:** (a) 5.28 NM. (b) 5.28 NM again, nearly all of it towards east. (c) 1.05 NM and 5.24 NM. (d) 0.070 NM and 0.349 NM across, against 0.05 NM along.

A measurement in polar form has an error of a typical shape: short along the ray and, far out, long across it. Every user of a radar, a turning laser or a telescope has to keep that shape in mind.

</details>

**8.** The track of a compact disc is one long spiral. Problem 8 of lesson 6.1 said that it starts 25 mm from the centre, ends 58 mm from it, and passes the laser at 1.3 m/s. Neighbouring turns of the track are 0.0016 mm apart.

- (a) Write the track as a polar equation, with r in millimetres and θ in radians. How many turns does it have?
- (b) How long is the track? Treat every turn as a circle and add the circles up, as a sum of lesson 5.2.
- (c) How long does it play?
- (d) How far from the centre is the laser after 30 minutes? Is that halfway across the track?
- (e) Is it fair to treat a turn as a circle?

{% include figure.html name="pol-cd" caption="A spiral with a few turns, drawn far too coarse. On the disc, more than twenty thousand turns lie between the inner and the outer radius." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each full turn, 2π radians, adds 0.0016 mm to r. So

$$r = 25 + \frac{0.0016}{2\pi}\,\theta$$

From 25 mm to 58 mm the radius grows by 33 mm. That takes $$\tfrac{33}{0.0016} = 20\,625$$ turns.

(b) Turn number k is a circle with the radius $$25 + 0.0016\,k$$ and the length $$2\pi\,(25 + 0.0016\,k)$$. The lengths grow by the same amount from turn to turn, so they are an arithmetic sequence, and their sum is the number of turns times the mean of the first and the last. The mean radius is $$\tfrac{25 + 58}{2} = 41.5$$ mm.

$$\begin{aligned} 20\,625 \cdot 2\pi \cdot 41.5 &= 20\,625 \cdot 260.752 \\[4pt] &= 5\,378\,010 \text{ mm} \end{aligned}$$

The track is about 5.38 km long.

(c) $$\tfrac{5378}{1.3} = 4137$$ s, which is just under 69 minutes.

(d) In 30 minutes the laser reads $$1.3 \cdot 1800 = 2340$$ m, which is 2 340 000 mm. The first n turns have the mean radius $$25 + 0.0008\,n$$, so their length is $$2\pi\,n\,(25 + 0.0008\,n)$$. Divide the length by 2π: $$\tfrac{2\,340\,000}{2\pi} = 372\,423$$. That gives a quadratic equation for n:

$$\begin{aligned} &0.0008\,n^2 + 25\,n - 372\,423 = 0 \\[4pt] &n = \frac{-25 + \sqrt{625 + 1191.754}}{0.0016} \\[4pt] &\quad = \frac{-25 + 42.6234}{0.0016} = 11\,015 \end{aligned}$$

After 11 015 turns the radius is $$25 + 0.0016 \cdot 11\,015 = 42.62$$ mm. The laser has crossed $$\tfrac{17.62}{33} = 53\%$$ of the width of the track in $$\tfrac{30}{69} = 43\%$$ of the playing time. The inner turns are shorter, so they go by faster.

(e) Yes. During one turn the radius changes by 0.0016 mm out of at least 25 mm, less than one part in 15 000. The turn does not close, but its length differs from that of a circle by far less than the rounding here.

**Check.** The answer of (d) can be tested without the quadratic. The first 11 015 turns have the mean radius $$\tfrac{25 + 42.62}{2} = 33.81$$ mm, and $$11\,015 \cdot 2\pi \cdot 33.81 = 2\,339\,966$$ mm, which is 2340 m.

**Answer:** (a) $$r = 25 + \tfrac{0.0016}{2\pi}\theta$$, with 20 625 turns. (b) About 5.38 km. (c) Just under 69 minutes. (d) 42.62 mm. That is past the middle of the track, after less than half of the time. (e) Yes.

</details>

**9.** Astronomers describe the orbit of a planet in polar form, with the Sun at the pole:

$$r = \frac{p}{1 + e\,\cos\theta}$$

The direction θ is counted from the point where the planet is closest to the Sun. The number e is the eccentricity of lesson 5.12, and p is a length. Mars comes as close as 206.650 million km to the Sun and gets as far away as 249.261 million km (NASA Mars fact sheet).

- (a) For which directions is r smallest and largest? Find e and p from the two distances.
- (b) How far from the Sun is Mars a quarter of a turn after its closest point? And at θ = 60°?
- (c) Sunlight gets weaker with the square of the distance. How much more sunlight reaches Mars at its closest point than at its farthest?
- (d) Translate the equation into x and y, and show that it is an ellipse of lesson 5.12 whose centre is not at the Sun. Find the half axes a and b and the distance of the centre from the Sun.

{% include figure.html name="pol-orbit" caption="The orbit of Mars, drawn to scale. It looks like a circle. The Sun sits clearly to one side of the centre." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The top of the fraction is fixed, so r is smallest where the bottom is largest. That is at θ = 0°, where cos θ = 1, and r is largest at θ = 180°, where cos θ = −1.

$$\frac{p}{1 + e} = 206.650 \qquad \frac{p}{1 - e} = 249.261$$

Both equal p when multiplied out: $$206.650\,(1 + e) = 249.261\,(1 - e)$$. So

$$e = \frac{249.261 - 206.650}{249.261 + 206.650} = \frac{42.611}{455.911} = 0.09346$$

and $$p = 206.650 \cdot 1.09346 = 225.96$$ million km.

(b) At θ = 90° the cosine is 0, so r = p = 225.96 million km. At 60° the cosine is 0.5:

$$r = \frac{225.96}{1 + 0.04673} = 215.87$$

million km.

(c) $$\left(\tfrac{249.261}{206.650}\right)^2 = 1.2062^2 = 1.455$$. At its closest point Mars gets 45% more sunlight than at its farthest.

(d) Multiply by the bottom of the fraction: $$r + e\,r\cos\theta = p$$, so $$r = p - e\,x$$. Square both sides and use $$r^2 = x^2 + y^2$$:

$$\begin{aligned} &x^2 + y^2 = p^2 - 2\,p\,e\,x + e^2 x^2 \\[4pt] &\text{so}\quad (1 - e^2)\,x^2 + 2\,p\,e\,x + y^2 = p^2 \end{aligned}$$

Divide by $$1 - e^2$$ and write $$a = \tfrac{p}{1 - e^2}$$ and $$c = e\,a$$:

$$x^2 + 2\,c\,x + \frac{y^2}{1 - e^2} = p\,a$$

Complete the square by adding $$c^2$$ on both sides. On the right, $$p\,a + c^2 = (1 - e^2)\,a^2 + e^2 a^2 = a^2$$. So

$$\frac{(x + c)^2}{a^2} + \frac{y^2}{a^2\,(1 - e^2)} = 1$$

An ellipse with the centre (−c, 0) and the half axes a and $$b = a\sqrt{1 - e^2}$$. The Sun, at the pole, is c away from the centre. With the numbers, where the root of 0.991265 is 0.99562: $$1 - e^2 = 0.991265$$, so

$$\begin{aligned} a &= \frac{225.96}{0.991265} = 227.95 \\[4pt] c &= 0.09346 \cdot 227.95 = 21.30 \\[4pt] b &= 227.95 \cdot 0.99562 = 226.95 \end{aligned}$$

all in million km. The orbit is only 0.44% narrower than it is long. The Sun is 9.3% of the half axis away from the centre. Lesson 5.12 found the same for the Earth: the eccentricity of an orbit shows in the place of the Sun, not in the shape.

**Check.** The long axis must be the sum of the smallest and the largest distance: $$206.650 + 249.261 = 455.911 = 2 \cdot 227.956$$, and NASA lists 227.956 million km for a. The centre must be $$227.956 - 206.650 = 21.306$$ million km from the Sun. Both agree with (d) to within the rounding of e. One more point has to be looked at. Squaring can add points for which $$p - e\,x$$ is negative. That needs x above $$\tfrac{p}{e} = 2418$$, far outside the ellipse, so nothing was added.

**Answer:** (a) Smallest at 0°, largest at 180°. e = 0.09346 and p = 225.96 million km. (b) 225.96 and 215.87 million km. (c) 45% more. (d) An ellipse with a = 227.95, b = 226.95 and its centre 21.30 million km from the Sun.

</details>

**10.** The outline of a printed letter is stored as a chain of short curves, and each curve is given by three points. For the points $$P_0 = (0, 0)$$, $$P_1 = (4, 8)$$ and $$P_2 = (12, 0)$$ the curve is

$$\begin{aligned} &P(t) = (1 - t)^2\,P_0 + 2\,(1 - t)\,t\,P_1 + t^2\,P_2 \\[4pt] &\text{for } t \text{ from 0 to 1} \end{aligned}$$

It is called a Bézier curve.

- (a) Write x and y as formulas in t, and find the points for t = 0, 0.25, 0.5, 0.75 and 1.
- (b) Does the curve pass through $$P_1$$? What do the three weights add up to?
- (c) The curve can be built with nothing but the mixing of Step 6. Let A be the point at the fraction t of the way from $$P_0$$ to $$P_1$$, and B the point at the fraction t of the way from $$P_1$$ to $$P_2$$. Then take the point at the fraction t of the way from A to B. Do this for t = 0.25, and show that it gives the formula for every t.
- (d) The letter is printed three times as large. What happens to the point for t = 0.25, and what has to be stored for the larger letter?
- (e) In which direction does the curve leave $$P_0$$? Work out the point for t = 0.01.

{% include figure.html name="pol-bezier" caption="The three points, the curve, and the construction for t = 0.25. A lies a quarter of the way along the first side, B a quarter of the way along the second, and the point of the curve a quarter of the way from A to B." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$P_0$$ adds nothing. So

$$\begin{aligned} x &= 2\,(1 - t)\,t \cdot 4 + t^2 \cdot 12 = 8t + 4t^2 \\[4pt] y &= 2\,(1 - t)\,t \cdot 8 = 16t - 16t^2 \end{aligned}$$

| t | 0 | 0.25 | 0.5 | 0.75 | 1 |
| --- | --- | --- | --- | --- | --- |
| x | 0 | 2.25 | 5 | 8.25 | 12 |
| y | 0 | 3 | 4 | 3 | 0 |

(b) No. The height is $$y = 16\,t\,(1 - t)$$, a quadratic with its top at t = 0.5, where y = 4. The curve never gets higher than 4, and $$P_1$$ is at the height 8. The curve starts at $$P_0$$, ends at $$P_2$$, and is only pulled towards $$P_1$$. The three weights are the terms of $$\big((1 - t) + t\big)^2$$ by the binomial formula of lesson 5.8, so they add up to $$1^2 = 1$$ for every t. Each point of the curve is a mixture of the three points.

(c) For t = 0.25: A is a quarter of the way from (0, 0) to (4, 8), so A = (1, 2). B is a quarter of the way from (4, 8) to (12, 0), so B = (4 + 2, 8 − 2) = (6, 6). The arrow from A to B is (5, 4), and a quarter of it is (1.25, 1). The point is (2.25, 3), as in the table.

For every t: $$A = (1 - t)\,P_0 + t\,P_1$$ and $$B = (1 - t)\,P_1 + t\,P_2$$. The last mixture is

$$\begin{aligned} (1 - t)\,A + t\,B &= (1 - t)^2 P_0 + (1 - t)\,t\,P_1 \\[4pt] &\quad {} + t\,(1 - t)\,P_1 + t^2 P_2 \end{aligned}$$

and the two middle terms together are $$2\,(1 - t)\,t\,P_1$$.

(d) Multiply the three points by 3. Every point of the curve is a mixture of them, so it is multiplied by 3 as well: the point for t = 0.25 moves from (2.25, 3) to (6.75, 9). Only the three points have to be stored, at any size. The curve is worked out again from them, and it stays smooth however large the letter is printed.

(e) For t = 0.01: $$x = 0.08 + 0.0004 = 0.0804$$ and $$y = 0.16 - 0.0016 = 0.1584$$. The quotient is $$\tfrac{0.1584}{0.0804} = 1.970$$. The direction from $$P_0$$ to $$P_1$$ has the quotient $$\tfrac{8}{4} = 2$$. So the curve leaves $$P_0$$ in the direction of $$P_1$$, and by the same reasoning it arrives at $$P_2$$ from the direction of $$P_1$$. That makes it easy to join two such curves without a kink: put the end point and its two neighbours on one straight line.

**Check.** The table is its own check in one place: at t = 0.5 the construction of (c) gives the midpoints A = (2, 4) and B = (8, 4), and their midpoint is (5, 4).

**Answer:** (a) $$x = 8t + 4t^2,\ y = 16t - 16t^2$$. Points (0, 0), (2.25, 3), (5, 4), (8.25, 3), (12, 0). (b) No. The weights add up to 1. (c) A = (1, 2), B = (6, 6), point (2.25, 3). (d) It moves to (6.75, 9). Three points, each multiplied by 3. (e) Towards $$P_1$$.

</details>

### Stretch

**11.** Find the mistake. Each of the six short solutions below is wrong. Say what went wrong and give the right answer.

- (a) "The sum of the arrows (3, 40°) and (4, 130°) is (7, 170°)."
- (b) "The point (−4, 4) has $$\theta = \arctan\tfrac{4}{-4} = -45°$$, so it is (5.657, −45°)."
- (c) "On the ellipse $$x = 6\cos t,\ y = 2\sin t$$, the point in the direction 45° from the centre belongs to t = 45°. It is (4.243, 1.414)."
- (d) "Two paths: $$(1 + 2t,\ 3 - t)$$ and $$(7 - t,\ t)$$. The x-coordinates agree for t = 2. Then the y-coordinates are 1 and 2. They differ, so the paths do not cross."
- (e) "In $$r = 2\sin\theta$$ the sine is negative for θ between 180° and 360°. A distance cannot be negative, so there are no points there. The curve is half a circle."
- (f) "$$x = t^2,\ y = t^4$$ gives $$y = x^2$$. The curve is the whole parabola."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Polar addresses were added number by number. Go through x and y:

$$\begin{aligned} &3\,(\cos 40°,\ \sin 40°) \\[4pt] &\quad {} + 4\,(\cos 130°,\ \sin 130°) \\[4pt] &\quad = (2.298 - 2.571,\ \ 1.928 + 3.064) \\[4pt] &\quad = (-0.273,\ 4.992) \end{aligned}$$

The length is $$\sqrt{0.0745 + 24.920} = 5.00$$. The point lies in the second quarter, and the plain arctangent of $$\tfrac{4.992}{0.273} = 18.29$$ is 86.87°, so θ = 180° − 86.87° = 93.13°. The sum is (5, 93.13°). The two arrows are 90° apart, so they make a right triangle with the sides 3, 4 and 5.

(b) The plain arctangent was used without a look at the quarter. The point lies to the left and above, in the second quarter, so θ = 180° − 45° = 135°. The point is (5.657, 135°).

(c) The parameter was taken for the direction. The point (4.243, 1.414) lies in the direction $$\arctan\tfrac{1.414}{4.243} = \arctan 0.3333 = 18.43°$$. A point in the direction 45° has y = x, so $$2\sin t = 6\cos t$$ and $$\tan t = 3$$. That gives t = 71.57°. A right triangle with the sides 1 and 3 has the hypotenuse $$\sqrt{10}$$, so $$\cos t = \tfrac{1}{\sqrt{10}} = 0.31623$$ and $$\sin t = \tfrac{3}{\sqrt{10}} = 0.94868$$. The point is $$(6 \cdot 0.31623,\ 2 \cdot 0.94868) = (1.897,\ 1.897)$$.

(d) One parameter was used for both paths. That tests whether the two movers meet, and they do not. For the paths, give the second one its own parameter s:

$$1 + 2t = 7 - s \qquad 3 - t = s$$

Put the second into the first: $$1 + 2t = 7 - 3 + t$$, so t = 3 and s = 0. The paths cross at (7, 0). The first mover is there at the time 3, and the second starts there.

(e) A negative r was thrown away. At θ = 210° the formula gives r = −1, and the address (−1, 210°) is the point (1, 30°). That point was already on the curve, because $$2\sin 30° = 1$$. So the second half turn draws the same points again. Translated, $$r^2 = 2\,r\sin\theta$$ is $$x^2 + (y - 1)^2 = 1$$, a whole circle.

(f) The range was forgotten. $$x = t^2$$ is never negative, so the curve is only the right half of the parabola, and it is drawn twice: once for negative t, coming in, and once for positive t, going out.

**Check.** For (a), the law of cosines must agree. The angle between the arrows is 90°, and when two arrows are put tip to tail, the triangle has the angle 180° − 90° = 90° between them. So the length of the sum is $$\sqrt{9 + 16} = 5$$. For (c): $$1.897^2/36 + 1.897^2/4 = 0.100 + 0.900 = 1.000$$, so the point is on the ellipse.

**Answer:** (a) (5, 93.13°). (b) (5.657, 135°). (c) t = 71.57°, the point (1.897, 1.897). (d) The paths cross at (7, 0). The movers do not meet. (e) A whole circle with the centre (0, 1) and the radius 1. (f) The right half of the parabola.

</details>

**12.** A bicycle rolls to the right at 7 m/s. Its wheels have the radius 0.35 m. A pebble is stuck in the tyre, and at t = 0 it touches the road at the origin.

- (a) How fast does the wheel turn, in radians a second? Where is the hub after t seconds?
- (b) Seen from the hub, the pebble starts straight below and goes around clockwise. Write its place as seen from the hub. Add the two motions to get the place of the pebble over the road.
- (c) Where is the pebble after a quarter turn, a half turn, three quarters of a turn and a full turn? How far apart are two points at which it touches the road?
- (d) How far does the pebble move in the first 0.01 s after it has touched the road, and in which direction? How far does it move in the 0.01 s around its highest point? What do the two answers say about a rolling wheel?
- (e) A wheel of a train rolls on a circle of the radius 0.46 m. Its flange, the rim that keeps it on the rail, reaches out to 0.50 m and so hangs below the top of the rail. Follow a point on the edge of the flange that starts straight below the hub. Where is it after the wheel has turned by 0.2 rad?

{% include figure.html name="pol-cycloid" caption="The wheel at five moments of one turn, and the path of the pebble. The pebble comes down to the road, stops for an instant, and goes up again." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A wheel that rolls without sliding moves forward by one arc for every angle that it turns, so by lesson 6.1 the speed is the radius times the angular speed: $$\omega = \tfrac{7}{0.35} = 20$$ rad/s. The hub moves in a straight line at the height of the radius: after t seconds it is at (7t, 0.35).

(b) After t seconds the wheel has turned by 20t radians. A point that starts straight below the centre and goes clockwise moves first to the left and up. So, seen from the hub, the pebble is at

$$(-0.35\,\sin 20t,\ \ -0.35\,\cos 20t)$$

At t = 0 this is (0, −0.35), straight below. Add the place of the hub:

$$x = 7t - 0.35\,\sin 20t \qquad y = 0.35 - 0.35\,\cos 20t$$

(c) A quarter turn is the angle $$\tfrac{\pi}{2}$$, reached at $$t = \tfrac{\pi}{40} = 0.07854$$ s, when the hub has moved by $$7 \cdot 0.07854 = 0.5498$$ m.

| turn | angle 20t | sin | cos | x | y |
| --- | --- | --- | --- | --- | --- |
| quarter | π/2 | 1 | 0 | 0.5498 − 0.35 = 0.200 | 0.350 |
| half | π | 0 | −1 | 1.0996 | 0.700 |
| three quarters | 3π/2 | −1 | 0 | 1.6493 + 0.35 = 1.999 | 0.350 |
| full | 2π | 0 | 1 | 2.199 | 0 |

The pebble touches the road again 2.199 m further on. That is $$2\pi \cdot 0.35$$, the circumference of the wheel.

(d) At t = 0.01 s the angle is 0.2 rad, with $$\sin 0.2 = 0.19867$$ and $$\cos 0.2 = 0.98007$$.

$$\begin{aligned} x &= 0.07 - 0.35 \cdot 0.19867 \\[4pt] &= 0.07 - 0.06953 = 0.00047 \\[4pt] y &= 0.35 \cdot (1 - 0.98007) = 0.00698 \end{aligned}$$

The pebble has moved 7.0 mm, almost straight up, and less than half a millimetre forward. In the same time the bicycle has moved 70 mm.

Around the top, take the 0.01 s from the angle π − 0.1 to the angle π + 0.1. The heights at both ends are equal. The sine goes from $$\sin(\pi - 0.1) = 0.09983$$ to $$\sin(\pi + 0.1) = -0.09983$$, so

$$\begin{aligned} \Delta x &= 7 \cdot 0.01 + 0.35 \cdot 2 \cdot 0.09983 \\[4pt] &= 0.07 + 0.06988 \\[4pt] &= 0.1399 \end{aligned}$$

The pebble moves 140 mm forward, twice as far as the bicycle. So the lowest point of a rolling wheel stands still on the road for an instant, and the highest point moves at twice the speed of the vehicle. The first fact is what grip means: the tyre does not slide over the road. The second can be seen in a photo of a passing bicycle, where the spokes are sharp at the bottom of the wheel and blurred at the top.

(e) The centre moves by the rolling radius times the angle, and the point goes around at the radius of the flange. With the angle φ in radians:

$$x = 0.46\,\varphi - 0.50\,\sin\varphi \qquad y = 0.46 - 0.50\,\cos\varphi$$

For φ = 0.2: $$x = 0.092 - 0.50 \cdot 0.19867 = 0.092 - 0.0993 = -0.0073$$ and $$y = 0.46 - 0.50 \cdot 0.98007 = -0.030$$. The point is 7.3 mm behind the place where it started, and still 30 mm below the top of the rail. While the train moves forward, this point has moved backwards. At every moment some part of a moving train is moving the other way.

**Check.** In (d) the two distances must fit the speeds. Seen from the hub the pebble moves at $$0.35 \cdot 20 = 7$$ m/s. At the top this adds to the 7 m/s of the hub, which gives 14 m/s and 140 mm in 0.01 s. At the bottom it is opposite to the hub, which gives 0 m/s. The 7.0 mm of the first 0.01 s are the start of the way up.

**Answer:** (a) 20 rad/s, hub at (7t, 0.35). (b) $$x = 7t - 0.35\sin 20t,\ y = 0.35 - 0.35\cos 20t$$. (c) (0.200, 0.350), (1.100, 0.700), (1.999, 0.350), (2.199, 0). The touching points are 2.199 m apart. (d) 7.0 mm, almost straight up, against 140 mm forward at the top. The bottom of a rolling wheel is at rest, and the top moves at twice the speed. (e) At (−0.0073, −0.030): it has moved backwards.

</details>

**13.** Three proofs.

- (a) Show that $$r = 6\cos\theta + 8\sin\theta$$ is a circle through the pole, and find its centre and its radius. Then write the right side as one wave, as in lesson 6.11, and say what the amplitude and the phase of that wave mean for the circle.
- (b) Show that the point $$x = \dfrac{1 - t^2}{1 + t^2},\ y = \dfrac{2t}{1 + t^2}$$ lies on the unit circle for every number t. Find the points for $$t = \tfrac{1}{2}$$, $$\tfrac{2}{3}$$ and $$\tfrac{1}{4}$$. Which right triangles with whole-number sides do they give? Which point of the circle is never reached? Work out $$\tfrac{y}{1 + x}$$. What is t in the picture?
- (c) Show from the translation of Step 1 that the distance between two points in polar form is given by the law of cosines. What does the formula give for two points in the same direction, in opposite directions, and in directions at a right angle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiply by r: $$r^2 = 6\,r\cos\theta + 8\,r\sin\theta$$, so $$x^2 + y^2 = 6x + 8y$$. Bring everything to the left and complete both squares:

$$(x - 3)^2 + (y - 4)^2 = 9 + 16 = 25$$

A circle with the centre (3, 4) and the radius 5. The pole lies on it, because $$9 + 16 = 25$$.

By lesson 6.11, $$6\cos\theta + 8\sin\theta = 10\,\cos(\theta - 53.13°)$$: the amplitude is $$\sqrt{36 + 64} = 10$$, and the phase is the direction of the point (6, 8), which is $$\arctan\tfrac{8}{6} = 53.13°$$. The amplitude 10 is the diameter of the circle. The phase 53.13° is the direction in which the centre (3, 4) lies. So the equation says: r is the diameter times the cosine of the angle between the direction θ and the diameter through the pole. That is the right-angled triangle of Step 4 once more, with the diameter turned to 53.13°.

The same steps work for any numbers: $$r = 2a\cos\theta + 2b\sin\theta$$ is the circle through the pole with the centre (a, b).

(b) Add the squares:

$$\begin{aligned} x^2 + y^2 &= \frac{(1 - t^2)^2 + 4t^2}{(1 + t^2)^2} \\[4pt] &= \frac{1 - 2t^2 + t^4 + 4t^2}{(1 + t^2)^2} = \frac{(1 + t^2)^2}{(1 + t^2)^2} \\[4pt] &= 1 \end{aligned}$$

For $$t = \tfrac{1}{2}$$: $$x = \tfrac{3/4}{5/4} = \tfrac{3}{5}$$ and $$y = \tfrac{1}{5/4} = \tfrac{4}{5}$$. For $$t = \tfrac{2}{3}$$: $$x = \tfrac{5/9}{13/9} = \tfrac{5}{13}$$ and $$y = \tfrac{4/3}{13/9} = \tfrac{12}{13}$$. For $$t = \tfrac{1}{4}$$: $$x = \tfrac{15/16}{17/16} = \tfrac{15}{17}$$ and $$y = \tfrac{1/2}{17/16} = \tfrac{8}{17}$$.

Each point gives a right triangle with whole-number sides: 3, 4, 5, then 5, 12, 13, then 8, 15, 17. Every fraction t between 0 and 1 gives one. With $$t = \tfrac{m}{n}$$ the sides are $$n^2 - m^2$$, $$2mn$$ and $$n^2 + m^2$$.

The point (−1, 0) is never reached. For x = −1 the top would have to be the negative of the bottom, $$1 - t^2 = -1 - t^2$$, which is false for every t.

For the meaning of t, work out $$\tfrac{y}{1 + x}$$. The bottom is $$1 + x = \tfrac{2}{1 + t^2}$$, so

$$\frac{y}{1 + x} = \frac{2t}{1 + t^2} \cdot \frac{1 + t^2}{2} = t$$

The quotient $$\tfrac{y}{1 + x}$$ is the slope of the line from (−1, 0) to the point. So t is that slope: draw a line with the slope t through (−1, 0), and it meets the circle again at the point for t. This also explains the missing point. Lesson 6.8 met the same quotient as $$\tan\tfrac{\theta}{2} = \tfrac{\sin\theta}{1 + \cos\theta}$$, so t is the tangent of half the angle of the point.

(c) The two points are $$(r_1\cos\theta_1,\ r_1\sin\theta_1)$$ and $$(r_2\cos\theta_2,\ r_2\sin\theta_2)$$. The square of their distance is

$$(r_1\cos\theta_1 - r_2\cos\theta_2)^2 + (r_1\sin\theta_1 - r_2\sin\theta_2)^2$$

Multiply out. The squares give $$r_1^2\,(\cos^2\theta_1 + \sin^2\theta_1) + r_2^2\,(\cos^2\theta_2 + \sin^2\theta_2) = r_1^2 + r_2^2$$. The mixed terms give $$-2\,r_1 r_2\,(\cos\theta_1\cos\theta_2 + \sin\theta_1\sin\theta_2)$$, and the bracket is $$\cos(\theta_1 - \theta_2)$$ by lesson 6.8. So

$$d^2 = r_1^2 + r_2^2 - 2\,r_1 r_2\,\cos(\theta_1 - \theta_2)$$

In the same direction the cosine is 1, and $$d^2 = (r_1 - r_2)^2$$: the distance is the difference of the two distances. In opposite directions the cosine is −1, and $$d^2 = (r_1 + r_2)^2$$: the distances add. At a right angle the cosine is 0, and the formula is Pythagoras.

**Check.** For (a), test one direction. At θ = 0° the equation gives r = 6, the point (6, 0), and $$(6 - 3)^2 + (0 - 4)^2 = 25$$. For (b), test $$t = 2$$, a value above 1: $$x = \tfrac{-3}{5}$$ and $$y = \tfrac{4}{5}$$, on the circle and in the second quarter, as a slope of 2 from (−1, 0) demands.

**Answer:** (a) Centre (3, 4), radius 5. The amplitude is the diameter, and the phase is the direction of the centre. (b) $$\left(\tfrac{3}{5}, \tfrac{4}{5}\right)$$, $$\left(\tfrac{5}{13}, \tfrac{12}{13}\right)$$, $$\left(\tfrac{15}{17}, \tfrac{8}{17}\right)$$. The point (−1, 0) is missing. t is the slope of the line from (−1, 0), and the tangent of half the angle. (c) $$d^2 = r_1^2 + r_2^2 - 2r_1r_2\cos(\theta_1 - \theta_2)$$.

</details>

## In a paper

Richard O. Duda and Peter E. Hart, "Use of the Hough Transformation To Detect Lines and Curves in Pictures", Communications of the ACM, volume 15, number 1, 1972.

A camera picture has been reduced to dots, one dot wherever the brightness changes sharply. The edges of things show up as rows of dots. A program is to find the straight lines on which many dots lie. The points that a robot's laser collects pose the same problem: which of them make a wall?

The plain way is to try the line through every pair of dots and to count how many other dots lie on it. For n dots there are $$\tfrac{n(n-1)}{2}$$ pairs. In 1962 Paul Hough patented a way around this, and the paper explains it and repairs a weakness. The idea is to turn the question round. Do not ask which dots lie on a given line. Ask, for each dot, which lines pass through it.

For that, a line has to be stored as a pair of numbers. Hough used the slope and the intercept. The paper says what is wrong with them:

> Unfortunately, both the slope and the intercept are unbounded, which complicates the application of the technique.

A line that runs straight up has no slope at all, and a line that is nearly as steep has a huge one. No table can have a row for every possible slope. The authors use another pair of numbers:

> this parameterization specifies a straight line by the angle θ of its normal and its algebraic distance ρ from the origin.

This is the normal form of Step 5, with the paper's θ for the direction α and its ρ for the distance d:

$$x\,\cos\theta + y\,\sin\theta = \rho$$

"Algebraic distance" means that ρ may be negative. The paper lets θ run over half a turn only, from 0° to 180°, and gives ρ a sign in return. Step 5 let the direction run all the way round and kept the distance positive. These are two names for the same line, in the manner of Step 2. The line with d = 2 and α = 210° is the paper's line with θ = 30° and ρ = −2.

Both of the paper's numbers stay within bounds. The angle lies in half a turn, and ρ can never be larger in size than the distance of the farthest dot from the origin. A table with a fixed number of rows and columns can hold every line that matters.

**A dot becomes a wave.** Take one dot, $$(x_i, y_i)$$. A line (θ, ρ) passes through it exactly when the dot satisfies the equation of the line:

$$\rho = x_i\,\cos\theta + y_i\,\sin\theta$$

For every direction θ of the normal there is one such line, and this formula gives its ρ. Now draw ρ against θ. The right side is a cosine part plus a sine part, and lesson 6.11 made one wave of that: $$R\,\cos(\theta - \varphi)$$, where R and φ are the length and the direction of the arrow $$(x_i, y_i)$$. Those are the polar coordinates of the dot. So in the picture of θ and ρ, each dot is a wave. Its amplitude is the distance of the dot from the origin, and its phase is the direction of the dot. The paper calls the curves sinusoidal and leaves it there.

Then comes a sentence of a kind that you will meet in many papers:

> It is easy to show that the curves corresponding to colinear figure points have a common point of intersection.

Show it. Suppose some dots lie on one line, the line with the numbers $$(\theta_0, \rho_0)$$. Each of these dots satisfies $$x_i\cos\theta_0 + y_i\sin\theta_0 = \rho_0$$. Read this as a statement about the wave of the dot: at $$\theta = \theta_0$$ the wave has the height $$\rho_0$$. So the waves of all these dots pass through the one point $$(\theta_0, \rho_0)$$. It was indeed easy, once the equation is read in both directions. The paper collects four such readings:

> Property 1. A point in the picture plane corresponds to a sinusoidal curve in the parameter plane.
>
> Property 2. A point in the parameter plane corresponds to a straight line in the picture plane.
>
> Property 3. Points lying on the same straight line in the picture plane correspond to curves through a common point in the parameter plane.
>
> Property 4. Points lying on the same curve in the parameter plane correspond to lines through the same point in the picture plane.

**A case small enough for paper.** Here are six dots of our own. Four of them lie on the line x + y = 6.

| dot | (1, 5) | (2, 4) | (4, 2) | (5, 1) | (0, 1) | (4, 5) |
| --- | --- | --- | --- | --- | --- | --- |
| distance R | 5.099 | 4.472 | 4.472 | 5.099 | 1 | 6.403 |
| direction φ | 78.69° | 63.43° | 26.57° | 11.31° | 90° | 51.34° |

{% include figure.html name="pol-hough" caption="Left: six dots, four of them on one line. Right: the wave of each dot. The waves of the four dots on the line pass through one point, at 45° and 4.243. The other two waves pass elsewhere." %}

The normal of the line x + y = 6 points to 45°, and the line is $$\tfrac{6}{\sqrt{2}} = 4.243$$ from the origin. Test the first wave there: $$5.099\,\cos(45° - 78.69°) = 5.099 \cdot 0.83205 = 4.243$$. The other three give the same.

**The vote.** Finding the exact points where waves cross would cost as much as testing all pairs. The method does something cheaper. It cuts the plane of θ and ρ into cells. For each dot and for each of a few chosen angles it works out ρ and adds one to the cell in which that value falls. The paper calls the table of counts an accumulator. A cell with a high count is a line with many dots.

Do it for the six dots, with the four angles 0°, 45°, 90° and 135° and with cells that are 1 wide. At 0° the formula gives ρ = x, at 90° it gives ρ = y, at 45° it gives $$0.7071\,(x + y)$$, and at 135° it gives $$0.7071\,(y - x)$$.

| dot | 0° | 45° | 90° | 135° |
| --- | --- | --- | --- | --- |
| (1, 5) | 1 | 4.243 | 5 | 2.828 |
| (2, 4) | 2 | 4.243 | 4 | 1.414 |
| (4, 2) | 4 | 4.243 | 2 | −1.414 |
| (5, 1) | 5 | 4.243 | 1 | −2.828 |
| (0, 1) | 0 | 0.707 | 1 | 0.707 |
| (4, 5) | 4 | 6.364 | 5 | 0.707 |

In the column for 45°, four values fall into the cell from 4 to 5. No other cell of the table holds more than two. So four dots lie on a line whose normal points to 45° and which is between 4 and 5 away from the origin. The cells with two votes are real lines as well, each through two dots: at 0° the value 4 is the line x = 4 through (4, 2) and (4, 5).

**The cost.** For n dots and $$d_1$$ angles the method works out $$n \cdot d_1$$ values. The paper states the result:

> Thus the computation required grows linearly with the number of figure points.

For the six dots that is 24 values against 15 pairs, and nothing is gained. For 1000 dots and the nine angles of the paper's own example it is 9000 values against 499 500 pairs.

**The paper's example.** The authors apply the method to a picture of a box, 120 by 120 picture elements. They sample θ at nine angles, 20° apart, and cut ρ into 86 cells that are 2 wide. The number 86 can be explained with Pythagoras. The rows of the printed table run from −85 to 85. Half the diagonal of a square of 120 by 120 is $$60\sqrt{2} = 84.85$$. So the numbers fit an origin in the middle of the picture, from which no dot is further away than 84.85. The paper does not say where its origin is. This is our reading of its table.

The largest count stands at θ = 0° in the cell that starts at ρ = −5. With the normal along the x-axis the line runs straight up, and it lies between 3 and 5 picture elements to the left of the middle. The paper names it: the middle vertical edge of the box. Nine cells pass a threshold of 35 votes, and each of them is a real edge.

The authors are frank about the two edges that were not found. One had too few dots. The other, they write, was lost because "it fell between the lines at θ = 80° and θ = 100°". And:

> The 20° angular quantization interval was chosen to keep the accumulator array small. Clearly, we were fortunate to have found as many lines as we did, and a smaller quantization interval would have to be used in practice.

You can rebuild the loss with numbers. The following row of dots is ours, not the paper's. Take 60 dots in a level row, at y = 20 and x from −30 to 29. The normal of a level line points to 90°, and 90° is not among the nine angles 0°, 20°, 40° and so on. At 90° all 60 dots would give ρ = 20, and one cell would hold 60 votes. At 80° the formula gives

$$\rho = x\,\cos 80° + 20\,\sin 80° = 0.17365\,x + 19.696$$

which runs from 14.49 for x = −30 to 24.73 for x = 29. The 60 votes are spread over a stretch of 10.2, and that is six cells of the paper's table. No cell gets more than 12 votes. At 100° the same happens. The edge is in the picture, and the vote does not see it.

One more limit is named in the paper: "the technique finds colinear points without regard to contiguity". Dots that lie far apart and belong to different things vote together. In the table of the six dots, the cell with (0, 1) and (4, 5) is such a line.

At the end the paper turns to circles. A circle needs three numbers, two for the centre and one for the radius, so the table of counts gets three dimensions, and the paper warns that the work grows quickly with the number of parameters.

Everything here was done with the tools of this lesson and of lesson 6.11: the normal form of a line, the polar coordinates of a dot, one wave from a cosine part and a sine part, and a table. The step that made the method practical was a change of description. In slope and intercept the table of lines has no end. In angle and distance it fits on a page.

## In code

Optional. Nothing later depends on it.

The program brings the lesson together. A robot stands near the corner of a room. The nearest point of one wall is 2.0 m away in the direction 20°, and the nearest point of the other is 1.5 m away in the direction 110°. The program makes the readings of the laser with the formula of Step 5, turns them into points with the formulas of Step 1, and lets the points vote as in the paper.

```python
"""A lidar scan is turned into points, and the points vote for the walls."""
import math

# Each wall: (distance of its nearest point, direction of that point).
WALLS = [(2.0, 20), (1.5, 110)]


def scan(walls):
    """One reading for every whole degree: (direction, distance)."""
    readings = []
    for deg in range(-10, 141):
        hits = [d / math.cos(math.radians(deg - a))
                for d, a in walls if abs(deg - a) < 90]
        readings.append((deg, min(hits)))
    return readings


def to_points(readings):
    """Polar readings to rectangular points."""
    return [(r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))
            for deg, r in readings]


def vote(points, step, cell=0.1):
    """For every sampled angle, each point votes for the line through it."""
    counts = {}
    for x, y in points:
        for theta in range(0, 180, step):
            rho = (x * math.cos(math.radians(theta))
                   + y * math.sin(math.radians(theta)))
            key = (theta, round(rho / cell))
            counts[key] = counts.get(key, 0) + 1
    return counts


def strongest(counts, how_many, cell=0.1):
    """The cells with the most votes: (votes, angle, rho)."""
    best = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return [(n, theta, k * cell) for (theta, k), n in best[:how_many]]


def show(cells):
    """Print cells as lines of text."""
    for n, theta, rho in cells:
        print(f"  {n:3d} votes: normal at {theta:3d} degrees,"
              f" distance {rho:.1f} m")


if __name__ == "__main__":
    readings = scan(WALLS)
    points = to_points(readings)
    print(f"{len(readings)} readings")
    for (deg, r), (x, y) in list(zip(readings, points))[::50]:
        print(f"  direction {deg:4d}, distance {r:.3f} m"
              f"  ->  x = {x:6.3f}, y = {y:.3f}")
    print("strongest cells with an angle every 5 degrees:")
    show(strongest(vote(points, 5), 4))
```

```text
151 readings
  direction  -10, distance 2.309 m  ->  x =  2.274, y = -0.401
  direction   40, distance 2.128 m  ->  x =  1.630, y = 1.368
  direction   90, distance 1.596 m  ->  x =  0.000, y = 1.596
  direction  140, distance 1.732 m  ->  x = -1.327, y = 1.113
strongest cells with an angle every 5 degrees:
   85 votes: normal at 110 degrees, distance 1.5 m
   68 votes: normal at  20 degrees, distance 2.0 m
   44 votes: normal at 105 degrees, distance 1.5 m
   42 votes: normal at 115 degrees, distance 1.5 m
```

The two walls stand out. The corner of the room lies in the direction 56.87°. The 67 readings from −10° to 56° fall on the first wall and the 84 readings from 57° to 140° on the second. Each wall gets one vote more than that, from the reading of the other wall that lies next to the corner. The cells at 105° and 115° show what a wall does at a wrong angle that is close to the right one: it still collects votes, but only about half as many. A program keeps a cell only if it beats its neighbours.

**Your turn.** The paper sampled the angle every 20°. Run the vote with a step of 20 and explain what happens to each wall. Then take the two walls that the step of 5 found, and work out where they meet. For that, write a function `corner` that solves the two equations in normal form, as in lesson 1.7.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def corner(line1, line2):
    """Where two lines in normal form (angle, rho) meet."""
    (t1, p1), (t2, p2) = line1, line2
    a, b = math.cos(math.radians(t1)), math.sin(math.radians(t1))
    c, d = math.cos(math.radians(t2)), math.sin(math.radians(t2))
    det = a * d - b * c
    return (p1 * d - b * p2) / det, (a * p2 - p1 * c) / det


points = to_points(scan(WALLS))
print("strongest cells with an angle every 20 degrees:")
show(strongest(vote(points, 20), 4))
(_, t1, p1), (_, t2, p2) = strongest(vote(points, 5), 2)
x, y = corner((t1, p1), (t2, p2))
print(f"corner at x = {x:.3f}, y = {y:.3f}")
print(f"that is {math.hypot(x, y):.3f} m away,"
      f" in the direction {math.degrees(math.atan2(y, x)):.2f} degrees")
```

```text
strongest cells with an angle every 20 degrees:
   68 votes: normal at  20 degrees, distance 2.0 m
   24 votes: normal at 100 degrees, distance 1.4 m
   23 votes: normal at 100 degrees, distance 1.5 m
   21 votes: normal at 120 degrees, distance 1.4 m
corner at x = 1.366, y = 2.094
that is 2.500 m away, in the direction 56.87 degrees
```

The wall with its normal at 20° is found with all its 68 votes, because 20° is one of the sampled angles. The wall with its normal at 110° lies exactly between 100° and 120°. Its 84 points are spread over several cells at both of those angles, and the best of them holds 24 votes. In this clean room that still stands out a little. In a real scan, with furniture between the walls, it would not. This is the loss that the paper reported for one edge of its box.

The corner solves $$x\cos 20° + y\sin 20° = 2.0$$ and $$x\cos 110° + y\sin 110° = 1.5$$. It is 2.5 m from the robot. That fits a right triangle with the sides 2.0, 1.5 and 2.5, because the two walls are at a right angle. The direction fits as well: $$20° + \arctan\tfrac{1.5}{2.0} = 20° + 36.87° = 56.87°$$.

</details>
