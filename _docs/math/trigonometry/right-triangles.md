---
title: "Right Triangles"
description: "Sine, cosine and tangent as the three ratios that belong to an angle of a right triangle. You learn to pick the ratio that links what you know to what you want, to find a height or a distance that no tape can reach, to go back from a ratio to the angle, and to say how far a small error in the angle spoils the answer."
level: Intermediate
time: 130 min
math: true
prereqs:
  - /math/trigonometry/angles-and-radians/
  - /math/algebra-refresher/fractions-ratios-percentages/
  - /math/functions/inverse-functions/
next:
  - /math/trigonometry/the-unit-circle/
---

## The problem

A tall spruce stands 19 m from a house. It has to come down, and the owner wants to know one thing first: if it fell towards the house, would it reach it?

Nobody can hold a tape to the top of a tree. What can be measured from the ground is a distance and an angle. The owner walks 25.0 m away from the trunk on level ground and points a phone at the top. Its level meter shows that the line to the top rises 37° above the horizontal. The phone is held at eye height, 1.6 m above the ground.

The first way to an answer is a drawing to scale. Take 1 cm for 2 m. Draw a base of 12.5 cm, put a right angle at one end and an angle of 37° at the other, and measure where the two lines meet: 9.4 cm up. That is 18.8 m, and with the 1.6 m of eye height the tree is 20.4 m tall. It would reach the house.

{% include figure.html name="rt-tree" caption="The tree, the house and the line of sight. The distance on the ground and the angle are measured. The height above eye level is wanted." %}

The drawing gave the answer, and it has two weaknesses. It took ten minutes with ruler and protractor, and tomorrow there is another tree, 31 m away and seen at 29°, which needs a new drawing. And it is only as good as the pencil. For the 3° at which a road climbs or an aircraft comes in to land, the height in the drawing is a twentieth of the base, and a pencil line is too thick to read it.

Now look at what happens when the same angle is drawn in different sizes.

| Base in the drawing, cm | 5 | 10 | 12.5 |
| --- | --- | --- | --- |
| Height in the drawing, cm | 3.77 | 7.54 | 9.42 |
| Height divided by base | 0.754 | 0.754 | 0.754 |

The height divided by the base comes out the same every time. The number 0.754 does not belong to any one drawing. It belongs to the angle 37°. If somebody had drawn every angle once, with great care, and had written the number down, nobody would have to draw again: the height would be the distance times the number from the list.

**Which numbers belong to an angle of a right triangle, and how do you work with them?**

## Building the idea

### Step 1: Same angle, same shape

A triangle with one angle of 90° is a **right triangle**. Its three angles add up to 180°, like those of every triangle, so the other two add up to 90°. If one of them is 37°, the other is 53°, and there is no choice left.

So all right triangles with an angle of 37° have the same three angles. They have the same shape and differ only in size: each is an enlargement of any other, as on a copier. Lesson 6.1 used this for circles. An enlargement multiplies every length by the same factor, and so it leaves every ratio of two lengths as it was.

{% include figure.html name="rt-similar" caption="Three right triangles with the same angle of 37°. Each height is 0.754 times its base." %}

This is the whole foundation of the lesson. **In a right triangle, the ratio of any two sides depends only on the angle.** The size of the triangle cancels.

### Step 2: Names for the three sides

To speak about the ratios, the sides need names. Pick one of the two smaller angles and call it θ. The names are given from the point of view of that angle.

- The **hypotenuse** is the side across from the right angle. It is always the longest side.
- The **opposite** side is the one across from θ. It does not touch θ.
- The **adjacent** side is the one that runs from θ to the right angle. It touches θ and is not the hypotenuse.

{% include figure.html name="rt-names" caption="The same triangle, seen from each of its two smaller angles. The hypotenuse keeps its name. The other two sides swap theirs." %}

The names depend on the angle you chose. Seen from the other small angle, opposite and adjacent change places. In the tree problem the angle is at the eye, the height above eye level is the opposite side, and the distance on the ground is the adjacent side.

### Step 3: Three ratios

Three sides give three useful ratios, and each has a name.

$$\begin{aligned} &\sin\theta = \frac{\text{opposite}}{\text{hypotenuse}} \\[4pt] &\cos\theta = \frac{\text{adjacent}}{\text{hypotenuse}} \\[4pt] &\tan\theta = \frac{\text{opposite}}{\text{adjacent}} \end{aligned}$$

They are read **sine**, **cosine** and **tangent**. Each is a function in the sense of Stage 3: an angle goes in, a number comes out. The brackets around the input are usually left out, so $$\sin\theta$$ means $$\sin(\theta)$$.

Take the triangle with the sides 3, 4 and 5. It is a right triangle, because $$3^2 + 4^2 = 5^2$$. For the angle across from the side 3:

$$\begin{aligned} &\sin\theta = \frac{3}{5} = 0.6 \\[4pt] &\cos\theta = \frac{4}{5} = 0.8 \\[4pt] &\tan\theta = \frac{3}{4} = 0.75 \end{aligned}$$

The number that the opening found by drawing, 0.754, is the tangent of 37°: height by base, opposite by adjacent.

Here is the list that the opening wished for, in steps of 10°.

| Angle | 10° | 20° | 30° | 40° | 50° | 60° | 70° | 80° |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sin | 0.174 | 0.342 | 0.500 | 0.643 | 0.766 | 0.866 | 0.940 | 0.985 |
| cos | 0.985 | 0.940 | 0.866 | 0.766 | 0.643 | 0.500 | 0.342 | 0.174 |
| tan | 0.176 | 0.364 | 0.577 | 0.839 | 1.192 | 1.732 | 2.747 | 5.671 |

For most of history such lists were books. The astronomer Ptolemy put a table of this kind into his book on the heavens in the second century, and later tables took their makers decades of hand calculation. Today the list is inside every calculator, behind the keys sin, cos and tan. Stage 11 shows how the numbers are computed. Until then think of them as measured numbers, as if each one came from a very careful drawing.

One thing must be set before the first key is pressed. A calculator can take its angles in degrees or in radians, and it does not ask which you mean. Test it: the sine of 30° must come out as 0.5. If the display shows −0.988, the calculator has taken 30 as radians.

### Step 4: A side times a ratio

Each definition is an equation with three quantities: two sides and the angle. Know two of them, and the third follows.

The tree: the angle is 37°, the adjacent side is 25.0 m, and the opposite side is wanted. The ratio that links opposite and adjacent is the tangent.

$$\begin{aligned} &\tan 37^\circ = \frac{h}{25.0} \\[4pt] &\text{so}\quad h = 25.0 \cdot \tan 37^\circ = 25.0 \cdot 0.7536 \\[4pt] &\quad = 18.84 \text{ m} \end{aligned}$$

With the eye height the tree is $$18.84 + 1.6 = 20.4$$ m tall, as in the drawing, and the next tree takes one line more.

The choice of the ratio is the only decision. Ask which two sides are in play, the one you know and the one you want, and take the ratio that holds those two.

| In play | Ratio |
| --- | --- |
| opposite and hypotenuse | sine |
| adjacent and hypotenuse | cosine |
| opposite and adjacent | tangent |

There is a second way to read sine and cosine, and it is the one that stays useful for the rest of the track. Walk 100 m up a straight path that rises at 10°. The path is the hypotenuse.

$$\begin{aligned} &\text{up: } 100 \cdot \sin 10^\circ = 17.4 \text{ m} \\[4pt] &\text{forward: } 100 \cdot \cos 10^\circ = 98.5 \text{ m} \end{aligned}$$

The sine is the share of a slanted length that goes across the direction you measure the angle from. The cosine is the share that goes along it. A slanted length times the cosine gives its shadow on the ground when the light comes from straight above.

### Step 5: Three angles with exact values

For three angles the ratios can be found without measuring, from two shapes that everybody can draw.

Cut a square of side 1 along its diagonal. Each half is a right triangle with two angles of 45°. By Pythagoras' theorem the diagonal is $$\sqrt{1^2 + 1^2} = \sqrt 2$$.

Cut a triangle with three equal sides of length 2 from the top to the middle of its base. Each half is a right triangle with the angles 30° and 60°. Its hypotenuse is 2, its short side is 1, and its height is $$\sqrt{2^2 - 1^2} = \sqrt 3$$.

{% include figure.html name="rt-special" caption="Half a square and half a triangle with equal sides. From these two the exact ratios for 45°, 30° and 60° can be read off." %}

| Angle | sin | cos | tan |
| --- | --- | --- | --- |
| 30° | 1/2 = 0.5 | √3/2 ≈ 0.866 | 1/√3 ≈ 0.577 |
| 45° | 1/√2 ≈ 0.707 | 1/√2 ≈ 0.707 | 1 |
| 60° | √3/2 ≈ 0.866 | 1/2 = 0.5 | √3 ≈ 1.732 |

These are worth knowing, because they serve as a check on everything else. A ladder that leans at 60° reaches up 0.866 of its length. A slope of 45° rises as much as it goes forward. If a calculation says that the sine of some angle near 30° is 0.9, something has gone wrong.

### Step 6: How the ratios change with the angle

Keep the hypotenuse at the length 1 and let the angle grow. Then the opposite side is the sine itself and the adjacent side is the cosine itself.

{% include figure.html name="rt-unit" caption="Right triangles with the hypotenuse 1, for 20°, 45° and 70°. The upright side is the sine and the level side is the cosine. As the angle grows, the sine grows and the cosine shrinks." %}

Four things can be read from the picture and from the table of Step 3.

**Sine and cosine stay between 0 and 1.** A side of a right triangle is never longer than the hypotenuse. The sine climbs from 0 towards 1 as the angle goes from 0° towards 90°, and the cosine falls from 1 towards 0.

**The cosine is the sine of the other angle.** The table shows it: the row of cosines is the row of sines read backwards. The reason is in Step 2. The other small angle of the triangle is $$90^\circ - \theta$$, and what is adjacent for θ is opposite for it.

$$\cos\theta = \sin(90^\circ - \theta)$$

That is where the name comes from. The angle $$90^\circ - \theta$$ is called the complement of θ, and "cosine" is short for "sine of the complement".

**The tangent has no upper limit.** It is 1 at 45°, where both short sides are equal. Beyond that the opposite side outgrows the adjacent one: $$\tan 80^\circ = 5.67$$, $$\tan 89^\circ = 57.3$$ and $$\tan 89.9^\circ = 573$$.

**None of them grows in proportion to the angle.** Twice the angle does not give twice the sine: $$\sin 60^\circ = 0.866$$ is not twice $$\sin 30^\circ = 0.5$$.

### Step 7: From a ratio back to the angle

Often the sides are known and the angle is wanted. A ramp for wheelchairs may rise at most 1 unit for every 12 units of length along the ground, by the building rules of several countries. Which angle is that?

The two sides are opposite and adjacent, so the ratio is the tangent: $$\tan\theta = \tfrac{1}{12} = 0.0833$$. Now the question runs backwards: which angle has the tangent 0.0833? Lesson 3.5 called this the inverse function. Each of the three ratios climbs or falls steadily between 0° and 90°, so each ratio belongs to exactly one angle there, and the inverse exists. Calculators write it with a raised −1.

$$\theta = \tan^{-1}(0.0833) = 4.76^\circ$$

The same key exists for the other two: $$\sin^{-1}$$ and $$\cos^{-1}$$. The raised −1 means "inverse function" here, as in lesson 3.5. It does not mean "one divided by". Lesson 6.6 takes these inverse functions beyond the right triangle.

The slope of a road is given in per cent, and that is the tangent times 100. A sign with 10% means a rise of 10 m on 100 m along the ground, an angle of $$\tan^{-1}(0.10) = 5.71^\circ$$. A slope of 100% is 45°. It is not a vertical wall.

For the ramp there is a shortcut from lesson 6.1. The angle is small, so the rise is nearly an arc, and rise by distance is nearly the angle in radians: $$\tfrac{1}{12}$$ rad is 4.77°. For small angles the tangent, the sine and the angle in radians are almost the same number. Lesson 6.14 says how small is small enough.

### Step 8: How much a small error in the angle costs

A phone measures an angle to about one degree. How much does that matter? For the tree, try the angles on both sides.

| Angle | 36° | 37° | 38° |
| --- | --- | --- | --- |
| Height of the tree in m | 19.8 | 20.4 | 21.1 |

One degree more adds 0.69 m, which is 3.7% of the height above the eye, and one degree less takes away about as much. All three values are above 19 m, so the answer to the owner stands: the tree can reach the house.

That 3.7% is not a fixed price. It depends on the angle at which you look.

| Angle | 5° | 20° | 45° | 70° | 85° |
| --- | --- | --- | --- | --- | --- |
| Change of the tangent for 1° more | 20.1% | 5.5% | 3.6% | 5.7% | 25.1% |

At a flat angle the tangent is small, and one degree is a large share of it. At a steep angle the tangent shoots up. In between, around 45°, the error does the least harm. People who measure trees for a living know this as a rule: stand about as far from the tree as it is tall.

## Where the formula comes from

**Why the ratios depend only on the angle.** Two right triangles with the same small angle θ have the same three angles: 90°, θ and $$90^\circ - \theta$$. Enlarge the smaller one until its hypotenuse is as long as that of the larger one. Now the two triangles agree in one side and in the angles at both of its ends, and a triangle is fixed by that. They are the same triangle. So the larger one is an enlargement of the smaller one by some factor k, and for any two sides a and b

$$\frac{k\,a}{k\,b} = \frac{a}{b}$$

**Sine and cosine are tied together.** Call the sides opposite, adjacent and hypotenuse o, a and h. Pythagoras' theorem says $$o^2 + a^2 = h^2$$. Divide by h²:

$$\begin{aligned} &\left(\frac{o}{h}\right)^2 + \left(\frac{a}{h}\right)^2 = 1 \\[4pt] &\text{so}\quad (\sin\theta)^2 + (\cos\theta)^2 = 1 \end{aligned}$$

Know one of the two, and the other follows without the angle. The squares are usually written $$\sin^2\theta$$ and $$\cos^2\theta$$.

**The tangent is sine by cosine.** Divide the two ratios, and the hypotenuse cancels:

$$\frac{\sin\theta}{\cos\theta} = \frac{o/h}{a/h} = \frac{o}{a} = \tan\theta$$

**The complement.** The angle $$90^\circ - \theta$$ sits at the other end of the hypotenuse. Its opposite side is a and its adjacent side is o. So $$\sin(90^\circ - \theta) = \tfrac{a}{h} = \cos\theta$$.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw a right triangle with the hypotenuse 1. Its upright side is the sine and its level side is the cosine, and Pythagoras' theorem ties them together. The tangent is the upright side of the triangle whose level side is 1, which is sine by cosine. For the exact values draw half a square and half a triangle with equal sides. Many people keep the three definitions with the word SOH-CAH-TOA: Sine is Opposite by Hypotenuse, Cosine is Adjacent by Hypotenuse, Tangent is Opposite by Adjacent.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: An aircraft on its way down

Most runways are approached on a straight path that slopes down at 3°. An aircraft on that path is 8.0 km from the point where it will touch down, measured along the ground. How high is it, and how far does it still have to fly?

**Asked.** The height above the runway in metres, and the length of the sloping path.

**Plan.** The path, the ground and the height make a right triangle with the angle 3° at the touchdown point. The 8.0 km on the ground are the adjacent side. The height is the opposite side, so the tangent links it to what is known. The path is the hypotenuse, so the cosine links it.

**Work.**

$$h = 8{,}000 \cdot \tan 3^\circ = 8{,}000 \cdot 0.05241 = 419 \text{ m}$$

$$\begin{aligned} &\cos 3^\circ = \frac{8{,}000}{p} \\[4pt] &\text{so}\quad p = \frac{8{,}000}{\cos 3^\circ} = \frac{8{,}000}{0.99863} = 8{,}011 \text{ m} \end{aligned}$$

**Close.** Three checks.

Small angle. In radians 3° is 0.05236, and lesson 6.1 gives the height as distance times angle: $$8{,}000 \cdot 0.05236 = 419$$ m. The same.

Pythagoras. $$\sqrt{8{,}000^2 + 419^2} = 8{,}011$$ m. The path is only 11 m longer than its shadow on the ground. At a flat angle the cosine is nearly 1.

A known rule. For one nautical mile, 1,852 m, the height is $$1{,}852 \cdot 0.05241 = 97$$ m, which is 318 feet. Pilots learn "300 feet for every nautical mile", and that is this number rounded for the head.

**Answer:** about 419 m high, with 8,011 m still to fly.

### Example 2: A chairlift, from the cable to the map

The cable of a chairlift is 1,350 m long from the lower station to the upper one, and the upper station is 420 m higher. Take the cable as a straight line. At which angle does the lift climb, and how far apart are the two stations on a map?

**Asked.** The angle of the cable against the horizontal, and the horizontal distance.

**Plan.** The cable is the hypotenuse and the height gained is the opposite side. Both are known, so the sine gives the angle. The map shows the adjacent side.

**Work.**

$$\sin\theta = \frac{420}{1{,}350} = 0.3111$$

Your move: find the angle, and then the distance on the map. Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

$$\theta = \sin^{-1}(0.3111) = 18.1^\circ$$

The adjacent side goes with the hypotenuse through the cosine.

$$d = 1{,}350 \cdot \cos 18.1^\circ = 1{,}350 \cdot 0.9505 = 1{,}283 \text{ m}$$

</details>

**Close.** Pythagoras gives the map distance without any angle: $$\sqrt{1{,}350^2 - 420^2} = 1{,}283$$ m. The two ways agree. As a slope in per cent the lift climbs $$\tfrac{420}{1{,}283} = 32.7\%$$, and the tangent of 18.1° is 0.327.

**Answer:** the lift climbs at 18.1°, and the stations are 1,283 m apart on the map.

### Example 3: Off the usual path. A mast across the river

A radio mast stands on the far side of a river. You cannot get to its foot, so the distance to it is not known. From the bank the top of the mast is seen 32° above the horizontal. You walk 50 m straight back from the river, in line with the mast, and from there the top is seen at 24°. Both angles are taken at 1.5 m above ground that is level with the foot of the mast. How tall is the mast, and how far is its foot from the bank?

The method of Step 4 needs one side, and here no side of any triangle with the mast is known. Here is the plan. There are two right triangles, one for each place, and they share the upright side h, the height of the top above the instrument. Call the unknown distance from the bank to the mast x. Write the tangent for each triangle and see what the two equations give.

{% include figure.html name="rt-two-sights" caption="Two lines of sight to the same top, from two places 50 m apart. The two right triangles share the upright side." %}

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

$$\tan 32^\circ = \frac{h}{x} \qquad\qquad \tan 24^\circ = \frac{h}{x + 50}$$

Solve each for its distance.

$$\begin{aligned} &x = \frac{h}{\tan 32^\circ} = 1.6003\,h \\[4pt] &x + 50 = \frac{h}{\tan 24^\circ} = 2.2460\,h \end{aligned}$$

Subtract the first from the second. The unknown x drops out.

$$\begin{aligned} &50 = (2.2460 - 1.6003)\,h = 0.6457\,h \\[4pt] &\text{so}\quad h = \frac{50}{0.6457} = 77.4 \text{ m} \end{aligned}$$

Then $$x = 1.6003 \cdot 77.4 = 123.9$$ m. The mast is $$77.4 + 1.5 = 78.9$$ m tall.

**Check.** From the far place the distance is $$123.9 + 50 = 173.9$$ m, and $$173.9 \cdot \tan 24^\circ = 173.9 \cdot 0.4452 = 77.4$$ m. Both triangles give the same height.

**The wrong turn.** The 50 m are the one length in the problem, and the pull is strong to use them as a side: "$$h = 50 \cdot \tan 32^\circ = 31$$ m." But the 50 m are not a side of either right triangle. They are the difference of two sides. A second wrong turn is to take the average of the two angles and hope.

*How to notice:* before you use a length, say which triangle it is a side of, and which side. If you cannot, it is not ready to be used.

The same steps with letters, for the angles α at the near place and β at the far place and the step s between them, give

$$h = \frac{s}{\dfrac{1}{\tan\beta} - \dfrac{1}{\tan\alpha}}$$

Surveyors measured mountains this way for centuries, because nobody can stand at the point straight under a summit.

**Answer:** the mast is 78.9 m tall, and its foot is 123.9 m from the bank.

</details>

## What people get wrong

- **The calculator in the wrong mode.** It gives $$\sin 30 = -0.988$$ and nobody asked it to. *How to notice:* test $$\sin 30^\circ = 0.5$$ before the first real calculation.
- **Opposite and adjacent mixed up.** The names depend on the angle that you are working from. *How to notice:* find the hypotenuse first, across from the right angle. Of the two sides that are left, the opposite one does not touch your angle.
- **$$\sin^{-1}$$ read as one divided by the sine.** $$\sin^{-1}(0.5)$$ is the angle 30°. One divided by $$\sin 30^\circ$$ is the number 2. *How to notice:* the inverse takes a ratio and gives an angle, so its answer has a degree sign.
- **The ratios used in a triangle without a right angle.** Opposite by hypotenuse means nothing when there is no hypotenuse. *How to notice:* mark the right angle in your sketch before you write a ratio. Lesson 6.10 deals with all other triangles.
- **"Twice the angle, twice the height."** The tangent of 40° is 0.839, and twice the tangent of 20° is 0.728. *How to notice:* the table of Step 3. Only for small angles do the ratios grow nearly in step with the angle.
- **A slope in per cent taken for an angle.** A road of 100% rises at 45°. *How to notice:* per cent is the tangent times 100, and the tangent of 45° is 1.
- **A sine or a cosine above 1.** It cannot happen. *How to notice:* if it comes out of your work, a short side has been taken for the hypotenuse.
- **The height of the instrument forgotten.** The triangle starts at the eye, not at the ground. *How to notice:* ask where the level line of your angle is.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** A triangle has the sides 8, 15 and 17.

- (a) Show that it is a right triangle.
- (b) Give the sine, the cosine and the tangent of the angle across from the side 8.
- (c) Find that angle, and the other small angle.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$8^2 + 15^2 = 64 + 225 = 289 = 17^2$$. The side 17 is the hypotenuse.

(b) For this angle the opposite side is 8 and the adjacent side is 15.

$$\begin{aligned} &\sin\theta = \frac{8}{17} = 0.471 \\[4pt] &\cos\theta = \frac{15}{17} = 0.882 \\[4pt] &\tan\theta = \frac{8}{15} = 0.533 \end{aligned}$$

(c) $$\theta = \tan^{-1}(0.533) = 28.1^\circ$$. The other angle is $$90^\circ - 28.1^\circ = 61.9^\circ$$.

**Check.** $$0.471^2 + 0.882^2 = 0.222 + 0.778 = 1.000$$. The smaller angle is across from the shorter side, as it must be.

**Answer:** (b) 0.471, 0.882 and 0.533. (c) 28.1° and 61.9°.

</details>

**2.** Find the two missing sides of each right triangle. One of the four cannot be done.

- (a) Hypotenuse 12, one angle 35°
- (b) One angle 62°, and the side adjacent to it is 7.5
- (c) One angle 18°, and the side opposite to it is 4.2
- (d) Angles 40° and 50°

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Opposite: $$12 \cdot \sin 35^\circ = 12 \cdot 0.5736 = 6.88$$. Adjacent: $$12 \cdot \cos 35^\circ = 12 \cdot 0.8192 = 9.83$$.

(b) Opposite: $$7.5 \cdot \tan 62^\circ = 7.5 \cdot 1.8807 = 14.11$$. Hypotenuse: $$\tfrac{7.5}{\cos 62^\circ} = \tfrac{7.5}{0.46947} = 15.98$$.

(c) Hypotenuse: $$\tfrac{4.2}{\sin 18^\circ} = \tfrac{4.2}{0.3090} = 13.59$$. Adjacent: $$\tfrac{4.2}{\tan 18^\circ} = \tfrac{4.2}{0.3249} = 12.93$$.

(d) It cannot be decided. The angles fix the shape of the triangle and say nothing about its size. Every enlargement has the same angles. The ratios of the sides are known, $$\sin 40^\circ = 0.643$$ and so on, but no length is.

**Check.** Pythagoras on each: (a) $$6.88^2 + 9.83^2 = 144.0$$, and 12² is 144. (b) $$7.5^2 + 14.11^2 = 255.3$$, and 15.98² is 255.4. (c) $$4.2^2 + 12.93^2 = 184.8$$, and 13.59² is 184.7.

**Answer:** (a) 6.88 and 9.83. (b) 14.11 and 15.98. (c) 13.59 and 12.93. (d) Not enough is given: at least one side is needed.

</details>

**3.** Without a calculator, from the two shapes of Step 5.

- (a) How high is a triangle with three sides of length 10?
- (b) A ramp 8 m long rises at 30°. How high is its upper end?
- (c) Work out $$\sin 60^\circ \cdot \cos 30^\circ + \cos 60^\circ \cdot \sin 30^\circ$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The height cuts the triangle into two halves with the angles 30° and 60° and the hypotenuse 10. The height is across from 60°: $$10 \cdot \sin 60^\circ = 10 \cdot \tfrac{\sqrt 3}{2} = 5\sqrt 3 \approx 8.66$$.

(b) $$8 \cdot \sin 30^\circ = 8 \cdot \tfrac{1}{2} = 4$$ m.

(c) $$\tfrac{\sqrt 3}{2} \cdot \tfrac{\sqrt 3}{2} + \tfrac{1}{2} \cdot \tfrac{1}{2} = \tfrac{3}{4} + \tfrac{1}{4} = 1$$.

**Check.** (a) Pythagoras: $$5^2 + 8.66^2 = 25 + 75 = 100 = 10^2$$. (c) The result is $$\sin^2 60^\circ + \cos^2 60^\circ$$, because $$\cos 30^\circ = \sin 60^\circ$$ and $$\sin 30^\circ = \cos 60^\circ$$, and that sum is always 1.

**Answer:** (a) 5√3 ≈ 8.66. (b) 4 m. (c) 1.

</details>

**4.** One ratio gives the others. No angle is to be found.

- (a) An angle of a right triangle has the sine 0.6. What are its cosine and its tangent?
- (b) An angle of a right triangle has the tangent 2.4. What are its sine and its cosine?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\cos^2\theta = 1 - 0.6^2 = 0.64$$, so $$\cos\theta = 0.8$$. Then $$\tan\theta = \tfrac{0.6}{0.8} = 0.75$$. It is the triangle 3, 4, 5.

(b) Draw a triangle that has this tangent: opposite 2.4 and adjacent 1, or better, opposite 12 and adjacent 5. Its hypotenuse is $$\sqrt{12^2 + 5^2} = \sqrt{169} = 13$$. So $$\sin\theta = \tfrac{12}{13} = 0.923$$ and $$\cos\theta = \tfrac{5}{13} = 0.385$$.

**Check.** (b) $$\tfrac{0.923}{0.385} = 2.40$$, and $$0.923^2 + 0.385^2 = 1.000$$.

**Answer:** (a) 0.8 and 0.75. (b) 12/13 ≈ 0.923 and 5/13 ≈ 0.385.

</details>

### In the wild

**5.** A ramp for wheelchairs may rise at most 1 in 12, measured along the ground (Step 7).

- (a) A door is 0.76 m above the street. How long is the shortest ramp, on the ground and along its surface?
- (b) The loading ramp of a van is 2.0 m long and reaches a floor 0.55 m high. What is its angle, and its slope in per cent? How many times steeper is it than the rule allows?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the ground: $$12 \cdot 0.76 = 9.12$$ m. Along the surface, by Pythagoras: $$\sqrt{9.12^2 + 0.76^2} = 9.15$$ m.

(b) The 2.0 m are the hypotenuse and the 0.55 m the opposite side: $$\sin\theta = \tfrac{0.55}{2.0} = 0.275$$, so $$\theta = 16.0^\circ$$. The slope is the rise by the length on the ground. That length is $$\sqrt{2.0^2 - 0.55^2} = 1.92$$ m, so the slope is $$\tfrac{0.55}{1.92} = 0.286$$, which is 28.6%. The rule allows $$\tfrac{1}{12} = 8.3\%$$, so the van ramp is 3.4 times as steep.

**Check.** (a) With the angle of Step 7, taken to one more digit: $$\tfrac{0.76}{\sin 4.764^\circ} = \tfrac{0.76}{0.08305} = 9.15$$ m. (b) The slope is also the tangent of the angle. To one more digit the angle is 15.96°, and $$\tan 15.96^\circ = 0.286$$.

**Answer:** (a) 9.12 m on the ground and 9.15 m along the ramp. (b) 16.0°, 28.6%, about 3.4 times too steep for a wheelchair.

</details>

**6.** A safety rule for ladders says: put the foot of the ladder one quarter of the ladder's length away from the wall.

- (a) Which angle does the ladder then make with the ground?
- (b) How high does a ladder of 6.0 m reach when it is set by the rule?
- (c) Somebody sets the same ladder with its foot 2.4 m from the wall. What is the angle now, and how high does the ladder reach?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The ladder is the hypotenuse, and the distance to the wall is adjacent to the angle at the ground: $$\cos\theta = \tfrac{1}{4}$$, so $$\theta = \cos^{-1}(0.25) = 75.5^\circ$$.

(b) $$6.0 \cdot \sin 75.5^\circ = 6.0 \cdot 0.968 = 5.81$$ m.

(c) $$\cos\theta = \tfrac{2.4}{6.0} = 0.4$$, so $$\theta = 66.4^\circ$$. The ladder reaches $$6.0 \cdot \sin 66.4^\circ = 6.0 \cdot 0.916 = 5.50$$ m.

**Check.** Pythagoras: (b) $$\sqrt{6.0^2 - 1.5^2} = 5.81$$ m. (c) $$\sqrt{6.0^2 - 2.4^2} = 5.50$$ m. Moving the foot out by 0.9 m costs only 31 cm of height, and it makes the ladder much more likely to slide.

**Answer:** (a) 75.5°. (b) 5.81 m. (c) 66.4° and 5.50 m.

</details>

**7.** A road sign warns of a slope of 12% for the next 2.5 km. The 2.5 km are measured along the road.

- (a) At which angle does the road climb?
- (b) How much height does it gain?
- (c) A quick calculation says "12% of 2.5 km is 300 m". How far off is it, and why is it so close?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Per cent is the tangent times 100: $$\theta = \tan^{-1}(0.12) = 6.84^\circ$$.

(b) The road is the hypotenuse. With one more digit of the angle: $$2{,}500 \cdot \sin 6.843^\circ = 2{,}500 \cdot 0.11915 = 297.9$$ m.

(c) It is 2.1 m too much, which is 0.7%. The quick way multiplies the hypotenuse by the tangent, and the right way multiplies it by the sine. At 6.84° the two differ very little: 0.1200 against 0.1191. On the ground the road covers $$2{,}500 \cdot \cos 6.843^\circ = 2{,}482$$ m, and 12% of that is the 297.9 m.

**Check.** $$\tfrac{297.9}{2{,}482} = 0.120$$. The slope comes back.

**Answer:** (a) 6.84°. (b) 297.9 m. (c) 0.7% too much, because for a small angle the sine and the tangent are nearly equal.

</details>

**8.** Rows of solar panels stand on a flat roof. Each panel is 1.7 m long from its lower edge to its upper edge and is tilted at 30° to the roof. At noon in midwinter the Sun stands 18° above the horizon at this place.

{% include figure.html name="rt-solar" caption="Two rows of panels and the midwinter Sun. The shadow of the upper edge must end before the next row begins." %}

- (a) How high is the upper edge of a panel above the roof, and how much roof does the panel cover?
- (b) How long is the shadow behind the upper edge at that moment?
- (c) How far apart must the lower edges of two rows be, so that no row shades the next at noon in midwinter?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The panel is the hypotenuse. Height: $$1.7 \cdot \sin 30^\circ = 0.85$$ m. Covered roof: $$1.7 \cdot \cos 30^\circ = 1.47$$ m.

(b) The ray past the upper edge, the height 0.85 m and the shadow on the roof make a right triangle with the angle 18° at the tip of the shadow. The height is opposite and the shadow is adjacent: $$\tfrac{0.85}{\tan 18^\circ} = \tfrac{0.85}{0.3249} = 2.62$$ m.

(c) $$1.47 + 2.62 = 4.09$$ m.

**Check.** (b) At 45° a shadow is as long as the thing is high. At 18° the Sun is much lower, so the shadow must be much longer than 0.85 m. It is about three times as long, and $$\tfrac{1}{\tan 18^\circ} = 3.08$$.

**Answer:** (a) 0.85 m high, covering 1.47 m of roof. (b) 2.62 m. (c) 4.09 m from lower edge to lower edge.

</details>

**9.** The bell tower of Pisa is about 56 m tall, measured along its own axis, and it leans at 3.97° from the vertical.

- (a) How far is the top out of line with the foot?
- (b) How much lower is the top than it would be if the tower stood straight?
- (c) Why is one of the two answers so much smaller than the other?

<details class="check" markdown="1">
<summary>Solution</summary>

The axis of the tower is the hypotenuse of a right triangle. The angle 3.97° is between the axis and the vertical.

(a) The sideways shift is opposite to that angle: $$56 \cdot \sin 3.97^\circ = 56 \cdot 0.0692 = 3.88$$ m, nearly four metres.

(b) The height of the top is adjacent to the angle: $$56 \cdot \cos 3.97^\circ = 56 \cdot 0.9976 = 55.87$$ m. That is 13 cm less than 56 m.

(c) Near 0° the sine grows in step with the angle, and the cosine stays almost at 1. Look at the table of Step 3: from 0° to 10° the sine goes from 0 to 0.174, and the cosine only from 1 to 0.985. A small lean moves the top far sideways and hardly lowers it.

**Check.** Pythagoras: $$3.88^2 + 55.87^2 = 3{,}136.5$$, and 56² is 3,136.

**Answer:** (a) 3.88 m. (b) 13 cm. (c) For a small angle the sine is about the angle in radians, and the cosine is nearly 1.

</details>

**10.** The lamp of a lighthouse is 40 m above the sea. From a ship that sails straight towards it, the lamp is seen 3.2° above the horizon. One minute later it is seen at 5.1°. Take the eye of the observer to be at sea level.

- (a) How far was the ship from the lighthouse at each of the two moments?
- (b) How fast is the ship? Give the speed in m/s and in knots. One knot is 0.5144 m/s.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The height 40 m is opposite to the angle, and the distance is adjacent: $$d = \tfrac{40}{\tan\theta}$$.

$$\begin{aligned} d_1 &= \frac{40}{\tan 3.2^\circ} = \frac{40}{0.05591} = 715 \text{ m} \\[4pt] d_2 &= \frac{40}{\tan 5.1^\circ} = \frac{40}{0.08925} = 448 \text{ m} \end{aligned}$$

(b) In 60 s the ship has covered $$715 - 448 = 267$$ m. That is 4.45 m/s, and $$\tfrac{4.45}{0.5144} = 8.7$$ knots.

**Check.** This is Example 3 with the unknown the other way round: there the height was wanted and the step was known. Put the numbers into its formula: $$\tfrac{267}{17.89 - 11.20} = 39.9$$ m, the height of the lamp to the rounding.

**Answer:** (a) 715 m and 448 m. (b) 4.45 m/s, about 8.7 knots.

</details>

**11.** How far away is the horizon? The Earth is a ball of radius 6,371 km. An eye at the height h above the sea sees the sea up to the point where its line of sight just touches the ball. A line that touches a circle meets the radius to the touching point at a right angle.

{% include figure.html name="rt-horizon" caption="The line of sight to the horizon touches the Earth and meets the radius there at a right angle. The height is drawn far too large." %}

- (a) Find the right triangle, and find the distance to the horizon for the lamp of a lighthouse 30 m above the sea.
- (b) A ship has its lookout 20 m above the sea. From how far away can the lookout first see the lamp?
- (c) The horizon lies a little below the level line of the eye. By which angle, for the lamp at 30 m?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The corners of the triangle are the centre of the Earth, the eye and the touching point. The right angle is at the touching point. The hypotenuse runs from the centre to the eye and is $$R + h$$ long. One short side is the radius R, and the other is the distance d to the horizon.

$$d = \sqrt{(R + h)^2 - R^2} = \sqrt{2\,R\,h + h^2}$$

With $$R = 6{,}371{,}000$$ m and $$h = 30$$ m: $$d = \sqrt{382{,}260{,}900} = 19{,}551$$ m, about 19.6 km.

(b) For 20 m: $$d = \sqrt{2 \cdot 6{,}371{,}000 \cdot 20 + 400} = 15{,}964$$ m. The lookout sees the lamp when the two lines of sight touch the sea at the same point, so the distances add: $$19.55 + 15.96 = 35.5$$ km.

(c) The angle at the centre of the Earth, between the two radii to the eye and to the touching point, has the cosine $$\tfrac{R}{R + h}$$. The line of sight has turned down from the level by the same angle, because the level line and the line of sight are at right angles to those two radii.

$$\begin{aligned} &\cos\theta = \frac{6{,}371{,}000}{6{,}371{,}030} = 0.9999953 \\[4pt] &\text{so}\quad \theta = 0.176^\circ \end{aligned}$$

That is about 10.5 minutes of arc.

**Check.** (c) With lesson 6.1: the arc from the point under the eye to the horizon is nearly d, so the angle at the centre is $$\tfrac{19.55}{6{,}371} = 0.00307$$ rad, which is 0.176°. The same.

**Answer:** (a) 19.6 km. (b) 35.5 km. (c) 0.176°, about a sixth of a degree.

</details>

### Stretch

**12.** Find the mistake. A flagpole stands 12 m from where a pupil measures, and its top is seen 35° above the horizontal, from ground level. The pupil writes: "The height is $$12 \cdot \sin 35^\circ = 6.9$$ m."

- (a) What is wrong?
- (b) What is the height?
- (c) Which quick check would have raised a doubt?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sine goes with the hypotenuse. The 12 m are measured along the ground, so they are the adjacent side. The pupil has worked out the height of a pole whose top is 12 m from the eye along the line of sight.

(b) Opposite and adjacent are in play, so the tangent is the ratio: $$12 \cdot \tan 35^\circ = 12 \cdot 0.7002 = 8.4$$ m.

(c) At 45° the height would equal the distance, 12 m. At 30° it would be $$12 \cdot 0.577 = 6.9$$ m. So at 35° the height must lie between 6.9 m and 12 m, and clearly above the lower end. The value 6.9 m belongs to 30°.

**Check.** The line of sight is $$\tfrac{12}{\cos 35^\circ} = 14.65$$ m long, and $$14.65 \cdot \sin 35^\circ = 8.4$$ m. The sine gives the right height when it is given the right hypotenuse.

**Answer:** (a) The 12 m were taken for the hypotenuse. (b) 8.4 m. (c) The height has to be between the values for 30° and 45°.

</details>

**13.** About a thousand years ago the scholar al-Biruni measured the Earth from the top of a single hill. He found the height of the hill above the plain, about 321.5 m in today's units as the measurement is reported, and from its top he measured how far the horizon of the plain lay below the level line: 34 minutes of arc.

- (a) Use the triangle of problem 11 to show that $$R = \dfrac{h \cdot \cos\theta}{1 - \cos\theta}$$.
- (b) What radius do his two numbers give? The value of today is 6,371 km.
- (c) Repeat the calculation for 33 and for 35 minutes of arc. What does one minute of arc do to the result?
- (d) Compare with Eratosthenes in lesson 6.1, whose angle was 7.2°. Why is his method far less touchy?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From problem 11(c): $$\cos\theta = \tfrac{R}{R + h}$$. Multiply by $$R + h$$ and collect the terms with R.

$$\begin{aligned} &R\,\cos\theta + h\,\cos\theta = R \\[4pt] &\text{so}\quad h\,\cos\theta = R\,(1 - \cos\theta) \end{aligned}$$

Divide by $$1 - \cos\theta$$.

(b) 34 minutes of arc are $$\tfrac{34}{60} = 0.5667^\circ$$. The cosine is needed to many digits, because it is so close to 1.

$$\cos\theta = 0.99995109 \qquad 1 - \cos\theta = 0.00004891$$

$$R = \frac{321.5 \cdot 0.99995}{0.00004891} = 6{,}573{,}000 \text{ m}$$

That is 6,573 km, 3.2% above the value of today.

(c)

| Angle | 33′ | 34′ | 35′ |
| --- | --- | --- | --- |
| 1 − cos θ | 0.00004607 | 0.00004891 | 0.00005183 |
| R in km | 6,978 | 6,573 | 6,203 |

One minute of arc, a sixtieth of a degree, moves the result by about 6%. An instrument of his time that could be carried up a hill could hardly be read to one minute.

(d) There are two reasons. First, his angle is tiny. One minute of arc is 3% of 34 minutes. Second, that error counts twice. The distance to the horizon is close to $$R\,\theta$$ by lesson 6.1, and close to $$\sqrt{2\,R\,h}$$ by problem 11. Set the two equal, square both sides and solve for R:

$$R \approx \frac{2\,h}{\theta^2}$$

The angle is squared, so 3% in the angle becomes 6% in the radius. (That $$1 - \cos\theta$$ is a difference of two nearly equal numbers is a separate trouble. It costs digits on the calculator, as in lesson 5.11, and more digits cure it. No calculator cures an error of the instrument.) Eratosthenes divides a distance by an angle of 7.2°, and the angle is not squared. An error of one minute of arc changes 7.2° by one part in 432, and his result by the same 0.2%.

The radius that has come down to us from al-Biruni's own calculation is within one per cent of the value of today. Historians warn that so close a result owes something to luck, and part (c) shows why.

**Check.** (b) By lesson 6.1 the distance to the horizon is close to $$R\,\theta$$, and by problem 11 it is close to $$\sqrt{2\,R\,h}$$. With $$R = 6{,}573$$ km and $$\theta = 0.009890$$ rad the first is 65.0 km. The second is $$\sqrt{2 \cdot 6{,}573 \cdot 0.3215} = 65.0$$ km. They agree.

**Answer:** (b) 6,573 km. (c) 6,978 km and 6,203 km: about 6% for each minute of arc. (d) One minute is a large part of so small an angle, and the angle enters squared. Eratosthenes divides by a plain angle that is 13 times as large.

</details>

## In a paper

Aristarchus of Samos, "On the Sizes and Distances of the Sun and Moon", third century BC. English translation by T. L. Heath in "Aristarchus of Samos, the Ancient Copernicus", Oxford, 1913.

This short book is the first known attempt to measure a distance in the solar system, and it is built on one right triangle. When the Moon is seen exactly half lit, the line from the Moon to the Sun meets the line from the Moon to the Earth at a right angle. So Sun, Moon and Earth are the corners of a right triangle with its right angle at the Moon. An observer on the Earth can measure the angle between the Moon and the Sun in the sky, and that is the angle of the triangle at the Earth. Aristarchus states it as one of his starting points:

> when the Moon appears to us halved, its distance from the Sun is then less than a quadrant by one-thirtieth of a quadrant.

A quadrant is a quarter turn, 90°. A thirtieth of it is 3°, so his angle is 87°. From it he proves that the Sun is more than 18 times and less than 20 times as far away as the Moon.

{% include figure.html name="rt-aristarchus" caption="The triangle of Aristarchus at half Moon. The right angle is at the Moon. The angle at the Earth is drawn here much smaller than 87°, or the Sun would not fit on the page." %}

With this lesson the proof is one line. For the angle at the Earth, the distance to the Moon is the adjacent side and the distance to the Sun is the hypotenuse.

$$\cos 87^\circ = \frac{\text{Earth to Moon}}{\text{Earth to Sun}} = 0.0523$$

Turn the fraction over.

$$\frac{\text{Earth to Sun}}{\text{Earth to Moon}} = \frac{1}{0.0523} = 19.1$$

That lies between 18 and 20. Aristarchus had no table of cosines. He trapped the ratio between two bounds with pure geometry, which in today's words is the statement that $$\sin 3^\circ = 0.0523$$ lies between $$\tfrac{1}{20} = 0.05$$ and $$\tfrac{1}{18} = 0.0556$$.

His geometry was right, and his result was wrong by a factor of 20. The Sun is about 149.6 million km away and the Moon 384,400 km, a ratio of 389. Run the triangle backwards to see what angle that needs:

$$\begin{aligned} &\cos\theta = \frac{384{,}400}{149{,}600{,}000} = 0.00257 \\[4pt] &\text{so}\quad \theta = 89.85^\circ \end{aligned}$$

The true angle is 89.85°, and he took 87°. An error of under 3° in the angle became a factor of 20 in the distance. Step 8 saw this coming: near 90° these ratios run away, and the answer follows every small error of the angle.

The angle could not have been measured much better with the eye. The Moon gains a full turn on the Sun in 29.53 days, which is 0.51° an hour. The true half Moon comes 0.15° before the quarter turn, which is 17 minutes of time. The 3° of Aristarchus are 5.9 hours. To get the distance right, he would have had to say to within minutes when the Moon was exactly half lit. The method was sound and the measurement was beyond reach, and the book states its starting points so plainly that later readers could see which one to improve.

## In code

Optional. Nothing later depends on it.

```python
"""Right triangles: a height from one angle, and from two."""

import math


def height(distance, angle, eye=0.0):
    """Height of a top seen at an angle in degrees, from a distance."""
    return distance * math.tan(math.radians(angle)) + eye


def two_sights(far, near, step):
    """Height of a top seen at two angles from places a step apart,
    and its distance from the nearer place."""
    back_far = 1 / math.tan(math.radians(far))
    back_near = 1 / math.tan(math.radians(near))
    rise = step / (back_far - back_near)
    return rise, rise * back_near


if __name__ == "__main__":
    for angle in (36, 37, 38):
        print(angle, round(height(25.0, angle, 1.6), 2))
    rise, away = two_sights(24, 32, 50.0)
    print(round(rise, 1), round(away, 1))
```

```text
36 19.76
37 20.44
38 21.13
77.4 123.9
```

The first three lines are the tree of the opening with its error of one degree. The last line is Example 3. The functions of `math` take their angles in radians, so every angle in degrees goes through `math.radians` first.

**Your turn.** Print the table of Step 8: for the angles 5°, 20°, 45°, 70° and 85°, by how many per cent the tangent grows when the angle grows by 1°.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
for angle in (5, 20, 45, 70, 85):
    here = math.tan(math.radians(angle))
    there = math.tan(math.radians(angle + 1))
    print(angle, round(100 * (there / here - 1), 1))
```

```text
5 20.1
20 5.5
45 3.6
70 5.7
85 25.1
```

</details>
