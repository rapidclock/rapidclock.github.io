---
title: "Lines, Planes and the Cross Product"
description: "A triangular sun sail hangs from three hooks. How much cloth is it? Does a lamp fit under it? Will the rain run off? One vector answers all three questions. You learn to write lines and planes in space, to find the direction that stands at right angles to a surface, and to get areas, volumes and distances from it. And you see why light leaks through the seams of a computer picture."
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/dot-product-length-and-projection/
next:
  - /math/linear-algebra/matrices-as-machines/
---

## The problem

Over a terrace a family wants to hang a sun sail, a triangle of cloth between three hooks. Two hooks are in the wall of the house, and one is on a post in the garden. In metres, with the first two numbers along the ground and the third one upwards, the hooks are at

$$\begin{aligned} A &= (0, 0, 4.5) \\ B &= (4, 0, 4) \\ C &= (2, 4, 2.25) \end{aligned}$$

Three questions before anybody orders cloth:

- *How many square metres is the sail?* On the ground, under it, you could draw a triangle and measure it. But the sail hangs at a slant, so it is larger than its shadow.
- *There is a lamp on a pole, with its top at (3, 1, 3.5).* Does it fit under the sail? How much room is left?
- *Will the rain run off?* A cloth that hangs too flat collects water, sags, and one day it tears. The seller asks for a slope of at least 15 degrees.

{% include figure.html name="cp-sail" caption="The sail between its three hooks, its shadow on the ground at noon under a high Sun, and the lamp. Is the lamp under the cloth, or already in it?" %}

You could answer the first question with the three side lengths (lesson 6.10). For the second you need the height of the cloth above one spot, and for the third its steepest direction. That looks like three problems with three methods. **But a surface that is flat has one direction that decides everything: the direction in which it faces.** Find this one arrow, and all three answers can be read off.

## Building the idea

### Step 1: A line is a start and a direction

In the plane you write a line as y = mx + b. In space that does not work. One equation is not enough, and there is no single slope. But think of an ant that walks along the edge from A to B. It starts at $$A$$, and in each unit of time it moves by the same arrow $$\mathbf u = B - A = (4, 0, -0.5)$$:

$$\mathbf x = A + t\,\mathbf u = (4t,\; 0,\; 4.5 - 0.5t)$$

At t = 0 the ant is at A, at t = 1 it is at B, at t = 0.5 it is in the middle. For t = 2 it would be as far beyond B again. If t may be any number, you get the whole line. If t stays between 0 and 1, you get the edge. If t starts at 0 and never ends, you have a **ray**, such as light from a lamp. Lesson 6.13 called such a thing a parametric description. The letter t is the clock of the ant.

*A line has many descriptions.* Any point of it can be the start, and any multiple of the arrow can be the direction. So do not compare two formulas letter by letter. Test whether the directions are parallel, and whether the start of the one lies on the other.

*In space, two lines usually miss each other.* In the plane two lines that are not parallel must cross. In space one can pass above the other, like a bridge over a road. Such lines are called **skew**. If you look for a common point, you have three equations and only two unknowns, one clock for each line. The third equation is the test, as with the keeper's sacks in lesson 12.1.

### Step 2: A plane is all points with the same shadow

There are two ways to say "plane", and each is good for something else.

*You can walk on it.* Start at A and take so much of $$\mathbf u = B - A$$ and so much of $$\mathbf v = C - A$$:

$$\mathbf x = A + s\,\mathbf u + t\,\mathbf v$$

This is the span of two arrows, moved away from 0. It is good for *making* points.

*Or you can say what all its points have in common.* Stick a long pole at right angles through the plane. Drop a right angle from any point of the plane onto the pole. You always land at the same spot. So all points of the plane have the same shadow on this pole. A shadow is a dot product (lesson 12.2). Let $$\mathbf n$$ be the direction of the pole:

$$\mathbf n\cdot\mathbf x = c$$

{% include figure.html name="cp-pole" caption="A pole stands at right angles to the plane. Every point of the plane has the same shadow on the pole. That is all that the equation of a plane says." %}

This is good for *testing* points. The arrow $$\mathbf n$$ is a **normal vector** of the plane. Written out, a plane looks like this:

$$x + 4y + 8z = 36$$

And here you can read the normal vector at sight: it stands in front of the letters, (1, 4, 8). Put in the three hooks: 0 + 0 + 36 = 36 ✓, 4 + 0 + 32 = 36 ✓, 2 + 16 + 18 = 36 ✓. So this *is* the plane of the sail. Where the numbers 1, 4 and 8 come from is the topic of the next step.

**The lamp.** Put its top into the left side: 3 + 4 + 28 = 35. Not 36, so it does not touch the plane. It is on the side with the smaller numbers. That is the side of the origin, where the sum is 0, so below the cloth. *Good, but how close?* The left side grows by $$\lvert\mathbf n\rvert$$ for each metre that you walk along the pole. And $$\lvert\mathbf n\rvert = \sqrt{1 + 16 + 64} = 9$$. So the missing 1 is one ninth of a metre:

$$\begin{aligned} \text{distance} &= \frac{\mathbf n\cdot\mathbf x - c}{\lvert\mathbf n\rvert} \\[4pt] &= \frac{35 - 36}{9} = -0.11 \text{ m} \end{aligned}$$

Eleven centimetres. That fits on paper. In the first wind the cloth hits the lamp. (Is there cloth above the lamp at all? Yes. Seen from above, the edge from B to C runs from (4, 0) to (2, 4), and at y = 1 it has x = 3.5. The lamp has x = 3.)

### Step 3: One arrow at right angles to two others

The normal vector must stand at right angles to everything in the plane. For that it is enough if it is orthogonal to $$\mathbf u$$ and to $$\mathbf v$$ (Problem 5 of lesson 12.2). That is two equations for three numbers. For the sail, with $$\mathbf u = (4, 0, -0.5)$$ and $$\mathbf v = (2, 4, -2.25)$$:

$$\begin{aligned} 4n_1 - 0.5n_3 &= 0 \\ 2n_1 + 4n_2 - 2.25n_3 &= 0 \end{aligned}$$

You may choose one number, because every multiple of a normal vector is one too. Take $$n_3 = 16$$. Then $$n_1 = 2$$, and $$4n_2 = 36 - 4$$, so $$n_2 = 8$$. The vector is (2, 8, 16), or shorter (1, 4, 8).

You can do this once and for all, with letters. Choose for $$n_3$$ the number $$D = u_1v_2 - u_2v_1$$ of lesson 12.1. Then two equations for $$n_1$$ and $$n_2$$ are left, $$u_1n_1 + u_2n_2 = -u_3D$$ and $$v_1n_1 + v_2n_2 = -v_3D$$. Solve them with the formulas of that lesson, and D cancels: $$n_1 = u_2v_3 - u_3v_2$$ and $$n_2 = u_3v_1 - u_1v_3$$. (That it also works for D = 0 is shown below, by a test.) The result is called the **cross product**:

$$\mathbf u\times\mathbf v = \begin{pmatrix} u_2v_3 - u_3v_2 \\ u_3v_1 - u_1v_3 \\ u_1v_2 - u_2v_1 \end{pmatrix}$$

Do not learn it by heart. Look at how it is built. *Each place leaves out its own row.* For the first place, cover the first numbers of both vectors. What remains is a little square with four numbers, and you take "down to the right minus down to the left": $$u_2v_3 - u_3v_2$$. The same for the third place with the first two rows. For the middle place it is the same with the other sign. (Or go round in a circle, 1, 2, 3, 1, 2: after 2, 3 comes 3, 1 and then 1, 2.)

For the sail:

$$\begin{pmatrix} 4 \\ 0 \\ -0.5 \end{pmatrix}\times\begin{pmatrix} 2 \\ 4 \\ -2.25 \end{pmatrix} = \begin{pmatrix} 0 + 2 \\ -1 + 9 \\ 16 - 0 \end{pmatrix}$$

That is (2, 8, 16), as before.

*Always test it, it takes five seconds:* (2, 8, 16) · (4, 0, −0.5) = 8 − 8 = 0 ✓ and (2, 8, 16) · (2, 4, −2.25) = 4 + 32 − 36 = 0 ✓. A slip with a sign hardly ever survives this test.

And the slope? The sail faces along (1, 4, 8), and a flat ceiling would face along (0, 0, 1). The angle between the two is the slope: cos θ = 8/9, so θ = 27.3°. The rain runs off. *In which direction?* The normal leans towards (1, 4) on the ground, so the water runs that way, mostly towards the garden.

### Step 4: Its length is an area

There are many normal vectors. Why this one? Look at its length: $$\sqrt{4 + 64 + 256} = 18$$. Now measure the parallelogram with the sides $$\mathbf u$$ and $$\mathbf v$$, that is, base times height. It is 18 square metres. That is no accident:

> **The cross product $$\mathbf u\times\mathbf v$$ stands at right angles to both, and its length is the area of the parallelogram between them.**

The sail is half of it: *9 square metres.* That was the first question.

Where does an area come from in such a formula? Look at the shadows. At noon with the Sun straight above, the sail throws a shadow on the ground. Its corners are (0, 0), (4, 0) and (2, 4), and its area is 8 square metres. Lamps from the side throw a shadow on the one wall, 1 square metre, and on the other wall, 4 square metres. Now compare with (2, 8, 16), or rather with half of it: **(1, 4, 8)**.

{% include figure.html name="cp-shadows" caption="The three shadows of the sail: 8 square metres on the ground, 4 on one wall and 1 on the other. They are the three components of half the cross product." %}

*Apart from their signs, the three components of the cross product are the areas of the three shadows of the parallelogram.* For the triangle it is half of each. The third component $$u_1v_2 - u_2v_1$$ contains no heights at all. It is the area of what you see from above. This little formula has followed you since lesson 6.12, and in 12.1 it told you whether a net is a real net. Now you know what it measures.

And there is a Pythagoras for areas: 1² + 4² + 8² = 81 = 9² ✓. The square of a slanted area is the sum of the squares of its three shadows.

### Step 5: Which of the two sides?

A surface has two sides, so there are two directions at right angles to it. The cross product chooses one. The rule: point the fingers of your *right* hand along $$\mathbf u$$ and bend them towards $$\mathbf v$$. The thumb shows $$\mathbf u\times\mathbf v$$. Seen from its tip, the turn from $$\mathbf u$$ to $$\mathbf v$$ goes against the clock.

If you swap the two, all signs change:

$$\mathbf v\times\mathbf u = -\,\mathbf u\times\mathbf v$$

So here *the order matters*. That is new, and people forget it. It is also useful. In a computer model every triangle has its three corners listed in an order that runs against the clock when you look at it from outside. Then the cross product always points out of the body, and the program knows which side is inside.

Two more habits of this product. A vector with itself gives 0, because there is no area between them. More generally, $$\mathbf u\times\mathbf v = \mathbf 0$$ exactly if one of them is a multiple of the other. And brackets matter: $$(\mathbf u\times\mathbf v)\times\mathbf w$$ is in general not $$\mathbf u\times(\mathbf v\times\mathbf w)$$. What stays is that you may multiply out sums and move numbers to the front.

### Step 6: And with a third arrow, a volume

Take a slanted box with the edges $$\mathbf u$$, $$\mathbf v$$ and $$\mathbf w$$. Its volume is the area of the floor times the height. The floor has the area $$\lvert\mathbf u\times\mathbf v\rvert$$. The height is the shadow of $$\mathbf w$$ on the normal. Put both together, and the length of the normal cancels:

$$\text{volume} = (\mathbf u\times\mathbf v)\cdot\mathbf w$$

{% include figure.html name="cp-box" caption="A slanted box. The cross product of two edges stands on the floor, and its length is the area of the floor. The third edge has a shadow on it, and this is the height." %}

This number is called the **triple product**. It can be negative: then $$\mathbf w$$ points to the other side of the floor than the cross product. So the size is a volume, and the *sign* says on which side you are.

And if it is 0? Then the box is flat. The third arrow lies in the plane of the other two. In other words: *the three are linearly dependent.* In lesson 12.1 the keeper needed an equation for this. Now it is one number. For the three sacks: (10, 4, 2) × (4, 2, 14) = (52, −132, 4), and the dot product with the third sack (12, 5, 9) is 624 − 660 + 36 = 0 ✓. The bags lie in one plane.

A pyramid with a triangular floor is one sixth of the box. (Half for the triangle, a third for the pyramid, as in lesson 10.11.)

### Step 7: Where does a line hit a plane?

This is the question of every ray of light, every bullet in a game and every hole that you drill. And the two descriptions fit together perfectly: the line *makes* points, and the plane *tests* them. Put the one into the other. A bird flies from (1, 1, 1) in the direction (0, 1, 1). Does it hit the sail?

$$\begin{aligned} \mathbf x &= (1,\; 1 + t,\; 1 + t) \\ 1 + 4(1 + t) + 8(1 + t) &= 36 \\ 13 + 12t &= 36 \end{aligned}$$

So t = 23/12 = 1.92 and the point is (1, 2.92, 2.92). That is one linear equation for one unknown, always. So there are three cases, and you know them from lesson 1.4: one solution, none, or all. *None* means that the line runs parallel to the plane. *All* means that it lies in it. You see both at $$\mathbf n\cdot\mathbf d = 0$$, where $$\mathbf d$$ is the direction of the line.

Two more tests are needed in practice, and both are easily forgotten. *Is t positive?* A negative t means that the plane is behind you. Here it is positive ✓. *Is the point inside the triangle?* The plane is endless, and the sail is not. Look from above, at x and y only. The edge from A to C runs from (0, 0) to (2, 4), so where y is 2.92, it has x = 1.46. The bird has x = 1, so it is outside. *It hits the plane, and it misses the sail.*

For a computer this test must be simpler. It stands on each edge in turn and asks on which side the point lies. A triple product gives a sign for that. The paper at the end of this lesson is about these three signs, and about what happens when a computer rounds them.

Now play with the sail. Move the two hooks and see what happens to the area, to the slope and to the lamp. Can you hang it so that the rain runs off *and* the lamp has half a metre of room?

{% include viz.html type="function-plot" family="sail" caption="Hook A stays at 4.5 metres. You choose the heights of B and C and the direction from which you look. The arrow stands at right angles to the cloth, and the numbers are the cross product." %}

## Where the formula comes from

**Why it is orthogonal.** Multiply out $$\mathbf u\cdot(\mathbf u\times\mathbf v)$$:

$$\begin{aligned} & u_1(u_2v_3 - u_3v_2) + u_2(u_3v_1 - u_1v_3) \\[4pt] & + u_3(u_1v_2 - u_2v_1) \end{aligned}$$

There are six products, each with two u and one v. Take $$u_1u_2v_3$$: it appears once with plus and once with minus. So do the other two. All of it is 0. With $$\mathbf v$$ it is the same.

**Why its length is the area.** Drop a right angle from the tip of $$\mathbf v$$ onto the line of $$\mathbf u$$. The height h of the parallelogram is the length of the rest. By lesson 12.2

$$h^2 = \lvert\mathbf v\rvert^2 - \frac{(\mathbf u\cdot\mathbf v)^2}{\lvert\mathbf u\rvert^2}$$

The area is $$\lvert\mathbf u\rvert$$ times h, so its square is

$$\text{area}^2 = \lvert\mathbf u\rvert^2\,\lvert\mathbf v\rvert^2 - (\mathbf u\cdot\mathbf v)^2$$

Now multiply out both sides in components. (Do it once in your life, on a large sheet.) The right side is $$(u_1^2 + u_2^2 + u_3^2)(v_1^2 + v_2^2 + v_3^2) - (u_1v_1 + u_2v_2 + u_3v_3)^2$$. The terms $$u_1^2v_1^2$$, $$u_2^2v_2^2$$ and $$u_3^2v_3^2$$ cancel. What is left can be sorted into three groups like this one:

$$u_1^2v_2^2 + u_2^2v_1^2 - 2u_1v_1u_2v_2 = (u_1v_2 - u_2v_1)^2$$

And these are exactly the squares of the three components of $$\mathbf u\times\mathbf v$$. So the length is the area. For two components, one group is left, and that proves that $$u_1v_2 - u_2v_1$$ is the area of a parallelogram in the plane, up to its sign. You have also proved the Pythagoras for areas.

With $$\mathbf u\cdot\mathbf v = \lvert\mathbf u\rvert\lvert\mathbf v\rvert\cos\theta$$ and $$1 - \cos^2\theta = \sin^2\theta$$ the same line says

$$\lvert\mathbf u\times\mathbf v\rvert = \lvert\mathbf u\rvert\,\lvert\mathbf v\rvert\sin\theta$$

*The dot product measures how much two arrows agree. The cross product measures how much they stand across each other.* The one is largest when both point the same way, the other when they stand at right angles. (For two opposite arrows the cross product is 0, just as for two equal ones.)

**The distance from a plane.** Let $$\mathbf p$$ be your point and $$\mathbf q$$ any point of the plane. The distance is the shadow of $$\mathbf p - \mathbf q$$ on the normal: $$\frac{\mathbf n\cdot(\mathbf p - \mathbf q)}{\lvert\mathbf n\rvert}$$. And because $$\mathbf n\cdot\mathbf q = c$$, this is $$\frac{\mathbf n\cdot\mathbf p - c}{\lvert\mathbf n\rvert}$$. You do not even need to know the foot. The sign says on which side you are, plus on the side to which $$\mathbf n$$ points.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A line: start plus t times a direction. A plane: all points have the same dot product with the normal. The cross product: each component is the area of one shadow, so it leaves out its own direction, and what remains is the little formula "one diagonal minus the other". If you have forgotten a sign, find it with the test: the dot product with both vectors must be 0. And for the length: base times height, with the height from the projection.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Does the shadow of the antenna fall on the solar panel?

A roof rises evenly towards the north. In metres, with x to the east, y to the north and z upwards, its two lower corners are at (0, 0, 3) and (8, 0, 3), and one upper corner is at (0, 6, 6). A solar panel lies flat on the roof. It covers x from 1 to 3 and y from 2 to 5. The owner wants to put an antenna on the roof, a straight pole from (5, 1, 3.5) up to (5, 1, 7). In the morning the light travels in the direction (−2, 1, −2).

**Asked.** Where does the shadow of the tip fall? Does the shadow of the pole touch the panel?

**Plan.** First the plane of the roof, from three points: two edges, cross product, right side. Then the ray of light that touches the tip: start plus t times direction. Put it into the plane.

**Work.** *Two edges from the first corner:* (8, 0, 0) and (0, 6, 3).

$$\begin{pmatrix} 8 \\ 0 \\ 0 \end{pmatrix}\times\begin{pmatrix} 0 \\ 6 \\ 3 \end{pmatrix} = \begin{pmatrix} 0 \\ -24 \\ 48 \end{pmatrix}$$

Only the direction counts, so divide by 24: $$\mathbf n = (0, -1, 2)$$. The right side comes from any corner: 0 + 0 + 6 = 6. So the roof is −y + 2z = 6. *Test with the upper corner:* −6 + 12 = 6 ✓.

*The ray:* (5 − 2t, 1 + t, 7 − 2t). Put it in:

$$\begin{aligned} -(1 + t) + 2(7 - 2t) &= 6 \\ 13 - 5t &= 6 \end{aligned}$$

So t = 1.4, and the tip throws its shadow at (2.2, 2.4, 4.2).

**Close.** *Check:* −2.4 + 8.4 = 6 ✓, and t is positive, so the roof lies in front of the light and not behind it ✓. With x = 2.2 and y = 2.4 the point lies on the panel.

*And the rest of the pole?* Its foot stands on the roof, so the shadow begins there, at (5, 1), and it ends at (2.2, 2.4). It is a straight piece, because all rays that touch the pole lie in one plane, and two planes cut in a line. It enters the panel at x = 3. (There y = 1 + 1.4 · 2/2.8 = 2, so it comes in just at the corner. From there on both x and y are inside.) So of its length from x = 5 to x = 2.2 the last 0.8 of 2.8 lies on the panel, about 29 per cent.

*What does that mean for the owner?* One direction of light is one moment. For a decision you need the whole day, and the winter with its low Sun. But you have the machine for it now: only the direction changes, and the roof stays.

{% include figure.html name="cp-roof" caption="The roof with the panel and the antenna. The ray that touches the tip of the pole ends on the panel." %}

### Example 2: Your move. A cable car and a power line

A power line runs level at a height of 30 metres, through (0, 0, 30) in the direction (1, 1, 0). A cable car is planned along the line through (31, 4, 3) in the direction (1, 2, 2). The rule says: keep at least 10 metres between them.

- (a) Where do the two lines cross on the map, so if you look from above? How far is the one above the other there?
- (b) Find a direction that stands at right angles to both.
- (c) How close do the two lines really come?
- (d) At which two points?
- (e) The answer to (c) is a distance between two straight lines. What is missing before you may build?

<details class="check" markdown="1">
<summary>Part (a): the view from above</summary>

The power line is (s, s, 30), and the cable is (31 + t, 4 + 2t, 3 + 2t). On the map x and y must agree: s = 31 + t and s = 4 + 2t. So t = 27 and s = 58. At (58, 58) the power line hangs at 30 metres and the cable at 57. That is 27 metres. It looks very safe.

Note the two letters. Each line needs its own clock (Example 3).

</details>

<details class="check" markdown="1">
<summary>Part (b): the common right angle</summary>

$$\begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}\times\begin{pmatrix} 1 \\ 2 \\ 2 \end{pmatrix} = \begin{pmatrix} 2 \\ -2 \\ 1 \end{pmatrix}$$

Test: 2 − 2 + 0 = 0 ✓ and 2 − 4 + 2 = 0 ✓. The length is 3.

</details>

<details class="check" markdown="1">
<summary>Part (c): the true distance</summary>

Take any connection from one line to the other, say from (0, 0, 30) to (31, 4, 3). It is (31, 4, −27). If you walk along one of the lines, this connection changes, but its shadow on the common normal does not, because each line stands at right angles to it. So the shadow is the distance:

$$\begin{aligned} & \tfrac13\,(31, 4, -27)\cdot(2, -2, 1) \\[4pt] &= \tfrac13\,(62 - 8 - 27) = 9 \end{aligned}$$

Only 9 metres. The plan breaks the rule. The gap of 27 metres was measured straight upwards, and the nearest way is not straight upwards. For a steep cable the difference is large.

</details>

<details class="check" markdown="1">
<summary>Part (d): the two nearest points</summary>

From a point (s, s, 30) you go 9 metres along the normal, that is 3 · (2, −2, 1) = (6, −6, 3). (The 9 in (c) was positive, so the cable lies on the side to which the normal points. With −9 you would go the other way.) There you must arrive on the cable:

$$\begin{aligned} s + 6 &= 31 + t \\ s - 6 &= 4 + 2t \\ 33 &= 3 + 2t \end{aligned}$$

The third gives t = 15, the first s = 40, and the second agrees: 34 = 34 ✓. So (40, 40, 30) on the power line and (46, 34, 33) on the cable. The nearest place is not at all where the lines cross on the map.

{% include figure.html name="cp-cables" caption="The two lines in space. Straight upwards there are 27 metres between them. The shortest way leans to the side, stands at right angles to both, and has only 9 metres." %}

</details>

<details class="check" markdown="1">
<summary>Part (e): what the lines leave out</summary>

Both cables sag, and in summer the power line sags more than in winter. A cabin hangs several metres *below* its cable, and the wind swings it to the side. All of this makes the distance smaller. So a distance between two ideal lines is the best case. And high voltage can jump, so 10 metres of air are not a luxury.

</details>

### Example 3: Off the usual path. The drones that never meet

Two delivery drones fly straight and at constant speed. At the time t, in seconds, the first is at (6t, 2t, 40). The second is at (60 − 2t, −20 + 6t, 34 + t). A planner has to say whether their flight paths cross. If they do, one of them must fly higher.

**Asked.** Do the paths cross? Is there a danger?

**The wrong turn.** "Set the two equal. First place: 6t = 60 − 2t, so t = 7.5. Second place: 2t = −20 + 6t, so t = 5. That is a contradiction. So there is no common point, the paths do not cross, and both drones can keep their heights."

**What went wrong.** The planner has asked whether both drones are at the same place *at the same time*. That is a good question, and the answer is no. But the question was about the *paths*. A path is the whole line, with everything that is ever flown through. The first drone may come through a point at one time, and the second at another. So each line needs its own letter.

**How to notice.** The same letter in two lines is a sentence: "both clocks show the same time." Ask whether you want to say it. And count: with one letter there are three equations for one unknown, and that nearly never works out. With two letters there are three equations for two unknowns.

**The right way.** Use s for the first and t for the second:

$$\begin{aligned} 6s &= 60 - 2t \\ 2s &= -20 + 6t \\ 40 &= 34 + t \end{aligned}$$

The third gives t = 6, then the second gives s = 8, and the first says 48 = 48 ✓. *The paths do cross*, at (48, 16, 40). The second drone comes through after 6 seconds, the first after 8.

{% include figure.html name="cp-drones" caption="The two paths from above, with the places after each second. They cross. The one drone is there after 6 seconds, the other after 8. Two seconds are all the safety there is." %}

*Is it dangerous?* If both keep to the plan, they are never closer than about 9 metres. (Take the difference (60 − 8t, −20 + 4t, −6 + t). It is shortest when it stands at right angles to its own direction (−8, 4, 1), at t = 7. You know that from lesson 12.2.) But now let the second drone wait for two seconds, because somebody has closed a garden gate too late. Then both are at the same place at the same moment. *A plan that depends on punctuality is not safe.* So one of them must fly higher.

## What people get wrong

**The same letter for two lines.** That was Example 3. *How to notice:* two lines, two letters. If you find "no common point", look whether you had two unknowns.

**Reading n · x − c as a distance.** It is the distance times the length of $$\mathbf n$$. *How to notice:* multiply the equation by 10. The plane is the same, and your "distance" is ten times as large. So it cannot be one. Divide by $$\lvert\mathbf n\rvert$$.

**The sign of the middle component.** It is $$u_3v_1 - u_1v_3$$, and not the other way round. *How to notice:* the test with both dot products. It costs five seconds, and it finds nearly every slip. (It does not find a wrong factor, and it does not find that you have swapped the two vectors.)

**Forgetting the half.** The cross product gives the parallelogram. A triangle is half of it, and a pyramid with a triangular floor is a sixth of the box. *How to notice:* test with (1, 0, 0) and (0, 1, 0). The triangle between them has the area ½.

**Three points that do not make a plane.** If they lie on one line, the cross product is 0, and there is no normal. If they lie *nearly* on one line, it is worse: you get a normal, and it is mostly noise. *How to notice:* compare the length of the cross product with the product of the two lengths. The quotient is sin θ. If it is tiny, take a third point that lies farther away from the line through the first two.

**A line that hits the plane, but not the wall.** The equation of a plane knows no edges. *How to notice:* after you have found t, ask two more questions. Is t positive? Is the point inside?

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Let $$\mathbf u = (1, 2, 3)$$ and $$\mathbf v = (2, -1, 1)$$.

- (a) Work out $$\mathbf u\times\mathbf v$$, and test it.
- (b) Find the area of the triangle with the sides $$\mathbf u$$ and $$\mathbf v$$, and the angle between them.
- (c) Without a new calculation: $$\mathbf v\times\mathbf u$$, $$\mathbf u\times\mathbf u$$, $$\mathbf u\times 5\mathbf v$$ and $$\mathbf u\times(\mathbf v + 3\mathbf u)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First place: 2 · 1 − 3 · (−1) = 5. Second: 3 · 2 − 1 · 1 = 5. Third: 1 · (−1) − 2 · 2 = −5. So (5, 5, −5). Test: 5 + 10 − 15 = 0 ✓ and 10 − 5 − 5 = 0 ✓.

(b) The length is $$\sqrt{75} = 8.66$$, so the triangle has the area 4.33. The lengths of the two vectors are $$\sqrt{14}$$ and $$\sqrt 6$$, and their product is 9.165. So sin θ = 8.66/9.165 = 0.945. That fits 70.9° and also 109.1°. The dot product decides: 2 − 2 + 3 = 3 is positive, so it is 70.9°.

(c) (−5, −5, 5), then $$\mathbf 0$$, then (25, 25, −25), and in the last case again (5, 5, −5), because $$\mathbf u\times 3\mathbf u = \mathbf 0$$. If you push one side of a parallelogram along the other, the area does not change.

**Check.** Area² + dot product² = 75 + 9 = 84 = 14 · 6 ✓.

**Answer:** (a) (5, 5, −5). (b) 4.33 and 70.9°. (c) (−5, −5, 5), 0, (25, 25, −25), (5, 5, −5).

</details>

**2.** A plane goes through (1, 0, 2), (3, 1, 2) and (1, 2, 3).

- (a) Find its equation.
- (b) Are (5, 2, 2) and (0, 0, 2) in it?
- (c) Where does it cut the z-axis?
- (d) How far is it from the origin?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two edges from the first point: (2, 1, 0) and (0, 2, 1). Their cross product is (1 − 0, 0 − 2, 4 − 0) = (1, −2, 4). The right side is 1 − 0 + 8 = 9. So x − 2y + 4z = 9.

(b) 5 − 4 + 8 = 9, yes. 0 − 0 + 8 = 8, no.

(c) x = y = 0 gives 4z = 9, so at z = 2.25.

(d) $$\frac{\lvert 0 - 9\rvert}{\sqrt{1 + 4 + 16}} = \frac{9}{\sqrt{21}} = 1.96$$.

**Check.** The other two points: 3 − 2 + 8 = 9 ✓ and 1 − 4 + 12 = 9 ✓. The distance must be smaller than the distance to any single point of the plane, for example 2.25 on the axis ✓.

**Answer:** (a) x − 2y + 4z = 9. (b) The first is, the second is not. (c) (0, 0, 2.25). (d) 1.96.

</details>

**3.** A line goes through (1, −2, 4) and (4, 0, 2).

- (a) Write it with a running number t, so that t = 0 and t = 1 give the two points.
- (b) Which point lies a third of the way from the first to the second?
- (c) Are (10, 4, −2) and (−2, −4, 5) on the line?
- (d) Where does it hit the floor z = 0?
- (e) A friend writes (7 − 6t, 2 − 4t, 4t). Is that the same line?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (1 + 3t, −2 + 2t, 4 − 2t).

(b) t = ⅓: (2, −1.33, 3.33).

(c) 1 + 3t = 10 gives t = 3, and then (10, 4, −2) ✓, yes. 1 + 3t = −2 gives t = −1, and then the point is (−2, −4, 6). So the second one is not on the line, it lies 1 below it.

(d) 4 − 2t = 0, so t = 2, at (7, 2, 0).

(e) The direction (−6, −4, 4) is −2 times (3, 2, −2) ✓. The start (7, 2, 0) lies on the line, by (d) ✓. So yes, it is the same line, walked backwards and twice as fast.

**Check.** The points for t = 0, 1, 2, 3 must have equal steps: (1, −2, 4), (4, 0, 2), (7, 2, 0), (10, 4, −2) ✓.

**Answer:** (a) (1 + 3t, −2 + 2t, 4 − 2t). (b) (2, −1.33, 3.33). (c) Yes, no. (d) (7, 2, 0). (e) Yes.

</details>

**4.** Read these planes without drawing them.

- (a) 2x − y + 2z = 9. How far is it from the origin, and which of its points is nearest to the origin?
- (b) How far is it from the plane 2x − y + 2z = 15? And from 4x − 2y + 4z = 9?
- (c) At which angle does it cut the plane x + 2y + 2z = 0?
- (d) What does x + y = 3 look like *in space*?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The normal (2, −1, 2) has the length 3, so the distance is 9/3 = 3. Go 3 along the unit normal, or once along (2, −1, 2) itself: the foot is (2, −1, 2). Test: 4 + 1 + 4 = 9 ✓.

(b) The same normal, so the planes are parallel. (15 − 9)/3 = 2. For the last one divide the equation by 2 first: 2x − y + 2z = 4.5. Then (9 − 4.5)/3 = 1.5. If you subtract 9 − 9 = 0, you have compared equations with different normals.

(c) The angle between two planes is the angle between their normals. (If that comes out above 90°, turn one normal round, so take 180° minus it.) (2, −1, 2) · (1, 2, 2) = 2 − 2 + 4 = 4, and both have the length 3. So cos θ = 4/9 and θ = 63.6°.

(d) z does not appear, so z may be anything. It is an upright wall above the line x + y = 3 of the ground. A missing letter is not a zero. It is a freedom.

**Check.** In (b) take the points (2, −1, 2) on the first plane and two thirds of this way further, (2, −1, 2) · 15/9, on the second. Their distance is 3 · 6/9 = 2 ✓.

**Answer:** (a) 3, at (2, −1, 2). (b) 2 and 1.5. (c) 63.6°. (d) An upright wall.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) If $$\mathbf u\times\mathbf v = \mathbf 0$$, then one of the two is a multiple of the other.
- (b) $$(\mathbf u\times\mathbf v)\times\mathbf w = \mathbf u\times(\mathbf v\times\mathbf w)$$.
- (c) Through any three points there is exactly one plane.
- (d) Two planes that are not parallel cut each other in a line.
- (e) Two lines in space that are not parallel cut each other in a point.
- (f) If $$\mathbf u\times\mathbf v = \mathbf u\times\mathbf w$$ and $$\mathbf u \ne \mathbf 0$$, then $$\mathbf v = \mathbf w$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. The area between them is 0, so they lie on one line, or one of them is $$\mathbf 0$$ (and that is 0 times the other).

(b) False. Take $$\mathbf e_1 = (1, 0, 0)$$, $$\mathbf e_2 = (0, 1, 0)$$ and $$\mathbf e_3 = (0, 0, 1)$$. $$(\mathbf e_1\times\mathbf e_1)\times\mathbf e_2 = \mathbf 0$$, but $$\mathbf e_1\times(\mathbf e_1\times\mathbf e_2) = \mathbf e_1\times\mathbf e_3 = -\mathbf e_2$$.

(c) False. If the three points lie on one line, there are endlessly many planes, like the pages of a book around its spine.

(d) True. First, they have a common point. $$\mathbf n_1\times\mathbf n_2$$ is not $$\mathbf 0$$, so one of its components is not 0, say the third. Put z = 0. Then two equations for x and y are left, and their number D is just this component, so there is a solution. Second, from this point you can walk along $$\mathbf n_1\times\mathbf n_2$$ and stay in both planes, because it is orthogonal to both normals.

(e) False. They can be skew, like a bridge and the road below it.

(f) False. It says that $$\mathbf u\times(\mathbf v - \mathbf w) = \mathbf 0$$. So $$\mathbf v$$ and $$\mathbf w$$ may differ by any multiple of $$\mathbf u$$. Example: $$\mathbf u = \mathbf e_1$$, $$\mathbf v = \mathbf e_2$$, $$\mathbf w = \mathbf e_2 + 7\mathbf e_1$$.

**Check.** The two products forget different things. The dot product with $$\mathbf u$$ forgets what is orthogonal to $$\mathbf u$$. The cross product with $$\mathbf u$$ forgets what is parallel to it.

**Answer:** (a) and (d) are true.

</details>

### In the wild

**6.** *A tight bolt.* If you push at a wrench with the force $$\mathbf F$$, at the place $$\mathbf r$$ counted from the bolt, then the *torque* is $$\mathbf r\times\mathbf F$$. Its direction is the axis around which you turn, and its length is the turning effect, in newton metres. The bolt stands at 0 and points along the z-axis. You hold the wrench at $$\mathbf r = (0.25, 0, 0.04)$$, in metres, because its handle is bent up a little. You push with 80 newtons in the direction (0, −1, 0).

- (a) Find the torque. Which component turns the bolt, and what do the others do?
- (b) Now you stand badly and push with the same 80 newtons in the direction (−½, −√3/2, 0). What is left for the bolt?
- (c) The bolt needs 45 newton metres. How long must the wrench be, if you push well?
- (d) Why is a cross product the right tool here, and not a dot product?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (0.25, 0, 0.04) × (0, −80, 0) = (0 + 3.2, 0 − 0, −20 − 0) = (3.2, 0, −20). The z-component of −20 turns the bolt, clockwise seen from above. The 3.2 around the x-axis tilts the wrench on the bolt. It does nothing useful, and it is one reason why wrenches slip.

(b) $$\mathbf F = (-40, -69.3, 0)$$. The z-component is 0.25 · (−69.3) − 0 = −17.3. The part of the force that points along the handle only pushes at the bolt. It does not turn it.

(c) 45/80 = 0.56 metres. The screw does not need more force from you, it needs a longer arm.

(d) What counts is the part of the force *at right angles* to the arm, and the area between arm and force measures just that. A dot product would measure the part along the arm, and that part does nothing.

**Check.** The angle between handle and force in (b) is 120°, and 20 · sin 120° = 17.3 ✓.

**Answer:** (a) (3.2, 0, −20); the third turns, the first tilts. (b) 17.3 newton metres. (c) 0.56 m. (d) Only the part across the arm turns.

</details>

**7.** *How much plastic?* A file for a 3D printer is nothing but a list of triangles, each with its corners against the clock when you look from outside. The program finds the volume with one formula: for each triangle with the corners $$\mathbf a, \mathbf b, \mathbf c$$ take $$\tfrac16\,\mathbf a\cdot(\mathbf b\times\mathbf c)$$, and add up. The part here is a small pyramid with the corners $$P = (1, 1, 1)$$, $$Q = (4, 1, 1)$$, $$R = (1, 3, 1)$$ and $$S = (1, 1, 5)$$, in centimetres. The list is: PRQ, PQS, PSR, QRS.

- (a) Find the volume from the picture, without the formula: base times height by three.
- (b) Work out the four triple products and their sum.
- (c) What does one of the terms mean, as a picture? Why are some negative?
- (d) Somebody has written QSR instead of QRS. What does the program say now? How can it find the mistake without knowing the part?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The base PQR has the area ½ · 3 · 2 = 3 and the height is 4. So 3 · 4/3 = 4 cubic centimetres.

(b) PRQ: $$\mathbf R\times\mathbf Q$$ = (3 − 1, 4 − 1, 1 − 12) = (2, 3, −11), dot P = −6. PQS: $$\mathbf Q\times\mathbf S$$ = (5 − 1, 1 − 20, 4 − 1) = (4, −19, 3), dot P = −12. PSR: $$\mathbf S\times\mathbf R$$ = (1 − 15, 5 − 1, 3 − 1) = (−14, 4, 2), dot P = −8. QRS: $$\mathbf R\times\mathbf S$$ = (15 − 1, 1 − 5, 1 − 3) = (14, −4, −2), dot Q = 56 − 4 − 2 = 50. The sum is 50 − 26 = 24, and 24/6 = 4 ✓.

(c) Each term is the volume of a pyramid from the *origin* to this triangle, with a sign. If you see the face from its back when you stand at the origin, the term is positive. If you see its front, it is negative. The far face gives too much, and the near faces take away what lies between the origin and the part.

(d) The last term becomes −50, the sum is −76, and the "volume" is −12.7. *Test for the program:* every edge belongs to two triangles, and if both are turned the right way, the edge is run through once in each direction. In PRQ, PQS, PSR and QSR the edge from Q to S appears in PQS and again in QSR, in the same direction. That is an alarm. The same happens with the two other edges of the wrong triangle.

**Check.** Move the whole part: the four terms change, and the sum does not. With P at the origin only QRS is left, and it gives (3, 0, 0) · ((0, 2, 0) × (0, 0, 4)) = 24 ✓.

**Answer:** (a) 4 cm³. (b) −6, −12, −8, 50, together 24. (c) Pyramids from the origin, with a sign. (d) −12.7; an edge that is used twice in the same direction.

</details>

**8.** *Layers in a grain of salt.* In a crystal of rock salt the atoms sit in cubes with the edge a = 0.564 nanometres. X-rays are thrown back by layers of atoms, and from the angles you find the distance between neighbouring layers. A set of layers is named by three whole numbers (h, k, l): the first layer beside the corner 0 cuts the three axes at a/h, a/k and a/l. (If a number is 0, the layer never cuts this axis.) The next one through 0 is parallel to it.

- (a) Write down the plane for (1, 1, 1) and find its distance from 0.
- (b) The same for (2, 3, 0).
- (c) Find the formula for any (h, k, l).
- (d) A measurement gives 0.282 nm. Which layers could it be, with small numbers?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) It cuts all axes at a: x + y + z = a. The distance is $$\frac{a}{\sqrt 3} = 0.326$$ nm.

(b) It cuts at a/2 and a/3, and it runs parallel to the z-axis: 2x + 3y = a. Test: x = a/2, y = 0 ✓. The distance is $$\frac{a}{\sqrt{13}} = 0.156$$ nm.

(c) hx + ky + lz = a has the normal (h, k, l) and cuts the axes at the right places. So the distance is $$d = \frac{a}{\sqrt{h^2 + k^2 + l^2}}$$.

(d) $$h^2 + k^2 + l^2 = \left(\frac{0.564}{0.282}\right)^2 = 4$$. With whole numbers this is only (2, 0, 0) and the same with the other axes. The layers are parallel to the faces of the cube, at half its height. And there are indeed atoms half way up.

**Check.** Larger numbers must give layers that are closer together, because they cut the axes nearer to 0 ✓: 0.326, 0.282, 0.156.

**Answer:** (a) x + y + z = a, 0.326 nm. (b) 2x + 3y = a, 0.156 nm. (c) a divided by the length of (h, k, l). (d) (2, 0, 0), (0, 2, 0) or (0, 0, 2).

</details>

**9.** *The valley between two roofs.* A house has a wing at right angles to it. In the corner two roofs meet: z = 0.75y and z = x, in metres, counted from the lowest point of the corner. Where they meet, there is a valley, and all the water of both roofs runs through it.

- (a) Find a normal vector for each roof and the slope of each, in degrees.
- (b) In which direction does the valley run?
- (c) The valley ends 2.4 metres above its lowest point. How long must the metal sheet for it be?
- (d) How steep is the valley? Compare it with the two roofs, and say what that means for the roofer.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) −0.75y + z = 0, or with whole numbers (0, −3, 4). And −x + z = 0, so (−1, 0, 1). The slopes have the tangents 0.75 and 1: 36.9° and 45°.

(b) It lies in both roofs, so it is orthogonal to both normals: (0, −3, 4) × (−1, 0, 1) = (−3, −4, −3). Turn it round: (3, 4, 3). Test: 0.75 · 4 = 3 ✓ and x = 3 ✓.

(c) The height 3 must become 2.4, so take 0.8 times the vector: (2.4, 3.2, 2.4). Its length is $$0.8\sqrt{34} = 4.66$$ metres.

(d) For 5 metres along the ground, from (3, 4), it rises by 3. The tangent is 0.6, so it is 31.0°. *That is flatter than both roofs.* It has to be: the slope of a roof is its steepest direction, and the valley is just some direction in it. So the place that carries the most water is also the flattest one. Valleys are where roofs leak.

**Check.** The length by Pythagoras: $$\sqrt{2.4^2 + 3.2^2 + 2.4^2} = \sqrt{21.76} = 4.66$$ ✓.

**Answer:** (a) (0, −3, 4) with 36.9° and (−1, 0, 1) with 45°. (b) (3, 4, 3). (c) 4.66 m. (d) 31.0°, flatter than both.

</details>

**10.** *Find the mistake.* In a factory a robot arm works beside a wall of glass. The wall stands on the plane 4x + 3y = 12, in metres. The arm must stop if its hand comes closer than half a metre. The program reads:

> distance = 4·x + 3·y − 12. If the distance is between −0.5 and 0.5, then stop.

The hand is at (1.4, 1.6, 1.1).

- (a) What does the program calculate, and what does it do?
- (b) What is the true distance?
- (c) The programmer tests with a hand that touches the glass, at (3, 0, 1), and with one that is far away. Both tests pass. Why did they not find the mistake?
- (d) A second programmer says: "Then we write the wall as 40x + 30y = 120, that is more exact." What happens?
- (e) Correct the program. What else would you ask about the wall?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 5.6 + 4.8 − 12 = −1.6. The program takes this for 1.6 metres and lets the arm move on.

(b) The normal (4, 3, 0) has the length 5. So the distance is 1.6/5 = 0.32 metres. The arm should have stopped.

(c) On the glass the result is 0, with and without the factor. Far away it is large, with and without the factor. The mistake shows only in between. A test must use a case in which the wrong and the right formula give *different* decisions.

(d) The number becomes −16, and the program feels even safer. The plane is the same. So a number that changes with the way you write the equation cannot be a distance.

(e) Divide by $$\sqrt{4^2 + 3^2} = 5$$: distance = (4x + 3y − 12)/5. And ask where the wall *ends*. The plane is endless, and the glass is not. Also, the hand is not a point. The elbow or the tool may be nearer.

**Check.** From (1.4, 1.6) go 0.32 metres along the unit normal (0.8, 0.6): (1.656, 1.792). And 4 · 1.656 + 3 · 1.792 = 12.0 ✓.

**Answer:** (a) −1.6, and it goes on. (b) 0.32 m. (c) Both tests are blind to a factor. (d) It gets worse. (e) Divide by 5, and ask where the wall ends.

</details>

### Stretch

**11.** *An old law in three lines.* In a triangle the sides, taken as arrows once around, add up to 0: $$\mathbf a + \mathbf b + \mathbf c = \mathbf 0$$.

- (a) Take the cross product of this equation with $$\mathbf a$$, and then with $$\mathbf b$$. Show that $$\mathbf a\times\mathbf b = \mathbf b\times\mathbf c = \mathbf c\times\mathbf a$$.
- (b) What do the lengths of these three say? Which law of lesson 6.10 is it?
- (c) In that lesson the proof needed a drawing with a height. Where is the height now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\mathbf a\times(\mathbf a + \mathbf b + \mathbf c) = \mathbf 0$$. The first term is $$\mathbf a\times\mathbf a = \mathbf 0$$. So $$\mathbf a\times\mathbf b + \mathbf a\times\mathbf c = \mathbf 0$$, and that means $$\mathbf a\times\mathbf b = -\,\mathbf a\times\mathbf c = \mathbf c\times\mathbf a$$. With $$\mathbf b$$ in front: $$\mathbf b\times\mathbf a + \mathbf b\times\mathbf c = \mathbf 0$$, so $$\mathbf b\times\mathbf c = \mathbf a\times\mathbf b$$.

(b) All three are twice the area of the same triangle. Let α, β, γ be the angles opposite to a, b, c. Between the *arrows* a and b lies the outer angle 180° − γ, and it has the same sine as γ. So

$$ab\sin\gamma = bc\sin\alpha = ca\sin\beta$$

Divide by abc: $$\frac{\sin\gamma}{c} = \frac{\sin\alpha}{a} = \frac{\sin\beta}{b}$$. That is the law of sines.

(c) In the formula "base times height". Three different bases give three different heights, and always the same area.

**Check.** The right triangle 3, 4, 5: the area is 6. ab sin γ = 3 · 4 · 1 = 12 ✓, bc sin α = 4 · 5 · 3/5 = 12 ✓.

**Answer:** (b) The law of sines. (c) Hidden in the area.

</details>

**12.** *The largest shadow of a cube.* A cube with the edge 1 is lit by parallel light with the direction $$\mathbf d$$, a unit vector. The shadow falls on a wall at right angles to the light.

- (a) What is the shadow of *one* face with the normal $$\mathbf e_1 = (1, 0, 0)$$?
- (b) How many faces does the light touch at the same time? Show that the whole shadow has the area $$\lvert d_1\rvert + \lvert d_2\rvert + \lvert d_3\rvert$$.
- (c) What are the smallest and the largest shadow? For which directions?
- (d) Which form has the largest one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The area shrinks by the cosine of the angle between the normal and the light: $$\lvert\mathbf e_1\cdot\mathbf d\rvert = \lvert d_1\rvert$$.

(b) Of two opposite faces the light touches at most one, the one that looks towards it. So it is one face of each pair, three faces in general. (If the light runs parallel to a pair, then neither of them has a shadow, and the term is 0.) The three shadows do not overlap, because a ray of light enters the cube only once. So their areas add up.

(c) Because $$\mathbf d$$ is a unit vector, $$d_1^2 + d_2^2 + d_3^2 = 1$$. The sum of the sizes is at least 1: square it, and besides the 1 only terms appear that are not negative. It is 1 if the light falls straight on a face. By Cauchy-Schwarz with (1, 1, 1) it is at most $$\sqrt 3\cdot 1 = 1.73$$, and it is equal if all three are the same size. So the light runs along a long diagonal of the cube.

(d) From this direction all three faces look the same, and the outline has six equal sides: a regular hexagon.

**Check.** A regular hexagon with the area $$\sqrt 3$$: its side s has $$\tfrac{3\sqrt3}2s^2 = \sqrt 3$$, so $$s = \sqrt{2/3} = 0.816$$. An edge of the cube makes with the diagonal an angle whose cosine is $$1/\sqrt 3$$, so its shadow has the length $$\sqrt{1 - \tfrac13} = 0.816$$ ✓.

**Answer:** (a) the size of $$d_1$$. (b) One of each pair, three together. (c) 1 for light straight onto a face, 1.73 along a diagonal. (d) A regular hexagon.

</details>

**13.** *Planes where nobody can draw them.* In n dimensions the points with $$\mathbf w\cdot\mathbf x = c$$ form a *hyperplane*. Everything about the normal and the distance stays as it is. A mail program counts five words in each message, "winner", "meeting", "invoice", "urgent" and "free", and works with $$\mathbf w = (3, -2, -1, 1, 1)$$. If $$\mathbf w\cdot\mathbf x > 2$$, the message goes to the junk folder.

- (a) A message has the counts (1, 1, 0, 2, 0). Where does it go? How far is it from the boundary?
- (b) The sender wants to get through. Which single word should be added, and how often?
- (c) In four dimensions, find *all* vectors that are orthogonal to (1, 0, 1, 0) and to (0, 1, 1, 1). How many directions are there?
- (d) Why is there a cross product of two vectors in three dimensions, and none in four?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 3 − 2 + 0 + 2 + 0 = 3 > 2: junk. The length of $$\mathbf w$$ is $$\sqrt{9 + 4 + 1 + 1 + 1} = 4$$. So the distance is (3 − 2)/4 = 0.25. It was a close decision.

(b) The word with the most negative weight: "meeting". One more brings the sum down to 1, and the message passes. "Invoice" once makes it exactly 2, and since the rule says *more than* 2, that is enough as well. That is why such filters are easy to fool if the weights are known.

(c) $$x_1 = -x_3$$ and $$x_2 = -x_3 - x_4$$, with $$x_3$$ and $$x_4$$ free. So

$$\mathbf x = x_3\begin{pmatrix} -1 \\ -1 \\ 1 \\ 0 \end{pmatrix} + x_4\begin{pmatrix} 0 \\ -1 \\ 0 \\ 1 \end{pmatrix}$$

That is a whole plane of vectors, with endlessly many directions.

(d) Two conditions leave n − 2 dimensions of freedom, if they are independent. For n = 3 this is one line, so the direction is fixed up to length and sign, and the area can choose the length. For n = 4 a plane is left, and nothing in $$\mathbf u$$ and $$\mathbf v$$ says which direction in it you should take. (With *three* vectors in four dimensions it works again.)

**Check.** (−1, −1, 1, 0) · (1, 0, 1, 0) = 0 ✓ and · (0, 1, 1, 1) = 0 ✓. (0, −1, 0, 1): 0 ✓ and 0 ✓.

**Answer:** (a) Junk, at the distance 0.25. (b) "Meeting" or "invoice", once. (c) A plane, spanned by the two vectors. (d) Only in three dimensions a single line is left.

</details>

## In a paper

Sven Woop, Carsten Benthin and Ingo Wald, "Watertight Ray/Triangle Intersection", Journal of Computer Graphics Techniques 2 (2013).

Films and many games calculate their pictures by following rays of light. Everything in the scene is made of triangles, and for each ray the question is the one of Step 7: does it hit this triangle, and where? It is asked billions of times. So people have made it as fast as possible. And then small dots appeared in the pictures:

> Unless carefully handled, ray tracing such triangles can leave microscopic "cracks" between objects from missed intersections.

A ray aims exactly at the seam between two triangles. The left one says: not mine. The right one says: not mine. So the ray flies into the body, although the body is closed. The model has no hole. The hole comes from rounding.

**The method.** First move everything so that the ray starts at 0. Then slide and stretch the space so that the ray runs along the third axis. Now you look exactly along the ray. The ray is the point (0, 0), and each triangle is a flat triangle around it, or beside it. For the corners A′, B′, C′ the paper calculates three numbers:

$$\begin{aligned} U &= C'_xB'_y - C'_yB'_x \\ V &= A'_xC'_y - A'_yC'_x \\ W &= B'_xA'_y - B'_yA'_x \end{aligned}$$

You know this formula. Each of them is the third component of a cross product, so it is twice the area of a triangle with one corner at the ray and one edge of the big triangle as its base. Its *sign* says on which side of this edge the ray passes.

{% include figure.html name="cp-seam" caption="Looking along the ray, which is the small point. Left: the ray is inside, so it lies on the same side of all three edges. Right: two triangles share an edge. Both ask the same question about it, with the same two products." %}

The ray hits if no two of the three have opposite signs. And there is a present. The sum U + V + W is twice the area of the whole triangle, and $$\frac{U}{U + V + W}$$, $$\frac{V}{U + V + W}$$, $$\frac{W}{U + V + W}$$ are the shares of the three corners in the point that is hit. They are the amounts of a mixture as in lesson 12.1, not negative and together 1.

**Work it.** A ray starts at P = (1, 1, 0) in the direction D = (2, −1, 4). The triangle has the corners A = (5, 1, 4), B = (2, 1, 8) and C = (2, −3, 4). (a) Subtract P from each corner. Then slide: take away $$\tfrac{D_x}{D_z}z$$ from x and $$\tfrac{D_y}{D_z}z$$ from y, and divide z by $$D_z$$. (b) Find U, V and W. Does the ray hit? (c) Find t from the z-values, as a mixture with the three shares, and find the point. (d) A second triangle has the edge from B to A in common with this one, and lists it in this order. What does it calculate for this edge? Why can a ray not be outside of both? (e) Now let the computer round each *product*, so that instead of $$B'_xA'_y$$ it has the nearest number that it can store. Can a ray slip through now? (f) Many programs save the third edge. They calculate only two shares, u and v, and test u + v ≤ 1. A ray goes exactly through the seam. For the left triangle the true shares are 0.420 and 0.580, for the right one 0.337 and 0.663. After several rounded steps the computer has 0.422 and 0.581 on the left, and 0.339 and 0.664 on the right. What happens? Why does the argument of (e) not help here?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Minus P: (4, 0, 4), (1, 0, 8), (1, −4, 4). Slide by 0.5z and by −0.25z: A′ = (4 − 2, 0 + 1, 1) = (2, 1, 1), B′ = (1 − 4, 0 + 2, 2) = (−3, 2, 2), C′ = (1 − 2, −4 + 1, 1) = (−1, −3, 1). The direction itself becomes (2 − 2, −1 + 1, 1) = (0, 0, 1) ✓.

(b) U = (−1) · 2 − (−3) · (−3) = −11, V = 2 · (−3) − 1 · (−1) = −5, W = (−3) · 1 − 2 · 2 = −7. All have the same sign, so it hits. (Minus means: you see the triangle from its back.)

(c) The sum is −23, and the shares are 11/23, 5/23 and 7/23. t = (11 · 1 + 5 · 2 + 7 · 1)/23 = 28/23 = 1.217. The point is P + tD = (3.43, −0.22, 4.87). The same mixture of the original corners: x = (55 + 10 + 14)/23 = 3.43 ✓.

(d) It takes the two corners in the other order: $$A'_xB'_y - A'_yB'_x = 2\cdot 2 - 1\cdot(-3) = +7$$. The same two products, the other way round, so exactly the opposite number. For the edge the ray is on the inner side of the one or of the other. If it is 0, it counts as inside for both.

(e) No. Both triangles round the *same* two products, and get the same two numbers p and q. The one calculates p − q, the other q − p. And rounding never reverses an order: if p was larger than q before, it is at least as large afterwards. At worst both are now equal. Then both say "inside", and that is harmless.

(f) Left: 0.422 + 0.581 = 1.003 > 1, a miss. Right: 0.339 + 0.664 = 1.003 > 1, a miss. The ray falls through. The errors are tiny, but nothing ties the one side to the other. The left triangle works out its shares with its own third corner, and the right one with another. There is no common number in the two calculations, so their errors can point the same way.

</details>

**How much better is it?** Table 2 counts the rays that get lost inside a closed ball, out of 100 million:

| method | 40,000 triangles | 4 million triangles |
| --- | --- | --- |
| Möller and Trumbore 1997, with u + v ≤ 1 | 41 | 327 |
| this paper | 0 | 0 |

327 of 100 million is about three in a million. That sounds like nothing. But a picture with 8 million points and hundreds of rays for each point has thousands of such holes.

**A sentence that you can correct.** At the end of Section 3.1 the authors speak of triangles that have shrunk to a point or to a piece of a line, and write: "For these triangles, all three edge equations always evaluate to exactly 0 for each ray." For a point that is true. For a piece of a line it is not. Take A′ = (1, 1), B′ = (2, 1) and C′ = (3, 1): U = 3 · 1 − 1 · 2 = 1, V = 1 · 1 − 1 · 3 = −2, W = 2 · 1 − 1 · 1 = 1. What is always 0 is the *sum*, because this triangle has no area. With exact numbers the conclusion survives. If the three are not all 0 and add up to 0, then they have different signs, and the triangle is missed anyway. If they are all 0, the test of the sum catches it. (With rounded numbers this is not certain. If the ray passes exactly through the piece of a line, the three are tiny, and rounding can give all of them the same sign.)

**Four things for a reader.** *First,* draw what is left after a clever change of coordinates. Here three formulas in space become three areas in the plane. *Second,* ask what two neighbours have in common. The whole trick is that both use the *same* two products for the common edge. *Third,* exact arithmetic is often not needed. It is enough that the errors on both sides are the same. *Fourth,* test sentences with "always" on the smallest case that you can calculate. It takes one line, and usually it teaches you why the conclusion holds.

## In code

Optional. Nothing later depends on it.

The program lets you see the holes. Two triangles share an edge. 20,000 rays start at random places and aim at random points of this edge. Every calculation is rounded to four digits, so that you need not wait for one case in a million. One method finds the shares u and v and tests u + v ≤ 1. The other one works like the paper. Each ray should be caught by at least one of the two triangles.

```python
"""Do rays slip through between two neighbouring triangles?"""
import random


def r(x):
    """Keep only four digits, as a small computer would."""
    return float(f"{x:.3e}")


def minus(p, q):
    return tuple(r(a - b) for a, b in zip(p, q))


def dot(p, q):
    s = 0.0
    for a, b in zip(p, q):
        s = r(s + r(a * b))
    return s


def cross(p, q):
    return (r(r(p[1] * q[2]) - r(p[2] * q[1])),
            r(r(p[2] * q[0]) - r(p[0] * q[2])),
            r(r(p[0] * q[1]) - r(p[1] * q[0])))


def hit_by_shares(o, d, a, b, c):
    """Solve for the place in the triangle, u and v, then test them."""
    e, f, s = minus(b, a), minus(c, a), minus(o, a)
    p, q = cross(d, f), cross(s, e)
    det = dot(e, p)
    if det == 0:
        return False
    u, v = r(dot(s, p) / det), r(dot(d, q) / det)
    return u >= 0 and v >= 0 and r(u + v) <= 1


def hit_by_edges(o, d, a, b, c):
    """The paper's way: look along the ray, then ask each edge by itself."""
    sx, sy = r(d[0] / d[2]), r(d[1] / d[2])
    flat = []
    for p in (a, b, c):
        x, y, z = minus(p, o)
        flat.append((r(x - r(sx * z)), r(y - r(sy * z))))
    side = []
    for k in range(3):
        (x, y), (s, t) = flat[k], flat[(k + 1) % 3]
        side.append(r(r(x * t) - r(y * s)))
    return (min(side) >= 0 or max(side) <= 0) and sum(side) != 0


if __name__ == "__main__":
    rng = random.Random(1)
    a, b = (2.0, 1.0, 8.0), (-1.0, 3.0, 9.0)     # the common edge
    left, right = (-2.0, -1.0, 7.0), (4.0, 5.0, 10.0)
    rays, lost = 20000, {hit_by_shares: 0, hit_by_edges: 0}
    for _ in range(rays):
        o = tuple(r(rng.uniform(-1, 1)) for _ in range(3))
        k = rng.random()
        aim = [p + k * (q - p) for p, q in zip(a, b)]
        d = tuple(r(p - q) for p, q in zip(aim, o))
        for hit in lost:
            if not hit(o, d, a, b, left) and not hit(o, d, b, a, right):
                lost[hit] += 1
    for hit, n in lost.items():
        print(f"{hit.__name__:14s} {n:5d} of {rays} rays fall through the edge")
```

```text
hit_by_shares    906 of 20000 rays fall through the edge
hit_by_edges       0 of 20000 rays fall through the edge
```

More than 4 of 100 rays are lost with the first method, and none with the second. Both round equally badly. The second one is not more *exact*. It is only *consistent*.

**Your turn.** Write a function that finds the volume of a body from its list of triangles, as in Problem 7. Test it with a box of 2 by 3 by 4 that does not stand at the origin. Then turn round one of its 12 triangles, and let a second function find the culprit by looking at the directions of the edges.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from collections import Counter


def volume(faces):
    """The volume inside a closed list of triangles, each seen from outside."""
    total = 0.0
    for (a1, a2, a3), (b1, b2, b3), (c1, c2, c3) in faces:
        total += (a1 * (b2 * c3 - b3 * c2) + a2 * (b3 * c1 - b1 * c3)
                  + a3 * (b1 * c2 - b2 * c1))
    return total / 6


def suspects(faces):
    """Faces whose three edges all run the same way in a neighbour, too."""
    ways = Counter((f[k], f[(k + 1) % 3]) for f in faces for k in range(3))
    return [i for i, f in enumerate(faces)
            if all(ways[f[k], f[(k + 1) % 3]] > 1 for k in range(3))]


def box(x, y, z, a, b, c):
    """The 12 triangles of a box with one corner at (x, y, z)."""
    p = [(x + a * i, y + b * j, z + c * k)
         for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    sides = ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1),
             (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))
    return [(p[s[0]], p[s[k]], p[s[k + 1]]) for s in sides for k in (1, 2)]


part = box(5, 7, 1, 2, 3, 4)
print("volume", volume(part), "suspects", suspects(part))
part[4] = part[4][::-1]
print("volume", round(volume(part), 2), "suspects", suspects(part))
```

```text
volume 24.0 suspects []
volume 42.67 suspects [4]
```

The wrong volume alone would not have told you anything. 42.67 is a perfectly possible number. The edges tell you at once.

</details>
