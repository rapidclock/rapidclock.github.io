---
title: "Angles and Radians"
description: "What an angle measures, and why the radian is the unit that the circle itself supplies. You learn to convert between turns, degrees and radians, to find an arc, a sector, a speed on a turning wheel and the size of a far-away thing, and to say why formulas lose a factor when the angle is in radians."
level: Intermediate
time: 120 min
math: true
prereqs:
  - /math/algebra-refresher/units-estimates-and-checks/
  - /math/algebra-refresher/fractions-ratios-percentages/
next:
  - /math/trigonometry/right-triangles/
---

## The problem

In a 400 m race the runners do not start side by side. The runner in lane 8 starts far ahead of the runner in lane 1, and still nobody calls it unfair. How far ahead, and where does that number come from?

The rules of World Athletics fix the standard track. It has two straights of 84.39 m and two bends, each a half circle. The inner kerb of the bend has a radius of 36.50 m, and a lane is 1.22 m wide. A runner in lane 1 is taken to run 0.30 m outside the kerb. A runner in any other lane is taken to run 0.20 m outside the inner line of that lane.

So the runner in lane 1 runs on half circles of radius 36.80 m. The two bends together are one full circle, and its length is 2π times the radius.

$$\begin{aligned} 2 \cdot 84.39 + 2\pi \cdot 36.80 &= 168.78 + 231.22 \\[4pt] &= 400.00 \text{ m} \end{aligned}$$

The other lanes have the same straights and wider bends. All lengths in the table are in metres.

| Lane | Radius of the path | Two bends | One lap | Start ahead of lane 1 |
| --- | --- | --- | --- | --- |
| 1 | 36.80 | 231.22 | 400.00 | 0 |
| 2 | 37.92 | 238.26 | 407.04 | 7.04 |
| 3 | 39.14 | 245.92 | 414.70 | 14.70 |
| 4 | 40.36 | 253.59 | 422.37 | 22.37 |
| 8 | 45.24 | 284.25 | 453.03 | 53.03 |

The runner in lane 8 starts 53.03 m ahead. From lane 3 on, each lane starts 7.67 m ahead of the lane inside it. The first step is a little smaller, 7.04 m, because the paths of lanes 1 and 2 are only 1.12 m apart.

{% include figure.html name="ang-track" caption="The standard track from above, with the paths of lanes 1 and 8. Both runners finish at the same line. The runner in lane 8 starts 53.03 m further on." %}

Now a club with a small ground builds its own track. The bends are tighter, with a kerb of radius 30.00 m, and the straights are longer to make up for it. The groundskeeper expects that the starts must be marked afresh: "On a tight bend the outside lane loses more, so the steps must be bigger than 7.67 m." Lanes 2 and 3 of the new track have paths of radius 31.42 m and 32.64 m.

$$\begin{aligned} &2\pi \cdot 32.64 - 2\pi \cdot 31.42 \\[4pt] &\quad = 205.083 - 197.418 = 7.665 \approx 7.67 \text{ m} \end{aligned}$$

It is the same step. The feeling about tight bends was wrong, and one line of algebra shows that it must be. Take two paths, one with radius r and one a distance w further out.

$$2\pi\,(r + w) - 2\pi\,r = 2\pi\,w$$

The radius has dropped out. The step is 2π times the distance between the paths, on every track.

Look at what the 2π is doing here. It does not belong to this track or to that one. It belongs to the full turn that every runner makes in one lap. In the 200 m race the runners take one bend, half a turn, and the same algebra gives π times the distance between the paths: 3.83 m a lane. A quarter turn would give π/2 times the distance. Every amount of turning has a number of its own that changes "how far out" into "how much longer": 2π for a full turn, π for half a turn, π/2 for a quarter.

That number is a way to measure the turn. Degrees cannot do its job. A full turn has 360°, and 360 times 1.22 is 439.2, which is no length on any track.

**How do you measure an angle so that it gives you the arc directly?**

## Building the idea

### Step 1: An angle is an amount of turning

Stand up and turn on the spot until you face the same way again. That is one full turn. After half a turn you face backwards, and after a quarter turn you face sideways. An **angle** is an amount of turning, and the turn is its most natural unit. A screw is tightened by a quarter turn, and a motor runs at 3,000 turns a minute.

For finer work the full turn is cut into 360 equal parts, the **degrees**. One degree, written 1°, is one 360th of a turn. The number goes back to the astronomers of Babylon, who counted in sixties. It is a handy number: 360 has 24 divisors, so a half, a third, a quarter, a fifth, a sixth, an eighth, a ninth, a tenth and a twelfth of a turn are all whole numbers of degrees. That is a convenience for people. Nothing about a circle asks for 360.

| Part of a turn | full | half | quarter | sixth | eighth | twelfth |
| --- | --- | --- | --- | --- | --- | --- |
| Degrees | 360° | 180° | 90° | 60° | 45° | 30° |

Three habits go with angles.

**Direction.** A turn can go two ways. In mathematics a turn against the clock counts as positive, and a turn with the clock as negative. The hands of a clock turn through negative angles all day. This is a convention, like writing from left to right, and everything later in this stage follows it.

**More than one turn.** A wheel does not stop at 360°. A wheel that has turned through 1,000° has made two full turns and 280° more, because $$1000 = 2 \cdot 360 + 280$$. Whether the two turns matter depends on the question. For the direction in which a spoke points, only the 280° count. For the distance that the wheel has rolled, all 1,000° count.

**Finer than a degree.** A degree is cut into 60 **minutes of arc**, written 60′, and a minute into 60 **seconds of arc**, written 60″. It is the Babylonian sixty again, the same that cuts the hour. Maps and star catalogues use it. The latitude 48° 51′ 24″ is

$$48 + \frac{51}{60} + \frac{24}{3600} = 48.8567^\circ$$

### Step 2: The arc is a share of the circle

Draw an angle with its tip at the centre of a circle. Its two sides cut a piece out of the circle line. That piece is called an **arc**.

The arc is the same share of the whole circle line as the angle is of the full turn. A quarter turn cuts off a quarter of the circle line, and 1° cuts off one 360th of it. The whole circle line has the length 2πr, so an angle of θ degrees on a circle of radius r cuts off the arc

$$s = \frac{\theta}{360} \cdot 2\pi\,r$$

The letter θ is the Greek theta, the usual name for an angle. One bend of lane 1 is half a turn on a radius of 36.80 m:

$$s = \frac{180}{360} \cdot 2\pi \cdot 36.80 = 115.61 \text{ m}$$

This is how the table of the opening was made. It works, and it carries the factor $$\tfrac{2\pi}{360}$$ into every line.

### Step 3: The same angle on a bigger circle

Keep one angle, 60°, and draw three circles around its tip, with the radii 1, 2 and 3.

| Radius | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Arc for 60° | 1.047 | 2.094 | 3.142 |
| Arc divided by radius | 1.047 | 1.047 | 1.047 |

{% include figure.html name="ang-same-angle" caption="One angle and three circles. The arc grows in step with the radius, so the arc divided by the radius is the same on all three. That number belongs to the angle." %}

The arc doubles when the radius doubles. So the arc divided by the radius does not change, and the formula of Step 2 says so too. Divide both sides by r:

$$\frac{s}{r} = \frac{\theta}{360} \cdot 2\pi$$

There is no r on the right side. The number on the left depends on the angle and on nothing else. It does not matter how large you draw the circle, and it does not matter whether you measure in metres or in inches, because the unit cancels in the fraction.

A number that an angle carries with it on every circle is a measure of that angle. It is the one that the opening asked for.

The **radian measure** of an angle is the arc that it cuts from a circle around its tip, divided by the radius of that circle.

$$\theta = \frac{s}{r}$$

The angle of 60° has the radian measure 1.047. The unit is called the **radian**, short rad. An angle of 1 radian cuts off an arc that is exactly as long as the radius. For an angle of more than one turn, s is the whole way along the circle line, with every round counted. For a turn with the clock the number gets a minus sign.

### Step 4: One radian, and how many make a turn

Cut a piece of string as long as the radius of a circle. Lay it along the circle line. The angle that it covers, seen from the centre, is 1 radian.

How many times does the string fit around the circle? The circle line is 2π radii long, and 2π is about 6.283. So six strings fit, and a gap of 0.283 of a string is left.

{% include figure.html name="ang-radian" caption="Left: a string as long as the radius, laid along the circle, covers 1 radian. Right: six such strings do not quite close the circle. A full turn is 2π radians, about 6.283." %}

| | Full turn | Half turn | Quarter turn |
| --- | --- | --- | --- |
| Degrees | 360° | 180° | 90° |
| Radians | 2π ≈ 6.283 | π ≈ 3.142 | π/2 ≈ 1.571 |

These are the numbers of the opening: 2π for the lap, π for one bend. They were radian measures all along.

One radian in degrees is a full turn divided by 2π:

$$1 \text{ rad} = \frac{360^\circ}{2\pi} \approx 57.3^\circ$$

You can see why it is a little under 60° without any calculation. Six equal triangles with all sides of length r fit around the centre of a circle, each with an angle of 60° at the centre. So a straight stick of length r, with both ends on the circle, covers exactly 60°. The string has the same length, but it is bent along the arc, and the bent way between two points is the longer way. So the string reaches a little less far: 57.3°.

### Step 5: From degrees to radians and back

Half a turn is 180°, and it is π radians. That one line converts everything.

$$180^\circ = \pi \text{ rad}$$

Lesson 1.10 changed units by multiplying with a fraction that is worth 1. Here the two fractions are $$\tfrac{\pi \text{ rad}}{180^\circ}$$ and $$\tfrac{180^\circ}{\pi \text{ rad}}$$. Pick the one in which the old unit cancels.

$$\begin{aligned} &45^\circ \cdot \frac{\pi \text{ rad}}{180^\circ} = \frac{\pi}{4} \text{ rad} \approx 0.785 \text{ rad} \\[4pt] &2 \text{ rad} \cdot \frac{180^\circ}{\pi \text{ rad}} \approx 114.6^\circ \end{aligned}$$

The angles that come up most often are simple parts of a half turn, and they are written with π and not as decimals.

| Degrees | 30° | 45° | 60° | 90° | 180° | 270° | 360° |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Radians | π/6 | π/4 | π/3 | π/2 | π | 3π/2 | 2π |
| As a decimal | 0.524 | 0.785 | 1.047 | 1.571 | 3.142 | 4.712 | 6.283 |

Do not learn this table by heart. Read π/6 as "a sixth of a half turn", and a sixth of 180° is 30°.

Two conventions come with the radian.

**A radian has no unit.** It is a length divided by a length, metres by metres, and the units cancel. An angle of 1.047 rad is the plain number 1.047. The word "rad" is written only to remind the reader what the number is.

**An angle without a unit sign is in radians.** Degrees always carry their sign. So "an angle of 2" means 2 radians, which is 114.6°. A program that is handed the number 30 as an angle takes it as 30 radians, which is four full turns and 279° more.

### Step 6: Arc and sector, with radians

Turn the definition $$\theta = \tfrac{s}{r}$$ around, and it gives the arc:

$$s = r\,\theta \qquad (\theta \text{ in radians})$$

Compare it with Step 2. There the arc was $$\tfrac{\theta}{360} \cdot 2\pi\,r$$, which is $$0.01745 \cdot r \cdot \theta$$ with θ in degrees. The factor 0.01745 was never part of the geometry. It was the price of counting 360 to a turn, and with radians it is gone.

Now the track takes one line. Two paths, one with radius r and one with radius $$r + w$$, turn through the same angle θ:

$$(r + w)\,\theta - r\,\theta = w\,\theta$$

The extra distance is the distance between the paths times the angle turned. For a lap that is $$1.22 \cdot 2\pi = 7.67$$ m, and for the single bend of the 200 m race it is $$1.22 \cdot \pi = 3.83$$ m. The radius of the bend does not appear.

The slice of the disc between the two sides of the angle is called a **sector**. Its area is the same share of the disc as the angle is of the full turn. The disc has the area πr², and the full turn is 2π:

$$A = \frac{\theta}{2\pi} \cdot \pi\,r^2 = \tfrac{1}{2}\,r^2\,\theta \qquad (\theta \text{ in radians})$$

A garden sprinkler swings back and forth through a quarter turn and throws its water 12 m far. The angle is π/2, about 1.571. The outer edge of the wet ground is an arc of $$12 \cdot 1.571 = 18.85$$ m, and the wet ground has the area $$\tfrac{1}{2} \cdot 12^2 \cdot 1.571 = 113.1$$ m².

### Step 7: Turning rates

A thing that keeps turning has a turning rate. The **angular speed** is the angle turned per unit of time, in radians per second. Its usual letter is ω, the Greek omega.

One turn a second is 2π radians a second. Machines are often rated in turns per minute, and one turn per minute is $$\tfrac{2\pi}{60}$$ radians a second, about 0.105.

Divide $$s = r\,\theta$$ by the time that the turning takes. On the left stands distance per time, the speed v of a point at the distance r from the axis. On the right stands r times the angular speed.

$$v = r\,\omega \qquad (\omega \text{ in radians per second})$$

All points of a rigid turning body have the same angular speed, because they all go round in the same time. Their speeds differ: a point twice as far from the axis moves twice as fast.

The Earth turns once in 86,164 seconds, measured against the stars. That is 23 hours, 56 minutes and 4 seconds, and problem 9 shows why it is not 24 hours.

$$\omega = \frac{2\pi}{86{,}164 \text{ s}} = 7.292 \cdot 10^{-5} \text{ rad/s}$$

A point on the equator is 6,378 km from the axis.

$$v = 6{,}378{,}000 \cdot 7.292 \cdot 10^{-5} = 465 \text{ m/s}$$

That is 1,674 km/h. You do not feel it, because the ground, the air and everything else around you move along.

Two more words belong here. The time for one turn is the **period**, $$T = \tfrac{2\pi}{\omega}$$. The number of turns per second is the **frequency**, $$f = \tfrac{\omega}{2\pi}$$. Lesson 6.4 uses both for waves.

### Step 8: Small angles and far-away things

A short arc of a big circle is nearly straight. So when you look at something far away, its width is nearly the arc of a circle around your eye, and the radius of that circle is the distance.

$$\begin{aligned} &\text{width} \approx \text{distance} \cdot \text{angle} \\[4pt] &(\text{angle in radians, and small}) \end{aligned}$$

{% include figure.html name="ang-small" caption="A far-away thing seen under a small angle. Its width is nearly the arc, and the arc is the distance times the angle in radians." %}

Hold your thumb up at arm's length. It is about 2 cm wide and about 60 cm from your eye, so it covers an angle of $$\tfrac{2}{60} = \tfrac{1}{30}$$ radian, which is a little under 2°. Measure your own. If a person of height 1.8 m looks just as tall as your thumb is wide, that person is about $$1.8 \cdot 30 = 54$$ m away. One thousandth of a radian is 1 m seen from 1 km, and the scales in binoculars are marked in this unit, or in one that is within a few per cent of it, for exactly this use.

How small is small enough? Compare the arc with the straight line between its two ends, which is called the **chord**. On a circle of radius 1:

| Angle | Arc | Chord | Chord is shorter by |
| --- | --- | --- | --- |
| 90° | 1.5708 | 1.4142 | 10% |
| 60° | 1.0472 | 1.0000 | 4.5% |
| 30° | 0.5236 | 0.5176 | 1.1% |
| 15° | 0.2618 | 0.2611 | 0.29% |
| 7.5° | 0.13090 | 0.13081 | 0.07% |

Each time the angle is halved, the difference falls to about a quarter. Below 15° the arc and the chord differ by less than 0.3%, which is finer than most measurements of a distance. The chords for 60° and 90° come from an equal-sided triangle and from Pythagoras' theorem. The others are worked out in problem 13, and lesson 6.14 explains the quarter.

## Where the formula comes from

**Why the arc divided by the radius is the same on every circle.** Enlarge a drawing by a factor k, as a copier does. Every length in it becomes k times as long. The angles stay as they are: a map and its enlargement show the same directions. A circle of radius r with an arc s becomes a circle of radius k r with an arc k s, under the same angle, and

$$\frac{k\,s}{k\,r} = \frac{s}{r}$$

Take the whole circle line as the arc. Then its length divided by the radius is the same for every circle that can be drawn. That fixed number is called 2π. So π is not a rule about circles to be learned. It is a number that can be measured with a tape and a tin, and that can be calculated: problem 13 gets it to three decimals with Pythagoras' theorem alone.

**The arc.** $$s = r\,\theta$$ is the definition of the radian, read from right to left.

**The sector.** Cut a sector with the arc s into n thin slices. A thin slice is nearly a triangle. Its height is r, and its base is nearly its own piece of arc, $$\tfrac{s}{n}$$. The table of Step 8 says how near: the thinner the slice, the smaller the difference between arc and chord.

{% include figure.html name="ang-sector" caption="A sector cut into thin slices. Each slice is nearly a triangle with the height r and a short piece of the arc as its base." %}

$$A \approx n \cdot \tfrac{1}{2} \cdot \frac{s}{n} \cdot r = \tfrac{1}{2}\,s\,r$$

The number of slices has cancelled, so the result does not depend on how fine the cut is. Do the many small errors add up to a large one? No. The table gives the error as a share. If every slice is off by 0.07%, then so is their sum, and with finer slices that share falls towards 0. So the "nearly" gets better without limit. With $$s = r\,\theta$$:

$$A = \tfrac{1}{2}\,r\,s = \tfrac{1}{2}\,r^2\,\theta$$

For the whole disc the arc is the whole circle line, $$s = 2\pi\,r$$, and the area is $$\tfrac{1}{2} \cdot r \cdot 2\pi\,r = \pi\,r^2$$. Archimedes proved the area of the disc in this way in the third century BC. Stage 10 turns "nearly, and better without limit" into an exact statement.

**The speed.** In a time t a body with the angular speed ω turns through the angle $$\theta = \omega\,t$$. A point at the distance r from the axis moves along the arc $$s = r\,\theta = r\,\omega\,t$$. Its speed is distance by time:

$$v = \frac{r\,\omega\,t}{t} = r\,\omega$$

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A full turn is 2π radians, because the circle line is 2π radii long. The arc is the radius times the angle, because that is what a radian is. Everything else is a share of the full circle: an angle θ is the share $$\tfrac{\theta}{2\pi}$$ of the turn, so the sector is that share of πr². If a formula for a circle carries a factor $$\tfrac{\pi}{180}$$, its angle is in degrees.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The width of the Moon

Seen from the Earth, the full Moon covers an angle of about 0.52°. Its distance is about 384,400 km. How wide is the Moon?

**Asked.** The diameter of the Moon in kilometres, from an angle and a distance.

**Plan.** The angle is small, so the width is nearly an arc of a circle around the eye with the distance as its radius (Step 8). Change the angle to radians, then use $$s = r\,\theta$$.

**Work.**

$$\theta = 0.52^\circ \cdot \frac{\pi}{180^\circ} = 0.009076$$

$$s = 384{,}400 \cdot 0.009076 = 3{,}489 \text{ km}$$

**Close.** Three checks.

Size. The Earth is 12,742 km across, so this Moon is a little more than a quarter of the Earth in width. That fits the pictures taken from space.

Arc against chord. At 7.5° the two differ by 0.07%, and by a quarter of that for every halving of the angle. At half a degree the difference is far below anything that matters here.

Digits. The angle was given to two digits. An angle of 0.515° gives 3,455 km and 0.525° gives 3,522 km, so the honest answer is "about 3,500 km". The measured diameter is 3,475 km, inside that range.

**Answer:** about 3,500 km.

### Example 2: A bicycle, from the pedals to the road

A cyclist turns the pedals 80 times a minute. The chainring at the pedals has 50 teeth and the sprocket at the back wheel has 17. The back wheel, with its tyre, has a radius of 0.335 m. How fast is the bicycle going?

**Asked.** The road speed in km/h.

**Plan.** The chain moves the same number of teeth past both wheels. That gives the turning rate of the back wheel. Change it to radians per second, and use $$v = r\,\omega$$ for a point on the tyre. A wheel that rolls without slipping moves forward as fast as its rim moves around its axle.

**Work.** One turn of the pedals pulls 50 teeth of chain. The sprocket has 17 teeth, so it turns $$\tfrac{50}{17} = 2.941$$ times, and the wheel with it. The wheel makes $$80 \cdot 2.941 = 235.3$$ turns a minute.

Your move: find the angular speed of the wheel in radians per second, and then the speed. Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

One turn is 2π radians, and a minute has 60 seconds.

$$\omega = 235.3 \cdot \frac{2\pi}{60} = 24.64 \text{ rad/s}$$

$$v = r\,\omega = 0.335 \cdot 24.64 = 8.254 \text{ m/s}$$

In km/h that is $$8.254 \cdot 3.6 = 29.7$$.

</details>

**Close.** Go another way, without radians. One turn of the wheel rolls one circle line of the tyre along the road, $$2\pi \cdot 0.335 = 2.105$$ m. One turn of the pedals gives 2.941 turns of the wheel, which is 6.19 m. At 80 turns a minute the bicycle covers $$80 \cdot 6.19 = 495$$ m a minute, and $$495 \cdot 60 = 29{,}700$$ m an hour. The two ways agree. The speed also fits a quick ride on a flat road.

**Answer:** about 29.7 km/h.

### Example 3: Off the usual path. How far has the robot turned?

A small robot drives on two wheels that are 0.34 m apart, one on each side. A sensor on each wheel counts how far that wheel has rolled. During one smooth curve to the left, the left wheel rolls 1.180 m and the right wheel 1.714 m. Through which angle has the robot turned, and how tight was the curve?

There is no circle in the question, no radius and no angle. Here is the plan. Both wheels go around the same centre, which nobody has marked, and they turn around it by the same angle θ. Call the distance from that centre to the middle of the robot R. The left wheel runs on a circle of radius $$R - 0.17$$ and the right wheel on a circle of radius $$R + 0.17$$. Write $$s = r\,\theta$$ for each wheel and see what the two equations give.

{% include figure.html name="ang-robot" caption="The two wheels of the robot run on two circles around the same centre. The outer arc is longer than the inner one by the distance between the wheels times the angle." %}

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

$$\begin{aligned} &1.180 = (R - 0.17)\,\theta \\[4pt] &1.714 = (R + 0.17)\,\theta \end{aligned}$$

Subtract the first from the second. The unknown R drops out.

$$\begin{aligned} &1.714 - 1.180 = 0.34\,\theta \\[4pt] &\text{so}\quad \theta = \frac{0.534}{0.34} = 1.571 \end{aligned}$$

That is the radian measure, because both equations were written with $$s = r\,\theta$$, which holds for radians only. In degrees it is $$1.571 \cdot \tfrac{180}{\pi} = 90.0^\circ$$. The robot has made a quarter turn to the left.

Add the two equations, and the 0.17 drops out.

$$2.894 = 2\,R\,\theta \qquad\text{so}\qquad R = \frac{2.894}{2 \cdot 1.571} = 0.921 \text{ m}$$

**Check.** The left wheel runs on a circle of radius $$0.921 - 0.17 = 0.751$$ m, and $$0.751 \cdot 1.571 = 1.180$$ m. That is its measured distance.

**The wrong turn.** Most people stop at the start: "The centre of the curve is not given, so the angle cannot be found." The centre is not needed. It is the track of the opening once more: two paths a fixed distance apart, turned through the same angle, differ by that distance times the angle. A second wrong turn comes at the end, when 1.571 is reported as "about 1.6 degrees". A robot whose outer wheel has gone half a metre further than its inner wheel has clearly turned by more than that.

*How to notice:* an arc divided by its own radius is an angle in radians, always, and so is the difference of two arcs divided by the difference of their radii. And 1.571 is a number you know: it is π/2.

**Answer:** the robot has turned 1.571 rad, a quarter turn of 90° to the left, on a curve of radius 0.92 m.

</details>

## What people get wrong

- **"Radians are for mathematicians, and degrees are for real work."** The formulas of real work are the ones that need radians: arc, sector, the speed of a rim, the size of a far-away thing. *How to notice:* look for a 180 or a 360. A formula about turning that has neither expects radians.
- **Degrees put into $$s = r\,\theta$$.** A quarter circle of radius 12 m does not have an arc of $$12 \cdot 90 = 1{,}080$$ m. *How to notice:* compare with the whole circle. Up to one full turn, no arc is longer than 2πr, which is about 6.3 radii, and no sector is larger than πr².
- **"π is 180."** The number π is 3.14159 and nothing else. What is true is that π radians are 180 degrees. *How to notice:* write the units, $$\pi \text{ rad} = 180^\circ$$, and never the bare equation.
- **The 2π lost between turns and radians.** A motor at 3,000 turns a minute does not have ω = 3,000. It turns through $$3{,}000 \cdot 2\pi$$ radians a minute, which is 314 rad/s. *How to notice:* check $$v = r\,\omega$$ the slow way, as circle line times turns per second, as the Close of Example 2 did.
- **Width equals distance times angle, for any angle.** The rule replaces a straight width by an arc. At 90° that is 10% wrong. *How to notice:* the table of Step 8. Under 15° the rule is good to 0.3%.
- **Whole turns thrown away when they count.** 1,000° and 280° point the same way. A wheel that has turned 1,000° has rolled much further than one that has turned 280°. *How to notice:* ask whether the question is about a direction or about a distance.
- **0.5° read as 50′, or 30′ read as 0.3°.** Minutes run to 60, so 0.5° is 30′. *How to notice:* convert through the fraction, $$30' = \tfrac{30}{60}$$ of a degree.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Convert.

- (a) 72° to radians, exactly and as a decimal
- (b) 5π/6 to degrees
- (c) 2.5 rad to degrees
- (d) −450° to turns and to radians
- (e) A wheel has turned through 1,000°. Give the angle in radians. In which direction does a spoke point now, compared with before?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$72^\circ \cdot \tfrac{\pi}{180^\circ} = \tfrac{2\pi}{5} \approx 1.257$$. It is a fifth of a turn.

(b) $$\tfrac{5\pi}{6} \cdot \tfrac{180^\circ}{\pi} = 150^\circ$$. Five sixths of a half turn.

(c) $$2.5 \cdot \tfrac{180^\circ}{\pi} \approx 143.2^\circ$$.

(d) $$\tfrac{-450}{360} = -1.25$$ turns: one and a quarter turns with the clock. In radians $$-1.25 \cdot 2\pi = -\tfrac{5\pi}{2} \approx -7.854$$.

(e) $$1000^\circ \cdot \tfrac{\pi}{180^\circ} \approx 17.45$$ rad. The spoke points 280° against the clock from where it was, because $$1000 = 2 \cdot 360 + 280$$. That is the same direction as 80° with the clock.

**Check.** (c) 2.5 rad is less than π ≈ 3.14, so the angle must be less than 180°. It is. (e) 17.45 divided by 2π is 2.78 turns, and 0.78 of a turn is 280°.

**Answer:** (a) 2π/5 ≈ 1.257 rad. (b) 150°. (c) 143.2°. (d) −1.25 turns, −5π/2 ≈ −7.854 rad. (e) 17.45 rad, and the spoke points 280° further round.

</details>

**2.** The wiper of a car swings through 110°. The rubber blade is fixed to the outer part of the arm, from 0.15 m to 0.60 m from the pivot.

- (a) How far does the tip of the blade travel in one swing?
- (b) Which area of the glass does the blade wipe?

<details class="check" markdown="1">
<summary>Solution</summary>

In radians the swing is $$110 \cdot \tfrac{\pi}{180} = 1.920$$.

(a) The tip is 0.60 m from the pivot: $$s = 0.60 \cdot 1.920 = 1.152$$ m.

(b) The wiped area is a large sector with a small sector taken out.

$$\begin{aligned} A &= \tfrac{1}{2} \cdot 0.60^2 \cdot 1.920 - \tfrac{1}{2} \cdot 0.15^2 \cdot 1.920 \\[4pt] &= \tfrac{1}{2} \cdot 1.920 \cdot (0.36 - 0.0225) = 0.324 \text{ m}^2 \end{aligned}$$

**Check.** A full ring between the two radii has the area $$\pi\,(0.36 - 0.0225) = 1.060$$ m². The swing is $$\tfrac{110}{360} = 0.306$$ of a turn, and $$0.306 \cdot 1.060 = 0.324$$ m².

**Answer:** (a) 1.15 m. (b) 0.324 m².

</details>

**3.** A station clock has a second hand 0.30 m long.

- (a) How fast does the tip of the second hand move?
- (b) Through which angle does the minute hand turn in 25 minutes? Give it in radians, with its sign.
- (c) What is the angular speed of the hour hand in radians per second, and in degrees per minute?
- (d) At 12 o'clock the minute hand and the hour hand point the same way. How long is it until they do so again?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The second hand makes one turn in 60 s, so $$\omega = \tfrac{2\pi}{60} = 0.1047$$ rad/s and $$v = 0.30 \cdot 0.1047 = 0.0314$$ m/s. That is about 3 cm a second.

(b) The minute hand turns 360° in 60 minutes, which is 6° a minute. In 25 minutes that is 150°, or $$\tfrac{5\pi}{6} \approx 2.618$$ rad. The hand turns with the clock, so the angle is −2.618 rad.

(c) The hour hand makes one turn in 12 hours, which is 43,200 s: $$\omega = \tfrac{2\pi}{43{,}200} = 1.454 \cdot 10^{-4}$$ rad/s. In degrees: 360° in 720 minutes is 0.5° a minute.

(d) The minute hand gains on the hour hand by $$6 - 0.5 = 5.5^\circ$$ a minute. They point the same way again when the minute hand has gained a full turn: $$\tfrac{360}{5.5} = 65.45$$ minutes, which is 1 hour, 5 minutes and 27 seconds.

**Check.** (d) After 65.45 minutes the hour hand has turned $$0.5 \cdot 65.45 = 32.7^\circ$$ and the minute hand $$6 \cdot 65.45 = 392.7^\circ$$, which is one turn and 32.7°. They agree. It is a little after five past one, as on any clock face.

**Answer:** (a) 0.0314 m/s. (b) −5π/6 ≈ −2.618 rad. (c) 1.454 · 10⁻⁴ rad/s, which is 0.5° a minute. (d) 65.45 minutes.

</details>

**4.** Minutes and seconds of arc.

- (a) Write the latitude 48° 51′ 24″ in radians.
- (b) Write 0.3 rad in degrees, minutes and seconds.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Step 1 found 48.8567°. Then $$48.8567 \cdot \tfrac{\pi}{180} = 0.8527$$ rad.

(b) $$0.3 \cdot \tfrac{180}{\pi} = 17.1887^\circ$$. The whole part is 17°. The rest, 0.1887°, is $$0.1887 \cdot 60 = 11.32$$ minutes. The whole part is 11′, and the rest, 0.32′, is $$0.32 \cdot 60 = 19$$ seconds.

**Check.** (b) Back again: $$17 + \tfrac{11}{60} + \tfrac{19}{3600} = 17.1886^\circ$$, and that times $$\tfrac{\pi}{180}$$ is 0.3000.

**Answer:** (a) 0.8527 rad. (b) 17° 11′ 19″.

</details>

### In the wild

**5.** About 240 BC Eratosthenes measured the Earth, as later writers report it. At noon on midsummer day the Sun stood straight overhead in Syene, and in Alexandria its rays met a vertical post at an angle of one fiftieth of a full turn. Alexandria was taken to lie 5,000 stadia due north of Syene. The Sun is so far away that its rays arrive parallel, so the angle at the post is the angle between the two towns as seen from the centre of the Earth.

- (a) What is the angle in degrees and in radians?
- (b) How long is the circle line of the Earth in stadia, and its radius?
- (c) A stadion was a length of about 157.5 m by one modern estimate and about 185 m by another. What does each give in kilometres? The value of today is 40,008 km around the poles.
- (d) How good was the measurement?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{360^\circ}{50} = 7.2^\circ$$, and $$\tfrac{2\pi}{50} = 0.1257$$ rad.

(b) The arc of 5,000 stadia is one fiftieth of the circle line, so the circle line is $$50 \cdot 5{,}000 = 250{,}000$$ stadia. The radius is the circle line divided by 2π: $$\tfrac{250{,}000}{2\pi} = 39{,}790$$ stadia, to the nearest ten.

(c) $$250{,}000 \cdot 0.1575 = 39{,}375$$ km, and $$250{,}000 \cdot 0.185 = 46{,}250$$ km.

(d) It cannot be decided. With the short stadion the result is 1.6% below the value of today. With the long one it is 15.6% above it. Both stadia were in use, and the texts do not say which was meant. The method is sound either way, and it needs only one angle and one distance.

**Check.** (b) The radius is also the arc divided by the angle in radians: $$\tfrac{5{,}000}{0.12566} = 39{,}790$$ stadia. The two ways agree.

**Answer:** (a) 7.2°, 0.1257 rad. (b) 250,000 stadia around, radius about 39,790 stadia. (c) 39,375 km or 46,250 km. (d) Between 1.6% too small and 15.6% too large, and the sources do not settle which.

</details>

**6.** The metre was first defined so that the distance from the pole to the equator, along a line of longitude, is 10,000 km. The nautical mile was defined as the length of one minute of arc of latitude.

- (a) How long is a nautical mile by these two definitions? Compare with today's fixed value, 1,852 m.
- (b) A ship sails due north from latitude 35° 12′ N to 37° 48′ N. How far is that in nautical miles and in kilometres?
- (c) A knot is one nautical mile an hour. How long does the ship take at 12 knots?
- (d) Use $$s = r\,\theta$$ with one minute of arc and 1,852 m to get the radius of the Earth.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From pole to equator is a quarter turn, 90°, which is $$90 \cdot 60 = 5{,}400$$ minutes of arc. So one minute is $$\tfrac{10{,}000}{5{,}400} = 1.852$$ km. It agrees with the fixed value.

(b) $$37^\circ\,48' - 35^\circ\,12' = 2^\circ\,36' = 156'$$. That is 156 nautical miles, and $$156 \cdot 1.852 = 288.9$$ km. No formula was needed: on a line of longitude a difference in latitude is a distance.

(c) $$\tfrac{156}{12} = 13$$ hours.

(d) One minute of arc is $$\tfrac{1}{60} \cdot \tfrac{\pi}{180} = 2.9089 \cdot 10^{-4}$$ rad. Then $$r = \tfrac{s}{\theta} = \tfrac{1.852}{2.9089 \cdot 10^{-4}} = 6{,}367$$ km.

**Check.** (d) The radius of Step 7, 6,378 km, is measured at the equator, and the Earth is slightly flattened. 6,367 km is the right size for the average along a line of longitude.

**Answer:** (a) 1.852 km. (b) 156 nautical miles, 288.9 km. (c) 13 hours. (d) About 6,367 km.

</details>

**7.** A healthy eye can just tell two points apart when they are 1 minute of arc apart. The letters on the "normal sight" line of an eye chart are built for that: read from 6 m away, each letter is 5 minutes of arc tall, and its strokes are 1 minute of arc thick.

- (a) How tall is such a letter, and how thick are its strokes?
- (b) A phone is held 30 cm from the eye. How small must a dot of the screen be so that it is 1 minute of arc wide? How many such dots fit into one inch, 25.4 mm?

<details class="check" markdown="1">
<summary>Solution</summary>

One minute of arc is $$2.909 \cdot 10^{-4}$$ rad, as in problem 6. The angles are tiny, so width is distance times angle.

(a) Height: $$6{,}000 \text{ mm} \cdot 5 \cdot 2.909 \cdot 10^{-4} = 8.7$$ mm. Stroke: a fifth of that, 1.75 mm.

(b) $$300 \text{ mm} \cdot 2.909 \cdot 10^{-4} = 0.0873$$ mm. In one inch fit $$\tfrac{25.4}{0.0873} = 291$$ dots.

**Check.** (b) The phone is 20 times nearer than the chart, so the dot must be 20 times smaller than the stroke: $$\tfrac{1.75}{20} = 0.0875$$ mm. That agrees, to the rounding.

**Answer:** (a) 8.7 mm tall, with strokes of 1.75 mm. (b) 0.087 mm, about 290 dots to the inch. Screens with more dots than that look smooth at this distance.

</details>

**8.** A long-playing record turns at a fixed rate of 33⅓ turns a minute. The groove starts 146 mm from the centre and ends 60 mm from it. A compact disc is read the other way round: the track passes the laser at a fixed speed of 1.3 m/s, starting 25 mm from the centre and ending 58 mm from it.

- (a) How fast does the groove of the record pass the needle at the start and at the end?
- (b) How many turns a minute must the compact disc make at the start and at the end?
- (c) One of the two stores the same amount of sound on every centimetre of its track. Which?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\omega = \tfrac{100}{3} \cdot \tfrac{2\pi}{60} = 3.491$$ rad/s. At the start $$v = 0.146 \cdot 3.491 = 0.510$$ m/s, and at the end $$v = 0.060 \cdot 3.491 = 0.209$$ m/s.

(b) Now v is fixed and ω is wanted: $$\omega = \tfrac{v}{r}$$. At the start $$\tfrac{1.3}{0.025} = 52.0$$ rad/s. One turn is 2π radians, so that is $$\tfrac{52.0}{2\pi} \cdot 60 = 497$$ turns a minute. At the end $$\tfrac{1.3}{0.058} = 22.4$$ rad/s, which is 214 turns a minute.

(c) The compact disc. Its track passes at a fixed speed, so every second of sound takes the same 1.3 m. On the record a second of sound takes 51 cm of groove at the start and 21 cm at the end.

**Check.** (a) The two speeds must stand in the ratio of the radii: $$\tfrac{0.510}{0.209} = 2.44$$ and $$\tfrac{146}{60} = 2.43$$. (b) The two turning rates must stand in the inverse ratio of the radii: $$\tfrac{497}{214} = 2.32$$ and $$\tfrac{58}{25} = 2.32$$.

**Answer:** (a) 0.510 m/s and 0.209 m/s. (b) 497 and 214 turns a minute. (c) The compact disc.

</details>

**9.** The Earth goes around the Sun once in 365.25 days, on a path that is nearly a circle of radius 149.6 million km. It also turns on its axis once in 86,164 s, measured against the stars (Step 7). Both turns go the same way round.

- (a) How fast does the Earth move along its path, in km/s?
- (b) Through which angle does the Earth move around the Sun in one day?
- (c) After one turn against the stars, the Sun is not yet back in the same place in the sky, because the Earth has moved on by the angle of (b). The Earth has to turn that much further. How long does the extra turning take?
- (d) What do you get for the time from noon to noon?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The angular speed around the Sun is $$\tfrac{2\pi}{365.25 \cdot 86{,}400 \text{ s}} = 1.991 \cdot 10^{-7}$$ rad/s. Then $$v = 149.6 \cdot 10^6 \cdot 1.991 \cdot 10^{-7} = 29.8$$ km/s.

(b) $$\tfrac{360^\circ}{365.25} = 0.9856^\circ$$, a little under one degree a day. In radians it is 0.01720.

(c) The Earth turns 360° in 86,164 s, which is $$\tfrac{360}{86{,}164} = 0.004178^\circ$$ a second. The extra 0.9856° take $$\tfrac{0.9856}{0.004178} = 236$$ s. That is 3 minutes and 56 seconds.

(d) $$86{,}164 + 236 = 86{,}400$$ s, which is 24 hours. The day of the clock is the day of the Sun, taken as an average over the year. (The real path is not quite a circle and the axis is tilted, so single days differ from it by up to half a minute.) The stars rise 3 minutes and 56 seconds earlier every evening, and after a year they have gained a full day.

**Check.** (d) Count turns. In a year the Sun crosses the sky 365.25 times. Against the stars the Earth must then have turned 366.25 times, one more, because the trip around the Sun undoes one turn. And $$366.25 \cdot 86{,}164 = 31{,}557{,}565$$ s, against $$365.25 \cdot 86{,}400 = 31{,}557{,}600$$ s. The two counts agree to 35 seconds in a year, and that is the rounding of 86,164.

**Answer:** (a) 29.8 km/s. (b) 0.9856°, or 0.0172 rad. (c) 236 s. (d) 86,400 s, which is 24 hours.

</details>

**10.** Pilots use a rule of thumb, the "1 in 60 rule": if you are 1° off your course, then after 60 miles you are 1 mile off your track.

- (a) What does $$s = r\,\theta$$ give for 1° and 60 miles? By how many per cent is the rule off?
- (b) Why does the rule say 60 and not some other number?
- (c) After 240 miles a plane is 6 miles to the left of where it should be. By which angle was its course off? Answer with the rule and with radians.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$s = 60 \cdot \tfrac{\pi}{180} = 1.047$$ miles. The rule says 1 mile, which is 4.5% too little.

(b) The distance off track is the distance flown times the angle in radians. An angle in degrees has to be divided by $$\tfrac{180}{\pi} = 57.3$$ first. The rule divides by 60, because 60 is easy to divide by in the head and is close to 57.3.

(c) By the rule: 6 miles in 240 is 1.5 miles in 60, so 1.5°. In radians: $$\theta = \tfrac{6}{240} = 0.025$$, which is $$0.025 \cdot 57.3 = 1.43^\circ$$.

**Check.** (c) The two answers differ by 4.5%, like the rule itself. The angle is small, so replacing the straight offset by an arc costs nothing that could be noticed.

**Answer:** (a) 1.047 miles, so the rule is 4.5% low. (b) Because one radian is 57.3°, close to 60. (c) 1.5° by the rule, 1.43° by calculation.

</details>

### Stretch

**11.** A rope lies tight around the equator of the Earth, 40,075 km long. Somebody lengthens it by 1 m and lifts it evenly all the way round.

- (a) How high above the ground does the rope now hang? Guess first.
- (b) The same is done with a rope around a football of radius 11 cm. How far does that rope stand off?
- (c) You walk once around the equator. How much further does your head travel than your feet, if you are 1.75 m tall?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write r for the radius of the Earth and h for the height. The longer rope is the circle line of a circle of radius $$r + h$$.

$$\begin{aligned} &2\pi\,(r + h) - 2\pi\,r = 1 \\[4pt] &\text{so}\quad h = \frac{1}{2\pi} = 0.159 \text{ m} \end{aligned}$$

About 16 cm. A cat walks under it.

(b) The radius dropped out in (a). So the answer is the same: 15.9 cm.

(c) Now the difference of the radii is known and the difference of the circle lines is wanted: $$2\pi \cdot 1.75 = 11.0$$ m.

**The wrong turn.** Almost everybody guesses a gap far too small to see, because 1 m seems like nothing next to 40,075 km. But the question is not about a share of the length. Each metre of radius costs 2π metres of rope, on any circle, and so each metre of rope buys $$\tfrac{1}{2\pi}$$ metres of radius. It is the algebra of the opening: the runner in the next lane runs 2π times 1.22 m further, whatever the radius of the bend.

**Answer:** (a) 15.9 cm. (b) 15.9 cm as well. (c) 11.0 m.

</details>

**12.** Find the mistake. A camera watches a yard. It sees a sector of 110° and reaches 25 m. The installer notes the area covered:

$$A = \tfrac{1}{2}\,r^2\,\theta = \tfrac{1}{2} \cdot 25^2 \cdot 110 = 34{,}375 \text{ m}^2$$

- (a) Which check shows at once that this cannot be right?
- (b) What is the mistake, and what is the area?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A camera that saw all around would cover a disc of $$\pi \cdot 25^2 = 1{,}963$$ m². A sector cannot be larger than the whole disc, and 34,375 m² is more than 17 times as large.

(b) The formula $$\tfrac{1}{2}\,r^2\,\theta$$ needs the angle in radians, and 110 is in degrees. With $$110 \cdot \tfrac{\pi}{180} = 1.920$$:

$$A = \tfrac{1}{2} \cdot 625 \cdot 1.920 = 600 \text{ m}^2$$

**Check.** As a share: $$\tfrac{110}{360} \cdot 1{,}963 = 600$$ m². The wrong value is too large by the factor $$\tfrac{180}{\pi} = 57.3$$, and $$600 \cdot 57.3 = 34{,}380$$.

**Answer:** (a) The sector came out larger than the full disc. (b) The angle was put in as degrees. The area is 600 m².

</details>

**13.** The chords in the table of Step 8, and the number π. All circles in this problem have the radius 1.

{% include figure.html name="ang-chord" caption="A chord of length c, and the two chords of the half angle. The line from the centre through the middle of the chord has the length h up to the chord and 1 − h beyond it." %}

- (a) Explain the chords for 60° and for 90° in the table.
- (b) A chord has the length c. The line from the centre to its middle meets the chord at a right angle. Use Pythagoras' theorem to find the length h of that line. Then use it once more to show that the chord of half the angle has the length $$\sqrt{2 - \sqrt{4 - c^2}}$$.
- (c) Start with $$c = 1$$ for 60° and find the chords for 30°, 15°, 7.5° and 3.75°.
- (d) Ninety-six chords of 3.75° make a closed figure with 96 corners inside the circle. Its outline is shorter than the circle line, which is 2π. What does that say about π? Do the same for 6, 12, 24 and 48 corners.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For 60°, the two radii and the chord make a triangle with two sides of length 1 and an angle of 60° between them. The other two angles are equal and add up to 120°, so all three angles are 60° and all three sides are equal: the chord is 1. For 90°, the two radii are the short sides of a right triangle and the chord is its long side: $$\sqrt{1^2 + 1^2} = \sqrt 2 = 1.4142$$.

(b) Half the chord, the line h and a radius make a right triangle with the radius as its long side.

$$h^2 + \left(\frac{c}{2}\right)^2 = 1 \qquad\text{so}\qquad h = \sqrt{1 - \frac{c^2}{4}}$$

The line goes on to the circle and meets it in the middle of the arc. The piece beyond the chord has the length $$1 - h$$. That piece and half the chord are the short sides of a second right triangle, and its long side is the chord d of the half angle.

$$d^2 = \left(\frac{c}{2}\right)^2 + (1 - h)^2 = \frac{c^2}{4} + 1 - 2h + h^2$$

Put in $$h^2 = 1 - \tfrac{c^2}{4}$$. The two terms with c² cancel.

$$d^2 = 2 - 2h = 2 - 2\sqrt{1 - \frac{c^2}{4}} = 2 - \sqrt{4 - c^2}$$

(c)

| Angle | 60° | 30° | 15° | 7.5° | 3.75° |
| --- | --- | --- | --- | --- | --- |
| Chord | 1 | 0.517638 | 0.261052 | 0.130806 | 0.065438 |

The first step is $$\sqrt{2 - \sqrt 3} = \sqrt{0.267949} = 0.517638$$. Keep six decimals. The formula takes the difference of two nearly equal numbers, and that loses digits, as in lesson 5.11.

(d) The outline is $$96 \cdot 0.065438 = 6.282$$, and it is less than 2π. So π is more than 3.141.

| Corners | 6 | 12 | 24 | 48 | 96 |
| --- | --- | --- | --- | --- | --- |
| Half the outline | 3 | 3.106 | 3.133 | 3.139 | 3.141 |

The values climb towards π = 3.14159, and each step removes about three quarters of what is missing. Archimedes carried this out with 96 corners, inside the circle and outside it, and found that π lies between $$3\tfrac{10}{71}$$ and $$3\tfrac{1}{7}$$, which is between 3.1408 and 3.1429.

**Check.** (c) Each chord must be a little more than half the one before, because the straight way is shorter than the way round the corner: 0.517638 is more than 0.5, 0.261052 is more than 0.258819, and so on.

**Answer:** (c) 0.517638, 0.261052, 0.130806, 0.065438. (d) π is more than 3.141.

</details>

## In a paper

J. Borenstein and L. Feng, "Measurement and Correction of Systematic Odometry Errors in Mobile Robots", IEEE Transactions on Robotics and Automation, volume 12, 1996.

A robot on two driven wheels can work out where it is by counting how far each wheel has rolled, as the robot of Example 3 did. This is called odometry. The paper is about the two faults that spoil it most: a wrong value for the distance b between the wheels, and two wheels that are not quite the same size. For a turn on the spot the two wheels roll in opposite directions, each on a circle of radius b/2 around the middle of the robot, and the paper writes the angle of such a turn as the arc of the left wheel divided by that radius. In today's notation, with $$U_L$$ for the arc:

$$\tau_n = \frac{U_L}{b/2}$$

It also says why the distance between the wheels matters:

> The wheelbase must be known in order to compute the number of differential encoder pulses that correspond to a certain amount of rotation of the vehicle.

The authors let a robot drive a square of 4 m by 4 m, five times each way round, and measured where it ended. From that they worked out the two faults and corrected them in the program. The caption of their Figure 11 gives the values:

> Before calibration: b=340.00 mm, DR/DL = 1.00000
>
> After calibration: b=336.17 mm, DR/DL = 1.00084

Here DR and DL are the diameters of the right and the left wheel. With this lesson you can say what the two corrections mean on the floor.

**The distance between the wheels.** For a quarter turn on the spot, the program lets each wheel roll the arc $$\tfrac{\pi}{2} \cdot 170 = 267.04$$ mm, because it takes b/2 to be 170 mm. The true radius is $$\tfrac{336.17}{2} = 168.085$$ mm. So the true angle is

$$\frac{267.04}{168.085} = 1.5887 \text{ rad} = 91.03^\circ$$

The robot turned 1.03° too far at every corner of the square. The paper gets the same from its equation (4.26), in which the angle is inversely proportional to b: $$90^\circ \cdot \tfrac{340}{336.17} = 91.03^\circ$$. One degree looks harmless. But 1.03° is 0.018 rad, and on the next side of the square, 4,000 mm long, it puts the robot $$4{,}000 \cdot 0.018 = 72$$ mm to the side.

**The wheels.** The right wheel is larger than the left by 0.084%. When both wheels make the same number of turns, the right one rolls further by that share, and the robot curves to the left. This is Example 3 with the unknown the other way round: the arcs stand in the ratio of the radii of their circles, $$R + 170$$ and $$R - 170$$.

$$\begin{aligned} &\frac{R + 170}{R - 170} = 1.00084 \\[4pt] &\text{so}\quad R = 170 \cdot \frac{2.00084}{0.00084} = 404{,}900 \text{ mm} \end{aligned}$$

The robot that was told to drive straight drove on a circle of radius 405 m. On one side of the square it turned by $$\tfrac{4}{405} = 0.0099$$ rad, which is 0.57°. The paper's equation (4.22) is this ratio.

Before the correction the robot ended 317 mm from where it believed it was, after a drive of 16 m. That is the average of five runs in the worse of the two directions. After the correction it was 21 mm. The authors sum up what the method can see:

> even minute mechanical inaccuracies, such as wheel diameters that differ by as little as 0.1% can be isolated and identified. Yet, a conventional measuring tape is all that is needed to conduct the experiment.

The steps of the paper that turn the end points of the square into the two faults use sine and cosine of small angles, and at one point the paper notes that one of its angles "is measured in [rad]" for that reason. Its final formulas carry a factor of 180°/π to give the answer in degrees. After lesson 6.14 you can read those steps too.

## In code

Optional. Nothing later depends on it.

```python
"""Angles: degrees and radians, and the turn of a robot on two wheels."""

import math


def wrap(angle):
    """The same direction as an angle, between -pi (not included) and pi."""
    return math.pi - (math.pi - angle) % (2 * math.pi)


def turn(left, right, base):
    """Angle turned in radians, left positive, and the radius of the curve."""
    angle = (right - left) / base
    radius = math.inf if angle == 0 else (left + right) / (2 * angle)
    return angle, radius


if __name__ == "__main__":
    angle, radius = turn(1.180, 1.714, 0.34)
    print(round(angle, 4), round(math.degrees(angle), 2), round(radius, 4))
    print(round(math.radians(0.52) * 384_400))
    print(round(math.degrees(wrap(math.radians(1000))), 1))
```

```text
1.5706 89.99 0.9213
3489
-80.0
```

The first line is Example 3 and the second is Example 1. The third is problem 1(e): 1,000° points the same way as −80°, which is 280° the other way round. Programs keep a direction between −π and π, so that the short way round is always the one that is stored.

**Your turn.** The robot of the paper turns on the spot: the left wheel rolls 267.04 mm backwards and the right wheel 267.04 mm forwards. Use `turn` to find the angle in degrees for a distance of 340 mm between the wheels and for 336.17 mm. What does the function give for the radius, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
for base in (340.0, 336.17):
    angle, radius = turn(-267.04, 267.04, base)
    print(base, round(math.degrees(angle), 2), radius)
```

```text
340.0 90.0 0.0
336.17 91.03 0.0
```

The radius is 0, because the middle of the robot does not move in a turn on the spot. The second angle is the 91.03° of the paper.

</details>
