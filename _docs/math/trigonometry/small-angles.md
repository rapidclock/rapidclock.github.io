---
title: "Small Angles"
description: "A laser level and a tape measure are each off by half a degree. Over a wall of 4 m the level is wrong by 3.5 cm and the tape by a seventh of a millimetre. This lesson explains the difference. For a small angle in radians the sine and the tangent are nearly the angle itself, and the cosine falls short of 1 by nearly half the square of the angle. You learn to use both rules, to say how large their errors are, and to decide how small an angle must be for the accuracy you need. The examples are the distance to the horizon, a pool that looks shallower than it is, and a rail that grows by 12 mm. The paper is the robot study of lesson 6.1, whose central steps you can now follow."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/trigonometry/angles-and-radians/
  - /math/trigonometry/angle-sums/
next:
  - /math/trigonometry/mixed-practice/
---

## The problem

A carpenter fits a row of cabinets along a wall that is 4 m long. Two tools do the measuring. A laser level throws a line of light along the wall, and the tops of the cabinets follow that line. A tape measure gives the length of the wall, and the cabinets are cut to fit it.

Suppose each tool is off by half a degree. The line of the level is tilted by 0.5°, so it climbs a little on its way along the wall. The tape is not held along the foot of the wall. Its far end sits a little too high, so the tape runs at 0.5° to the line that it should measure.

Lesson 6.2 gives both errors. After 4 m the line of the level is too high by

$$4 \cdot \tan 0.5° = 4 \cdot 0.0087269 = 0.0349 \text{ m}$$

The tape lies along the hypotenuse of a right triangle whose adjacent side is the wall. It reads

$$\frac{4}{\cos 0.5°} = \frac{4}{0.99996192} = 4.000152 \text{ m}$$

| tool | off by | error over 4 m |
| --- | --- | --- |
| laser level | 0.5° | 34.9 mm |
| tape measure | 0.5° | 0.15 mm |

The angle is the same, and the two errors differ by a factor of about 230. With the level, the last cabinet hangs 3.5 cm higher than the first, and a glass slides along the worktop. With the tape, nobody will ever find the fault.

So is half a degree a small angle? For the tape it is. For the level it is not.

{% include figure.html name="sma-tools" caption="The same tilt in two tools, drawn far too large. The tilted line of the level ends 34.9 mm too high. The tilted tape is longer than the wall by 0.15 mm." %}

Now work out both errors again, this time without the tangent key and without the cosine key. Write the angle in radians: $$0.5 \cdot \tfrac{\pi}{180} = 0.008727$$. Then

$$\begin{aligned} \text{level:}\quad & 4 \cdot 0.008727 = 0.0349 \text{ m} \\[4pt] \text{tape:}\quad & 4 \cdot \tfrac{0.008727^2}{2} = 4 \cdot 0.00003808 = 0.000152 \text{ m} \end{aligned}$$

These are the same two answers, and they came from the angle alone, by multiplying.

**Why do these two shortcuts work, how wrong can they be, and how small must an angle be before you may use them?**

## Building the idea

### Step 1: Look at a small angle on the unit circle

Take the unit circle of lesson 6.3 and an angle x, measured in radians. By lesson 6.1 the arc from the point (1, 0) up to the point P of the angle has the length x. The height of P is $$\sin x$$, and P lies $$\cos x$$ to the right of the centre. Add the line that touches the circle at (1, 0) and runs straight up. By lesson 6.5 the ray through P meets that line at the height $$\tan x$$.

{% include figure.html name="sma-circle" caption="A small angle on the unit circle, drawn large. Three lengths run upwards: the height of the point, the arc, and the piece of the touching line. A fourth length, the gap between the foot of the height and the circle, is much shorter than the other three." %}

Three lengths lead upwards from the horizontal axis: the height $$\sin x$$, the arc x, and the piece $$\tan x$$ of the touching line. For a small angle they are squeezed into a thin sliver, and they are nearly equal. A fourth length is the gap between the foot of the height and the point (1, 0). It is $$1 - \cos x$$, and it is much shorter than the other three.

| angle | x in radians | sin x | tan x | 1 − cos x |
| --- | --- | --- | --- | --- |
| 30° | 0.523599 | 0.500000 | 0.577350 | 0.133975 |
| 10° | 0.174533 | 0.173648 | 0.176327 | 0.015192 |
| 5° | 0.087266 | 0.087156 | 0.087489 | 0.003805 |
| 1° | 0.017453 | 0.017452 | 0.017455 | 0.000152 |
| 0.5° | 0.008727 | 0.008727 | 0.008727 | 0.000038 |

Read the rows from the top. At 30° the sine is 4.5% below x and the tangent is 10% above it. At 10° they are 0.5% below and 1% above. At 1° the three numbers differ only in the sixth decimal.

Now read the last column. At 1° the gap is a hundred times smaller than the sine. It also shrinks faster. From 10° to 1° the sine falls to a tenth, and the gap falls to a hundredth.

The table suggests two rules, and the rest of the lesson is about them:

$$\begin{aligned} \sin x &\approx x \qquad \tan x \approx x \qquad \cos x \approx 1 - \frac{x^2}{2} \\[4pt] &\text{for a small angle } x \text{ in radians} \end{aligned}$$

**The angle must be in radians.** The arc is equal to the angle only when the angle is measured in radians, because that is how the radian was defined in lesson 6.1. For an angle of θ degrees the rule reads

$$\sin\theta \approx \theta \cdot \frac{\pi}{180} = 0.017453\,\theta$$

A few values are worth carrying in your head.

| angle | in radians | on the ground |
| --- | --- | --- |
| 1° | 0.01745 | 17.5 mm for each metre |
| 1 thousandth of a radian | 0.001 | 1 mm for each metre |
| 1 minute of arc, a 60th of a degree | 0.000291 | 0.29 mm for each metre |
| 1 second of arc, a 3600th of a degree | 0.00000485 | 4.85 mm for each kilometre |

With the first line the carpenter needs no calculator: half a degree is 8.7 mm for each metre, and 4 m make 35 mm.

### Step 2: Why the three lengths squeeze together

The picture holds three shapes, each inside the next. Call the centre O, the point (1, 0) A, and the point on the touching line T.

{% include figure.html name="sma-squeeze" caption="Three shapes on one angle. The triangle with its corner on the circle lies inside the slice of the disc, and the slice lies inside the triangle with its corner on the touching line." %}

- The triangle OAP has the base OA = 1 and the height $$\sin x$$. Its area is $$\tfrac{1}{2}\sin x$$.
- The slice of the disc between OA and OP is the share $$\tfrac{x}{2\pi}$$ of the whole disc, whose area is π. Its area is $$\tfrac{x}{2}$$.
- The triangle OAT has the base 1 and the height $$\tan x$$. Its area is $$\tfrac{1}{2}\tan x$$.

A shape that lies inside another has the smaller area. Doubling all three areas gives

$$\sin x < x < \tan x \qquad \text{for } 0 < x < \tfrac{\pi}{2}$$

That one line carries the whole lesson. It says more than "nearly equal". It says on which side each number lies: the sine is below the angle, and the tangent is above it.

Now divide the line by $$\sin x$$, which is positive. That gives $$1 < \tfrac{x}{\sin x} < \tfrac{1}{\cos x}$$. Turned upside down, with the order reversed:

$$\cos x < \frac{\sin x}{x} < 1$$

The quotient of the sine and the angle is caught between the cosine and 1. As the angle shrinks, the cosine goes to 1, and the quotient has nowhere else to go.

| x | cos x | sin x divided by x |
| --- | --- | --- |
| 0.5 | 0.877583 | 0.958851 |
| 0.1 | 0.995004 | 0.998334 |
| 0.01 | 0.999950 | 0.999983 |

The quotient does not sit just anywhere in its cage. It stays about a third of the way down from the top. Step 4 says why.

### Step 3: How good is sin x ≈ x?

A rule that says "nearly" is of little use until it says how nearly. Subtract the sine from the angle, and look at what is left.

| x | sin x | x − sin x | x³ ⁄ 6 |
| --- | --- | --- | --- |
| 0.8 | 0.717356 | 0.082644 | 0.085333 |
| 0.4 | 0.389418 | 0.010582 | 0.010667 |
| 0.2 | 0.198669 | 0.001331 | 0.001333 |
| 0.1 | 0.099833 | 0.000167 | 0.000167 |

Each time x is halved, the error falls to about an eighth: 0.082644, then 0.010582, then 0.001331. An eighth is a half cubed. So the error goes with the cube of the angle. Divide the errors by x³ to find the factor: $$\tfrac{0.010582}{0.064} = 0.1653$$ and $$\tfrac{0.001331}{0.008} = 0.1664$$. The factor settles at one sixth.

$$x - \sin x \approx \frac{x^3}{6} \qquad\text{so}\qquad \sin x \approx x - \frac{x^3}{6}$$

The section after these steps shows where the sixth comes from, and proves that the error is never larger than $$\tfrac{x^3}{6}$$.

As a share of the sine itself, the error of the plain rule is close to $$\tfrac{x^2}{6}$$. That is the number to remember.

| angle | x in radians | x² ⁄ 6 | what it means |
| --- | --- | --- | --- |
| 1° | 0.0175 | 0.00005 | the rule is off by 1 part in 20,000 |
| 5.7° | 0.1 | 0.0017 | off by 0.17% |
| 14° | 0.245 | 0.01 | off by 1% |
| 30° | 0.524 | 0.046 | off by nearly 5% |

For the tangent the same work gives $$\tan x - x \approx \tfrac{x^3}{3}$$. The tangent is on the other side of the angle, and twice as far away as the sine. At x = 0.2 the tangent is 0.202710, too large by 0.002710, and $$\tfrac{x^3}{3}$$ is 0.002667.

When the plain rule is not good enough, keep the next term. At x = 0.5, which is nearly 29°, the plain rule gives 0.5 for a sine of 0.479426. With the next term,

$$0.5 - \frac{0.5^3}{6} = 0.5 - 0.020833 = 0.479167$$

That is off by 0.05%. Stage 11 shows that the pattern goes on with further terms, and many computer programs find their sines with a sum of this kind. (The pocket calculator of lesson 6.8 goes another way, with turns and halvings.)

### Step 4: The cosine is flat near zero

The rule for the cosine comes from an identity of lesson 6.8, the one that lowers a power:

$$1 - \cos x = 2\,\sin^2\frac{x}{2}$$

For a small angle, $$\sin\tfrac{x}{2}$$ is nearly $$\tfrac{x}{2}$$. So

$$\begin{aligned} &1 - \cos x \approx 2 \cdot \left(\frac{x}{2}\right)^2 = \frac{x^2}{2} \\[4pt] &\text{and}\quad \cos x \approx 1 - \frac{x^2}{2} \end{aligned}$$

| x | cos x | 1 − x² ⁄ 2 | difference | x⁴ ⁄ 24 |
| --- | --- | --- | --- | --- |
| 0.8 | 0.696707 | 0.680000 | 0.016707 | 0.017067 |
| 0.4 | 0.921061 | 0.920000 | 0.001061 | 0.001067 |
| 0.2 | 0.980067 | 0.980000 | 0.000067 | 0.000067 |
| 0.1 | 0.995004 | 0.995000 | 0.000004 | 0.000004 |

This rule is very good. At 0.4, which is 23°, it is off by one part in a thousand. Its error is close to $$\tfrac{x^4}{24}$$, so halving the angle cuts the error to a sixteenth. The true cosine is always a little above the rule.

Now the cage of Step 2 can be read. The quotient $$\tfrac{\sin x}{x}$$ is close to $$1 - \tfrac{x^2}{6}$$, and the cosine is close to $$1 - \tfrac{x^2}{2}$$. So the quotient lies a third of the way down from 1 to the cosine.

{% include figure.html name="sma-cos" caption="The cosine near zero, with the two rules. The level line at 1 leaves the curve early. The curve of the rule with the square stays with it until about half a radian." %}

Look at what the rule says. Near zero the graph of the cosine is flat, like the top of a broad hill. A few steps away from the summit you have hardly lost any height. A small angle changes the sine in step with itself, and it changes the cosine almost not at all. For x = 0.01 the sine has moved by 0.01 and the cosine by 0.00005.

That is what the carpenter found. The error of the level is a tangent, about $$4x$$. The tape reads $$\tfrac{4}{\cos x}$$. By the geometric series of lesson 5.4, $$\tfrac{1}{1-u}$$ is close to $$1 + u$$ for a small u, so $$\tfrac{1}{\cos x}$$ is close to $$1 + \tfrac{x^2}{2}$$, and the error of the tape is about $$4 \cdot \tfrac{x^2}{2}$$. The quotient of the two errors is

$$\frac{4x}{4 \cdot \tfrac{x^2}{2}} = \frac{2}{x} = \frac{2}{0.008727} = 229$$

That is the factor of the opening. It grows as the angle shrinks.

Two names keep these apart. A quantity that goes with x is **of the first order**. A quantity that goes with x² is **of the second order**. An error of the first order is as small as the angle. An error of the second order is as small as the square of the angle, so one part in a hundred becomes one part in ten thousand.

**The rule read backwards.** Flatness cuts both ways. If a small angle hardly changes the cosine, then a tiny change of the cosine belongs to an angle that is not tiny at all. Write the cosine as 1 − s, with s for the shortfall. Then $$\tfrac{x^2}{2} \approx s$$, so

$$x \approx \sqrt{2s}$$

A shelf board is cut 1 mm too long for an alcove that is 1000 mm wide. It goes in only at a slant, with one end raised. How high does that end stand? The cosine of the slant is $$\tfrac{1000}{1001}$$, which is short of 1 by 0.000999. So

$$x \approx \sqrt{2 \cdot 0.000999} = \sqrt{0.001998} = 0.0447$$

and the raised end stands $$1001 \cdot 0.0447 = 44.7$$ mm above the other. Pythagoras' theorem agrees: $$\sqrt{1001^2 - 1000^2} = \sqrt{2001} = 44.7$$ mm.

{% include figure.html name="sma-shelf" caption="A board that is 1 mm longer than the alcove is wide. It fits only at a slant, and its raised end stands 44.7 mm high. The picture is not to scale." %}

One millimetre too long, and the end stands 45 mm high. The square root does that: the root of a small number is much larger than the number. Example 1 and Example 3 use the rule in this direction.

Machinists have names for the two cases. A tilt that enters through a sine is a sine error, and it has to be controlled. A tilt that enters through a cosine is a cosine error, and it can usually be forgiven. Lesson 6.8 met the other face of the same fact: a small angle should never be worked out from its cosine, because digits are lost on the way. There, at 8°, four digits of the cosine gave barely three digits of the angle. At 2° they give barely two, and below half a degree none at all.

### Step 5: First order, second order, third order

Every quantity in this lesson goes with some power of the angle. That power is its order, and the order tells you at once what happens when the angle changes.

| quantity | at x = 0.2 | at x = 0.1 | at x = 0.05 | goes like | order |
| --- | --- | --- | --- | --- | --- |
| sin x | 0.198669 | 0.099833 | 0.049979 | x | first |
| 1 − cos x | 0.019933 | 0.004996 | 0.001250 | x² ⁄ 2 | second |
| x − sin x | 0.001331 | 0.000167 | 0.000021 | x³ ⁄ 6 | third |
| tan x − sin x | 0.004041 | 0.000501 | 0.000063 | x³ ⁄ 2 | third |

Halve the angle. A quantity of the first order is halved, one of the second order falls to a quarter, and one of the third order falls to an eighth. Read each row from left to right to see it.

**The first order is the world of straight lines.** Twice the angle gives twice the sine, and three times the angle gives three times the sine. Lesson 6.11 ended on this sentence about a detector of gravitational waves: "for angles this small the sine doubles when the angle doubles." Now you can say how exactly. By the double-angle formula of lesson 6.8,

$$\frac{\sin 2x}{2\,\sin x} = \cos x \approx 1 - \frac{x^2}{2}$$

So the doubling is wrong by the share $$\tfrac{x^2}{2}$$. At 0.14 rad, which is 8°, that is 1%. At a millionth of a radian it is 5 parts in ten million million. The angles in that detector are far smaller still, and that is why its output can be read as proportional to the stretch that it measures.

In the world of straight lines, small effects simply add. If one cause tilts a thing by x and another by y, the sine of the total is nearly x + y, and each cause can be studied alone. The paper at the end of this lesson is built on that.

**The chord and the arc.** Lesson 6.1 compared an arc with its chord and noticed that the difference fell to a quarter whenever the angle was halved. It left the reason to this lesson. Draw the line from the centre to the middle of the chord. It cuts the angle x in half and makes two right triangles with the hypotenuse 1. Half of the chord is the side opposite the angle $$\tfrac{x}{2}$$, so it is $$\sin\tfrac{x}{2}$$, and the whole chord on the unit circle is $$2\sin\tfrac{x}{2}$$. With the better rule of Step 3,

$$2\,\sin\frac{x}{2} \approx 2\left(\frac{x}{2} - \frac{1}{6}\left(\frac{x}{2}\right)^3\right) = x - \frac{x^3}{24}$$

The chord is shorter than the arc by the share $$\tfrac{x^2}{24}$$. That share is of the second order, so half the angle gives a quarter of it. For 30° the angle is 0.5236 and the share is $$\tfrac{0.5236^2}{24} = 0.0114$$, the 1.1% of the table in lesson 6.1.

The chord also leaves the arc sideways. In the middle, the arc stands above its chord by $$r\left(1 - \cos\tfrac{x}{2}\right)$$ on a circle of radius r, and by the rule for the cosine that is close to

$$\frac{r\,x^2}{8}$$

{% include figure.html name="sma-chord" caption="An arc, its chord, and the height of the arc above the chord. For a small angle the chord is shorter than the arc by a share of the second order, and the height is of the second order as well." %}

Two uses, both from lesson 6.13.

- The laser of the robot takes a reading for every degree. On a wall 8 m away, neighbouring spots are $$8 \cdot 0.017453 = 0.1396$$ m apart along the arc. The straight distance between them is shorter by the share $$\tfrac{0.017453^2}{24} = 0.0000127$$, which is 0.002 mm. Arc and chord are the same thing there.
- A program draws a circle as 72 straight strokes, one for every 5°. That is 0.0873 rad, so each stroke leaves the circle by $$\tfrac{0.0873^2}{8} = 0.00095$$ of the radius. On a circle of radius 100 dots that is a tenth of a dot, and nobody sees corners. On a circle of radius 1000 dots it is nearly a whole dot, and the corners show. To stay within a tenth of a dot there, the step must shrink until $$\tfrac{1000\,x^2}{8} = 0.1$$, which gives x = 0.0283 and $$\tfrac{2\pi}{0.0283} = 222$$ strokes. Ten times the radius needs about three times the strokes, not ten times, because the gap goes with the square of the step.

### Step 6: How small is small enough?

Now the question of the opening has an answer, and the answer is not an angle. It is a short routine.

1. Write the angle in radians.
2. Name the rule that you are about to use, and its error as a share of the true value.
3. Compare that share with the accuracy that you need.

| rule | its error, as a share | the rule gives |
| --- | --- | --- |
| sin x ≈ x | x² ⁄ 6 | too much |
| tan x ≈ x | x² ⁄ 3 | too little |
| cos x ≈ 1 | x² ⁄ 2 | too much |
| cos x ≈ 1 − x² ⁄ 2 | x⁴ ⁄ 24 | too little |
| chord ≈ arc | x² ⁄ 24 | the chord is the shorter one |

Turned round, the list gives the largest angle for a wanted accuracy. For the sine and 1%, $$\tfrac{x^2}{6} = 0.01$$ gives $$x = \sqrt{0.06} = 0.245$$, which is 14°. The next table holds the true limits, found by trying angles on a computer and rounded. For the first three rules the formulas of the list give the same numbers to within a few per cent. For the last rule they reach a little too far at large angles: 60° in place of 53° in the first row, and 40° in place of 38° in the second.

| accuracy wanted | sin x ≈ x | tan x ≈ x | cos x ≈ 1 | cos x ≈ 1 − x² ⁄ 2 |
| --- | --- | --- | --- | --- |
| 5% | 31° | 22° | 18° | 53° |
| 1% | 14° | 9.9° | 8.1° | 38° |
| 0.1% | 4.4° | 3.1° | 2.6° | 22° |
| 0.01% | 1.4° | 1.0° | 0.8° | 13° |

{% include figure.html name="sma-budget" caption="The largest angle at which each rule is still good to 1%. The rule for the cosine that keeps the square reaches far beyond the other three." %}

Look down the first three columns. From the second row on, each row asks for ten times the accuracy, and the angle shrinks only to about a third. From the second row to the fourth, the accuracy is a hundred times better and the angle is a tenth as large. That is the second order at work. Two rules of thumb follow: below 10° the plain rules are good to about 1%, and below 1° they are good to about 0.01%.

Three people use the table and get three answers.

- The carpenter wants the wall right to 1 mm on 4 m, a share of 0.00025. To take the reading of a tilted tape for the wall itself is the rule cos x ≈ 1. So $$x = \sqrt{2 \cdot 0.00025} = 0.0224$$, which is 1.3°. A tape that is tilted by less than that needs no correction. At 2° it would read 2.4 mm too long.
- A clockmaker wants a clock that is right to a second a day, a share of 0.000012. If the rule for the sine is to be that good, $$x = \sqrt{6 \cdot 0.000012} = 0.0085$$, which is half a degree. For a clock, a swing of 3° is not a small angle. Problem 6 works out what a swing really costs.
- A student sketches the forces on a ramp from data with two digits. An error of 5% does not matter there, and anything below 15° will do.

So "small" is not a property of an angle. It is a comparison between the square of the angle and the accuracy that the job needs.

### Step 7: A small change of an angle that is not small

Most angles in real problems are not small. But the changes in them often are: an error of reading, a short step of time, a slight turn. The rules deal with those through the sum formulas of lesson 6.8. Let a be any angle and ε a small one, in radians.

$$\begin{aligned} \sin(a + \varepsilon) &= \sin a\,\cos\varepsilon + \cos a\,\sin\varepsilon \\[4pt] &\approx \sin a + \varepsilon\,\cos a \end{aligned}$$

The cosine of ε was replaced by 1 and its sine by ε. In the same way

$$\cos(a + \varepsilon) \approx \cos a - \varepsilon\,\sin a$$

What was dropped is of the size $$\tfrac{\varepsilon^2}{2}$$.

Read the first line slowly. When the angle grows by a small ε, the sine grows by ε times the cosine. The cosine is the rate of exchange between a change of the angle and a change of the sine. Where the cosine is 1, at the angle 0, the sine moves in step with the angle. Where the cosine is 0, at 90°, the sine does not move at all.

Try it. From $$\sin 30° = 0.5$$ and $$\cos 30° = 0.866025$$, with ε = 1° = 0.017453:

$$\begin{aligned} \sin 31° &\approx 0.5 + 0.017453 \cdot 0.866025 \\[4pt] &= 0.5 + 0.015115 \\[4pt] &= 0.515115 \end{aligned}$$

The calculator says 0.515038. The rule is off by 0.00008, which is the size of $$\tfrac{\varepsilon^2}{2}$$ times $$\sin 30°$$.

{% include figure.html name="sma-change" caption="The unit circle near the point of an angle a. A short arc of length ε is nearly a straight stroke at right angles to the radius. It rises by ε times the cosine of a and moves towards the vertical axis by ε times the sine of a." %}

The picture shows why. A short arc is nearly a straight stroke, and it stands at right angles to the radius. The radius leans at the angle a to the horizontal axis, so the stroke leans at the angle a to the vertical. A stroke of length ε therefore rises by $$\varepsilon\cos a$$ and moves sideways by $$\varepsilon\sin a$$.

Three earlier lessons left something open that this rule closes.

**How fast a wave changes, at every moment.** Lesson 6.4 wrote a wave as $$y = c + A\,\sin(\omega(t - t_0))$$ and found its fastest rate, $$A\omega$$, at the crossings of the midline. Now take any moment. In a short time τ the angle grows by ωτ, so the wave changes by

$$A \cdot \omega\tau \cdot \cos(\omega(t - t_0))$$

Divide by τ. The rate of change of the wave is $$A\omega\,\cos(\omega(t - t_0))$$. It is a wave itself, a cosine. It is largest at the crossings, where the cosine is 1, and zero at the tops and bottoms. For the length of the day in Berlin the largest rate was $$4.59 \cdot \tfrac{2\pi}{365} = 0.0790$$ hours a day, which is 4.74 minutes a day, on 21 March. Thirty days later the angle of the year has grown by $$30 \cdot \tfrac{360°}{365} = 29.6°$$, and the day gains $$4.74 \cdot \cos 29.6° = 4.12$$ minutes a day. On 21 June it gains nothing. The calculus stages make a rule of this sentence: the rate of change of the sine is the cosine.

**The price of one degree.** Lesson 6.2 found the height of a tree from 25 m away and an angle of 37°, and then asked what one degree more would cost. It tried 38° and got 0.69 m. With the sum formula for the tangent and the same two replacements,

$$\tan(a + \varepsilon) \approx \tan a + \frac{\varepsilon}{\cos^2 a}$$

The derivation is problem 13. For the tree, one degree costs $$\tfrac{25 \cdot 0.017453}{\cos^2 37°} = \tfrac{0.4363}{0.6378} = 0.684$$ m. As a share of the height above the eye, the cost of a small ε is

$$\frac{\varepsilon}{\cos^2 a \cdot \tan a} = \frac{\varepsilon}{\sin a\,\cos a} = \frac{2\varepsilon}{\sin 2a}$$

Lesson 6.2 gave a table of this cost for one degree, found by trying. Here it is next to the formula.

| angle | 5° | 20° | 45° | 70° | 85° |
| --- | --- | --- | --- | --- | --- |
| lesson 6.2, by trying | 20.1% | 5.5% | 3.6% | 5.7% | 25.1% |
| 2ε ⁄ sin 2a | 20.1% | 5.4% | 3.5% | 5.4% | 20.1% |

The formula explains the shape of the table. The cost is lowest at 45°, where $$\sin 2a$$ is largest, and it is the same on both sides of 45°. The formula is also a little low in the middle and much too low at 85°. That gap is the second order, which the rule drops. Near 90° the tangent bends upwards so sharply that one degree is no longer a small change. One degree is a fifth of the way to the place where the tangent has no value.

{% include figure.html name="sma-price" caption="The cost of one degree as a share of the tangent. The curve is the rule of the first order. The dots are the true values from lesson 6.2. They lie on the curve at flat and middle angles and leave it near 90°." %}

**Close to 90°.** Lesson 6.5 gave the rule $$\tan(90° - \varepsilon) \approx \tfrac{57.3}{\varepsilon}$$ for ε in degrees and left open how small ε must be. The tangent of $$90° - \varepsilon$$ is 1 divided by $$\tan\varepsilon$$, and the tangent rule is off by the share $$\tfrac{\varepsilon^2}{3}$$. At 5° from the wall that is 0.25%: the rule gives $$\tfrac{57.3}{5} = 11.46$$, and $$\tan 85°$$ is 11.43.

### Step 8: Where the rules stop

The rules fail in a few typical ways, and each one can be seen coming.

1. **The angle is not in radians.** The sine of 5° is 0.0872. It is not 5.
2. **The angle is not small for the accuracy that is asked.** Step 6 decides. The square of the angle is what counts.
3. **The first order cancels.** Take $$\tan x - \sin x$$. With the plain rules it is x − x = 0. The truth is not zero. With one more term in each rule it is $$\left(x + \tfrac{x^3}{3}\right) - \left(x - \tfrac{x^3}{6}\right) = \tfrac{x^3}{2}$$. At x = 0.01 that is 0.0000005, and the calculator agrees. Whenever a subtraction removes the leading terms, the answer lives in the terms after them. Example 3 depends on this.
4. **Small errors add up.** An error of 0.1% does no harm once. But a clock makes 43,200 swings in a day, and a program may take a million steps. Errors that all have the same sign add: the total is the number of steps times the error of one step. Problems 6 and 10 show it.
5. **A large factor comes first.** The sine of 100x is close to 100x only when 100x is small. A small x is not enough.

And there is one welcome surprise.

**Sometimes the rule is better than the exact formula.** Work out $$1 - \cos x$$ for x = 0.00001 on a calculator with ten digits. The cosine is 0.99999999995, the display shows 1.000000000, and the difference comes out as 0. The rule gives $$\tfrac{x^2}{2} = 5 \cdot 10^{-11}$$, and that is right to ten digits. Lessons 6.7 and 6.8 met this loss of digits and went round it with an identity. Here the small-angle rule does the same job. A rule with a known error can beat an exact formula that is fed with rounded numbers.

## Where the formula comes from

**The sine is below the angle, for every angle.** Step 2 showed $$\sin x < x$$ for angles between 0 and a quarter turn, by comparing areas. For x beyond a quarter turn the sine is at most 1 and x is more than 1.57, so it still holds. For negative angles both sides change their sign. In short: the size of $$\sin x$$ is never larger than the size of x.

**The cosine, with a guarantee.** Put that into the identity of Step 4.

$$1 - \cos x = 2\,\sin^2\frac{x}{2} \le 2 \cdot \left(\frac{x}{2}\right)^2 = \frac{x^2}{2}$$

So $$\cos x \ge 1 - \tfrac{x^2}{2}$$ for every angle. There is no "nearly" in this line and no condition that x be small. The rule may be used as a safe lower bound anywhere.

**Why one sixth.** The sum formulas of lesson 6.8 give the sine of three times an angle.

$$\begin{aligned} \sin 3u &= \sin 2u\,\cos u + \cos 2u\,\sin u \\[4pt] &= 2\sin u\,\cos^2 u + (1 - 2\sin^2 u)\,\sin u \\[4pt] &= 3\sin u - 4\sin^3 u \end{aligned}$$

The last step used $$\cos^2 u = 1 - \sin^2 u$$. Now suppose, as the table of Step 3 suggests, that for small angles $$\sin x \approx x - c\,x^3$$ with some fixed number c. Put x = 3u, so that $$u = \tfrac{x}{3}$$, and use the supposed rule on both sides. Keep the terms up to x³.

$$\begin{aligned} x - c\,x^3 &\approx 3\left(\frac{x}{3} - c\,\frac{x^3}{27}\right) - 4\left(\frac{x}{3}\right)^3 \\[4pt] &= x - \frac{c}{9}\,x^3 - \frac{4}{27}\,x^3 \end{aligned}$$

The two sides agree only if $$c = \tfrac{c}{9} + \tfrac{4}{27}$$. That is $$\tfrac{8}{9}\,c = \tfrac{4}{27}$$, so $$c = \tfrac{1}{6}$$. The triple-angle formula leaves no other choice.

**Why one third for the tangent.** The tangent is the sine divided by the cosine. Put in both rules, and turn the division into a multiplication as in Step 4, with $$\tfrac{1}{\cos x} \approx 1 + \tfrac{x^2}{2}$$:

$$\begin{aligned} \tan x &\approx \left(x - \frac{x^3}{6}\right)\left(1 + \frac{x^2}{2}\right) \\[4pt] &= x + \frac{x^3}{2} - \frac{x^3}{6} - \frac{x^5}{12} \\[4pt] &\approx x + \frac{x^3}{3} \end{aligned}$$

The term with $$x^5$$ was dropped, because only terms up to x³ are kept here.

**A guarantee for the sine.** The same formula proves that $$x - \sin x$$ is never more than $$\tfrac{x^3}{6}$$, for x between 0 and π. Write $$s_k = 3^k \sin\tfrac{x}{3^k}$$. So $$s_0 = \sin x$$, $$s_1 = 3\sin\tfrac{x}{3}$$, and so on. The triple-angle formula for the angle $$\tfrac{x}{3^k}$$, multiplied by $$3^{k-1}$$, reads

$$s_{k-1} = s_k - 4 \cdot 3^{k-1}\,\sin^3\frac{x}{3^k}$$

The sine in the last term is at most its angle, so each step from $$s_{k-1}$$ to $$s_k$$ adds at most

$$4 \cdot 3^{k-1} \cdot \left(\frac{x}{3^k}\right)^3 = \frac{4x^3}{3} \cdot \left(\frac{1}{9}\right)^k$$

Add the steps from k = 1 to k = n. On the left the sum collapses to $$s_n - s_0$$. On the right stands part of a geometric series with the ratio $$\tfrac{1}{9}$$, and by lesson 5.4 the whole series is $$\tfrac{1/9}{1 - 1/9} = \tfrac{1}{8}$$. So

$$s_n - \sin x \le \frac{4x^3}{3} \cdot \frac{1}{8} = \frac{x^3}{6}$$

for every n. What is $$s_n$$ for a large n? It is $$3^n \sin\tfrac{x}{3^n}$$, which is x times the quotient of a sine and its angle, for the very small angle $$\tfrac{x}{3^n}$$. By Step 2 that quotient goes to 1. So $$s_n$$ goes to x, and

$$x - \frac{x^3}{6} \le \sin x \le x \qquad \text{for } 0 \le x \le \pi$$

**The cosine from above.** Take an angle x up to a half turn. Use the lower bound for the sine in the identity of Step 4, with the angle $$\tfrac{x}{2}$$: $$\sin\tfrac{x}{2} \ge \tfrac{x}{2}\left(1 - \tfrac{x^2}{24}\right)$$. Squaring, and using $$(1 - u)^2 \ge 1 - 2u$$,

$$1 - \cos x = 2\,\sin^2\frac{x}{2} \ge \frac{x^2}{2}\left(1 - \frac{x^2}{12}\right) = \frac{x^2}{2} - \frac{x^4}{24}$$

Together with the guarantee above, the cosine is caught as well:

$$1 - \frac{x^2}{2} \le \cos x \le 1 - \frac{x^2}{2} + \frac{x^4}{24}$$

<div class="callout callout-tip" markdown="1">
**What these proofs are for.** A rule that says "nearly" asks for trust. A rule with a guarantee does not. After this section you may write down x for a sine and know that you are wrong by at most $$\tfrac{x^3}{6}$$, without looking at a table. That is the difference between a habit and a tool.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How far is the horizon?

You stand on a beach, and your eyes are 1.7 m above the water. How far away is the line where the sea meets the sky? How far is it for a lookout on the bridge of a ship, 25 m above the water? And when a ship is 20 km away from the beach, how much of it is hidden behind the curve of the sea? Take the Earth as a ball with the radius 6371 km.

{% include figure.html name="sma-horizon" caption="The eye, the horizon and the centre of the Earth. The line of sight touches the sea at the horizon and makes a right angle with the radius there. The distance d is measured along the sea. The height of the eye is drawn far too large." %}

**Asked.** The distance along the water from below the eye to the horizon, for two heights. Then the height that is hidden at a known distance.

**Plan.** The line of sight to the horizon just touches the ball, and a line that touches a circle makes a right angle with the radius. So the centre C, the horizon H and the eye E form a right triangle with the right angle at H. Its hypotenuse is R + h and the side next to the angle x at the centre is R. The height is tiny against the radius, so the cosine of x is very close to 1. That calls for the rule of Step 4, read backwards.

**Work.** The triangle gives

$$\cos x = \frac{R}{R + h} = \frac{1}{1 + \tfrac{h}{R}} \approx 1 - \frac{h}{R}$$

The last step is the geometric series of lesson 5.4 again, for the very small number $$\tfrac{h}{R}$$. The cosine is short of 1 by $$\tfrac{h}{R}$$, so

$$x \approx \sqrt{\frac{2h}{R}}$$

The distance along the water is the arc, R times x:

$$d \approx R \cdot \sqrt{\frac{2h}{R}} = \sqrt{2Rh}$$

For the beach and for the bridge, with everything in metres:

$$\begin{aligned} h = 1.7: \quad &d = \sqrt{2 \cdot 6\,371\,000 \cdot 1.7} \\[4pt] &= \sqrt{21\,661\,400} = 4654 \text{ m} \\[4pt] h = 25: \quad &d = \sqrt{2 \cdot 6\,371\,000 \cdot 25} \\[4pt] &= \sqrt{318\,550\,000} = 17\,848 \text{ m} \end{aligned}$$

From the beach the horizon is 4.65 km away. From the bridge it is 17.8 km away.

Now the ship at 20 km. It is $$20 - 4.65 = 15.35$$ km beyond the horizon of the person on the beach. Beyond the horizon the sea drops away below the line of sight. Read the formula from the far side: a point at the height H sees its own horizon at the distance $$\sqrt{2RH}$$. So the line of sight passes a place at the distance d′ beyond the horizon at the height

$$H = \frac{d'^2}{2R} = \frac{15\,350^2}{2 \cdot 6\,371\,000} = \frac{235\,622\,500}{12\,742\,000} = 18.5 \text{ m}$$

The lowest 18.5 m of the ship are hidden. Of a cargo ship, that is the whole hull. Sailors say that the ship is hull down.

**Close.** Check the rule against Pythagoras' theorem, which needs no approximation. The straight distance from the eye to the horizon is $$\sqrt{(R + h)^2 - R^2} = \sqrt{2Rh + h^2}$$. For h = 1.7 the extra $$h^2$$ adds 2.89 to a number of 21 million. The rule is as good as exact.

It stays good far higher up. From an airliner at 11 km the rule gives 374.4 km, and the exact arc is 374.1 km. The height is no longer tiny there. What is small is the angle at the centre of the Earth, 0.059 rad, and that is all the rule asks for.

The square root is the lesson of the result. To see twice as far, you must climb four times as high. The bridge is 15 times as high as the eye on the beach, and its horizon is not even 4 times as far. That is why lookouts climb masts and why lighthouses are tall. Real air bends light a little towards the ground, so a real horizon lies a few per cent farther away.

### Example 2: A pool that looks too shallow

A swimming pool is 2.00 m deep, and a coin lies on its bottom. Seen from straight above, the coin seems to lie only 1.50 m down. Where do the three quarters come from? And do they still hold when you look at a slant?

Lesson 6.6 gave the law for a ray of light that leaves water: with both angles measured from the upright line,

$$\sin\theta_a = 1.33\,\sin\theta_w$$

Here $$\theta_w$$ is the angle of the ray in the water, and $$\theta_a$$ is its angle in the air.

{% include figure.html name="sma-pool" caption="A ray from the coin bends away from the upright line as it leaves the water. The eye follows the ray straight back, along the dashed line, and that line meets the upright line through the coin well above the coin." %}

**Asked.** The depth at which the coin seems to lie, first for a view from straight above, then for rays that leave the water at 10° and at 40°. Then the range in which the rule of three quarters can be trusted.

**Plan.** Follow one ray. In the water it climbs the depth D and moves sideways by $$D\tan\theta_w$$. In the air it goes on at the angle $$\theta_a$$. The eye does not know about the bend. It follows the ray straight back into the water, and that line reaches the upright line through the coin at some depth d. The sideways distance is the same for both lines, so

$$D\,\tan\theta_w = d\,\tan\theta_a \qquad\text{and}\qquad d = D \cdot \frac{\tan\theta_w}{\tan\theta_a}$$

A view from straight above uses rays with small angles. Then tangents, sines and angles are all nearly the same.

**Work.** For small angles the quotient of the tangents is nearly the quotient of the sines, and the law gives that quotient:

$$\frac{\tan\theta_w}{\tan\theta_a} \approx \frac{\sin\theta_w}{\sin\theta_a} = \frac{1}{1.33} = 0.752$$

So $$d = 2.00 \cdot 0.752 = 1.50$$ m. Those are the three quarters.

Your move: a ray leaves the water at 10° from the upright line. Find its angle in the water from the law, and then the depth d without any small-angle rule. Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

The law gives $$\sin\theta_w = \tfrac{\sin 10°}{1.33} = \tfrac{0.173648}{1.33} = 0.13056$$, so $$\theta_w = 7.502°$$. Then

$$d = 2.00 \cdot \frac{\tan 7.502°}{\tan 10°} = 2.00 \cdot \frac{0.13169}{0.176327} = 1.494 \text{ m}$$

The rule gave 1.504 m before rounding. At 10° it is too large by 0.7%.

For 40° the same steps give $$\sin\theta_w = \tfrac{0.642788}{1.33} = 0.48330$$ and $$\theta_w = 28.90°$$. Then

$$d = 2.00 \cdot \frac{\tan 28.90°}{\tan 40°} = 2.00 \cdot \frac{0.5520}{0.8391} = 1.316 \text{ m}$$

At 40° the rule is too large by 14%. The flatter the view, the shallower the pool seems.

</details>

How far can the rule be trusted? An identity answers that without any table. Write each tangent as a sine divided by a cosine.

$$\frac{\tan\theta_w}{\tan\theta_a} = \frac{\sin\theta_w}{\sin\theta_a} \cdot \frac{\cos\theta_a}{\cos\theta_w} = \frac{1}{1.33} \cdot \frac{\cos\theta_a}{\cos\theta_w}$$

So the rule is wrong by exactly the factor $$\tfrac{\cos\theta_a}{\cos\theta_w}$$, and for small angles the rule for the cosine gives its size. The angle in the water is close to $$\tfrac{\theta_a}{1.33}$$, so its square is close to $$0.5653\,\theta_a^2$$. Then

$$\frac{\cos\theta_a}{\cos\theta_w} \approx 1 - \frac{\theta_a^2}{2} + \frac{0.5653\,\theta_a^2}{2} = 1 - 0.217\,\theta_a^2$$

For an error of 1%, $$0.217\,\theta_a^2 = 0.01$$ gives $$\theta_a = 0.215$$ rad, which is 12°. At 10°, which is 0.1745 rad, the formula predicts $$0.217 \cdot 0.1745^2 = 0.0066$$, the 0.7% that was found.

**Close.** Within about 12° of straight down, the pool looks three quarters as deep as it is, to 1%. At a slant it looks shallower than that: 1.32 m at 40°. Someone who wades in and looks at the bottom a few metres ahead sees it far too high. A heron that strikes at a fish from the side has to aim below the place where the fish seems to be.

Notice the two different jobs of this lesson's rules in one example. The plain rule gave the three quarters. The rule for the cosine then said where the three quarters stop. The slanted view was followed here along one ray only. That gives the right size of the effect, though not every detail of what two eyes see.

### Example 3: Off the usual path. A rail that grows by 12 mm

Steel grows by 12 millionths of its length for each degree that it warms. A welded rail of 1 km therefore grows by 12 mm when the day gets one degree warmer. Suppose the two ends of such a rail were held fast, 1000 m apart, and the rail were free to bow out sideways in a flat circular arc. How far sideways would its middle go?

This is a thought experiment. Real track is held down by its sleepers and stays where it is, and the rail takes up the warming as a force along its length. The sum shows how much room a little extra length would ask for.

The unusual part is that the plain rules give nothing at all here.

{% include figure.html name="sma-rail" caption="A chord of 1000 m and an arc that is 12 mm longer. The arc belongs to a very large circle. The picture shows the height of the arc above the chord far too large." %}

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The height of a circular arc above its chord, when the chord is 1000 m and the arc is 1000.012 m.

**Plan.** Let the circle have the radius r, and let the arc span the angle 2x at its centre, so that x belongs to half the rail. By Step 5 the chord is $$2r\sin x$$, and by lesson 6.1 the arc is $$2rx$$.

$$2r\,\sin x = 1000 \qquad 2r\,x = 1000.012$$

Dividing the second by the first removes r and leaves one equation for x:

$$\frac{x}{\sin x} = 1.000012$$

The angle will be small. But the plain rule $$\sin x \approx x$$ turns this equation into 1 = 1.000012, which is false. The rule has thrown away the very thing that the equation is about. The difference between an arc and its chord is of the third order, so the rule with the third order is needed.

**Work.** With $$\sin x \approx x - \tfrac{x^3}{6} = x\left(1 - \tfrac{x^2}{6}\right)$$ and the geometric series once more,

$$\frac{x}{\sin x} \approx \frac{1}{1 - \tfrac{x^2}{6}} \approx 1 + \frac{x^2}{6}$$

So $$\tfrac{x^2}{6} = 0.000012$$, which gives $$x^2 = 0.000072$$ and x = 0.008485 rad. That is less than half a degree.

The height of the arc above its chord is $$r\,(1 - \cos x)$$, and by the rule for the cosine that is close to $$\tfrac{r\,x^2}{2}$$. The radius is the arc divided by 2x. Together:

$$\begin{aligned} \text{height} &\approx \frac{1000.012}{2x} \cdot \frac{x^2}{2} = \frac{1000.012 \cdot x}{4} \\[4pt] &= \frac{1000.012 \cdot 0.008485}{4} = 2.121 \text{ m} \end{aligned}$$

A rail that is 12 mm too long would bow out by more than 2 m. The circle of the arc is enormous: its radius is $$\tfrac{1000}{2 \cdot 0.008485}$$, about 59 km.

**Check.** Put the angle back into the exact equation. A calculator gives $$\sin 0.008485 = 0.0084848982$$, and

$$\frac{0.008485}{0.0084848982} = 1.0000120$$

A second check uses a different shape. Let the rail fold in the middle into two straight halves, each 500.006 m long, over a base of 500 m each. Pythagoras' theorem gives the height $$\sqrt{500.006^2 - 500^2} = \sqrt{6.000036} = 2.449$$ m. That is the same size. The arc is a little lower, because it spreads its bend along the whole length.

**The wrong turn.** There are two. The first is to think in the first order: the rail is 12 mm too long, so it will move by something like 12 mm. But a bowed line is longer than a straight one only in the second order of its bow, as the shelf of Step 4 showed. Read backwards, a tiny extra length buys a large bow. With letters, the height is $$\sqrt{\tfrac{3}{8}\,\delta L}$$ for an extra length δ on a length L. A quarter of the extra length, 3 mm, still gives half the bow, 1.06 m.

The second wrong turn is to put $$\sin x \approx x$$ into the equation, to arrive at 1 = 1.000012, and to decide that the question has no answer.

*How to notice:* when a rule turns an equation into something that cannot be true, or into 0 = 0, the rule has dropped the term that carried the answer. Go one term further.

**Answer:** about 2.12 m.

</details>

## What people get wrong

- **Using degrees in the rules.** The sine of 5° is 0.0872, and it is not 5. *How to notice:* a sine above 1 is impossible. Change to radians first, or remember that one degree is 0.01745.
- **Calling an angle small without saying for what.** Half a degree ruined the level and did nothing to the tape. *How to notice:* work out $$\tfrac{x^2}{6}$$ or $$\tfrac{x^2}{2}$$, and compare it with the accuracy that the job needs.
- **Mixing up a difference and a share.** At x = 0.3 the sine rule is off by $$\tfrac{x^3}{6} = 0.0045$$. As a share of the sine that is 1.5%, not 0.45%. *How to notice:* say "off by" or "off by the share" before you write the number.
- **Forgetting on which side the rule lies.** The angle is larger than its sine and smaller than its tangent. *How to notice:* $$\sin x < x < \tan x$$. An answer that needs a safe bound must use the right side.
- **Replacing the cosine by 1 where the 1 cancels.** In $$1 - \cos x$$ that leaves nothing, and the truth is $$\tfrac{x^2}{2}$$. *How to notice:* look for a subtraction of nearly equal numbers. Keep one more term in each.
- **Expecting a small cause to have an equally small effect.** A board 1 mm too long stands 45 mm high. *How to notice:* a length that comes in through a cosine goes out through a square root.
- **Using the first order close to a trouble spot.** At 85°, one degree is not a small change for the tangent. *How to notice:* compare the change with the distance to the angle where the function has no value or turns round.
- **Counting one step where there are many.** A share of 0.0003 looks harmless, and over the 86,400 seconds of a day it is 26 seconds. *How to notice:* multiply the error of one step by the number of steps.
- **Finding a small angle from its cosine.** Four digits go in, and three, two or none come out. The smaller the angle, the fewer. *How to notice:* the cosine is within 0.01 of 1. Use the sine, the tangent or the half-angle form.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Give each value without the sine, cosine and tangent keys. One degree is 0.017453 rad.

- (a) $$\sin 3°$$
- (b) $$\tan 0.2°$$
- (c) $$\cos 2°$$
- (d) $$\sin 0.04$$ for an angle in radians, first with the plain rule and then with the next term
- (e) $$1 - \cos 0.5°$$
- (f) the angle whose sine is 0.02, in degrees
- (g) the angle, in minutes of arc, under which a gap of 3 mm is seen from 10 m

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$3 \cdot 0.017453 = 0.05236$$.

(b) $$0.2 \cdot 0.017453 = 0.0034906$$.

(c) The angle is $$2 \cdot 0.017453 = 0.034906$$ rad. Half its square is $$\tfrac{0.034906^2}{2} = 0.000609$$, so the cosine is $$1 - 0.000609 = 0.999391$$.

(d) The plain rule gives 0.04. The next term is $$\tfrac{0.04^3}{6} = 0.0000107$$, so the better value is $$0.04 - 0.0000107 = 0.0399893$$.

(e) The angle is 0.0087265 rad, and $$\tfrac{0.0087265^2}{2} = 0.0000381$$.

(f) For a small angle the rule works backwards as well: the angle is nearly its sine. So the angle is 0.02 rad, and $$\tfrac{0.02}{0.017453} = 1.146$$ degrees.

(g) The angle is the width divided by the distance: $$\tfrac{0.003}{10} = 0.0003$$ rad. One minute of arc is 0.000291 rad, so this is $$\tfrac{0.0003}{0.000291} = 1.03$$ minutes of arc. An eye with normal sight can just separate two marks that far apart.

**Check.** The calculator gives $$\sin 3° = 0.052336$$, $$\tan 0.2° = 0.0034907$$, $$\cos 2° = 0.999391$$, $$\sin 0.04 = 0.0399893$$ and $$1 - \cos 0.5° = 0.0000381$$. The angle whose sine is 0.02 is 1.146°. The largest gap is in (a), 0.05%, and $$\tfrac{x^2}{6}$$ for 3° is $$\tfrac{0.05236^2}{6} = 0.00046$$.

**Answer:** (a) 0.05236. (b) 0.0034906. (c) 0.999391. (d) 0.04, then 0.0399893. (e) 0.0000381. (f) 1.146°. (g) 1.03 minutes of arc.

</details>

**2.** For each rule, predict the error with the list of Step 6. Then find the true error with a calculator.

- (a) $$\sin x \approx x$$ at 8°, as a share
- (b) $$\tan x \approx x$$ at 8°, as a share
- (c) $$\sin x \approx x$$ at 30°, as a share
- (d) $$\cos x \approx 1 - \tfrac{x^2}{2}$$ at 30°, as a difference. The term that this rule drops is $$\tfrac{x^4}{24}$$.
- (e) At 8°, which is closer to the angle, the sine or the tangent? By what factor?

<details class="check" markdown="1">
<summary>Solution</summary>

In radians, 8° is 0.1396263 and 30° is 0.523599.

(a) Predicted: $$\tfrac{0.1396263^2}{6} = \tfrac{0.0194955}{6} = 0.00325$$, which is 0.325%. True: $$\sin 8° = 0.1391731$$, and $$\tfrac{0.1396263}{0.1391731} = 1.00326$$. The rule gives 0.326% too much.

(b) Predicted: $$\tfrac{0.0194955}{3} = 0.00650$$, which is 0.650%. True: $$\tan 8° = 0.1405408$$, and $$\tfrac{0.1396263}{0.1405408} = 0.99349$$. The rule gives 0.651% too little.

(c) Predicted: $$\tfrac{0.523599^2}{6} = \tfrac{0.274156}{6} = 0.0457$$, which is 4.57%. True: $$\sin 30° = 0.5$$, and $$\tfrac{0.523599}{0.5} = 1.0472$$. The rule gives 4.72% too much. At this size of angle the prediction is itself a little low, because it is only the first term of the error.

(d) The rule gives $$1 - \tfrac{0.274156}{2} = 0.862922$$. The calculator gives $$\cos 30° = 0.866025$$. The difference is 0.00310. Predicted: $$\tfrac{0.274156^2}{24} = \tfrac{0.075162}{24} = 0.00313$$.

(e) The sine is below the angle by $$0.1396263 - 0.1391731 = 0.0004532$$. The tangent is above it by $$0.1405408 - 0.1396263 = 0.0009145$$. The sine is twice as close.

**Check.** The predictions of (a) and (b) must differ by the factor 2, because one is $$\tfrac{x^2}{6}$$ and the other $$\tfrac{x^2}{3}$$. They do: 0.325% and 0.650%. And (e) agrees: $$\tfrac{0.0009145}{0.0004532} = 2.02$$.

**Answer:** (a) Predicted 0.325%, true 0.326%. (b) Predicted 0.650%, true 0.651%. (c) Predicted 4.57%, true 4.72%. (d) Predicted 0.00313, true 0.00310. (e) The sine, and it is twice as close.

</details>

**3.** Find the largest angle, in degrees, for which

- (a) the sine may be replaced by the angle with an error of at most 1 part in 1000,
- (b) the tangent may be replaced by the angle within 0.5%,
- (c) the cosine may be replaced by 1 within 1 part in 10,000,
- (d) a chord may be taken for its arc within 0.1%.
- (e) How many sides must a regular polygon in a circle have, so that its perimeter is within 0.01% of the circle?

<details class="check" markdown="1">
<summary>Solution</summary>

Each line of the list in Step 6 is set equal to the allowed share and solved for x.

(a) $$\tfrac{x^2}{6} = 0.001$$ gives $$x = \sqrt{0.006} = 0.0775$$ rad, and $$\tfrac{0.0775}{0.017453} = 4.4$$ degrees.

(b) $$\tfrac{x^2}{3} = 0.005$$ gives $$x = \sqrt{0.015} = 0.1225$$ rad, which is 7.0°.

(c) $$\tfrac{x^2}{2} = 0.0001$$ gives $$x = \sqrt{0.0002} = 0.01414$$ rad, which is 0.81°.

(d) $$\tfrac{x^2}{24} = 0.001$$ gives $$x = \sqrt{0.024} = 0.1549$$ rad, which is 8.9°.

(e) Each side of the polygon is the chord of the angle $$x = \tfrac{2\pi}{n}$$. By (d) with the new share, $$\tfrac{x^2}{24} = 0.0001$$ gives $$x = \sqrt{0.0024} = 0.04899$$. Then $$n = \tfrac{2\pi}{0.04899} = 128.3$$. The polygon needs 129 sides.

**Check.** Test (a) with a calculator: $$\sin 0.0775 = 0.0774224$$, and $$\tfrac{0.0775}{0.0774224} = 1.001002$$. The rule is off by one part in a thousand, as asked.

**Answer:** (a) 4.4°. (b) 7.0°. (c) 0.81°. (d) 8.9°. (e) 129 sides.

</details>

**4.** Use the rules of Step 7. Keep the sine, cosine and tangent keys for the check. One degree is 0.0174533 rad.

- (a) $$\sin 61°$$, from $$\sin 60° = 0.866025$$ and $$\cos 60° = 0.5$$
- (b) $$\cos 44°$$, from $$\sin 45° = \cos 45° = 0.707107$$
- (c) $$\tan 46°$$, from $$\tan 45° = 1$$
- (d) A surveyor stands 80 m from a tower and measures the angle 32.0° up to its top. The height of the top above the instrument is then $$80 \cdot \tan 32° = 49.99$$ m. The instrument is good to 0.2°. By how much can the height be wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sin 61° \approx 0.866025 + 0.0174533 \cdot 0.5 = 0.866025 + 0.008727 = 0.874752$$.

(b) Here the angle goes down by one degree, so ε is −0.0174533. The rule $$\cos(a + \varepsilon) \approx \cos a - \varepsilon\sin a$$ gives $$\cos 44° \approx 0.707107 + 0.0174533 \cdot 0.707107 = 0.707107 + 0.012341 = 0.719448$$.

(c) The square of $$\cos 45°$$ is one half. So $$\tan 46° \approx 1 + \tfrac{0.0174533}{0.5} = 1 + 0.034907 = 1.034907$$.

(d) The possible error of the angle is $$0.2 \cdot 0.0174533 = 0.0034907$$ rad. With $$\cos 32° = 0.848048$$, whose square is 0.71919,

$$\frac{80 \cdot 0.0034907}{0.71919} = \frac{0.279256}{0.71919} = 0.388$$

The height can be wrong by 0.39 m either way.

**Check.** The calculator gives $$\sin 61° = 0.874620$$, $$\cos 44° = 0.719340$$ and $$\tan 46° = 1.035530$$. The three results are off by 0.00013, 0.00011 and 0.00062. All three are of the size of $$\varepsilon^2 = 0.0003$$, as Step 7 said. For (d), try the larger angle: $$80 \cdot \tan 32.2° = 50.38$$ m, and that is 0.39 m more than 49.99 m.

**Answer:** (a) 0.874752. (b) 0.719448. (c) 1.034907. (d) By about 0.39 m.

</details>

**5.** Orders.

- (a) At x = 0.06, find $$\sin x$$, $$1 - \cos x$$, $$x - \sin x$$ and $$\tan x - \sin x$$ from the table of Step 5, without a calculator.
- (b) Without further work, give all four at x = 0.03.
- (c) A formula in a report reads $$r\,(1 - \cos\theta) + 3r\,\sin\theta$$. For θ = 0.02, which term may be dropped when 1% is good enough? What is left?
- (d) Another formula reads $$r\,(\tan\theta - \theta) + r\,\theta^3$$. Which term may be dropped for a small θ?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The four go like x, $$\tfrac{x^2}{2}$$, $$\tfrac{x^3}{6}$$ and $$\tfrac{x^3}{2}$$. With x = 0.06, $$x^2 = 0.0036$$ and $$x^3 = 0.000216$$. So the values are 0.06, 0.0018, 0.000036 and 0.000108.

(b) The angle is halved. The first value is halved, the second falls to a quarter, and the last two fall to an eighth: 0.03, 0.00045, 0.0000045 and 0.0000135.

(c) The first term is of the second order: $$r \cdot \tfrac{0.02^2}{2} = 0.0002\,r$$. The second term is of the first order: $$3r \cdot 0.02 = 0.06\,r$$. The first is a 300th of the second, well below 1%. It may be dropped, and $$3r\theta = 0.06\,r$$ is left.

(d) Neither. By Step 3 the first term is close to $$\tfrac{r\theta^3}{3}$$, so both terms are of the third order. Together they are $$\tfrac{4}{3}\,r\theta^3$$. A term may be dropped only against a term of a lower order.

**Check.** The calculator gives, at 0.06: 0.059964, 0.0017995, 0.0000360 and 0.0001081.

**Answer:** (a) 0.06, 0.0018, 0.000036, 0.000108. (b) 0.03, 0.00045, 0.0000045, 0.0000135. (c) The first term. $$0.06\,r$$ is left. (d) Neither. Together they make $$\tfrac{4}{3}\,r\theta^3$$.

</details>

### In the wild

**6.** A pendulum clock. A weight swings on a rod of length L. When the rod stands at the angle θ to the upright, the part of the weight's own weight that pulls it back along its path is proportional to $$\sin\theta$$. Physics books replace $$\sin\theta$$ by θ. With that, the time of one full swing to and fro comes out as

$$T = 2\pi\sqrt{\frac{L}{g}}$$

with g = 9.81 m/s². The width of the swing does not appear in it.

{% include figure.html name="sma-pendulum" caption="A pendulum at the angle θ from the upright. Only a part of the weight pulls it back along its path, and that part goes with the sine of the angle." %}

- (a) By what share is the pull overstated when $$\sin\theta$$ is replaced by θ, at 5°, 10° and 20°?
- (b) Find T for L = 0.994 m.
- (c) A more careful treatment, which needs the calculus stages, shows that the true time is longer than the formula says by the share $$\tfrac{\theta_0^2}{16}$$. Here $$\theta_0$$ is the largest angle of the swing, in radians. How many seconds a day does a clock lose against the formula when it swings 2° to each side? And when it swings 4°?
- (d) A clock is set right while it swings 2° to each side. After an overhaul it swings 4°. How much does it lose in a day now?
- (e) At which swing does the correction reach 1%?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The share is $$\tfrac{x^2}{6}$$. In radians the three angles are 0.087266, 0.174533 and 0.349066.

| angle | 5° | 10° | 20° |
| --- | --- | --- | --- |
| x² ⁄ 6 | 0.00127 | 0.00508 | 0.0203 |
| pull overstated by | 0.13% | 0.51% | 2.0% |

(b) $$T = 2\pi\sqrt{\tfrac{0.994}{9.81}} = 2\pi\sqrt{0.101325} = 2\pi \cdot 0.318316 = 2.000$$ s. Each swing one way takes a second. Clockmakers call this a seconds pendulum.

(c) For 2° the angle is 0.034907 rad, and $$\tfrac{0.034907^2}{16} = 0.0000762$$. A day has 86,400 seconds, so the clock loses $$86\,400 \cdot 0.0000762 = 6.6$$ s a day. For 4° the angle is 0.069813 rad, and $$\tfrac{0.069813^2}{16} = 0.0003046$$. The clock loses $$86\,400 \cdot 0.0003046 = 26.3$$ s a day.

(d) The clock was set right at 2°, so the 6.6 s were taken care of. At 4° it loses $$26.3 - 6.6 = 19.7$$ s a day. That is ten minutes in a month.

(e) $$\tfrac{\theta_0^2}{16} = 0.01$$ gives $$\theta_0 = \sqrt{0.16} = 0.4$$ rad, which is 22.9°.

**Check.** The correction is of the second order, so twice the swing must give four times the loss: $$4 \cdot 6.6 = 26.4$$, and 26.3 was found.

That is the clockmaker of Step 6. For a clock that should be right to a second a day, 2° is not a small angle. What matters most in practice is that the swing stays the same from day to day. A fixed loss can be set right once. A changing swing cannot.

**Answer:** (a) 0.13%, 0.51% and 2.0%. (b) 2.000 s. (c) 6.6 s and 26.3 s a day. (d) 19.7 s a day. (e) 22.9°.

</details>

**7.** The rule of one in sixty, again. Lesson 6.1 met this rule of thumb of pilots: an aircraft that flies 60 nautical miles on a heading that is wrong by 1° ends up 1 nautical mile to the side of its track. Other angles and other distances go in proportion. Lesson 6.1 tested the rule at one degree. Pilots use it for much larger angles as well.

{% include figure.html name="sma-sixty" caption="The track that was planned, the path that was flown, and the distance between them after 60 nautical miles. The angle is drawn too large." %}

- (a) Recall where the 60 comes from. Which number would be exact in its place for small angles?
- (b) After 60 nautical miles on a heading that is wrong by θ, the aircraft is $$60\,\sin\theta$$ nautical miles from its track. Compare the rule with this for 5°, 10°, 20°, 30° and 40°.
- (c) At 30° the rule is exactly right. How can a rule for small angles be exact at 30°?
- (d) After 40 nautical miles a pilot finds the aircraft 3 nautical miles to the right of its track. The destination lies 60 nautical miles further on. By how many degrees must the heading change to get there? Use the rule, and then check with the arctangent.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) One degree is $$\tfrac{1}{57.3}$$ rad. For a small angle the distance to the side is the distance flown times the angle, so one degree on 57.3 nautical miles gives 1 nautical mile to the side. The rule rounds 57.3 up to 60, which is easy to divide by. For small angles the rule therefore gives a little too little: one degree on 60 nautical miles is really $$\tfrac{60}{57.3} = 1.047$$ nautical miles.

(b)

| angle | 5° | 10° | 20° | 30° | 40° |
| --- | --- | --- | --- | --- | --- |
| by the rule | 5 | 10 | 20 | 30 | 40 |
| 60 sin θ | 5.23 | 10.42 | 20.52 | 30.00 | 38.57 |
| the rule is off by | −4.4% | −4.0% | −2.5% | 0 | +3.7% |

(c) Two errors pull against each other. Taking 60 for 57.3 makes the rule too small by the share $$1 - \tfrac{57.3}{60} = 0.045$$. Taking the angle for its sine makes it too large by the share $$\tfrac{x^2}{6}$$, which grows with the angle. The two cancel when $$\tfrac{x^2}{6} = 0.045$$, so $$x = \sqrt{0.27} = 0.52$$ rad, which is 30°. At 30° the cancelling is even exact, because $$\sin 30° = \tfrac{1}{2}$$ and half of 60 is 30. So a rule can be better than the reasoning behind it. From 0° to 40° this one is never off by more than 5%.

(d) So far: 3 nautical miles to the side after 40. In proportion that is $$\tfrac{3}{40} \cdot 60 = 4.5$$ degrees of wrong heading. Turning back by 4.5° would only keep the aircraft 3 nautical miles to the side. To close 3 nautical miles in the next 60, it must turn by a further 3°. The heading must change by 7.5° to the left.

The arctangent gives $$\arctan\tfrac{3}{40} = 4.29°$$ and $$\arctan\tfrac{3}{60} = 2.86°$$, together 7.15°. The rule asks for 0.35° more. No compass is steered that finely.

**Check.** For the small angles, the row of true values should be the rule times 1.047. At 5°: $$5 \cdot 1.047 = 5.235$$, and the table has 5.23. The small rest is the error of the sine rule itself. In (d) the rule is used the other way round, from a distance to an angle. There it gives too much by the same share: $$7.15 \cdot 1.047 = 7.49$$.

**Answer:** (a) From 57.3, the number of degrees in a radian, rounded up to 60. (b) Off by −4.4%, −4.0%, −2.5%, 0 and +3.7%. (c) The rounding and the sine rule err in opposite directions, and they cancel at 30°. (d) 7.5° by the rule, 7.15° exactly.

</details>

**8.** A hollow mirror. The mirror is a part of a sphere with the radius R and the centre C. A ray of light comes in parallel to the axis of the mirror, at the height h above it, and hits the mirror at P. The radius CP stands at right angles to the mirror at P. The ray leaves at the same angle θ to CP at which it arrived, on the other side of CP, and crosses the axis at F.

{% include figure.html name="sma-mirror" caption="A ray parallel to the axis is thrown back by a hollow mirror and crosses the axis at F. The radius to the point where the ray hits makes the same angle with the ray that comes in and with the ray that leaves." %}

- (a) Show that $$\sin\theta = \tfrac{h}{R}$$, that the triangle CFP has the angle θ at C and at P, and that $$CF = \tfrac{R}{2\cos\theta}$$.
- (b) Show that for small angles F lies halfway between C and the mirror, and that rays further from the axis cross nearer to the mirror by about $$\tfrac{R\theta^2}{4}$$, which is about $$\tfrac{h^2}{4R}$$.
- (c) Let R = 2.4 m. Find the shift for h = 2 cm, 10 cm and 30 cm with the rule. Find it exactly for 30 cm.
- (d) How wide may the mirror be, if all rays are to cross within 0.1 mm of each other?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The ray that comes in is parallel to the axis. So the angle between CP and the axis, at C, is equal to the angle between CP and the ray, at P. That angle is θ. The point P lies h above the axis and R from C, so $$\sin\theta = \tfrac{h}{R}$$. The ray leaves P at the angle θ on the other side of CP, so in the triangle CFP the angle at P is θ as well. A triangle with two equal angles has two equal sides: FC = FP. The line from F at right angles to CP therefore meets CP in its middle, $$\tfrac{R}{2}$$ from C. In that right triangle $$\cos\theta = \tfrac{R/2}{CF}$$, so $$CF = \tfrac{R}{2\cos\theta}$$.

(b) For a small angle $$\tfrac{1}{\cos\theta} \approx 1 + \tfrac{\theta^2}{2}$$, as in Step 4. So

$$CF \approx \frac{R}{2} + \frac{R\,\theta^2}{4}$$

Rays close to the axis cross it at $$\tfrac{R}{2}$$ from C, halfway to the mirror. That point is the focus. Other rays cross further from C, so nearer to the mirror, by $$\tfrac{R\theta^2}{4}$$. With $$\theta \approx \tfrac{h}{R}$$ this is $$\tfrac{h^2}{4R}$$.

(c) With 4R = 9.6 m:

| h | 2 cm | 10 cm | 30 cm |
| --- | --- | --- | --- |
| h² ⁄ 4R | 0.042 mm | 1.04 mm | 9.4 mm |

Exactly, for 30 cm: $$\sin\theta = \tfrac{0.3}{2.4} = 0.125$$, so $$\cos\theta = \sqrt{1 - 0.015625} = 0.992157$$. Then $$CF = \tfrac{1.2}{0.992157} = 1.209486$$ m, and the shift is 9.49 mm.

(d) $$\tfrac{h^2}{4R} = 0.0001$$ m gives $$h^2 = 0.00096$$ and h = 0.031 m. The mirror may be about 6 cm across.

**Check.** The shift is of the second order in h. So five times the height must give 25 times the shift: $$25 \cdot 0.042 = 1.05$$ mm, and 1.04 mm stands in the table. At 30 cm the rule is about 1% low. That fits an angle of 0.125 rad, whose square is 0.016.

A mirror of this shape that is 60 cm across smears its focus over more than 9 mm. That is why a wide telescope mirror is not left as a part of a sphere. The classic cure is to grind it to a parabola, the curve of lesson 5.12, which brings every ray that is parallel to its axis to one point.

**Answer:** (a) See the solution. (b) $$CF \approx \tfrac{R}{2} + \tfrac{R\theta^2}{4}$$. (c) 0.042 mm, 1.04 mm and 9.4 mm by the rule, and 9.49 mm exactly for 30 cm. (d) About 6 cm across.

</details>

**9.** A radar gun at the roadside. The gun measures how fast a car comes towards it. That is the part of the car's velocity along the line from the car to the gun, and by lesson 6.12 it is $$v\,\cos\theta$$, where θ is the angle between that line and the road.

{% include figure.html name="sma-radar" caption="A radar gun beside a road. It measures only the part of the car's speed that points along the line between the car and the gun." %}

- (a) By what share is the reading too low at 5°, 10° and 20°? Use the rule, and compare with the exact value at 20°.
- (b) A car drives at 130 km/h, and the gun shows 120 km/h. Under what angle was it measured? Use the rule backwards, and then the arccosine.
- (c) The gun stands 4 m to the side of the lane. How far ahead must the car be, so that the reading is within 1%?
- (d) Why can this error never make a driver look faster?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The share is $$1 - \cos\theta \approx \tfrac{x^2}{2}$$.

| angle | 5° | 10° | 20° |
| --- | --- | --- | --- |
| x in radians | 0.087266 | 0.174533 | 0.349066 |
| x² ⁄ 2 | 0.0038 | 0.0152 | 0.0609 |

The reading is too low by 0.38%, 1.5% and 6.1%. Exactly, $$1 - \cos 20° = 1 - 0.939693 = 0.0603$$, which is 6.0%.

(b) $$\cos\theta = \tfrac{120}{130} = 0.92308$$. The cosine is short of 1 by 0.07692, so by the rule of Step 4

$$\theta \approx \sqrt{2 \cdot 0.07692} = \sqrt{0.15384} = 0.3922$$

rad, which is 22.5°. The arccosine of 0.92308 is 22.6°.

(c) $$\tfrac{x^2}{2} = 0.01$$ gives $$x = \sqrt{0.02} = 0.1414$$ rad, which is 8.1°. The gun is 4 m to the side, and for a small angle the tangent is the angle, so the distance ahead is $$\tfrac{4}{0.1414} = 28.3$$ m. The car must be at least about 28 m ahead.

(d) A cosine is never larger than 1. The reading can only be the true speed or less.

**Check.** For (c), go back the exact way. At 28.3 m ahead the angle is $$\arctan\tfrac{4}{28.3} = 8.05°$$, and $$\cos 8.05° = 0.99015$$. The reading is 0.99% low.

The trade calls this the cosine error, in the sense of Step 4: an error of the second order, with one sign only.

**Answer:** (a) 0.38%, 1.5% and 6.1%, and exactly 6.0% at 20°. (b) 22.5° by the rule, 22.6° exactly. (c) At least about 28 m. (d) Because a cosine is never larger than 1.

</details>

**10.** Turning a point in small steps. A program turns a point (x, y) around the origin by a small angle ε in every step. To save time it does not call the sine and the cosine. It puts the plain rules, $$\sin\varepsilon \approx \varepsilon$$ and $$\cos\varepsilon \approx 1$$, into the turning rule of lesson 6.8:

$$x_{\text{new}} = x - \varepsilon\,y \qquad y_{\text{new}} = y + \varepsilon\,x$$

{% include figure.html name="sma-spiral" caption="A point that is turned in steps with the plain rules. Every step is a short stroke at right angles to the radius, and every stroke carries the point a little further out. The step is drawn large." %}

- (a) Show that every step multiplies the distance of the point from the origin by $$\sqrt{1 + \varepsilon^2}$$.
- (b) A full turn takes about $$\tfrac{2\pi}{\varepsilon}$$ steps. By what factor has the distance grown after one turn for ε = 0.05? And for ε = 0.01?
- (c) Show with the rule $$(1 + u)^n \approx 1 + nu$$ of lesson 5.8 that the growth in one turn is about πε. How small must ε be for a growth of less than 0.1% a turn? How many steps a turn is that?
- (d) Now keep the square in the cosine: $$x_{\text{new}} = \left(1 - \tfrac{\varepsilon^2}{2}\right)x - \varepsilon\,y$$ and $$y_{\text{new}} = \varepsilon\,x + \left(1 - \tfrac{\varepsilon^2}{2}\right)y$$. Show that the factor of one step is now $$\sqrt{1 + \tfrac{\varepsilon^4}{4}}$$. How large may ε be for 0.1% a turn?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Square and add.

$$\begin{aligned} (x - \varepsilon y)^2 + (y + \varepsilon x)^2 &= x^2 - 2\varepsilon xy + \varepsilon^2 y^2 + y^2 + 2\varepsilon xy + \varepsilon^2 x^2 \\[4pt] &= (1 + \varepsilon^2)(x^2 + y^2) \end{aligned}$$

The square of the distance is multiplied by $$1 + \varepsilon^2$$, so the distance is multiplied by the root of that.

(b) After $$\tfrac{2\pi}{\varepsilon}$$ steps the distance has been multiplied by $$(1 + \varepsilon^2)^{\pi/\varepsilon}$$. The root has halved the exponent. For ε = 0.05 that is $$1.0025^{62.83} = 1.170$$. For ε = 0.01 it is $$1.0001^{314.16} = 1.0319$$. The point does not go round a circle. It spirals outwards, by 17% a turn or by 3.2% a turn.

(c) With $$u = \varepsilon^2$$ and $$n = \tfrac{\pi}{\varepsilon}$$, the product nu is πε. So the factor of one turn is about $$1 + \pi\varepsilon$$. For ε = 0.01 that is 1.0314, close to the 1.0319 of (b). For a growth of 0.001, $$\varepsilon = \tfrac{0.001}{\pi} = 0.00032$$, and a turn then has $$\tfrac{2\pi}{0.00032}$$ steps, about 20,000.

(d) Write c for $$1 - \tfrac{\varepsilon^2}{2}$$. Squaring and adding as in (a) gives $$(c^2 + \varepsilon^2)(x^2 + y^2)$$, because the mixed terms cancel again. And

$$c^2 + \varepsilon^2 = 1 - \varepsilon^2 + \frac{\varepsilon^4}{4} + \varepsilon^2 = 1 + \frac{\varepsilon^4}{4}$$

The factor of one turn is $$\left(1 + \tfrac{\varepsilon^4}{4}\right)^{\pi/\varepsilon} \approx 1 + \tfrac{\pi\varepsilon^3}{4}$$. For 0.1% a turn, $$\tfrac{\pi\varepsilon^3}{4} = 0.001$$ gives $$\varepsilon^3 = 0.001273$$ and ε = 0.108. A turn then has $$\tfrac{2\pi}{0.108} = 58$$ steps.

**Check.** For ε = 0.05 the second rule gives $$1 + \tfrac{\pi \cdot 0.000125}{4} = 1.000098$$ a turn, against 1.170 for the first rule. And both factors of one step come from the same place. The exact turning rule keeps the distance because $$\sin^2\varepsilon + \cos^2\varepsilon = 1$$. The plain rules give $$\varepsilon^2 + 1$$ in place of that 1, and the rules with the square give $$1 + \tfrac{\varepsilon^4}{4}$$.

One more term in the cosine, and for the distance 58 steps do the work of 20,000. The direction is a different matter. The sine was still taken as ε, which is too much by $$\tfrac{\varepsilon^3}{6}$$, and so every step turns the point a little too far. Over the 58 steps that adds up to about 0.7°. A program that needs the direction as well keeps the next term of the sine too. This is the point of knowing the order of an error. Here the error of a step looked harmless, and it was the number of steps that made it matter.

**Answer:** (a) See the solution. (b) 1.170 and 1.0319. (c) ε below 0.00032, about 20,000 steps a turn. (d) ε up to 0.108, which is 58 steps a turn.

</details>

### Stretch

**11.** Find the mistake. Each of these six lines holds one. Say what is wrong, and give the right result.

- (a) "$$\sin 4° \approx 4$$, so $$50\,\sin 4° \approx 200$$."
- (b) "The tape is tilted by 0.5°, which is 0.0087 rad. So it reads 0.87% too long."
- (c) "At x = 0.3 the difference $$x - \sin x$$ is $$\tfrac{x^3}{6} = 0.0045$$. So the rule $$\sin x \approx x$$ is good to 0.45% there."
- (d) "For a small x, $$\tan x \approx x$$ and $$\sin x \approx x$$. So $$\tfrac{\tan x - \sin x}{x^3}$$ is close to 0."
- (e) "$$\sin 170° \approx 170 \cdot 0.017453 = 2.967$$."
- (f) "With $$\sin x \approx x$$ and $$\cos x \approx 1 - \tfrac{x^2}{2}$$, the sum $$\sin^2 x + \cos^2 x$$ comes out as $$1 + \tfrac{x^4}{4}$$. That contradicts Pythagoras, so one of the two rules must be wrong."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The angle was left in degrees. In radians it is $$4 \cdot 0.017453 = 0.0698$$, and $$50 \cdot 0.0698 = 3.49$$.

(b) A tilt of the tape enters through a cosine, so the error is of the second order: $$\tfrac{0.0087^2}{2} = 0.000038$$, which is 0.0038%. The 0.87% would be right for an error of the first order.

(c) The 0.0045 is a difference, not a share. As a share of $$\sin 0.3 = 0.2955$$ it is $$\tfrac{0.0045}{0.2955} = 0.015$$, which is 1.5%. The list of Step 6 says the same: $$\tfrac{0.3^2}{6} = 0.015$$.

(d) The first order cancels in the subtraction, so the answer is in the third order. By Step 8 the difference is close to $$\tfrac{x^3}{2}$$, and the quotient is close to one half. At x = 0.1: $$\tfrac{0.1003347 - 0.0998334}{0.001} = 0.501$$.

(e) A sine cannot be 2.967, and 170° is not a small angle. But it is close to 180°, where the sine is zero. By the mirror rule of lesson 6.7, $$\sin 170° = \sin 10° \approx 10 \cdot 0.017453 = 0.1745$$. The calculator gives 0.1736. What must be small is the distance to the nearest angle at which the sine is zero.

(f) Neither rule is wrong, and the sum was worked out correctly: $$x^2 + \left(1 - \tfrac{x^2}{2}\right)^2 = 1 + \tfrac{x^4}{4}$$. The mistake is the conclusion. Each rule is right only up to the order that it keeps, and neither of them keeps the fourth order. So a term with $$x^4$$ in the result means nothing. With the next term of each rule, $$\sin^2 x$$ is $$x^2 - \tfrac{x^4}{3}$$ and $$\cos^2 x$$ is $$1 - x^2 + \tfrac{x^4}{3}$$, and the fourth order cancels as it should.

**Check.** For (f), with x = 0.1: $$0.01 + 0.995^2 = 0.01 + 0.990025 = 1.000025$$, and $$\tfrac{0.1^4}{4} = 0.000025$$. This leftover is the growth of the point in problem 10.

**Answer:** (a) 3.49. (b) 0.0038%. (c) 1.5%. (d) The quotient is close to one half. (e) 0.1745, from the distance to 180°. (f) Nothing contradicts Pythagoras. The leftover is of the fourth order, which the two rules do not keep.

</details>

**12.** Polygons and π, again. In lesson 6.1 you walked from 6 to 96 corners inside a circle, and each doubling removed about three quarters of what was still missing from π. Around 250 BC Archimedes did this inside the circle and outside it, and found that π lies between $$3\tfrac{10}{71}$$ and $$3\tfrac{1}{7}$$. With this lesson you can say where the three quarters come from, and then get far more out of the same polygons than Archimedes did. Take a circle with the diameter 1, so that its circumference is π. The regular polygon with n sides inside it has the perimeter $$p_n = n\,\sin\tfrac{180°}{n}$$, and the one outside it has the perimeter $$q_n = n\,\tan\tfrac{180°}{n}$$.

{% include figure.html name="sma-polygons" caption="A circle between two regular hexagons. The inner one is shorter than the circle and the outer one is longer, and the outer one is the further away of the two." %}

- (a) Find p and q for 6 and for 12 sides. A calculator gives $$\sin 15° = 0.258819$$ and $$\tan 15° = 0.267949$$.
- (b) Show with the rules of Step 3 that $$p_n \approx \pi - \tfrac{\pi^3}{6n^2}$$ and $$q_n \approx \pi + \tfrac{\pi^3}{3n^2}$$. What happens to both errors when the number of sides is doubled? Compare with (a).
- (c) The error of p falls to a quarter when n is doubled. So in $$\tfrac{4\,p_{2n} - p_n}{3}$$ that error cancels. Work it out for n = 6.
- (d) The error of q is twice the error of p, and on the other side. So it cancels in $$\tfrac{2\,p_n + q_n}{3}$$ as well. Work that out for n = 12, and for Archimedes' own polygons, with $$p_{96} = 3.141032$$ and $$q_{96} = 3.142715$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$p_6 = 6 \cdot \sin 30° = 3$$ and $$q_6 = 6 \cdot \tan 30° = 6 \cdot 0.577350 = 3.46410$$. For 12 sides, $$p_{12} = 12 \cdot 0.258819 = 3.10583$$ and $$q_{12} = 12 \cdot 0.267949 = 3.21539$$.

(b) Each polygon is n times a sine or a tangent of the angle $$x = \tfrac{\pi}{n}$$, in radians.

$$\begin{aligned} p_n &= n\,\sin x \approx n\left(x - \frac{x^3}{6}\right) = \pi - \frac{\pi^3}{6n^2} \\[4pt] q_n &= n\,\tan x \approx n\left(x + \frac{x^3}{3}\right) = \pi + \frac{\pi^3}{3n^2} \end{aligned}$$

Both errors have n² below the line, so twice as many sides give a quarter of the error. Three quarters of what was missing are gone, as lesson 6.1 saw. The numbers agree. With π = 3.14159, the inner polygons are short by 0.14159 for 6 sides and by 0.03576 for 12 sides, and $$\tfrac{0.14159}{0.03576} = 3.96$$.

(c) $$\tfrac{4 \cdot 3.10583 - 3}{3} = \tfrac{9.42332}{3} = 3.14111$$. This is off by 0.0005. The polygon with 12 sides alone was off by 0.036.

(d) For 12 sides: $$\tfrac{2 \cdot 3.10583 + 3.21539}{3} = \tfrac{9.42705}{3} = 3.14235$$, off by 0.0008. For 96 sides:

$$\frac{2 \cdot 3.141032 + 3.142715}{3} = \frac{9.424779}{3} = 3.141593$$

That is π to seven digits, from the two polygons that gave Archimedes 3.14.

**Check.** After the cancelling, the error that is left should be of the next order, and fall to a sixteenth when n is doubled. For (c) with 12 and 24 sides, $$p_{24} = 3.132629$$ gives $$\tfrac{4 \cdot 3.132629 - 3.105829}{3} = 3.141562$$, which is off by 0.00003. And $$\tfrac{0.0005}{0.00003}$$ is about 16.

The combination in (d) was used by the Dutch mathematician Willebrord Snell in 1621, and Christiaan Huygens proved in 1654 that it can be trusted. Neither of them needed a larger polygon than Archimedes had. They needed to know the order of the error.

**Answer:** (a) 3 and 3.46410, then 3.10583 and 3.21539. (b) Both errors fall to a quarter. (c) 3.14111. (d) 3.14235 and 3.141593.

</details>

**13.** Three proofs.

- (a) Derive the rule $$\tan(a + \varepsilon) \approx \tan a + \tfrac{\varepsilon}{\cos^2 a}$$ of Step 7 from the sum formula for the tangent. Say where the derivation needs more than a small ε.
- (b) Show that $$\sin(a + \varepsilon)$$ differs from $$\sin a + \varepsilon\cos a$$ by at most $$\tfrac{\varepsilon^2}{2} + \tfrac{\varepsilon^3}{6}$$, for every angle a and every ε between 0 and π.
- (c) Show the identity $$\tan x - \sin x = 2\,\tan x\,\sin^2\tfrac{x}{2}$$. Use it to prove that $$\tfrac{\tan x - \sin x}{x^3}$$ goes to one half as x shrinks, without any "nearly".

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write t for $$\tan a$$. The sum formula of lesson 6.8, with $$\tan\varepsilon \approx \varepsilon$$, gives

$$\tan(a + \varepsilon) = \frac{t + \tan\varepsilon}{1 - t\,\tan\varepsilon} \approx \frac{t + \varepsilon}{1 - t\varepsilon}$$

If tε is small, the geometric series gives $$\tfrac{1}{1 - t\varepsilon} \approx 1 + t\varepsilon$$. Then

$$(t + \varepsilon)(1 + t\varepsilon) = t + \varepsilon + t^2\varepsilon + t\varepsilon^2 \approx t + \varepsilon\,(1 + t^2)$$

where the term with ε² was dropped. By lesson 6.7, $$1 + \tan^2 a = \tfrac{1}{\cos^2 a}$$. The derivation needs tε to be small, and not only ε. Near 90° the tangent t is huge, and the rule fails there, as Step 7 found.

(b) By the sum formula for the sine,

$$\begin{aligned} &\sin(a + \varepsilon) - \sin a - \varepsilon\cos a \\[4pt] &\quad = \sin a\,(\cos\varepsilon - 1) + \cos a\,(\sin\varepsilon - \varepsilon) \end{aligned}$$

The section on where the formula comes from showed that $$1 - \cos\varepsilon$$ is at most $$\tfrac{\varepsilon^2}{2}$$ and that $$\varepsilon - \sin\varepsilon$$ is at most $$\tfrac{\varepsilon^3}{6}$$. The sine and the cosine of a are at most 1 in size. So the size of the right side is at most $$\tfrac{\varepsilon^2}{2} + \tfrac{\varepsilon^3}{6}$$.

(c) Because $$\sin x = \tan x\,\cos x$$,

$$\tan x - \sin x = \tan x\,(1 - \cos x) = 2\,\tan x\,\sin^2\frac{x}{2}$$

by the identity of Step 4. Now divide by x³ and sort the factors:

$$\frac{\tan x - \sin x}{x^3} = \frac{1}{2} \cdot \frac{\tan x}{x} \cdot \left(\frac{\sin\tfrac{x}{2}}{\tfrac{x}{2}}\right)^2$$

By Step 2 the quotient of a sine and its angle goes to 1. The quotient $$\tfrac{\tan x}{x}$$ is that same quotient divided by $$\cos x$$, and it goes to 1 as well. So the whole right side goes to one half. The identity is exact, and so nothing was guessed.

**Check.** For (b), take problem 4 (a): ε = 0.0174533 gives the bound $$\tfrac{0.0174533^2}{2} + \tfrac{0.0174533^3}{6} = 0.000152 + 0.000001 = 0.000153$$, and the rule was off by 0.00013. For (c), at x = 0.1: $$2 \cdot 0.100335 \cdot 0.049979^2 = 0.000501$$, and the table of Step 5 has 0.000501 for $$\tan x - \sin x$$.

**Answer:** (a) The rule follows when tε is small. (b) The difference is at most $$\tfrac{\varepsilon^2}{2} + \tfrac{\varepsilon^3}{6}$$. (c) The identity holds, and the quotient goes to one half.

</details>

## In a paper

J. Borenstein and L. Feng, "Measurement and Correction of Systematic Odometry Errors in Mobile Robots", IEEE Transactions on Robotics and Automation, volume 12, 1996.

Lesson 6.1 read this paper for its radians. A robot on two wheels was told to drive a square of 4 m by 4 m, in both directions, and the authors measured with a tape how far from its starting point it stopped. From those few numbers they worked out two faults of the robot. Lesson 6.1 used the result and left the steps in between to this lesson. The steps are short, and every one of them is a small-angle rule. The paper says so before it starts:

> To simplify the mathematical treatment, we will make extensive use of approximations for small angles: Lsinγ ≈ Lγ and Lcosγ ≈ L.

Here L is the side of the square. These are the two plain rules of Step 1, both of the first order: the sine is the angle, and the cosine is 1.

**The first fault: wrong turns.** If the program has a wrong value for the distance between the wheels, every quarter turn comes out a little too small or a little too large. The paper gives the error a name:

> The (unknown) amount of erroneous rotation in each nominal 90° turn is denoted as α. Due to the above approximations, α is measured in [rad].

The second sentence is Step 1 again: the rule sin γ ≈ γ holds only in radians. In the paper's drawing the robot turns too little, by 90° − α at each corner. It starts at (0, 0) along the x-axis and drives counter-clockwise. So its four sides have the directions 0°, 90° − α, 180° − 2α and 270° − 3α.

{% include figure.html name="sma-square" caption="The square that the robot was told to drive, and the path of a robot that turns too little at every corner by the angle α. The angle is drawn far too large. After four sides the robot believes that it is back at the start." %}

A side of length L in the direction φ adds $$L\cos\varphi$$ to x and $$L\sin\varphi$$ to y, as in lesson 6.12. The mirrors of lesson 6.7 turn the sines and cosines of the four directions into those of α, 2α and 3α. For example, $$\cos(90° - \alpha) = \sin\alpha$$ and $$\cos(180° - 2\alpha) = -\cos 2\alpha$$. The paper's equations (4.1) to (4.4) take the four sides one after the other, and every line ends with a small-angle rule:

$$\begin{aligned} x_1 &= L & y_1 &= 0 \\[4pt] x_2 &= x_1 + L\sin\alpha \approx L + L\alpha & y_2 &= y_1 + L\cos\alpha \approx L \\[4pt] x_3 &= x_2 - L\cos 2\alpha \approx L\alpha & y_3 &= y_2 + L\sin 2\alpha \approx L + 2L\alpha \\[4pt] x_4 &= x_3 - L\sin 3\alpha \approx -2L\alpha & y_4 &= y_3 - L\cos 3\alpha \approx 2L\alpha \end{aligned}$$

The robot believes that it is back at (0, 0). It stands at about (−2Lα, 2Lα). Look at the last line. The sine of 3α was taken as 3α, so the errors of three corners were simply added. That is the world of straight lines of Step 5.

**How good are these lines?** Take our own numbers. Lesson 6.1 found that the paper's robot turned 1.03° too far at each corner. In the paper's convention that is α = −1.03°, which is −0.017977 rad. With L = 4000 mm the rule puts the end point at

$$(-2L\alpha,\; 2L\alpha) = (143.8,\; -143.8) \text{ mm}$$

With sines and cosines from a calculator, the same four lines end at (146.3, −138.6) mm. The rule is off by 2.5 mm in x and by 5.2 mm in y, which is 1.7% and 3.8%. By Step 3 the rule sin x ≈ x is good to 0.005% at one degree, so the sines are not the cause. The cosines are.

- In x, the third line takes $$\cos 2\alpha$$ as 1. It drops $$\tfrac{L(2\alpha)^2}{2} = 2L\alpha^2$$, which is 2.6 mm.
- In y, the second line drops $$\tfrac{L\alpha^2}{2}$$ and the fourth drops $$\tfrac{L(3\alpha)^2}{2}$$ with the other sign. Together that is $$4L\alpha^2$$, which is 5.2 mm.

Both are errors of the second order, and next to a side of 4000 mm they are nothing. But the sides of a square cancel each other, L − L, and what is left is 2Lα, of the first order. An error of the second order, measured against a result of the first order, is a share of the first order: $$\tfrac{2L\alpha^2}{2L\alpha} = \alpha$$ in x, and 2α in y. With α = 0.018 that is 1.8% and 3.6%, close to the 1.7% and the 3.8% that the calculator found. This is the third warning of Step 8. When the large terms cancel, the next order decides how good the result is.

For the paper's purpose a few per cent are plenty. An α that is right to 4% of itself removes 96% of the fault.

**The second fault: curved sides.** If one wheel is a little larger than the other, the robot drives each side as a flat arc. The paper writes β for the angle by which the heading swings on one side. The same four steps, equations (4.9) to (4.12), then end at about (2Lβ, −2Lβ) for the counter-clockwise run. One of these lines is a good test of reading with a pencil. In the copy that we read, equation (4.10a) ends with L − Lβ/2. The line is

$$x_2 = x_1 - L\sin\tfrac{3\beta}{2}$$

and the small-angle rule makes that $$L - \tfrac{3L\beta}{2}$$. The next line of the paper goes on with the right value, so this is a slip of the typesetting. A reader who rebuilds each step finds it. A reader who only follows along does not.

**Both faults together.** The paper treats the two faults one at a time and then adds them:

> At first we will analyze and examine the contribution of Type A and Type B errors separately. Then, we will superimpose both errors to represent the actual conditions.

Step 5 says why this is allowed. In the first order, small effects add. A product like αβ would show that the two faults act on each other. It is of the second order and was dropped with all the other terms of that order. For the x-coordinate of the end point, the paper's equations (4.17) and (4.18) are

$$\begin{aligned} x_{\text{cw}} &= -2L\alpha - 2L\beta = -2L(\alpha + \beta) \\[4pt] x_{\text{ccw}} &= -2L\alpha + 2L\beta = -2L(\alpha - \beta) \end{aligned}$$

where cw is the clockwise run and ccw the counter-clockwise one. Two runs give two equations for two unknowns. Subtracting them gives $$-4L\beta = x_{\text{cw}} - x_{\text{ccw}}$$, and adding them gives $$-4L\alpha = x_{\text{cw}} + x_{\text{ccw}}$$. The paper's equation (4.20a) is the first of these, solved for the angle:

$$\beta = \frac{x_{\text{cw}} - x_{\text{ccw}}}{-4L} \cdot \frac{180°}{\pi}$$

The paper adds: "for β in degrees". The factor at the end is the price of the rule sin γ ≈ γ. Everything before it had to be in radians.

The two equations also show why the square is driven both ways. One run gives only α + β or α − β. A robot with α = β would end its counter-clockwise run at the starting point, in the first order, and would look perfect.

**Back to the numbers of lesson 6.1.** That lesson took the two faults of the paper's robot from the corrections that the paper lists: 1.03° too far at each corner, and a swing of 0.57° to the left on each side. In radians, α = −0.01798 and β = 0.00995. Counter-clockwise the two faults add:

$$\begin{aligned} x_{\text{ccw}} &= -2L(\alpha - \beta) \\[4pt] &= -8000 \cdot (-0.02793) \\[4pt] &= 223.4 \text{ mm} \end{aligned}$$

The y-coordinate is −223.4 mm, and the distance from the start is $$223.4 \cdot \sqrt{2} = 316$$ mm. Clockwise the two faults nearly cancel. Both coordinates are $$8000 \cdot 0.00803 = 64.2$$ mm, which is 91 mm from the start. The paper reports 317 mm for the worse of the two directions before the correction.

That agreement proves less than it seems to. The authors found α and β from their measured end points with these same formulas, so the formulas must give the end points back. What it does show is that the measured x and y fit each other in the way the first-order picture says. It cannot show how good the first-order picture is. The program below asks that.

## In code

Optional. Nothing later depends on it.

The program drives the paper's square without a single small-angle rule. Every side is an arc, every corner is a turn of 90° − α, and the end point comes from true sines and cosines. Beside it the program prints the end point by the paper's first-order rules, and the distance between the two. Then it feeds the exact end points into the paper's formulas for α and β. If the formulas were exact, they would return −1.03 and 0.57.

```python
"""A robot drives a square and should end where it started. Where is it?"""
import math

SIDE = 4000.0  # length of one side, in mm


def drive(alpha, beta, way):
    """Drive the square exactly and return the end point, in mm.

    alpha: the robot turns 90 degrees minus alpha at each corner.
    beta: on each side its heading swings to the left by beta.
    way: +1 for counter-clockwise, -1 for clockwise.
    Both angles are in radians.
    """
    x = y = heading = 0.0
    for _ in range(4):
        # A side is an arc of length SIDE. Its chord is a little shorter
        # and points along the heading in the middle of the side.
        chord = SIDE if beta == 0 else SIDE * math.sin(beta / 2) / (beta / 2)
        x += chord * math.cos(heading + beta / 2)
        y += chord * math.sin(heading + beta / 2)
        heading += beta + way * (math.pi / 2 - alpha)
    return x, y


def first_order(alpha, beta, way):
    """The end point by the paper's rules: sin u = u and cos u = 1."""
    x = -2 * SIDE * (alpha - way * beta)
    y = 2 * SIDE * (way * alpha - beta)
    return x, y


def recover_from_x(x_ccw, x_cw):
    """Equations (4.24a) and (4.20a): alpha and beta, in degrees."""
    alpha = (x_cw + x_ccw) / (-4 * SIDE)
    beta = (x_cw - x_ccw) / (-4 * SIDE)
    return math.degrees(alpha), math.degrees(beta)


def report(alpha_deg, beta_deg):
    """Print both runs of one robot. Return the two exact end points."""
    alpha, beta = math.radians(alpha_deg), math.radians(beta_deg)
    print(f"alpha = {alpha_deg} deg, beta = {beta_deg} deg")
    print("  run   exact x  exact y   rule x   rule y   gap")
    ends = {}
    for name, way in (("ccw", 1), ("cw", -1)):
        x, y = drive(alpha, beta, way)
        rx, ry = first_order(alpha, beta, way)
        gap = math.hypot(x - rx, y - ry)
        print(f"  {name:4} {x:8.1f} {y:8.1f} {rx:8.1f} {ry:8.1f} {gap:5.1f}")
        ends[name] = (x, y)
    return ends


if __name__ == "__main__":
    ends = report(-1.03, 0.57)
    far = max(math.hypot(x, y) for x, y in ends.values())
    print(f"  furthest from the start: {far:.0f} mm")
    a, b = recover_from_x(ends["ccw"][0], ends["cw"][0])
    print(f"  from the x-values: alpha = {a:.3f}, beta = {b:.3f} deg")
```

```text
alpha = -1.03 deg, beta = 0.57 deg
  run   exact x  exact y   rule x   rule y   gap
  ccw     230.3   -209.7    223.4   -223.4  15.4
  cw       64.4     63.5     64.2     64.2   0.7
  furthest from the start: 311 mm
  from the x-values: alpha = -1.055, beta = 0.594 deg
```

Read three things from this.

The same rules are good to 0.7 mm in one direction and off by 15.4 mm in the other. What differs is the size of the angles that occur. Counter-clockwise the two faults add, and the heading is wrong by a further 1.6° on every side, so on the last side it is wrong by about 5°. Clockwise they nearly cancel, and the heading is wrong by less than half a degree a side. The error of the rule cos γ ≈ 1 goes with the square of the angle.

The exact drive ends 311 mm from the start. The first-order rules said 316 mm, and the paper measured 317 mm.

The formulas return −1.055° and 0.594° for a robot that was built with −1.03° and 0.57°. They are 2.4% and 4.2% off. So in this model the paper's formulas overstate both faults by a few per cent of themselves. For a calibration that does no harm. The correction removes more than nine tenths of each fault, and a second round of the same procedure would find the rest.

**Your turn.** The paper has a second pair of formulas, (4.24b) and (4.20b), which find the same two angles from the y-coordinates: α from $$\tfrac{y_{\text{cw}} - y_{\text{ccw}}}{-4L}$$ and β from $$\tfrac{y_{\text{cw}} + y_{\text{ccw}}}{-4L}$$. Write a function `recover_from_y`. Print what both pairs return for the robot above, and for a robot that is ten times worse, with α = −10.3° and β = 5.7°. Before you run it, decide which pair you trust more. The section on the paper found which coordinate drops the larger term.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def recover_from_y(y_ccw, y_cw):
    """Equations (4.24b) and (4.20b): alpha and beta, in degrees."""
    alpha = (y_cw - y_ccw) / (-4 * SIDE)
    beta = (y_cw + y_ccw) / (-4 * SIDE)
    return math.degrees(alpha), math.degrees(beta)


for alpha_deg, beta_deg in ((-1.03, 0.57), (-10.3, 5.7)):
    ends = report(alpha_deg, beta_deg)
    a, b = recover_from_x(ends["ccw"][0], ends["cw"][0])
    print(f"  from the x-values: alpha = {a:.3f}, beta = {b:.3f} deg")
    a, b = recover_from_y(ends["ccw"][1], ends["cw"][1])
    print(f"  from the y-values: alpha = {a:.3f}, beta = {b:.3f} deg")
```

```text
alpha = -1.03 deg, beta = 0.57 deg
  run   exact x  exact y   rule x   rule y   gap
  ccw     230.3   -209.7    223.4   -223.4  15.4
  cw       64.4     63.5     64.2     64.2   0.7
  from the x-values: alpha = -1.055, beta = 0.594 deg
  from the y-values: alpha = -0.978, beta = 0.523 deg
alpha = -10.3 deg, beta = 5.7 deg
  run   exact x  exact y   rule x   rule y   gap
  ccw    2521.0   -826.4   2234.0  -2234.0 1436.5
  cw      657.0    570.1    642.3    642.3  73.7
  from the x-values: alpha = -11.380, beta = 6.675 deg
  from the y-values: alpha = -5.001, beta = 0.918 deg
```

For the paper's robot the y-coordinates return −0.978° and 0.523°. They are 5.0% and 8.2% off, about twice as far as the x-coordinates. That is what the paper section found for the turns alone: y drops $$4L\alpha^2$$ where x drops $$2L\alpha^2$$. So the pair from x is the one to trust.

For the robot that is ten times worse, the rules and the exact drive are 1.4 m apart after a drive of 16 m. Ten times the angle makes the second-order error a hundred times larger: 15.4 mm became 1436.5 mm. The x-coordinates still return angles that are 10% and 17% off. The y-coordinates return half of α and a sixth of β, which is useless. This robot is outside the small-angle world. On its last side the heading is wrong by about 50°. The angle to test with the routine of Step 6 is the largest angle that enters a sine or a cosine, and here that is not α but the heading on the last side.

Even so, one round with the x-formulas would bring this robot from faults of 10.3° and 5.7° down to faults of about 1°, and the second round would treat it like the paper's robot. First-order rules are often used in this way: correct, measure again, correct again.

</details>
