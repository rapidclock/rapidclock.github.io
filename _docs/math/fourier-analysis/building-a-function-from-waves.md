---
title: "Building a Function from Waves"
description: "Two boxes turn the 12 volts of a camper van into 230 volts. Both boil the kettle equally fast, but on the cheap one the fridge hums and its motor gets warm. The reason is that a box-shaped voltage is secretly a sum of waves, and a motor can use only one of them. In this lesson you build shapes out of plain waves by adding them up by hand. You learn what the number in front of each wave says, which waves a shape forbids, what a jump costs and why a horn stays beside it. Then you design a better box, find out where a hum comes from, see why a loud song gets louder when something is taken out of it, and learn why a small phone can play a deep bass. In the paper a great physicist corrects a careless error in public."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/trigonometry/adding-waves/
  - /math/complex-numbers/trigonometry-from-exponentials/
  - /math/series-and-approximation/infinite-series/
  - /math/integral-calculus/integration-by-parts/
next:
  - /math/fourier-analysis/finding-the-coefficients/
---

## The problem

Mika is building a home into an old van. There is a battery with 12 volts, and there is a small kitchen that wants 230 volts, as from a socket at home. A box in between does the change. The shop has two of them. One costs 45, the other 190. On both is printed: *230 V, 50 Hz*.

Mika buys the cheap one and tests it. The kettle boils in the same time as at home. The old lamp is as bright as ever. But the fridge hums loudly, and after an hour its motor is too warm to touch.

What is the difference? Mika borrows a device that draws the voltage.

{% include figure.html name="cw-boxes" caption="The voltage at home, and the voltage of the cheap box. Both repeat every 20 milliseconds, which is 50 times a second." %}

Now one sees how the cheap box does it. It is a switch. For 10 milliseconds it gives 230 volts in one direction, then for 10 milliseconds 230 volts in the other. Such a curve is called a **square wave**. It is easy to make, and that is why it is cheap.

The kettle does not care. By lesson 10.12 its heat depends on the mean of the *squared* voltage. For the box the square is always 230². For the wave from the wall it is 325²/2, on average, and that is also 230². So the water gets equally warm.

But the motor cares. The motor of a fridge is built for a *wave*. The magnetic field in it goes round 50 times a second, like a hand on a clock, and the wheel inside runs after it. So here are the questions.

- How much of the box-shaped voltage is a wave with 50 swings a second?
- What is the rest? It must be something, because the kettle turns it into heat.
- Can one build a box that is nearly as cheap and that a motor likes better?

The answer to the second question is one of the great surprises of mathematics. *The rest is also waves.* Nothing but waves, with 150, 250, 350 swings a second and so on. In this lesson you put them together. In the next one you learn how to find them in any curve that you like.

## Building the idea

### Step 1: Which waves may take part

A shape repeats after the time T. For Mika's box, T is 20 milliseconds. We want to build it by adding waves. Which waves can we use at all?

Only those which are also back at their beginning after 20 milliseconds. A wave with one swing in this time is allowed. So is one with two swings, with three, with any whole number. One with one and a half swings is not. It would begin the second period upside down, and the shape would not repeat.

{% include figure.html name="cw-fits" caption="One, two and three swings fit into the period, and everything begins again as before. With one and a half swings the curve would need a kink at the border of each period." %}

So the choice is much smaller than one might fear. There is a slowest wave, with one swing in a period, and its frequency is 1/T. Here that is 50 hertz. It is called the **fundamental**, and the frequency 1/T is the **fundamental frequency**. All others have two, three, four times this frequency. They are called **harmonics**, and musicians call them overtones. *Everything that repeats 50 times a second is made of 50, 100, 150, 200 hertz and so on. There is nothing in between.*

To write this without many letters, we measure the time as an angle x. One period is one full turn, from x = 0 to x = 2π. Then the waves are sin x, sin 2x, sin 3x and so on. The number n in sin nx says how many swings fit into a period.

### Step 2: Add a few and watch

Now a recipe. Where does it come from? Do not worry about that yet. First see that it works. Take only the odd numbers n, and make each wave as much weaker as it is faster:

$$\sin x + \frac{\sin 3x}{3} + \frac{\sin 5x}{5} + \frac{\sin 7x}{7} + \dots$$

Calculate it by hand at one place, at 90°. There sin x is 1. The next, sin 270°, is −1. Then comes sin 450°, which is again 1. So with one wave you have 1, with two 1 − ⅓ = 0.667, with three 0.667 + ⅕ = 0.867. The sum goes up and down, but less and less. Do the same at other places:

| Place | 1 wave | 2 | 3 | 10 | 50 |
| --- | --- | --- | --- | --- | --- |
| 10° | 0.174 | 0.340 | 0.494 | 0.918 | 0.782 |
| 45° | 0.707 | 0.943 | 0.801 | 0.820 | 0.792 |
| 90° | 1.000 | 0.667 | 0.867 | 0.760 | 0.780 |

Look at the last column. *The three heights are nearly equal.* We added round, soft hills, and out comes a flat top. Between 180° and 360° every one of these sines is the same as before, only with a minus sign. So there the sum is just as flat, but below the line.

{% include figure.html name="cw-adding" caption="The sum with 1, 2, 3 and 10 waves. The thin curve is the wave that came in last. It pushes down where the sum is too high, and lifts where the sum is too low." %}

The figure shows how it happens. One wave alone is too high in the middle and too low at the sides. The second wave, with n = 3, is negative exactly in the middle and positive exactly at the sides. It takes from the hill what is too much and puts it where something is missing. Now the top has a dent, and the third wave fills it. Each wave repairs what the ones before did wrong, but on a finer scale.

How high is the flat top? At 90° you know the sum. It is 1 − ⅓ + ⅕ − … and lesson 11.6 found what comes out: π/4, which is 0.785. So a square wave with the height 1 needs the factor 4/π = 1.273 in front:

$$\begin{aligned} f(x) = \frac{4}{\pi}\Big(&\sin x + \frac{\sin 3x}{3} \\[4pt] &+ \frac{\sin 5x}{5} + \frac{\sin 7x}{7} + \dots\Big) \end{aligned}$$

A sum like this, made of waves that all fit into one period, is called a **Fourier series**. The number in front of each wave is its **coefficient**.

{% include viz.html type="function-plot" family="choir" caption="A shape, and a sum of waves that comes nearer to it with every wave. The dashed curve is the shape. The thin curve is the wave that came in last." %}

*Try it:* take the square and go up from one wave to six, slowly. Watch the thin curve each time: where is it above the line, and what does the sum look like there one step before? Then take 30 waves and look at the highest point. Then change the shape to the triangle. How many waves do you need until you cannot see any difference?

### Step 3: What one number says

Mika's box gives 230 volts. So multiply everything by 230. The first wave has the size 1.273 · 230 = 293 volts, and it has 50 hertz. The wall socket would give 325 volts. *So the motor gets only 90 per cent of the wave that it needs.* The next wave has a third of 293, which is 98 volts, and 150 hertz. Then come 59 volts with 250 hertz, 42 volts with 350 hertz, and so on.

What do all these other waves do? In a kettle they give heat, like any voltage. In a motor they give heat too. But they do not help to turn the wheel, because they go round at the wrong speed. That is the warmth that Mika feels, and the hum is the sound that they make.

How much of the heat do they bring? Here is the second important fact, from lesson 10.4: *waves of different frequencies do not disturb each other's energy.* Each one heats as if it were alone. A wave with the size A has the mean square A²/2. So

$$\begin{aligned} \frac{293^2}{2} &= 42{,}925 & \frac{98^2}{2} &= 4{,}802 \\[4pt] \frac{59^2}{2} &= 1{,}741 & \frac{42^2}{2} &= 882 \end{aligned}$$

And the whole is 230² = 52,900. The first wave has 81 per cent of it, the second 9, the third 3 per cent.

{% include figure.html name="cw-bars" caption="The same box seen in two ways. On the left the sizes of its waves in volts, on the right their shares of the heat." %}

Such a picture, with the size of each wave at its frequency, is called a **spectrum**. Compare its two halves. The size of the wave at 150 hertz is a third of the first. Its heat is only a *ninth*, because one has to square. *A coefficient is a size and not a share. For the share, square it.* So 19 per cent of the heat belong to waves that a motor cannot use. There are endlessly many of them, but nearly half of this heat sits at 150 hertz.

Engineers put one number on this. Take the heat of all the wrong waves together, divide by the heat of the right one, and take the root. It is called the **harmonic distortion**. Here it is √(0.19/0.81) = 0.48, so 48 per cent. A good box stays below 3 per cent.

### Step 4: The kettle proves a theorem

Now something for the pure pleasure of it. The kettle has *one* heat. We have calculated it in two ways. Directly, for a square wave with the height 1, the mean square is 1. And wave by wave it is

$$\frac12\left(\frac4\pi\right)^2\left(1 + \frac19 + \frac1{25} + \frac1{49} + \dots\right)$$

Both must be equal, if no heat gets lost. So the bracket has to be π²/8. A sum of simple fractions, and there is a circle in it.

One more small step. Call S the sum over *all* numbers, 1 + ¼ + 1/9 + 1/16 + … In it the even places are ¼ + 1/16 + 1/36 + … and that is ¼ of S again. So the odd places are ¾ of S, and

$$\frac34\,S = \frac{\pi^2}{8} \qquad\text{so}\qquad S = \frac{\pi^2}{6}$$

You met this number in lesson 5.3 and again in lesson 8.5, and both times you were told that it has to wait. The mystery was: what have the squares of 1, 2, 3 and 4 to do with a circle? Now you see it. *They are the heats of waves, and the waves come from a circle.*

One honest word. "If no heat gets lost" is a real condition. Perhaps the waves together do not give the whole square wave, and a little heat stays outside, for ever. Add up the first ten shares, and you get 0.980. With a hundred you get 0.998. So it looks good, but it is no proof. The next lesson closes this gap.

### Step 5: What a shape forbids

In the square wave the even harmonics are missing, and there are no cosines. Is that an accident? No. One can *see* it, before any calculation.

{% include figure.html name="cw-mirror" caption="Three looks at a curve. The left half is the part before x = 0, or before the middle of the period. How is the other half made from it?" %}

**The mirror at zero.** Every sine turns upside down when you go to the left of zero: sin(−x) = −sin x. A cosine looks the same on both sides. So if a shape turns upside down in this mirror, it can contain no cosine, and if it stays the same, it can contain no sine. (In lesson 3.3 such functions were called odd and even.)

**The second half of the period.** Move half a period to the right, by π. Then sin x becomes −sin x, but sin 2x has made one full swing and is the same as before. In general an odd n changes the sign and an even n does not. So if the second half of a shape is the first half upside down, *only odd harmonics can be in it.* Nearly every machine that treats both directions alike makes such curves: electric boxes, motors, a bow that swings evenly to both sides.

**The mean.** Every wave has the mean 0. If your shape has another mean, then there is also a constant in the sum. It is a wave with zero swings, if you like.

Together this gives the most general form:

$$\begin{aligned} f(x) = \frac{a_0}{2} &+ a_1\cos x + a_2\cos 2x + \dots \\[4pt] &+ b_1\sin x + b_2\sin 2x + \dots \end{aligned}$$

Why does one write a₀/2 for the mean and not simply a₀? You will see it in the next lesson. It makes one formula fit for all.

And why both, sines and cosines? Because a wave may begin anywhere. By lesson 6.11 the two together, $$a_n\cos nx + b_n\sin nx$$, are *one* wave with the size $$\sqrt{a_n^2 + b_n^2}$$ and some start. So for each n there are two things to know: how strong, and when. For the heat, and nearly always for the ear, only the first one counts. But for the *shape* the second one is just as important, as you will see in Problem 13.

### Step 6: What a jump costs

The square wave needs very many waves. After ten of them one still sees every single one. In lesson 10.6 you met a triangle that was content with a few. What decides that?

Take the series of the square wave and add up its area from the left, piece by piece. The integral of sin nx is −cos nx divided by *n*. So every wave is made smaller by its own n. The waves that were 1/n strong are now 1/n² strong. And the shape? The running total of a constant is a slope. So a square becomes a triangle. Do it once more, and slopes become arcs, and the waves fall like 1/n³. (Before each step the shape must have the mean 0, like the triangle in the figure. If it has not, take the mean away first. Otherwise the running total climbs in every period and never comes back.)

{% include figure.html name="cw-corners" caption="Each shape is the running total of the one above it. On the right the sizes of its waves for n = 1, 3, 5, 7, 9. A jump keeps the fast waves strong. A corner needs few of them, and a smooth joint nearly none." %}

*Look for the worst place in the curve.* If it jumps, its waves fall like 1/n. If it has only corners, like 1/n². If even the slope joins without a corner and only the bend changes suddenly, like 1/n³. Fast waves are needed for sharp places, and of these three a jump is the sharpest. (One thing is sharper still, a knock that is very short and very high. It is like the slope of a jump. Going from a curve to its slope multiplies the wave n by n, and so 1/n becomes 1: the waves of a knock hardly fade at all.)

That is useful in both directions. Do you see a jump in a signal? Then expect trouble at high frequencies, for example in the radio next to Mika's fridge. Do you want to avoid this trouble? Then switch slowly.

### Step 7: The horns that do not go away

Look once more at the sum of ten waves. Beside each jump is a small horn. The sum shoots over the top. Surely that gets better with more waves? Calculate the highest point:

| Waves | highest point | at |
| --- | --- | --- |
| 1 | 1.273 | 90° |
| 2 | 1.200 | 45° |
| 3 | 1.188 | 30° |
| 5 | 1.182 | 18° |
| 10 | 1.180 | 9° |
| 100 | 1.179 | 0.9° |

It does *not* get better. The horn moves closer to the jump, and it gets narrower. But its height stays at 1.179. That is 0.179 too high, and since the jump goes from −1 to 1, the horn is 9 per cent of the jump. This is called the **Gibbs phenomenon**.

{% include figure.html name="cw-horns" caption="The place directly after the jump, magnified. With more waves the horn is narrower, but not lower." %}

How can that be? Did we not say that the sum *is* the square wave? Here one has to be very exact about what that means. Choose a place first, perhaps 2°. Then add more and more waves and watch only this place. The horn comes near, runs over your place, and goes on towards the jump. After that it is quiet at 2°, and the sum settles at 1. This is so for *every* place that you choose, however close to the jump. But if you do not choose a place and look at the whole curve, there is always a horn somewhere.

And *at* the jump? At x = 0 all sines are 0. So the sum is 0, no matter how many waves you take. That is the middle between −1 and 1. *At a jump a Fourier series chooses the middle.*

Remember the horn when you work with real devices. A cable, a loudspeaker or a photo file lets pass only the waves up to some limit. Then every sharp edge gets a horn. In photos that have been pressed too small you can see it, as a pale ghost beside a dark letter.

## Where the formula comes from

So far the recipe 1, ⅓, ⅕ fell from the sky, and a table made it believable. Now a proof. It uses one old trick, and it explains the horn as well.

**The slope of the sum.** Call the sum with N waves S(x), without the factor 4/π. Its slope is

$$\begin{aligned} & \cos x + \cos 3x + \cos 5x \\ & + \dots + \cos\,(2N - 1)x \end{aligned}$$

The numbers in front have disappeared, because the derivative of sin 5x is 5 cos 5x. Multiply this slope by 2 sin x. By the product formulas of lesson 6.8, 2 sin x · cos x is sin 2x, 2 sin x · cos 3x is sin 4x − sin 2x, and 2 sin x · cos 5x is sin 6x − sin 4x. Each term brings one that the next one takes away. Only the last one is left:

$$2\sin x\cdot\text{slope} = \sin 2Nx$$

The sum itself is 0 at x = 0. So it is one single integral of its slope:

$$S(x) = \int_0^x \frac{\sin 2Nt}{2\sin t}\,dt$$

**Why the top is flat.** Take any place x between 0 and 90°, and compare it with 90°. The difference of the two heights is the integral from x to π/2. In it sin 2Nt swings very fast, and 1/(2 sin t) hardly changes meanwhile. Hills and valleys nearly cancel. Integration by parts turns this into a number. Integrate the fast wave, which brings 1/(2N):

$$\begin{aligned} & \int_x^{\pi/2} \frac{\sin 2Nt}{2\sin t}\,dt \\[10pt] & \quad = \left[-\frac{\cos 2Nt}{2N}\cdot\frac{1}{2\sin t}\right]_x^{\pi/2} \\[10pt] & \quad + \frac{1}{2N}\int_x^{\pi/2}\cos 2Nt\cdot\left(\frac{1}{2\sin t}\right)'dt \end{aligned}$$

Now collect the ends and the rest:

$$\left\lvert S(90^\circ) - S(x)\right\rvert \le \frac{1}{2N}\cdot\frac{1}{\sin x}$$

(Leave the factor 1/(2N) aside, it stands in both parts. A cosine is at most 1 in size. So the bracket gives at most ½ + 1/(2 sin x). In the integral that is left, 1/(2 sin t) only falls on the way from x to 90°. So at most the whole fall comes together, and that is 1/(2 sin x) − ½. In the sum the two halves cancel.) With more waves the right side goes to 0. So in the end *all places have the same height as 90°*. And there the height is 1 − ⅓ + ⅕ − … = π/4. By the mirror at 90° the same is true for the places up to 180°. That proves the recipe.

Look at the bound again. It has sin x below. Close to the jump sin x is tiny, and there the bound allows a large error unless N is also large. *It holds for every place, but not for all places at once.* That is the horn, announced by a formula.

**How high is the horn?** The slope is 0 for the first time when 2Nx = π. So the first peak is at x = π/(2N), which is 90° divided by N, as in the table. No later peak is higher: up to 90° the arches under this curve get smaller and smaller and take turns above and below the axis, as in lesson 10.10. The height of the first peak is the integral up to there. On this short stretch sin t is practically t. Take u = 2Nt as the new ruler:

$$\begin{aligned} S\left(\tfrac{\pi}{2N}\right) &\approx \int_0^{\pi/2N} \frac{\sin 2Nt}{2t}\,dt \\[10pt] &= \frac12\int_0^{\pi}\frac{\sin u}{u}\,du \end{aligned}$$

*The N is gone.* It decides how narrow the horn is, and not how high. The integral is the first arch of sin u/u, which you met in lesson 10.10. With the series of the sine it is

$$\begin{aligned} & 3.1416 - 1.7226 + 0.5100 \\ & - 0.0856 + 0.0091 - \dots = 1.852 \end{aligned}$$

Half of it is 0.926, and times 4/π that is 1.179.

**Who found it.** In 1807 Joseph Fourier told the Academy in Paris that *every* function can be written like this, even one with jumps. He needed it for his work on heat. Some of the best mathematicians of the time did not believe him, and it took more than a hundred years until it was clear what is true about the sentence. The horn was described by a young Englishman, Henry Wilbraham, in 1848, and forgotten again. It got its name from Gibbs, whose letters you read below.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Which waves? Those that fit into the period. The square: the odd ones, with 1, ⅓, ⅕. Why the 4/π? Stand at 90°, where the sum is 1 − ⅓ + ⅕ − … = π/4. The share of the heat: square the size. How fast do they fade? Find the worst place: a jump gives 1/n, a corner 1/n², and each integral brings one more n below. The horn: the slope of the sum is sin 2Nx/(2 sin x), it is 0 at 90°/N, and the N drops out of the height.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A box that takes a rest

The cheap box knows two positions, 230 volts one way and 230 volts the other. A switch can also do nothing. Mika asks: what if the box rests for a moment each time before it changes the direction? It costs only two more switches. How long should it rest?

**Asked.** For how long must the box give 0 volts, so that the wave with 150 hertz disappears? How much of the heat is then in the right wave? And how many volts must the box give in between, so that the kettle is as fast as before?

**Plan.** We need the coefficients of a new shape, and we have only one recipe. So build the new shape from the old one. Take two square waves. Let one come a little earlier, by an angle δ, and the other later by the same δ. Take half of their sum. Where both are up it is 1, where both are down it is −1, and where they disagree it is 0. That is exactly a box that rests.

{% include figure.html name="cw-pause" caption="Two square waves, one 30° early and one 30° late, and half of their sum. Where they disagree, the box rests." %}

**Work.** *The new coefficients.* Look at one single wave with the number n. From the two squares it comes twice, moved to both sides. By lesson 6.8

$$\begin{aligned} & \tfrac12\big(\sin n(x + \delta) + \sin n(x - \delta)\big) \\[4pt] &= \cos n\delta\,\sin nx \end{aligned}$$

So each old coefficient is multiplied by cos nδ. *The rest is a number that we may choose, and with it we may turn one wave off.* We want cos 3δ = 0. So 3δ = 90°, and δ = 30°.

*What happens to the others?* With δ = 30° and the factor 4/π left out for now:

| n | before | cos 30°n | after |
| --- | --- | --- | --- |
| 1 | 1.000 | 0.866 | 0.866 |
| 3 | 0.333 | 0 | 0 |
| 5 | 0.200 | −0.866 | −0.173 |
| 7 | 0.143 | −0.866 | −0.124 |
| 9 | 0.111 | 0 | 0 |
| 11 | 0.091 | 0.866 | 0.079 |

The waves 3, 9, 15 and so on are all gone. The others have all become weaker by the same factor.

*The heat.* The box rests from −30° to 30° and from 150° to 210°. That is a third of the time. So a box of height 1 has the mean square ⅔. The first wave has the size 1.2732 · 0.8660 = 1.103, and ½ · 1.103² = 0.608. The share is 0.608/0.667 = 0.912. *Now 91 per cent of the heat is in the right wave, not 81.* The harmonic distortion falls from 48 to √(0.088/0.912) = 0.31.

*The volts.* The kettle wants a mean square of 230². With rests a third of the time is lost, so the box must give more in between: V² · ⅔ = 230², so V = 230 · √1.5 = 282 volts. The first wave is then 282 · 1.103 = 311 volts.

**Close.** The box should rest for 60° out of every 180°, which is 3.3 milliseconds out of every 10, and give 282 volts in the other 6.7. The motor then gets 311 of the 325 volts it was built for. Is the recipe right? Test it at 90°, where the box gives 1. The sum there is 1.103 · (1 − ⅕ + 1/7 − 1/11 + 1/13 − …). The bracket is 0.80, then 0.94, 0.85, 0.93 and so on, around 0.91. And 1.103 · 0.91 is 1.0 ✓. Boxes of this kind are really sold. On the package they are often called "modified sine wave". It sounds as if somebody had taken a sine and changed it a little. In truth somebody took a box and let it rest.

### Example 2: Your move. Where does the hum come from?

A guitar amplifier hums. There are two suspects. The cable of the guitar may pick up the 50 hertz that is in every wall. Or the fault is inside, in the power supply. There a circuit turns every negative half of the wave over, so that all hills are above the line, and a thick capacitor should make them smooth. In old amplifiers this capacitor dries out, and the hills get through.

Both faults make a hum. A technician comes, listens for two seconds, and says which one it is.

{% include figure.html name="cw-rect" caption="The voltage of the wall and the square wave with the same sign. Their product has all its hills above the line. The dashed line below is the mean." %}

**Asked.** Which waves are in the turned-over curve $$\lvert\sin x\rvert$$, and how strong are they?

**Plan.** First look at the shape, before you calculate anything. Then use a trick: turning over is the same as *multiplying by the square wave*, because the square wave is 1 on the hills and −1 in the valleys. The product of two sines is known from lesson 6.8:

$$\sin a\,\sin b = \tfrac12\cos(a - b) - \tfrac12\cos(a + b)$$

- (a) What can you say from the shape alone: about the slowest wave, about sines and cosines, about the mean, and about how fast the waves fade?
- (b) Multiply sin x by the first three waves of the square wave, by sin x, by ⅓ sin 3x and by ⅕ sin 5x. Collect what belongs to cos 2x and to cos 4x. Do not forget the factor 4/π at the end.
- (c) What is the rule for cos 2kx? Test your series at x = 0.
- (d) The hills in the power supply are 30 volts high. How large is the mean, and how large is the wave at the lowest frequency?
- (e) What did the technician listen for?

<details class="check" markdown="1">
<summary>Part (a): what the shape tells</summary>

All hills are alike. So the curve repeats after half of the old period, after 10 milliseconds. *The slowest wave has 100 hertz, and there is nothing at 50.* All frequencies are multiples of 100. In our letters: only even n.

The curve is the same on both sides of 0, so there are only cosines. It lies above the line, so it has a mean. It has corners at the bottom, but no jump, so the waves fade like 1/n².

**Answer:** Only cosines with even n, that is 100, 200, 300 hertz; a mean above 0; they fade like 1/n².

</details>

<details class="check" markdown="1">
<summary>Part (b): multiply and collect</summary>

$$\begin{aligned} \sin x\,\sin x &= \tfrac12 - \tfrac12\cos 2x \\[4pt] \tfrac13\sin x\,\sin 3x &= \tfrac16\cos 2x - \tfrac16\cos 4x \\[4pt] \tfrac15\sin x\,\sin 5x &= \tfrac1{10}\cos 4x - \tfrac1{10}\cos 6x \end{aligned}$$

For cos 2x that is −½ + 1/6 = −⅓. For cos 4x it is −1/6 + 1/10 = −1/15. No later line changes these two again.

**Answer:** With the factor 4/π: the constant is 2/π, cos 2x has −4/(3π), and cos 4x has −4/(15π).

</details>

<details class="check" markdown="1">
<summary>Part (c): the rule, and a test</summary>

cos 2kx comes from two lines: −½ · 1/(2k − 1) from one, and +½ · 1/(2k + 1) from the next. Together that is −1/(4k² − 1). So

$$\begin{aligned} \lvert\sin x\rvert = \frac2\pi - \frac4\pi\Big(&\frac{\cos 2x}{3} + \frac{\cos 4x}{15} \\[10pt] &+ \frac{\cos 6x}{35} + \dots\Big) \end{aligned}$$

At x = 0 the curve is 0. So the bracket ⅓ + 1/15 + 1/35 + … must be ½. It is ½(1 − ⅓) + ½(⅓ − ⅕) + ½(⅕ − 1/7) + …, and everything after the ½ cancels ✓.

**Answer:** The coefficient of cos 2kx is −(4/π)/(4k² − 1). At 0 the sum is 0.

</details>

<details class="check" markdown="1">
<summary>Part (d): volts</summary>

The mean is 30 · 2/π = 19.1 volts. The wave with 100 hertz has 30 · 4/(3π) = 12.7 volts, the next, with 200 hertz, a fifth of that, 2.5 volts.

**Answer:** Mean 19.1 volts, and 12.7 volts at 100 hertz.

</details>

<details class="check" markdown="1">
<summary>Part (e): the technician's ear</summary>

50 hertz from the cable, or 100 hertz from the power supply. Twice the frequency is one octave higher, and everybody can hear that. A technician just compares the hum with the lowest strings of a bass: 49 hertz is a low G, 98 hertz the G above it.

**Close.** So the lower hum means the cable, the higher one the capacitor. In a country with 60 hertz the two are 60 and 120. The reason is not electronics. It is Step 1: *when all hills are alike, the period is only half as long.*

**Answer:** Whether the hum has 50 or 100 hertz. The higher one comes from inside.

</details>

### Example 3: Off the usual path. The song that got louder

Robin mixes a song. In the middle a synthesizer plays a high, hard tone, a pure square wave with 3 kilohertz. Robin wants it as loud as possible, so the square goes from the lowest to the highest number that the file can hold, from −1 to 1. Not a hair more.

Then a music service makes a small file out of it. For that it throws away all waves above 16 kilohertz, because hardly anybody hears them. Now the tone crackles.

**Asked.** Why?

**The wrong turn.** Robin thinks: "It cannot be too loud. The service has only taken something *away*. The heat has become smaller. So the peaks must also be smaller, and they were allowed before."

The first two sentences are right. The tone has waves at 3, 9, 15, 21 kilohertz and so on. Only the first three are left. They have 81 + 9 + 3 = 93 per cent of the heat.

**What went wrong.** The peak is not a heat. Heats only add up, but waves can also *hold each other down*. The missing waves were not decoration. At 30° the sum of the three is

$$\frac4\pi\left(\frac12 + \frac13 + \frac{1}{10}\right) = 1.188$$

In the full square the other waves pushed this place down to 1. Without them it goes 19 per cent over the limit. The player cannot make a larger number than 1, so it cuts the peak off, and each cut makes new, wrong waves. That is the crackle.

{% include figure.html name="cw-clip" caption="On the left the tone as Robin made it. On the right the same tone after its fast waves were taken away. Something is missing, and it needs more room." %}

**How to notice.** Ask of every quantity how it adds up. *With squares*, like heat? Then taking something away makes it smaller. *With plus and minus signs*, like a height? Then taking away can go in both directions. Or test one single place, as we did with 30°.

**The right way.** Leave room. If only three waves stay, Robin has to turn the tone down by the factor 1/1.188 = 0.84 before. In the worst case only the first wave stays. Then the peak is 1.273, and the factor is 0.79. That is about 2 decibels.

**Close.** The large music services do ask for this. They recommend that the peaks of a song stay one or two decibels below the limit before it is sent in, and they give as the reason that the conversion adds distortion otherwise. Our 1.273 shows where such a number comes from. *A limit for the peak is broken by what is missing just as easily as by what is added.*

## What people get wrong

1. **Looking for waves that cannot be there.** A machine that repeats 50 times a second has nothing at 75 hertz. *How to notice:* divide the frequency by 1/T. If no whole number comes out, then either the wave has another source, or the thing does not repeat as you thought.
2. **Taking the size for the share.** "The third harmonic is a third of the first, so a third of the energy is lost in it." It is a ninth. *How to notice:* ask what is measured, volts or watts. For watts, square first.
3. **Curing the horn with more waves.** One takes ten times as many waves, and the horn is as high as before. *How to notice:* the highest value of the sum hardly changes when N grows. To lower the horn one has to make the fast waves *weaker*, not more numerous. Problem 12 does it.
4. **Forgetting the constant.** A lamp is switched on and off, 0 and 12 volts. Somebody writes 12 times the square wave. But that swings from −12 to 12. *How to notice:* compare the mean. All waves have the mean 0, so the mean of the shape must stand alone in front.
5. **Thinking that only the sizes make the shape.** The same waves with other starts give the same heat and nearly the same sound, but quite another curve. *How to notice:* the peak is different while the heat is equal.
6. **Smaller energy, so smaller peak.** That was Robin's trap. *How to notice:* a height is a sum with signs, and something with a minus may have been taken away.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Take f(x) = sin x + ½ sin 2x + ⅓ sin 3x.

- (a) Calculate f at 30°, 60°, 90°, 120° and 180°.
- (b) What is f(270°)? Use (a) and the mirror at zero.
- (c) With all further waves ¼ sin 4x, ⅕ sin 5x and so on, lesson 11.6 found the straight line (π − x)/2 between 0 and 2π. Compare at 60° and at 120°.
- (d) How strong is the heat of the wave n = 2, compared with n = 1? And of n = 3?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At 30° the sines are 0.5, 0.866 and 1: 0.5 + 0.433 + 0.333 = 1.266. At 60° they are 0.866, 0.866 and 0: 1.299. At 90° they are 1, 0 and −1: 0.667. At 120° they are 0.866, −0.866 and 0: 0.433. At 180° all are 0.

(b) 270° is the same place as −90°. All sines turn upside down there: f = −0.667.

(c) At 60° the line gives (3.142 − 1.047)/2 = 1.047, and at 120° 0.524. Three waves are off by 0.25 and by −0.09.

(d) The sizes are ½ and ⅓, so the heats are ¼ and 1/9.

**Check.** The line falls from left to right. So must f, roughly: 1.27, 1.30, 0.67, 0.43, 0 ✓.

**Answer:** (a) 1.266, 1.299, 0.667, 0.433, 0. (b) −0.667. (c) 1.047 and 0.524 on the line. (d) ¼ and 1/9.

</details>

**2.** Which waves fit?

- (a) A motor repeats its movement 125 times a second. Which of these frequencies can come from it: 125, 200, 250, 375, 500, 600, 625 hertz?
- (b) A sound is made of 300, 500 and 700 hertz. How many times a second does the whole sound repeat?
- (c) The same for 440 and 660 hertz.
- (d) The same for 100 hertz and 100 · √2 hertz.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Divide by 125: 1, 1.6, 2, 3, 4, 4.8, 5. Only whole numbers are possible, so 125, 250, 375, 500 and 625.

(b) We look for the largest number of which all three are whole multiples. That is 100. In a hundredth of a second the waves make 3, 5 and 7 swings. So the sound repeats 100 times a second, although there is no wave with 100 hertz in it.

(c) 220 hertz: two and three swings.

(d) If the sound repeated after a time T, then 100T and 100√2 · T would both have to be whole numbers. Their quotient would be √2, a quotient of two whole numbers. By lesson 2.7 that is impossible. So the sum never repeats exactly.

**Check.** (b) Could the sound repeat more often than 100 times? Then a number above 100 would fit into 300, 500 and 700. It would also fit into the distance between them, 200. Above 100 only 200 itself does that, and 300/200 is not whole ✓.

**Answer:** (a) 125, 250, 375, 500, 625. (b) 100 times. (c) 220 times. (d) Never.

</details>

**3.** Four shapes over two periods. The period begins at the dashed lines. Do not calculate anything.

{% include figure.html name="cw-match" caption="Four shapes. The level line is zero, and the dashed lines are one period apart." %}

- (a) Which shapes contain only sines, and which only cosines?
- (b) Which contain only odd harmonics?
- (c) Which has a mean that is not zero?
- (d) How do the waves of B, C and D fade: like 1/n, 1/n² or faster? And those of A?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put a mirror on the first dashed line and go to its left by continuing the pattern. B and C turn upside down: only sines. A and D look the same on both sides: only cosines.

(b) Compare the second half of a period with the first. In C it is the first half upside down, and in D too. In A the hill comes only once in a period. In B the second half is the lower part of the same slope, not the upper part turned over. So only C and D.

(c) A lies above the line. The other three are above as much as below.

(d) B and C jump, so 1/n. D has only corners, so 1/n². A has neither jumps nor corners, it is smooth everywhere. Its waves fade faster than any of these.

**Check.** B is the line of Problem 1, up to a factor. There the sizes were 1, ½, ⅓: only sines, all n, and 1/n ✓.

**Answer:** (a) Sines: B, C. Cosines: A, D. (b) C and D. (c) A. (d) B and C 1/n, D 1/n², A faster.

</details>

**4.** Three devices send out the waves n = 1, 3, 5 and 7 with these sizes, in volts:

| | n = 1 | 3 | 5 | 7 |
| --- | --- | --- | --- | --- |
| P | 5.00 | 1.67 | 1.00 | 0.71 |
| Q | 5.00 | 0.56 | 0.20 | 0.10 |
| R | 5.00 | 0.19 | 0.04 | 0.015 |

- (a) How do the sizes fade in each of them?
- (b) What do the curves of the voltage look like at their worst places?
- (c) Estimate the size for n = 21 in each.
- (d) A radio beside the devices is disturbed by everything above 0.02 volts at n = 21. Which device is allowed in the same room?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Compare n = 3 with n = 1. P: 5/1.67 = 3, so 1/n. Q: 5/0.56 = 8.9, about 9 = 3², so 1/n². R: 5/0.19 = 26, about 27 = 3³, so 1/n³. The other columns agree: for R, 5/125 = 0.04.

(b) P jumps. Q has corners and no jumps. R has no corners, only its bend changes suddenly.

(c) P: 5/21 = 0.24. Q: 5/441 = 0.011. R: 5/9,261 = 0.0005.

(d) Q and R. P would have to become twelve times weaker there.

**Check.** The rule can only be guessed from four numbers. It says what the tail does if nothing new happens there.

**Answer:** (a) 1/n, 1/n², 1/n³. (b) Jump, corner, change of the bend. (c) 0.24, 0.011, 0.0005. (d) Q and R.

</details>

**5.** Let s(x) be the square wave with the height 1, so s(x) = (4/π)(sin x + ⅓ sin 3x + …). Build new shapes from it, without any new calculation. Give the constant and the first two waves.

- (a) A lamp gets 12 volts during the first half of each period and 0 volts during the second.
- (b) The same square, but it begins a quarter of a period earlier.
- (c) s(2x), for a period of 20 milliseconds. Which frequencies does it contain?
- (d) s(x) + ½ s(2x) + ¼ s(4x). Draw it. How large are its waves for n = 1, 2, 3, 4?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 6 + 6 s(x). It is 12 where s is 1, and 0 where s is −1. The waves: 6 · 4/π = 7.64 and 2.55 volts, with sin x and sin 3x.

(b) s(x + 90°). The sine becomes a cosine: sin(x + 90°) = cos x. For n = 3 the angle moves by 270°, and sin(3x + 270°) = −cos 3x. So (4/π)(cos x − ⅓ cos 3x + …), with alternating signs.

(c) Everything is twice as fast: 100, 300, 500 hertz and so on. The first two waves are (4/π) sin 2x and (4/π) ⅓ sin 6x.

(d) In each eighth of the period the three squares have another combination of signs: 1¾, 1¼, ¾, ¼, −¼, −¾, −1¼, −1¾. That is a staircase that goes down evenly. n = 1 and n = 3 come only from s(x): 1.273 and 0.424. n = 2 comes only from ½ s(2x): 0.637. n = 4 comes only from ¼ s(4x): 0.318. These are 4/π times 1, ½, ⅓ and ¼. So the staircase begins like the falling line of Problem 1.

**Check.** (d) With more and more squares the steps get finer and the numbers go on: each n is an odd number times a power of 2, and so it has exactly one place where it comes from.

**Answer:** (a) 6 + 7.64 sin x + 2.55 sin 3x. (b) (4/π)(cos x − ⅓ cos 3x). (c) 100, 300, 500 Hz. (d) 1.273, 0.637, 0.424, 0.318.

</details>

### In the wild

**6.** The loudspeaker of a phone gives nearly nothing below 300 hertz. The lowest string of a bass guitar swings 41.2 times a second. And yet you can hear on a phone which note the bass plays.

- (a) Which harmonics of the string reach your ear at all?
- (b) How far apart are they? How can the ear know the note?
- (c) An old telephone line lets pass 300 to 3,400 hertz. A voice has a pitch of 110 hertz. Which harmonics get through?
- (d) A small radio gives nothing below 150 hertz. Its maker wants people to hear a note of 60 hertz. Which waves should it play?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Something repeats, so only whole multiples can occur. And if some of them are missing, it still repeats just as often. That is Problem 2 (b).

(a) 300/41.2 = 7.3. So from n = 8 on: 330 hertz, 371, 412 and so on.

(b) Neighbours are 41.2 hertz apart. The sum of these waves still repeats 41.2 times a second, because after this time every one of them has made a whole number of swings. The ear looks at the repetition and at the equal distances, and hears the note, although the wave of 41.2 hertz is not there. This is called the *missing fundamental*.

(c) 300/110 = 2.7 and 3,400/110 = 30.9. So n = 3 to n = 30. The pitch itself does not get through, and still one knows on the telephone who has a deep voice.

(d) Multiples of 60 that are above 150: 180, 240, 300 hertz and more. The sum repeats 60 times a second. Many small devices really do this.

**Check.** (a) 8 · 41.2 = 329.6 ✓, and 7 · 41.2 = 288 is below 300 ✓.

**Answer:** (a) From the eighth on. (b) 41.2 Hz; the sum still repeats 41.2 times a second. (c) The 3rd to the 30th. (d) 180, 240, 300 Hz and so on.

</details>

**7.** A flute is a tube that is open at both ends. A clarinet is closed at one end, by the mouth, and open at the other. Take two such tubes, both 60 centimetres long. Sound runs at 343 metres a second. A push that runs along a tube is thrown back at each end. At an *open* end it comes back upside down, at the *closed* end it comes back as it was.

- (a) Flute: after how long is a push back at its start, in the same direction and with the same sign as before? How many times a second does that happen?
- (b) Clarinet: after one way there and back, what has happened to the push? How often does its tone repeat?
- (c) Which waves can be in the tone of the clarinet? Use the rule for the second half of the period.
- (d) If you blow harder, the slowest wave dies, and the next one takes over. By which factor does the tone jump up in the flute, and in the clarinet?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The second half is the first half upside down" is one of the three looks of Step 5. Here a wall and a hole make it.

(a) There and back is 1.2 metres. On the way it is thrown back twice at open ends, so it is turned upside down twice, and it is as before. The time is 1.2/343 = 3.50 milliseconds, and that is 286 times a second.

(b) It has met one open and one closed end. So it comes back upside down. Only after the second round it is as before. The period is twice as long, 7.00 milliseconds, and the tone repeats 143 times a second. *The clarinet sounds an octave lower than a flute of the same length.*

(c) After half a period, one round, everything is upside down. So only odd harmonics are possible: 143, 429, 715 hertz.

(d) In the flute the next wave is n = 2: twice the frequency, an octave. In the clarinet n = 2 is not there. The next is n = 3: three times the frequency.

**Check.** 343/(2 · 0.6) = 285.8 and 343/(4 · 0.6) = 142.9 ✓. Real instruments deviate a little, since the air at an open end swings out somewhat, and since the holes and the bell change the tube.

**Answer:** (a) 3.50 ms, 286 times. (b) It is upside down; 143 times. (c) Only odd multiples: 143, 429, 715 Hz. (d) By 2 and by 3.

</details>

**8.** Mika's friend builds a large solar plant and wants a cleaner voltage than one box with rests can give. The idea: take two such boxes with equal volts and connect them one behind the other, so that their voltages add up. The first rests for the angle α on each side of 0° and 180°, the second for β. By Example 1 the wave n then gets the factor cos nα + cos nβ.

- (a) Show that α = 12° and β = 48° turn off n = 3 *and* n = 5.
- (b) How do these two angles come about? (Hint: when is cos u + cos v = 0?)
- (c) How strong is the wave n = 7, compared with n = 1? And n = 11?
- (d) Draw the voltage from 0° to 180°.
- (e) Which share of the heat is in the first wave? The mean square of the staircase is 2.27, if one box has the height 1.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two free numbers, two waves to turn off. The coefficients come from moved squares, as in Example 1.

(a) n = 3: cos 36° + cos 144° = 0.809 − 0.809 = 0. n = 5: cos 60° + cos 240° = 0.5 − 0.5 = 0.

(b) cos u + cos v = 0 if u + v = 180° or if u and v are 180° apart. Take 3α + 3β = 180° and 5β − 5α = 180°. So β + α = 60° and β − α = 36°. That gives β = 48° and α = 12°.

(c) n = 1: cos 12° + cos 48° = 0.978 + 0.669 = 1.647. n = 7: cos 84° + cos 336° = 0.1045 + 0.9135 = 1.018, and divided by 7 this is 0.145. Compared with 1.647 that is 8.8 per cent. n = 11: cos 132° + cos 528° = −0.669 − 0.978 = −1.647, divided by 11: 9.1 per cent, with a minus sign.

(d) A staircase with two steps up and two steps down:

{% include figure.html name="cw-stairs" caption="Two boxes in a row over one period, and the first wave of their sum. The steps are at 12° and 48°." %}

(e) The first wave has the size 1.273 · 1.647 = 2.097, and ½ · 2.097² = 2.20. The share is 2.20/2.27 = 0.97.

**Check.** The mean square: height 1 for 36° out of 90°, height 2 for 42° out of 90°. (36 + 4 · 42)/90 = 2.27 ✓.

**Answer:** (a), (b) See above. (c) 8.8 and 9.1 per cent. (d) See the figure. (e) 97 per cent.

</details>

**9.** The current for an office house comes on three wires. Their waves are a third of a turn apart, and all three flow back through *one* common wire, the neutral. By lesson 7.6 three equal waves of this kind add up to nothing, so the neutral carries no current. That is why it was often built thin. Then the house was filled with computers. They take their current in short gulps, and so each wire carries, beside its wave of 40 amperes at 50 hertz, a wave of 24 amperes at 150 hertz. The neutral became so hot that its cover melted.

- (a) The second wire has the wave sin 3(x − 120°) at 150 hertz. Compare it with sin 3x.
- (b) How large is the current of 150 hertz in the neutral?
- (c) A thermometer feels heat. The heating size of two waves together is √(A² + B²). Compare one of the three wires with the neutral.
- (d) Which other harmonics add up in the neutral?
- (e) The fuses sit in the three wires. Why did none of them switch off?

{% include figure.html name="cw-phases" caption="Three waves that are a third of a period apart. At 50 hertz they cancel. At 150 hertz a third of the long period is a whole period, so they lie on top of each other." %}

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The same shape, moved by a third of its period. Moving by an angle δ moves the wave n by nδ.

(a) 3 · 120° = 360°. So sin 3(x − 120°) = sin(3x − 360°) = sin 3x. It is the same wave, with no shift at all. The third wire is moved by 720°, and that is also nothing.

(b) All three add up: 3 · 24 = 72 amperes. The 50 hertz parts cancel.

(c) One wire: √(40² + 24²) = √2,176 = 46.6. Neutral: 72. That is 1.54 times as much, and the heat goes with the square: 2.4 times as much.

(d) All n for which n · 120° is a multiple of 360°: n = 3, 6, 9, 12. Computers make mainly odd ones, so 3, 9, 15.

(e) A fuse watches its own wire. There the current is 46.6, which may be allowed. Nobody watched the wire that "carries no current". *A sum that is zero for one wave need not be zero for another.*

**Check.** n = 5: 5 · 120° = 600°, which is 240°. So the three are again a third of a turn apart, only in the other order, and cancel ✓.

**Answer:** (a) They are the same. (b) 72 A. (c) 46.6 against 72, so 2.4 times the heat. (d) n = 3, 6, 9 and so on. (e) No fuse sits in the neutral.

</details>

**10.** Beside a railway track hangs a microphone. A train passes at 90 kilometres an hour, and a program shows which frequencies are in the noise. The wheels have a diameter of 92 centimetres. The sleepers under the rails are 60 centimetres apart.

{% include figure.html name="cw-train" caption="The noise of the train, sorted by frequency. The height of a line is the size of the wave." %}

- (a) One wheel has a flat spot, and it knocks once in every round. Which lines belong to it?
- (b) Which lines come from the sleepers?
- (c) The flat spot makes many lines of nearly the same height. The sleepers make one strong line and a weaker one. What does this say about the shapes of the two noises?
- (d) What could the line at 48 hertz be? How would you test it?
- (e) At which speed would the line of the sleepers and the fifth line of the wheel fall on the same place?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each source repeats with its own period. So each has its own ladder of lines, with rungs at equal distances. Look for the distances, not for single lines.

(a) The train goes 25 metres a second. The wheel has the circumference π · 0.92 = 2.89 metres, so it turns 25/2.89 = 8.65 times a second. Its lines are at 8.65, 17.3, 25.9 and so on, all the eleven short ones.

(b) 25/0.60 = 41.7 sleepers a second. The lines at 41.7 and 83.3.

(c) A knock is very short. It is sharper than a jump. By Step 6 it is like the slope of a jump: there each 1/n is multiplied by n, and so all waves have nearly the same strength. (Only nearly, because a real knock lasts for a moment. Waves with a swing as short as this moment do fade.) The noise of the sleepers rises and falls softly. That is nearly a pure wave.

(d) 48 fits into neither ladder: 48/8.65 = 5.5 and 48/41.7 = 1.15. It must be something that does not depend on the wheels, for example a fan or a motor. Test: let the train pass at another speed. All lines of the track and the wheels move, in the same proportion. A fan stays at 48.

(e) At *no* speed. Both move in proportion to the speed. The quotient 2.89/0.60 = 4.82 always stays the same, and it is not 5. For two ladders of the same train one cannot tell the sources apart by changing the speed, only by the numbers.

**Check.** 5 · 8.65 = 43.2, close to 41.7 but not on it. In the figure you see the two lines side by side ✓.

**Answer:** (a) Multiples of 8.65 Hz. (b) 41.7 and 83.3 Hz. (c) Sharp knock, soft swing. (d) Something with its own motor; it does not move with the speed. (e) At none.

</details>

### Stretch

**11.** The kettle in Step 4 gave 1 + 1/9 + 1/25 + … = π²/8, but only if no heat gets lost. Here is a way without a kettle. Between 0 and π the square wave is 1, so the series S(x) of the square wave, without the factor in front, is π/4 there.

- (a) Integrate each wave from x to π/2, and the constant π/4 too. Which series do you get for (π/4)(π/2 − x)?
- (b) Let x go to 0. What comes out?
- (c) One may not simply integrate an endless sum wave by wave. Why is it allowed here? Use that all the sums S(x) stay between 0 and 1 for 0 < x < π, and the bound 1/(2N sin x).
- (d) The curve in (a) is a triangle. Its mean square is (π/4)² · π²/12. Assume again that no heat gets lost, and find 1 + 1/3⁴ + 1/5⁴ + … and then 1 + 1/2⁴ + 1/3⁴ + …

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The integral of sin nx from x to π/2 is (cos nx − cos(nπ/2))/n, and for odd n the second cosine is 0. So

$$\begin{aligned} \frac\pi4\left(\frac\pi2 - x\right) = \cos x &+ \frac{\cos 3x}{9} \\[10pt] &+ \frac{\cos 5x}{25} + \dots \end{aligned}$$

(b) At x = 0 all cosines are 1, and the left side is π²/8. So 1 + 1/9 + 1/25 + … = π²/8. The right side is allowed to do that. At every x its terms are at most 1/n² in size. So after enough waves the rest is tiny for all x at once, the finished curve lies in a thin ribbon around a smooth one (lesson 11.3), and it cannot jump.

(c) Let S(x) be the sum of N waves. The difference between the integral of S and the integral of π/4 is at most the area between the two curves. Cut it at a small ε. From 0 to ε the curves are less than 1 apart, so this piece has at most the area ε. Beyond ε the bound says that they are at most 1/(2N sin ε) apart (up to a factor 2, for 90° itself is also not yet exact). For N large enough this is as small as you like. So the total error can be made smaller than any number.

(d) Wave by wave the mean square is ½(1 + 1/3⁴ + 1/5⁴ + …). It must be π⁴/192. So the bracket is π⁴/96 = 1.0147. For all n: the even part is 1/16 of the whole, so the odd part is 15/16, and the whole is π⁴/96 · 16/15 = π⁴/90 = 1.0823.

**Check.** 1 + 1/16 + 1/81 + 1/256 = 1.0788, and the rest is small ✓. 1 + 1/9 + 1/25 + 1/49 = 1.172 against 1.234. That one is slow.

**Answer:** (a) See above. (b) π²/8. (c) The horn is narrow and not high, so it has no area in the end. (d) π⁴/96 and π⁴/90.

</details>

**12.** *Fading instead of cutting.* The horn comes because one takes the waves up to N in full strength and then suddenly nothing. Make them fade out instead. Give each wave n = 1, 3, 5, …, 2N − 1 the extra factor 1 − n/(2N). It can be shown that the slope of the faded sum is then 4/π times

$$\frac{\sin^2 Nx\,\cos x}{2N\sin^2 x}$$

Work with this formula, and test it where you can.

- (a) For N = 3, which three factors are these? Calculate the sum at 30° and at 90°, with the 4/π. The unfaded sum had its horn at 30°, with 1.188.
- (b) Test the formula of the slope for N = 1. What does it say about horns, for any N?
- (c) What is the price? Compare the slopes at the jump, x = 0, with and without fading.
- (d) Where have you seen the effect of (c) in photos?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) n = 1, 3, 5 give 5/6, 3/6 and 1/6. At 30°: (4/π)(0.8333 · 0.5 + 0.5 · ⅓ + 0.1667 · 0.1) = 1.273 · 0.6 = 0.764. At 90°: 1.273 · (0.8333 − 0.1667 + 0.0333) = 0.891.

(b) N = 1: one wave with the factor ½, so the slope is ½ cos x. The formula gives sin²x cos x/(2 sin²x) = ½ cos x ✓. The squares are never negative, and cos x is positive up to 90°. So the faded sum only rises until 90°, and after that it only falls. *There is no horn.* The highest point is in the middle, and it stays below 1.

{% include figure.html name="cw-soft" caption="Ten waves in full strength and the same ten faded out. The horns are gone, and the edges are less steep." %}

(c) At x = 0 every cosine is 1. Without fading the slope is N, times 4/π. With fading it is the sum of the factors: N − (1 + 3 + … + (2N − 1))/(2N) = N − N²/(2N) = N/2. So the edge is only half as steep.

(d) A picture without ghosts at the edges is a little softer. Programs that make photos smaller let you choose between "sharp" and "soft". It is the same trade.

**Check.** (a) for the slope with N = 3: 5/6 + 3/6 + 1/6 = 1.5 = N/2 ✓.

**Answer:** (a) 0.764 and 0.891. (b) No horns. (c) Half the slope. (d) Soft edges against ghosts.

</details>

**13.** *The same waves, begun differently.* Replace every sine in the square wave by a cosine:

$$\begin{aligned} g(x) = \frac4\pi\Big(\cos x &+ \frac{\cos 3x}{3} \\[10pt] &+ \frac{\cos 5x}{5} + \dots\Big) \end{aligned}$$

- (a) How large is the heat of g? What happens at x = 0?
- (b) Lesson 11.6 found that the sum of all cos(nx)/n is −ln(2 sin(x/2)). Take away the even ones, and show that g(x) = (2/π) ln cot(x/2) for 0 < x < π.
- (c) Calculate g at 90°, 45° and 10°, and draw it.
- (d) A test tone for a loudspeaker is to contain 100 waves with 1, 2, …, 100 times the lowest frequency, all with the size 1. How high is the peak if all begin at their top together? How large is the root of the mean square? What does this mean for the amplifier?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sizes are the same, so the heat is the same: the mean square is 1. At x = 0 all cosines are 1, and 1 + ⅓ + ⅕ + … has no end. So g grows without limit there.

(b) The even ones are cos(2x)/2 + cos(4x)/4 + … That is half of the same formula with 2x in place of x: −½ ln(2 sin x). So the odd ones are

$$\begin{aligned} & -\ln\left(2\sin\tfrac x2\right) + \tfrac12\ln(2\sin x) \\[4pt] &= \tfrac12\ln\frac{2\sin x}{4\sin^2\frac x2} \end{aligned}$$

With sin x = 2 sin(x/2) cos(x/2) the fraction is cot(x/2). Times 4/π gives the claim.

(c) At 90°: cot 45° = 1, so 0. At 45°: cot 22.5° = 2.414, ln is 0.881, so 0.561. At 10°: cot 5° = 11.43, ln is 2.436, so 1.551.

{% include figure.html name="cw-spike" caption="The same waves, once as sines and once as cosines. For the sines you see the finished square, for the cosines the sum of the first 15 waves. The heat is the same, and the shapes have nothing in common." %}

(d) The peak is 100. The mean square is 100 · ½ = 50, and its root is 7.1. So the amplifier must be able to give 100 volts for a sound that is only as loud as 7.1 volts. If one lets each wave begin at another, well-chosen place, the peak can be brought down to about 12, with the same waves in the same strength. Radio stations and mobile phones have to think about exactly this.

**Check.** g(180° − x) must be −g(x), since only odd n occur: cot(90° − x/2) = 1/cot(x/2), and the logarithm changes its sign ✓.

**Answer:** (a) 1; no limit at 0. (b) See above. (c) 0, 0.561, 1.551. (d) 100 against 7.1.

</details>

## In a paper

J. Willard Gibbs, "Fourier's Series", two letters to the journal *Nature*, printed on 29 December 1898 and on 27 April 1899. Gibbs was one of the great physicists of the time. The second letter corrects the first. Both together fill less than two pages.

**The task.** In the autumn of 1898 Albert Michelson, who had just built a machine that adds waves and draws the sum, and the mathematician Augustus Love argued in *Nature* about what such a sum gives at a jump. Gibbs wants to help. The example is

$$y = 2\left(\sin x - \tfrac12\sin 2x + \dots \pm \tfrac1n\sin nx\right)$$

What does the *drawing* of this curve look like when n gets larger and larger?

**The idea.** In December Gibbs describes the answer as the way of a pencil:

> Let a point move from the origin in a straight line at an angle of 45° with the axis of X to the point (π, π), thence vertically in a straight line to the point (π, −π), thence obliquely in a straight line to the point (3π, π), etc.

A slanted line, a wall, a slanted line. In April comes the second letter:

> I should like to correct a careless error which I made (*Nature*, December 29, 1898) in describing the limiting form of the family of curves […] as a zigzag line consisting of alternate inclined and vertical portions. The inclined portions were correctly given, but the vertical portions, which are bisected by the axis of X, extend beyond the points where they meet the inclined portions, their total lengths being expressed by four times the definite integral

and then follows $$\int_0^\pi \frac{\sin u}{u}\,du$$.

{% include figure.html name="cw-gibbs" caption="What Gibbs described in December, and what Gibbs described in April. The thin curve is the sum of 30 waves." %}

**Count along.** *The slanted line.* Measure from the wall: x = π − t. Then sin n(π − t) is sin nt for odd n and −sin nt for even n, and that is just what the signs of the series make good. So y = 2(sin t + ½ sin 2t + ⅓ sin 3t + …). By Problem 1 (c) that is π − t. And this is x. So the line has 45° ✓.

*The wall.* Go the way of this lesson once more. Measured in t, the slope of y is 2 cos t + 2 cos 2t + … + 2 cos nt. Multiply it by sin(t/2), and again each term takes away a part of the one before. What is left is a slope of sin((n + ½)t)/sin(t/2) − 1. For a large n the first arch of this fraction has the area 2 · 1.852. So the top of the horn is at 3.704 and not at π = 3.142. The wall goes from −3.704 to 3.704. Its length is 7.41, four times 1.852, just as the second letter says. In December it was 2π = 6.28.

**Work it.** Now a number that Gibbs gives without a word of explanation. C is the zigzag with the long walls, and C with a small n is the curve with n waves.

> … if any finite distance d be specified, and we take for n any number greater than 100/d², the distance of every point in Cₙ from C is less than d, and the distance of every point in C from Cₙ is also less than d.

Why d *squared*? Try it. Take a point of the curve at the distance t from the wall. There are two ways to the zigzag. To the wall it is t. To the slanted line it is the error of the sum there. Near the wall this error is at most about 2/(nt) upwards. (Integrate the fast wave in the slope, as in this lesson. That brings 1/n, and 1/sin(t/2) is about 2/t.) At right angles to a line of 45° that is √2/(nt). Close to the wall the first way is short. Far away the second is. The worst place is where both are equal:

$$\begin{aligned} t = \frac{\sqrt2}{nt} \quad&\text{so}\quad t^2 = \frac{\sqrt2}{n} \\[4pt] &\text{so}\quad d = \frac{1.19}{\sqrt n} \end{aligned}$$

Turned around: n = 1.41/d². *There is the square.* The other direction, from the zigzag to the curve, asks for less: the tip of the wall is about 4.4/n away from the tip of the horn. For small d this is no problem.

Take d = 0.1. Gibbs demands more than 10,000 waves. Our estimate says 141. And a computer that measures the distances finds 0.111 for 100 waves, and 0.093 for 140. So Gibbs' number is right, and it is about seventy times larger than necessary.

**What came out.** A distinction that every student of the subject learns today:

> … some writers have had in mind the *limit of the graphs*, and others the *graph of the limit* of the sum.

First draw, then let n grow: you get the walls, and they are too long. First let n grow at each single place, then draw: you get slanted lines and one single point in the middle of each jump. Both are right answers. They belong to two questions. As Gibbs sees it, the people who argued had each answered one of them.

**Read closely.** Three things in these two pages are worth a second look.

- *The sentence of December that was wrong.* It said that for any small distance d there is a number n′, so that for all larger n every point of the curve is nearer than d to the broken line. Take d = 0.5. With more and more waves the tip of the horn comes to stand 3.70 − 3.14 = 0.56 above the corner. From about 50 waves on it is more than 0.5 away from the broken line, and it stays so. So there is no such n′. For d = 1 the sentence would have been true. *A claim about all d is tested with small d.*
- *Two directions.* Gibbs asks that every point of the curve is near the zigzag, and also that every point of the zigzag is near the curve. Is the second one necessary? Draw the walls ten times as long. The curve still lies near this figure. Only the second demand forbids walls that are too long, and only the first one forbids walls that are too short.
- *A bound without a proof.* "100/d²" stands there without reasons, and a reader who tries it finds 1.41. That is no error. It says "surely enough". But whoever builds something with it would take seventy times too many waves.

**Four things for a reader.**

1. When people argue about a limit, ask in which order things happen: first the place or first the number of waves?
2. A drawing is a third question. It shows all places at once, for one n.
3. Take a bound apart until you see where its power comes from. Here the square comes from a compromise between two distances.
4. Look at how the correction is written: what was wrong, what was right, and the new number, in one paragraph. "Careless error", "unfortunate blunder". Nothing is hidden. And among all who work with waves its author is known for exactly this paragraph.

## In code

Optional. Nothing later depends on it. The program builds shapes from a list of sizes, draws half a period with letters, and compares the highest point and the heat.

```python
"""Build shapes out of waves, and look at what comes out."""
import math


def square(n):
    return 4 / (math.pi * n) if n % 2 else 0.0


def triangle(n):
    return 8 / (math.pi * n) ** 2 * (-1) ** (n // 2) if n % 2 else 0.0


def build(size, last, degrees):
    """Add size(n) * sin(nx) for n = 1 to last."""
    x = math.radians(degrees)
    return sum(size(n) * math.sin(n * x) for n in range(1, last + 1))


def heat(size, last):
    """The mean square, wave by wave."""
    return sum(size(n) ** 2 / 2 for n in range(1, last + 1))


def draw(size, last, rows=9):
    """Half a period, from 0 to 180 degrees, 45 letters wide."""
    heights = [build(size, last, 4 * k + 2) for k in range(45)]
    for row in range(rows, 0, -1):
        level = (row - 0.5) * 1.3 / rows
        line = "".join("#" if h > level else " " for h in heights)
        print("|" + line.rstrip())
    print("+" + "-" * 45)


if __name__ == "__main__":
    for last in (1, 3, 19):
        print(f"square, waves up to n = {last}")
        draw(square, last)
    print()
    print("  up to n    highest   heat of the square   of the triangle")
    for last in (1, 3, 5, 19, 199):
        top = max(build(square, last, k / 20) for k in range(3601))
        share = 3 * heat(triangle, last)
        print(f"{last:9d} {top:10.3f} {heat(square, last):13.4f} {share:18.5f}")
```

It prints:

```text
square, waves up to n = 1
|                   #######
|               ###############
|            #####################
|          #########################
|        #############################
|      #################################
|    #####################################
|  #########################################
| ###########################################
+---------------------------------------------
square, waves up to n = 3
|
|        #######               #######
|      #############       #############
|     ###################################
|    #####################################
|   #######################################
|  #########################################
| ###########################################
|#############################################
+---------------------------------------------
square, waves up to n = 19
|
|  #                                       #
| ### ################################### ###
| ###########################################
| ###########################################
| ###########################################
|#############################################
|#############################################
|#############################################
+---------------------------------------------

  up to n    highest   heat of the square   of the triangle
        1      1.273        0.8106            0.98553
        3      1.200        0.9006            0.99770
        5      1.188        0.9331            0.99928
       19      1.180        0.9798            0.99998
      199      1.179        0.9980            1.00000
```

In the first picture you see one hill, in the second the dent, in the third the flat top with a horn at each side. In the table the highest point of the square does not come down to 1. The heat of the square comes nearer to 1 very slowly. For the triangle, with its corners, a single wave already has 98.6 per cent.

**Your turn.** Mika's box with rests turned off the wave n = 3, and its distortion fell from 48 to 31 per cent. Is 30° also the best angle if you want as little distortion as possible? Write a function that gives the distortion for any rest, and search.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def rested(rest):
    """A box that is off for `rest` degrees on each side of 0 and 180."""
    return lambda n: square(n) * math.cos(math.radians(n * rest))


def distortion(rest):
    whole = 1 - rest / 90
    right = rested(rest)(1) ** 2 / 2
    return math.sqrt((whole - right) / right)


print("rest   wrong waves   n = 3   n = 5   (of the wave n = 1)")
for rest in (0, 10, 20, 23.2, 30, 36, 40):
    size = rested(rest)
    third, fifth = (abs(size(n) / size(1)) for n in (3, 5))
    print(f"{rest:4}   {distortion(rest):9.1%}   {third:7.1%} {fifth:7.1%}")
best = min((distortion(k / 10), k / 10) for k in range(600))
print(f"best: {best[1]} degrees with {best[0]:.1%}")
```

It prints:

```text
rest   wrong waves   n = 3   n = 5   (of the wave n = 1)
   0       48.3%     33.3%   20.0%
  10       36.2%     29.3%   13.1%
  20       29.4%     17.7%    3.7%
23.2       29.0%     12.6%    9.5%
  30       31.1%      0.0%   20.0%
  36       36.2%     12.7%   24.7%
  40       41.0%     21.8%   24.5%
best: 23.2 degrees with 29.0%
```

No. The smallest distortion comes with 23.2°, and it is 29.0 per cent. But look at the columns on the right. There the wave n = 3 is still in the voltage, and in Problem 9 you saw what the third wave can do to a neutral wire. With 30° there is slightly more wrong heat in total, but it sits in faster waves, and those are easy to filter out with a small coil. *The best number is not always the best box. Ask what the wrong part does.*

</details>
