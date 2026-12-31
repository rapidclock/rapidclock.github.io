---
title: "Any Triangle"
description: "Two fire towers see the same smoke, and nobody has been to the fire. The triangle they form has no right angle, so the ratios of lesson 6.2 do not fit it directly. Two formulas do: the law of sines and the law of cosines. You learn where both come from, which one opens which problem, why two sides and an angle can fit two different triangles or none, how to find an area from two sides and an angle, and why a thin triangle turns half a degree of error into kilometres."
level: Intermediate
time: 130 min
math: true
prereqs:
  - /math/trigonometry/right-triangles/
  - /math/trigonometry/trigonometric-equations/
next:
  - /math/trigonometry/adding-waves/
---

## The problem

Two fire lookout towers stand on a ridge, 12.0 km apart. Tower B lies due east of tower A. On a dry afternoon both crews see a thin column of smoke over the forest to the north. Each tower has a sighting table with a ring of degrees on it, and each crew reads off the direction of the smoke as an azimuth, which is the angle clockwise from north. Tower A reads 38°. Tower B reads 337°.

Nobody has been to the fire. The dispatcher wants to know how far it is from each tower.

{% include figure.html name="tri-towers" caption="Two towers, one smoke. The azimuths are measured clockwise from north. The triangle needs the angles between its own sides: 52° at tower A and 67° at tower B." %}

The towers and the smoke are the corners of a triangle, and the first job is to turn the two readings into angles of that triangle. Seen from A, tower B lies due east, at the azimuth 90°. The smoke is at 38°, so the angle between the two directions is $$90° - 38° = 52°$$. Seen from B, tower A lies due west, at the azimuth 270°, and the smoke is at 337°, so the angle there is $$337° - 270° = 67°$$. The angles of a triangle add up to 180°, which leaves $$180° - 52° - 67° = 61°$$ at the fire.

So one side and all three angles are known. But none of the angles is a right angle, and the ratios of [lesson 6.2](/math/trigonometry/right-triangles/) are ratios in a right triangle. "Opposite by hypotenuse" means nothing here, because there is no hypotenuse.

There is a way round, and lesson 6.2 used it for a mast across a river. Drop a perpendicular from the fire onto the line of the towers and call its length h. It cuts the triangle into two right triangles, and it cuts the 12 km between the towers into two pieces, $$\tfrac{h}{\tan 52°}$$ and $$\tfrac{h}{\tan 67°}$$:

$$\begin{aligned} &\frac{h}{\tan 52°} + \frac{h}{\tan 67°} = 12 \\[4pt] &\text{so}\quad h = \frac{12}{0.7813 + 0.4245} = 9.952 \text{ km} \end{aligned}$$

Then the distances are $$\tfrac{9.952}{\sin 52°} = 12.63$$ km from tower A and $$\tfrac{9.952}{\sin 67°} = 10.81$$ km from tower B.

That works. It also needed a length that nobody asked for, an equation, and four trigonometric values. And it gets awkward when the perpendicular falls outside the triangle, which happens as soon as the angle at one of the towers is larger than 90°.

This lesson does that work once, for every triangle, and packs the result into two formulas. With the first of them the dispatcher's answer takes one line for each distance:

$$\begin{aligned} \text{from B:}\quad & \frac{12 \cdot \sin 52°}{\sin 61°} = \frac{12 \cdot 0.7880}{0.8746} = 10.81 \text{ km} \\[4pt] \text{from A:}\quad & \frac{12 \cdot \sin 67°}{\sin 61°} = \frac{12 \cdot 0.9205}{0.8746} = 12.63 \text{ km} \end{aligned}$$

The second formula serves when the known parts are two sides and the angle between them. You will also meet two things that formulas alone do not tell you. One set of measurements can fit two different triangles. And in a thin triangle, half a degree of error in a reading moves the answer by kilometres.

## Building the idea

### Step 1: Six parts, and which three of them fix a triangle

A triangle has six parts: three sides and three angles. The names follow one rule, and nearly every book uses it. The corners are A, B and C. The angle at a corner carries the corner's name. The side that faces a corner, the one that does not touch it, carries the same letter in lower case. So side a faces angle A, side b faces angle B, and side c faces angle C.

{% include figure.html name="tri-names" caption="The names. Each side has the letter of the angle that faces it. The longest side faces the largest angle, and the shortest side faces the smallest." %}

Two facts hold in every triangle, and both are checks that cost nothing.

- The three angles add up to 180°.
- The longer of two sides faces the larger of the two angles. So the longest side faces the largest angle. Open a pair of compasses wider, and its points move further apart.

To **solve a triangle** means to find the parts that are missing from the parts that are known. How many parts must be known? Think of building the triangle from sticks.

- **Three sides.** Three sticks, joined at their ends, make one rigid triangle. That is why bridges and roof frames are built from triangles. The sticks must be able to meet: the longest has to be shorter than the other two together.
- **Two sides and the angle between them.** Two sticks on a hinge that is locked at a known angle. The free ends are a fixed distance apart, so the triangle is fixed.
- **One side and two angles.** One stick, and from each of its ends a direction of sight. The two lines of sight cross at one point. This is the case of the towers. The third angle comes for free, from the sum of 180°.
- **Two sides and an angle that is not between them.** This can fit one triangle, two triangles or none. Step 6 is about this case.
- **Three angles.** They fix the shape and not the size. A map and the land it shows have the same angles.

Books shorten these cases to SSS, SAS, ASA or AAS, SSA, and AAA, with S for a side and A for an angle. In each of the first three cases, three parts fix the triangle, and at least one of them is a side.

### Step 2: One height makes two right triangles

Take a triangle with the corners A, B and C, and drop a perpendicular from C onto the side c. Its length h is called a **height** of the triangle. It cuts the triangle into two right triangles, and h is a side of both.

{% include figure.html name="tri-height" caption="The height from C belongs to two right triangles. On the left it faces the angle A and has the hypotenuse b. On the right it faces the angle B and has the hypotenuse a." %}

In the left one, h faces the angle A, and the hypotenuse is b. In the right one, h faces the angle B, and the hypotenuse is a. By lesson 6.2:

$$h = b\,\sin A \qquad\text{and}\qquad h = a\,\sin B$$

Both describe the same length, so $$b\,\sin A = a\,\sin B$$. Divide both sides by $$\sin A \cdot \sin B$$:

$$\frac{a}{\sin A} = \frac{b}{\sin B}$$

The height has done its work and has left the formula. Nothing was special about the corner C. The height from A gives the same statement for b and c. So all three ratios are equal.

Try it on the triangle of the towers, with the distances from the opening. The side of 12 km faces the fire's angle of 61°, the side of 10.81 km faces the 52° at tower A, and the side of 12.63 km faces the 67° at tower B:

$$\begin{aligned} &\frac{12}{\sin 61°} = 13.72 \\[4pt] &\frac{10.81}{\sin 52°} = 13.72 \\[4pt] &\frac{12.63}{\sin 67°} = 13.72 \end{aligned}$$

Every side, divided by the sine of the angle that faces it, gives the same number. That number is a length, and problem 13 shows which one: it is the diameter of the circle through the three corners.

Notice what the formula does not say. A side is not proportional to the angle that faces it. An angle twice as large does not face a side twice as long. The side is proportional to the sine of the angle.

### Step 3: The law of sines, with an obtuse angle too

<div class="callout callout-tip" markdown="1">
**The law of sines.** In every triangle

$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}$$

To use it you need one complete pair, a side together with the angle that faces it, and one more part.
</div>

Step 2 drew a triangle whose angles were all smaller than 90°. Does the law survive an obtuse angle? A second smoke tests it. This one rises far to the east. Tower A reads the azimuth 80°, and tower B reads 75°.

At A the angle between the smoke and the direction to B is $$90° - 80° = 10°$$. At B the direction to A is 270°. Turning clockwise from 270° to 360° takes 90°, and on to 75° takes 75° more, so the angle at B is 165°. That leaves $$180° - 10° - 165° = 5°$$ at the fire.

{% include figure.html name="tri-obtuse" caption="The second smoke. The angle at tower B is 165°, and the height from the fire falls outside the triangle. In the small right triangle at B it faces the outside angle, 15°." %}

Now the height from the fire falls outside the triangle, beyond B. The right triangle on that side holds the outside angle at B, $$180° - 165° = 15°$$, so $$h = a\,\sin 15°$$ and not $$a\,\sin 165°$$. But those are the same number. An angle and the rest of it to 180° have the same sine ([lesson 6.3](/math/trigonometry/the-unit-circle/)). So $$h = a\,\sin B$$ stays true, and the law holds as it stands, with no special case.

$$\begin{aligned} \text{from B:}\quad & \frac{12 \cdot \sin 10°}{\sin 5°} = \frac{12 \cdot 0.17365}{0.08716} = 23.91 \text{ km} \\[4pt] \text{from A:}\quad & \frac{12 \cdot \sin 165°}{\sin 5°} = \frac{12 \cdot 0.25882}{0.08716} = 35.63 \text{ km} \end{aligned}$$

The longest side, 35.63 km, faces the largest angle, 165°, as it must. Keep this thin triangle in mind. Step 9 comes back to it.

### Step 4: The law of cosines, Pythagoras with a correction

The fire of the opening is 12.63 km from tower A, at the azimuth 38°. A helicopter can fill its bucket at a lake that is 7.5 km from tower A, at the azimuth 95°. How far is the lake from the fire?

The two directions from A differ by $$95° - 38° = 57°$$. So in the triangle of tower A, fire and lake, two sides and the angle between them are known. The law of sines cannot start here. It needs a side together with the angle that faces it, and the only known angle faces the one side that is missing.

The height helps again. Call the two known sides a and b, the angle between them C, and the missing side c. The tower now stands at the corner C, and the corners A and B are the two free ends. Drop the height from the corner A onto the side a.

{% include figure.html name="tri-cosine" caption="The height from A cuts the side a into the pieces b cos C and a − b cos C. The right triangle on the right has the hypotenuse c." %}

The left right triangle has the hypotenuse b and the angle C. Its sides are the height $$b\,\sin C$$ and the piece $$b\,\cos C$$ of the side a. The rest of that side is $$a - b\,\cos C$$. The right triangle has the hypotenuse c, so by Pythagoras

$$\begin{aligned} c^2 &= (b\,\sin C)^2 + (a - b\,\cos C)^2 \\[4pt] &= b^2\sin^2 C + a^2 - 2ab\,\cos C + b^2\cos^2 C \\[4pt] &= a^2 + b^2 - 2ab\,\cos C \end{aligned}$$

The last line used $$\sin^2 C + \cos^2 C = 1$$ from [lesson 6.7](/math/trigonometry/identities-you-can-rebuild/).

<div class="callout callout-tip" markdown="1">
**The law of cosines.** In every triangle

$$c^2 = a^2 + b^2 - 2ab\,\cos C$$

where C is the angle between the sides a and b, and c is the side that faces it. The same holds with the letters moved round: $$a^2 = b^2 + c^2 - 2bc\,\cos A$$.
</div>

Read the formula as Pythagoras with a correction.

- At $$C = 90°$$ the cosine is 0, the correction vanishes, and $$c^2 = a^2 + b^2$$.
- Below 90° the cosine is positive. Something is taken away, and c is shorter than Pythagoras says.
- Above 90° the cosine is negative. Minus a negative number adds something, and c is longer.

Picture two sticks of the lengths 5 and 8 on a hinge, and watch the distance between their free ends as the hinge opens.

| Angle of the hinge | 0° | 30° | 60° | 90° | 120° | 150° | 180° |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Distance of the ends | 3 | 4.44 | 7 | 9.43 | 11.36 | 12.58 | 13 |

{% include figure.html name="tri-hinge" caption="Two sticks, 5 and 8 long, on a hinge. The distance between the free ends grows from 3, when the hinge is shut, to 13, when the sticks lie in one line. At 90° it is the value of Pythagoras, 9.43." %}

Shut, the ends are $$8 - 5 = 3$$ apart. Opened flat, they are $$8 + 5 = 13$$ apart. In between the distance grows with the angle, and at 90° it passes through $$\sqrt{25 + 64} = 9.43$$. The third side of a triangle always lies between the difference and the sum of the other two.

Now the lake:

$$\begin{aligned} c^2 &= 12.63^2 + 7.5^2 - 2 \cdot 12.63 \cdot 7.5 \cdot \cos 57° \\[4pt] &= 159.52 + 56.25 - 189.45 \cdot 0.54464 \\[4pt] &= 215.77 - 103.18 = 112.59 \end{aligned}$$

So $$c = \sqrt{112.59} = 10.61$$ km. Pythagoras alone would have said $$\sqrt{215.77} = 14.69$$ km. The angle of 57° is well below 90°, and the correction is large.

You have met this formula before, in disguise. In [lesson 6.8](/math/trigonometry/angle-sums/) a robot arm with the parts 0.50 m and 0.40 m reached the distance r with $$r^2 = 0.41 + 0.40\,\cos\beta$$, where β was the bend of the elbow. The bend is the outside angle at the elbow. The angle inside the triangle is $$180° - \beta$$, and its cosine is $$-\cos\beta$$. So that line was $$r^2 = 0.50^2 + 0.40^2 - 2 \cdot 0.50 \cdot 0.40 \cdot \cos(180° - \beta)$$, the law of cosines.

### Step 5: Angles from three sides

Solve the law of cosines for the cosine, and three sides give an angle:

$$\cos C = \frac{a^2 + b^2 - c^2}{2ab}$$

In words: add the squares of the two sides that hold the angle, take away the square of the side that faces it, and divide by twice the product of the two sides that hold it.

The triangle of tower A, fire and lake now has three known sides: 12.63 km, 7.5 km and 10.61 km. Which way must the helicopter turn at the fire? The angle at the fire lies between the sides 12.63 and 10.61 and faces the side 7.5:

$$\begin{aligned} \cos(\text{fire}) &= \frac{12.63^2 + 10.61^2 - 7.5^2}{2 \cdot 12.63 \cdot 10.61} \\[4pt] &= \frac{159.52 + 112.57 - 56.25}{268.01} = 0.8053 \end{aligned}$$

The angle is $$\arccos 0.8053 = 36.36°$$. The angle at the lake is then $$180° - 57° - 36.36° = 86.64°$$.

For angles, the cosine is the safer tool, for a reason that lesson 6.6 prepared. The arccosine gives values from 0° to 180°, which is exactly the range of an angle in a triangle, and every cosine belongs to one angle in that range. The sign alone already tells you the kind of angle:

- $$a^2 + b^2 > c^2$$: the cosine is positive, and the angle is acute.
- $$a^2 + b^2 = c^2$$: a right angle.
- $$a^2 + b^2 < c^2$$: the cosine is negative, and the angle is obtuse.

The arcsine cannot do this. It gives values up to 90° only, and an angle and the rest of it to 180° have the same sine. Take the triangle with the sides 3, 5 and 7. The angle that faces the 7:

$$\cos C = \frac{9 + 25 - 49}{2 \cdot 3 \cdot 5} = -0.5 \quad\text{so}\quad C = 120°$$

Find the same angle with the law of sines, and you get $$\sin C = 0.866$$. The calculator then says 60°, and it is wrong, and nothing on its display warns you.

Two rules keep you out of this trap.

- A triangle has at most one obtuse angle, and it faces the longest side. So if you find an angle with the law of sines, find one that faces a shorter side. It is certainly acute.
- Find the largest angle with the cosine, or last, from the sum of 180°.

The formula also tells you when three lengths make no triangle at all. Try the sides 2, 3 and 6:

$$\cos C = \frac{4 + 9 - 36}{2 \cdot 2 \cdot 3} = -1.92$$

No angle has that cosine. The two short sticks together measure 5 and cannot span the 6.

### Step 6: Two sides and an angle that is not between them

This is the case in which the numbers can fit two triangles, and it is the one that people get wrong most often. A picture settles it before any formula is written.

Suppose the angle A is 30°, the side b is 10, and the side a is also known. Draw the angle A with its two arms. On one arm, mark C at the distance 10 from A. The corner B must lie somewhere on the other arm, and its distance from C must be a. So put the point of a pair of compasses on C, open it to the length a, and swing. The corner B is where the arc meets the other arm.

How often it meets that arm depends on how a compares with two lengths: the shortest distance from C to the arm, which is the height $$h = b\,\sin A = 10 \cdot 0.5 = 5$$, and the side b itself.

{% include figure.html name="tri-swing" caption="The side a swings round C like the leg of a pair of compasses. Shorter than the height, it never reaches the other arm. Equal to the height, it touches once. Between the height and b, it meets the arm twice. Longer than b, it meets the arm once, and the second meeting point lies behind A." %}

| Length of a | The arc and the arm | Triangles |
| --- | --- | --- |
| shorter than h | they do not meet | none |
| equal to h | they touch | one, with a right angle at B |
| between h and b | they cross twice | two |
| b or longer | they cross once on the arm; the other crossing is behind A | one |

Now the same story in numbers. The law of sines has a complete pair, a and the angle A, and gives the angle B:

$$\sin B = \frac{b\,\sin A}{a} = \frac{5}{a}$$

That is an equation for an angle, and [lesson 6.9](/math/trigonometry/trigonometric-equations/) said what to expect from it: within 0° to 180° a sine belongs to two angles, the calculator's B and $$180° - B$$. Each candidate has to pass one test. Together with A it must leave room for a third angle, so $$A + B$$ must stay below 180°.

- **a = 4.** $$\sin B = 1.25$$. No angle has that sine, so there is no triangle.
- **a = 5.** $$\sin B = 1$$, so B = 90°. The two candidates fall together. One triangle.
- **a = 6.** $$\sin B = 0.8333$$, so B = 56.44° or B = 123.56°. Both pass, because $$30° + 123.56°$$ is below 180°. Two triangles. The first has $$C = 93.56°$$ and $$c = \tfrac{6\,\sin 93.56°}{\sin 30°} = 11.98$$. The second has $$C = 26.44°$$ and $$c = \tfrac{6\,\sin 26.44°}{\sin 30°} = 5.34$$.
- **a = 12.** $$\sin B = 0.41667$$, so B = 24.62° or B = 155.38°. The second fails, because $$30° + 155.38°$$ is more than 180°. One triangle, with $$C = 125.38°$$ and $$c = 19.57$$.

There is a second road, and it does not go through an arcsine at all. Write the law of cosines for the known angle A, and treat the missing side c as the unknown:

$$\begin{aligned} &a^2 = b^2 + c^2 - 2bc\,\cos A \\[4pt] &\text{so}\quad c^2 - (2b\,\cos A)\,c + (b^2 - a^2) = 0 \end{aligned}$$

That is a quadratic equation for c ([lesson 1.8](/math/algebra-refresher/quadratics/)). Here $$2b\,\cos A = 20\cos 30° = 17.32$$, and its square is 300. For a = 6:

$$\begin{aligned} &c^2 - 17.32\,c + 64 = 0 \\[4pt] &\text{so}\quad c = \frac{17.32 \pm \sqrt{300 - 256}}{2} \\[4pt] &\quad = \frac{17.32 \pm 6.633}{2} \end{aligned}$$

The two roots are 11.98 and 5.34, the same two triangles. Every positive root is a triangle. For a = 4 the number under the root is $$300 - 336$$, which is negative: no triangle. For a = 12 the equation is $$c^2 - 17.32\,c - 44 = 0$$, with the roots 19.57 and −2.25, and a side cannot be negative: one triangle. The quadratic counts the triangles for you.

One more case. If the known angle A is obtuse, it is the largest angle, so a must be the longest side. Then there is one triangle when a is longer than b, and none otherwise.

### Step 7: The area from two sides and the angle between them

The area of a triangle is half of a side times the height on that side. Step 2 gave the height on the side c as $$b\,\sin A$$. So

$$\text{area} = \tfrac12\,c \cdot b\,\sin A = \tfrac12\,bc\,\sin A$$

<div class="callout callout-tip" markdown="1">
**The area.** Half the product of two sides, times the sine of the angle between them:

$$\text{area} = \tfrac12\,ab\,\sin C = \tfrac12\,bc\,\sin A = \tfrac12\,ca\,\sin B$$
</div>

The forest between the two towers and the fire of the opening covers

$$\begin{aligned} \tfrac12 \cdot 12 \cdot 12.63 \cdot \sin 52° &= \tfrac12 \cdot 12 \cdot 12.63 \\[4pt] &\quad \cdot 0.7880 \\[4pt] &= 59.7 \text{ km}^2 \end{aligned}$$

The same comes out with the height of the opening: $$\tfrac12 \cdot 12 \cdot 9.952 = 59.7$$.

Three things follow from the sine in the formula.

- With two sides given, the area is largest when the angle between them is 90°, because the sine is largest there. Fold the hinge shut or open it flat, and the area goes to zero.
- The angles x and 180° − x give the same area. Two sticks of 5 and 8 enclose 10 square units at 30° and again at 150°.
- The formula holds for an obtuse angle with no change, for the reason of Step 3.

When only the three sides are known, find one angle with Step 5 first. Problem 12 packs the two steps into one formula.

### Step 8: Which tool opens the problem

Look at what is given, and the first move follows.

| Given | First move | Triangles |
| --- | --- | --- |
| one side and two angles | the third angle from 180°, then the law of sines | one |
| two sides and the angle between them | the law of cosines for the third side | one |
| three sides | the law of cosines for an angle, the largest first | one, or none if the longest side is not shorter than the other two together |
| two sides and an angle that faces one of them | the law of sines for the second angle, or the quadratic for the third side | none, one or two |
| three angles | nothing can be solved | the shape is fixed and the size is free |

The law of sines needs a complete pair, a side with the angle that faces it. If you have such a pair, start there. Two known angles always give you one, because the third angle comes from 180°. If there is no pair to be had, the law of cosines is the only way in.

After the first move, three checks cost a few seconds each.

- The angles add up to 180°.
- The sides and the angles that face them stand in the same order: the longest side faces the largest angle.
- Put the finished triangle into the law that you did not use. If you worked with sines, test one line with cosines.

### Step 9: A thin triangle passes errors on, enlarged

No measurement is exact. Suppose the ring on a sighting table can be read to about half a degree. What does that do to the distances?

Take the fire of the opening first, with the angles 52° and 67°. The worst case is that both angles err to the same side. Tower A reads half a degree too little and tower B half a degree too much: then both angles of the triangle are half a degree too large, and the angle at the fire is 60° in place of 61°. The other way round, both angles are too small, and it is 62°. (If both crews read too much, the two errors cancel at the fire.) The distance from tower B becomes one of these:

$$\begin{aligned} \text{both too large:}\quad & \frac{12 \cdot \sin 52.5°}{\sin 60°} = 10.99 \text{ km} \\[4pt] \text{both too small:}\quad & \frac{12 \cdot \sin 51.5°}{\sin 62°} = 10.64 \text{ km} \end{aligned}$$

The true value is 10.81 km. That is 0.2 km either way, about 2%. The crews can work with that.

Now the second smoke, with 10° and 165° and only 5° left at the fire. The same half degree in each angle leaves 4° or 6° there in the worst case, and the distance from tower B becomes one of these:

$$\begin{aligned} \text{both too large:}\quad & \frac{12 \cdot \sin 10.5°}{\sin 4°} = 31.35 \text{ km} \\[4pt] \text{both too small:}\quad & \frac{12 \cdot \sin 9.5°}{\sin 6°} = 18.95 \text{ km} \end{aligned}$$

The true value is 23.91 km. The same instruments, the same care, and the answer is anywhere between 19 km and 31 km.

{% include figure.html name="tri-thin" caption="Each reading is good to half a degree, so each line of sight is really a narrow wedge. Where the wedges cross at a wide angle, they share a small patch. Where they cross at 5°, the patch is many kilometres long." %}

The reason sits in the denominator. Both distances are divided by the sine of the angle at the fire. Near 61° that sine hardly moves: $$\sin 60° = 0.866$$ and $$\sin 62° = 0.883$$, a change of 1% for each degree. Near 5° it changes by a fifth for each degree: $$\sin 4° = 0.0698$$, $$\sin 5° = 0.0872$$, $$\sin 6° = 0.1045$$. A small error in a small angle is a large part of it.

The picture says the same. Each line of sight is really a narrow wedge. Two wedges that cross at a wide angle share a small patch. Two wedges that cross at a shallow angle share a long, thin sliver.

So the shape of the triangle decides how far a result can be trusted. The angle at the target should be near 90°. When it falls below about 20°, treat the distances with suspicion. The same holds above about 160°, when the target lies nearly on the line between the two places: there the sine is small again. The cures are a longer base line, or a third tower that sees the fire from another side.

## Where the formula comes from

Steps 2 and 4 used a height, and the pictures showed triangles with acute angles. Here is one argument that covers every triangle at once. It uses coordinates and the circle of lesson 6.3.

Put the corner C at the origin and the corner B on the positive x-axis, at $$(a, 0)$$. The corner A is at the distance b from the origin, in the direction of the angle C. Lesson 6.3 defined the cosine and the sine as the coordinates of exactly such a point, for every angle, acute or obtuse:

$$A = (b\,\cos C,\ b\,\sin C)$$

{% include figure.html name="tri-coords" caption="The triangle in coordinates. C is at the origin, B on the x-axis, and A at the distance b in the direction C. The picture shows an obtuse angle C: then b cos C is negative, and A lies to the left of the y-axis." %}

**The law of cosines.** The side c is the distance from A to B. By the distance formula, which is Pythagoras:

$$\begin{aligned} c^2 &= (b\,\cos C - a)^2 + (b\,\sin C)^2 \\[4pt] &= b^2\cos^2 C - 2ab\,\cos C + a^2 + b^2\sin^2 C \\[4pt] &= a^2 + b^2 - 2ab\,\cos C \end{aligned}$$

For an obtuse angle, $$b\,\cos C$$ is negative, and the algebra does not care. No case had to be set apart.

**The area.** The side a lies on the x-axis, and the height on it is the y-coordinate of A, which is $$b\,\sin C$$. It is positive for every angle between 0° and 180°. So the area is $$\tfrac12\,ab\,\sin C$$.

**The law of sines.** Any corner could have been put at the origin. So the same area is also $$\tfrac12\,bc\,\sin A$$ and $$\tfrac12\,ca\,\sin B$$:

$$\tfrac12\,ab\,\sin C = \tfrac12\,bc\,\sin A = \tfrac12\,ca\,\sin B$$

Divide all three by $$\tfrac12\,abc$$:

$$\frac{\sin C}{c} = \frac{\sin A}{a} = \frac{\sin B}{b}$$

Turn the fractions over, and that is the law of sines.

**The longer side faces the larger angle.** Let a be longer than b. By the law of sines, $$\sin A$$ is then larger than $$\sin B$$. If both angles are acute, A is larger than B, because the sine rises all the way from 0° to 90°. If A is obtuse, it is the largest angle in any case. And B cannot be obtuse. If it were, A would be smaller than $$180° - B$$, which is an acute angle with the same sine as B. Then $$\sin A$$ would be smaller than $$\sin B$$, against what the law of sines just said.

<div class="callout callout-tip" markdown="1">
**What the proof needed.** The definition of sine and cosine on the circle, Pythagoras in the form of the distance formula, and $$\sin^2 C + \cos^2 C = 1$$. Both laws are Pythagoras, applied to a triangle that was laid on a pair of axes.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A tunnel through a hill

A tunnel is to be driven through a hill, from both ends at once. The two mouths cannot see each other. A surveyor finds a place P on open ground from which both mouths are visible. From P the first mouth is 480 m away and the second is 650 m away, and the angle between the two lines of sight is 73°.

{% include figure.html name="tri-tunnel" caption="The hill hides the mouths from each other. From P both can be seen. The tunnel is the third side of the triangle." %}

- (a) How long will the tunnel be?
- (b) Each crew can see P from its mouth. At which angle to the line of sight towards P must each crew drive its tunnel?
- (c) The crews meet in the middle. How far apart are the two halves there if one crew sets its direction wrong by 0.1°?

**Asked.** The third side of a triangle, and its other two angles.

**Plan.** Two sides and the angle between them are known, so the law of cosines gives the third side. For the angles, the law of sines now has a complete pair. Use it for the angle that faces the shorter side, 480 m, because that angle is certainly acute. The last angle comes from the sum of 180°.

**Work.** (a) With the tunnel as the side c:

$$\begin{aligned} c^2 &= 480^2 + 650^2 - 2 \cdot 480 \cdot 650 \cdot \cos 73° \\[4pt] &= 230400 + 422500 - 624000 \cdot 0.29237 \\[4pt] &= 652900 - 182439 = 470461 \end{aligned}$$

So $$c = \sqrt{470461} = 685.9$$ m.

(b) The angle at the second mouth faces the side of 480 m:

$$\begin{aligned} \sin(\text{second}) &= \frac{480 \cdot \sin 73°}{685.9} \\[4pt] &= \frac{480 \cdot 0.9563}{685.9} \\[4pt] &= 0.6692 \end{aligned}$$

So the angle at the second mouth is 42.01°. The angle at the first mouth is $$180° - 73° - 42.01° = 64.99°$$.

(c) Each crew drives half of 685.9 m, about 343 m. A direction that is off by 0.1° leads sideways by

$$343 \cdot \tan 0.1° = 343 \cdot 0.001745 = 0.60 \text{ m}$$

**Close.** Check the angle at the first mouth with the law that was not used for it. It lies between the sides 480 and 685.9 and faces 650:

$$\begin{aligned} \cos(\text{first}) &= \frac{480^2 + 685.9^2 - 650^2}{2 \cdot 480 \cdot 685.9} \\[4pt] &= \frac{278359}{658464} \\[4pt] &= 0.42274 \end{aligned}$$

and $$\arccos 0.42274 = 64.99°$$, as before. The order is right as well: the sides 480, 650 and 685.9 face the angles 42.01°, 64.99° and 73°. The 0.60 m of (c) says what the job demands. A tenth of a degree is the width of a thumb seen from 10 m, and it already costs more than half a metre at the meeting point.

**Answer:** (a) 685.9 m. (b) 64.99° at the first mouth and 42.01° at the second. (c) 0.60 m.

### Example 2: Where did the lightning strike?

You are out in the open, and a friend is 4.0 km to the east of you. Lightning strikes somewhere to the north. You count 8.0 seconds from the flash to the thunder. Your friend did not count at first, but saw the bolt exactly 35° to the right of the direction towards you. Sound travels 343 m in a second.

- (a) How far from you did the lightning strike?
- (b) How many places fit what the two of you know?
- (c) How far from your friend is each of them?
- (d) Your friend remembers that the thunder came after about 5 seconds. Which place was it?

**Asked.** The corners of a triangle with you, your friend and the bolt.

**Plan.** The count gives one side: the distance from you to the bolt. The 4.0 km between you and your friend is a second side. The angle of 35° is at your friend, and it faces the side from you to the bolt. So this is the case of Step 6: two sides and an angle that faces one of them. Count the triangles before you compute anything.

**Work.** (a) $$343 \cdot 8.0 = 2744$$ m, so 2.74 km.

(b) Your friend's line of sight is one arm of the angle. Its shortest distance from you is the height

$$h = 4.0 \cdot \sin 35° = 4.0 \cdot 0.57358 = 2.29 \text{ km}$$

The bolt is 2.74 km from you. That is more than the height, 2.29 km, and less than the other side, 4.0 km. By the table of Step 6 the circle of 2.74 km round you crosses the line of sight twice. Two places fit.

{% include figure.html name="tri-lightning" caption="The thunder puts the bolt on a circle round you. Your friend's eyes put it on a line. The line crosses the circle twice." %}

(c) Call the angle at the bolt L. It faces the 4.0 km between the two of you:

$$\sin L = \frac{4.0 \cdot \sin 35°}{2.74} = \frac{4.0 \cdot 0.57358}{2.74} = 0.83734$$

So L = 56.86° or $$L = 180° - 56.86° = 123.14°$$.

Your move: finish both triangles. Find the angle at your own corner for each, and then the distance from your friend to the bolt with the law of sines. Turn each distance into a thunder delay for (d). Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

With L = 56.86°, the angle at your corner is $$180° - 35° - 56.86° = 88.14°$$. With L = 123.14°, it is $$180° - 35° - 123.14° = 21.86°$$. The distance from your friend to the bolt faces that angle:

$$\begin{aligned} \frac{2.74 \cdot \sin 88.14°}{\sin 35°} &= \frac{2.74 \cdot 0.9995}{0.57358} = 4.77 \text{ km} \\[4pt] \frac{2.74 \cdot \sin 21.86°}{\sin 35°} &= \frac{2.74 \cdot 0.3723}{0.57358} = 1.78 \text{ km} \end{aligned}$$

(d) Sound needs $$\tfrac{4770}{343} = 13.9$$ s for the far place and $$\tfrac{1780}{343} = 5.2$$ s for the near one. Your friend's 5 seconds fit the near place.

</details>

**Close.** Check with the second road of Step 6. With x for the distance from your friend to the bolt, the law of cosines at your friend's corner reads $$2.74^2 = 4.0^2 + x^2 - 2 \cdot 4.0 \cdot x \cdot \cos 35°$$:

$$\begin{aligned} &x^2 - 6.553\,x + 8.492 = 0 \\[4pt] &x = \frac{6.553 \pm \sqrt{42.94 - 33.97}}{2} \\[4pt] &\quad = \frac{6.553 \pm 2.995}{2} \end{aligned}$$

The roots are 4.77 and 1.78, the same two places. Notice what settled the matter in the end. The mathematics gave two places, and it was right to give two. Only one more measurement, the second count, could choose between them.

**Answer:** (a) 2.74 km. (b) Two. (c) 4.77 km and 1.78 km. (d) The near one, 1.78 km from your friend.

### Example 3: Off the usual path. The robot arm, backwards

The robot arm of lesson 6.8 has an upper arm of 0.50 m, from the shoulder to the elbow, and a forearm of 0.40 m, from the elbow to the hand. Lesson 6.8 went forwards: from the angles of the joints to the place of the hand. A robot needs the other direction. Its shoulder is at the origin, and a cup stands at the point (0.15, 0.20), in metres.

- (a) Find the three angles of the triangle of shoulder, elbow and hand when the hand is at the cup.
- (b) In which direction must the upper arm point? There is more than one answer.
- (c) Which points of the table can the hand reach at all?

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** A triangle whose three sides are known, and then its place on the table.

**Plan.** The cup is at the distance $$\sqrt{0.15^2 + 0.20^2} = 0.25$$ m from the shoulder. So the triangle has the sides 0.50, 0.40 and 0.25. Three sides call for the law of cosines, for every angle. The direction of the cup, seen from the shoulder, is $$\arctan\tfrac{0.20}{0.15} = 53.13°$$.

**Work.** (a) The angle at the elbow lies between the two parts of the arm and faces the side of 0.25:

$$\begin{aligned} \cos(\text{elbow}) &= \frac{0.50^2 + 0.40^2 - 0.25^2}{2 \cdot 0.50 \cdot 0.40} \\[4pt] &= \frac{0.3475}{0.40} \\[4pt] &= 0.86875 \end{aligned}$$

So the angle at the elbow is 29.69°. The angle at the shoulder lies between the upper arm and the line to the cup and faces the forearm:

$$\begin{aligned} \cos(\text{shoulder}) &= \frac{0.50^2 + 0.25^2 - 0.40^2}{2 \cdot 0.50 \cdot 0.25} \\[4pt] &= \frac{0.1525}{0.25} \\[4pt] &= 0.61 \end{aligned}$$

So the angle at the shoulder is 52.41°. That leaves $$180° - 29.69° - 52.41° = 97.90°$$ at the hand.

(b) The upper arm stands 52.41° away from the line to the cup. But the triangle can lie on either side of that line. So the upper arm points in the direction

$$\begin{aligned} &53.13° + 52.41° = 105.54° \\[4pt] &\text{or}\quad 53.13° - 52.41° = 0.72° \end{aligned}$$

{% include figure.html name="tri-arm" caption="One triangle, two poses. The arm reaches the cup with the elbow on either side of the dashed line from the shoulder to the cup. The two arcs at the shoulder mark the same angle, 52.41°. The half ring shows the points that the hand can reach." %}

The triangle is the same in both poses. Three sides fix a triangle, but not where it lies. A mirror image across the line to the cup fits just as well, and a real robot has to choose, for example the pose that does not hit the table.

(c) The hand reaches a point at the distance r when the triangle with the sides 0.50, 0.40 and r exists. By Step 5 that needs a cosine between −1 and 1:

$$\begin{aligned} &-1 \le \frac{0.41 - r^2}{0.40} \le 1 \\[4pt] &\text{so}\quad 0.01 \le r^2 \le 0.81 \\[4pt] &\text{so}\quad 0.10 \le r \le 0.90 \end{aligned}$$

The hand reaches a ring round the shoulder: no nearer than 0.10 m, the difference of the two parts, and no further than 0.90 m, their sum. For a cup at 0.95 m the formula gives the cosine −1.23, and the error message of the calculator is the arm telling you that it is too short.

**Check.** Go forwards, as lesson 6.8 did. In the first pose the upper arm points at 105.54°. The forearm is bent away from that direction by the outside angle at the elbow, $$180° - 29.69° = 150.31°$$, so it points at $$105.54° - 150.31° = -44.77°$$. The hand is at

$$\begin{aligned} x &= 0.50\cos 105.54° + 0.40\cos(-44.77°) \\[4pt] &= -0.134 + 0.284 = 0.150 \\[4pt] y &= 0.50\sin 105.54° + 0.40\sin(-44.77°) \\[4pt] &= 0.482 - 0.282 = 0.200 \end{aligned}$$

That is the cup.

**The wrong turn.** After the elbow, taking the law of sines for the angle at the hand. The sine of the angle at the elbow is $$\sqrt{1 - 0.86875^2} = 0.49525$$, and then: "$$\sin(\text{hand}) = \tfrac{0.50 \cdot 0.49525}{0.25} = 0.9905$$, so the angle at the hand is 82.10°, and the angle at the shoulder is $$180° - 29.69° - 82.10° = 68.21°$$." The arcsine gave the acute angle, and the true angle at the hand is the obtuse one, $$180° - 82.10° = 97.90°$$. The three wrong angles add up to 180°, so that check stays silent. The robot would point its upper arm at $$53.13° + 68.21° = 121.34°$$. Its elbow would then be 0.47 m from the cup, and the forearm is only 0.40 m long.

*How to notice:* the angle at the hand faces the longest side, so it is the one angle that can be obtuse. Compare squares before you trust an arcsine: $$0.50^2 = 0.25$$ is more than $$0.40^2 + 0.25^2 = 0.2225$$, so that angle is obtuse. Or test the result in the law of sines, with a pair that you have not used: $$\tfrac{0.40}{\sin 68.21°} = 0.431$$ and $$\tfrac{0.25}{0.49525} = 0.505$$ should be equal, and they are not.

**Answer:** (a) 29.69° at the elbow, 52.41° at the shoulder and 97.90° at the hand. (b) At 105.54° or at 0.72°. (c) The points between 0.10 m and 0.90 m from the shoulder.

</details>

## What people get wrong

- **Pairing a side with the wrong angle.** In the law of sines a side goes with the angle that faces it, not with an angle at one of its ends. *How to notice:* in your sketch, the side and its angle must not touch.
- **Taking readings as angles of the triangle.** An azimuth or a bearing is measured from north. The triangle needs the angle between two of its own sides. *How to notice:* draw the north line at the corner and mark the angle that you really need, as the opening did.
- **Putting the wrong angle into the law of cosines.** The angle in $$c^2 = a^2 + b^2 - 2ab\,\cos C$$ is the one between a and b. *How to notice:* the side on the left must face the angle on the right.
- **Losing the sign for an obtuse angle.** $$\cos 120°$$ is −0.5, and minus a negative number is a plus. *How to notice:* an obtuse angle must give a third side longer than $$\sqrt{a^2 + b^2}$$.
- **Forgetting the root.** The law of cosines gives $$c^2$$. *How to notice:* a side of 112.59 km next to sides of 12.63 km and 7.5 km cannot close a triangle.
- **Finding an obtuse angle with the arcsine.** The calculator gives the acute angle with the same sine. *How to notice:* only the angle that faces the longest side can be obtuse. Find that one with the cosine, or last.
- **Stopping at one triangle** when two sides and an angle that is not between them are given. *How to notice:* compare the side that faces the known angle with the height and with the other side, or count the positive roots of the quadratic.
- **Keeping a second triangle that cannot exist.** The candidate $$180° - B$$ counts only when it leaves room for the third angle. *How to notice:* add it to the known angle. The sum must stay below 180°.
- **Trusting a thin triangle.** A small angle at the target enlarges every error. *How to notice:* look at the angle that faces the base line. Below about 20°, work out the answer again with the readings changed by their error.
- **The calculator in radian mode.** *How to notice:* $$\sin 30°$$ must show 0.5.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** One side and two angles are given. Find the other three parts.

- (a) A = 40°, B = 60°, c = 10
- (b) A = 25°, C = 110°, a = 8
- (c) B = 135°, C = 15°, b = 20

<details class="check" markdown="1">
<summary>Solution</summary>

In each case the third angle comes from 180°, and then the law of sines has a complete pair.

(a) $$C = 180° - 40° - 60° = 80°$$. The pair is c = 10 with C = 80°:

$$\begin{aligned} a &= \frac{10 \cdot \sin 40°}{\sin 80°} = \frac{10 \cdot 0.6428}{0.9848} = 6.53 \\[4pt] b &= \frac{10 \cdot \sin 60°}{\sin 80°} = \frac{10 \cdot 0.8660}{0.9848} = 8.79 \end{aligned}$$

(b) $$B = 180° - 25° - 110° = 45°$$. The pair is a = 8 with A = 25°:

$$\begin{aligned} c &= \frac{8 \cdot \sin 110°}{\sin 25°} = \frac{8 \cdot 0.9397}{0.4226} = 17.79 \\[4pt] b &= \frac{8 \cdot \sin 45°}{\sin 25°} = \frac{8 \cdot 0.7071}{0.4226} = 13.39 \end{aligned}$$

(c) $$A = 180° - 135° - 15° = 30°$$. The pair is b = 20 with B = 135°, and $$\sin 135° = \sin 45° = 0.7071$$:

$$\begin{aligned} a &= \frac{20 \cdot \sin 30°}{\sin 135°} = \frac{20 \cdot 0.5}{0.7071} = 14.14 \\[4pt] c &= \frac{20 \cdot \sin 15°}{\sin 135°} = \frac{20 \cdot 0.2588}{0.7071} = 7.32 \end{aligned}$$

**Check.** The order of the sides must be the order of the angles that face them. In (a): 6.53, 8.79 and 10 face 40°, 60° and 80°. In (b): 8, 13.39 and 17.79 face 25°, 45° and 110°. In (c): 7.32, 14.14 and 20 face 15°, 30° and 135°.

**Answer:** (a) C = 80°, a = 6.53, b = 8.79. (b) B = 45°, b = 13.39, c = 17.79. (c) A = 30°, a = 14.14, c = 7.32.

</details>

**2.** Use the law of cosines.

- (a) a = 5, b = 8 and the angle between them is 60°. Find c.
- (b) a = 3, b = 5 and the angle between them is 120°. Find c.
- (c) The sides are 7, 8 and 13. Find all three angles.
- (d) The sides are 4, 5 and 6. Find all three angles.
- (e) The sides are 5, 6 and 12. Find the largest angle.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$c^2 = 25 + 64 - 2 \cdot 5 \cdot 8 \cdot 0.5 = 49$$, so c = 7.

(b) $$\cos 120° = -0.5$$, so $$c^2 = 9 + 25 - 2 \cdot 3 \cdot 5 \cdot (-0.5) = 34 + 15 = 49$$, and again c = 7.

(c) The largest angle faces the 13:

$$\cos = \frac{7^2 + 8^2 - 13^2}{2 \cdot 7 \cdot 8} = \frac{-56}{112} = -0.5$$

That is 120°. The angle that faces the 7 lies between the sides 8 and 13:

$$\cos = \frac{8^2 + 13^2 - 7^2}{2 \cdot 8 \cdot 13} = \frac{184}{208} = 0.8846$$

That is 27.80°. The third angle is $$180° - 120° - 27.80° = 32.20°$$.

(d) The angle that faces the 4 has the cosine $$\tfrac{25 + 36 - 16}{2 \cdot 5 \cdot 6} = 0.75$$, which is 41.41°. The angle that faces the 5 has $$\tfrac{16 + 36 - 25}{2 \cdot 4 \cdot 6} = 0.5625$$, which is 55.77°. The angle that faces the 6 has $$\tfrac{16 + 25 - 36}{2 \cdot 4 \cdot 5} = 0.125$$, which is 82.82°.

(e) $$\cos = \tfrac{25 + 36 - 144}{2 \cdot 5 \cdot 6} = -1.38$$. No angle has that cosine. There is no such triangle: the sides 5 and 6 together are shorter than 12.

**Check.** In (d) all three angles were found on their own, so their sum is a real test: $$41.41° + 55.77° + 82.82° = 180.00°$$. In (a) and (b) the third side must lie between the difference and the sum of the other two: 7 lies between 3 and 13, and between 2 and 8. In (b) the angle is obtuse, so c must be longer than $$\sqrt{9 + 25} = 5.83$$, and it is.

**Answer:** (a) 7. (b) 7. (c) 120°, 27.80° and 32.20°. (d) 41.41°, 55.77° and 82.82°. (e) None: there is no such triangle.

</details>

**3.** How many triangles fit? Find the missing parts of each one. In (a) to (d) the angle A is 40° and the side b is 10.

- (a) a = 5
- (b) a = 8
- (c) a = 10
- (d) a = 15
- (e) A = 120°, b = 10, a = 8
- (f) A = 120°, b = 10, a = 14

<details class="check" markdown="1">
<summary>Solution</summary>

For (a) to (d) the height is $$h = 10 \cdot \sin 40° = 6.43$$, and $$\sin B = \tfrac{10 \cdot 0.64279}{a}$$.

(a) 5 is shorter than the height. None. The formula agrees: $$\sin B = 1.29$$.

(b) 8 lies between the height and b. Two. $$\sin B = \tfrac{6.4279}{8} = 0.80349$$, so B = 53.46° or B = 126.54°.

- With B = 53.46°: $$C = 86.54°$$ and $$c = \tfrac{8 \cdot \sin 86.54°}{0.64279} = 12.42$$.
- With B = 126.54°: $$C = 13.46°$$ and $$c = \tfrac{8 \cdot \sin 13.46°}{0.64279} = 2.90$$.

(c) 10 is equal to b. One. The triangle has two equal sides, so B = 40°. Then $$C = 100°$$ and $$c = \tfrac{10 \cdot \sin 100°}{\sin 40°} = 15.32$$. The other candidate, 140°, leaves no room: $$40° + 140° = 180°$$.

(d) 15 is longer than b. One. $$\sin B = \tfrac{6.4279}{15} = 0.42853$$, so B = 25.37°. The candidate 154.63° fails. Then $$C = 114.63°$$ and $$c = \tfrac{15 \cdot \sin 114.63°}{0.64279} = 21.21$$.

(e) An obtuse angle must face the longest side, and 8 is shorter than 10. None. The formula agrees: $$\sin B = \tfrac{10 \cdot 0.86603}{8} = 1.08$$.

(f) 14 is longer than 10. One. $$\sin B = \tfrac{10 \cdot 0.86603}{14} = 0.61859$$, so B = 38.21°. Then $$C = 21.79°$$ and $$c = \tfrac{14 \cdot \sin 21.79°}{0.86603} = 6.00$$.

**Check.** The quadratic of Step 6 counts the same. For (b) it is $$c^2 - 15.32\,c + 36 = 0$$, because $$2 \cdot 10 \cdot \cos 40° = 15.32$$ and $$100 - 64 = 36$$. The sum of its roots must be 15.32 and their product 36: $$12.42 + 2.90 = 15.32$$ and $$12.42 \cdot 2.90 = 36.0$$. In (f) the triangle is the 3, 5, 7 triangle of Step 5, doubled: 6, 10 and 14, with 120° facing the longest side.

**Answer:** (a) None. (b) Two: B = 53.46°, C = 86.54°, c = 12.42, or B = 126.54°, C = 13.46°, c = 2.90. (c) One: B = 40°, C = 100°, c = 15.32. (d) One: B = 25.37°, C = 114.63°, c = 21.21. (e) None. (f) One: B = 38.21°, C = 21.79°, c = 6.00.

</details>

**4.** Areas.

- (a) Two sides of 7 and 10 enclose an angle of 30°. Find the area.
- (b) Two sides of 6 and 9 enclose an angle of 150°. Find the area.
- (c) The sides are 13, 14 and 15. Find the area.
- (d) Two sides are 5 and 8. What is the largest area that the triangle can have? For which angles between them is the area 10, and how long is the third side then?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac12 \cdot 7 \cdot 10 \cdot \sin 30° = 35 \cdot 0.5 = 17.5$$.

(b) $$\sin 150° = \sin 30° = 0.5$$, so the area is $$\tfrac12 \cdot 6 \cdot 9 \cdot 0.5 = 13.5$$.

(c) First an angle. The angle between the sides 13 and 14 faces the 15:

$$\cos C = \frac{169 + 196 - 225}{2 \cdot 13 \cdot 14} = \frac{140}{364} = \frac{5}{13}$$

Then $$\sin C = \sqrt{1 - \tfrac{25}{169}} = \tfrac{12}{13}$$, and the area is $$\tfrac12 \cdot 13 \cdot 14 \cdot \tfrac{12}{13} = 84$$.

(d) The area is $$\tfrac12 \cdot 5 \cdot 8 \cdot \sin C = 20\,\sin C$$. It is largest at 90°, where it is 20. It is 10 when $$\sin C = 0.5$$, so at 30° and at 150°. The third side is then

$$\begin{aligned} \sqrt{89 - 80\cos 30°} &= \sqrt{89 - 69.28} = 4.44 \\[4pt] \sqrt{89 - 80\cos 150°} &= \sqrt{89 + 69.28} = 12.58 \end{aligned}$$

**Check.** The two third sides of (d) are in the hinge table of Step 4, at 30° and at 150°. For (c), the height on the side 14 is $$13 \cdot \tfrac{12}{13} = 12$$, and $$\tfrac12 \cdot 14 \cdot 12 = 84$$.

**Answer:** (a) 17.5. (b) 13.5. (c) 84. (d) 20, at 90°. The area is 10 at 30°, with the third side 4.44, and at 150°, with the third side 12.58.

</details>

**5.** Do not solve these. For each one, name the first move, and say how many triangles fit.

- (a) a = 9, b = 12, c = 15
- (b) A = 35°, B = 65°, C = 80°
- (c) a = 20, B = 48°, C = 77°
- (d) b = 6, c = 11, A = 115°
- (e) a = 7, b = 9, A = 50°
- (f) a = 9, b = 7, A = 50°
- (g) a = 3, b = 4, c = 8
- (h) a = 5, b = 9, A = 40°

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Three sides: the law of cosines for an angle. One triangle. It has a right angle, because $$81 + 144 = 225$$.

(b) Three angles: nothing can be solved. The shape is fixed and the size is free, so endlessly many triangles fit.

(c) One side and two angles: the third angle is $$180° - 48° - 77° = 55°$$, and then the law of sines with the pair a and A. One triangle.

(d) The angle A lies between the sides b and c: the law of cosines for a. One triangle.

(e) The angle A faces the side a, and it is not between the two sides. Compare a with the height $$9 \cdot \sin 50° = 6.89$$ and with b = 9. Since 7 lies between them, two triangles fit. The first move is the law of sines for B, with both candidates, or the quadratic for c.

(f) The same kind of data, but now the side that faces the known angle is the longer one. One triangle.

(g) Three sides, but $$3 + 4 = 7$$ is less than 8. No triangle.

(h) The height is $$9 \cdot \sin 40° = 5.79$$, and a = 5 is shorter. No triangle.

**Check.** Every answer follows from the table of Step 8 and the table of Step 6. Look again at (e) and (f): the same three numbers, with a and b exchanged, give two triangles in one case and one in the other. What matters is which side faces the known angle.

**Answer:** (a) Law of cosines, one. (b) Nothing, endlessly many. (c) Third angle and law of sines, one. (d) Law of cosines, one. (e) Law of sines or the quadratic, two. (f) Law of sines, one. (g) None. (h) None.

</details>

### In the wild

**6.** A surveyor wants the height of a hilltop above a level plain. From a point P the top is seen 21° above the horizontal. The surveyor walks 500 m straight towards the hill, to a point Q, and from there the top is seen 35° above the horizontal.

{% include figure.html name="tri-summit" caption="Two sights at one top, from two places 500 m apart in a line with the hill. The triangle of P, Q and the top has no right angle." %}

- (a) Find the three angles of the triangle of P, Q and the top.
- (b) Find the distance from Q to the top, and then the height of the top above the plain.
- (c) Lesson 6.2 solved this kind of problem with two tangents and an equation. Do it that way, and compare.
- (d) Each angle is good to 0.1°. Work out the height for the readings 21.1° and 34.9°, and for 20.9° and 35.1°. Which angle of the triangle is the weak one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The angle at P is 21°. At Q, the line back to P and the level line towards the hill make a straight angle, so the angle of the triangle at Q is $$180° - 35° = 145°$$. That leaves $$180° - 21° - 145° = 14°$$ at the top.

(b) The side PQ = 500 m faces the 14° at the top. The side from Q to the top faces the 21° at P:

$$\frac{500 \cdot \sin 21°}{\sin 14°} = \frac{500 \cdot 0.35837}{0.24192} = 740.7 \text{ m}$$

That side is the hypotenuse of a right triangle with the angle 35° at Q, and the height faces that angle:

$$740.7 \cdot \sin 35° = 740.7 \cdot 0.57358 = 425 \text{ m}$$

(c) With x for the level distance from Q to the point below the top: $$h = x\,\tan 35°$$ and $$h = (x + 500)\,\tan 21°$$. So $$\tfrac{h}{\tan 21°} - \tfrac{h}{\tan 35°} = 500$$, and

$$h = \frac{500}{2.6051 - 1.4281} = \frac{500}{1.1770} = 425 \text{ m}$$

The same height. The law of sines needed no unknown and no equation.

(d) With 21.1° and 34.9° the angle at the top is $$34.9° - 21.1° = 13.8°$$:

$$\begin{aligned} &\frac{500 \cdot \sin 21.1°}{\sin 13.8°} = 754.6 \text{ m} \\[4pt] &\text{and}\quad 754.6 \cdot 0.57215 = 432 \text{ m} \end{aligned}$$

With 20.9° and 35.1° it is 14.2°:

$$\begin{aligned} &\frac{500 \cdot \sin 20.9°}{\sin 14.2°} = 727.1 \text{ m} \\[4pt] &\text{and}\quad 727.1 \cdot 0.57501 = 418 \text{ m} \end{aligned}$$

A tenth of a degree moves the height by 7 m either way. The weak angle is the 14° at the top. It is the small difference of two readings, and the distance is divided by its sine.

**Check.** The angle at the top is the difference of the two readings, $$35° - 21° = 14°$$. That is no accident: the outside angle of a triangle at Q, 35°, is the sum of the two inside angles that do not touch it. A longer walk would help. It makes the two readings differ more, and the triangle less thin.

**Answer:** (a) 21° at P, 145° at Q and 14° at the top. (b) 740.7 m, and the height is 425 m. (c) 425 m again. (d) 432 m and 418 m. The weak angle is the 14° at the top.

</details>

**7.** A light aircraft is to fly 400 km in a straight line from A to B. A wrongly set compass takes it 10° to the left of that line. After 150 km the pilot notices.

{% include figure.html name="tri-course" caption="The planned course from A to B, and the flown one, 10° off. At P the pilot turns towards B." %}

- (a) How far is it from there to B?
- (b) Through which angle must the pilot turn to head straight for B?
- (c) How much longer than planned is the whole flight?
- (d) A student finds the angle of the triangle at the aircraft with the law of sines, and the calculator shows 15.89°. What is that angle really? And why is 15.89° still the turn that the pilot needs?

<details class="check" markdown="1">
<summary>Solution</summary>

Call the place of the aircraft P. In the triangle of A, P and B the sides AB = 400 km and AP = 150 km enclose the angle 10° at A.

(a) By the law of cosines:

$$\begin{aligned} PB^2 &= 400^2 + 150^2 - 2 \cdot 400 \cdot 150 \cdot \cos 10° \\[4pt] &= 160000 + 22500 - 120000 \cdot 0.98481 \\[4pt] &= 182500 - 118177 = 64323 \end{aligned}$$

So PB = 253.62 km, or 253.6 km to one decimal. The angles below need the finer value.

(b) Find the angle at B first. It faces the shortest side, 150 km, so it is acute, and the arcsine is safe:

$$\sin B = \frac{150 \cdot \sin 10°}{253.62} = \frac{150 \cdot 0.17365}{253.62} = 0.10270$$

So B = 5.89°, and the angle of the triangle at P is $$180° - 10° - 5.89° = 164.11°$$. The aircraft is flying along the line from A through P. To point at B it must turn by the outside angle at P:

$$180° - 164.11° = 15.89°$$

to the right.

(c) $$150 + 253.62 - 400 = 3.62$$ km, so 3.6 km. Less than 1% of the trip.

(d) The angle of the triangle at P is 164.11°. It faces the longest side, 400 km, and it is obtuse: $$400^2 = 160000$$ is far more than $$150^2 + 253.62^2 = 86823$$. The law of sines gives $$\sin P = \tfrac{400 \cdot 0.17365}{253.62} = 0.27387$$, and the calculator turns that into the acute angle with this sine, 15.89°. The angle with the same sine in the obtuse range is $$180° - 15.89° = 164.11°$$. The turn is the outside angle, $$180° - 164.11°$$, so the two mistakes of the student cancel. The number is right, and the reasoning is not. In the next problem it may not cancel.

**Check.** The outside angle at P must be the sum of the two inside angles that do not touch it: $$10° + 5.89° = 15.89°$$. And the distance of (a) must lie between $$400 - 150 = 250$$ and $$400 + 150 = 550$$. It lies close to 250, because the triangle is nearly flat.

**Answer:** (a) 253.6 km. (b) 15.89° to the right. (c) 3.6 km. (d) 164.11°. The calculator gave the outside angle, which is the turn.

</details>

**8.** Two mobile phone masts stand 5.0 km apart. Put the first at the origin and the second at the point (5.0, 0). From the travel time of radio signals the network knows that a phone is 3.2 km from the first mast and 4.1 km from the second.

{% include figure.html name="tri-phone" caption="Each distance puts the phone on a circle round a mast. Two circles cross at two points, mirror images across the line of the masts. A third mast decides." %}

- (a) Find the angle at the first mast, between the line to the second mast and the line to the phone.
- (b) Find the coordinates of the phone. There are two answers.
- (c) A third mast at (2.0, 4.0) measures 1.4 km to the phone. Which of the two points is it?
- (d) For another phone the two masts measure 1.5 km and 3.0 km. What does the formula of (a) give, and what does that mean?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Three sides are known: 5.0, 3.2 and 4.1. The angle at the first mast lies between the sides 5.0 and 3.2 and faces the 4.1:

$$\begin{aligned} \cos &= \frac{5.0^2 + 3.2^2 - 4.1^2}{2 \cdot 5.0 \cdot 3.2} \\[4pt] &= \frac{25 + 10.24 - 16.81}{32} = \frac{18.43}{32} \\[4pt] &= 0.57594 \end{aligned}$$

The angle is 54.83°.

(b) The phone is 3.2 km from the origin, in the direction 54.83° above or below the x-axis. Its x-coordinate needs only the cosine, which is already there:

$$x = 3.2 \cdot 0.57594 = 1.843$$

Its y-coordinate follows from Pythagoras: $$y = \pm\sqrt{3.2^2 - 1.843^2} = \pm\sqrt{6.843} = \pm 2.616$$. So the phone is at (1.843, 2.616) or at (1.843, −2.616).

(c) From (2.0, 4.0) to the upper point:

$$\begin{aligned} &\sqrt{(2.0 - 1.843)^2 + (4.0 - 2.616)^2} \\[4pt] &\quad = \sqrt{0.0246 + 1.9155} = 1.39 \text{ km} \end{aligned}$$

To the lower point it is $$\sqrt{0.0246 + 6.616^2} = 6.62$$ km. The measured 1.4 km fits the upper point, (1.843, 2.616).

(d) $$\cos = \tfrac{25 + 2.25 - 9}{2 \cdot 5.0 \cdot 1.5} = \tfrac{18.25}{15} = 1.22$$. No angle has that cosine. The distances 1.5 km and 3.0 km add up to 4.5 km, less than the 5.0 km between the masts, so the two circles do not meet. At least one of the measurements is wrong. A real system does not stop there. It looks for the point that fits all its measurements as well as possible.

**Check.** Put the upper point back: its distance from the second mast must be 4.1 km. $$\sqrt{(5.0 - 1.843)^2 + 2.616^2} = \sqrt{9.967 + 6.843} = 4.10$$. Three sides fix a triangle, as Step 1 said, but not on which side of the base it lies. That is the same mirror image as in Example 3.

**Answer:** (a) 54.83°. (b) (1.843, 2.616) or (1.843, −2.616). (c) The upper one. (d) A cosine of 1.22: the circles do not meet, so a measurement is wrong.

</details>

**9.** A pilot wants to travel due north. The aircraft flies at 180 km/h through the air. The air itself moves: a wind of 40 km/h blows towards the azimuth 60°. So in one hour the aircraft moves 180 km in the direction of its nose, and the air carries it 40 km towards 60°. The two moves together must end due north of the start.

{% include figure.html name="tri-wind" caption="One hour of flight. The aircraft moves 180 km through the air, in the direction of its nose, and the air carries it 40 km towards the azimuth 60°. The two moves together must lead due north." %}

- (a) In the triangle of these three moves, which parts are known?
- (b) How many degrees to the west of north must the nose point?
- (c) How far north does the aircraft get in one hour?
- (d) How many triangles fit the data, and how do you know without computing?
- (e) What does the formula say for a storm of 200 km/h that blows due east, and what does that mean?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Call the start O, the end of the move through the air P, and the end of the hour Q. The side OP is 180 km, and the side PQ is 40 km. The side OQ points due north, and its length is not known. At Q two directions are known. The way back to O points due south, at the azimuth 180°. The way back to P points against the wind, at $$60° + 180° = 240°$$. So the angle at Q is $$240° - 180° = 60°$$. It faces the side OP.

(b) The angle at O, between north and the nose, faces the 40 km:

$$\sin O = \frac{40 \cdot \sin 60°}{180} = \frac{40 \cdot 0.86603}{180} = 0.19245$$

So the nose must point 11.10° to the west of north.

(c) The angle at P is $$180° - 60° - 11.10° = 108.90°$$, and the side OQ faces it:

$$\begin{aligned} OQ &= \frac{180 \cdot \sin 108.90°}{\sin 60°} \\[4pt] &= \frac{180 \cdot 0.94609}{0.86603} \\[4pt] &= 196.6 \text{ km} \end{aligned}$$

The aircraft covers 196.6 km over the ground in an hour, more than its 180 km/h through the air, because the wind pushes partly from behind.

(d) One. Two sides and an angle that is not between them are known, which is the case of Step 6. But the known angle faces the longer of the two known sides, 180 against 40. The second candidate for the angle at O, $$180° - 11.10° = 168.90°$$, leaves no room next to 60°.

(e) A wind due east makes the angle at Q $$270° - 180° = 90°$$, and $$\sin O = \tfrac{200 \cdot 1}{180} = 1.11$$. No angle has that sine, so no triangle exists. The storm is faster than the aircraft. Wherever the nose points, the aircraft is carried to the east, and it cannot hold a track due north.

**Check.** Split both moves into a part towards north and a part towards east. North: $$180 \cdot \cos 11.10° + 40 \cdot \cos 60° = 176.63 + 20 = 196.63$$. East: the wind carries the aircraft $$40 \cdot \sin 60° = 34.64$$ km to the east, and the nose takes it $$180 \cdot \sin 11.10° = 34.65$$ km to the west. They cancel, up to rounding, as they must.

**Answer:** (a) The sides 180 km and 40 km, and the angle 60° that faces the 180 km. (b) 11.10°. (c) 196.6 km. (d) One, because the known angle faces the longer known side. (e) A sine of 1.11: no heading holds the track.

</details>

**10.** A robot judges distances with two cameras that sit side by side, 12 cm apart. For an object in front of it, each camera measures the angle between the line that joins the cameras and its own line of sight to the object.

{% include figure.html name="tri-stereo" caption="Two cameras and one object. The lines of sight meet at the object under a small angle, and that angle shrinks as the object moves away. The picture is not to scale." %}

- (a) Both cameras measure 86.57°. How far is the object from each camera?
- (b) Both measure 89.66°. How far is the object?
- (c) Each angle can be wrong by 0.05°, which is about one pixel of the camera. Work out the distance again for (a) and for (b) with both angles 0.05° larger, and with both 0.05° smaller.
- (d) The second object is about ten times as far as the first. By about what factor has the error grown?
- (e) What could the designer of the robot change?

<details class="check" markdown="1">
<summary>Solution</summary>

The triangle has the base 0.12 m and two equal angles at the cameras. The angle at the object is 180° minus twice the measured angle, and it faces the base.

(a) The angle at the object is $$180° - 2 \cdot 86.57° = 6.86°$$:

$$\frac{0.12 \cdot \sin 86.57°}{\sin 6.86°} = \frac{0.12 \cdot 0.99821}{0.11944} = 1.003 \text{ m}$$

(b) The angle at the object is $$180° - 2 \cdot 89.66° = 0.68°$$:

$$\frac{0.12 \cdot \sin 89.66°}{\sin 0.68°} = \frac{0.12 \cdot 0.99998}{0.011868} = 10.11 \text{ m}$$

(c) For (a) the angle at the object becomes 6.76° or 6.96°:

$$\begin{aligned} \frac{0.12 \cdot \sin 86.62°}{\sin 6.76°} &= 1.018 \text{ m} \\[4pt] \frac{0.12 \cdot \sin 86.52°}{\sin 6.96°} &= 0.988 \text{ m} \end{aligned}$$

For (b) it becomes 0.58° or 0.78°:

$$\begin{aligned} \frac{0.12 \cdot \sin 89.71°}{\sin 0.58°} &= 11.85 \text{ m} \\[4pt] \frac{0.12 \cdot \sin 89.61°}{\sin 0.78°} &= 8.81 \text{ m} \end{aligned}$$

(d) Near 1 m the distance is known to about 1.5 cm either way. Near 10 m it is known to about 1.5 m. The object is ten times as far, and the error is about a hundred times as large.

(e) Move the cameras further apart, or measure the angles more finely, with more pixels. A wider base makes the angle at the object larger. This is why a pair of cameras a few centimetres apart is good for objects within arm's reach and poor across a hall.

**Check.** The factor of a hundred has a reason. The angle at the object is small, and a small angle is nearly its base divided by the distance (lesson 6.1). Ten times the distance makes that angle a tenth as large: 6.86° against 0.68°. The error of 0.1° in it stays the same, so it is ten times as large a part of the angle. And a tenfold part of a tenfold distance is a hundredfold length.

**Answer:** (a) 1.003 m. (b) 10.11 m. (c) From 0.988 m to 1.018 m, and from 8.81 m to 11.85 m. (d) About a hundred. (e) A wider base, or finer angles.

</details>

### Stretch

**11.** Each of these four solutions has one mistake. Find it, say how it could have been noticed, and give the right result.

- (a) "a = 9, b = 10, A = 30°. $$\sin B = \tfrac{10 \cdot 0.5}{9} = 0.5556$$, so B = 33.75°. Then C = 116.25° and c = 16.14. That is the triangle."
- (b) "Two sides of 5 and 8 enclose 120°. $$c^2 = 25 + 64 - 2 \cdot 5 \cdot 8 \cdot 0.5 = 49$$, so c = 7."
- (c) "A = 50°, B = 60°, c = 10. $$a = \tfrac{10 \cdot \sin 50°}{\sin 60°} = 8.85$$."
- (d) "a = 5, b = 8 and the angle between them is C = 25°. The law of cosines gives c = 4.0615. Then $$\sin B = \tfrac{8 \cdot \sin 25°}{4.0615} = 0.83244$$, so B = 56.35° and A = 98.65°."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The second triangle is missing. The side a = 9 faces the known angle and lies between the height, $$10 \cdot \sin 30° = 5$$, and b = 10, so two triangles fit. The second has $$B = 180° - 33.75° = 146.25°$$, $$C = 180° - 30° - 146.25° = 3.75°$$ and $$c = \tfrac{9 \cdot \sin 3.75°}{0.5} = 1.18$$. *How to notice:* the moment an arcsine gives an angle of a triangle, ask for the second candidate and test it.

(b) The sign. $$\cos 120° = -0.5$$, so the last term is added: $$c^2 = 89 + 40 = 129$$ and c = 11.36. *How to notice:* an obtuse angle must give more than Pythagoras, $$\sqrt{89} = 9.43$$. And 7 is the answer for 60°, as problem 2 showed.

(c) The wrong pair. The side c = 10 lies between the angles A and B, and it faces C, which is $$180° - 50° - 60° = 70°$$. So $$a = \tfrac{10 \cdot \sin 50°}{\sin 70°} = \tfrac{10 \cdot 0.76604}{0.93969} = 8.15$$. *How to notice:* in a sketch the side of 10 touches both given angles, so it faces neither of them.

(d) The angle B faces the longest side, 8, so it is the one that may be obtuse, and here it is: $$8^2 = 64$$ is more than $$5^2 + 4.0615^2 = 41.5$$. The right value is $$B = 180° - 56.35° = 123.65°$$, and then $$A = 180° - 25° - 123.65° = 31.35°$$. *How to notice:* in the wrong answer the largest angle, 98.65°, faces the side 5, which is not the longest. The law of sines for A gives the proof: $$\sin A = \tfrac{5 \cdot \sin 25°}{4.0615} = 0.52027$$, so A = 31.35°, and it must be acute because it faces a shorter side.

**Check.** Each right result passes the tests of Step 8. In (a) both triangles have angle sums of 180°, and in the second the sides 1.18, 9 and 10 face 3.75°, 30° and 146.25°, in the same order. In (d): 4.0615, 5 and 8 face 25°, 31.35° and 123.65°.

**Answer:** (a) A second triangle exists, with B = 146.25°, C = 3.75° and c = 1.18. (b) c = 11.36. (c) a = 8.15. (d) B = 123.65° and A = 31.35°.

</details>

**12.** A formula named after Heron of Alexandria, who lived about two thousand years ago, gives the area of a triangle from its three sides, with no angle in it. With s for half of the perimeter, $$s = \tfrac12(a + b + c)$$:

$$\text{area} = \sqrt{s\,(s - a)(s - b)(s - c)}$$

- (a) Use it for the sides 13, 14 and 15, and compare with problem 4.
- (b) A plot of land is a triangle. A tape gives its sides as 48.0 m, 61.0 m and 73.0 m. Find its area.
- (c) What does the formula give for the sides 3, 4 and 7, and for 3, 4 and 8? What does that mean?
- (d) Derive the formula. Start from $$\text{area} = \tfrac12\,ab\,\sin C$$ and $$\cos C = \tfrac{a^2 + b^2 - c^2}{2ab}$$, and use $$\sin^2 C = (1 - \cos C)(1 + \cos C)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$s = \tfrac12(13 + 14 + 15) = 21$$, and the area is $$\sqrt{21 \cdot 8 \cdot 7 \cdot 6} = \sqrt{7056} = 84$$, as in problem 4.

(b) $$s = \tfrac12(48 + 61 + 73) = 91$$, and

$$\text{area} = \sqrt{91 \cdot 43 \cdot 30 \cdot 18} = \sqrt{2113020} = 1453.6 \text{ m}^2$$

(c) For 3, 4 and 7: s = 7, and the factor $$s - c$$ is 0, so the area is 0. The two short sides together are exactly as long as the third, and the triangle is squashed flat into a line. For 3, 4 and 8: s = 7.5, and $$s - c = -0.5$$. The product under the root is negative, and there is no triangle. The formula holds the rule of Step 1 inside it: the longest side must be shorter than the other two together.

(d) Square the area formula and replace the squared sine:

$$\begin{aligned} \text{area}^2 &= \tfrac14\,a^2b^2\,\sin^2 C \\[4pt] &= \tfrac14\,a^2b^2\,(1 + \cos C)(1 - \cos C) \end{aligned}$$

Put the law of cosines into each bracket and bring it to one fraction. Each numerator turns out to be a difference of two squares:

$$\begin{aligned} 1 + \cos C &= \frac{2ab + a^2 + b^2 - c^2}{2ab} = \frac{(a + b)^2 - c^2}{2ab} \\[4pt] &= \frac{(a + b + c)(a + b - c)}{2ab} \\[8pt] 1 - \cos C &= \frac{2ab - a^2 - b^2 + c^2}{2ab} = \frac{c^2 - (a - b)^2}{2ab} \\[4pt] &= \frac{(c + a - b)(c - a + b)}{2ab} \end{aligned}$$

Multiply. The two denominators together are $$4a^2b^2$$, which cancels the $$a^2b^2$$ in front and leaves 16 below:

$$\begin{aligned} &\text{area}^2 = \tfrac{1}{16}\,(a + b + c)(a + b - c) \\[4pt] &\qquad \cdot (a - b + c)(-a + b + c) \end{aligned}$$

Now bring in s. The first factor is $$2s$$. The second is $$a + b + c - 2c = 2(s - c)$$, and in the same way the others are $$2(s - b)$$ and $$2(s - a)$$. The four twos make 16 and cancel:

$$\text{area}^2 = s\,(s - a)(s - b)(s - c)$$

**Check.** Do (b) the long way. The angle that faces the 73 has

$$\cos C = \frac{48^2 + 61^2 - 73^2}{2 \cdot 48 \cdot 61} = \frac{696}{5856} = 0.11885$$

so $$\sin C = \sqrt{1 - 0.11885^2} = 0.99291$$, and the area is $$\tfrac12 \cdot 48 \cdot 61 \cdot 0.99291 = 1453.6$$ m². The same.

**Answer:** (a) 84. (b) 1453.6 m². (c) 0, a triangle squashed flat, and a negative number under the root, no triangle. (d) See the solution.

</details>

**13.** Every triangle has exactly one circle through its three corners. The centre O of that circle is equally far from all three corners, and that distance is the radius R.

{% include figure.html name="tri-circle" caption="The circle through the corners. The lines from the centre to the corners cut the triangle into three triangles with two equal sides each. The angle at the centre over the side a is twice the angle A." %}

- (a) Take a triangle with three acute angles, so that O lies inside it. Join O to the three corners. Show that the angle at O between the lines to B and to C is twice the angle A of the triangle.
- (b) Show that $$a = 2R\,\sin A$$. So the common value of the three ratios in the law of sines is the diameter of this circle.
- (c) A road engineer wants the radius of an old curve. Three stakes are driven into the centre line of the road. From the first to the second it is 40.0 m, from the second to the third 40.0 m, and from the first to the third 78.0 m. Find the radius of the curve.
- (d) Show that the area of a triangle is $$\tfrac{abc}{4R}$$, and test it on the stakes.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The lines OA, OB and OC all have the length R. So each of the three small triangles has two equal sides, and with them two equal angles at its base. Call these base angles x in the triangle OAB, y in OBC, and z in OCA. Then the angles of the large triangle are

$$A = x + z \qquad B = x + y \qquad C = y + z$$

They add up to 180°, so $$2x + 2y + 2z = 180°$$ and $$x + y + z = 90°$$. In the small triangle OBC the angle at O is what the two base angles leave:

$$180° - 2y = 2\,(90° - y) = 2\,(x + z) = 2A$$

(b) Drop the perpendicular from O onto the side BC. The triangle OBC has two equal sides, so the perpendicular cuts it into two equal right triangles. Each has the hypotenuse R, the angle A at O, which is half of 2A, and half of the side a facing that angle. So

$$\frac{a}{2} = R\,\sin A \quad\text{and}\quad \frac{a}{\sin A} = 2R$$

(c) The three stakes are the corners of a triangle, and the curve is the circle through them. The angle at the second stake faces the 78.0 m:

$$\cos = \frac{40^2 + 40^2 - 78^2}{2 \cdot 40 \cdot 40} = \frac{-2884}{3200} = -0.90125$$

That is 154.32°, and its sine is 0.4333. So

$$R = \frac{78.0}{2 \cdot 0.4333} = 90.0 \text{ m}$$

This triangle has an obtuse angle, and (a) asked for acute ones. The result holds all the same. When A is obtuse, O lies on the other side of BC, and y is taken away where it was added before: $$B = x - y$$ and $$C = z - y$$. The sum of 180° then gives $$x + z = 90° + y$$, so the angle at O is $$180° - 2y = 360° - 2A$$. Half of it is $$180° - A$$, and that has the same sine as A. So $$\tfrac{a}{2} = R\,\sin A$$ stays true. The check below confirms the number in another way.

(d) By Step 7 the area is $$\tfrac12\,bc\,\sin A$$, and by (b) $$\sin A = \tfrac{a}{2R}$$. So the area is $$\tfrac12\,bc \cdot \tfrac{a}{2R} = \tfrac{abc}{4R}$$. For the stakes: $$\tfrac{40 \cdot 40 \cdot 78}{4 \cdot 90.0} = 346.7$$ m².

**Check.** The stakes make a triangle with two equal sides, so the middle stake lies on the line of symmetry. Half of the long side is 39 m, and the middle stake is $$\sqrt{40^2 - 39^2} = \sqrt{79} = 8.888$$ m away from that side. The area is then $$\tfrac12 \cdot 78 \cdot 8.888 = 346.6$$ m², which agrees with (d). And the centre lies on the same line of symmetry, R behind the middle stake. Pythagoras in the right triangle of the centre, the middle of the long side and the first stake gives $$R^2 = 39^2 + (R - 8.888)^2$$, so $$R = \tfrac{39^2 + 79}{2 \cdot 8.888} = \tfrac{1600}{17.776} = 90.0$$ m.

**Answer:** (a) and (b) See the solution. (c) 90.0 m. (d) $$\tfrac{abc}{4R}$$, and 346.7 m² for the stakes.

</details>

## In a paper

D. Niculescu and B. Nath, "Ad Hoc Positioning System (APS) Using AoA", 2003. It was presented at the IEEE conference INFOCOM in that year, and it is read here in the version that Rutgers University published as a technical report.

Picture a few hundred small radio devices that have been scattered over a field, perhaps dropped from an aircraft, to measure something there. Each can talk only to the few devices near it. A small part of them, called landmarks, know where they are, for example from a satellite receiver. The others know nothing about their position. What each device can do is sense the direction from which a neighbour's signal arrives. The paper calls this the angle of arrival, AoA. Its question is whether every device can find its position from such angles alone, with no distance measured anywhere.

The key step is to pass on a direction. Suppose the devices B and C already know in which direction a far landmark L lies. Their neighbour A cannot hear L. The paper says:

> If B and C are neighbors of each other, then A has the possibility to find all the angles in triangles ∆ABC and ∆BCL.

From those angles, it goes on, A can find the angle between its lines to C and to L, and with it the direction of L. The paper leaves the working out to the reader. With this lesson you can do it.

{% include figure.html name="tri-forward" caption="The step from the paper. A, B and C hear each other and measure the angles between their neighbours. B and C also know the direction of the landmark L. Every angle is known, and no length." %}

Take these readings. A sees its two neighbours 50° apart. B sees A and C 70° apart, and C and L 80° apart. C sees A and B 60° apart, and B and L 75° apart.

Start with a check that the paper itself asks for: the three angles of the triangle ABC are 50°, 70° and 60°, and they add up to 180°. In the triangle BCL the angles at B and C are 80° and 75°, so the angle at L is 25°.

No length is known. But three angles fix the shape of a triangle, and a direction depends on the shape only. So choose a unit: let the side BC be 1. The law of sines then gives one more side in each triangle, measured in that unit:

$$\begin{aligned} AC &= \frac{\sin 70°}{\sin 50°} = \frac{0.93969}{0.76604} = 1.227 \\[4pt] CL &= \frac{\sin 80°}{\sin 25°} = \frac{0.98481}{0.42262} = 2.330 \end{aligned}$$

Now look at the triangle ACL. A and L lie on different sides of the line BC, so its angle at C is the sum of the two angles that C measured, $$60° + 75° = 135°$$. So two sides and the angle between them are known, and the law of cosines gives the third side:

$$\begin{aligned} AL^2 &= 1.227^2 + 2.330^2 - 2 \cdot 1.227 \cdot 2.330 \cdot \cos 135° \\[4pt] &= 1.5055 + 5.4289 + 4.0431 = 10.9775 \end{aligned}$$

So AL = 3.313. The angle at A faces the side CL, which is not the longest side, so the arcsine is safe:

$$\begin{aligned} \sin(\text{at } A) &= \frac{2.330 \cdot \sin 135°}{3.313} \\[4pt] &= \frac{2.330 \cdot 0.70711}{3.313} \\[4pt] &= 0.4973 \end{aligned}$$

The angle is 29.82°. Device A now knows that L lies 29.82° from C, on the side of B, and it can pass that on to its own neighbours. Two laws of sines, one law of cosines and one more law of sines have carried a direction one step further into the field. The unit cancelled: had the side BC been 3 m or 300 m, the angle would be the same.

The paper is frank about the price. Every reading has an error, and every step passes errors on. Among its remedies it lists the

> verification of sum of angles for triangles, avoiding inference based on small angles or on degenerate triangles

and it adds:

> The next key observation is that small angles are more error prone than large angles. It is preferable to deal with equilateral triangles than with triangles that have two very acute angles and one obtuse angle.

That is Step 9 of this lesson. You can test it on the step above. Let the two readings at the landmark's side be wrong by one degree, in opposite directions: B reads 81° and C reads 74°. The same chain of four formulas then gives 30.53° in place of 29.82°. An error of 1° in two readings has become 0.7° in the direction. Now move the landmark so that the triangle BCL is flat, with the angles 10° and 8° at B and C and 162° at L. The true direction comes out as 27.15°, and with the readings 11° and 7° as 29.98°. The same two errors now do 2.8° of damage, four times as much. The program below repeats this experiment.

The paper's rule for which triangles to trust is an angle threshold. Its simulations ran with a threshold of 0.35, an angle in radians, which it gives as about 20°. By lesson 6.1 that is $$0.35 \cdot \tfrac{180°}{\pi} = 20.05°$$. It is the same order of size as the warning of Step 9.

Once a device has directions to several landmarks, it still needs its position. Here the paper uses a fact from problem 13:

> If for example a node knows the angle to a pair of landmarks, it may infer that its position is somewhere on the circle determined by the angle and the position of the two landmarks

Problem 13 gives the size of that circle. If two landmarks are 100 m apart, and a device sees them 40° apart, the device lies on a circle through both landmarks with the radius $$\tfrac{100}{2 \sin 40°} = 77.8$$ m. A third landmark gives more such circles, and the device is where they meet. The lookout towers of the opening found a fire from two known places and two directions. Here a device finds itself from known places and the angles between them, which is the same triangle seen from the other side.

## In code

Optional. Nothing later depends on it.

```python
"""Any triangle: every triangle that fits two sides and one angle."""
import math


def triangles(a, b, angle_a):
    """Each (B, C, c) that fits the sides a, b and the angle A that faces a."""
    ratio = b * math.sin(math.radians(angle_a)) / a
    if ratio > 1 + 1e-9:
        return []
    first = math.degrees(math.asin(min(ratio, 1.0)))
    candidates = [first]
    if 180 - 2 * first > 1e-4:
        candidates.append(180 - first)
    scale = a / math.sin(math.radians(angle_a))
    found = []
    for angle_b in candidates:
        angle_c = 180 - angle_a - angle_b
        if angle_c > 0:
            c = scale * math.sin(math.radians(angle_c))
            found.append((angle_b, angle_c, c))
    return found


if __name__ == "__main__":
    for a in (4, 5, 6, 12):
        fits = triangles(a, 10, 30)
        print(f"a = {a}: {len(fits)}")
        for angle_b, angle_c, c in fits:
            print(f"  B = {angle_b:6.2f}  C = {angle_c:6.2f}  c = {c:5.2f}")
```

```text
a = 4: 0
a = 5: 1
  B =  90.00  C =  60.00  c =  8.66
a = 6: 2
  B =  56.44  C =  93.56  c = 11.98
  B = 123.56  C =  26.44  c =  5.34
a = 12: 1
  B =  24.62  C = 125.38  c = 19.57
```

The function is Step 6 in code. It takes the calculator's angle and its partner, 180° minus that angle, and keeps each one that leaves room for a third angle. Two lines in it are there because a computer does not calculate exactly. For a = 5 the ratio should be exactly 1, but it comes out as 0.9999999999999998, and the arcsine of that is 89.9999988° and not 90°. Near 90° the arcsine is very sensitive: a difference in the sixteenth digit of the sine moves the angle in its sixth decimal. Without the test for candidates that are nearly equal, the program would report two triangles that differ by two millionths of a degree. The tolerance in the first test does the same job for a ratio that lands a hair above 1.

**Your turn.** Write the step from the paper as a function. It takes the four readings: the angle at A between B and C, the angle at B between A and C, the angle at B between C and L, and the angle at C between B and L. It returns the angle at A between C and L. Check it with the numbers of the paper section, and then repeat the experiment with the errors of one degree, for the well-shaped triangle and for the flat one.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def sin(degrees):
    return math.sin(math.radians(degrees))


def cos(degrees):
    return math.cos(math.radians(degrees))


def forward(bac, abc, cbl, bcl):
    """The angle at A between C and L, from four angles between neighbours."""
    acb = 180 - bac - abc
    blc = 180 - cbl - bcl
    ac = sin(abc) / sin(bac)       # with the side BC as the unit
    cl = sin(cbl) / sin(blc)
    acl = acb + bcl
    # L seen from A, with the x-axis along the line from A to C
    x = ac - cl * cos(acl)
    y = cl * sin(acl)
    return math.degrees(math.atan2(y, x))


for name, at_b, at_c in (("well-shaped", 80, 75), ("flat", 10, 8)):
    true = forward(50, 70, at_b, at_c)
    off = forward(50, 70, at_b + 1, at_c - 1)
    print(f"{name:12s} {true:6.2f} {off:6.2f} {off - true:5.2f}")
```

```text
well-shaped   29.82  30.53  0.71
flat          27.15  29.98  2.83
```

The first number of each row is the direction from true readings, and the second is the direction from the readings with errors. The third column is the damage: 0.71° in the well-shaped triangle and 2.83° in the flat one. The function uses `atan2` for the last angle, and not an arcsine, so it stays right even when that angle is obtuse.

</details>
