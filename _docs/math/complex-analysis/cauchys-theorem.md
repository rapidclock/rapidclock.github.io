---
title: "Cauchy's Theorem"
description: "A path in a park bends a little more with every metre and winds itself up into a spiral. The lime tree in the middle has to be planted before the path is laid. Where? Adding up the steps is hopeless: after a hundred metres one is still half a metre away, and to be right to a centimetre one would have to walk five kilometres. This lesson shows the way out: go somewhere else. If a function has a slope at every place, a loop brings nothing, and so every road between two places brings the same. You learn to move roads like rubber bands on a board with nails, to see where the nails are, to choose the road on which a sum becomes easy, and why the theorem is true. With it you find out what dents cost a satellite dish and what a hill costs a radio link, and why an integral of a positive function once came out as 0. Three wells and a secret one, a board over a stage, the bright line in a coffee cup and an answer before the question follow. In the paper, the simplest rule of all is good to sixteen digits."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/complex-analysis/integrals-along-a-path/
  - /math/multivariable-calculus/the-gaussian-integral/
  - /math/integral-calculus/improper-integrals/
next:
  - /math/complex-analysis/cauchys-integral-formula/
---

## The problem

Devon plans a path of flat stones for a park. It begins straight, towards the east. Then it bends to the left, at first so little that nobody notices, and with every metre a little more. After s metres it points in the direction

$$\left(\frac{s}{10}\right)^2\text{ radians}$$

So it winds itself up into a spiral, tighter and tighter. In the middle a lime tree shall stand.

{% include figure.html name="ct-path" caption="Devon's path. The marks show how many metres one has walked. The tree must stand in the middle, but where is the middle?" %}

The tree comes tomorrow. The stones come in spring. *Where must Devon dig the hole?*

A path in which every metre has a known direction is a sum of arrows (lesson 18.3). A small piece ds in the direction θ is the arrow $$e^{i\theta}\,ds$$. With s = 10t the place after T units of ten metres is

$$z = 10\int_0^Te^{it^2}\,dt$$

You know this curve. It is the clothoid of lesson 10.14, on which trams go from the straight line into the bend. There it was used for twenty metres. Now it goes on for ever, and the question is where it ends.

Devon lets a computer add up:

| walked (m) | east (m) | north (m) |
| --- | --- | --- |
| 40 | 5.94 | 7.47 |
| 50 | 6.11 | 5.28 |
| 60 | 5.44 | 6.38 |
| 80 | 6.84 | 6.02 |
| 100 | 6.01 | 5.84 |

The place goes round and round, and it comes to rest only very slowly. After s metres the bend has the radius 50/s metres. So after a hundred metres one still runs in a circle of half a metre. To be right to one centimetre Devon would have to add up *five kilometres* of path.

**Is there a way to find the end without walking there?**

## Building the idea

### Step 1: Why the sum is so bad

Look at the arrows that are added. Each has the length ds, the last as well as the first. *They never get shorter.* The sum comes to rest only because the arrows turn faster and faster and cancel one another. That is the worst kind of sum that one can meet: all terms are large, and the result is small.

### Step 2: The same function, seen from another place

So far t was a number on a line. But $$e^{iz^2}$$ is a function on the whole plane. Take z = x + iy. Then z² = x² − y² + 2ixy, and so

$$e^{iz^2} = e^{-2xy}\cdot e^{i(x^2-y^2)}$$

The first factor is the size, the second the direction. On Devon's road y = 0, the size is 1, and only the direction changes. *Take one step to the north, and the size begins to fall.*

And there is one road that is best of all. Go to the north-east: z = r $$e^{i\pi/4}$$. Then z² = ir², and

$$e^{iz^2} = e^{-r^2}$$

No direction is left in it. All values are positive numbers, and they fall as fast as a bell curve. The step on this road is $$e^{i\pi/4}\,dr$$, always the same direction. So the integral along this road is

$$e^{i\pi/4}\int_0^\infty e^{-r^2}\,dr = e^{i\pi/4}\cdot\frac{\sqrt\pi}{2}$$

by lesson 13.13. No spiral, no swinging. One line.

{% include figure.html name="ct-chains" caption="The same function on two roads, each as a chain of arrows. Left, along the real axis, the arrows keep their length and turn. Right, along the diagonal, they keep their direction and become short." %}

*If only one were allowed to change roads.*

### Step 3: What does a loop collect?

If two roads run from the same start to the same end, go out on the first one and back on the second. That is a loop. **The roads bring the same exactly if the loop brings 0.**

What does a loop bring? The last lesson had the answer for a tiny loop (Problem 12). Every map changes near a place by $$Ah+B\bar h$$, with the honest part A and the mirror part B. A tiny loop round the area S collects 2i · B · S, *only the mirror part*. And a function that has a slope has no mirror part (lesson 18.1). So a tiny loop collects nothing.

And a large loop? Fill it with tiny ones. Two neighbours share a side, and it is walked once up and once down, so it cancels. All that is left is the outer rim. *A large loop collects what the small ones inside it collect together.* If each of them brings nothing, the large one brings nothing.

> **Cauchy's theorem.** If f has a slope at every place on a loop and inside it, then $$\oint f(z)\,dz = 0$$.

Read slowly what it asks for: a slope at **every** place, also **inside**, where the loop never goes. For 1/z and a loop round 0 it says nothing, for there is one place without a slope. And for $$\bar z$$ it says nothing at all, for no place has one.

Compare it with Step 4 of the last lesson. There the loop brought 0 if f was the slope of a function F, and one had to *find* F. Now it is enough to *look* at f. Nobody can write down an F for $$e^{iz^2}$$. But everybody can see that it has a slope everywhere, by the chain rule. And that is enough.

### Step 4: A road is a rubber band

Turn the theorem round, and it becomes a tool.

> If f has a slope everywhere between two roads from a to b, and on them, both roads bring the same.

Think of the plane as a wooden board. Wherever f has no slope, put in a **nail**. (In books such a place is called a **singularity**.) A road from a to b is a rubber band, fixed at both ends. You may pull it to the left and to the right, stretch it and bend it, and the integral does not change. *Only over a nail it cannot go.*

{% include figure.html name="ct-band" caption="A board with two nails. The two roads below may be changed into each other, for there is no nail between them. The road above is a different one." %}

The same holds for loops. Pull a loop together. If there is no nail in it, it shrinks to a point and brings 0. If there are nails, it gets caught. What is left are small rings round the nails, joined by pieces that are walked there and back:

$$\oint_{\text{large loop}}f\,dz = \sum\oint_{\text{small rings}}f\,dz$$

{% include figure.html name="ct-strings" caption="A loop round two nails is pulled tight. The straight pieces are walked twice, in both directions, and cancel. Two small rings are left." %}

Take, for example, $$f = \frac{1}{z-1}+\frac{3}{z+2}$$ and a loop that goes once to the left round both nails, however crooked. A small ring round 1 brings 2πi from the first part and 0 from the second. A small ring round −2 brings 0 and 3 · 2πi. So the loop brings 8πi. *Nobody needs to know what the loop looks like.*

### Step 5: Devon's tree

One thing is still missing. The two roads begin at the same place, but they do not *end* at the same place. One runs off to the east, the other to the north-east. So cut them off and join the ends. Go from 0 to R on the real axis, from there straight up to R + iR, and on the diagonal back to 0.

{% include figure.html name="ct-triangle" caption="Out along the real axis, straight up, and back on the diagonal. The bent lines are lines of equal size. On the way up the function falls from 1 to almost nothing." %}

There is no nail anywhere, for $$e^{iz^2}$$ has a slope at every place. So the loop brings 0:

$$\text{real axis}+\text{way up}-\text{diagonal} = 0$$

On the way up z = R + iy, and the size of the function is $$e^{-2Ry}$$. So this piece can bring at most

$$\int_0^Re^{-2Ry}\,dy < \frac{1}{2R}$$

With R → ∞ it goes to 0. *The connection costs nothing, if one goes far enough out.* What is left:

$$\boxed{\begin{aligned} \int_0^\infty e^{it^2}\,dt &= e^{i\pi/4}\int_0^\infty e^{-r^2}\,dr \\[6pt] &= \frac{\sqrt\pi}{2}\,e^{i\pi/4} \end{aligned}}$$

Its real part and its imaginary part are equal, $$\sqrt{\pi/8} = 0.6267$$. The tree stands **6.27 metres to the east and 6.27 metres to the north** of the start. The hole can be dug.

And in passing two integrals have fallen out for which no antiderivative can be written down, the **Fresnel integrals**:

$$\int_0^\infty\cos t^2\,dt = \int_0^\infty\sin t^2\,dt = \sqrt{\frac\pi8}$$

### Step 6: How does one find the good road?

By looking at the *size* of the function, as if it were a landscape. Where $$\lvert f\rvert$$ is large there are hills, where it is almost 0 there are valleys.

{% include figure.html name="ct-valleys" caption="The landscape of the size of e to the power iz², with lines of equal size: ½, 0.1 and 0.01. There are two valleys, to the north-east and to the south-west, and two hills. The roads along the axes run on the edge between them." %}

1. **The ends stay fixed.** Only an end at infinity may be moved, and only within one valley, for only there does the connection cost nothing. (Devon's own road ran on the *edge* of the valley. There one has to check the connection by hand, as in Step 5.)
2. **No nail between the old road and the new one.** Look for the nails *before* you move anything.
3. **Go where the function stops turning.** Where it only gets smaller, all arrows point in the same direction, and the sum is easy.

{% include viz.html type="function-plot" family="roads" caption="Left, the landscape with a straight road from 0. Right, the chain of arrows along this road. The open ring marks the place where the chain ends if the road is infinitely long." %}

*Try it:* turn the road slowly from 0° to 45°. The chain unwinds, and its end stays where it is. Then turn on, past 90°, out of the valley. Then choose the other functions and look for the best direction.

## Where the formula comes from

### Why "about nothing" is exactly nothing

Step 3 had a gap. A tiny loop brings *about* nothing. But there are a great many of them, and a great many times about nothing may be something. In 1900 Édouard Goursat published a way to close this gap, and it is one of the finest proofs that there are.

Let the loop be a square with the side s, and let it bring something with the size K. We want to show that K is 0. Cut the square into four quarters. Together they bring as much as the whole, so at least one of them brings K/4 or more. *Take the worst one.* Cut it again, and take the worst quarter again. After n rounds you have a square with the side s/2ⁿ that brings at least K/4ⁿ.

{% include figure.html name="ct-worst" caption="The worst quarter of the worst quarter of the worst quarter. The squares close in on one single place." %}

The squares close in on one single place z₀. **And there f has a slope.** So near z₀

$$f(z) = f(z_0)+A\,(z-z_0)+\text{rest}$$

and the rest is at most ε · $$\lvert z-z₀\rvert$$, where ε may be as small as you like, if only you are near enough. The first two terms bring 0 on a loop, for they are slopes of something that can be written down. The rest is at most ε times the diagonal √2 · s/2ⁿ, and the way round is 4s/2ⁿ long. So

$$\frac K{4^n} \le \varepsilon\cdot\frac{\sqrt2\,s}{2^n}\cdot\frac{4s}{2^n} = \frac{4\sqrt2\,\varepsilon s^2}{4^n}$$

The 4ⁿ cancels. K is at most $$4\sqrt2\,\varepsilon s^2$$, for *every* ε. **So K = 0.**

Look at why it works. The number of squares grows as fast as their area shrinks. That is a draw. But the rest shrinks *faster* than the area, and this decides it. And nothing was asked of the slope except that it exists. Nobody needed to know that it is continuous.

### From the square to every loop

For rectangles the proof is the same. Now take a region without nails, for example a disc, and build an F for f. Choose a starting place, and let F(z) be the integral on the way *first east, then north* to z. The way *first north, then east* brings the same, for the difference is a rectangle.

How does F change if you take a small step h? Look at the first way, and step to the north: F grows by about f(z) · h. Look at the second way, and step to the east: F grows by about f(z) · h as well. Both directions have the same answer f(z). And f is continuous, because it has a slope. So the two questions are enough (lesson 18.1): F has a slope, and it is f. *So every f with a slope is itself the slope of something*, as long as no nail is about. And then by lesson 18.3 every loop in this region brings 0, not only rectangles.

### Where the nails come in

If there are nails, cut the region open, from the outer rim to each nail, and round the nail on a small ring. The region that is left has no nail and no hole. Its rim is the outer loop to the left, each small ring to the right, and each cut there and back. All together brings 0. Move the rings to the other side of the equation, and there stands the sum of Step 4.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A tiny loop collects the mirror part, and a function with a slope has none. Tiny loops side by side make a large one. So a loop brings 0, and a road can be moved like a rubber band until it meets a nail. Then ask three things: *Where are the nails? Where are the valleys? Where does the function stop turning?*
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The dented dish

A hailstorm has gone over the house, and the satellite dish on Umi's balcony is full of small dents. They are about one millimetre deep, some inwards, some outwards. The picture is still there. *How much of the signal has been lost?*

{% include figure.html name="ct-dish" caption="Left, a smooth dish: all pieces of the wave arrive together. Right, a dented one: every piece has a slightly longer or shorter way, and points in a slightly different direction." %}

**Asked.** The share of the signal that is left.

**Plan.** Each piece of the dish sends its piece of the wave to the middle. A dent with the depth d makes the way longer or shorter by 2d, there and back. The wave has a length of 25 millimetres, so the piece arrives turned by the angle 4πd/25. The signal is the *mean of all these arrows*. If the dents are spread like a bell with 1 millimetre, the angles are spread like a bell with

$$\sigma = \frac{4\pi\cdot1}{25} = 0.503$$

So we need the mean of $$e^{ix}$$ over a bell:

$$m = \frac{1}{\sigma\sqrt{2\pi}}\int_{-\infty}^\infty e^{-x^2/(2\sigma^2)}\,e^{ix}\,dx$$

**Work.** Bring both exponents together and complete the square (lesson 1.9):

$$-\frac{x^2}{2\sigma^2}+ix = -\frac{(x-i\sigma^2)^2}{2\sigma^2}-\frac{\sigma^2}{2}$$

The last part is a fixed number and comes out in front. What remains is a bell curve again, but with x − iσ² in place of x. That is the bell $$e^{-z^2/(2\sigma^2)}$$, not on the real axis, but on a road that runs *below* it, at the height −σ².

*May the road be moved up to the axis?* Ask the three questions.

- **Nails?** The bell has a slope at every place. There are none.
- **Connection?** At z = R + iy the size of the bell is $$e^{(y^2-R^2)/(2\sigma^2)}$$, and y stays between −σ² and 0. For large R that is as good as nothing.
- **So** both roads bring the same, and on the axis it is the full area under the bell, $$\sigma\sqrt{2\pi}$$.

The two factors cancel, and what is left is

$$\boxed{\;m = e^{-\sigma^2/2}\;}$$

For Umi's dish m = $$e^{-0.126}$$ = 0.88. The power is the square of it, $$e^{-\sigma^2} = 0.78$$. **One fifth of the signal is gone**, and the picture can stand that.

| dents (mm) | σ | power left |
| --- | --- | --- |
| 1 | 0.50 | 78 % |
| 2 | 1.01 | 36 % |
| 3 | 1.51 | 10 % |

**Close.** Dents three times as deep do not cost three times as much. The square stands in the exponent, and so it goes over the edge quickly. What counts is the dent *compared with the wave*: at a wavelength of 75 millimetres the dish with the 3 millimetre dents would be as good as Umi's is now. Engineers who build large antennas call this Ruze's formula. It takes it that the dents are small patches that know nothing of each other. If the whole dish is bent like a leaf, it does not hold.

Many books do this calculation with the words "substitute u = x − iσ²", as if nothing had happened. *But a substitution with an i in it is a move of the road.* Here it was allowed. Example 3 shows what happens when it is not.

### Example 2: Your move. The hill in the way

Two farms want to share one internet connection by radio. Reese puts an antenna on each roof. Between them, 2 kilometres from the first and 3 kilometres from the second, there is a hill, and its top just touches the straight line between the antennas. One can just about see from one to the other. *Is that enough?*

{% include figure.html name="ct-hill" caption="The hill between the antennas (much too high in the drawing). The wave takes every way over the hill. A way that passes higher up is a little longer." %}

A wave does not run along one line. It takes *all* ways at once, and what arrives is the sum of all the arrows. A way that passes the hill at the height y above the straight line is longer by $$\tfrac12y^2\left(\tfrac1{2000}+\tfrac1{3000}\right)$$ metres. The wave is 12.5 centimetres long.

- (a) By which angle does the way at y = 10 metres lag behind? Show that in general the angle is t², with t = y/6.91.
- (b) What is the sum over all ways, if there is no hill?
- (c) The hill takes away all ways below the line. What is left of the sum, and what of the power?
- (d) What if the hill is 10 metres higher? Give an upper bound without a computer. Go *straight up* from T.
- (e) What if it is 10 metres lower? A program gives $$\int_{1.447}^\infty e^{it^2}\,dt = -0.302-0.108i$$.
- (f) Reese can make the masts higher. What would you advise?

<details class="check" markdown="1">
<summary>Part (a): the angle</summary>

½ · 100 · (0.0005 + 0.000333) = 0.0417 metres. That is a third of a wave, **120°** or 2.09 radians.

In general the angle is

$$\begin{aligned} &\frac{2\pi}{0.125}\cdot\frac{y^2}2\left(\frac1{2000}+\frac1{3000}\right) \\[8pt] &\quad= 0.02094\,y^2 = \left(\frac{y}{6.91}\right)^2 \end{aligned}$$

For y = 10 that is 1.447² = 2.09 ✓.

**Answer:** 120°; t = y/6.91.

</details>

<details class="check" markdown="1">
<summary>Part (b): no hill</summary>

The sum over all t from −∞ to ∞ is twice the result of Step 5, for $$e^{it^2}$$ is the same for t and −t: $$\sqrt\pi\,e^{i\pi/4} = 1.253+1.253i$$, with the size 1.772. Compare everything with this.

**Answer:** $$\sqrt\pi\,e^{i\pi/4}$$, with the size 1.772.

</details>

<details class="check" markdown="1">
<summary>Part (c): the hill touches the line</summary>

Only the ways with t > 0 are left. By symmetry that is exactly **half** of the sum. The power is the square, so **one quarter** is left. In the language of radio engineers it is a loss of 6 decibels. *To see each other is not enough. One loses three quarters of the power, although nothing stands in the way.*

**Answer:** Half of the sum, a quarter of the power.

</details>

<details class="check" markdown="1">
<summary>Part (d): 10 metres higher</summary>

Now only the ways beyond T = 1.447 are left. On the road straight up, z = T + iu, the size is $$e^{-2Tu}$$. There is no nail, and the connection far out brings nothing (Problem 6). So

$$\left\lvert\int_T^\infty e^{it^2}\,dt\right\rvert \le \int_0^\infty e^{-2Tu}\,du = \frac1{2T}$$

That is 0.3455, compared with 1.772 a share of 0.195. The power is **at most 3.8 per cent**. (A computer finds 3.3.)

**Answer:** At most 3.8 per cent of the power.

</details>

<details class="check" markdown="1">
<summary>Part (e): 10 metres lower</summary>

Now all ways from t = −1.447 on are there. What is missing is the piece beyond, and by symmetry it is worth −0.302 − 0.108i. So the sum is

$$\begin{aligned} &(1.253+1.253i)-(-0.302-0.108i) \\[4pt] &\quad= 1.555+1.361i \end{aligned}$$

with the size 2.067. That is 1.166 times the full sum, and the power is **136 per cent**. *With the hill more arrives than without it.* It has taken away ways that were working against the others.

**Answer:** 136 per cent of the power.

</details>

<details class="check" markdown="1">
<summary>Part (f): the advice</summary>

Raise the masts until the line passes **about 7 metres above the hill**. A program finds that at 6.7 metres the power is as large as without a hill, and at 7.35 metres (t = 1.06) it is 9 per cent larger. At 10 metres one even gains a third, but beyond that it goes down again, and every metre of mast costs money. What counts is not to stay on the line, for that costs three quarters. Engineers have a rule for it: keep 60 per cent of the *first zone* free, the zone in which the detour is less than half a wave. Here its edge is at t² = π, that is at 12.2 metres, and 60 per cent of it are 7.35 metres ✓.

**Answer:** The line should pass about 7 metres above the hill.

</details>

**Close.** Everything came out of one integral, and from the question at which place it begins. Remember what the model leaves out: a real hill is no knife's edge, trees grow on it, and the field in front of the antenna reflects as well.

### Example 3: Off the usual path. The light that vanished

A lamp hangs 1 metre in front of a long wall. The share of its light that falls on a small piece dx of the wall is $$\tfrac{1}{\pi}\cdot\tfrac{dx}{1+x^2}$$, if x is the distance from the brightest place in metres. (We count only the light that goes towards the wall, in one plane.) All of it must arrive somewhere, so the sum over the wall is 1. Finley wants to check that, and has just read how the dish was done.

**Asked.** $$\int_{-\infty}^\infty\frac{dx}{1+x^2}$$. It should be π.

**The wrong turn.** Finley substitutes x = u + 2i. *The limits are still −∞ and ∞, dx is du, and far out the function is as good as 0, so the connection costs nothing.* The denominator is 1 + (u + 2i)² = (u + i)(u + 3i), and with partial fractions

$$\frac{1}{(u+i)(u+3i)} = \frac1{2i}\left(\frac1{u+i}-\frac1{u+3i}\right)$$

For each of the two parts one has to follow an angle (lesson 18.3). If u runs from −∞ to ∞, the number u + i turns by −180°, and u + 3i also by −180°. The difference is 0. *So the integral is 0. No light falls on the wall.*

**What went wrong.** The new road runs at the height 2. The old one runs at the height 0. And between them, at the height 1, stands a **nail**: at z = i the denominator is 0. The rubber band has been pulled over the nail.

{% include figure.html name="ct-lamp" caption="Left, the old road and the new one, with the nail between them. Right, what is left if the band is pulled up properly: the new road and a ring round the nail." %}

**How to notice.** A sum of positive numbers cannot be 0. *The result is impossible, so do not look for a slip in the arithmetic, look for a nail.* Better still, look before: write down every place where a denominator is 0. And with a computer, move the road in small steps:

| height of the road | integral |
| --- | --- |
| 0 | 3.1416 |
| 0.5 | 3.1416 |
| 0.9 | 3.1416 |
| 1.1 | 0.0000 |
| 2 | 0.0000 |

It does not fade away. It *jumps*. Such a jump is always a nail.

**The right way.** Pull the band up, but let it hang on the nail. Then the old road is worth as much as the new road plus a ring to the left round i. The new road brings 0. On the ring

$$\frac{1}{1+z^2} = \frac{1}{2i}\left(\frac1{z-i}-\frac1{z+i}\right)$$

Only the first part has its nail inside. So the ring brings 2πi · 1/(2i) = **π** ✓.

**Close.** Look at what has happened. The new road brought *nothing*, and the ring brought everything. Finley's mistake was one step away from the best method that there is for such integrals: move the road to where it is worth nothing, and count the nails. The last two lessons of this stage are built on it.

## What people get wrong

1. **"It is a loop, so it is 0."** The theorem speaks of a slope at *every* place inside. *How to notice:* before you write the 0, write the list of the nails.
2. **"It is 0, so there is no nail inside."** 1/z² has a nail at 0, and its loop brings 0. *How to notice:* turn the sentence round and test it with 1/z².
3. **Nails that do not look like nails.** A denominator is easy to see. But tan z has nails where cos z = 0, ln z and √z have one at 0 with a seam behind it, and $$\bar z$$, $$\lvert z\rvert$$ and the real part of z are nails everywhere. *How to notice:* go through the formula piece by piece and ask for each: where has it no slope?
4. **Forgetting the connection.** Two roads that run to infinity in different directions have different ends. *How to notice:* draw the closing piece and write down the size of the function on it.
5. **Into the wrong valley.** On the road to the south-east $$e^{iz^2}$$ is $$e^{r^2}$$, and it explodes. *How to notice:* put in one place, z = 3 $$e^{i\alpha}$$, and look at the size before you turn the road.
6. **Taking the real part too early.** cos z² is no better on the diagonal: it is half of $$e^{iz^2}$$, which falls, plus half of $$e^{-iz^2}$$, which explodes. *How to notice:* a sine or cosine grows in both directions away from the axis. Move the exponential, and take the real part at the very end.
7. **A substitution with an i in it.** "Put u = x − ib, the limits stay the same." *How to notice:* every such line is a move of the road. Ask the three questions.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Go once to the left round the circle with the radius 2 and the centre 0. For each function make the list of the nails, say whether Cauchy's theorem gives the answer 0, and find the integral if you can.

- (a) $$e^z\cos z$$
- (b) $$\tfrac{1}{z-3}$$
- (c) $$\bar z$$
- (d) $$\tfrac{1}{z^2+1}$$
- (e) $$e^{1/(z-4)}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) No nails. **0** by the theorem.

(b) One nail at 3, outside. **0** by the theorem.

(c) Nails everywhere. The theorem says nothing. But the last lesson does: 2i times the area, 2i · 4π = **8πi**.

(d) Nails at i and −i, both inside. The theorem says nothing. By partial fractions the function is $$\tfrac{1}{2i}\left(\tfrac1{z-i}-\tfrac1{z+i}\right)$$ and the two rings bring 2πi/(2i) = π and −π. Together **0**. *It is 0, but not because of the theorem.*

(e) One nail at 4, outside. Inside, 1/(z − 4) has a slope, and so has the exponential of it. **0** by the theorem.

**Check.** (d) on a loop round i alone gives π, and that is the value in Example 3 ✓.

**Answer:** (a) 0. (b) 0. (c) 8πi. (d) 0, but the theorem does not say so. (e) 0.

</details>

**2.** The function $$f(z) = \frac{5z-2}{z(z-1)}$$ has two nails.

- (a) Split it into partial fractions.
- (b) What does a loop once to the left round 0 alone bring, what one round 1 alone, and what one round both?
- (c) What does a figure eight bring that runs to the left round 0 and to the right round 1?
- (d) A loop runs three times to the left round 0 and once to the right round 1. What does it bring?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\frac{5z-2}{z(z-1)} = \frac2z+\frac{3}{z-1}$$. Test it: 2(z − 1) + 3z = 5z − 2 ✓.

(b) Round 0: **4πi**. Round 1: **6πi**. Round both: **10πi**.

(c) 4πi − 6πi = **−2πi**.

(d) 3 · 4πi − 6πi = **6πi**.

**Check.** On a very large loop f is about 5/z, and that brings 5 · 2πi = 10πi ✓.

**Answer:** (b) 4πi, 6πi, 10πi. (c) −2πi. (d) 6πi.

</details>

**3.** Check the theorem by hand. Take $$f(z) = e^z$$ and the rectangle with the corners 0, 1, 1 + iπ and iπ.

- (a) What does each of the four sides bring?
- (b) Add them up.
- (c) On the right side the integral is smaller than "largest size times length", although the size is the same everywhere on this side. How much smaller, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$e^z$$ is its own slope, so each side brings the difference of its ends. From 0 to 1: **e − 1**. From 1 to 1 + iπ: $$e\cdot e^{i\pi}-e = $$ **−2e**. From 1 + iπ to iπ: −1 + e = **e − 1**. From iπ to 0: 1 + 1 = **2**.

(b) (e − 1) − 2e + (e − 1) + 2 = **0** ✓.

(c) On the right side the size $$e^x$$ is e everywhere, and the side is π long. "Size times length" is e · π = 8.54, but the integral has only the size 2e = 5.44, about two thirds of it. *The arrows on this side turn by half a round, so they do not all pull in one direction.*

**Check.** Half a round of arrows with the total length L reaches L · 2/π far: 8.54 · 0.637 = 5.44 ✓.

**Answer:** (a) e − 1, −2e, e − 1, 2. (b) 0. (c) 5.44 against 8.54, because the arrows turn.

</details>

**4.** Landscapes. Put z = r $$e^{i\alpha}$$ and look at large r. In which directions α does the function die out, and in which of them does it not turn?

- (a) $$e^{-z^2}$$
- (b) $$e^{iz}$$
- (c) $$e^{iz^3}$$
- (d) $$e^{-z}$$

<details class="check" markdown="1">
<summary>Solution</summary>

The size of $$e^w$$ is e to the power "real part of w".

(a) −r² cos 2α must be negative: **−45° < α < 45°**, and the opposite valley round 180°. It does not turn where sin 2α = 0: at **0° and 180°**.

(b) −r sin α must be negative: **0° < α < 180°**, the whole upper half. It does not turn at **90°**.

(c) −r³ sin 3α must be negative: **0° to 60°, 120° to 180°, and 240° to 300°**. The best directions are in the middle of each valley, **30°, 150° and 270°**.

(d) −r cos α must be negative: **−90° < α < 90°**, with the best direction **0°**.

**Check.** (c) at 30°: z³ = r³ · i, so iz³ = −r³ ✓.

**Answer:** (a) 45° to both sides of 0° and 180°. (b) The upper half, best at 90°. (c) Three valleys, best at 30°, 150°, 270°. (d) The right half, best at 0°.

</details>

**5.** Past the nail. Go from −1 to 1, once on the upper half of the circle with the radius 1 and once on the lower half.

- (a) What does 1/z bring on each of the two ways?
- (b) What does the difference say about the nail at 0?
- (c) What does 1/z² bring on each way? Does its nail hold the band?
- (d) Somebody says: "The straight way from −1 to 1 lies in the middle, so there 1/z brings the mean of the two." What is right about that, and what is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The upper way turns from 180° to 0°, so it brings **−πi**. The lower way turns from −180° to 0°: **+πi**.

(b) Lower minus upper is a loop once to the left round 0: **2πi** ✓. The nail holds the band. The two ways are different.

(c) 1/z² is the slope of −1/z. Both ways bring −1 − 1 = **−2**. *Here the nail does not hold the band.* A nail is a place where the theorem says nothing. It is not a promise that there is a difference.

(d) The straight way runs *through* the nail, and there the integral does not exist. On both sides of 0 the area is infinite. But if one leaves out the same small piece on both sides, −ε to ε, the rest is exactly 0, and that is the mean of −πi and πi. Lesson 10.10 called this the principal value. *It is an agreement, not an integral.*

**Check.** (c) A positive function like 1/x² brings −2 from −1 to 1? On the ways round the nail z is not real, so there is no contradiction. But whoever puts the ends into −1/x on the real axis gets this −2, and it is nonsense there.

**Answer:** (a) −πi and πi. (b) They differ by a loop, 2πi. (c) −2 both times; it does not hold. (d) Only with an agreement about what is left out.

</details>

### In the wild

**6.** Devon's path cannot go on for ever. Where it bends with a radius of less than 1 metre, no wheelbarrow gets round. So it stops there.

- (a) The direction is (s/10)². At which rate does it change, and how large is the radius of the bend after s metres? Where does the path stop?
- (b) Let T = s/10. Show that one may go from T *straight up* in place of along the real axis, and that the rest of the way brings at most 1/(2T).
- (c) So how far is the tree from the end of the path at most? Compare with (a).
- (d) On the road straight up, $$e^{iz^2} = e^{iT^2}\,e^{-2Tu}\,e^{-iu^2}$$. Leave out the last factor. In which direction does the tree stand, seen from the end of the path?
- (e) How large is the error in (d), for the end of the path?

{% include figure.html name="ct-eye" caption="The end of the path, enlarged. The circle is the bend at the last stone." %}

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The rest of a sum that turns: change to a road on which it falls.

(a) The rate is 2s/100 = s/50 radians per metre, so the radius is **50/s** metres. It is 1 metre after **50 metres**.

(b) Take the rectangle with the corners T, X, X + iY and T + iY. There is no nail. On the side at X the size is $$e^{-2Xy}$$, so it brings less than 1/(2X). On the upper side the size is $$e^{-2xY}$$, so it brings less than $$e^{-2TY}/(2Y)$$. Both go to 0 if X and Y grow. So the real road from T on is worth as much as the road straight up, and that brings at most $$\int_0^\infty e^{-2Tu}\,du = $$ **1/(2T)**.

(c) At most 10/(2T) = 50/s metres, here **1 metre**. *That is the radius of the bend.*

(d) $$i\,e^{iT^2}\int_0^\infty e^{-2Tu}\,du = \frac{i\,e^{iT^2}}{2T}$$. The factor $$e^{iT^2}$$ is the direction in which one walks, and i turns it by 90° to the left. *The tree stands exactly to the left, one radius away.* **It is the centre of the bend.**

(e) What was left out is $$e^{-iu^2}-1$$, and its size is at most u². So the error is at most $$\int_0^\infty u^2e^{-2Tu}\,du = \frac{2}{(2T)^3} = \frac{1}{4T^3}$$. For T = 5 this is 0.002, and times 10 that is **2 centimetres**.

**Check.** After 50 metres one stands at (6.11, 5.28), as the table shows. The tree at (6.27, 6.27) is √(0.16² + 0.99²) = 1.00 metre away ✓.

**Answer:** (a) 50/s; after 50 m. (b) 1/(2T). (c) 1 m, the radius of the bend. (d) Exactly to the left. (e) 2 cm.

</details>

**7.** Over the stage of an open-air theatre hangs a long board, 6 metres above the singers. It is there to throw the sound back to them. How wide must it be?

A sound that goes up to the board at the distance x from the middle, and down again, has a way of 2√(36 + x²).

- (a) Show that this way is longer than the shortest one by about x²/6, and that with the wavelength λ the angle is t² with t = $$x\sqrt{\tfrac{2\pi}{6\lambda}}$$.
- (b) For a *very* wide board, what is the sum of $$e^{it^2}$$, and what share of its size comes from the middle piece, −0.9 < t < 0.9? A program gives 1.69 + 0.46i for this piece.
- (c) So a board is as good as an endless one if it reaches from t = −0.9 to t = 0.9. How wide is that for a high tone (1,000 Hz, λ = 0.34 m) and for a low one (100 Hz, λ = 3.4 m)?
- (d) The board that has been bought is 1 metre wide. For small t all arrows point nearly the same way. What share of the power comes back at 100 Hz?
- (e) What do the singers hear?

{% include figure.html name="ct-board" caption="Sound goes up to the board and down again. Near the middle all ways are nearly equally long." %}

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum over ways whose length grows with x²: Devon's path.

(a) 2√(36 + x²) = 12√(1 + x²/36) ≈ 12 + x²/6. The angle is 2π/λ · x²/6 = t² ✓.

(b) The full sum is $$\sqrt\pi\,e^{i\pi/4}$$, with the size 1.772. The middle piece has the size √(1.69² + 0.46²) = 1.75, that is **99 per cent**. *Nearly everything comes from the middle.* The rest only makes the end of the chain run in circles.

(c) x = 0.9 √(6λ/2π). For 0.34 metres that is 0.51, so the board must be **1 metre** wide. For 3.4 metres it is 1.62, so it must be **3.2 metres** wide.

(d) x = 0.5 is t = 0.278. The chain is almost straight and 0.555 long. Its share is 0.555/1.772 = 0.313, and the power is **10 per cent**.

(e) High tones come back in full, low ones hardly at all. *The voice sounds thin and sharp.* The low tones go round the board, as if it were not there.

**Check.** (d) For a straight chain the power is (2t)²/π, so it grows with 1/λ: at 200 Hz the same board would give back 20 per cent, at 100 Hz 10 ✓.

**Answer:** (b) About 99 per cent. (c) 1.0 m and 3.2 m. (d) 10 per cent. (e) A thin voice without its low tones.

</details>

**8.** Three farmers have a well each, A, B and C, in the same dry field. Under the field the water flows evenly and slowly. A team measures along closed lines how much water crosses them from outside to inside. The line round A and B gives 70 litres a minute, the one round B and C 50, and the one round A and C 60.

{% include figure.html name="ct-wells" caption="Three wells, and three of the lines along which the team has measured." %}

- (a) How much does each well take?
- (b) Why does it not matter how the lines run, as long as the right wells are inside?
- (c) A fourth line, round the whole field, gives 104. What does that mean?
- (d) How many further measurements do you need to find the place, up to a piece of about one thirtieth of the field?
- (e) A line has the shape of an 8 and runs to the left round A and to the right round B. What does it give?
- (f) It rains, and water seeps in everywhere. What goes wrong now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Three nails, and rubber bands round them. The flow across is the imaginary part of an integral (lesson 18.3).

(a) Add the three: every well has been counted twice, so all three take 180/2 = 90. Then C = 90 − 70 = **20**, A = 90 − 50 = **40**, B = 90 − 60 = **30**.

(b) Between two such lines no water disappears. So the lines can be changed into each other like rubber bands.

(c) 104 − 90 = 14 litres a minute disappear somewhere else. **There is a secret well**, or a broken pipe that swallows water.

(d) Cut the field in halves. A line round one half tells whether the 14 litres are in it. Each measurement halves the region: after **five** it is one thirty-second of the field. (So one looks for a word in a dictionary.)

(e) 40 − 30 = **10**.

(f) Now water comes in at *every* place. In the language of 18.1 the field has a mirror part everywhere, and so there are nails everywhere. A larger line gives more, even if there is no well. *Measure in dry weather, or subtract the rain times the area.*

**Check.** A + B = 70, B + C = 50, A + C = 60 ✓.

**Answer:** (a) 40, 30, 20. (c) 14 litres a minute are taken secretly. (d) About five. (e) 10. (f) With rain every place gives water; subtract the rain times the area.

</details>

**9.** Put a cup of coffee in the sun. On the coffee you see a bright curved line with a sharp edge. There the reflected light is gathered. A theory with straight rays says that it is infinitely bright on this line. It is not. How bright is it?

{% include figure.html name="ct-cup" caption="Rays that come from the right are thrown back by the round wall. They crowd along a curved line with a point in the middle." %}

At an ordinary bright place the neighbouring ways are longer by x²/a, where a is about the radius of the cup. On the bright line this first growth is missing, and they differ only by x³/a². With k = 2π/λ the sums are

$$\begin{aligned} P &= \int_{-\infty}^\infty e^{ikx^2/a}\,dx \\[6pt] Q &= \int_{-\infty}^\infty e^{ikx^3/a^2}\,dx \end{aligned}$$

- (a) Find the size of P.
- (b) Find $$\int_0^\infty e^{it^3}\,dt$$ by moving the road. (On the good road you will need $$\int_0^\infty e^{-r^3}\,dr = \Gamma(\tfrac43) = 0.893$$.)
- (c) Find Q. (The half from −∞ to 0 is the mirror image of the other half.)
- (d) How many times brighter is the bright line than an ordinary place, for λ = 0.5 micrometres and a = 4 centimetres? Brightness is the square of the size.
- (e) In a round harbour with a = 40 metres the waves of the sea have λ = 10 metres. How strong is the line there?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two sums of arrows that turn. For each find the valley.

(a) With t = x√(k/a) it is √(a/k) times Devon's full sum: $$\lvert P\rvert = \sqrt{\pi a/k}$$.

(b) By Problem 4 (c) the best direction is 30°. There is no nail. The connection from R at 0° to R at 30° brings nothing in the limit: along it the size is $$e^{-R^3\sin3\alpha}$$, and it falls at once. On the new road $$e^{iz^3} = e^{-r^3}$$. So the integral is $$0.893\,e^{i\pi/6} = $$ **0.773 + 0.446i**.

(c) With t = $$x\,(k/a^2)^{1/3}$$: $$Q = (a^2/k)^{1/3}\cdot2\cdot0.773 = 1.547\,(a^2/k)^{1/3}$$.

(d) The quotient of the squares is

$$\frac{1.547^2\,(a^2/k)^{2/3}}{\pi a/k} = 0.761\,(ka)^{1/3}$$

ka = 2π · 0.04/0.0000005 = 503,000, and the cube root is 79.5. So the line is **61 times brighter**. Very bright, but not infinitely.

(e) ka = 25.1, with the cube root 2.93. So **2.2 times**. *The sharp line needs a cup that is large compared with the wave.* In the harbour there is only a rather high place.

**Check.** (d) For blue light k is larger, so the line is a little brighter in blue than in red: the cube root of 650/450 is 1.13, that is 13 per cent ✓. The formula grows without end if λ → 0, and this is what the straight rays say.

**Answer:** (a) √(πa/k). (b) 0.773 + 0.446i. (c) 1.547 · (a²/k) to the power ⅓. (d) About 61 times. (e) About 2.2 times.

</details>

**10.** An answer before the question. A simple electric filter gets one short kick at the time 0. By lesson 17.6 its answer is made of all waves, each with the weight that the filter gives it:

$$h(t) = \frac{1}{2\pi}\int_{-\infty}^\infty\frac{e^{i\omega t}}{1+i\omega\tau}\,d\omega$$

Take a time *before* the kick, t = −$$\lvert t\rvert$$.

- (a) In which half of the plane does $$e^{i\omega t}$$ die out for such a t?
- (b) Where is the nail?
- (c) Move the road, and find h(t).
- (d) Somebody designs a filter whose nail lies in the lower half. What would it do?
- (e) The ideal filter of the textbooks lets all waves up to 1,000 Hz through unchanged and stops all others. Its answer is a sinc, and that is not 0 before the kick. Can one build it? How do people do it nevertheless when they work on a finished recording?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum of waves: look for the valley, and see which nails lie in it.

(a) With ω = x − iy the size of $$e^{i\omega t}$$ is $$e^{yt}$$, and with t < 0 it falls if y grows. So it dies out in the **lower half**.

(b) 1 + iωτ = 0 at ω = **i/τ**, in the **upper half**.

(c) Push the road down. There is no nail on the way, the function dies out, and the connections on both sides become as small as one likes, for there the denominator is large. So **h(t) = 0** for all t < 0. *The filter does not answer before it has been asked.*

(d) By the formula it would answer *before* the kick, and nobody can build that. If somebody builds it all the same, it does something else: after the kick its answer grows without end, and then it is no sum of waves at all. **Everything that reacts to a cause and comes to rest again has all its nails in the upper half** (if the waves are written as $$e^{i\omega t}$$). One can see from the nails whether a thing is possible.

(e) No. *It would have to know before the kick that it is coming.* But if the recording is finished, the future is on the disc as well: the program simply looks a little ahead. In a live broadcast one waits a few milliseconds and gives the answer late.

**Check.** For t > 0 the road must go up, and there it gets caught on the nail. So then the answer is not 0. It is a falling exponential, $$\tfrac1\tau e^{-t/\tau}$$.

**Answer:** (a) The lower half. (b) At i/τ, above. (c) 0. (d) By the formula it answers before the question; in truth it runs away. (e) Not live; in a recording one may look ahead, or one waits.

</details>

### Stretch

**11.** Nails that hold nothing. A nail is a place where the theorem says nothing. Pull a ring round it tighter and tighter and look at the bound "largest size times length".

- (a) Suppose that near the nail $$\lvert f\rvert$$ stays below a fixed number M. What does every ring round it bring?
- (b) Suppose that $$\lvert f\rvert$$ grows there, but not faster than $$C/\sqrt r$$ at the distance r. What now?
- (c) What do small rings round 0 bring for $$\tfrac{\sin z}{z}$$, $$\tfrac{e^z-1}{z}$$ and $$\tfrac{1-\cos z}{z^2}$$?
- (d) Use (c) to find the ring round 0 for $$\tfrac{e^z}{z}$$ and for $$\tfrac{e^z}{z^2}$$. Take away the bad part first.
- (e) At which growth does the bound begin to be useless? Is the integral then always different from 0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At most M · 2πr. All rings bring the same, for they can be changed into each other. And it is smaller than every M · 2πr. So it is **0**. The nail holds nothing.

(b) At most C/√r · 2πr = 2πC√r, and that goes to 0 as well. **0.**

(c) Near 0 the three are about 1, 1 and ½ (lesson 11.4). They stay bounded, so all three bring **0**.

(d) $$\frac{e^z}{z} = \frac1z+\frac{e^z-1}{z}$$. The first part brings 2πi, the second 0. Together **2πi**.

$$\frac{e^z}{z^2} = \frac1{z^2}+\frac1z+\frac{e^z-1-z}{z^2}$$. The last part is about ½ near 0, so it brings 0. The first brings 0, the second 2πi. Together **2πi**.

(e) At **1/r**: then the bound is 2πC for every ring, however small. That is the case of 1/z. If it grows faster, the bound says nothing. But the integral may still be 0, as for 1/z².

**Check.** (d) For $$e^z/z$$ on a tiny ring $$e^z$$ is about 1, so it is about 1/z ✓.

**Answer:** (a) 0. (b) 0. (c) 0, 0, 0. (d) 2πi and 2πi. (e) At 1/r; no.

</details>

**12.** Which totals can a loop have? On a board there are two nails. A ring to the left round the first brings 6, and round the second it brings 10. (Think of litres per minute.)

- (a) Give a loop that brings 22, and one that brings 4.
- (b) Is there a loop that brings 2?
- (c) Is there one that brings 1? Prove it.
- (d) Now the rings bring 6 and 35. Which totals are possible?
- (e) Now they bring 1 and √2. Find a loop whose total is between 0 and 0.1. What does this say about the idea "a small total means that there is nothing important inside"?

<details class="check" markdown="1">
<summary>Solution</summary>

Every loop is worth 6m + 10n, where m and n are its winding numbers.

(a) 22 = 6 · 2 + 10: twice to the left round the first, once round the second. 4 = 10 − 6: once to the left round the second, once to the *right* round the first, an 8.

(b) 2 = 6 · 2 − 10. **Yes.** Twice to the left round the first and once to the right round the second.

(c) 6m + 10n = 2(3m + 5n) is always even. **No.** All even numbers are possible, and nothing else.

(d) 6 · 6 − 35 = 1. So with 1 every whole number is possible: **all of them**.

(e) √2 is 1.41421. 5√2 = 7.07107, so −7 + 5√2 = **0.071**: five times to the left round the second, seven times to the right round the first. *The total can be as small as you like, although both nails are worth a lot.* A small total of a complicated loop says nothing. Take simple loops, round one nail each.

**Check.** (b) 12 − 10 = 2 ✓. (d) 36 − 35 = 1 ✓.

**Answer:** (a) (2, 1) and (−1, 1). (b) Yes, (2, −1). (c) No, all totals are even. (d) All whole numbers. (e) (−7, 5) gives 0.071.

</details>

**13.** How fast do the waves die out? In Stage 17 there was a rule: the smoother a function, the faster its transform $$\hat g(f)$$ falls. Now you can say it much more sharply. Suppose that g has a slope in the whole strip of the height a above and below the real axis, that g dies out far to the left and far to the right in it, and that on each level line in this strip the integral of $$\lvert g\rvert$$ is at most M.

- (a) Take f > 0. On the road at the height −b, with b < a, how large is $$e^{-2\pi ift}$$?
- (b) Show that $$\lvert\hat g(f)\rvert \le M\,e^{-2\pi af}$$.
- (c) $$g(t) = \frac{1}{1+t^2}$$ has the transform $$\pi e^{-2\pi\lvert f\rvert}$$. How wide is its strip? Compare.
- (d) For the bell $$g(t) = e^{-\pi t^2}$$ the strip may be as wide as you like, but M grows: M = $$e^{\pi a^2}$$. Which a gives the best bound, and what comes out?
- (e) The tent function has a corner. How wide is its strip, and how does its transform fall?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With t = x − ib: $$-2\pi if(x-ib) = -2\pi ifx-2\pi fb$$. The size is $$e^{-2\pi bf}$$, on the whole road.

(b) There is no nail between the axis and this road, and the connections at the sides bring nothing, because g dies out there. So $$\lvert\hat g(f)\rvert$$ is at most $$e^{-2\pi bf}$$ times the integral of $$\lvert g\rvert$$ on the new road, at most $$M\,e^{-2\pi bf}$$. This holds for every b < a, so it holds for a.

(c) The nails are at i and −i, so the strip has the height **1**, and the rule promises $$e^{-2\pi f}$$. *That is exactly the true rate.* The nearest nail sets the speed.

(d) $$e^{\pi a^2-2\pi af}$$ is smallest where 2πa = 2πf, at **a = f**. There it is $$e^{-\pi f^2}$$, and that is **the transform itself**.

(e) A corner on the real axis is a nail *on* the road. The strip has the height **0**, and the rule promises nothing. Indeed the transform is $$\left(\tfrac{\sin\pi f}{\pi f}\right)^2$$ and falls only like 1/f².

**Check.** (c) M grows without end if b comes near 1, for the road then runs close to the nail. So the bound with a itself needs a little care, but every rate below 1 is safe.

**Answer:** (a) $$e^{-2\pi bf}$$. (c) Height 1, the exact rate. (d) a = f, the transform itself. (e) Height 0, only 1/f².

</details>

## In a paper

Lloyd N. Trefethen and J. A. C. Weideman, "The Exponentially Convergent Trapezoidal Rule", *SIAM Review* 56 (3), 385–458, 2014.

**The task.** How does a computer find an integral? The simplest rule of all goes like this: take equally spaced places, add up the values, multiply by the distance h. Everybody learns it first and is told soon after that there are better ones. If you halve the distance, the error usually falls to a quarter. That is not much. But the paper begins with a surprise: "if the composite trapezoidal rule for integration is applied to a periodic integrand, or an integral over the whole real line, it is often exponentially accurate". Here is their table for the area under the bell, $$\tfrac1{\sqrt\pi}\int e^{-x^2}dx = 1$$:

| distance h | result |
| --- | --- |
| 2π/3 | 1.21 |
| 2π/4 | 1.037 |
| 2π/5 | 1.0039 |
| 2π/8 | 1.00000023 |
| 2π/12 | 1.00000000000000044 |

For the last line one adds up only 23 numbers. "The convergence is amazingly fast", they write. *Why does a rule for beginners get sixteen digits right?*

**The idea.** Two steps, and you know both.

*First, which waves deceive the rule?* A wave whose length is h has the same value at all the places, 1, 1, 1 and so on. The rule takes it for a constant (lesson 17.7). The same happens with half of this length, a third, and so on. All other waves cancel, as they should. So the error of the rule is the share of just these waves in the function w:

$$I_h-I = \sum_{j\ne0}\int_{-\infty}^\infty w(x)\,e^{2\pi ijx/h}\,dx$$

*Second, how large is this share?* Move the road. If w has no nail in the strip of the height a above and below the axis, go up by nearly a for j > 0, and down for j < 0. There $$e^{2\pi ijx/h}$$ has only the size $$e^{-2\pi\lvert j\rvert a/h}$$. (It is Problem 13.) The paper says it in one line: "we shift the real axis up or down". Add up the geometric series, and you have its Theorem 5.1:

$$\lvert I_h-I\rvert \le \frac{2M}{e^{2\pi a/h}-1}$$

M is a bound for the integral of $$\lvert w\rvert$$ on every line in the strip. *With half the distance, the error is not halved. It is squared,* apart from a fixed factor. The number of correct digits doubles. (The bell does even better. It has no nail, so for a smaller h one may take a wider strip, and the number of correct digits grows fourfold: compare 2π/4 and 2π/8 in the table.)

{% include figure.html name="ct-rule" caption="The bell and a wave that has the same value at every place where the rule looks. The rule cannot tell this wave from a constant." %}

**Count along.** For the bell one does not even need the bound, for Example 1 is the integral itself. With the wave $$e^{2\pi ix/h}$$ it gives $$e^{-\pi^2/h^2}$$. There are two such waves, j = 1 and j = −1, and all others are far smaller. So

$$I_h \approx 1+2e^{-\pi^2/h^2}$$

With h = 2π/n that is 1 + 2$$e^{-n^2/4}$$. For n = 5 it is $$2e^{-6.25} = 0.0039$$, for n = 8 $$2e^{-16} = 0.00000023$$, and for n = 12 $$2e^{-36} = 0.00000000000000046$$. Compare with the table: *the errors agree, down to the sixteenth digit.*

**Work it.** The oldest example is from Siméon Poisson, in the 1820s. An ellipse is 1/π long and 0.8/π wide, and its perimeter is

$$I = \frac{1}{2\pi}\int_0^{2\pi}\sqrt{1-0.36\sin^2\theta}\;d\theta$$

(The paper writes 0.6/π for the width. That is a slip. The width is √(1 − 0.36) = 0.8 times the length, and 0.6 is the eccentricity. An ellipse of the width 0.6/π would have the perimeter 0.8125.) The value of the integral is 0.9027799278, but there is no antiderivative that one could write down. The rule with N places is simply the mean of N values. Find the mean for N = 4 and for N = 8 by hand. You need √0.82 = 0.905539. Then find the nails of the function. How high above the axis are they, and what does that say about the error?

<details class="check" markdown="1">
<summary>Solution</summary>

*N = 4:* the angles 0°, 90°, 180°, 270° give 1, 0.8, 1, 0.8, for √0.64 = 0.8. The mean is **0.9000**.

*N = 8:* four more places at 45° and so on, where sin² = ½, each with √0.82. The mean of 0.9 and 0.905539 is **0.902769**. After eight values, or really only three different ones, four digits are right.

*The nails.* The root has no slope where the number under it is 0, at sin θ = ±1/0.6 = ±5/3. No real angle does that. But at θ = π/2 + iy the sine is cosh y, and

$$\cosh y = \tfrac53 \quad\text{for}\quad e^y = 3,$$

since (3 + ⅓)/2 = 5/3. So the nails are at the height **ln 3 = 1.099**. The waves that deceive the rule are $$e^{\pm iN\theta}$$, and at this height they have the size $$e^{-N\ln3} = 3^{-N}$$. **Four more places, and the error is about 81 times smaller.**

**Check.** The errors are 0.00278 and 0.0000107. That is a factor of 260, even better than 81. More about this below.

**Answer:** 0.9000 and 0.902769. The nails are at the height ln 3, and the error falls at least like $$3^{-N}$$.

</details>

**What came out.** Hardly a new formula, but a map. The authors collect the proofs that have been found since 1826, and then they show in eight fields where the rule is at work today: for special functions, for equations of heat flow, for functions of matrices. In many of them nobody was *given* an integral without ends or nails. One *makes* it, by moving the road. That is what you did for Devon: on the first road the simple rule is hopeless, and on the second it has fifteen digits after twelve steps (the program below shows it).

**Read closely.** Three things.

*A letter that is missing.* On page 399 the paper treats $$e^{\cos\theta}$$ in the strip of the height a. It says that its size has its maximum at θ = ±ia, "where its value is cosh(a)". But cos(ia) = cosh a stands in the *exponent*. The value is $$e^{\cosh a}$$. Is the result wrong? Look at the next line. The formula (4.2) has $$e^{\cosh(a)}$$ in it, as it must be. So it is a slip in the sentence and not in the calculation. *You find such things if you put in a simple case:* for a = 0 the maximum of $$e^{\cos\theta}$$ is e, and not cosh 0 = 1.

*Better than promised.* "Thus each new row in the table brings an improvement by nearly two digits, a factor of 3⁴ = 81, as confirmed in Figure 1.1." Calculate it. From row to row the error falls by 260, then by 154, then by 127, then by 114. The rate 81 is reached only slowly, from above. The reason is the kind of the nail. At a square root the function stays small, and so the share of the waves falls like $$3^{-N}$$ divided by N√N. From N = 4 to 8 that is another 2.83, and 81 · 2.83 = 229. *The place of the nail sets the rate. The kind of the nail sets the rest.* The authors say openly that they look only at the first.

*Poisson's digit.* He printed the value for N = 16 as "0,9927799272". The right value is 0,9027799272. A misprint, say the authors, because "the following eight digits are right". That is good reasoning: a mistake in the calculation would have spoiled the later digits as well. If exactly *one* digit is wrong and all that follow are right, the pen slipped, and not the head.

**Four things for a reader.**

- "Often" in the first sentence is a word to stop at. When not? If the function has a corner, if it has ends that do not fit together, or if it dies out slowly. Look for the nails, and you know.
- The ratio a/h is all that counts, the height of the strip compared with the distance of the places. If a paper finds *one* number on which everything depends, write it on the margin.
- A theorem with a bound and a table with true errors are two different things. Put them side by side. For the paper's example $$e^{\cos\theta}$$ the bound for N = 10 is 0.000000028, and the true error is eight times smaller.
- If a simple rule works far too well, do not just be glad. Ask why. That question was worth 74 pages.

## In code

Optional. Nothing later depends on it.

`along` is the simple rule on any straight road, given by its start and its direction. That is all it takes to move a road.

```python
"""Moves the road, and lets the simplest rule of all do the rest."""
import cmath
import math


def along(f, start, way, reach, n):
    """The integral from start in the direction way, with n equal steps.

    All readings count the same, only the first and the last count half.
    """
    h = reach / n
    total = (f(start) + f(start + reach * way)) / 2
    total += sum(f(start + k * h * way) for k in range(1, n))
    return total * h * way


def swing(z):
    return cmath.exp(1j * z * z)


NORTH_EAST = cmath.exp(0.25j * math.pi)

if __name__ == "__main__":
    tree = math.sqrt(math.pi) / 2 * NORTH_EAST
    print("to the lime tree, on Devon's own road")
    for metres in (100, 1_000, 5_000):
        steps = metres**2 // 2
        end = along(swing, 0, 1, metres / 10, steps)
        miss = 1000 * abs(end - tree)
        print(f"{steps:12,} steps   still {miss:8.2f} cm away")
    print("the same sum on the road to the north-east")
    for steps in (6, 9, 12, 15):
        end = along(swing, 0, NORTH_EAST, 6, steps)
        print(f"{steps:12} steps   {end.real:.15f}")

    print("\nhill above the line   power that arrives")
    full = 2 * tree
    for height in (15, 10, 5, 0, -3, -6, -7, -8, -10, -15, -40):
        T = height / 6.91
        rest = along(swing, abs(T), NORTH_EAST, 7, 200)
        power = abs((rest if T >= 0 else full - rest) / full) ** 2
        print(f"{height:12} m   {100 * power:7.1f} %   " + "#" * round(20 * power))
```

It prints:

```text
to the lime tree, on Devon's own road
       5,000 steps   still    49.99 cm away
     500,000 steps   still     5.00 cm away
  12,500,000 steps   still     1.00 cm away
the same sum on the road to the north-east
           6 steps   0.626721894058246
           9 steps   0.626657068942099
          12 steps   0.626657068657750
          15 steps   0.626657068657750

hill above the line   power that arrives
          15 m       1.6 %   
          10 m       3.3 %   #
           5 m       8.2 %   ##
           0 m      25.0 %   #####
          -3 m      49.3 %   ##########
          -6 m      88.9 %   ##################
          -7 m     103.9 %   #####################
          -8 m     118.0 %   ########################
         -10 m     136.0 %   ###########################
         -15 m      85.5 %   #################
         -40 m     109.6 %   ######################
```

On Devon's own road twelve and a half million steps bring the tree to one centimetre. On the other road twelve steps bring it to fifteen digits. (The road begins at 0, but the bell is the same on both sides, so it is half of a road without ends, and the theorem of the paper holds.)

The second table is Reese's hill. The first column is the height of the hill above the line, so a negative number means that there is room. Look at the lines from −7 on: more power arrives than without a hill, then less, then again more.

**Your turn.** Beside the bright line in the coffee cup (Problem 9) the light does not simply stop. The sum there is

$$\int_{-\infty}^\infty e^{i(t^3/3+xt)}\,dt$$

where x is the distance from the line. Which direction is good for this function? Draw the brightness from x = 2 (outside) to x = −7 (inside).

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def light(x):
    """The sum of exp(i(t^3/3 + xt)) over all t, on two good roads."""
    way = cmath.exp(1j * math.pi / 6)
    half = along(lambda z: cmath.exp(1j * (z**3 / 3 + x * z)), 0, way, 8, 200)
    return 2 * half.real


print("beside the bright line (x > 0 is the dark side)")
for k in range(4, -15, -1):
    x = k / 2
    print(f"{x:5.1f} {light(x) ** 2:7.3f}  " + "#" * round(4 * light(x) ** 2))
```

```text
beside the bright line (x > 0 is the dark side)
  2.0   0.048  
  1.5   0.204  #
  1.0   0.723  ###
  0.5   2.120  ########
  0.0   4.976  ####################
 -0.5   8.934  ####################################
 -1.0  11.322  #############################################
 -1.5   8.507  ##################################
 -2.0   2.040  ########
 -2.5   0.499  ##
 -3.0   5.668  #######################
 -3.5   5.571  ######################
 -4.0   0.196  #
 -4.5   3.366  #############
 -5.0   4.852  ###################
 -5.5   0.012  
 -6.0   4.283  #################
 -6.5   2.241  #########
 -7.0   1.337  #####
```

Far out the cube wins, so the best direction is that of Problem 4 (c), 30°. On the way there and back the half from −∞ to 0 is the mirror image, so twice the real part is enough.

On the dark side the light fades within two units. The brightest place is not on the line of the rays, x = 0, but a little inside, at x = −1. And then come stripes, closer and closer together. *You can see them.* The faint bows inside a rainbow, below the violet, are these stripes. George Airy calculated them for the first time in 1838.

</details>
