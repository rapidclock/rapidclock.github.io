---
title: "Tangent and the Reciprocal Functions"
description: "The tangent as the place where a turning line meets a wall, and the three functions that are one divided by the sine, the cosine and the tangent. You learn to graph all four, to say where each one has no value and what it does on both sides of such a place, to get all six functions from one of them, and to tell when a model with a tangent or a secant in it has stopped describing the world."
level: Intermediate
time: 130 min
math: true
prereqs:
  - /math/trigonometry/sine-waves/
  - /math/trigonometry/the-unit-circle/
next:
  - /math/trigonometry/inverse-trigonometric-functions/
---

## The problem

A lighthouse stands on a rock 2 km off a long, straight coast. Its lamp turns once in 24 seconds and throws two beams, back to back. Start the clock when one beam points straight at the coast, at the point P nearest to the rock. From then on a bright spot runs along the cliffs.

Where is the spot after 5 seconds? And after 6, and after 7?

A first guess goes like this. The lamp turns 15° in a second. After one second the beam, the coast and the line from the rock to P make a right triangle with the angle 15° at the rock. So the spot is $$2 \tan 15° = 0.536$$ km from P. The lamp turns steadily, so after 5 seconds the spot should be five times as far: 2.68 km.

Now work it out second by second, with the same triangle.

| Time in s | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Angle of the beam | 0° | 15° | 30° | 45° | 60° | 75° |
| Spot, km from P | 0 | 0.536 | 1.155 | 2.000 | 3.464 | 7.464 |
| Gained in that second | | 0.536 | 0.619 | 0.845 | 1.464 | 4.000 |

After 5 seconds the spot is 7.46 km from P, not 2.68 km. The lamp turns evenly, and the spot does not move evenly at all. In the fifth second alone it covers 4 km.

The sixth second is stranger. After 5.9 seconds the spot is 76 km away. After 5.99 seconds it is 764 km away. After exactly 6 seconds the beam runs parallel to the coast, and there is no spot. A moment later a spot appears far away on the **other** side of P and comes racing back. It belongs to the second beam. After 7 seconds it is 7.46 km from P, on that other side.

{% include figure.html name="tan-lighthouse" caption="The lighthouse seen from above. The beam turns by the same angle in every second, and the spot on the coast moves further each time." %}

The function behind this is the tangent. Lessons 6.2 and 6.3 used it as a ratio in a triangle and as a slope. This lesson treats it as a function of an angle that keeps turning, with a graph of its own. Unlike the sine and the cosine it has places where it has no value at all. Three more functions come with it, the secant, the cosecant and the cotangent, and they have such places too. Most of the lesson is about where those places are and what happens next to them.

## Building the idea

### Step 1: Where a turning line meets a wall

Put the lamp at the origin. Let the beam be the line from the origin at the angle θ, measured from the direction straight towards the coast. The coast is a straight line at the distance 2 km. In the right triangle of the first guess the side next to the angle is 2, and the side across from it is the position of the spot:

$$x = 2 \tan\theta$$

Now shrink the picture until the distance is 1. The beam becomes a line from the centre of the unit circle. The coast becomes the vertical line that touches the circle at the point (1, 0). Call it the wall. The spot is the point where the line meets the wall, and its height is $$\tan\theta$$.

{% include figure.html name="tan-line" caption="The tangent of an angle is the height at which the line from the centre meets the wall. For 35° it is 0.70, and for 60° it is 1.73. For 120° the line has to be drawn backwards through the centre. It meets the wall below the axis, and the tangent is −1.73." %}

A line that touches a circle is called a tangent, from the Latin word for touching. The function has its name from the line on which it is measured.

This agrees with what you know. Lesson 6.3 defined $$\tan\theta = \tfrac{y}{x} = \tfrac{\sin\theta}{\cos\theta}$$, the slope of the line from the origin through the point of the angle. A line through the origin with the slope m is at the height m when it has gone 1 to the right. So the height on the wall **is** the slope.

Compare this with lesson 6.4. There a point went round a circle, and the sine was its height. Here the same point goes round, and the tangent is the place on a wall to which the point is seen from the centre. The sine can never leave the range from −1 to 1. The spot on the wall can be anywhere.

### Step 2: Next to 90°

At 90° the line from the centre points straight up. It runs alongside the wall and never meets it. So $$\tan 90°$$ has **no value**. The formula says the same: $$\cos 90° = 0$$, and $$\tfrac{\sin 90°}{\cos 90°} = \tfrac{1}{0}$$ is not a number.

What matters in practice is what happens next to 90°.

| θ | 80° | 85° | 89° | 89.9° | 89.99° | 90° | 90.01° | 91° | 95° |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| tan θ | 5.67 | 11.43 | 57.29 | 573.0 | 5,730 | none | −5,730 | −57.29 | −11.43 |

Coming up to 90° from below, the tangent grows beyond every bound. Just past 90° it is far below zero, and it climbs back from there. The two sides do not meet. People say "the tangent of 90° is infinity", and that hides the main fact. An angle a hair below 90° and an angle a hair above it give answers at opposite ends of the number line.

There is a rule in the table. One degree before 90° the tangent is 57.3. A tenth of a degree before, it is 573. A hundredth of a degree before, it is 5,730. Each time the distance to 90° shrinks to a tenth, the tangent grows tenfold:

$$\begin{aligned} &\tan(90° - \varepsilon) \approx \frac{57.3}{\varepsilon} \\[4pt] &\text{for a small angle } \varepsilon \text{ in degrees} \end{aligned}$$

The number 57.3 is the number of degrees in a radian, from lesson 6.1. With ε in radians the rule is simply $$\tfrac{1}{\varepsilon}$$. The reason comes in the section after these steps. Already 5° before 90° the rule gives 11.46 where the tangent is 11.43.

The vertical line at 90°, which the graph follows upwards without ever reaching it, is called an **asymptote**. [Lesson 3.7](/math/functions/rational-functions/) met asymptotes in fractions of polynomials. The cause is the same here: a denominator goes to zero while the numerator does not.

### Step 3: Every angle, and a period of half a turn

The picture of Step 1 settles the sign in every quarter of the circle. For an angle in quadrant two or three the point of the angle lies to the left, away from the wall. Draw its line backwards through the centre, and it meets the wall. That is the second beam of the lighthouse.

| Quadrant | one | two | three | four |
| --- | --- | --- | --- | --- |
| sin θ | + | + | − | − |
| cos θ | + | − | − | + |
| tan θ | + | − | + | − |

The tangent is positive where the sine and the cosine have the same sign.

Two angles that differ by half a turn lie on the **same line** through the centre. So they have the same tangent:

$$\tan(\theta + 180°) = \tan\theta$$

In coordinates: half a turn sends the point $$(x, y)$$ to $$(-x, -y)$$, and $$\tfrac{-y}{-x} = \tfrac{y}{x}$$. The sine and the cosine need a full turn to repeat. The tangent repeats after half a turn. Its **period is 180°**, or π. That is why the lighthouse shows the same thing every 12 seconds and not every 24.

Two more rules come from the picture, as the mirror rules of lesson 6.3 did.

- Mirror in the x-axis: $$\tan(-\theta) = -\tan\theta$$. The tangent is an odd function, like the sine.
- Mirror in the y-axis: $$\tan(180° - \theta) = -\tan\theta$$.

The exact values come from those of the sine and the cosine.

| θ | 0° | 30° | 45° | 60° | 90° |
| --- | --- | --- | --- | --- | --- |
| tan θ | 0 | $$\tfrac{1}{\sqrt{3}} \approx 0.577$$ | 1 | $$\sqrt{3} \approx 1.732$$ | none |

With the reference angle of lesson 6.3 and the sign from the quadrant, every other special angle follows. For example $$\tan 135° = -\tan 45° = -1$$, and $$\tan 210° = \tan 30° = 0.577$$.

### Step 4: The graph of the tangent

Draw the height on the wall against the angle.

{% include figure.html name="tan-graph" caption="The tangent. Each branch climbs from far below to far above between two asymptotes, which stand half a turn apart. Every branch is a copy of the one in the middle." %}

To sketch it you need three things for each branch.

1. **The asymptotes**, where the cosine is 0: at 90°, at 270°, at −90° and so on. In one formula, at $$90° + k \cdot 180°$$ for every whole number k. In radians that is $$\tfrac{\pi}{2} + k\pi$$.
2. **The zero**, halfway between two asymptotes, where the sine is 0: at $$k \cdot 180°$$.
3. **The points with the values 1 and −1**, halfway between the zero and each asymptote: $$\tan 45° = 1$$ and $$\tan(-45°) = -1$$.

Through these points draw a curve that rises all the way. It is flattest at its zero and steepest near the asymptotes. A sine wave does the opposite: it is steepest at its zero.

A stretched tangent is read like the waves of lesson 6.4, with one difference. In

$$y = A \tan(\omega t)$$

the tangent has run through one period when the bracket has grown by π, not by 2π. So

$$T = \frac{\pi}{\omega}$$

The factor A is not an amplitude, because a tangent has no top. It is the value halfway between a zero and the next asymptote, where the plain tangent is 1.

The lamp of the lighthouse turns by $$\omega = \tfrac{2\pi}{24} = \tfrac{\pi}{12}$$ radians a second, and the spot is at

$$x(t) = 2 \tan\frac{\pi t}{12}$$

The period is $$\pi \div \tfrac{\pi}{12} = 12$$ s. The asymptotes are where the bracket is $$\tfrac{\pi}{2}$$ plus a multiple of π: at 6, 18 and 30 seconds. The spot is at P after 0, 12 and 24 seconds. And after 3 seconds the bracket is $$\tfrac{\pi}{4}$$, so the spot is 2 km from P, as the table at the start says.

### Step 5: The secant, the length of the beam

How long is the beam from the lamp to the spot? In the triangle of Step 1 it is the hypotenuse, and the side next to the angle is 2 km. By lesson 6.2, $$\cos\theta = \tfrac{2}{\text{beam}}$$, so

$$\text{beam} = \frac{2}{\cos\theta}$$

One divided by the cosine comes up so often that it has a name, the **secant**:

$$\sec\theta = \frac{1}{\cos\theta}$$

In the unit picture of Step 1 the secant is the distance from the centre to the spot on the wall. The Latin word means cutting: this line cuts through the circle. At 60° the beam is $$2 \sec 60° = 4$$ km long, twice the shortest way to the coast. At 75° it is 7.73 km long.

The graph of the secant can be read off the graph of the cosine, because "one divided by" follows a few fixed rules.

- Where the cosine is 1, the secant is 1. Where the cosine is −1, the secant is −1.
- Where the cosine is small, the secant is large. A cosine of 0.5 gives 2, and a cosine of 0.1 gives 10.
- Where the cosine is 0, the secant has no value, and the graph has an asymptote.
- The sign stays. A hill of the cosine becomes a valley of the secant that rests on top of it. A valley of the cosine becomes a hill of the secant that hangs below it.

{% include figure.html name="tan-sec-graph" caption="The cosine, dashed, and the secant. The two touch where the cosine is 1 or −1. Where the cosine crosses zero, the secant has an asymptote." %}

Three facts can be read from the picture.

- The secant has **no value at** $$90° + k \cdot 180°$$. These are the places where the tangent has none, and for the same reason: both have the cosine below the line of the fraction.
- The secant **never** takes a value between −1 and 1. A beam is never shorter than the straight way to the wall.
- Its period is 360°, like that of the cosine.

A negative secant has a meaning in the picture of the lighthouse. Go the distance $$\sec\theta$$ in the direction of the angle θ, and you arrive at the wall. For an angle in quadrant two or three you have to go backwards to get there. It is the other beam again.

### Step 6: The cosecant and the cotangent

Turn the whole picture by a quarter. Let the wall be the horizontal line that touches the unit circle at the top, at (0, 1). The line from the centre at the angle θ meets it somewhere. How far to the right is that point, and how long is the line up to it?

{% include figure.html name="tan-cot-line" caption="The same line and a second wall, along the top. The line meets it at the distance cot θ to the right of the middle, and the line is csc θ long up to there. For 120° the meeting point lies to the left, and the cotangent is negative." %}

The point of the angle is at $$(\cos\theta, \sin\theta)$$. To bring its height from $$\sin\theta$$ up to 1, stretch the line by the factor $$\tfrac{1}{\sin\theta}$$. Then it reaches across by $$\tfrac{\cos\theta}{\sin\theta}$$. These are the last two functions, the **cotangent** and the **cosecant**:

$$\cot\theta = \frac{\cos\theta}{\sin\theta} \qquad\qquad \csc\theta = \frac{1}{\sin\theta}$$

A stick in the sunshine shows both. Stand a stick of 1 m upright on level ground while the Sun is at the height α above the horizon. The stick, its shadow and the ray of light over the top of the stick make a right triangle with the angle α at the tip of the shadow. So

$$\begin{aligned} &\text{shadow} = \cot\alpha \\[4pt] &\text{ray from the top of the stick} \\[4pt] &\quad \text{to the tip of the shadow} = \csc\alpha \end{aligned}$$

With the Sun 45° high the shadow is as long as the stick. At 30° it is 1.73 m long, at 10° it is 5.67 m, and at 1° it is 57.3 m. At sunrise the formula has no value, and the shadow has no end. Astronomers who wrote in Arabic more than a thousand years ago made tables of these lengths, and their name for the function was "the shadow".

The "co" in the two names stands for the complement, the angle that is missing to 90°, as it does in "cosine". In the triangle of the stick the angle at the top is $$90° - \alpha$$, and seen from there the shadow is the side across. So

$$\cot\theta = \tan(90° - \theta) \qquad\qquad \csc\theta = \sec(90° - \theta)$$

{% include figure.html name="tan-cot-csc-graph" caption="Left: the cotangent falls on every branch, from an asymptote at 0° through a zero at 90° to an asymptote at 180°. Right: the sine, dashed, and the cosecant, which rests on its hills and hangs below its valleys." %}

Both functions have the sine below the line of the fraction. So both have **no value where the sine is 0**: at 0°, at 180°, at 360°, in one formula at $$k \cdot 180°$$.

One warning. Where the tangent has a value and is not 0, the cotangent is $$\tfrac{1}{\tan\theta}$$. But at 90° the tangent has no value, while $$\cot 90° = \tfrac{0}{1} = 0$$ is a perfectly good number: a line straight up meets the upper wall in its middle. Take $$\tfrac{\cos\theta}{\sin\theta}$$ as the definition, and nothing goes wrong.

### Step 7: One triangle in three sizes

The pictures of Steps 1 and 6 hold three right triangles with the same angles.

{% include figure.html name="tan-triangles" caption="One right triangle in three sizes, here for 35°. The first ends on the circle, the second on the wall at the right, and the third on the wall along the top." %}

| The triangle ends | Side next to θ | Side across from θ | Hypotenuse |
| --- | --- | --- | --- |
| on the circle | cos θ | sin θ | 1 |
| on the wall at the right | 1 | tan θ | sec θ |
| on the wall along the top | cot θ | 1 | csc θ |

Each row is the first row multiplied by one number: by $$\tfrac{1}{\cos\theta}$$ for the second row, and by $$\tfrac{1}{\sin\theta}$$ for the third. Pythagoras holds in each triangle, and that gives three relations for the price of one:

$$\begin{aligned} &\sin^2\theta + \cos^2\theta = 1 \\[4pt] &1 + \tan^2\theta = \sec^2\theta \\[4pt] &\cot^2\theta + 1 = \csc^2\theta \end{aligned}$$

The first is from lesson 6.2. The other two are the first one divided by $$\cos^2\theta$$ and by $$\sin^2\theta$$. So they hold for every angle at which their functions have values, and not only in quadrant one. Lesson 6.7 collects relations of this kind. These two are useful now, because they turn one function into the others.

Suppose $$\tan\theta = 2.4$$ and θ lies in quadrant three. Then

$$\sec^2\theta = 1 + 2.4^2 = 6.76 \qquad \sec\theta = -2.6$$

The minus sign is there because the cosine is negative in quadrant three, and the secant has the sign of the cosine. So $$\cos\theta = -\tfrac{1}{2.6} = -0.385$$, and $$\sin\theta = \tan\theta \cdot \cos\theta = -0.923$$.

### Step 8: All six side by side

| Function | Is | No value at | Zero at | Values | Period |
| --- | --- | --- | --- | --- | --- |
| sin θ | y | nowhere | k · 180° | −1 to 1 | 360° |
| cos θ | x | nowhere | 90° + k · 180° | −1 to 1 | 360° |
| tan θ | sin θ / cos θ | 90° + k · 180° | k · 180° | all numbers | 180° |
| cot θ | cos θ / sin θ | k · 180° | 90° + k · 180° | all numbers | 180° |
| sec θ | 1 / cos θ | 90° + k · 180° | nowhere | not between −1 and 1 | 360° |
| csc θ | 1 / sin θ | k · 180° | nowhere | not between −1 and 1 | 360° |

Nothing in this table has to be learnt by heart. A function has no value where its denominator is 0. It is 0 where its numerator is 0. The tangent and the cotangent repeat after half a turn, because a line through the centre does.

A calculator has keys for the sine, the cosine and the tangent only. For the other three, work out the function underneath and then take one divided by it: $$\sec 35° = \tfrac{1}{\cos 35°} = 1.221$$.

The key marked $$\sin^{-1}$$ does **not** do this. It gives back the angle that belongs to a sine, as in lesson 6.2, and lesson 6.6 is about it. So

$$\begin{aligned} &\csc 30° = \frac{1}{\sin 30°} = 2 \\[4pt] &\text{but}\quad \sin^{-1}(0.5) = 30° \end{aligned}$$

The way of writing is a trap, because $$\sin^2\theta$$ does mean $$(\sin\theta)^2$$. Only the power −1 is read differently.

## Where the formula comes from

**The three triangles.** The triangle that ends on the circle has the sides $$\cos\theta$$ and $$\sin\theta$$ and the hypotenuse 1. Multiply all three sides by the same number, and the angles stay, by lesson 6.2. Multiplying by $$\tfrac{1}{\cos\theta}$$ makes the side next to θ equal to 1, so the far corner lies on the wall at the right:

$$\begin{aligned} &\left(\cos\theta,\; \sin\theta,\; 1\right) \cdot \frac{1}{\cos\theta} \\[4pt] &\quad = \left(1,\; \frac{\sin\theta}{\cos\theta},\; \frac{1}{\cos\theta}\right) = \left(1,\; \tan\theta,\; \sec\theta\right) \end{aligned}$$

Multiplying by $$\tfrac{1}{\sin\theta}$$ makes the side across from θ equal to 1, and gives $$(\cot\theta,\; 1,\; \csc\theta)$$.

**Why the rule with 57.3 holds.** By the complement rule of Step 6,

$$\tan(90° - \varepsilon) = \cot\varepsilon = \frac{\cos\varepsilon}{\sin\varepsilon}$$

For a small angle the cosine is almost 1. The sine of a small angle is almost the angle itself, in radians: lesson 6.1 found that a short arc and its chord are nearly equal, and on the unit circle the height of a point is nearly the arc that leads up to it. So

$$\tan(90° - \varepsilon) \approx \frac{1}{\varepsilon \text{ in radians}} = \frac{57.3}{\varepsilon \text{ in degrees}}$$

Lesson 6.14 says how small the angle has to be. The table of Step 2 shows that 5° is small enough for two digits.

**Why "one divided by" turns a hill into a valley.** If a number u between 0 and 1 grows, then $$\tfrac{1}{u}$$ shrinks: $$\tfrac{1}{0.5} = 2$$, $$\tfrac{1}{0.8} = 1.25$$ and $$\tfrac{1}{1} = 1$$. So where the cosine climbs to its top value 1, the secant comes down to its lowest value 1. As u goes to 0 from above, $$\tfrac{1}{u}$$ grows beyond every bound. As u goes to 0 from below, $$\tfrac{1}{u}$$ falls beyond every bound. That is the asymptote with its two different sides.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** For each of the four functions ask two questions. What is below the line of the fraction? Where that is 0, the function has no value and the graph has an asymptote. What is above the line? Where that is 0, the function is 0. Then call up one picture: a line from the centre and two walls. Where it meets the wall at the right, you read the tangent and the secant. Where it meets the wall along the top, you read the cotangent and the cosecant.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A roof

A house is 8.0 m wide and 10.0 m long. It gets a roof with two equal sides that meet in a ridge along the middle, and each side rises at 35°. Find the height of the ridge above the top of the walls, the length of a rafter from the wall up to the ridge, and the area of the roof. Leave out any overhang.

**Asked.** The height of the ridge, the length of a rafter, and the area of the roof.

**Plan.** Cut the house across. Half of the cut is a right triangle with the angle 35° at the wall. The side next to the angle is half the width, 4.0 m. The height is the side across from the angle, so it is 4.0 times the tangent. The rafter is the hypotenuse, so it is 4.0 times the secant. The roof is two rectangles, each one rafter wide and 10.0 m long.

{% include figure.html name="tan-roof" caption="The house seen from its end. Half of the roof is a right triangle over half the width." %}

**Work.**

$$\text{height} = 4.0 \tan 35° = 4.0 \cdot 0.7002 = 2.80 \text{ m}$$

$$\text{rafter} = 4.0 \sec 35° = \frac{4.0}{\cos 35°} = \frac{4.0}{0.8192} = 4.88 \text{ m}$$

$$\text{area} = 2 \cdot 4.883 \cdot 10.0 = 97.7 \text{ m}^2$$

**Close.** Test the triangle with Pythagoras: $$\sqrt{4.0^2 + 2.80^2} = \sqrt{23.84} = 4.88$$. The floor of the house has 80 m², and the roof has $$80 \sec 35° = 97.7$$ m². The secant of the pitch is the factor by which a sloping surface is larger than the ground under it. Here it is 1.221, so this roof needs 22% more tiles than a flat one, and that holds for a house of any size.

**Answer:** the ridge is 2.80 m above the walls, a rafter is 4.88 m long, and the roof has 97.7 m².

### Example 2: A harbour light

A harbour light stands 1.5 km in front of a long, straight quay. Its lamp turns once in 40 seconds and has two beams, back to back. Start the clock when a beam points straight at the quay. Write the position of the spot along the quay as a function of the time, describe its graph for the first 40 seconds, and find when the spot passes a crane that stands 4.0 km along the quay, on the side to which the spot first moves.

**Asked.** A formula $$x(t)$$ in km, with t in seconds. Its asymptotes, zeros and a few points for 0 to 40 s. Every time in that span with $$x = 4.0$$.

**Plan.** The angle of the beam grows steadily. The spot is at 1.5 times the tangent of that angle. For the graph find the asymptotes, the zeros and the points halfway, as in Step 4. For the crane solve for the angle first and then for the time.

**Work.** The lamp turns by $$\tfrac{360°}{40} = 9°$$ a second. In radians that is $$\omega = \tfrac{2\pi}{40} = \tfrac{\pi}{20}$$ a second.

$$x(t) = 1.5 \tan(9° \cdot t) = 1.5 \tan\frac{\pi t}{20}$$

The period is $$\pi \div \tfrac{\pi}{20} = 20$$ s. The beam runs parallel to the quay when the angle is 90° or 270°. So after 10 s and after 30 s there is no spot, and the graph has asymptotes there. The spot is straight in front of the light after 0, 20 and 40 s. Halfway, after 5 s and after 25 s, the angle is 45° or 225°, and the spot is at 1.5 km. After 15 s and after 35 s it is at −1.5 km.

Your move: find the times at which the spot is at the crane. Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

$$1.5 \tan(9° \cdot t) = 4.0 \qquad \tan(9° \cdot t) = 2.667$$

The calculator gives the angle 69.44° for this tangent. So $$9° \cdot t = 69.44°$$ and $$t = 7.72$$ s.

That is one answer. The tangent repeats after 180°, so the angle $$69.44° + 180° = 249.44°$$ has the same tangent, and it gives $$t = 27.72$$ s. The next angle, 429.44°, comes after more than 40 s. Seen in time: add the period of 20 s.

</details>

**Close.** Put the time back: $$1.5 \tan(9° \cdot 7.716) = 1.5 \tan 69.44° = 4.00$$. The second passing belongs to the other beam. The crane is lit twice in every turn of the lamp, 20 s apart. As a second test, the beam to the crane is $$1.5 \sec 69.44° = 4.27$$ km long, and Pythagoras agrees: $$\sqrt{1.5^2 + 4.0^2} = 4.27$$.

{% include figure.html name="tan-harbour" caption="The position of the spot along the quay. After 10 s and after 30 s there is no spot. The crane at 4 km is passed after 7.72 s and again after 27.72 s." %}

**Answer:** $$x(t) = 1.5 \tan\tfrac{\pi t}{20}$$ km. There is no spot after 10 s and after 30 s. The spot passes the crane after 7.72 s and after 27.72 s.

### Example 3: Off the usual path. The Sun through the air

Sunlight loses strength on its way through the air. When the Sun is straight overhead, the light crosses the atmosphere by the shortest way, and that amount of air is called air mass 1. When the Sun stands at the angle z from the vertical, the light crosses a level layer of air at a slant, and its way is longer by the factor

$$\text{air mass} = \sec z$$

- (a) The power of a solar panel is stated for "AM 1.5", an air mass of 1.5. How high is the Sun then?
- (b) What is the air mass when the Sun is 30°, 10°, 5° and 1° above the horizon, and what is it at sunset?

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sec z = 1.5$$ means $$\cos z = \tfrac{1}{1.5} = 0.6667$$, and the calculator gives $$z = 48.19°$$. The Sun is $$90° - 48.19° = 41.81°$$ above the horizon.

(b) The angle from the vertical is 90° minus the height of the Sun.

| Sun above the horizon | 30° | 10° | 5° | 1° | 0° |
| --- | --- | --- | --- | --- | --- |
| z | 60° | 80° | 85° | 89° | 90° |
| sec z | 2.00 | 5.76 | 11.47 | 57.30 | none |

**Check.** The values must grow as the Sun sinks, and they do. Next to 90° the secant follows the rule of Step 2, because the sine is almost 1 there and the tangent and the secant are almost equal: $$\tfrac{57.3}{5} = 11.46$$ and $$\tfrac{57.3}{1} = 57.3$$.

**The wrong turn.** As arithmetic the table is right. The wrong turn is to believe its last columns: "at sunset the air mass is beyond every bound, so no sunlight reaches the ground". Everyone has seen the Sun touch the horizon.

The formula was made for a level layer of air, as if the Earth were flat. That is a good picture while the way of the light through the air is short against the size of the Earth. Near the horizon the way is hundreds of kilometres long, and the ground curves away under it. Tables worked out for a round Earth give an air mass of about 38 at the horizon. F. Kasten and A. T. Young fitted a formula to such tables (Applied Optics, 1989). With z in degrees it is

$$\text{air mass} = \frac{1}{\cos z + 0.50572 \cdot (96.07995 - z)^{-1.6364}}$$

| z | 60° | 80° | 85° | 89° | 90° |
| --- | --- | --- | --- | --- | --- |
| sec z | 2.00 | 5.76 | 11.47 | 57.30 | none |
| Round Earth | 1.99 | 5.59 | 10.31 | 26.31 | 37.92 |
| sec z is too large by | 0.3% | 3% | 11% | 118% | |

Down to 10° above the horizon the secant is good to 3%. At 5° it is a tenth too large, and at 1° it is more than double.

{% include figure.html name="tan-airmass" caption="Left: through a level layer the slanted way is sec z times the straight way. Right: the secant and the air mass over a round Earth. They agree until the Sun is low, and then the secant runs away." %}

*How to notice:* a tangent, a secant, a cosecant or a cotangent in a model always brings a place where the model gives no value. Ask what the real thing does there. If the real thing carries on calmly, as the setting Sun does, then the model has stopped working some way **before** that place, and its large values near it are not to be trusted. Then find out what was assumed. Here it was a flat Earth.

**Answer:** (a) 41.81° above the horizon. (b) By the formula 2.00, 5.76, 11.47 and 57.30, and no value at sunset. The first two are good. Over a round Earth the last two are about 10.3 and 26, and the air mass at sunset is about 38.

</details>

## What people get wrong

- **"The tangent of 90° is infinity."** It has no value, and the two sides of 90° go to opposite ends. *How to notice:* work out the function a little before and a little after the place.
- **A period of 360° for the tangent.** It is 180°. *How to notice:* θ and θ + 180° are the same line through the centre. Solving $$\tan\theta = c$$ gives a second angle half a turn on.
- **The cotangent taken as one divided by the tangent, everywhere.** $$\cot 90° = 0$$, while $$\tan 90°$$ has no value. *How to notice:* go back to $$\tfrac{\cos\theta}{\sin\theta}$$.
- **$$\sin^{-1}$$ taken for one divided by the sine.** The key gives an angle. *How to notice:* try 0.5. The key gives 30°, and $$\csc 30°$$ is 2.
- **An equation such as $$\sec x = 0.5$$ "solved".** The secant and the cosecant have no values between −1 and 1. *How to notice:* turn it into $$\cos x = 2$$.
- **The branches joined across an asymptote.** Many plotting programs draw a steep line there. *How to notice:* the function has no value at that place, so no line belongs there.
- **A huge number from a calculator taken for an answer.** In radians a calculator cannot be given 90° exactly, and it answers with something like 16 followed by fifteen more digits. *How to notice:* move the input by a hair and see the answer jump, or change sign.
- **A model trusted right up to its asymptote.** Example 3. *How to notice:* ask what the real thing does where the formula has no value.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Give the value without a calculator, or say that there is none.

- (a) $$\tan 135°$$
- (b) $$\sec 60°$$
- (c) $$\csc 210°$$
- (d) $$\cot 90°$$
- (e) $$\tan 270°$$
- (f) $$\sec 180°$$
- (g) $$\cot 315°$$
- (h) $$\csc 0°$$
- (i) $$\tan\tfrac{2\pi}{3}$$
- (j) $$\sec\tfrac{5\pi}{4}$$

<details class="check" markdown="1">
<summary>Solution</summary>

Find the sine and the cosine of the angle with the reference angle and the quadrant, as in lesson 6.3. Then build the function from them.

| | Angle | sin | cos | Asked |
| --- | --- | --- | --- | --- |
| (a) | 135° | 0.707 | −0.707 | sin by cos: −1 |
| (b) | 60° | | 0.5 | 1 by cos: 2 |
| (c) | 210° | −0.5 | | 1 by sin: −2 |
| (d) | 90° | 1 | 0 | cos by sin: 0 |
| (e) | 270° | −1 | 0 | sin by cos: none |
| (f) | 180° | | −1 | 1 by cos: −1 |
| (g) | 315° | −0.707 | 0.707 | cos by sin: −1 |
| (h) | 0° | 0 | | 1 by sin: none |
| (i) | 120° | 0.866 | −0.5 | sin by cos: $$-\sqrt{3} \approx -1.732$$ |
| (j) | 225° | | −0.707 | 1 by cos: $$-\sqrt{2} \approx -1.414$$ |

**Check.** The tangent and the cotangent must be negative in quadrants two and four: (a), (g) and (i) are. No secant or cosecant may lie between −1 and 1: none does.

**Answer:** (a) −1. (b) 2. (c) −2. (d) 0. (e) None. (f) −1. (g) −1. (h) None. (i) $$-\sqrt{3}$$. (j) $$-\sqrt{2}$$.

</details>

**2.** For each function give the period and all the places where it has no value.

- (a) $$y = \tan 2x$$
- (b) $$y = \sec\tfrac{x}{2}$$
- (c) $$y = \csc(\pi t)$$, with the angle in radians
- (d) $$y = 3 \cot(x - 30°)$$

<details class="check" markdown="1">
<summary>Solution</summary>

Ask how far the variable must go until the bracket has grown by one period of the plain function. Then ask where the bracket is at a place without a value.

(a) The tangent repeats when $$2x$$ has grown by 180°, so the period is 90°. It has no value where $$2x = 90° + k \cdot 180°$$, at $$x = 45° + k \cdot 90°$$.

(b) The secant repeats when $$\tfrac{x}{2}$$ has grown by 360°, so the period is 720°. It has no value where $$\tfrac{x}{2} = 90° + k \cdot 180°$$, at $$x = 180° + k \cdot 360°$$.

(c) The cosecant repeats when $$\pi t$$ has grown by 2π, so the period is 2. It has no value where $$\pi t = k\pi$$, at every whole number t.

(d) The period is 180°. The cotangent has no value where $$x - 30° = k \cdot 180°$$, at $$x = 30° + k \cdot 180°$$. The factor 3 changes neither.

**Check.** For the tangent and the cotangent two neighbouring asymptotes are one period apart: 90° in (a) and 180° in (d). For the secant and the cosecant they are half a period apart: 360° in (b) and 1 in (c).

**Answer:** (a) 90°, and $$45° + k \cdot 90°$$. (b) 720°, and $$180° + k \cdot 360°$$. (c) 2, and every whole number. (d) 180°, and $$30° + k \cdot 180°$$.

</details>

**3.** One value gives the others.

- (a) $$\tan\theta = -0.75$$, and θ lies in quadrant two. Find $$\sec\theta$$, $$\cos\theta$$, $$\sin\theta$$, $$\cot\theta$$ and $$\csc\theta$$.
- (b) $$\sec\theta = 3$$, and $$\sin\theta$$ is negative. Find $$\tan\theta$$ and $$\sin\theta$$.
- (c) $$\csc\theta = 0.8$$. Find $$\sin\theta$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sec^2\theta = 1 + 0.75^2 = 1.5625$$, so the secant is 1.25 or −1.25. In quadrant two the cosine is negative: $$\sec\theta = -1.25$$ and $$\cos\theta = -0.8$$. Then $$\sin\theta = \tan\theta \cdot \cos\theta = (-0.75)(-0.8) = 0.6$$. The other two are reciprocals: $$\cot\theta = \tfrac{1}{-0.75} = -1.333$$ and $$\csc\theta = \tfrac{1}{0.6} = 1.667$$.

(b) $$\tan^2\theta = \sec^2\theta - 1 = 8$$. The cosine is $$\tfrac{1}{3}$$, positive, and the sine is negative: that is quadrant four, where the tangent is negative. So $$\tan\theta = -\sqrt{8} = -2.828$$ and $$\sin\theta = \tan\theta \cdot \cos\theta = -0.943$$.

(c) This cannot be done. The sine would be $$\tfrac{1}{0.8} = 1.25$$, and no sine is larger than 1.

**Check.** (a) $$0.6^2 + 0.8^2 = 1$$. (b) $$0.943^2 + 0.333^2 = 0.889 + 0.111 = 1$$.

**Answer:** (a) sec θ = −1.25, cos θ = −0.8, sin θ = 0.6, cot θ = −1.333 and csc θ = 1.667. (b) tan θ = −2.828 and sin θ = −0.943. (c) There is no such angle.

</details>

**4.** The picture shows part of a stretched tangent $$y = A \tan(\omega t)$$.

{% include figure.html name="tan-read" caption="A stretched tangent with two of its asymptotes and two marked points." %}

- (a) Find A and ω.
- (b) Where are the next asymptote and the next zero to the right of the picture?
- (c) What are $$y(1.5)$$ and $$y(3)$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The asymptotes at −2 and 2 are one period apart, so $$T = 4$$ and $$\omega = \tfrac{\pi}{T} = \tfrac{\pi}{4}$$. Halfway between the zero and the asymptote, at $$t = 1$$, the plain tangent is 1 and the graph is at 3. So $$A = 3$$:

$$y = 3 \tan\frac{\pi t}{4}$$

(b) One period on: the next asymptote is at $$t = 6$$ and the next zero at $$t = 4$$.

(c) $$y(1.5) = 3 \tan 67.5° = 7.24$$ and $$y(3) = 3 \tan 135° = -3$$.

**Check.** At $$t = 2$$ the bracket is $$\tfrac{\pi}{2}$$, where the tangent has no value. And $$y(3)$$ must equal $$y(-1)$$, one period back, which the odd symmetry gives as $$-y(1) = -3$$.

**Answer:** (a) $$A = 3$$ and $$\omega = \tfrac{\pi}{4}$$. (b) The asymptote at t = 6 and the zero at t = 4. (c) 7.24 and −3.

</details>

**5.** Find every angle from 0° up to 360°, not counting 360° itself.

- (a) $$\sec x = 2$$
- (b) $$\csc x = -2$$
- (c) $$\cot x = 1$$
- (d) $$\sec x = 0.5$$
- (e) $$\tan x = 0$$
- (f) $$\cot x = 0$$

<details class="check" markdown="1">
<summary>Solution</summary>

Turn each one into a statement about the sine and the cosine, and read the angles from the unit circle.

(a) $$\cos x = \tfrac{1}{2}$$: 60° and 300°.

(b) $$\sin x = -\tfrac{1}{2}$$: 210° and 330°.

(c) The cosine equals the sine, with the same sign: 45° and 225°.

(d) $$\cos x = 2$$: no angle.

(e) $$\sin x = 0$$: 0° and 180°.

(f) $$\cos x = 0$$: 90° and 270°.

**Check.** In (c), (e) and (f) the two answers are 180° apart, one period of the tangent and the cotangent. In (a) the two answers are mirror images in the x-axis, as two angles with the same cosine must be.

**Answer:** (a) 60° and 300°. (b) 210° and 330°. (c) 45° and 225°. (d) None. (e) 0° and 180°. (f) 90° and 270°.

</details>

### In the wild

**6.** On a flat sundial the shadow of the slanted edge falls along the noon line at noon by the Sun. When h hours have passed since then, the shadow makes the angle A with the noon line, and

$$\tan A = \sin(\text{latitude}) \cdot \tan(15° \cdot h)$$

The 15° are what the Sun moves in an hour. You are making a dial for a garden at the latitude 52°.

- (a) Find the angles of the lines for 1, 2 and 3 in the afternoon.
- (b) Find them for 4 and 5.
- (c) What does the formula say for 6 in the evening, and where does that line go?
- (d) For 7 in the evening the calculator gives a negative angle. Where is the line?

<details class="check" markdown="1">
<summary>Solution</summary>

$$\sin 52° = 0.7880$$. Multiply the tangent of the Sun's angle by it, and go back to the angle with the calculator.

| h | 15° · h | Its tangent | tan A | A |
| --- | --- | --- | --- | --- |
| 1 | 15° | 0.2679 | 0.2111 | 11.92° |
| 2 | 30° | 0.5774 | 0.4550 | 24.46° |
| 3 | 45° | 1.0000 | 0.7880 | 38.24° |
| 4 | 60° | 1.7321 | 1.3649 | 53.77° |
| 5 | 75° | 3.7321 | 2.9409 | 71.22° |

(c) At 6 the Sun's angle is 90°, and its tangent has no value. As the time comes up to 6, $$\tan A$$ grows beyond every bound, and that happens when A comes up to 90°. So the line for 6 is at right angles to the noon line. The latitude has dropped out: this is so on every such dial.

(d) At 7 the Sun's angle is 105°, with the tangent −3.7321. So $$\tan A = -2.9409$$, and the calculator gives −71.22°. An angle and the angle half a turn on have the same tangent, so $$-71.22° + 180° = 108.78°$$ fits as well. The shadow moves on steadily past the line for 6 at 90°, so the line for 7 is at 108.78°.

**Check.** The gaps between the lines are 11.92°, 12.54°, 13.78°, 15.53° and 17.45°. They grow steadily, as they should for a shadow that speeds up towards the evening. The lines for 5 and for 7 lie evenly on both sides of the line for 6: $$90° - 71.22° = 108.78° - 90°$$.

**Answer:** (a) 11.92°, 24.46° and 38.24°. (b) 53.77° and 71.22°. (c) No value. The line is at 90° to the noon line. (d) At 108.78°.

</details>

**7.** A map of the world on a rectangle draws every circle of latitude as long as the equator.

- (a) On a globe of radius R the circle at the latitude φ has the radius $$R \cos\varphi$$. By which factor does the map stretch it from east to west? Give the factor for 30°, 60° and 72°.
- (b) Mercator's map stretches every small region from north to south by the same factor, so that shapes stay right. By which factor does it enlarge areas at 72°, in the middle of Greenland, and at 15°?
- (c) Greenland has 2.17 million km², and Africa has 30.4 million km². Africa lies on both sides of the equator. As a rough figure take 15° for all of it. Compare the two on the map and in truth.
- (d) At which latitude is everything drawn three times as wide as it is?
- (e) Why has such a map no pole?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The equator is $$2\pi R$$ long, and the circle at the latitude φ is $$2\pi R \cos\varphi$$ long. The map draws both with the same length, so it stretches the circle by

$$\frac{2\pi R}{2\pi R \cos\varphi} = \sec\varphi$$

That is 1.155 at 30°, 2 at 60° and 3.236 at 72°.

(b) Both directions are stretched by $$\sec\varphi$$, so areas grow by $$\sec^2\varphi$$: by 10.47 at 72° and by 1.07 at 15°.

(c) On the map Greenland takes the room of $$2.17 \cdot 10.47 = 22.7$$ million km² at the scale of the equator, and Africa that of $$30.4 \cdot 1.07 = 32.5$$. Greenland looks 0.70 times as large as Africa. In truth Africa is $$\tfrac{30.4}{2.17} = 14$$ times as large as Greenland.

(d) $$\sec\varphi = 3$$ means $$\cos\varphi = 0.3333$$, and $$\varphi = 70.53°$$.

(e) $$\sec 90°$$ has no value. The pole is a single point, and the map would have to stretch it into a line as long as the equator. And the pole would lie endlessly far up the page. To see it, take the strip of the globe that begins at the small angle ε from the pole and ends at half that angle, with ε in radians. It is $$\tfrac{\varepsilon}{2} \cdot R$$ wide. By Step 2 it is stretched by about $$\tfrac{1}{\varepsilon}$$ at its lower edge and by more above that, so on the map it is about half of R tall, or more. The next strip, down to a quarter of the angle, is half as wide and stretched twice as much. It adds as much again. There are endlessly many such strips below the pole, and none of them adds less.

**Check.** At the equator the factor must be 1, and $$\sec 0° = 1$$. At 60° the circle of latitude is half as long as the equator, because $$\cos 60° = 0.5$$, so the factor 2 is right.

**Answer:** (a) sec φ, which is 1.155, 2 and 3.236. (b) 10.47 and 1.07. (c) On the map Greenland looks 0.70 times as large as Africa. In truth Africa is 14 times as large. (d) 70.53°. (e) The secant of 90° has no value.

</details>

**8.** An aircraft flies 11 km above level ground. A radar on the ground sees it at the angle ε above the horizon.

- (a) Show that the aircraft is $$11 \csc\varepsilon$$ km from the radar and $$11 \cot\varepsilon$$ km away along the ground. Work both out for 30°, 10° and 3°.
- (b) A radio signal gets weaker with the square of the distance. How many times as much power must the radar send towards 10° as towards 30°, so that it reaches aircraft at this height with the same strength?
- (c) Antennas with such a pattern are called "cosecant squared". Why?
- (d) At ε = 1° the formula puts the aircraft 630 km away. Problem 11 of lesson 6.2 found that from the height h the horizon is about $$\sqrt{2Rh}$$ away, with R = 6,371 km. What is wrong with the 630 km?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The aircraft, the point on the ground below it and the radar make a right triangle with the angle ε at the radar. The height 11 km is the side across. The distance d to the aircraft is the hypotenuse, and the distance g along the ground is the side next to the angle.

$$\begin{aligned} \sin\varepsilon &= \frac{11}{d} \quad\text{so}\quad d = \frac{11}{\sin\varepsilon} = 11 \csc\varepsilon \\[6pt] \tan\varepsilon &= \frac{11}{g} \quad\text{so}\quad g = \frac{11}{\tan\varepsilon} = 11 \cot\varepsilon \end{aligned}$$

| ε | 30° | 10° | 3° |
| --- | --- | --- | --- |
| To the aircraft, km | 22.0 | 63.35 | 210.2 |
| Along the ground, km | 19.05 | 62.38 | 209.9 |

(b) The distance is $$\tfrac{63.35}{22.0} = 2.88$$ times as large, so the power must be $$2.88^2 = 8.29$$ times as large.

(c) The power needed goes with the square of the distance, and the distance is $$11 \csc\varepsilon$$. So the power must follow $$\csc^2\varepsilon$$.

(d) The triangle of (a) stands on flat ground. From 11 km up the horizon is $$\sqrt{2 \cdot 6{,}371 \cdot 11} = 374$$ km away. An aircraft at that height is below the horizon of the radar long before it is 630 km away. As in Example 3, the cosecant has run away because the Earth is round.

**Check.** Pythagoras at 30°: $$\sqrt{19.05^2 + 11^2} = 22.0$$. At a small angle the two distances must nearly agree, and at 3° they are 210.2 km and 209.9 km.

**Answer:** (a) 22.0, 63.35 and 210.2 km to the aircraft, and 19.05, 62.38 and 209.9 km along the ground. (b) 8.29 times. (c) The power must follow the square of the distance, which is 11 csc ε. (d) The ground was taken as flat. At this height an aircraft is out of sight beyond about 374 km.

</details>

**9.** A road curve of radius r is tilted sideways by the angle θ, so that a car at the speed v goes round it without any help from the grip of its tyres. Physics gives

$$\tan\theta = \frac{v^2}{g\,r} \qquad \text{with } g = 9.81 \text{ m/s}^2$$

- (a) Find the tilt for a curve of radius 120 m and a speed of 80 km/h.
- (b) Find it for 160 km/h. Is it double?
- (c) A test track is tilted by 40° in a curve of radius 150 m. For which speed is it made?
- (d) Is there a tilt for every speed? Is there a speed for the tilt 90°?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$v = \tfrac{80}{3.6} = 22.22$$ m/s.

$$\begin{aligned} &\tan\theta = \frac{22.22^2}{9.81 \cdot 120} = \frac{493.8}{1177.2} = 0.4195 \\[4pt] &\theta = 22.76° \end{aligned}$$

(b) Twice the speed makes $$v^2$$ four times as large: $$\tan\theta = 1.678$$ and $$\theta = 59.21°$$. That is 2.6 times the angle, not double. The tangent of an angle does not grow in step with the angle.

(c) $$v^2 = g\,r \tan\theta = 9.81 \cdot 150 \cdot 0.8391 = 1234.7$$, so $$v = 35.14$$ m/s, which is 126.5 km/h.

(d) Between 0° and 90° the tangent takes every positive value. So every speed has its tilt, and the faster the car, the nearer the tilt is to 90°. But $$\tan 90°$$ has no value: no speed makes an upright wall the right tilt. A tilt of 89° on the test track of (c) already belongs to 1,045 km/h.

**Check.** The units: $$v^2$$ is in m²/s², and $$g\,r$$ is in m/s² times m. The fraction has no unit, as a tangent must. The tilt grows with the speed and falls with the radius, as it should.

**Answer:** (a) 22.76°. (b) 59.21°, which is not double. (c) 126.5 km/h. (d) Every speed has a tilt below 90°, and no speed has the tilt 90°.

</details>

**10.** A glider has the glide ratio 40. In still air it moves 40 m forward for every metre that it sinks.

- (a) Which of the six functions of its glide angle, the angle of its path below the horizontal, is the glide ratio?
- (b) Find the glide angle.
- (c) How far does the glider get from 1,200 m above the ground?
- (d) The glider is 600 m above the floor of a valley. A ridge 10 km ahead rises 300 m above the same floor. Does the glider get over it? Does a hang glider with the glide ratio 15?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Seen from the glide angle γ, the way forward is the side next to the angle and the height lost is the side across. Next to by across is the cotangent: $$\cot\gamma = 40$$.

(b) $$\tan\gamma = \tfrac{1}{40} = 0.025$$, and the calculator gives $$\gamma = 1.43°$$.

(c) $$1{,}200 \cdot 40 = 48{,}000$$ m, which is 48 km.

(d) Over 10 km the glider sinks by $$\tfrac{10{,}000}{40} = 250$$ m. It reaches the ridge 350 m above the floor, 50 m above the ridge. The hang glider would have to sink by $$\tfrac{10{,}000}{15} = 667$$ m and has only 600 m. It is on the ground after $$600 \cdot 15 = 9{,}000$$ m.

**Check.** For a small angle the rule of Step 2 gives $$\cot\gamma \approx \tfrac{57.3}{\gamma}$$, and $$\tfrac{57.3}{1.43} = 40.1$$.

**Answer:** (a) The cotangent. (b) 1.43°. (c) 48 km. (d) The glider gets over with 50 m to spare. The hang glider is on the ground after 9 km.

</details>

### Stretch

**11.** Find the mistake. A solution reads: "Solve $$\cot x = 0$$. The cotangent is $$\tfrac{1}{\tan x}$$, and one divided by a number is never 0. So the equation has no solution."

- (a) What is wrong?
- (b) Solve the equation.
- (c) For which angles is $$\tan x \cdot \cot x = 1$$ true?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The cotangent equals $$\tfrac{1}{\tan x}$$ only where the tangent has a value and is not 0. The solutions of this equation lie exactly where the tangent has **no** value, so the rewriting has thrown them away before the search began.

(b) With $$\cot x = \tfrac{\cos x}{\sin x}$$ the cotangent is 0 where the cosine is 0: at $$x = 90° + k \cdot 180°$$.

(c) Wherever both have a value. The tangent has none at $$90° + k \cdot 180°$$ and the cotangent has none at $$k \cdot 180°$$. So the statement is true for every angle that is not a multiple of 90°.

**Check.** $$\cot 90° = \tfrac{\cos 90°}{\sin 90°} = \tfrac{0}{1} = 0$$. In the picture of Step 6 a line straight up meets the upper wall in its middle.

**Answer:** (a) One divided by the tangent is not the cotangent where the tangent has no value. (b) $$x = 90° + k \cdot 180°$$. (c) For every angle that is not a multiple of 90°.

</details>

**12.** Without air a ball that leaves the hand at the speed v and at the angle θ above the horizontal follows the path

$$y = x \tan\theta - \frac{g\,x^2}{2v^2} \sec^2\theta \qquad \text{with } g = 9.81 \text{ m/s}^2$$

Here x is the distance forward and y the height above the hand, both in metres. A basketball player lets go of the ball 2.10 m above the floor. The hoop is 3.05 m above the floor and 4.20 m ahead. The ball leaves the hand at 7.3 m/s.

- (a) Replace $$\sec^2\theta$$ by $$1 + \tan^2\theta$$, and write down the equation for $$T = \tan\theta$$ that sends the ball through the hoop.
- (b) Solve it. At which angles can the player throw?
- (c) What happens at 7.0 m/s?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The hoop is at $$x = 4.20$$ and $$y = 3.05 - 2.10 = 0.95$$. The fixed factor is

$$\frac{g\,x^2}{2v^2} = \frac{9.81 \cdot 4.20^2}{2 \cdot 7.3^2} = \frac{173.05}{106.58} = 1.6236$$

So $$0.95 = 4.2\,T - 1.6236\,(1 + T^2)$$, and in order:

$$1.6236\,T^2 - 4.2\,T + 2.5736 = 0$$

(b) By the formula for quadratic equations of Stage 1,

$$\begin{aligned} T &= \frac{4.2 \pm \sqrt{4.2^2 - 4 \cdot 1.6236 \cdot 2.5736}}{2 \cdot 1.6236} \\[4pt] &= \frac{4.2 \pm \sqrt{0.926}}{3.2472} \\[4pt] &= \frac{4.2 \pm 0.962}{3.2472} \end{aligned}$$

That gives $$T = 1.5897$$ or $$T = 0.9972$$, and the calculator turns these tangents into 57.83° and 44.92°. There are two throws: a steep one and a flat one.

(c) Now the factor is $$\tfrac{173.05}{98} = 1.7658$$, and under the root stands $$4.2^2 - 4 \cdot 1.7658 \cdot 2.7158 = -1.54$$. A negative number has no square root, so no angle sends the ball through the hoop. It is too slow.

**Check.** Put $$T = 0.9972$$ back into the path: $$4.2 \cdot 0.9972 - 1.6236 \cdot (1 + 0.9972^2) = 4.188 - 3.238 = 0.95$$.

**Answer:** (a) $$1.6236\,T^2 - 4.2\,T + 2.5736 = 0$$. (b) T = 1.5897 or 0.9972, which is 57.83° or 44.92°. (c) No angle is enough.

</details>

**13.** Back to the lighthouse of the opening, 2 km off the coast. Its lamp turns by ω = 0.2618 radians a second. How fast is the spot? Let the beam stand at the angle θ, and let it turn on by a very small angle h, in radians.

{% include figure.html name="tan-speed" caption="The beam before and after a small turn by the angle h. The end of the beam swings sideways by s, and the spot moves along the coast by w." %}

- (a) The far end of the beam is $$2 \sec\theta$$ from the lamp. How far does it swing sideways, at right angles to the beam? Lesson 6.1 has the rule.
- (b) Explain why the step s and the coast make the angle θ. Then show that the spot moves by $$w = 2 \sec^2\theta \cdot h$$ along the coast.
- (c) So the speed of the spot is $$2\,\omega \sec^2\theta$$. Work it out for 0° and for 60°, and compare it with the table of the opening.
- (d) From which place on does this formula give a speed above that of light, which covers 299,792 km in a second? Has a law of physics been broken?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) An arc is the radius times the angle in radians. The radius is the length of the beam, so $$s = 2 \sec\theta \cdot h$$. For a very small turn this short arc is as good as straight.

(b) Look at the small triangle with the sides s and w. The beam makes the angle θ with the line from the lamp to P. The step s is at right angles to the beam, and the coast is at right angles to that line. Two lines that are each turned by a quarter turn keep their angle, so the step and the coast make the angle θ as well. For a very small turn the two beams are as good as parallel, so the step meets the second beam at a right angle too. Then s is the side next to the angle θ, and w is the hypotenuse. So $$\cos\theta = \tfrac{s}{w}$$, and

$$w = \frac{s}{\cos\theta} = s \sec\theta = 2 \sec^2\theta \cdot h$$

(c) The turn h takes the time $$\tfrac{h}{\omega}$$, so the speed is $$w \div \tfrac{h}{\omega} = 2\,\omega \sec^2\theta$$. At 0° that is $$2 \cdot 0.2618 \cdot 1 = 0.524$$ km/s. At 60° the secant is 2, and the speed is $$2 \cdot 0.2618 \cdot 4 = 2.094$$ km/s. The table agrees: in its first second the spot covered 0.536 km, a little more than 0.524 km because it was already speeding up.

(d) $$2 \cdot 0.2618 \cdot \sec^2\theta = 299{,}792$$ gives $$\sec^2\theta = 572{,}560$$ and $$\sec\theta = 756.7$$. Then $$\tan\theta = \sqrt{\sec^2\theta - 1} = 756.7$$ as well, and the spot is $$2 \cdot 756.7 = 1{,}513$$ km from P. The angle is 89.924°. So says the formula. But do not trust it there. It puts the spot where the lamp points, as if the light arrived at once. For 1,513 km the light needs 0.005 s, and in just that time the lamp turns the last 0.076° to 90°. With the travel time counted, the spot that runs away from P comes close to the speed of light and never passes it. It is the lesson of Example 3 again: near its asymptote the model has left something out. On the other side of P, where the spot comes racing back, it really is faster than light for a while. No law is broken there either, because nothing travels along the coast. Each flash of light goes from the lamp to a cliff at the speed of light. The spot is a row of arrivals at different places, and not a thing that moves.

**Check.** The speed at 60° must be $$\sec^2 60° = 4$$ times the speed at 0°, and $$\tfrac{2.094}{0.524} = 4.0$$. A direct test near 60°: from 3.9 s to 4.1 s the beam goes from 58.5° to 61.5°, and the spot from 3.264 km to 3.684 km. That is 0.420 km in 0.2 s, or 2.10 km/s.

**Answer:** (a) $$s = 2 \sec\theta \cdot h$$. (b) As shown. (c) 0.524 km/s and 2.094 km/s. (d) About 1,513 km from P, at 89.924°. No law is broken.

</details>

## In a paper

J. Kannala and S. S. Brandt, "A Generic Camera Model and Calibration Method for Conventional, Wide-Angle, and Fish-Eye Lenses", IEEE Transactions on Pattern Analysis and Machine Intelligence, volume 28, 2006, pages 1335 to 1340.

A program that measures the world through a camera, in a robot or a car or a phone, has to know which direction each point of the picture stands for. The simplest camera is a box with a pinhole. A ray of light that comes in at the angle θ to the axis of the camera goes straight through the hole and lands on the back wall, at the distance f behind the hole. It is the lighthouse run backwards, and the paper writes it down as its first formula:

> The perspective projection of a pinhole camera can be described by the following formula
>
> r = f tan θ
>
> where θ is the angle between the principal axis and the incoming ray, r is the distance between the image point and the principal point and f is the focal length.

The principal axis is the line straight out of the camera, and the principal point is where that line meets the picture. Take a small camera with f = 4 mm.

| θ | 10° | 30° | 45° | 60° | 80° | 89° | 90° |
| --- | --- | --- | --- | --- | --- | --- | --- |
| r = f tan θ, in mm | 0.71 | 2.31 | 4.00 | 6.93 | 22.69 | 229.2 | none |

A ray from 80° off the axis lands 23 mm from the middle, far outside a sensor that is a few millimetres across. A ray from 90° never lands. The authors say so in their introduction:

> Moreover, it is impossible to project the hemispherical field of view on a finite image plane by a perspective projection so fish-eye lenses are designed to obey some other projection model.

That is Step 2 of this lesson in the words of people who build cameras. A fish-eye lens sees the whole half of the world in front of it, so it cannot follow the tangent. The paper lists what such lenses follow instead, and says: "Perhaps the most common model is the equidistance projection". That one is

$$r = f\,\theta \qquad \text{with } \theta \text{ in radians}$$

The distance in the picture grows evenly with the angle, like the arc in lesson 6.1.

| θ | 10° | 30° | 45° | 60° | 80° | 89° | 90° |
| --- | --- | --- | --- | --- | --- | --- | --- |
| r = f tan θ, in mm | 0.71 | 2.31 | 4.00 | 6.93 | 22.69 | 229.2 | none |
| r = f θ, in mm | 0.70 | 2.09 | 3.14 | 4.19 | 5.59 | 6.21 | 6.28 |

Near the axis the two agree: at 10° they differ by 1%. Further out the fish-eye squeezes half the world into a disc of radius 6.28 mm, where the pinhole would need an endless wall.

{% include figure.html name="tan-camera" caption="A pinhole camera seen from the side. Rays from 20°, 40° and 60° off the axis land further and further from the middle of the back wall. A ray from 85° would land eleven times the depth of the camera away." %}

Real lenses follow neither rule exactly. So the authors fit a sum of odd powers of the angle,

$$r(\theta) = k_1\theta + k_2\theta^3 + k_3\theta^5 + \dots$$

and find the numbers k from photographs of a known pattern. They leave out the even powers because, in their words, "we may extend r onto the negative side as an odd function". Step 3 found that the tangent is odd, and every odd power is odd too. Stage 11 will show that the tangent itself can be written in this way, as $$\theta + \tfrac{1}{3}\theta^3 + \tfrac{2}{15}\theta^5 + \dots$$ At 0.5 rad the first two terms give 0.5417 and the first three give 0.5458, against $$\tan 0.5 = 0.5463$$. So for angles that are not too wide even the pinhole camera fits into the authors' family.

## In code

Optional. Nothing later depends on it.

```python
"""Tangent and its relatives: what a program does at 90 degrees."""
import math


def sec(x):
    """One divided by the cosine. x in radians."""
    return 1 / math.cos(x)


def csc(x):
    """One divided by the sine. x in radians."""
    return 1 / math.sin(x)


def cot(x):
    """Cosine by sine, so that cot(pi/2) is 0. x in radians."""
    return math.cos(x) / math.sin(x)


def spot(t, distance=2.0, turn=24.0):
    """Where the lighthouse spot is on the coast, in km from P."""
    return distance * math.tan(2 * math.pi * t / turn)


if __name__ == "__main__":
    for t in (0, 1, 3, 5, 5.99, 6, 6.01, 7):
        print(f"{t:5.2f} {spot(t):24.3f}")
    print(f"{sec(math.pi / 3):.3f} {csc(math.pi / 6):.3f}")
    print(f"{cot(math.pi / 2):.3f}")
```

```text
 0.00                    0.000
 1.00                    0.536
 3.00                    2.000
 5.00                    7.464
 5.99                  763.942
 6.00    32662478706390740.000
 6.01                 -763.942
 7.00                   -7.464
2.000 2.000
0.000
```

After 6 seconds there is no spot, and still the program prints a position: 32,662,478,706,390,740 km, which is some 3,500 light years. The computer cannot store $$\tfrac{\pi}{2}$$ exactly. The number that it stores is too small by about $$6 \cdot 10^{-17}$$, so the tangent comes out huge and positive instead of missing. By the rule of Step 2 it is one divided by that tiny error, $$1.6 \cdot 10^{16}$$, times the 2 km. A program gives no warning at an asymptote. It gives a large number, and the sign of that number is an accident of rounding.

**Your turn.** Write `air_mass(z)` for the level layer and `air_mass_round(z)` with the formula of Kasten and Young from Example 3, both with z in degrees. Print them for 0°, 60°, 80°, 85°, 89° and 90°. What does the first one do at 90°?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def air_mass(z):
    """Air mass over flat ground. z in degrees from the vertical."""
    return sec(math.radians(z))


def air_mass_round(z):
    """Air mass over a round Earth, after Kasten and Young (1989)."""
    extra = 0.50572 * (96.07995 - z) ** -1.6364
    return 1 / (math.cos(math.radians(z)) + extra)


for z in (0, 60, 80, 85, 89, 90):
    print(f"{z:2d} {air_mass(z):22.2f} {air_mass_round(z):6.2f}")
```

```text
 0                   1.00   1.00
60                   2.00   1.99
80                   5.76   5.59
85                  11.47  10.31
89                  57.30  26.31
90   16331239353195370.00  37.92
```

At 90° the first function prints a number with seventeen digits and no complaint. Code that divides by a cosine or a sine should test first whether that number is close to 0, and say so if it is.

</details>
