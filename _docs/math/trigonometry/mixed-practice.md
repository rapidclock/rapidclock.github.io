---
title: "Stage 6 Mixed Practice"
description: "Twenty-four problems from the whole stage on trigonometry, in no order and without labels, each with a complete solution. You practise seeing what a question holds: a right triangle or some other triangle, one angle or a whole family of them, a wave, an arrow, a curve with a clock, or an angle so small that the sine is the angle."
kind: practice
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/trigonometry/small-angles/
next:
  - /math/trigonometry/paper-lab/
---

In the lessons of this stage the title told you which tool to take. A lesson on the law of cosines asks for the law of cosines. At work, a question arrives as a roof, a pipe, a hum in a workshop or a line in a manual, and nothing says whether it holds a right triangle, a wave, a vector or an equation with many solutions. Seeing that is a skill of its own, and it is trained only by problems that do not announce their kind.

This page has twenty-four problems from all fourteen lessons, in no order. Some also need the conic sections of Stage 5.

## How to work

The four moves stay the same, in writing:

1. **Asked.** What exactly is wanted: a length, an angle, every angle that fits, a time, a formula, a proof, a decision?
2. **Plan.** What kind of thing is this? A triangle, something that turns or repeats, something with a size and a direction, a curve, a small angle? Then the finer question of that kind. For a triangle: is there a right angle, and which three parts are known? For an equation: one solution, or all of them? For two waves: do they have the same period? For an angle: degrees or radians?
3. **Work.** One line per step.
4. **Close.** Test the answer in a second way, ask whether its size is believable, and write it as a sentence.

Every solution opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read it even where you were right.

The problems are not tidy. Some answers are "never", "no such angle" or "that cannot be decided", and three ask you to find somebody else's mistake.

Do them in two sittings of twelve. Keep a calculator at hand, and set it to degrees or to radians on purpose each time.

## Problems 1 to 12

**1.** The platter of a hard disk turns 7,200 times a minute. Data is read from tracks that lie between 20 mm and 46 mm from the centre.

- (a) What is the angular speed, in radians a second?
- (b) How fast does the outermost track pass under the reading head? And the innermost?
- (c) When the head has reached the right track, it must wait until the data comes round. How long is that wait at most, and on average?
- (d) Suppose every track held the same number of bits on each millimetre of its length. How many times as many bits would the outermost track hold as the innermost?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Turns a minute" is an angular speed in disguise. Once it is in radians a second, every speed on the platter is the radius times that number, because an arc is the radius times the angle.

(a) The platter makes $$\tfrac{7200}{60} = 120$$ turns a second, and each turn is 2π radians: $$\omega = 120 \cdot 2\pi = 754$$ rad/s.

(b) Outermost: $$0.046 \cdot 754 = 34.7$$ m/s. That is about 125 km/h. Innermost: $$0.020 \cdot 754 = 15.1$$ m/s.

(c) One turn takes $$\tfrac{1}{120}$$ s, which is 8.33 ms. That is the longest wait. On average the data is half a turn away: 4.17 ms.

(d) The length of a track is 2π times its radius, so the lengths stand in the ratio of the radii: $$\tfrac{46}{20} = 2.3$$.

**Check.** The speeds in (b) must stand in the same ratio as the radii: $$\tfrac{34.7}{15.1} = 2.30$$.

**Answer:** (a) 754 rad/s. (b) 34.7 m/s and 15.1 m/s. (c) At most 8.33 ms, on average 4.17 ms. (d) 2.3 times as many.

</details>

**2.** An angle θ has $$\sin\theta = -\tfrac{5}{13}$$, and its tangent is positive.

- (a) In which quadrant does θ lie?
- (b) Find $$\cos\theta$$ and $$\tan\theta$$.
- (c) Find $$\sin 2\theta$$ and $$\cos 2\theta$$. In which quadrant does 2θ lie?
- (d) Find θ between 0° and 360°.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One value and one sign. The two signs together name the quadrant. The Pythagorean identity gives the size of the cosine, and the quadrant gives its sign. After that the double-angle formulas need no angle at all.

(a) The sine is negative in quadrants III and IV. The tangent is positive in quadrants I and III. So θ lies in quadrant III.

(b) $$\cos^2\theta = 1 - \tfrac{25}{169} = \tfrac{144}{169}$$. In quadrant III the cosine is negative: $$\cos\theta = -\tfrac{12}{13}$$. Then $$\tan\theta = \tfrac{-5/13}{-12/13} = \tfrac{5}{12}$$.

(c) Double angles:

$$\begin{aligned} \sin 2\theta &= 2\,\sin\theta\,\cos\theta = 2 \cdot \left(-\tfrac{5}{13}\right) \cdot \left(-\tfrac{12}{13}\right) = \tfrac{120}{169} \\[4pt] \cos 2\theta &= \cos^2\theta - \sin^2\theta = \tfrac{144}{169} - \tfrac{25}{169} = \tfrac{119}{169} \end{aligned}$$

Both are positive, so 2θ lies in quadrant I, after whole turns are taken away.

(d) The angle in the first quadrant with the sine $$\tfrac{5}{13}$$ is 22.62°. In quadrant III that makes $$\theta = 180° + 22.62° = 202.62°$$.

**Check.** Twice 202.62° is 405.24°, which is one whole turn and 45.24°. That is in quadrant I, as (c) said, and $$\tan 45.24° = 1.0084 = \tfrac{120}{119}$$. The calculator's own answer to $$\arcsin\left(-\tfrac{5}{13}\right)$$ is −22.62°. That angle lies in quadrant IV, where the tangent is negative. It is the wrong one here.

**Answer:** (a) Quadrant III. (b) $$\cos\theta = -\tfrac{12}{13}$$ and $$\tan\theta = \tfrac{5}{12}$$. (c) $$\tfrac{120}{169}$$ and $$\tfrac{119}{169}$$. Quadrant I. (d) 202.62°.

</details>

**3.** A roof truss has two rafters of 5.2 m and 3.9 m. They meet at the ridge at an angle of 105°. A tie beam joins their lower ends.

{% include figure.html name="mix6-truss" caption="A roof truss with rafters of 5.2 m and 3.9 m and an angle of 105° at the ridge." %}

- (a) How long is the tie beam?
- (b) What pitch does each side of the roof have? The pitch is the angle between a rafter and the tie beam.
- (c) How high is the ridge above the tie beam?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** No right angle is given. Two sides and the angle between them are known, and that is the case for the law of cosines. Once the third side is there, the law of sines gives the other angles. They are both acute, because the largest angle of the triangle is already known, so the arcsine cannot mislead.

(a) With $$\cos 105° = -0.25882$$:

$$\begin{aligned} c^2 &= 5.2^2 + 3.9^2 - 2 \cdot 5.2 \cdot 3.9 \cdot \cos 105° \\[4pt] &= 27.04 + 15.21 + 10.50 = 52.75 \end{aligned}$$

So $$c = \sqrt{52.75} = 7.263$$ m, or 7.26 m.

(b) The angle A at the foot of the long rafter lies opposite the short rafter. With $$\sin 105° = 0.96593$$,

$$\sin A = \frac{3.9 \cdot 0.96593}{7.2628} = 0.51869$$

and A = 31.2°. The angle at the foot of the short rafter is $$180° - 105° - 31.2° = 43.8°$$. The long side of the roof is the flatter one.

(c) The height stands at a right angle to the tie beam, so it makes a right triangle with the long rafter: $$5.2 \cdot \sin 31.24° = 2.70$$ m.

**Check.** The tie beam lies opposite the largest angle, so it must be the longest side: 7.26 m is more than 5.2 m, and less than the two rafters together. The height from the other side is $$3.9 \cdot \sin 43.76° = 2.70$$ m, the same.

**Answer:** (a) 7.26 m. (b) 31.2° on the long side and 43.8° on the short side. (c) 2.70 m.

</details>

**4.** Take the equation $$\sin x + \cos x = c$$.

- (a) For which numbers c does it have a solution?
- (b) Solve it for c = 0.5, with x between 0° and 360°.
- (c) Solve it for c = 1.5.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sine and a cosine of the same angle, added. By lesson 6.11 that is one wave: two arrows of length 1 at a right angle add to an arrow of length $$\sqrt{2}$$, halfway between them.

$$\sin x + \cos x = \sqrt{2}\,\sin(x + 45°)$$

(a) A wave with the amplitude $$\sqrt{2} = 1.414$$ takes every value from −1.414 to 1.414 and no other. So c must lie in that range.

(b) $$\sin(x + 45°) = \tfrac{0.5}{1.41421} = 0.35355$$. The calculator gives 20.70°, and the sine has the partner $$180° - 20.70° = 159.30°$$. So $$x + 45° = 20.70°$$ or $$x + 45° = 159.30°$$, which gives x = −24.30° or x = 114.30°. The first is outside the window. It is not lost, because a whole turn more brings it in: −24.30° + 360° = 335.70°.

(c) 1.5 is larger than 1.414. There is no solution.

**Check.** The solutions −24.30° and 114.30° of (b) add up to 90°. That must be so: swapping the sine and the cosine of an angle changes x into 90° − x and leaves the sum as it is. And $$\sin 114.30° + \cos 114.30° = 0.9114 - 0.4115 = 0.4999$$, which is 0.5 up to the rounding of the angle.

Squaring both sides would also lead to the two angles, but by lesson 6.9 it invents further ones that must be thrown out afterwards. And it would not have shown at a glance that (c) has no solution.

**Answer:** (a) For c from $$-\sqrt{2}$$ to $$\sqrt{2}$$. (b) x = 114.30° or x = 335.70°. (c) No solution.

</details>

**5.** The cone of a loudspeaker moves in and out as a sine wave, 100 times a second, and 1.5 mm to each side of its rest position. At t = 0 it passes the rest position on its way out.

- (a) Write the position x of the cone, in millimetres, as a formula in the time t, in seconds.
- (b) Where is the cone after 1.2 ms?
- (c) For what share of the time is the cone more than 1 mm away from its rest position?
- (d) How fast does the cone move as it passes the rest position?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "So many times a second" is a frequency, and "so far to each side" is an amplitude. A share of the time on a wave is a share of the circle. "How fast" at the crossing is the largest rate of a wave, the amplitude times the angular speed, from lessons 6.4 and 6.14.

(a) The angle grows by 2π in a hundredth of a second: $$x = 1.5\,\sin(200\pi\,t)$$.

(b) The angle is $$200\pi \cdot 0.0012 = 0.754$$ rad, which is 43.2°. So $$x = 1.5 \cdot \sin 43.2° = 1.5 \cdot 0.6845 = 1.03$$ mm.

(c) The cone is more than 1 mm out when the sine is above $$\tfrac{1}{1.5} = 0.6667$$, and more than 1 mm in when it is below −0.6667. The calculator gives $$\arcsin 0.6667 = 41.81°$$. In the first half turn the sine is above 0.6667 from 41.81° to $$180° - 41.81° = 138.19°$$. That is 96.38° out of 180°, and the second half turn repeats it with the other sign. The share is $$\tfrac{96.38}{180} = 0.535$$.

(d) $$1.5 \cdot 200\pi = 942$$ mm/s, which is 0.94 m/s.

**Check.** For (d): in one period of 0.01 s the cone travels four times 1.5 mm, so its average speed is 600 mm/s. The largest speed of a sine wave is $$\tfrac{\pi}{2}$$ times the average, because the mean of half a wave is $$\tfrac{2}{\pi}$$ of its top, as a problem of lesson 6.8 found. And $$600 \cdot 1.5708 = 942$$. For (c): more than half of the time is spent in the outer third of the travel. A sine wave lingers near its ends, where it is slow.

**Answer:** (a) $$x = 1.5\,\sin(200\pi\,t)$$. (b) 1.03 mm out. (c) 53.5% of the time. (d) 0.94 m/s.

</details>

**6.** Find the mistake. Somebody solves $$\cos x = -0.5$$ for x between 0° and 360°:

> The calculator gives arccos(−0.5) = 120°. The second solution is the mirror image, 180° − 120° = 60°. So x = 60° or x = 120°.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An inverse function hands over one angle. The others come from the symmetry of the function that was inverted, and each function has its own.

| equation | the calculator gives | the partner in one turn |
| --- | --- | --- |
| sin x = c | x | 180° − x |
| cos x = c | x | 360° − x |
| tan x = c | x | x + 180° |

The mistake is the partner. 180° − x is the partner for a sine. Here the function is a cosine, and its partner is $$360° - 120° = 240°$$.

**Check.** $$\cos 60° = +0.5$$, which has the wrong sign, so 60° cannot be right. $$\cos 240° = -0.5$$. On the unit circle the cosine is the x-coordinate. The points with x = −0.5 lie one above the other, at 120° and at 240°.

**Answer:** The partner of a cosine is 360° − x and not 180° − x. The solutions are x = 120° and x = 240°.

</details>

**7.** Sunlight gives a solar panel its full power only when it falls on the panel at a right angle. In general the panel gets the share $$\mathbf{n} \cdot \mathbf{s}$$ of the full power. Here **n** is the unit vector that stands at a right angle on the panel, and **s** is the unit vector that points at the Sun. If the share comes out negative, the Sun is behind the panel and the panel gets nothing.

At noon the Sun stands in the south, 35° above the horizon. Work in the upright plane that runs from north to south, with x pointing south and y pointing up.

- (a) Write **s** in components.
- (b) A panel faces south and is tilted up by 20° from the flat ground. Write **n** and find the share.
- (c) Which tilt gives the full power? Which share does a panel get that lies flat?
- (d) By mistake a panel is tilted by 20° towards the north. Which share does it get?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A share that depends on the angle between two directions is a cosine, and the cosine of the angle between two unit vectors is their dot product, from lesson 6.12. The only work is to write the two arrows in components. A panel that is tilted by an angle has an arrow **n** that leans by the same angle away from straight up.

(a) $$\mathbf{s} = (\cos 35°,\; \sin 35°) = (0.8192,\; 0.5736)$$.

(b) The arrow **n** leans 20° from straight up towards the south: $$\mathbf{n} = (\sin 20°,\; \cos 20°) = (0.3420,\; 0.9397)$$.

$$\begin{aligned} \mathbf{n} \cdot \mathbf{s} &= 0.3420 \cdot 0.8192 + 0.9397 \cdot 0.5736 \\[4pt] &= 0.2802 + 0.5390 \\[4pt] &= 0.8192 \end{aligned}$$

(c) The full power needs **n** = **s**. Then **n** leans $$90° - 35° = 55°$$ from straight up, so the tilt is 55°. A flat panel has **n** = (0, 1) and gets $$\sin 35° = 0.574$$.

(d) Now $$\mathbf{n} = (-0.3420,\; 0.9397)$$ and the share is $$-0.2802 + 0.5390 = 0.2588$$.

**Check.** Do it with angles. In (b) the arrow **n** points 70° above the southern horizon and **s** points 35° above it. They are 35° apart, and $$\cos 35° = 0.8192$$. That the Sun also stands 35° high is an accident of these numbers. What counts is the angle between the two arrows, as (d) shows. In (d) the arrow **n** points at 110°, which is 75° from **s**, and $$\cos 75° = 0.2588$$.

**Answer:** (a) (0.8192, 0.5736). (b) **n** = (0.3420, 0.9397), and the share is 82%. (c) A tilt of 55°. A flat panel gets 57%. (d) 26%.

</details>

**8.** Without a calculator, find the exact value.

- (a) $$\sin 37.5° \cdot \cos 7.5°$$
- (b) $$\cos 105° + \cos 15°$$
- (c) $$\cos^2 15° - \sin^2 15°$$
- (d) $$\sin 15° \cdot \cos 15°$$

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** None of these angles has a value worth knowing by heart, but their sums and differences do: 60°, 45°, 90°, 30°. A product of two functions turns into a sum, and a sum into a product, with the formulas of lesson 6.8. Where both factors have the same angle, a double-angle formula is being read from right to left.

(a) A product of a sine and a cosine is half the sum of two sines, of the sum and of the difference of the angles:

$$\begin{aligned} \sin 37.5° \cdot \cos 7.5° &= \tfrac{1}{2}\left(\sin 45° + \sin 30°\right) \\[4pt] &= \frac{\sqrt{2} + 1}{4} \end{aligned}$$

(b) A sum of two cosines is twice the product of two cosines, of half the sum and of half the difference:

$$\begin{aligned} \cos 105° + \cos 15° &= 2\,\cos 60°\,\cos 45° \\[4pt] &= 2 \cdot \tfrac{1}{2} \cdot \tfrac{\sqrt{2}}{2} \\[4pt] &= \frac{\sqrt{2}}{2} \end{aligned}$$

(c) This is $$\cos 2x$$ for x = 15°: $$\cos 30° = \tfrac{\sqrt{3}}{2}$$.

(d) This is half of $$\sin 2x$$ for x = 15°: $$\tfrac{1}{2}\,\sin 30° = \tfrac{1}{4}$$.

**Check.** With a calculator: $$0.608761 \cdot 0.991445 = 0.60355$$, and $$\tfrac{1.41421 + 1}{4} = 0.60355$$. For (b): $$-0.2588 + 0.9659 = 0.7071$$.

**Answer:** (a) $$\tfrac{\sqrt{2} + 1}{4}$$. (b) $$\tfrac{\sqrt{2}}{2}$$. (c) $$\tfrac{\sqrt{3}}{2}$$. (d) $$\tfrac{1}{4}$$.

</details>

**9.** On a cable-stayed bridge a cable runs from the top of a pylon, 62 m above the deck, to a point on the deck 95 m from the foot of the pylon.

- (a) What angle does the cable make with the deck?
- (b) How long is the cable?
- (c) A second cable runs to the same point on the deck from halfway up the pylon. Is its angle with the deck half of the first angle?
- (d) Would the answer to (c) change if the pylon were only 6.2 m high?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A pylon stands at a right angle on the deck, so this is a right triangle with both short sides known. The tangent gives the angle, and Pythagoras gives the long side. Halving a side halves the tangent, and the tangent is not proportional to the angle.

(a) $$\tan\theta = \tfrac{62}{95} = 0.6526$$, so θ = 33.1°.

(b) $$\sqrt{62^2 + 95^2} = \sqrt{3844 + 9025} = \sqrt{12\,869} = 113.4$$ m.

(c) $$\tan\theta = \tfrac{31}{95} = 0.3263$$, so θ = 18.1°. Half of 33.1° would be 16.6°. The angle is more than half.

(d) For 6.2 m the angles are $$\arctan 0.06526 = 3.734°$$ and $$\arctan 0.03263 = 1.869°$$. Half of 3.734° is 1.867°. Now the second angle is half of the first, to a thousandth of itself. For a small angle the tangent is nearly the angle, by lesson 6.14, and then half the tangent is nearly half the angle.

**Check.** The cable must be longer than either short side and shorter than both together: 113.4 m lies between 95 m and 157 m. For (a), $$113.4 \cdot \sin 33.1° = 61.9$$ m, which is the height of the pylon, up to the rounding.

**Answer:** (a) 33.1°. (b) 113.4 m. (c) No. It is 18.1°, and half would be 16.6°. (d) Yes. For so flat a cable the angle is halved, very nearly.

</details>

**10.** A hiker knows from the map that the summit and the hut are 5.0 km apart. A signpost tells her that she is 7.0 km from the summit. She can see both, and the hut stands 35° to the right of the summit. How far is she from the hut?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A triangle with two sides and one angle. The angle of 35° is at the hiker, and it lies opposite the side of 5.0 km. So the known angle is not between the two known sides. That is the case of lesson 6.10 that may have two answers, one, or none.

Call the hiker P, the summit S and the hut H. The law of sines for the angle at the hut:

$$\sin H = \frac{7.0 \cdot \sin 35°}{5.0} = \frac{7.0 \cdot 0.57358}{5.0} = 0.80301$$

The calculator gives H = 53.42°. The partner is $$180° - 53.42° = 126.58°$$. Both leave room for a third angle, so both are possible.

| | angle at the hut | angle at the summit | distance to the hut |
| --- | --- | --- | --- |
| first triangle | 53.42° | 91.58° | 8.71 km |
| second triangle | 126.58° | 18.42° | 2.75 km |

The angle at the summit is what is left of 180°. The distance comes from the law of sines once more: $$\tfrac{5.0 \cdot \sin 91.58°}{\sin 35°} = 8.71$$ km and $$\tfrac{5.0 \cdot \sin 18.42°}{\sin 35°} = 2.75$$ km.

{% include figure.html name="mix6-hiker" caption="Both triangles fit what the hiker knows. The hut lies 5.0 km from the summit in each of them." %}

She cannot decide from these three facts. One more fact would settle it. If the hut is clearly nearer than the summit, it is the second triangle.

**Check.** Take the law of cosines with the unknown distance x. It gives $$5.0^2 = 7.0^2 + x^2 - 2 \cdot 7.0 \cdot x \cdot \cos 35°$$, which is the quadratic $$x^2 - 11.4681\,x + 24 = 0$$. Its solutions are $$\tfrac{11.4681 \pm 5.960}{2}$$, which is 8.71 and 2.75. A quadratic has room for two answers, and here both are positive.

**Answer:** Either 8.71 km or 2.75 km. The three facts fit two triangles.

</details>

**11.** A point moves so that $$x = \sin t$$ and $$y = \sin 2t$$.

- (a) Where is the point at t = 0, $$\tfrac{\pi}{4}$$, $$\tfrac{\pi}{2}$$, $$\tfrac{3\pi}{4}$$ and π?
- (b) Sketch the path for t from 0 to 2π. Where does it cross itself?
- (c) Find an equation for the path in x and y alone.
- (d) Where is the path highest?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two formulas with one clock: a parametric curve, from lesson 6.13. The second formula holds a double angle, and that ties y to x: $$y = 2\,\sin t\,\cos t = 2x\,\cos t$$.

(a)

| t | 0 | π ⁄ 4 | π ⁄ 2 | 3π ⁄ 4 | π |
| --- | --- | --- | --- | --- | --- |
| x | 0 | 0.707 | 1 | 0.707 | 0 |
| y | 0 | 1 | 0 | −1 | 0 |

(b) From π to 2π the sine is negative, and the point draws the same loop on the left: through (−0.707, 1), (−1, 0) and (−0.707, −1), and back to (0, 0). The path is a figure of eight on its side. It crosses itself at the origin, where the point is at t = 0 and again at t = π.

{% include figure.html name="mix6-eight" caption="The path of the point, with its places at eight times. It passes through the origin twice in every round." %}

(c) Square $$y = 2x\,\cos t$$ and use $$\cos^2 t = 1 - \sin^2 t = 1 - x^2$$:

$$y^2 = 4x^2\,(1 - x^2)$$

(d) y is a sine and cannot exceed 1. It is 1 when $$2t = \tfrac{\pi}{2}$$ or $$2t = \tfrac{5\pi}{2}$$, so at $$t = \tfrac{\pi}{4}$$ and $$t = \tfrac{5\pi}{4}$$. The highest points are (0.707, 1) and (−0.707, 1).

**Check.** Test the equation of (c) at a time that was not used: $$t = \tfrac{\pi}{6}$$ gives x = 0.5 and y = 0.866. Then $$y^2 = 0.75$$ and $$4 \cdot 0.25 \cdot 0.75 = 0.75$$.

The equation in x and y holds the whole figure and has forgotten the clock. It cannot say in which direction the point runs or when it is where. An oscilloscope draws this figure when one input has twice the frequency of the other.

**Answer:** (a) (0, 0), (0.707, 1), (1, 0), (0.707, −1), (0, 0). (b) A figure of eight that crosses itself at the origin. (c) $$y^2 = 4x^2(1 - x^2)$$. (d) At (0.707, 1) and (−0.707, 1).

</details>

**12.** Find the mistake. A ladder of 5.00 m leans against a wall, and its foot stands 1.00 m from the wall. Somebody says:

> The ladder keeps its length. So when the foot slides 1 cm further out, the top must come down by 1 cm.

- (a) How far does the top really come down?
- (b) Find a rule for a small slide.
- (c) How far does the top come down for the same slide of 1 cm when the foot stands 4.00 m from the wall?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A fixed length ties the two distances together through Pythagoras, and not through a sum. A small change of one of them changes the other by a factor that depends on the angle. That is the small change of an angle that is not small, from lesson 6.14.

(a) Before: $$\sqrt{5^2 - 1^2} = \sqrt{24} = 4.89898$$ m. After: $$\sqrt{25 - 1.01^2} = \sqrt{23.9799} = 4.89693$$ m. The top comes down by 0.00205 m, which is 2 mm and not 10 mm.

(b) Call the distance of the foot x and the height of the top h, so that $$x^2 + h^2 = 25$$. Let x grow by a small d and h shrink by a small e:

$$\begin{aligned} & (x + d)^2 + (h - e)^2 = 25 \\[4pt] & \text{so}\quad 2xd - 2he + d^2 + e^2 = 0 \end{aligned}$$

The squares of the small numbers are of the second order. Without them, $$e \approx \tfrac{x}{h} \cdot d$$. For x = 1: $$\tfrac{1}{4.899} \cdot 10 = 2.04$$ mm.

(c) Now x = 4 and h = 3, and the rule gives $$\tfrac{4}{3} \cdot 10 = 13.3$$ mm. Exactly: $$3 - \sqrt{25 - 4.01^2} = 3 - 2.98662 = 0.01338$$ m, which is 13.4 mm. Here the top comes down further than the foot goes out.

**Check.** The claim would be right only where x = h, with the ladder at 45°. There the factor $$\tfrac{x}{h}$$ is 1.

What the fixed length really says is this: the two ends must move by the same amount along the ladder. The foot moves level, and the share of its step that points along the ladder is $$\tfrac{x}{5}$$. The top moves straight down, and the share of its step along the ladder is $$\tfrac{h}{5}$$. Setting $$d \cdot \tfrac{x}{5} = e \cdot \tfrac{h}{5}$$ gives the rule of (b) again, in one line and with the dot product of lesson 6.12.

**Answer:** The two ends do not move by the same distance. (a) About 2 mm. (b) $$e \approx \tfrac{x}{h}\,d$$. (c) 13.4 mm.

</details>

## Problems 13 to 24

**13.** Two fans in a workshop hum at the same pitch. At the workbench the first fan alone gives a sound wave with an amplitude of 4 mPa, and the second alone gives 3 mPa. The wave of the second fan lags 70° behind the wave of the first.

- (a) What amplitude does the hum of both fans have at the workbench?
- (b) By what angle does the hum lag behind the wave of the first fan?
- (c) The lag changes when a fan is moved. Between which values can the amplitude lie?
- (d) What is the amplitude for a lag of 90°?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two waves with the same period add to one wave with that period. Amplitudes do not simply add. Each wave is an arrow, the lag is the angle between the arrows, and the sum is the third side of a triangle, as in lesson 6.11.

(a) For two arrows of lengths A and B with the angle δ between them:

$$\begin{aligned} R^2 &= A^2 + B^2 + 2AB\,\cos\delta \\[4pt] &= 16 + 9 + 24 \cdot \cos 70° = 25 + 8.21 = 33.21 \end{aligned}$$

So $$R = \sqrt{33.21} = 5.76$$ mPa.

(b) Write the sum with a sine part and a cosine part. The second wave is $$3\,\sin(x - 70°) = 3\cos 70° \cdot \sin x - 3\sin 70° \cdot \cos x$$, so the sum is

$$\begin{aligned} &(4 + 1.0261)\,\sin x - 2.8191\,\cos x \\[4pt] &\quad = 5.0261\,\sin x - 2.8191\,\cos x \end{aligned}$$

The lag φ of the sum has $$\tan\varphi = \tfrac{2.8191}{5.0261} = 0.5609$$, so φ = 29.3°.

(c) In step, with a lag of 0°, the arrows lie along each other: 4 + 3 = 7 mPa. With a lag of 180° they point against each other: 4 − 3 = 1 mPa. Every other lag gives something between.

(d) The arrows stand at a right angle: $$\sqrt{16 + 9} = 5$$ mPa.

**Check.** The two parts of (b) must give the amplitude of (a): $$\sqrt{5.0261^2 + 2.8191^2} = \sqrt{25.262 + 7.947} = \sqrt{33.209} = 5.76$$. And the lag of the sum, 29.3°, lies between 0° and 70° and nearer to the stronger fan, as it must.

**Answer:** (a) 5.76 mPa. (b) 29.3°. (c) Between 1 mPa and 7 mPa. (d) 5 mPa.

</details>

**14.** Without a calculator, find the exact value, or say that there is none.

- (a) $$\sin(\arctan 4)$$
- (b) $$\cos\left(2\arctan\tfrac{1}{3}\right)$$
- (c) $$\tan(\arcsin 0.6 + \arccos 0.6)$$
- (d) $$\arcsin(\sin 200°)$$

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An inverse function inside another function names an angle that never has to be found. Draw a right triangle that has the given ratio, and read the wanted ratio off it. Where the inverse function is on the outside, as in (d), its range decides the answer.

(a) An angle with the tangent 4 sits in a right triangle with the opposite side 4 and the adjacent side 1. The hypotenuse is $$\sqrt{17}$$. So the sine is $$\tfrac{4}{\sqrt{17}}$$.

(b) Call the angle θ. Its triangle has the opposite side 1, the adjacent side 3 and the hypotenuse $$\sqrt{10}$$, so $$\cos\theta = \tfrac{3}{\sqrt{10}}$$. Then

$$\cos 2\theta = 2\cos^2\theta - 1 = 2 \cdot \tfrac{9}{10} - 1 = \tfrac{4}{5}$$

(c) Take a right triangle with the sides 3, 4 and 5. One of its acute angles has the sine 0.6. The other one has the cosine 0.6. Together they make 90°, as the two acute angles of every right triangle do. The tangent of 90° has no value.

(d) The arcsine only gives angles from −90° to 90°, so the answer cannot be 200°. Since $$\sin 200° = -\sin 20° = \sin(-20°)$$, the answer is −20°.

**Check.** With a calculator: arctan 4 is 75.96°, and its sine is 0.9701, which is $$\tfrac{4}{4.1231}$$. For (b): arctan of a third is 18.43°, and $$\cos 36.87° = 0.8000$$. For (c): 36.87° + 53.13° = 90.00°.

**Answer:** (a) $$\tfrac{4}{\sqrt{17}}$$. (b) $$\tfrac{4}{5}$$. (c) No value. (d) −20°.

</details>

**15.** A spotlight hangs 5 m in front of the backdrop of a stage and swings slowly from side to side. The angle between its beam and the shortest line to the backdrop is $$\theta = 40° \cdot \sin(30° \cdot t)$$, with the time t in seconds. Positive angles point to the right.

- (a) How long does one swing there and back take?
- (b) How far to each side does the spot of light reach on the backdrop?
- (c) Where is the spot at t = 2 s?
- (d) A door in the backdrop is 2.0 m to the right of the middle. At which times during the first swing does the spot pass it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The beam, the shortest line and the backdrop make a right triangle, so the place of the spot is $$x = 5\,\tan\theta$$. The angle itself is a sine wave. That is a chain of two functions. Going forwards, work from the inside out. Going backwards, as in (d), peel from the outside in, and ask at each layer how many angles fit.

(a) One swing is complete when $$30° \cdot t = 360°$$, so after 12 s.

(b) The largest angle is 40°: $$5 \cdot \tan 40° = 5 \cdot 0.8391 = 4.20$$ m.

(c) Inside first: $$\theta = 40° \cdot \sin 60° = 40° \cdot 0.8660 = 34.64°$$. Then $$x = 5 \cdot \tan 34.64° = 5 \cdot 0.69088 = 3.45$$ m to the right.

(d) Outer layer: $$\tan\theta = \tfrac{2.0}{5} = 0.4$$. The beam never leaves the range from −40° to 40°, and in that range only one angle has this tangent: θ = 21.80°.

Inner layer: $$\sin(30° \cdot t) = \tfrac{21.80}{40} = 0.545$$. The calculator gives 33.0°, and the sine has the partner $$180° - 33.0° = 147.0°$$. Both lie in the first swing. So $$t = \tfrac{33.0}{30} = 1.10$$ s on the way out and $$t = \tfrac{147.0}{30} = 4.90$$ s on the way back.

**Check.** The two times lie evenly round t = 3 s, when the beam is at its right end: 3 − 1.90 and 3 + 1.90. Put t = 1.10 back in: $$40° \cdot \sin 33° = 21.79°$$ and $$5 \cdot \tan 21.79° = 2.00$$ m.

**Answer:** (a) 12 s. (b) 4.20 m. (c) 3.45 m to the right of the middle. (d) At 1.10 s and at 4.90 s.

</details>

**16.** Which of these are identities? Prove the ones that are. For the others, give an angle for which they fail, and say what is true.

- (a) $$\sin^4 x - \cos^4 x = 1 - 2\cos^2 x$$
- (b) $$\tan x + \cot x = \dfrac{2}{\sin 2x}$$
- (c) $$\sin 2x = 2\,\sin x$$
- (d) $$\sqrt{1 - \sin^2 x} = \cos x$$

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An identity must hold for every angle for which both sides have a value. One angle that fails is enough to refute it. Angles that fit prove nothing, however many there are. So test first, with an angle that is not special, and with one outside the first quadrant. Then prove what survived.

Test with x = 30° and x = 120°:

| | left, 30° | right, 30° | left, 120° | right, 120° |
| --- | --- | --- | --- | --- |
| (a) | −0.5 | −0.5 | 0.5 | 0.5 |
| (b) | 2.309 | 2.309 | −2.309 | −2.309 |
| (c) | 0.866 | 1 | −0.866 | 1.732 |
| (d) | 0.866 | 0.866 | 0.5 | −0.5 |

(a) True. A difference of two squares:

$$\begin{aligned} &\sin^4 x - \cos^4 x \\[4pt] &\quad = (\sin^2 x - \cos^2 x)(\sin^2 x + \cos^2 x) \\[4pt] &\quad = \sin^2 x - \cos^2 x \end{aligned}$$

The second bracket is 1. And $$\sin^2 x = 1 - \cos^2 x$$ turns what is left into $$1 - 2\cos^2 x$$.

(b) True, wherever both sides have a value. Put the two fractions on one denominator:

$$\begin{aligned} \frac{\sin x}{\cos x} + \frac{\cos x}{\sin x} &= \frac{\sin^2 x + \cos^2 x}{\sin x\,\cos x} \\[4pt] &= \frac{1}{\sin x\,\cos x} \\[4pt] &= \frac{2}{2\,\sin x\,\cos x} = \frac{2}{\sin 2x} \end{aligned}$$

(c) False. It fails at 30°. What is true is $$\sin 2x = 2\,\sin x\,\cos x$$. A function is not a factor that can be pulled through a bracket.

(d) False. It fails at 120°, though it holds for every angle of the first quadrant. A square root is never negative, and a cosine often is. What is true is $$\sqrt{1 - \sin^2 x} = \lvert \cos x \rvert$$.

**Check.** A first-quadrant test alone would have passed (d). That is why the second test angle matters. (c) does hold for some angles, such as 0° and 180°, where the sine is 0. An equation that holds for some angles is an equation to solve and not an identity.

**Answer:** (a) and (b) are identities. (c) and (d) are not.

</details>

**17.** Two tugs pull a ship out of a harbour. The first pulls with 30 kN, in a direction 20° to the left of the line the ship should follow. The second pulls on the right with 24 kN.

{% include figure.html name="mix6-tugs" caption="The ship seen from above, with the pulls of the two tugs. The ship should move straight up the page." %}

- (a) At which angle to the line must the second tug pull, so that the ship is pulled straight along the line?
- (b) How large is the pull along the line then?
- (c) The second tug is replaced by a small one that can pull 9 kN. At which angle must it pull?
- (d) What is the least pull with which a second tug can keep the ship on the line?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Forces are vectors. "Straight along the line" means that the parts across the line cancel. So split each pull into a part along the line and a part across it, as in lesson 6.12, and set the two parts across equal.

(a) The first tug pulls $$30 \cdot \sin 20° = 30 \cdot 0.34202 = 10.26$$ kN across, to the left. The second must pull as much to the right:

$$24 \cdot \sin\theta = 10.26 \qquad\text{so}\qquad \sin\theta = 0.4275$$

The calculator gives θ = 25.3°. The partner, $$180° - 25.3° = 154.7°$$, also cancels the part across. But a tug at 154.7° pulls mostly backwards. The wanted angle is 25.3°.

(b) The parts along the line add: $$30 \cdot \cos 20° + 24 \cdot \cos 25.31° = 28.19 + 21.70 = 49.89$$ kN.

(c) Now $$\sin\theta = \tfrac{10.26}{9} = 1.14$$. No angle has a sine above 1. The small tug cannot hold the ship on the line, whatever its direction.

(d) The second tug must supply 10.26 kN across the line. It does that with the least force when all of its pull goes across: 10.26 kN at 90° to the line. Then it adds nothing along the line.

**Check.** The pull along the line must be less than 30 + 24 = 54 kN, since neither tug pulls straight ahead, and it is. With the partner angle of (a), the pull along the line would be 28.19 − 21.70 = 6.49 kN. The ship would stay on the line and hardly move.

**Answer:** (a) 25.3° to the right of the line. (b) 49.9 kN. (c) There is no such angle. (d) 10.26 kN, straight across the line.

</details>

**18.** A curve is given in polar coordinates by

$$r = \frac{2}{1 + \cos\theta}$$

- (a) Find r for θ = 0°, 60°, 90° and 120°, and the x and y of these four points.
- (b) What happens as θ comes close to 180°?
- (c) Find an equation in x and y. Which curve is it?
- (d) Stage 5 defined this curve with a point and a line. Which point and which line are they here?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A polar formula with $$\cos\theta$$ under a fraction bar. Multiply the bar away, and the product $$r\,\cos\theta$$ appears, which is x. This is the orbit formula of problem 9 in lesson 6.13, with the number 1 in front of the cosine where a planet has a number below 1.

(a) With $$x = r\,\cos\theta$$ and $$y = r\,\sin\theta$$:

| θ | 0° | 60° | 90° | 120° |
| --- | --- | --- | --- | --- |
| r | 1 | 1.333 | 2 | 4 |
| x | 1 | 0.667 | 0 | −2 |
| y | 0 | 1.155 | 2 | 3.464 |

(b) The cosine comes close to −1, the bottom of the fraction comes close to 0, and r grows beyond every bound. At 180° itself the formula has no value. The curve has no point in that direction. It runs off to the left, and it never closes.

(c) Multiply out: $$r + r\,\cos\theta = 2$$, so $$r = 2 - x$$. Square both sides and put $$r^2 = x^2 + y^2$$:

$$x^2 + y^2 = 4 - 4x + x^2 \qquad\text{so}\qquad y^2 = 4 - 4x$$

That is a parabola on its side. Its vertex is at (1, 0), and it opens to the left.

(d) Read $$r = 2 - x$$ as a sentence. The left side is the distance of a point from the origin. The right side is the distance of the same point from the upright line x = 2, for a point to the left of that line. So every point of the curve is as far from the origin as from the line x = 2. That is the definition of a parabola in lesson 5.12. The origin is the focus, and the line x = 2 is the directrix.

**Check.** Test $$y^2 = 4 - 4x$$ on the points of (a). At 60°: $$1.155^2 = 1.334$$ and $$4 - 4 \cdot 0.667 = 1.332$$, equal up to the rounding. At 120°: $$3.464^2 = 12.00$$ and $$4 + 8 = 12$$. Squaring can invent points, as it invents solutions. Here it does not. The invented points would have $$r = -(2 - x)$$, so they would need x above 2, and the parabola has no point to the right of x = 1.

**Answer:** (a) (1, 0), (0.667, 1.155), (0, 2) and (−2, 3.464). (b) r grows without bound, and there is no point at 180°. (c) $$y^2 = 4 - 4x$$, a parabola. (d) The focus is the origin and the directrix is the line x = 2.

</details>

**19.** The hole on a golf green is 108 mm wide. Take a green that is flat, so that the ball rolls straight, and say that the ball drops when its centre crosses the hole.

- (a) A ball lies 3.0 m from the middle of the hole. By how many degrees may its direction be off, to either side, so that it still drops?
- (b) And from 6.0 m? Compare with problem 9, where half the height did not give half the angle.
- (c) A player's club is turned 2° away from the right direction when it hits the ball. By how much does the ball miss the middle of the hole from 3.0 m? Does it drop?
- (d) Somebody works out (c) as 3,000 · 2 = 6,000 mm. What went wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A narrow target far away. The width, seen from the ball, is a small angle, and for a small angle the rule is: angle = width ⁄ distance. That rule holds in radians and in no other unit, by lessons 6.1 and 6.14.

(a) The ball may pass up to 54 mm from the middle. Seen from 3,000 mm that is $$\tfrac{54}{3000} = 0.018$$ rad. In degrees: $$0.018 \cdot \tfrac{180}{\pi} = 1.03°$$.

(b) $$\tfrac{54}{6000} = 0.009$$ rad, which is 0.52°. That is half. In problem 9 the angles were 33° and 18°, and the tangent of such angles does not grow in proportion to the angle. Here the angles are near 1°, where the tangent is the angle to about one part in ten thousand.

(c) First to radians: $$2° = 2 \cdot \tfrac{\pi}{180} = 0.03491$$ rad. Then $$3000 \cdot 0.03491 = 105$$ mm. The ball passes 105 mm from the middle, which is 51 mm outside the edge. It does not drop.

(d) The angle was left in degrees. "Distance times angle" gives a length only for an angle in radians. A miss of 6 m from a distance of 3 m should have raised a doubt at once.

**Check.** The exact values, with the tangent: $$\arctan 0.018 = 1.031°$$ for (a), and $$3000 \cdot \tan 2° = 104.8$$ mm for (c). The small-angle rule gave 1.03° and 105 mm.

**Answer:** (a) 1.03° to either side. (b) 0.52°, which is half, because the angles are small. (c) By 105 mm. It does not drop. (d) The angle must be in radians before it is multiplied by the distance.

</details>

**20.** Find the mistake. A plot of land is a triangle. Two of its sides are 80 m and 60 m long, and the angle between them is 130°. Somebody works out the third side:

> c² = 80² + 60² − 2 · 80 · 60 · cos 130° = 6,400 + 3,600 − 9,600 · 0.6428 = 3,829. So c = 61.9 m.

- (a) Say why the result cannot be right, without doing the sum again.
- (b) Find the mistake and the right length.
- (c) Find the area of the plot.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two sides and the angle between them: the law of cosines is the right tool, and it was written down correctly. So the mistake is in the numbers. With an obtuse angle the first suspect is a sign.

(a) In a triangle the longest side lies opposite the largest angle. An angle of 130° is the largest one, so the third side must be longer than 80 m. More than that: with a right angle between them, sides of 80 m and 60 m would give exactly 100 m, and opening the angle further makes the third side longer still. So c must be more than 100 m.

(b) The cosine of an obtuse angle is negative: $$\cos 130° = -0.6428$$. The value 0.6428 is the cosine of 50°. With the right sign the last term is added:

$$\begin{aligned} c^2 &= 6400 + 3600 + 9600 \cdot 0.6428 \\[4pt] &= 10\,000 + 6171 \\[4pt] &= 16\,171 \end{aligned}$$

So $$c = \sqrt{16\,171} = 127.2$$ m.

(c) Half the product of two sides and the sine of the angle between them: $$\tfrac{1}{2} \cdot 80 \cdot 60 \cdot \sin 130° = 2400 \cdot 0.76604 = 1838.5$$ m².

**Check.** 127.2 m is more than 100 m and less than 80 + 60 = 140 m. In the area the sine of 130° is positive, like the sine of every angle of a triangle, so no sign can go wrong there. The price for that is paid when a sine is turned back into an angle, as in problem 10.

**Answer:** (a) The side opposite 130° must be the longest, and longer than 100 m. (b) cos 130° is −0.6428. The side is 127.2 m long. (c) 1,838.5 m².

</details>

**21.** A carousel turns once in 20 s, counterclockwise when seen from above. A child sits 6 m from the centre. A parent stands still, 10 m from the centre. At t = 0 the child is as near to the parent as it gets.

- (a) Put the centre at the origin and the parent at (10, 0). Where is the child after 7 s?
- (b) How far is the child from the parent then?
- (c) When is the child farthest from the parent, and how far?
- (d) For how many seconds of each turn is the child more than 12 m from the parent?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A point that goes round at a steady rate. Its angle grows in proportion to the time, and its place is the point of the unit circle for that angle, times the radius, from lesson 6.3. The centre, the child and the parent make a triangle with two fixed sides and a growing angle between them, so the distance comes from the law of cosines.

(a) The angle grows by $$\tfrac{360°}{20} = 18°$$ each second. After 7 s it is 126°. The child is at

$$\begin{aligned} &(6 \cdot \cos 126°,\; 6 \cdot \sin 126°) \\[4pt] &\quad = (6 \cdot (-0.5878),\; 6 \cdot 0.8090) \\[4pt] &\quad = (-3.53,\; 4.85) \end{aligned}$$

(b) With coordinates: $$\sqrt{(10 + 3.527)^2 + 4.854^2} = \sqrt{182.98 + 23.56} = \sqrt{206.54} = 14.37$$ m.

(c) When the child is on the far side, after half a turn: at t = 10 s, and again every 20 s. The distance is 10 + 6 = 16 m.

(d) For the angle φ at the centre, the law of cosines gives the distance d:

$$d^2 = 10^2 + 6^2 - 2 \cdot 10 \cdot 6 \cdot \cos\varphi = 136 - 120\,\cos\varphi$$

The distance is 12 m when $$136 - 120\,\cos\varphi = 144$$, so when $$\cos\varphi = -\tfrac{8}{120} = -0.06667$$. The calculator gives φ = 93.82°, and the partner of a cosine is $$360° - 93.82° = 266.18°$$. Between these two angles the child is on the far side and more than 12 m away. That is a stretch of 172.36°, and the carousel turns 18° each second: $$\tfrac{172.36}{18} = 9.58$$ s, from t = 5.21 s to t = 14.79 s.

**Check.** The formula of (d) must give (b) and (c) again. For 126°: $$136 - 120 \cdot (-0.5878) = 206.54$$. For 180°: 136 + 120 = 256, which is 16². And for 0° it gives 16, which is 4², the nearest distance of 10 − 6 = 4 m.

**Answer:** (a) At (−3.53, 4.85). (b) 14.37 m. (c) At t = 10 s, 16 m. (d) For 9.58 s.

</details>

**22.** A round sewer pipe has an inner radius of 0.30 m. Water stands 0.15 m deep in it, measured at the deepest place.

{% include figure.html name="mix6-pipe" caption="The pipe in cross-section. The water is 0.15 m deep at the middle." %}

- (a) Under which angle is the water surface seen from the centre of the pipe?
- (b) How large is the cross-section of the water?
- (c) The water is a quarter of the pipe's width deep. Does it fill a quarter of the cross-section?
- (d) How long is the arc of the pipe wall that the water touches?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A circle cut by a straight line. The piece below the line is a sector of the circle with a triangle taken away. The sector needs the angle at the centre, and that angle comes from a right triangle: the centre, the middle of the water surface and one end of it. The formulas for a sector and an arc hold in radians.

(a) The surface lies $$0.30 - 0.15 = 0.15$$ m below the centre. In the right triangle the hypotenuse is a radius, 0.30 m, and the side next to the angle is 0.15 m: $$\cos\alpha = \tfrac{0.15}{0.30} = 0.5$$, so α = 60°. That is half of the angle. The whole angle is 120°, which is $$\tfrac{2\pi}{3} = 2.0944$$ rad.

(b) Sector: $$\tfrac{1}{2}\,r^2\,\theta = \tfrac{1}{2} \cdot 0.09 \cdot 2.0944 = 0.09425$$ m². Triangle, from two sides and the angle between them: $$\tfrac{1}{2} \cdot 0.09 \cdot \sin 120° = 0.045 \cdot 0.8660 = 0.03897$$ m². The water:

$$0.09425 - 0.03897 = 0.05528 \text{ m}^2$$

(c) The whole circle is $$\pi \cdot 0.09 = 0.2827$$ m². The share is $$\tfrac{0.05528}{0.2827} = 0.196$$. That is under a fifth, not a quarter. A pipe is narrow at the bottom.

(d) $$r\,\theta = 0.30 \cdot 2.0944 = 0.628$$ m.

**Check.** At a depth of 0.30 m the pipe is half full. The formula must say so: the angle is π, the sector is $$0.045 \cdot \pi = 0.1414$$, the triangle is $$0.045 \cdot \sin 180° = 0$$, and 0.1414 is half of 0.2827. With the angle in degrees, the sector in (b) would have come out as $$0.045 \cdot 120 = 5.4$$ m², nineteen times the whole pipe.

**Answer:** (a) 120°. (b) 0.0553 m². (c) No. It fills 19.6%. (d) 0.628 m.

</details>

**23.** For the three angles A, B and C of a triangle without a right angle:

$$\tan A + \tan B + \tan C = \tan A \cdot \tan B \cdot \tan C$$

- (a) Test the claim on the triangle with the angles 45°, 60° and 75°, with exact values.
- (b) Test it on the triangle with the angles 100°, 50° and 30°.
- (c) Prove it.
- (d) For which triangles is the sum of the three tangents negative?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum that equals a product looks like a mistake, since the tangent of a sum is not the sum of the tangents. The only thing known about the three angles is that they add up to 180°. So write one of them as 180° minus the other two, and use the formula for the tangent of a sum from lesson 6.8.

(a) $$\tan 45° = 1$$ and $$\tan 60° = \sqrt{3}$$. For 75°:

$$\begin{aligned} \tan 75° &= \tan(45° + 30°) = \frac{1 + \tfrac{1}{\sqrt{3}}}{1 - \tfrac{1}{\sqrt{3}}} \\[4pt] &= \frac{\sqrt{3} + 1}{\sqrt{3} - 1} = \frac{(\sqrt{3} + 1)^2}{2} = 2 + \sqrt{3} \end{aligned}$$

The sum is $$1 + \sqrt{3} + 2 + \sqrt{3} = 3 + 2\sqrt{3}$$. The product is $$\sqrt{3}\,(2 + \sqrt{3}) = 2\sqrt{3} + 3$$. They are equal.

(b) The tangents are −5.67128, 1.19175 and 0.57735. Their sum is −3.9022. Their product is $$-5.67128 \cdot 1.19175 \cdot 0.57735 = -3.9022$$.

(c) Since $$C = 180° - (A + B)$$ and the tangent has the period 180°,

$$\begin{aligned} \tan C &= \tan(-(A + B)) \\[4pt] &= -\tan(A + B) \\[4pt] &= -\frac{\tan A + \tan B}{1 - \tan A\,\tan B} \end{aligned}$$

Multiply by the bottom:

$$\tan C - \tan A\,\tan B\,\tan C = -\tan A - \tan B$$

Bring the three single tangents to one side, and the claim stands there. The bottom is not 0. It would be 0 only where $$\tan(A + B)$$ has no value, which means A + B = 90° and C = 90°, and that was excluded.

(d) The sum equals the product. A triangle has at most one obtuse angle, and only an obtuse angle has a negative tangent. So the product is negative exactly when one angle is obtuse. The sum is negative for the obtuse triangles and positive for the acute ones.

**Check.** The proof used only that the three angles add up to 180°. So the claim must also hold for angles that make no triangle, such as 200°, 40° and −60°. Their tangents are 0.36397, 0.83910 and −1.73205. The sum is −0.5290, and the product is −0.5290.

**Answer:** (a) Both sides are $$3 + 2\sqrt{3}$$. (b) Both sides are −3.9022. (c) See the proof. (d) For the triangles with an obtuse angle.

</details>

**24.** A belt runs round two pulleys with radii of 0.30 m and 0.10 m. Their centres are 0.80 m apart. The belt is not crossed.

{% include figure.html name="mix6-belt" caption="The belt has two straight parts and two arcs." %}

- (a) How long is one straight part of the belt?
- (b) Over which angle does the belt lie on each pulley?
- (c) How long is the belt?
- (d) A quick estimate takes each straight part as 0.80 m and each arc as half a circle. How far off is it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A straight part touches both circles. A line that touches a circle stands at a right angle to the radius at that place. So the two radii to the ends of a straight part are parallel. Slide the straight part sideways along them until it passes through the centre of the small pulley. That makes a right triangle with the line of centres as its hypotenuse. The arcs then need their angles in radians.

{% include figure.html name="mix6-belt-triangle" caption="The two radii to the ends of a straight part are parallel. The dashed line is as long as the straight part, and it closes a right triangle." %}

(a) The triangle has the hypotenuse 0.80 m. One short side is the difference of the radii, 0.30 − 0.10 = 0.20 m. The other short side is as long as the straight part:

$$\sqrt{0.80^2 - 0.20^2} = \sqrt{0.60} = 0.7746 \text{ m}$$

(b) The straight parts are tilted against the line of centres by the angle α with $$\sin\alpha = \tfrac{0.20}{0.80} = 0.25$$, so α = 14.478°. The radii to the touching points are tilted by the same angle. On the large pulley the belt covers half a turn and α more at each end: 180° + 2 · 14.478° = 208.956°. On the small pulley it covers α less at each end: 180° − 2 · 14.478° = 151.044°.

(c) In radians the two angles are 3.6470 and 2.6362. The arcs are $$0.30 \cdot 3.6470 = 1.0941$$ m and $$0.10 \cdot 2.6362 = 0.2636$$ m. With the two straight parts:

$$2 \cdot 0.7746 + 1.0941 + 0.2636 = 2.907 \text{ m}$$

(d) The estimate is $$2 \cdot 0.80 + \pi \cdot 0.30 + \pi \cdot 0.10 = 1.600 + 1.257 = 2.857$$ m. It is 0.050 m too short. A belt cut to that length could not be put on.

**Check.** The two angles of (b) must add up to a whole turn, because the belt goes round once: 208.956° + 151.044° = 360°. For two pulleys of the same size the triangle is flat, α is 0, and the method gives the estimate of (d) exactly, as it should.

**Answer:** (a) 0.775 m. (b) 208.96° on the large pulley and 151.04° on the small one. (c) 2.907 m. (d) The estimate is 5 cm too short.

</details>

## After the twenty-four

Mark each problem: the answer agrees, and you could defend every step. Then sort your misses.

- **You took the wrong tool for a triangle.** A right angle that is there but not named: a pylon on a deck, a line that touches a circle, the middle of a chord (problems 9, 22 and 24). Or no right angle at all, and then the question of which three parts are known (problems 3, 10 and 20). Step 8 of [lesson 6.10](/math/trigonometry/any-triangle/) is the place to read again.
- **You gave one angle where there are several, or took the wrong partner.** Problems 2, 4, 6, 10, 15, 17 and 21. The small table in the solution of problem 6 is worth knowing by heart, with Steps 1 to 3 of [lesson 6.9](/math/trigonometry/trigonometric-equations/) behind it. The calculator gives one angle. The question decides which ones are wanted.
- **You multiplied by an angle in degrees.** An arc, a sector, a speed on a turning disk and the small-angle rule all need radians (problems 1, 19, 22 and 24). Steps 6 to 8 of [lesson 6.1](/math/trigonometry/angles-and-radians/) are the place to read again.
- **You added what does not add, or halved what does not halve.** Two amplitudes (problem 13), the angle for half a height (problem 9), the sine of a double angle (problem 16), the two ends of a ladder (problem 12). A sine, a cosine and a tangent are not proportional to their angle, except where the angle is small.
- **You stopped before the last look.** An equation with no solution (problems 4 and 17), an expression with no value (problem 14), a curve with no point in one direction (problem 18), a triangle that is really two triangles (problem 10).

<details class="check" markdown="1">
<summary>Which lessons each problem draws on</summary>

| Problems | Lesson |
| --- | --- |
| 1, 19, 22, 24 | [Angles and Radians](/math/trigonometry/angles-and-radians/) |
| 9, 12, 22, 24 | [Right Triangles](/math/trigonometry/right-triangles/) |
| 2, 21 | [The Unit Circle](/math/trigonometry/the-unit-circle/) |
| 5, 15 | [Sine Waves](/math/trigonometry/sine-waves/) |
| 9, 15 | [Tangent and the Reciprocal Functions](/math/trigonometry/tangent-and-reciprocal-functions/) |
| 6, 14, 17 | [Inverse Trigonometric Functions](/math/trigonometry/inverse-trigonometric-functions/) |
| 2, 16 | [Identities You Can Rebuild](/math/trigonometry/identities-you-can-rebuild/) |
| 2, 8, 11, 23 | [Angle Sums and What Follows from Them](/math/trigonometry/angle-sums/) |
| 4, 5, 6, 15, 21 | [Trigonometric Equations](/math/trigonometry/trigonometric-equations/) |
| 3, 10, 20, 21 | [Any Triangle](/math/trigonometry/any-triangle/) |
| 4, 13 | [Adding Waves](/math/trigonometry/adding-waves/) |
| 7, 12, 17 | [Vectors in the Plane](/math/trigonometry/vectors-in-the-plane/) |
| 11, 18 | [Polar Coordinates and Parametric Curves](/math/trigonometry/polar-coordinates-and-parametric-curves/) |
| 5, 9, 12, 19 | [Small Angles](/math/trigonometry/small-angles/) |

Several problems appear more than once, because they need two or three lessons at once. Problem 18 also needs [Conic Sections](/math/advanced-algebra/conic-sections/) from Stage 5.

</details>

With 19 or more right you are ready for the [paper lab](/math/trigonometry/paper-lab/) of this stage.
