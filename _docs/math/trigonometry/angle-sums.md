---
title: "Angle Sums and What Follows from Them"
description: "The sine of a sum is not the sum of the sines. A photo editor turns twelve million pixels by 30° without finding the angle of a single one, and the rule it uses is the pair of formulas for sin(α + β) and cos(α + β). You get them from a sheet of graph paper that is turned, prove them from the length of a chord, and then draw out of them, one line each, the tangent of a sum, the double-angle and half-angle formulas, the square of a wave and the product of two waves."
level: Intermediate
time: 130 min
math: true
prereqs:
  - /math/trigonometry/identities-you-can-rebuild/
  - /math/trigonometry/the-unit-circle/
next:
  - /math/trigonometry/trigonometric-equations/
---

## The problem

A photo editor turns a photo by 30° about its centre, against the clock. The photo has 4000 by 3000 pixels, 12 million of them, and every one has to move. Take the pixel that lies 120 to the right of the centre and 50 above it. Where does it go?

{% include figure.html name="asum-photo" caption="A photo turned by 30° about its centre. The pixel at (120, 50) keeps its distance from the centre, and its angle grows by 30°." %}

The last lessons give one way. The pixel is at the distance $$\sqrt{120^2 + 50^2} = 130$$ from the centre, and by lesson 6.6 its angle is $$\operatorname{atan2}(50, 120) = 22.62°$$. The turn adds 30° to the angle and leaves the distance alone. So the pixel lands at the angle 52.62°:

$$\begin{aligned} x' &= 130\cos 52.62° = 130 \cdot 0.6071 = 78.92 \\[4pt] y' &= 130\sin 52.62° = 130 \cdot 0.7946 = 103.30 \end{aligned}$$

That is a square root, an arctangent, a cosine and a sine for one pixel, and 48 million such operations for the photo. No photo editor works like that. It works out two numbers once, $$\cos 30° = 0.8660$$ and $$\sin 30° = 0.5$$, and then does this for every pixel:

$$\begin{aligned} x' &= 0.8660 \cdot 120 - 0.5 \cdot 50 = 103.92 - 25 = 78.92 \\[4pt] y' &= 0.5 \cdot 120 + 0.8660 \cdot 50 = 60 + 43.30 = 103.30 \end{aligned}$$

The same place, from four multiplications. Look at what the rule does not use. It never finds the pixel's angle, 22.62°, and it never finds the distance 130. It still delivers the cosine and the sine of 22.62° + 30°, each times 130.

How can a rule add 30° to an angle that it does not know? A first guess would be that the sine of a sum is the sum of the sines. It is not: $$\sin 22.62° + \sin 30° = 0.3846 + 0.5 = 0.8846$$, and the true value is $$\sin 52.62° = 0.7946$$. The rule above mixes the two old coordinates in a particular way. That way is the subject of this lesson: the formulas for the sine and the cosine of a sum of two angles.

A great deal follows from them. They say why a ball flies farthest when it is thrown at 45°, why the average of sin² is exactly one half, and how a radio moves a station to another frequency. Each of these comes out of the two formulas in a line or two.

## Building the idea

### Step 1: Adding an angle is turning

Put a point P on the unit circle at the angle α. By lesson 6.3 its coordinates are $$(\cos\alpha, \sin\alpha)$$. Turn it by β about the centre. It is now at the angle α + β, so its coordinates are

$$(\cos(\alpha + \beta),\ \sin(\alpha + \beta))$$

So the question "what is the sine of a sum" is the question "where does a point go when it is turned". That is a question about a picture, and the picture can answer it.

One thing shows at once: the new height cannot come from the old height alone. Take two points with the same height 0.5, one at 30° and one at 150°. Turn both by 30°. The first rises to the height $$\sin 60° = 0.866$$. The second falls to $$\sin 180° = 0$$. The old height was the same and the turn was the same, and the new heights differ. What differs is the old x: the first point lies to the right of the centre and the second to the left. The new height needs both old coordinates.

Lesson 6.7 had the extreme case. A quarter turn sends $$(x, y)$$ to $$(-y, x)$$: the old x becomes the new height completely, and the old height is used up for the new x. A turn by 0° leaves everything where it is. A turn by 30° must lie between the two. The new height keeps most of the old height and takes a share of the old x.

### Step 2: Turn the graph paper

To find the shares, do not turn one point. Turn the whole sheet of graph paper by β, with everything that is drawn on it.

{% include figure.html name="asum-grid" caption="The sheet before the turn, in grey, and after it. The two arrows of length 1 carry the grid with them. The point (3, 2) is still 3 steps along the first arrow and 2 steps along the second." %}

Watch the two arrows of length 1 that lie along the axes.

- The arrow to $$(1, 0)$$ lies at the angle 0°. After the turn it lies at the angle β, so its tip is at $$(\cos\beta, \sin\beta)$$. That is the definition of the cosine and the sine.
- The arrow to $$(0, 1)$$ is a quarter turn ahead of the first one, before the turn and after it. By the quarter-turn rule of lesson 6.7 its tip is at $$(-\sin\beta, \cos\beta)$$.

Now take any point $$(x, y)$$. On the paper you reach it from the centre by x steps along the first arrow and y steps along the second. The turn does not change that. The paper is stiff, its squares stay squares, and the point sits where it sat in its grid. So after the turn you still reach it by x steps along the first arrow and y steps along the second, and only the arrows point elsewhere.

- The x steps along the turned first arrow move you $$x\cos\beta$$ to the right and $$x\sin\beta$$ up.
- The y steps along the turned second arrow move you $$y\sin\beta$$ to the left and $$y\cos\beta$$ up.

Together:

$$x' = x\cos\beta - y\sin\beta \qquad y' = x\sin\beta + y\cos\beta$$

This is the **turning rule**, and it is the rule of the photo editor. With x = 120, y = 50 and β = 30° it gives the two lines of the opening.

Read it in words. The new x is the old x made shorter, minus a share of the old height. The new height is a share of the old x, plus the old height made shorter. The two shares are cos β and sin β, the same two numbers for every point of the sheet.

Three quick tests. For β = 0° the rule gives $$(x, y)$$, and nothing moves. For β = 90° it gives $$(-y, x)$$, the quarter turn. For β = 180° it gives $$(-x, -y)$$, the half turn of lesson 6.7.

<div class="callout callout-tip" markdown="1">
**A turn with the clock** is a turn by −β. The cosine is even and the sine is odd, so only the two sine terms change their sign: $$x' = x\cos\beta + y\sin\beta$$ and $$y' = -x\sin\beta + y\cos\beta$$. Photo editors use this form too. The landing places of the old pixels are not whole numbers, and some pixels of the new picture would get no colour. So the program goes through the new pixels and turns each one back, to see where its colour comes from.
</div>

### Step 3: The two sum formulas

Use the turning rule on the point P of Step 1. Its coordinates are $$x = \cos\alpha$$ and $$y = \sin\alpha$$, and after the turn they are $$\cos(\alpha + \beta)$$ and $$\sin(\alpha + \beta)$$:

$$\cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta$$

$$\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta$$

These are the **sum formulas**. They hold for all angles, of any size and sign. The section after these steps proves that without leaning on the stiffness of paper.

Two things make them easy to hold.

- The sine **mixes**: each of its products has one sine and one cosine. The cosine **keeps like with like**: cosine times cosine, and sine times sine.
- The cosine formula has the minus. It has to: for two small positive angles the sum is a larger angle, and a larger angle has a smaller cosine.

Try them on angles whose values you know from lesson 6.3. 75° is 45° + 30°:

$$\begin{aligned} \sin 75° &= \frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2} + \frac{\sqrt2}{2}\cdot\frac12 \\[4pt] &= \frac{\sqrt6 + \sqrt2}{4} \\[4pt] &= 0.9659 \end{aligned}$$

$$\begin{aligned} \cos 75° &= \frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2} - \frac{\sqrt2}{2}\cdot\frac12 \\[4pt] &= \frac{\sqrt6 - \sqrt2}{4} \\[4pt] &= 0.2588 \end{aligned}$$

A calculator agrees, and the squares of the two add up as they must: $$0.9330 + 0.0670 = 1$$.

For two acute angles you can see each product as a length.

{% include figure.html name="asum-stack" caption="The way from O to P by way of Q, for α = 35° and β = 25°. The first leg has the length cos β and rises at the angle α. The second has the length sin β and stands at a right angle to the first." %}

Draw a line that rises at the angle α. On it stands a right triangle with the angle β at O and the hypotenuse 1. Its side OQ lies along the line and has the length cos β. Its side QP stands at a right angle to the line and has the length sin β. The corner P is at the distance 1 from O and at the angle α + β, so its height is $$\sin(\alpha + \beta)$$.

Now walk from O to P by way of Q and count how much each leg lifts you.

- From O to Q you walk the length cos β along a line that rises at the angle α. That lifts you by $$\sin\alpha\cos\beta$$.
- From Q to P you walk the length sin β along a line that is a quarter turn further round. It makes the angle α with the vertical. That lifts you by $$\cos\alpha\sin\beta$$.

The two lifts together are the height of P. That is the sine formula, and each of its products is a piece of the height that you can measure with a ruler. For α = 35° and β = 25° the pieces are 0.5198 and 0.3462, and their sum is 0.8660, which is sin 60°.

The same walk gives the cosine formula. The first leg takes you $$\cos\alpha\cos\beta$$ to the right, and the second takes you $$\sin\alpha\sin\beta$$ back to the left: $$0.7424 - 0.2424 = 0.5$$, which is cos 60°. There is the minus sign again, as a step backwards.

### Step 4: Differences, and a test for the signs

A difference is a sum with a negative angle. Put −β for β, and use $$\cos(-\beta) = \cos\beta$$ and $$\sin(-\beta) = -\sin\beta$$:

$$\cos(\alpha - \beta) = \cos\alpha\cos\beta + \sin\alpha\sin\beta$$

$$\sin(\alpha - \beta) = \sin\alpha\cos\beta - \cos\alpha\sin\beta$$

The first line is the one that problem 13 of lesson 6.3 found from the length of a chord.

The signs of the four formulas are easy to mix up, and there is a test that takes five seconds. **Set β equal to α.** The left sides become $$\cos 0° = 1$$ and $$\sin 0° = 0$$. The right sides become

$$\begin{aligned} &\cos^2\alpha + \sin^2\alpha = 1 \\[4pt] &\sin\alpha\cos\alpha - \cos\alpha\sin\alpha = 0 \end{aligned}$$

Both are right. With the wrong sign the cosine line would read $$\cos^2\alpha - \sin^2\alpha$$, and that is not 1 for most angles.

Look at what the test found on the way. The Pythagorean identity is the difference formula for two equal angles. The other identities of lesson 6.7 are special cases too. Put β = 90° into the sine of a sum:

$$\sin(\alpha + 90°) = \sin\alpha \cdot 0 + \cos\alpha \cdot 1 = \cos\alpha$$

That is the quarter-turn identity. With 180° you get the half turn, and with α = 90° in a difference you get the complement rule. Every mirror and every turn of lesson 6.7 is one of these four lines with a special angle put in.

### Step 5: The tangent of a sum, and the angle between two slopes

Divide the sine of a sum by the cosine of a sum. Then divide the top and the bottom by $$\cos\alpha\cos\beta$$:

$$\begin{aligned} \tan(\alpha + \beta) &= \frac{\sin\alpha\cos\beta + \cos\alpha\sin\beta}{\cos\alpha\cos\beta - \sin\alpha\sin\beta} \\[4pt] &= \frac{\tan\alpha + \tan\beta}{1 - \tan\alpha\tan\beta} \end{aligned}$$

With −β for β, and because the tangent is odd:

$$\tan(\alpha - \beta) = \frac{\tan\alpha - \tan\beta}{1 + \tan\alpha\tan\beta}$$

The division by $$\cos\alpha\cos\beta$$ is allowed where neither cosine is 0. So both formulas need two angles that have a tangent. For $$\tan(90° + 30°)$$ they say nothing, although the value exists. There go back to the sine and the cosine of the sum.

By lesson 6.5 a tangent is a slope: a line that rises at the angle α has the slope tan α. So the second formula finds the angle between two lines from their slopes alone, without finding the angle of either line.

{% include figure.html name="asum-slopes" caption="A roof with the slope 3/4 and a dormer roof with the slope 5/12. The angle between them comes from the two slopes." %}

A roof has the slope $$\tfrac34$$. A dormer, a small roof built out of it, has the slope $$\tfrac{5}{12}$$. The carpenter needs the angle φ between the two, to cut the boards where they meet:

$$\begin{aligned} &\tan\varphi = \frac{\frac34 - \frac{5}{12}}{1 + \frac34 \cdot \frac{5}{12}} = \frac{\frac13}{\frac{21}{16}} = \frac{16}{63} = 0.2540 \\[4pt] &\varphi = 14.25° \end{aligned}$$

The long way agrees: the two roofs rise at $$\arctan\tfrac34 = 36.87°$$ and $$\arctan\tfrac{5}{12} = 22.62°$$, and the difference is 14.25°.

What if the result is negative? For two lines with the slopes 3 and −2 the formula gives

$$\tan\varphi = \frac{3 - (-2)}{1 + 3 \cdot (-2)} = \frac{5}{-5} = -1$$

and the calculator answers −45°. The long way says $$71.57° - (-63.43°) = 135°$$, and that has the tangent −1 as well. Both are right. Two lines that cross make two angles which add up to 180°, here 135° and 45°. Leave out the minus sign, and you have the smaller of the two.

The sum formula says that **slopes do not add**. Build a ramp with the slope 0.1 on ground that already has the slope 0.1. The ramp does not have the slope 0.2 against the level:

$$\frac{0.1 + 0.1}{1 - 0.1 \cdot 0.1} = \frac{0.2}{0.99} = 0.2020$$

For gentle slopes the bottom is nearly 1, and adding is nearly right. For steep ones it is far off. A slope of 0.5 on a slope of 0.5 gives $$\tfrac{1}{0.75} = 1.333$$ and not 1. A slope of 1 on a slope of 1 gives the bottom 0, and the formula has no value. That is as it should be: 45° and 45° make 90°, a wall, and a wall has no slope.

The bottom of the difference formula is 0 when the two slopes multiply to −1. Then the angle between the lines has no tangent, so it is 90°. You may know the rule that two lines are at right angles when their slopes multiply to −1. This is the reason for it.

### Step 6: Double angles

Set β = α in the two sum formulas:

$$\sin 2\alpha = 2\sin\alpha\cos\alpha$$

$$\cos 2\alpha = \cos^2\alpha - \sin^2\alpha$$

Step 1 of lesson 6.7 showed that $$\sin 2\theta$$ is not $$2\sin\theta$$. Now you can see what it is: $$2\sin\theta$$ times $$\cos\theta$$, a factor that is never larger than 1 in size. At 30° that is $$2 \cdot 0.5 \cdot 0.8660 = 0.8660$$, the sine of 60°. For a small angle the factor is close to 1, and doubling the sine is nearly right.

With $$\sin^2\alpha + \cos^2\alpha = 1$$ the cosine line can be written with the cosine alone or with the sine alone. All three forms are in use:

$$\begin{aligned} \cos 2\alpha &= \cos^2\alpha - \sin^2\alpha \\[4pt] &= 2\cos^2\alpha - 1 \\[4pt] &= 1 - 2\sin^2\alpha \end{aligned}$$

The tangent of a sum gives $$\tan 2\alpha = \dfrac{2\tan\alpha}{1 - \tan^2\alpha}$$ in the same way.

**Where the 2θ of the fountain came from.** Lesson 6.6 took a formula on trust: water that leaves a nozzle at the speed v and the angle θ comes down at the distance $$R = v^2\sin 2\theta / g$$. Here is where its double angle comes from. The water moves forward at the speed $$v\cos\theta$$, and it stays in the air for the time $$2v\sin\theta / g$$. That time comes from the laws of falling, which the calculus stages derive. The distance is speed times time:

$$\begin{aligned} R &= v\cos\theta \cdot \frac{2v\sin\theta}{g} \\[4pt] &= \frac{v^2}{g} \cdot 2\sin\theta\cos\theta \\[4pt] &= \frac{v^2}{g}\sin 2\theta \end{aligned}$$

In the product form two wishes pull against each other. A flat jet is fast forward and short in the air. A steep jet is long in the air and slow forward. The table shows the tug of war for v = 12 m/s.

| Angle θ | 15° | 30° | 45° | 60° | 75° |
| --- | --- | --- | --- | --- | --- |
| Speed forward, m/s | 11.591 | 10.392 | 8.485 | 6.000 | 3.106 |
| Time in the air, s | 0.633 | 1.223 | 1.730 | 2.119 | 2.363 |
| Distance, m | 7.34 | 12.71 | 14.68 | 12.71 | 7.34 |

The double-angle form settles it at a glance. $$\sin 2\theta$$ is largest, namely 1, when 2θ is 90°. So the best angle is 45°, for every speed. And a sine has the same value at 2θ and at 180° − 2θ, which means at θ and at 90° − θ. Two angles that add up to 90° throw equally far, as 30° and 60° do in the table. Lesson 6.6 found the pair 16.51° and 73.49° for the fountain. Now you know why they are complements.

{% include figure.html name="asum-double" caption="The distance of the jet against its angle, for 12 m/s. The curve is a sine of the double angle: it peaks at 45° and is its own mirror image there." %}

### Step 7: Squares of waves, and half angles

Take the last two forms of $$\cos 2\alpha$$ and solve them for the squares:

$$\cos^2\alpha = \tfrac12(1 + \cos 2\alpha) \qquad \sin^2\alpha = \tfrac12(1 - \cos 2\alpha)$$

These say something that is hard to see in any other way. **The square of a sine wave is again a wave.** It is a cosine wave turned upside down, with the midline ½ and the amplitude ½, and it runs twice as fast.

{% include figure.html name="asum-square" caption="A sine wave and its square. The square never goes below 0, swings about the midline ½, and has two periods where the sine has one." %}

So over a full period sin² spends as much above ½ as below it, in the same shape, and its average is exactly ½. Lesson 6.4 found that average from twelve values, to explain the 230 volts of the mains. Here it is for every period and without a single value. The learning-rate schedule of lesson 6.7, $$\tfrac12(1 + \cos x)$$, is $$\cos^2\tfrac{x}{2}$$ in other clothes, which is why it runs from 1 to 0 and never below.

The two formulas trade a square for a double angle. They are called the formulas for **lowering a power**, and the calculus stages need them often.

Read them from right to left with θ for 2α, and they give the sine and the cosine of half an angle:

$$\cos\frac{\theta}{2} = \pm\sqrt{\frac{1 + \cos\theta}{2}} \qquad \sin\frac{\theta}{2} = \pm\sqrt{\frac{1 - \cos\theta}{2}}$$

The ± is the price of the square root, as in Step 8 of lesson 6.7. The formula gives the size, and the quadrant of θ/2 gives the sign. For θ = 30°:

$$\sin 15° = \sqrt{\frac{1 - 0.8660}{2}} = \sqrt{0.0670} = 0.2588$$

The sign is plus because 15° lies in the first quadrant. The value is the cos 75° of Step 3, as it must be for two complements.

The tangent of half an angle needs no root. Multiply the top and the bottom of $$\sin\tfrac{\theta}{2} / \cos\tfrac{\theta}{2}$$ by $$2\cos\tfrac{\theta}{2}$$:

$$\tan\frac{\theta}{2} = \frac{2\sin\frac{\theta}{2}\cos\frac{\theta}{2}}{2\cos^2\frac{\theta}{2}} = \frac{\sin\theta}{1 + \cos\theta}$$

The top is a double-angle formula and the bottom is a lowered power. Example 2 of lesson 6.7 showed that this fraction equals $$\tfrac{1 - \cos\theta}{\sin\theta}$$. So the two recipes of that example were both the tangent of half the angle. For 30°: $$\tfrac{0.5}{1.8660} = 0.268$$, which is tan 15°.

### Step 8: Products into sums

Write the sine of a sum and the sine of a difference under each other and add them. The terms $$\cos\alpha\sin\beta$$ cancel:

$$\sin(\alpha + \beta) + \sin(\alpha - \beta) = 2\sin\alpha\cos\beta$$

Do the same with the two cosine formulas, once adding and once subtracting. Divided by 2, the three results are the **product-to-sum formulas**:

$$\sin\alpha\cos\beta = \tfrac12\,[\sin(\alpha + \beta) + \sin(\alpha - \beta)]$$

$$\cos\alpha\cos\beta = \tfrac12\,[\cos(\alpha - \beta) + \cos(\alpha + \beta)]$$

$$\sin\alpha\sin\beta = \tfrac12\,[\cos(\alpha - \beta) - \cos(\alpha + \beta)]$$

A test with numbers: $$\cos 50° \cos 10° = 0.6428 \cdot 0.9848 = 0.6330$$, and $$\tfrac12(\cos 40° + \cos 60°) = \tfrac12(0.7660 + 0.5) = 0.6330$$.

The meaning shows when the two angles are waves. Take a wave of 5 Hz and a wave of 3 Hz, with t in seconds, and multiply them:

$$\begin{aligned} &\cos(2\pi \cdot 5t)\,\cos(2\pi \cdot 3t) \\[4pt] &\quad = \tfrac12\cos(2\pi \cdot 2t) + \tfrac12\cos(2\pi \cdot 8t) \end{aligned}$$

The product is a wave of 2 Hz plus a wave of 8 Hz. Those are the difference and the sum of the two frequencies. Nothing is left at 5 Hz or at 3 Hz. **Multiplying two waves moves their frequencies.** Every radio and every phone uses this to carry a signal from one frequency to another, and Example 2 shows how.

{% include figure.html name="asum-product" caption="Above, a wave of 5 Hz times a wave of 3 Hz. Below, the two waves that the product is made of: 2 Hz and 8 Hz, each with half the amplitude." %}

When the two waves have the same frequency, the difference is 0 Hz, and a wave of 0 Hz is a constant. That is the lowered power of Step 7 again: $$\sin\alpha\sin\alpha = \tfrac12(1 - \cos 2\alpha)$$. Example 1 uses it for electrical power.

Read from right to left, the formulas turn a sum of two waves into a product. Lesson 6.11 does that, and hears beats.

### Step 9: Two formulas to keep, the rest to rebuild

This lesson has put more than a dozen formulas on the page. Nobody needs to carry them. Carry the two sum formulas, and rebuild each of the others with one move.

{% include figure.html name="asum-family" caption="The family of this lesson. Every formula comes from the two sum formulas by the move written on its arrow." %}

| You have | You want | Reach for |
| --- | --- | --- |
| a point and a turn | the new point | the turning rule |
| the sine and cosine of two angles | those of their sum or difference | the sum formulas |
| two slopes | the angle between the lines | the tangent of a difference |
| sin θ cos θ, or cos² θ − sin² θ | one function of one angle | a double angle |
| the square of a sine or cosine | no square | lowering the power |
| cos θ | a function of θ/2 | a half angle, with the sign from the quadrant |
| a product of two waves | single waves | product to sum |

## Where the formula comes from

Step 2 got the turning rule from a picture: a stiff sheet keeps its grid. That is convincing, and a proof should lean on less. This one leans only on the distance formula and on the fact that a turn does not change a distance.

**The cosine of a difference.** Let A and B be the points of the unit circle at the angles α and β. Problem 13 of lesson 6.3 worked out the square of the chord between them from their coordinates:

$$\begin{aligned} d^2 &= (\cos\alpha - \cos\beta)^2 + (\sin\alpha - \sin\beta)^2 \\[4pt] &= 2 - 2\,(\cos\alpha\cos\beta + \sin\alpha\sin\beta) \end{aligned}$$

Now turn the picture by −β. B goes to the angle 0°, which is the point $$(1, 0)$$, and A goes to the angle α − β. The chord is as long as before:

$$\begin{aligned} d^2 &= (\cos(\alpha - \beta) - 1)^2 + \sin^2(\alpha - \beta) \\[4pt] &= 2 - 2\cos(\alpha - \beta) \end{aligned}$$

The two right sides are the same $$d^2$$, so

$$\cos(\alpha - \beta) = \cos\alpha\cos\beta + \sin\alpha\sin\beta$$

No step asked where the two angles lie. The formula holds for all angles.

**The other three.** Put −β for β, and the even cosine and the odd sine give $$\cos(\alpha + \beta)$$. For the sine, use the complement rule of lesson 6.7, $$\sin x = \cos(90° - x)$$:

$$\begin{aligned} \sin(\alpha + \beta) &= \cos((90° - \alpha) - \beta) \\[4pt] &= \cos(90° - \alpha)\cos\beta \\[4pt] &\quad {} + \sin(90° - \alpha)\sin\beta \\[4pt] &= \sin\alpha\cos\beta + \cos\alpha\sin\beta \end{aligned}$$

Put −β for β once more, and you have $$\sin(\alpha - \beta)$$.

**The turning rule.** A point $$(x, y)$$ at the distance r from the centre and at the angle α has $$x = r\cos\alpha$$ and $$y = r\sin\alpha$$. After a turn by β it is at the same distance and at the angle α + β. Multiply the two sum formulas by r:

$$\begin{aligned} x' &= r\cos\alpha\cos\beta - r\sin\alpha\sin\beta = x\cos\beta - y\sin\beta \\[4pt] y' &= r\sin\alpha\cos\beta + r\cos\alpha\sin\beta = x\sin\beta + y\cos\beta \end{aligned}$$

The r and the α have gone into x and y. That is why the photo editor never needs them.

<div class="callout callout-tip" markdown="1">
**What to keep.** The two sum formulas: the sine mixes, the cosine keeps like with like and has the minus. The test β = α for a sign. The six moves of Step 9. Everything else on this page is one line away from those.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The power of a motor comes in waves

The mains voltage is $$v = 325\sin(\omega t)$$ volts, with 50 periods a second, as in lesson 6.4. The angle ωt grows by 18° in every millisecond. A motor draws the current $$i = 5.0\sin(\omega t - 36.87°)$$ amperes: a sine wave of the same frequency that runs 36.87° behind the voltage. The power that flows into the motor at any moment is the product $$p = v \cdot i$$, in watts.

- (a) Write the power as a constant plus a single wave.
- (b) What is the average power?
- (c) How often in a second does the power swing, and between which values?
- (d) An electric heater draws a current with the same amplitude and no delay. What changes?

**Asked.** A product of two sine waves, rewritten so that its average and its swing can be read off.

**Plan.** The product of two sines is the third product-to-sum formula of Step 8. Its difference term will have no t in it, and that term will be the average.

**Work.** (a) The product is $$325 \cdot 5.0\,\sin A \sin B = 1625\sin A\sin B$$ with $$A = \omega t$$ and $$B = \omega t - 36.87°$$. Then $$A - B = 36.87°$$ and $$A + B = 2\omega t - 36.87°$$:

$$\begin{aligned} p &= \tfrac12 \cdot 1625\,[\cos 36.87° - \cos(2\omega t - 36.87°)] \\[4pt] &= 650 - 812.5\cos(2\omega t - 36.87°) \end{aligned}$$

The constant is $$812.5 \cdot \cos 36.87° = 812.5 \cdot 0.8 = 650$$.

(b) A cosine wave has the average 0 over each of its periods. So the average of p is the constant, 650 W.

(c) The wave has 2ωt where the voltage has ωt. It runs twice as fast as the voltage: 100 swings in a second. It swings 812.5 W to each side of 650 W, so between −162.5 W and 1462.5 W.

The smallest value is negative. For a part of each swing, energy flows from the motor back into the mains. The power is below 0 while $$\cos(2\omega t - 36.87°)$$ is above 0.8, and that is while ωt runs from 0° to 36.87°. In that stretch the voltage has already changed its sign, and the current, which runs behind, has not yet. It lasts $$\tfrac{36.87}{18} = 2.05$$ ms out of every 10 ms.

(d) With no delay, B is A, and the product is a square:

$$p = 1625\sin^2(\omega t) = 812.5 - 812.5\cos(2\omega t)$$

That is the lowered power of Step 7. The average is 812.5 W, and the power swings between 0 and 1625 W. It never goes below 0. A heater takes energy and gives none back.

{% include figure.html name="asum-power" caption="The voltage, the current that runs behind it, and their product. The power swings twice in each period of the voltage, about the average 650 W, and dips below 0 for 2 ms in every 10." %}

**Close.** Check one moment by going back to the product. At t = 5 ms the angle ωt is 90° and the voltage is at its peak, 325 V. The current is $$5.0\sin 53.13° = 5.0 \cdot 0.8 = 4.0$$ A. So $$p = 325 \cdot 4.0 = 1300$$ W. The formula gives $$650 - 812.5\cos 143.13° = 650 + 812.5 \cdot 0.8 = 1300$$ W.

Two things are worth keeping. Power from the mains is not steady. It arrives 100 times a second, which is why a poor lamp flickers at 100 Hz and not at 50. And the average power is $$\tfrac12 \cdot 325 \cdot 5.0 \cdot \cos 36.87°$$: half the product of the two amplitudes, times the cosine of the delay. That cosine is the power factor of problem 8 in lesson 6.7. Nobody put it in. It is the term of the product-to-sum formula that has no t.

**Answer:** (a) $$p = 650 - 812.5\cos(2\omega t - 36.87°)$$ W. (b) 650 W. (c) 100 times a second, between −162.5 W and 1462.5 W. (d) The average rises to 812.5 W, and the power swings between 0 and 1625 W.

### Example 2: A radio moves a station

An FM station sends on 98.5 MHz. At such a high frequency a radio cannot cut one station cleanly out of the band. So it first moves the station down to a fixed frequency, 10.7 MHz, where a sharp filter sits. To do that it makes a wave of its own, at 109.2 MHz, and multiplies the incoming signal by it. A part that multiplies two signals is called a mixer.

- (a) Which frequencies does the product hold?
- (b) The listener wants the station on 101.3 MHz instead. What must the radio change?
- (c) Another transmitter sends on 119.9 MHz. What does the mixer make of it while the radio is set for 98.5 MHz?
- (d) The FM band runs from 87.5 to 108 MHz. Why is 10.7 MHz a good choice for the fixed frequency?

**Asked.** The frequencies in a product of two waves, and what they mean for the design of a receiver.

**Plan.** Write both waves as cosines, with t in microseconds, so that a frequency of f MHz gives the angle 2πft. The product-to-sum formula for two cosines then says that the product holds the difference and the sum of the two frequencies.

**Work.** (a)

$$\begin{aligned} &\cos(2\pi \cdot 98.5\,t)\cos(2\pi \cdot 109.2\,t) \\[4pt] &\quad = \tfrac12\cos(2\pi \cdot 10.7\,t) + \tfrac12\cos(2\pi \cdot 207.7\,t) \end{aligned}$$

The difference is $$109.2 - 98.5 = 10.7$$ MHz, and the sum is 207.7 MHz. The filter lets the wave of 10.7 MHz through and stops the other. The station has moved from 98.5 MHz to 10.7 MHz, with everything that it carries.

(b) Only its own wave. The filter stays at 10.7 MHz, so the radio's wave must lie 10.7 MHz above the wanted station: $$101.3 + 10.7 = 112.0$$ MHz. The tuning knob changes one frequency inside the radio and nothing else.

Your move: work out (c). For (d), find which second frequency lands on 10.7 MHz when the radio is set for a station at f, and see where it lies for the stations of the band. Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

(c) The product of the waves of 119.9 MHz and 109.2 MHz holds the difference, 10.7 MHz, and the sum, 229.1 MHz. The difference is 10.7 MHz again. The mixer cannot tell a station that lies 10.7 MHz below its own wave from one that lies 10.7 MHz above it. The reason is in the formula: $$\cos(\alpha - \beta) = \cos(\beta - \alpha)$$, because a cosine is even. The sign of the difference is lost. Both transmitters pass the filter and are heard on top of each other. The unwanted one is called the **image**.

(d) For a station at f the radio's wave is at f + 10.7, and the image is at f + 21.4 MHz. For the lowest station of the band that is $$87.5 + 21.4 = 108.9$$ MHz, which is already above the top of the band. For every other station the image lies higher still. So no FM station can be the image of another one, and a simple filter in front of the mixer that passes only the band keeps all images out.

The rule behind the number: twice the fixed frequency, 21.4 MHz, is more than the width of the band, 20.5 MHz. With a fixed frequency of 5 MHz the image of a station at 90 MHz would be at 100 MHz, in the middle of the band.

</details>

{% include figure.html name="asum-mixer" caption="Frequencies before and after the mixer. The wanted station and its image lie 10.7 MHz to either side of the radio's own wave, and both land on 10.7 MHz. The image lies outside the FM band." %}

**Close.** Check (a) at one moment, t = 0.01 microseconds. A frequency of 1 MHz then gives the angle 3.6°. The four angles are 354.6°, 393.12°, 38.52° and 747.72°. The left side is $$\cos 354.6° \cdot \cos 393.12° = 0.9956 \cdot 0.8375 = 0.8338$$. The right side is $$\tfrac12(\cos 38.52° + \cos 747.72°) = \tfrac12(0.7824 + 0.8852) = 0.8338$$.

This way of building a receiver goes back to Edwin Armstrong in 1918. The lesson of part (c) is general: a product-to-sum formula tells you everything that comes out of a multiplication, and the part that you did not ask for comes out as well.

**Answer:** (a) 10.7 MHz and 207.7 MHz. (b) Its own wave, to 112.0 MHz. (c) 10.7 MHz again, and 229.1 MHz, so it is heard as well. (d) Twice 10.7 MHz is more than the width of the band, so every image lies outside the band.

### Example 3: Off the usual path. A gearbox that halves the angle

A motor turns an arm through a gearbox that halves the angle: when the motor shaft has turned by θ, the arm has turned by θ/2. A sensor on the motor shaft reports the direction of the shaft as two numbers, $$\cos\theta = 0.28$$ and $$\sin\theta = -0.96$$. From these the program is to work out the direction of the arm, $$\cos\tfrac{\theta}{2}$$ and $$\sin\tfrac{\theta}{2}$$.

- (a) Find the sizes of $$\cos\tfrac{\theta}{2}$$ and $$\sin\tfrac{\theta}{2}$$.
- (b) Which signs can the two have? Use the sine of a double angle.
- (c) How many directions are left for the arm? Give them as angles.
- (d) What does the program need in addition?

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The half-angle formulas of Step 7:

$$\begin{aligned} \cos\frac{\theta}{2} &= \pm\sqrt{\frac{1 + 0.28}{2}} = \pm\sqrt{0.64} = \pm 0.8 \\[4pt] \sin\frac{\theta}{2} &= \pm\sqrt{\frac{1 - 0.28}{2}} = \pm\sqrt{0.36} = \pm 0.6 \end{aligned}$$

(b) The double-angle formula ties the two signs together. $$\sin\theta = 2\sin\tfrac{\theta}{2}\cos\tfrac{\theta}{2}$$ is −0.96, a negative number, so the two factors have opposite signs. That leaves two choices for the pair (cosine, sine): $$(0.8, -0.6)$$ and $$(-0.8, 0.6)$$.

(c) Two directions, and they are exactly opposite: −36.87° and 143.13°.

Both are real. The numbers of the sensor fit θ = −73.74°, and they fit θ = 286.26°, a full turn later, equally well. For the motor shaft those two are the same direction. For the arm they are half a turn apart, because half of a full turn is a half turn.

{% include figure.html name="asum-gear" caption="One direction of the motor shaft, two directions of the arm. A full turn of the shaft moves the arm to the opposite side." %}

(d) The number of full turns that the motor shaft has made, or a mark on the arm itself that says which half it is in. This is one reason why many machines begin with a slow run to a known mark when they are switched on.

**Check.** Double both candidates again. $$\cos\theta = \cos^2\tfrac{\theta}{2} - \sin^2\tfrac{\theta}{2} = 0.64 - 0.36 = 0.28$$ for both. $$\sin\theta = 2 \cdot 0.8 \cdot (-0.6) = -0.96$$ for the first, and $$2 \cdot (-0.8) \cdot 0.6 = -0.96$$ for the second. Both pass every test that uses only cos θ and sin θ. That is the point of the example.

**The wrong turn.** Taking the plus sign in both half-angle formulas, "because a root is positive": the pair $$(0.8, 0.6)$$, the arm at 36.87°. That is neither of the two possible directions. Doubled, it gives $$\sin\theta = +0.96$$. A second wrong turn is quieter. θ lies in the fourth quadrant, where the cosine is positive and the sine negative, so the program takes $$(0.8, -0.6)$$. That is one of the two candidates, and the program has no ground for preferring it.

*How to notice:* a half-angle formula has a ± in it, and a ± is a question that the formula does not answer. Double your result again and compare it with what you were given: that settles the two signs against each other. Then ask whether you know the angle, or only its point on the circle. Halving needs the angle.

**Answer:** (a) 0.8 and 0.6. (b) Opposite signs. (c) Two, opposite each other: −36.87°, with $$(0.8, -0.6)$$, and 143.13°, with $$(-0.8, 0.6)$$. (d) The number of full turns of the motor shaft, or a mark on the arm.

</details>

## What people get wrong

- **The sine of a sum taken for the sum of the sines.** *How to notice:* try 60° + 60°. The sum of the sines is 1.73, and no sine is larger than 1.
- **A wrong sign in a sum or difference formula.** *How to notice:* set β = α. The cosine of a difference must give 1 and the sine must give 0.
- **$$\sin 2\theta$$ taken for $$2\sin\theta$$, or $$\cos 2\theta$$ for $$2\cos\theta$$.** *How to notice:* try 0°. $$\cos 0°$$ is 1, and $$2\cos 0°$$ is 2.
- **The value halved where the angle was to be halved.** $$\sin\tfrac{\theta}{2}$$ is not $$\tfrac12\sin\theta$$. *How to notice:* try 180°. $$\sin 90°$$ is 1, and half of $$\sin 180°$$ is 0.
- **The sign of a half angle taken from the quadrant of θ.** It comes from the quadrant of θ/2, and that needs the angle itself. *How to notice:* double your result again, as in Example 3.
- **Slopes added.** A slope of 0.5 on a slope of 0.5 is 1.33 and not 1. *How to notice:* think of 45° on 45°. The slopes 1 and 1 would add to 2, and the truth is a wall.
- **The ½ forgotten in a product-to-sum formula, or the sum and the difference swapped.** *How to notice:* set β = 0°. The product $$\cos\alpha\cos 0°$$ must come out as $$\cos\alpha$$.
- **The square of a wave given the frequency of the wave.** sin² swings twice as fast as the sine, and about ½, not about 0. *How to notice:* a square is never negative, so its average cannot be 0.
- **The turning rule used on a screen whose y points down.** The picture then turns the other way. *How to notice:* turn the point (1, 0) by 90° and look where it lands.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the exact value, and check it with a calculator.

- (a) $$\sin 15°$$
- (b) $$\cos 105°$$
- (c) $$\tan 75°$$
- (d) $$\sin 195°$$
- (e) $$\cos 255°$$
- (f) $$\tan 15°$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 15° is 45° − 30°:

$$\begin{aligned} \sin(45° - 30°) &= \frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2} - \frac{\sqrt2}{2}\cdot\frac12 \\[4pt] &= \frac{\sqrt6 - \sqrt2}{4} \\[4pt] &= 0.2588 \end{aligned}$$

(b) 105° is 60° + 45°:

$$\begin{aligned} \cos(60° + 45°) &= \frac12\cdot\frac{\sqrt2}{2} - \frac{\sqrt3}{2}\cdot\frac{\sqrt2}{2} \\[4pt] &= \frac{\sqrt2 - \sqrt6}{4} \\[4pt] &= -0.2588 \end{aligned}$$

(c) With $$\tan 30° = \tfrac{1}{\sqrt3}$$, and then with $$\sqrt3 + 1$$ times top and bottom:

$$\begin{aligned} \tan(45° + 30°) &= \frac{1 + \frac{1}{\sqrt3}}{1 - \frac{1}{\sqrt3}} = \frac{\sqrt3 + 1}{\sqrt3 - 1} \\[4pt] &= \frac{(\sqrt3 + 1)^2}{2} = 2 + \sqrt3 \\[4pt] &= 3.732 \end{aligned}$$

(d) 195° is 180° + 15°, and a half turn changes the sign: $$-\sin 15° = \tfrac{\sqrt2 - \sqrt6}{4} = -0.2588$$.

(e) 255° is 180° + 75°: $$-\cos 75° = \tfrac{\sqrt2 - \sqrt6}{4} = -0.2588$$, with cos 75° from Step 3.

(f) As in (c), with the signs changed:

$$\begin{aligned} \tan(45° - 30°) &= \frac{\sqrt3 - 1}{\sqrt3 + 1} = \frac{(\sqrt3 - 1)^2}{2} \\[4pt] &= 2 - \sqrt3 = 0.2679 \end{aligned}$$

**Check.** 75° and 15° are complements, so their tangents must be reciprocals: $$(2 + \sqrt3)(2 - \sqrt3) = 4 - 3 = 1$$. The answers to (b), (d) and (e) are equal, and they should be: the three angles have the same reference angle as 75° or its complement, and each lies where its function is negative.

**Answer:** (a) $$\tfrac{\sqrt6 - \sqrt2}{4} \approx 0.2588$$. (b), (d) and (e) $$\tfrac{\sqrt2 - \sqrt6}{4} \approx -0.2588$$. (c) $$2 + \sqrt3 \approx 3.732$$. (f) $$2 - \sqrt3 \approx 0.2679$$.

</details>

**2.** The angle α lies in the first quadrant and has $$\sin\alpha = \tfrac{5}{13}$$. The angle β lies in the second quadrant and has $$\cos\beta = -\tfrac{8}{17}$$.

- (a) Find $$\cos\alpha$$ and $$\sin\beta$$.
- (b) Find $$\sin(\alpha + \beta)$$ and $$\cos(\alpha + \beta)$$. In which quadrant does α + β lie?
- (c) Find $$\sin(\alpha - \beta)$$ and $$\cos(\alpha - \beta)$$. In which quadrant does α − β lie?
- (d) Find $$\tan(\alpha + \beta)$$ with the tangent formula, and compare it with (b).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\cos\alpha = \sqrt{1 - \tfrac{25}{169}} = \tfrac{12}{13}$$, with the plus sign of the first quadrant. $$\sin\beta = \sqrt{1 - \tfrac{64}{289}} = \tfrac{15}{17}$$, with the plus sign of the second.

(b) The two denominators multiply to $$13 \cdot 17 = 221$$.

$$\sin(\alpha + \beta) = \tfrac{5}{13}\cdot\left(-\tfrac{8}{17}\right) + \tfrac{12}{13}\cdot\tfrac{15}{17} = \tfrac{-40 + 180}{221} = \tfrac{140}{221}$$

$$\cos(\alpha + \beta) = \tfrac{12}{13}\cdot\left(-\tfrac{8}{17}\right) - \tfrac{5}{13}\cdot\tfrac{15}{17} = \tfrac{-96 - 75}{221} = -\tfrac{171}{221}$$

The sine is positive and the cosine negative: the second quadrant.

(c) Only the signs in the middle change.

$$\begin{aligned} &\sin(\alpha - \beta) = \tfrac{-40 - 180}{221} = -\tfrac{220}{221} \\[4pt] &\cos(\alpha - \beta) = \tfrac{-96 + 75}{221} = -\tfrac{21}{221} \end{aligned}$$

Both are negative: the third quadrant.

(d) $$\tan\alpha = \tfrac{5}{12}$$ and $$\tan\beta = -\tfrac{15}{8}$$.

$$\tan(\alpha + \beta) = \frac{\frac{5}{12} - \frac{15}{8}}{1 + \frac{5}{12}\cdot\frac{15}{8}} = \frac{-\frac{35}{24}}{\frac{171}{96}} = -\frac{140}{171}$$

That is $$\tfrac{140}{221}$$ divided by $$-\tfrac{171}{221}$$, as it must be.

**Check.** A sine and a cosine of the same angle must give 1 when their squares are added: $$140^2 + 171^2 = 19600 + 29241 = 48841 = 221^2$$, and $$220^2 + 21^2 = 48400 + 441 = 48841$$. With a calculator, α = 22.62° and β = 118.07°. Their sum is 140.69°, in the second quadrant, and $$\sin 140.69° = 0.6335 = \tfrac{140}{221}$$.

**Answer:** (a) $$\tfrac{12}{13}$$ and $$\tfrac{15}{17}$$. (b) $$\tfrac{140}{221}$$ and $$-\tfrac{171}{221}$$, second quadrant. (c) $$-\tfrac{220}{221}$$ and $$-\tfrac{21}{221}$$, third quadrant. (d) $$-\tfrac{140}{171}$$.

</details>

**3.** The angle θ lies in the second quadrant and has $$\sin\theta = 0.28$$.

- (a) Find $$\cos\theta$$.
- (b) Find $$\sin 2\theta$$, $$\cos 2\theta$$ and $$\tan 2\theta$$.
- (c) In which quadrant does 2θ lie?
- (d) Find $$\cos 4\theta$$.
- (e) Write 3θ as 2θ + θ and find a formula for $$\cos 3\theta$$ that has only $$\cos\theta$$ in it. Then work out $$\cos 3\theta$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\cos\theta = -\sqrt{1 - 0.0784} = -\sqrt{0.9216} = -0.96$$. The minus is the sign of the second quadrant.

(b) $$\sin 2\theta = 2 \cdot 0.28 \cdot (-0.96) = -0.5376$$. $$\cos 2\theta = 1 - 2 \cdot 0.0784 = 0.8432$$. $$\tan 2\theta = \tfrac{-0.5376}{0.8432} = -0.6376$$.

(c) The sine is negative and the cosine positive: the fourth quadrant.

(d) 4θ is the double of 2θ: $$\cos 4\theta = 2\cos^2 2\theta - 1 = 2 \cdot 0.8432^2 - 1 = 0.4220$$.

(e) Write c for $$\cos\theta$$ and s for $$\sin\theta$$.

$$\begin{aligned} \cos 3\theta &= \cos 2\theta\cos\theta - \sin 2\theta\sin\theta \\[4pt] &= (2c^2 - 1)\,c - 2sc \cdot s \\[4pt] &= 2c^3 - c - 2c\,(1 - c^2) = 4c^3 - 3c \end{aligned}$$

With c = −0.96: $$4 \cdot (-0.884736) + 2.88 = -0.6589$$.

**Check.** A calculator gives θ = 163.74°. Then 2θ = 327.48°, which is in the fourth quadrant, and 3θ = 491.22°, which is 131.22° and a full turn. $$\cos 131.22° = -0.659$$, the same to three decimals.

**Answer:** (a) −0.96. (b) −0.5376, 0.8432 and −0.6376. (c) The fourth. (d) 0.4220. (e) $$\cos 3\theta = 4\cos^3\theta - 3\cos\theta$$, and here −0.6589.

</details>

**4.** Half angles and lowered powers.

- (a) Find the exact values of $$\sin 22.5°$$, $$\cos 22.5°$$ and $$\tan 22.5°$$.
- (b) Write $$\cos^2 3x$$ without a square.
- (c) Write $$\sin^2 x\cos^2 x$$ without a square and without a product.
- (d) In Example 1 of lesson 6.7 the fraction $$\tfrac12\cos^2\theta\sin^2\theta$$ of a lamp's light passed three filters. Use (c) to find the best angle and the largest fraction without an inequality.
- (e) Write $$\sin^4 x$$ as a constant plus single waves. What is its average over a period?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 22.5° is half of 45°, and it lies in the first quadrant, so both roots are positive.

$$\begin{aligned} \sin 22.5° &= \sqrt{\frac{1 - \frac{\sqrt2}{2}}{2}} = \frac{\sqrt{2 - \sqrt2}}{2} = 0.3827 \\[4pt] \cos 22.5° &= \frac{\sqrt{2 + \sqrt2}}{2} = 0.9239 \end{aligned}$$

The tangent needs no root in a root:

$$\begin{aligned} \tan 22.5° &= \frac{\sin 45°}{1 + \cos 45°} = \frac{\frac{\sqrt2}{2}}{1 + \frac{\sqrt2}{2}} \\[4pt] &= \frac{\sqrt2}{2 + \sqrt2} = \sqrt2 - 1 = 0.4142 \end{aligned}$$

The last step multiplies the top and the bottom by $$2 - \sqrt2$$.

(b) $$\tfrac12(1 + \cos 6x)$$. The angle doubles, whatever it is.

(c) First the product: $$\sin x\cos x = \tfrac12\sin 2x$$. Then the square: $$\tfrac14\sin^2 2x = \tfrac18(1 - \cos 4x)$$.

(d) By (c) the fraction is $$\tfrac12 \cdot \tfrac14\sin^2 2\theta = \tfrac18\sin^2 2\theta$$. A squared sine is at most 1, and it is 1 when 2θ = 90°. So the best angle is 45°, and then one eighth of the light passes. That is the answer of lesson 6.7 in one line.

(e) Square the lowered power, and lower the new square as well:

$$\begin{aligned} &\sin^4 x = \tfrac14(1 - \cos 2x)^2 \\[4pt] &\quad = \tfrac14\left(1 - 2\cos 2x + \tfrac12(1 + \cos 4x)\right) \\[4pt] &\quad = \tfrac38 - \tfrac12\cos 2x + \tfrac18\cos 4x \end{aligned}$$

The two waves average to 0, so the average is $$\tfrac38$$.

**Check.** (a) $$0.3827^2 + 0.9239^2 = 0.1465 + 0.8536 = 1.0001$$, which is 1 up to the rounding. (e) At x = 30°: $$\sin^4 30° = \tfrac{1}{16} = 0.0625$$, and $$0.375 - 0.5 \cdot 0.5 + 0.125 \cdot (-0.5) = 0.0625$$.

**Answer:** (a) $$\tfrac{\sqrt{2 - \sqrt2}}{2} \approx 0.3827$$, $$\tfrac{\sqrt{2 + \sqrt2}}{2} \approx 0.9239$$ and $$\sqrt2 - 1 \approx 0.4142$$. (b) $$\tfrac12(1 + \cos 6x)$$. (c) $$\tfrac18(1 - \cos 4x)$$. (d) 45°, one eighth. (e) $$\tfrac38 - \tfrac12\cos 2x + \tfrac18\cos 4x$$, with the average $$\tfrac38$$.

</details>

**5.** Products into sums.

- (a) Write $$\sin 5x\cos 3x$$ as a sum.
- (b) Find the exact value of $$\cos 75°\cos 15°$$.
- (c) Find the exact value of $$\sin 75°\sin 15°$$.
- (d) Find the exact value of $$\sin 52.5°\cos 7.5°$$.
- (e) Which frequencies does $$2\cos(2\pi \cdot 440\,t)\cos(2\pi \cdot 3\,t)$$ hold, with t in seconds?
- (f) Use a product-to-sum formula on $$\sin x \cdot \sin x$$. Which formula of Step 7 comes out?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac12(\sin 8x + \sin 2x)$$.

(b) $$\tfrac12(\cos 60° + \cos 90°) = \tfrac12\left(\tfrac12 + 0\right) = \tfrac14$$.

(c) $$\tfrac12(\cos 60° - \cos 90°) = \tfrac14$$.

(d) $$\tfrac12(\sin 60° + \sin 45°) = \tfrac{\sqrt3 + \sqrt2}{4} = 0.7866$$.

(e) $$\cos(2\pi \cdot 437\,t) + \cos(2\pi \cdot 443\,t)$$: a wave of 437 Hz and a wave of 443 Hz, each with the amplitude 1. There is nothing at 440 Hz and nothing at 3 Hz.

(f) $$\sin x\sin x = \tfrac12(\cos 0 - \cos 2x) = \tfrac12(1 - \cos 2x)$$. That is the lowered power of the sine.

**Check.** (b) and (c) are equal because 75° and 15° are complements: $$\cos 75°\cos 15° = \sin 15°\sin 75°$$. With a calculator, (d) is $$0.7934 \cdot 0.9914 = 0.7866$$.

**Answer:** (a) $$\tfrac12(\sin 8x + \sin 2x)$$. (b) $$\tfrac14$$. (c) $$\tfrac14$$. (d) $$\tfrac{\sqrt3 + \sqrt2}{4} \approx 0.7866$$. (e) 437 Hz and 443 Hz. (f) $$\sin^2 x = \tfrac12(1 - \cos 2x)$$.

</details>

### In the wild

**6.** A map on a phone shows north at the top. You walk on the bearing 30°, and you switch the map to "direction of travel at the top". The phone then turns the map about your own position by 30° against the clock. Places are given by their distances to the east and to the north of you, in metres: a café at $$(250, 600)$$ and a station at $$(-400, 300)$$.

- (a) Where are the café and the station on the turned map?
- (b) Check that both have kept their distance from you.
- (c) Is the café to the left or to the right of your direction of travel, and by how many degrees?
- (d) You change your bearing to 50°, and the map turns a further 20° against the clock. Turn the café's new position by 20°. Compare the result with one turn of its first position by 50°.
- (e) Rows of pixels on a screen are counted from the top: y grows downwards. A programmer uses the turning rule unchanged with that y. Which way does the map turn on the screen?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With $$\cos 30° = 0.8660$$ and $$\sin 30° = 0.5$$. The café:

$$\begin{aligned} x' &= 250 \cdot 0.8660 - 600 \cdot 0.5 \\[4pt] &= 216.5 - 300 = -83.5 \\[4pt] y' &= 250 \cdot 0.5 + 600 \cdot 0.8660 \\[4pt] &= 125 + 519.6 = 644.6 \end{aligned}$$

The station:

$$\begin{aligned} x' &= -400 \cdot 0.8660 - 300 \cdot 0.5 \\[4pt] &= -346.4 - 150 = -496.4 \\[4pt] y' &= -400 \cdot 0.5 + 300 \cdot 0.8660 \\[4pt] &= -200 + 259.8 = 59.8 \end{aligned}$$

(b) The café was at $$\sqrt{250^2 + 600^2} = 650$$ m, and it is at $$\sqrt{83.5^2 + 644.6^2} = \sqrt{422481} = 650.0$$ m. The station was at 500 m, and it is at $$\sqrt{496.4^2 + 59.8^2} = \sqrt{249989} = 500.0$$ m.

(c) Its x' is negative, so it is to the left. The angle from straight ahead is $$\arctan\tfrac{83.5}{644.6} = 7.38°$$. The long way agrees: the bearing of the café is $$\operatorname{atan2}(250, 600) = 22.62°$$, and that is 7.38° less than your 30°.

(d) With $$\cos 20° = 0.9397$$ and $$\sin 20° = 0.3420$$:

$$\begin{aligned} x'' &= -83.5 \cdot 0.9397 - 644.6 \cdot 0.3420 \\[4pt] &= -78.46 - 220.45 = -298.9 \\[4pt] y'' &= -83.5 \cdot 0.3420 + 644.6 \cdot 0.9397 \\[4pt] &= -28.56 + 605.73 = 577.2 \end{aligned}$$

One turn by 50°, with $$\cos 50° = 0.6428$$ and $$\sin 50° = 0.7660$$:

$$\begin{aligned} x'' &= 250 \cdot 0.6428 - 600 \cdot 0.7660 \\[4pt] &= 160.7 - 459.6 = -298.9 \\[4pt] y'' &= 250 \cdot 0.7660 + 600 \cdot 0.6428 \\[4pt] &= 191.5 + 385.7 = 577.2 \end{aligned}$$

The same point. Two turns, one after the other, are one turn by the sum of the angles. That is the sum formula seen from the other side.

(e) With the clock. With y pointing down the whole picture is mirrored top to bottom, and a mirror reverses the sense of every turn. The cure is to turn by −β, or to flip y before the rule and after it.

**Check.** The station lands almost exactly on the left: $$(-496.4, 59.8)$$. Its bearing is $$\operatorname{atan2}(-400, 300) = -53.13°$$, which is 83.13° to the left of your 30°. That fits a point just ahead of the line to your left.

**Answer:** (a) The café at $$(-83.5, 644.6)$$ and the station at $$(-496.4, 59.8)$$. (b) 650 m and 500 m, before and after. (c) 7.38° to the left. (d) $$(-298.9, 577.2)$$ both ways. (e) With the clock.

</details>

**7.** A robot arm has two parts. The upper arm is 0.50 m long and rises at α = 40° from the level. The forearm is 0.40 m long, and the elbow bends it a further β = 30° upwards, so that it points in the direction α + β.

{% include figure.html name="asum-arm" caption="The arm from the side. The elbow angle β is measured from the line of the upper arm, so the forearm points in the direction α + β." %}

- (a) Where is the hand, as (x, y) from the shoulder?
- (b) The controller never adds the angles. Each joint reports its own cosine and sine: $$c_1 = 0.7660$$, $$s_1 = 0.6428$$, $$c_2 = 0.8660$$ and $$s_2 = 0.5$$. Work out the cosine and the sine of the forearm's direction from these four numbers.
- (c) Show that the distance r of the hand from the shoulder obeys $$r^2 = 0.50^2 + 0.40^2 + 2 \cdot 0.50 \cdot 0.40\,\cos\beta$$, and work it out. Why is there no α in it?
- (d) Which elbow angle puts the hand 0.70 m from the shoulder?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The elbow is at $$(0.50\cos 40°, 0.50\sin 40°) = (0.3830, 0.3214)$$. From there the forearm goes on in the direction 70°:

$$\begin{aligned} x &= 0.3830 + 0.40\cos 70° \\[4pt] &= 0.3830 + 0.1368 = 0.5198 \\[4pt] y &= 0.3214 + 0.40\sin 70° \\[4pt] &= 0.3214 + 0.3759 = 0.6973 \end{aligned}$$

(b) By the sum formulas:

$$\begin{aligned} \cos(\alpha + \beta) &= c_1 c_2 - s_1 s_2 \\[4pt] &= 0.6634 - 0.3214 = 0.3420 \\[4pt] \sin(\alpha + \beta) &= s_1 c_2 + c_1 s_2 \\[4pt] &= 0.5567 + 0.3830 = 0.9397 \end{aligned}$$

Those are cos 70° and sin 70°.

(c) Write $$x = 0.50\cos\alpha + 0.40\cos(\alpha + \beta)$$ and $$y = 0.50\sin\alpha + 0.40\sin(\alpha + \beta)$$, square both and add. The squares give $$0.50^2$$ and $$0.40^2$$, each times a $$\cos^2 + \sin^2$$, which is 1. The mixed terms give

$$2 \cdot 0.50 \cdot 0.40\,[\cos\alpha\cos(\alpha + \beta) + \sin\alpha\sin(\alpha + \beta)]$$

The bracket is the cosine of a difference, read from right to left: $$\cos((\alpha + \beta) - \alpha) = \cos\beta$$. So

$$\begin{aligned} &r^2 = 0.25 + 0.16 + 0.40 \cdot 0.8660 = 0.7564 \\[4pt] &r = 0.8697 \text{ m} \end{aligned}$$

There is no α in it because a turn of the whole arm about the shoulder does not change the distance of the hand. Only the elbow does.

(d) $$0.49 = 0.41 + 0.40\cos\beta$$ gives $$\cos\beta = 0.2$$ and β = 78.46°. The elbow can also bend the other way, by −78.46°.

**Check.** From (a): $$\sqrt{0.5198^2 + 0.6973^2} = \sqrt{0.7564} = 0.8697$$ m, as in (c). Two limits of the formula: a straight arm, β = 0°, gives $$r^2 = 0.81$$ and r = 0.90 m, the two lengths added. A folded arm, β = 180°, gives $$r^2 = 0.01$$ and r = 0.10 m, their difference. Lesson 6.10 meets this formula again, as the law of cosines.

**Answer:** (a) $$(0.5198, 0.6973)$$ m. (b) 0.3420 and 0.9397. (c) r = 0.8697 m. (d) 78.46°, or −78.46°.

</details>

**8.** A signal is made of two tones: $$s(t) = 3\sin(2\pi \cdot 5t) + 2\sin(2\pi \cdot 8t)$$, with t in seconds. A detector is to find out how much 5 Hz is in it. It multiplies the signal by a reference wave, $$\sin(2\pi \cdot 5t)$$, and takes the average of the product over one second.

- (a) Write the product as a constant plus single waves.
- (b) Each of those waves fits a whole number of periods into one second, so its average is 0. What is the average of the product? How does the detector get the amplitude 3 from it?
- (c) Repeat (a) and (b) with the reference $$\sin(2\pi \cdot 8t)$$.
- (d) Repeat with the reference $$\sin(2\pi \cdot 6t)$$. What does the detector report?
- (e) Now the reference is $$\cos(2\pi \cdot 5t)$$. What does the detector report, and why is that a trap?

<details class="check" markdown="1">
<summary>Solution</summary>

Write $$[f]$$ for the angle $$2\pi f t$$, to keep the lines short.

(a) The first term is a square, and the second is a product of two sines:

$$\begin{aligned} &3\sin^2[5] + 2\sin[8]\sin[5] \\[4pt] &\quad = 1.5 - 1.5\cos[10] + \cos[3] - \cos[13] \end{aligned}$$

(b) The average is 1.5. The amplitude is twice the average: 3. The tone of 8 Hz has left nothing behind. Its product with the reference is made of waves of 3 Hz and 13 Hz, and they average to 0.

(c) $$3\sin[5]\sin[8] + 2\sin^2[8] = 1.5\cos[3] - 1.5\cos[13] + 1 - \cos[16]$$. The average is 1, and twice that is the amplitude 2.

(d) $$3\sin[5]\sin[6] + 2\sin[8]\sin[6] = 1.5\cos[1] - 1.5\cos[11] + \cos[2] - \cos[14]$$. There is no constant. The average is 0, and the detector reports that the signal holds no 6 Hz. That is correct.

(e) $$3\sin[5]\cos[5] + 2\sin[8]\cos[5] = 1.5\sin[10] + \sin[13] + \sin[3]$$. The average is 0 again. The detector reports no 5 Hz, and the tone is there with the amplitude 3.

The trap: a sine and a cosine of the same frequency average to 0 against each other. A real tone arrives with some delay that nobody knows, anywhere between a sine and a cosine. A detector that multiplies by the sine alone can miss it completely. So a real detector multiplies by both, the sine and the cosine, and puts the two averages together. Lesson 6.11 shows that a wave with any delay is a sine part plus a cosine part.

**Check.** Test (a) at t = 0.05 s. The angles are $$[5] = 90°$$ and $$[8] = 144°$$, so the signal is $$3 + 2 \cdot 0.5878 = 4.1756$$ and the reference is 1. The product is 4.1756. The right side is $$1.5 - 1.5\cos 180° + \cos 54° - \cos 234° = 1.5 + 1.5 + 0.5878 + 0.5878 = 4.1756$$.

A telephone that has to recognise the two tones of a key does it in this way, and Stage 17 builds the analysis of any signal into its tones on the same idea.

**Answer:** (a) $$1.5 - 1.5\cos[10] + \cos[3] - \cos[13]$$. (b) 1.5, and twice the average is the amplitude. (c) Average 1, amplitude 2. (d) Average 0: no 6 Hz. (e) Average 0, although the tone is there.

</details>

**9.** Problem 12 of lesson 6.6 hung a painting with its lower edge a = 0.8 m and its upper edge b = 2.0 m above the level of your eyes, and found the best distance by trying. From the distance d the two edges are seen at the angles of elevation $$\arctan\tfrac{b}{d}$$ and $$\arctan\tfrac{a}{d}$$, and the painting fills the angle θ between them.

- (a) Use the tangent of a difference to show that $$\tan\theta = \dfrac{(b - a)\,d}{d^2 + ab}$$.
- (b) Work out θ for d = 1.5 m, and compare it with the 25.06° of the table in lesson 6.6.
- (c) Divide the top and the bottom by d. Then use the inequality of the two means from lesson 5.10 on the bottom: for positive numbers, $$u + w \ge 2\sqrt{uw}$$, with equality only when u = w. Find the best distance and the largest angle.
- (d) A rugby player may place the ball anywhere on a line that runs straight back from the point where the try was scored. That point was 10 m to the side of the nearer goal post, and the posts are 5.6 m apart. How far back should the ball go, to see the posts under the widest angle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The two angles of elevation have the tangents $$\tfrac{b}{d}$$ and $$\tfrac{a}{d}$$. Multiply the top and the bottom by $$d^2$$ at the end:

$$\tan\theta = \frac{\frac{b}{d} - \frac{a}{d}}{1 + \frac{b}{d}\cdot\frac{a}{d}} = \frac{(b - a)\,d}{d^2 + ab}$$

(b) $$\tan\theta = \dfrac{1.2 \cdot 1.5}{2.25 + 1.6} = \dfrac{1.8}{3.85} = 0.4675$$, and θ = 25.06°. It agrees with the table.

(c) $$\tan\theta = \dfrac{b - a}{d + \frac{ab}{d}}$$. The top is fixed, so the angle is largest where the bottom is smallest. The bottom is a sum of two positive numbers, d and $$\tfrac{ab}{d}$$, whose product is ab, whatever d is. By the inequality

$$d + \frac{ab}{d} \ge 2\sqrt{ab}$$

with equality when $$d = \tfrac{ab}{d}$$, which means $$d = \sqrt{ab}$$. For the painting that is $$\sqrt{1.6} = 1.265$$ m, and then

$$\begin{aligned} &\tan\theta = \frac{b - a}{2\sqrt{ab}} = \frac{1.2}{2.52982} = 0.47434 \\[4pt] &\theta = 25.38° \end{aligned}$$

Lesson 6.6 needed a table to see that there is one best distance. Here the rule of Regiomontanus is derived without a table.

(d) The posts are at a = 10 m and b = 15.6 m to the side of the line. The best distance is $$\sqrt{10 \cdot 15.6} = \sqrt{156} = 12.49$$ m back. The angle there has $$\tan\theta = \tfrac{5.6}{2 \cdot 12.49} = 0.2242$$, so θ = 12.64°. From 5 m back it is only 8.79°, and from 30 m back 9.04°.

**Check.** At the best distance the two angles of elevation add up to 90°, as lesson 6.6 found: 57.69° + 32.31°. Step 5 says why. Their tangents multiply to $$\tfrac{ab}{d^2} = 1$$, and then the bottom of the sum formula is 0.

**Answer:** (b) 25.06°. (c) $$d = \sqrt{ab} = 1.265$$ m, where θ = 25.38°. (d) 12.49 m back, where the angle is 12.64°.

</details>

**10.** Two places on the Earth have the latitudes $$\varphi_1$$ and $$\varphi_2$$, and their longitudes differ by Δλ. Seen from the centre of the Earth they are the angle d apart. Take the following fact about the sphere as given:

$$\cos d = \sin\varphi_1\sin\varphi_2 + \cos\varphi_1\cos\varphi_2\cos\Delta\lambda$$

The distance over the ground is d in radians times the radius of the Earth, 6371 km.

- (a) Berlin lies at 52.52° north and 13.40° east, Paris at 48.86° north and 2.35° east. Find the distance with this formula. Use sines and cosines with four decimals.
- (b) Replace $$\cos\Delta\lambda$$ by $$1 - 2\sin^2\tfrac{\Delta\lambda}{2}$$. Then collect two of the terms into the cosine of a difference.
- (c) Replace the two cosines that are left in the same way, and arrive at

$$\sin^2\frac{d}{2} = \sin^2\frac{\varphi_1 - \varphi_2}{2} + \cos\varphi_1\cos\varphi_2\,\sin^2\frac{\Delta\lambda}{2}$$

- (d) Find the distance again with this formula, with four digits in every value. Which of the two results do you trust?
- (e) Two houses lie on the same meridian, 0.0009° of latitude apart. That is about 100 m. What does each formula give on a calculator that works with 8 digits?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The values are $$\sin 52.52° = 0.7936$$, $$\sin 48.86° = 0.7531$$, $$\cos 52.52° = 0.6085$$, $$\cos 48.86° = 0.6579$$ and $$\cos 11.05° = 0.9815$$.

$$\begin{aligned} \cos d &= 0.7936 \cdot 0.7531 + 0.6085 \cdot 0.6579 \cdot 0.9815 \\[4pt] &= 0.5977 + 0.3929 = 0.9906 \end{aligned}$$

So d = 7.862°. That is 0.13722 rad, and times 6371 km it is 874 km.

(b) The last term becomes $$\cos\varphi_1\cos\varphi_2 - 2\cos\varphi_1\cos\varphi_2\sin^2\tfrac{\Delta\lambda}{2}$$. Its first part and $$\sin\varphi_1\sin\varphi_2$$ are together the cosine of a difference:

$$\cos d = \cos(\varphi_1 - \varphi_2) - 2\cos\varphi_1\cos\varphi_2\,\sin^2\frac{\Delta\lambda}{2}$$

(c) With $$\cos d = 1 - 2\sin^2\tfrac{d}{2}$$ on the left and the same for $$\cos(\varphi_1 - \varphi_2)$$ on the right:

$$\begin{aligned} 1 - 2\sin^2\frac{d}{2} &= 1 - 2\sin^2\frac{\varphi_1 - \varphi_2}{2} \\[4pt] &\quad {} - 2\cos\varphi_1\cos\varphi_2\,\sin^2\frac{\Delta\lambda}{2} \end{aligned}$$

Take 1 from both sides and divide by −2.

(d) The half angles are 1.83° and 5.525°, with $$\sin 1.83° = 0.03193$$ and $$\sin 5.525° = 0.09628$$.

$$\begin{aligned} \sin^2\frac{d}{2} &= 0.03193^2 + 0.6085 \cdot 0.6579 \cdot 0.09628^2 \\[4pt] &= 0.001020 + 0.003711 = 0.004731 \end{aligned}$$

The root is 0.06878, so half of d is 3.944° and d is 7.888°. That is 0.13767 rad, and times 6371 km it is 877 km.

Trust the second. The first formula ends in the cosine of a small angle, and near 0° the cosine is flat: it is very close to 1 and hardly moves. One unit in the fourth decimal, 0.9905 in place of 0.9906, moves the angle by 0.04° and the distance by more than 4 km. So four digits went in and barely three came out. The second formula ends in the sine of a small angle, and near 0° the sine changes in step with the angle. Four digits go in and four come out.

(e) The longitudes are equal, so the first formula is $$\cos d = \cos 0.0009° = 0.99999999988$$. With 8 digits that is 1.0000000, so the angle is 0, and the distance is 0 m. The second formula has $$\sin 0.00045° = 7.854 \cdot 10^{-6}$$. A small number by itself is no trouble. The digits are counted from the first one that is not 0, so the calculator keeps 0.0000078539816, with all 8 of them. Squaring it and taking the root again loses nothing. The digits go only where a small number hides in the difference between 1 and something close to 1. So half of d is 0.00045°, d is 0.0009°, which is $$1.5708 \cdot 10^{-5}$$ rad, and the distance is 100 m.

**Check.** A rough estimate on a flat map. One degree of latitude is $$\tfrac{2\pi \cdot 6371}{360} = 111.2$$ km. The two cities are 3.66° of latitude apart, which is 407 km north to south. Their 11.05° of longitude count only with the factor cos φ, about 0.633 between the two cities, and that makes 778 km east to west. $$\sqrt{407^2 + 778^2} = 878$$ km. The second result is the right one.

The second formula is called the haversine formula. It is in almost every program that works out a distance from two positions, and navigators used it with printed tables long before there were computers. The reason is the same as in Example 2 of lesson 6.7: $$1 - \cos d$$ loses digits for a small angle, and its half-angle form $$2\sin^2\tfrac{d}{2}$$ does not.

**Answer:** (a) 874 km. (d) 877 km, and this is the one to trust. (e) The first gives 0 m and the second 100 m.

</details>

### Stretch

**11.** Find the mistake. A student writes

$$\begin{aligned} \cos 15° &= \cos(45° - 30°) \\[4pt] &= \cos 45°\cos 30° \\[4pt] &\quad {} - \sin 45°\sin 30° \\[4pt] &= \frac{\sqrt6 - \sqrt2}{4} = 0.2588 \end{aligned}$$

- (a) Without any formula: why can 0.2588 not be the cosine of 15°?
- (b) Where is the mistake, and what is the right value?
- (c) Which angle does have the cosine 0.2588? Why did the student arrive there?
- (d) Name a test that catches this mistake without a calculator.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 15° is a small angle. Its point on the unit circle lies close to $$(1, 0)$$, so its cosine is close to 1. From 0° to 90° the cosine falls, and cos 30° is still 0.866, so cos 15° must be larger than 0.866.

(b) The sign in the middle. The cosine of a difference has a plus:

$$\begin{aligned} \cos 15° &= \cos 45°\cos 30° + \sin 45°\sin 30° \\[4pt] &= \frac{\sqrt6 + \sqrt2}{4} \\[4pt] &= 0.9659 \end{aligned}$$

(c) 75°. The line with the minus is the cosine of the sum, and 45° + 30° is 75°. The student worked out the right value of the wrong angle.

(d) Set the two angles equal. The cosine of a difference must then be $$\cos 0° = 1$$. The student's line would give $$\cos^2\alpha - \sin^2\alpha$$, which is not 1.

**Check.** 0.9659 and 0.2588 are the sine and the cosine of 75° from Step 3, and they change places for the complement, 15°.

**Answer:** (a) A small angle has a cosine near 1. (b) The minus should be a plus, and cos 15° = 0.9659. (c) 75°, because the student's line is the cosine of the sum. (d) Set β = α.

</details>

**12.** In 1706 John Machin worked out 100 decimals of π by hand. He used a fact about two small angles. Let α be the angle with $$\tan\alpha = \tfrac15$$.

- (a) Warm up with an easier fact of the same kind: show that $$\arctan\tfrac12 + \arctan\tfrac13 = 45°$$.
- (b) Find $$\tan 2\alpha$$ and $$\tan 4\alpha$$ as fractions.
- (c) Find $$\tan(4\alpha - 45°)$$.
- (d) Conclude that $$4\arctan\tfrac15 - \arctan\tfrac{1}{239} = 45°$$, and check it with a calculator.
- (e) Why must you look at the size of the angles before you conclude (d)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The tangent of the sum is

$$\frac{\frac12 + \frac13}{1 - \frac12\cdot\frac13} = \frac{\frac56}{\frac56} = 1$$

Each of the two angles lies between 0° and 45°, so their sum lies between 0° and 90°. The only angle there with the tangent 1 is 45°.

(b) Use the tangent of a double angle twice:

$$\begin{aligned} \tan 2\alpha &= \frac{\frac25}{1 - \frac{1}{25}} = \frac25 \cdot \frac{25}{24} = \frac{5}{12} \\[4pt] \tan 4\alpha &= \frac{\frac{10}{12}}{1 - \frac{25}{144}} = \frac56 \cdot \frac{144}{119} = \frac{120}{119} \end{aligned}$$

(c) With $$\tan 45° = 1$$:

$$\tan(4\alpha - 45°) = \frac{\frac{120}{119} - 1}{1 + \frac{120}{119}} = \frac{\frac{1}{119}}{\frac{239}{119}} = \frac{1}{239}$$

(d) First the size of the angles. $$\tfrac15$$ is less than 1, so α is less than 45°, and 2α is less than 90°. There $$\tan 2\alpha = \tfrac{5}{12}$$ is less than 1 too, so 2α is less than 45°, and 4α is less than 90°. By (b), tan 4α is a little more than 1, and in that range this means that 4α is a little more than 45°. Then 4α − 45° is a small positive angle with the tangent $$\tfrac{1}{239}$$, and that is $$\arctan\tfrac{1}{239}$$. Move the 45° to the other side. The calculator: $$4 \cdot 11.30993° = 45.2397°$$, and $$\arctan\tfrac{1}{239} = 0.2397°$$. The difference is 45.0000°.

(e) A tangent does not fix its angle. It has the period 180°, so the tangent $$\tfrac{1}{239}$$ also belongs to 180.24° and to −179.76°. The formula gives the tangent, and only the size of the angle says which one it is. That was the subject of lesson 6.6.

**Check.** The three fractions fit known triangles: $$\tfrac{5}{12}$$ belongs to the triangle 5, 12, 13, and $$\tfrac{120}{119}$$ to the triangle 119, 120, 169, because $$119^2 + 120^2 = 28561 = 169^2$$.

In radians 45° is $$\tfrac{\pi}{4}$$, so Machin's fact reads $$\pi = 16\arctan\tfrac15 - 4\arctan\tfrac{1}{239}$$. The arctangent of a small number can be worked out quickly as a sum of its powers. Stage 11 shows that sum.

**Answer:** (b) $$\tfrac{5}{12}$$ and $$\tfrac{120}{119}$$. (c) $$\tfrac{1}{239}$$. (e) Because the tangent repeats every 180°.

</details>

**13.** A sum of sines that collapses. Lesson 5.3 showed that a sum collapses when each of its terms is a difference of two neighbours: only the two ends are left. The line that makes a sum of sines collapse is

$$2\sin(kx)\sin\frac{x}{2} = \cos\left(\left(k - \tfrac12\right)x\right) - \cos\left(\left(k + \tfrac12\right)x\right)$$

- (a) Use a product-to-sum formula to show it.
- (b) Add this up for k = 1, 2, and so on up to n. Find a formula for $$\sin x + \sin 2x + \dots + \sin nx$$.
- (c) Take x = 30° and n = 12. These are the heights of twelve points that are spread evenly round the unit circle. What is their sum? Why was that clear beforehand?
- (d) Take x = 1° and n = 180. Find the sum, and from it the average height of these 180 points on the upper half of the circle. Compare the average with $$\tfrac{2}{\pi}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Use $$\sin\alpha\sin\beta = \tfrac12[\cos(\alpha - \beta) - \cos(\alpha + \beta)]$$ with α = kx and β = x/2, and multiply by 2.

(b) Add the right sides. The term $$-\cos\left(\left(k + \tfrac12\right)x\right)$$ of one line is cancelled by the first term of the next line. Only the first term of the first line and the last term of the last line are left:

$$\begin{aligned} &2\sin\frac{x}{2}\,(\sin x + \sin 2x + \dots + \sin nx) \\[4pt] &\quad = \cos\frac{x}{2} - \cos\left(\left(n + \tfrac12\right)x\right) \end{aligned}$$

So, where $$\sin\tfrac{x}{2}$$ is not 0,

$$\begin{aligned} &\sin x + \sin 2x + \dots + \sin nx \\[4pt] &\quad = \frac{\cos\frac{x}{2} - \cos\left(\left(n + \frac12\right)x\right)}{2\sin\frac{x}{2}} \end{aligned}$$

(c) The top is $$\cos 15° - \cos 375°$$. The two angles differ by a full turn, so the top is 0, and the sum is 0. It was clear beforehand because the twelve points come in six opposite pairs, and two opposite points have opposite heights.

(d) The top is $$\cos 0.5° - \cos 180.5° = 2\cos 0.5°$$, because a half turn changes the sign of a cosine. So the sum is

$$\frac{2\cos 0.5°}{2\sin 0.5°} = \cot 0.5° = 114.59$$

The average is $$\tfrac{114.59}{180} = 0.6366$$, and $$\tfrac{2}{\pi} = 0.6366$$ as well.

**Check.** Test the formula of (b) on a small case, x = 60° and n = 2. The sum is $$\sin 60° + \sin 120° = 1.732$$. The formula gives $$\tfrac{\cos 30° - \cos 150°}{2\sin 30°} = \tfrac{0.866 + 0.866}{1} = 1.732$$.

The average height of half a sine wave is $$\tfrac{2}{\pi}$$ of its peak, a little under two thirds. The 180 points only come close to that. The calculus stages take the average over every point of the half wave, and get $$\tfrac{2}{\pi}$$ exactly.

**Answer:** (b) The fraction above: $$\cos\tfrac{x}{2} - \cos\left(\left(n + \tfrac12\right)x\right)$$ over $$2\sin\tfrac{x}{2}$$. (c) 0. (d) 114.59, and the average 0.6366.

</details>

## In a paper

J. E. Volder, "The CORDIC Trigonometric Computing Technique", IRE Transactions on Electronic Computers, 1959.

In the 1950s the navigation computer of an aircraft had to turn coordinates all the time, and a circuit that multiplies was large and slow. Volder's paper describes a machine that turns a point without a single multiplication. Its summary begins:

> The COordinate Rotation DIgital Computer (CORDIC) is a special-purpose digital computer for real-time airborne computation.

The idea starts from the turning rule of Step 2. Take cos β out of both lines:

$$\begin{aligned} &x' = \cos\beta\,(x - y\tan\beta) \\[4pt] &y' = \cos\beta\,(y + x\tan\beta) \end{aligned}$$

Now allow only turns whose tangent is 1, ½, ¼, ⅛ and so on. In a machine that counts in twos, a multiplication by such a number is a shift of the digits, and a shift costs nothing. After a first step of 90° the paper's angles are, in today's notation, $$\arctan 2^{-k}$$ for k = 0, 1, 2 and so on: 45°, 26.565°, 14.036°, 7.125°, 3.576° and ever smaller ones. The machine leaves the factor cos β out. One step is then

$$x_{\text{new}} = x \mp \frac{y}{2^k} \qquad y_{\text{new}} = y \pm \frac{x}{2^k}$$

That is two shifts and two additions. The step turns the point by $$\arctan 2^{-k}$$, forwards or backwards, and it also stretches it by $$\tfrac{1}{\cos\beta} = \sqrt{1 + 2^{-2k}}$$, because the factor was left out. The paper says of these two lines, which are its equations (6) and (7), and of the angles, its equation (5):

> Note that, by restricting the angular rotation magnitude to (5), the right-hand terms of (6) and (7) may be obtained by two simultaneous shift-and-add operations. This is the fundamental relationship upon which this computing technique is based.

To turn by a given angle, the machine goes through all its steps. At each one it turns towards the target: forwards if the angle that it has reached is too small, and backwards if it is too large. It never leaves a step out, even when it is close. That way the stretch is the same for every target. It is one fixed number K, and it can be divided out once. In the paper's words: "This requirement precludes the choice of zero rotation at any step."

Try it by hand. Turn the point $$(1, 0)$$ towards 30°.

| Step k | Turn | Angle reached | x | y |
| --- | --- | --- | --- | --- |
| 0 | +45° | 45° | 1 | 1 |
| 1 | −26.565° | 18.435° | 1.5 | 0.5 |
| 2 | +14.036° | 32.471° | 1.375 | 0.875 |
| 3 | −7.125° | 25.346° | 1.484375 | 0.703125 |
| 4 | +3.576° | 28.922° | 1.440430 | 0.795898 |

Each row comes from the one above by a halving, a quartering and so on, and by an addition. Step 2, for example, is $$x = 1.5 - \tfrac{0.5}{4} = 1.375$$ and $$y = 0.5 + \tfrac{1.5}{4} = 0.875$$. The last row is rounded to six decimals.

{% include figure.html name="asum-cordic" caption="The five steps of the table. The point swings to either side of the 30° line with turns that shrink, and it moves outwards because every step stretches it a little." %}

After these five steps the stretch is the product of five roots:

$$\begin{aligned} K_5 &= \sqrt{2} \cdot\sqrt{1.25} \cdot\sqrt{1.0625} \cdot\sqrt{1.015625} \\[4pt] &\quad \cdot\sqrt{1.00390625} \\[4pt] &= 1.645689 \end{aligned}$$

Divide it out: $$\tfrac{1.440430}{1.645689} = 0.8753$$ and $$\tfrac{0.795898}{1.645689} = 0.4836$$. Those are the cosine and the sine of 28.922°. How close is that? A single step can lead away from the target, as step 3 does, from 2.471° to 4.654°. But the point is never further from the target than the last angle that was used, here 3.576°. That limit is roughly halved with every further step, which is one more binary digit of the angle. The paper's example has 24 steps, the first of them the turn by 90°.

For the stretch after all of its steps the paper prints K = 1.646760255. If you multiply the 23 roots for k = 0 to 22, you get 1.646760258. The two agree in nine digits, and the tenth differs.

Why does one step turn the point by exactly $$\arctan 2^{-k}$$? That is the sum formula, and you can check the paper's equation (6) with it. In the paper's letters the point has the coordinates $$Y = R\sin\theta$$ and $$X = R\cos\theta$$, and a step with the angle α makes

$$\begin{aligned} &Y \pm X\tan\alpha \\[4pt] &\quad = \frac{R\sin\theta\cos\alpha \pm R\cos\theta\sin\alpha}{\cos\alpha} \\[4pt] &\quad = \frac{R\sin(\theta \pm \alpha)}{\cos\alpha} \end{aligned}$$

The top is R times the sine of a sum. The bottom is the stretch, because $$\tfrac{1}{\cos\alpha} = \sqrt{1 + \tan^2\alpha}$$ by lesson 6.5.

The method went from aircraft into the first pocket calculator with sine and cosine keys, the HP-35 of 1972, and it is still used in small chips that have no circuit for multiplying.

## In code

Optional. Nothing later depends on it.

```python
"""Sines and cosines from additions and halvings: Volder's method."""
import math

STEPS = 24
ANGLES = [math.degrees(math.atan(2.0**-k)) for k in range(STEPS)]
STRETCH = math.prod(math.sqrt(1 + 4.0**-k) for k in range(STEPS))


def cordic(target):
    """Turn (1, 0) by target degrees, from -99 to 99. Return (cos, sin)."""
    x, y, reached = 1.0, 0.0, 0.0
    for k in range(STEPS):
        sign = 1 if reached < target else -1
        # A multiplication by 2**-k is a shift of the digits in the machine.
        x, y = x - sign * y * 2.0**-k, y + sign * x * 2.0**-k
        reached += sign * ANGLES[k]
    return x / STRETCH, y / STRETCH


if __name__ == "__main__":
    print(f"stretch {STRETCH:.9f}")
    for angle in (30, 75, -50):
        c, s = cordic(angle)
        exact_c = math.cos(math.radians(angle))
        exact_s = math.sin(math.radians(angle))
        print(f"{angle:4d}  {c:.6f} {s:.6f}   {exact_c:.6f} {exact_s:.6f}")
```

```text
stretch 1.646760258
  30  0.866025 0.500000   0.866025 0.500000
  75  0.258819 0.965926   0.258819 0.965926
 -50  0.642788 -0.766044   0.642788 -0.766044
```

The first pair in each row comes from the additions and halvings, and the second from the library. They agree in six decimals. The function uses the library's arctangent only to fill its small table of angles. A machine has that table built in.

**Your turn.** Write a function `turn(x, y, degrees)` with the turning rule of Step 2. Turn the pixel (120, 50) of the opening by 30°. Then turn the result eleven more times by 30°, and see whether the pixel comes home.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def turn(x, y, degrees):
    """The turning rule: the point (x, y) turned about the centre."""
    c = math.cos(math.radians(degrees))
    s = math.sin(math.radians(degrees))
    return x * c - y * s, x * s + y * c


x, y = turn(120, 50, 30)
print(f"{x:.2f} {y:.2f}")
for _ in range(11):
    x, y = turn(x, y, 30)
print(f"{x:.9f} {y:.9f}")
```

```text
78.92 103.30
120.000000000 50.000000000
```

Twelve turns by 30° are one full turn, and the pixel is back at (120, 50) to nine decimals. The program never worked out the angle of the pixel.

</details>
