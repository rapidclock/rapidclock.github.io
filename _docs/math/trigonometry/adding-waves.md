---
title: "Adding Waves"
description: "A noise-cancelling headphone plays the noise upside down, and the two waves add up to silence. If the copy comes a tenth of a millisecond late, a low hum still vanishes and a high tone gets louder. This lesson finds the rule behind that. Two waves of one frequency always add up to one wave, and you learn to find its amplitude and its timing, to cancel a wave, to say what is left when the cancelling is not exact, and to hear what two different frequencies do together."
level: Intermediate
time: 130 min
math: true
prereqs:
  - /math/trigonometry/angle-sums/
  - /math/trigonometry/any-triangle/
next:
  - /math/trigonometry/vectors-in-the-plane/
---

## The problem

A noise-cancelling headphone has a small microphone on the outside of each ear cup. The microphone picks up the noise, and the electronics play the same wave through the speaker, turned upside down. Where the noise pushes the air, the speaker pulls. Wave plus upside-down wave is silence.

The electronics need a little time for this. Suppose the upside-down wave reaches the ear 0.1 ms late. That is a ten-thousandth of a second, and it does not sound like much. Here is what it does to two noises:

| noise | what the ear gets |
| --- | --- |
| the hum of an engine, 100 Hz | 6% of the noise |
| a whistle, 2000 Hz | 118% of the noise |

The hum is almost gone. The whistle is louder than it would be with the headphone switched off. The same headphone, the same delay, and the result is the opposite.

{% include figure.html name="wav-headphone" caption="The noise, the upside-down copy that comes 0.1 ms late, and their sum. At 100 Hz the copy is almost exactly opposite and little is left. At 2000 Hz the same delay is a fifth of a period, and the sum is larger than the noise." %}

So what do you get when two waves meet? The first guess is that amplitudes add: 1 + 1 = 2. The second guess, for an upside-down wave, is that they subtract: 1 − 1 = 0. The table shows 0.06 and 1.18. Both guesses are wrong, and they are wrong because they ignore the timing between the two waves.

This lesson finds the rule. It has one picture at its centre, two arrows that turn together, and that picture answers all of the following:

- what a sine wave plus a cosine wave is
- what two waves of the same frequency add up to, for any amplitudes and any timing
- how to cancel a wave, and how much is left when the timing is a little off
- what two waves of different frequencies do together

## Building the idea

### Step 1: Waves add point by point

When two sounds reach your ear at once, the air pressure there is the sum of the two pressures, moment by moment. Two voltages in series add in the same way, and so do two swells on water. To add two waves, add their heights at each moment. Nothing more is meant by "adding waves".

Try it with the two simplest waves, $$\sin x$$ and $$\cos x$$. Take eight angles and add:

| x | sin x | cos x | sum |
| --- | --- | --- | --- |
| 0° | 0 | 1 | 1 |
| 45° | 0.707 | 0.707 | 1.414 |
| 90° | 1 | 0 | 1 |
| 135° | 0.707 | −0.707 | 0 |
| 180° | 0 | −1 | −1 |
| 225° | −0.707 | −0.707 | −1.414 |
| 270° | −1 | 0 | −1 |
| 315° | −0.707 | 0.707 | 0 |

Plot the sums and join them. The curve looks like a sine wave. It has the same period as the two waves that went in. Its highest point is 1.414, at 45°, and it crosses zero at 135° on the way down.

{% include figure.html name="wav-pointwise" caption="The heights of sin x and cos x are added at each angle. The sum is again a wave with the same period. It is taller than either, and its peak lies between their peaks." %}

A sine wave with the amplitude 1.414 that crosses zero on the way down at 135° would be $$1.414\,\sin(x + 45°)$$. Test the guess at an angle that is not in the table, 30°:

$$\begin{aligned} \sin 30° + \cos 30° &= 0.5 + 0.866 = 1.366 \\[4pt] 1.414 \cdot \sin 75° &= 1.414 \cdot 0.9659 = 1.366 \end{aligned}$$

It fits. Two things about this sum deserve a question.

- **The amplitude is 1.414, and not 2.** Each wave has the amplitude 1, but they do not reach their peaks at the same moment. When the sine is at its top, the cosine is at zero.
- **The sum is exactly a sine wave.** A table of eight values cannot show that. The next step shows why it must be so.

### Step 2: Two arrows that turn together

Lesson 6.4 built the sine wave from a point that goes round a circle: $$\sin x$$ is the height of the point at the angle x. Draw an arrow from the centre to the point. Then a wave is the height of the tip of a turning arrow, and each property of the wave is a property of the arrow:

| the wave $$A\,\sin(x + \varphi)$$ | the arrow |
| --- | --- |
| amplitude A | its length |
| the angle $$x + \varphi$$ | the direction in which it points |
| phase φ | how far it is ahead of an arrow that started at 0° |

The wave $$\sin x$$ is an arrow of length 1 at the angle x. The wave $$\cos x$$ is the same as $$\sin(x + 90°)$$, by the turning rule of lesson 6.7. So it is an arrow of length 1 that is a quarter turn ahead of the first.

Now add the heights. Pick the second arrow up and put its tail on the tip of the first, without turning it. The far tip of this chain lies as high as the two heights together: the first arrow climbs $$\sin x$$, and the second climbs $$\cos x$$ more.

{% include figure.html name="wav-arrows" caption="The arrow for sin x, with the arrow for cos x placed on its tip. The far tip is as high as the two heights together. As x grows, the whole chain turns as one stiff piece, so the thick arrow from the centre to the far tip keeps its length and its lead." %}

Let x grow. Both arrows turn at the same rate, so the corner between them stays a right angle, and the chain turns about the centre like a stiff piece of bent wire. Draw one more arrow, from the centre straight to the far tip. It is part of the stiff piece. So:

- its length never changes
- it turns at the same rate as the two arrows
- it stays ahead of the first arrow by the same angle

Its tip is the far tip of the chain, so its height is the sum of the two waves. And the height of the tip of a turning arrow of fixed length is a sine wave. **That is the reason: the sum of the two waves is one wave, because the two arrows make one arrow.**

For $$\sin x + \cos x$$ the chain has two sides of length 1 and a right angle between them. The arrow that closes it is the diagonal of a square. Its length is $$\sqrt{1^2 + 1^2} = 1.414$$, and it is 45° ahead of the first arrow. That gives $$1.414\,\sin(x + 45°)$$, the guess of Step 1, without a table.

<div class="callout callout-tip" markdown="1">
**The whole lesson in one line.** Waves of the same frequency add like arrows placed tip to tail. The length of the closing arrow is the amplitude of the sum, and its direction is the phase of the sum.
</div>

### Step 3: The recipe for a sin x + b cos x

Give the two waves any sizes: $$a\,\sin x + b\,\cos x$$. The first arrow now has the length a, and the second has the length b and is a quarter turn ahead. Freeze the picture at x = 0. The first arrow points along the horizontal axis and ends at (a, 0). The second points straight up from there. So the far tip of the chain is the point (a, b).

{% include figure.html name="wav-recipe" caption="At x = 0 the chain for 3 sin x + 4 cos x ends at the point (3, 4). The closing arrow has the length 5 and points in the direction 53.13°. Those two numbers are the amplitude and the phase of the sum." %}

The closing arrow runs from the centre to the point (a, b). Call its length R and its direction φ. Then

$$a\,\sin x + b\,\cos x = R\,\sin(x + \varphi)$$

$$R = \sqrt{a^2 + b^2}$$

and φ is the direction of the point (a, b). When a is positive, $$\varphi = \arctan\tfrac{b}{a}$$. For any signs, φ is the angle that lesson 6.6 called $$\operatorname{atan2}(b, a)$$.

Take $$3\,\sin x + 4\,\cos x$$. The point is (3, 4), so

$$R = \sqrt{9 + 16} = 5 \quad\text{and}\quad \varphi = \arctan\tfrac{4}{3} = 53.13°$$

$$3\,\sin x + 4\,\cos x = 5\,\sin(x + 53.13°)$$

Test it at two angles, as you should every time. At x = 0° the left side is 4, and the right side is $$5 \cdot \sin 53.13° = 4$$. At x = 90° the left side is 3, and the right side is $$5 \cdot \sin 143.13° = 5 \cdot 0.6 = 3$$.

**Negative parts.** The recipe is the same, but the point (a, b) now lies in another quarter of the plane, and the arctangent alone does not know which. Here are the four waves with the parts ±3 and ±4:

| wave | point (a, b) | direction φ | one wave |
| --- | --- | --- | --- |
| 3 sin x + 4 cos x | (3, 4) | 53.13° | 5 sin(x + 53.13°) |
| −3 sin x + 4 cos x | (−3, 4) | 126.87° | 5 sin(x + 126.87°) |
| −3 sin x − 4 cos x | (−3, −4) | −126.87° | 5 sin(x − 126.87°) |
| 3 sin x − 4 cos x | (3, −4) | −53.13° | 5 sin(x − 53.13°) |

{% include figure.html name="wav-quadrants" caption="The four points with the parts ±3 and ±4. All four arrows have the length 5. A calculator's arctangent of 4/(−3) is −53.13°, which is the direction of the point (3, −4) and not of (−3, 4)." %}

For the second row a calculator gives $$\arctan\tfrac{4}{-3} = -53.13°$$. That is the direction of the point (3, −4), on the opposite side of the centre. The wave $$5\,\sin(x - 53.13°)$$ is $$3\,\sin x - 4\,\cos x$$, which is the exact negative of the wave you wanted. Lesson 6.6 met the same trap with a helicopter that flew the wrong way. The cure is also the same: look where the point lies, and test x = 0.

**The cosine form.** The same wave can be written as a cosine. Since $$\sin u = \cos(u - 90°)$$,

$$5\,\sin(x + 53.13°) = 5\,\cos(x - 36.87°)$$

This form shows the peak at once: a cosine is at its top when its angle is 0, so the peak is at x = 36.87°. Use whichever form answers your question faster. Both describe the same arrow.

### Step 4: Backwards, every wave is a sine part plus a cosine part

Read the recipe from right to left. Any wave $$R\,\sin(x + \varphi)$$ is an arrow of length R in the direction φ at x = 0. The tip of that arrow is a point, and the point has two coordinates. By lesson 6.3 they are

$$a = R\,\cos\varphi \quad\text{and}\quad b = R\,\sin\varphi$$

So every wave, whatever its delay, can be written as so much sine plus so much cosine:

$$R\,\sin(x + \varphi) = (R\cos\varphi)\,\sin x + (R\sin\varphi)\,\cos x$$

This is the sum formula of lesson 6.8, read as a statement about waves. The number a is called the **sine part** of the wave and b its **cosine part**. For example

$$10\,\sin(x + 30°) = 8.66\,\sin x + 5\,\cos x$$

because $$10 \cdot \cos 30° = 8.66$$ and $$10 \cdot \sin 30° = 5$$. A wave with the phase 0° is all sine. A wave with the phase 90° is all cosine. Any other wave is a mix, and the mix tells the phase.

A wave of a given frequency can therefore be described in two ways, and each way needs two numbers:

| description | the two numbers | good for |
| --- | --- | --- |
| amplitude and phase | R and φ | seeing the size and the timing |
| sine part and cosine part | a and b | adding |

The second column of this table is the reason for the whole step. **Parts add.** If you add two waves, the sine part of the sum is the sum of the sine parts, and the same holds for the cosine parts. Amplitudes do not add, and phases do not add. So the way to add waves is: split each into its parts, add the parts, and put the result together with the recipe of Step 3. Step 6 does this.

This also keeps a promise of lesson 6.8. Its tone detector multiplied the incoming signal by a sine and by a cosine and averaged. Twice the first average is the sine part a of the tone, and twice the second is its cosine part b. The amplitude of the tone is then $$\sqrt{a^2 + b^2}$$, whatever the delay was. Radio engineers call the two parts I and Q, and every digital radio works with them. Problem 10 shows how.

### Step 5: What the single wave tells you at a glance

The form $$a\,\sin x + b\,\cos x$$ hides almost everything. How large does it get? When? Does it ever reach a given value? The form $$R\,\sin(x + \varphi)$$ answers each of these in a line.

**Largest and smallest value.** A sine runs between −1 and 1. So $$3\,\sin x + 4\,\cos x$$ runs between −5 and 5. It never reaches 7, although 3 + 4 = 7. The two parts are never at their tops together.

**When.** The peak comes where the angle $$x + \varphi$$ is 90°. For $$5\,\sin(x + 53.13°)$$ that is x = 36.87°. The wave is zero where $$x + \varphi$$ is 0° or 180°, so at x = −53.13° and x = 126.87°, and again after every full turn.

**The equation a sin x + b cos x = c.** Lesson 6.9 solved $$\sin x + \cos x = 1$$ by squaring, got four candidates and had to throw two of them out. Now write the left side as one wave, $$1.414\,\sin(x + 45°)$$. The equation becomes

$$\sin(x + 45°) = \frac{1}{1.4142} = 0.7071$$

The angle $$x + 45°$$ is 45° or 135°, plus full turns. So x is 0° or 90°, plus full turns. Those are the true solutions and nothing else. No squaring was needed, and no false candidate came in.

The same line also says when there is no solution at all. The equation $$3\,\sin x + 4\,\cos x = 6$$ asks a wave of amplitude 5 to reach 6. It cannot. In general the equation has a solution only if c lies between −R and R.

**A best angle.** Lesson 6.9 asked at which angle θ a rope should rise so that it drags a crate with the least pull. The pull was smallest where $$\cos\theta + 0.75\,\sin\theta$$ is largest. The lesson handed you the form $$1.25\,\cos(\theta - 36.87°)$$ for it and asked you only to check it. Now you can find it yourself. The sine part is 0.75 and the cosine part is 1, so

$$\begin{aligned} &R = \sqrt{0.75^2 + 1^2} = 1.25 \\[4pt] &\text{and}\quad \varphi = \arctan\tfrac{1}{0.75} = 53.13° \end{aligned}$$

The wave $$1.25\,\sin(\theta + 53.13°)$$ peaks where $$\theta + 53.13° = 90°$$, at θ = 36.87°. No search was needed.

### Step 6: Any two waves of one frequency

Two loudspeakers play the same tone. One wave reaches your seat with the amplitude A and the other with the amplitude B, and the second is ahead of the first by the angle δ. This δ is the **phase difference** of the two waves. What is the amplitude of the sum?

Draw the arrows. The first has the length A. The second has the length B and is turned by δ against the first. Put the second on the tip of the first. The two arrows and the closing arrow make a triangle, and it is the kind of triangle that lesson 6.10 solved: two sides and the angle between them.

{% include figure.html name="wav-triangle" caption="Waves with the amplitudes 3 and 5 that are 60° apart. The second arrow turns 60° away from the direction of the first, so the angle inside the triangle is 120°. The closing arrow has the length 7." %}

Look at the angle with care. The second arrow turns away from the direction of the first by δ. The angle inside the triangle, at the joint, is what is left of a straight line: $$180° - \delta$$. The law of cosines gives

$$R^2 = A^2 + B^2 - 2AB\cos(180° - \delta)$$

and since $$\cos(180° - \delta) = -\cos\delta$$, by the mirror rule of lesson 6.7,

$$R^2 = A^2 + B^2 + 2AB\cos\delta$$

**The sign is a plus.** It is the law of cosines with the outside angle in place of the inside angle. Check the formula against three cases that you know without it:

| phase difference | the arrows | the formula gives | amplitude |
| --- | --- | --- | --- |
| δ = 0° | in a line, same way | $$A^2 + B^2 + 2AB$$ | A + B |
| δ = 90° | at a right angle | $$A^2 + B^2$$ | $$\sqrt{A^2 + B^2}$$, Step 3 |
| δ = 180° | in a line, opposite | $$A^2 + B^2 - 2AB$$ | the difference of A and B |

Waves with δ = 0° are called **in phase**, or in step. Waves with δ = 180° are in **opposite phase**. For the amplitudes 3 and 5 the sum has these amplitudes:

| δ | 0° | 60° | 90° | 120° | 180° |
| --- | --- | --- | --- | --- | --- |
| R | 8 | 7 | 5.83 | 4.36 | 2 |

For δ = 60° the arithmetic is $$9 + 25 + 30 \cdot 0.5 = 49$$, so R = 7. The triangle of the arrows has the sides 3, 5 and 7 and an angle of 120°. You met this triangle in lesson 6.10.

So the amplitude of a sum is not fixed by the two amplitudes. It can be anything between their difference and their sum, and **the phase difference decides**. That is what the two guesses of the opening missed.

**Equal amplitudes.** When both waves have the amplitude A, the formula becomes shorter. With the formula of lesson 6.8 for lowering a power, $$1 + \cos\delta = 2\cos^2\tfrac{\delta}{2}$$:

$$\begin{aligned} &R^2 = 2A^2\,(1 + \cos\delta) = 4A^2\cos^2\tfrac{\delta}{2} \\[4pt] &\text{so}\quad R = 2A\,\cos\tfrac{\delta}{2} \end{aligned}$$

for δ between 0° and 180°. In units of A:

| δ | 0° | 60° | 90° | 120° | 150° | 180° |
| --- | --- | --- | --- | --- | --- | --- |
| R | 2 | 1.732 | 1.414 | 1 | 0.518 | 0 |

Look at 120°. Two equal waves a third of a period apart add up to a wave that is exactly as large as each of them. The arrows make a triangle with three equal sides.

**The phase of the sum.** The law of cosines gives the amplitude. For the phase, use the parts of Step 4. Take $$3\,\sin x + 5\,\sin(x + 60°)$$:

| wave | sine part | cosine part |
| --- | --- | --- |
| 3 sin x | 3 | 0 |
| 5 sin(x + 60°) | 5 · cos 60° = 2.5 | 5 · sin 60° = 4.330 |
| sum | 5.5 | 4.330 |

The recipe of Step 3 turns the sum into one wave:

$$\begin{aligned} R &= \sqrt{5.5^2 + 4.330^2} = \sqrt{30.25 + 18.75} = 7 \\[4pt] \varphi &= \arctan\tfrac{4.330}{5.5} = 38.21° \end{aligned}$$

So $$3\,\sin x + 5\,\sin(x + 60°) = 7\,\sin(x + 38.21°)$$. The amplitude agrees with the law of cosines. The sum is ahead of the first wave by 38.21°, which lies between 0° and 60°, and nearer to the larger wave. This road works for any number of waves: the parts of a hundred waves add as easily as the parts of two.

### Step 7: Cancelling, and what a small error leaves

To cancel a wave, add a wave of the same amplitude in opposite phase. The two arrows point in opposite directions, and the chain returns to the centre. An upside-down wave is such a wave: $$-\sin x = \sin(x + 180°)$$.

Now let the upside-down copy come late. A delay is a fraction of a period, and one period is one full turn of the arrow. So a delay Δt at the frequency f turns the copy's arrow back by the angle

$$\varepsilon = 360° \cdot f \cdot \Delta t$$

The two arrows are no longer opposite. They are $$180° - \varepsilon$$ apart. With the formula for equal amplitudes, and with $$\cos(90° - u) = \sin u$$:

$$R = 2A\,\cos\frac{180° - \varepsilon}{2} = 2A\,\sin\frac{\varepsilon}{2}$$

{% include figure.html name="wav-leftover" caption="Left: two arrows that are almost opposite. The chain misses the centre by the short thick arrow, and its length is what is left of the wave. Right: what is left of a tone when the upside-down copy comes 0.1 ms late, for each frequency. Above the level 1 the headphone makes the noise louder." %}

Here is the headphone of the opening, with its delay of 0.1 ms. The last column is what is left, as a fraction of the noise:

| frequency | the delay as an angle ε | what is left, 2 sin(ε/2) |
| --- | --- | --- |
| 100 Hz | 3.6° | 0.063 |
| 200 Hz | 7.2° | 0.126 |
| 500 Hz | 18° | 0.313 |
| 1000 Hz | 36° | 0.618 |
| 1667 Hz | 60° | 1.000 |
| 2000 Hz | 72° | 1.176 |
| 5000 Hz | 180° | 2.000 |

The first row is $$360° \cdot 100 \cdot 0.0001 = 3.6°$$ and $$2 \cdot \sin 1.8° = 0.063$$. Now the table of the opening can be read.

- **The same delay is a different angle at each frequency.** A tenth of a millisecond is a hundredth of the period of the hum and a fifth of the period of the whistle. The arrows care about the angle, and the clock time means nothing to them.
- **At 60° nothing is gained.** Two arrows of length 1 that are 120° apart leave an arrow of length 1. From 1667 Hz up to 8333 Hz, where ε has grown to 300°, this headphone adds noise. At 10,000 Hz the copy comes one whole period late. For a steady tone that is no delay at all, and the tone is cancelled again.
- **At 180° the noise is doubled.** The "upside-down" copy is half a period late and has turned into an exact copy.

This is why such headphones take away the drone of an engine and do little against voices and clatter. Their electronics work on the low tones. The high tones are left to the padding of the ear cup.

How exact must the timing be? For a leftover of a tenth, $$2\sin\tfrac{\varepsilon}{2} = 0.1$$, so $$\tfrac{\varepsilon}{2} = \arcsin 0.05 = 2.866°$$ and ε = 5.73°. That is 1/63 of a period. Cancelling to a tenth needs the timing right to within a sixty-third of a period, at every frequency that is to be cancelled.

**The wrong size.** Timing is one way to miss. The other is amplitude. If the copy has 0.9 of the size of the noise and perfect timing, the arrows are opposite and 0.1 is left. With both errors at once, the general formula of Step 6 applies, with the phase difference $$180° - \varepsilon$$. Its cosine is $$-\cos\varepsilon$$, so for the hum of 100 Hz

$$\begin{aligned} R &= \sqrt{1 + 0.81 - 1.8\cos 3.6°} \\[4pt] &= \sqrt{1.81 - 1.79645} \\[4pt] &= 0.116 \end{aligned}$$

The timing alone left 0.063 and the size alone 0.1. Together they leave 0.116. For this hum the headphone would gain more from a better match of the size than from faster electronics.

### Step 8: Two frequencies, and beats

So far both arrows turned at the same rate, and the triangle was stiff. Now strike two tuning forks, one of 440 Hz and one of 444 Hz. Their arrows turn at different rates. In each second the faster one makes 444 turns and the slower one 440, so the faster arrow gains 4 turns on the slower. The angle between them is no longer fixed. It grows steadily, by 4 full turns each second.

By Step 6 the length of the closing arrow depends on that angle. So the sum is a wave whose amplitude keeps changing:

- When the faster arrow passes the slower one, the two are in phase, and the sum is as large as it can be.
- Half a lap later the two are opposite, and for equal amplitudes the sum is zero.

The faster arrow passes the slower one 4 times in each second. So the sound swells and fades 4 times in each second. These swells are called **beats**, and their rate is the difference of the two frequencies:

$$f_{\text{beat}} = f_2 - f_1$$

{% include figure.html name="wav-beats" caption="Two waves of 10 and 12 cycles in the time shown, and their sum. Where the two are in step the sum is twice as tall, and where they are opposite it vanishes. The dashed outline is the slow factor of the product. The sum swells twice in this time, which is the difference 12 − 10." %}

A formula says the same. Step 9 will show that a sum of two sines is twice the sine of the half sum times the cosine of the half difference. For the two forks, with t in seconds:

$$\begin{aligned} &\sin(2\pi \cdot 444\,t) + \sin(2\pi \cdot 440\,t) \\[4pt] &\quad = 2\,\cos(2\pi \cdot 2\,t)\,\sin(2\pi \cdot 442\,t) \end{aligned}$$

Read the right side as a tone of 442 Hz, the mean of the two, with an amplitude that changes slowly: $$2\cos(2\pi \cdot 2\,t)$$. That slow factor has the frequency 2 Hz, which is half of the difference. But the ear does not hear the sign of the factor. The sound is loud when the factor is near 2 and loud again when it is near −2. So there are two swells in each cycle of the slow factor, and 4 swells in a second.

**Tuning by beats.** A piano tuner strikes a fork and a string together and listens. Fast beats mean that the string is far off. As the tuner turns the pin, the beats become slower, and when they stop, the two frequencies are equal. Few people can tell 440 Hz from 441 Hz when they hear one after the other. Anyone can count one beat a second.

**Unequal amplitudes.** If the two waves have the amplitudes A and B, the closing arrow swings between A + B, when they are in phase, and the difference of A and B, when they are opposite. The sound swells and fades but never goes silent. Example 2 finds this in the tides of the sea.

### Step 9: Sums into products

The formula behind the beats is one of four, and you can rebuild all of them from the sum formulas of lesson 6.8. The idea is to describe two angles u and v by their mean and by half of their difference:

$$m = \frac{u + v}{2} \quad\text{and}\quad d = \frac{u - v}{2}$$

Then $$u = m + d$$ and $$v = m - d$$. The mean is where the two angles are, and d is how far each lies from the mean. Now expand:

$$\begin{aligned} \sin(m + d) &= \sin m\cos d + \cos m\sin d \\[4pt] \sin(m - d) &= \sin m\cos d - \cos m\sin d \end{aligned}$$

Add the two lines, and the second terms cancel. Subtract them, and the first terms cancel. The cosine gives two more in the same way:

| sum or difference | product |
| --- | --- |
| $$\sin u + \sin v$$ | $$2\,\sin m\,\cos d$$ |
| $$\sin u - \sin v$$ | $$2\,\cos m\,\sin d$$ |
| $$\cos u + \cos v$$ | $$2\,\cos m\,\cos d$$ |
| $$\cos u - \cos v$$ | $$-2\,\sin m\,\sin d$$ |

Do not learn the table by heart. Keep the idea, mean and half difference, and rebuild a line when you need it. Test what you rebuilt with numbers: for u = 90° and v = 30° the first line says $$1 + 0.5 = 2 \cdot \sin 60° \cdot \cos 30° = 2 \cdot 0.866 \cdot 0.866 = 1.5$$.

These formulas are used in three ways.

- **To find zeros.** A product is zero where a factor is zero. Lesson 6.9 solved $$\sin x = \sin a$$ with the second line. In the same way $$\sin 5x - \sin x = 2\cos 3x\,\sin 2x$$, and the zeros can be read off the two factors.
- **To see beats.** A sum of two tones is a tone at the mean frequency times a slow factor at half the difference.
- **To see that a wave has two descriptions.** Lesson 6.8 read the same formulas from right to left and found that the product of a 5 Hz wave and a 3 Hz wave is a 2 Hz wave plus an 8 Hz wave. Both readings are true at once. A tone of 442 Hz that swells 4 times a second and two steady tones of 440 Hz and 444 Hz are the same sound. Neither is the "real" one. Problem 13 shows what that means for a radio station.

One warning. The recipe of Step 3 and the triangle of Step 6 are for waves of one frequency. Two different frequencies never add up to one steady sine wave. For equal amplitudes their sum is a product, and for all amplitudes the size of the sum keeps moving.

## Where the formula comes from

The steps argued with arrows. Here are the same results from the formulas of lesson 6.8, so that nothing rests on a drawing.

**The recipe.** Claim: for any numbers a and b that are not both zero, there is one positive R and one direction φ with

$$a\,\sin x + b\,\cos x = R\,\sin(x + \varphi) \quad\text{for every } x$$

Take the point (a, b) of the plane. It has a distance R from the origin, $$R = \sqrt{a^2 + b^2}$$, and a direction φ. Lesson 6.3 defined the sine and the cosine of any angle by exactly such a point:

$$a = R\,\cos\varphi \quad\text{and}\quad b = R\,\sin\varphi$$

This holds in every quarter of the plane, with the right signs. Put it into the left side and use the sum formula for the sine:

$$\begin{aligned} &a\,\sin x + b\,\cos x \\[4pt] &\quad = R\,(\cos\varphi\,\sin x + \sin\varphi\,\cos x) \\[4pt] &\quad = R\,\sin(x + \varphi) \end{aligned}$$

That is the claim. No other pair will do. If $$R\,\sin(x + \varphi)$$ equals the left side for every x, then x = 0° gives $$R\sin\varphi = b$$ and x = 90° gives $$R\cos\varphi = a$$, and those two say that R and φ are the distance and the direction of the point (a, b).

**Two waves.** Split $$A\,\sin(x + \alpha) + B\,\sin(x + \beta)$$ into parts. The sine part and the cosine part of the sum are

$$\begin{aligned} &a = A\cos\alpha + B\cos\beta \\[4pt] &\text{and}\quad b = A\sin\alpha + B\sin\beta \end{aligned}$$

By the recipe the sum is one wave with $$R^2 = a^2 + b^2$$. Square both and add:

$$\begin{aligned} R^2 &= A^2(\cos^2\alpha + \sin^2\alpha) + B^2(\cos^2\beta + \sin^2\beta) \\[4pt] &\quad + 2AB\,(\cos\alpha\cos\beta + \sin\alpha\sin\beta) \\[4pt] &= A^2 + B^2 + 2AB\,\cos(\beta - \alpha) \end{aligned}$$

The first two brackets are 1, and the last is the cosine of a difference, from lesson 6.8. With $$\delta = \beta - \alpha$$ this is the formula of Step 6. The law of cosines was not used, so the two roads check each other.

**Any number of waves.** The same splitting works for three waves or for a thousand. Each has a sine part and a cosine part, the parts add, and the two totals make one wave. So **any sum of sine waves of one frequency is a sine wave of that frequency**, or it is zero. Other shapes do not behave like this. Two square waves that are a little apart add up to a staircase, and not to a square wave. This is the reason why sine waves are the natural building blocks for sound, light and alternating current.

**Sums into products.** Step 9 gave this proof in full: write the two angles as $$m + d$$ and $$m - d$$, expand with the sum formulas, and add or subtract.

<div class="callout callout-tip" markdown="1">
**Look at the method.** Every wave was split into the same two ingredients, a sine and a cosine. The ingredients were added, and the result was put together again. Stage 7 packs the two ingredients into one complex number, and then adding waves is adding numbers. Stage 17 uses the same splitting to take any signal apart into sine waves.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A coil and a resistor

A resistor and a coil are connected in series to a supply of 50 Hz, so one period lasts 20 ms. The same current flows through both. Let x be the angle of the current's wave, one full turn in each period. An oscilloscope shows these voltages:

- across the resistor, $$120\,\sin x$$ volts, in step with the current
- across the coil, $$50\,\cos x$$ volts, a quarter of a period ahead of the current

A coil always runs a quarter period ahead in this way, if its wire has no resistance of its own. The calculus stages show why. The voltage across both parts together is the sum of the two, moment by moment.

- (a) Write the total voltage as one wave.
- (b) A student expects an amplitude of 120 + 50 = 170 V across both. What does the oscilloscope show, and why?
- (c) How long after the start of the current's wave does the total voltage reach its peak?
- (d) At which times in the first period is the total voltage exactly 65 V?

**Asked.** One wave from a sine part and a cosine part, then the time of its peak, and an equation.

**Plan.** The recipe of Step 3 with the point (120, 50). The peak is where the angle of the single wave is 90°. For (d), divide by the amplitude and solve for the angle. A full turn is 20 ms, so an angle x is the time $$\tfrac{x}{360°} \cdot 20$$ ms.

**Work.** (a) The point (120, 50) lies in the first quarter.

$$\begin{aligned} &R = \sqrt{120^2 + 50^2} = \sqrt{16900} = 130 \\[4pt] &\text{and}\quad \varphi = \arctan\tfrac{50}{120} = 22.62° \end{aligned}$$

The total voltage is $$130\,\sin(x + 22.62°)$$ volts.

(b) The oscilloscope shows 130 V. The two peaks are a quarter of a period apart. When the resistor's voltage is at its top, 120 V, the coil's is at zero.

{% include figure.html name="wav-circuit" caption="The voltage across the resistor, across the coil, and across both. The total has the amplitude 130 V and not 170 V, and its peak comes 22.62° before the peak of the resistor's voltage." %}

(c) The peak is where $$x + 22.62° = 90°$$, so x = 67.38°. As a time that is $$\tfrac{67.38}{360} \cdot 20 = 3.74$$ ms.

(d) The equation is $$130\,\sin(x + 22.62°) = 65$$, so $$\sin(x + 22.62°) = 0.5$$. While x runs from 0° to 360°, the angle $$x + 22.62°$$ runs from 22.62° to 382.62°. In that window the sine is 0.5 at 30° and at 150°. So x = 7.38° or x = 127.38°, and the times are

$$\tfrac{7.38}{360} \cdot 20 = 0.41 \text{ ms} \quad\text{and}\quad \tfrac{127.38}{360} \cdot 20 = 7.08 \text{ ms}$$

**Close.** Check the peak with the two original waves at x = 67.38°:

$$\begin{aligned} &120 \cdot \sin 67.38° + 50 \cdot \cos 67.38° \\[4pt] &\quad = 120 \cdot 0.9231 + 50 \cdot 0.3846 \\[4pt] &\quad = 110.77 + 19.23 = 130.00 \end{aligned}$$

At the peak of the total, neither part is at its own peak. The resistor gives 110.77 of its 120 V and the coil 19.23 of its 50 V. Electricians draw the triangle with the sides 120, 50 and 130 and call it a voltage triangle. It is the triangle of arrows of Step 3.

**Answer:** (a) $$130\,\sin(x + 22.62°)$$ volts. (b) 130 V, because the two peaks do not come at the same moment. (c) After 3.74 ms. (d) At 0.41 ms and at 7.08 ms.

### Example 2: Spring tides and neap tides

The tide in a harbour is, in a first picture, the sum of two waves. The Moon raises one with a period of 12.42 hours, and the Sun raises one with a period of 12.00 hours. In this harbour the Moon's wave has the amplitude 1.5 m and the Sun's wave 0.5 m. The periods are the real ones. The amplitudes are round numbers for a made-up harbour, and in most real harbours the Moon's wave is the larger one too.

- (a) How far above the mean level does the high water rise when the two waves are in phase? And when they are in opposite phase?
- (b) How many days pass from one time when the waves are in phase to the next?
- (c) What is the amplitude of the tide 3 days after the waves were in phase?
- (d) How many days after the waves were in phase has the amplitude fallen to 1.5 m, the amplitude of the Moon's wave alone?

**Asked.** Two waves of slightly different frequencies and unequal amplitudes: the size of their beats, the time between beats, and the amplitude at a given point of a beat.

**Plan.** Two arrows, 1.5 long and 0.5 long. The Sun's arrow turns a little faster and slowly gains on the Moon's. For (a), put the arrows in a line. For (b), find how long the faster arrow needs to gain one full turn. For (c) and (d), find the angle between the arrows on that day and use the formula of Step 6. The angle changes by only a few degrees during one tide, so on any one day the triangle of arrows is nearly stiff.

**Work.** (a) In phase: 1.5 + 0.5 = 2.0 m. In opposite phase: 1.5 − 0.5 = 1.0 m.

(b) The Sun's arrow makes $$\tfrac{1}{12}$$ of a turn in each hour and the Moon's $$\tfrac{1}{12.42}$$. In each hour the Sun's arrow gains

$$\frac{1}{12} - \frac{1}{12.42} = \frac{12.42 - 12}{12 \cdot 12.42} = \frac{0.42}{149.04} \text{ of a turn}$$

So one full turn takes $$\tfrac{149.04}{0.42} = 354.9$$ hours, which is 14.79 days.

Your move: find the angle between the two arrows 3 days after they were in phase, and from it the amplitude for (c). Then turn the formula round for (d). Then open.

<details class="check" markdown="1">
<summary>The next step</summary>

(c) In 14.79 days the angle grows by 360°. After 3 days it is $$\delta = 360° \cdot \tfrac{3}{14.79} = 73.02°$$. With the formula of Step 6:

$$\begin{aligned} R^2 &= 1.5^2 + 0.5^2 + 2 \cdot 1.5 \cdot 0.5 \cdot \cos 73.02° \\[4pt] &= 2.5 + 1.5 \cdot 0.2920 \\[4pt] &= 2.938 \end{aligned}$$

So $$R = \sqrt{2.938} = 1.71$$ m.

(d) Now R is given and δ is wanted. $$1.5^2 = 2.5 + 1.5\cos\delta$$ gives

$$\cos\delta = \frac{2.25 - 2.5}{1.5} = -0.16667 \quad\text{so}\quad \delta = 99.59°$$

As a time that is $$\tfrac{99.59}{360} \cdot 14.79 = 4.09$$ days.

</details>

{% include figure.html name="wav-tides" caption="The amplitude of the tide in the harbour over 30 days. It swings between 2.0 m, when the arrows of the Moon's wave and the Sun's wave point the same way, and 1.0 m, when they are opposite. It never falls to zero, because the two arrows are not equally long." %}

**Close.** The tides with the large amplitude are called spring tides and those with the small amplitude neap tides. The name has nothing to do with the season: they come every 14.79 days in this picture. With the Moon's period to more digits, 12.4206 hours, the same sum gives 14.77 days. That is half of the 29.53 days from one new moon to the next. It should be: the arrows are in phase when the Sun, the Earth and the Moon stand in a line, and that happens at new moon and at full moon.

Look at (d) once more. At 99.59° the Sun's wave adds nothing to the size of the tide, although it is still there. At a right angle it still adds a little: $$\sqrt{2.25 + 0.25} = 1.58$$ m. Real harbours add more waves to these two, and their spring tides come a day or two after the new and the full moon. The two arrows give the rhythm and the sizes.

**Answer:** (a) 2.0 m and 1.0 m. (b) 14.79 days. (c) 1.71 m. (d) 4.09 days.

### Example 3: Off the usual path. A wheel out of balance

A workshop balances a car wheel. A wheel is out of balance when one spot of the rim is heavier than the rest. The machine spins the wheel on an axle. The heavy spot pulls outwards on the axle, along the line from the centre to the spot, and this pull goes round with the wheel. A sensor in the machine feels the upward part of the pull.

The wheel carries a painted mark, and the machine counts the turning angle θ of the mark from the level position. If the heavy spot sits at the angle φ ahead of the mark and pulls with the force R, then it stands at the angle $$\theta + \varphi$$, and the upward part of its pull is $$R\,\sin(\theta + \varphi)$$. The machine measures the sine part and the cosine part of the force, with the method of lesson 6.8, and shows

$$F(\theta) = -30\,\sin\theta + 40\,\cos\theta \ \text{ newtons}$$

- (a) How strong is the pull of the heavy spot, and where on the wheel does the spot sit?
- (b) A weight is to be clipped to the rim so that its pull cancels the pull of the heavy spot. Where must it go, and how strong must its pull be?
- (c) The mechanic clips the weight 10° away from the right place. How much force is left? And how exact must the place be if no more than 5% of the first force may be left?

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** One wave from its two parts, where the sine part is negative. Then a wave that cancels it, and what is left when the cancelling wave is misplaced.

**Plan.** The recipe of Step 3, with a look at the quarter of the plane in which the point lies. The cancelling wave has the same amplitude and the opposite phase. For (c), the leftover formula of Step 7.

**Work.** (a) The point is (−30, 40). It lies in the second quarter: left of the vertical axis and above the horizontal one.

$$\begin{aligned} R &= \sqrt{900 + 1600} = 50 \\[4pt] \varphi &= 180° - \arctan\tfrac{40}{30} = 180° - 53.13° = 126.87° \end{aligned}$$

The heavy spot pulls with 50 N and sits 126.87° ahead of the mark: $$F(\theta) = 50\,\sin(\theta + 126.87°)$$.

(b) The weight must sit opposite the heavy spot, at $$126.87° + 180° = 306.87°$$ ahead of the mark. That is the same place as 53.13° behind the mark. Its pull must be 50 N.

{% include figure.html name="wav-wheel" caption="The wheel with its mark at the level position. The heavy spot sits 126.87° ahead of the mark, and the balance weight belongs on the opposite side of the centre. The wrong turn puts the weight on the heavy spot." %}

(c) The arrows of the heavy spot and of the weight should be 180° apart, and they are 170° apart. By Step 7 the leftover is

$$2 \cdot 50 \cdot \sin\tfrac{10°}{2} = 100 \cdot 0.08716 = 8.72 \text{ N}$$

That is 17% of the 50 N. For 5%, $$2\sin\tfrac{\varepsilon}{2} = 0.05$$, so $$\tfrac{\varepsilon}{2} = \arcsin 0.025 = 1.433°$$ and ε = 2.87°.

**Check.** Test the single wave against the reading of the machine at two angles. At θ = 0° the reading is $$-30 \cdot 0 + 40 \cdot 1 = 40$$, and $$50 \cdot \sin 126.87° = 50 \cdot 0.8 = 40$$. At θ = 90° the reading is −30, and $$50 \cdot \sin 216.87° = 50 \cdot (-0.6) = -30$$. Both agree.

**The wrong turn.** "$$\varphi = \arctan\tfrac{40}{-30} = -53.13°$$. The heavy spot is 53.13° behind the mark, so the weight goes on the other side, 126.87° ahead of the mark." The arctangent has returned the direction of the point (30, −40), which lies opposite the true point. So this mechanic has found the place of the weight, has taken it for the place of the heavy spot, and has then clipped the weight exactly onto the heavy spot. The pull is now 100 N, and the wheel shakes twice as hard as before.

*How to notice:* one test value. At θ = 0° the reading is +40, and $$50 \cdot \sin(-53.13°) = -40$$. The sign is wrong, so the direction is wrong by half a turn. The machine also notices: after the weight is on, it spins the wheel again, and the reading has doubled.

**Answer:** (a) 50 N, at 126.87° ahead of the mark. (b) At 306.87° ahead of the mark, which is 53.13° behind it, with a pull of 50 N. (c) 8.72 N is left, and the place must be right to within 2.87°.

</details>

## What people get wrong

- **Adding the amplitudes.** "A wave of 120 V and a wave of 50 V give 170 V." That is true only when the two are in phase. In general the sum lies between the difference and the sum of the amplitudes. *How to notice:* ask whether the two peaks come at the same moment. If you do not know the phase difference, you cannot know the amplitude of the sum.
- **Taking the arctangent without looking at the point.** $$\arctan\tfrac{b}{a}$$ cannot tell (−3, 4) from (3, −4), and the two waves are the negatives of each other. *How to notice:* test x = 0. The single wave must give b there, with the right sign.
- **Swapping a and b.** In $$R\,\sin(x + \varphi)$$ the point is (sine part, cosine part). With the parts the other way round, the phase comes out as 90° − φ. *How to notice:* test x = 0 and x = 90°. The two tests catch every error of this kind.
- **A minus in the amplitude formula.** $$R^2 = A^2 + B^2 + 2AB\cos\delta$$ has a plus, because the angle inside the triangle of arrows is 180° − δ. *How to notice:* put in δ = 0°. Waves in phase must give A + B.
- **Forgetting to halve the angle.** For equal amplitudes the sum is $$2A\cos\tfrac{\delta}{2}$$. With $$\cos\delta$$ in its place, two waves a quarter period apart would cancel. *How to notice:* at δ = 90° the answer must be 1.414 A, the diagonal of a square.
- **Thinking that a small delay is a small error.** A delay matters as a fraction of the period. The same 0.1 ms is nothing at 100 Hz and ruins the cancelling at 2000 Hz. *How to notice:* turn every delay into an angle, $$360° \cdot f \cdot \Delta t$$, before you judge it.
- **Cancelling by a delay of half a period.** For one steady tone, a wave that comes half a period late is the upside-down wave. For any other frequency it is not: a delay of 5 ms cancels 100 Hz and doubles 200 Hz. *How to notice:* a signal with many frequencies must be turned upside down. No single delay does that.
- **Halving the beat rate.** The slow factor in the product has the frequency $$\tfrac{f_2 - f_1}{2}$$. The beats come twice in each of its cycles, so their rate is $$f_2 - f_1$$. *How to notice:* count the laps of the faster arrow over the slower one.
- **Using the recipe for two frequencies.** $$\sin x + \cos 2x$$ is not $$1.414\,\sin(\ldots)$$. The recipe needs the same angle in both terms. *How to notice:* the two arrows turn at different rates, so no stiff triangle exists.
- **Asking a wave for more than its amplitude.** $$3\sin x + 4\cos x = 6$$ has no solution, and a calculator answers the arcsine of 1.2 with an error. *How to notice:* find R first. The equation has solutions only for values between −R and R.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Write each of the first four as one wave $$R\,\sin(x + \varphi)$$, with R positive and φ between −180° and 180°. Test each answer at x = 0°.

- (a) $$4\,\sin x + 3\,\cos x$$
- (b) $$1.732\,\sin x - \cos x$$
- (c) $$-5\,\sin x - 12\,\cos x$$
- (d) $$-8\,\sin x + 6\,\cos x$$
- (e) Go backwards: find the sine part and the cosine part of $$10\,\sin(x + 60°)$$ and of $$6\,\sin(x - 150°)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

In each case find the point (sine part, cosine part), its distance from the origin and its direction.

(a) The point (4, 3) lies in the first quarter. $$R = \sqrt{16 + 9} = 5$$ and $$\varphi = \arctan\tfrac{3}{4} = 36.87°$$. Step 3 had the point (3, 4) and the phase 53.13°. The order of the two parts counts.

(b) The point (1.732, −1) lies in the fourth quarter, below the horizontal axis. $$R = \sqrt{3 + 1} = 2$$ and $$\varphi = -\arctan\tfrac{1}{1.732} = -30°$$.

(c) The point (−5, −12) lies in the third quarter. $$R = \sqrt{25 + 144} = 13$$. The arrow points down and to the left, $$\arctan\tfrac{12}{5} = 67.38°$$ below the negative horizontal axis. So $$\varphi = -(180° - 67.38°) = -112.62°$$.

(d) The point (−8, 6) lies in the second quarter. $$R = \sqrt{64 + 36} = 10$$ and $$\varphi = 180° - \arctan\tfrac{6}{8} = 180° - 36.87° = 143.13°$$.

(e) The sine part is $$R\cos\varphi$$ and the cosine part is $$R\sin\varphi$$. For the first wave: $$10 \cdot \cos 60° = 5$$ and $$10 \cdot \sin 60° = 8.66$$. For the second: $$6 \cdot \cos(-150°) = -5.20$$ and $$6 \cdot \sin(-150°) = -3$$.

**Check.** At x = 0° the first form gives the cosine part b. (a) $$5 \cdot \sin 36.87° = 3.00$$. (b) $$2 \cdot \sin(-30°) = -1$$. (c) $$13 \cdot \sin(-112.62°) = 13 \cdot (-0.9231) = -12.00$$. (d) $$10 \cdot \sin 143.13° = 10 \cdot 0.6 = 6$$. All four fit.

**Answer:** (a) $$5\,\sin(x + 36.87°)$$. (b) $$2\,\sin(x - 30°)$$. (c) $$13\,\sin(x - 112.62°)$$. (d) $$10\,\sin(x + 143.13°)$$. (e) $$5\,\sin x + 8.66\,\cos x$$ and $$-5.20\,\sin x - 3\,\cos x$$.

</details>

**2.** Use the single wave to answer without a table.

- (a) What is the largest value of $$8\,\sin x + 15\,\cos x$$, and at which x between 0° and 360° is it reached? Where is the smallest value reached?
- (b) Between which two values does $$2\,\sin x + 3\,\cos x + 1$$ move?
- (c) Does $$7\,\sin x + 24\,\cos x = 26$$ have a solution?
- (d) For which numbers c does $$\sin x + 2\,\cos x = c$$ have a solution?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The point (8, 15) gives $$R = \sqrt{64 + 225} = 17$$ and $$\varphi = \arctan\tfrac{15}{8} = 61.93°$$. The wave is $$17\,\sin(x + 61.93°)$$. Its largest value is 17, where $$x + 61.93° = 90°$$, so at x = 28.07°. Its smallest value is −17, half a turn later, at x = 208.07°.

(b) The wave part has $$R = \sqrt{4 + 9} = 3.606$$. It moves between −3.606 and 3.606, and the 1 lifts everything: from −2.606 to 4.606.

(c) $$R = \sqrt{49 + 576} = 25$$. The wave never gets above 25, so it never reaches 26. No solution.

(d) $$R = \sqrt{1 + 4} = 2.236$$. There is a solution for every c from −2.236 to 2.236, and for no other.

**Check.** For (a), put x = 28.07° into the original form: $$8 \cdot 0.4705 + 15 \cdot 0.8824 = 3.764 + 13.236 = 17.00$$.

**Answer:** (a) 17, at x = 28.07°. The smallest value, −17, is at x = 208.07°. (b) Between −2.606 and 4.606. (c) No. (d) For c from −2.236 to 2.236.

</details>

**3.** Solve for x between 0° and 360°. No squaring is needed.

- (a) $$\sin x + \cos x = 1.2$$
- (b) $$1.732\,\sin x - \cos x = 1$$
- (c) $$5\,\sin x + 12\,\cos x = 6.5$$
- (d) $$3\,\sin x - 4\,\cos x = 6$$

<details class="check" markdown="1">
<summary>Solution</summary>

Write the left side as one wave, divide by its amplitude, and solve for the inner angle. Mind the window of lesson 6.9: when x runs from 0° to 360°, the inner angle $$x + \varphi$$ runs from φ to 360° + φ.

(a) $$1.4142\,\sin(x + 45°) = 1.2$$, so $$\sin(x + 45°) = 0.8485$$. The inner angle runs from 45° to 405°. In that window the sine is 0.8485 at 58.05° and at $$180° - 58.05° = 121.95°$$. So x = 13.05° or x = 76.95°.

(b) From problem 1, $$2\,\sin(x - 30°) = 1$$, so $$\sin(x - 30°) = 0.5$$. The inner angle runs from −30° to 330°. In that window: 30° and 150°. So x = 60° or x = 180°.

(c) The point (5, 12) gives R = 13 and $$\varphi = \arctan\tfrac{12}{5} = 67.38°$$. So $$\sin(x + 67.38°) = 0.5$$. The inner angle runs from 67.38° to 427.38°. In that window the sine is 0.5 at 150° and at $$30° + 360° = 390°$$. So x = 82.62° or x = 322.62°.

(d) R = 5, and 6 is larger. No solution.

**Check.** For (c) at x = 322.62°: $$5 \cdot (-0.6071) + 12 \cdot 0.7946 = -3.04 + 9.54 = 6.50$$. For (a) at x = 13.05°: $$0.2258 + 0.9742 = 1.2000$$.

**Answer:** (a) 13.05° and 76.95°. (b) 60° and 180°. (c) 82.62° and 322.62°. (d) No solution.

</details>

**4.** Two waves of the same frequency meet. Find the amplitude of the sum.

- (a) amplitudes 3 and 4, phase difference 90°
- (b) amplitudes 3 and 4, phase difference 60°
- (c) amplitudes 3 and 4, phase difference 180°
- (d) amplitudes 5 and 5, phase difference 120°
- (e) Which phase difference makes the waves with the amplitudes 3 and 4 add up to the amplitude 2?
- (f) Write $$4\,\sin x + 3\,\sin(x + 120°)$$ as one wave, with its phase.

<details class="check" markdown="1">
<summary>Solution</summary>

The formula is $$R^2 = A^2 + B^2 + 2AB\cos\delta$$.

(a) $$9 + 16 + 0 = 25$$, so R = 5.

(b) $$9 + 16 + 24 \cdot 0.5 = 37$$, so R = 6.08.

(c) $$9 + 16 - 24 = 1$$, so R = 1.

(d) $$2 \cdot 5 \cdot \cos 60° = 5$$. The three arrows make a triangle with equal sides.

(e) $$4 = 25 + 24\cos\delta$$ gives $$\cos\delta = -\tfrac{21}{24} = -0.875$$, so δ = 151.04°.

(f) By parts. The sine part is $$4 + 3 \cdot \cos 120° = 4 - 1.5 = 2.5$$. The cosine part is $$3 \cdot \sin 120° = 2.598$$. Then

$$\begin{aligned} &R = \sqrt{6.25 + 6.75} = \sqrt{13} = 3.61 \\[4pt] &\text{and}\quad \varphi = \arctan\tfrac{2.598}{2.5} = 46.10° \end{aligned}$$

**Check.** For (f) the amplitude formula gives $$16 + 9 + 24 \cdot (-0.5) = 13$$, the same. For (e), 2 lies between 4 − 3 = 1 and 4 + 3 = 7, so an answer had to exist, and it had to be nearer to 180° than to 0°.

**Answer:** (a) 5. (b) 6.08. (c) 1. (d) 5. (e) 151.04°. (f) $$3.61\,\sin(x + 46.10°)$$.

</details>

**5.** Sums into products, and beats.

- (a) Find $$\sin 75° + \sin 15°$$ from the angles 45° and 30°.
- (b) Find $$\cos 75° - \cos 15°$$ in the same way.
- (c) Two tuning forks of 256 Hz and 260 Hz sound together. Which tone do you hear, how many beats in a second, and how long is it from one swell to the next?
- (d) A guitar string and a fork of 440 Hz give 3 beats a second. Which frequencies can the string have? The player tightens the string a little, which raises its pitch, and the beats become slower. Which of the two was it?
- (e) Find all x from 0° to 180° with $$\sin 3x + \sin x = 0$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mean of 75° and 15° is 45°, and half of their difference is 30°. So the sum is $$2 \cdot \sin 45° \cdot \cos 30° = 2 \cdot 0.7071 \cdot 0.8660 = 1.2247$$.

(b) $$-2 \cdot \sin 45° \cdot \sin 30° = -2 \cdot 0.7071 \cdot 0.5 = -0.7071$$.

(c) A tone of 258 Hz, the mean. The beat rate is the difference, 4 in a second, so one swell follows the last after 0.25 s.

(d) The string has 437 Hz or 443 Hz. Tightening raises the frequency. From 437 Hz that brings it nearer to 440 Hz, and the beats slow down. From 443 Hz it would move away, and the beats would speed up. So it was 437 Hz.

(e) The mean of 3x and x is 2x, and half of the difference is x. So $$\sin 3x + \sin x = 2\,\sin 2x\,\cos x$$. The first factor is zero when 2x is 0°, 180° or 360°, so at x = 0°, 90° and 180°. The second is zero at x = 90°. Together: 0°, 90° and 180°.

**Check.** With a calculator, (a) is $$0.9659 + 0.2588 = 1.2247$$ and (b) is $$0.2588 - 0.9659 = -0.7071$$. For (e) at 90°: $$\sin 270° + \sin 90° = -1 + 1 = 0$$.

**Answer:** (a) 1.2247. (b) −0.7071. (c) 258 Hz, 4 beats a second, 0.25 s apart. (d) 437 Hz or 443 Hz, and it was 437 Hz. (e) 0°, 90° and 180°.

</details>

### In the wild

**6.** Electric power arrives in a street over three wires. With x for the turning angle of the generator, the three voltages against the ground are

$$\begin{aligned} v_1 &= 325\,\sin x \\[4pt] v_2 &= 325\,\sin(x - 120°) \\[4pt] v_3 &= 325\,\sin(x - 240°) \end{aligned}$$

in volts. Lesson 6.4 showed that the "230 V" of a socket is the amplitude 325 V divided by 1.4142.

- (a) Show that the three voltages add up to zero at every moment. Do it with the parts, and say what the three arrows look like.
- (b) A large machine is connected between wire 1 and wire 2, so it gets the voltage $$v_1 - v_2$$. Write that as one wave.
- (c) Sockets for such machines are labelled "400 V". Where does that number come from?
- (d) Three equal lamps hang between the three wires and one shared return wire. Each lamp draws a current with the amplitude 2 A, in step with its voltage. What current flows in the return wire? One lamp burns out. What flows in the return wire now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Split each wave into its parts, $$R\cos\varphi$$ and $$R\sin\varphi$$:

| wave | sine part | cosine part |
| --- | --- | --- |
| 325 sin x | 325 | 0 |
| 325 sin(x − 120°) | 325 · (−0.5) = −162.5 | 325 · (−0.86603) = −281.46 |
| 325 sin(x − 240°) | 325 · (−0.5) = −162.5 | 325 · 0.86603 = 281.46 |
| sum | 0 | 0 |

Both parts of the sum are zero, so the sum is zero for every x. The three arrows have the same length and are 120° apart. Placed tip to tail they make a triangle with three equal sides, and the chain ends where it began.

{% include figure.html name="wav-threephase" caption="Left: the three arrows of the supply, 120° apart. Middle: placed tip to tail they close a triangle, so the three voltages add up to zero. Right: the arrow for v1 − v2 is 1.732 times as long as each and 30° ahead of the first." %}

(b) Subtracting a wave is subtracting its parts. The sine part is $$325 - (-162.5) = 487.5$$ and the cosine part is $$0 - (-281.46) = 281.46$$. The point lies in the first quarter:

$$\begin{aligned} R &= \sqrt{487.5^2 + 281.46^2} = \sqrt{316876} = 562.9 \\[4pt] \varphi &= \arctan\tfrac{281.46}{487.5} = 30.00° \end{aligned}$$

So $$v_1 - v_2 = 562.9\,\sin(x + 30°)$$ volts.

(c) The label gives the amplitude divided by 1.4142, as for the 230 V: $$\tfrac{562.9}{1.4142} = 398.0$$ V. That is rounded to 400 V. The ratio of the two amplitudes is $$\tfrac{562.9}{325} = 1.732$$, which is $$\sqrt{3}$$.

(d) The return wire carries the sum of the three currents. They are three equal waves 120° apart, so by (a) the sum is zero: no current returns. With lamp 3 dark, the wire carries $$2\,\sin x + 2\,\sin(x - 120°)$$. These are two equal waves 120° apart, and by Step 6 their sum has the amplitude $$2 \cdot 2 \cdot \cos 60° = 2$$ A.

**Check.** For (b), the second line of the table in Step 9 gives the same. The mean of x and x − 120° is x − 60°, and half of their difference is 60°. So $$\sin x - \sin(x - 120°) = 2\cos(x - 60°)\sin 60° = 1.732\,\cos(x - 60°)$$, and $$\cos(x - 60°) = \sin(x + 30°)$$. Times 325 that is $$562.9\,\sin(x + 30°)$$.

**Answer:** (a) The sine parts and the cosine parts both add up to zero. The arrows close a triangle. (b) $$562.9\,\sin(x + 30°)$$ volts. (c) $$\tfrac{562.9}{1.4142} = 398.0$$ V, rounded to 400 V. (d) No current with three lamps, and a current of amplitude 2 A with two.

</details>

**7.** A Wi-Fi router has two antennas side by side, half a wavelength apart. Both send the same wave with the same amplitude. A laptop far away gets the two waves over slightly different distances. If the laptop is in a direction that makes the angle θ with the line straight ahead of the router, the wave of the farther antenna travels $$d\,\sin\theta$$ more, with d for the distance between the antennas. One wavelength of extra path is one full turn of phase.

{% include figure.html name="wav-antennas" caption="Two antennas P and Q at the distance d, and a laptop far away in the direction θ. The two paths are nearly parallel, and the path from P is longer by d sin θ." %}

- (a) Show that the phase difference of the two waves at the laptop is $$\delta = 180° \cdot \sin\theta$$. Find the amplitude at the laptop for θ = 0°, 30°, 60° and 90°, in units of the wave of one antenna.
- (b) Now the router holds back the wave of antenna Q, the one that is nearer to the laptop when θ is positive, by a quarter of a period. In which direction is the signal strongest now? In which direction is it zero?
- (c) The frequency is 2.4 GHz and the speed of the wave is $$3.00 \cdot 10^8$$ m/s. How far apart are the antennas, and how long is a quarter of a period?
- (d) Straight ahead in (a) the amplitude is 2. Power goes with the square of the amplitude, so the laptop gets 4 times the power of one antenna. But two antennas send only twice the power of one. Where does the rest come from?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The extra path is $$d\,\sin\theta$$ with d equal to half a wavelength. As a part of a wavelength that is $$0.5\,\sin\theta$$, and as an angle $$360° \cdot 0.5\,\sin\theta = 180°\,\sin\theta$$. The amplitudes are equal, so the sum is $$2\cos\tfrac{\delta}{2}$$:

| θ | δ | amplitude |
| --- | --- | --- |
| 0° | 0° | 2 |
| 30° | 90° | 1.414 |
| 60° | 155.88° | 2 · cos 77.94° = 0.418 |
| 90° | 180° | 0 |

(b) Without the delay, the wave of Q is ahead by $$180°\,\sin\theta$$. The delay takes 90° off: $$\delta = 180°\,\sin\theta - 90°$$. The signal is strongest where δ = 0°, so where $$\sin\theta = 0.5$$: at θ = 30°. It is zero where δ = −180°, so where $$\sin\theta = -0.5$$: at θ = −30°, on the other side.

(c) The wavelength is $$\tfrac{3.00 \cdot 10^8}{2.4 \cdot 10^9} = 0.125$$ m, so the antennas are 6.25 cm apart. The period is $$\tfrac{1}{2.4 \cdot 10^9}$$ s, which is 417 picoseconds, and a quarter of it is 104 picoseconds.

(d) From the directions that get less. At 90° the laptop gets nothing at all. The antennas do not make energy. They move it from some directions to others.

**Check.** In (b) at θ = 30°, the path from P is longer by $$d \cdot 0.5$$, a quarter of a wavelength. So the wave of P arrives a quarter of a period late. Holding Q back by a quarter of a period makes the two level again.

**Answer:** (a) 2, 1.414, 0.418 and 0. (b) Strongest at θ = 30°, zero at θ = −30°. (c) 6.25 cm, and 104 picoseconds. (d) From the directions in which the two waves cancel.

The router has turned its beam by 30° without moving anything. This is called beam steering, and the antenna rows of mobile networks and of radar do it with many antennas at once. Problem 12 shows what more antennas add.

</details>

**8.** An oscilloscope can draw one voltage against another. Put $$x = \sin t$$ on the horizontal axis and $$y = \sin(t + \delta)$$ on the vertical axis, and let t run. Lesson 6.7 found a straight line for δ = 0° and a circle for δ = 90°. For the angles between, the trace is a tilted ellipse, and technicians read the phase difference δ off it.

- (a) Split y into its sine part and its cosine part, and show that $$y = x\,\cos\delta + \sin\delta\,\cos t$$.
- (b) At which heights does the trace cross the vertical axis, where x = 0? What is the greatest height that the trace reaches?
- (c) A screen shows an ellipse that crosses the vertical axis at 2.0 divisions above and below the centre. Its highest and lowest points are 4.0 divisions above and below the centre. Which values can δ have, between 0° and 180°?
- (d) The ellipse leans to the right, like the stroke /. Which of the two values is it? Look at the point of the trace where x is largest.
- (e) Both signals are tones of 1 kHz. Which delay is this phase difference?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By Step 4, $$\sin(t + \delta) = \cos\delta\,\sin t + \sin\delta\,\cos t$$. The first term holds $$\sin t$$, which is x.

(b) x is zero when t is 0° or 180°. There $$\cos t$$ is 1 or −1, and the first term of (a) vanishes. So the trace crosses the vertical axis at $$y = \sin\delta$$ and at $$y = -\sin\delta$$. The greatest height is 1, the amplitude of y. So

$$\sin\delta = \frac{\text{height of the crossing}}{\text{greatest height}}$$

(c) $$\sin\delta = \tfrac{2.0}{4.0} = 0.5$$, so δ = 30° or δ = 150°.

(d) x is largest at t = 90°. There $$y = \sin(90° + \delta) = \cos\delta$$. For δ = 30° that is 0.866: the point farthest to the right lies high, and the ellipse leans like /. For δ = 150° it is −0.866: the point farthest to the right lies low, and the ellipse leans like \\. So δ = 30°.

{% include figure.html name="wav-ellipse" caption="The trace for four phase differences. At 0° the two signals are in step and the trace is a line. At 90° it is a circle. At 30° and at 150° the ellipse crosses the vertical axis at half of its greatest height, and it leans to one side or the other." %}

(e) One period is 1 ms. $$\tfrac{30}{360}$$ of it is 0.0833 ms, or 83.3 microseconds.

**Check.** The rule of (b) agrees with lesson 6.7 at both ends. For δ = 0° the trace crosses at height 0, as a line through the centre does. For δ = 90° it crosses at the greatest height, as a circle does.

**Answer:** (a) The sum formula, with $$\sin t = x$$. (b) At $$\pm\sin\delta$$, and the greatest height is 1. (c) 30° or 150°. (d) 30°. (e) 83.3 microseconds.

One thing the still picture cannot tell: which of the two signals is ahead. For δ = −30° the trace is the same ellipse, drawn in the opposite sense.

</details>

**9.** A singer stands in front of a microphone. The sound also reaches the microphone by a reflection off a wall, over a path that is 0.343 m longer. Sound travels 343 m in a second, so the reflection comes 1.0 ms late. It arrives with 0.8 of the amplitude of the direct sound.

- (a) For tones of 250 Hz, 500 Hz, 1000 Hz and 1500 Hz, turn the delay into an angle and find the amplitude at the microphone, in units of the direct sound.
- (b) Which tones up to 4000 Hz are weakened most, and which are strengthened most?
- (c) By how many decibels do the strongest and the weakest tones differ? For amplitudes, lesson 4.7 gave the level as $$20\,\log_{10}$$ of the ratio.
- (d) The sound engineer moves the microphone to 1 cm from the wall, so the reflected path is only 2 cm longer. Which is now the lowest tone that is weakened most?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The delay as an angle is $$360° \cdot f \cdot 0.001$$. The amplitudes are 1 and 0.8, so $$R^2 = 1 + 0.64 + 1.6\cos\delta$$.

| tone | δ | R² | amplitude |
| --- | --- | --- | --- |
| 250 Hz | 90° | 1.64 | 1.28 |
| 500 Hz | 180° | 1.64 − 1.6 = 0.04 | 0.2 |
| 1000 Hz | 360° | 1.64 + 1.6 = 3.24 | 1.8 |
| 1500 Hz | 540°, the same as 180° | 0.04 | 0.2 |

(b) A tone is weakened most when the reflection comes half a period late, or one and a half, or two and a half: at 500, 1500, 2500 and 3500 Hz. It is strengthened most when the delay is a whole number of periods: at 1000, 2000, 3000 and 4000 Hz.

{% include figure.html name="wav-comb" caption="The amplitude at the microphone for each frequency. The reflection lifts some tones to 1.8 and pulls others down to 0.2. The even row of notches gives the effect its name, comb filter." %}

(c) The ratio is $$\tfrac{1.8}{0.2} = 9$$, and $$20 \cdot \log_{10} 9 = 20 \cdot 0.9542 = 19.1$$ dB.

(d) The delay is now $$\tfrac{0.02}{343}$$ s. The first notch is where this is half a period, $$f \cdot \tfrac{0.02}{343} = 0.5$$:

$$f = \frac{0.5 \cdot 343}{0.02} = 8575 \text{ Hz}$$

**Check.** At 750 Hz the angle is 270°, whose cosine is 0 as for 90°. So the amplitude must be 1.28 again, the same as at 250 Hz. The curve in the figure shows it.

**Answer:** (a) 1.28, 0.2, 1.8 and 0.2. (b) Weakened most at 500, 1500, 2500 and 3500 Hz, strengthened most at 1000, 2000, 3000 and 4000 Hz. (c) 19.1 dB. (d) 8575 Hz.

A voice recorded as in (a) sounds hollow, because neighbouring tones differ by 19 dB. In (d) the first notch lies far above the notes that a voice sings. That is why a microphone goes either far from a wall or flat against it, and never half a metre in front of it.

</details>

**10.** A Wi-Fi link sends its data as short bursts of one wave, $$a\,\sin x + b\,\cos x$$. In the scheme called 16-QAM, a and b are each one of the four numbers −3, −1, 1 and 3. That makes 16 different bursts, so one burst carries 4 bits. The receiver measures a and b with the method of lesson 6.8 and takes the nearest allowed value for each: a measured value between 0 and 2 is read as 1, and a value above 2 as 3. Negative values are read in the same way.

- (a) Find the amplitude and the phase of the bursts (a, b) = (1, 1), (3, 1), (3, 3) and (−1, 3).
- (b) How many different amplitudes occur among the 16 bursts, and how many bursts have each?
- (c) The clock of the receiver is off, and it sees every burst with a phase that is 20° too large. So every point (a, b) is turned by 20° about the origin, by the turning rule of lesson 6.8. Where does (3, 1) land? Is it still read correctly?
- (d) How large can this error, a phase that is too large, become before (3, 1) is read wrongly?
- (e) Answer (d) for the corner point (3, 3). Which bursts are lost first?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Distance and direction of each point:

| (a, b) | amplitude | phase |
| --- | --- | --- |
| (1, 1) | $$\sqrt{2} = 1.414$$ | 45° |
| (3, 1) | $$\sqrt{10} = 3.162$$ | $$\arctan\tfrac13 = 18.43°$$ |
| (3, 3) | $$\sqrt{18} = 4.243$$ | 45° |
| (−1, 3) | $$\sqrt{10} = 3.162$$ | $$180° - \arctan 3 = 108.43°$$ |

(b) Three. The four points with both parts ±1 have the amplitude 1.414. The four corners, with both parts ±3, have 4.243. The other eight have one part ±1 and one part ±3, and the amplitude 3.162.

{% include figure.html name="wav-qam" caption="The 16 bursts as points (a, b). They lie on three circles, one for each amplitude. A phase error turns the whole picture about the centre. The point (3, 1), turned by 20°, lands just below the dashed border at b = 2." %}

(c) The turning rule sends (a, b) to $$(a\cos 20° - b\sin 20°,\ a\sin 20° + b\cos 20°)$$:

$$\begin{aligned} 3 \cdot 0.9397 - 1 \cdot 0.3420 &= 2.477 \\[4pt] 3 \cdot 0.3420 + 1 \cdot 0.9397 &= 1.966 \end{aligned}$$

The point lands at (2.477, 1.966). The first value is above 2 and is read as 3. The second is below 2 and is read as 1. The burst is still read correctly, but only just.

(d) The second value reaches the border when $$3\,\sin\varepsilon + \cos\varepsilon = 2$$. This is an equation of the kind of Step 5. The point (3, 1) gives R = 3.1623 and φ = 18.43°:

$$\begin{aligned} &\sin(\varepsilon + 18.43°) = \frac{2}{3.1623} = 0.63245 \\[4pt] &\text{so}\quad \varepsilon + 18.43° = 39.23° \end{aligned}$$

So ε = 20.80°. The first value is then $$3 \cdot 0.9348 - 0.3551 = 2.449$$, still above 2. A phase that is too small does harm even sooner: after a turn of 18.43° backwards the point lies on the horizontal axis, and beyond that its second value is read as −1.

(e) For (3, 3) the first value is $$3\cos\varepsilon - 3\sin\varepsilon$$, and it falls to the border when $$-3\,\sin\varepsilon + 3\,\cos\varepsilon = 2$$. The point (−3, 3) gives R = 4.243 and φ = 135°:

$$\sin(\varepsilon + 135°) = \frac{2}{4.243} = 0.4714$$

The sine is 0.4714 at 28.13° and at $$180° - 28.13° = 151.87°$$. The angle $$\varepsilon + 135°$$ starts at 135° and grows, so it reaches 151.87° first: ε = 16.87°. The corners are lost first. They are the farthest from the centre, so the same turn moves them the farthest.

**Check.** For (e), put ε = 16.87° into the first value: $$3 \cdot 0.9570 - 3 \cdot 0.2902 = 2.871 - 0.871 = 2.000$$.

**Answer:** (a) 1.414 at 45°, 3.162 at 18.43°, 4.243 at 45°, and 3.162 at 108.43°. (b) Three: 1.414 for 4 bursts, 3.162 for 8 and 4.243 for 4. (c) At (2.477, 1.966), which is still read as (3, 1). (d) 20.80°. (e) 16.87°, so the corner bursts are lost first.

Faster schemes pack 64 or 256 points into the same square. The points lie closer together, and the phase error that they can stand becomes smaller. So a link switches to them only when the signal is clean.

</details>

### Stretch

**11.** Find the mistake. Each of these four short solutions contains one error. Say what is wrong and give the right answer.

- (a) "Write $$2\,\sin x - 2\,\cos x$$ as one wave. $$R = \sqrt{8} = 2.83$$, and $$\tan\varphi = \tfrac{-2}{2} = -1$$, so φ = 135°. The wave is $$2.83\,\sin(x + 135°)$$."
- (b) "Two pumps shake the floor at the same frequency. At my desk each alone gives a wave of amplitude 4. The two waves arrive a quarter of a period apart. So the sum is $$2 \cdot 4 \cdot \cos 90° = 0$$, and the desk stands still."
- (c) "Tones of 300 Hz and 306 Hz sound together. Their sum is $$2\,\cos(2\pi \cdot 3\,t)\,\sin(2\pi \cdot 303\,t)$$. The slow factor has 3 Hz, so I hear 3 beats a second."
- (d) "Solve $$\sin x + 1.732\,\cos x = 1$$ for x from 0° to 360°. One wave: $$2\,\sin(x + 60°) = 1$$, so $$x + 60°$$ is 30° or 150°. The first gives x = −30°, which is not in the window. So the only solution is x = 90°."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The direction is wrong by half a turn. The point (2, −2) lies in the fourth quarter, so φ = −45°. The angle 135° is the direction of (−2, 2). The right wave is $$2.83\,\sin(x - 45°)$$. The test at x = 0° shows it: the original gives −2, and $$2.83 \cdot \sin 135° = +2$$.

(b) The angle was not halved. For equal amplitudes the sum is $$2A\cos\tfrac{\delta}{2}$$, and here $$2 \cdot 4 \cdot \cos 45° = 5.66$$. The desk shakes more than with one pump. Two equal waves cancel only when they are half a period apart.

(c) The beat rate is the difference of the frequencies, 6 a second. The slow factor has 3 Hz, but the sound is loud near its top and loud again near its bottom, so each of its cycles holds two beats.

(d) The window was not moved. When x runs from 0° to 360°, the angle $$x + 60°$$ runs from 60° to 420°. In that window the sine is 0.5 at 150° and at $$30° + 360° = 390°$$. So there are two solutions, x = 90° and x = 330°.

**Check.** For (d) at x = 330°: $$\sin 330° + 1.732 \cdot \cos 330° = -0.5 + 1.732 \cdot 0.866 = -0.5 + 1.5 = 1.0$$. For (a) at x = 90°: the original gives 2, and $$2.83 \cdot \sin 45° = 2.00$$.

**Answer:** (a) $$2.83\,\sin(x - 45°)$$. (b) The amplitude is 5.66. (c) 6 beats a second. (d) x = 90° and x = 330°.

</details>

**12.** A row of N equal antennas sends N equal waves, and so do the N slits of the grating in lesson 6.9. In a given direction each wave is ahead of the one before it by the same angle δ. The signal in that direction is

$$\begin{aligned} &\sin x + \sin(x + \delta) + \sin(x + 2\delta) + \dots \\[4pt] &\quad {} + \sin(x + (N - 1)\,\delta) \end{aligned}$$

- (a) Draw the chain of arrows for N = 4 with δ = 90°, and for N = 6 with δ = 60°. What is the sum in each case? For which δ does a chain of N arrows close?
- (b) All arrows of the chain have the length 1, and each is turned by δ against the one before. So the chain is a piece of a regular polygon, and its corners lie on a circle. Seen from the centre of that circle, each arrow covers the angle δ. Problem 13 of lesson 6.10 showed that a chord which covers the angle 2A at the centre of a circle of radius r has the length $$2r\,\sin A$$. Use this for one arrow and for the closing arrow, and show that the amplitude of the sum is

$$R = \frac{\sin\tfrac{N\delta}{2}}{\sin\tfrac{\delta}{2}}$$

- (c) For N = 8, find the amplitude for δ = 10°, for δ = 45° and for δ = 67.5°.
- (d) At δ = 0° the eight waves are in phase and give 8. How large is δ at the first zero next to this peak, for N = 8 and for N = 64? What does a longer row do to the beam?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Four arrows that turn by 90° each make a square. Six arrows that turn by 60° each make a regular hexagon. Both chains end where they began, so both sums are zero. A chain of N arrows closes when the turns add up to a whole number of full turns: $$N\delta = 360°\,k$$. With k = 1 it is a polygon. With a larger k the chain goes round more than once: eight arrows with δ = 90° run twice round a square. Only δ = 0° or a full turn is no solution, because then all arrows point the same way.

(b) One arrow is a chord of length 1 that covers the angle δ at the centre, so $$1 = 2r\,\sin\tfrac{\delta}{2}$$. The closing arrow runs from the start of the chain to its end. Between those two points lie N arrows, so this chord covers the angle Nδ, and its length is $$R = 2r\,\sin\tfrac{N\delta}{2}$$. Divide the second equation by the first, and r drops out:

$$R = \frac{2r\,\sin\tfrac{N\delta}{2}}{2r\,\sin\tfrac{\delta}{2}} = \frac{\sin\tfrac{N\delta}{2}}{\sin\tfrac{\delta}{2}}$$

{% include figure.html name="wav-polygon" caption="Left: eight arrows that turn by 10° each. Their corners lie on a circle, and the closing arrow is a chord that covers 80°. Right: with 45° each, the eight arrows close an octagon, and nothing is left." %}

(c) For δ = 10°: $$\tfrac{\sin 40°}{\sin 5°} = \tfrac{0.64279}{0.087156} = 7.38$$. For δ = 45°: $$\sin 180° = 0$$, so the amplitude is 0. For δ = 67.5°: $$\tfrac{\sin 270°}{\sin 33.75°} = \tfrac{-1}{0.5556} = -1.80$$. The amplitude is 1.80. The minus sign says that the closing arrow points backwards, because the chain has gone round its circle more than once.

(d) The top is zero for the first time when $$\tfrac{N\delta}{2} = 180°$$, so at $$\delta = \tfrac{360°}{N}$$. For N = 8 that is 45°, and for N = 64 it is 5.6°. A longer row gives a narrower beam: a small step away from the best direction already makes the waves cancel.

**Check.** For N = 2 the formula gives $$\tfrac{\sin\delta}{\sin(\delta/2)}$$. With the double-angle formula, $$\sin\delta = 2\sin\tfrac{\delta}{2}\cos\tfrac{\delta}{2}$$, that is $$2\cos\tfrac{\delta}{2}$$: the formula of Step 6 for two equal waves. For N = 3 and δ = 120° it gives $$\tfrac{\sin 180°}{\sin 60°} = 0$$, the three wires of problem 6.

**Answer:** (a) Zero in both cases. The chain closes when Nδ is a whole multiple of 360° and δ itself is not. (b) Divide the chord of N arrows by the chord of one. (c) 7.38, 0 and 1.80. (d) 45° for N = 8 and 5.6° for N = 64. More antennas make the beam narrower.

This is why a grating with thousands of slits makes sharp lines, and why a radar with a long row of antennas can tell two aircraft apart that stand close together.

</details>

**13.** An AM radio station sends the wave

$$s(t) = (1 + 0.5\,\cos pt)\,\sin ct$$

The fast wave $$\sin ct$$, called the carrier, has the frequency 1000 kHz. Its amplitude is the bracket, and the bracket moves slowly, with a tone of 5 kHz. Here c and p stand for 2π times the two frequencies.

- (a) Between which values does the amplitude of the carrier move?
- (b) Use the product formulas of lesson 6.8 to write s(t) as a sum of steady waves. Which frequencies does the station send, and with which amplitudes?
- (c) Picture the arrows of these steady waves as someone sees them who turns along with the carrier's arrow. Explain the swelling from that picture.
- (d) Music holds tones up to 5 kHz. How wide is the band of frequencies that the station fills? Stations on medium wave are 9 kHz or 10 kHz apart, depending on the part of the world. What follows for the sound of AM radio?
- (e) A filter lets only the frequencies from 999 kHz to 1001 kHz pass. What comes out of it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The cosine runs between −1 and 1, so the bracket runs between 0.5 and 1.5.

(b) Multiply out: $$s = \sin ct + 0.5\,\cos pt\,\sin ct$$. Lesson 6.8 turned a product of a sine and a cosine into a sum:

$$\sin ct\,\cos pt = \tfrac12\,\big[\sin(c + p)t + \sin(c - p)t\big]$$

So

$$s(t) = \sin ct + 0.25\,\sin(c + p)t + 0.25\,\sin(c - p)t$$

The station sends three steady waves: 1000 kHz with the amplitude 1, and 1005 kHz and 995 kHz with the amplitude 0.25 each.

{% include figure.html name="wav-sidebands" caption="Above: the carrier with its slowly moving amplitude. Below: the same signal as three steady waves, drawn as lines at their frequencies. The two small waves on the sides carry the tone." %}

(c) For someone who turns with the carrier, the carrier's arrow stands still, with the length 1. The arrow of 1005 kHz turns forwards, 5000 times a second, and the arrow of 995 kHz turns backwards at the same rate. The two small arrows are mirror images of each other in the line of the carrier's arrow. So their sideways parts cancel, and their sum always lies along the carrier: it is $$2 \cdot 0.25 \cdot \cos pt = 0.5\cos pt$$. When both small arrows point along the carrier, the total is 1.5. When both point against it, the total is 0.5.

(d) From 995 kHz to 1005 kHz, a band of 10 kHz. With stations 9 kHz or 10 kHz apart, the side waves of one station must not reach into the band of the next. So the tones have to stop at about 5 kHz. That is why AM radio sounds dull: the high tones of music, up to 15 kHz and more, are cut off.

(e) Only the carrier, $$\sin ct$$, a steady wave of constant amplitude. The swelling is gone, and with it the tone. The message is in the two side waves and not in the carrier.

**Check.** Put the three waves together again with the first line of the table in Step 9. The mean of $$(c + p)t$$ and $$(c - p)t$$ is ct, and half of their difference is pt. So the two side waves add up to $$0.25 \cdot 2\,\sin ct\,\cos pt = 0.5\,\cos pt\,\sin ct$$, as in (b).

**Answer:** (a) Between 0.5 and 1.5. (b) 1000 kHz with the amplitude 1, and 995 kHz and 1005 kHz with 0.25 each. (c) The two side arrows turn in opposite senses, and their sum lies along the carrier and has the length $$0.5\cos pt$$. (d) 10 kHz, so tones above about 5 kHz cannot be sent. (e) The bare carrier, with no tone.

Step 9 said that a swelling tone and a set of steady tones are two descriptions of one wave. Here the second description has a practical meaning. A wave whose amplitude carries a message is no longer a single frequency. It needs room on both sides, and the faster the message changes, the more room it needs.

</details>

## In a paper

B. P. Abbott and others (LIGO Scientific Collaboration and Virgo Collaboration), "Observation of Gravitational Waves from a Binary Black Hole Merger", Physical Review Letters 116, 061102, 2016.

On 14 September 2015 two detectors in the United States, one in the state of Washington and one in Louisiana, recorded the same short signal within a hundredth of a second of each other. The paper reports it as the first direct detection of a gravitational wave, a wave of stretching and squeezing of space, sent out by two black holes that merged. The signal lasted a fifth of a second. The abstract gives its size:

> The signal sweeps upwards in frequency from 35 to 250 Hz with a peak gravitational-wave strain of 1.0 × 10⁻²¹.

A strain is a change of length divided by the length. A strain of $$10^{-21}$$ stretches a length of 4 km by less than the width of a proton. The detector that measures this is, at its heart, the headphone of this lesson built for light.

**How the detector adds two waves.** A laser beam is split into two halves. Each half travels down an arm of 4 km, is reflected by a mirror at the end, and comes back. At the splitter the two returning light waves are added. They have the same frequency, so by Step 6 their sum is one wave, and its amplitude depends on their phase difference. The instrument is set up so that the two waves come back in opposite phase on the side of the light sensor. They cancel there, and the sensor sits in the dark. The paper takes this for granted and describes what a gravitational wave then does:

> A passing gravitational wave effectively alters the arm lengths such that the measured difference is ΔL(t) = δLx − δLy = h(t)L, where h is the gravitational-wave strain amplitude projected onto the detector. This differential length variation alters the phase difference between the two light fields returning to the beam splitter, transmitting an optical signal proportional to the gravitational-wave strain to the output photodetector.

{% include figure.html name="wav-ligo" caption="The principle of the detector. One beam is split, the halves travel down two arms and return, and they are added again. On the side of the sensor they arrive in opposite phase and cancel. If one arm grows and the other shrinks, the cancelling is no longer exact, and the short leftover arrow of Step 7 appears." %}

"Light fields" are the two light waves. The second sentence is Step 7: two waves that cancel, a small change of their phase difference, and a leftover. Here are the numbers, with the paper's values L = 4 km for the arms and 1064 nm for the wavelength of the laser.

**The change of length.** At the peak, $$\Delta L = hL = 1.0 \cdot 10^{-21} \cdot 4000 \text{ m} = 4.0 \cdot 10^{-18}$$ m. A proton is about $$1.7 \cdot 10^{-15}$$ m across, some four hundred times as much.

**The change of phase.** The light travels to the far mirror and back, so a difference of ΔL between the arms makes the two paths differ by 2ΔL. One wavelength of path is one full turn:

$$\begin{aligned} \varepsilon &= 360° \cdot \frac{2\,\Delta L}{\lambda} \\[4pt] &= 360° \cdot \frac{8.0 \cdot 10^{-18}}{1.064 \cdot 10^{-6}} \\[4pt] &= 2.7 \cdot 10^{-9} \text{ degrees} \end{aligned}$$

The paper then lists what the real instrument adds to this simple picture. The first item:

> First, each arm contains a resonant optical cavity, formed by its two test mass mirrors, that multiplies the effect of a gravitational wave on the light phase by a factor of 300

With that factor the two arrows miss being opposite by $$300 \cdot 2.7 \cdot 10^{-9} = 8.1 \cdot 10^{-7}$$ degrees.

**The leftover.** By Step 7 the wave that reaches the sensor has the amplitude $$2\sin\tfrac{\varepsilon}{2}$$, in units of one returning beam:

$$2 \cdot \sin(4.05 \cdot 10^{-7}\,°) = 1.4 \cdot 10^{-8}$$

The two beams cancel except for 14 parts in a billion, and those 14 parts are the signal. The paper says that the signal is "proportional to the gravitational-wave strain". That follows too. Twice the strain gives twice the ε, and for angles this small the sine doubles when the angle doubles. Lesson 6.14 looks at that last statement closely.

This is a reading of two sentences with the tools of this lesson, and not a full account of the instrument. A light sensor answers to power, which goes with the square of the amplitude, and the square of $$1.4 \cdot 10^{-8}$$ would be hopelessly small. The paper names the cure, a homodyne readout, and leaves the details to a reference. In this lesson's words: the instrument is held a tiny fixed step away from perfect cancelling, so a small steady wave always reaches the sensor. The signal's wave is in phase with it and adds to it, amplitude to amplitude. A steady amplitude c plus a small signal s has the power $$(c + s)^2 = c^2 + 2cs + s^2$$, and the middle term changes in proportion to s.

**Amplitude and phase, again.** Later the paper states how well the output is known:

> The calibration is established to an uncertainty (1σ) of less than 10% in amplitude and 10 degrees in phase

Both descriptions of a wave from Step 4 appear in one sentence. The sign 1σ comes from statistics. It marks a typical size of the error and not a limit: larger errors do occur. How different is the reported wave from the true one, if both errors have just this size? The difference of two waves is the sum of one and the other turned upside down, so the arrows are $$180° - 10°$$ apart, with the lengths 1 and 1.1:

$$\begin{aligned} R &= \sqrt{1 + 1.21 - 2.2\cos 10°} \\[4pt] &= \sqrt{2.21 - 2.1666} \\[4pt] &= 0.208 \end{aligned}$$

That is a fifth of the wave. The 10° of phase alone give $$2\sin 5° = 0.174$$, and the 10% of amplitude alone give 0.1. So the error of the phase does more harm than the error of the amplitude, although "10 degrees" sounds small.

**Upside down, and not delayed.** To compare the two detectors, a figure of the paper lays the signal of one over the signal of the other. Its caption says that the data of the second detector are

> shifted in time by this amount and inverted (to account for the detectors’ relative orientations)

"This amount" is 6.9 ms, the time by which the wave reached one detector later than the other. The shift undoes that. The inverting is a separate matter: the arms of the two detectors point in different directions, so the same wave pushes their outputs in opposite senses. For one steady tone, inverting could be replaced by a further shift of half a period. This signal sweeps from 35 Hz to 250 Hz, and half a period is 14.3 ms at one end and 2.0 ms at the other. No single shift fits all of it. Turning the wave upside down does, because it turns every arrow by 180° whatever its frequency. That is the seventh mistake in the list above, avoided by the authors.

## In code

Optional. Nothing later depends on it.

The program adds waves in the way of Step 4. It splits each wave into its sine part and its cosine part, adds the parts and puts the totals together. It uses `atan2`, so the quarter of the plane takes care of itself. It also does not trust its own formula: `measured` finds the amplitude of a sum by trying 3600 angles and keeping the largest height.

```python
"""Adding waves of one frequency by their sine and cosine parts."""
from math import atan2, cos, degrees, hypot, radians, sin


def parts(amplitude, phase):
    """Sine part and cosine part of amplitude * sin(x + phase)."""
    angle = radians(phase)
    return amplitude * cos(angle), amplitude * sin(angle)


def one_wave(a, b):
    """Amplitude and phase, in degrees, of a sin x + b cos x."""
    return hypot(a, b), degrees(atan2(b, a))


def add(waves):
    """One wave for a list of (amplitude, phase) pairs."""
    pairs = [parts(amplitude, phase) for amplitude, phase in waves]
    return one_wave(sum(a for a, _ in pairs), sum(b for _, b in pairs))


def measured(waves, steps=3600):
    """The largest height of the sum, found by trying many angles."""
    best = 0.0
    for k in range(steps):
        x = 360 * k / steps
        height = sum(a * sin(radians(x + phase)) for a, phase in waves)
        best = max(best, height)
    return best


def leftover(frequency, delay):
    """What is left of a tone whose upside-down copy comes late."""
    late = 360 * frequency * delay
    return add([(1, 0), (1, 180 - late)])[0]


if __name__ == "__main__":
    for a, b in ((3, 4), (-3, 4), (-3, -4), (3, -4)):
        size, phase = one_wave(a, b)
        print(f"{a:2} sin x + {b:2} cos x = {size:.0f} sin(x + {phase:7.2f})")
    pair = [(3, 0), (5, 60)]
    size, phase = add(pair)
    print(f"3 and 5, 60 apart: {size:.3f} at {phase:.2f}")
    print(f"the same, measured: {measured(pair):.3f}")
    for frequency in (100, 200, 500, 1000, 2000, 5000):
        print(f"{frequency:5} Hz  {leftover(frequency, 0.0001):.3f}")
```

```text
 3 sin x +  4 cos x = 5 sin(x +   53.13)
-3 sin x +  4 cos x = 5 sin(x +  126.87)
-3 sin x + -4 cos x = 5 sin(x + -126.87)
 3 sin x + -4 cos x = 5 sin(x +  -53.13)
3 and 5, 60 apart: 7.000 at 38.21
the same, measured: 7.000
  100 Hz  0.063
  200 Hz  0.126
  500 Hz  0.313
 1000 Hz  0.618
 2000 Hz  1.176
 5000 Hz  2.000
```

The first four lines are the table of Step 3, with the right direction in every quarter. The next two are the waves of Step 6 with the amplitudes 3 and 5: the formula and the search agree on 7. The last six are the headphone of Step 7, with its delay of 0.1 ms.

**Your turn.** Write a function `chain(count, step)` that gives the amplitude of `count` equal waves, each `step` degrees after the one before. Use it to check the three wires of problem 6 and the antenna row of problem 12: 3 waves at 120°, then 8 waves at 0°, 10°, 45° and 67.5°, and 64 waves at 5.625°.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def chain(count, step):
    """Amplitude of count equal waves, each step degrees after the last."""
    return add([(1, k * step) for k in range(count)])[0]


for count, step in ((3, 120), (8, 0), (8, 10), (8, 45), (8, 67.5), (64, 5.625)):
    print(f"{count:2} waves, {step:7.3f} apart: {chain(count, step):.3f}")
```

```text
 3 waves, 120.000 apart: 0.000
 8 waves,   0.000 apart: 8.000
 8 waves,  10.000 apart: 7.375
 8 waves,  45.000 apart: 0.000
 8 waves,  67.500 apart: 1.800
64 waves,   5.625 apart: 0.000
```

The three wires give zero, and so do the eight antennas at 45° and the 64 antennas at 5.625°, the first zero of each row. The 7.375 and the 1.800 are the values of problem 12. The zeros are exact on paper. In the program they are sums of rounded numbers, about $$10^{-16}$$, and three decimals hide that.

</details>
