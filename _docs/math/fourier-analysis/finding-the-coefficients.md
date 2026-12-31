---
title: "Finding the Coefficients"
description: "A shaft measures 40.00 millimetres in every direction, and it does not go into a hole of 40.05. Twelve readings of a gauge look like nonsense, until you multiply them by a wave and take the mean. Then one number after the other falls out: how far the shaft stood beside the middle, how oval it is, and that it has three lobes that no caliper can see. In this lesson you learn to take any curve apart into its waves. You learn why the others do not disturb, why each number is the best one possible, how to go on when only half of a curve is given, and why no heat gets lost, which settles the sum 1 + ¼ + 1/9 + … for good. Then you calculate how a tilted lake swings back, which errors a V-shaped block cannot feel, why a city's bicycles seem to change their habits, and how a garage door sees its own lamp in bright sunlight. The paper explains why neural networks learn slow waves first, and what helps."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/fourier-analysis/building-a-function-from-waves/
  - /math/trigonometry/angle-sums/
  - /math/integral-calculus/integration-by-parts/
  - /math/linear-algebra/orthogonality-and-least-squares/
next:
  - /math/fourier-analysis/the-complex-form/
---

## The problem

Sascha repairs old motorcycles. A new shaft is needed, 40.00 millimetres thick. It has to slide into a hole of 40.05 millimetres. A workshop grinds it, and Sascha checks it with a caliper. 40.00. Turn it a little: 40.00. Twenty directions, and each time the caliper says 40.00.

Then Sascha takes the shaft to the motorcycle, and it does not go in.

{% include figure.html name="cf-shaft" caption="The shaft from the end. The lobes are drawn about forty times too large. The caliper sees the same width in every direction, but the hole must have room for all three lobes at once." %}

How can that be? The shaft has the same *width* everywhere, but it is not round. It has three soft lobes. Where one side has a lobe, the opposite side is flat, and the caliper sees only both sides together. This is no rare trick. The British coins of 20 and 50 pence have seven sides, and they are made so on purpose: a machine measures the same width, however they fall.

To see the lobes one has to look at one side alone. Sascha puts the shaft on a plate that turns, and lets a gauge touch it from the side. The gauge says how far out the surface is, in thousandths of a millimetre. One reading every 30 degrees gives this:

| angle | reading | angle | reading |
| --- | --- | --- | --- |
| 0° | 63 | 180° | −49 |
| 30° | 43 | 210° | −29 |
| 60° | −31 | 240° | 40 |
| 90° | −39 | 270° | 45 |
| 120° | 8 | 300° | −1 |
| 150° | −1 | 330° | 11 |

{% include figure.html name="cf-readings" caption="The twelve readings. Two hills are high, one is low. What does that mean?" %}

It looks like nonsense. But several things are mixed here. Perhaps the shaft is not round. Perhaps it only stood a little beside the middle of the plate. Perhaps both. So the questions are:

- Which errors are in these twelve numbers, and how large is each?
- Which of them are errors of the *shaft*, and which one did Sascha make when putting it down?
- Which machine made the error, so that it does not happen again?

In the [last lesson](/math/fourier-analysis/building-a-function-from-waves/) you put a curve together out of waves. Now you go the other way. *Here is the curve. Which waves are in it?*

## Building the idea

### Step 1: Every fault is a wave

Think of a perfectly round shaft in the middle of the plate. The gauge always says the same. Now change one thing after the other.

**It is a little too thick.** Then all readings are higher by the same amount. That is a constant, or if you like a wave with n = 0 swings.

**It stands beside the middle.** Then one side comes nearer to the gauge and the opposite side goes away. In one turn the reading goes up once and down once. That is a wave with n = 1. (For a small shift it is a pure wave, as you can check with lesson 6.14.) Look at what this means. *The wave with n = 1 says nothing about the shaft.* It says where somebody has put it.

**It is oval.** Two hills in one turn, so n = 2. Three lobes give n = 3, five lobes n = 5.

{% include figure.html name="cf-lobes" caption="Each kind of error is one wave around the circle. The dashed circle is the shaft as it should be." %}

Now you also see why the caliper was blind. It adds the readings of two opposite places. Half a turn further, a wave with an odd n has just the other sign (that was the second of the three looks in Step 5 of the last lesson). What one side has too much, the other has too little. *A caliper cannot see any odd wave, however large it is.* It sees only n = 0, 2, 4 and so on.

So the task is clear. The twelve numbers are a sum of waves, and we want each one alone.

### Step 2: Multiply, and take the mean

Here is the trick. Do you want to know how much of cos 3θ is inside? Then multiply each reading by cos 3θ, at its own angle, and take the mean.

For n = 3 that is easy, because at our twelve angles cos 3θ is only 1, 0, −1, 0, and so on. Six readings drop out, and every second one of the others changes its sign:

{% include figure.html name="cf-multiply" caption="Above the readings, in the middle the test wave, below their products. The dashed line is the mean of the products." %}

Look at the lower row. Wherever the test wave is 1, the reading is high. Wherever it is −1, the reading is low, and the product is positive again. *All bars point up. The readings swing in step with the test wave.* If they did not, some bars would go up and others down, and they would cancel. The sum of the products is 192, so the mean is 16.

Do the same with sin 3θ, which is 0, 1, 0, −1 and so on. That gives 43 + 39 − 1 + 29 + 45 − 11 = 144, and the mean is 12.

In a moment you will see that the mean has to be *doubled*. So inside the readings there is 32 cos 3θ + 24 sin 3θ. By lesson 6.11 the two together are one wave with the size $$\sqrt{32^2 + 24^2} = 40$$. So the shaft has three lobes that are 0.04 millimetres high. The circle that fits around them has a diameter of 40.08, and the hole has 40.05. That is why it sticks.

And the other waves? For n = 1 the test wave takes the values 1, 0.866, 0.5, 0, −0.5 and so on. That is a little more work, but the same. Here are all results, each time twice the mean:

| n | with cos nθ | with sin nθ | size |
| --- | --- | --- | --- |
| 1 | 24.1 | −17.9 | 30 |
| 2 | 2.0 | 0.9 | 2 |
| 3 | 32.0 | 24.0 | 40 |
| 4 | 0.0 | 0.3 | 0 |
| 5 | −0.1 | −0.1 | 0 |

{% include figure.html name="cf-result" caption="The nonsense, taken apart. One wave is large because the shaft is bad, and one because it stood in the wrong place." %}

And n = 0? The mean of the twelve readings is 5. That would be a shaft which is a little too thick, *if* somebody had first set the gauge to 0 with a perfect one. Nobody has. So the 5 only says where the zero of the gauge happens to be, and for the thickness one asks the caliper.

Now everything has a name. The shaft stood 0.03 millimetres beside the middle of the plate. This is Sascha's own doing, and it does not matter. The shaft is not oval. *It has three lobes, and nothing else.*

Such a list points at the machine. If something thin is held by three jaws while it is turned, the jaws press it in, and it springs back with three lobes. If it is squeezed between two jaws, it gets oval. And machines that grind a shaft without holding it in its middle are known for lobes in odd numbers. So Sascha knows whom to call, and what to say.

### Step 3: Why the others stay away

There were at least two strong waves in the readings. When we asked for n = 3, why did the wave with n = 1 not disturb?

Because of one line from lesson 6.8. The product of two waves is again a sum of two waves:

$$\begin{aligned} \cos m\theta\,\cos n\theta = \tfrac12&\cos\,(m - n)\theta \\[4pt] + \tfrac12&\cos\,(m + n)\theta \end{aligned}$$

Now take the mean over a full turn. A wave that makes a whole number of swings has the mean 0. So for m = 1 and n = 3, both parts on the right are waves, with 2 and with 4 swings, and the mean is 0. *Nothing of the wave n = 1 is left.*

There is only one way out of it. If m and n are *equal*, then the first part is cos 0, and that is no wave. It is 1. So the mean is ½.

{% include figure.html name="cf-cancel" caption="A wave times itself is nowhere negative, and its mean is ½. A wave times another one has as much below the line as above." %}

The same line for two sines has a minus sign between its parts, and for a sine and a cosine there are two sines on the right. So here is everything that can happen, for n and m from 1 on:

| product | mean, if m = n | mean, if m ≠ n |
| --- | --- | --- |
| cos mθ · cos nθ | ½ | 0 |
| sin mθ · sin nθ | ½ | 0 |
| sin mθ · cos nθ | 0 | 0 |

That explains the doubling too. If there are 32 cos 3θ inside, the mean of the product is 32 · ½ = 16. *We get half of what we want, so we take it twice.*

You have met this before, under another name. Multiply two lists place by place and add: that is the dot product of lesson 12.2. When it is 0, the two stand at a right angle. *Waves with different n stand at right angles to each other.* And to find out how much of a direction is in an arrow, you take the shadow on it. That is what we have just done, with waves in the place of directions. The word for "at right angles" is **orthogonal**.

(Do twelve readings behave like a full turn? They do, as long as m + n is less than 12. Twelve arrows that are evenly spread around a circle add up to zero, which is lesson 7.6. Problem 13 shows what happens beyond.)

### Step 4: From twelve readings to a curve

A curve has no twelve numbers. It has a height everywhere. Then the mean is an integral divided by the length (lesson 10.12). The length of a full turn is 2π, and we need twice the mean:

$$\begin{aligned} a_n &= \frac1\pi\int_0^{2\pi} f(x)\,\cos nx\,dx \\[10pt] b_n &= \frac1\pi\int_0^{2\pi} f(x)\,\sin nx\,dx \end{aligned}$$

These are the **Fourier coefficients** of f. Do not learn the 1/π. Say it in words: *multiply by the wave, take the mean, double it.*

What about n = 0? The "wave" cos 0 is 1 everywhere, and the mean of 1 · 1 is not ½ but 1. So here nothing would have to be doubled. If you use the formula all the same, you get a number a₀ that is twice the mean of f. That is why the series begins with a₀/2:

$$\begin{aligned} f(x) = \frac{a_0}2 &+ a_1\cos x + a_2\cos 2x + \dots \\[4pt] &+ b_1\sin x + b_2\sin 2x + \dots \end{aligned}$$

One formula for all n, and one half in front as the price. The mean of f is a₀/2, not a₀.

Two remarks. The integral may begin anywhere, at −π or at 1.7, if only it covers one whole period. And if the period is not 2π but T, then the same sentence gives

$$a_n = \frac2T\int_0^T f(t)\,\cos\frac{2\pi n t}{T}\,dt$$

and the same with the sine for $$b_n$$.

Now test it. In the last lesson the recipe for the square wave fell from the sky. From 0 to π the wave is 1, and from π to 2π it is −1. There the sine is negative as well for odd n, so both halves give the same:

$$\begin{aligned} b_n &= \frac2\pi\int_0^{\pi}\sin nx\,dx = \frac2\pi\cdot\frac{1 - \cos n\pi}{n} \end{aligned}$$

For odd n the bracket is 2, and $$b_n = \tfrac{4}{n\pi}$$. For even n it is 0. (And for even n the two halves of the period take each other away, so that $$b_n$$ is 0 in any case.) Here is the 4/π, here are the odd numbers, here is the 1/n. *One line, and nothing has fallen from the sky.*

{% include viz.html type="function-plot" family="tuner" caption="Above, a curve and a test wave. Below, their product. The number says what you get when you take the mean of the product and double it." %}

*Try it:* take the shaft and set n to 3. Now move the start of the test wave slowly. The result gets larger and smaller. It is largest, 40, at 37°, and there most of the product lies above the line. Then set n to 2, and move the start again. The result never gets larger than 2.2, wherever you start.

### Step 5: Look first, then integrate

An integral costs time. Often a look at the shape saves half of it, or all.

**The mirror at zero.** If f turns upside down in the mirror at x = 0, every $$a_n$$ is 0. If it looks the same on both sides, every $$b_n$$ is 0. And for the ones that are left, it is enough to integrate over half of the period and to double:

$$b_n = \frac2\pi\int_0^{\pi} f(x)\,\sin nx\,dx$$

**You may choose where zero is.** A time has no natural beginning. Put x = 0 into the middle of the shape if that makes it even. Afterwards you can move it back.

**A block.** This one comes up again and again. Something is switched on for a part of each period, for the share d, and it is off for the rest. Put 0 into the middle of the "on". Then the block has the height 1 from −πd to πd, and

$$a_n = \frac1\pi\int_{-\pi d}^{\pi d}\cos nx\,dx = \frac{2\sin(n\pi d)}{n\pi}$$

The mean is simply d. Look at the sine above. It is 0 whenever n · d is a whole number. *A block that is on for a third of the time has no third wave, no sixth, no ninth.*

**Straight pieces.** Integrate by parts, as in lesson 10.6. The integral of the wave brings 1/n, and the derivative of f is a constant on each piece. So only the jumps and the corners count, and you can nearly read off the result.

### Step 6: When only half of the curve is given

A string is 65 centimetres long. A bar is 20 centimetres long, a lake 73 kilometres. None of them repeats. You know a curve from 0 to L, and that is all. How can it be a sum of waves?

You may continue it as you like, because outside there is nothing that could contradict you. There are three natural ways.

{% include figure.html name="cf-half" caption="A slanted line is given on one piece only. Three ways to continue it, and what each needs." %}

One can simply *repeat* the piece. Then the period is L, and as a rule both sines and cosines are needed. In the *odd* continuation the curve goes on upside down, and only sines are left. In the *even* one it goes on as in a mirror, and only cosines are left. In these two the period is 2L, so the waves are sin(nπx/L) and cos(nπx/L), and with the half period of Step 5

$$b_n = \frac2L\int_0^L f(x)\,\sin\frac{n\pi x}{L}\,dx$$

or the same with cosines. You have used this once already, for the roast and for the guitar string of lesson 15.10. Both were 0 at their ends.

Which one is right? Between 0 and L, *all three* give the same curve. So ask what the thing itself does at its ends. A string is held at both ends. Every sine is 0 there, so each one is a movement that the string can make. Take the sines. In a lake the water cannot flow through the shore, and the surface is level at the shore. Every cosine is level there. Take the cosines. *The ends of the thing choose the waves.*

If nothing chooses, take the one that is quickest. In the picture the mirror makes only a corner, and the other two make a jump. By the last lesson the cosines will fall like 1/n² and the others only like 1/n. Problem 10 is about the way in which most photos are stored, and it uses exactly this.

### Step 7: Each number is the best one

Let us be modest. You are allowed only *one* wave, c cos 3θ, and you want it to lie as close to the readings as possible. Which c is best? "Close" shall mean, as in lesson 12.13, that the mean of the squared error is as small as possible.

Multiply out. In the mean of (f − c cos 3θ)² there are three parts: the mean of f², then −2c times the mean of f · cos 3θ, which is −c · a₃, and c² times ½. Together

$$\text{mean of } f^2 \;-\; \tfrac12a_3^2 \;+\; \tfrac12(c - a_3)^2$$

Only the last part depends on c, and it is smallest for c = a₃. *The number that we found by taking a mean is also the best number that there is.*

Now allow a second wave. Its product with the first has the mean 0, so nothing in the calculation changes. There is just one more square of the same kind.

{% include figure.html name="cf-best" caption="The error, for different numbers in front of one wave. If you get another wave right or wrong, the curve moves up or down. Its lowest point stays where it was. (Here the wave starts at 37°, so its best number is the full 40.)" %}

That is worth a pause, because it is not usual. Fit a line through some points and then a parabola, and all numbers of the line have to be found anew. In lesson 12.13 a nurse missed *one* reading, and all three numbers changed. Here every number stands on its own. You can calculate a₇ first. You can stop after five waves and go on next year. *That is what a right angle gives you.*

And you get the error for nothing. If you use the waves up to N, what is left over is

$$\begin{aligned} &\text{mean of } f^2 \;-\; \frac{a_0^2}{4} \\[4pt] & - \tfrac12\left(a_1^2 + b_1^2\right) - \dots - \tfrac12\left(a_N^2 + b_N^2\right) \end{aligned}$$

A mean of squares is never negative. So the waves together can never contain *more* heat than the curve. (This is called **Bessel's inequality**.) Try it with the shaft. The mean of the squared readings is 1,279.5. The parts are 25 from the mean, 452.1 from n = 1, 2.4 from n = 2 and 800.0 from n = 3. That makes 1,279.5. There is no room for anything else.

### Step 8: Does any heat get lost?

Never more, that is clear now. But perhaps less? In the last lesson a kettle proved that 1 + ¼ + 1/9 + … is π²/6, *if no heat gets lost*. You added a hundred shares and got 0.998, and that is no proof.

It is a real question. Suppose somebody had forgotten the wave with n = 5. Then each coefficient would still be the best one, everything in Step 7 would still be true, and yet some heat would be missing for ever in every curve that needs n = 5. How do we know that nothing has been forgotten? That sines and cosines are *enough*?

They are enough. For every curve that one meets in practice, with jumps or without,

$$\begin{aligned} \text{mean of } f^2 = \frac{a_0^2}{4} &+ \tfrac12\left(a_1^2 + b_1^2\right) \\[4pt] &+ \tfrac12\left(a_2^2 + b_2^2\right) + \dots \end{aligned}$$

This is **Parseval's theorem**: *the heat of a curve is the sum of the heats of its waves.* The next section proves it with nothing but stairs. So the kettle was right, and the sum is π²/6.

And what about the curve itself? If f has only corners, the sum comes to f(x) at every single place. At a jump it chooses the middle, as you have seen. Problem 12 shows why. So a sum of waves really *is* the function, and a list of numbers is as good as the curve.

## Where the formula comes from

If f is a sum of waves, then Step 3 tells how to find the numbers. But is it one? So far we only have numbers, made from f by a formula. Now we show that their waves give f back, with no heat missing. The way goes from the simplest shape to all of them.

**The square loses nothing.** In the last lesson we had a bound. Away from the jumps the sum with N waves is nearly 1, and the error is at most some number divided by N. Close to the jumps, on a narrow strip, the bound is no help. But there the error is never larger than about 1, as the table of the horns shows. So the mean of the squared error has two parts: the narrow strips, which count little because they are narrow, and the rest, which gets small with N. First choose the strips so narrow that they hardly count. Then take N so large that the rest does not count either. So *in the end nothing is missing*, and

$$1 = \frac12\left(\frac4\pi\right)^2\left(1 + \frac19 + \frac1{25} + \dots\right)$$

is exact. As in the last lesson this gives 1 + ¼ + 1/9 + … = π²/6, and now it is proved.

**The saw loses nothing.** The slanted line (π − x)/2 from 0 to 2π has the waves sin nx/n, for all n. Its heat is

$$\frac1{2\pi}\int_0^{2\pi}\left(\frac{\pi - x}{2}\right)^2dx = \frac{\pi^2}{12}$$

And its waves together have ½(1 + ¼ + 1/9 + …), which is ½ · π²/6. *That is the same number.* So nothing is missing.

**A block is two saws.** Let one saw jump at a and another at b, and subtract. Both fall with the same slope, so the slopes cancel. What remains is level, with one step up at a and one step down at b.

{% include figure.html name="cf-saws" caption="Two saws, and their difference. Slope minus slope is level. Only the jumps are left." %}

If two curves lose nothing, their difference loses nothing either. (The root of the mean square behaves like a length, and by lesson 12.2 a sum of two arrows is never longer than both together. So two errors that go to 0 have a sum that goes to 0.) So every block is a sum of waves, with nothing missing. So is every staircase, because a staircase is made of blocks.

**Everything else is a staircase, nearly.** Take any curve that can be followed by steps, with an error as small as you like. That is every curve with finitely many jumps that is continuous in between.

{% include figure.html name="cf-stairs" caption="Twenty-four steps already follow the curve closely. For the jump they only need one high step." %}

Choose a staircase whose distance from f is less than ε. (Distance means the root of the mean squared error.) Its waves lose nothing, so with enough of them we come closer than ε to the staircase. Then we are closer than 2ε to f. These were the waves of the *staircase*. But by Step 7 the waves of f itself, with the same N, are the best for f. So they are at least as close. And ε was as small as you like. *So for f too nothing is lost.* That is Parseval's theorem.

**Who found it.** The formula with the integral is older than Fourier. Leonhard Euler wrote it down for cosines in 1777, just as in Step 3, by multiplying and integrating. It was printed only in 1798, long after his death. But Euler did not believe that *every* curve can be written like this. This claim came from Fourier in 1807, and some of the best mathematicians of his time did not believe it. The first real proof, for the sum at each place, was given by Peter Gustav Lejeune Dirichlet in 1829.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Multiply by the wave, take the mean, double it. Why double? A wave times itself has the mean ½. Why do the others vanish? A product of two different waves is two waves, and waves have the mean 0. Why a₀/2? The constant 1 times itself has the mean 1, so nothing had to be doubled. Which number is best? The same one, because the error is a parabola around it. Is anything lost? No: stairs are blocks, blocks are saws, and a saw has the heat π²/12 on both sides.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The wind has stopped

Lake Erie is long and shallow: 388 kilometres from Buffalo to Toledo, and on the average only 19 metres deep. When a storm blows along it for a day, it pushes the water to one end. The surface then stands like a slanted table. This evening it is 2 metres too high in Buffalo and 2 metres too low in Toledo, and evenly slanted in between.

Then the wind stops within a short time. The harbour of Buffalo is relieved. "The worst is over," somebody says. "Now the water runs off, and tomorrow it is all as usual." Is that true?

**Asked.** What does the level in Buffalo do in the next hours? When is it normal again, and does it stay there?

**Plan.** From the lake of the mixed practice of Stage 16 we know how water swings between two shores. The pure forms are cos(nπx/L), and the n-th one needs the n-th part of the time of the first. So take the slanted start apart into these cosines (Step 6), let each one swing in its own time, and add them again.

{% include figure.html name="cf-lake" caption="Above, the lake when the wind stops, and the first of its waves. Below, what comes out for the harbour of Buffalo." %}

**Work.** *The start.* Measure x from Buffalo. The height is h(x) = 2(1 − 2x/L). It is 0 on the average, so there is no constant. For the others, integrate by parts. At both ends the sine is 0, so only the part with the slope −4/L is left:

$$\begin{aligned} a_n &= \frac2L\int_0^L h(x)\cos\frac{n\pi x}{L}\,dx \\[10pt] &= \frac2L\cdot\frac4L\cdot\frac{L}{n\pi}\int_0^L\sin\frac{n\pi x}{L}\,dx \\[10pt] &= \frac{8}{n^2\pi^2}\,(1 - \cos n\pi) \end{aligned}$$

For even n that is 0, and for odd n it is 16/(n²π²): 1.621 metres for n = 1, 0.180 metres for n = 3, 0.065 metres for n = 5.

*How much is in the first?* The mean of h² is 4/3. The first wave has ½ · 1.621² = 1.314 of it. That is 98.6 per cent. The curve in the figure shows it: *a slanted lake is very nearly one single wave.*

*The times.* A long wave runs with the speed $$\sqrt{gd} = \sqrt{9.81 \cdot 19} = 13.65$$ metres a second. The first wave needs as long as there and back, 776,000/13.65 = 56,800 seconds or 15.8 hours. The third needs 5.3 hours, the fifth 3.2.

*The harbour.* In Buffalo, at x = 0, all cosines of the place are 1. So the level there is

$$\begin{aligned} \frac{16}{\pi^2}\Big(&\cos\omega t + \frac{\cos 3\omega t}{9} \\[10pt] &+ \frac{\cos 5\omega t}{25} + \dots\Big) \end{aligned}$$

with ω = 2π/15.8 hours. Now look closely. *We know this sum.* It is the same as the one for the slanted line, only with time in the place of the way. So it must also be a slanted line. The level falls evenly from +2 to −2 metres while ωt goes from 0 to π, in 7.9 hours. That is half a metre each hour. Then it turns and rises evenly.

**Close.** After four hours the level in Buffalo is normal. But it does not stay there. Another four hours later it is 2 *metres below* normal, and ships lie on the ground. Then it comes back. "The worst is over" was wrong: the lake has two bad moments for the harbour, and the second one comes in the calm.

Test the sum at t = 0: it must give 2. The bracket is 1 + 1/9 + 1/25 + …, and you know from the kettle that this is π²/8. And 16/π² · π²/8 = 2 ✓. In the middle of the lake every odd cosine is 0, so there the level never moves at all.

What does the model leave out? The real lake is deeper in the east, so its waves do not have times like 1 : ⅓ : ⅕, and the corners of the zigzag get lost. Its first wave takes about 14 hours and not 15.8. And friction eats the fast waves first. After a day, one round swing is left.

### Example 2: Your move. A block that feels the lobes

A caliper cannot see three lobes. Is there a simple tool that can? Workshops have one: a heavy block with a groove in the form of a V. The shaft lies in the groove, a gauge touches it from above, and one turns the shaft slowly by hand. No turning plate is needed, and nothing has to be in the middle.

{% include figure.html name="cf-vblock" caption="A shaft with three lobes in the groove, in two positions. The arrow is the gauge." %}

Both walls are inclined by 45°. So the shaft touches them at two places, each 45° beside the lowest point. Let h be how much too thick the shaft is at some place, in thousandths of a millimetre.

**Asked.** Which waves does this tool see, how strongly, and to which is it blind?

**Plan.** As always: ask what the tool does with *one* wave.

- (a) As a warm-up: a shaft has the wave h = A cos nθ. By which factor does a caliper multiply it?
- (b) Suppose the shaft is too thick by h₁ at one contact and by h₂ at the other. How much higher does its middle lie in the groove?
- (c) Put a wave A cos n(θ − φ) into the block, where φ says how far the shaft has been turned. Show that the gauge swings with the size F · A, where F = 1 + (−1)ⁿ · √2 · cos(45° · n).
- (d) Make a table for n = 1 to 9. Why must F be 0 for n = 1?
- (e) The gauge above Sascha's shaft swings by 80 to each side of the mean. What follows? And what does it say about a shaft with seven lobes?

<details class="check" markdown="1">
<summary>Part (a): the caliper as a filter</summary>

It adds two opposite places: A cos nθ + A cos(nθ + n · 180°). For an even n both are equal, for an odd n they cancel.

**Answer:** By 2 for even n, by 0 for odd n.

</details>

<details class="check" markdown="1">
<summary>Part (b): up along two slopes</summary>

Suppose both are too thick by h. Then the middle must be further away from each wall by h, *measured at a right angle to the wall*. The wall is inclined by 45°. Going straight up by s takes you away from it only by s · cos 45°. So s = h/cos 45° = 1.414 h.

If only one side is too thick, the middle moves up and sideways at once. By symmetry each side brings one half of the height. And the way sideways? The gauge hardly feels it. It touches the shaft at the top, where the surface is level, and a tiny step to the side does not change the height there.

**Answer:** (h₁ + h₂)/(2 cos 45°) = 0.707 (h₁ + h₂).

</details>

<details class="check" markdown="1">
<summary>Part (c): three places at once</summary>

The gauge sees two things: how high the middle lies, and how thick the shaft is on top. The top is at 90°, the contacts are at 270° − 45° and 270° + 45°. Count all angles from the top. Then the wave is A cos nψ at the top, where ψ says how the shaft is turned, and at the contacts it is A cos n(ψ + 180° ± 45°).

Add the two contacts with lesson 6.8. That gives 2A cos n(ψ + 180°) · cos(45° · n), and moving on by n · 180° brings the sign (−1)ⁿ. So the gauge shows

$$\begin{aligned} & A\cos n\psi \\ & + 0.707 \cdot 2A\,(-1)^n\cos(45^\circ n)\,\cos n\psi \end{aligned}$$

**Answer:** That is F · A cos nψ with F = 1 + (−1)ⁿ √2 cos(45° n). The wave stays a wave, it only gets another size.

</details>

<details class="check" markdown="1">
<summary>Part (d): the table</summary>

| n | cos(45° n) | F |
| --- | --- | --- |
| 1 | 0.707 | 0 |
| 2 | 0 | 1 |
| 3 | −0.707 | 2 |
| 4 | −1 | −0.41 |
| 5 | −0.707 | 2 |
| 6 | 0 | 1 |
| 7 | 0.707 | 0 |
| 8 | 1 | 2.41 |
| 9 | 0.707 | 0 |

n = 1 is a shaft that is moved to the side. But in the groove it cannot be moved. The walls hold it. So a good tool of this kind *must* give 0 there. That was the advantage: nobody has to find the middle.

**Answer:** See the table. F is 0 for n = 1, 7 and 9.

</details>

<details class="check" markdown="1">
<summary>Part (e): what one may conclude</summary>

For three lobes F = 2, so 80 on the gauge means lobes of 40. That agrees with the turning plate. But it only agrees *if one knows that there are three*. While the shaft makes one turn, the gauge goes up and down three times, and that one can count.

A shaft with seven lobes does not move the gauge at all. Nor does it move a caliper, because 7 is odd. *Two different tools say "perfect", and the shaft is not round.*

**Close.** Would another groove be better? With 60° between the walls (here it is 90°), F is 3 for three, six and nine lobes, but 0 for all other numbers up to ten. So this one does not see the seven lobes either. With 120° it is different: there F is 2 for seven lobes, but nearly 0 for six. No usual block sees everything, and so workshops keep more than one. The code at the end looks for an angle that sees everything from two to ten lobes, and there is one. But its factor is different for each number of lobes, so one still has to count. That is the general lesson of this example: *a tool multiplies each wave by a number of its own. Where this number is 0, it is blind, and it does not tell you so.*

**Answer:** Three lobes of 0.04 millimetres. Seven lobes stay invisible.

</details>

### Example 3: Off the usual path. The cyclists who changed their habits

On a bridge there is a counter for bicycles. The city wants to know how much the traffic depends on the day of the week. So an office does what you have learned. For the month of May it multiplies the count of each day by a wave with a period of seven days, takes the mean and doubles it, once with the cosine and once with the sine. Then it calculates the size of the wave.

This year the result is 265. Two years later it is 103. "The weekly rhythm has broken down," says the report. "People no longer ride to work. The cycle path can be given up."

But in both years there were exactly 900 cyclists on every weekday, and 550 on every Saturday and Sunday.

**Asked.** Where does the difference come from? What is the right number?

**The wrong turn.** "A month is a month. We took the mean over all 31 days, both times in the same way."

**What went wrong.** A wave has the mean 0 only over *whole* swings. Thirty-one days are four weeks and three days.

{% include figure.html name="cf-bridge" caption="The month two years later. It begins on a Friday. After four full weeks three days are left over." %}

In the four weeks everything is in order. But with the last three days, the mean of the cyclists does not cancel any more. Of the 800 cyclists who come on an average day, something is left in the result: the three arrows for three days in a row add up to 1 + 2 cos(360°/7) = 2.25, and 2 · 800 · 2.25/31 = 116. *This has nothing to do with the week.* It points in a direction that depends only on the weekday with which the month begins. In one year May begins on a Wednesday, and the 116 helps the true wave. Two years later it begins on a Friday, and works against it.

**How to notice.** Send something through the calculation for which you know the answer. Take 800 cyclists on every single day. There is no weekly rhythm at all, so 0 must come out. The office's method gives 116. *Whoever tests a method with "nothing" sees at once what it invents.*

**The right way.** Take 28 days. Then the result is 180 in both years. (Is it possible to use all the days? Subtract the mean first. Then the constant can do no harm any more, and one gets 171 and 189. That is much better and still not right, because now the three days are weekdays or a weekend. Quite right is a fit by least squares, as in lesson 12.13. That one does not need right angles.)

**Close.** 180 is 2/7 · 350 · 2 cos(180°/7), two missing blocks of 350 next to each other ✓. The cycle path stays. The sentence to remember is short: *take the mean over whole swings.* It holds for the wave that you look for, and also for everything else that is strong. The strongest thing is usually the constant, and it is easily forgotten, because it does not look like a wave.

## What people get wrong

1. **Taking a₀ for the mean.** The mean is a₀/2. *How to notice:* compare with the picture. A curve between 0 and 1 cannot have the mean 1.2.
2. **Forgetting to double.** The mean of f · cos nx is only half of the coefficient. *How to notice:* test with f = cos nx itself. The result must be 1.
3. **A window that does not hold whole swings.** That was the bridge. *How to notice:* put in a constant. Everything except the mean must be 0.
4. **Dividing by zero without seeing it.** The formula for a block has n below the line, and n = 0 is not allowed in it. In an integral like that of sin x · cos nx there is an n − 1 below the line, and there it is n = 1. *How to notice:* before you use a formula "for all n", look for the n that makes a denominator 0. This one has to be calculated separately, usually in one line.
5. **Calling the wave n = 1 an error of the shaft.** It says where the shaft stood. *How to notice:* put it down once more, a little to the side. What changes belongs to you, and what stays belongs to the shaft.
6. **Trusting that "nothing found" means "nothing there".** Caliper and block are blind for some waves. *How to notice:* ask for the factor of the tool. The rockets of the space shuttle were put together from large steel tubes, and the roundness of their ends was tested only by measuring widths. It has been suggested that this played a part in the accident of the Challenger.
7. **Asking twelve readings for the wave with n = 9.** They answer, but the answer is about another wave. *How to notice:* more than half as many swings as readings is too much. Problem 13 shows it.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Find the coefficients by looking. No integral is needed.

- (a) f(x) = 5 + 3 cos x − 2 sin 4x. What do the formulas of Step 4 give for a₀, a₁, a₂, b₄?
- (b) cos² x
- (c) sin x · cos 3x
- (d) sin³ x. (Write it as sin x · sin² x.)
- (e) What is the mean of (2 + 3 cos x − 4 sin 2x)²?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f is already a sum of waves, and each formula picks out its own. a₀ = 10, because a₀/2 has to be 5. a₁ = 3, a₂ = 0, b₄ = −2.

(b) By lesson 6.8, cos² x = ½ + ½ cos 2x. So a₀ = 1 and a₂ = ½.

(c) sin x · cos 3x = ½ sin 4x − ½ sin 2x. So b₄ = ½ and b₂ = −½.

(d) sin² x = ½ − ½ cos 2x. So sin³ x = ½ sin x − ½ sin x cos 2x, and sin x cos 2x = ½ sin 3x − ½ sin x. Together ¾ sin x − ¼ sin 3x.

(e) By Parseval, each part alone: 4 + 9/2 + 16/2 = 16.5. All products of different parts have the mean 0.

**Check.** (d) At 90°: sin³ is 1, and ¾ · 1 − ¼ · (−1) = 1 ✓.

**Answer:** (a) 10, 3, 0, −2. (b) ½ + ½ cos 2x. (c) ½ sin 4x − ½ sin 2x. (d) ¾ sin x − ¼ sin 3x. (e) 16.5.

</details>

**2.** Let f(x) = x between −π and π, and repeat it from there on.

- (a) What does the curve look like? Which coefficients are 0 without any calculation?
- (b) Find the others.
- (c) Test your series at x = π/2.
- (d) What does the series give at x = π, and what does Parseval say here?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A saw that rises and jumps down by 2π at π. It turns upside down in the mirror at 0. So all $$a_n$$ are 0, the mean included.

(b) Take the half from 0 to π and double. By parts:

$$\begin{aligned} b_n &= \frac2\pi\int_0^\pi x\sin nx\,dx \\[10pt] &= \frac2\pi\left(-\frac{\pi\cos n\pi}{n} + 0\right) = -\frac{2\cos n\pi}{n} \end{aligned}$$

(What is left after the bracket is an integral of cos nx over half a period, and that is 0.) So the sizes are 2, −1, ⅔, −½, and so on.

(c) At π/2 the even sines are 0. What remains is 2(1 − ⅓ + ⅕ − …) = 2 · π/4 = π/2 ✓.

(d) At π all sines are 0, so the series gives 0. That is the middle between π and −π, as at every jump. The mean of x² is π²/3. The heats of the waves are ½ · 4/n² = 2/n². So π²/3 = 2(1 + ¼ + 1/9 + …), which is once more the sum π²/6.

**Check.** The jump is 2π, twice as high as that of the saw (π − x)/2 with the sizes 1/n. And our sizes are 2/n ✓.

**Answer:** (a) A saw, only sines. (b) −2 cos(nπ)/n. (c) π/2. (d) 0; the sum is π²/6.

</details>

**3.** In a mountain village a pump fills the water tank. Every hour it runs for 12 minutes and delivers 5 litres a second. Then it rests.

- (a) What is the mean flow?
- (b) Put the zero of time into the middle of the "on". Find the sizes of the waves for n = 1 to 5.
- (c) Which wave is missing, and why?
- (d) What share of the mean square belongs to the mean, and what to the waves with n = 1 and 2?
- (e) The pump shall run so that the *second* wave is missing. How long in each hour?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The share is d = 12/60 = 0.2. So 5 · 0.2 = 1 litre a second.

(b) The formula of the block, times 5: $$a_n = 10\sin(0.2\,n\pi)/(n\pi)$$. That gives 1.87, 1.51, 1.01, 0.47 and 0.

(c) n = 5. The pump runs for a fifth of the time, and in this fifth the wave makes exactly one whole swing.

(d) The mean square is 25 · 0.2 = 5. The mean has 1² = 1 of it, 20 per cent. The first wave has ½ · 1.87² = 1.75, 35 per cent, and the second ½ · 1.51² = 1.14, 23 per cent.

(e) sin 2πd = 0 needs d = ½. So 30 minutes.

**Check.** In the middle of the "on" the sum should be 5. The first five parts give 1 + 1.87 + 1.51 + 1.01 + 0.47 = 5.86. That is a sum with few waves near the top of a narrow block, so a little too high is no surprise. The next ones (n = 6 to 9) are negative ✓.

**Answer:** (a) 1 litre a second. (b) 1.87, 1.51, 1.01, 0.47, 0. (c) n = 5. (d) 20, 35 and 23 per cent. (e) 30 minutes.

</details>

**4.** Lesson 6.4 described the length of the day in Berlin with one single wave, 12.24 + 4.59 sin θ hours. Here θ is 0 on 21 March and goes round once a year. It was up to 23 minutes wrong. This is what is left over, the almanac minus the model, in minutes, from March to February:

| Mar | Apr | May | Jun | Jul | Aug |
| --- | --- | --- | --- | --- | --- |
| 1 | −13 | −9 | 0 | −7 | −8 |

| Sep | Oct | Nov | Dec | Jan | Feb |
| --- | --- | --- | --- | --- | --- |
| 9 | 23 | 14 | 0 | 9 | 14 |

Take the months as steps of 30°.

- (a) How large is the mean of the rest?
- (b) Find the wave with n = 3 by hand. The test waves are 1, 0, −1, 0, … and 0, 1, 0, −1, …
- (c) Find b₁. The sines are 0, 0.5, 0.866, 1, 0.866, 0.5, 0, and then the same with a minus sign.
- (d) What does it mean that there is a rest with n = 1 at all? The model already had such a wave.
- (e) The mean, n = 1 and n = 3 together leave only 2 minutes, on the average. Why is n = 2 so small, and why is it not 0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sum is 33, so the mean is 2.75 minutes.

(b) With the cosine only every second month counts: 1 + 9 − 7 − 9 + 14 − 9 = −1. Divided by 12 and doubled, −0.2. With the sine: −13 − 0 − 8 − 23 + 0 − 14 = −58, so b₃ = −58/6 = −9.7. The wave with three swings a year has nearly 10 minutes.

(c) The months with 0.5 give −13 − 8 − 23 − 14 = −58, times 0.5 is −29. Those with 0.866 give −9 − 7 − 14 − 9 = −39, times 0.866 is −33.8. The months with 1 give 0 − 0. Together −62.8, and divided by 6 that is −10.5 minutes.

(d) The model took its size 4.59 from the longest and the shortest day alone. *But the top of a curve is not the size of its first wave.* The best first wave is smaller, 4.59 hours minus 10.5 minutes, so 4.42. At the top the third wave adds the rest.

(e) Half a year later the Sun stands as far south as it stood north before. So the second half of the year is almost the first half upside down, and by Step 5 of the last lesson there are only odd waves. Not quite, because the Earth does not move evenly on its way.

**Check.** At the top, θ = 90°, the two repairs are −10.5 · 1 − 9.7 · (−1) = −0.8. They nearly cancel, and the model was right there: 0 in June ✓.

**Answer:** (a) 2.75. (b) −9.7 sin 3θ. (c) −10.5. (d) A maximum is not a coefficient. (e) The second half of the year is nearly the first half upside down.

</details>

**5.** A curve is given only from 0 to π: f(x) = x(π − x).

- (a) Continue it so that only sines are left, and find $$b_n$$.
- (b) Put x = π/2 into your series. Which sum do you get?
- (c) Continue it so that only cosines are left. Find a₀ and $$a_n$$.
- (d) Put x = 0 into this one.
- (e) One of the two fades like 1/n³, the other like 1/n². Explain it with the pictures.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Integrate by parts twice. The first bracket is 0, because f is 0 at both ends. The second is 0, because sin is 0 there. The second derivative of f is −2, so

$$\begin{aligned} b_n &= \frac2\pi\cdot\frac{1}{n^2}\int_0^\pi 2\sin nx\,dx \\[10pt] &= \frac{4(1 - \cos n\pi)}{\pi n^3} \end{aligned}$$

For odd n that is 8/(πn³), for even n it is 0.

(b) f(π/2) = π²/4. The sines are 1, −1, 1, … So 1 − 1/27 + 1/125 − … = π²/4 · π/8 = π³/32, which is 0.969.

(c) a₀/2 is the mean, π²/6. For the others, the first bracket is 0 again. After the second integration it is the slope that counts, π at the left end and −π at the right one: $$a_n = -\tfrac{2}{n^2}(1 + \cos n\pi)$$. For even n that is −4/n², for odd n it is 0.

(d) 0 = π²/6 − 4(¼ + 1/16 + 1/36 + …) = π²/6 − (1 + ¼ + 1/9 + …). *There it is once more, and this time without any heat.* One only needs that the series gives f(0).

(e) In the mirror two hills meet at 0 and make a sharp corner, so 1/n². Upside down, the curve comes up out of the valley with the slope π and goes on into the hill with the slope π. There is no corner. Only the bend jumps, from +2 to −2, so 1/n³.

**Check.** (b) 1 − 0.0370 + 0.0080 − 0.0029 = 0.968 ✓.

**Answer:** (a) 8/(πn³) for odd n. (b) π³/32. (c) a₀ = π²/3, and −4/n² for even n. (d) The sum of 1/n² is π²/6. (e) Corner against change of bend.

</details>

### In the wild

**6.** An automatic garage door must not close on a child. A lamp on one side sends a beam to an eye on the other side. If the beam is broken, the door stops. But the sun shines into the eye as well, a thousand times as strong. And the lamps in the garage flicker 100 times a second. How can the eye find its own lamp in all this?

Its own lamp blinks, 1,000 times a second. This is what arrives, in volts:

$$\begin{aligned} & 2 + 0.5\sin\,(2\pi \cdot 100\,t) \\ & + 0.002\sin\,(2\pi \cdot 1000\,t) \end{aligned}$$

{% include figure.html name="cf-barrier" caption="What the eye gives in 10 milliseconds. Its own light is in the upper curve too, but far too small to be seen. Below it is drawn 400 times larger." %}

- (a) The electronics multiply by sin(2π · 1000 t) and take the mean over 10 milliseconds. What does each of the three parts give?
- (b) What comes out when a hand is in the beam?
- (c) A cheap clock makes the time 10.25 milliseconds instead of 10. Calculate what the sun gives now. Compare it with the signal of its own lamp. What will the door do?
- (d) How could one build it so that a clock which is a little wrong does no harm?
- (e) The neighbour's door has the same device, but blinks 1,050 times a second. Does 10 milliseconds suffice to keep them apart? How long must one listen?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A small wave in a large mixture, and one knows its frequency exactly. So multiply by it and take the mean.

(a) In 10 milliseconds the test wave makes 10 swings. The sun, a constant, gives 0. The flicker makes one swing. Its product with the test wave has 9 and 11 swings, so again 0. Its own light gives 0.002 · ½ = 0.001 volts.

(b) 0. The difference between 0.001 and 0 is all that the door needs, and *nothing in it depends on the sun.*

(c) The ten whole swings still give 0. The last quarter of a swing does not. The integral of 2 sin(2πt/1 ms) over a quarter of a swing is 2/(2π) = 0.318, in volts times milliseconds, and divided by 10.25 that is **0.031 volts**. This is 31 times the signal of its own lamp. The door believes that the beam is there, even when somebody stands in it. *A constant that is a thousand times as strong needs a window that is exactly right.*

(d) Do not measure 10 milliseconds. *Count ten blinks of its own lamp.* If the clock is wrong, then lamp and window are wrong together, and the window always holds ten whole swings of the test wave. The sun gives exactly 0 again. In addition, a simple part in the circuit can take away everything slow before the multiplying begins, the constant and most of the flicker.

(e) The product of 1,000 and 1,050 has parts with 50 and 2,050 swings a second. In 10 milliseconds the slow one makes only half a swing, and half a swing has no mean 0, unless it happens to begin at the right moment. In 20 milliseconds it makes a whole one. *To tell two frequencies apart one must listen for one divided by their difference.*

**Check.** (e) For the flicker of the lamps: 1,000 − 100 = 900 swings a second, so 9 in 10 milliseconds ✓.

**Answer:** (a) 0, 0 and 0.001 volts. (b) 0. (c) 0.031 volts; the door closes on the hand. (d) Count blinks, not milliseconds. (e) No, 20 milliseconds.

</details>

**7.** A sundial shows the true Sun. In some months it is a quarter of an hour wrong. Here is its error, twelve times a year at equal distances, beginning on 1 January. Minus means that the sundial is slow.

| 1 Jan | 31 Jan | 2 Mar | 2 Apr | 2 May | 2 Jun |
| --- | --- | --- | --- | --- | --- |
| −3.5 | −13.4 | −12.5 | −3.9 | 3.0 | 2.0 |

| 2 Jul | 2 Aug | 1 Sep | 1 Oct | 1 Nov | 1 Dec |
| --- | --- | --- | --- | --- | --- |
| −4.0 | −6.1 | 0.5 | 11.4 | 16.5 | 10.0 |

Taken apart, these are, with θ = 0 on 1 January:

$$\begin{aligned} & 0.2\cos\theta - 7.65\sin\theta \\ & - 3.75\cos 2\theta - 9.09\sin 2\theta \end{aligned}$$

- (a) Test the formula for 1 January and 1 November (θ = 300°).
- (b) How large are the two waves? The mean of the twelve squares is 77.7. How much of it is left for all other waves together?
- (c) On which days is the first wave 0, and on which the second? Two things are known about the Earth. Its way around the Sun is slightly oval, and it is nearest to the Sun at the beginning of January. And its axis is tilted, which shows most clearly in the dates of 20 March, 21 June, 22 September and 21 December. Which wave belongs to which cause?
- (d) Astronomers calculate for a planet: the oval gives a wave of 458 · e minutes, where e is the eccentricity (lesson 5.12), and the tilt ε gives one of 229 · tan²(ε/2) minutes. For the Earth, e = 0.0167 and ε = 23.4°. Do they fit?
- (e) Mars has e = 0.0934 and ε = 25.2°. What would the error of a sundial look like there?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two causes with different numbers of swings a year. So each coefficient has its own culprit.

{% include figure.html name="cf-sundial" caption="The error in minutes, as the sum of one wave a year and one with two swings a year." %}

(a) θ = 0: 0.2 − 3.75 = −3.55 ✓ (−3.5). θ = 300°: cos θ = 0.5 and sin θ = −0.866, cos 2θ = −0.5 and sin 2θ = −0.866. So 0.1 + 6.62 + 1.88 + 7.87 = 16.5 ✓.

(b) $$\sqrt{0.2^2 + 7.65^2} = 7.65$$ and $$\sqrt{3.75^2 + 9.09^2} = 9.83$$ minutes. The twelve squares have the mean 77.7, and the two waves have 29.3 + 48.3 = 77.6. So next to nothing is left. (The table was calculated with the usual formula for two waves. The true curve has a few small ones more.)

(c) The first is nearly −7.65 sin θ, so it is 0 at the beginning of January and of July. That is where the Earth is nearest and farthest. So **n = 1 is the oval**. The second is 0 when tan 2θ = −3.75/9.09, which gives 2θ = −22.4° + 180° = 157.6° and then every 180°. So θ = 78.8°, 168.8°, 258.8° and 348.8°. In days after 1 January that is 80, 171, 263 and 354: about 21 March, 21 June, 20 September and 20 December. **n = 2 is the tilt.** It has two swings because summer and winter are tilted equally far, only to different sides.

(d) 458 · 0.0167 = 7.65 ✓. tan 11.7° = 0.2071, squared 0.0429, times 229 gives 9.82 ✓. *Two causes in the sky, and twelve readings in a garden separate them.*

(e) The oval gives 42.8 minutes, the tilt 229 · 0.04996 = 11.4. On Mars the oval rules: one big wave a year, with a small double one on it.

**Check.** (b) Both together can reach at most 7.65 + 9.83 = 17.5 minutes. The largest value in the table is 16.5 ✓.

**Answer:** (a) It fits. (b) 7.65 and 9.83 minutes, and next to nothing else. (c) n = 1 the oval way, n = 2 the tilt. (d) Yes. (e) 43 minutes once a year, 11 twice.

</details>

**8.** An old bus stands at the stop. Its engine idles, and the outside mirror shakes so much that the driver sees nothing in it. While the bus is moving, the mirror is quiet.

The engine has four cylinders. At 600 turns a minute it fires 20 times a second. Each firing is a short push that lasts for a fifth of the time between two firings. The mirror on its arm has the natural frequency 40 hertz, and the quality Q = 25 (lesson 15.4).

- (a) The engine pushes 20 times a second, the mirror swings 40 times. Why does it react so strongly?
- (b) Let F be the strength of the push. Find the sizes of the waves n = 1 and 2, and what the mirror makes of them. Its gain is $$1/\sqrt{(1 - r^2)^2 + (r/Q)^2}$$ with r = frequency/40.
- (c) A mechanic turns the idling up to 700 turns a minute. What changes?
- (d) With which numbers of turns would the mirror get into trouble again?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A push that repeats is a sum of waves, and the mirror answers each of them alone. (Lesson 15.4 promised this.)

(a) The push has a wave with 20 hertz, but also one with 40. *This second one hits the mirror exactly in its own pace.*

(b) The push is a block with d = 0.2. So a₁ = 2 sin(36°)/π · F = 0.374 F, and a₂ = 2 sin(72°)/(2π) · F = 0.303 F. The gains: for n = 1, r = ½, so 1/√(0.75² + 0.02²) = 1.33. For n = 2, r = 1, and the gain is Q = 25. So the mirror answers with 0.50 and with **7.6** (in units of what a steady push F would do). It shakes with 40 hertz, not with 20.

(c) Now the waves have 23.3 and 46.7 hertz. The first: r = 0.583, gain 1.51, answer 0.57. The second: r = 1.167, gain 2.75, answer 0.83. The large shaking has become nine times smaller, by a sixth more turns.

(d) Whenever n times the firing frequency is 40 hertz. The firing frequency is the number of turns divided by 30. So 1,200, 600, 400 and 300 turns for n = 1 to 4. For n = 5 it would be 240, but a block that lasts a fifth has no fifth wave.

**Check.** At 1,200 turns the first wave itself meets the mirror, with 0.3742 · 25 = 9.4. A driver who speeds up passes this quickly ✓.

**Answer:** (a) The second wave of the push has 40 hertz. (b) 0.50 and 7.6. (c) 0.57 and 0.83. (d) 1,200, 600, 400, 300.

</details>

**9.** The charger of a laptop does not take the current evenly. It takes it only for a moment, when the voltage is near its top. The voltage of the socket is 325 sin x volts. The current is 0 most of the time. Only within 30° around the top it is I₀ cos 3(x − 90°), and around the bottom the same with a minus sign.

{% include figure.html name="cf-charger" caption="The voltage, and the current of a simple charger." %}

- (a) Power is the mean of voltage times current. Suppose the current is a sum of waves. Which of them carry power?
- (b) Find b₁. (Use y = x − 90°. Then sin x = cos y, and cos 3y · cos y is known from lesson 6.8.)
- (c) The charger takes 60 watts. How large is I₀?
- (d) The wires get warm from the mean of the *squared* current. How large is it here? How large would it be for a good device that takes the same 60 watts with a pure wave?
- (e) In an office building there are 400 such chargers. What should the electrician know?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The mean of a product, and one factor is a pure wave. So the other factor is asked only for this one wave.

(a) The voltage is a pure sin x. All other waves in the current stand at a right angle to it. *Only the first wave, b₁ sin x, carries power.* The rest flows to and fro and brings nothing.

(b) Both pulses give the same, so take one and double. With the angles in radians, the pulse goes from −π/6 to π/6:

$$\begin{aligned} b_1 &= \frac{2 I_0}{\pi}\int_{-\pi/6}^{\pi/6}\cos 3y\cos y\,dy \\[10pt] &= \frac{2 I_0}{\pi}\left(\frac{\sin 120^\circ}{4} + \frac{\sin 60^\circ}{2}\right) \end{aligned}$$

That is 0.6366 · 0.6495 · I₀ = 0.4135 I₀.

(c) The power is ½ · 325 · 0.4135 I₀ = 67.2 I₀. For 60 watts, I₀ = 0.893 amperes.

(d) In a pulse the mean of cos² is ½, and the pulses fill 120° of 360°. So the mean square is I₀²/6 = 0.133. The good device would need a wave with ½ · 325 · I = 60, so I = 0.369 amperes, with the mean square 0.068. *The wires get 1.95 times as warm for the same work.*

(e) A meter that counts only the watts says 400 · 60 = 24 kilowatts, and everything looks fine. But the wires carry a current like that of a load which is √1.95 = 1.4 times as large. The electrician has to choose the wires by the *current*. And there is the common wire back, from Problem 9 of the last lesson. If the chargers are spread evenly over three wires, their pulses do not cancel in it. They follow one another without a gap, and the mean square is three times that of one wire. So this wire has to carry 1.7 times as much current as each of the others. (In many countries, larger chargers must smooth their current for this reason.)

**Check.** The heat of the first wave alone is ½ · (0.4135 · 0.893)² = 0.068, the same as that of the good device ✓. The other half belongs to waves without any use.

**Answer:** (a) Only n = 1. (b) 0.4135 I₀. (c) 0.893 A. (d) 0.133 against 0.068. (e) Choose wires for 1.4 times the current.

</details>

**10.** A photo is stored in small squares of 8 by 8 points. Look at one row of such a square, and let the brightness rise evenly from 0 on the left to 1 on the right: f(x) = x for 0 ≤ x ≤ 1. The file may keep only *two* numbers. Which waves should it take?

- (a) First choice: repeat the row with the period 1. Which two numbers are the most useful, and how large is the error (root of the mean square)?
- (b) Second choice: continue it upside down, only sines. Keep b₁ and b₂.
- (c) Third choice: continue it as in a mirror, only cosines. Keep the mean and a₁. (You have done this calculation already, with a lake.)
- (d) What would you see at the edges of the squares with the second choice?
- (e) Now a row with an edge in the middle: 0 for the left half, 1 for the right half. How do the cosines fade? What does a photo with a dark letter on white paper look like if only few of them are kept?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Half a curve is given, and one may choose how it goes on.

(a) The period 1 makes a jump at each border. The mean is ½, and the first sine has the size 1/π. (The saw (π − x)/2 jumps by π and has a first wave of the size 1. This one jumps by only 1, so everything is divided by π. It rises where the other falls, and that changes only the sign.) The mean square around the mean is 1/12 = 0.0833. The wave takes away ½ · (1/π)² = 0.0507. What is left is 0.0327, and its root is **0.18**.

(b) $$b_n = \tfrac{2}{n\pi}$$ with changing signs, so 0.637 and −0.318. The mean of x² is ⅓. Left over: 0.3333 − 0.2026 − 0.0507 = 0.0800, root **0.28**.

(c) The slanted lake went from 2 to −2. This row goes from 0 to 1, so it is the mean ½ and a quarter of the lake, upside down: a₁ = −4/π² = −0.405. The wave takes 98.6 per cent of the 0.0833. Left over: 0.0012, root **0.035**. *Two numbers, and the error is five and eight times smaller than with the other two.*

{% include figure.html name="cf-row" caption="The row as a slanted line, with two numbers in cosines, and with three in sines." %}

(d) All sines are 0 at both ends. But the row is 1 at its right end. So every square would have a dark right edge, and the photo a pattern of squares.

(e) $$a_n = -\tfrac{2}{n\pi}\sin\tfrac{n\pi}{2}$$: −0.637, 0, 0.212, 0, −0.127. The edge is a jump, and a mirror at the border does not help against it. They fade like 1/n. If only few are kept, each edge gets horns: pale and dark ghosts beside the letter.

**Check.** (c) At x = 0 the two numbers give 0.5 − 0.405 = 0.095, at x = 1 they give 0.905. Close to 0 and 1 ✓.

**Answer:** (a) 0.18. (b) 0.28. (c) 0.035. (d) Dark edges. (e) Like 1/n; ghosts beside the letter. This is why JPEG photos are stored in cosines, and why text looks bad in them.

</details>

### Stretch

**11.** The tape measure. Let h(θ) be the distance from a point inside a round thing to the straight edge that touches it in the direction θ, as between the jaws of a caliper. If the direction turns by a small dθ, the outline moves on by the length (h + h″) dθ. (For a circle around the point, h is the radius and h″ = 0.)

- (a) Show that the length of the outline is 2π times the mean of h.
- (b) A thing has the same width w in every direction. How long is its outline? What does Sascha learn by laying a tape around the shaft?
- (c) The area is ½ ∫ h(h + h″) dθ. Calculate it for h = 20 + c cos 3θ. How much lighter is Sascha's shaft than a round one, with c = 0.04?
- (d) How large could c be? The length (h + h″) dθ must not get negative.
- (e) Let h be any sum of waves with the mean r. Show that the area is πr² minus something that is never negative. What do you know now about all closed outlines of the same length that are nowhere dented?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The length is the integral of h + h″ over a full turn. The integral of h″ is h′ at the end minus h′ at the beginning, and after a full turn that is 0. So the length is ∫ h dθ, which is 2π times the mean.

(b) The width is h(θ) + h(θ + 180°) = w. The mean of both is the same, so the mean of h is w/2, and **the length is πw**, exactly as for a circle. (This is Barbier's theorem.) The tape says 125.66 millimetres, for the lobed shaft and for a round one. *It learns nothing.*

(c) h″ = −9c cos 3θ, so h + h″ = 20 − 8c cos 3θ. In the product the mixed parts have the mean 0, and ½ · 2π · (400 − 8c² · ½) = 400π − 4πc². With c = 0.04 that is 1,256.64 minus 0.02 square millimetres. The shaft is lighter by 16 parts in a million. *The balance does not see it either.*

(d) 20 − 8c cos 3θ ≥ 0 for all θ needs c ≤ 2.5. So there are bodies whose surface goes in and out by 5 millimetres, and a caliper says 40.00 in every direction.

(e) For a wave with the size A and n swings, h″ is −n² times it. So h(h + h″) gives r² from the mean and −(n² − 1)A²/2 from each wave, on the average. The area is

$$\pi r^2 - \frac\pi2\sum_{n \ge 2}(n^2 - 1)\,A_n^2$$

For n = 1 the factor is 0: a circle that is only moved. For n ≥ 2 something is subtracted. The length is 2πr, whatever the waves are. So **among all such outlines of the same length the circle has the largest area.** Lesson 16.5 proved the same in quite another way.

**Check.** (e) with n = 3 and A = c: π/2 · 8c² = 4πc² ✓.

**Answer:** (b) πw; nothing. (c) 0.02 mm² less. (d) 2.5 mm. (e) The circle is the largest.

</details>

**12.** The sum at each single place. Parseval says that the waves of f leave no heat behind. But does the sum come to f(x) at *every* x? Let f be made of finitely many smooth pieces, and let s(x) = (π − x)/2 be the saw. From lesson 11.6 you know that its series gives s(x) between 0 and 2π, and 0 at the jump.

- (a) First let f have corners, but no jump. Integrate by parts to show that all coefficients are smaller than C/n², with some number C.
- (b) Why does the series then have a sum g(x) at every place, and why is g continuous?
- (c) g has the same coefficients as f. What does Parseval say about f − g? Conclude that g(x) = f(x) everywhere.
- (d) Now f jumps up by D at the place a. Show that f(x) − (D/π) · s(x − a) does not jump there.
- (e) Put it together: what does the series of f give at a place without a jump, and at a jump?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Without a jump the first bracket is 0, also over the border of the period. So $$\lvert a_n\rvert = \tfrac1{n\pi}\left\lvert\int f'\sin nx\,dx\right\rvert$$. On each smooth piece integrate once more. The brackets now contain the slopes at the ends of the pieces, and the last integral contains f″. All of that is finite, and there is one more n below. So C/n² with some C, for $$b_n$$ too.

(b) The sum of C/n² is finite. So the series is bounded by a convergent series that does not depend on x (lesson 11.3). The rest after N waves is smaller than 2C(1/(N+1)² + …), *at all places at once*. Each sum of N waves is continuous, and g is nowhere further away from it than this rest. So g cannot jump.

(c) Why does g have the coefficients of f? Multiply g by cos nx and take the mean. By (b) the rest after N waves is tiny at all places at once, so it changes this mean by next to nothing, and the N waves themselves give $$\tfrac12 a_n$$ by Step 3. The same holds for the sines. So the difference f − g has only zeros as coefficients. By Parseval, the mean of (f − g)² is 0. But f − g is continuous. If it were not 0 at some place, it would not be 0 in a small piece around it, and the mean would be positive. So **f = g everywhere**.

(d) The saw s(x − a) goes up by π at a: from −π/2 to π/2. Times D/π that is a step of D. Subtract it, and the step is gone.

(e) Do that for every jump. What remains has only corners, and by (c) its series gives it back everywhere. The saws give their own value back too, except at their jump, where they give 0. That is the middle between −π/2 and π/2. So: **without a jump the series gives f(x), and at a jump the middle of both sides.**

**Check.** The square wave jumps up at 0 and down at π. Two saws make it, and at both places the sum is 0, the middle of −1 and 1 ✓.

**Answer:** The sum is f(x) at every place without a jump, and the middle at a jump.

</details>

**13.** Fifteen lobes that look like three. A grinding machine with a loose bearing has left 15 fine waves around a shaft, h = 40 cos 15θ. Sascha does not know that, and takes twelve readings as before, one every 30°.

- (a) What does the gauge say at the twelve places? Which wave will Sascha find?
- (b) Which waves cos nθ have the same twelve readings as cos 3θ? And what does cos nθ look like for n = 9?
- (c) Up to which n can one trust twelve readings, and what must one know for that?
- (d) Sascha becomes suspicious. Would it help to take the same twelve readings again, more carefully? And 13 readings, evenly spread?
- (e) How many readings are needed to tell all waves up to n = 20 apart?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At the k-th place, θ = 30° · k, and 15 · 30° · k = 450° · k. That is a full turn and 90°, for each k. So cos 15θ = cos(90° · k) = cos 3θ, at *every* one of the twelve places. The readings are 40, 0, −40, 0 and so on. Sascha finds **three lobes of 40**, and nothing else.

{% include figure.html name="cf-fifteen" caption="The fast wave and the slow one meet exactly at the twelve places where the gauge reads." %}

(b) n · 30° · k and 3 · 30° · k may differ by full turns, 360° · k. So n = 3 + 12 = 15, then 27, and so on. The cosine also does not care about the sign, so −3 + 12 = 9 fits too, then 21. *The waves 3, 9, 15, 21, … are one and the same for twelve readings.* (For the sines, n = 9 gives the same with a minus sign.)

(c) The pairs are n and 12 − n. So one can tell apart only n = 0 to 5, and half of 6. And one must know that nothing faster is there.

(d) No. *The readings are not wrong.* They would be the same again. But with 13 readings, 15 = 2 + 13 looks like a wave with **two** swings, while real three lobes stay three. If the result changes when you change the number of readings, then something fast is there.

(e) n and N − n must not both be 20 or less. So N ≥ 41.

**Check.** (d) 15 · 360°/13 · k and 2 · 360°/13 · k differ by 360° · k ✓.

**Answer:** (a) Three lobes. (b) 9, 15, 21, 27, … (c) Up to n = 5, if nothing faster is there. (d) The same readings no, 13 yes. (e) 41.

</details>

## In a paper

Matthew Tancik, Pratul Srinivasan, Ben Mildenhall and six co-authors, "Fourier Features Let Networks Learn High Frequency Functions in Low Dimensional Domains", 2020, arXiv 2006.10739.

**The task.** A neural network can *be* a picture. You put in a place, two numbers, and it gives you the colour there. One trains it with the pixels of a photo. Such networks are small, and one can ask them for places between the pixels. But the pictures come out blurred, however long one trains. The authors say it like this: "a standard MLP fails to learn high frequencies both in theory and in practice". (An MLP is the simplest kind of network, layer after layer.) The question is why, and what helps.

**The idea.** Do not give the network the place v itself. Give it a list of waves of v:

$$\begin{aligned} \gamma(v) = \big(& a_1\cos 2\pi v,\ a_1\sin 2\pi v, \\ & a_2\cos 4\pi v,\ a_2\sin 4\pi v,\ \dots\big) \end{aligned}$$

This is equation (5) for a place with one number, with the frequencies 1, 2, 3 and so on. The numbers $$a_j$$ say how strongly each wave is offered. In the experiments they are chosen as $$a_j = 1/j^p$$, and the whole story hangs on the number p.

**Count along.** Take the smallest learner that there is, and no network at all: a weighted sum of the offered waves. It has one weight $$w_j$$ for each cosine, so its answer is the sum of $$w_j a_j\cos 2\pi jv$$. The right curve is the sum of $$c_j\cos 2\pi jv$$. All weights begin at 0. In each step, a weight is moved by η times the mean of (error · its wave), which is gradient descent as in lesson 13.9.

Look at that mean. *Multiply by a wave, take the mean:* it picks out of the error only the part with the same j. So the waves do not disturb each other in learning either. If $$e_j$$ is what is still missing of the wave j, then in one step

$$e_j \;\to\; e_j\left(1 - \tfrac12\,\eta\,a_j^2\right)$$

*Every wave learns with its own clock, and the clock is* $$a_j^2$$. Let p = 1 and η = 0.2. For j = 1 the factor is 0.9, and after 22 steps only a tenth is missing. For j = 3 one needs 206 steps, and for j = 10 it takes 2,301. *The curve comes out slow waves first, and fast ones very late.* This is the blur. For the network without waves the paper finds the same. There, too, numbers in the place of $$a_j^2$$ fall quickly, and nobody chose them.

**Work it.** Then why not offer all waves equally strongly, with p = 0? Then each one needs only 22 steps.

A picture does not show every place. It has pixels. Let there be only 8 training points, v = 0, ⅛, 2/8 and so on, and let the true curve be cos(2π · 3v). At these points cos(2π · 5v) has exactly the same values. (It is Problem 13 again: 3 + 5 = 8.) So the learner cannot know which of the two is meant. Both weights feel the same error, and both waves grow, each in the proportion of its $$a_j^2$$:

| p | wave 3 gets | wave 5 gets | error |
| --- | --- | --- | --- |
| 0 | ½ | ½ | 50 % |
| 1 | 0.735 | 0.265 | 14 % |
| 2 | 0.885 | 0.115 | 2.6 % |

The last column is the error *between* the points: its mean square, as a share of the mean square of the curve. For p = 0 half of wave 3 is missing, and half a wave 5 is there that should not be: (¼ + ¼)/2 divided by ½. *At the eight points everything is perfect, and in between half of the heat is wrong.*

So p has two jobs that fight each other. Small p: all waves are learned quickly, but the learner believes in fast waves that nobody has seen. Large p: it trusts the slow ones, as it should, but the fast ones that really exist come too late.

**What came out.** The authors train networks on 32 points of a random curve whose waves fade like 1/j. "The theoretical and experimental training loss improves monotonically with higher frequency kernels (d), but the test-set loss is lowest at p = 1". Do we get the same with our little sum? With 32 points, 64 offered waves and the same kind of curve, after 1,000 steps:

{% include figure.html name="cf-power" caption="The error of the little sum for different p, as a share of the heat of the curve. (η = 1, and all waves together are offered with the strength 1. For p below 1 the error at the points is practically 0.)" %}

The best is p = 1 here too, *and it is a calculation with squares and no network at all.* In real pictures the authors choose the frequencies by chance. For photos, the quality rises from 19.32 to 25.57 decibels, for pictures of text from 18.40 to 30.47. Ten decibels mean a tenth of the squared error. So the error becomes 4.2 times smaller, and for text 16 times. That is no surprise after Step 6 of the last lesson: letters have edges, and edges need fast waves.

**Read closely.** Three things.

1. The sentence about the test loss goes on: it "falls as the network starts to overfit (b)". A loss that falls is a good loss. So the word must be a slip. In the picture that belongs to it, *all* losses fall while the training goes on. What is meant is something else. With p = 0 the error at the training points ends about a hundred times smaller than with p = 1, and between the points it ends larger. This, and nothing that moves, is the overfitting.
2. Networks with a narrow offer "essentially never converge for high frequency components". The formula has no "never" in it. The factor 1 − ½ηa² is smaller than 1 for every wave that is offered at all. It only takes longer than anybody waits. This has a consequence: *the best p depends on how long you train.* Give our little sum ten times as many steps, and its best p moves from 1 to 1.5.
3. For the proof the network has to be endlessly wide, and the steps have to be tiny. In the appendix the authors say openly that "the theoretical approximation only holds when training the network using SGD, and in practice we train using the Adam optimizer". So the theory explains the simple experiments, and for the real pictures it is a guide. There the best width of the frequencies was found by trying, on pictures that were kept apart for it.

**Four things for a reader.**

- Equation (4) of the paper speaks of the eigenvectors of a matrix, and says that each one is learned at the speed of its eigenvalue. That is lesson 15.6. For evenly spaced points these eigenvectors *are* the waves. So "eigenvalues of the kernel" and "$$a_j^2$$" say the same thing here.
- One and the same list of numbers decides how quickly something is learned, and what is believed between the points. When a method has such a double role, do not expect that one can make both good.
- Look for the unit. Decibels hide a logarithm: +3 is half the squared error, +10 a tenth, and +0.2, as in the last column of their Table 1, is only 4 or 5 per cent.
- The same list of waves is given to language models, to tell them the place of a word (the [paper lab of Stage 6](/math/trigonometry/paper-lab/)). If you have understood this page, you know what can go wrong there as well.

## In code

Optional. Nothing later depends on it.

The program takes readings around a full turn apart, in just the way of Step 2. Then it lets a gauge measure a shaft with 15 lobes at different numbers of places.

```python
"""Take readings around a full turn apart into waves."""
import math


def part(values, n):
    """a and b of the wave with n swings: multiply, take the mean, double."""
    count = len(values)
    turn = [2 * math.pi * n * k / count for k in range(count)]
    a = 2 * sum(v * math.cos(t) for v, t in zip(values, turn)) / count
    b = 2 * sum(v * math.sin(t) for v, t in zip(values, turn)) / count
    return a, b


def size(values, n):
    return math.hypot(*part(values, n))


def left_over(values, last):
    """Root of the mean squared error with the waves up to n = last."""
    heat = sum(v * v for v in values) / len(values)
    heat -= (part(values, 0)[0] / 2) ** 2
    heat -= sum(size(values, n) ** 2 / 2 for n in range(1, last + 1))
    return math.sqrt(max(heat, 0))


def gauge(lobes, height, places):
    """What a gauge reads around a shaft, in whole thousandths."""
    return [round(height * math.cos(2 * math.pi * lobes * k / places))
            for k in range(places)]


SHAFT = [63, 43, -31, -39, 8, -1, -49, -29, 40, 45, -1, 11]

if __name__ == "__main__":
    print("n      cos      sin     size   left over")
    for n in range(1, 6):
        a, b = part(SHAFT, n)
        a, b = round(a, 1) + 0.0, round(b, 1) + 0.0
        print(f"{n} {a:8.1f} {b:8.1f} {size(SHAFT, n):8.1f}",
              f"{left_over(SHAFT, n):10.1f}")
    print()
    for places in (12, 13, 20, 40):
        values = gauge(15, 40, places)
        found = max(range(1, (places + 1) // 2), key=lambda n: size(values, n))
        print(f"15 lobes, {places} readings: the gauge says {found} lobes")
```

It prints:

```text
n      cos      sin     size   left over
1     24.1    -17.9     30.1       28.3
2      2.0      0.9      2.2       28.3
3     32.0     24.0     40.0        0.2
4      0.0      0.3      0.3        0.1
5     -0.1     -0.1      0.1        0.0

15 lobes, 12 readings: the gauge says 3 lobes
15 lobes, 13 readings: the gauge says 2 lobes
15 lobes, 20 readings: the gauge says 5 lobes
15 lobes, 40 readings: the gauge says 15 lobes
```

Read the last column of the first table from top to bottom. The wave with n = 2 changes nothing. After n = 3 nearly everything is explained, and the 0.2 that is left is the rounding of the readings to whole thousandths. In the second table, the gauge is asked four times about the same shaft and gives four answers. Only the last one is right, and it needs more than twice as many readings as there are lobes.

**Your turn.** Program the block with the groove from Example 2, for any angle between its walls. The height of the middle is (h₁ + h₂)/(2 sin(v/2)), if v is the whole angle of the groove. Which angle lets you see everything from two to ten lobes? And which pair of blocks is best, if one may always use the better one of the two?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def seen(n, groove):
    """The factor of a block whose walls stand `groove` degrees apart."""
    half = math.radians(groove / 2)
    lift = math.cos(n * (math.pi / 2 - half)) / math.sin(half)
    return 1 + (-1) ** n * lift


print("lobes " + "".join(f"{n:6d}" for n in range(1, 11)))
for groove in (60, 90, 120):
    line = "".join(f"{seen(n, groove) + 0.0:6.1f}" for n in range(1, 11))
    print(f"{groove:4d}° {line}".replace("-0.0", " 0.0"))


def worst(grooves, last=10):
    """The weakest factor for 2 to `last` lobes, with the best block."""
    return min(max(abs(seen(n, g)) for g in grooves)
               for n in range(2, last + 1))


angles = range(40, 151)
print("one block: ", max((round(worst([g]), 2), g) for g in angles))
pairs = [(g, h) for g in angles for h in angles if g < h]
print("two blocks:", max((round(worst(p), 2), p) for p in pairs))
```

It prints:

```text
lobes      1     2     3     4     5     6     7     8     9    10
  60°    0.0   0.0   3.0   0.0   0.0   3.0   0.0   0.0   3.0   0.0
  90°    0.0   1.0   2.0  -0.4   2.0   1.0   0.0   2.4   0.0   1.0
 120°    0.0   1.6   1.0   0.4   2.0  -0.2   2.0   0.4   1.0   1.6
one block:  (1.16, 41)
two blocks: (1.52, (43, 150))
```

A groove of 41° multiplies every number of lobes from 2 to 10 by at least 1.16. The usual angles 60°, 90° and 120° are so convenient *because* their numbers are simple, and for the same reason they have zeros. But look what the price is: the factor of the narrow groove is different for each number of lobes, and nobody has it in the head. With two blocks one gets 1.52, which is not much better. A simpler way is to add the caliper, which doubles every even wave. The caliper, a block with 90° and one with 120° together show each number of lobes up to 10 at least at its full size: where one is blind, another one sees.

</details>
