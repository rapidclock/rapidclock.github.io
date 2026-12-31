---
title: "Cauchy's Integral Formula"
description: "A wheel of cheese as heavy as a grown-up lies in a warm room, and nobody may drill a hole into it. How warm is it in the middle? Twelve thermometers on the rim are enough, and the answer is their plain mean. This lesson shows why: a function that has a slope everywhere is fixed inside a loop as soon as it is known on the loop. You find out which thermometer counts how much, how one can read off a slope from places far away, why a function with one slope has all of them, why the hottest place is always on the rim, and why every polynomial must have a root. With it you see through the ground from a drone, test the inside of a magnet from outside, and learn how to notice when a formula makes cheese hotter than the oven. Headphones that must hum somewhere else, a satellite with blurred eyes and a coal tip that smoulders follow. In the paper, a neural network with a memory of sixteen thousand steps looks at itself from a circle."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/complex-analysis/cauchys-theorem/
  - /math/complex-analysis/analytic-functions-as-maps/
next:
  - /math/complex-analysis/taylor-and-laurent-series/
---

## The problem

Merle makes cheese in large wheels, one metre across and as heavy as a grown-up. For the holes the wheels need warmth. Bacteria in the cheese make a gas, and they do it well only if it is warm enough *in the middle*, at least 20 degrees. The wheels lie in stacks in a warm room. On one side there is the oven, on the other side the door.

*How warm is it in the middle of a wheel?* Merle may not look. A wheel with a hole in it goes bad.

But the rim can be reached. Merle sticks twelve thermometers on it, one every 30 degrees, and reads them.

{% include figure.html name="cf-wheel" caption="The wheel from above, with the twelve readings in degrees. The oven is on the right." %}

| direction | reading | direction | reading |
| --- | --- | --- | --- |
| 0° (oven) | 26 | 180° | 17 |
| 30° | 25 | 210° | 18 |
| 60° | 22 | 240° | 18 |
| 90° | 20 | 270° | 19 |
| 120° | 18 | 300° | 22 |
| 150° | 17 | 330° | 24 |

The wheel has been lying like this for two weeks. It has other wheels above and below it that are as warm as it is, so no heat comes from there.

**Can one say from the rim what happens inside?**

## Building the idea

### Step 1: The middle

What do we know about the temperature T inside? Nothing changes any more, and no heat comes from above or below. So T obeys Laplace's equation, and it is a harmonic function (lesson 18.2). *And every harmonic function in a disc is the real part of a function f that has a slope everywhere.* That is a lot, because for such functions we have a tool: roads may be moved.

Take a ring with the radius r round the middle and look at

$$\oint\frac{f(z)}{z}\,dz$$

On the ring z = r $$e^{i\theta}$$, and a small step is dz = iz dθ. So dz/z is simply i dθ, and the integral is

$$i\int_0^{2\pi}f\,d\theta = 2\pi i\cdot(\text{mean of } f \text{ on the ring})$$

Now move the ring. f(z)/z has a slope everywhere, except at 0. There is one nail, in the middle. So you may pull the ring tighter without changing the integral. **The mean is the same on every ring.** And on a very tiny ring f is nearly f(0) everywhere, so there the mean is as near to f(0) as you like. *But it does not change from ring to ring.* So it is exactly f(0), on the large ring as well:

$$f(0) = \text{mean of } f \text{ on any ring round } 0$$

It holds for the real part too. The temperature in the middle is the mean of the rim. The twelve readings add up to 246, and 246/12 = **20.5 degrees**. The bacteria are doing well.

{% include figure.html name="cf-tight" caption="The large ring is pulled tight round the middle. No nail is in its way, so the mean does not change." %}

### Step 2: Every other place

Nothing forces the nail to be in the middle. Put it at any place a inside, and look at f(z)/(z − a). Again there is just one nail. Again you may pull the loop tight round it. On the tiny ring f is nearly f(a), and 1/(z − a) brings 2πi. So

$$\boxed{\;f(a) = \frac{1}{2\pi i}\oint\frac{f(z)}{z-a}\,dz\;}$$

This is **Cauchy's integral formula**. It holds for a loop that goes once to the left round a, if f has a slope at every place on the loop and inside it. Read it once more, slowly. On the right side f appears only *on the loop*. On the left side stands its value *inside*, at a place where nobody has looked. If f has a slope everywhere inside, its values on the loop leave it no freedom at all. **The rim knows everything.**

Try it with something that you know, f(z) = z². Divide: z² = (z − a)(z + a) + a². So

$$\frac{z^2}{z-a} = z+a+\frac{a^2}{z-a}$$

On a loop z + a brings 0, and the last part brings 2πi · a². Divided by 2πi that is **a²** ✓.

And if a lies *outside* the loop? Then there is no nail inside, and the integral is **0**. The formula notices whether you are inside or outside, like the friend on the border in lesson 18.3.

### Step 3: Which thermometer counts how much?

How warm is it half-way between the middle and the oven? The formula gives the answer, but its factors 1/(z − a) are complex numbers. For a temperature one would like to have plain numbers. There is a trick for it (you find it below), and it leads to this: *the temperature at a is again a mean of the rim, but a weighted one.* If the radius is 1, the thermometer at z has the weight

$$\boxed{\;\frac{1-\lvert a\rvert^2}{\lvert z-a\rvert^2}\;}$$

These weights are called the **Poisson kernel**. In the middle, a = 0, all weights are 1. At a = ½ the numerator is ¾, and the denominator is the square of the distance to the thermometer:

| thermometer | weight | reading |
| --- | --- | --- |
| 0° | 3.00 | 26 |
| 30°, 330° | 1.95 | 25, 24 |
| 60°, 300° | 1.00 | 22, 22 |
| 90°, 270° | 0.60 | 20, 19 |
| 120°, 240° | 0.43 | 18, 18 |
| 150°, 210° | 0.35 | 17, 18 |
| 180° | 0.33 | 17 |

Multiply, add up and divide by 12: **22.9 degrees**. The nearest thermometer counts nine times as much as the farthest. *But every one counts.* If somebody opens the door on the far side, it becomes a little cooler here as well.

{% include figure.html name="cf-weights" caption="The weights of the twelve thermometers for a place half-way to the oven. The longer the bar, the more the reading counts." %}

{% include viz.html type="function-plot" family="rim" caption="The bars show how much each thermometer counts for the place that you have chosen. On the right are the plain weighted mean and the same mean divided by the mean of the weights." %}

*Try it:* leave the place in the middle and look at the bars. Move it slowly towards the oven. Then go very near to the rim, once towards a thermometer and once between two of them, and watch the plain mean. (Example 3 is about what you see there.)

### Step 4: A slope, seen from far away

The formula holds for every a. So we can move a a little and ask how f(a) changes. In the formula a stands only in 1/(z − a), and the slope of that with respect to a is 1/(z − a)². So

$$f'(a) = \frac{1}{2\pi i}\oint\frac{f(z)}{(z-a)^2}\,dz$$

For a = 0 and a ring it is the mean of f(z)/z. That is what "ask all round" in lesson 18.1 had found, and it is exact. *A slope was meant to be something that happens in the smallest neighbourhood. For these functions one can measure it on a large ring, as long as no nail of f lies inside it.*

Do it again. The slope of 1/(z − a)² is 2/(z − a)³, then 6/(z − a)⁴, and so on:

$$f^{(n)}(a) = \frac{n!}{2\pi i}\oint\frac{f(z)}{(z-a)^{n+1}}\,dz$$

And now look at what has happened without our asking for it. We only knew that f has a slope. The formula says that the slope has a slope, and this one has a slope again. **Once a slope, always a slope.** On the real line that is not so. The function x · $$\lvert x\rvert$$ has the slope 2$$\lvert x\rvert$$ everywhere, and this slope has a corner at 0, where it ends. In the plane such a function does not exist.

### Step 5: What the rim forbids

*No hot spot inside.* The value at a place is the mean of a ring round it. A mean cannot be larger than all the numbers of which it is made. So no place inside can be warmer than everything round it. **The hottest place is on the rim, and so is the coldest.** The *largest* value of the size $$\lvert f\rvert$$ is on the rim as well. (For its smallest value there is an exception, and Problem 4 looks for it.) You know this maximum principle from lesson 15.10.

*No steep slope inside.* Let $$\lvert f\rvert$$ be at most M on a ring with the radius R round a. In the formula for the slope the size is at most M/R² and the way is 2πR long. So

$$\lvert f'(a)\rvert \le \frac MR, \qquad \lvert f^{(n)}(a)\rvert \le \frac{n!\,M}{R^n}$$

*And in the whole plane it leaves nothing but constants.* What if f has a slope everywhere in the plane and never gets larger than M? Then you may take R as large as you like, and $$\lvert f'(a)\rvert$$ is smaller than every M/R. So f' = 0, everywhere. **Whoever is bounded in the whole plane is constant.** That is **Liouville's theorem**. It sounds like a curiosity, and yet in Problem 11 it proves in three lines that every polynomial has a root.

### Step 6: Twelve thermometers are not a rim

We have replaced a whole rim by twelve places. How bad is that? The rule with equal steps on a full circle makes no mistake for the powers 1, z, z² and so on up to z¹¹ in the middle (lesson 18.3, Problem 11). For other places the error is about as large as

$$\left(\frac{\lvert a\rvert}{R}\right)^{12}$$

Half-way that is 1/4,096. Nobody will notice. At nine tenths of the way it is 0.28, and that is a disaster. *The formula is good inside and bad near the rim*, and there one needs more thermometers or a better way to use them.

## Where the formula comes from

### Why the tiny ring gives exactly f(a)

Take the difference to a constant:

$$\frac{f(z)}{z-a} = \frac{f(a)}{z-a}+\frac{f(z)-f(a)}{z-a}$$

The first part brings 2πi · f(a) on every ring round a. The second part has a nail at a, but what does it do near the nail? It is the quotient "change of f divided by step", and that comes near to f'(a). *It stays bounded.* So by Problem 11 of the last lesson this nail holds nothing, and the ring brings 0. What remains is 2πi · f(a), exactly.

### Why one may take the slope inside the integral

Put a + h and a into the formula, subtract, and divide by h. In the integral stands

$$\begin{aligned} &\frac1h\left(\frac{1}{z-a-h}-\frac{1}{z-a}\right) \\[8pt] &\quad = \frac{1}{(z-a-h)(z-a)} \end{aligned}$$

The h in the denominator has disappeared. If h goes to 0, this goes to 1/(z − a)², evenly for all z on the loop, for the loop keeps its distance from a. So the slope exists, and it is given by the formula. The same calculation works with 1/(z − a)² in place of 1/(z − a), and so on without end. *Nothing was asked of f here except that it is given on the rim.*

### The mirror place

Now the trick of Step 3. Let the rim have the radius 1. On it dz = iz dθ, so the formula is

$$f(a) = \text{mean of } f(z)\cdot\frac{z}{z-a}$$

Beside a take its **mirror place** $$a^* = 1/\bar a$$. It has the same direction and lies outside. For it the formula gives 0. *So you may subtract it without changing anything:*

$$f(a) = \text{mean of } f(z)\left(\frac{z}{z-a}-\frac{z}{z-a^*}\right)$$

On the rim $$z\bar z = 1$$. Put 1/ā for a* and multiply above and below by $$-\bar a\bar z$$. The second fraction becomes $$-\bar a/(\bar z-\bar a)$$, so the bracket is

$$\begin{aligned} \frac{z}{z-a}+\frac{\bar a}{\bar z-\bar a} &= \frac{z(\bar z-\bar a)+\bar a(z-a)}{\lvert z-a\rvert^2} \\[8pt] &= \frac{1-\lvert a\rvert^2}{\lvert z-a\rvert^2} \end{aligned}$$

A real number. So the real part of f(a) needs only the real part of f on the rim, and that is the temperature.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Divide f by z − a, and there is exactly one nail. Pull the loop tight round it, and f(a) comes out. So the rim knows the inside. Everything else is read off from this one formula: put a in the middle, and it is the mean; move a a little, and it is the slope; make the loop large, and it is Liouville's theorem.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: What the drone will see

Under a meadow lie the foundations of an old monastery. The bricks are slightly magnetic. If Nova walks across the meadow with an instrument, it shows 40 nanotesla more above a wall than beside it, over a strip 4 metres wide. To walk across the whole meadow would take a week. A drone could do it in an hour, but it must fly high enough not to hit the trees. *What will it still see at a height of 10 metres?* The motors of the drone disturb the instrument by about 2 nanotesla.

{% include figure.html name="cf-drone" caption="The drone above the meadow. The wall takes up a certain angle of everything that it sees below." %}

**Asked.** The value above the wall at the height y = 10.

**Plan.** Above the ground there is no magnet and no current. So each part of the field obeys Laplace's equation there, and in a cut across the long wall it is the real part of a function with a slope. We know it *on the ground* and want it *above*. The loop is the ground from far left to far right, closed by a huge half circle in the sky. The place is a = x + iy. As in the disc, take a mirror place and subtract it: here it is $$\bar a = x-iy$$, as deep below the ground as the drone is above it.

**Work.** On the ground, z = t is a real number, and

$$\frac{1}{t-a}-\frac{1}{t-\bar a} = \frac{a-\bar a}{\lvert t-a\rvert^2} = \frac{2iy}{(t-x)^2+y^2}$$

Far out in the sky this bracket falls like 1/R², while the half circle grows only like R. So the sky brings nothing. Divide by 2πi:

$$\boxed{\;f(a) = \frac1\pi\int_{-\infty}^\infty f(t)\,\frac{y}{(t-x)^2+y^2}\,dt\;}$$

This looks like a formula to forget. But y dt/((t − x)² + y²) is a small *angle*: it is the angle under which the drone sees the piece dt of the ground (lesson 9.7: the slope of the arctangent). So the formula says:

*The value at a height is the mean of the ground, and each piece of ground counts as much as the angle under which one sees it.* The whole ground fills 180°.

From 10 metres above its middle, the strip of 4 metres appears under the angle

$$2\arctan\frac{2}{10} = 22.6°$$

That is 0.126 of 180°, and so 40 · 0.126 = **5.0 nanotesla**.

| height (m) | angle | value (nT) |
| --- | --- | --- |
| 3 | 67.4° | 15.0 |
| 5 | 43.6° | 9.7 |
| 10 | 22.6° | 5.0 |
| 20 | 11.4° | 2.5 |

At 10 metres the wall still stands out from the disturbance of 2 nanotesla. At 20 metres it does not.

**Close.** *From above everything is blurred, and the blur is as wide as the height.* If two walls, each 2 metres wide, lie 8 metres apart from middle to middle, then at 2 metres the instrument shows 12.6 above a wall and 5.3 between them. At 5 metres it shows 6.5 and 6.2, and nobody can see that there are two. As a rule: fly no higher than half the distance of the things that you want to tell apart. The model takes it that the wall is long and the ground is flat.

### Example 2: Your move. The inside of a magnet

An accelerator holds its beam on the track with magnets that are many metres long. In the opening the field must be the same everywhere, for otherwise the beam is lost. Vic tests such a magnet. A ring with four probes and the radius 20 millimetres is pushed into the opening. The probes sit at 1, i, −1 and −i, if we measure in ring radii: u = z/20 mm.

{% include figure.html name="cf-magnet" caption="A cut through the magnet. The coils are far outside, and the four probes sit on a ring in the opening." %}

In the opening there are no coils and no iron, and then the two parts of the field, put together as $$D = B_y+iB_x$$, are a function with a slope. The probes show how far the field is from the value that it should have, in parts of ten thousand:

| probe at u | deviation D |
| --- | --- |
| 1 | 7 |
| i | −3 + 2i |
| −1 | 3 |
| −i | −3 − 2i |

- (a) How large is the deviation in the middle?
- (b) Suppose that $$D = c_0+c_1u+c_2u^2$$. Find the three numbers. ($$c_n$$ is the mean of D/uⁿ.)
- (c) The beam stays within 5 millimetres of the middle. How large can the deviation be there at most?
- (d) May Vic say: "Nowhere inside the ring is it worse than on the ring"? And: "Nowhere inside is it worse than at my four probes"?
- (e) Suppose that in truth $$c_2 = 1$$, and that there is one more part, $$3u^6$$. What do the four probes say about $$c_2$$? What can Vic do?
- (f) The coils begin at 45 millimetres. Somebody wants to know the field at 60 and puts u = 3 into the result of (b). What do you say?

<details class="check" markdown="1">
<summary>Part (a): the middle</summary>

The mean of the four: (7 − 3 + 2i + 3 − 3 − 2i)/4 = 4/4 = **1**.

**Answer:** 1 part in ten thousand.

</details>

<details class="check" markdown="1">
<summary>Part (b): the three numbers</summary>

$$c_0 = 1$$, by (a). For $$c_1$$ divide each value by its u. Dividing by i is multiplying by −i:

$$\begin{aligned} (-3+2i)(-i) &= 2+3i \\[4pt] (-3-2i)(i) &= 2-3i \end{aligned}$$

So $$c_1$$ = (7 + 2 + 3i − 3 + 2 − 3i)/4 = 8/4 = **2**. For $$c_2$$ the squares of u are 1, −1, 1, −1: (7 + 3 − 2i + 3 + 3 + 2i)/4 = 16/4 = **4**.

**Check.** At u = 1: 1 + 2 + 4 = 7 ✓. At u = i: 1 + 2i − 4 = −3 + 2i ✓.

**Answer:** 1, 2 and 4.

</details>

<details class="check" markdown="1">
<summary>Part (c): where the beam is</summary>

5 millimetres are $$\lvert u\rvert$$ = ¼. The size is at most 1 + 2 · ¼ + 4 · 1/16 = **1.75**, and it is reached on the side of the first probe. On the ring it was 7. *The higher parts die away quickly towards the middle.*

**Answer:** 1.75 parts in ten thousand.

</details>

<details class="check" markdown="1">
<summary>Part (d): two sentences</summary>

The first is right. It is the maximum principle for $$\lvert D\rvert$$, and it needs no measurement at all. The second does not follow. The largest value on the ring may lie *between* two probes. (Here it does not, if (b) is the whole truth: $$\lvert D\rvert$$ is at most 1 + 2 + 4 = 7.)

**Answer:** Yes to the first. The second needs more probes.

</details>

<details class="check" markdown="1">
<summary>Part (e): the hidden part</summary>

At the four places $$u^4 = 1$$, so $$u^6 = u^2$$. The probes cannot tell the two parts apart and report 1 + 3 = **4**. *It is the same picture as before.* Vic turns the ring by 15° and measures again. Then $$u^4$$ is $$e^{i\cdot60°}$$, and the mean of $$D/u^2$$ becomes

$$1+3e^{i\cdot60°} = 2.5+2.6i$$

in place of 4. If there were only $$c_2$$, it would have stayed 4. So something is hidden there. (Real test benches turn the whole ring round slowly, and have as many places as they like.)

**Answer:** They say 4. Turn the ring and measure again.

</details>

<details class="check" markdown="1">
<summary>Part (f): too far out</summary>

*No.* The formula and the sum of powers belong to a region without nails. Coils are nails. Up to 45 millimetres one may go outwards, though the errors of $$c_n$$ grow like uⁿ. Beyond the coils the field is a different function.

**Answer:** The sum holds only up to the nearest coil.

</details>

**Close.** The ring knows the whole inside, and four probes know it as far as no higher part hides between them. It works because nothing is inside that makes a field of its own. That is the same condition as "no heat from above" in the cheese.

### Example 3: Off the usual path. Hotter than the oven

Merle is worried about the side next to the oven. If the cheese gets warmer than 27 degrees there, it begins to sweat fat. How warm is it 5 centimetres below the rim, straight towards the oven?

**Asked.** T at a = 0.9.

**The wrong turn.** Merle uses the weights of Step 3. The numerator is 1 − 0.81 = 0.19. The thermometer at 0° is at the distance 0.1, so it has the weight 0.19/0.01 = **19**. The next ones, at 30° and 330°, have 0.76, and all others less than 0.21. Multiply by the readings, add up, divide by 12:

$$T = \frac{549.7}{12} = 45.8\text{ degrees}$$

Merle runs to turn off the oven.

**What went wrong.** On the *whole* rim the weights have the mean 1. (Put T = 1 everywhere, and 1 must come out.) These twelve have the mean 21.45/12 = 1.79. The weight is a sharp peak near the oven. It is 19 at the thermometer, but only ten degrees further on it has already fallen to 5.1. *And this one thermometer speaks for thirty degrees of the rim.* The peak falls between the places, or one place sits right on top of it.

{% include figure.html name="cf-peak" caption="The weights along the rim for a place close to it. The twelve places catch the peak in one point only." %}

**How to notice.** 45.8 degrees is hotter than *every* thermometer. By the maximum principle this cannot be. *A weighted mean may never leave the range of its numbers. If it does, the weights are not weights.* The other test is just as quick: feed the formula with T = 1 and look whether it answers 1. At 15°, between two thermometers, the same formula gives 13.8 degrees, colder than at the door. That is wrong for the same reason, only in the other direction.

**The right way.** Divide by what the formula makes of 1:

$$\begin{aligned} T &\approx \frac{\text{sum of weight}\cdot\text{reading}}{\text{sum of weights}} \\[8pt] &= \frac{549.7}{21.45} = 25.6 \end{aligned}$$

| place | plain | divided |
| --- | --- | --- |
| a = 0.5 | 22.9 | 22.9 |
| a = 0.8 | 28.5 | 24.8 |
| a = 0.9 | 45.8 | 25.6 |
| 0.9, at 15° | 13.8 | 24.6 |

**25.6 degrees.** The oven may stay on. Now the result can never leave the range of the readings, and at the rim itself it goes over into the reading that is there.

**Close.** The formula was right all the time, but *twelve values are not a rim*. The division is a small thing with a large effect. In Problem 12 you find out why it works so well, for the weights of the formula in Step 2, which are close relatives of these.

## What people get wrong

1. **The nail outside.** For a outside the loop the formula gives 0 and not f(a). *How to notice:* before anything else, draw the loop and mark a.
2. **A second nail.** The formula takes f to have a slope everywhere inside. In $$\oint\frac{e^z}{z(z-1)}dz$$ round both, neither $$\tfrac{e^z}{z}$$ nor $$\tfrac{e^z}{z-1}$$ is such an f. *How to notice:* count the zeros of the whole denominator. If there are two inside, take one small ring for each.
3. **The factor in front of z.** $$\tfrac{1}{2z-1}$$ is $$\tfrac12\cdot\tfrac{1}{z-1/2}$$. *How to notice:* the formula knows only z − a, with a plain z. Take the 2 out first.
4. **Forgetting the n!.** For $$\oint\frac{f(z)}{(z-a)^4}dz$$ it is the *third* slope, and it is divided by 3! = 6. *How to notice:* test it with f = (z − a)³, for which 2πi must come out.
5. **"The mean of the rim" with a source inside.** If the cheese makes heat by itself, or if it has not come to rest, the middle is not the mean. *How to notice:* measure on two rings. If their means differ, something is between or inside.
6. **A mean over places that are not evenly spaced.** Three thermometers next to the oven and one at the door give a mean that is much too warm. *How to notice:* each reading speaks for a piece of the rim. Do the pieces have the same length?
7. **Too close to the rim.** *How to notice:* feed the formula with 1. If it does not answer 1, do not believe its other answers.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Go once to the left round the circle with the radius 2 and the centre 0. Find

- (a) $$\oint\frac{e^z}{z-1}\,dz$$
- (b) $$\oint\frac{\cos z}{z}\,dz$$
- (c) $$\oint\frac{e^z}{z-3}\,dz$$
- (d) $$\oint\frac{z^3}{(z-1)^2}\,dz$$
- (e) $$\oint\frac{\sin z}{z^4}\,dz$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f = $$e^z$$, a = 1: 2πi · e = **2πe i**, about 17.1i.

(b) f = cos z, a = 0: 2πi · 1 = **2πi**.

(c) The nail at 3 is outside: **0**.

(d) The first slope of z³ is 3z², at 1 it is 3: **6πi**.

(e) The third slope of sin z is −cos z, at 0 it is −1. Divide by 3! = 6: 2πi · (−1/6) = **−πi/3**.

**Check.** (d) z³ = (z − 1)³ + 3(z − 1)² + 3(z − 1) + 1. Divided by (z − 1)² only 3/(z − 1) brings something, 3 · 2πi ✓.

**Answer:** (a) 2πe i. (b) 2πi. (c) 0. (d) 6πi. (e) −πi/3.

</details>

**2.** The function $$\frac{e^z}{z^2+1}$$ has the nails i and −i.

- (a) A small ring round i. Which part of the function is f, and what does the ring bring?
- (b) The same for −i.
- (c) A loop round both. Write the answer without i in the exponent.
- (d) What would a figure eight bring, to the left round i and to the right round −i?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\frac{e^z}{z^2+1} = \frac{e^z/(z+i)}{z-i}$$. So f = $$e^z/(z+i)$$, and f(i) = $$e^i/(2i)$$. The ring brings 2πi · f(i) = $$\pi e^i$$, about **1.70 + 2.64i**.

(b) Here f = $$e^z/(z-i)$$, and f(−i) = $$-e^{-i}/(2i)$$. The ring brings $$-\pi e^{-i}$$, about **−1.70 + 2.64i**.

(c) $$\pi(e^i-e^{-i}) = $$ **2πi sin 1**, about 5.29i.

(d) $$\pi e^i+\pi e^{-i} = $$ **2π cos 1**, about 3.39.

**Check.** (c) The real parts cancel: 1.70 − 1.70 = 0, and 2.64 + 2.64 = 5.29 up to rounding ✓.

**Answer:** (a) $$\pi e^i$$. (b) $$-\pi e^{-i}$$. (c) 2πi sin 1. (d) 2π cos 1.

</details>

**3.** Means that need no integral. Let θ go once all round. Find the mean of

- (a) $$(3+e^{i\theta})^7$$
- (b) $$\dfrac{1}{2+e^{i\theta}}$$
- (c) $$e^{\cos\theta}\cos(\sin\theta)$$
- (d) ln(5 + 4 cos θ)
- (e) Somebody finds $$5+4\cos\theta = \lvert1+2e^{i\theta}\rvert^2$$, takes the function ln(1 + 2z) in the middle, and says that the mean of (d) is 2 ln 1 = 0. What is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

Each is the mean of a function with a slope on the ring $$\lvert z\rvert$$ = 1. So look at the middle, z = 0.

(a) (3 + z)⁷ at 0: 3⁷ = **2,187**.

(b) 1/(2 + z) at 0: **½**. The nail at −2 is outside.

(c) $$e^z$$ with z = cos θ + i sin θ is $$e^{\cos\theta}(\cos(\sin\theta)+i\sin(\sin\theta))$$. So this is its real part, and the mean is $$e^0 = $$ **1**.

(d) $$\lvert2+e^{i\theta}\rvert^2 = 4+4\cos\theta+1$$. So ln(5 + 4 cos θ) = 2 · real part of ln(2 + z), and in the middle that is **2 ln 2 = 1.386**.

(e) 1 + 2z is 0 at z = −½, *inside* the ring. There the logarithm has a nail. So the mean need not be the value in the middle. For 2 + z the zero is outside.

**Check.** (d) The numbers go from 1 to 9, their logarithms from 0 to 2.2. The mean must lie between, and 0 is impossible ✓.

**Answer:** (a) 2,187. (b) ½. (c) 1. (d) 2 ln 2. (e) There is a nail inside.

</details>

**4.** Where is $$\lvert f\rvert$$ largest on the disc $$\lvert z\rvert$$ ≤ 1, and where is it smallest?

- (a) f = z² + 2
- (b) f = $$e^z$$
- (c) f = z²
- (d) "The largest value is always on the rim." Is the same true of the smallest? Give the exact condition, with a reason.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the rim z² goes round the unit circle. The farthest from −2 is z² = 1: **3 at z = 1 and −1**. The nearest is z² = −1: **1 at z = i and −i**.

(b) $$\lvert e^z\rvert = e^x$$: **e at 1**, and **1/e at −1**.

(c) Largest **1, on the whole rim**. Smallest **0, in the middle**.

(d) Not always, as (c) shows. If f is nowhere 0 in the disc, 1/f has a slope everywhere as well. Its largest size is on the rim, and there $$\lvert f\rvert$$ is smallest. *So the smallest value is on the rim too, unless f has a zero inside.*

**Check.** (a) z² + 2 is 0 only at ±1.41i, outside the disc. So both extremes must be on the rim ✓.

**Answer:** (a) 3 at ±1, 1 at ±i. (b) e at 1, 1/e at −1. (c) 1 on the rim, 0 in the middle. (d) True if f has no zero inside.

</details>

**5.** All that you know of a function f is that it has a slope everywhere in the disc $$\lvert z\rvert$$ ≤ 2 and that $$\lvert f\rvert$$ is at most 10 on its rim. Which upper bound does Step 5 give for each of these?

- (a) $$\lvert f(0)\rvert$$
- (b) $$\lvert f'(0)\rvert$$
- (c) $$\lvert f″(0)\rvert$$
- (d) $$\lvert f(1)\rvert$$
- (e) $$\lvert f'(1)\rvert$$. (Which ring round 1 fits into the disc?)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mean of numbers of the size 10 at most: **10**.

(b) M/R = 10/2 = **5**.

(c) 2! · M/R² = 20/4 = **5**.

(d) By the maximum principle **10**.

(e) The largest ring round 1 that fits has the radius 1. On it $$\lvert f\rvert$$ ≤ 10 by the maximum principle. So M/R = **10**. (This bound is safe, but no function reaches it. With finer means than one ring round 1 one finds that the slope there is at most 6.7.)

**Check.** For f = 5z the slope is 5 and $$\lvert f\rvert$$ is 10 on the rim. So the bound in (b) can be reached ✓. For f = 2.5z² the second slope is 5, and again $$\lvert f\rvert$$ = 10 on the rim ✓.

**Answer:** (a) 10. (b) 5. (c) 5. (d) 10. (e) 10.

</details>

### In the wild

**6.** One of Merle's twelve thermometers is broken and shows 6 degrees too much. Merle does not know which.

- (a) How much does that change the result for the middle?
- (b) How much does it change the result half-way to the oven, if the broken one is at 0°? If it is at 90°? At 180°? (Use the table of Step 3.)
- (c) Now all are sound, but each has a random error of the size 0.5 degrees. How large is the error in the middle? (Lesson 14.5: the mean of N independent readings.)
- (d) And half-way? The squares of the twelve weights add up to 20.1.
- (e) Two thermometers may be added. Where should they go, if the place half-way is the important one?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A weighted mean. An error counts as much as the weight of its reading.

(a) 6/12 = **0.5 degrees**, whichever it is.

(b) 6 · weight/12: at 0° 6 · 3/12 = **1.5 degrees**, at 90° **0.3**, at 180° **0.17**.

(c) 0.5/√12 = **0.14 degrees**.

(d) The error of the sum is 0.5 · √20.1 = 2.24. Divided by 12: **0.19 degrees**. Because the weights are unequal, it is as if there were only seven good thermometers.

(e) On the side of the oven, where the weights are large and change fast, for example at 15° and 345°. But then the places are no longer evenly spaced, and each reading must count for its own piece of the rim.

**Check.** (d) With equal weights the squares would add up to 12, and 0.5 · √12/12 = 0.14 as in (c) ✓. And 144/20.1 = 7.2 is the number of "good" ones ✓.

**Answer:** (a) 0.5. (b) 1.5, 0.3 and 0.17. (c) 0.14. (d) 0.19. (e) On the side of the oven.

</details>

**7.** Headphones that cancel noise measure what still gets through and play the opposite. For each frequency let S be the size of the noise that is left, divided by the noise without cancelling. The device can react only to what it has *already* heard. Taj wants S to be small everywhere.

For a device that works in steps, put $$w = e^{-i\omega}$$ for the wave with the angle ω per step. One step of delay multiplies by w. The feedback is a sum of delayed values, $$L(w) = l_1w+l_2w^2+\dots$$, and the rest that is left is

$$S(w) = \frac{1}{1+L(w)}$$

- (a) How large is L at w = 0, and S?
- (b) If the device does not howl, 1 + L has no zero for $$\lvert w\rvert$$ ≤ 1. Which function has a slope in the whole disc then, so that you can take its mean over the rim?
- (c) Show that the mean of ln$$\lvert S\rvert$$ over all frequencies is **0**.
- (d) On a quarter of all frequencies Taj reaches S = 1/10, that is 20 decibels less noise. What follows for the rest?
- (e) Real headphones calculate 48,000 steps a second, so "all frequencies" means up to 24,000 Hz. They cancel by 20 decibels up to 1,000 Hz. How many decibels must the rest rise on average? Why is a fast converter worth its money?

{% include figure.html name="cf-water" caption="A waterbed. The area below the line, where noise is taken away, must come up again somewhere else." %}

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A mean over all directions of a logarithm of a size: the value in the middle.

(a) L(0) = **0**, because each part has at least one delay. So S(0) = **1**.

(b) 1 + L is a function with a slope and without a zero in the disc. So L′/(1 + L) has no nail in the disc, and by lesson 18.4 it is the slope of something there. This something is **ln(1 + L)**, without a seam in the whole disc.

(c) ln$$\lvert S\rvert$$ is minus the real part of ln(1 + L). Its mean over the rim is the value in the middle, −ln$$\lvert 1+L(0)\rvert$$ = −ln 1 = **0**.

(d) In decibels: (−20 + 3x)/4 = 0. So the other three quarters get louder by **6.7 decibels** on average, that is by the factor 2.15. *Engineers call it the waterbed.* You push it down here, and it rises there. No clever circuit gets around it.

(e) The 1,000 Hz are 1/24 of the whole. So 23x = 20, and x = **0.87 decibels**. That is hardly heard. A fast converter gives the water a large bed in which it can spread. And at high frequencies the cushions of the headphones keep out the noise by themselves.

**Check.** The two assumptions are really needed. Without a delay L(0) could be large, and S small everywhere. If a zero of 1 + L were inside, the thing would howl.

**Answer:** (a) 0 and 1. (b) ln(1 + L). (c) The value in the middle is 0. (d) The rest gets louder by 6.7 dB on average. (e) By 0.87 dB.

</details>

**8.** A satellite measures how strongly the ground below attracts. It flies at the height h = 450 km. Below lie mountains and valleys, one after the other, in waves of the length λ. On the ground such a wave is $$\cos\tfrac{2\pi x}{\lambda}$$.

- (a) Find a function with a slope in the whole upper half plane, whose real part on the ground is this wave, and which dies out upwards.
- (b) By which factor is the wave weaker at the height h?
- (c) Calculate it for λ = 1,000 km, 450 km and 100 km.
- (d) The instrument notices one part in 10,000 of the strength on the ground. How short may a wave be?
- (e) A plane with the same instrument flies at 3 km. What does it see?
- (f) "Then we calculate back from the satellite to the ground. The rim knows everything, and so does the height." What does this do to the errors of the instrument?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The drone of Example 1, for a wave in place of a strip.

(a) $$e^{2\pi iz/\lambda}$$. On the ground its real part is the cosine. With z = x + iy its size is $$e^{-2\pi y/\lambda}$$, and that dies out upwards.

(b) By $$e^{-2\pi h/\lambda}$$.

(c) For 1,000 km: $$e^{-2.83}$$ = **0.059**. For 450 km: $$e^{-6.28}$$ = **0.0019**. For 100 km: $$e^{-28.3}$$, about **5 · 10⁻¹³**. That is nothing.

(d) 2πh/λ = ln 10,000 = 9.21, so λ = 2π · 450/9.21 = **307 km**. *No better instrument helps much:* one that is a hundred times finer gets only to 205 km.

(e) λ = 2π · 3/9.21 = **2.0 km**. Whoever wants to see details must fly low.

(f) Going down multiplies by $$e^{+2\pi h/\lambda}$$, and the errors as well. For λ = 100 km they would become two million million times larger. *In principle everything is still there. In practice it is gone.* The way from the ground up is a mean and forgives errors. The way down is the opposite of a mean and punishes them.

**Check.** (d) At 307 km: 2π · 450/307 = 9.21 ✓. For 10⁶ it is 13.8, and 2827/13.8 = 205 ✓.

**Answer:** (b) $$e^{-2\pi h/\lambda}$$. (c) 0.059, 0.0019, 5 · 10⁻¹³. (d) About 307 km. (e) 2.0 km. (f) It multiplies them by the same huge factor.

</details>

**9.** An old coal tip may be smouldering inside. Nobody wants to dig in the middle. Two rings of thin holes are drilled round the suspected place, one with the radius 10 m and one with 20 m, and thermometers are lowered into them. The mean of the inner ring is 31 degrees, that of the outer ring 24.

{% include figure.html name="cf-coal" caption="The two rings of holes from above, with the means of their readings. Nobody knows yet where the fire is." %}

- (a) What would the two means be if nothing were burning inside the inner ring, and everything had come to rest?
- (b) A source of heat in the middle adds a part −B ln r to the temperature (lesson 18.2). Find B, and with it the mean at any radius r.
- (c) The heat that flows out, per metre of depth, is 2πkB, and for this material k = 0.8 W/(m · K). How strong is the fire?
- (d) How warm is it at the edge of the fire, if the fire has the radius 1 m? And if it has 0.5 m? What do the rings say about that?
- (e) The fire is not in the middle, but 4 m to the east. Does (b) still hold? How do you see it in the readings?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two rings with different means: something between them or inside.

(a) **Equal**, and equal to the temperature in the middle.

(b) 31 − 24 = B(ln 20 − ln 10) = B · 0.693, so B = **10.1**. The mean at r is 24 + 10.1 ln(20/r).

(c) 2π · 0.8 · 10.1 = **51 watts per metre** of depth.

(d) At 1 m: 24 + 10.1 · ln 20 = **54 degrees**. At 0.5 m: 24 + 10.1 · ln 40 = **61 degrees**. *The rings cannot tell the two cases apart.* A small hot fire and a larger one that is less hot look the same from outside, if they give the same heat.

(e) Yes. ln$$\lvert z-4\rvert$$ is the real part of ln(z − 4), and its mean over a ring that goes round the fire is ln r, wherever in the ring the fire is. (Pull the ring outwards to a very large one.) So the means do not say *where* it burns. The single readings do: they are higher in the east.

**Check.** 24 + 10.1 · ln 2 = 31.0 ✓.

**Answer:** (a) Equal. (b) B = 10.1. (c) 51 W per metre. (d) 54 and 61 degrees; the rings cannot tell. (e) Yes; the readings are higher in the east.

</details>

**10.** A finished program calculates a function f to ten digits after the point. Nobody may look into it. For a design one needs its *fourth* slope at 0. The usual way is

$$\begin{aligned} \frac{1}{h^4}\,\bigl(\,&f(2h)-4f(h)+6f(0) \\[4pt] &-4f(-h)+f(-2h)\,\bigr) \end{aligned}$$

- (a) Each value is wrong by up to $$5\cdot10^{-11}$$. By how much can the result be wrong for h = 0.01, only because of this?
- (b) With h = 0.1 that is harmless. Why is the result still not good? For the test function f(z) = 1/(2 − z), whose fourth slope at 0 is 0.75, it gives 0.7595.
- (c) The program also takes complex numbers. Write down the formula with N places on a ring with the radius r.
- (d) For the test function $$f = \sum\frac{z^m}{2^{m+1}}$$. Which power does the ring with N = 16 and r = 1 confuse with z⁴? How large is the error?
- (e) How large is the error that comes from the rounded values, for r = 1?
- (f) How large may r be at most for this function, and what do r and N do to the two errors?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A high slope from values. Close by, everything cancels. Far away, on a ring, nothing does.

(a) Up to (1 + 4 + 6 + 4 + 1) · $$5\cdot10^{-11}$$ = $$8\cdot10^{-10}$$, divided by h⁴ = 10⁻⁸: **0.08**. That is more than ten per cent of 0.75. With h = 0.001 it would be 800.

(b) The formula itself is only about right. Its error grows like h². *Small h: rounding. Large h: a wrong formula.* In between there are three good digits at best.

(c) $$f^{(4)}(0) \approx \frac{4!}{N}\sum_k\frac{f(z_k)}{z_k^4}$$ with $$z_k = r\,e^{2\pi ik/N}$$.

(d) z²⁰, for 20 = 4 + 16. The coefficients are 1/2²¹ and 1/2⁵, so the error is 1/2¹⁶ of the result: 0.75/65,536 = **0.0000114**. With N = 32 it is 0.75/2³², about $$2\cdot10^{-10}$$.

(e) A mean of values that are wrong by $$5\cdot10^{-11}$$ at most, times 24: at most $$1.2\cdot10^{-9}$$. *Eight digits, where the usual way has three.*

(f) The nail is at 2, so **r < 2**. A larger r makes the rounding error smaller, for it is divided by r⁴. But it makes the confusion larger, for that grows like $$(r/2)^N$$. More places help against the confusion, and they cost only time.

**Check.** A computer finds 0.750011444 with N = 16 and r = 1. The error is 0.0000114 ✓.

**Answer:** (a) 0.08. (b) The formula is only about right for large h. (c) The mean of f/z⁴, times 24. (d) z²⁰; 0.0000114. (e) At most 1.2 · 10⁻⁹. (f) r < 2; r helps against rounding and N against confusion.

</details>

### Stretch

**11.** Every polynomial has a root. In lesson 7.10 you saw it with a dog on a leash. Here is a proof in three lines.

- (a) Suppose that f has a slope in the whole plane and $$\lvert f\rvert$$ ≤ M everywhere. Write out in full why f is constant.
- (b) Let p be a polynomial of degree 1 or more *without* a root. Which function has a slope in the whole plane?
- (c) Show that it is bounded, and find the contradiction.
- (d) sin x is bounded by 1 and has a slope everywhere. Why is it not constant?
- (e) Suppose that $$\lvert f(z)\rvert$$ ≤ C · $$\lvert z\rvert$$√$$\lvert z\rvert$$ for all large z. What is f?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take any place a and a ring with the radius R round it. Then $$\lvert f'(a)\rvert$$ ≤ M/R. This holds for *every* R, so f′(a) is smaller than every positive number: f′(a) = 0. And a was any place. A function whose slope is 0 everywhere is constant, for the integral of the slope along a road is the difference of the ends.

(b) **1/p**, because its denominator is never 0.

(c) Far out $$\lvert p(z)\rvert$$ is large, for the highest power wins. So outside some large disc $$\lvert 1/p\rvert$$ < 1. In the disc $$\lvert 1/p\rvert$$ is continuous, so it has a largest value there. Together it is bounded, and by (a) it is constant. Then p would be constant. But its degree is at least 1. **So there is a root.**

(d) It is bounded only on the *real* line. sin(iy) = i sinh y grows without end. *Liouville's theorem asks about the whole plane.*

(e) For the second slope: $$\lvert f″(a)\rvert$$ ≤ 2 · (about CR√R)/R², and that goes to 0. So f″ = 0 everywhere, and **f = c₀ + c₁z**. A function cannot grow like $$\lvert z\rvert$$ to the power 1.5. It must take a whole number.

**Check.** (e) z itself obeys the bound, and z² does not ✓.

**Answer:** (a) f′ = 0 everywhere. (b) 1/p. (c) 1/p would be constant. (d) It is not bounded in the plane. (e) A polynomial of degree 1 at most.

</details>

**12.** Why dividing works. Take N places $$z_k$$ evenly on the ring with the radius 1. Replace the mean in the formula by the mean over these places:

$$F_N(a) = \frac1N\sum_k f(z_k)\,\frac{z_k}{z_k-a}$$

- (a) For $$\lvert a\rvert$$ < 1 write $$\frac{z}{z-a} = 1+\frac az+\frac{a^2}{z^2}+\dots$$. What comes out for f = 1?
- (b) What comes out for f = zᵐ, if m is less than N?
- (c) So what does one get by dividing the second by the first? For which functions is the divided formula *exact*?
- (d) How large is the factor for N = 12 and a = 0.9, and for a = ½?
- (e) What does the divided formula make of f = zᴺ? Why must it be wrong there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mean of $$z_k^{-j}$$ is 1 if j is a multiple of N, and 0 otherwise. So $$1+a^N+a^{2N}+\dots = $$ $$\frac{1}{1-a^N}$$.

(b) The mean of $$z_k^{m-j}$$ is 1 for j = m, m + N, m + 2N and so on. So $$a^m+a^{m+N}+\dots = \frac{a^m}{1-a^N}$$. *It is the right value aᵐ, times the same factor.*

(c) aᵐ, **exactly**. The factor is the same for all powers below N, so it is the same for every sum of them. **The divided formula is exact for all polynomials of degree less than N.**

(d) $$0.9^{12} = 0.282$$, so the factor is **1.39**. For a = ½ it is 1.00024.

(e) At all N places zᴺ is 1. It cannot be told from f = 1, so the divided formula says **1** in place of aᴺ. *No method can do better, for it knows only the twelve values.*

**Check.** (d) 1/(1 − 0.2824) = 1.3936 ✓. (With the real weights of Step 3 the factor for f = 1 is another one, 1.79. There the division takes away the false peak, too, but it is exact only for f = 1. For f = z and a = 0.9 it gives 0.947 in place of 0.9.)

**Answer:** (a) 1/(1 − aᴺ). (b) aᵐ/(1 − aᴺ). (c) aᵐ; for polynomials of degree less than N. (d) 1.39 and 1.00024. (e) It says 1.

</details>

**13.** Nobody gets further out. Let f have a slope in the disc $$\lvert z\rvert$$ < 1, let all its values lie in this disc as well, and let the middle stay where it is: f(0) = 0.

- (a) g(z) = f(z)/z has a nail at 0. Why does it hold nothing, and what is the natural value of g there?
- (b) How large is $$\lvert g\rvert$$ on the ring $$\lvert z\rvert$$ = r at most? And inside this ring?
- (c) Let r go to 1. What do you find for $$\lvert f(z)\rvert$$ and for $$\lvert f'(0)\rvert$$?
- (d) Suppose that $$\lvert f(z)\rvert$$ = $$\lvert z\rvert$$ at one place other than 0. What is f?
- (e) A map of the disc onto itself with a slope, one to one, keeps the middle fixed. Its way back is a map of the same kind. Which maps are possible?
- (f) A pilot looks at a round lake through a lens that keeps small shapes, keeps the shore a circle and keeps the middle in the middle. What can the lens have done?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Near 0 the quotient f(z)/z = (f(z) − f(0))/z comes near to f′(0). It stays bounded, so the nail holds nothing, and the natural value is **g(0) = f′(0)**.

(b) On the ring $$\lvert f\rvert$$ < 1 and $$\lvert z\rvert$$ = r, so $$\lvert g\rvert$$ < **1/r**. By the maximum principle the same holds inside.

(c) $$\lvert g(z)\rvert$$ ≤ 1/r for *every* r between $$\lvert z\rvert$$ and 1. So $$\lvert g\rvert$$ ≤ 1: **$$\lvert f(z)\rvert$$ ≤ $$\lvert z\rvert$$ and $$\lvert f'(0)\rvert$$ ≤ 1**. Every place comes nearer to the middle, or keeps its distance.

(d) Then $$\lvert g\rvert$$ = 1 at a place inside. On every ring round this place the value there is the mean of g, and all these arrows are at most 1 long. A mean of such arrows has the length 1 only if all of them are the same arrow. So g is constant on these rings, and from there, ring by ring, everywhere. So **f(z) = cz with $$\lvert c\rvert$$ = 1**, a turn.

(e) By (c) the map brings nothing further out, and its way back does not either. So $$\lvert f(z)\rvert$$ = $$\lvert z\rvert$$, and by (d) it is **a turn**. Nothing else.

(f) It has turned the picture, and nothing more. *If you know where the middle goes and in which direction the picture is turned, you know the whole map.*

**Check.** f = z² obeys (c): $$\lvert z\rvert^2$$ ≤ $$\lvert z\rvert$$ ✓. And f′(0) = 0.

**Answer:** (a) It is bounded; f′(0). (b) 1/r. (c) $$\lvert f(z)\rvert$$ ≤ $$\lvert z\rvert$$, $$\lvert f'(0)\rvert$$ ≤ 1. (d) A turn. (e) Only turns. (f) A turn.

</details>

## In a paper

Albert Gu, Karan Goel and Christopher Ré, "Efficiently Modeling Long Sequences with Structured State Spaces", International Conference on Learning Representations, 2022, arXiv 2111.00396. The model is known as S4.

**The task.** A program reads something long, one number after the other: a recording, a text, a picture row by row. At the end it shall say what it was. For this it needs a memory. Here the memory is a list x of N numbers. With every new number u it is updated and gives an answer y:

$$x \leftarrow Ax+Bu,\qquad y = Cx$$

A is a table, B and C are lists. *How strongly does a number that came j steps ago still count today?* It has gone through B once, through A j times and through C once. So

$$K_j = CA^jB$$

To learn, the program needs *all* these K, up to j = L − 1, again and again. The hardest test in the paper, called Path-X, has L = 16,384: pictures of 128 by 128 points in which one has to say whether two marks are joined by a line. Whoever multiplies by A step by step needs N² multiplications for each step. In the paper N is 64, and that makes 67 million, for a single memory.

**The idea.** Do not calculate the numbers. Calculate *a function on a ring* that knows them. Take the K as the coefficients of a polynomial:

$$\hat K(z) = K_0+K_1z+\dots+K_{L-1}z^{L-1}$$

By this lesson its values on the ring $$\lvert z\rvert$$ = 1 know everything, and L places on the ring are enough, for the degree is below L. And the values are easy to get. The powers of A form a geometric series, and it can be added up. In the words of the paper, this "turns powers of A into a single inverse of A". If A is only one number a, then

$$\hat K(z) = CB\cdot\frac{1-a^Lz^L}{1-az}$$

*And at the L places $$z^L$$ is 1.* So the numerator is a fixed number, and only 1/(1 − az) has to be calculated. With N numbers on the diagonal of A and zeros elsewhere one gets N such fractions, each with its own nail. (The A of the paper is not of this kind. The authors bring it into the form "diagonal plus a table of rank 1", and a known identity then needs four such sums in place of one.) It is the fraction of Cauchy's formula, and so the authors call their table of all 1/(ω − λ) a *Cauchy kernel*. A memory that fades has $$\lvert a\rvert$$ < 1. So its nail 1/a lies outside the ring, and the formula holds.

{% include figure.html name="cf-memory" caption="Left, eight places on the ring and the nail of a fading memory outside it. Right, what comes out: how strongly the last eight inputs still count." %}

**Count along.** Take a = ½, C = B = 1 and L = 4. The four places are 1, i, −1 and −i, and the numerator is 1 − 1/16 = 15/16.

| z | value on the ring |
| --- | --- |
| 1 | 1.875 |
| i | 0.75 + 0.375i |
| −1 | 0.625 |
| −i | 0.75 − 0.375i |

$$K_0$$ is the mean: (1.875 + 0.75 + 0.625 + 0.75)/4 = 4/4 = **1** ✓.

**Work it.** Find $$K_1$$ from the same four values. Then somebody forgets the numerator and calculates only with 1/(1 − az). What comes out for $$K_0$$ and $$K_1$$, and how bad is that for a = 0.999 and L = 1,000?

<details class="check" markdown="1">
<summary>Solution</summary>

$$K_1$$ is the mean of $$\hat K(z)/z$$:

$$\begin{aligned} &1.875+(0.75+0.375i)(-i) \\[4pt] &\quad-0.625+(0.75-0.375i)(i) \\[4pt] &= 1.875+0.375-0.625+0.375 = 2 \end{aligned}$$

Divided by 4: **0.5** ✓.

Without the numerator every value is 16/15 times too large. One finds **1.067** and **0.533**. This is no accident. 1/(1 − az) is the polynomial that never ends, and four places cannot tell $$K_0$$ from $$K_4$$, $$K_8$$ and so on: 1 + 1/16 + 1/256 + … = 16/15. *The tail bites the head* (lesson 17.6).

For a = 0.999 and L = 1,000 the factor is 1/(1 − 0.368) = **1.58**. A memory that has not faded after L steps must be cut off, or it counts the past more than once.

**Check.** 0.999 to the power 1,000 is nearly 1/e = 0.368 ✓.

**Answer:** 0.5. Then 1.067 and 0.533, and for the slow memory 58 per cent too much.

</details>

**What came out.** In place of N²L steps the method needs about N + L, up to factors with logarithms. In the authors' Table 2 a learning step with memories of 512 numbers takes 4.75 milliseconds in place of 140.7, and it needs 33.5 megabytes in place of 13,140. And Path-X, on which all earlier models had only guessed, was solved. Models of this family have been used for long texts and sounds ever since.

**Read closely.** Three things.

*Two signs.* Lemma C.2 says at which places the function has to be calculated: at $$e^{-2\pi ik/L}$$, and then the inverse Fourier transform gives the K. The sketch of the method, Algorithm 1 on page 6, takes $$e^{+2\pi ik/L}$$ and then the same inverse transform. Only one can be right. Try it with the four values above. If the ring is walked the wrong way round, the values at i and −i change places, and out come 1, 0.125, 0.25, 0.5. *The older an input is, the more it would count.* The lemma is right, and the sketch has the wrong sign. A program that is written after the sketch does not crash. It only learns badly, and nobody knows why.

*A nail on the road.* Lemma C.3 gives the values as $$\tfrac{2}{1+z}$$ times a bracket, "for any root of unity" z. But if L is even, −1 is one of them, and there one would divide by 0. Is the lemma wrong? The bracket becomes 0 at the same place, and the product comes near to a finite number. *It is a nail that holds nothing.* A reader may pass over it. A program may not, it needs a special case for this one place.

*Which number is it?* On page 2 the text says that the model achieves "88% accuracy" on Path-X, and on page 9 that it is "averaging 80.48%" over the six tests. Table 4 shows 96.35 and 86.09. Appendix D.5 solves the riddle: "Since the first version of this paper, several experiments have been updated". The table is new, and the sentences are old. *If you cite a number, say from which version.*

**Four things for a reader.**

- If a paper needs a list of numbers, look whether it calculates a *function* instead, and reads the list off from its values on a ring. It is one of the great tricks of the trade.
- Sketches of methods are written last and checked least. If a sketch and a lemma differ, calculate the smallest example that can tell them apart. Four places were enough here.
- "Stably" in Lemma C.2 is an important word. On the ring with the radius 1 each K is a plain mean of the values, so it is never less exact than they are. The way over the eigenvectors of A was not open: by Lemma 3.2 their table has entries up to $$2^{4N/3}$$, for N = 64 a number with 26 digits. A computer has 16.
- Every formula with a fraction has places at which it cannot be calculated. Make a list of them before you program it.

## In code

Optional. Nothing later depends on it.

`inside` gives both means of Example 3, `slope` is the ring of Problem 10.

```python
"""What twelve thermometers on the rim know about the inside."""
import cmath
import math

READINGS = [26, 25, 22, 20, 18, 17, 17, 18, 18, 19, 22, 24]


def ring(n, r=1.0):
    """n places, evenly on the circle with the radius r."""
    return [r * cmath.exp(2j * math.pi * k / n) for k in range(n)]


def inside(readings, a):
    """The temperature at a: the plain weighted mean, and the divided one."""
    places = ring(len(readings))
    weights = [(1 - abs(a) ** 2) / abs(z - a) ** 2 for z in places]
    total = sum(w * t for w, t in zip(weights, readings))
    return total / len(readings), total / sum(weights)


def slope(f, m, r, n):
    """The m-th slope of f at 0, from n places on the ring with the radius r."""
    return math.factorial(m) * sum(f(z) / z**m for z in ring(n, r)) / n


if __name__ == "__main__":
    print("from the door to the oven")
    print("   place    plain  divided")
    for a in (-0.95, -0.7, -0.5, 0, 0.25, 0.5, 0.7, 0.85, 0.95):
        plain, divided = inside(READINGS, a)
        flag = "" if 17 <= plain <= 26 else "   impossible"
        print(f"{a:8.2f} {plain:8.1f} {divided:8.1f}{flag}")

    def f(z):
        return 1 / (2 - z)

    print("\nfourth slope of 1/(2 - z) at 0, should be 0.75")
    for h in (0.1, 0.01, 0.001, 0.0001):
        top = f(2 * h) - 4 * f(h) + 6 * f(0) - 4 * f(-h) + f(-2 * h)
        print(f"  differences, h = {h:<7} {top / h**4:14.8f}")
    for n in (8, 16, 32, 64):
        print(f"  ring r = 1, {n:2} places    {slope(f, 4, 1, n).real:14.8f}")
    for r in (1.9, 2.1):
        print(f"  ring r = {r}, 999 places {slope(f, 4, r, 999).real:14.8f}")
```

It prints:

```text
from the door to the oven
   place    plain  divided
   -0.95     57.1     17.0   impossible
   -0.70     18.4     17.9
   -0.50     18.6     18.6
    0.00     20.5     20.5
    0.25     21.6     21.6
    0.50     22.9     22.9
    0.70     24.8     24.1
    0.85     33.6     25.3   impossible
    0.95     86.8     25.9   impossible

fourth slope of 1/(2 - z) at 0, should be 0.75
  differences, h = 0.1         0.75947444
  differences, h = 0.01        0.75009376
  differences, h = 0.001       0.75039974
  differences, h = 0.0001      0.00000000
  ring r = 1,  8 places        0.75294118
  ring r = 1, 16 places        0.75001144
  ring r = 1, 32 places        0.75000000
  ring r = 1, 64 places        0.75000000
  ring r = 1.9, 999 places     0.75000000
  ring r = 2.1, 999 places     0.00000000
```

Look at the first table from the middle outwards. The two columns agree up to half-way, and then the plain one runs away. Close to the oven it claims 86.8 degrees.

In the second table the differences get better, then worse, and then the computer sees nothing any more: at h = 0.0001 all five values cancel completely. The ring just gets better. The last two lines show the nail at 2. A ring with r = 1.9 is still right. With r = 2.1 the nail is inside, and it takes everything away.

**Your turn.** Write the calculation of the paper for a memory with one number a: values on the ring, then the way back. Try both signs, and look at the order of the results.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def kernel(a, length, sign):
    """How strongly the last inputs still count: 1, a, a^2, ... from a ring."""
    places = [cmath.exp(sign * 2j * math.pi * k / length) for k in range(length)]
    values = [(1 - a**length) / (1 - a * z) for z in places]
    back = [cmath.exp(2j * math.pi * j / length) for j in range(length)]
    return [
        (sum(v * back[j * k % length] for k, v in enumerate(values)) / length).real
        for j in range(length)
    ]


for sign in (-1, 1):
    print(f"sign {sign:+}:", *(f"{v:.3f}" for v in kernel(0.5, 8, sign)))
k = kernel(0.98, 400, -1)
print("largest error, 400 steps:", f"{max(abs(v - 0.98**j) for j, v in enumerate(k)):.0e}")
```

```text
sign -1: 1.000 0.500 0.250 0.125 0.063 0.031 0.016 0.008
sign +1: 1.000 0.008 0.016 0.031 0.063 0.125 0.250 0.500
largest error, 400 steps: 2e-15
```

With the minus sign the memory fades, as it must. With the plus sign the first number is still right, and all others stand in the reverse order. With 400 steps the error is as small as the rounding of the computer, although each number is a sum of 400 values: a mean forgives.

(For short lists one would simply multiply. With a fast Fourier transform for the way back the ring wins for long ones.)

</details>
