---
title: "Areas, Volumes and Lengths"
description: "A 3D printer builds a bowl out of thin layers. The thinner the layers, the better their volume fits, and yet almost a third of the surface is missing, however thin they are. You learn to cut a thing into pieces, to write one line for one piece and to add up, and you learn which mistakes in a piece may be forgotten and which may not. Then you weigh a lens, measure the flow in a pipe with one probe, find out why a sports watch adds hundreds of metres to a walk, and catch a missing factor in a paper on neural networks."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/integral-calculus/the-definite-integral/
  - /math/integral-calculus/substitution/
  - /math/integral-calculus/trigonometric-integrals-and-substitutions/
  - /math/differential-calculus/the-mean-value-theorem/
next:
  - /math/integral-calculus/averages-and-accumulated-quantities/
---

## The problem

A bowl is 9 centimetres deep and 24 centimetres wide at the top. Its shape is a turned parabola: at the height z above the lowest point the radius r is given by

$$r^2 = 16z$$

A 3D printer builds it from the bottom to the top, in flat round layers. You want to know three things: how much soup goes in, how much glaze the inside needs, and how long the nozzle has to travel. The first is a volume, the second an area, the third a length.

You decide to do what the printer does. Take n layers, each of the same thickness. Each is a flat disc with an upright edge. The volume of a disc is easy, and the area of its edge is easy too: once round, times the thickness.

{% include figure.html name="al-bowl" caption="The bowl from the side, and the discs that stand for it. With more layers the steps become finer. Each disc is as wide as the bowl at the lower edge of its layer, so the lowest one has no width at all." %}

| layers | volume of all discs | area of all edges |
| --- | --- | --- |
| 9 | 1,810 cm³ | 410 cm² |
| 90 | 2,013 cm³ | 448 cm² |
| 900 | 2,033 cm³ | 452 cm² |

Both columns come to rest. The volume goes to 2,036 cubic centimetres, two litres of soup. The edges stay at 452 square centimetres. So you order glaze for 452.

It is not enough. The real inside of the bowl has *651* square centimetres. Almost a third of it stays bare.

What has happened? The steps are so fine that you cannot see them. The discs fit the bowl to a hair. The volume is right. And the area is wrong, not by a little, and it does not get better with 9,000 layers or with nine million. (If you add the flat treads of the steps as well, you get 905. That is wrong in the other direction.)

So "cut it up finely and add up" is not a method that always works. This lesson is about making it work: *how to choose the pieces, what to write for one piece, and what you may leave out.*

## Building the idea

### Step 1: One piece, one line

Every problem in this lesson is solved in the same way.

1. Cut the thing into thin pieces, all in one direction.
2. Take *one* piece, somewhere in the middle, at the place x. Write its size as (something that you can see) times dx.
3. Say from where to where x goes. Add up.

The second line is the whole art. The integral afterwards is only calculation.

Start with the area between two curves, y = 4x − x² above and y = x below. A thin upright strip at the place x reaches from the lower curve to the upper one. Its height is *top minus bottom*:

$$dA = \bigl((4x - x^2) - x\bigr)\,dx = (3x - x^2)\,dx$$

Where do they meet? 3x − x² = 0 at 0 and at 3. So

$$A = \int_0^3 (3x - x^2)\,dx = 13.5 - 9 = 4.5$$

It does not matter whether the curves lie above or below the axis. A height is a difference, and shifting both curves up by 100 changes nothing. What does matter is which one is on top. If they cross inside your stretch, top and bottom change places. Then cut there, or the pieces cancel (lesson 10.2).

### Step 2: Choose the direction of the cut

The region between the parabola x = y² and the line x = y + 2 looks like a sail lying on its side.

{% include figure.html name="al-cut" caption="The same region, cut in two ways. An upright strip changes its lower end at x = 1. A lying strip always goes from the parabola to the line." %}

With upright strips you need two integrals. From x = 0 to 1 a strip goes from the lower branch of the parabola to the upper one. From 1 to 4 it goes from the line to the upper branch:

$$\begin{aligned} & \int_0^1 2\sqrt x\,dx + \int_1^4 \bigl(\sqrt x - (x - 2)\bigr)dx \\[4pt] &\quad = \frac43 + \frac{19}{6} = 4.5 \end{aligned}$$

With lying strips there is one kind only. At the height y it goes from the parabola on the left to the line on the right, so its length is *right minus left*:

$$\int_{-1}^{2} \bigl((y + 2) - y^2\bigr)\,dy = 4.5$$

So before you write anything, move a thin strip through the region in your mind. If its ends change their nature on the way, try the other direction.

### Step 3: Volumes are stacks of cuts

For a solid the thin piece is a slice. If the cut at the place x has the area A(x), the slice has the volume A(x) dx, and

$$V = \int_a^b A(x)\,dx$$

Kepler's barrel was exactly this ([lesson 10.9](/math/integral-calculus/numerical-integration/)). A pyramid with a square base of side a and the height H is another. Measure x from the *tip* downwards, because there the formula is simplest. At the depth x the side is a · x/H. So

$$V = \int_0^H \frac{a^2x^2}{H^2}\,dx = \frac{a^2}{H^2} \cdot \frac{H^3}{3} = \frac{a^2H}{3}$$

The famous third is the third from x². It holds for every tip, round, square or crooked, because each length in the cut grows like x and each area like x².

Two things follow from "only A(x) counts". First, a stack of coins that leans to one side has the same volume as an upright one. Second, two solids whose cuts have equal areas at every height have the same volume, whatever they look like. This is **Cavalieri's principle**. Bonaventura Cavalieri made a method out of it in 1635, before there were integrals.

### Step 4: Things that turn

Many things are round, because they were made on a lathe, on a potter's wheel or in a pipe. Let a curve with the distance r(x) from an axis turn around this axis. Then each cut is a disc:

$$dV = \pi\,r(x)^2\,dx$$

For the bowl the axis is upright, and r² = 16z:

$$V = \int_0^9 \pi \cdot 16z\,dz = 8\pi \cdot 81 = 2{,}036 \text{ cm}^3$$

If there is a hole along the axis, the cut is a ring between an inner radius r and an outer radius R. Its area is the big disc minus the small one:

$$dV = \pi\bigl(R^2 - r^2\bigr)\,dx$$

Not π(R − r)². That would be the disc you get if the *difference* turned around the axis by itself. With R = 5 and r = 4 the ring has 9π and the wrong formula gives π.

### Step 5: Onion skins

A slice at a right angle to the axis is not the only choice. One can also peel. Take all points of the bowl's inside that are between r and r + dr away from the axis. They form a thin tube. This is the **shell method**. Cut it open along its height and roll it flat. It is a sheet, 2πr long, h high and dr thick:

$$dV = 2\pi r \cdot h(r)\,dr$$

{% include figure.html name="al-shell" caption="The space in the bowl, taken apart in two ways. Left: discs, stacked. Right: tubes, one inside the other." %}

In the bowl, the tube at the distance r reaches from the wall, at the height r²/16, to the rim at 9:

$$\begin{aligned} V &= \int_0^{12} 2\pi r\left(9 - \frac{r^2}{16}\right)dr \\[4pt] &= 2\pi\,(648 - 324) = 2{,}036 \text{ cm}^3 \end{aligned}$$

The same, as it must be. Shells are the right choice when something depends on the *distance from the axis*: the speed of water in a pipe, the rain at some distance from a sprinkler, the people around a city centre (Example 2).

### Step 6: Lengths

Take a piece of a curve above a short stretch dx. Over that stretch it climbs by dy = y′ dx. Seen from close up it is straight (lesson 9.1), so Pythagoras applies:

$$ds = \sqrt{dx^2 + dy^2} = \sqrt{1 + y'^2}\,dx$$

{% include figure.html name="al-chord" caption="One piece of a curve, enlarged. For the area the missing triangle hardly counts. For the length the slope counts in full, however small the piece is." %}

The length of a curve, its **arc length**, is therefore

$$L = \int_a^b \sqrt{1 + f'(x)^2}\,dx$$

In lesson 8.9 a strip was bent into the shape y = x² from 0 to 1. Chords gave 1.41421, 1.46040, 1.47428 …, and an estimate of 1.4789. With y′ = 2x you get it exactly. Put u = 2x, and use the formula from [lesson 10.7](/math/integral-calculus/trigonometric-integrals-and-substitutions/):

$$\begin{aligned} L &= \int_0^1 \sqrt{1 + 4x^2}\,dx = \frac12\int_0^2 \sqrt{1 + u^2}\,du \\[4pt] &= \tfrac14\bigl(2\sqrt5 + \ln(2 + \sqrt5)\bigr) = 1.478943 \end{aligned}$$

If the curve is the path of something that moves, with x and y given as functions of the time t (lesson 6.13), the same triangle gives

$$L = \int \sqrt{x'(t)^2 + y'(t)^2}\,dt$$

The root is the speed. So this only says: the way is the sum of speed times time. It works in three dimensions too, or in three hundred, with one more square under the root for each direction. You will need that in the paper.

Two warnings. First, the root makes most of these integrals impossible in closed form. A sine wave already has none. Then use Simpson or, over full periods, trapezoids. Second, small slopes hardly count: $$\sqrt{1 + y'^2}$$ is about 1 + ½y′². A road that climbs 10 per cent all the way is only half a per cent longer than its line on the map.

### Step 7: What you may forget, and what not

Now to the bowl. Look at one layer from close up. The true wall is slanted, and the disc has an upright edge. Between them lies a small triangle.

For the *volume*: the disc has the size "something times dz". The triangle has the width r′dz and the height dz, so its size goes with dz². For thinner layers it does not only get smaller, it gets smaller *in comparison with the disc*. With a layer a tenth as thick, each triangle is a hundredth, and there are only ten times as many. Together: a tenth. In the limit nothing is left.

For the *edge*: its size is "something times dz". The true, slanted wall is $$\sqrt{1 + r'^2}$$ times as long. This factor does not know dz. It is the same for thick layers and for thin ones. Each piece is wrong by a fixed percentage, so the whole is wrong by a percentage, for ever.

This gives a rule for all such problems:

> The mistake in one piece must be small *compared with the piece*, not just small.

Or in the language of lesson 8.6: the piece is of the order dx. You may forget what is of the order dx². You may not forget what is of the order dx itself.

{% include viz.html type="function-plot" family="stairs" caption="Steps and chords for the same curve. Raise the number of pieces and watch three numbers: the area under the steps, the length of the steps, the length of the chords. Two of them go to the truth." %}

You have met this trap before, in Problem 13 of [lesson 8.1](/math/limits-and-continuity/two-questions-algebra-cannot-answer/): the staircase along a diagonal never gets shorter. Its most famous form is a "proof" that π = 4. Draw a square around a circle, fold its corners in, again and again. The line gets as close to the circle as you like, and its length stays 4 times the diameter. Being *close* to a curve says something about areas. About lengths it says only one half: a line that stays close to a curve cannot be much shorter, but it can be longer by any amount. For a length the *direction* has to fit too.

### Step 8: Surfaces of things that turn

Now the glaze can be ordered. A narrow belt of the bowl is 2πr long, and its width is not dz but the slanted ds:

$$dS = 2\pi r\,ds = 2\pi r\sqrt{1 + r'(z)^2}\,dz$$

For the bowl it is best to pull r under the root: $$r\sqrt{1 + r'^2} = \sqrt{r^2 + (r\,r')^2}$$. From r² = 16z follows 2r r′ = 16, so r r′ = 8. That makes it simple:

$$\begin{aligned} S &= 2\pi\int_0^9 \sqrt{16z + 64}\,dz \\[4pt] &= \frac{\pi}{12}\Bigl[(16z + 64)^{3/2}\Bigr]_0^9 \\[4pt] &= \frac{\pi}{12}\,(2{,}999.8 - 512) = 651.3 \text{ cm}^2 \end{aligned}$$

There it is.

Do the same for a ball. With $$r = \sqrt{R^2 - x^2}$$ we have r r′ = −x, so $$\sqrt{r^2 + x^2} = R$$, and

$$dS = 2\pi R\,dx$$

The x has gone. *Every slice of the same thickness has the same amount of skin*, whether it comes from the middle or from the end. In the middle the belt is long and narrow, near the pole it is short and wide, and the two balance exactly. For the whole ball that is 2πR · 2R = 4πR². Archimedes found this and was so proud of it that he wanted it on his gravestone.

And the nozzle? It draws one ring per layer, and the layers are, say, 0.02 centimetres thick. A ring at the height z is 2πr long, so all rings together are

$$\begin{aligned} \sum 2\pi r &= \frac{1}{0.02}\sum 2\pi r \cdot 0.02 \\[4pt] &\approx \frac{452}{0.02} = 22{,}600 \text{ cm} \end{aligned}$$

That is 226 metres of travel. And look which number has come up: the 452. For the glaze it was wrong, for the nozzle it is right, because the nozzle really does go round at steps of dz and not of ds. The sum over the edges was never a wrong sum. It was the answer to another question.

## Where the formula comes from

**The volume.** Let the area A(x) of the cut be continuous. In a slice from x to x + h the cut has a smallest area m and a largest one M. If the slices lie inside one another, the volume of the slice is between mh and Mh. Added up these are the lower and the upper sums of lesson 10.2, and both go to the integral. (In a skewed solid the slices do not lie inside one another. There Cavalieri's thought helps: push the slices straight without changing a single cut.)

**The length.** What *is* the length of a curve? Lesson 8.9 defined it: take points on the curve, join them by chords, and make the chords finer. A chord over a stretch from x to x + h has the rise f(x + h) − f(x). By the mean value theorem (lesson 9.14) that is exactly f′(c) h for some c in between. So the chord has *exactly* the length

$$\sqrt{h^2 + f'(c)^2h^2} = \sqrt{1 + f'(c)^2}\;h$$

Added up, that is a sum for the integral of $$\sqrt{1 + f'^2}$$, with one reading in each strip. If f′ is continuous, these sums go to the integral ✓. The steps of a staircase do not have this property. Their length is $$h + \lvert f'(c)\rvert\,h$$, and that goes to a different integral, the one of $$1 + \lvert f'\rvert$$.

**The belt.** A chord that turns around the axis makes a piece of a cone. Cut it open and roll it flat: a piece of a ring, with the mean length 2π times the mean of the two radii, and with the chord as its width. The two radii differ by something of the order h, so it does not matter which one you take. The chord is $$\sqrt{1 + r'^2}\,h$$, and that is not of a higher order. It has to stay.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Do not learn six formulas. Draw one thin piece and flatten it: a strip is a rectangle, a slice is a coin, a tube is a sheet, a belt is a ribbon. Write its size with one dx. Then ask what you have left out, and whether that has a dx² in it. If yes, it may go. If it has only a dx, it must stay.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: What does this lens weigh?

A magnifying glass is 80 millimetres wide. Both faces are parts of a sphere with the radius 100 millimetres, and they meet in a sharp edge. The glass weighs 2.5 grams per cubic centimetre. What does the lens weigh?

**Asked.** A mass, so first a volume.

**Plan.** The lens is round, so slice it at right angles to its axis. Each slice is a disc. The two halves are equal, so one half is enough. The question is from where to count. If I count from the centre of the sphere, the slice at the distance x has r² = 100² − x², and x goes from 91.65 to 100. Then the result is a small difference of two large numbers. It is better to count from the *top of the face*. Call the depth below the top t.

{% include figure.html name="al-lens" caption="One half of the lens, cut open. The centre of the sphere is far below. The depth t is counted from the top of the face." %}

**Work.** At the depth t the distance from the centre of the sphere is 100 − t. So

$$r^2 = 100^2 - (100 - t)^2 = 200t - t^2$$

How deep is one half? At the edge r = 40, so 200t − t² = 1,600. The centre is $$\sqrt{100^2 - 40^2} = 91.652$$ away from the plane of the edge, so the depth is H = 100 − 91.652 = 8.348 millimetres. Now add up the discs:

$$\begin{aligned} V &= \int_0^H \pi\,(200t - t^2)\,dt \\[4pt] &= \pi H^2\left(100 - \frac H3\right) \\[4pt] &= \pi \cdot 69.69 \cdot 97.217 = 21{,}284 \text{ mm}^3 \end{aligned}$$

Two halves have 42.57 cubic centimetres. The mass is 42.57 · 2.5 = 106 grams.

**Close.** Is that plausible? A flat disc, 80 millimetres wide and twice 8.35 thick, would have 83.9 cubic centimetres. The lens has half of that. It should have a little more than half, because for small t the face is nearly a parabola, and for a turned parabola it is exactly half (the bowl has $$\tfrac12 \cdot \pi \cdot 12^2 \cdot 9$$ too).

This "half of the surrounding disc" is worth keeping, because it shows how the weight grows. With the half width a the depth is about a²/200, so the volume goes like a² · a² = *a⁴*. A lens of twice the width with the same faces should therefore weigh about sixteen times as much, 1.7 kilograms. In fact it is even 2.2, because so wide a lens is deeper than a²/200 says: 40 millimetres and not 32. That is why big lighthouses do not have big lenses. Augustin Fresnel noticed around 1820 that only the slope of the face bends the light, and that the glass in between only has to be carried. So he left it out.

### Example 2: Your move. One probe in the pipe

Oil flows slowly through a pipe with the inner radius R = 2.5 centimetres. It sticks to the wall and is fastest in the middle. At the distance r from the axis its speed is

$$v(r) = v_0\left(1 - \frac{r^2}{R^2}\right), \qquad v_0 = 0.60 \text{ m/s}$$

- (a) How much oil passes in one second through the ring between r and r + dr? Add up the rings.
- (b) A technician averages the speed along a diameter and multiplies it by the area of the pipe. What does she get, and why is that wrong?
- (c) There is room for a single probe. At what distance from the axis does it read the true mean speed?
- (d) Water in a large, fast pipe has a much flatter profile, about $$v = v_0\,(1 - r/R)^{1/7}$$. Where does the probe belong now?

{% include figure.html name="al-pipe" caption="Left: the pipe from the front, with one ring. Right: the slow and the fast profile. In both the dot marks the place that moves at the mean speed." %}

<details class="check" markdown="1">
<summary>Part (a): the ring</summary>

The speed depends on the distance from the axis, so the pieces must be those on which this distance is the same: rings. Cut open, a ring is a strip, 2πr long and dr wide. In one second a tube of oil of the length v(r) passes through it:

$$dQ = v(r) \cdot 2\pi r\,dr$$

$$\begin{aligned} Q &= 2\pi v_0\int_0^R \left(r - \frac{r^3}{R^2}\right)dr \\[4pt] &= 2\pi v_0\left(\frac{R^2}{2} - \frac{R^2}{4}\right) = \frac12\,v_0 \cdot \pi R^2 \end{aligned}$$

With R = 0.025 m that is $$\tfrac12 \cdot 0.60 \cdot \pi \cdot 0.025^2 = 0.000589$$ cubic metres, or 0.589 litres per second. The mean speed is *half* the speed in the middle.

</details>

<details class="check" markdown="1">
<summary>Part (b): the mean along a diameter</summary>

Along the diameter the mean is

$$\frac1R\int_0^R v_0\left(1 - \frac{r^2}{R^2}\right)dr = \frac23\,v_0$$

and times πR² this gives 0.785 litres per second, a third too much. A centimetre of the diameter near the axis counts as much for her as a centimetre near the wall. But the outer centimetre stands for a ring with far more area. The fast oil in the middle is a small part of the oil. The factor that she forgot is the r in 2πr.

</details>

<details class="check" markdown="1">
<summary>Part (c): the place of the probe</summary>

The probe must read ½v0:

$$1 - \frac{r^2}{R^2} = \frac12$$

So $$r = R/\sqrt2 = 0.707R$$, and that is 1.77 centimetres. This circle cuts the pipe into two parts of equal area, inside and outside.

</details>

<details class="check" markdown="1">
<summary>Part (d): the flat profile</summary>

Put s = 1 − r/R, the distance from the wall in units of R. Then r = R(1 − s), and dr = −R ds. The limits turn around, and that uses up the minus sign:

$$\begin{aligned} Q &= 2\pi R^2v_0\int_0^1 s^{1/7}(1 - s)\,ds \\[4pt] &= 2\pi R^2v_0\left(\frac78 - \frac7{15}\right) = \frac{49}{60}\,v_0 \cdot \pi R^2 \end{aligned}$$

The mean is 0.8167 v0. The probe belongs where $$s^{1/7} = \tfrac{49}{60}$$, so $$s = \left(\tfrac{49}{60}\right)^7 = 0.242$$. It should be 0.242 R away from the wall, or 0.758 R from the axis. This number, 0.242, stood in an international standard for measuring the flow in large pipes with one probe.

**Check.** The two places are close together, 0.707 R and 0.758 R, although the profiles look very different. A probe in the *middle* would be a poor choice: what it reads must be multiplied by 0.5 for one profile and by 0.82 for the other, and you would have to know which one you have.

</details>

### Example 3: Off the usual path. The watch that walks too far

Someone walks exactly 1,000 metres along a straight dyke, at 1.25 metres per second. A watch notes the position every second. Each note is a little wrong, one metre to the left or one metre to the right, as chance has it. How long is the walk, according to the watch?

**The wrong turn.** "The length of a curve is the limit of the chords, so the finer the better. The watch takes 800 points. That is very fine. The result will be very close to 1,000 metres."

**Work.** Between two notes the person walks 1.25 metres. In half of the cases the error stays on the same side, and the chord has 1.25 metres. In the other half it changes sides, that is a jump of 2 metres sideways, and the chord has $$\sqrt{1.25^2 + 2^2} = 2.358$$. On average that is 1.804 metres for 1.25. The watch reports 800 · 1.804 = *1,443 metres*. That is 44 per cent too much.

{% include figure.html name="al-gps" caption="The same walk, noted every second and every ten seconds. The sideways errors are equally large in both. Only in the first do they make the line much longer." %}

Now take a note only every 10 seconds. The person walks 12.5 metres in between, and the two chords are 12.5 and $$\sqrt{12.5^2 + 2^2} = 12.659$$. The mean is 12.58, and the watch reports 1,006 metres. *Fewer points give a better length.*

Then take one note every two minutes! On a straight dyke that is excellent. But on a round path in a park, with a radius of 50 metres, the chords cut off the bends. All lengths are in metres, for a true length of 1,000:

| every | step | dyke | round path |
| --- | --- | --- | --- |
| 1 s | 1.25 | 1,443 | 1,443 |
| 10 s | 12.5 | 1,006 | 1,004 |
| 60 s | 75 | 1,000 | 909 |
| 120 s | 150 | 1,000 | 665 |

(In the first two rows of the last column both errors are at work.)

Too often is wrong and too rarely is wrong. The two mistakes even have opposite signs. For steps of d metres, noise adds about 1/d² of the length, and bends with the radius R take away about d²/(24R²). For R = 50 they cancel at $$d = \sqrt[4]{24 \cdot 50^2} = 15.7$$ metres, one note every 12.5 seconds. For another path it would be another number.

**How to notice.** The definition of length in lesson 8.9 takes points *on* the curve. These points are beside it. Ask what an error does to one piece. Here the piece has 1.25 metres, and the error has 2. An error that does not shrink together with the piece wins in the end, exactly as in the bowl. A quick test in practice: put the watch on a table for an hour. If it reports 3 kilometres, you know what it is adding up. With the errors above it would even be 3.6.

**What to do instead.** Smooth the track first, and then measure. Or do not use positions at all: many receivers can also measure the speed directly, and the integral of the speed is the length. In that sum errors to both sides cancel, instead of piling up.

**Close.** The *area* has none of these troubles. Someone walks once around a round field with a radius of 50 metres, 314 metres in all, with a note every second and the same errors of 1 metre inwards or outwards. The watch gives about 450 metres for the way round. For the area it gives 7,850 square metres, give or take 20, and the truth is 7,854. Each error adds or removes a thin triangle, and these cancel. *Lengths are fragile. The area inside a line and the volume inside a wall are robust.* A line can become longer without going anywhere, and so can the area of a bent skin, as the steps of the bowl have shown. What they enclose cannot. (Neighbouring errors of a real receiver are usually alike, so real watches do better than this one. The direction of the mistake is the same.)

## What people get wrong

- **"The ring has the area π(R − r)²."** That is a small full disc. The ring is πR² − πr². *How to notice:* let the ring be thin and large, R = 100 and r = 99. It has a long way round, so it must have a decent area. The wrong formula gives π.
- **The missing 2πr.** The mean over a radius is not the mean over a disc. *How to notice:* put the value 1 everywhere. A correct sum of rings gives πR², the area. If yours gives R, the rings are not in it.
- **An upright edge for a slanted one.** Writing 2πr dz for a surface or dx for a length. *How to notice:* make the slope very steep. A true length must become large. If your formula does not know the slope, it is not a length.
- **The root pulled apart.** $$\sqrt{1 + y'^2}$$ is not 1 + y′. The second one is the length of the stairs. *How to notice:* try a slope of 1. The diagonal of a square is 1.414 times the side, not 2.
- **Curves that change places.** Top minus bottom becomes negative after a crossing, and the two areas cancel. *How to notice:* solve "top = bottom" before you integrate, and look for solutions inside the stretch.
- **Limits of the wrong letter.** The strip has a dy, and the limits are places on the x-axis. *How to notice:* say the sentence aloud, "y goes from … to …", with units if there are any.
- **"Finer is always better."** Only if the points are on the curve, and only for a quantity whose mistake in one piece shrinks faster than the piece. *How to notice:* compute with n and with 2n pieces. A length that keeps growing at a steady rate is measuring noise.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the area between the two curves. Sketch first, and choose the direction of the strips.

- (a) y = 6x − x² and y = 2x
- (b) y = sin x and y = cos x, between two neighbouring crossings
- (c) x = y² and x = 8 − y²
- (d) y = $$e^x$$ and y = $$e^{-x}$$, from x = 0 to x = ln 3

<details class="check" markdown="1">
<summary>Solution</summary>

(a) They meet where 4x − x² = 0, at 0 and 4. The strip is 4x − x² high: 32 − 64/3 = 32/3.

(b) They cross at π/4 and at 5π/4. Between them the sine is on top. The antiderivative of sin x − cos x is −cos x − sin x. At 5π/4 it is √2, at π/4 it is −√2. The area is 2√2 = 2.828.

(c) Lying strips. They meet where 2y² = 8, at y = −2 and y = 2. The strip goes from y² to 8 − y², so it is 8 − 2y² long: 32 − 32/3 = 64/3 = 21.33. With upright strips you would need two integrals with roots.

(d) The antiderivative is $$e^x$$ + $$e^{-x}$$. At ln 3 it is 3 + ⅓, at 0 it is 2. The area is 4/3.

**Check.** (a) The strip is highest at x = 2, and there it is 4. A parabola fills two thirds of its box: ⅔ · 4 · 4 = 32/3 ✓. In (c) the box is 8 long and 4 high: ⅔ · 32 = 64/3 ✓.

**Answer:** (a) 32/3. (b) 2√2. (c) 64/3. (d) 4/3.

</details>

**2.** The base of a solid is a disc with the radius 3. Every cut at a right angle to one fixed diameter is

- (a) a square,
- (b) an equilateral triangle,
- (c) a half disc,

standing upright on the base. Find the three volumes. What do you notice about their ratios?

<details class="check" markdown="1">
<summary>Solution</summary>

At the place x on the diameter the base is s = 2√(9 − x²) wide. That is the side of the square, the side of the triangle and the diameter of the half disc.

(a) A = s² = 4(9 − x²). From −3 to 3: 4 · (54 − 18) = 144.

(b) A = ¼√3 · s² = √3(9 − x²). So 36√3 = 62.35.

(c) A = ½π(½s)² = ½π(9 − x²). So 18π = 56.55.

The ratios are those of the cuts, at every place the same: 1 to 0.433 to 0.393. If all cuts of one solid are k times the cuts of another, so is the volume.

**Check.** (c) is half of a ball with the radius 3: ½ · 36π = 18π ✓.

**Answer:** (a) 144. (b) 36√3 = 62.35. (c) 18π = 56.55.

</details>

**3.** The region under y = √x, from x = 0 to x = 4, turns around different axes. Find the volume.

- (a) around the x-axis
- (b) around the y-axis, with shells
- (c) around the y-axis, with rings
- (d) around the line y = 2

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Discs with r² = x: π · 8 = 8π = 25.1.

(b) A shell at the distance x is √x high: $$2\pi\displaystyle\int_0^4 x^{3/2}\,dx = 2\pi \cdot \tfrac25 \cdot 32 = \tfrac{128}{5}\pi = 80.4$$.

(c) At the height y the region goes from x = y² to 4. The ring has the area π(16 − y⁴), with y from 0 to 2: π(32 − 6.4) = 25.6π ✓. The same as (b).

(d) Now the outer radius is 2, from the axis down to y = 0. The inner radius is the gap between the curve and the axis, 2 − √x. The ring has the area

$$\pi\bigl(4 - (2 - \sqrt x)^2\bigr) = \pi\,(4\sqrt x - x)$$

and the volume is π(64/3 − 8) = 40π/3 = 41.9.

**Check.** (b) The region has the area 16/3. Its middle lies to the right of x = 2, because the region is higher there, and surely to the left of 3. One turn takes it between 2π · 2 and 2π · 3 far. So the volume must lie between 16/3 · 4π = 67 and 16/3 · 6π = 101 ✓. (Problem 13 explains this trick.)

**Answer:** (a) 8π. (b) 128π/5. (c) the same. (d) 40π/3.

</details>

**4.** Find the length of the curve.

- (a) y = ⅔$$x^{3/2}$$, from x = 0 to 3
- (b) y = ¼x² − ½ln x, from x = 1 to e
- (c) y = cosh x, from x = 0 to 1
- (d) the path x = 3t², y = 2t³, from t = 0 to 1

<details class="check" markdown="1">
<summary>Solution</summary>

(a) y′ = √x, so $$\displaystyle\int_0^3 \sqrt{1 + x}\,dx = \tfrac23(8 - 1) = \tfrac{14}{3} = 4.667$$.

(b) y′ = ½x − 1/(2x). Its square is ¼x² − ½ + 1/(4x²). With the 1 the middle term becomes +½, and the whole is again a square, (½x + 1/(2x))². The root is gone:

$$\begin{aligned} L &= \int_1^e \left(\frac x2 + \frac1{2x}\right)dx \\[4pt] &= \frac{e^2 - 1}{4} + \frac12 = 2.097 \end{aligned}$$

(c) y′ = sinh x, and 1 + sinh² x = cosh² x (lesson 7.8). So L = sinh 1 = 1.175. For a hanging chain the length is as easy as the height.

(d) x′ = 6t and y′ = 6t². The speed is $$6t\sqrt{1 + t^2}$$. With u = 1 + t² the length is $$2\,(2^{3/2} - 1) = 3.657$$.

**Check.** A curve is at least as long as the straight line between its ends. (a) √(9 + 12) = 4.58 ✓. (d) √(9 + 4) = 3.61 ✓. Each curve is only a little longer, as it should be for a curve without wild turns.

**Answer:** (a) 14/3. (b) 2.097. (c) 1.175. (d) 3.657.

</details>

**5.** Five results from an exam. Each is wrong. Say what the writer has forgotten, and put it right.

- (a) The region between y = x and y = x², from 0 to 1, turns around the x-axis. "V = π∫(x − x²)² dx = π/30."
- (b) A paper cone is 4 deep, with a rim of radius 3. "Skin = ∫ 2π · ¾z dz from 0 to 4 = 12π."
- (c) "The line y = x from 0 to 3 has the length ∫(1 + 1) dx = 6."
- (d) "The area between y = x³ and y = x from −1 to 1 is ∫(x − x³) dx = 0."
- (e) At r kilometres from the centre of a storm 30 − 3r millimetres of rain fell, up to r = 10. "The mean over the whole disc is 15 millimetres."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The ring is πR² − πr², not π(R − r)². Right: π∫(x² − x⁴) dx = π(⅓ − ⅕) = 2π/15, four times as much.

(b) The edge is slanted. Along the wall a piece is √(1 + (¾)²) = 5/4 times dz long. Right: 12π · 5/4 = 15π. (Unrolled, the cone is a part of a disc with the radius 5: π · 3 · 5 ✓.)

(c) The root was pulled apart. Right: √(1 + 1) · 3 = 3√2 = 4.24. The 6 is the length of the stairs.

(d) At 0 the curves change places. Right: 2 · ∫₀¹(x − x³) dx = 2 · ¼ = ½.

(e) The mean was taken along a radius. A ring far out is larger, and little rain fell there. Right:

$$\begin{aligned} & \frac{1}{100\pi}\int_0^{10} (30 - 3r) \cdot 2\pi r\,dr \\[4pt] &\quad = \frac{2}{100}\,(1{,}500 - 1{,}000) = 10 \text{ mm} \end{aligned}$$

**Check.** (e) is the volume of a cone with the height 30 mm, spread over its base: a third of 30 ✓.

**Answer:** (a) 2π/15. (b) 15π. (c) 3√2. (d) ½. (e) 10 mm.

</details>

### In the wild

**6.** *A wavy roof.* A factory presses flat steel into wavy sheets. The profile is a sine wave, 4 centimetres high from the bottom of a valley to the top of a ridge, and it repeats every 12 centimetres.

- (a) Write the profile as a formula and give its steepest slope.
- (b) How much flat steel goes into one wave? Use the trapezoid rule with 8 strips over one full wave.
- (c) How wide must the flat sheet be for a finished roof sheet that is 90 centimetres wide?
- (d) For small slopes one can use √(1 + s²) ≈ 1 + ½s². What does that give here, and is it good enough?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) y = 2 sin(2πx/12). The slope is y′ = (π/3) cos(πx/6), at most 1.0472. That is 46 degrees.

(b) At steps of 1.5 centimetres the cosine is 1, 0.7071, 0, −0.7071, −1 and so on. The root √(1 + y′²) is 1.4480 twice in a wave, 1.2443 four times, and 1 twice. Over a full wave the trapezoid rule is just the mean of these eight numbers (lesson 10.9):

$$\frac{2 \cdot 1.4480 + 4 \cdot 1.2443 + 2 \cdot 1}{8} = 1.2341$$

One wave needs 12 · 1.2341 = 14.81 centimetres.

(c) 90 · 1.2341 = 111 centimetres.

(d) The mean of ½y′² is ½ · 1.0966 · ½ = 0.274, because the square of a cosine has the mean ½. So 1.274, or 115 centimetres. That is 3 per cent too much steel. The slopes are not small here.

**Check.** One wave as a zigzag of four straight lines, each going 3 along and 2 up or down: 4 · √13 = 14.42. The curve must be a little longer ✓.

**Answer:** (a) slope up to 1.047. (b) 14.8 cm per wave. (c) 111 cm. (d) 115 cm, too much.

</details>

**7.** *Slices from a scanner.* A scan shows a gland in slices, one every 5 millimetres. A doctor draws around the gland in each slice, and the program gives the areas in square centimetres: 0, 3.1, 7.8, 11.2, 12.6, 11.0, 7.4, 2.9, 0.

- (a) What is the volume?
- (b) Use only every second slice, once the even ones and once the odd ones. What does that say about the error in (a)?
- (c) A quick rule treats the gland as an egg: ⅔ of the largest cut times the length. What does it give?
- (d) Half a year later the slices give 30.1 cubic centimetres. Has the gland grown? Would a ruler on the largest slice have shown it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) V = ∫A(x) dx, with strips of 0.5 centimetres. Both ends are 0, so the sum is simple: 0.5 · 56.0 = 28.0 cubic centimetres.

(b) Every second slice, 1 centimetre apart. 0 + 7.8 + 12.6 + 7.4 + 0 = 27.8. The others: 3.1 + 11.2 + 11.0 + 2.9 = 28.2. The two differ by 1.4 per cent, although each uses half of the slices. With all of them the error from slicing is well below that.

(c) ⅔ · 12.6 · 4.0 = 33.6. That is 20 per cent too much. The gland is more pointed than an egg.

(d) 30.1/28.0 = 1.075. The slicing error is well under one per cent, so slicing does not explain this. What remains is how carefully the outlines were drawn, and one should ask that. A ruler would not have shown it. The volume goes with the cube of a length, and $$\sqrt[3]{1.075} = 1.024$$. A width of 4 centimetres would have become 4.1.

**Check.** Simpson's rule for (a): (0.5/3) · (4 · 28.2 + 2 · 27.8) = 28.1 ✓.

**Answer:** (a) 28.0 cm³. (b) 27.8 and 28.2, so the error is small. (c) 33.6 cm³. (d) By 7.5 per cent; a ruler would have to see 1 mm.

</details>

**8.** *Two tunnels.* Two straight tunnels with round cross-sections, each with the radius 3 metres and 40 metres long, cross at a right angle at the same height. The builder sends a bill for two tunnels.

- (a) Cut the space that belongs to both tunnels at the height z above their axes. What shape is the cut, and how large?
- (b) How much space is common to both?
- (c) A cubic metre costs 90 dollars. How much too high is the bill?
- (d) A ball with the radius 3 fits into the common space. Compare the cuts, and get the volume of a ball without any new integral.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At the height z each tunnel is 2√(9 − z²) wide. One runs from north to south, the other from west to east. The common part of two such strips is a *square*. Its area is 4(9 − z²).

{% include figure.html name="al-tunnels" caption="The two tunnels from above, cut at one height. The common part is a square, and the ball inside is cut in a circle that touches its sides." %}

(b) From z = −3 to 3: 4 · (54 − 18) = 144 cubic metres. There is no π in it, although everything here is round.

(c) Two tunnels are 2 · 9π · 40 = 2,262 cubic metres, and 144 of them were counted twice. The bill is 144 · 90 = 12,960 dollars too high.

(d) The ball is cut in a circle with the radius √(9 − z²). It touches the four sides of the square. At every height the circle has π/4 of the square. So the ball has π/4 of the common space: π/4 · 144 = 36π. In general that is (4/3)πr³. The Chinese mathematicians Zu Chongzhi and Zu Geng, father and son, found the volume of the ball in this way around the year 500.

**Check.** The common space must be smaller than the cube of side 6 around it, 216, and larger than the ball, 113. It is 144 ✓.

**Answer:** (a) a square, 4(9 − z²). (b) 144 m³. (c) 12,960 dollars. (d) 36π, or (4/3)πr³.

</details>

**9.** *The kitchen roll.* A roll of kitchen paper has a cardboard core with the radius 2 centimetres. The full roll has the radius 6 centimetres. One layer of paper is 0.025 centimetres thick.

- (a) How long is the paper?
- (b) What is the radius when half of the paper is gone?
- (c) How much paper is in the outermost centimetre, and how much in the innermost?
- (d) Why does a roll always seem to come to an end so suddenly?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Peel. The layers between r and r + dr are dr/0.025 in number, and each is 2πr long. So

$$\begin{aligned} L &= \int_2^6 \frac{2\pi r}{0.025}\,dr \\[4pt] &= \frac{\pi\,(36 - 4)}{0.025} = 4{,}021 \text{ cm} \end{aligned}$$

or 40 metres. (Seen from the side: the area of the ring is the length times the thickness.)

(b) Half the paper is half the ring: r² − 4 = 16, so r = √20 = 4.47 centimetres.

(c) From 5 to 6: π(36 − 25)/0.025 = 1,382 centimetres. From 2 to 3: π(9 − 4)/0.025 = 628 centimetres. That is 13.8 metres against 6.3.

(d) People judge the roll by its thickness. When half the paper is gone, the roll still has 2.47 of its 4 centimetres, 62 per cent. And then each sheet takes away more thickness than the one before.

**Check.** There are 4/0.025 = 160 turns, and the mean radius is 4: 160 · 2π · 4 = 4,021 ✓.

**Answer:** (a) 40 m. (b) 4.47 cm. (c) 13.8 m and 6.3 m. (d) Thickness is not length.

</details>

**10.** *Belts on a globe.* Take the Earth as a ball with the radius 6,371 kilometres.

- (a) What share of its surface lies between the two tropics, at 23.44 degrees north and south?
- (b) What share lies north of the Arctic Circle, at 66.56 degrees?
- (c) A satellite at the height h sees the part of the Earth up to its horizon. Show that this is the share ½h/(R + h).
- (d) How large is this share for a satellite at 780 kilometres and for one at 35,786 kilometres? How many of each does one need at the very least to see the whole Earth?

<details class="check" markdown="1">
<summary>Solution</summary>

A belt of a ball has the area 2πR · dx, with x along the axis (Step 8). So the share of a belt is its thickness *along the axis*, divided by the diameter 2R.

(a) The latitude φ is at the height R sin φ above the equator. The belt is 2R sin 23.44° thick: the share is sin 23.44° = 0.398. Two fifths of the Earth lie in the tropics.

(b) ½(1 − sin 66.56°) = ½(1 − 0.9175) = 0.041.

(c) The line from the satellite to the horizon touches the ball. The right triangle with the hypotenuse R + h and the side R shows that the horizon circle lies at the height x = R²/(R + h), measured from the centre towards the satellite. (Similar triangles: x is to R as R is to R + h.) The cap is R − x thick:

$$\frac{R - x}{2R} = \frac12\left(1 - \frac{R}{R + h}\right) = \frac12 \cdot \frac{h}{R + h}$$

{% include figure.html name="al-globe" caption="The cap that the satellite sees, from the side. Its share of the surface is its thickness divided by the diameter." %}

(d) At 780 kilometres: 780/(2 · 7,151) = 0.0545. One needs at least 1/0.0545 = 18.3, so 19. At 35,786 kilometres: 0.424, so by the area at least three. But the area gives only a lower bound, because round caps cannot cover a ball without overlapping. Here three are never enough. No satellite sees half of the Earth, so none sees as far as a quarter turn from the point below it. Lay a plane through the centre of the Earth and the points below two of the satellites. At right angles to it there are two places on the Earth, one on each side, and both are exactly a quarter turn away from both points. So both are still unseen. They lie opposite each other, and a third satellite cannot see two opposite places. One needs at least four. For the low satellites, too, the true number is well above 19.

**Check.** For very large h the share goes to ½ ✓. For small h it is about h/(2R), a cap that is πd² with d = √(2Rh), the distance to the horizon ✓.

**Answer:** (a) 39.8 per cent. (b) 4.1 per cent. (c) as shown. (d) 5.45 and 42.4 per cent; at least 19 and at least 4.

</details>

### Stretch

**11.** *The ring that does not know its ball.* Drill a round hole straight through the middle of a wooden ball. The ring that is left is 6 centimetres high. You are not told how large the ball was.

- (a) Let the ball have the radius R. What is the radius of the hole?
- (b) Find the volume of the ring with ring-shaped cuts. What has happened to R?
- (c) Check it with shells for R = 5.
- (d) Now take the Earth as the ball. The ring is still 6 centimetres high and it goes around the equator. How can it have the same volume?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rim of the hole is at the height 3 on the ball. So b² = R² − 9.

(b) At the height z the outer radius is √(R² − z²). The ring has the area

$$\pi\bigl((R^2 - z^2) - (R^2 - 9)\bigr) = \pi\,(9 - z^2)$$

The R has dropped out at every height. The volume is π(54 − 18) = 36π = 113.1 cubic centimetres. That is the volume of a ball with the radius 3, the case in which the hole has no width.

{% include figure.html name="al-ring" caption="Two rings with the same height, from balls of different size. The larger the ball, the longer and the thinner the ring." %}

(c) The hole has the radius 4. The shells go from 4 to 5 and are 2√(25 − r²) high:

$$\begin{aligned} & \int_4^5 4\pi r\sqrt{25 - r^2}\,dr \\[4pt] &\quad = \frac{4\pi}{3}\,(25 - 16)^{3/2} = 36\pi \end{aligned}$$

(d) It is unbelievably thin. At its thickest place it has R − √(R² − 9), about 9/(2R) = 4.5/637,100,000 = 0.000 000 007 centimetres. That is less than an atom. But it is 40,000 kilometres long.

**Check.** A cut through this thin ring is a flat piece of a parabola, ⅔ · 6 · 7.063 · 10⁻⁹ = 2.825 · 10⁻⁸ square centimetres. Times 2πR = 4.003 · 10⁹ centimetres it gives 113.1 ✓.

**Answer:** (a) √(R² − 9). (b) 36π, for every ball. (c) the same. (d) It is thinner than an atom.

</details>

**12.** *Endless length in a small box.* Let y = x sin(π/x) for 0 < x ≤ 1, and y = 0 at x = 0.

- (a) Where is the curve zero? How high is it, at least, somewhere between the zeros 1/(n + 1) and 1/n?
- (b) Show that the piece between these zeros is at least 2/(n + ½) long. What follows for the whole curve?
- (c) Is the area between the curve and the axis finite?
- (d) Do the same with y = x² sin(π/x).
- (e) You make the curve in (a) of wire, one metre wide. A wiggle can not be narrower than an atom, 10⁻¹⁰ metres. How long is your wire at least?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) sin(π/x) = 0 for x = 1/n. In the middle between two such places, in terms of 1/x, that is at x = 1/(n + ½), the sine is 1 or −1. There the curve is 1/(n + ½) away from the axis.

(b) The curve starts at the axis, goes at least that far, and comes back. That takes at least 2/(n + ½). So the length is at least

$$\frac{2}{1.5} + \frac{2}{2.5} + \frac{2}{3.5} + \cdots$$

These pieces are larger than those of 2/2 + 2/3 + 2/4 + …, and that sum has no ceiling (lesson 5.3). The curve has *no finite length*, although it fits into a box of 1 by 2 and has two ends.

(c) Yes. The curve stays between −x and x, so the area is at most ½.

(d) Now each piece goes out once and comes back once, and it is never further from the axis than 1/n². And a piece is never longer than its stairs, so it is at most (its width) + 2/n². All widths together are 1, and the sum of 2/n² is finite (it is π²/3 = 3.29). This curve has a finite length, below 4.3.

(e) The piece number n is 1/n − 1/(n + 1), about 1/n², wide. It is as narrow as an atom for n = 10⁵. The sum of 2/(n + ½) up to there is about 2 ln(10⁵) = 23. The wire is about 23 metres long at least. A curve in nature always has a finite length, but which one depends on where you stop.

**Check.** Compare with lesson 10.10: one power of x decides. The border runs exactly between the two curves, at 1/n against 1/n².

**Answer:** (a) at 1/n; at least 1/(n + ½). (b) no finite length. (c) yes, at most ½. (d) finite, below 4.3. (e) about 23 m.

</details>

**13.** *The inner tube.* The inner tube of a bicycle wheel is a pipe with the radius a, bent into a circle. The centre line of the pipe has the radius R.

- (a) Find its volume with shells around the axis of the wheel. Use r = R + u, and look at the symmetry before you calculate.
- (b) Find its surface with belts.
- (c) R = 30 centimetres, a = 2.5 centimetres. How much air is in it, and how much rubber does it need?
- (d) Both results have the form (something) · 2πR. Say in words what they mean. Use it on the region of Problem 3(b): where is its middle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A shell at r = R + u is 2√(a² − u²) high, with u from −a to a:

$$V = \int_{-a}^{a} 2\pi\,(R + u) \cdot 2\sqrt{a^2 - u^2}\,du$$

The part with u is odd, so it is 0: what the outer half gains, the inner half loses. What remains is 2πR times the area under two half circles, 2πR · πa² = 2π²Ra².

(b) Let the angle θ run once around the pipe. A piece of the skin is a dθ wide and it is at the distance R + a cos θ from the axis. Its belt has the area 2π(R + a cos θ) · a dθ. The cosine adds up to 0 over a full turn. So S = 2πR · 2πa = 4π²Ra.

(c) V = 2π² · 30 · 6.25 = 3,701 cubic centimetres, 3.7 litres. S = 4π² · 30 · 2.5 = 2,961 square centimetres, about 0.3 square metres.

(d) *Volume = area of the cut times the way of its middle. Surface = rim of the cut times the way of its middle.* Pappus of Alexandria knew this about 1,700 years ago. In Problem 3(b) the volume was 128π/5 and the area 16/3. So the middle went (128π/5)/(16/3) = 4.8π far, and that is 2π · 2.4. The middle is at x = 2.4. The next lesson finds such middles directly.

**Check.** Cut the tube open and bend it straight. It becomes a pipe with the length 2πR. The outer side is compressed and the inner side is stretched, and the two cancel ✓.

**Answer:** (a) 2π²Ra². (b) 4π²Ra. (c) 3.7 litres, 2,961 cm². (d) x = 2.4.

</details>

## In a paper

M. Raghu, B. Poole, J. Kleinberg, S. Ganguli and J. Sohl-Dickstein, "On the Expressive Power of Deep Neural Networks", International Conference on Machine Learning, 2017. A deep network sends its input through many layers, one after the other. What does it gain by that? The authors move the input slowly along a curve, watch the curve that the output draws, and measure how *long* it is. A long, crumpled curve means that the network can tell things apart that were close together.

**The setting.** The curve is x(t), with t from 0 to 1. It lives in a space with many directions, one for each number in the input. Its length is defined as in Step 6. In the paper's words:

> Intuitively, the arc length breaks x(t) up into infinitesimal intervals and sums together the Euclidean length of these intervals.

Each layer has k units. A unit multiplies the k numbers that come in by k weights, adds up, and passes on the result h if it is positive, otherwise 0. (That is a *ReLU*.) The weights are drawn by chance, around 0, and the mean of their squares is $$\sigma_w^2/k$$. The central result is Theorem 3(a). After d layers the expected length obeys

$$\mathbb{E}\bigl[\,l(z^{(d)})\bigr] \ge O\!\left(\frac{\sigma_w\sqrt k}{\sqrt{k + 1}}\right)^{\!d} l(x)$$

and the paper comments:

> That is, l(x(t) grows exponentially with the depth of the network, but the width only appears as a base (of the exponent).

**Work it.**

- (a) One of the paper's examples is the arc x(t) = cos(πt/2) x₀ + sin(πt/2) x₁. Take x₀ = (1, 0) and x₁ = (0, 1). Find its length with the formula, and compare it with the straight line.
- (b) Send this arc through one small layer by hand. The first unit has the weights 1 and 1, the second 1 and −1. How long is the new curve? How long would it be without the "otherwise 0"?
- (c) Now a layer with k units and random weights. A small piece δ of the curve goes in. What is, on average, the square of the length of the piece that comes out? Use this: the weights w and −w are equally likely.
- (d) Conclude: the expected length after d layers is at most $$(\sigma_w/\sqrt2)^d$$ times the length at the start.
- (e) Compare with Theorem 3(a) for $$\sigma_w = \sqrt2$$, which is the usual choice in practice, k = 100 and d = 20. Then for $$\sigma_w = 2$$. Which of the two statements is wrong?
- (f) The proof in the paper's appendix has one line for a single layer. It says that the expected length of a small piece is multiplied by at least

$$\frac{1}{\sqrt2}\left(\frac{-\sigma\sqrt k}{2^k} + \sigma\,\frac{\sqrt k}{\sqrt{2(k + 1)}}\right)$$

and then it goes on:

> But the expression on the right hand side has exactly the asymptotic form $$O(\sigma\sqrt k/\sqrt{k + 1})$$, and we finish as in (c).

Where did the mistake happen?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x(t) = (cos(πt/2), sin(πt/2)). Its derivative is π/2 · (−sin, cos), and that has the length π/2 for every t. So l = π/2 = 1.571. The straight line has √2 = 1.414. The arc is 11 per cent longer.

(b) Write θ for the angle, from 0 to π/2. The units have h₁ = cos θ + sin θ and h₂ = cos θ − sin θ. The derivatives are cos θ − sin θ and −sin θ − cos θ. The sum of their squares is always 2. So without the "otherwise 0" the new curve has the length √2 · π/2 = 2.221. The layer would stretch everything by √2.

But h₂ is negative for θ > π/4. There the second unit gives 0, and only h₁ moves. It falls from √2 back to 1. The two halves are

$$\begin{aligned} & \sqrt2 \cdot \frac{\pi}{4} + (\sqrt2 - 1) \\[4pt] &\quad = 1.111 + 0.414 = 1.525 \end{aligned}$$

The curve has become a little *shorter* than it was.

{% include figure.html name="al-fold" caption="The arc before and after the small layer. The second unit goes silent for the upper half of the arc, and there the curve is pressed flat onto the axis." %}

(c) One unit answers to the piece with w · δ, the sum of all $$w_i\delta_i$$. The mean of its square is $$\lVert\delta\rVert^2\,\sigma_w^2/k$$: the mixed products cancel on average, and each square brings $$\delta_i^2\,\sigma_w^2/k$$. That is without the "otherwise 0". With it, the unit passes the piece on only if h = w · x is positive. If w does so, −w does not, and (w · δ)² is the same for both. So exactly *half* of the mean square survives. All k units together:

$$\mathbb{E}\,\lVert\delta z\rVert^2 = \frac{\sigma_w^2}{2}\,\lVert\delta\rVert^2$$

This holds for every width k, and for every direction of the piece.

(d) Layer by layer the mean of the square is multiplied by $$\sigma_w^2/2$$, so after d layers it is $$(\sigma_w^2/2)^d\,\lVert\delta x\rVert^2$$. The square of a mean is never larger than the mean of the squares (lesson 9.10). So the mean length of the piece is at most $$(\sigma_w/\sqrt2)^d\,\lVert\delta x\rVert$$. The length of a curve is the sum of its pieces, and what holds for each piece with the same factor holds for the sum.

(e) For $$\sigma_w = \sqrt2$$ the factor in (d) is 1. The expected length does not grow at all. The theorem has the base √2 · 10/√101 = 1.407, and 1.407²⁰ is about 930. If the constant in front were anything but tiny, the curve would become hundreds of times longer, and for a deeper network it would beat any constant. Both cannot be true, and (d) has a proof of four lines. *The theorem is wrong as printed.*

For $$\sigma_w = 2$$ the length can grow: by at most √2 per layer, 1,024 times in 20 layers. The theorem says 1.99²⁰, nearly a million. So growth with depth is real, but only if the weights are large enough: $$\sigma_w > \sqrt2$$.

(f) For a large k the first term in the bracket is tiny, and the two roots of 2 multiply:

$$\frac1{\sqrt2} \cdot \frac{\sigma\sqrt k}{\sqrt2\,\sqrt{k + 1}} = \frac12 \cdot \frac{\sigma\sqrt k}{\sqrt{k + 1}}$$

This line is fine. The next step puts the ½ into the O, where constant factors do not count. For one layer that is allowed. But then "we finish as in (c)" takes the d-th power. *The constant factor is there in every layer*, and it becomes $$(\tfrac12)^d$$. For d = 20 that is a millionth.

It is the bowl again. A factor that is the same in every piece does not go away when the pieces are put together.

</details>

**What came of it.** B. Hanin, R. Jeong and D. Rolnick took this up in 2021, in "Deep ReLU Networks Preserve Expected Length". They write that Theorem 3(a) "has a critical typo", namely that a 2 was left out in the denominator, and that this makes the statement false. Their own result:

> We prove that in fact this is not the case: the expected length distortion does not grow with depth, and indeed shrinks slightly, for ReLU networks with standard random initialization.

There had been a sign. In 2017 the first authors saw in their own experiment that the network with $$\sigma_w^2 = 2$$ did not start in the regime of exponential growth, and they called this "a surprising observation". By (d) it is what one should expect. They also saw that training makes the weights larger, and the curves with them. That part does not depend on the missing factor.

**Four things for a reader.** When a length is claimed to grow, ask by which factor *one piece* grows in one step, and work that out for the simplest case. Be careful when an O is raised to a power: O hides a constant, and a constant to the power d is not a constant. Put the most common setting into the formula, here $$\sigma_w = \sqrt2$$, and see whether the claim still makes sense. And take a sentence like "a surprising observation" as an invitation. Sometimes the observation is right and the formula is not.

## In code

Optional. Nothing later depends on it.

The program sends an arc of 41 points through six random layers and adds up the chords. It does this for 30 networks and prints the mean length after layers 1, 3 and 6, as a multiple of the length at the start. The last two columns are the bound from part (d) and the claim of the theorem.

```python
"""How much longer does a path become in a random network?"""
from math import cos, pi, sin, sqrt
from random import Random


def length(path):
    """Sum of the chords between neighbouring points."""
    return sum(sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))
               for p, q in zip(path, path[1:]))


def layer(path, sigma, rng):
    """Random weights with spread sigma/sqrt(width), then max(0, h)."""
    k = len(path[0])
    s = sigma / sqrt(k)
    weights = [[rng.gauss(0, s) for _ in range(k)] for _ in range(k)]
    return [[max(0.0, sum(w * x for w, x in zip(row, p))) for row in weights]
            for p in path]


def growth(sigma, width=30, depth=6, networks=30, points=40):
    """Mean length after each layer, compared with the length at the start."""
    rng = Random(1)
    mean = [0.0] * depth
    for _ in range(networks):
        a = [rng.gauss(0, 1) for _ in range(width)]
        b = [rng.gauss(0, 1) for _ in range(width)]
        turn = [pi / 2 * i / points for i in range(points + 1)]
        path = [[x * cos(t) + y * sin(t) for x, y in zip(a, b)] for t in turn]
        start = length(path)
        for d in range(depth):
            path = layer(path, sigma, rng)
            mean[d] += length(path) / start / networks
    return mean


if __name__ == "__main__":
    print("sigma   layer 1   layer 3   layer 6   (sigma/1.414)^6   claimed")
    for sigma in (1.0, sqrt(2), 2.0):
        m = growth(sigma)
        claim = (sigma * sqrt(30 / 31)) ** 6
        print(f"{sigma:5.3f} {m[0]:9.3f} {m[2]:9.3f} {m[5]:9.3f} "
              f"{(sigma / sqrt(2)) ** 6:17.3f} {claim:9.3f}")
```

```text
sigma   layer 1   layer 3   layer 6   (sigma/1.414)^6   claimed
1.000     0.712     0.336     0.106             0.125     0.906
1.414     1.006     0.950     0.851             1.000     7.251
2.000     1.423     2.686     6.807             8.000    58.004
```

The lengths stay below $$(\sigma_w/\sqrt2)^6$$, and with 30 units they are a little smaller, as Hanin and his colleagues say. The claim is more than seven times the bound: nearly a factor √2 too much in every layer, six times over.

**Your turn.** The function `length` is all you need for the watch of Example 3. Let someone walk 3,000 metres at 1.25 metres per second, on a straight dyke and on a round path with a radius of 50 metres. Every note is one metre too far left or right (on the round path: too far in or out), as chance has it. Print the length that the watch reports, per 1,000 metres, for one note every 1, 5, 10, 30 and 60 seconds.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def walk(step, radius, rng, way=3000):
    """Noted points of a walk. Each is 1 m to one side, as chance has it."""
    points = []
    for i in range(int(way / step) + 1):
        s, side = i * step, rng.choice((-1, 1))
        if radius is None:
            points.append((s, side))
        else:
            r, angle = radius + side, s / radius
            points.append((r * cos(angle), r * sin(angle)))
    return points


rng = Random(2)
print("seconds   metres   dyke   round path   (per 1,000 m)")
for seconds in (1, 5, 10, 30, 60):
    step = 1.25 * seconds
    dyke = length(walk(step, None, rng)) / 3
    ring = length(walk(step, 50, rng)) / 3
    print(f"{seconds:7} {step:8.2f} {dyke:6.0f} {ring:12.0f}")
```

```text
seconds   metres   dyke   round path   (per 1,000 m)
      1     1.25   1437         1447
      5     6.25   1025         1025
     10    12.50   1007         1005
     30    37.50   1001          974
     60    75.00   1000          909
```

On the dyke the number goes down to 1,000 and stays there. On the round path it goes *through* 1,000 and on. If you did not know the true length, no single line of this table would tell you that it is the right one.

</details>
