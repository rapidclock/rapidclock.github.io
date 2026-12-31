---
title: "The Complex Plane"
description: "A satellite dish receives −1.35 + 1.60i, and the sender used only sixteen agreed numbers. Which one was it? A table hides the answer, and a picture shows it at once. This lesson draws every complex number as a point and as an arrow. You add arrows, measure the size of a number (its modulus), its direction (its argument) and the distance between two numbers, and read equations as circles, half-planes and sectors. The examples judge an antenna, find the places that the slower boat reaches first, and read a temperature from two pixels of a scanner."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/complex-numbers/arithmetic-with-complex-numbers/
  - /math/trigonometry/inverse-trigonometric-functions/
  - /math/trigonometry/vectors-in-the-plane/
  - /math/trigonometry/polar-coordinates-and-parametric-curves/
next:
  - /math/complex-numbers/multiplying-is-turning-and-stretching/
---

## The problem

A satellite dish on a balcony receives television as a stream of numbers. Millions of times a second, the electronics behind the dish measure the radio wave and write down one complex number. (Why a wave fits into one complex number is the subject of lesson 7.9. Here we take the numbers as they come.)

The sender uses only sixteen numbers. The receiver knows them, and each one stands for four bits of the picture. In one setting of the standard for satellite television they are, rounded to two decimals:

| signs + + | signs − + | signs − − | signs + − |
| --- | --- | --- | --- |
| 0.71 + 0.71i | −0.71 + 0.71i | −0.71 − 0.71i | 0.71 − 0.71i |
| 2.02 + 2.02i | −2.02 + 2.02i | −2.02 − 2.02i | 2.02 − 2.02i |
| 2.75 + 0.74i | −2.75 + 0.74i | −2.75 − 0.74i | 2.75 − 0.74i |
| 0.74 + 2.75i | −0.74 + 2.75i | −0.74 − 2.75i | 0.74 − 2.75i |

On its way of 36,000 km the wave picks up noise, so the number that arrives is never exactly one of the sixteen. This one has just arrived:

$$w = -1.35 + 1.60\,i$$

Which of the sixteen was sent? The first idea is to compare the parts. Look at the real part. The table offers −0.71, −0.74, −2.02 and −2.75 on the negative side, and the closest to −1.35 is −0.74. That points to $$-0.74 + 2.75i$$. Now look at the imaginary part. The table offers 0.71, 0.74, 2.02 and 2.75, and the closest to 1.60 is 2.02. That points to $$-2.02 + 2.02i$$.

The two parts vote for different numbers. Perhaps a third one, $$-0.71 + 0.71i$$, is closer than both. We cannot sort the sixteen by size and look between which two the new number falls, because lesson 7.1 showed that complex numbers have no order.

A wrong choice puts four wrong bits into the picture, and the next number is already waiting. So we need a clear rule.

**Which of the sixteen numbers is closest to −1.35 + 1.60i, and what does "close" mean for complex numbers?**

## Building the idea

### Step 1: A number is a point

Every real number has a place on the number line. Where is the place of i? It cannot be on the line. A number to the right of zero has a positive square, a number to the left has a positive square as well, and $$i^2$$ is −1.

But a complex number $$a + bi$$ is a pair of real numbers, and a pair of numbers is an address in the plane. So give it the point $$(a, b)$$: go a steps to the right and b steps up.

{% include figure.html name="cpl-points" caption="Six complex numbers and their places. The real numbers keep their old line. The multiples of i stand on the vertical line through zero. All other complex numbers fill the space around them." %}

The plane drawn in this way is called the **complex plane**. The horizontal line is the **real axis**, and the old number line lies on it unchanged. The vertical line is the **imaginary axis**, with i at the height 1, 2i at the height 2 and $$-i$$ one step below zero. The point 0 is where they cross.

Note the labels. The point $$3 + 2i$$ lies at the height 2, and not at the height "2i". Both parts of a complex number are real numbers.

This picture also explains why complex numbers have no order. On a line, "larger" means "further to the right". In a plane there are too many directions for that.

Now draw the sixteen numbers of the satellite.

{% include figure.html name="cpl-sixteen" caption="The sixteen agreed numbers and the number that arrived, drawn as a cross. In the table they looked like a list without a plan. In the plane they lie on two circles around zero, four on the small one and twelve on the large one." %}

One look settles what the table could not. The sixteen numbers lie on two circles around zero, evenly spread. The cross lies close to the large circle, and its nearest neighbour is $$-2.02 + 2.02i$$.

The rest of this lesson turns "one look" into numbers. We need to add in the picture, to measure sizes and distances, and to measure directions.

### Step 2: A number is an arrow, and adding is walking

Draw an arrow from 0 to the point $$z = 3 - i$$. It says: go 3 to the right and 1 down. The number $$w = 1 + 3i$$ says: go 1 to the right and 3 up. Do one walk after the other, and you have gone $$3 + 1$$ to the right and $$-1 + 3$$ up:

$$(3 - i) + (1 + 3i) = 4 + 2i$$

{% include figure.html name="cpl-add" caption="Left: the sum. Put the second arrow at the tip of the first. The order does not matter, so the two walks make a parallelogram. Right: the difference w − z is the arrow from z to w." %}

So adding complex numbers is putting arrows tip to tail. It is the same rule as for the vectors of [lesson 6.12](/math/trigonometry/vectors-in-the-plane/), because in both cases the parts are added one by one.

For the **difference**, ask what has to be added to z to arrive at w. That is the arrow from z to w:

$$w - z = (1 + 3i) - (3 - i) = -2 + 4i$$

From z go 2 to the left and 4 up, and you stand at w. Remember it as "end minus start".

This reading is worth having at once. What arrives at the dish is

$$\text{received} = \text{sent} + \text{noise}$$

and in the picture the noise is an arrow that starts at the number that was sent and ends at the number that arrived. If $$-2.02 + 2.02i$$ was sent, the noise was $$w - (-2.02 + 2.02i) = 0.67 - 0.42i$$.

Two more places can be read from arrows. The **midpoint** between z and w is $$\tfrac{z + w}{2}$$, the mean of the two numbers. Here it is $$2 + i$$. And the point that lies a share t of the way from z to w is $$z + t\,(w - z)$$: start at z, and walk a part of the arrow.

### Step 3: The size of a number

How far is $$-5 + 12i$$ from zero? The arrow goes 5 to the left and 12 up. By Pythagoras its length is $$\sqrt{25 + 144} = 13$$.

The length of the arrow is the size of the number. It is called the **modulus** or the **absolute value**, and it is written with two bars:

$$\lvert a + bi \rvert = \sqrt{a^2 + b^2}$$

{% include figure.html name="cpl-modulus" caption="The modulus is the distance from zero. The two parts are the sides of a right triangle, and the arrow is its longest side." %}

The bars are the same as for real numbers, and they mean the same thing. For a real number b is zero, and $$\sqrt{a^2}$$ is a without its sign: $$\lvert -5 \rvert = 5$$. On the line and in the plane, the bars ask how far a number is from zero.

You have met this number before. In lesson 7.2 the product $$z\,\bar{z} = a^2 + b^2$$ made division possible, and its value was used as a ten-second check. Now it has a meaning:

$$z\,\bar{z} = \lvert z \rvert^2$$

The check said that $$a^2 + b^2$$ of a product is the product of the two values. Take roots on both sides, and it becomes a rule for sizes:

$$\lvert z\,w \rvert = \lvert z \rvert\,\lvert w \rvert \qquad\text{and}\qquad \left\lvert \frac{z}{w} \right\rvert = \frac{\lvert z \rvert}{\lvert w \rvert}$$

So the size of a long expression needs no multiplying out:

$$\left\lvert \frac{(3 + 4i)(5 - 12i)}{1 + i} \right\rvert = \frac{5 \cdot 13}{\sqrt{2}} = 45.96$$

Sizes can be compared, although the numbers themselves cannot. The sentence $$\lvert z \rvert < \lvert w \rvert$$ makes sense and says that z is closer to zero. The sentence $$z < w$$ has no meaning unless both numbers are real.

### Step 4: The distance between two numbers

The arrow from z to w is $$w - z$$. Its length is the distance between the two points:

$$\text{distance between } z \text{ and } w = \lvert z - w \rvert$$

It does not matter which one is subtracted from which, because turning an arrow round does not change its length. For $$z = 3 - i$$ and $$w = 1 + 3i$$ the difference is $$2 - 4i$$, and the distance is $$\sqrt{4 + 16} = 4.472$$.

That is what "close" means, and now the receiver can decide. Here are the three candidates of the opening:

| sent, perhaps | the noise would be | its modulus |
| --- | --- | --- |
| −0.71 + 0.71i | −0.64 + 0.89i | 1.096 |
| −2.02 + 2.02i | 0.67 − 0.42i | 0.791 |
| −0.74 + 2.75i | −0.61 − 1.15i | 1.302 |

Small noise is more common than large noise, so the receiver chooses the number that needs the shortest noise arrow. That is $$-2.02 + 2.02i$$, and the question of the opening is answered.

{% include figure.html name="cpl-nearest" caption="The three candidates and the noise arrow that each of them would need. The receiver chooses the shortest arrow." %}

Look back at the two votes. The real part had voted for a number that is the furthest of the three. Each vote looked at one side of the right triangle, and what counts is the longest side.

### Step 5: The direction of a number

An arrow has a length and a direction. The direction is measured as the angle from the positive real axis, counter-clockwise. It is called the **argument** of z and written $$\arg z$$.

For $$1 + i$$ the arrow goes as far up as to the right, so $$\arg(1 + i) = 45°$$. For numbers on the axes no calculation is needed: $$\arg 5 = 0°$$, $$\arg(2i) = 90°$$, $$\arg(-5) = 180°$$ and $$\arg(-2i) = -90°$$. For all others, take three moves:

1. **Sketch the point** and see in which quarter of the plane it lies.
2. **Find the acute angle** α between the arrow and the real axis, from $$\tan\alpha = \tfrac{\lvert b \rvert}{\lvert a \rvert}$$, with both parts taken as positive.
3. **Put the angle into its quarter.**

{% include figure.html name="cpl-argument" caption="The same acute angle in the four quarters. The sketch tells you which of the four rules applies." %}

Take $$z = -3 - 4i$$. It lies to the left and below, in the third quarter. The acute angle is $$\arctan\tfrac{4}{3} = 53.13°$$. From the positive real axis the arrow has turned clockwise by $$180° - 53.13°$$, so

$$\arg(-3 - 4i) = -(180° - 53.13°) = -126.87°$$

Somebody who types $$\arctan\tfrac{b}{a}$$ into a calculator gets 53.13°, the direction of $$3 + 4i$$. The two numbers point in opposite directions, and the fraction $$\tfrac{b}{a}$$ is the same for both. This is the trap of [lesson 6.6](/math/trigonometry/inverse-trigonometric-functions/), and the function `atan2(b, a)` avoids it.

**An angle has many names.** Another full turn leads to the same direction, so −126.87° and 233.13° describe the same arrow. To have one answer, people agree on the angle between −180° and 180°, with 180° itself included. That one is called the **principal value**. In papers the angles are in radians, and the range reads $$-\pi < \arg z \le \pi$$.

**Zero has no argument.** An arrow without length has no direction.

**The way back.** Suppose you know the modulus r and the argument θ. Then the parts are the shadows of the arrow on the two axes:

$$a = r\cos\theta \qquad\text{and}\qquad b = r\sin\theta$$

For $$r = 4$$ and $$\theta = 150°$$ this gives $$a = 4 \cdot (-0.8660) = -3.464$$ and $$b = 4 \cdot 0.5 = 2$$, so the number is $$-3.464 + 2i$$. The pair r and θ is nothing new. It is the pair of polar coordinates of [lesson 6.13](/math/trigonometry/polar-coordinates-and-parametric-curves/), with two new names.

So every number except 0 has two addresses: its two parts, or its modulus and its argument. The parts are good for adding. Lesson 7.4 will show what the other two are good for.

**The satellite once more.** Many receivers decide by the second address. Our number has the modulus $$\sqrt{1.35^2 + 1.60^2} = 2.093$$. The two circles have the radii 1 and 2.85, and halfway between them is 1.925. So the number belongs to the large circle. It lies in the second quarter with $$\arctan\tfrac{1.60}{1.35} = 49.84°$$, so its argument is $$180° - 49.84° = 130.16°$$. The twelve numbers on the large circle have the directions 15°, 45°, 75° and so on in steps of 30°, and the closest one is 135°. That is $$-2.02 + 2.02i$$ again.

### Step 6: What the picture shows without calculating

Some operations are now simple movements. Take any number z with the argument θ.

| operation | movement | modulus | argument |
| --- | --- | --- | --- |
| $$-z$$ | half a turn around 0 | the same | θ ± 180° |
| $$\bar{z}$$ | mirror in the real axis | the same | −θ |
| $$3z$$ | arrow three times as long | three times | the same |
| $$z + c$$ | every point is moved by the arrow c | changes | changes |

{% include figure.html name="cpl-mirror" caption="A number z with its conjugate, its opposite, and the opposite of the conjugate. The four points are the corners of a rectangle around zero." %}

This is where the conjugate got the name "mirror number" in lesson 7.1. Two rules of lesson 7.2 become visible as well. The sum $$z + \bar{z}$$ lies on the real axis at twice the real part, because the two arrows of a mirror pair cancel each other's height. The difference $$z - \bar{z}$$ is the vertical arrow from $$\bar{z}$$ up to z, and that is $$2i$$ times the imaginary part.

One operation is missing in the table. What does **multiplying by i** do? Take $$3 + i$$ and calculate: $$i\,(3 + i) = 3i + i^2 = -1 + 3i$$. Draw the two arrows on squared paper before you go on to the next lesson. The modulus is the same, and something simple has happened to the direction. That is where lesson 7.4 begins.

### Step 7: A detour is never shorter

Go from 0 to z, and from there to $$z + w$$. You have walked $$\lvert z \rvert + \lvert w \rvert$$. The straight way from 0 to $$z + w$$ has the length $$\lvert z + w \rvert$$, and nothing is shorter than the straight way:

$$\lvert z + w \rvert \le \lvert z \rvert + \lvert w \rvert$$

This is the **triangle inequality**. The two sides are equal only when both arrows point in the same direction, so that there is no corner, or when one of them is 0.

{% include figure.html name="cpl-triangle" caption="Arrows of length 5 and 3. Depending on their directions, the sum has any length from 2, when they point in opposite directions, to 8, when they point in the same direction." %}

There is also a smallest value. If z is long and w is short, then w cannot bring you back to zero. The best it can do is to take away its own length:

$$\lvert z + w \rvert \ge \lvert z \rvert - \lvert w \rvert$$

If w is the longer one, let the two change places, and take the larger length minus the smaller one. Together: with arrows of length 5 and 3 the sum has a length between 2 and 8, whatever the directions are. In [lesson 6.11](/math/trigonometry/adding-waves/) the same two bounds held for two waves of amplitude 5 and 3.

**What this is good for.** It turns "small" into a guarantee. The two closest numbers of the satellite are neighbours on the small circle, such as $$0.71 + 0.71i$$ and $$-0.71 + 0.71i$$, and their distance is 1.42. Suppose the noise arrow is shorter than half of that, 0.71. Call the number that was sent s, any other agreed number p, and the received number w. The way from s to p can be taken with a stop at w, so

$$1.42 \le \lvert s - p \rvert \le \lvert s - w \rvert + \lvert w - p \rvert$$

The first of the last two distances is the noise, and it is less than 0.71. Then the second one must be more than 0.71. So w is closer to s than to every other number, and the receiver is right. Nobody had to look at a single case.

A guarantee of this kind works in one direction only. In the opening the noise was 0.79, longer than 0.71, and the decision was still right. Beyond the limit a mistake is possible, not certain.

### Step 8: Equations that describe places

Read $$\lvert z - c \rvert$$ as a sentence, "the distance from z to c", and equations turn into places.

| condition | in words | place |
| --- | --- | --- |
| $$\lvert z - c \rvert = r$$ | z has the distance r from c | circle around c |
| $$\lvert z - c \rvert < r$$ | z is nearer to c than r | disc, without its edge |
| $$\lvert z - p \rvert = \lvert z - q \rvert$$ | z is equally far from p and q | the line halfway between p and q |
| $$\operatorname{Re} z \ge 2$$ | z lies at 2 or further right | half-plane |
| $$\arg(z - c) = \theta$$ | from c, z is in the direction θ | ray that starts at c, without c itself |

{% include figure.html name="cpl-places" caption="Four conditions and their places: a circle, a disc, the line between two points, and a sector of directions. A dashed edge does not belong to the place." %}

**The trap with the sign.** Where is the centre of $$\lvert z + 3 - 2i \rvert = 4$$? The sentence needs the form "z minus something", so rewrite it:

$$\lvert z + 3 - 2i \rvert = \lvert z - (-3 + 2i) \rvert$$

The centre is $$-3 + 2i$$. A quick test is to ask which z makes the inside of the bars zero.

**From a sentence to x and y.** If you need the equation of the place, write $$z = x + yi$$ and square the distances, so that the roots disappear. For the points that are equally far from 4 and from $$-2i$$:

$$\begin{aligned} \lvert z - 4 \rvert^2 &= \lvert z + 2i \rvert^2 \\[4pt] (x - 4)^2 + y^2 &= x^2 + (y + 2)^2 \\[4pt] -8x + 16 &= 4y + 4 \\[4pt] y &= 3 - 2x \end{aligned}$$

The squares cancel, and a straight line is left. Test it with the midpoint of 4 and $$-2i$$, which must lie on it. The midpoint is $$2 - i$$, and $$3 - 2 \cdot 2 = -1$$ is right.

With places like these, two conditions can be combined. "At most 5 from zero, and at least as far right as 2" is the part of a disc that lies to the right of a vertical line. Engineers write their requirements in this form, and Problem 8 does it for a lift.

## Where the formula comes from

The picture made the triangle inequality plain. A proof that uses only algebra is worth having, because it also says how long the sum is.

**The size of a sum.** Use $$\lvert u \rvert^2 = u\,\bar{u}$$ for $$u = z + w$$, and the fact that the conjugate follows every operation:

$$\begin{aligned} \lvert z + w \rvert^2 &= (z + w)(\bar{z} + \bar{w}) \\[4pt] &= z\,\bar{z} + z\,\bar{w} + \bar{z}\,w + w\,\bar{w} \end{aligned}$$

The two terms in the middle are conjugates of each other, because the conjugate of $$z\,\bar{w}$$ is $$\bar{z}\,w$$. A number plus its conjugate is twice the real part. So

$$\lvert z + w \rvert^2 = \lvert z \rvert^2 + \lvert w \rvert^2 + 2\operatorname{Re}(z\,\bar{w})$$

What is the last term? With $$z = a + bi$$ and $$w = c + di$$ the box of lesson 7.2 gives $$\operatorname{Re}(z\,\bar{w}) = ac + bd$$. That is the dot product of the two arrows from lesson 6.12, and the line above is the law of cosines. It is zero when the arrows make a right angle, and then the formula is Pythagoras.

**The triangle inequality.** The real part of a number is one side of its right triangle, and it is never longer than the longest side: $$\operatorname{Re} u \le \lvert u \rvert$$. For $$u = z\,\bar{w}$$ the size is $$\lvert z \rvert\,\lvert \bar{w} \rvert = \lvert z \rvert\,\lvert w \rvert$$. So

$$\begin{aligned} \lvert z + w \rvert^2 &\le \lvert z \rvert^2 + \lvert w \rvert^2 + 2\,\lvert z \rvert\,\lvert w \rvert \\[4pt] &= \left(\lvert z \rvert + \lvert w \rvert\right)^2 \end{aligned}$$

Both sides are squares of numbers that are not negative, so the roots compare in the same way, and $$\lvert z + w \rvert \le \lvert z \rvert + \lvert w \rvert$$.

**The lower bound** follows from the upper one. Write z as a detour, $$z = (z + w) + (-w)$$. Then

$$\lvert z \rvert \le \lvert z + w \rvert + \lvert -w \rvert = \lvert z + w \rvert + \lvert w \rvert$$

and moving $$\lvert w \rvert$$ to the left gives $$\lvert z \rvert - \lvert w \rvert \le \lvert z + w \rvert$$.

**The size of a product.** It takes one line, and the order of the factors may be changed:

$$\lvert z\,w \rvert^2 = (z\,w)(\bar{z}\,\bar{w}) = (z\,\bar{z})(w\,\bar{w}) = \lvert z \rvert^2\,\lvert w \rvert^2$$

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Everything on this page comes from one sentence: the bars ask how far. $$\lvert z \rvert$$ asks how far z is from 0, $$\lvert z - c \rvert$$ asks how far z is from c, and Pythagoras answers. If you need to calculate with bars, square them and write $$u\,\bar{u}$$.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Which antenna may stay?

A technician tests two antennas on a roof. The analyser sends a small wave into the cable and measures what the antenna throws back. It shows one complex number. Its modulus says how strong the returning wave is compared with the one that was sent, and the **square** of the modulus is the share of the power that comes back.

| antenna | number on the display |
| --- | --- |
| A | 0.24 − 0.31i |
| B | −0.18 + 0.22i |

The transmitter allows at most 10% of the power to come back. Which antenna passes? The number of an antenna moves a little when it rains. How far may it move before the better antenna fails?

**Asked.** For each number, whether $$\lvert z \rvert^2 \le 0.10$$. Then the length of the shortest arrow that could carry the good one across the limit.

**Plan.** The condition $$\lvert z \rvert^2 \le 0.10$$ is the same as $$\lvert z \rvert \le \sqrt{0.10}$$. That is a disc around zero. An antenna passes when its number lies inside. The distance to the edge is the radius minus the modulus.

**Work.** The squares need no root:

$$\begin{aligned} \lvert A \rvert^2 &= 0.24^2 + 0.31^2 = 0.0576 + 0.0961 = 0.1537 \\[4pt] \lvert B \rvert^2 &= 0.18^2 + 0.22^2 = 0.0324 + 0.0484 = 0.0808 \end{aligned}$$

Antenna A throws back 15.4% of the power and fails. Antenna B throws back 8.1% and passes.

For the second question take the roots. The radius of the disc is $$\sqrt{0.10} = 0.31623$$, and $$\lvert B \rvert = \sqrt{0.0808} = 0.28425$$. The distance to the edge is

$$0.31623 - 0.28425 = 0.0320$$

{% include figure.html name="cpl-antenna" caption="The two antennas and the limit. Everything inside the circle passes. Antenna B can move by 0.032 in any direction and stays inside." %}

If the rain moves the number by an arrow n with $$\lvert n \rvert \le 0.031$$, then the triangle inequality gives $$\lvert B + n \rvert \le 0.28425 + 0.031 = 0.31525$$, and that is still inside. A longer arrow can carry it out, if it points straight away from zero.

**Close.** Antenna B passes with 8.1%, and it stays good as long as its number moves by no more than about 0.03. Antenna A fails.

Does the size of the margin make sense? A move of 0.031 is about one ninth of 0.284, and the power goes with the square, so it can grow by about two ninths, from 8.1% to 9.9%. That is just below the limit.

One more thing can be read from the picture. A longer cable between the analyser and the antenna turns the number around zero. Apart from small losses it changes only the argument, not the modulus. So a longer cable cannot repair antenna A, even if the two parts on the display become quite different.

### Example 2: The places that the slower boat reaches first

A lake has two rescue stations. Station A has a boat that does 40 km/h. Station B has an older one that does 20 km/h. On a map with A at zero, and with kilometres to the east and to the north, station B lies at $$6 + 3i$$. When somebody calls for help, which places does the slower boat reach first? A swimmer is in trouble at $$10 + i$$. Who should go?

**Asked.** All numbers z for which the way from B takes less time than the way from A, as a place on the map. Then a decision for $$z = 10 + i$$.

**Plan.** Write the two times as distance divided by speed. The boat from B is faster when

$$\frac{\lvert z - (6 + 3i) \rvert}{20} < \frac{\lvert z \rvert}{40}$$

Multiply by 40, square both sides so that the roots disappear, and put $$z = x + yi$$. Then see what kind of place it is.

**Work.** Your move: write down the inequality after squaring, in x and y, and collect all terms on one side. Then open.

<details class="check" markdown="1">
<summary>The inequality in x and y</summary>

Multiplied by 40, the condition is $$2\,\lvert z - (6 + 3i) \rvert < \lvert z \rvert$$. Squared:

$$4\left((x - 6)^2 + (y - 3)^2\right) < x^2 + y^2$$

Multiply out the left side:

$$4x^2 - 48x + 144 + 4y^2 - 24y + 36 < x^2 + y^2$$

Collect, and divide by 3:

$$\begin{aligned} 3x^2 - 48x + 3y^2 - 24y + 180 &< 0 \\[4pt] x^2 - 16x + y^2 - 8y + 60 &< 0 \end{aligned}$$

</details>

Both squares have the same factor, so this is a circle or a disc. Your move: complete the two squares, and name the centre and the radius. Then open.

<details class="check" markdown="1">
<summary>The place</summary>

$$x^2 - 16x = (x - 8)^2 - 64$$ and $$y^2 - 8y = (y - 4)^2 - 16$$. So

$$(x - 8)^2 + (y - 4)^2 < 64 + 16 - 60 = 20$$

This is the disc around $$8 + 4i$$ with the radius $$\sqrt{20} = 4.472$$ km:

$$\lvert z - (8 + 4i) \rvert < 4.472$$

</details>

{% include figure.html name="cpl-boats" caption="The slower boat from B is first at every place inside the circle. Station B lies inside, but it is not the centre. The swimmer is inside as well." %}

For the swimmer at $$10 + i$$ the distance from the centre is $$\lvert 2 - 3i \rvert = \sqrt{13} = 3.606$$ km. That is less than 4.472, so the slower boat should go.

**Close.** The boat of station B is first inside a circle of radius 4.47 km around the point 8 km east and 4 km north of station A.

Test the swimmer directly. From A the distance is $$\lvert 10 + i \rvert = \sqrt{101} = 10.050$$ km, and at 40 km/h that takes 15.07 minutes. From B it is $$\lvert 4 - 2i \rvert = \sqrt{20} = 4.472$$ km, and at 20 km/h that takes 13.42 minutes. The slower boat wins by more than a minute and a half.

Look at the line from A through B as a second test. On it, the boats arrive together at $$4 + 2i$$, which is two thirds of the way: 4.472 km from A and 2.236 km from B, twice as far for the boat that is twice as fast. This point must lie on the circle, and it does: $$\lvert (4 + 2i) - (8 + 4i) \rvert = \lvert -4 - 2i \rvert = 4.472$$.

### Example 3: Off the usual path. A tumour that seems to freeze

Doctors can destroy a tumour with heat, and they watch the temperature in a scanner while they do it. The scanner measures one complex number for every small spot of the body. Its modulus gives the brightness in the picture. Its argument changes with the temperature: in this scan, each degree Celsius of warming turns the number by 4.6° counter-clockwise.

Before the treatment, a spot at 37 °C gave $$z_0 = -88 + 43i$$. After 20 seconds of heating it gives $$z_1 = -71 - 62i$$. How warm is the spot now?

**Asked.** The change of temperature, from the change of the argument.

**Plan.** Find both arguments with a sketch, subtract, and divide by 4.6° per degree.

**Work.** The first number lies in the second quarter, the second in the third quarter.

$$\begin{aligned} \arg z_0 &= 180° - \arctan\tfrac{43}{88} \\[4pt] &= 180° - 26.04° = 153.96° \\[4pt] \arg z_1 &= -\left(180° - \arctan\tfrac{62}{71}\right) \\[4pt] &= -(180° - 41.13°) = -138.87° \end{aligned}$$

The difference is $$-138.87° - 153.96° = -292.83°$$, and divided by 4.6° that is −63.7 °C.

<details class="check" markdown="1">
<summary>The wrong turn, and the way out</summary>

**The wrong turn.** The calculation is free of errors, and it says that the heated spot has cooled from 37 °C to −26.7 °C. A program that colours the picture by this number would paint the hottest spot as ice. This happens in practice, and it has a name, **phase wrapping**.

**How to notice.** The result is impossible, and the difference is larger than 180° in size. The short way between two directions is never longer than half a turn, so a larger number is the long way round. A look at the sketch shows the reason. The two arrows are not far apart. The arrow turned from 153.96° across the negative real axis. At that line the principal value jumps from 180° to −180°, although the arrow itself does not jump.

{% include figure.html name="cpl-wrap" caption="The two measurements of the same spot. The arrow has turned by 67° counter-clockwise, across the line where the names of the angles jump from 180° to −180°." %}

**The way out.** Angles that differ by 360° have the same direction. So a difference of arguments is only known up to full turns, and you choose the name between −180° and 180°:

$$-292.83° + 360° = 67.17°$$

That is a warming of $$\tfrac{67.17}{4.6} = 14.6$$ °C, and the spot has $$37 + 14.6 = 51.6$$ °C.

There is a way that never meets the jump. Do not subtract two arguments. Calculate one number whose argument is the difference, and take its argument at the end. That number is $$z_1\,\bar{z}_0$$:

$$\begin{aligned} z_1\,\bar{z}_0 &= (-71 - 62i)(-88 - 43i) \\[4pt] &= (6248 - 2666) + (3053 + 5456)\,i \\[4pt] &= 3582 + 8509\,i \end{aligned}$$

It lies in the first quarter, and its argument is $$\arctan\tfrac{8509}{3582} = 67.17°$$. Why this product knows the angle between the two arrows is the first result of lesson 7.4.

**How far does it reach?** The arrow could also have turned by $$67.17° + 360°$$, and the two numbers would be the same. Two pictures cannot tell the difference. The choice between −180° and 180° is right as long as the spot has changed by less than $$\tfrac{180}{4.6} = 39$$ °C since the last picture. So the scanner takes a new picture every few seconds and adds up small steps.

</details>

**Close.** The spot has about 51.6 °C. The modulus went from $$\sqrt{88^2 + 43^2} = 97.9$$ to $$\sqrt{71^2 + 62^2} = 94.3$$ and hardly changed, so in a picture that shows only the brightness the heating would be almost invisible. The information was in the direction.

## What people get wrong

**The i goes under the root.** For $$3 + 4i$$ somebody writes $$\sqrt{3^2 + (4i)^2} = \sqrt{9 - 16}$$. *How to notice:* a length cannot be the root of a negative number. The sides of the triangle are the real numbers 3 and 4.

**The argument straight from the calculator.** $$\arctan\tfrac{b}{a}$$ is right only to the right of the imaginary axis. *How to notice:* sketch the point first, always. If the sketch is on the left and the angle is between −90° and 90°, it is the angle of the opposite number.

**The centre with the wrong sign.** $$\lvert z + 3 - 2i \rvert = 4$$ is a circle around $$-3 + 2i$$. *How to notice:* put your centre in for z. The inside of the bars must become 0.

**Sizes are added.** $$\lvert z + w \rvert$$ is not $$\lvert z \rvert + \lvert w \rvert$$. For $$z = 3$$ and $$w = 4i$$ the sum has the size 5, and not 7. *How to notice:* ask whether the two arrows point in the same direction. If not, the sum is shorter. For products the sizes do multiply.

**The square of the size is taken for the square.** $$\lvert z \rvert^2 = z\,\bar{z}$$ is real and never negative. $$z^2$$ is a complex number: $$(3 + 4i)^2 = -7 + 24i$$, while $$\lvert 3 + 4i \rvert^2 = 25$$. *How to notice:* the bars must not get lost when you copy a line. The *size* of $$z^2$$ is 25 as well, and that is why the mistake survives many checks.

**Angles are averaged or subtracted across the jump.** Halfway between the directions 170° and −170° lies 180°, but the angles added and halved give 0°, the opposite direction. *How to notice:* a mean that points the wrong way, or a difference of more than 180° in size. Average the complex numbers and take the argument at the end, or correct by a full turn.

**Complex numbers are compared.** "$$z < 2$$" says nothing when z is not real. *How to notice:* ask what is being compared. It is nearly always the size, the real part or the distance from something, and each of them can be written down.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. A sketch comes first in nearly all of them.

### Warm-up

**1.** Find the modulus and the argument of each number. Give the argument in degrees, between −180° and 180°.

- (a) $$-6$$
- (b) $$4i$$
- (c) $$5 - 12i$$
- (d) $$-8 + 15i$$
- (e) $$-\sqrt{3} - i$$
- (f) $$0.3 + 0.4i$$
- (g) $$\dfrac{(5 - 12i)(-8 + 15i)}{0.3 + 0.4i}$$, only the modulus

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the real axis, 6 to the left: modulus 6, argument 180°.

(b) On the imaginary axis, 4 up: modulus 4, argument 90°.

(c) $$\sqrt{25 + 144} = 13$$. Right and below, so the argument is $$-\arctan\tfrac{12}{5} = -67.38°$$.

(d) $$\sqrt{64 + 225} = 17$$. Left and above: $$180° - \arctan\tfrac{15}{8} = 180° - 61.93° = 118.07°$$.

(e) $$\sqrt{3 + 1} = 2$$. Left and below. The acute angle is $$\arctan\tfrac{1}{\sqrt{3}} = 30°$$, so the argument is $$-(180° - 30°) = -150°$$.

(f) $$\sqrt{0.09 + 0.16} = 0.5$$, and $$\arctan\tfrac{4}{3} = 53.13°$$.

(g) Sizes multiply and divide: $$\tfrac{13 \cdot 17}{0.5} = 442$$.

**Check.** Turn one of them back into its parts. For (d), $$17\cos 118.07° = -8.00$$ and $$17\sin 118.07° = 15.00$$.

**Answer:** (a) 6, 180°. (b) 4, 90°. (c) 13, −67.38°. (d) 17, 118.07°. (e) 2, −150°. (f) 0.5, 53.13°. (g) 442.

</details>

**2.** Find the number in the form $$a + bi$$ from its modulus r and its argument θ. In (e), give the principal value of the argument as well.

- (a) $$r = 2$$, $$\theta = 60°$$
- (b) $$r = 10$$, $$\theta = -143.13°$$
- (c) $$r = \sqrt{2}$$, $$\theta = \tfrac{3\pi}{4}$$
- (d) $$r = 4$$, $$\theta = -\tfrac{\pi}{2}$$
- (e) $$r = 3$$, $$\theta = 200°$$

<details class="check" markdown="1">
<summary>Solution</summary>

Use $$a = r\cos\theta$$ and $$b = r\sin\theta$$.

(a) $$2 \cdot 0.5 = 1$$ and $$2 \cdot \tfrac{\sqrt{3}}{2} = \sqrt{3}$$. The number is $$1 + \sqrt{3}\,i$$.

(b) $$10 \cdot (-0.8) = -8$$ and $$10 \cdot (-0.6) = -6$$. The number is $$-8 - 6i$$.

(c) $$\tfrac{3\pi}{4}$$ is 135°, so both parts have the same size and the real part is negative: $$-1 + i$$.

(d) A quarter turn clockwise: $$-4i$$.

(e) $$3\cos 200° = -2.819$$ and $$3\sin 200° = -1.026$$. The angle 200° is beyond 180°, so subtract a full turn: $$200° - 360° = -160°$$.

**Check.** The modulus of (b) is $$\sqrt{64 + 36} = 10$$. For (e), $$2.819^2 + 1.026^2 = 7.947 + 1.053 = 9.000$$.

**Answer:** (a) $$1 + \sqrt{3}\,i$$. (b) $$-8 - 6i$$. (c) $$-1 + i$$. (d) $$-4i$$. (e) $$-2.819 - 1.026\,i$$, principal value −160°.

</details>

**3.** Three corners of a figure are $$p = -1 + 2i$$, $$q = 3 + 4i$$ and $$r = 5$$.

- (a) Find the three side lengths of the triangle. What kind of triangle is it?
- (b) Find the midpoint of the side from p to r.
- (c) Which number s completes the three corners to a square p, q, r, s?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take "end minus start" for each side:

$$\begin{aligned} \lvert q - p \rvert &= \lvert 4 + 2i \rvert = \sqrt{20} = 4.472 \\[4pt] \lvert r - q \rvert &= \lvert 2 - 4i \rvert = \sqrt{20} = 4.472 \\[4pt] \lvert r - p \rvert &= \lvert 6 - 2i \rvert = \sqrt{40} = 6.325 \end{aligned}$$

Two sides are equal, and $$20 + 20 = 40$$, so by the converse of Pythagoras the angle at q is a right angle.

(b) $$\tfrac{p + r}{2} = \tfrac{4 + 2i}{2} = 2 + i$$.

(c) In a square the way from p to s is the same arrow as the way from q to r. So $$s = p + (r - q) = (-1 + 2i) + (2 - 4i) = 1 - 2i$$.

**Check.** The diagonals of a square have the same midpoint. The other diagonal has $$\tfrac{q + s}{2} = \tfrac{4 + 2i}{2} = 2 + i$$, the same as in (b). Its length is $$\lvert q - s \rvert = \lvert 2 + 6i \rvert = \sqrt{40}$$, the same as the first.

**Answer:** (a) 4.472, 4.472 and 6.325: a right triangle with two equal sides. (b) $$2 + i$$. (c) $$s = 1 - 2i$$.

</details>

**4.** Describe each place in words, and sketch it. Then decide whether the number $$-1 + i$$ belongs to it.

- (a) $$\lvert z - 2i \rvert = 3$$
- (b) $$\lvert z + 4 - i \rvert < 2$$
- (c) $$\lvert z - 1 \rvert = \lvert z + 3 \rvert$$
- (d) $$\operatorname{Im} z \ge \operatorname{Re} z$$
- (e) $$\arg(z - 1) = 45°$$
- (f) $$1 \le \lvert z \rvert \le 2$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The circle around 2i with the radius 3. The distance of $$-1 + i$$ from 2i is $$\lvert -1 - i \rvert = 1.414$$, so it lies inside the circle and not on it. No.

(b) Write $$z + 4 - i = z - (-4 + i)$$. It is the disc around $$-4 + i$$ with the radius 2, without its edge. The distance is $$\lvert 3 \rvert = 3$$. No.

(c) All points equally far from 1 and −3. That is the vertical line halfway between them, $$\operatorname{Re} z = -1$$. Yes.

(d) All points at least as high as they are far to the right: the half-plane above the diagonal line through 0, with the line itself. Here $$1 \ge -1$$. Yes.

(e) The ray that starts at 1 and climbs at 45° to the right. The start does not belong to it, because 0 has no argument. For our number $$z - 1 = -2 + i$$, with the argument $$180° - 26.57° = 153.43°$$. No.

(f) The ring between the circles of radius 1 and 2, with both edges. The modulus is 1.414. Yes.

**Check.** For (c) insert the number on both sides: $$\lvert -2 + i \rvert = \sqrt{5}$$ and $$\lvert 2 + i \rvert = \sqrt{5}$$.

**Answer:** (a) circle, no. (b) disc, no. (c) vertical line through −1, yes. (d) half-plane, yes. (e) ray, no. (f) ring, yes.

</details>

**5.** Write each place as an equation or an inequality for z.

- (a) The circle for which the line from $$1 - 2i$$ to $$5 + 4i$$ is a diameter.
- (b) All points that are closer to 2 than to 6i. Give it with bars, and then as an inequality for y.
- (c) Everything outside the circle around $$-3 - 2i$$ with the radius 5.
- (d) What a camera at 0 sees if it looks along the positive real axis and its angle of view is 60°.
- (e) The horizontal line through 4i.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The centre is the midpoint, $$\tfrac{6 + 2i}{2} = 3 + i$$. The radius is the distance from there to one end, $$\lvert 2 + 3i \rvert = \sqrt{13}$$. So $$\lvert z - 3 - i \rvert = \sqrt{13}$$.

(b) $$\lvert z - 2 \rvert < \lvert z - 6i \rvert$$. Square, with $$z = x + yi$$:

$$\begin{aligned} x^2 - 4x + 4 + y^2 &< x^2 + y^2 - 12y + 36 \\[4pt] 12y &< 4x + 32 \\[4pt] y &< \tfrac{x + 8}{3} \end{aligned}$$

(c) $$\lvert z + 3 + 2i \rvert > 5$$.

(d) 30° to each side: $$-30° \le \arg z \le 30°$$.

(e) $$\operatorname{Im} z = 4$$. The equation $$\lvert z \rvert = \lvert z - 8i \rvert$$ describes the same line.

**Check.** For (a) the other end must have the same distance: $$\lvert (1 - 2i) - (3 + i) \rvert = \lvert -2 - 3i \rvert = \sqrt{13}$$. For (b) test both given points. For 2 the inequality says $$0 < \tfrac{10}{3}$$, which is true. For 6i it says $$6 < \tfrac{8}{3}$$, which is false, as it must be.

**Answer:** (a) $$\lvert z - 3 - i \rvert = \sqrt{13}$$. (b) $$\lvert z - 2 \rvert < \lvert z - 6i \rvert$$, or $$y < \tfrac{x + 8}{3}$$. (c) $$\lvert z + 3 + 2i \rvert > 5$$. (d) $$-30° \le \arg z \le 30°$$. (e) $$\operatorname{Im} z = 4$$.

</details>

### In the wild

**6.** Three more numbers arrive at the satellite dish of the opening. Use the table of the sixteen numbers.

- (a) $$-0.20 - 1.60i$$. Decide by distance and by circle and direction.
- (b) $$0.30 - 2.20i$$. Decide in both ways again.
- (c) $$1.80 + 0.05i$$. Decide in both ways. Which decision would you trust?
- (d) Suppose the sender used only the twelve numbers on the large circle. How long may the noise arrow be, so that no mistake is possible?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The closest candidates are $$-0.71 - 0.71i$$ with $$\lvert 0.51 - 0.89i \rvert = 1.026$$, and $$-0.74 - 2.75i$$ with $$\lvert 0.54 + 1.15i \rvert = 1.270$$. By circle: the modulus is $$\sqrt{0.04 + 2.56} = 1.612$$, below 1.925, so the small circle. The direction is $$-(180° - \arctan\tfrac{1.60}{0.20}) = -(180° - 82.87°) = -97.13°$$. The directions on the small circle are ±45° and ±135°, and −135° is closer than −45°. Both ways give $$-0.71 - 0.71i$$.

(b) By distance: $$0.74 - 2.75i$$ needs only $$\lvert -0.44 + 0.55i \rvert = 0.704$$. By circle: the modulus is $$\sqrt{0.09 + 4.84} = 2.220$$, so the large circle. The direction is $$-\arctan\tfrac{2.20}{0.30} = -82.23°$$, and the closest one is −75°. That is $$0.74 - 2.75i$$ again.

(c) By circle: the modulus is 1.801, below 1.925, so the small circle. The direction is 1.59°, and the closest one is 45°. That gives $$0.71 + 0.71i$$. By distance:

$$\begin{aligned} &\lvert (1.80 + 0.05i) - (0.71 + 0.71i) \rvert \\[4pt] &\quad = \lvert 1.09 - 0.66i \rvert = 1.274 \\[4pt] &\lvert (1.80 + 0.05i) - (2.75 + 0.74i) \rvert \\[4pt] &\quad = \lvert -0.95 - 0.69i \rvert = 1.174 \end{aligned}$$

So $$2.75 + 0.74i$$ is closer, and the two rules disagree. Trust the distance. Short noise arrows are more likely than long ones, whatever their direction is. The rule with the circle asks first how far the number is from 0, and the noise did not start at 0.

(d) Neighbours on the large circle have the distance $$\lvert (2.75 + 0.74i) - (2.02 + 2.02i) \rvert = \lvert 0.73 - 1.28i \rvert = 1.474$$. By the argument of Step 7 every noise arrow shorter than half of that, 0.737, is harmless.

**Check.** In (d) use the triangle with the angle 30° at zero: the distance between neighbours is $$2 \cdot 2.85 \cdot \sin 15° = 1.475$$. The small difference comes from the rounded table.

**Answer:** (a) $$-0.71 - 0.71i$$ in both ways. (b) $$0.74 - 2.75i$$ in both ways. (c) $$2.75 + 0.74i$$ by distance and $$0.71 + 0.71i$$ by circle; trust the distance. (d) Shorter than 0.737.

</details>

**7.** A tester sends sound into a railway track and listens for the echo of a crack. For each pulse the instrument shows one complex number. An echo from a crack adds the same number each time, and random noise adds a different one each time. At two places the tester records five pulses.

| pulse | place P | place Q |
| --- | --- | --- |
| 1 | 2.1 + 0.4i | 1.0 − 1.6i |
| 2 | −0.3 + 1.9i | −1.4 + 0.2i |
| 3 | 1.2 − 1.1i | 0.3 + 1.7i |
| 4 | 2.6 + 2.3i | −0.9 − 1.1i |
| 5 | 0.4 + 1.0i | 1.1 + 0.9i |

- (a) A colleague averages the five moduli at each place. What does that show?
- (b) Average the five complex numbers at each place, and take the modulus after that. At which place would you look for a crack?
- (c) Explain with arrows why the second average is never larger than the first.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At P the moduli are 2.138, 1.924, 1.628, 3.471 and 1.077, with the mean 2.05. At Q they are 1.887, 1.414, 1.726, 1.421 and 1.421, with the mean 1.57. The two results are not far apart. A place without any echo still gives a large mean, because every noise arrow has a positive length.

(b) At P the sum is $$6.0 + 4.5i$$, so the mean is $$1.2 + 0.9i$$, with the modulus $$\sqrt{1.44 + 0.81} = 1.5$$. At Q the sum is $$0.1 + 0.1i$$, so the mean is $$0.02 + 0.02i$$, with the modulus 0.028. At Q the arrows point in all directions and cancel each other. At P something is left, because the same echo is in every pulse. The tester should look at P.

(c) Put the five arrows tip to tail. The modulus of the sum is the straight way from the start to the end, and the sum of the moduli is the length of the walk. By the triangle inequality the straight way is never longer. Divide both by 5.

**Check.** Real parts at P: $$2.1 - 0.3 + 1.2 + 2.6 + 0.4 = 6.0$$. Imaginary parts at P: $$0.4 + 1.9 - 1.1 + 2.3 + 1.0 = 4.5$$. And 1.5 is below 2.05, as (c) says it must be.

**Answer:** (a) 2.05 against 1.57, which decides nothing. (b) 1.5 at P against 0.03 at Q: look at P. (c) The straight way is never longer than the walk.

</details>

**8.** When a lift stops, its cabin swings up and down for a moment. How it swings is described by one complex number s. The further left s lies, the faster the swinging dies out. The higher it lies, the faster the cabin swings. (Lesson 7.9 explains the connection.) The builder demands three things:

- the swinging dies out fast enough: $$\operatorname{Re} s \le -2$$,
- the cabin does not swing far beyond the floor: the arrow to s makes an angle of at most 45° with the negative real axis,
- the motor is strong enough: $$\lvert s \rvert \le 6$$.

There are five designs: $$s_1 = -3 + 2i$$, $$s_2 = -1.5 + i$$, $$s_3 = -3 + 4i$$, $$s_4 = -5 + 4i$$ and $$s_5 = -4 - 4i$$.

- (a) Sketch the place that is allowed.
- (b) Which designs are allowed? For each of the others, say which demand it breaks.
- (c) In the finished lift, s can be off by 0.5 in any direction. Is design $$s_1$$ safe?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first demand is a half-plane to the left of a vertical line. The second is a sector around the negative real axis, between the two diagonals. The third is a disc around zero. The allowed place is the part that all three share.

{% include figure.html name="cpl-lift" caption="The three demands and the five designs. The allowed place is the shaded part. The circle around the first design has the radius 0.5." %}

(b) In the sector the height is at most as large as the distance to the left: $$\lvert \operatorname{Im} s \rvert \le \lvert \operatorname{Re} s \rvert$$.

| design | Re s ≤ −2 | sector | modulus | result |
| --- | --- | --- | --- | --- |
| −3 + 2i | yes | 2 ≤ 3, yes | 3.606 | allowed |
| −1.5 + i | no | 1 ≤ 1.5, yes | 1.803 | dies out too slowly |
| −3 + 4i | yes | 4 > 3, no | 5 | swings too far |
| −5 + 4i | yes | 4 ≤ 5, yes | 6.403 | motor too weak |
| −4 − 4i | yes | 4 = 4, yes | 5.657 | allowed, on the edge |

(c) Find the distance from $$-3 + 2i$$ to each edge. To the vertical line it is 1. To the circle it is $$6 - 3.606 = 2.394$$. The diagonal edge runs through the points where the height equals the distance to the left. The closest of them is $$-2.5 + 2.5i$$, and the distance is $$\lvert 0.5 + 0.5i \rvert = 0.707$$. All three are larger than 0.5, so the design is safe.

**Check.** The arrow from $$-3 + 2i$$ to $$-2.5 + 2.5i$$ is $$0.5 + 0.5i$$. It must make a right angle with the diagonal, whose direction is $$-1 + i$$. The dot product is $$0.5 \cdot (-1) + 0.5 \cdot 1 = 0$$.

**Answer:** (a) The shared part of a half-plane, a sector and a disc. (b) $$s_1$$ and $$s_5$$ are allowed. $$s_2$$ dies out too slowly, $$s_3$$ swings too far, $$s_4$$ needs a stronger motor. (c) Yes. The nearest edge is 0.707 away.

</details>

**9.** A warehouse finds its forklift by radio. Three receivers hang at 0, at 20 and at $$10 + 15i$$, in metres. Each one measures only the distance to the forklift. The readings are 9.4 m, 13.0 m and 10.3 m.

- (a) Use the first two readings to find the possible places.
- (b) Which one does the third reading choose, and how well does it fit?
- (c) An hour later the first two receivers read 9.4 m and 10.3 m. Show that something is wrong with these readings. What would you do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With $$z = x + yi$$ the two circles are $$\lvert z \rvert^2 = 9.4^2 = 88.36$$ and $$\lvert z - 20 \rvert^2 = 13.0^2 = 169$$. Written out:

$$\begin{aligned} x^2 + y^2 &= 88.36 \\[4pt] x^2 - 40x + 400 + y^2 &= 169 \end{aligned}$$

Subtract the second from the first, and the squares disappear: $$40x - 400 = -80.64$$, so $$x = 7.984$$. Then $$y^2 = 88.36 - 63.744 = 24.616$$ and $$y = \pm 4.961$$. The two places are $$7.984 + 4.961i$$ and $$7.984 - 4.961i$$, a mirror pair, because both receivers hang on the real axis.

(b) The distances to the third receiver are

$$\begin{aligned} &\lvert (7.984 + 4.961i) - (10 + 15i) \rvert \\[4pt] &\quad = \lvert -2.016 - 10.039i \rvert = 10.239 \\[4pt] &\lvert (7.984 - 4.961i) - (10 + 15i) \rvert \\[4pt] &\quad = \lvert -2.016 - 19.961i \rvert = 20.063 \end{aligned}$$

The reading was 10.3 m, so it is the first place. The fit is within 0.06 m, about what readings with one decimal allow.

(c) The way from the first receiver to the second over the forklift would be $$9.4 + 10.3 = 19.7$$ m. The straight way is 20 m, and a detour cannot be shorter. So at least one reading is too small. The gap is only 0.3 m, so the likely story is a small error in the readings and a forklift that stands close to the line between the two receivers, near $$9.4 + \tfrac{0.3}{2} = 9.55$$. The third receiver can confirm it.

**Check.** For (a) insert the place into the second circle: $$(7.984 - 20)^2 + 4.961^2 = 144.38 + 24.61 = 168.99$$, and the reading squared is 169.

**Answer:** (a) $$7.98 \pm 4.96i$$. (b) $$7.98 + 4.96i$$, with 10.24 m against the reading of 10.3 m. (c) $$9.4 + 10.3 < 20$$ contradicts the triangle inequality. The forklift is probably near 9.55 on the line between the receivers.

</details>

**10.** Find the mistake. A harbour uses a chart with the mast at 0, east to the right and north up, in kilometres. A wreck lies at $$-4 - i$$, and no ship may come within 3 km of it. A buoy lies at $$-6 + 2i$$. A trainee writes:

> The forbidden zone is \|z − 4 − i\| ≤ 3. For the buoy I get \|−6 + 2i − 4 − i\| = \|−10 + i\| = 10.05. So the buoy lies 7 km outside the zone. From the mast, the buoy is in the direction arctan(2/(−6)) = −18.4°, a little south of east.

Find both mistakes, say how the trainee could have noticed each of them, and correct the report.

<details class="check" markdown="1">
<summary>Solution</summary>

**The zone.** The distance from the wreck is $$\lvert z - (-4 - i) \rvert = \lvert z + 4 + i \rvert$$. The trainee's zone is a circle around $$4 + i$$, on the wrong side of the mast. *How to notice:* insert the wreck itself. The distance from the wreck to the wreck must be 0, and the trainee's formula gives $$\lvert -8 - 2i \rvert$$.

Corrected: $$\lvert (-6 + 2i) + 4 + i \rvert = \lvert -2 + 3i \rvert = \sqrt{13} = 3.606$$ km. The buoy lies outside, but only by 0.606 km, and not by 7 km.

**The direction.** The buoy lies to the left and above, in the second quarter, so its argument is between 90° and 180°. *How to notice:* the buoy has a negative east part, so it cannot be east of the mast. A sketch shows it at once. The correct value is

$$180° - \arctan\tfrac{2}{6} = 180° - 18.43° = 161.57°$$

measured counter-clockwise from east. That is 18.43° north of west.

**Check.** The two directions −18.43° and 161.57° differ by exactly 180°. That is the sign of an arctangent that was put into the wrong quarter.

**Answer:** The zone is $$\lvert z + 4 + i \rvert \le 3$$, and the buoy lies 0.606 km outside it. The direction is 161.57° from east, which is 18.43° north of west.

</details>

### Stretch

**11.** A fishing boat has lost its engine. It is somewhere within 5 km of the position $$8 + 6i$$, and the lighthouse stands at 0.

- (a) What are the smallest and the largest possible distance from the lighthouse, and at which numbers are they reached?
- (b) Between which two directions must the searchlight sweep?
- (c) Somebody says: the largest argument belongs to the point $$8 + 6i + 5i = 8 + 11i$$, because that is the highest point of the disc. Test this.

<details class="check" markdown="1">
<summary>Solution</summary>

{% include figure.html name="cpl-search" caption="The disc in which the boat drifts, seen from the lighthouse. The nearest and the furthest point lie on the line through the centre. The two extreme directions touch the circle, and there the radius makes a right angle with the ray." %}

(a) The place is $$\lvert z - (8 + 6i) \rvert \le 5$$, and $$\lvert 8 + 6i \rvert = 10$$. Write $$z = (8 + 6i) + n$$ with $$\lvert n \rvert \le 5$$. The triangle inequality and its lower bound give $$10 - 5 \le \lvert z \rvert \le 10 + 5$$. The values are reached when n points towards 0 or away from it. The arrow of length 1 in the direction of $$8 + 6i$$ is $$0.8 + 0.6i$$, so the points are $$5\,(0.8 + 0.6i) = 4 + 3i$$ and $$15\,(0.8 + 0.6i) = 12 + 9i$$.

(b) The centre has the direction $$\arctan\tfrac{6}{8} = 36.87°$$. The extreme rays touch the circle. In the right triangle with the longest side 10 and the opposite side 5, the angle φ at the lighthouse has $$\sin\varphi = \tfrac{5}{10}$$, so φ is 30°. The searchlight sweeps from $$36.87° - 30° = 6.87°$$ to $$36.87° + 30° = 66.87°$$.

(c) The point $$8 + 11i$$ has the argument $$\arctan\tfrac{11}{8} = 53.97°$$. That is well below 66.87°. The highest point is not the one with the steepest arrow. The touching point has the modulus $$\sqrt{10^2 - 5^2} = 8.660$$ and the direction 66.87°, so it is $$3.402 + 7.964i$$: lower, and much further to the left.

**Check.** The touching point must have the distance 5 from the centre: $$\lvert (3.402 - 8) + (7.964 - 6)\,i \rvert = \sqrt{4.598^2 + 1.964^2} = \sqrt{25.00} = 5.00$$.

**Answer:** (a) 5 km at $$4 + 3i$$ and 15 km at $$12 + 9i$$. (b) From 6.87° to 66.87°. (c) False: 53.97° at $$8 + 11i$$ is less than 66.87°.

</details>

**12.** Where can the zeros of a polynomial be? Take $$p(z) = z^3 + 2z^2 - 3z + 4$$, where z may be any complex number.

- (a) Let z be a zero, and write r for $$\lvert z \rvert$$. Show that $$r^3 \le 2r^2 + 3r + 4$$.
- (b) Show that this is false for $$r = 3.3$$ and for every larger r. What does that say about the zeros?
- (c) Calculate $$p(-3.28)$$ and $$p(-3.29)$$. How good is the bound of (b), and why is it so good here?
- (d) Prove the general rule: if all coefficients after the leading 1 have a size of at most M, then every zero has $$\lvert z \rvert < 1 + M$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A zero satisfies $$z^3 = -2z^2 + 3z - 4$$. Take sizes on both sides. On the left, sizes multiply: $$\lvert z^3 \rvert = r^3$$. On the right, use the triangle inequality:

$$\lvert -2z^2 + 3z - 4 \rvert \le 2r^2 + 3r + 4$$

(b) Divide by $$r^3$$. The claim of (a) becomes

$$1 \le \frac{2}{r} + \frac{3}{r^2} + \frac{4}{r^3}$$

At $$r = 3.3$$ the right side is $$0.6061 + 0.2755 + 0.1113 = 0.993$$, which is less than 1. For a larger r each of the three fractions is smaller, so the claim stays false. So every zero, real or not, lies inside the circle $$\lvert z \rvert < 3.3$$.

(c) Insert:

$$\begin{aligned} p(-3.28) &= -35.288 + 21.517 + 9.84 + 4 \\[4pt] &= 0.069 \\[4pt] p(-3.29) &= -35.611 + 21.648 + 9.87 + 4 \\[4pt] &= -0.093 \end{aligned}$$

The sign changes, so there is a zero between −3.29 and −3.28. Its size is only about 0.02 below the bound. The reason is the direction of the arrows. For a negative z the three numbers $$-2z^2$$, $$3z$$ and $$-4$$ are all negative. They point in the same direction, and then the triangle inequality is an equality. For other polynomials the arrows disagree, and the bound is less sharp.

(d) Let $$z^n = -(c_{n-1}z^{n-1} + \dots + c_1 z + c_0)$$ with $$\lvert c_k \rvert \le M$$, and suppose $$r \ge 1 + M$$. If M is 0, the equation says $$z^n = 0$$, so the only zero is 0, and the rule is true. Otherwise $$r > 1$$, and the triangle inequality and the geometric sum of lesson 5.2 give

$$r^n \le M\,(r^{n-1} + \dots + r + 1) = M\,\frac{r^n - 1}{r - 1}$$

Since $$r - 1 \ge M$$, the fraction $$\tfrac{M}{r - 1}$$ is at most 1. So the right side is at most $$r^n - 1$$, and $$r^n \le r^n - 1$$ is impossible. So no zero has a size of $$1 + M$$ or more.

**Check.** For our polynomial the largest size is $$M = 4$$, so the general rule gives $$\lvert z \rvert < 5$$. That is true and weaker than 3.3, because it knows less about the coefficients.

**Answer:** (a) Sizes and the triangle inequality. (b) All zeros lie inside $$\lvert z \rvert < 3.3$$. (c) 0.069 and −0.093, so a zero lies between, 0.02 below the bound; all arrows point in one direction there. (d) See the proof.

</details>

**13.** Sides, diagonals, and counting.

- (a) Prove that $$\lvert z + w \rvert^2 + \lvert z - w \rvert^2 = 2\,\lvert z \rvert^2 + 2\,\lvert w \rvert^2$$ for all complex numbers. What does it say about a parallelogram?
- (b) A parallelogram has sides of 5 and 7, and one diagonal has the length 8. How long is the other one?
- (c) How many numbers z satisfy each condition: none, one, two, or infinitely many?

| case | condition |
| --- | --- |
| A | $$\lvert z \rvert = 2$$ and $$\lvert z - 5 \rvert = 3$$ |
| B | $$\lvert z \rvert = 2$$ and $$\lvert z - 5 \rvert = 2$$ |
| C | $$\lvert z \rvert = 5$$ and $$\lvert z - 6 \rvert = 5$$ |
| D | $$\lvert z - 3 \rvert + \lvert z + 3 \rvert = 6$$ |
| E | $$\lvert z - 3 \rvert + \lvert z + 3 \rvert = 5$$ |

- (d) $$\lvert z \rvert = 4$$ and $$\lvert w \rvert = 3$$. What is $$\lvert z + w \rvert$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From the derivation, $$\lvert z + w \rvert^2 = \lvert z \rvert^2 + \lvert w \rvert^2 + 2\operatorname{Re}(z\,\bar{w})$$. Put $$-w$$ in the place of w, and only the last sign changes: $$\lvert z - w \rvert^2 = \lvert z \rvert^2 + \lvert w \rvert^2 - 2\operatorname{Re}(z\,\bar{w})$$. Add the two lines, and the last terms cancel. In the parallelogram with the sides z and w, the sum and the difference are the two diagonals. So the squares of the diagonals add up to the squares of all four sides.

(b) $$2 \cdot 25 + 2 \cdot 49 - 64 = 84$$, so the other diagonal is $$\sqrt{84} = 9.165$$.

(c) Read every condition as distances.

- A: the distances from 0 and from 5 are 2 and 3, and together they are exactly the distance between the two centres. The circles touch in the point 2. One.
- B: $$2 + 2 < 5$$, so the circles do not reach each other. None.
- C: equally far from 0 and from 6, so $$\operatorname{Re} z = 3$$, and then $$9 + y^2 = 25$$. The numbers are $$3 + 4i$$ and $$3 - 4i$$. Two.
- D: the way from −3 to 3 over z is 6, as long as the straight way. So z lies anywhere on the line between −3 and 3. Infinitely many.
- E: the way over z would be 5, shorter than the straight way of 6. None.

(d) This cannot be decided. The size depends on the angle between the two arrows, and it can be anything from 1 to 7.

**Check.** For (b) try the rectangle with the sides 3 and 4, where both diagonals are 5: $$25 + 25 = 50$$ and $$2 \cdot 9 + 2 \cdot 16 = 50$$.

**Answer:** (a) The squares of the two diagonals add up to the squares of the four sides. (b) 9.165. (c) A one, B none, C two, D infinitely many, E none. (d) Not decided, between 1 and 7.

</details>

## In a paper

M. Arjovsky, A. Shah and Y. Bengio, "Unitary Evolution Recurrent Neural Networks", Proceedings of the 33rd International Conference on Machine Learning, 2016.

The paper is about machines that read a long sequence, such as a text or a recording, one piece at a time. After each piece the machine updates its memory, a long list of numbers. So the same kind of step is applied hundreds of times. If a step makes the numbers a little larger, they explode after hundreds of steps. If it makes them a little smaller, they fade to nothing, and the machine has forgotten the beginning. You know both from the geometric sequences of [lesson 5.2](/math/advanced-algebra/arithmetic-and-geometric-sequences/).

The authors let the memory consist of complex numbers, and they choose steps that change the direction of a number and keep its size. How a multiplication does that is the subject of lesson 7.4. But every step also needs a second ingredient, a simple rule that is applied to each number separately and switches small values off. For real numbers the usual rule is called ReLU: a positive number stays as it is, and a negative number becomes 0. What should the rule be for a complex number? The authors first tried the rule on the real part and on the imaginary part separately, and it worked badly. Their explanation:

> Our intuition is that applying separate ReLU nonlinearities to the real and imaginary parts brutally impacts the phase of a complex number, making it difficult to learn structure.

"Phase" is another word for the argument. You can test the sentence by hand. Take $$z = -3 + i$$. The real part is negative and becomes 0, the imaginary part stays, and the result is $$i$$. The argument was 161.57°, and now it is 90°. The number $$-1 + 3i$$ becomes $$3i$$, which has the argument 90° as well. All numbers of the second quarter land on the same ray, and all of the third quarter land on 0. The directions are lost.

So the authors made a rule of their own and named it modReLU. It is described as a rule

> which affects only the absolute value of a complex number, defined as

$$\sigma(z) = \begin{cases} \left(\lvert z \rvert + b\right)\dfrac{z}{\lvert z \rvert} & \text{if } \lvert z \rvert + b \ge 0 \\[8pt] 0 & \text{if } \lvert z \rvert + b < 0 \end{cases}$$

Here b is a real number that the machine learns. The paper writes a longer name for σ, and everything else is as you see it.

**Read it from the inside.** The part $$\tfrac{z}{\lvert z \rvert}$$ is z divided by a positive real number. Dividing by a positive real number does not change the direction, and the size becomes $$\tfrac{\lvert z \rvert}{\lvert z \rvert} = 1$$. So $$\tfrac{z}{\lvert z \rvert}$$ is the direction of z, written as a number of size 1. The bracket in front of it is a real number, the new size. In words: keep the direction, and change the size from $$\lvert z \rvert$$ to $$\lvert z \rvert + b$$. If the new size would be negative, take 0.

**Do it by hand** with $$b = -1$$, so that every arrow becomes one unit shorter.

| z | size | direction as a number | result | argument before and after |
| --- | --- | --- | --- | --- |
| 3 + 4i | 5 | 0.6 + 0.8i | 2.4 + 3.2i | 53.13°, 53.13° |
| −3 + i | 3.162 | −0.949 + 0.316i | −2.051 + 0.684i | 161.57°, 161.57° |
| −1 + 3i | 3.162 | −0.316 + 0.949i | −0.684 + 2.051i | 108.43°, 108.43° |
| 0.5 − 0.6i | 0.781 | 0.640 − 0.768i | 0 | −50.19°, none |

{% include figure.html name="cpl-modrelu" caption="Eight numbers under the two rules. Left: the rule applied to each part pushes the arrows onto the axes or onto 0. Right: the rule of the paper shortens every arrow by 1 and keeps its direction. The dashed circle has the radius 1, and everything inside it becomes 0." %}

Which numbers become 0? Those with $$\lvert z \rvert \le 1$$, a disc around zero with its edge: at $$\lvert z \rvert = 1$$ the new size is exactly 0. For the rule on separate parts, it was a whole quarter of the plane.

**Read the claim closely.** "Affects only the absolute value" is right for the first line of the definition. The second line sends a number to 0, and 0 has no argument, so there the direction is lost as well. The definition also has a gap. For $$b \ge 0$$ the first line applies to $$z = 0$$, and then it divides by $$\lvert 0 \rvert = 0$$. The paper does not say what to do. A program has to decide it, and most add a very small number to the denominator.

These two questions, what a formula keeps and where it has no value, can be put to any formula with bars. With a sketch they take a minute.

## In code

Optional. Nothing later depends on it.

Python writes i as `j`. The function `abs` gives the modulus, and `cmath.phase` gives the argument in radians, as the principal value. The program below is the receiver of the opening. It works with the exact radii 1 and 2.85 instead of the rounded table. Then it sends 20,000 numbers through noise and counts the wrong readings. The noise value is the typical size of each of the two parts of the noise arrow.

```python
"""A satellite receiver: which of the 16 agreed numbers was sent?"""
import cmath
import math
import random


def ring(radius, count, first):
    """`count` numbers on a circle around 0, the first at `first` degrees."""
    step = 360 / count
    return [
        cmath.rect(radius, math.radians(first + k * step))
        for k in range(count)
    ]


AGREED = ring(1, 4, 45) + ring(2.85, 12, 15)


def nearest(w):
    """The agreed number with the smallest distance from w."""
    return min(AGREED, key=lambda p: abs(p - w))


def errors(rule, noise, count=20000):
    """The share of wrong readings, in per cent."""
    rng = random.Random(1)
    wrong = 0
    for _ in range(count):
        sent = rng.choice(AGREED)
        arrow = complex(rng.gauss(0, noise), rng.gauss(0, noise))
        wrong += rule(sent + arrow) != sent
    return 100 * wrong / count


if __name__ == "__main__":
    w = -1.35 + 1.60j
    angle = math.degrees(cmath.phase(w))
    print(f"received {w:.2f}: modulus {abs(w):.3f}, argument {angle:.2f}")
    for p in sorted(AGREED, key=lambda p: abs(p - w))[:3]:
        print(f"  {p:12.2f} at the distance {abs(p - w):.3f}")
    gap = min(abs(p - q) for p in AGREED for q in AGREED if p != q)
    print(f"smallest distance between two agreed numbers: {gap:.3f}")
    for noise in (0.1, 0.2, 0.3, 0.4, 0.5):
        print(f"noise {noise}: {errors(nearest, noise):5.2f}% wrong")
```

```text
received -1.35+1.60j: modulus 2.093, argument 130.16
   -2.02+2.02j at the distance 0.784
   -0.71+0.71j at the distance 1.100
   -0.74+2.75j at the distance 1.305
smallest distance between two agreed numbers: 1.414
noise 0.1:  0.00% wrong
noise 0.2:  0.02% wrong
noise 0.3:  1.58% wrong
noise 0.4:  7.78% wrong
noise 0.5: 16.70% wrong
```

The three distances are those of Step 4, apart from the rounding of the table. The smallest distance is 1.414, so by Step 7 every noise arrow shorter than 0.707 is harmless. With noise 0.1 an arrow of that length is so rare that no mistake appears. With noise 0.3 about one reading in sixty is wrong, and the television needs a second line of defence, an error-correcting code like the one of [the Stage 5 lab](/math/advanced-algebra/paper-lab/).

**Your turn.** Write a second rule, `by_ring`. It chooses the circle by the modulus, with 1.925 as the border, and then the number on that circle whose direction is closest. Mind the jump at 180°. Test it on $$1.80 + 0.05i$$ from Problem 6, and compare the shares of wrong readings.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def by_ring(w):
    """Choose the circle by the modulus, then the number by the argument."""
    circle = AGREED[:4] if abs(w) < (1 + 2.85) / 2 else AGREED[4:]

    def turn(p):
        """The angle between the directions of p and w, from 0 to 180."""
        d = abs(math.degrees(cmath.phase(p) - cmath.phase(w)))
        return min(d, 360 - d)

    return min(circle, key=turn)


w = 1.80 + 0.05j
print(f"{w:.2f}: nearest {nearest(w):.2f}, by circle {by_ring(w):.2f}")
for noise in (0.1, 0.2, 0.3, 0.4, 0.5):
    a, b = errors(nearest, noise), errors(by_ring, noise)
    print(f"noise {noise}: nearest {a:5.2f}%, by circle {b:5.2f}%")
```

```text
1.80+0.05j: nearest 2.75+0.74j, by circle 0.71+0.71j
noise 0.1: nearest  0.00%, by circle  0.00%
noise 0.2: nearest  0.02%, by circle  0.02%
noise 0.3: nearest  1.58%, by circle  1.60%
noise 0.4: nearest  7.78%, by circle  7.89%
noise 0.5: nearest 16.70%, by circle 16.93%
```

The two rules disagree on the number from Problem 6, and over many readings the rule with the circle makes slightly more mistakes. It never makes fewer. The difference is small, and the rule needs no comparison with all sixteen numbers, so a fast receiver may still prefer it. The line with `360 - d` is the repair from Example 3. Without it, a number just below the negative real axis would look far away from a direction just above it.

</details>
