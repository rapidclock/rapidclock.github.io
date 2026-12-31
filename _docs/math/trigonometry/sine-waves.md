---
title: "Sine Waves"
description: "The graph of the sine as the height of a point that goes round, and the four numbers that fit it to anything that swings: amplitude, midline, period and phase. You learn to read them from a formula, a graph or a table of measurements, to write the formula yourself, to tell a phase from a shift in time, and to judge how well a sine wave fits real data."
level: Intermediate
time: 130 min
math: true
prereqs:
  - /math/trigonometry/the-unit-circle/
  - /math/functions/transformations/
next:
  - /math/trigonometry/tangent-and-reciprocal-functions/
---

## The problem

In Berlin the Sun is up for 7 hours and 39 minutes on 21 December, the shortest day of the year, and for 16 hours and 50 minutes on 21 June, the longest. How long is the day on 21 January?

A first guess goes like this. From December to June the day grows by 9 hours and 11 minutes. That takes 182 days, so the day grows by about 3 minutes every day. On 21 January, 31 days after the shortest day, it should be 94 minutes longer: 9 hours and 13 minutes.

The almanac says 8 hours and 29 minutes. The guess is wrong by 44 minutes, and that is far too much for a rule about the Sun.

Here is the almanac for the 21st of each month. The values are for Berlin in 2025, computed from the position of the Sun, with sunrise and sunset as almanacs define them.

| 21st of | Day of the year | Day length | 21st of | Day of the year | Day length |
| --- | --- | --- | --- | --- | --- |
| Jan | 21 | 8:29 | Jul | 202 | 16:05 |
| Feb | 52 | 10:21 | Aug | 233 | 14:20 |
| Mar | 80 | 12:15 | Sep | 264 | 12:16 |
| Apr | 111 | 14:21 | Oct | 294 | 10:15 |
| May | 141 | 16:04 | Nov | 325 | 8:26 |
| Jun | 172 | 16:50 | Dec | 355 | 7:39 |

Look at the steps from one month to the next. From December to January the day gains 50 minutes. From February to March it gains 114 minutes. From May to June it gains 46 minutes. The day length does not climb evenly. It hardly moves near the shortest and the longest day, and it races in March and September.

{% include figure.html name="sw-daylight" caption="The length of the day in Berlin through the year. The dots are the almanac. The dashed zigzag is the first guess. The curve is the model that this lesson builds." %}

The dots lie on a smooth curve that rises, turns over gently, falls and turns again, year after year. You have seen something move like that: the cabin of the big wheel in lesson 6.3 hardly changed its height near the top and the bottom, and it rose fastest when it passed the level of the axle. That is no accident. A year is one turn of the Earth around the Sun.

**What is the shape of this curve, and which numbers fit it to the day in Berlin, to a tone or to the voltage in a socket?**

## Building the idea

### Step 1: The height of a point that goes round

Take the point on the unit circle and let its angle θ grow steadily. Lesson 6.3 defined $$\sin\theta$$ as its height. Now draw that height against the angle.

{% include figure.html name="sw-unroll" caption="The height of the point on the circle, carried over to a graph against the angle. One turn of the point gives one wave." %}

The curve is the **sine wave**. Everything about it can be read from the circle.

| Angle | 0° | 90° | 180° | 270° | 360° |
| --- | --- | --- | --- | --- | --- |
| In radians | 0 | π/2 | π | 3π/2 | 2π |
| sin | 0 | 1 | 0 | −1 | 0 |
| The wave | on the middle line, rising | at the top | on the middle line, falling | at the bottom | as at the start |

These five points are enough for a sketch. Between them the curve is smooth and has these habits:

- **It repeats.** After 360°, or 2π, the point is where it started, so the wave starts again. Lesson 6.3 called 2π the period.
- **It is steepest on the middle line and flat at the top and the bottom.** At 0° the point of the circle is moving straight up, so all of its motion goes into height. At 90° it is moving sideways, and for a moment its height does not change.
- **It is the same above and below.** The half wave from 180° to 360° is the half wave from 0° to 180°, turned upside down, because $$\sin(\theta + 180^\circ) = -\sin\theta$$.

The cosine gives the same curve. Lesson 6.3 showed $$\sin(\theta + 90^\circ) = \cos\theta$$. So the graph of the cosine is the sine wave started a quarter of a turn earlier: it begins at the top.

### Step 2: Amplitude and midline

The plain sine swings between −1 and 1 around the height 0. The day in Berlin swings between 7.65 and 16.83 hours. Two changes of lesson 3.3 make the wave fit: stretch it upwards by a factor A, and lift it by c.

$$y = c + A \sin\theta$$

- c is the **midline**, the height that the wave swings around.
- A is the **amplitude**, the distance from the midline to the top. It is also the distance from the midline to the bottom.

The largest value is $$c + A$$ and the smallest is $$c - A$$. Read the other way, that is how you get the two numbers from measurements:

$$\begin{aligned} &c = \frac{\text{largest} + \text{smallest}}{2} \\[4pt] &A = \frac{\text{largest} - \text{smallest}}{2} \end{aligned}$$

For Berlin, with the longest day of 16.83 hours and the shortest of 7.65 hours:

$$\begin{aligned} &c = \frac{16.83 + 7.65}{2} = 12.24 \text{ h} \\[4pt] &A = \frac{16.83 - 7.65}{2} = 4.59 \text{ h} \end{aligned}$$

The amplitude is half of the full swing. The swing from bottom to top, 9.18 hours here, is 2A.

### Step 3: Period and frequency

The day length is a function of the date, and a tone is a function of time. Their input is a time t, and an angle has to be made out of it.

The **period** T is the time that one full wave takes. In that time the angle must grow by one full turn, 2π. So the angle after the time t is the share $$\tfrac{t}{T}$$ of a turn:

$$y = c + A \sin\!\left(\frac{2\pi\,t}{T}\right)$$

Test it: at $$t = T$$ the angle is 2π, one wave is complete. At $$t = \tfrac{T}{4}$$ the angle is $$\tfrac{\pi}{2}$$, the wave is at its top.

{% include figure.html name="sw-parts" caption="The parts of a wave. The amplitude is measured from the midline, and the period from one top to the next." %}

Two other numbers say the same thing as T.

- The **frequency** $$f = \tfrac{1}{T}$$ is the number of waves in one unit of time. Its unit is the hertz: 1 Hz is one wave a second.
- The **angular frequency** $$\omega = \tfrac{2\pi}{T} = 2\pi f$$ is the angle gained in one unit of time, in radians. It is the ω of lesson 6.1, the turning rate of the point on the circle.

With them the wave is written in three ways that mean the same:

$$\sin\!\left(\frac{2\pi\,t}{T}\right) = \sin(2\pi f\,t) = \sin(\omega t)$$

| Wave | T | f | ω |
| --- | --- | --- | --- |
| The voltage in a European socket | 0.02 s | 50 Hz | 314 rad/s |
| The note A that orchestras tune to | 2.27 ms | 440 Hz | 2,765 rad/s |
| The big wheel of lesson 6.3 | 30 min | 2 turns an hour | 0.209 rad/min |
| The length of the day | 365 days | 1 a year | 0.0172 rad a day |

**The number in front of t is not the frequency.** In $$\sin(4t)$$ the 4 is ω. The period is $$\tfrac{2\pi}{4} = 1.57$$, and the frequency is $$\tfrac{4}{2\pi} = 0.64$$.

### Step 4: Where the wave starts

The wave $$\sin\tfrac{2\pi t}{T}$$ crosses its midline, going up, at $$t = 0$$. The day in Berlin does that around 21 March, day 80 of the year, and not on 1 January. So the wave has to be moved along the time axis.

Lesson 3.3 has the rule: replace t by $$t - t_0$$, and the graph moves to the right by $$t_0$$.

$$y = c + A \sin\!\left(\frac{2\pi\,(t - t_0)}{T}\right)$$

Here $$t_0$$ is a moment when the wave crosses the midline on its way up. That finishes the model for Berlin, with d for the day of the year:

$$L(d) = 12.24 + 4.59 \sin\!\left(\frac{2\pi\,(d - 80)}{365}\right) \text{ hours}$$

For 21 January, $$d = 21$$. The angle is $$\tfrac{2\pi \cdot (21 - 80)}{365} = -1.016$$ rad, which is −58.2°, and its sine is −0.850.

$$\begin{aligned} L(21) &= 12.24 + 4.59 \cdot (-0.850) \\[4pt] &= 8.34 \text{ h} \\[4pt] &= 8 \text{ h } 20 \text{ min} \end{aligned}$$

The almanac has 8:29. The model is 9 minutes off where the straight-line guess was 44 minutes off.

### Step 5: The same shift, written as a phase

Multiply out the bracket of Step 4, with $$\omega = \tfrac{2\pi}{T}$$:

$$\frac{2\pi\,(t - t_0)}{T} = \omega t - \omega t_0$$

The second part is a fixed angle. Call it φ, the **phase**. This gives the form that physics and engineering papers use most:

$$y = c + A \sin(\omega t + \varphi) \qquad\text{with}\qquad \varphi = -\omega\,t_0$$

The phase is the angle that the wave has at $$t = 0$$. It answers the question: where on the circle is the point when the clock starts?

{% include figure.html name="sw-phase" caption="Two waves with the same amplitude and period. The one with its top at the start is ahead by the phase 90°, a quarter of a period. It is the cosine." %}

- A positive φ means that the wave is **ahead**: it reaches its top earlier, and its graph lies further to the left.
- A negative φ means that it is **behind**, or lags.
- The phase is an angle. The shift is a time. They are tied by $$t_0 = -\tfrac{\varphi}{\omega}$$, and mixing them up is the most common mistake with sine waves. Example 3 is about it.

For Berlin, $$\varphi = -\tfrac{2\pi \cdot 80}{365} = -1.377$$ rad, which is −78.9°. At $$d = 0$$, the last day of the old year, the wave is 78.9° before its upward crossing.

A phase is only fixed up to full turns: φ and $$\varphi + 2\pi$$ give the same wave. And a phase of $$\tfrac{\pi}{2}$$ turns the sine into the cosine, so every wave can be written with either. Use the cosine when you know a moment $$t_p$$ at which the wave is at its **top**:

$$y = c + A \cos\!\left(\frac{2\pi\,(t - t_p)}{T}\right)$$

### Step 6: Reading a wave from a graph or a table

Put the steps in the order in which you use them on measurements.

1. **Midline and amplitude** from the largest and the smallest value: half the sum and half the difference.
2. **Period** from the time between two tops, or twice the time from a top to the next bottom.
3. **Start.** Find a top, and write the wave with a cosine. Or find an upward crossing of the midline, and write it with a sine.
4. **Test** the formula at a point that you did not use.

The last move matters. A sine wave is a **model**: a simple curve that you lay over the measurements. Whether it fits is a question that the measurements answer. Here is the model for Berlin against the whole almanac.

| 21st of | Almanac | Model | Off by | 21st of | Almanac | Model | Off by |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Jan | 8:29 | 8:20 | −9 | Jul | 16:05 | 16:12 | +7 |
| Feb | 10:21 | 10:07 | −14 | Aug | 14:20 | 14:28 | +8 |
| Mar | 12:15 | 12:14 | −1 | Sep | 12:16 | 12:07 | −9 |
| Apr | 14:21 | 14:34 | +13 | Oct | 10:15 | 9:52 | −23 |
| May | 16:04 | 16:13 | +9 | Nov | 8:26 | 8:12 | −14 |
| Jun | 16:50 | 16:50 | 0 | Dec | 7:39 | 7:39 | 0 |

"Off by" is the model minus the almanac, in minutes. The model is within a quarter of an hour on most dates and 23 minutes off in October. That is good for a formula with four numbers, and it is not exact, for two reasons that the table shows. The model runs low before the March crossing and high after it, so the real curve is a little less steep there than a sine. And the errors of autumn are larger than those of spring, because the Earth does not move evenly along its path and the two halves of the year are not equally long. A sine wave is the first model for anything that repeats smoothly. Stage 17 shows how adding further sine waves, with shorter periods, takes care of what the first one leaves over.

### Step 7: How fast the wave changes

The opening asked why the day gains so little in January and so much in March. The circle answers it.

Near an upward crossing the angle $$x = \omega\,(t - t_0)$$ is small. For a small angle the height of the point on the unit circle is almost the arc, so $$\sin x \approx x$$, as in lessons 6.1 and 6.2. Then

$$y \approx c + A\,\omega\,(t - t_0)$$

That is a straight line with the slope $$A\omega$$. So **the fastest rate of change of a sine wave is $$A\omega$$, and it happens on the midline.** At the tops and bottoms the rate is zero.

For Berlin, $$A\omega = 4.59 \cdot \tfrac{2\pi}{365} = 0.079$$ hours a day, which is 4.7 minutes a day around 21 March. The almanac gives 4.1 minutes a day there, so the model overshoots, as the table of Step 6 already suggested. The size is right, and the first guess of the opening, 3 minutes every day all year round, is now seen for what it was: an average over a rate that swings between nothing and more than 4 minutes.

## Where the formula comes from

**Why 2π divided by T.** The sine repeats when its angle has grown by 2π, and by nothing less. The angle of the wave is ωt. It has grown by 2π when $$\omega t = 2\pi$$, so $$T = \tfrac{2\pi}{\omega}$$. Turned round, $$\omega = \tfrac{2\pi}{T}$$. This is the stretch of lesson 3.3 along the input axis: multiplying the input by ω squeezes the graph by the factor ω.

**Why the shift is φ divided by ω.** Write the angle as a product:

$$\omega t + \varphi = \omega \left(t + \frac{\varphi}{\omega}\right)$$

The wave with the phase φ does at the time t what the plain wave does at the time $$t + \tfrac{\varphi}{\omega}$$. It is ahead by $$\tfrac{\varphi}{\omega}$$ units of time. The same phase is a short time for a fast wave and a long time for a slow one: a quarter of a turn is 5 ms for the socket and three months for the year.

**Why the cosine is a sine with a head start.** By the quarter-turn rule of lesson 6.3, $$\sin(\theta + \tfrac{\pi}{2}) = \cos\theta$$. So $$A \cos(\omega t) = A \sin(\omega t + \tfrac{\pi}{2})$$: a phase of a quarter turn.

**A minus sign is a phase too.** By the half-turn rule, $$-\sin\theta = \sin(\theta + \pi)$$. So $$-A \sin(\omega t)$$ is a wave with the amplitude A and the phase π. The amplitude is a distance and is never negative.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Think of the point on the circle. The amplitude is the radius. The midline is the height of the centre. ω is how fast the point turns, and one turn takes T, so ωT is 2π. The phase is the angle at which the point stands when the clock starts. For any formula, find the moment when the bracket is 0: that is where the plain sine would begin.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The voltage in a socket

Between the two contacts of a European socket the voltage, in volts, is

$$v(t) = 325 \sin(100\pi\,t)$$

with the time t in seconds. Read off the amplitude, the period and the frequency. What is the voltage 3 ms after the start, and when does it reach 200 V for the first two times?

**Asked.** Amplitude, period and frequency, the value $$v(0.003)$$, and the first two times with $$v = 200$$.

**Plan.** Compare with $$A \sin(\omega t)$$: the number in front of the sine is A, and the number in front of t is ω. Then $$T = \tfrac{2\pi}{\omega}$$ and $$f = \tfrac{1}{T}$$. For the value, work out the angle in radians first. For the times, go from the sine back to the angle, and remember from lesson 6.3 that one value of the sine belongs to two angles in each turn.

**Work.** The amplitude is 325 V. The angular frequency is $$\omega = 100\pi = 314.2$$ rad/s.

$$\begin{aligned} &T = \frac{2\pi}{100\pi} = 0.02 \text{ s} = 20 \text{ ms} \\[4pt] &f = \frac{1}{0.02} = 50 \text{ Hz} \end{aligned}$$

At 3 ms the angle is $$100\pi \cdot 0.003 = 0.942$$ rad, which is 54°.

$$v(0.003) = 325 \cdot \sin 0.942 = 325 \cdot 0.809 = 262.9 \text{ V}$$

For 200 V the sine must be $$\tfrac{200}{325} = 0.6154$$. The calculator gives the angle 0.6629 rad. The second angle with the same sine is $$\pi - 0.6629 = 2.4787$$ rad. The angle is $$100\pi\,t$$, so divide by 100π:

$$\begin{aligned} &t_1 = \frac{0.6629}{100\pi} = 2.11 \text{ ms} \\[4pt] &t_2 = \frac{2.4787}{100\pi} = 7.89 \text{ ms} \end{aligned}$$

**Close.** The wave is at its top a quarter of a period after the start, at 5 ms. The two times lie evenly on both sides of it: $$\tfrac{2.11 + 7.89}{2} = 5.00$$ ms. The value at 3 ms, between the first crossing of 200 V and the top, is between 200 V and 325 V. A calculator in degree mode would have given $$\sin 0.942^\circ = 0.016$$ and 5 V, which is not believable so close to the top.

The label on the socket says 230 V and not 325 V. Problem 12 shows where the 230 comes from.

{% include figure.html name="sw-mains" caption="One period of the voltage. The level of 200 V is crossed on the way up at 2.11 ms and on the way down at 7.89 ms." %}

**Answer:** amplitude 325 V, period 20 ms, frequency 50 Hz. The voltage is 262.9 V at 3 ms, and it is 200 V at 2.11 ms and at 7.89 ms.

### Example 2: A formula for breathing

A resting adult breathes 12 times a minute. The air in the lungs swings between 2.4 litres, at the end of breathing out, and 2.9 litres, at the end of breathing in. These are typical values. Start the clock at the end of breathing out. Write the volume as a sine wave, and find it one second later.

**Asked.** A formula $$V(t)$$ for the volume in litres, with t in seconds, and the value $$V(1)$$.

**Plan.** Midline and amplitude from the largest and the smallest value. The period from the number of breaths in a minute. Then the start: the wave is at its lowest at $$t = 0$$, so find where it is at its top or where it crosses the midline upwards.

**Work.**

$$\begin{aligned} &c = \frac{2.9 + 2.4}{2} = 2.65 \text{ L} \\[4pt] &A = \frac{2.9 - 2.4}{2} = 0.25 \text{ L} \\[4pt] &T = \frac{60}{12} = 5 \text{ s} \end{aligned}$$

Your move: find the moment of the upward crossing, write the formula and work out $$V(1)$$. Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

The wave is at its bottom at $$t = 0$$. A quarter of a period later, at $$t_0 = 1.25$$ s, it crosses the midline on its way up.

$$V(t) = 2.65 + 0.25 \sin\!\left(\frac{2\pi\,(t - 1.25)}{5}\right)$$

At $$t = 1$$ the angle is $$\tfrac{2\pi \cdot (-0.25)}{5} = -0.314$$ rad, and its sine is −0.309.

$$V(1) = 2.65 + 0.25 \cdot (-0.309) = 2.57 \text{ L}$$

</details>

**Close.** Test the formula where the answer is known. At $$t = 0$$ the angle is $$-\tfrac{\pi}{2}$$, the sine is −1 and $$V = 2.40$$ L. At $$t = 2.5$$ the angle is $$\tfrac{\pi}{2}$$ and $$V = 2.90$$ L. After one second the lungs have taken in 0.17 L of the 0.5 L, a third of the breath in two fifths of the time for breathing in: the wave starts slowly, as it should at a bottom. In phase form the angle is $$\tfrac{2\pi t}{5} - \tfrac{\pi}{2}$$, so the phase is $$-\tfrac{\pi}{2}$$, and the same wave can be written as $$2.65 - 0.25 \cos\tfrac{2\pi t}{5}$$.

{% include figure.html name="sw-breath" caption="Two breaths. The wave starts at its lowest point and crosses the midline upwards after 1.25 s." %}

**Answer:** $$V(t) = 2.65 + 0.25 \sin\tfrac{2\pi (t - 1.25)}{5}$$ litres, and $$V(1) = 2.57$$ L.

### Example 3: Off the usual path. The model in another form

A program for drawing waves wants the four numbers c, A, ω and φ of the form $$c + A \sin(\omega d + \varphi)$$. Give them for the day in Berlin, where the model of Step 4 is

$$L(d) = 12.24 + 4.59 \sin\!\left(\frac{2\pi\,(d - 80)}{365}\right)$$

Then test your numbers on the longest day, $$d = 172$$. Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

The midline and the amplitude stay: $$c = 12.24$$ and $$A = 4.59$$. The angular frequency is the factor in front of d:

$$\omega = \frac{2\pi}{365} = 0.017214 \text{ rad a day}$$

Multiply out the bracket to see the phase.

$$\frac{2\pi\,(d - 80)}{365} = \omega d - \omega \cdot 80 = \omega d - 1.377$$

So $$\varphi = -1.377$$ rad.

**Check.** On day 172 the angle is $$0.017214 \cdot 172 - 1.377 = 1.584$$ rad. That is close to $$\tfrac{\pi}{2} = 1.571$$, the top of the wave, as it should be on the longest day. Its sine is 1.000, and $$L = 12.24 + 4.59 = 16.83$$ hours.

**The wrong turn.** The model has an 80 in it, and the form has a place for a shift. So the pull is to write $$\varphi = -80$$:

$$12.24 + 4.59 \sin(0.017214\,d - 80)$$

On day 172 this gives an angle of −77.04 rad and a day of 7.66 hours. The longest day of the year has come out as short as the shortest. On day 80, where the wave should be on its midline, it gives 12.62 hours.

The 80 is a number of days. Inside the sine there is room only for angles. A shift in time becomes an angle when it is multiplied by ω, and then 80 days turn into 1.377 rad.

*How to notice:* check the units inside the bracket. ωd is in radians, so φ must be in radians, and a phase of 80 rad would be more than twelve full turns. Then test the formula at a date where you know the answer.

**Answer:** c = 12.24 h, A = 4.59 h, ω = 0.017214 rad a day and φ = −1.377 rad.

</details>

## What people get wrong

- **A shift in time used as a phase.** Example 3. *How to notice:* the phase is ω times the shift. Test the formula at a known moment.
- **The number in front of t taken for the frequency.** In $$\sin(4t)$$ the frequency is $$\tfrac{4}{2\pi}$$. *How to notice:* one wave is complete when the whole bracket has grown by 2π.
- **The full swing taken for the amplitude.** A tide that rises and falls by 4 m has the amplitude 2 m. *How to notice:* the amplitude is measured from the midline.
- **The sign of the shift.** $$\sin(\omega t + \varphi)$$ with a positive φ lies further to the **left**: the wave is early. *How to notice:* ask when the bracket is 0. With a positive φ that happens at a negative time.
- **Degrees inside ωt.** With ω in rad/s the angle ωt is in radians. *How to notice:* at a quarter of the period the plain wave must be at its top.
- **A negative amplitude.** $$-8 \sin(\dots)$$ has the amplitude 8 and starts downwards. *How to notice:* an amplitude is a distance.
- **The midline forgotten when solving for a time.** To find when $$c + A \sin(\dots)$$ equals a value, first subtract c and divide by A. *How to notice:* the sine itself must come out between −1 and 1.
- **The model taken for the truth.** A sine wave through the top and the bottom of the data can still be a quarter of an hour off in between. *How to notice:* test against values that were not used for the fit.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** For each wave give the amplitude, the midline, the period, the frequency and the range of its values. Say also where it is at $$t = 0$$ and which way it is going.

- (a) $$y = 3 \sin(2t)$$
- (b) $$y = 0.5 \sin\tfrac{2\pi t}{12} + 2$$
- (c) $$y = 5 \cos(100\pi\,t)$$
- (d) $$y = 20 - 8 \sin\tfrac{\pi t}{6}$$

<details class="check" markdown="1">
<summary>Solution</summary>

| | A | Midline | T | f | Range | At t = 0 |
| --- | --- | --- | --- | --- | --- | --- |
| (a) | 3 | 0 | π ≈ 3.14 | 1/π ≈ 0.318 | −3 to 3 | on the midline, rising |
| (b) | 0.5 | 2 | 12 | 1/12 ≈ 0.083 | 1.5 to 2.5 | on the midline, rising |
| (c) | 5 | 0 | 0.02 | 50 | −5 to 5 | at the top |
| (d) | 8 | 20 | 12 | 1/12 ≈ 0.083 | 12 to 28 | on the midline, falling |

For the periods: (a) $$\tfrac{2\pi}{2} = \pi$$. (b) The angle is $$\tfrac{2\pi t}{12}$$, a full turn at $$t = 12$$. (c) $$\tfrac{2\pi}{100\pi} = 0.02$$. (d) $$\omega = \tfrac{\pi}{6}$$, so $$T = \tfrac{2\pi}{\pi/6} = 12$$.

In (d) the amplitude is 8 and not −8. The minus sign turns the wave upside down, so it starts downwards.

**Check.** (d) A quarter of a period after the start, at $$t = 3$$: $$20 - 8 \sin\tfrac{\pi}{2} = 12$$, the bottom. That fits a wave that starts downwards.

**Answer:** as in the table.

</details>

**2.** Sketch one period of $$y = 2 \sin\tfrac{\pi t}{4} + 1$$ from its five key points. What is the value at $$t = 1$$?

<details class="check" markdown="1">
<summary>Solution</summary>

The midline is 1 and the amplitude is 2, so the wave runs between −1 and 3. The period is $$\tfrac{2\pi}{\pi/4} = 8$$. The key points are a quarter of a period apart.

| t | 0 | 2 | 4 | 6 | 8 |
| --- | --- | --- | --- | --- | --- |
| Angle | 0 | π/2 | π | 3π/2 | 2π |
| y | 1 | 3 | 1 | −1 | 1 |

At $$t = 1$$ the angle is $$\tfrac{\pi}{4}$$, which is 45°: $$y = 2 \cdot 0.707 + 1 = 2.41$$.

**Check.** The value at $$t = 1$$ lies between the midline, 1, and the top, 3, and it is above the half-way mark of 2. A sine wave rises fastest at the start, so it has done more than half of its climb in half of the time.

**Answer:** the points (0, 1), (2, 3), (4, 1), (6, −1) and (8, 1), and $$y(1) = 2.41$$.

</details>

**3.** A wave has the amplitude 4, the period 10 and the midline −1. Write its formula if

- (a) it is on the midline and rising at $$t = 0$$;
- (b) it is at its top at $$t = 0$$;
- (c) it is at its bottom at $$t = 0$$;
- (d) it is on the midline and rising at $$t = 3$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$y = -1 + 4 \sin\tfrac{2\pi t}{10}$$

(b) $$y = -1 + 4 \cos\tfrac{2\pi t}{10}$$

(c) $$y = -1 - 4 \cos\tfrac{2\pi t}{10}$$

(d) $$y = -1 + 4 \sin\tfrac{2\pi (t - 3)}{10}$$

**Check.** Put in the moment that was given. (a) $$-1 + 4 \cdot 0 = -1$$, the midline. (b) $$-1 + 4 \cdot 1 = 3$$, the top. (c) $$-1 - 4 = -5$$, the bottom. (d) At $$t = 3$$ the bracket is 0, and a little later it is positive, so the wave is rising through −1.

**Answer:** as above. Other forms are right too. For example (c) is also $$-1 + 4 \sin\tfrac{2\pi (t - 2.5)}{10}$$.

</details>

**4.** Phase and shift.

- (a) By how much time is $$\sin(2t + \tfrac{\pi}{3})$$ ahead of $$\sin(2t)$$?
- (b) Write $$\sin(3t - 1.2)$$ as a plain sine wave that has been moved. Which way, and how far?
- (c) A wave has the period 8 and the amplitude 2. What is its value at $$t = 3$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2t + \tfrac{\pi}{3} = 2\,(t + \tfrac{\pi}{6})$$. The wave is ahead by $$\tfrac{\pi}{6} \approx 0.524$$ units of time. The phase $$\tfrac{\pi}{3}$$ is a sixth of a turn, and the period is π, so the head start is a sixth of π.

(b) $$3t - 1.2 = 3\,(t - 0.4)$$. It is $$\sin(3t)$$ moved to the right by 0.4: it is 0.4 units of time late.

(c) It cannot be decided. Period and amplitude do not say where the midline is or where the wave starts. All that can be said is that the value is within 2 of the midline.

**Check.** (a) The first wave is on its midline, rising, when its bracket is 0, at $$t = -0.524$$. The second is there at $$t = 0$$. The first is the earlier one.

**Answer:** (a) π/6 ≈ 0.524. (b) To the right by 0.4. (c) Not enough is given: the midline and the phase are missing.

</details>

### In the wild

**5.** Orchestras tune to the note A, a tone of 440 Hz.

- (a) How long is one period?
- (b) The A one octave higher has twice the frequency. What is its period?
- (c) A compact disc stores 44,100 measured values of the sound pressure every second. How many values does it have for one period of the tone of 440 Hz? How many for a tone of 15,000 Hz?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$T = \tfrac{1}{440} = 0.00227$$ s, which is 2.27 ms.

(b) The frequency is 880 Hz and the period is $$\tfrac{1}{880}$$ s, 1.14 ms. Twice the frequency is half the period.

(c) $$\tfrac{44{,}100}{440} = 100.2$$ values for each period of the low tone. For the high tone there are $$\tfrac{44{,}100}{15{,}000} = 2.94$$ values, fewer than three points for each wave.

**Check.** (a) 440 periods of 2.27 ms take $$440 \cdot 2.27 = 999$$ ms, one second up to the rounding.

Three points for a whole wave seem far too few to draw it. The paper section shows that they are enough, and where the limit lies.

**Answer:** (a) 2.27 ms. (b) 1.14 ms. (c) About 100 values, and 2.94 values.

</details>

**6.** The mean temperature of the day in a town, through the year, is modelled by

$$T(d) = 9.5 + 10.5 \sin\!\left(\frac{2\pi\,(d - 110)}{365}\right)$$

in degrees Celsius, with d for the day of the year.

- (a) Which are the warmest and the coldest day by this model, and how warm are they?
- (b) What does the model give for 15 January?
- (c) On how many days of the year is the mean temperature above 15 °C?
- (d) When does the temperature rise fastest, and how fast?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The midline is 9.5 °C and the amplitude 10.5 °C. The wave crosses the midline upwards on day 110 and is at its top a quarter of a year later, on day $$110 + 91.25 = 201.25$$, which is 20 July: 20.0 °C. The bottom is half a year after the top, on day 383.75. That is day 18.75 of the next year, 19 January: −1.0 °C.

(b) For $$d = 15$$ the angle is $$\tfrac{2\pi \cdot (15 - 110)}{365} = -1.635$$ rad, which is −93.7°. Its sine is −0.998, and $$T = 9.5 - 10.5 \cdot 0.998 = -1.0$$ °C.

(c) $$T > 15$$ means $$10.5 \sin(\dots) > 5.5$$, so the sine must be above 0.5238. The calculator gives 31.59°, and the second angle is $$180^\circ - 31.59^\circ = 148.41^\circ$$. In days after day 110:

$$\frac{31.59}{360} \cdot 365 = 32.0 \qquad\qquad \frac{148.41}{360} \cdot 365 = 150.5$$

The temperature is above 15 °C from day 142.0 to day 260.5, which is 118 days, from 22 May to 17 September.

(d) On the midline, going up: around day 110, 20 April. The rate is $$A\omega = 10.5 \cdot \tfrac{2\pi}{365} = 0.18$$ °C a day, about 1.3 °C a week.

**Check.** (b) 15 January is four days before the coldest day, so the value must be very close to the bottom, −1.0 °C. (c) The warm stretch has to be centred on the warmest day: $$\tfrac{142.0 + 260.5}{2} = 201.25$$.

**Answer:** (a) 20 July with 20.0 °C and 19 January with −1.0 °C. (b) −1.0 °C. (c) About 118 days. (d) Around 20 April, by 0.18 °C a day.

</details>

**7.** After a bump the body of a car bounces up and down on its springs. For the first moments the damping can be left out, and its height above the rest position is

$$x(t) = 4 \sin(2\pi \cdot 1.2 \cdot t)$$

in centimetres, with t in seconds.

- (a) How long does one bounce take?
- (b) Where is the body after 0.1 s and after 0.5 s?
- (c) How fast is it moving at the most, and where is it at that moment?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The form is $$\sin(2\pi f t)$$ with $$f = 1.2$$ Hz. The period is $$\tfrac{1}{1.2} = 0.83$$ s.

(b) At 0.1 s the angle is $$2\pi \cdot 0.12 = 0.754$$ rad, and $$x = 4 \cdot 0.685 = 2.74$$ cm. At 0.5 s the angle is $$2\pi \cdot 0.6 = 3.770$$ rad, which is 216°, in the third quadrant with the reference angle 36°: $$x = -4 \sin 36^\circ = -2.35$$ cm.

(c) The fastest rate is $$A\omega = 4 \cdot 2\pi \cdot 1.2 = 30.2$$ cm/s, by Step 7. It is reached on the midline, when the body passes its rest position.

**Check.** (b) 0.5 s is 0.6 of a period. The wave is in its lower half between 0.5 and 1 period, so the value must be negative.

**Answer:** (a) 0.83 s. (b) 2.74 cm above and 2.35 cm below the rest position. (c) 30.2 cm/s, in the rest position.

</details>

**8.** At a place on the latitude 50° north the height of the Sun above the horizon at noon is close to

$$h(d) = 40^\circ + 23.44^\circ \cdot \sin\!\left(\frac{2\pi\,(d - 80)}{365}\right)$$

- (a) How high does the noon Sun stand at midsummer and at midwinter?
- (b) How high does it stand on 4 February, day 35?
- (c) How long is the noon shadow of an upright stick of 1 m at midsummer and at midwinter?
- (d) The midline is 90° minus the latitude: that is the height of the noon Sun on the two days when it stands straight above the equator. The amplitude, 23.44°, is a number that belongs to the Earth as a whole. Which one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Top and bottom: $$40^\circ + 23.44^\circ = 63.44^\circ$$ and $$40^\circ - 23.44^\circ = 16.56^\circ$$.

(b) The angle of the wave is $$\tfrac{2\pi \cdot (35 - 80)}{365} = -0.775$$ rad, which is −44.4°. Its sine is −0.699.

$$h = 40^\circ - 23.44^\circ \cdot 0.699 = 23.6^\circ$$

(c) The stick, its shadow and the ray of the Sun make a right triangle, as in lesson 6.2. The stick is opposite to the height of the Sun and the shadow is adjacent.

$$\frac{1}{\tan 63.44^\circ} = 0.50 \text{ m} \qquad\qquad \frac{1}{\tan 16.56^\circ} = 3.36 \text{ m}$$

(d) 23.44° is the tilt of the Earth's axis. In June the northern end of the axis leans towards the Sun by that angle, and the noon Sun stands straight above the latitude 23.44° north. In December it leans away by the same angle. Through the year the Sun's noon height swings by that much to both sides of what it is at the two equinoxes.

**Check.** (b) 4 February is half way between midwinter and the spring equinox in time. The height is not half way between 16.56° and 40°, which would be 28.3°. It is lower, 23.6°, because the wave leaves its bottom slowly. Two angles are in play here: the angle of the wave, which measures the date, and the height of the Sun, which is the output. Only the first goes into the sine.

**Answer:** (a) 63.44° and 16.56°. (b) 23.6°. (c) 0.50 m and 3.36 m. (d) 23.44°, the tilt of the Earth's axis.

</details>

**9.** Two microphones stand 0.20 m apart, in line with a loudspeaker, so that the sound passes one and then the other. The loudspeaker gives a pure tone of 500 Hz. Sound travels at 343 m/s.

- (a) How much later does the sound reach the second microphone?
- (b) By which phase does the second signal lag behind the first? Give it as a share of a period, in degrees and in radians.
- (c) What is the lowest frequency at which the two signals are exactly opposite?
- (d) At 1,715 Hz the two signals look the same. Why, and what does that mean for measuring a delay by a phase?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{0.20}{343} = 0.000583$$ s, which is 0.583 ms.

(b) The period is $$\tfrac{1}{500}$$ s, 2 ms. The delay is $$\tfrac{0.583}{2} = 0.2915$$ of a period. As an angle that is $$0.2915 \cdot 360^\circ = 104.9^\circ$$, or $$0.2915 \cdot 2\pi = 1.83$$ rad.

(c) Opposite means half a period late, or one and a half, or two and a half. The lowest frequency has the longest period, and that is the case of one half: $$\tfrac{T}{2} = \tfrac{0.20}{343}$$ s. So $$f = \tfrac{1}{T} = \tfrac{343}{2 \cdot 0.20} = 857.5$$ Hz.

(d) At 1,715 Hz the period is $$\tfrac{1}{1{,}715}$$ s, which is 0.583 ms, exactly the delay. The second signal is a full turn behind, and a wave that is a full turn behind is the same wave. So a phase gives a delay only up to whole periods. To measure a delay by a phase you must already know that it is shorter than one period.

**Check.** (b) By the formula of Step 5, phase is ω times the shift: $$2\pi \cdot 500 \cdot 0.000583 = 1.83$$ rad.

**Answer:** (a) 0.583 ms. (b) 0.2915 of a period, 104.9°, 1.83 rad. (c) 857.5 Hz. (d) The delay is one whole period, and a phase cannot tell that from no delay.

</details>

**10.** The figure shows a wave. Its marked top is at $$t = 2$$ with the value 7, and the next bottom is at $$t = 8$$ with the value −1.

{% include figure.html name="sw-graph" caption="A wave with one top and the next bottom marked." %}

- (a) Write the wave with a cosine.
- (b) Write it with a sine.
- (c) What is its value at $$t = 0$$ and at $$t = 5$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Midline $$\tfrac{7 + (-1)}{2} = 3$$ and amplitude $$\tfrac{7 - (-1)}{2} = 4$$. From a top to the next bottom is half a period, so $$T = 2 \cdot (8 - 2) = 12$$. The top is at $$t = 2$$.

$$y = 3 + 4 \cos\!\left(\frac{2\pi\,(t - 2)}{12}\right)$$

(b) The upward crossing is a quarter of a period before the top, at $$t = 2 - 3 = -1$$.

$$y = 3 + 4 \sin\!\left(\frac{2\pi\,(t + 1)}{12}\right)$$

(c) At $$t = 0$$ the sine form has the angle $$\tfrac{2\pi}{12} = 30^\circ$$: $$y = 3 + 4 \cdot 0.5 = 5$$. At $$t = 5$$ the cosine form has the angle $$\tfrac{2\pi \cdot 3}{12} = 90^\circ$$: $$y = 3 + 4 \cdot 0 = 3$$.

**Check.** The two forms must agree. At $$t = 0$$ the cosine form has the angle −60°: $$3 + 4 \cdot 0.5 = 5$$. And $$t = 5$$ is half way between the top at 2 and the bottom at 8, where the wave must be on its midline, 3.

**Answer:** (a) $$3 + 4 \cos\tfrac{2\pi (t - 2)}{12}$$. (b) $$3 + 4 \sin\tfrac{2\pi (t + 1)}{12}$$. (c) 5 and 3.

</details>

### Stretch

**11.** Find the mistake. A lab report says: "The signal is $$y = \sin(4t)$$, with t in seconds. Its frequency is 4 Hz, so its period is 0.25 s."

- (a) What is wrong?
- (b) What are the frequency and the period?
- (c) Write a signal that does have the frequency 4 Hz.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The 4 is the angular frequency ω, in radians a second. It was read as the number of waves a second.

(b) One wave is complete when $$4t = 2\pi$$: $$T = \tfrac{2\pi}{4} = 1.571$$ s, and $$f = \tfrac{1}{T} = \tfrac{4}{2\pi} = 0.637$$ Hz.

(c) $$y = \sin(2\pi \cdot 4 \cdot t) = \sin(8\pi\,t)$$, where the number in front of t is 25.13.

**Check.** After the claimed period of 0.25 s the angle of $$\sin(4t)$$ is 1 rad, about 57°. The wave has not even reached its first top, which is at 90°.

**Answer:** (a) ω was taken for f. (b) 0.637 Hz and 1.571 s. (c) sin(8πt).

</details>

**12.** Why the socket says 230 V. A heater turns voltage into heat at a rate that goes with the **square** of the voltage. So what counts for the heating is the average of $$v^2$$, and the label gives the steady voltage that would heat equally well.

- (a) Take the twelve angles 0°, 30°, 60°, up to 330°. Work out $$\sin^2$$ of each and take the average.
- (b) Show without numbers that the average of $$\sin^2$$ over a full period is exactly $$\tfrac{1}{2}$$.
- (c) The voltage is $$325 \sin(100\pi\,t)$$. What is the average of its square, and which steady voltage has the same square?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sines are 0, 0.5, 0.866, 1, 0.866, 0.5, and then the same six with a minus sign. Their squares are

$$\begin{aligned} &0, \ 0.25, \ 0.75, \ 1, \ 0.75, \ 0.25, \ 0, \ 0.25, \\[4pt] &\quad \ 0.75, \ 1, \ 0.75, \ 0.25 \end{aligned}$$

The sum is 6, and the average is $$\tfrac{6}{12} = 0.5$$.

(b) For every angle $$\sin^2\theta + \cos^2\theta = 1$$. So the average of $$\sin^2$$ and the average of $$\cos^2$$ add up to 1. The cosine is the sine moved by a quarter of a period, so over a full period $$\cos^2$$ takes the same values as $$\sin^2$$, only earlier, and the two averages are equal. Two equal numbers with the sum 1 are $$\tfrac{1}{2}$$ each. This is the idea of problem 12 of lesson 6.3 again.

(c) $$v^2 = 325^2 \sin^2(100\pi\,t)$$, with the average $$\tfrac{325^2}{2} = 52{,}812.5$$. The steady voltage with that square is

$$\sqrt{52{,}812.5} = \frac{325}{\sqrt 2} = 229.8 \text{ V}$$

That is the 230 V on the label. It is called the effective value, and for every sine wave that swings around 0 it is the amplitude divided by $$\sqrt 2$$.

**Check.** The other way round: $$230 \cdot \sqrt 2 = 325.3$$ V, the amplitude. And the effective value must lie between 0 and the top of 325 V, nearer to the top, because the wave spends much of its time near its extremes.

**Answer:** (a) 0.5. (b) The averages of sin² and cos² are equal and add up to 1. (c) 52,812.5, and 229.8 V.

</details>

**13.** A wave that travels. Waves on a large lake pass a pier. Their crests are 25 m apart, one crest passes every 4 s, and each crest is 0.6 m above the level of the still water. With x for the distance along the lake in metres and t for the time in seconds, the height of the water is

$$y(x, t) = 0.6 \sin\!\left(\frac{2\pi\,x}{25} - \frac{2\pi\,t}{4}\right)$$

- (a) Stand at the place $$x = 0$$. What do you see as time goes by?
- (b) Take a photograph at $$t = 0$$. What does it show?
- (c) A crest is where the bracket is $$\tfrac{\pi}{2}$$. Where is that crest at the time t, and how fast does it move?
- (d) Give the rule that ties the speed to the distance between the crests and to the period. Test it on the note A of problem 5, with sound at 343 m/s.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$y(0, t) = 0.6 \sin(-\tfrac{2\pi t}{4}) = -0.6 \sin\tfrac{2\pi t}{4}$$. The water goes up and down with the amplitude 0.6 m and the period 4 s.

(b) $$y(x, 0) = 0.6 \sin\tfrac{2\pi x}{25}$$. A sine wave along the lake, frozen. It repeats every 25 m. A period in space has its own name, the **wavelength**.

(c) Set the bracket equal to $$\tfrac{\pi}{2}$$ and solve for x. Dividing by 2π first:

$$\frac{x}{25} - \frac{t}{4} = \frac{1}{4} \qquad\text{so}\qquad x = 6.25 + 6.25\,t$$

At $$t = 0$$ the crest is at 6.25 m, and it moves 6.25 m further every second. Its speed is 6.25 m/s.

(d) In one period the crest moves on by exactly one wavelength, so that the picture looks as before. So

$$\text{speed} = \frac{\text{wavelength}}{\text{period}} = \text{wavelength} \cdot \text{frequency}$$

Here $$\tfrac{25}{4} = 6.25$$ m/s. For the note A: the wavelength is $$\tfrac{343}{440} = 0.78$$ m.

**Check.** (c) Put the crest back into the formula at $$t = 1$$: it should be at $$x = 12.5$$. The bracket is $$\tfrac{2\pi \cdot 12.5}{25} - \tfrac{2\pi}{4} = \pi - \tfrac{\pi}{2} = \tfrac{\pi}{2}$$, and the height is 0.6 m.

A minus sign between the two parts makes the wave run towards larger x, and a plus sign makes it run the other way. Formulas of this shape describe sound, light and radio waves.

**Answer:** (a) An up and down with the period 4 s. (b) A sine wave in space with the wavelength 25 m. (c) At x = 6.25 + 6.25t, moving at 6.25 m/s. (d) Speed is wavelength by period, and the note A is 0.78 m long.

</details>

## In a paper

C. E. Shannon, "Communication in the Presence of Noise", Proceedings of the IRE, volume 37, 1949, pages 10 to 21.

A sound is a smooth curve in time. A computer can store only a list of numbers. Every digital recording, telephone call and photograph rests on a claim about when a list of numbers is as good as the curve. Shannon states it as the first theorem of this paper:

> Theorem 1: If a function f(t) contains no frequencies higher than W cps, it is completely determined by giving its ordinates at a series of points spaced 1/2W seconds apart.

"cps" is cycles per second, today's hertz. The ordinates are the values of the function. So the theorem says: if every sine wave inside a signal has a frequency below W, then measuring the signal 2W times a second loses nothing. A little more than two values for each period of the fastest wave is enough. Shannon adds his reason in one sentence:

> The intuitive justification is that, if f(t) contains no frequencies higher than W, it cannot change to a substantially new value in a time less than one-half cycle of the highest frequency, that is, 1/2W.

Step 7 put a number on that: a sine wave with the amplitude A cannot change faster than Aω.

The proof needs Stage 17. What can be done now is to watch the limit at work. Measure 8 times a second, at the times $$t = \tfrac{k}{8}$$ for $$k = 0, 1, 2, \dots$$ Then $$\tfrac{1}{2W} = \tfrac{1}{8}$$, so the theorem covers frequencies below $$W = 4$$ Hz. (The edge itself is lost, although Shannon's sentence seems to let it in. A sine of exactly 4 Hz has the value $$\sin(\pi k) = 0$$ at every one of these moments, and the list cannot tell it from silence.) Take a wave of 7 Hz, which is outside that range, and work out what the eight measurements in one second are.

$$\begin{aligned} \sin\!\left(2\pi \cdot 7 \cdot \frac{k}{8}\right) &= \sin\!\left(2\pi k - \frac{2\pi k}{8}\right) \\[4pt] &= \sin\!\left(-\frac{2\pi k}{8}\right) \\[4pt] &= -\sin\!\left(2\pi \cdot 1 \cdot \frac{k}{8}\right) \end{aligned}$$

The first step writes $$\tfrac{7}{8}$$ as $$1 - \tfrac{1}{8}$$. The second drops k full turns. The third is the mirror in the x-axis. All three are rules of lesson 6.3. The result: at the moments of measuring, the wave of 7 Hz has exactly the values of a wave of 1 Hz turned upside down.

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Angle of the 7 Hz wave | 0° | 315° | 630° | 945° | 1,260° | 1,575° | 1,890° | 2,205° |
| Its value | 0 | −0.707 | −1 | −0.707 | 0 | 0.707 | 1 | 0.707 |
| −sin of the 1 Hz wave | 0 | −0.707 | −1 | −0.707 | 0 | 0.707 | 1 | 0.707 |

{% include figure.html name="sw-alias" caption="A wave of 7 Hz, measured 8 times a second. The measured points lie on a slow wave of 1 Hz, and nothing in the measurements tells the two apart." %}

The list of numbers cannot say which of the two waves it came from. A player that turns the list back into sound will produce the slow one. Engineers call this aliasing. It is why the wheels of a coach in a film can seem to turn slowly backwards: the camera measures 24 times a second, and the spokes turn too fast for that.

The compact disc of problem 5 measures 44,100 times a second. By the theorem that covers every frequency below 22,050 Hz, a little above the highest tones that people hear. The 2.94 values for each period of a tone of 15,000 Hz looked too few, and they are more than the two that the theorem asks for. Before the measuring, a filter removes everything above the limit, so that no fast wave can pass itself off as a slow one.

## In code

Optional. Nothing later depends on it.

```python
"""Sine waves: a model for the length of the day."""

import math

ALMANAC = {
    21: "8:29", 52: "10:21", 80: "12:15", 111: "14:21",
    141: "16:04", 172: "16:50", 202: "16:05", 233: "14:20",
    264: "12:16", 294: "10:15", 325: "8:26", 355: "7:39",
}


def wave(t, midline, amplitude, period, start):
    """A sine wave that crosses its midline, going up, at the time start."""
    angle = 2 * math.pi * (t - start) / period
    return midline + amplitude * math.sin(angle)


def minutes(text):
    """The number of minutes in a time written as hours:minutes."""
    hours, mins = text.split(":")
    return 60 * int(hours) + int(mins)


def errors(start):
    """Model minus almanac in minutes, for each day of the table."""
    result = []
    for day, shown in ALMANAC.items():
        model = round(60 * wave(day, 12.24, 4.59, 365, start))
        result.append((day, shown, model, model - minutes(shown)))
    return result


if __name__ == "__main__":
    for day, shown, model, off in errors(80):
        clock = f"{model // 60:2d}:{model % 60:02d}"
        print(f"{day:3d} {shown:>5} {clock} {off:+3d}")
    print("worst", max(abs(off) for _, _, _, off in errors(80)))
```

```text
 21  8:29  8:20  -9
 52 10:21 10:07 -14
 80 12:15 12:14  -1
111 14:21 14:34 +13
141 16:04 16:13  +9
172 16:50 16:50  +0
202 16:05 16:12  +7
233 14:20 14:28  +8
264 12:16 12:07  -9
294 10:15  9:52 -23
325  8:26  8:12 -14
355  7:39  7:39  +0
worst 23
```

This is the table of Step 6: the day of the year, the almanac, the model and the difference in minutes.

**Your turn.** The start of the wave was set to day 80 by eye. Try every start from day 60 to day 100. Which one makes the worst difference smallest, and how large is it then?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def worst(start):
    """The largest difference in minutes, for a wave starting at start."""
    return max(abs(off) for _, _, _, off in errors(start))


best = min(range(60, 101), key=worst)
print(best, worst(best))
```

```text
81 19
```

Moving the start by one day brings the worst difference down from 23 to 19 minutes. It also makes the model worse in February and August. A fit is a trade, and this search is the smallest example of what Stage 14 does with care.

</details>
