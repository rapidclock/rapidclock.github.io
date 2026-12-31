---
title: "Integrals Along a Path"
description: "A scooter stands between two arms of its parking zone, and the app has only a list of eight corners. How does it know whether the scooter is inside? It lets somebody walk round the border and counts how often they have gone round the scooter. This lesson turns that walk into an integral: each small step is multiplied by the value of a function and added up. You learn to calculate such integrals with a timetable and without one, when the way matters and when only the two ends do, why one over z is the one power that does not come home, and why a bar measures an area. With it you see why a small wheel on a rod can measure a meadow on a map, find how much water runs into a hole in a meadow, and repair a zone in which one was allowed to park in the playground. A crank with a magnet, the lines of a fingertip, a mountain seen by radar, the work of a heart and a picture on two nails follow. In the paper, a cat with holes in her side gets an inside."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/complex-analysis/analytic-functions-as-maps/
  - /math/vector-calculus/line-integrals/
  - /math/complex-numbers/functions-of-a-complex-number/
next:
  - /math/complex-analysis/cauchys-theorem/
---

## The problem

Lior has parked a hired scooter in the yard behind the library. To the left there is a green parking zone, to the right as well, and in front of the scooter, too. Lior walks away. The telephone buzzes: *You have parked outside the zone. Fee: 10 euros.*

{% include figure.html name="ip-zone" caption="The zone of the app, with its eight corners. One unit is ten metres. The scooter stands at 0, between the two arms." %}

One look at the map shows that the app is right. The scooter stands in the gap between two arms of the zone. But the app has never had a look at anything. It has a list of eight pairs of numbers, and one more pair for the scooter:

$$\begin{aligned} &-3-2i,\ \ 4-2i,\ \ 4+3i,\ \ 2+3i, \\[4pt] &2-i,\ \ -1-i,\ \ -1+3i,\ \ -3+3i \end{aligned}$$

*From these eight numbers it has to find out whether a point is inside.* Zone to the left and to the right proves nothing. The nearest corner proves nothing. The middle of all corners proves nothing. And a real zone has not eight corners but eight hundred, with bays and arms and rings.

**How can a list of corners know what is inside?**

## Building the idea

### Step 1: Stand still, and look at somebody who walks round

Put yourself on the place of the scooter, and let a friend walk along the border of the zone, once round, back to the start. Keep your eyes on the friend.

If you stand **inside**, you have to turn once round your own axis. There is no way out: your friend passes in front of you, beside you, behind you.

If you stand **outside**, you turn to the left, and then back to the right. Whatever the friend does, at the end you have turned by nothing at all. For the friend has never been all the way round you.

So it is enough to add up angles. With complex numbers one angle is one division (lesson 7.4). If p is your place and the friend walks straight on from the corner a to the corner b, you turn by the angle of

$$\frac{b-p}{a-p}$$

Lior's scooter stands at p = 0. From −3 − 2i to 4 − 2i, for example:

$$\frac{4-2i}{-3-2i} = \frac{(4-2i)(-3+2i)}{13} = \frac{-8+14i}{13}$$

Its angle is 119.7°. Do this for all eight sides:

| walk to | turn at 0 | turn at 3 |
| --- | --- | --- |
| 4 − 2i | 119.7° | 98.1° |
| 4 + 3i | 63.4° | 135.0° |
| 2 + 3i | 19.4° | 36.9° |
| 2 − i | −82.9° | 116.6° |
| −1 − i | −108.4° | −31.0° |
| −1 + 3i | −116.6° | −50.9° |
| −3 + 3i | 26.6° | 10.3° |
| −3 − 2i | 78.7° | 45.0° |
| **sum** | **0°** | **360°** |

(The columns are rounded, so the last digit may be off by one.) At 0 the sum is 0: outside. At 3, in the right arm, it is a full turn: inside. *The app has never seen the map. It has turned round on the spot.*

The number of full turns is called the **winding number** of the border about the place p. Turns to the left count as positive, turns to the right as negative.

{% include viz.html type="function-plot" family="watcher" caption="A friend walks along a border, and you stand at the marked place and look. The curve round your place is your own turning." %}

*Try it:* choose the zone with the gap and let the friend walk to the end, with you at 0 and then at 3. Then take the star. In its middle the winding number is 2.

### Step 2: One small step, divided by the distance

Zones with straight sides are easy. But what if the border is a curve? Then let the friend take many small steps. Stand at 0 again. The friend is at z and takes the small step h. What does the number

$$\frac hz$$

tell you? Divide h by z, and you measure the step in your own way of looking: *your direction of sight is the real axis, and the distance to the friend is the unit.*

- The **real part** says how much the friend goes away from you, as a part of the distance. 0.01 means: one per cent further away.
- The **imaginary part** says how much the friend goes to the left. For a small step this is the angle by which you turn, in radians.

{% include figure.html name="ip-step" caption="A small step h, seen from 0. The part along the line of sight makes the distance larger, the part across it turns your head." %}

Now add up over a whole walk. The imaginary parts add up to your total turning. The real parts add up the percentages of the distance, and that is the change of ln$$\lvert z\rvert$$ (lesson 9.6). So

$$\begin{aligned} \sum\frac hz &\approx \ln\frac{\text{distance at the end}}{\text{distance at the start}} \\[6pt] &\quad+ i\cdot(\text{total turn}) \end{aligned}$$

After a round trip the distance is the old one. The logarithm is 0. **What is left is i times 2π times the winding number.** In lesson 7.11 you saw this from the other side, as the ramp of the logarithm that leads one floor up. And in lesson 16.2 you met the imaginary part alone, as the wheel round a hole that brings 2π each time. Now both are one short sum: small steps, each divided by z.

### Step 3: The integral along a path

There is nothing special about 1/z. Take any function f. Go along a path C in small steps, multiply each step by the value of f at the place where you are, and add. If the steps get smaller and smaller, the sum comes to the **integral along a path**, here of f along the path C (in other books also called a **contour integral**):

$$\int_C f(z)\,dz = \lim\sum f(z_k)\,h_k$$

Look at what is new. In an ordinary integral each piece dx is a small number on a line, and f makes it longer or shorter. Here each step is a small *arrow*, and f(z) turns it and stretches it. **The integral is what you get when you put all these turned and stretched arrows head to tail.**

{% include figure.html name="ip-chains" caption="Once round the circle with the radius 1, in 16 steps. Then the same steps, multiplied by 1/z, by z and by 1/z², and put head to tail. The first chain runs straight up. The second one is a small ring that is run round twice, the third a larger ring, and both come back to their start." %}

If the path is a loop, one writes $$\oint$$ and walks to the left, so that the inside is on the left hand. For the circle with the radius 1 and f = 1/z, the arrow of the step is iz · (small angle), so each piece is i · (small angle). All of them point straight up, and together they are 2πi.

*How does one calculate it?* With a timetable, as in lesson 16.2. Say where you are at the time t: z(t). In the short time dt you take the step z′(t) dt. So

$$\int_C f(z)\,dz = \int_{t_0}^{t_1} f(z(t))\,z'(t)\,dt$$

and this is an ordinary integral of a complex function of t. Real and imaginary part are done one after the other. The timetable is up to you. Walk fast or slowly, the sum over the arrows is the same (you will see why below).

Take z² and go from 0 to 1 + i in two ways.

*Straight:* z = t(1 + i), z′ = 1 + i, t from 0 to 1.

$$\begin{aligned} \int_0^1 t^2(1+i)^2\,(1+i)\,dt &= \frac{(1+i)^3}{3} \\[6pt] &= \frac{-2+2i}{3} \end{aligned}$$

*First to the east, then to the north:* on the first part z = t, z′ = 1; on the second z = 1 + it, z′ = i.

$$\begin{aligned} &\int_0^1t^2\,dt+\int_0^1(1+it)^2\,i\,dt \\[6pt] &\quad= \frac13+\int_0^1\bigl(-2t+i\,(1-t^2)\bigr)\,dt \\[6pt] &\quad= \frac13-1+\frac23i = \frac{-2+2i}{3} \end{aligned}$$

The same number. *Now take the mirror image $$\bar z$$ and go the same two ways.* Straight: $$\int_0^1t(1-i)(1+i)\,dt = 1$$. Over the corner: $$\int_0^1t\,dt+\int_0^1(1-it)\,i\,dt = \tfrac12+i+\tfrac12 = 1+i$$.

Two ways, two results. The difference is i. Remember this i.

### Step 4: When only the two ends count

Why did the way not matter for z²? Because z² is the slope of something: of F(z) = z³/3. A small step h changes F by F′(z) · h = z² · h. So each piece of the sum is a change of F, and when you add up changes, only the first and the last value of F remain. It is the same thought as in the fundamental theorem of calculus (lesson 10.3):

$$\boxed{\;\int_C F'(z)\,dz = F(\text{end})-F(\text{start})\;}$$

for every path on which F has a slope everywhere. On a loop start and end are the same, so **the integral over a loop is 0 if the function is the slope of another one along the whole loop.**

All whole powers have such an F. (A root has a seam, and so has its F, so it does not belong here.) The slope of $$\frac{z^{n+1}}{n+1}$$ is zⁿ. That works for n = 2 and for n = 0. It also works for n = −2: the slope of −1/z is 1/z². *So even $$\oint\frac{dz}{z^2} = 0$$, although 1/z² explodes in the middle of the loop.* The loop never goes near the middle, and that is all that counts here.

It fails for a single power: **n = −1**, for n + 1 would be 0. The function whose slope is 1/z is the logarithm. And the logarithm does not come home.

| f | $$\oint f\,dz$$ once round 0 |
| --- | --- |
| zⁿ, n a whole number, n ≠ −1 | 0 |
| 1/z | 2πi |

This short table is the machine room of the next five lessons. All that is left of a loop, in the end, is the part with 1/z.

### Step 5: The bar measures an area

And the mirror image? $$\bar z$$ has no slope anywhere (lesson 18.1), and it is not the slope of anything. What does the loop integral say then? Take a small step h at the place z, and look at $$\bar z\,h$$. It is the product of lesson 7.4: its angle is the angle from z to h. So its imaginary part is $$\lvert z\rvert$$ · $$\lvert h\rvert$$ · sin(angle), the area of the parallelogram of z and h. The triangle that your line of sight sweeps over is half of that.

So once round, the imaginary parts add up to **twice the area inside**. And the real parts add up to nothing, because $$\bar z\,h$$ has as its real part the change of $$\lvert z\rvert^2$$/2, and that comes home.

$$\oint\bar z\,dz = 2i\cdot(\text{area inside})$$

Test it with Step 3. The two ways to 1 + i enclose a triangle with the area ½. And 2i · ½ = i, the difference that you were to remember ✓. *What looked like a fault, that the way matters, is a measuring instrument.* It is the app of lesson 16.5, which walks round a lake and knows its area, in one short line. Example 1 finds the same line in a small wheel of brass.

{% include figure.html name="ip-sweep" caption="The line of sight sweeps over a triangle with each step. As long as the friend goes to the left, the area is counted as positive. On the near side of the border it is taken away again. What is left is the inside." %}

### Step 6: How large can it be at most?

Often one does not need the value of an integral, but only wants to know that it is small. The chain of arrows cannot reach further than all its arrows laid in one straight line. If $$\lvert f\rvert$$ is at most M on the path, each arrow is at most M times as long as its step. So

$$\left\lvert\int_Cf(z)\,dz\right\rvert \le M\cdot L$$

where L is the length of the path. Take 1/(z² + 1) on a circle with the large radius R. There $$\lvert z^2+1\rvert$$ is at least R² − 1, so the integral is at most

$$\frac{2\pi R}{R^2-1}$$

For R = 100 that is 0.063, and for R → ∞ it goes to 0. *The path gets longer, but the function gets small faster.* This little argument closes many a proof in the lessons to come.

## Where the formula comes from

### Why the timetable does not matter

Two people walk the same path with different timetables. At the time s the second one is where the first one is at the time t(s). Then the second velocity is z′(t) · t′(s), by the chain rule, and

$$\begin{aligned} &\int f\bigl(z(t(s))\bigr)\,z'(t(s))\,t'(s)\,ds \\[6pt] &\quad= \int f(z(t))\,z'(t)\,dt \end{aligned}$$

by the substitution rule (lesson 10.5). A walk **backwards** has the opposite sign, because every arrow is turned round. And two paths one after the other give the sum.

### Why eight divisions are exact

In Step 1 nobody took small steps. We did one division for a side of seventy metres. Is that exact? On one straight side that does not run through p you never turn by half a round or more. So there is a logarithm of z − p without a seam along this side, and by Step 4

$$\begin{aligned} \int_a^b\frac{dz}{z-p} &= \ln\left\lvert\frac{b-p}{a-p}\right\rvert \\[6pt] &\quad+i\cdot\left(\text{angle of }\frac{b-p}{a-p}\right) \end{aligned}$$

with the angle between −180° and 180°. Add up all sides. The logarithms of the distances cancel, and the angles remain. *So for a border of straight sides the sum of the angles is exactly the integral*, with no error from the size of the steps.

### Why it is a whole number, and what it feels

After a loop you look in the same direction as at the start. So your total turning is a whole number of rounds:

$$\frac{1}{2\pi i}\oint\frac{dz}{z-p} = 0, \pm1, \pm2, \dots$$

Now walk about yourself, while the border stays where it is. As long as you do not step on the border, the integrand changes only a little when you move a little, and so does the integral. But a whole number cannot change a little. *So it does not change at all.* It is the same for all places that you can reach without crossing the border. That is why it knows what "inside" means.

And when you cross the border? Stand close to it, on its left side, and look at it. The friend passes right in front of you, from your right to your left, and you turn by nearly +180°. Now step over the border and turn round to look at it again. The friend passes from your left to your right, and you turn by nearly −180°. The rest of the walk is as before. So **the number jumps by 1**: it is larger by 1 on the left side of the border.

### The two real integrals inside

Write f = u + iv and dz = dx + i dy, and multiply out:

$$\begin{aligned} \int f\,dz &= \int(u\,dx-v\,dy) \\[6pt] &\quad+ i\int(v\,dx+u\,dy) \end{aligned}$$

Both are line integrals of the kind that you know from lesson 16.2. Take the field that belongs to the *mirror image* $$\bar f = u-iv$$, with the parts (u, −v). Then the real part is its work along the path. And the imaginary part is its flow across the path, from the left to the right (lesson 16.5). So one complex integral asks two questions about one field: *how much does it push me on, and how much runs through under my feet?* Example 2 uses this.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** An integral along a path is a chain of arrows: *step times value, head to tail*. If the value is the slope of something, only the ends count. For 1/z the chain counts how often you go round. For the mirror image it counts the area. And no chain is longer than its arrows laid in a line.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The small wheel that knows areas

In the desk of an old forester Rio finds a strange thing: a brass rod, 20 centimetres long. One end, the *foot*, slides along a straight rail. The other end is a needle. And on the rod sits a small wheel with a scale, and the rod itself is its axle. A note lies beside it: *Put the rail beside the figure. Go once round the figure with the needle, and keep it on your left. Read off how far the wheel has rolled. Times 20.*

Rio tries it with a card of 6 by 12 centimetres. The wheel shows 3.6 centimetres. And 20 · 3.6 = 72. *Correct.*

{% include figure.html name="ip-rod" caption="The rod while the needle is on the two upper corners of the card. The foot slides on the rail. The wheel rolls only when the rod moves sideways." %}

A wheel, no battery, no list of corners.

**Asked.** Why does it work, and when does it go wrong?

**Plan.** The area is half of the imaginary part of $$\oint\bar z\,dz$$ (Step 5). Write the needle z with the foot and the rod: $$z = a+\ell u$$. Here the foot a is a real number, because the rail is the real axis, ℓ = 20 is the length of the rod, and $$u = e^{i\varphi}$$ is its direction. Multiply out, and throw away everything that comes home after a round trip.

**Work.** The step of the needle is dz = da + iℓu dφ, and $$\bar z = a+\ell\bar u$$. As $$\bar uu = 1$$, the product has four pieces:

$$\bar z\,dz = a\,da+i\ell^2\,d\varphi+\ell\left(\bar u\,da+i\,a\,u\,d\varphi\right)$$

1. a da is the change of a²/2. At the end the foot is where it was. **Comes home, 0.**
2. iℓ² dφ is the change of iℓ²φ. At the end the rod has its old direction. **Comes home, 0.**
3. In the bracket, look at the change of the product au. It is u da + i a u dφ, and it comes home as well. So on the round trip $$i\,a\,u\,d\varphi$$ may be replaced by −u da.

This leaves

$$\begin{aligned} \oint\bar z\,dz &= \ell\oint(\bar u-u)\,da \\[6pt] &= -2i\,\ell\oint\sin\varphi\;da \end{aligned}$$

and so the area is $$\ell\cdot\left(-\oint\sin\varphi\;da\right)$$.

*And the wheel?* If the rod moves lengthwise, the wheel only slides. If the rod moves sideways, it rolls. The wheel sits at a + su, somewhere on the rod. Its step is da + isu dφ. To see it from the rod, divide by u. The imaginary part is what goes across the rod:

$$-\sin\varphi\;da+s\,d\varphi$$

The second part comes home. **So the wheel shows exactly −∮ sin φ da, and the area is ℓ times the reading.** It does not matter where on the rod the wheel sits.

Follow it on foot with the card. Let its corners be 10, 16, 16 + 12i and 10 + 12i. Then sin φ = y/20.

| side | step of the foot | wheel |
| --- | --- | --- |
| lower | 6 | 0 |
| right | 4 | −1.64 + 0.64s |
| upper | −6 | +3.6 |
| left | −4 | +1.64 − 0.64s |

On the lower side the rod lies on the rail and slides. On the upper side sin φ = 0.6, and the wheel rolls 0.6 · 6. The right and the left side are the same movement, once up and once down. The sum is **3.6** ✓.

Then Rio goes round the wet meadow on the map. One centimetre is 100 metres there, so one square centimetre is one hectare. The wheel shows 1.85. The meadow has **37 hectares**.

**Close.** The proof says where the instrument must fail: wherever something does *not* come home.

- The needle does not go back to its start. Then nothing comes home.
- The figure is so large that the rod itself turns once all the way round. Then φ has grown by 2π, piece 2 brings 2πiℓ², and the wheel gets 2πs too much. The area is then $$\pi\ell^2+\ell\,(W-2\pi s)$$, with the reading W.
- The wheel slips on smooth paper. No formula knows about that.

*How to notice* all three: first go round something whose area you know. The card was not play. It was the test. (The instrument is called a **planimeter**. The Swiss mathematician Jakob Amsler built a famous one in 1854, with the foot on a circle instead of a rail.)

### Example 2: Your move. How much water runs into the hole?

After a week of rain a meadow has become a lake, 20 centimetres deep. Somewhere in the middle it gurgles: there the water runs into a hole in the ground, and a whirl turns above it. Is it a trickle or a torrent? Vesa wades in and lets four corks go, each 2 metres from the hole: in the east, the north, the west and the south of it. A film shows how fast they move in the first moment.

| place z (m) | velocity (cm/s) |
| --- | --- |
| 2 | −1 + 4i |
| 2i | −2 − 3i |
| −2 | 5 − 4i |
| −2i | 6 + 3i |

{% include figure.html name="ip-corks" caption="The four corks round the hole, seen from above, with the velocities from the film." %}

By the last part of the derivations, the integral of the *mirror image* of the velocity has two parts: the real part is the push along the ring, and the imaginary part is the flow across the ring from the left to the right, that is, from the inside to the outside.

- (a) Go round the ring in four quarter turns. Why can each step be replaced by $$iz\cdot\tfrac\pi2$$?
- (b) Calculate the mirror image of the velocity times iz for all four places, and add.
- (c) What does the integral say about the whirl, and what about the hole?
- (d) How many litres run into the hole each second?
- (e) The wind pushes the whole surface to the east. How fast, and why does it not spoil the result?
- (f) What should come out if Vesa puts the ring somewhere else, so that the hole lies outside?

<details class="check" markdown="1">
<summary>Part (a): the step</summary>

On the ring $$z = 2e^{i\theta}$$. Then z′ = iz: at each place the way goes to the left of the line of sight, with the speed $$\lvert z\rvert$$. A quarter turn is π/2 in θ. So one step is about iz · π/2, if the value is taken as the same during the whole quarter. (With more corks it would be more exact. Problem 11 shows when four are enough.)

**Answer:** Because z′ = iz on a circle round 0.

</details>

<details class="check" markdown="1">
<summary>Part (b): four products</summary>

East: (−1 − 4i) · 2i = 8 − 2i. North: (−2 + 3i) · (−2) = 4 − 6i. West: (5 + 4i) · (−2i) = 8 − 10i. South: (6 − 3i) · 2 = 12 − 6i.

The sum is **32 − 24i**.

**Answer:** 32 − 24i.

</details>

<details class="check" markdown="1">
<summary>Part (c): the two parts</summary>

Times π/2: **50.3 − 37.7i**, in centimetres per second times metres. The ring is 4π = 12.6 metres long. So along the ring the water moves with 4 cm/s in the mean, to the left. Across the ring it moves with −3 cm/s in the mean. The minus sign says: inwards.

**Answer:** The whirl turns to the left with 4 cm/s, and the water runs inwards with 3 cm/s.

</details>

<details class="check" markdown="1">
<summary>Part (d): the litres</summary>

37.7 cm/s · m are 0.377 square metres per second. Times the depth of 0.2 metres that is 0.0754 cubic metres, so **75 litres per second**. A torrent.

**Answer:** 75 litres per second.

</details>

<details class="check" markdown="1">
<summary>Part (e): the wind</summary>

At two opposite places of the ring the whirl and the hole pull in opposite directions and with the same strength. So in the mean of the four velocities both cancel, and only what is the same everywhere is left. The mean is (8 + 0i)/4 = 2. So the wind pushes the surface to the east with **2 cm/s**. The mirror image of a fixed velocity is a fixed number c, and $$\oint c\,dz = 0$$. What comes in on one side goes out on the other.

**Answer:** With 2 cm/s, and a constant gives 0 on every loop.

</details>

<details class="check" markdown="1">
<summary>Part (f): a ring without the hole</summary>

Then no water disappears inside the ring, and the winding number about the hole is 0. The integral should be **0**, up to the error of having only four corks. *The ring feels what is inside, and only that.*

**Answer:** 0.

</details>

**Close.** Suppose that the true hole is half a metre beside the middle of the ring. Then each of the four velocities is different, and still the integral is the same, as long as the hole is inside. Even with only four corks the sum changes by no more than 0.4 per cent. That is worth more than any single measurement: it does not depend on something that Vesa can only guess at in muddy water. One thing the corks cannot tell. They show the surface, and the calculation takes it that the water below moves in the same way.

### Example 3: Off the usual path. The playground in the zone

Emery looks after the zones of the scooter company. The town writes: in the park there is a playground, and nobody may park there. The park is a rectangle, with the corners 0, 10, 10 + 8i and 8i, in units of ten metres. So Emery adds a second border to the zone, the four corners of the playground: 3 + 2i, 7 + 2i, 7 + 5i and 3 + 5i.

The program adds the winding numbers of all borders of a zone. Its rule is: *if the sum is not 0, the scooter is inside.* (It says "not 0" and not "1", because some people have entered their zones the other way round, and then −1 comes out.)

{% include figure.html name="ip-yard" caption="Left, both borders run to the left, as Emery entered them. Right, the border of the playground runs the other way. The numbers are the sums of the winding numbers." %}

**The wrong turn.** Emery enters the corners as they stand in the letter. A test in the park: the sum is 1, inside. A test in the street: 0, outside. The new zone goes online. On the next morning nine scooters stand between the swings, and the app has told all of them: *correctly parked.*

**What went wrong.** In the playground the border of the park goes once round you, and the border of the playground does so as well. 1 + 1 = 2, and 2 is not 0. *The program does not know that the second list is meant as a hole.* It has counted right. Nobody has told it.

**How to notice.** First, test a point in **every** part of the map, and above all in the part for whose sake you have changed something. Second, let the same list calculate the area (Problem 4). The park gives 80 and the playground 12, and as both have the same sign the zone would have 92 units of area. *It has become larger by a hole.*

**The right way.** Use one rule for all borders, the one of lesson 16.5: *walk so that the zone is always on your left hand.* On the outer border of the park that is a walk to the left. Round the playground it is a walk to the **right**, for there the zone is outside. So the four corners must be entered in the opposite order. Then in the playground the sum is 1 − 1 = 0, in the park it is 1, and the area is 80 − 12 = 68 ✓.

**Close.** Somebody suggests another rule: *odd is inside, even is outside.* Then 2 is outside, and Emery's list works as it was. That rule is in use, for example in drawing programs. But it has a trap of its own. If the zone of the park and the zone of the station overlap, then in the overlap both allow parking, the sum is 2, and the odd-even rule forbids it. With "not 0" and borders that run to the left it works. *Neither rule is false. But you must know which one the program uses, and the lists must be made for it.*

## What people get wrong

1. **Losing the step.** Somebody writes $$\int f(z(t))\,dt$$ and forgets z′(t). *How to notice:* put f = 1. Then the end minus the start must come out, and not the time that the walk has taken.
2. **"A loop gives 0."** Or the other way round: *"there is a bad place inside, so it does not give 0."* Both are too quick. 1/z gives 2πi, 1/z² gives 0, and $$\bar z$$ is infinite nowhere and still does not give 0. *How to notice:* ask whether f is the slope of something along the *whole* loop.
3. **Adding up sizes.** The sum of $$\lvert f\rvert$$ · $$\lvert h\rvert$$ is only the most that the integral can be. For z² on the circle with the radius 1 it is 2π, and the integral is 0. *How to notice:* arrows that point in all directions cancel.
4. **The direction of the walk.** The area comes out negative, or the winding number is −1. *How to notice:* say aloud which hand the inside is on. It must be the left.
5. **Too large a step for an angle.** From one reading to the next somebody has gone more than half round you. The angle between −180° and 180° then takes the short way, which is the wrong one. *How to notice:* look at the largest angle in the list. Near 180° nothing is certain (Problem 6).
6. **Ends of a logarithm.** To use F = ln z one puts in both ends and subtracts. If the path crosses the seam, 2πi is missing. *How to notice:* follow the angle along the path (Example 3 of lesson 18.2).
7. **A path that crosses itself.** The area formula then counts one part positive and another negative, or one part twice. *How to notice:* draw it. A bow tie can have the area 0 (Problem 4).

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Go from 0 to 2 + i in two ways: straight, and first to 2 and then up.

- (a) Calculate $$\int z\,dz$$ on both ways, with a timetable.
- (b) Calculate it once more without a timetable.
- (c) Calculate $$\int\bar z\,dz$$ on both ways.
- (d) How large is the difference in (c), and which area is behind it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Straight: z = t(2 + i), z′ = 2 + i, so $$\int_0^1t\,(2+i)^2\,dt = \frac{3+4i}{2}$$. Over the corner: $$\int_0^2t\,dt = 2$$, and then z = 2 + it with $$\int_0^1(2+it)\,i\,dt = 2i-\tfrac12$$. Together **1.5 + 2i**, on both ways.

(b) z is the slope of z²/2. So $$\frac{(2+i)^2}{2}-0 = 1.5+2i$$ ✓.

(c) Straight: $$\int_0^1t\,(2-i)(2+i)\,dt = \frac52$$. Over the corner: $$2+\int_0^1(2-it)\,i\,dt = 2+2i+\tfrac12$$. So **2.5** and **2.5 + 2i**.

(d) The difference is **2i**. The two ways enclose a triangle with the area ½ · 2 · 1 = **1**, and the formula says 2i · 1 ✓.

**Check.** First over the corner and then straight back is a walk to the left round the triangle. So the difference has the sign plus ✓.

**Answer:** (a), (b) 1.5 + 2i. (c) 2.5 and 2.5 + 2i. (d) 2i, a triangle with the area 1.

</details>

**2.** Walk once to the left round the circle with the radius R and the centre 0. Find the integral of each function, for R = 1 and for R = 3. Most of them need no calculation.

- (a) z
- (b) 1/z
- (c) $$\bar z$$
- (d) 1/z²
- (e) $$\lvert z\rvert^2$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) z is the slope of z²/2. **0** and **0**.

(b) Once round 0: **2πi** and **2πi**. The radius does not matter.

(c) 2i times the area: **2πi** and **18πi**. (On the circle with the radius 1, $$\bar z$$ and 1/z are the same.)

(d) The slope of −1/z, on the whole circle. **0** and **0**.

(e) On the circle $$\lvert z\rvert^2$$ is the fixed number R². A fixed number gives **0** on a loop. (That is so on *this* loop. On a circle with another centre $$\lvert z\rvert^2$$ is not fixed. See Problem 12.)

**Check.** (c) once more: on the circle $$\bar z = R^2/z$$, so the integral is R² · 2πi, for R = 3 that is 18πi ✓.

**Answer:** (a) 0, 0. (b) 2πi, 2πi. (c) 2πi, 18πi. (d) 0, 0. (e) 0, 0.

</details>

**3.** A border has the corners 1, 1 + 2i, −2 + i and −1 − 2i, in this order.

- (a) Find the four quotients of neighbouring corners, and from them the angles by which somebody at 0 turns.
- (b) Is 0 inside?
- (c) Do the same for the place 4.
- (d) How large is the largest turn of a single side in (a)? Why must it be less than 180°?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (1 + 2i)/1 has the angle **63.4°**. (−2 + i)/(1 + 2i) = i has **90°**. (−1 − 2i)/(−2 + i) = i has **90°** again. 1/(−1 − 2i) = (−1 + 2i)/5 has **116.6°**.

(b) The sum is 360°. **Yes, inside.**

(c) From 4 the corners are at −3, −3 + 2i, −6 + i and −5 − 2i. The quotients have the angles −33.7°, 24.2°, 31.3° and −21.8°. The sum is **0**, outside.

(d) 116.6°. Whoever walks straight past you stays on one side of you, so you turn by less than half a round. It would be exactly 180° if the side ran through you, and then you stand *on* the border.

**Check.** The product of the four quotients in (a) must be 1, because each corner stands once above and once below: (1 + 2i) · i · i · (−1 + 2i)/5 = −(1 + 2i)(−1 + 2i)/5 = 5/5 = 1 ✓.

**Answer:** (a) 63.4°, 90°, 90°, 116.6°. (b) Yes. (c) The sum is 0. (d) 116.6°.

</details>

**4.** Areas from corners. A border goes in straight lines from corner to corner.

- (a) Show that a straight side from a to b brings $$\int_a^b\bar z\,dz = \tfrac12(\bar a+\bar b)(b-a)$$, and that the imaginary part of this is $$\text{Im}(\bar a\,b)$$.
- (b) So the area is half the sum of $$\text{Im}(\bar a\,b)$$ over all sides. Find it for the corners 1, 5 + i, 6 + 4i and 2 + 5i.
- (c) Walk along the corners 0, 4, 3i, 4 + 3i and back to 0. What comes out? Draw the way.
- (d) The corners of (b) come from an official map, and there the numbers are counted from far away: 456,000 + 5,812,000i is added to each of them. Why does that not change the area? A program that keeps seven digits nevertheless gave the area 0. Why, and what helps?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With z = a + t(b − a) the value $$\bar z$$ runs evenly from $$\bar a$$ to $$\bar b$$. Its mean is $$\tfrac12(\bar a+\bar b)$$, and the step is b − a. Multiply out: $$\tfrac12(\bar bb-\bar aa+\bar ab-a\bar b)$$. The first two are real. $$\bar ab-a\bar b$$ is a number minus its mirror image, that is 2i times the imaginary part of $$\bar ab$$. ✓

(b) 1 · 1 − 0 = 1; then 5 · 4 − 1 · 6 = 14; then 6 · 5 − 4 · 2 = 22; then 2 · 0 − 5 · 1 = −5. The sum is 32, the area **16**.

(c) 0, then 4 · 3 = 12, then 0 · 3 − 3 · 4 = −12, then 0. The sum is **0**. The way is a bow tie: it crosses itself in the middle. The lower triangle is run round to the left, the upper one to the right, and they are equal. Each part counts with its winding number.

(d) With z + c in place of z the integral changes by $$\bar c\oint dz = 0$$. *On paper.* But each product is now about 2,600,000,000,000, and seven digits of that are exact only to some hundred thousands. The area 16 is lost in it. **Subtract the first corner from all the others before you multiply.** The loop allows it, for the same reason.

**Check.** (b) The rectangle from 1 to 6 and from 0 to 5 has the area 25. What is missing at its corners: ½ · 4 · 1 = 2 below, ½ · 1 · 5 = 2.5 on the left, ½ · 4 · 1 = 2 above, and on the right a triangle ½ · 1 · 3 with a square of 1, that is 2.5. And 25 − 9 = 16 ✓.

**Answer:** (b) 16. (c) 0. (d) A loop does not feel a shift, but rounding does; subtract the first corner first.

</details>

**5.** Half circles that disappear. Let H be the upper half of the circle with the radius R round 0.

- (a) How long is H? How small can $$\lvert z^2+4\rvert$$ be on H, for R > 2?
- (b) Give an upper bound for $$\left\lvert\int_H\frac{dz}{z^2+4}\right\rvert$$, first in general and then for R = 10 and R = 100.
- (c) How large can $$\lvert e^{iz}\rvert$$ be on H? And on the lower half?
- (d) Is the bound πR · M also useful for $$\int_H\frac{dz}{z}$$? What is its true value?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The length is **πR**. z² has the size R², and in the worst case it points against 4, at z = iR. So $$\lvert z^2+4\rvert$$ ≥ **R² − 4**.

(b) $$\frac{\pi R}{R^2-4}$$, that is **0.327** for R = 10 and **0.0314** for R = 100. It goes to 0.

(c) With z = x + iy the size is $$e^{-y}$$. On the upper half y ≥ 0, so it is **at most 1**. On the lower half it grows up to $$e^{R}$$. *Remember which half is the friendly one.*

(d) M = 1/R and the length is πR, so the bound is π. It does not get small. And it is exact: the integral is **πi**, half a turn. All arrows point in the same direction, so nothing cancels.

**Check.** (b) at z = 10i: z² + 4 = −96, the size is 96 = 100 − 4 ✓.

**Answer:** (a) πR, and R² − 4. (b) 0.327 and 0.0314. (c) At most 1; up to $$e^R$$. (d) The bound is π and the value πi.

</details>

### In the wild

**6.** On the crank of an exercise bike sits a small magnet, and beside it a chip that measures the magnetic field in two directions. The two numbers are written as one complex number, five times a second. The program counts the rounds.

- (a) Seven readings: 5, 3 + 4i, −3 + 4i, −5, −3 − 4i, 4 − 3i, 5. By how much has the crank turned from one reading to the next, and in all?
- (b) What does the program say if somebody only rocks to and fro: 5, 3 + 4i, 4 − 3i, 5?
- (c) How fast may one pedal before the count goes wrong? Give it in rounds per minute.
- (d) In another bike an iron screw sits near the chip. It adds 6 to every reading. What does the count say now for the seven readings of (a)? How can the program notice this, and what should it do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A path round 0, given by single places. The winding number is the number of rounds.

(a) The quotients have the angles 53.1°, 73.7°, 53.1°, 53.1°, 90° and 36.9°. The sum is 360°: **one round**.

(b) 53.1°, −90°, 36.9°. The sum is **0**. A counter that only counts "the crank has passed its starting place" would have counted. The winding number is not deceived by rocking.

(c) From one reading to the next the crank must turn by less than half a round. Otherwise the short way is taken for the true one (lesson 17.7). With five readings a second that is less than 2.5 rounds a second, **150 rounds per minute**. For safety take ten readings a second.

(d) The readings are 11, 9 + 4i, 3 + 4i, 1, 3 − 4i, 10 − 3i and 11. The circle with the radius 5 round 6 *does not contain 0*. The angles are 24.0°, 29.2°, −53.1°, −53.1°, 36.4° and 16.7°, together **0**. However hard one pedals, the bike says 0.

{% include figure.html name="ip-crank" caption="Left, the readings as they should be. Right, the same readings with the iron screw. The place 0 lies outside the circle." %}

The program can notice it: the size of the readings swings between 1 and 11, although a turning magnet has a fixed strength. It should collect a few rounds, take the middle of the circle, and **subtract it** before it counts.

**Check.** In (d) all real parts are positive, so nobody ever gets round 0 ✓.

**Answer:** (a) One round. (b) 0. (c) Below 150 a minute. (d) 0; subtract the middle of the circle.

</details>

**7.** Look at the tip of a finger. Fine ridges run across it. There are places round which the ridges bend back like a hairpin, called *loops*, and places where three streams of ridges meet, called *deltas*. A program finds them without knowing what they look like. It goes once to the left round a place and notes the direction of the ridges, as an angle between 0° and 180°, for a ridge has no arrow.

{% include figure.html name="ip-finger" caption="Left a loop, right a delta. The marks are the eight places where the program has noted the direction." %}

- (a) Round the first place it notes 90, 112, 135, 158, 0, 22, 45, 68, and then 90 again. By how much has the direction turned in all? Note that 180° is the same as 0°.
- (b) Round the second place it notes 90, 68, 45, 22, 0, 158, 135, 112 and 90. By how much here?
- (c) Why must the sum be a multiple of 180°? How can one turn the notes into complex numbers so that the usual winding number does the work?
- (d) In a quiet place the ridges run nearly parallel. What comes out there?
- (e) On the rim of the fingertip the direction turns by 0° on the whole. What does that say about the numbers of loops and deltas?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Somebody walks round, and what turns is not the line of sight but the direction of the ridges. It is a winding number all the same.

(a) The steps are +22, +23, +23, +22 (from 158 to 180), +22, +23, +23, +22. Together **+180°, half a round to the left**.

(b) −22, −23, −23, −22, then from 0 to 158, that is −22, and so on. Together **−180°**.

(c) After the walk one is at the same place and sees the same ridge. So the direction is the old one, but a ridge looks the same after half a turn. For complex numbers take the angle **twice**: $$e^{2i\varphi}$$ is the same number for φ and φ + 180°. Its winding number is 1 for (a) and −1 for (b), and half of it is the number for the ridges.

(d) The direction sways a little and comes back: **0**. So the program walks round every small square of the picture, and wherever the sum is not 0, there is something.

(e) If you put two small round walks side by side, the common piece is walked in both directions and cancels. So the sum on the rim is the sum over all places inside: (number of loops − number of deltas) · 180° = 0. **There are as many loops as deltas.**

**Check.** A whorl, where the ridges run in full circles, turns by 360°, for a circle turns once. It counts as two loops, and indeed one finds two deltas with it.

**Answer:** (a) +180°. (b) −180°. (c) A ridge has no arrow; take $$e^{2i\varphi}$$. (d) 0. (e) They are equal.

</details>

**8.** A satellite measures the height of a mountain with radar, from two places at once. It gets no heights but angles: for each 100 metres of height the angle grows by 360°, and only the remainder can be seen. To get the heights, a program goes from pixel to pixel and adds up the differences of the angles, each taken between −180° and 180°.

- (a) One pixel has 170°, its neighbour −160°. Which difference does the program take, and how many metres is that? What does it silently assume?
- (b) Four pixels in a square, walked round to the left, have the angles 20°, 90°, 60°, −10°. Add up the four differences. What does it mean that the sum is 0?
- (c) Another square: 10°, 100°, −160°, −70°. Add up again.
- (d) What happens to the heights if the program runs past the square of (c), once on its left side and once on its right side?
- (e) How can such a square come about on a real mountain? What should the program do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A path sum that should depend on its ends only. It does so if every small loop gives 0.

(a) −160 − 170 = −330, and +360 makes **+30°**, that is **8.3 metres** up. It assumes that from one pixel to the next the ground never rises or falls by more than 50 metres.

(b) +70, −30, −70, +30. The sum is **0**. Whichever way one goes round this square, the height is the same.

(c) +90, then −160 − 100 = −260, that is +100, then +90, then 80. The sum is **360°**.

(d) The two ways differ by 360°, that is by **100 metres**. Everything behind the square gets a height that depends on the way on which the program has come.

(e) Where the true difference between two pixels is more than 180°, on a **steep wall**, or where the picture is full of noise, the short way is the wrong one. Such squares come with the sum +360° or −360°. The program looks for them first, joins each +360° to a −360° nearby by a cut, and never steps over a cut. Then every loop that is left has the sum 0. (Goldstein, Zebker and Werner published this in 1988.)

**Check.** If one joins a + and a − square by a cut, a loop round both has the sum 360° − 360° = 0 ✓.

**Answer:** (a) +30°, 8.3 m, less than 50 m per pixel. (b) 0. (c) 360°. (d) They differ by 100 m. (e) A steep wall or noise; cut lines that must not be crossed.

</details>

**9.** How much does a heart work? A doctor measures the volume of the left chamber and the pressure in it during one beat, and plots the pressure (in millimetres of mercury) against the volume (in millilitres). The point runs once round a loop. Take five corners, with the volume as the real part and the pressure as the imaginary part:

$$\begin{aligned} &50+5i,\ \ 120+10i,\ \ 120+80i, \\[4pt] &90+120i,\ \ 50+95i \end{aligned}$$

{% include figure.html name="ip-heart" caption="One beat. The chamber fills along the lower line, the pressure rises, the blood is pushed out along the upper line, and the pressure falls." %}

- (a) When the volume changes by dV, the wall does the work −p dV on the blood. Show that the work of one beat is the area of the loop.
- (b) Calculate it. (One millimetre of mercury times one millilitre is 0.000133 joules.)
- (c) The heart beats 70 times a minute. How many watts are that?
- (d) In somebody with high blood pressure both upper corners lie 40 higher, and so does the corner 120 + 80i. How much more work is that for each beat?
- (e) For a steam engine one plots the same diagram, and the point runs round the other way. What does that mean?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A closed way and an area: the bar.

(a) $$\oint\bar z\,dz = 2i\cdot$$ area, and its imaginary part is $$\oint(V\,dp-p\,dV)$$. On a loop $$\oint d(pV) = 0$$, so $$\oint V\,dp = -\oint p\,dV$$. Both halves are equal, and **the area is −∮ p dV**, the work of the wall ✓.

(b) $$\text{Im}(\bar a\,b)$$: 500 − 600 = −100; 9,600 − 1,200 = 8,400; 14,400 − 7,200 = 7,200; 8,550 − 6,000 = 2,550; 250 − 4,750 = −4,500. The sum is 13,550, the area 6,775. Times 0.000133: **0.90 joules**.

(c) 0.90 · 70/60 = **1.05 watts**. One watt, day and night, all your life.

(d) Now the corners are 50 + 5i, 120 + 10i, 120 + 120i, 90 + 160i and 50 + 135i. The terms are −100, 13,200, 8,400, 4,150 and −6,500, the sum 19,150, the area 9,575. That is 2,800 more, or 41 per cent: **0.37 joules more** for each beat. (2,800 = 70 · 40: the loop has become higher by 40 over its whole width.)

(e) Then −∮ p dV is negative: the wall does not push the steam, **the steam pushes the wall**, and work is gained. *The direction of the walk decides between a pump and an engine.*

**Check.** A rectangle of 70 by 100 has the area 7,000. The loop is a little smaller ✓.

**Answer:** (b) 0.90 J. (c) 1.05 W. (d) 0.37 J, 41 % more. (e) It is an engine and not a pump.

</details>

**10.** You are in a maze, and the light has gone out. You lay your right hand on the wall and walk, and never take the hand away. After a while your foot meets the scarf that you have dropped at the start. You are back, and you look in the same direction as before.

{% include figure.html name="ip-maze" caption="Two walls, each with somebody who keeps the right hand on it. One walks inside a room, the other walks round a block." %}

- (a) On the way you have counted your turns: +90 for each turn to the left, −90 for each to the right. Which sums are possible on a way that does not cross itself?
- (b) With the sum −360°, was the wall the outer wall of your room or a block in the middle of it? And with +360°?
- (c) In one of the two cases there may still be a way out. In which one, and what do you do?
- (d) A robot lawn mower drives round a flower bed with five corners and turns by the outer angle at each corner. How large is the sum of the five angles, whatever the shape of the bed?
- (e) What is the sum for a way in the shape of an 8?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** What turns is your direction, that is z′. Its winding number about 0 is $$\frac{1}{2\pi i}\oint\frac{dz'}{z'}$$.

(a) You look in the same direction at the end, so it is a multiple of 360°. For a loop that does not cross itself it is **+360° or −360°**. Take a rectangle: four turns to the same side. Every dent adds one turn to the left and one to the right, and that does not change the sum.

(b) Your right hand is on the wall. Round a block you walk with the block on the right, so you go round to the right: **−360°, a block**. Along the wall of the room the room is on your left, and you go round to the left: **+360°, the outer wall**.

(c) After +360° you have felt along the whole outer wall, and there was no door in it. **After −360°** you have only been round a block, and the outer wall is still to come. So leave the block: walk straight on until you meet another wall. (There is a rule that never walks round a block for ever, the *Pledge algorithm*: keep one direction, follow a wall when you meet one, and leave it only when your count is 0 and you look in the old direction.)

(d) **360°.** That holds for every bed without a crossing, also if it has dents, if turns to the other side count as negative.

(e) One half is walked to the left, the other half to the right. The sum is **0**.

**Check.** A block with the shape of an L has six corners: five turns to the right, one to the left: −450 + 90 = −360 ✓.

**Answer:** (a) +360° or −360°. (b) −360°: a block; +360°: the outer wall. (c) After −360°; leave the block. (d) 360°. (e) 0.

</details>

### Stretch

**11.** A machine that finds coefficients. Let p(z) be a polynomial, $$p(z) = c_0+c_1z+\dots+c_mz^m$$.

- (a) What is $$\oint\frac{p(z)}{z^{n+1}}\,dz$$, once to the left round 0?
- (b) On the circle with the radius 1 write the integral as a mean over all directions.
- (c) A computer takes only N places on the circle, $$w^k$$ with $$w = e^{2\pi i/N}$$. Let n be smaller than N. Show that it gets $$c_n+c_{n+N}+c_{n+2N}+\dots$$ instead of cₙ.
- (d) For p = 3 − 2z + z³ + 5z⁴, which value does it find for c₀ with N = 4, and with N = 5?
- (e) Why were four corks enough in Example 2, although the field was not constant on the quarters?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Divide each term: $$c_jz^{j-n-1}$$. By the table of Step 4 only the power −1 is left, that is j = n. So the integral is **2πi · cₙ**.

(b) With $$z = e^{i\theta}$$ and dz = iz dθ: $$c_n = \frac{1}{2\pi}\int_0^{2\pi}p(e^{i\theta})\,e^{-in\theta}\,d\theta$$, the **mean of p(z)/zⁿ over the circle**. These are the Fourier coefficients of lesson 17.3.

(c) The mean of $$z^{j-n}$$ over the N places is the mean of the powers of $$w^{j-n}$$. If j − n is a multiple of N, all of them are 1. If not, they add up to 0 (lesson 7.6). So all $$c_j$$ with j = n, n + N, n + 2N, … come through together. *That is the aliasing of lesson 17.7.*

(d) With N = 4 it finds c₀ + c₄ = 3 + 5 = **8**. With N = 5 it finds **3**, the right one.

(e) The mirror image of the velocity was c + b/z, with a constant part and a part with 1/z. Times z that is cz + b. The mean over four places keeps the power 0 and loses the power 1, for 1 is no multiple of 4. *Nothing got through that did not belong there.* With a rougher field one needs more corks.

**Check.** (d) by hand: p(1) = 7, p(i) = 3 − 2i − i + 5 = 8 − 3i, p(−1) = 3 + 2 − 1 + 5 = 9, p(−i) = 8 + 3i. The mean is 32/4 = 8 ✓.

**Answer:** (a) 2πi · cₙ. (b) The mean of p(z)/zⁿ. (d) 8 and 3. (e) The field had only a constant and a part with 1/z.

</details>

**12.** What does a small loop collect? In lesson 18.1 every map had an honest part A and a mirror part B: a small step h changes f by about $$Ah+B\bar h$$.

- (a) Walk to the left round a tiny square with the area S and the middle z₀. Put $$f(z_0+h)\approx f(z_0)+Ah+B\bar h$$ and find the integral.
- (b) What follows for a function that has a slope?
- (c) Put many small squares together to a region. Why does the integral over its border add up everything from the inside?
- (d) Check the result for f = $$\bar z$$ and for f = $$\lvert z\rvert^2$$, where B = z, with the circle of the radius 1 round 1. Calculate the second one directly as well.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The constant gives 0. Ah is the slope of Ah²/2 and gives 0. $$B\bar h$$ gives B · 2i · S. So the loop collects **2i · B · S**: *only the mirror part.*

(b) There B = 0. **Each tiny loop gives 0**, at least up to what "about" leaves out. The next lesson makes a theorem of this.

(c) Two neighbouring squares share a side, and it is walked once up and once down. These two pieces cancel. What is left is the outer border. So

$$\oint f\,dz = 2i\iint B\;dx\,dy$$

(It is Green's theorem of lesson 16.5, in one line.)

(d) For $$\bar z$$ B = 1, so 2i · area ✓. For $$\lvert z\rvert^2$$ the integral of z over the disc is the middle times the area, 1 · π. So the result is **2πi**. Directly: z = 1 + $$e^{i\theta}$$ and $$\lvert z\rvert^2$$ = 2 + 2 cos θ, so

$$\begin{aligned} &\int_0^{2\pi}(2+2\cos\theta)\,i\,e^{i\theta}\,d\theta \\[6pt] &\quad= 2i\int_0^{2\pi}\cos^2\theta\,d\theta = 2\pi i \end{aligned}$$

(The other parts have the mean 0.)

**Check.** Round 0 the middle of the disc is 0, and Problem 2 (e) had the result 0 ✓.

**Answer:** (a) 2iBS. (b) 0. (c) Inner sides cancel. (d) 2πi both ways.

</details>

**13.** A picture on two nails. Usually one lays the string over both nails, and if one nail falls out, the picture still hangs on the other. Hang it so that it falls **if either of the two nails is pulled out**, no matter which.

Write A for "with the string once to the left round the left nail" and B for the right nail. A⁻¹ and B⁻¹ are the same to the right. A way of the string is a word like AB.

{% include figure.html name="ip-nails" caption="Left, the usual way over both nails. Right, the way of the string in this problem. Pull out either nail in your mind, and follow the string." %}

- (a) If the left nail is pulled out, all A and A⁻¹ disappear from the word. What becomes of AB? And of A B A⁻¹ B⁻¹?
- (b) Why does the picture hang on A B A⁻¹ B⁻¹ as long as both nails are there?
- (c) Which winding numbers has this string about the two nails?
- (d) What is $$\oint f\,dz$$ along this string, for f = 1/(z − a) and for f = 1/(z − b), with the nails at a and b? What does this teach about integrals?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) AB becomes B: it **still hangs**. A B A⁻¹ B⁻¹ becomes B B⁻¹, once round and back again: the string is free, **the picture falls**. If the right nail is pulled out, A A⁻¹ is left: it **falls** as well.

(b) In the word A B A⁻¹ B⁻¹ no letter stands beside its own opposite, so nothing can be undone. To take A back, one would first have to get past B. *The order matters, and the nails do not let you change it.*

(c) About the left nail once to the left and once to the right: **0**. About the right nail: **0** as well.

(d) Both integrals are **0**. The integral only adds, and in a sum the order does not matter. So it cannot see that the string is caught. *An integral that is not 0 proves that something is inside. An integral that is 0 proves only that the count comes out even.* With one single nail the count tells everything. With two it does not.

**Check.** Try it with a piece of string and two fingers.

**Answer:** (a) AB still hangs; A B A⁻¹ B⁻¹ falls in both cases. (b) Nothing in the word cancels. (c) 0 and 0. (d) 0 and 0: the integral does not feel the order.

</details>

## In a paper

Alec Jacobson, Ladislav Kavan and Olga Sorkine-Hornung, "Robust Inside-Outside Segmentation using Generalized Winding Numbers", *ACM Transactions on Graphics* 32 (4), article 33, 2013.

**The task.** The animals and people in a film are skins of many small triangles, with nothing inside. If a cat is to wobble when it jumps, the computer needs its *inside*. It should be easy: inside is what lies behind the skin. But these skins are made by hand, by people who only care how they look. The cat on the first page, the "Big SigCat", has 60,502 triangles, and the caption lists "3442 pairs of intersecting triangles (bright red), 1020 edges on open boundaries". Every whisker is stuck into the head like a nail into a wall. And on top of that a hole "is carved from her side". *What is inside, if the skin has holes?*

**The idea.** The authors begin where you began: "if we imagine there is an observer located at p tracking a moving point along C, the winding number tells us the number of full revolutions the observer took". Then they do something bold. They take the sum of the angles, and use it although the border **is not closed**:

$$w(\mathbf p) = \frac{1}{2\pi}\sum_{i=1}^n\theta_i$$

Now it need not be a whole number. Well inside it is nearly 1, far away nearly 0, and near a hole it goes smoothly from the one to the other. *Where the skin is whole, the answer is clear. Where it is torn, the answer is honest: 0.6 means "rather inside".*

Why smoothly? Each angle is the imaginary part of a logarithm, and that is a harmonic function (lesson 18.2). A sum of harmonic functions is harmonic. In the words of the paper: "Except on the curve, it is harmonic!" So it cannot have a hill or a hollow anywhere, except on the skin itself. There it jumps by 1, as in the derivations above.

In space the angle is replaced by the *solid angle*, the share of the sky that a triangle covers when you look at it from p, and 2π by 4π.

{% include figure.html name="ip-open" caption="A circle from which a quarter is missing, with its winding numbers. The line of one half runs straight across the gap." %}

**Count along.** Take the circle with the radius 1 without the quarter on the right, from 45° round to 315°. In the middle you turn by 270°, so the number is 0.75. How does one find it elsewhere? Close the gap with a straight line. *Wall and line together are a closed border*, and for it the number is 1 inside and 0 outside. So

$$w = (1\text{ or }0)-\text{share of the line}$$

and the share of the line is the angle under which you see the gap, divided by 360°. From the place 0.5 the ends of the gap lie at 0.207 ± 0.707i. That is an angle of 147.3°, and the number is 1 − 0.409 = **0.591**.

**Work it.** Find the number at the place 2, at the place −2, and just before and just behind the middle of the straight line. Where exactly is it one half?

<details class="check" markdown="1">
<summary>Solution</summary>

*At 2* you are outside, and the border of wall and line gives 0. The ends of the gap lie at −1.293 ± 0.707i, and you see it under 57.4°. The friend on the closing line would walk from the lower end to the upper one, and seen from 2 that is a turn to the right, −57.4°. So the wall has 0 + 0.159 = **0.159**. You look *into* the hole.

*At −2* the gap appears under 29.3°, and the closing line is a turn to the left. The wall has 0 − 0.081 = **−0.081**. You stand behind the back of the wall.

*On the line* the gap appears under 180°. Just inside this is 1 − ½, just outside 0 + ½. **One half, on both sides.** Inside the line the gap appears under less than 180°, so the number is more than one half, and outside it is less. *So the rule "inside is where w > ½" closes a gap with a straight line, exactly.*

**Check.** At the middle 1 − 90/360 = 0.75 ✓.

**Answer:** 0.159, −0.081, and exactly one half on the straight line between the ends of the wall.

</details>

**What came out.** The cat got an inside. With the whole numbers replaced by numbers in between, the method then cuts space into small cells and decides for each of them, so that neighbouring cells agree as far as possible. For the cat all this took about half a minute on a computer of that time.

It is also fast, and the reason is Step 4: *only the ends count.* If you stand outside the box round some part of the skin, then this part and any patch inside the box that closes its rim give 0 together. So the part may be replaced by the simplest patch over the same rim, with the opposite sign. A wrinkled ear with ten thousand triangles counts as much as a flat lid. The measured times grow like $$m^{0.94}$$ with the number m of triangles for the simple sum, and like $$m^{0.43}$$ with the lids. For a thousand times as many triangles that is 660 times as long, against 20 times.

{% include figure.html name="ip-chain-end" caption="From outside the box, a wrinkled chain and a straight line between its ends turn you by the same angle." %}

**Read closely.** Three things.

*A factor of 2.* To prove that the angle is harmonic, Figure 7 of the paper prints a short program for a computer algebra system. For the plane it takes `2*arctan` of the quotient "determinant by dot product". But formula (3) of the same page says that this quotient is the tangent of the angle θ itself, and not of its half. The half belongs to the formula for space, (6), and has slipped into the plane. Does it matter? *Not for the proof:* if 2θ is harmonic, so is θ. It would matter if somebody copied this line to calculate winding numbers. All of them would be twice too large.

*An arctangent forgets half of the circle.* Formula (3) is right, and yet a trap. The first side of Lior's zone turns you by 119.7°. The tangent of this is −1.75, and the arctangent of −1.75 is −60.3°. The function knows only angles between −90° and 90°. *A quotient has lost which of its two parts was negative.* Take a function that gets both parts, such as `atan2` or the phase of a complex number.

*When one half is not the line.* The paper calls the rule w < 0.5 "an obvious first approach". Then why the trouble with the cells? Because parts of a skin may be there twice. "These shift the winding number range locally", and "This disqualifies simply thresholding the winding number for final segmentation". If a patch lies there twice, the numbers near it go up to 1½ and down to −½. That alone would do no harm. But the patch adds its share at the gaps as well. Let the left half of our circle lie there twice. Then the number on the straight line across the gap is no longer 0.5 but 0.80, and it falls to one half only at 1.27, well outside. It is Emery's playground again: *a sum of borders is only as good as the list of borders.*

**Four things for a reader.**

- "Generalized" often means: take a formula that was made for one case, use it outside, and look what still holds. Ask which properties survive. Here the jump by 1 and the smoothness survive, and the whole numbers do not.
- If you find an error, ask what depends on it. This one stands in a proof, where it does no harm.
- A number that stands in a paper twice is a free test. The caption says that the cat has 67 separate pieces, and Table 1 says 65. Nothing depends on it here. The two were probably not made in the same run.
- Look for the place where the authors argue against their own simple version. There you learn what is difficult about the task.

## In code

Optional. Nothing later depends on it.

The first function turns round on the spot. The second is the definition of the integral, taken at its word: value times step, added up. The third prints a map.

```python
"""Finds out what is inside, by turning round on the spot."""
import cmath
import math


def turns(p, corners, closed=True):
    """How many times somebody at p turns while a friend walks the border."""
    ends = corners[1:] + corners[:1] if closed else corners[1:]
    angle = sum(cmath.phase((b - p) / (a - p)) for a, b in zip(corners, ends))
    return angle / (2 * math.pi)


def loop(f, way, n):
    """Add up value times step on n small steps, with way(0) = way(1)."""
    total = 0
    for k in range(n):
        a, b = way(k / n), way((k + 1) / n)
        total += f((a + b) / 2) * (b - a)
    return total


def picture(mark, size=1.1, rows=15):
    """Draw a map: mark(p) gives one letter for the place p."""
    step = 2 * size / (rows - 1)
    for r in range(rows):
        y = size - r * step
        places = (complex(-size + c * step / 2, y) for c in range(2 * rows - 1))
        print("   " + "".join(mark(p) for p in places))


if __name__ == "__main__":
    zone = [-3-2j, 4-2j, 4+3j, 2+3j, 2-1j, -1-1j, -1+3j, -3+3j]
    for p in (0, 3, -2 + 1j, 5):
        print(f"zone, at {complex(p):6.2g}: {round(turns(p, zone), 6) + 0.0:.3f}")

    print("\na star, drawn in one line:")
    star = [1j * cmath.exp(4j * math.pi * k / 5) for k in range(5)]
    picture(lambda p: ".123"[round(turns(p, star))])

    def egg(t):
        angle = 2 * math.pi * t
        return 0.5 + 2 * cmath.exp(1j * angle) + 0.5j * math.sin(2 * angle)

    print("\nonce round an egg, in 2,000 steps:")
    for name, f in [
        ("z^2", lambda z: z * z),
        ("1/z", lambda z: 1 / z),
        ("1/z^2", lambda z: 1 / z**2),
        ("mirror image of z", lambda z: z.conjugate()),
    ]:
        value = loop(f, egg, 2000)
        x, y = round(value.real, 4) + 0.0, round(value.imag, 4) + 0.0
        print(f"   {name:18} {x:.4f} {y:+8.4f}i")
```

It prints:

```text
zone, at   0+0j: 0.000
zone, at   3+0j: 1.000
zone, at  -2+1j: 1.000
zone, at   5+0j: 0.000

a star, drawn in one line:
   .............................
   ..............1..............
   ..............1..............
   .............111.............
   ............11111............
   ............11111............
   .....1111112222222111111.....
   ........1122222222211........
   ..........122222221..........
   .........11112221111.........
   ........11111...11111........
   ........11.........11........
   .............................
   .............................
   .............................

once round an egg, in 2,000 steps:
   z^2                0.0000  +0.0000i
   1/z                0.0000  +6.2832i
   1/z^2              0.0000  +0.0000i
   mirror image of z  0.0000 +25.1327i
```

In the points of the star you are inside once, in the middle twice. The rule "not 0" fills the whole star, the rule "odd" leaves a hole in the middle. *Drawing programs offer both, and now you know what they ask you.* The last table is the machine room of Step 4 once more, on an egg that is no circle and whose middle is not at 0. The area of the egg is 25.1327/2, that is 4π.

**Your turn.** Give `turns` a border that is not closed. First calculate the wall of the paper section and compare with the numbers there. Then take a wall with two gaps, from 40° to 140° and from 220° to 320°, and draw a map in tenths, with digits only where the number is more than one half. Is the gap still closed by a straight line?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def arc(start, stop, n=200):
    """A piece of the circle with the radius 1, as a chain of corners."""
    angles = (start + (stop - start) * k / n for k in range(n + 1))
    return [cmath.exp(1j * math.radians(a)) for a in angles]


wall = arc(45, 315)
print("a wall with one gap, on the right:")
for x in (0, 0.5, math.sqrt(0.5), 0.9, 2, -2):
    print(f"   at {x:7.4f}: {turns(x, wall, closed=False):+.3f}")

print("\na wall with two gaps, in tenths where it is more than one half:")
two = [arc(40, 140), arc(220, 320)]


def tenths(p):
    w = sum(turns(p, piece, closed=False) for piece in two)
    return "." if w < 0.05 else "-" if w < 0.5 else str(int(10 * w))


picture(tenths)
```

```text
a wall with one gap, on the right:
   at  0.0000: +0.750
   at  0.5000: +0.591
   at  0.7071: +0.500
   at  0.9000: +0.415
   at  2.0000: +0.159
   at -2.0000: -0.081

a wall with two gaps, in tenths where it is more than one half:
   .............................
   ..........777777777..........
   -......777777777777777......-
   -----6666666666666666666-----
   ------55556666666665555------
   --------5555555555555--------
   ---------55555555555---------
   ---------55555555555---------
   ---------55555555555---------
   --------5555555555555--------
   ------55556666666665555------
   -----6666666666666666666-----
   -......777777777777777......-
   ..........777777777..........
   .............................
```

The first table agrees with the paper section. A straight line would cross the map at 0.77, in the column where the wall ends. But the border of the digits bends *inwards*, down to 0.42. With two gaps both take something away from the 1, so one half is reached before the straight line. *A theorem about one gap is not a theorem about two.*

</details>
