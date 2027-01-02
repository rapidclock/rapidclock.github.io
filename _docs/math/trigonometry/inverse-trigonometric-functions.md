---
title: "Inverse Trigonometric Functions"
description: "From a ratio back to the angle. The arcsine, the arccosine and the arctangent each give one angle out of the many that fit. You learn which one, why that one, and how to get the others, what it means when a calculator answers with an error, how a triangle simplifies a function of an inverse function, and how the two-argument arctangent turns two coordinates into a direction without losing half of the plane."
level: Intermediate
time: 130 min
math: true
prereqs:
  - /math/trigonometry/tangent-and-reciprocal-functions/
  - /math/functions/inverse-functions/
next:
  - /math/trigonometry/identities-you-can-rebuild/
---

## The problem

A rescue helicopter stands at its base in the mountains. A hiker with a broken leg sends her position from her phone: 7.2 km west and 9.6 km south of the base. The pilot needs a compass bearing.

The crew's tablet has an app for that. It takes the two distances, with east and north counted as positive, and works out

$$\begin{aligned} \theta &= \tan^{-1}\!\left(\frac{\text{north}}{\text{east}}\right) = \tan^{-1}\!\left(\frac{-9.6}{-7.2}\right) \\[4pt] &= \tan^{-1}(1.3333) = 53.13° \end{aligned}$$

This angle is measured from east towards north, as in lesson 6.3. A compass bearing is 90° minus it, so the app shows 36.87°. That is roughly north-east. The hiker is in the south-west. The app sends the helicopter in exactly the wrong direction.

Nothing was typed wrongly, and the calculator made no mistake. The two minus signs cancelled in the fraction, and after that the calculator could not know that they had ever been there. It had to answer with **one** angle, and it has a fixed rule for which one. Tested with a hiker 7.2 km east and 9.6 km north of the base, the app would have been right, and nobody would have noticed anything.

{% include figure.html name="inv-rescue" caption="The base, the hiker and the course that the app gives. The two directions lie on one line through the base, half a turn apart." %}

Lessons 6.2 and 6.3 used the keys $$\sin^{-1}$$, $$\cos^{-1}$$ and $$\tan^{-1}$$, and they warned that each key shows only one of many angles. This lesson makes proper functions of them. It says which angle each one gives, why that one, how to get the others, and what an error message means. At the end stands a function with two inputs that gets the helicopter to the hiker.

## Building the idea

### Step 1: Why the way back needs a choice

[Lesson 3.5](/math/functions/inverse-functions/) ran a function backwards, from the output to the input. That works only for a function that is one-to-one, so that no output comes from two inputs. Squaring fails the test, because $$3^2$$ and $$(-3)^2$$ are both 9. The way out was a cut: keep only the inputs that are not negative. On that half the square is one-to-one, and its inverse is the square root. That is why $$\sqrt{9}$$ is 3 and never −3.

The sine fails the test far worse. Ask which angle has the sine 0.6. The sine is the height of a point on the unit circle, and the level line at the height 0.6 cuts the circle twice, at 36.87° and at 143.13°. With full turns added, 396.87° and −216.87° and endlessly many more angles have the same sine.

So "the angle whose sine is 0.6" is not one angle until a rule picks one. The rule has to be the same for everybody, or two calculators would disagree. The next three steps give the three rules. They all come from one idea, the cut of lesson 3.5: **keep a piece of the function on which every value occurs exactly once.**

### Step 2: The arcsine

Follow the sine from −90° to 90°. It climbs from −1 to 1 and never turns back, so every value between −1 and 1 occurs exactly once. This piece is kept.

The **arcsine** of a number x is the angle between −90° and 90° whose sine is x.

$$\begin{aligned} &\theta = \arcsin x \\[4pt] &\text{means}\quad \sin\theta = x \ \text{ and } \ -90° \le \theta \le 90° \end{aligned}$$

Two ways of writing mean the same thing: $$\arcsin x$$ and $$\sin^{-1} x$$. The first is safer, because the −1 looks like a power and is none, as lesson 6.5 warned. The name has a meaning. On the unit circle an angle in radians is the length of its arc, so $$\arcsin x$$ is "the arc whose sine is x".

- **What goes in:** a number from −1 to 1. Nothing else is the sine of an angle.
- **What comes out:** an angle from −90° to 90°. In radians that is from $$-\tfrac{\pi}{2}$$ to $$\tfrac{\pi}{2}$$. On the circle it is the right half.

| x | −1 | −0.6 | 0 | 0.5 | 0.6 | 1 |
| --- | --- | --- | --- | --- | --- | --- |
| arcsin x | −90° | −36.87° | 0° | 30° | 36.87° | 90° |

A negative number gives a negative angle: $$\arcsin(-x) = -\arcsin x$$.

{% include figure.html name="inv-arcsin" caption="Left: the sine, with the piece from −90° to 90° drawn heavily. Right: the arcsine, which is that piece with the two axes swapped." %}

By lesson 3.5 the graph of an inverse function is the graph of the function mirrored in the line $$y = x$$, which swaps the two axes. The piece of the sine is steepest in the middle and flat at both ends. So the arcsine is flattest in the middle, and it stands upright at its two ends, at $$x = -1$$ and $$x = 1$$.

### Step 3: The arccosine

The same piece will not do for the cosine. From −90° to 90° the cosine goes up to 1 and comes down again, and every value occurs twice. But from 0° to 180° it falls from 1 to −1 and never turns back. That piece is kept.

The **arccosine** of x is the angle between 0° and 180° whose cosine is x.

$$\begin{aligned} &\theta = \arccos x \\[4pt] &\text{means}\quad \cos\theta = x \ \text{ and } \ 0° \le \theta \le 180° \end{aligned}$$

- **What goes in:** a number from −1 to 1.
- **What comes out:** an angle from 0° to 180°, in radians from 0 to π. On the circle it is the upper half.

| x | −1 | −0.6 | −0.5 | 0 | 0.6 | 1 |
| --- | --- | --- | --- | --- | --- | --- |
| arccos x | 180° | 126.87° | 120° | 90° | 53.13° | 0° |

A negative number gives an angle beyond 90°, and not a negative angle. The rule is $$\arccos(-x) = 180° - \arccos x$$. On the circle the two points are mirror images in the y-axis, one x to the right and one x to the left, and both lie in the upper half.

The arcsine and the arccosine of the same number always add up to a right angle:

$$\arcsin x + \arccos x = 90°$$

For 0.6 that is $$36.87° + 53.13°$$. In a right triangle with the hypotenuse 1 and one side 0.6, these are the two acute angles, and two such angles are complements. The section after these steps shows that the rule holds for negative x as well.

### Step 4: The arctangent

The tangent has a piece ready-made. By lesson 6.5 one branch runs from −90° to 90°, and on it the tangent climbs through every number exactly once.

The **arctangent** of x is the angle between −90° and 90° whose tangent is x.

$$\begin{aligned} &\theta = \arctan x \\[4pt] &\text{means}\quad \tan\theta = x \ \text{ and } \ -90° < \theta < 90° \end{aligned}$$

- **What goes in:** any number at all.
- **What comes out:** an angle strictly between −90° and 90°. The two ends are left out, because the tangent has no value there.

Some values: $$\arctan 0 = 0°$$, $$\arctan 1 = 45°$$, $$\arctan\sqrt{3} = 60°$$ and $$\arctan(-1) = -45°$$. As for the arcsine, $$\arctan(-x) = -\arctan x$$.

Large numbers give angles close to 90°.

| x | 1 | 10 | 100 | 1,000 |
| --- | --- | --- | --- | --- |
| arctan x | 45° | 84.29° | 89.43° | 89.94° |

The arctangent comes as close to 90° as you like and never gets there. Its graph has two level asymptotes, at 90° and at −90°. They are the upright asymptotes of the tangent with the axes swapped. The rule of lesson 6.5 read backwards says how close: a large x gives about $$90° - \tfrac{57.3°}{x}$$.

{% include figure.html name="inv-arccos-arctan" caption="Left: the arccosine falls from 180° to 0°. Right: the arctangent climbs between two level asymptotes and never reaches them." %}

The arctangent turns a slope into an angle. A road that rises 12 m on 100 m has the slope 0.12 and climbs at $$\arctan 0.12 = 6.84°$$. A slope of 1 is 45°. A slope of 2 is 63.43°, not 90°.

Here are the three side by side.

| Function | Takes | Gives | On the circle |
| --- | --- | --- | --- |
| arcsin x | −1 to 1 | −90° to 90° | the right half |
| arccos x | −1 to 1 | 0° to 180° | the upper half |
| arctan x | every number | between −90° and 90° | the right half, without its top and bottom |

{% include figure.html name="inv-ranges" caption="Where each inverse function finds its angle. The arcsine and the arctangent answer from the right half of the circle, and the arccosine from the upper half." %}

### Step 5: There and back is not always home

Take the sine of an arcsine, and you are back where you began:

$$\sin(\arcsin x) = x \qquad \text{for every } x \text{ from } -1 \text{ to } 1$$

That is what the arcsine was made for. The other order is another matter. Take the arcsine of a sine:

$$\arcsin(\sin 150°) = \arcsin 0.5 = 30°$$

In went 150°, and back came 30°. The arcsine cannot know which angle the 0.5 came from. It gives the angle in its own range that has this sine.

$$\arcsin(\sin\theta) = \theta \qquad \text{only for } -90° \le \theta \le 90°$$

| θ | 70° | 150° | 200° | 400° |
| --- | --- | --- | --- | --- |
| sin θ | 0.940 | 0.500 | −0.342 | 0.643 |
| arcsin(sin θ) | 70° | 30° | −20° | 40° |

{% include figure.html name="inv-sawtooth" caption="The angle that comes back, arcsin(sin θ), against the angle that went in. The two are equal only on the middle piece, where the zigzag lies on the dashed line." %}

The other two behave in the same way: $$\arccos(\cos 300°) = 60°$$, and $$\arctan(\tan 135°) = -45°$$.

This is the root of the helicopter's wrong course. The app took a tangent, which forgets half a turn, and then asked the arctangent to remember it.

### Step 6: From the calculator's angle to the one you want

The calculator's angle is a place to start from. The mirror rules of lesson 6.3 give the other angle with the same value, and full turns give all the rest.

| Known | The calculator gives | The other angle within one turn |
| --- | --- | --- |
| sin θ = c | arcsin c | 180° − arcsin c |
| cos θ = c | arccos c | 360° − arccos c |
| tan θ = c | arctan c | arctan c + 180° |

Which of them is wanted has to come from the problem. Often it comes as a quadrant.

- **θ is in quadrant two and sin θ = 0.8.** The calculator gives 53.13°, in quadrant one. The other angle is $$180° - 53.13° = 126.87°$$.
- **θ is in quadrant three and cos θ = −0.4.** The calculator gives 113.58°, in quadrant two. The other angle is $$360° - 113.58° = 246.42°$$.
- **θ is in quadrant two and tan θ = −2.** The calculator gives −63.43°, in quadrant four. The other angle is $$-63.43° + 180° = 116.57°$$.

Lesson 6.9 makes a method for equations out of this. For now the rule is: never take the first angle on trust.

### Step 7: A function of an inverse function

Formulas in physics, and later in calculus, hold things like $$\cos(\arcsin x)$$. They look worse than they are, and a triangle takes them apart.

Let $$\theta = \arcsin x$$, with x between 0 and 1. Then $$\sin\theta = x$$. Draw a right triangle with the hypotenuse 1 and the side x across from θ. By Pythagoras the third side is $$\sqrt{1 - x^2}$$. Now every function of θ can be read off:

$$\begin{aligned} &\cos(\arcsin x) = \sqrt{1 - x^2} \\[4pt] &\tan(\arcsin x) = \frac{x}{\sqrt{1 - x^2}} \end{aligned}$$

{% include figure.html name="inv-triangle" caption="Left: the triangle for θ = arcsin x. Right: the triangle for θ = arctan x. Each has one side equal to 1, and Pythagoras gives the missing side." %}

For $$\theta = \arctan x$$ take the side 1 next to θ and the side x across from it. The hypotenuse is $$\sqrt{1 + x^2}$$, and

$$\begin{aligned} &\sin(\arctan x) = \frac{x}{\sqrt{1 + x^2}} \\[4pt] &\cos(\arctan x) = \frac{1}{\sqrt{1 + x^2}} \end{aligned}$$

With numbers: $$\cos(\arcsin 0.6) = \sqrt{1 - 0.36} = 0.8$$, and $$\sin(\arctan 2) = \tfrac{2}{\sqrt{5}} = 0.894$$.

The triangle gives the size. The sign comes from the range. An arcsine lies in the right half of the circle, where a cosine is never negative. So $$\cos(\arcsin x) = \sqrt{1 - x^2}$$ holds for negative x too, and $$\cos(\arcsin(-0.6)) = 0.8$$. An arccosine lies in the upper half of the circle, where a sine is never negative. So $$\sin(\arccos(-0.8)) = 0.6$$, with a plus sign.

### Step 8: Two numbers in, one direction out

Back to the hiker. A direction in the plane can be any angle of a full turn. The arctangent has only half a turn of answers to give. So no formula with a single arctangent of north by east can work. The fraction is the same for the point (east, north) and for the opposite point (−east, −north), and once it is formed the difference is gone.

What is needed is a function that takes the two coordinates **separately**. It is the two-argument arctangent, and programs call it `atan2`.

$$\begin{aligned} &\operatorname{atan2}(y, x) \\[4pt] &\quad = \text{the angle of the point } (x, y), \\[4pt] &\quad \text{ between } {-180°} \\[4pt] &\quad \text{ and } 180° \end{aligned}$$

It can be worked out with the ordinary arctangent and a look at the signs.

| Where the point (x, y) lies | atan2(y, x) |
| --- | --- |
| right half, x > 0 | arctan(y/x) |
| upper left, x < 0 and y ≥ 0 | arctan(y/x) + 180° |
| lower left, x < 0 and y < 0 | arctan(y/x) − 180° |
| straight up, x = 0 and y > 0 | 90° |
| straight down, x = 0 and y < 0 | −90° |

At the origin there is no direction, and atan2 has nothing sensible to say. Most programs answer 0 there.

{% include figure.html name="inv-atan2" caption="Four points and their angles. The points (3, 4) and (−3, −4) have the same fraction y/x, and so have (−3, 4) and (3, −4). The arctangent of the fraction cannot tell them apart. atan2 can." %}

Two warnings for its use.

- **The order.** In nearly every programming language y comes first and x second, because the function grew out of $$\arctan\tfrac{y}{x}$$. Spreadsheet programs often want x first. Test with the point straight up, x = 0 and y = 1. The answer has to be 90°.
- **The range.** The answer lies between −180° and 180°. If you want it between 0° and 360°, add 360° to a negative answer.

Now the helicopter. East is x and north is y, so the hiker is at $$(-7.2, -9.6)$$, in the lower left.

$$\begin{aligned} \operatorname{atan2}(-9.6, -7.2) &= \arctan(1.3333) - 180° \\[4pt] &= 53.13° - 180° = -126.87° \end{aligned}$$

A compass bearing is 90° minus this angle: $$90° - (-126.87°) = 216.87°$$. That is south-west, and the hiker is $$\sqrt{7.2^2 + 9.6^2} = 12.0$$ km away.

There is a shortcut. A bearing is measured from north and turns towards east. So for a bearing north plays the part of x, and east the part of y:

$$\begin{aligned} \text{bearing} &= \operatorname{atan2}(\text{east}, \text{north}) \\[4pt] &= \operatorname{atan2}(-7.2, -9.6) \\[4pt] &= -143.13° \end{aligned}$$

Add 360°, and it is 216.87° again.

## Where the formula comes from

**Why these pieces.** Each piece was chosen to do three things. It holds the angles from 0° to 90°, which are the angles of right triangles. It is in one piece, without a gap. And on it the function takes every value exactly once. For the sine and the tangent the piece grows downwards from 0° to −90°. For the cosine that would repeat values, because $$\cos(-\theta) = \cos\theta$$, so its piece grows upwards to 180°. The choice is an agreement, but there was hardly another one to make.

**The mirror.** If the point $$(\theta, x)$$ lies on the kept piece of the sine, then $$\sin\theta = x$$, so $$\arcsin x = \theta$$, and the point $$(x, \theta)$$ lies on the graph of the arcsine. Swapping the two coordinates is the mirror image in the line $$y = x$$, as lesson 3.5 showed.

**Why arcsine and arccosine add up to 90°.** Let $$\theta = \arcsin x$$. By the complement rule of lesson 6.2, which lesson 6.3 extended to every angle, $$\cos(90° - \theta) = \sin\theta = x$$. So $$90° - \theta$$ is an angle whose cosine is x. Is it **the** angle that the arccosine gives? θ lies between −90° and 90°, so $$90° - \theta$$ lies between 0° and 180°, and that is the range of the arccosine. So $$\arccos x = 90° - \arcsin x$$, for every x from −1 to 1.

Notice the shape of this argument. To show that some angle equals $$\arccos x$$ takes two checks: its cosine is x, **and** it lies in the range. The second check is the one that people forget.

**Why atan2 picks exactly one angle.** Divide the point $$(x, y)$$ by its distance $$r = \sqrt{x^2 + y^2}$$ from the origin. The result lies on the unit circle, and by lesson 6.3 its coordinates are a cosine and a sine:

$$\cos\theta = \frac{x}{r} \qquad\qquad \sin\theta = \frac{y}{r}$$

One of these conditions leaves two points of the circle. The two together leave one. The table of Step 8 follows quadrant by quadrant. In the upper left, for example, the fraction $$\tfrac{y}{x}$$ is negative, so its arctangent lies in quadrant four, half a turn away from the point, and adding 180° brings it there.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Think of the circle. The arcsine answers from the right half, with the point at the height x. The arccosine answers from the upper half, with the point that lies x to the right of the middle. The arctangent answers from the right half, with the point where the line of the slope x leaves the circle. Each half holds its value exactly once. Anything else you get by a mirror image, by full turns, or with atan2.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The angle of view of a camera

A camera has a sensor that is 36 mm wide. With a lens of the focal length f, a ray that lands on the edge of the sensor comes in at the angle α to the axis of the camera, where $$\tan\alpha = \tfrac{18}{f}$$. That is the pinhole picture from the paper of lesson 6.5. The camera sees the angle 2α from edge to edge. Find this angle of view for lenses of 24 mm, 50 mm and 200 mm.

**Asked.** The angle 2α for three focal lengths.

**Plan.** The tangent of α is known, so α is its arctangent. A half-angle in a camera lies between 0° and 90°, inside the range of the arctangent, so the calculator's angle is the one that is wanted. Then double it.

{% include figure.html name="inv-camera" caption="The camera from above. Half of the sensor, 18 mm, and the focal length f are the two short sides of a right triangle with the angle α at the lens." %}

**Work.**

| f | 18 / f | α = arctan(18 / f) | Angle of view 2α |
| --- | --- | --- | --- |
| 24 mm | 0.75 | 36.870° | 73.74° |
| 50 mm | 0.36 | 19.799° | 39.60° |
| 200 mm | 0.09 | 5.143° | 10.29° |

**Close.** Go forwards again for one of them: $$50 \tan 19.799° = 18.00$$ mm, half the sensor. Look at the pattern too. From 24 mm to 200 mm the focal length grows 8.3 times, and the angle shrinks only 7.2 times. The arctangent does not divide evenly. For the long lens it nearly does: a small number is close to its own arctangent in radians, and $$2 \cdot 0.09$$ rad is 10.31°, against the true 10.29°.

**Answer:** 73.74° at 24 mm, 39.60° at 50 mm and 10.29° at 200 mm.

### Example 2: The longest and the shortest day

Astronomy gives the time from sunrise to noon as an angle H, through which the Earth turns in that time:

$$\cos H = -\tan\varphi \cdot \tan\delta$$

Here φ is the latitude of the place. δ is the height of the Sun above the equator of the sky, which is 23.44° on 21 June and −23.44° on 21 December. The Earth turns 15° in an hour, so the day lasts $$\tfrac{2H}{15}$$ hours. Find the longest and the shortest day in Berlin, at the latitude 52.5°.

**Asked.** The length of the day on 21 June and on 21 December.

**Plan.** Work out the right-hand side. Take the arccosine. It gives angles from 0° to 180°, and a half day is an angle of that kind, so the calculator's angle is the one. Then turn the angle into hours.

**Work.** $$\tan 52.5° = 1.3032$$ and $$\tan 23.44° = 0.4336$$. Their product is 0.565. On 21 June that makes $$\cos H = -0.565$$, and

$$\begin{aligned} &H = \arccos(-0.565) = 124.40° \\[4pt] &\frac{2 \cdot 124.40}{15} = 16.59 \text{ h} \end{aligned}$$

The cosine is negative, so the angle is beyond 90°, and the day is longer than 12 hours.

Your move: do 21 December. Then try the same formula for 21 June in Tromsø in Norway, at the latitude 69.65°. Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

On 21 December δ is negative, and the two minus signs cancel. So $$\cos H = 0.565$$, and

$$\begin{aligned} &H = \arccos(0.565) = 55.60° \\[4pt] &\frac{2 \cdot 55.60}{15} = 7.41 \text{ h} \end{aligned}$$

In Tromsø $$\tan 69.65° = 2.6961$$, and on 21 June

$$\cos H = -2.6961 \cdot 0.4336 = -1.169$$

No angle has the cosine −1.169. The arccosine has no value, and the calculator shows an error. The error is the answer: there is no sunrise and no sunset. But is it day or night for the whole 24 hours? The side on which the number misses the range decides. As the cosine falls towards −1, the angle H grows towards 180°, and the day towards 24 hours. The value −1.169 lies beyond that end. So in Tromsø the Sun does not set on 21 June. On 21 December the value is +1.169. That is beyond the other end, where H shrinks to 0°, and the Sun does not rise.

The formula stops giving an angle when the product of the two tangents reaches 1. On 21 June that is where $$\tan\varphi = \tfrac{1}{\tan 23.44°} = \cot 23.44° = \tan(90° - 23.44°)$$, at the latitude 66.56°. This is the Arctic Circle.

</details>

**Close.** The two days in Berlin must add up to 24 hours, because $$\arccos(-x) = 180° - \arccos x$$ makes the two angles add up to 180°. They do: $$16.59 + 7.41 = 24.00$$. Now compare with the almanac of lesson 6.4, which had 16 h 50 min and 7 h 39 min. The formula gives 16 h 35 min and 7 h 25 min, about a quarter of an hour less each time. It counts the day from the moment when the middle of the Sun stands on a level horizon. The almanac counts from the first sight of the Sun's upper edge, and the air bends the light so that the Sun is seen a little before it is really up.

{% include figure.html name="inv-daylight" caption="The length of the day on 21 June against the latitude, by the formula. It grows from 12 hours at the equator to 24 hours at 66.56°. Further north the arccosine has no value, and the Sun does not set." %}

**Answer:** 16.59 h on 21 June and 7.41 h on 21 December. In Tromsø the arccosine has no value on 21 June, and the Sun does not set.

### Example 3: Off the usual path. A lid that opens too far

The lid of a large hatch swings up from lying flat, at 0°, through upright, at 90°, and comes to rest leaning back at 110°. A sensor on the lid measures how much of the pull of gravity acts along the lid. As a fraction of the full pull that is $$s = \sin\theta$$, where θ is the angle of the lid. The controller of the motor works out the angle as $$\theta = \arcsin s$$.

- (a) The lid stands at 70°. What does the sensor report, and what does the controller work out?
- (b) The same for 110°.
- (c) The sensor has a second channel. It reports $$c = \cos\theta$$, the part of the pull that acts across the lid. How can the controller get the angle right over the whole swing?

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$s = \sin 70° = 0.9397$$, and $$\arcsin 0.9397 = 70.00°$$. Correct.

(b) $$s = \sin 110° = 0.9397$$. It is the same number, because 110° and 70° are mirror images in the upright position. The controller works out 70.00° again. It believes that the lid still has 20° to go before it is upright, while the lid is 20° past it.

(c) With both numbers the controller has a point $$(c, s)$$ on the unit circle, and atan2 gives its angle. At 110° the cosine is $$c = -0.3420$$. The point lies in the upper left, so

$$\begin{aligned} &\operatorname{atan2}(0.9397, -0.3420) \\[4pt] &\quad = \arctan\!\left(\frac{0.9397}{-0.3420}\right) + 180° \\[4pt] &\quad = -70.00° + 180° = 110.00° \end{aligned}$$

At 70° the cosine is 0.3420, the point lies in the right half, and atan2 gives $$\arctan(2.7477) = 70.00°$$.

**Check.** The two readings must fit together: $$0.9397^2 + 0.3420^2 = 0.8830 + 0.1170 = 1.0000$$.

{% include figure.html name="inv-lid" caption="The lid at 70° and at 110°. The two positions are mirror images in the upright line, so the sensor along the lid reads the same. The sign of the second reading tells them apart." %}

**The wrong turn.** The wrong turn is the line $$\theta = \arcsin s$$ for a lid that passes 90°. The arcsine ends at 90°. Beyond it every sine comes a second time, and the arcsine answers with the first.

*How to notice:* before you put a measurement into an inverse function, write down two ranges. One is the range of the thing itself, here 0° to 110°. The other is the range of the function, here −90° to 90°. If the first does not fit inside the second, one number cannot be enough, and you need a second measurement or some other knowledge. Here the sine cannot say whether the lid leans forwards or backwards. The sign of the cosine can.

**Answer:** (a) 0.9397, and 70°. (b) 0.9397 again, and the controller works out 70° for a lid at 110°. (c) With $$\theta = \operatorname{atan2}(s, c)$$, which gives 110°.

</details>

## What people get wrong

- **The arctangent of a fraction used for a direction.** The opening. *How to notice:* try a point with a negative x. For two coordinates use atan2.
- **The calculator's angle taken for the only one.** *How to notice:* draw the circle and the line at the given height or the given distance to the right. It cuts the circle twice.
- **$$\arcsin(\sin\theta)$$ read as θ.** It is θ only between −90° and 90°. *How to notice:* compare the range of your angle with the range of the function, as in Example 3.
- **The arguments of atan2 in the wrong order.** Most languages want y first, and spreadsheets often want x first. *How to notice:* the point straight up, x = 0 and y = 1, must give 90°.
- **An error message taken for a slip of the finger.** $$\arcsin 1.152$$ has no value, and that can be the answer, as in Example 2. *How to notice:* ask what the thing itself does there. A value that misses the range by a hair is another matter. The sensor of Example 3 can report 1.003 for an upright lid, because no measurement is exact, and a program can arrive at 1.0000000000000002 by rounding. Then take 1, and do not trust the last degrees: near 1 the arcsine is steep, and 0.996 in place of 1 already gives 84.9° in place of 90°.
- **Radians taken for degrees.** In programs the inverse functions give radians. *How to notice:* the arcsine of 1 must be 90. If it comes out as 1.5708, convert.
- **The wrong sign after a triangle.** The triangle of Step 7 gives sizes only. *How to notice:* ask in which half of the circle the inverse function answers, and which sign the outer function has there.
- **$$\sin^{-1} x$$ read as one divided by the sine.** *How to notice:* the first is an angle and the second is a number without a unit.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Give the exact value in degrees and in radians, or say that there is none.

- (a) $$\arcsin\tfrac{1}{2}$$
- (b) $$\arccos\left(-\tfrac{1}{2}\right)$$
- (c) $$\arctan(-1)$$
- (d) $$\arcsin\left(-\tfrac{\sqrt{3}}{2}\right)$$
- (e) $$\arccos 0$$
- (f) $$\arctan\sqrt{3}$$
- (g) $$\arccos\tfrac{\sqrt{2}}{2}$$
- (h) $$\arcsin 2$$

<details class="check" markdown="1">
<summary>Solution</summary>

Find a special angle of lesson 6.3 with the given value, and then move it into the range of the function.

| | Thought | Degrees | Radians |
| --- | --- | --- | --- |
| (a) | sin 30° is ½, and 30° is in the range | 30° | $$\tfrac{\pi}{6}$$ |
| (b) | cos 60° is ½, so the angle is 180° − 60° | 120° | $$\tfrac{2\pi}{3}$$ |
| (c) | tan 45° is 1, and the arctangent is odd | −45° | $$-\tfrac{\pi}{4}$$ |
| (d) | sin 60° is √3/2, and the arcsine is odd | −60° | $$-\tfrac{\pi}{3}$$ |
| (e) | cos 90° is 0 | 90° | $$\tfrac{\pi}{2}$$ |
| (f) | tan 60° is √3 | 60° | $$\tfrac{\pi}{3}$$ |
| (g) | cos 45° is √2/2 | 45° | $$\tfrac{\pi}{4}$$ |
| (h) | no sine is larger than 1 | none | none |

**Check.** Every answer lies in the range of its function. The arccosine of a negative number is beyond 90°, as in (b). The arcsine and the arctangent of a negative number are negative, as in (c) and (d).

**Answer:** (a) 30°, π/6. (b) 120°, 2π/3. (c) −45°, −π/4. (d) −60°, −π/3. (e) 90°, π/2. (f) 60°, π/3. (g) 45°, π/4. (h) None.

</details>

**2.** There and back. Give the value.

- (a) $$\sin(\arcsin 0.3)$$
- (b) $$\arcsin(\sin 130°)$$
- (c) $$\arccos(\cos 330°)$$
- (d) $$\arctan(\tan 160°)$$
- (e) $$\arccos(\cos(-40°))$$
- (f) $$\arcsin(\sin 250°)$$
- (g) $$\arccos(\cos 200°)$$
- (h) $$\arcsin(\sin 4)$$, with the 4 in radians

<details class="check" markdown="1">
<summary>Solution</summary>

For (a) nothing has to be done. For the others find the angle in the range of the outer function that has the same sine, cosine or tangent.

(a) 0.3.

(b) 130° and 50° have the same sine, and 50° is in the range: 50°.

(c) 330° and 30° have the same cosine: 30°.

(d) 160° and −20° lie on one line through the centre: −20°.

(e) The cosine is even, so −40° and 40° have the same cosine: 40°.

(f) 250° is in quadrant three, 70° below the axis on the left. The angle on the right at the same height is −70°.

(g) 200° is 20° past 180°. The angle with the same cosine in the upper half is 20° before 180°: 160°.

(h) 4 rad lies between π and 4.71, in quadrant three. The other angle with the same sine is $$\pi - 4 = -0.858$$ rad, and that is in the range.

**Check.** Take one of them on the calculator: $$\sin 250° = -0.940$$ and $$\sin(-70°) = -0.940$$. Every answer lies in the range of its function.

**Answer:** (a) 0.3. (b) 50°. (c) 30°. (d) −20°. (e) 40°. (f) −70°. (g) 160°. (h) π − 4, which is −0.858 rad.

</details>

**3.** Work these out with a triangle and without a calculator.

- (a) $$\tan(\arcsin 0.6)$$
- (b) $$\tan\left(\arccos\tfrac{5}{13}\right)$$
- (c) $$\sin\left(\arctan\tfrac{7}{24}\right)$$
- (d) $$\tan(\arccos(-0.8))$$
- (e) $$\cos(\arctan(-3))$$
- (f) $$\sec(\arctan x)$$, as a formula in x

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Hypotenuse 1 and the side 0.6 across. The third side is $$\sqrt{1 - 0.36} = 0.8$$, and the tangent is $$\tfrac{0.6}{0.8} = 0.75$$.

(b) Hypotenuse 13 and the side 5 next to the angle. The third side is $$\sqrt{169 - 25} = 12$$, and the tangent is $$\tfrac{12}{5} = 2.4$$.

(c) The side 24 next to the angle and the side 7 across. The hypotenuse is $$\sqrt{576 + 49} = 25$$, and the sine is $$\tfrac{7}{25} = 0.28$$.

(d) For the size take 0.8: the third side is 0.6, and the tangent is $$\tfrac{0.6}{0.8} = 0.75$$. For the sign: the arccosine of a negative number lies in quadrant two, where the tangent is negative. So the value is −0.75.

(e) For the size: sides 1 and 3, hypotenuse $$\sqrt{10}$$, cosine $$\tfrac{1}{\sqrt{10}} = 0.316$$. For the sign: the arctangent of a negative number lies in quadrant four, where the cosine is positive. So the value is 0.316.

(f) Sides 1 and x, hypotenuse $$\sqrt{1 + x^2}$$. The secant is the hypotenuse by the side next to the angle: $$\sqrt{1 + x^2}$$. It is positive for every x, because the arctangent lies in the right half of the circle.

**Check.** With the calculator: $$\arctan\tfrac{7}{24} = 16.26°$$, and its sine is 0.28. $$\arccos(-0.8) = 143.13°$$, and its tangent is −0.75. $$\arctan(-3) = -71.57°$$, and its cosine is 0.316.

**Answer:** (a) 0.75. (b) 2.4. (c) 0.28. (d) −0.75. (e) 0.316. (f) $$\sqrt{1 + x^2}$$.

</details>

**4.** Give $$\operatorname{atan2}(y, x)$$ for each point $$(x, y)$$. Then say what the arctangent of $$\tfrac{y}{x}$$ would have given.

- (a) (3, 4)
- (b) (−3, 4)
- (c) (−3, −4)
- (d) (3, −4)
- (e) (0, −2)
- (f) (−5, 0)

<details class="check" markdown="1">
<summary>Solution</summary>

$$\arctan\tfrac{4}{3} = 53.13°$$. Use the table of Step 8.

| | Point | Where | atan2(y, x) | arctan(y/x) |
| --- | --- | --- | --- | --- |
| (a) | (3, 4) | right half | 53.13° | 53.13° |
| (b) | (−3, 4) | upper left | −53.13° + 180° = 126.87° | −53.13° |
| (c) | (−3, −4) | lower left | 53.13° − 180° = −126.87° | 53.13° |
| (d) | (3, −4) | right half | −53.13° | −53.13° |
| (e) | (0, −2) | straight down | −90° | no value: division by 0 |
| (f) | (−5, 0) | upper left, y = 0 | 0° + 180° = 180° | 0° |

**Check.** (b) is the mirror image of (a) in the y-axis, and $$180° - 53.13° = 126.87°$$. (c) lies half a turn from (a), and $$53.13° - 180° = -126.87°$$.

**Answer:** (a) 53.13°. (b) 126.87°. (c) −126.87°. (d) −53.13°. (e) −90°. (f) 180°. The plain arctangent is right for (a) and (d) only.

</details>

**5.** Find the angle between 0° and 360°, or say what is the matter.

- (a) θ is in quadrant two, and $$\sin\theta = 0.28$$.
- (b) θ is in quadrant three, and $$\cos\theta = -0.7$$.
- (c) θ is in quadrant four, and $$\tan\theta = -1.5$$.
- (d) θ is in quadrant three, and $$\tan\theta = 0.75$$.
- (e) $$\sin\theta = 0.5$$, and nothing else is known.
- (f) θ is in quadrant two, and $$\cos\theta = 0.3$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Take the calculator's angle, see in which quadrant it lies, and move to the wanted one with the table of Step 6.

(a) $$\arcsin 0.28 = 16.26°$$, in quadrant one. The other angle is $$180° - 16.26° = 163.74°$$.

(b) $$\arccos(-0.7) = 134.43°$$, in quadrant two. The other angle is $$360° - 134.43° = 225.57°$$.

(c) $$\arctan(-1.5) = -56.31°$$. That is already in quadrant four. Between 0° and 360° it is called $$-56.31° + 360° = 303.69°$$.

(d) $$\arctan 0.75 = 36.87°$$, in quadrant one. Half a turn on: 216.87°.

(e) This cannot be decided. 30° and 150° both fit.

(f) There is no such angle. In quadrant two every cosine is negative.

**Check.** Put two of them back: $$\sin 163.74° = 0.28$$ and $$\cos 225.57° = -0.70$$. Each answer lies in the quadrant that was asked for.

**Answer:** (a) 163.74°. (b) 225.57°. (c) 303.69°. (d) 216.87°. (e) Cannot be decided: 30° or 150°. (f) No such angle.

</details>

### In the wild

**6.** Lesson 6.3 sent a ship 120 km from its port on the bearing 220° and found it 91.9 km south and 77.1 km west of the port. Now go backwards from these two distances.

- (a) What does the helicopter app of the opening make of them?
- (b) Find the angle from east with atan2, and from it the bearing.
- (c) Find the bearing with the shortcut of Step 8.
- (d) Find the distance.

<details class="check" markdown="1">
<summary>Solution</summary>

East and north are positive, so the ship is at east = −77.1 and north = −91.9.

(a) $$\tan^{-1}\tfrac{-91.9}{-77.1} = \tan^{-1}(1.192) = 50.0°$$, and the app shows the bearing $$90° - 50.0° = 40.0°$$. That is the opposite direction.

(b) The point is in the lower left: $$\operatorname{atan2}(-91.9, -77.1) = 50.0° - 180° = -130.0°$$. The bearing is $$90° - (-130.0°) = 220.0°$$.

(c) Now north plays the part of x, and east the part of y. Both are negative, so the point is in the lower left again:

$$\begin{aligned} \operatorname{atan2}(-77.1, -91.9) &= \arctan(0.8390) - 180° \\[4pt] &= 40.0° - 180° = -140.0° \end{aligned}$$

The number 0.8390 is $$\tfrac{77.1}{91.9}$$. Add 360°: 220.0°.

(d) $$\sqrt{91.9^2 + 77.1^2} = 119.96$$ km, which is the 120 km up to the rounding of the two distances.

**Check.** The answers of (b) and (c) agree with each other and with the bearing that lesson 6.3 started from. The wrong answer of (a) is exactly 180° away from them.

**Answer:** (a) 40.0°, the opposite direction. (b) −130.0° from east, and the bearing 220.0°. (c) 220.0°. (d) 120 km.

</details>

**7.** Light that passes from one clear material into another changes its direction. Measure both angles from the line that stands at right angles to the surface. Then

$$n_1 \sin\theta_1 = n_2 \sin\theta_2$$

where n is 1.00 for air and 1.33 for water.

{% include figure.html name="inv-snell" caption="Left: a ray goes from air into water and is bent towards the upright line. Right: a ray in water meets the surface at a flat angle and does not get out." %}

- (a) A ray in air meets a lake at 50°. At which angle does it go on in the water?
- (b) A ray in the water comes up to the surface at 40°. At which angle does it go on in the air?
- (c) A ray in the water comes up at 60°. What does the calculator say, and what does that mean?
- (d) Up to which angle does light get out of water? And out of diamond, with n = 2.42?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sin\theta_2 = \tfrac{\sin 50°}{1.33} = \tfrac{0.7660}{1.33} = 0.576$$, and $$\theta_2 = \arcsin 0.576 = 35.17°$$. An angle between a ray and the upright line lies between 0° and 90°, so the calculator's angle is the one.

(b) $$\sin\theta_2 = 1.33 \sin 40° = 1.33 \cdot 0.6428 = 0.8549$$, and $$\theta_2 = 58.75°$$.

(c) $$\sin\theta_2 = 1.33 \sin 60° = 1.33 \cdot 0.8660 = 1.152$$. No angle has a sine larger than 1, and the calculator shows an error. The meaning: there is no ray in the air. All the light is thrown back into the water, and from below the surface looks like a mirror.

(d) The limit is where the sine reaches 1: $$\sin\theta_1 = \tfrac{1}{1.33} = 0.7519$$, so $$\theta_1 = 48.8°$$. For diamond $$\sin\theta_1 = \tfrac{1}{2.42} = 0.4132$$, and $$\theta_1 = 24.4°$$. Light inside a diamond gets out only if it meets a face steeply. Otherwise it is thrown back and forth inside, and that is why a cut diamond sparkles.

**Check.** In (a) and (b) the angle in the water is the smaller one both times: 35.17° against 50°, and 40° against 58.75°. That is as it should be, because water has the larger n.

**Answer:** (a) 35.17°. (b) 58.75°. (c) An error: no light gets out, and all of it is reflected. (d) 48.8° for water and 24.4° for diamond.

</details>

**8.** The thread of a screw is a ramp wound round a cylinder. Unwind one turn, and you have a right triangle: the base is the way once round, $$\pi d$$, and the height is the pitch p, the distance by which the screw moves on in one turn. The angle of the ramp is the lead angle

$$\lambda = \arctan\frac{p}{\pi d}$$

- (a) A bolt of the size M10 has the pitch 1.5 mm and the thread diameter 9.026 mm. Find its lead angle.
- (b) A nut under load stays where it is, without turning back by itself, if the lead angle is smaller than the friction angle $$\arctan\mu$$. The number μ says how well two surfaces hold on to each other: it is the steepest slope, rise by run, on which a block of the one still rests on a ramp of the other. For steel on steel μ is about 0.15. Does the nut hold?
- (c) With which pitch would this bolt just stop holding?
- (d) A screw that moves the table of a machine has the pitch 20 mm and the diameter 16 mm. Find its lead angle. Does it hold by itself?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\pi d = 28.356$$ mm, so $$\tfrac{p}{\pi d} = \tfrac{1.5}{28.356} = 0.0529$$ and $$\lambda = \arctan 0.0529 = 3.03°$$.

(b) The friction angle is $$\arctan 0.15 = 8.53°$$. The lead angle is far smaller, so the nut holds.

(c) At the limit the two angles are equal, and then their tangents are equal: $$\tfrac{p}{28.356} = 0.15$$, so $$p = 4.25$$ mm.

(d) $$\tfrac{20}{\pi \cdot 16} = \tfrac{20}{50.27} = 0.3979$$, and $$\lambda = 21.70°$$. That is more than 8.53°. The screw does not hold by itself: a push on the table turns it back. Such drives need a brake.

**Check.** The arctangent is an increasing function, so comparing two angles is the same as comparing their tangents: 0.0529 is less than 0.15, and 0.3979 is more. The angles were not needed for the decision, only for the picture.

**Answer:** (a) 3.03°. (b) Yes, because 3.03° is less than 8.53°. (c) 4.25 mm. (d) 21.70°, and it does not hold.

</details>

**9.** Without air, water that leaves a nozzle at the speed v and at the angle θ above the ground comes down at the distance

$$R = \frac{v^2 \sin 2\theta}{g} \qquad \text{with } g = 9.81 \text{ m/s}^2$$

A fountain has a nozzle with v = 12 m/s.

- (a) Find an angle at which the water comes down 8 m away.
- (b) There is a second one. Find it.
- (c) What about 16 m?
- (d) How far can the fountain reach, and at which angle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sin 2\theta = \tfrac{g R}{v^2} = \tfrac{9.81 \cdot 8}{144} = 0.545$$. The calculator gives $$2\theta = 33.02°$$, so $$\theta = 16.51°$$.

(b) The angle 2θ can be anything from 0° to 180°, and that is more than the arcsine covers. The other angle with the same sine is $$180° - 33.02° = 146.98°$$, and it gives $$\theta = 73.49°$$. A flat jet and a steep one come down at the same place.

(c) $$\sin 2\theta = \tfrac{9.81 \cdot 16}{144} = 1.09$$. The arcsine has no value. The fountain cannot reach 16 m at any angle.

(d) The sine is at most 1, and it is 1 for $$2\theta = 90°$$. So the reach is $$\tfrac{144}{9.81} = 14.68$$ m, at 45°.

**Check.** The two angles of (a) and (b) add up to 90°: $$16.51° + 73.49°$$. That must be so, because 2θ and 180° − 2θ have the same sine. Put one back: $$\tfrac{144 \cdot \sin 33.02°}{9.81} = 8.00$$ m.

**Answer:** (a) 16.51°. (b) 73.49°. (c) Not possible. (d) 14.68 m, at 45°.

</details>

**10.** A simple filter in an amplifier is made of a resistor R and a capacitor C. A sine wave of the frequency f comes out of it later than it went in, by the phase

$$\varphi = \arctan(2\pi f R C)$$

Take R = 1,000 Ω and C = 0.000001 F. Then RC = 0.001 s.

- (a) Find the phase for 50 Hz, 1,000 Hz and 10,000 Hz.
- (b) At which frequency is it 45°?
- (c) Can it reach 90°?
- (d) How late is the wave of 50 Hz, in milliseconds?

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| f | 2π f RC | φ |
| --- | --- | --- |
| 50 Hz | 0.3142 | 17.44° |
| 1,000 Hz | 6.283 | 80.96° |
| 10,000 Hz | 62.83 | 89.09° |

(b) The arctangent is 45° for the number 1: $$2\pi f \cdot 0.001 = 1$$, so $$f = \tfrac{1}{0.006283} = 159.2$$ Hz.

(c) No. The arctangent stays below 90° for every number, however large. The wave is never a full quarter of a period late.

(d) The period at 50 Hz is 20 ms, and the phase is the part $$\tfrac{17.44}{360}$$ of it: $$\tfrac{17.44}{360} \cdot 20 = 0.969$$ ms. This is the step from a phase to a shift in time of lesson 6.4.

**Check.** At 10,000 Hz the rule of Step 4 gives $$90° - \tfrac{57.3°}{62.83} = 89.09°$$, as in the table.

**Answer:** (a) 17.44°, 80.96° and 89.09°. (b) 159.2 Hz. (c) No. (d) 0.969 ms.

</details>

### Stretch

**11.** Find the mistake. After the wrong course of the opening a programmer repairs the app like this: "Work out $$\theta = \arctan\tfrac{\text{north}}{\text{east}}$$. If east is negative, add 180°."

- (a) Test the repair with the four positions (3, 4), (−3, 4), (−3, −4) and (3, −4), each given as (east, north).
- (b) Find a position for which the repaired app still fails.
- (c) What should the programmer have used?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\arctan\tfrac{4}{3} = 53.13°$$.

| (east, north) | arctan | Repaired | Right direction? |
| --- | --- | --- | --- |
| (3, 4) | 53.13° | 53.13° | yes |
| (−3, 4) | −53.13° | 126.87° | yes |
| (−3, −4) | 53.13° | 233.13° | yes, the same direction as −126.87° |
| (3, −4) | −53.13° | −53.13° | yes |

All four are right.

(b) A hiker straight north or straight south of the base has east = 0. The fraction divides by 0, and the app stops with an error or shows nonsense. These are the two simplest directions of all.

(c) $$\operatorname{atan2}(\text{north}, \text{east})$$. It was made for exactly this, and it has the cases x = 0 built in.

**Check.** $$\operatorname{atan2}(5, 0) = 90°$$ and $$\operatorname{atan2}(-5, 0) = -90°$$: straight north and straight south, with no division at all.

**Answer:** (a) All four are right. (b) Any position with east = 0. (c) atan2(north, east).

</details>

**12.** A painting 1.2 m high hangs with its lower edge 0.8 m above the level of your eyes. Its upper edge is then 2.0 m above that level. From the distance d, in metres, you see the painting under the angle

$$\theta(d) = \arctan\frac{2.0}{d} - \arctan\frac{0.8}{d}$$

{% include figure.html name="inv-painting" caption="The painting seen from the side. The angle θ is the difference of two angles of elevation." %}

- (a) Find the angle for 0.5 m, 0.8 m, 2 m and 5 m.
- (b) Very near and very far the painting looks small. Try more distances, and find the best one to within 0.1 m.
- (c) The astronomer Regiomontanus asked a question of this kind in 1471. The answer is that the best distance is $$\sqrt{0.8 \cdot 2.0}$$. Test it. What do the two arctangents add up to at that distance?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) and (b) The first row is $$\arctan\tfrac{2.0}{d}$$, the angle up to the upper edge. The second is $$\arctan\tfrac{0.8}{d}$$, for the lower edge. The third is their difference.

| d in m | 0.5 | 0.8 | 1.1 | 1.2 | 1.3 | 1.5 | 2 | 5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| upper edge | 75.96° | 68.20° | 61.19° | 59.04° | 56.98° | 53.13° | 45.00° | 21.80° |
| lower edge | 57.99° | 45.00° | 36.03° | 33.69° | 31.61° | 28.07° | 21.80° | 9.09° |
| θ | 17.97° | 23.20° | 25.16° | 25.35° | 25.37° | 25.06° | 23.20° | 12.71° |

The angle is largest near 1.3 m, where it is 25.37°. Around there it changes very little: from 1.1 m to 1.5 m it stays within a third of a degree.

(c) $$\sqrt{0.8 \cdot 2.0} = \sqrt{1.6} = 1.265$$ m. There the two arctangents are 57.69° and 32.31°, and $$\theta = 25.38°$$, a little more than at 1.2 m and at 1.3 m. The two add up to 90.00°. The reason: at this distance $$\tfrac{2.0}{d} \cdot \tfrac{0.8}{d} = \tfrac{1.6}{d^2} = 1$$, so the two numbers are each one divided by the other. Problem 13 shows that the arctangents of two such numbers always add up to 90°. The same rule shows why this distance is the best one. It turns $$\arctan\tfrac{2.0}{d}$$ into $$90° - \arctan\tfrac{d}{2.0}$$ and $$\arctan\tfrac{0.8}{d}$$ into $$90° - \arctan\tfrac{d}{0.8}$$. So the angle is also

$$\theta(d) = \arctan\frac{d}{0.8} - \arctan\frac{d}{2.0}$$

Put $$D = \tfrac{1.6}{d}$$. Then $$\tfrac{d}{0.8} = \tfrac{2.0}{D}$$ and $$\tfrac{d}{2.0} = \tfrac{0.8}{D}$$, and the line above is the angle at the distance D. So every distance d has a partner $$\tfrac{1.6}{d}$$ with the same angle. The table shows one single top. A single best distance cannot have a partner other than itself, so $$d = \tfrac{1.6}{d}$$, and that is $$d = \sqrt{1.6}$$.

**Check.** At 2 m the first arctangent is exactly 45°, because the upper edge is as high as you are far. At 0.8 m the second one is, for the lower edge. And the angle is the same at 0.8 m and at 2 m, 23.20°. That is no accident: $$0.8 \cdot 2 = 1.6$$, and (c) shows what is special about two distances with this product.

**Answer:** (a) 17.97°, 23.20°, 23.20° and 12.71°. (b) About 1.3 m. (c) At 1.265 m the angle is 25.38°, the largest, and the two arctangents add up to 90°.

</details>

**13.** Two numbers that multiply to 1.

- (a) Show with a right triangle that $$\arctan x + \arctan\tfrac{1}{x} = 90°$$ for every positive x.
- (b) Work out both arctangents for x = −2. What is the rule for negative x, and why?
- (c) $$\arctan 0.25 = 14.04°$$. Find $$\arctan 4$$ without the arctangent key.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Draw a right triangle with the short sides 1 and x. For the angle across from x, the side across is x and the side next to it is 1, so its tangent is x. For the other acute angle the parts are swapped, and its tangent is $$\tfrac{1}{x}$$. Both angles lie between 0° and 90°, inside the range of the arctangent, so they **are** $$\arctan x$$ and $$\arctan\tfrac{1}{x}$$. The two acute angles of a right triangle add up to 90°.

(b) $$\arctan(-2) = -63.43°$$ and $$\arctan(-0.5) = -26.57°$$. They add up to −90°. For a negative x the rule is

$$\arctan x + \arctan\frac{1}{x} = -90°$$

The arctangent is odd. Both terms change their sign when x does, so the sum changes its sign too.

(c) $$\arctan 4 = 90° - \arctan 0.25 = 90° - 14.04° = 75.96°$$.

**Check.** At x = 1 both terms are 45°. And (b) could not have come out as 90°: two negative angles cannot add up to a positive one. A formula that holds "for every x" on paper can change at 0, where $$\tfrac{1}{x}$$ jumps.

**Answer:** (a) As shown. (b) −63.43° and −26.57°. For negative x the sum is −90°, because the arctangent is odd. (c) 75.96°.

</details>

## In a paper

D. G. Lowe, "Distinctive Image Features from Scale-Invariant Keypoints", International Journal of Computer Vision, volume 60, 2004, pages 91 to 110.

To find the same object in two photographs, a program first looks for points that stand out, and then it describes the small patch of picture around each one. If the camera was tilted between the two photographs, the patches are turned against each other, and a plain comparison fails. Lowe's method gives every such point a direction of its own, taken from the picture itself, and describes the patch as seen from that direction. Then a turn of the camera changes nothing. The direction comes from the way the brightness L changes from one pixel to the next:

> For each image sample, L(x, y), at this scale, the gradient magnitude, m(x, y), and orientation, θ(x, y), is precomputed using pixel differences:

The two formulas that follow are built from two differences of the brightness: between the right and the left neighbour of a pixel, and between the upper and the lower one. Give them short names, which are this page's and not the paper's:

$$\begin{aligned} &a = L(x+1, y) - L(x-1, y) \\[4pt] &b = L(x, y+1) - L(x, y-1) \end{aligned}$$

With these names the paper's two formulas are

$$m(x, y) = \sqrt{a^2 + b^2} \qquad\qquad \theta(x, y) = \tan^{-1}\!\left(\frac{b}{a}\right)$$

The number a says how much brighter the picture gets from left to right, and b says the same from below to above. Together they make an arrow $$(a, b)$$ that points towards the light. m is its length, by Pythagoras, and θ is its direction.

Take a pixel whose right neighbour is brighter than its left one by 30, on a scale from 0 to 255, and whose upper neighbour is brighter than its lower one by 40. Then a = 30 and b = 40, so $$m = \sqrt{30^2 + 40^2} = 50$$ and $$\theta = \tan^{-1}\tfrac{40}{30} = 53.13°$$. Now take a pixel where both are the other way round: a = −30 and b = −40. The length is 50 again. The formula as it is printed gives $$\tan^{-1}\tfrac{-40}{-30} = 53.13°$$ again. But the two arrows point in opposite directions. The edge of a bright patch and the same edge of a dark patch would get the same direction.

Is that what the paper means? Its next lines settle it:

> The orientation histogram has 36 bins covering the 360 degree range of orientations.

Thirty-six bins of 10° each cover a full turn. A plain arctangent gives angles from −90° to 90° only, and would leave half of the bins empty for ever. So the $$\tan^{-1}$$ of the formula has to be read as the two-argument arctangent, $$\theta = \operatorname{atan2}(b, a)$$. The first pixel gets 53.13°, in the bin from 50° to 60°. The second gets −126.87°, which is 233.13°, in the bin from 230° to 240°. Programs that carry out the method work it out in this way.

Papers often write $$\tan^{-1}\tfrac{y}{x}$$ as shorthand for "the direction of the arrow (x, y)". The words around the formula tell you which function is meant. Here it was the range of the histogram.

## In code

Optional. Nothing later depends on it.

```python
"""Inverse trigonometric functions: ranges, errors and directions."""
import math


def bearing(east, north):
    """Compass bearing in degrees, 0 to 360, to a point from here."""
    return math.degrees(math.atan2(east, north)) % 360


def naive_bearing(east, north):
    """The app of the opening: one arctangent of a fraction."""
    return 90 - math.degrees(math.atan(north / east))


if __name__ == "__main__":
    for east, north in ((7.2, 9.6), (-7.2, 9.6), (-7.2, -9.6), (7.2, -9.6)):
        wrong = naive_bearing(east, north)
        right = bearing(east, north)
        print(f"{east:5.1f} {north:5.1f} {wrong:7.2f} {right:7.2f}")
    back = math.asin(math.sin(math.radians(150)))
    print(f"{math.degrees(back):.2f}")
    try:
        math.asin(1.152)
    except ValueError as error:
        print("asin(1.152):", error)
```

```text
  7.2   9.6   36.87   36.87
 -7.2   9.6  143.13  323.13
 -7.2  -9.6   36.87  216.87
  7.2  -9.6  143.13  143.13
30.00
asin(1.152): math domain error
```

The columns are east, north, the bearing of the app and the true bearing. The app is right in the two quadrants on the east side and half a turn off in the two on the west side. The next line is $$\arcsin(\sin 150°)$$ from Step 5. The last line is what Python makes of the ray of problem 7 that does not get out of the water. (From Python 3.14 on the message is longer: `expected a number in range from -1 up to 1, got 1.152`.) Note the two conversions: Python's inverse functions give radians.

**Your turn.** Write `day_length(latitude, declination)` with the formula of Example 2, both angles in degrees. Let it give 24 where the Sun does not set and 0 where it does not rise. Print it for the latitudes 0°, 52.5°, 66.5° and 69.65°, for 21 June and for 21 December.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def day_length(latitude, declination):
    """Hours of daylight by the formula of Example 2."""
    phi, delta = math.radians(latitude), math.radians(declination)
    x = -math.tan(phi) * math.tan(delta)
    if x <= -1:
        return 24.0
    if x >= 1:
        return 0.0
    return 2 * math.degrees(math.acos(x)) / 15


for latitude in (0, 52.5, 66.5, 69.65):
    june = day_length(latitude, 23.44)
    december = day_length(latitude, -23.44)
    print(f"{latitude:5.2f} {june:6.2f} {december:6.2f}")
```

```text
 0.00  12.00  12.00
52.50  16.59   7.41
66.50  23.42   0.58
69.65  24.00   0.00
```

The two tests before the arccosine are its domain, written as code. They decide what an input outside −1 to 1 means before the function is called, instead of catching an error afterwards.

</details>
