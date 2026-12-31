---
title: "Vectors in the Plane"
description: "A cyclist rides north at 8 m/s, and a wind of 6 m/s blows squarely across the road. The rider feels a wind of 10 m/s, mostly from ahead. Speeds, moves and forces have a direction, and one number cannot hold that. This lesson treats such quantities as vectors. You learn to write an arrow as two numbers and back, to add and subtract moves, velocities and forces, to find how much of one vector lies along another, and to get an angle from the dot product without drawing anything."
level: Intermediate
time: 130 min
math: true
prereqs:
  - /math/trigonometry/any-triangle/
  - /math/trigonometry/adding-waves/
next:
  - /math/trigonometry/polar-coordinates-and-parametric-curves/
---

## The problem

A cyclist rides due north on a flat, straight road at 8 m/s, which is about 29 km/h. The weather report says: wind from the west, 6 m/s. The wind crosses the road at a right angle. It comes neither from ahead nor from behind.

What does the rider feel? Three guesses come up again and again:

- 6 m/s from the left, because that is what the wind is
- 8 + 6 = 14 m/s, because the riding and the wind are both there
- 8 m/s from ahead, because a wind from the side cannot matter along the road

The rider feels a wind of 10 m/s. It comes from ahead and from the left, 36.87° off the nose of the bike. A wind that blows squarely across the road feels mostly like a headwind.

{% include figure.html name="vec-cyclist" caption="Seen from above. The rider moves north at 8 m/s and the air moves east at 6 m/s. Seen from the saddle, the air comes at the rider at 10 m/s, from ahead and from the left." %}

It gets stranger. Let the same wind come from the south-west, from behind the rider's left shoulder. Now the wind helps, because part of it pushes along the road. A flag at the roadside shows it, pointing ahead and to the right. The rider still feels wind in the face, 5.67 m/s from ahead and from the left.

Cyclists say that the wind is always against them. This lesson shows how much truth there is in that, and it puts numbers on it.

All three guesses fail for one reason. They treat the riding and the wind as plain numbers, and each of the two has a size and a direction. A quantity with a size and a direction is called a **vector**. Lesson 6.11 already used arrows and put them tip to tail to add waves. This lesson makes the arrows a tool of their own. After it you can do the following:

- write an arrow as two numbers, its components, and get the arrow back from them
- add and subtract moves, velocities and forces, however many there are
- find how much of a vector lies along a chosen direction, such as how much a wind helps along a road
- find the angle between two vectors from their components alone

## Building the idea

### Step 1: Some quantities need a direction

A mass of 70 kg, a temperature of 20 °C, a time of 3 hours: each is settled by one number. Such a quantity is called a **scalar**.

A move of 5 km is not settled by one number. Where to? A push of 400 N is not settled either. Which way? Moves, velocities and forces need a size and a direction. They are vectors, and the picture of a vector is an arrow. Its length shows the size, and it points in the direction.

This lesson writes a vector as a letter with a small arrow on top, $$\vec{v}$$. The size of the vector is written $$\lvert\vec{v}\rvert$$ and is called its **length**, whatever the unit is. The length is a plain number and is never negative. For a velocity, the length has a name of its own, the speed. The rider's velocity is "8 m/s towards north". The rider's speed is 8 m/s.

Two rules belong to the picture.

**An arrow may be drawn anywhere.** A vector says how far and which way. It does not say from where. The wind of the opening is the same vector at every point of the road. Two arrows with the same length and the same direction are the same vector, wherever they are drawn. This is what allowed lesson 6.11 to pick an arrow up and put it on the tip of another.

**Two vectors are equal only if size and direction both agree.** Two cars that drive at 50 km/h, one towards north and one towards east, have the same speed and different velocities.

{% include figure.html name="vec-same" caption="Left: three arrows with the same length and the same direction. They are one vector, drawn three times. Right: two arrows of the same length that point in different directions. They are different vectors." %}

| quantity | scalar or vector |
| --- | --- |
| the 30 km a boat has sailed | scalar: the length of its path |
| where the boat is now, seen from the harbour | vector: a distance and a direction |
| speed | scalar |
| velocity | vector |
| mass | scalar |
| weight, the pull of the Earth on a body | vector: it points down |

### Step 2: Components: an arrow as two numbers

Arrows on paper are slow to work with. Lesson 6.10 showed it: every sum of two arrows was a triangle to be solved. Numbers are faster, and two numbers are enough for an arrow in the plane.

Choose two directions at a right angle. On a map the usual choice is x towards east and y towards north. Every arrow is then so much east and so much north. These two numbers are the **components** of the vector, and they are written in a bracket:

$$\vec{v} = (v_x,\ v_y)$$

The rider moves 0 m/s towards east and 8 m/s towards north, so the velocity is (0, 8). The wind from the west blows towards east, so it is (6, 0). A negative component points west or south.

**From length and direction to components.** Let the arrow have the length v, and let θ be its direction, counted from the x-axis and counter-clockwise, as on the unit circle of lesson 6.3. The tip of the arrow is then the point at the angle θ on a circle of radius v:

$$v_x = v\,\cos\theta \qquad v_y = v\,\sin\theta$$

This holds in every quarter of the plane, and the signs come out by themselves.

| length | direction θ | components |
| --- | --- | --- |
| 10 | 30° | (8.660, 5.000) |
| 6 | 135° | (−4.243, 4.243) |
| 8 | −90° | (0, −8) |

**From components to length and direction.** The two components are the legs of a right triangle, and the arrow is its hypotenuse. The direction is the angle of the point $$(v_x, v_y)$$, and lesson 6.6 has the function for it:

$$\lvert\vec{v}\rvert = \sqrt{v_x^2 + v_y^2} \qquad \theta = \operatorname{atan2}(v_y,\ v_x)$$

This is the recipe of lesson 6.11 once more. There the amplitude and the phase of a wave were the length and the direction of the point (a, b).

| components | length | direction θ |
| --- | --- | --- |
| (−5, 12) | 13 | 112.62° |
| (8, −6) | 10 | −36.87° |
| (−3, −3) | 4.243 | −135° |

The last row is the one to watch. The plain arctangent of $$\tfrac{-3}{-3} = 1$$ is 45°, and that is the direction of (3, 3), the opposite arrow. The point (−3, −3) lies in the third quarter, and atan2 takes the quarter into account.

{% include figure.html name="vec-components" caption="Left: an arrow of length 10 at 30° and its two components. Right: the same idea with a compass direction. An azimuth is counted from north and clockwise, so the sine gives the part towards east and the cosine the part towards north." %}

**Compass directions.** Sailors, pilots and surveyors give a direction as an azimuth, counted from north and clockwise, as in lesson 6.10. The angle is then measured from the north axis, and sine and cosine change places:

$$\begin{aligned} &\text{east} = v\,\sin(\text{azimuth}) \\[4pt] &\text{north} = v\,\cos(\text{azimuth}) \end{aligned}$$

A leg of 20 km towards the azimuth 240° has the components $$20\,\sin 240° = -17.321$$ km towards east and $$20\,\cos 240° = -10.000$$ km towards north. The way back to an azimuth is atan2(east, north), as in lesson 6.6.

<div class="callout callout-tip" markdown="1">
**Two things to settle before any number is written.**

A wind is named after the direction it comes from. A wind from the west is an arrow that points east. Sea currents and courses are named the other way, after the direction they go to.

The components depend on the axes that were chosen. With other axes the same arrow has other components. Its length stays the same. Step 8 uses this freedom and chooses axes along a road and across it.
</div>

### Step 3: Adding: tip to tail, or number by number

Walk 400 m east and then 300 m north. The two moves together are one move, from the start to the end, and it is 500 m long. This is the rule of lesson 6.11: put the tail of the second arrow on the tip of the first. The **sum** is the arrow from the first tail to the last tip.

With components there is nothing to draw. The parts towards east lie along one line, so they add like plain numbers. So do the parts towards north:

$$\vec{a} + \vec{b} = (a_x + b_x,\ \ a_y + b_y)$$

For example $$(4, 1) + (1, 3) = (5, 4)$$.

{% include figure.html name="vec-add" caption="Left: (4, 1) and then (1, 3), and the other order. Both chains end at (5, 4), and together they form a parallelogram with the sum as its diagonal. Right: the east parts 4 and 1 lie along one line and add to 5. The north parts 1 and 3 add to 4." %}

Four things follow from the picture.

**The order does not matter.** Take the second arrow first, and the chain ends at the same point. The two chains form a parallelogram, and the sum is its diagonal.

**Any number of vectors can be added.** Make a table with one row for each vector and add the two columns. No triangle has to be solved. Example 1 adds four.

**Lengths do not add.** The arrow (4, 1) has the length 4.123, and (1, 3) has the length 3.162. Together that is 7.285. The sum (5, 4) has the length 6.403. The lengths add only when the two arrows point the same way. In every other case the sum is shorter, because the direct way is shorter than a detour. This is the triangle inequality of lesson 5.10:

$$\lvert\vec{a} + \vec{b}\rvert \le \lvert\vec{a}\rvert + \lvert\vec{b}\rvert$$

The sum can also be no shorter than the difference of the two lengths, which it reaches when the arrows point opposite ways. Forces of 5 N and 12 N on one hook give a total between 7 N and 17 N, and the directions decide where in between.

**A chain that closes adds up to nothing.** If the last tip meets the first tail, the sum is the **zero vector** (0, 0). Forces that pull at one point and whose arrows close in this way are in balance: the point does not start to move. (At different points they can still turn a body, as two hands turn a steering wheel.) The three wires of problem 6 in lesson 6.11 were such a chain.

The same rule serves three kinds of quantity. Moves add when one follows the other. Velocities add when they happen at once: a boat moves through the water, and the water moves over the ground. Forces add when they act on one body.

### Step 4: Scaling, the opposite arrow, and subtracting

**A number times a vector.** Twice the move (4, 1) is the move (8, 2): the same direction and twice the length. Half of it is (2, 0.5). The number multiplies every component:

$$k\,\vec{a} = (k\,a_x,\ \ k\,a_y)$$

A negative number turns the arrow round as well. So $$-\vec{a}$$ is the arrow with the same length that points the opposite way. The plain number k scales the arrow, and this is where the word scalar comes from.

**Subtracting.** To subtract a vector, add its opposite. In components this is number by number again:

$$\vec{a} - \vec{b} = (a_x - b_x,\ \ a_y - b_y)$$

The picture is worth knowing. Draw both arrows from one point. Then $$\vec{a} - \vec{b}$$ is the arrow from the tip of $$\vec{b}$$ to the tip of $$\vec{a}$$. It is what must be added to $$\vec{b}$$ to get $$\vec{a}$$.

{% include figure.html name="vec-felt" caption="Left: with both arrows drawn from one point, the difference runs from the tip of the second to the tip of the first. Middle: the wind from the west minus the rider's velocity. Right: the wind from the south-west minus the rider's velocity. In both cases the felt wind points backwards along the road." %}

Subtraction has two main uses.

**From here to there.** Let P and Q be two points, given by their coordinates. The move from P to Q is Q − P, end minus start. From (120, 50) to (420, 450) it is (300, 400).

**Seen from a moving place.** The rider moves with the velocity $$\vec{v}$$. Seen from the saddle, the rider is at rest and everything else has the extra velocity $$-\vec{v}$$. The road runs backwards at 8 m/s, and so does still air. Air that moves with the wind velocity $$\vec{w}$$ over the ground moves, seen from the saddle, with

$$\vec{w}_{\text{felt}} = \vec{w} - \vec{v}$$

For the opening, $$\vec{w} = (6, 0)$$ and $$\vec{v} = (0, 8)$$, so the felt wind is $$(6, -8)$$. Its length is $$\sqrt{36 + 64} = 10$$ m/s. It blows towards east and towards south, so it comes from ahead and from the left. Its angle off the nose has the tangent $$\tfrac{6}{8} = 0.75$$, which gives 36.87°.

Here are four winds of 6 m/s, for the same rider:

| the wind comes from | wind velocity | felt wind | felt speed | felt from |
| --- | --- | --- | --- | --- |
| ahead, the north | (0, −6) | (0, −14) | 14.00 m/s | straight ahead |
| the west | (6, 0) | (6, −8) | 10.00 m/s | 36.9° left of the nose |
| the south-west | (4.243, 4.243) | (4.243, −3.757) | 5.67 m/s | 48.5° left of the nose |
| behind, the south | (0, 6) | (0, −2) | 2.00 m/s | straight ahead |

In every row the second component of the felt wind is negative: the air comes at the rider from ahead. That component is the wind's own part towards north minus 8. It turns positive only if the wind's part along the road is more than 8 m/s. So a wind must overtake the rider before it is felt from behind. Every wind that is slower than the rider is felt from ahead, from whatever direction it blows. That is the truth in the riders' complaint. Whether such a wind also costs effort is a second question. Step 6 starts on it, and the code at the end of the lesson answers it.

### Step 5: Direction alone: unit vectors

Size and direction often come from different places. "Fly at 15 m/s towards that mast" gives the size as a number and the direction as a target. To put them together, the direction is needed on its own.

A vector of length 1 is called a **unit vector**, and this lesson marks it with a hat. Dividing a vector by its own length leaves the direction and sets the length to 1:

$$\hat{u} = \frac{\vec{v}}{\lvert\vec{v}\rvert}$$

The vector (3, 4) has the length 5, so its unit vector is (0.6, 0.8). Every unit vector is a point on the unit circle. The unit vector at the angle θ is $$(\cos\theta,\ \sin\theta)$$. So the cosine and the sine of lesson 6.3 are the two components of a direction.

A drone hovers at the point (120, 50), in metres, and is sent to a mast at (420, 450) at 15 m/s.

- The move is end minus start: $$(420 - 120,\ 450 - 50) = (300, 400)$$. Its length is 500 m.
- The direction is $$\tfrac{1}{500}(300, 400) = (0.6, 0.8)$$.
- The velocity is the speed times the direction: $$15 \cdot (0.6, 0.8) = (9, 12)$$ m/s.
- The flight takes $$\tfrac{500}{15} = 33.3$$ s. After t seconds the drone is at $$(120 + 9t,\ 50 + 12t)$$.

Every vector is its length times its direction, $$\vec{v} = \lvert\vec{v}\rvert\,\hat{u}$$. Computer games move every figure in this way, many times a second.

One vector has no direction: the zero vector. Its length is 0, and nothing can be divided by 0. This case turns up in practice. A figure that has reached its target has the move (0, 0) left, so a program must test the length before it divides.

Many books write $$\mathbf{i}$$ and $$\mathbf{j}$$ for the unit vectors along the two axes, (1, 0) and (0, 1), and write a vector in bold type. Then (3, 4) appears as $$3\mathbf{i} + 4\mathbf{j}$$. It is the same thing: 3 steps along the first axis and 4 along the second.

### Step 6: The dot product: how much of one vector lies along another

Back to the rider, with the wind from the south-west, $$\vec{w} = (4.243, 4.243)$$. How much does this wind help? Only its part along the road counts, because a push across the road moves nobody forward. The road runs north, so the part along the road is the second component, 4.243 m/s. Reading off a component is asking how much of the vector lies along that axis.

Now take a road that does not run along an axis. Let it point in the direction $$\hat{u} = (0.6, 0.8)$$. How much of the wind lies along this road?

Think of light that falls at a right angle onto the line of the road. The arrow of the wind throws a shadow on that line, and the length of the shadow is the part of the wind along the road. If θ is the angle between the wind and the road, the shadow is the adjacent side of a right triangle with the hypotenuse $$\lvert\vec{w}\rvert$$:

$$\text{shadow} = \lvert\vec{w}\rvert\,\cos\theta$$

For an angle above 90° the cosine is negative, and so is the shadow: the wind is then against the rider.

The angle θ can be found from the two directions. There is a way that needs no angle at all, and it rests on one fact: **the shadow of a chain is the sum of the shadows of its links.** The wind is a chain of two links, a step of $$w_x$$ towards east and a step of $$w_y$$ towards north.

{% include figure.html name="vec-shadow" caption="The wind as a chain of an east step and a north step. Each step throws its own shadow on the line of the road, and the two shadows together are the shadow of the wind." %}

- The east step has the length $$w_x$$. It makes with the road the angle α that the road makes with the east axis. Its shadow is $$w_x\cos\alpha$$, and $$\cos\alpha$$ is the first component of the road's unit vector. So the shadow is $$w_x u_x$$.
- The north step has the length $$w_y$$. It makes the angle 90° − α with the road, and $$\cos(90° - \alpha) = \sin\alpha = u_y$$. So its shadow is $$w_y u_y$$.

Together:

$$\text{shadow of } \vec{w} \text{ on the road} = w_x u_x + w_y u_y$$

The signs take care of themselves. If the wind has a part towards west, $$w_x$$ is negative: the step runs the other way, and so does its shadow.

With the numbers: $$4.243 \cdot 0.6 + 4.243 \cdot 0.8 = 5.940$$ m/s. Check it with the angle. The wind points at 45° and the road at 53.13°, so they are 8.13° apart, and $$6\,\cos 8.13° = 5.940$$. The two ways agree.

The sum of products on the right is the tool of this step. For any two vectors, the **dot product** is

$$\vec{a}\cdot\vec{b} = a_x b_x + a_y b_y$$

Multiply the matching components and add. The result is a plain number, not a vector. If $$\vec{b}$$ is not a unit vector, write it as its length times its direction. Every product then carries the factor $$\lvert\vec{b}\rvert$$, and the dot product is the shadow of $$\vec{a}$$ times the length of $$\vec{b}$$:

$$\vec{a}\cdot\vec{b} = \lvert\vec{a}\rvert\,\lvert\vec{b}\rvert\,\cos\theta$$

Here θ is the angle between the two arrows when they are drawn from one point. It lies between 0° and 180°.

<div class="callout callout-tip" markdown="1">
**One number, two ways to get it.** From the components: $$a_x b_x + a_y b_y$$. From the picture: length times length times the cosine of the angle between. Nearly every use of the dot product computes it the first way and reads it the second way.
</div>

Try it on $$\vec{a} = (7, 1)$$ and $$\vec{b} = (3, 4)$$. The dot product is $$7 \cdot 3 + 1 \cdot 4 = 25$$. The lengths are $$\sqrt{50} = 7.0711$$ and 5. So

$$\cos\theta = \frac{25}{7.0711 \cdot 5} = 0.7071 \qquad \theta = 45°$$

The directions confirm it: (7, 1) points at 8.13° and (3, 4) at 53.13°.

**The sign alone says a lot.** The lengths are never negative, so the sign of the dot product is the sign of the cosine.

| dot product | angle between | the two vectors |
| --- | --- | --- |
| positive | below 90° | point broadly the same way |
| zero | 90° | are at a right angle |
| negative | above 90° | point broadly against each other |

{% include figure.html name="vec-sign" caption="The shadow of one arrow on the line of the other. It falls forwards for an angle below 90°, shrinks to a point at 90°, and falls backwards for an angle above 90°. The dot product has the sign of the shadow." %}

For example $$(3, 4)\cdot(4, -3) = 12 - 12 = 0$$, so these two are at a right angle. And $$(3, 4)\cdot(-5, 0) = -15$$, with $$\cos\theta = \tfrac{-15}{5 \cdot 5} = -0.6$$ and θ = 126.87°.

The rider's question now has a one-line answer. The help of a wind along a road is $$\vec{w}\cdot\hat{u}$$, the wind dotted with the direction of the road. For the road towards north, $$\hat{u} = (0, 1)$$:

| wind | $$\vec{w}\cdot\hat{u}$$ | meaning |
| --- | --- | --- |
| from the west, (6, 0) | 0 | no part along the road |
| from the south-west, (4.243, 4.243) | 4.243 | a part of 4.243 m/s along the road, from behind |
| from ahead, (0, −6) | −6 | a part of 6 m/s against the rider |

A wind with no part along the road does not push the rider forwards or backwards. Whether it costs the rider nothing is another matter, and the code at the end of the lesson looks at it.

### Step 7: Angles, right angles and lengths

The dot product gives three things that otherwise need a drawing.

**The angle between two vectors.** Solve the second form for the cosine:

$$\cos\theta = \frac{\vec{a}\cdot\vec{b}}{\lvert\vec{a}\rvert\,\lvert\vec{b}\rvert}$$

For (2, 5) and (6, 1): the dot product is 12 + 5 = 17. The lengths are $$\sqrt{29}$$ and $$\sqrt{37}$$, and their product is $$\sqrt{1073} = 32.7567$$. So $$\cos\theta = \tfrac{17}{32.7567} = 0.51898$$ and θ = 58.74°. There is no quarter to watch here. The arccosine gives angles from 0° to 180°, and that is exactly the range of the angle between two arrows.

**The test for a right angle.** Two vectors, neither of them zero, are perpendicular exactly when their dot product is 0. To make a perpendicular to $$(a, b)$$, swap the two components and change one sign: $$(-b, a)$$. The check is $$a \cdot (-b) + b \cdot a = 0$$. This is the quarter turn of lesson 6.7, which sent the point (x, y) to (−y, x). The other perpendicular is $$(b, -a)$$.

Lesson 1.6 had a rule for perpendicular lines: their slopes multiply to −1. A line with the slope m runs along the vector (1, m). For two lines, $$(1, m_1)\cdot(1, m_2) = 1 + m_1 m_2$$, and this is zero exactly when $$m_1 m_2 = -1$$. The old rule is the dot product test.

**The length.** A vector makes the angle 0° with itself, so

$$\vec{a}\cdot\vec{a} = a_x^2 + a_y^2 = \lvert\vec{a}\rvert^2$$

**The algebra works as with numbers.** Three rules can be read off the component form:

$$\begin{aligned} \vec{a}\cdot\vec{b} &= \vec{b}\cdot\vec{a} \\[4pt] \vec{a}\cdot(\vec{b} + \vec{c}) &= \vec{a}\cdot\vec{b} + \vec{a}\cdot\vec{c} \\[4pt] (k\,\vec{a})\cdot\vec{b} &= k\,(\vec{a}\cdot\vec{b}) \end{aligned}$$

The middle one is the fact about shadows: the shadow of a chain is the sum of the shadows. With these rules a bracket can be multiplied out. Do it for the length of a sum:

$$\lvert\vec{a} + \vec{b}\rvert^2 = (\vec{a} + \vec{b})\cdot(\vec{a} + \vec{b}) = \lvert\vec{a}\rvert^2 + 2\,\vec{a}\cdot\vec{b} + \lvert\vec{b}\rvert^2$$

Put $$\lvert\vec{a}\rvert\lvert\vec{b}\rvert\cos\theta$$ for the dot product, and this is the formula of lesson 6.11 for two waves, $$R^2 = A^2 + B^2 + 2AB\cos\delta$$. Do the same for a difference:

$$\lvert\vec{a} - \vec{b}\rvert^2 = \lvert\vec{a}\rvert^2 + \lvert\vec{b}\rvert^2 - 2\,\lvert\vec{a}\rvert\,\lvert\vec{b}\rvert\cos\theta$$

The arrow $$\vec{a} - \vec{b}$$ is the third side of the triangle that the two arrows span. So this is the law of cosines of lesson 6.10, in one line. For a right angle the last term is zero, and Pythagoras is left.

**Two things do not carry over from numbers.** There is no division by a vector. And a vector cannot be cancelled: from $$\vec{a}\cdot\vec{b} = \vec{a}\cdot\vec{c}$$ it does not follow that $$\vec{b} = \vec{c}$$. For example $$(1, 0)\cdot(2, 3) = 2$$ and $$(1, 0)\cdot(2, -7) = 2$$. The two vectors have the same shadow on $$\vec{a}$$, and that is all the equation says.

### Step 8: Splitting a vector along and across a direction

A vector often comes in one pair of directions and is needed in another. The weight of a car points straight down. What the handbrake has to hold is the part of the weight along the road.

A car with a mass of 1,200 kg is parked on a hill. The road sign says 12%, which means that the road rises 12 m for every 100 m measured level. The weight is $$1200 \cdot 9.81 = 11772$$ N, straight down. With x level and y up:

$$\vec{W} = (0,\ -11772) \text{ N}$$

The road runs along the vector (100, 12), whose length is $$\sqrt{10144} = 100.717$$. That gives the unit vector along the road, and the quarter turn of Step 7 gives the unit vector across it, pointing up out of the road surface:

$$\begin{aligned} &\hat{u} = (0.99288,\ 0.11915) \\[4pt] &\hat{n} = (-0.11915,\ 0.99288) \end{aligned}$$

Two dot products split the weight:

$$\begin{aligned} \vec{W}\cdot\hat{u} &= -11772 \cdot 0.11915 = -1402.6 \text{ N} \\[4pt] \vec{W}\cdot\hat{n} &= -11772 \cdot 0.99288 = -11688.2 \text{ N} \end{aligned}$$

{% include figure.html name="vec-hill" caption="The weight of the parked car, split into a part along the road and a part across it. The slope is drawn steeper than 12% so that the small part can be seen." %}

The first is negative: 1,403 N pull the car down the road, and the handbrake must hold that. It is as much as the weight of 143 kg. The second says that the car presses on the road with 11,688 N. Check with Pythagoras: $$\sqrt{1402.6^2 + 11688.2^2} = 11772$$ N, the whole weight. No angle was needed. The slope came as a rise and a run, and that is already a vector.

<div class="callout callout-tip" markdown="1">
**Splitting a vector along and across a direction.**

1. Turn the direction into a unit vector $$\hat{u}$$.
2. The number $$s = \vec{a}\cdot\hat{u}$$ is the size of the part along, with a sign.
3. The part along is the vector $$s\,\hat{u}$$. The part across is what is left, $$\vec{a} - s\,\hat{u}$$.

Check: the part across must give 0 when dotted with $$\hat{u}$$. The part along is also called the **projection** of the vector onto the direction.
</div>

**Work.** The same idea gives the energy that a force passes on. A force does work only with its part along the motion. For a force $$\vec{F}$$ and a move $$\vec{d}$$, the work is

$$\text{work} = \vec{F}\cdot\vec{d}$$

in joules, if the force is in newtons and the move in metres. Someone pulls a suitcase on wheels 20 m along a level floor. The strap pulls with (40, 30) N, a force of 50 N that points 36.87° above the floor. The move is (20, 0) m. The work is $$40 \cdot 20 + 30 \cdot 0 = 800$$ J. The 30 N upwards do no work. They only take some load off the wheels.

Per second, the same product with the velocity gives the power, $$\vec{F}\cdot\vec{v}$$, in watts. If it is negative, the force takes energy out of the motion, as a brake does, or a headwind. The code at the end of the lesson finds the rider's effort in this way.

### Step 9: More than two components

Look back at the rules for adding, for scaling and for the dot product. None of them used that there are exactly two components.

A point in space needs three numbers. Vectors in space add component by component, the dot product is the sum of three products, and the length is the root of the sum of three squares. For (1, 2, 2) and (2, −1, 2), the dot product is 2 − 2 + 4 = 4. Both lengths are $$\sqrt{9} = 3$$. So $$\cos\theta = \tfrac{4}{9}$$ and the angle between them is 63.61°.

Go further. A list of 300 numbers is a vector in the same sense. Nobody can draw its arrow. Its length, its dot product with another such list, and the angle between the two come from the same formulas. That the quotient

$$\frac{\vec{a}\cdot\vec{b}}{\lvert\vec{a}\rvert\,\lvert\vec{b}\rvert}$$

still lies between −1 and 1, so that it is the cosine of some angle, is the Cauchy-Schwarz inequality of lesson 5.10. The paper at the end of this lesson describes words by such vectors and compares them by this cosine.

Two things belong to the plane alone: the direction as a single angle, and the quarter turn $$(-b, a)$$. Stage 12 starts from here and takes vectors to any number of components.

## Where the formula comes from

**The dot product is length times length times cosine.** Step 6 reached this through shadows. Here are two proofs that use earlier lessons.

Let $$\vec{a}$$ point at the angle α and $$\vec{b}$$ at the angle β. Step 2 gives their components:

$$\vec{a} = \lvert\vec{a}\rvert\,(\cos\alpha,\ \sin\alpha) \qquad \vec{b} = \lvert\vec{b}\rvert\,(\cos\beta,\ \sin\beta)$$

Multiply the matching components and add:

$$a_x b_x + a_y b_y = \lvert\vec{a}\rvert\,\lvert\vec{b}\rvert\,(\cos\alpha\cos\beta + \sin\alpha\sin\beta)$$

The bracket is $$\cos(\alpha - \beta)$$, by the difference formula of lesson 6.8. The angle between the arrows is α − β, or β − α, or one of these with a full turn added, and all of those have the same cosine. That is the claim.

The second proof uses no direction angles, so it also works for three components or for 300. The arrows $$\vec{a}$$, $$\vec{b}$$ and $$\vec{a} - \vec{b}$$ form a triangle, and θ is the angle between the first two. The law of cosines of lesson 6.10 says

$$\lvert\vec{a} - \vec{b}\rvert^2 = \lvert\vec{a}\rvert^2 + \lvert\vec{b}\rvert^2 - 2\,\lvert\vec{a}\rvert\,\lvert\vec{b}\rvert\cos\theta$$

Work out the left side from the components:

$$\begin{aligned} &(a_x - b_x)^2 + (a_y - b_y)^2 \\[4pt] &\quad = \lvert\vec{a}\rvert^2 + \lvert\vec{b}\rvert^2 - 2\,(a_x b_x + a_y b_y) \end{aligned}$$

The two right sides must be equal, so $$a_x b_x + a_y b_y = \lvert\vec{a}\rvert\lvert\vec{b}\rvert\cos\theta$$.

**The three rules of the algebra.** Each can be checked with components. For the middle one:

$$\begin{aligned} &a_x(b_x + c_x) + a_y(b_y + c_y) \\[4pt] &\quad = (a_x b_x + a_y b_y) + (a_x c_x + a_y c_y) \end{aligned}$$

This is the distributive law of numbers, used twice.

**The part across is perpendicular, and the foot of the shadow is the nearest point.** Let $$s = \vec{a}\cdot\hat{u}$$. Then

$$(\vec{a} - s\,\hat{u})\cdot\hat{u} = \vec{a}\cdot\hat{u} - s\,(\hat{u}\cdot\hat{u}) = s - s \cdot 1 = 0$$

So the split of Step 8 always gives a right angle. Now take any other point of the line, $$t\,\hat{u}$$. The arrow from it to the tip of $$\vec{a}$$ is the part across plus a piece $$(s - t)\,\hat{u}$$ along the line. These two are perpendicular, so by Pythagoras

$$\lvert\vec{a} - t\,\hat{u}\rvert^2 = \lvert\vec{a} - s\,\hat{u}\rvert^2 + (s - t)^2$$

This is smallest for t = s. Of all points of the line, the foot of the shadow is the nearest to the tip of $$\vec{a}$$, and the distance from the tip to the line is the length of the part across. Problem 10 uses this to find how close a ship comes to a rock.

<div class="callout callout-tip" markdown="1">
**What the proofs show about the method.** A fact about a picture, such as a right angle or a nearest point, turned into a line of algebra with dot products. That is the reason vectors are used wherever geometry has to be computed. Stage 7 goes one step further for the plane. It packs the two components of a vector into one number, and then a turn becomes a multiplication.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A boat in fog

A small boat leaves its harbour. Fog closes in, and the satellite receiver fails. The skipper keeps a log from the compass and the clock, as sailors did for centuries. The boat has sailed three legs at 6 km/h:

| leg | distance | towards the azimuth |
| --- | --- | --- |
| 1 | 12 km | 30° |
| 2 | 8 km | 140° |
| 3 | 10 km | 200° |

- (a) Where is the boat, seen from the harbour?
- (b) Which course leads straight home, and how far is it?
- (c) The log is not the whole truth. During the 5 hours of sailing, a tidal current has carried the water, and the boat with it, 4 km towards the azimuth 170°. Where is the boat really, and what is the course home now?

{% include figure.html name="vec-legs" caption="The three legs from the log, the drift with the current, and the way home. The boat has sailed 30 km through the water and is about 12 km from the harbour." %}

**Asked.** The sum of three moves, then of four, and the opposite of each sum as a distance and a compass direction.

**Plan.** One row for each move, with the part towards east and the part towards north. For an azimuth, east is the distance times the sine and north is the distance times the cosine. Add the two columns. The way home is the opposite of the sum, and its azimuth is atan2(east, north).

**Work.** (a) The table:

| leg | east, km | north, km |
| --- | --- | --- |
| 1 | $$12\,\sin 30° = 6.000$$ | $$12\,\cos 30° = 10.392$$ |
| 2 | $$8\,\sin 140° = 5.142$$ | $$8\,\cos 140° = -6.128$$ |
| 3 | $$10\,\sin 200° = -3.420$$ | $$10\,\cos 200° = -9.397$$ |
| sum | 7.722 | −5.133 |

By the log, the boat is 7.722 km east and 5.133 km south of the harbour.

(b) The way home is the opposite vector, (−7.722, 5.133). Its length is

$$\sqrt{7.722^2 + 5.133^2} = \sqrt{59.629 + 26.348} = 9.27 \text{ km}$$

The east part is negative and the north part is positive, so home lies between north and west. The plain arctangent of $$\tfrac{7.722}{5.133} = 1.5044$$ is 56.39°, counted from north towards west. So the azimuth is 360° − 56.39° = 303.6°. By the log, home is 9.27 km away at the azimuth 303.6°.

(c) The drift is a fourth move, and it gets a fourth row: $$4\,\sin 170° = 0.695$$ km towards east and $$4\,\cos 170° = -3.939$$ km towards north. The new sums are

$$\begin{aligned} &(7.722 + 0.695,\ \ -5.133 - 3.939) \\[4pt] &\quad = (8.417,\ -9.072) \end{aligned}$$

The way home is (−8.417, 9.072). Its length is $$\sqrt{70.846 + 82.301} = 12.38$$ km. It points between north and west again, and $$\arctan\tfrac{8.417}{9.072} = \arctan 0.92780 = 42.86°$$ gives the azimuth 360° − 42.86° = 317.1°.

**Close.** The boat has sailed 30 km and is 12 km from home, because lengths do not add. The current has turned the course home from 303.6° to 317.1°. A skipper who forgets the current and steers 303.6° for 9.27 km ends where the drift alone would have taken the boat from the harbour: 4 km away at the azimuth 170°, in fog. The course 317.1° leads home if the current has stopped. If it still runs at 4 km in 5 hours, it carries the boat another 1.7 km during the two hours of the way home, and the skipper must also steer against it, as the swimmer in problem 8 does. Adding up one's own moves in this way is called dead reckoning. A robot vacuum cleaner does it with the turns of its wheels to find the way back to its charger.

### Example 2: A lamp over a street

A street lamp hangs on a wire that is stretched between two houses. The lamp weighs 150 N, which is the weight of a mass of about 15 kg. It does not hang in the middle. From the lamp, the wire runs up to the left at 10° above the level and up to the right at 25° above the level. How hard does each part of the wire pull?

{% include figure.html name="vec-lamp" caption="Left: the lamp and the three forces on it. Right: the same three arrows, tip to tail. The lamp is at rest, so the chain closes." %}

**Asked.** The sizes of two forces whose directions are known. Call them $$T_1$$ for the left part of the wire and $$T_2$$ for the right part.

**Plan.** The lamp is at rest, so the three forces on it add up to the zero vector. A vector is zero when both of its components are zero. That gives two equations for two unknowns, and lesson 1.7 solves such a pair.

**Work.** Take x to the right and y up. The components come from Step 2:

| force | x | y |
| --- | --- | --- |
| left wire | $$-T_1\cos 10° = -0.98481\,T_1$$ | $$T_1\sin 10° = 0.17365\,T_1$$ |
| right wire | $$T_2\cos 25° = 0.90631\,T_2$$ | $$T_2\sin 25° = 0.42262\,T_2$$ |
| weight | 0 | −150 |

Each column must add up to zero:

$$\begin{aligned} -0.98481\,T_1 + 0.90631\,T_2 &= 0 \\[4pt] 0.17365\,T_1 + 0.42262\,T_2 &= 150 \end{aligned}$$

Your move: solve the two equations for $$T_1$$ and $$T_2$$, and check the result in the second equation. Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

The first equation gives $$T_2$$ in terms of $$T_1$$:

$$T_2 = \frac{0.98481}{0.90631}\,T_1 = 1.0866\,T_1$$

Put this into the second equation:

$$\begin{aligned} &0.17365\,T_1 + 0.42262 \cdot 1.0866\,T_1 \\[4pt] &\quad = (0.17365 + 0.45922)\,T_1 \\[4pt] &\quad = 0.63287\,T_1 = 150 \end{aligned}$$

So $$T_1 = \tfrac{150}{0.63287} = 237.0$$ N, and $$T_2 = 1.0866 \cdot 237.0 = 257.5$$ N.

Check in the second equation: $$237.0 \cdot 0.17365 + 257.5 \cdot 0.42262 = 41.2 + 108.8 = 150.0$$.

</details>

**Close.** Each part of the wire pulls harder than the lamp weighs. Look at the components to see why. Sideways, the left part pulls with $$237.0 \cdot 0.98481 = 233.4$$ N and the right part with the same 233.4 N the other way. These two large pulls do nothing but cancel each other. Only the small parts upwards, 41.2 N and 108.8 N, carry the lamp. The steeper part of the wire carries most of it.

The three arrows close a triangle, so lesson 6.10 gives a second way. The weight is vertical, and the two parts of the wire make 80° and 65° with the vertical. The third angle is 35°, and it lies opposite the weight. The law of sines gives $$\tfrac{150}{\sin 35°} = 261.5$$, then $$T_1 = 261.5\,\sin 65° = 237.0$$ N and $$T_2 = 261.5\,\sin 80° = 257.5$$ N.

The flatter the wire, the larger the pull. For a lamp in the middle, with both parts at the angle θ above the level, the upward parts give $$2T\sin\theta = 150$$:

| angle θ of the wire | 45° | 25° | 10° | 5° | 2° |
| --- | --- | --- | --- | --- | --- |
| pull in the wire | 106 N | 177 N | 432 N | 861 N | 2,149 N |

A wire that carries a load can never be pulled perfectly straight, because at 0° there is no upward part at all. Problem 7 puts this to use.

### Example 3: Off the usual path. A bounce off a slanted wall

A programmer writes a mini-golf game. A ball rolls with the velocity (2, −6) m/s and hits a straight wall that runs in the direction (4, 3). In the simplest model the ball bounces as light does off a mirror: the part of the velocity along the wall stays as it is, and the part across the wall is reversed.

- (a) Find the velocity after the bounce.
- (b) Show that the speed has not changed.
- (c) A real ball loses speed in a bounce. Suppose the part across the wall comes back with only 80% of its size. Find the velocity and the speed after the bounce.

{% include figure.html name="vec-bounce" caption="The velocity before the bounce is split into a part along the wall and a part across it. The bounce keeps the first and reverses the second." %}

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** A new velocity whose part along the wall is the old one and whose part across the wall is the opposite of the old one.

**Plan.** Split the velocity as in Step 8, with a unit vector along the wall and a unit vector across it. Reverse the part across and put the two parts together again.

**Work.** (a) The direction (4, 3) has the length 5. So the unit vector along the wall is $$\hat{t} = (0.8, 0.6)$$, and the quarter turn gives the unit vector across it, $$\hat{n} = (-0.6, 0.8)$$. The two parts of the velocity:

$$\begin{aligned} \vec{v}\cdot\hat{t} &= 2 \cdot 0.8 + (-6) \cdot 0.6 = -2.0 \\[4pt] \vec{v}\cdot\hat{n} &= 2 \cdot (-0.6) + (-6) \cdot 0.8 = -6.0 \end{aligned}$$

So $$\vec{v} = -2.0\,\hat{t} - 6.0\,\hat{n}$$. Test it: $$-2.0\,(0.8, 0.6) - 6.0\,(-0.6, 0.8) = (-1.6 + 3.6,\ -1.2 - 4.8) = (2, -6)$$.

After the bounce the second part has the other sign:

$$\begin{aligned} \vec{v}' &= -2.0\,\hat{t} + 6.0\,\hat{n} \\[4pt] &= (-1.6 - 3.6,\ \ -1.2 + 4.8) \\[4pt] &= (-5.2,\ 3.6) \text{ m/s} \end{aligned}$$

In one formula, the bounce takes the part across away twice: $$\vec{v}' = \vec{v} - 2\,(\vec{v}\cdot\hat{n})\,\hat{n}$$. It does not matter which of the two perpendiculars is used as $$\hat{n}$$, because it appears twice and the two signs cancel.

(b) Before: $$\sqrt{2^2 + 6^2} = \sqrt{40} = 6.325$$ m/s. After: $$\sqrt{5.2^2 + 3.6^2} = \sqrt{27.04 + 12.96} = \sqrt{40}$$. The reason is Pythagoras. The two parts are at a right angle, and neither has changed its size.

(c) The part across now comes back with $$0.8 \cdot 6.0 = 4.8$$:

$$\begin{aligned} \vec{v}' &= -2.0\,\hat{t} + 4.8\,\hat{n} \\[4pt] &= (-1.6 - 2.88,\ \ -1.2 + 3.84) \\[4pt] &= (-4.48,\ 2.64) \text{ m/s} \end{aligned}$$

The speed is $$\sqrt{2.0^2 + 4.8^2} = \sqrt{27.04} = 5.2$$ m/s.

**Check.** Dot the answer of (a) with the two unit vectors. Along the wall: $$-5.2 \cdot 0.8 + 3.6 \cdot 0.6 = -4.16 + 2.16 = -2.0$$, unchanged. Across: $$-5.2 \cdot (-0.6) + 3.6 \cdot 0.8 = 3.12 + 2.88 = 6.0$$, reversed.

**The wrong turn.** The quick answer is to flip the sign of the second component and write (2, 6). That is right for a wall that runs along the x-axis and for no other. Here it fails the test: along the wall, $$(2, 6)\cdot\hat{t} = 1.6 + 3.6 = 5.2$$ instead of −2.0. A second wrong turn keeps the formula and forgets to make the perpendicular a unit vector. With (−3, 4) in place of $$\hat{n}$$ it gives $$(2, -6) - 2 \cdot (-30) \cdot (-3, 4) = (-178, 234)$$, a ball at 294 m/s.

*How to notice:* a bounce cannot make the ball faster, and it cannot change the part of the velocity along the wall. Test both.

**Answer:** (a) (−5.2, 3.6) m/s. (b) The speed is 6.325 m/s before and after. (c) (−4.48, 2.64) m/s, with the speed 5.2 m/s.

</details>

## What people get wrong

- **Adding the lengths.** Forces of 30 N and 40 N do not make 70 N, unless they point the same way. At a right angle they make 50 N. *How to notice:* ask what the total would be if the two arrows pointed opposite ways. If the answer differs, the directions matter and the components must be added.
- **Taking the direction from a plain arctangent.** For (−3, −3) it gives 45°, the direction of the opposite arrow. *How to notice:* look at the signs of the two components first and name the quarter. Use atan2, or correct the arctangent by 180°.
- **Using cosine and sine the wrong way round for a compass direction.** An azimuth is counted from north, so east goes with the sine. *How to notice:* test the azimuth 0°. The vector must come out as pure north.
- **Drawing a wind arrow towards the place the wind comes from.** A wind from 280° blows towards 100°. *How to notice:* say in words where the air goes before any component is written.
- **Subtracting in the wrong order.** The move from P to Q is Q − P. The felt wind is the wind minus the rider. *How to notice:* test with a case whose answer is known. In still air the rider must feel a wind from ahead, and $$\vec{0} - \vec{v}$$ points backwards as it should.
- **Reading the angle between two arrows that are tip to tail.** The formula gives the angle between arrows drawn from one point. At the corner B of a triangle, use the arrows from B to A and from B to C. The arrows from A to B and from B to C give 180° minus the corner. *How to notice:* sketch the corner and check that both arrows leave it.
- **Writing the dot product as a vector.** $$(2, 5)\cdot(4, -1)$$ is the number 3. It is not (8, −5). *How to notice:* the result must work as a length times a length times a cosine, and that is one number.
- **Projecting onto a vector that is not a unit vector.** The part of (2, 9) along (3, 4) is not 42. Divide by the length 5 first: 8.4. *How to notice:* the part along can never be longer than the vector itself. Here the vector has the length 9.22.
- **Cancelling a vector.** From $$\vec{a}\cdot\vec{b} = 0$$ it does not follow that one of the two is zero, and from $$\vec{a}\cdot\vec{b} = \vec{a}\cdot\vec{c}$$ it does not follow that $$\vec{b} = \vec{c}$$. *How to notice:* read the dot product as a shadow. Many different arrows throw the same shadow on one line.
- **Taking the components for the vector.** With other axes the same arrow has other components. Lengths, angles and dot products do not change. *How to notice:* a result about the real world, such as a speed or the size of a force, must not depend on where the x-axis was put. If it does, a step was wrong.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Go from one description of a vector to the other.

- (a) Length 8, direction 60°. Find the components.
- (b) Length 5, direction 200°. Find the components.
- (c) A leg of 30 km towards the azimuth 310°. Find the parts towards east and towards north.
- (d) The vector (−8, 15). Find the length and the direction θ.
- (e) The vector (−7, −24). Find the length and the direction θ, between −180° and 180°.
- (f) A move of 9 km towards west and 40 km towards north. Find the distance and the azimuth.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(8\,\cos 60°,\ 8\,\sin 60°) = (4.000,\ 6.928)$$.

(b) $$(5\,\cos 200°,\ 5\,\sin 200°) = (-4.698,\ -1.710)$$. The direction 200° lies in the third quarter, so both components are negative.

(c) For an azimuth, east goes with the sine: $$30\,\sin 310° = -22.981$$ km and $$30\,\cos 310° = 19.284$$ km. The leg runs towards the north-west, so the east part is negative and the north part is positive.

(d) The length is $$\sqrt{64 + 225} = 17$$. The point lies in the second quarter. The plain arctangent of $$\tfrac{15}{8} = 1.875$$ is 61.93°, so θ = 180° − 61.93° = 118.07°.

(e) The length is $$\sqrt{49 + 576} = 25$$. The point lies in the third quarter. The arctangent of $$\tfrac{24}{7} = 3.4286$$ is 73.74°, so θ = −180° + 73.74° = −106.26°.

(f) The distance is $$\sqrt{81 + 1600} = 41$$ km. The move is (−9, 40) as (east, north), between north and west. The arctangent of $$\tfrac{9}{40} = 0.225$$ is 12.68°, counted from north towards west, so the azimuth is 360° − 12.68° = 347.32°.

**Check.** Go back from the answers. For (d): $$17\,\cos 118.07° = -8.00$$ and $$17\,\sin 118.07° = 15.00$$. For (f): $$41\,\sin 347.32° = -9.00$$ and $$41\,\cos 347.32° = 40.00$$.

**Answer:** (a) (4.000, 6.928). (b) (−4.698, −1.710). (c) −22.981 km east, 19.284 km north. (d) 17 and 118.07°. (e) 25 and −106.26°. (f) 41 km at the azimuth 347.32°.

</details>

**2.** Let $$\vec{a} = (3, -4)$$ and $$\vec{b} = (-5, 12)$$.

- (a) Find $$\vec{a} + \vec{b}$$, $$\vec{a} - \vec{b}$$ and $$2\vec{a} - 3\vec{b}$$.
- (b) Find the three lengths $$\lvert\vec{a}\rvert$$, $$\lvert\vec{b}\rvert$$ and $$\lvert\vec{a} + \vec{b}\rvert$$. Do they agree with the triangle inequality?
- (c) Find the unit vector in the direction of $$\vec{a}$$.
- (d) Find the vector of length 10 that points opposite to $$\vec{b}$$.
- (e) Find the vector $$\vec{c}$$ for which $$\vec{a} + \vec{b} + \vec{c}$$ is the zero vector.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\vec{a} + \vec{b} = (3 - 5,\ -4 + 12) = (-2, 8)$$. $$\vec{a} - \vec{b} = (3 + 5,\ -4 - 12) = (8, -16)$$. $$2\vec{a} - 3\vec{b} = (6 + 15,\ -8 - 36) = (21, -44)$$.

(b) $$\lvert\vec{a}\rvert = \sqrt{9 + 16} = 5$$, $$\lvert\vec{b}\rvert = \sqrt{25 + 144} = 13$$ and $$\lvert\vec{a} + \vec{b}\rvert = \sqrt{4 + 64} = 8.246$$. The sum is shorter than 5 + 13 = 18 and longer than 13 − 5 = 8, as it must be. It is close to 8 because the two arrows point nearly opposite ways.

(c) Divide by the length: $$\tfrac{1}{5}(3, -4) = (0.6, -0.8)$$.

(d) The unit vector of $$\vec{b}$$ is $$\tfrac{1}{13}(-5, 12)$$. Multiply by −10: $$\left(\tfrac{50}{13},\ -\tfrac{120}{13}\right) = (3.846, -9.231)$$.

(e) $$\vec{c}$$ must be the opposite of the sum: $$\vec{c} = (2, -8)$$.

**Check.** For (d), the length must be 10: $$\sqrt{3.846^2 + 9.231^2} = \sqrt{14.79 + 85.21} = 10.00$$. For (e): $$(3 - 5 + 2,\ -4 + 12 - 8) = (0, 0)$$.

**Answer:** (a) (−2, 8), (8, −16), (21, −44). (b) 5, 13 and 8.246. (c) (0.6, −0.8). (d) (3.846, −9.231). (e) (2, −8).

</details>

**3.** Dot products.

- (a) Find $$(2, 5)\cdot(4, -1)$$. Is the angle between the two vectors below 90°, equal to 90° or above 90°?
- (b) The same for $$(6, -2)\cdot(1, 3)$$.
- (c) Find the angle between (−3, 4) and (5, 12).
- (d) Find the angle between (1, 2) and (−3, 1).
- (e) For which k is (k, 3) perpendicular to (2, −4)?
- (f) Find both unit vectors that are perpendicular to (5, −2).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2 \cdot 4 + 5 \cdot (-1) = 3$$. It is positive, so the angle is below 90°.

(b) $$6 \cdot 1 + (-2) \cdot 3 = 0$$. The two vectors are at a right angle.

(c) The dot product is −15 + 48 = 33, and the lengths are 5 and 13. So $$\cos\theta = \tfrac{33}{65} = 0.50769$$ and θ = 59.49°.

(d) The dot product is −3 + 2 = −1. The lengths are $$\sqrt{5}$$ and $$\sqrt{10}$$, with the product $$\sqrt{50} = 7.0711$$. So $$\cos\theta = \tfrac{-1}{7.0711} = -0.14142$$ and θ = 98.13°. The negative sign already said that the angle is above 90°.

(e) The dot product must be zero: $$2k - 12 = 0$$, so k = 6.

(f) Swap the components and change one sign: (2, 5) is perpendicular to (5, −2), since 10 − 10 = 0. Its length is $$\sqrt{29} = 5.3852$$. The unit vector is $$\tfrac{1}{5.3852}(2, 5) = (0.3714, 0.9285)$$, and the other one is its opposite, (−0.3714, −0.9285).

**Check.** For (c), use the directions. (−3, 4) points at 126.87° and (5, 12) at 67.38°. The difference is 59.49°.

**Answer:** (a) 3, below 90°. (b) 0, a right angle. (c) 59.49°. (d) 98.13°. (e) k = 6. (f) (0.3714, 0.9285) and (−0.3714, −0.9285).

</details>

**4.** Along and across.

- (a) Split (10, −5) into a part along the direction (4, 3) and a part across it.
- (b) Split (2, 9) into a part along the direction (1, 1) and a part across it.
- (c) Find the part of (−4, 2) along the direction (5, 0). What does its sign say?
- (d) A force of (30, 40) N moves a body by (12, −5) m. Find the work. How large is the part of the force along the move?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The unit vector is $$\tfrac{1}{5}(4, 3) = (0.8, 0.6)$$. The size of the part along is $$s = 10 \cdot 0.8 - 5 \cdot 0.6 = 5$$. The part along is $$5 \cdot (0.8, 0.6) = (4, 3)$$, and the part across is $$(10, -5) - (4, 3) = (6, -8)$$.

(b) The length of (1, 1) is 1.4142, so the unit vector is (0.7071, 0.7071). Then $$s = (2 + 9) \cdot 0.7071 = 7.778$$. The part along is $$7.778 \cdot (0.7071, 0.7071) = (5.5, 5.5)$$, and the part across is $$(2, 9) - (5.5, 5.5) = (-3.5, 3.5)$$.

(c) The unit vector is (1, 0), and $$s = -4$$. The part along is (−4, 0). The sign says that the vector points against the direction, at more than 90° from it.

(d) The work is $$30 \cdot 12 + 40 \cdot (-5) = 160$$ J. The move has the length 13 m, so the part of the force along the move is $$\tfrac{160}{13} = 12.31$$ N. The force itself is 50 N. Most of it points across the move and does no work.

**Check.** In (a) the two parts must be perpendicular: $$(4, 3)\cdot(6, -8) = 24 - 24 = 0$$. Their lengths are 5 and 10, and $$5^2 + 10^2 = 125$$, which is the square of the length of (10, −5). In (b): $$(5.5, 5.5)\cdot(-3.5, 3.5) = 0$$.

**Answer:** (a) (4, 3) along and (6, −8) across. (b) (5.5, 5.5) along and (−3.5, 3.5) across. (c) −4, against the direction. (d) 160 J, and 12.31 N.

</details>

**5.** Two forces of 5 N and 12 N act on one hook.

- (a) What are the largest and the smallest total they can give?
- (b) What is the total when they are at a right angle?
- (c) At which angle between them is the total 15 N?
- (d) At which angle is it 10 N?
- (e) Can three forces of 3 N, 4 N and 9 N be in balance? Can 3 N, 4 N and 5 N?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 17 N when they point the same way, and 7 N when they point opposite ways.

(b) $$\sqrt{25 + 144} = 13$$ N.

(c) Step 7 gives the length of a sum: $$\lvert\vec{a} + \vec{b}\rvert^2 = 25 + 144 + 2 \cdot 5 \cdot 12\,\cos\theta = 169 + 120\,\cos\theta$$. For 15 N the left side is 225, so $$\cos\theta = \tfrac{56}{120} = 0.46667$$ and θ = 62.18°.

(d) For 10 N the left side is 100, so $$\cos\theta = \tfrac{-69}{120} = -0.575$$ and θ = 125.10°.

(e) Forces in balance form a closed chain, and three arrows that close are a triangle. Each side of a triangle is shorter than the other two together. Since 3 + 4 = 7 is less than 9, the first set cannot close in any directions. The second set can: 3, 4 and 5 are the sides of a right triangle.

**Check.** The answers of (c) and (d) must lie on the right sides of 90°, where the total is 13 N. A total of 15 N is more than 13 N, so its angle must be below 90°: 62.18° is. A total of 10 N is less, and 125.10° is above 90°.

**Answer:** (a) 17 N and 7 N. (b) 13 N. (c) 62.18°. (d) 125.10°. (e) No for 3, 4, 9. Yes for 3, 4, 5.

</details>

### In the wild

**6.** Before every landing a pilot splits the wind into a part along the runway and a part across it. The part across, the crosswind, pushes the aircraft sideways. The handbook of an aircraft names the strongest crosswind in which landings were shown in testing. For a small training aircraft, take 15 knots. The part along the runway should come from ahead, because a headwind shortens the landing run.

A runway is named after the direction in which aircraft move on it. On runway 24 they land towards the azimuth 240°, and on runway 30 towards 300°. The tower reports the wind as "280 degrees, 25 knots". That is the direction the wind comes from.

- (a) Write the wind velocity as (east, north). Write the unit vector of the landing direction on runway 24, and the unit vector that points to the pilot's right.
- (b) Find the headwind and the crosswind on runway 24. From which side does the crosswind come? May this aircraft land there?
- (c) The airfield has a second runway, 30. Answer the same questions for it.
- (d) Check both results with the angle between the wind and the runway.
- (e) A pilot takes "280" for the direction the wind blows to. What does this pilot expect on runway 24, and why is the error dangerous?
- (f) The wind turns and grows: 330 degrees, 30 knots. What does that mean on runway 30?

{% include figure.html name="vec-runway" caption="Two runways and the wind. On runway 24 the wind comes from 40° to the right of the nose. On runway 30 it comes from 20° to the left." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A wind from 280° blows towards 100°. So $$\vec{w} = 25\,(\sin 100°,\ \cos 100°) = (24.620,\ -4.341)$$ knots. The landing direction on runway 24 is $$\hat{u} = (\sin 240°,\ \cos 240°) = (-0.86603,\ -0.5)$$. A quarter turn clockwise sends (east, north) to (north, −east), so the pilot's right is $$\hat{r} = (-0.5,\ 0.86603)$$. Test the rule with the heading north, (0, 1): it gives (1, 0), east, which is to the right of north.

(b) Along the runway:

$$\begin{aligned} \vec{w}\cdot\hat{u} &= 24.620 \cdot (-0.86603) + (-4.341) \cdot (-0.5) \\[4pt] &= -21.322 + 2.171 = -19.15 \end{aligned}$$

It is negative, so the air moves against the aircraft: a headwind of 19.15 knots. Across:

$$\begin{aligned} \vec{w}\cdot\hat{r} &= 24.620 \cdot (-0.5) + (-4.341) \cdot 0.86603 \\[4pt] &= -12.310 - 3.759 = -16.07 \end{aligned}$$

The air moves towards the pilot's left, so it comes from the right, with 16.07 knots. That is more than 15 knots. This aircraft should not land on runway 24.

(c) Now $$\hat{u} = (\sin 300°,\ \cos 300°) = (-0.86603,\ 0.5)$$ and $$\hat{r} = (0.5,\ 0.86603)$$.

$$\begin{aligned} \vec{w}\cdot\hat{u} &= -21.322 - 2.171 = -23.49 \\[4pt] \vec{w}\cdot\hat{r} &= 12.310 - 3.759 = 8.55 \end{aligned}$$

A headwind of 23.49 knots and a crosswind of 8.55 knots from the left. Runway 30 is fine.

(d) The wind comes from 280°. Runway 24 points to 240°, which is 40° away: $$25\,\cos 40° = 19.15$$ and $$25\,\sin 40° = 16.07$$. Runway 30 points to 300°, which is 20° away: $$25\,\cos 20° = 23.49$$ and $$25\,\sin 20° = 8.55$$. Both agree.

(e) The wrong wind vector is the opposite of the right one, so every dot product changes its sign. The pilot expects a tailwind of 19.15 knots on runway 24 and a crosswind from the left. A pilot who then turns round and lands on the same strip in the other direction, to get a headwind, meets a real tailwind of 19 knots. The speed over the ground at touchdown is the speed through the air minus the headwind. With 19 knots from behind in place of 19 knots from ahead, it is 38 knots higher, and the landing run is much longer.

(f) The wind now blows towards 150°: $$\vec{w} = 30\,(\sin 150°,\ \cos 150°) = (15.000,\ -25.981)$$. On runway 30:

$$\begin{aligned} \vec{w}\cdot\hat{u} &= -12.990 - 12.990 = -25.98 \\[4pt] \vec{w}\cdot\hat{r} &= 7.500 - 22.500 = -15.00 \end{aligned}$$

A headwind of 25.98 knots and a crosswind of 15.00 knots from the right. That is exactly the limit.

**Check.** The two parts of (b) must give back the whole wind: $$19.15^2 + 16.07^2 = 366.72 + 258.24 = 624.96$$. That is $$25^2 = 625$$, up to the rounding.

**Answer:** (a) $$\vec{w} = (24.620, -4.341)$$, $$\hat{u} = (-0.86603, -0.5)$$, $$\hat{r} = (-0.5, 0.86603)$$. (b) Headwind 19.15 knots, crosswind 16.07 knots from the right: no landing. (c) Headwind 23.49 knots, crosswind 8.55 knots from the left: fine. (e) A tailwind of 19.15 knots. (f) Headwind 25.98 knots, crosswind 15.00 knots from the right, exactly the limit.

</details>

**7.** A car is stuck in mud. The driver ties a rope from the car to a tree 20 m away and pulls it tight. Then the driver pushes sideways against the middle of the rope with 400 N. The middle moves 0.5 m to the side and stops.

- (a) Seen from the middle of the rope, each half runs 10 m along the old line of the rope and 0.5 m back. Write the unit vectors along the two halves. Use the balance of the three forces at the middle to find the pull T in the rope.
- (b) How many times as large as the push is the pull on the car? Where does the extra force come from?
- (c) On another try the rope is slack at the start, and the same push moves the middle 1.5 m to the side. Find the pull now.
- (d) A slackline is a flat band to walk on, stretched between two trees. One is 30 m long, and a walker of 70 kg stands in its middle. The line sags 1.0 m there. Find the pull in the line and compare it with the walker's weight. Then do the same for a tighter line that sags only 0.3 m.

{% include figure.html name="vec-rope" caption="The rope from the car to the tree, pushed aside in the middle. The sideways move is drawn four times too large. Each half of the rope pulls on the middle along its own direction." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let x run along the old line of the rope, towards the tree, and let y point the way the driver pushes. From the middle, the halves run along (10, −0.5) and (−10, −0.5). Both have the length $$\sqrt{100 + 0.25} = 10.0125$$, so the unit vectors are

$$\begin{aligned} &(0.99875,\ -0.049938) \\[4pt] &\text{and}\quad (-0.99875,\ -0.049938) \end{aligned}$$

Three forces act on the middle: the push (0, 400) and a pull of size T along each half. The x-parts of the two pulls cancel. The y-parts must cancel the push:

$$\begin{aligned} &400 - 2 \cdot 0.049938\,T = 0 \\[4pt] &T = \frac{400}{0.099876} = 4005 \text{ N} \end{aligned}$$

(b) The rope pulls on the car with 4,005 N, ten times the push. That is the weight of about 408 kg. No force comes from nowhere. Each half of the rope can only pull along itself, and only 5% of such a pull points sideways. To hold a push of 400 N with two such small sideways parts, the pull along the rope must be large. The tree pulls with the same 4,005 N on the other end. The price is paid in distance. While the middle moves 0.5 m to the side, the two ends come only $$2 \cdot 10.0125 - 20 = 0.025$$ m closer together. So the car comes out in steps of a few centimetres, and the rope has to be pulled tight again after each one.

(c) Now each half has the length $$\sqrt{100 + 2.25} = 10.1119$$, and its sideways part is $$\tfrac{1.5}{10.1119} = 0.14834$$ of the pull. So $$T = \tfrac{400}{2 \cdot 0.14834} = 1348$$ N. That is only 3.4 times the push. The trick works best with a rope that is tight at the start.

(d) The walker weighs $$70 \cdot 9.81 = 686.7$$ N. Each half of the line runs 15 m along and 1.0 m up, with the length $$\sqrt{225 + 1} = 15.0333$$. Its upward part is $$\tfrac{1}{15.0333} = 0.066519$$ of the pull. The two upward parts carry the weight:

$$T = \frac{686.7}{2 \cdot 0.066519} = 5162 \text{ N}$$

That is 7.5 times the walker's weight. With a sag of 0.3 m, the upward part is $$\tfrac{0.3}{15.0030} = 0.019996$$ of the pull, and $$T = \tfrac{686.7}{2 \cdot 0.019996} = 17171$$ N. That is 25 times the weight, as much as the weight of 1.75 tonnes, on each tree.

**Check.** The table of Example 2 used the angle. Here the rope makes the angle $$\arctan 0.05 = 2.8624°$$ with its old line, and $$\tfrac{400}{2\,\sin 2.8624°} = 4005$$ N. The components gave the same without any angle.

**Answer:** (a) T = 4005 N. (b) Ten times the push. (c) 1348 N. (d) 5162 N, which is 7.5 times the weight, and 17171 N, which is 25 times the weight.

</details>

**8.** A river is 60 m wide and flows at 0.75 m/s. A swimmer swims at 1.0 m/s through the water. Take x along the river, downstream, and y straight across.

- (a) The swimmer heads straight across. Find the velocity over the ground, the speed, the time of the crossing and the place of landing.
- (b) Does the current make this crossing take longer than it would in still water? Explain with components.
- (c) The swimmer wants to land at the point straight opposite. Which heading is needed, and how long does the crossing take?
- (d) After rain the river flows at 1.25 m/s, faster than the swimmer. Show that the point straight opposite cannot be reached. Then let the swimmer head upstream at the angle α from the line straight across, and find how far downstream the landing is for α = 0°, 30°, 45°, 53.13° and 60°. For the best of these, show that the swimming velocity is perpendicular to the velocity over the ground.

{% include figure.html name="vec-river" caption="Left: heading straight across, the swimmer is carried downstream. Middle: heading upstream at 48.59°, the swimmer moves straight across, more slowly. Right: in a current that is faster than the swimmer, every possible velocity over the ground ends on a circle. The one that drifts least touches the circle." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Velocities that happen at once add. The swimmer moves (0, 1.0) through the water, and the water moves (0.75, 0) over the ground. The sum is (0.75, 1.0) m/s, with the speed $$\sqrt{0.5625 + 1} = 1.25$$ m/s. The 60 m across are covered by the y-part alone, so the crossing takes $$\tfrac{60}{1.0} = 60$$ s. In that time the x-part carries the swimmer $$0.75 \cdot 60 = 45$$ m downstream.

(b) No. In still water the crossing also takes 60 s. The time depends only on the y-part of the velocity, and the current has no y-part. It adds a move along the river and takes nothing away from the move across. The two components run side by side without touching each other.

(c) Let the swimmer head upstream at the angle α from the line straight across. The velocity through the water is then $$(-\sin\alpha,\ \cos\alpha)$$, and the velocity over the ground is

$$(0.75 - \sin\alpha,\ \ \cos\alpha)$$

The x-part must be zero, so $$\sin\alpha = 0.75$$ and α = 48.59°. The y-part is $$\cos\alpha = \sqrt{1 - 0.5625} = 0.66144$$ m/s, and the crossing takes $$\tfrac{60}{0.66144} = 90.71$$ s. Landing straight opposite costs half as much time again.

(d) The x-part is now $$1.25 - \sin\alpha$$. A sine is at most 1, so the x-part is at least 0.25 m/s for every heading. The swimmer always drifts downstream. The crossing takes $$\tfrac{60}{\cos\alpha}$$ seconds, so the drift is

$$\frac{60\,(1.25 - \sin\alpha)}{\cos\alpha}$$

| heading α | 0° | 30° | 45° | 53.13° | 60° |
| --- | --- | --- | --- | --- | --- |
| drift | 75.0 m | 52.0 m | 46.1 m | 45.0 m | 46.1 m |

The best of these is 53.13°, where $$\sin\alpha = 0.8$$ and $$\cos\alpha = 0.6$$. The swimming velocity is (−0.8, 0.6), and the velocity over the ground is (0.45, 0.6). Their dot product is $$-0.36 + 0.36 = 0$$.

The figure shows why. The velocity over the ground is the current plus an arrow of length 1.0 in some direction, so it ends on a circle of radius 1.0 around the tip of the current. The arrow from the start that points most steeply across the river touches this circle. A line that touches a circle is perpendicular to the radius at that point, and the radius is the swimming velocity. So no other heading does better than 53.13°.

**Check.** For (c), put the heading back in: $$0.75 - \sin 48.59° = 0.75 - 0.75 = 0$$. The speed over the ground, 0.66144 m/s, must be less than the swimming speed, because part of the swimming goes into holding against the current.

**Answer:** (a) (0.75, 1.0) m/s, 1.25 m/s, 60 s, 45 m downstream. (b) No. (c) 48.59° upstream of straight across, 90.71 s. (d) Drifts of 75.0, 52.0, 46.1, 45.0 and 46.1 m. The best heading is 53.13°.

</details>

**9.** In a computer game a guard stands at the point G = (2, 1), with all lengths in metres, and looks in the direction (3, 4). The guard sees everything that is at most 10 m away and at most 60° to either side of that direction. Six intruders stand at

$$\begin{aligned} A &= (6, 9) & B &= (10, 2) & C &= (5, -3) \\[4pt] D &= (9, 9) & E &= (-2, 4) & F &= (-1, -3) \end{aligned}$$

- (a) For each intruder find the vector $$\vec{r}$$ from the guard to the intruder, its length, and $$\vec{r}\cdot\hat{u}$$ for the unit vector $$\hat{u}$$ of the guard's direction.
- (b) Decide who is seen. Use $$\cos 60° = 0.5$$ and do not work out any angle.
- (c) To save the square root, a programmer tests $$(\vec{r}\cdot\hat{u})^2 \ge 0.25\,(\vec{r}\cdot\vec{r})$$ in place of the angle. Which intruder shows that this test alone is wrong? Repair it.
- (d) Which intruders are on the guard's left? Use the quarter turn of $$\hat{u}$$.

{% include figure.html name="vec-guard" caption="The guard, the direction of view, and the region that is seen: 60° to either side, up to 10 m away." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The direction (3, 4) has the length 5, so $$\hat{u} = (0.6, 0.8)$$. Each $$\vec{r}$$ is the intruder's point minus G.

| intruder | $$\vec{r}$$ | length | $$\vec{r}\cdot\hat{u}$$ | half the length |
| --- | --- | --- | --- | --- |
| A | (4, 8) | 8.944 | 2.4 + 6.4 = 8.8 | 4.472 |
| B | (8, 1) | 8.062 | 4.8 + 0.8 = 5.6 | 4.031 |
| C | (3, −4) | 5 | 1.8 − 3.2 = −1.4 | 2.5 |
| D | (7, 8) | 10.630 | 4.2 + 6.4 = 10.6 | 5.315 |
| E | (−4, 3) | 5 | −2.4 + 2.4 = 0 | 2.5 |
| F | (−3, −4) | 5 | −1.8 − 3.2 = −5 | 2.5 |

(b) The angle θ between $$\vec{r}$$ and the direction of view has $$\vec{r}\cdot\hat{u} = \lvert\vec{r}\rvert\cos\theta$$. The angle is at most 60° exactly when the cosine is at least 0.5, so the test is $$\vec{r}\cdot\hat{u} \ge 0.5\,\lvert\vec{r}\rvert$$. The last column of the table holds the right side.

- A: 8.8 is more than 4.472, and the distance is below 10 m. Seen.
- B: 5.6 is more than 4.031, and the distance is below 10 m. Seen.
- C: −1.4 is negative. C is more than 90° off the direction of view. Not seen.
- D: the angle is fine, but the distance 10.630 m is too large. Not seen.
- E: 0 is less than 2.5. E stands exactly at a right angle to the direction of view. Not seen.
- F: −5 is the length itself with a minus sign, so the cosine is −1. F stands straight behind the guard. Not seen.

(c) Intruder F. The squared test gives $$(-5)^2 = 25 \ge 0.25 \cdot 25 = 6.25$$ and reports F as seen, although F is straight behind the guard. Squaring throws the sign away, as it did in lesson 6.9. The repair is to test the sign first: the intruder is inside the angle if $$\vec{r}\cdot\hat{u} > 0$$ and the squared test holds. The distance needs no root either: $$\vec{r}\cdot\vec{r} \le 100$$.

(d) A quarter turn counter-clockwise sends $$\hat{u} = (0.6, 0.8)$$ to $$(-0.8, 0.6)$$, which points to the guard's left. The dot product of $$\vec{r}$$ with it is positive for an intruder on the left:

| A | B | C | D | E | F |
| --- | --- | --- | --- | --- | --- |
| −3.2 + 4.8 = 1.6 | −6.4 + 0.6 = −5.8 | −2.4 − 2.4 = −4.8 | −5.6 + 4.8 = −0.8 | 3.2 + 1.8 = 5.0 | 2.4 − 2.4 = 0 |

A and E are on the left. B, C and D are on the right. F is on neither side, straight behind.

**Check.** Work out the angles after all. A: $$\arccos\tfrac{8.8}{8.944} = 10.3°$$. B: $$\arccos\tfrac{5.6}{8.062} = 46.0°$$. C: $$\arccos\tfrac{-1.4}{5} = 106.3°$$. The first two are below 60° and the third is not, as the test said.

**Answer:** (b) A and B are seen. C, E and F are outside the angle, and D is too far away. (c) F. Test the sign of $$\vec{r}\cdot\hat{u}$$ before squaring. (d) A and E.

</details>

**10.** A rock lies just under the water. Put it at the origin, with x towards east and y towards north, in kilometres. At noon a ship is at P = (−6, −2) and sails with the velocity (12, 5) km/h. The chart tells ships to stay at least 0.5 km away from the rock.

- (a) Find the speed of the ship, the unit vector along its course and a unit vector across it.
- (b) The arrow from the rock to the ship is $$\vec{P}$$. Its part across the course does not change while the ship sails. Use this to find how close the ship comes to the rock. Is that far enough?
- (c) When is the ship closest to the rock, and where is it then?
- (d) Check with lesson 1.8. Write the squared distance from the rock at the time t as a quadratic in t and find its lowest point.
- (e) Two ships. Your own ship is at the origin and sails with (10, 0) km/h. Another ship is at (8, −6) and sails with (4, 8) km/h. Seen from your ship, the other one moves with the difference of the two velocities. How close will the ships come, and when?

{% include figure.html name="vec-cpa" caption="The ship, its course and the rock. The arrow from the rock to the ship is split into a part along the course, which shrinks as the ship sails, and a part across it, which stays." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The speed is $$\sqrt{144 + 25} = 13$$ km/h. Along the course: $$\hat{u} = \tfrac{1}{13}(12, 5) = (0.92308, 0.38462)$$. Across, by the quarter turn: $$\hat{n} = \tfrac{1}{13}(-5, 12) = (-0.38462, 0.92308)$$.

(b) The ship moves along $$\hat{u}$$ only, so the part of $$\vec{P}$$ across the course keeps its size:

$$\begin{aligned} \vec{P}\cdot\hat{n} &= \frac{(-6) \cdot (-5) + (-2) \cdot 12}{13} \\[4pt] &= \frac{6}{13} \\[4pt] &= 0.4615 \text{ km} \end{aligned}$$

The section on where the formula comes from showed that this is the shortest distance between the rock and the line of the course. The ship will pass the rock at 462 m. That is less than 0.5 km, so the course must be changed.

(c) The part along the course is

$$\vec{P}\cdot\hat{u} = \frac{(-6) \cdot 12 + (-2) \cdot 5}{13} = \frac{-82}{13} = -6.308 \text{ km}$$

The ship is 6.308 km short of the nearest point. At 13 km/h that takes $$\tfrac{6.308}{13} = 0.4852$$ h, which is 29.1 minutes. The ship is nearest at 12:29, at the point

$$\begin{aligned} &(-6 + 12 \cdot 0.4852,\ \ -2 + 5 \cdot 0.4852) \\[4pt] &\quad = (-0.178,\ 0.426) \end{aligned}$$

(d) At the time t the ship is at $$(-6 + 12t,\ -2 + 5t)$$. The squared distance from the rock is

$$(-6 + 12t)^2 + (-2 + 5t)^2 = 169\,t^2 - 164\,t + 40$$

The lowest point of this parabola is at $$t = \tfrac{164}{2 \cdot 169} = 0.4852$$ h. The value there is $$40 - \tfrac{164^2}{4 \cdot 169} = 40 - 39.787 = 0.213$$, and its root is 0.4615 km. Both agree with (b) and (c).

(e) Seen from your ship, the other one is at $$\vec{r} = (8, -6)$$ and moves with $$(4, 8) - (10, 0) = (-6, 8)$$ km/h. Your own ship now plays the part of the rock. The relative speed is 10 km/h, with $$\hat{u} = (-0.6, 0.8)$$ and $$\hat{n} = (0.8, 0.6)$$.

$$\begin{aligned} \vec{r}\cdot\hat{n} &= 6.4 - 3.6 = 2.8 \text{ km} \\[4pt] \vec{r}\cdot\hat{u} &= -4.8 - 4.8 = -9.6 \text{ km} \end{aligned}$$

The ships will come as close as 2.8 km, after $$\tfrac{9.6}{10} = 0.96$$ h, which is 57.6 minutes.

**Check.** For (e), go back to the sea. After 0.96 h your ship is at (9.6, 0), and the other is at $$(8 + 3.84,\ -6 + 7.68) = (11.84, 1.68)$$. The arrow between them is (2.24, 1.68), with the length $$\sqrt{5.0176 + 2.8224} = \sqrt{7.84} = 2.8$$ km.

**Answer:** (a) 13 km/h, (0.92308, 0.38462) and (−0.38462, 0.92308). (b) 0.4615 km, too close. (c) After 0.4852 h, at 12:29, at (−0.178, 0.426). (e) 2.8 km, after 0.96 h.

</details>

### Stretch

**11.** Each of these six pieces of work has a mistake. Find it and put it right.

- (a) "Two tugboats pull a barge with 30 kN and 40 kN. Their ropes are at a right angle. So the barge is pulled with 70 kN."
- (b) "The triangle has the corners A = (1, 1), B = (5, 2) and C = (3, 6). The angle at B is the angle between the arrow from A to B, (4, 1), and the arrow from B to C, (−2, 4). The dot product is −4, the lengths are 4.1231 and 4.4721, so the cosine is −0.21693 and the angle at B is 102.53°."
- (c) "The vector (−6, 2) has the direction $$\arctan\tfrac{2}{-6} = -18.43°$$."
- (d) "From $$(2, 1)\cdot(x, y) = (2, 1)\cdot(3, 4)$$ it follows that (x, y) = (3, 4)."
- (e) "The part of the force (2, 9) N along the direction (3, 4) is $$(2, 9)\cdot(3, 4) = 42$$ N."
- (f) "The unit vector of (6, 8) is $$\left(\tfrac{6}{14}, \tfrac{8}{14}\right)$$, because 6 + 8 = 14."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Lengths were added. The forces are at a right angle, so the total is $$\sqrt{30^2 + 40^2} = 50$$ kN. It points between the ropes, $$\arctan\tfrac{40}{30} = 53.13°$$ away from the rope with 30 kN.

(b) The two arrows are tip to tail: the first ends at B and the second starts there. The angle at a corner is the angle between two arrows that both leave it. From B to A the arrow is (−4, −1), and from B to C it is (−2, 4). The dot product is 8 − 4 = 4, the cosine is $$\tfrac{4}{4.1231 \cdot 4.4721} = 0.21693$$, and the angle at B is 77.47°. The wrong answer is 180° minus the right one.

(c) The point (−6, 2) lies in the second quarter, and the plain arctangent cannot give an angle there. Add 180°: the direction is 161.57°. The value −18.43° is the direction of the opposite arrow, (6, −2).

(d) A vector cannot be cancelled. The equation says $$2x + y = 10$$, and that holds for a whole line of points, such as (5, 0), (4, 2) and (0, 10). All of them throw the same shadow on (2, 1). What does follow is that $$(x, y) - (3, 4)$$ is perpendicular to (2, 1).

(e) The direction was not made a unit vector. With $$\hat{u} = (0.6, 0.8)$$ the part along is $$1.2 + 7.2 = 8.4$$ N. The force itself is only $$\sqrt{85} = 9.22$$ N, so 42 N could not be a part of it.

(f) The length is not the sum of the components. It is $$\sqrt{36 + 64} = 10$$, and the unit vector is (0.6, 0.8). The vector in the piece of work has the length $$\tfrac{10}{14} = 0.714$$.

**Check.** For (b), find the other two angles in the same way and add. At A the arrows are (4, 1) and (2, 5): the cosine is $$\tfrac{13}{4.1231 \cdot 5.3852} = 0.58549$$, and the angle is 54.16°. At C the arrows are (−2, −5) and (2, −4): the cosine is $$\tfrac{16}{5.3852 \cdot 4.4721} = 0.66436$$, and the angle is 48.37°. Then 54.16° + 77.47° + 48.37° = 180.00°.

**Answer:** (a) 50 kN. (b) 77.47°. (c) 161.57°. (d) Every (x, y) with 2x + y = 10. (e) 8.4 N. (f) (0.6, 0.8).

</details>

**12.** Two vectors $$\vec{a}$$ and $$\vec{b}$$, drawn from one point, span a triangle. By lesson 6.10 its area is $$\tfrac12\lvert\vec{a}\rvert\lvert\vec{b}\rvert\sin\theta$$.

- (a) Show that $$\left(\lvert\vec{a}\rvert\lvert\vec{b}\rvert\sin\theta\right)^2 = \lvert\vec{a}\rvert^2\lvert\vec{b}\rvert^2 - (\vec{a}\cdot\vec{b})^2$$.
- (b) Work the right side out in components and show that it is $$(a_x b_y - a_y b_x)^2$$. So the area of the triangle is half the size of $$a_x b_y - a_y b_x$$, and no angle is needed.
- (c) Find the area of the triangle with the corners A = (1, 1), B = (5, 2) and C = (3, 6). Check it with the angle at A.
- (d) Show that $$a_x b_y - a_y b_x$$ is the dot product of $$\vec{b}$$ with the quarter turn of $$\vec{a}$$. What does its sign say?
- (e) A surveyor measures the four corners of a plot of land, in metres, in order round the plot: (0, 0), (40, 5), (48, 32) and (10, 38). Find the area. A well is at (20, 10) and a second one at (30, 2). On which side of the border from (0, 0) to (40, 5) does each lie?

{% include figure.html name="vec-area" caption="Left: the triangle spanned by two arrows. Its height is the part of the second arrow across the first. Right: the plot of land, cut into two triangles from one corner, and the two wells." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Use $$\sin^2\theta = 1 - \cos^2\theta$$:

$$\lvert\vec{a}\rvert^2\lvert\vec{b}\rvert^2\sin^2\theta = \lvert\vec{a}\rvert^2\lvert\vec{b}\rvert^2 - \left(\lvert\vec{a}\rvert\lvert\vec{b}\rvert\cos\theta\right)^2$$

The last bracket is the dot product.

(b) Multiply out:

$$\begin{aligned} (a_x^2 + a_y^2)(b_x^2 + b_y^2) &= a_x^2 b_x^2 + a_x^2 b_y^2 + a_y^2 b_x^2 + a_y^2 b_y^2 \\[4pt] (a_x b_x + a_y b_y)^2 &= a_x^2 b_x^2 + 2\,a_x b_x a_y b_y + a_y^2 b_y^2 \end{aligned}$$

Subtract the second line from the first. Two terms cancel, and what is left is a square:

$$a_x^2 b_y^2 - 2\,a_x b_y\,a_y b_x + a_y^2 b_x^2 = (a_x b_y - a_y b_x)^2$$

(c) From A, the arrows are (4, 1) to B and (2, 5) to C. Then $$4 \cdot 5 - 1 \cdot 2 = 18$$, and the area is 9.

With the angle: the lengths are 4.1231 and 5.3852, with the product 22.204. The dot product is 8 + 5 = 13, so $$\cos\theta = 0.5855$$ and θ = 54.16°. The area is $$\tfrac12 \cdot 22.204 \cdot \sin 54.16° = 11.102 \cdot 0.81066 = 9.00$$.

(d) The quarter turn of $$\vec{a}$$ is $$(-a_y, a_x)$$. Its dot product with $$\vec{b}$$ is $$-a_y b_x + a_x b_y$$, which is the number in question. The turned arrow has the length of $$\vec{a}$$ and points to its left. So the number is the length of $$\vec{a}$$ times the part of $$\vec{b}$$ across it: base times height, twice the area. It is positive when $$\vec{b}$$ points to the left of $$\vec{a}$$, negative when it points to the right, and zero when the two lie along one line.

(e) Cut the plot into two triangles from the corner (0, 0). The arrows to the other corners are (40, 5), (48, 32) and (10, 38).

$$\begin{aligned} 40 \cdot 32 - 5 \cdot 48 &= 1280 - 240 = 1040 \\[4pt] 48 \cdot 38 - 32 \cdot 10 &= 1824 - 320 = 1504 \end{aligned}$$

The area is $$\tfrac12(1040 + 1504) = 1272$$ square metres. Both numbers are positive, so the corners run counter-clockwise, and the plot lies to the left of each border.

For the wells, take $$\vec{a} = (40, 5)$$ along the border. Well 1: $$40 \cdot 10 - 5 \cdot 20 = 300$$, positive, so it lies to the left, on the side of the plot. Well 2: $$40 \cdot 2 - 5 \cdot 30 = -70$$, negative, so it lies to the right, outside the plot.

**Check.** For (e), cut the plot along the other diagonal, from the corner (40, 5). The arrows to the other corners, in order, are (8, 27), (−30, 33) and (−40, −5). Then $$8 \cdot 33 - 27 \cdot (-30) = 1074$$ and $$(-30) \cdot (-5) - 33 \cdot (-40) = 1470$$. Together that is 2544, and half of it is 1272 again.

**Answer:** (c) 9. (d) Positive when $$\vec{b}$$ lies to the left of $$\vec{a}$$. (e) 1272 square metres. Well 1 is on the side of the plot and well 2 is outside.

</details>

Stage 12 meets the number $$a_x b_y - a_y b_x$$ again, as the determinant of two vectors and inside the cross product of vectors in space.

**13.** Vectors turn facts of geometry into lines of algebra. Prove each of the following with the rules of Step 7, and test it with the numbers given.

- (a) A rhombus is a parallelogram with four sides of equal length. Its diagonals are perpendicular. Test with the sides (5, 0) and (3, 4).
- (b) A triangle has one side that is a diameter of a circle, and its third corner lies on the circle. Then the angle at the third corner is a right angle. Test on the circle of radius 5 around the origin, with the diameter from (−5, 0) to (5, 0) and the third corner at (3, 4), then at (−4, 3).
- (c) In every parallelogram the squares of the two diagonals add up to the squares of all four sides. Test with the sides (4, 1) and (1, 3).
- (d) A median of a triangle joins a corner to the middle of the opposite side. The three medians meet in one point. Test with the corners (1, 1), (5, 2) and (3, 6).

{% include figure.html name="vec-thales" caption="Left: a rhombus and its two diagonals. Middle: two triangles over the diameter of a circle, each with a right angle at the corner on the circle. Right: the three medians of a triangle meet in one point." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let the sides be $$\vec{a}$$ and $$\vec{b}$$, with $$\lvert\vec{a}\rvert = \lvert\vec{b}\rvert$$. The diagonals are $$\vec{a} + \vec{b}$$ and $$\vec{a} - \vec{b}$$. Multiply out:

$$\begin{aligned} (\vec{a} + \vec{b})\cdot(\vec{a} - \vec{b}) &= \lvert\vec{a}\rvert^2 - \vec{a}\cdot\vec{b} + \vec{b}\cdot\vec{a} - \lvert\vec{b}\rvert^2 \\[4pt] &= \lvert\vec{a}\rvert^2 - \lvert\vec{b}\rvert^2 \\[4pt] &= 0 \end{aligned}$$

Test: both sides have the length 5. The diagonals are (8, 4) and (2, −4), and $$16 - 16 = 0$$.

(b) Put the centre of the circle at the origin. Let the ends of the diameter be $$\vec{a}$$ and $$-\vec{a}$$, and let the third corner be $$\vec{p}$$. All three are as far from the centre as the radius, so $$\lvert\vec{p}\rvert = \lvert\vec{a}\rvert$$. The arrows from the third corner to the two ends are $$\vec{a} - \vec{p}$$ and $$-\vec{a} - \vec{p}$$. Their dot product is

$$\begin{aligned} (\vec{a} - \vec{p})\cdot(-\vec{a} - \vec{p}) &= -\lvert\vec{a}\rvert^2 - \vec{a}\cdot\vec{p} + \vec{p}\cdot\vec{a} \\[4pt] &\quad {} + \lvert\vec{p}\rvert^2 \\[4pt] &= \lvert\vec{p}\rvert^2 - \lvert\vec{a}\rvert^2 \\[4pt] &= 0 \end{aligned}$$

It is the same line of algebra as in (a). Test with (3, 4): the arrows are (2, −4) and (−8, −4), and $$-16 + 16 = 0$$. With (−4, 3): the arrows are (9, −3) and (−1, −3), and $$-9 + 9 = 0$$.

(c) The diagonals are again $$\vec{a} + \vec{b}$$ and $$\vec{a} - \vec{b}$$. Step 7 gives both squares:

$$\begin{aligned} \lvert\vec{a} + \vec{b}\rvert^2 &= \lvert\vec{a}\rvert^2 + 2\,\vec{a}\cdot\vec{b} + \lvert\vec{b}\rvert^2 \\[4pt] \lvert\vec{a} - \vec{b}\rvert^2 &= \lvert\vec{a}\rvert^2 - 2\,\vec{a}\cdot\vec{b} + \lvert\vec{b}\rvert^2 \end{aligned}$$

Add them. The dot products cancel, and $$2\lvert\vec{a}\rvert^2 + 2\lvert\vec{b}\rvert^2$$ is left, the squares of the four sides. Test: the diagonals are (5, 4) and (3, −2), with the squares 41 and 13, together 54. The sides have the squares 17 and 10, and $$2 \cdot 17 + 2 \cdot 10 = 54$$.

(d) Let the corners be the points $$\vec{a}$$, $$\vec{b}$$ and $$\vec{c}$$. The middle of the side from $$\vec{b}$$ to $$\vec{c}$$ is $$\tfrac12(\vec{b} + \vec{c})$$. If the three medians share a point, it should treat the three corners alike. That tells how far to go. A walk from $$\vec{a}$$ over the fraction t of the way to this middle ends at $$(1 - t)\,\vec{a} + \tfrac{t}{2}\,\vec{b} + \tfrac{t}{2}\,\vec{c}$$. The three numbers in front are equal when $$1 - t = \tfrac{t}{2}$$, so $$t = \tfrac23$$. Go two thirds of the way:

$$\vec{a} + \tfrac23\left(\tfrac12(\vec{b} + \vec{c}) - \vec{a}\right) = \tfrac13\,(\vec{a} + \vec{b} + \vec{c})$$

The result treats the three corners alike. So the same point comes out when the walk starts from $$\vec{b}$$ or from $$\vec{c}$$. It lies on all three medians. Test: $$\tfrac13(1 + 5 + 3,\ 1 + 2 + 6) = (3, 3)$$. The middle of the side from (5, 2) to (3, 6) is (4, 4), and two thirds of the way from (1, 1) to (4, 4) is (3, 3).

**Check.** The tests are the check. In (b), also make sure that the two third corners lie on the circle: $$3^2 + 4^2 = 25$$ and $$(-4)^2 + 3^2 = 25$$.

**Answer:** (a) and (b) both rest on $$(\vec{a} + \vec{b})\cdot(\vec{a} - \vec{b}) = \lvert\vec{a}\rvert^2 - \lvert\vec{b}\rvert^2$$. (c) The sum is 54 on both sides. (d) The medians meet at $$\tfrac13(\vec{a} + \vec{b} + \vec{c})$$, here (3, 3).

</details>

The point of (d) is the balance point of the triangle: a triangle cut from cardboard balances on a pin placed there. It is the average of the three corners, and an average of vectors is what the paper below uses.

## In a paper

Tomas Mikolov, Kai Chen, Greg Corrado and Jeffrey Dean, "Efficient Estimation of Word Representations in Vector Space", arXiv 1301.3781, 2013.

A program reads a very large amount of text and gives every word a vector, a list of a few hundred numbers. Nobody chooses these numbers. They are adjusted, step by step, until the vectors are good at predicting which words stand near which in the text. The paper is about two fast ways to do this training, and it uses news text of about 6 billion words. What matters for this lesson is how the authors test the result. They test it with the arithmetic of Steps 3 and 4. The introduction says:

> it was shown for example that vector(”King”) - vector(”Man”) + vector(”Woman”) results in a vector that is closest to the vector representation of the word Queen

Three vectors are subtracted and added, component by component. The picture behind it is the parallelogram of Step 3. If the step from man to king is nearly the same arrow as the step from woman to queen, then king minus man plus woman ends near queen. Section 4 of the paper spells the method out:

> To find a word that is similar to small in the same sense as biggest is similar to big, we can simply compute vector X = vector(”biggest”) − vector(”big”) + vector(”small”). Then, we search in the vector space for the word closest to X measured by cosine distance, and use it as the answer to the question (we discard the input question words during this search).

The paper does not write a formula for the cosine distance. In common use it is 1 minus the cosine of the angle between two vectors, and that cosine is the one of Step 7, the dot product divided by the two lengths. So the closest word is the word whose vector makes the smallest angle with X. The lengths of the vectors play no part. With 300 components nobody can draw the angle, and Step 9 said why the formula still works.

**Reproduce it.** The real vectors have hundreds of components and cannot be worked by hand. The nine vectors below are invented for this lesson, with two components, so that they can be drawn. They are not from the paper. The method applied to them is the paper's.

| word | vector | word | vector | word | vector |
| --- | --- | --- | --- | --- | --- |
| man | (3.0, 1.0) | king | (4.2, 3.6) | boy | (2.2, 0.6) |
| woman | (1.2, 3.0) | queen | (2.2, 5.8) | girl | (0.4, 2.2) |
| prince | (3.2, 3.4) | princess | (1.4, 5.0) | apple | (−1.5, 0.5) |

{% include figure.html name="vec-words" caption="Nine invented word vectors, drawn as points. The step from man to king and the step from woman to queen are nearly the same arrow. The point X is king minus man plus woman." %}

First the vector X:

$$\begin{aligned} \vec{X} &= (4.2 - 3.0 + 1.2,\ \ 3.6 - 1.0 + 3.0) \\[4pt] &= (2.4,\ 5.6) \end{aligned}$$

Its length is $$\sqrt{5.76 + 31.36} = 6.0926$$. Now the cosine between X and every word, from the dot product and the two lengths:

| word | dot product with X | length | cosine |
| --- | --- | --- | --- |
| woman | 2.88 + 16.80 = 19.68 | 3.2311 | 0.9997 |
| queen | 5.28 + 32.48 = 37.76 | 6.2032 | 0.9991 |
| princess | 3.36 + 28.00 = 31.36 | 5.1923 | 0.9913 |
| girl | 0.96 + 12.32 = 13.28 | 2.2361 | 0.9748 |
| prince | 7.68 + 19.04 = 26.72 | 4.6690 | 0.9393 |
| king | 10.08 + 20.16 = 30.24 | 5.5317 | 0.8973 |
| man | 7.20 + 5.60 = 12.80 | 3.1623 | 0.6644 |
| boy | 5.28 + 3.36 = 8.64 | 2.2804 | 0.6219 |
| apple | −3.60 + 2.80 = −0.80 | 1.5811 | −0.0830 |

Work two rows yourself. For queen: $$\tfrac{37.76}{6.0926 \cdot 6.2032} = \tfrac{37.76}{37.794} = 0.9991$$. For apple the dot product is negative, so its vector is more than 90° away from X.

Three things can be read from the table.

**The bracket in the quotation matters.** The word with the largest cosine is woman, one of the three words of the question. The paper does not say why it discards those words. The toy shows one way in which a question word can come out on top. With king, man and woman discarded, the answer is queen, as it should be. Its vector is 2.43° away from X, and the next word, princess, is 7.56° away.

**The cosine sees the direction only.** Measure with the plain distance of Step 4 instead. From X to queen the arrow is (0.2, −0.2), with the length 0.283. From X to woman it is (1.2, 2.6), with the length 2.864. By distance, queen is the nearest word by far, and woman is not even close. The two ways of measuring disagree because woman has nearly the direction of X and only about half its length. The paper measures by the cosine.

**The method rests on equal arrows.** The step from man to king is $$(1.2, 2.6)$$, and the step from woman to queen is $$(1.0, 2.8)$$. The cosine between them is $$\tfrac{1.20 + 7.28}{2.8636 \cdot 2.9732} = 0.9960$$, an angle of about 5°. The answer comes out right to the extent that one relation between words is one arrow between their vectors.

The paper then counts how often the method finds the right word:

> Question is assumed to be correctly answered only if the closest word to the vector computed using the above method is exactly the same as the correct word in the question; synonyms are thus counted as mistakes.

Its test set has 8869 questions about meaning, such as a country and its capital, and 10675 about grammar, such as big and biggest. That is 19544 questions. One of the paper's models, with 300 components and trained on 783 million words, answers 53.3% of them. That is about 10,400 questions right and 9,100 wrong. The best model in the paper, with 1000 components and trained on 6 billion words, reaches 65.6%. The authors are open about the limits. Of their own table of examples, which has lines such as Paris − France + Italy = Rome, they write that by the strict count "the results in Table 8 would score only about 60%".

One more step of the paper can be reproduced. Near the end it says:

> By using ten examples instead of one to form the relationship vector (we average the individual vectors together), we have observed improvement of accuracy of our best models by about 10% absolutely on the semantic-syntactic test.

Take the question "man is to king as girl is to what?", with the expected answer princess. With one example of the relation, the vector to search for is

$$\begin{aligned} &\text{girl} + (\text{king} - \text{man}) \\[4pt] &\quad = (0.4 + 1.2,\ \ 2.2 + 2.6) = (1.6,\ 4.8) \end{aligned}$$

Its length is 5.0596. The cosine with queen is $$\tfrac{3.52 + 27.84}{5.0596 \cdot 6.2032} = 0.9992$$, and with princess it is $$\tfrac{2.24 + 24.00}{5.0596 \cdot 5.1923} = 0.9988$$. Queen wins, and by the strict count the answer is wrong.

Now use a second example of the same relation, boy and prince. The step from boy to prince is $$(3.2 - 2.2,\ 3.4 - 0.6) = (1.0, 2.8)$$. The average of the two steps is half their sum:

$$\tfrac12\left((1.2, 2.6) + (1.0, 2.8)\right) = (1.1,\ 2.7)$$

The vector to search for is now $$(0.4 + 1.1,\ 2.2 + 2.7) = (1.5, 4.9)$$, with the length 5.1245. The cosine with princess is $$\tfrac{2.10 + 24.50}{5.1245 \cdot 5.1923} = 0.9997$$, and with queen it is $$\tfrac{3.30 + 28.42}{5.1245 \cdot 6.2032} = 0.9979$$. Princess wins. In the toy, a second example repairs the answer, in the way the paper reports for its real vectors.

Everything in this section was done with the tools of the lesson: adding and subtracting vectors, an average, the dot product and the cosine. The paper uses the same tools on vectors with hundreds of components. Stage 12 takes up vectors of any size.

## In code

Optional. Nothing later depends on it.

The opening left a question behind: which winds cost the rider effort? The program answers it with a simple model of the air. The air pushes on the rider along the felt wind, and the push grows with the square of the felt speed. As a vector, with $$\vec{a}$$ for the felt wind:

$$\vec{F} = k\,\lvert\vec{a}\rvert\,\vec{a}$$

The program takes k = 0.2 kg/m. That is an assumed value of the right size for a rider who bends low on a racing bike. Someone who sits upright on a city bike has about 0.3 kg/m, and then every power below is half as large again. The model treats the rider as equally bulky from every side, which is rough. By Step 8, $$\vec{F}\cdot\vec{v}$$ is the power that the air passes on to the motion. If it is negative, the air takes that much out, and the rider has to put it back in: $$-\vec{F}\cdot\vec{v}$$. The rider moves at 8 m/s along the second axis, and the wind is 6 m/s from a direction that is counted from the nose of the bike.

```python
import math


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def scale(k, a):
    return (k * a[0], k * a[1])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def length(a):
    return math.sqrt(dot(a, a))


def wind_from(angle, speed):
    """Velocity of a wind that comes from `angle` degrees off the nose."""
    t = math.radians(angle)
    return (-speed * math.sin(t), -speed * math.cos(t))


def power(rider, wind, k=0.2):
    """Watts that the rider spends against the air."""
    felt = sub(wind, rider)
    drag = scale(k * length(felt), felt)
    return -dot(drag, rider)


if __name__ == "__main__":
    rider = (0.0, 8.0)
    print(f"still air: {power(rider, (0.0, 0.0)):.1f} W")
    for angle in range(0, 181, 30):
        felt = sub(wind_from(angle, 6.0), rider)
        off = math.degrees(math.atan2(abs(felt[0]), -felt[1]))
        watts = power(rider, wind_from(angle, 6.0))
        print(f"wind from {angle:3d}: felt {length(felt):5.2f} m/s"
              f" from {off:4.1f}, {watts:5.1f} W")
```

```text
still air: 102.4 W
wind from   0: felt 14.00 m/s from  0.0, 313.6 W
wind from  30: felt 13.53 m/s from 12.8, 285.7 W
wind from  60: felt 12.17 m/s from 25.3, 214.1 W
wind from  90: felt 10.00 m/s from 36.9, 128.0 W
wind from 120: felt  7.21 m/s from 46.1,  57.7 W
wind from 150: felt  4.11 m/s from 46.9,  18.4 W
wind from 180: felt  2.00 m/s from  0.0,   6.4 W
```

In still air the rider spends 102.4 W against the air. A headwind of 6 m/s triples that, and the same wind from behind leaves almost nothing. The line for 90° is the wind of the opening. It has no part along the road, and still it costs 128.0 W, a quarter more than still air. The reason is in the formula for the force. The side wind makes the felt wind longer, 10 m/s in place of 8 m/s, and the factor $$\lvert\vec{a}\rvert$$ makes every component of the push larger, also the one along the road: $$0.2 \cdot 10 \cdot 8 = 16$$ N in place of $$0.2 \cdot 8 \cdot 8 = 12.8$$ N.

{% include figure.html name="vec-power" caption="The power against the air for a rider at 8 m/s in a wind of 6 m/s, by the direction the wind comes from. The level line is the power in still air. The wind helps only where the curve is below that line." %}

Look at the column "from" as well. Even at 150°, when the wind comes from well behind, the rider feels it from 46.9° off the nose.

**Your turn.** At 90° the wind costs more than still air, and at 180° it costs less. So between the two there is a direction at which the wind costs exactly as much as still air. Write a function `break_even(rider_speed, wind_speed)` that finds it by halving, as in lesson 6.9. Print it for winds of 2, 6 and 10 m/s and a rider at 8 m/s, together with the share of all wind directions that cost the rider power.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def break_even(rider_speed, wind_speed):
    rider = (0.0, rider_speed)
    still = power(rider, (0.0, 0.0))
    low, high = 90.0, 180.0
    for _ in range(40):
        middle = (low + high) / 2
        if power(rider, wind_from(middle, wind_speed)) > still:
            low = middle
        else:
            high = middle
    return (low + high) / 2


for speed in (2.0, 6.0, 10.0):
    angle = break_even(8.0, speed)
    print(f"wind {speed:4.1f} m/s: break-even at {angle:5.1f},"
          f" {angle / 1.8:.0f}% of directions cost")
```

```text
wind  2.0 m/s: break-even at  93.5, 52% of directions cost
wind  6.0 m/s: break-even at  99.7, 55% of directions cost
wind 10.0 m/s: break-even at 103.4, 57% of directions cost
```

A wind of 6 m/s must come from more than 99.7° off the nose, from behind the rider's shoulder, before it helps. Winds from all other directions cost power, and those are 55% of all directions. The share is the angle divided by 180°, because the left and the right side are alike. So in this model the riders' complaint has two parts that are true. Every wind slower than the rider is felt from ahead, and more than half of all wind directions cost effort.

</details>
