---
title: "Trigonometry from Exponentials"
description: "A loudspeaker amplifier gets one pure tone and gives back two. The second one was hidden in the cube of a cosine, and this lesson shows how to see it. A cosine is two arrows that turn against each other. Written that way, every product, power and sum of waves becomes a short piece of algebra, and each trigonometric identity can be rebuilt in a few lines. With that you explain radio stations where nobody transmits, clean the signal of a heart monitor, find the power of a wave buoy, make green light from invisible light, and see why a four-cylinder engine shakes."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/complex-numbers/eulers-formula/
  - /math/complex-numbers/powers-and-roots/
  - /math/trigonometry/angle-sums/
next:
  - /math/complex-numbers/hyperbolic-functions/
---

## The problem

A technician tests an amplifier. She sends in one pure tone, a cosine wave of 440 turns a second. She turns the volume up, and next to the tone she hears a second one, high and thin. She measures it: 1320 turns a second. That is exactly three times 440.

Nobody sent 1320 into the amplifier. Where does it come from?

At high volume the amplifier can no longer follow the tips of the wave. It flattens them a little. If the input is x, between −1 and 1, the output is roughly

$$y = x - 0.3\,x^3$$

For small x the cube hardly counts. For x = 1 the output is 0.7 instead of 1.

{% include figure.html name="tfe-amp" caption="Dashed: a perfect copy of the tone. Solid: what the amplifier gives back. The tips are flattened." %}

The input is $$x = \cos\theta$$, and θ grows with time. So the output contains $$\cos^3\theta$$. Somewhere in this cube there must be a wave that swings three times as fast.

You could look for a formula for $$\cos^3\theta$$ in a table. You could also build it from the angle sums of lesson 6.8, in about ten lines, if you use them in the right order. And tomorrow somebody asks for $$\sin^4\theta$$, or for the product of two tones.

**Which pure waves are hidden in a power or a product of waves, how strong is each of them, and is there one method that finds them every time?**

## Building the idea

### Step 1: A cosine is two arrows

Euler's formula turns an angle into an arrow of length 1:

$$e^{i\theta} = \cos\theta + i\sin\theta$$

The cosine is the shadow of this arrow on the real axis. A shadow is awkward to calculate with. So look for a way to get the cosine without a shadow.

Take a second arrow, the mirror image of the first. It has the angle −θ:

$$e^{-i\theta} = \cos\theta - i\sin\theta$$

Add the two. The parts with i point in opposite directions and cancel. The real parts are equal and add up to $$2\cos\theta$$. Divide by 2:

$$\cos\theta = \frac{e^{i\theta} + e^{-i\theta}}{2}$$

{% include figure.html name="tfe-pair" caption="Left: an arrow and its mirror image add up to twice the cosine, on the real axis. Right: their difference is 2i times the sine, on the vertical axis." %}

Now let θ grow with time. One arrow turns to the left, the other turns to the right at the same speed. They meet on the right, separate, and meet again on the left. Their sum never leaves the real axis. It swings back and forth.

You can do this with your hands. Draw two circles in the air in front of you, one with each hand. Start both at the same point on the right, and let the hands go round in opposite directions. When one is above the middle, the other is just as far below. Only the movement to the left and right is common to both.

Machines use it as well. Problem 9 has an engine in which two weights turn against each other for exactly this reason.

### Step 2: A sine is the difference

Subtract the arrows instead. Now the real parts cancel, and $$2i\sin\theta$$ is left:

$$\sin\theta = \frac{e^{i\theta} - e^{-i\theta}}{2i}$$

The i in the denominator is easy to forget. Here is why it has to be there. The difference of an arrow and its mirror image points straight up or straight down. It is a number times i. The sine is an ordinary number. So the i has to be divided out.

Test both formulas once with an angle that you know. For $$\theta = \tfrac{\pi}{2}$$ the arrows are i and −i:

$$\begin{aligned} &\cos\tfrac{\pi}{2} = \frac{i + (-i)}{2} = 0, \\[4pt] &\sin\tfrac{\pi}{2} = \frac{i - (-i)}{2i} = \frac{2i}{2i} = 1 \end{aligned}$$

You will read these two formulas from right to left just as often:

$$e^{i\theta} + e^{-i\theta} = 2\cos\theta, \qquad e^{i\theta} - e^{-i\theta} = 2i\sin\theta$$

**A pair with a plus is two cosines. A pair with a minus is 2i sines.**

### Step 3: One method for everything

Exponentials follow one rule when they are multiplied: the exponents add. Cosines and sines follow a dozen rules. So do the multiplying where it is easy.

1. **Translate.** Write every cosine and sine as a pair of arrows.
2. **Multiply out.** Exponents add. This is plain algebra.
3. **Read back.** Collect the pairs, and turn each into a cosine or a sine.

Try it on $$\cos^2\theta$$. Translate and multiply out:

$$\cos^2\theta = \frac{\left(e^{i\theta} + e^{-i\theta}\right)^2}{4} = \frac{e^{2i\theta} + 2 + e^{-2i\theta}}{4}$$

The 2 in the middle is $$2 \cdot e^{i\theta} \cdot e^{-i\theta}$$, and $$e^{i\theta} \cdot e^{-i\theta} = e^0 = 1$$. The two outer terms are a pair with a plus, so they are $$2\cos 2\theta$$:

$$\cos^2\theta = \frac{2 + 2\cos 2\theta}{4} = \frac12 + \frac12\cos 2\theta$$

This is the formula of lesson 6.8 for a squared wave. It took two lines, and there was nothing to remember.

The method also explains what happens. Think of $$e^{ik\theta}$$ as an arrow with the **speed** k: while θ makes one turn, it makes k turns. A negative k turns the other way. Multiplying arrows adds their speeds. In $$\cos\theta$$ the speeds are 1 and −1. In the square, every arrow meets every arrow:

| | speed 1 | speed −1 |
| --- | --- | --- |
| speed 1 | 2 | 0 |
| speed −1 | 0 | −2 |

So the speeds 2 and −2 come up once, and the speed 0 twice. An arrow of speed 0 does not turn at all. It is a constant. That is why the square of a wave has a constant part.

### Step 4: The hidden tone

Now the cube. The binomial theorem (lesson 5.8) has the coefficients 1, 3, 3, 1:

$$\begin{aligned} \cos^3\theta &= \frac{\left(e^{i\theta} + e^{-i\theta}\right)^3}{8} \\[4pt] &= \frac{e^{3i\theta} + 3e^{i\theta} + 3e^{-i\theta} + e^{-3i\theta}}{8} \end{aligned}$$

There it is, an arrow of speed 3. Read the pairs back:

$$\cos^3\theta = \frac{2\cos 3\theta + 3 \cdot 2\cos\theta}{8} = \frac14\cos 3\theta + \frac34\cos\theta$$

{% include figure.html name="tfe-speeds" caption="The arrows inside the first three powers of a cosine. Each bar stands at a speed, and its height is the strength of the arrow. The strengths of each power add up to 1." %}

The output of the amplifier is

$$\begin{aligned} y &= \cos\theta - 0.3\left(\frac34\cos\theta + \frac14\cos 3\theta\right) \\[4pt] &= 0.775\cos\theta - 0.075\cos 3\theta \end{aligned}$$

So the technician hears 440 with the strength 0.775 and 1320 with the strength 0.075. The second tone is about 10% as strong as the first.

**Check.** At θ = 0 the input is 1, and the output must be 1 − 0.3 = 0.7. And 0.775 − 0.075 = 0.700.

{% include figure.html name="tfe-parts" caption="The flattened wave is the sum of two pure waves. At the tips the fast one points the other way and pushes them down." %}

The result also tells her what to do. At half the volume the input is $$0.5\cos\theta$$. The cube is then $$0.5^3 = 0.125$$ times as large. The wanted tone has the strength $$0.5 - 0.3 \cdot 0.125 \cdot 0.75 = 0.472$$, and the unwanted one $$0.3 \cdot 0.125 \cdot 0.25 = 0.0094$$. Now it is only 2% as strong. Half the volume, and the false tone falls to an eighth.

### Step 5: Powers of a sine, and the signs

With a sine the algebra is the same, and the i needs care:

$$\sin^3\theta = \frac{\left(e^{i\theta} - e^{-i\theta}\right)^3}{(2i)^3} = \frac{e^{3i\theta} - 3e^{i\theta} + 3e^{-i\theta} - e^{-3i\theta}}{-8i}$$

Two things happened. The signs alternate, because every arrow $$-e^{-i\theta}$$ brings a minus. And $$(2i)^3 = 8i^3 = -8i$$.

The outer pair has a minus, so it is $$2i\sin 3\theta$$. The inner pair is $$-3\left(e^{i\theta} - e^{-i\theta}\right) = -6i\sin\theta$$. The i cancels:

$$\sin^3\theta = \frac{2i\sin 3\theta - 6i\sin\theta}{-8i} = \frac34\sin\theta - \frac14\sin 3\theta$$

Three quick checks catch nearly every slip in such a calculation:

- **The i must disappear.** You started with real numbers, so you must end with real numbers. An i that is left over means that a pair was read wrongly, or that $$(2i)^n$$ was.
- **One easy angle.** At θ = 90° the left side is 1. On the right, sin 270° is −1, so $$\tfrac34 + \tfrac14 = 1$$. Good.
- **Even stays even.** A cosine does not change if θ becomes −θ. A sine changes its sign. So $$\sin^3\theta$$ changes its sign and can contain only sines. $$\sin^4\theta$$ does not change and can contain only cosines and a constant.

### Step 6: Products, and all the formulas of lesson 6.8

Two different angles make no difference. Take $$\cos\alpha\cos\beta$$. Every arrow of the first meets every arrow of the second:

$$\begin{aligned} \cos\alpha\cos\beta &= \frac{e^{i(\alpha+\beta)} + e^{i(\alpha-\beta)} + e^{-i(\alpha-\beta)} + e^{-i(\alpha+\beta)}}{4} \\[4pt] &= \frac{\cos(\alpha+\beta) + \cos(\alpha-\beta)}{2} \end{aligned}$$

The two outer terms are one pair, the two inner terms are the other. With sines there are two factors 2i, and $$2i \cdot 2i = -4$$:

$$\begin{aligned} \sin\alpha\sin\beta &= \frac{e^{i(\alpha+\beta)} - e^{i(\alpha-\beta)} - e^{-i(\alpha-\beta)} + e^{-i(\alpha+\beta)}}{-4} \\[4pt] &= \frac{\cos(\alpha-\beta) - \cos(\alpha+\beta)}{2} \end{aligned}$$

**Multiply two waves, and you get their sum speed and their difference speed.** A radio lives from this, as lesson 6.8 showed.

What about the angle sums themselves? They are hidden in one line. $$e^{i(\alpha+\beta)}$$ is $$e^{i\alpha} \cdot e^{i\beta}$$, so

$$\begin{aligned} &\cos(\alpha+\beta) + i\sin(\alpha+\beta) \\[4pt] &\quad = (\cos\alpha + i\sin\alpha)(\cos\beta + i\sin\beta) \end{aligned}$$

Multiply the brackets. The real part is $$\cos\alpha\cos\beta - \sin\alpha\sin\beta$$, and the part with i is $$\sin\alpha\cos\beta + \cos\alpha\sin\beta$$. Two formulas from one multiplication, with the right signs.

### Step 7: The other way round

So far a power became a sum of waves with multiples of θ. Sometimes you need the reverse. You have $$\cos 3\theta$$ and want it in terms of $$\cos\theta$$, for example to solve an equation.

Here De Moivre's formula of lesson 7.6 is the right tool. Write c for $$\cos\theta$$ and s for $$\sin\theta$$:

$$\begin{aligned} \cos 3\theta + i\sin 3\theta &= (c + is)^3 \\[4pt] &= c^3 + 3ic^2s - 3cs^2 - is^3 \end{aligned}$$

The real parts must agree, and so must the parts with i:

$$\cos 3\theta = c^3 - 3cs^2, \qquad \sin 3\theta = 3c^2s - s^3$$

With $$s^2 = 1 - c^2$$ the first becomes $$\cos 3\theta = 4c^3 - 3c$$. This is the formula that solved a cubic equation in lesson 7.1.

Which way to go? **To add up, to average or to hear the tones, go from powers to multiples. To solve an equation for θ, go from multiples to powers.**

### Step 8: Take out the middle

The third kind of task is a sum of waves that you want as a product. In lesson 7.5 you took the middle out of $$1 + e^{i\delta}$$. It works for any two arrows of the same length.

The arrows $$e^{i\alpha}$$ and $$e^{i\beta}$$ have the middle direction $$m = \tfrac{\alpha + \beta}{2}$$. Each is half the difference away from it, $$d = \tfrac{\alpha - \beta}{2}$$, one on each side. So $$\alpha = m + d$$ and $$\beta = m - d$$, and

$$e^{i\alpha} + e^{i\beta} = e^{im}\left(e^{id} + e^{-id}\right) = 2\cos d \; e^{im}$$

A turning part $$e^{im}$$ and a real number $$2\cos d$$ in front. Take the real part on both sides, then the part with i:

$$\begin{aligned} &\cos\alpha + \cos\beta = 2\cos\tfrac{\alpha-\beta}{2}\cos\tfrac{\alpha+\beta}{2}, \\[4pt] &\sin\alpha + \sin\beta = 2\cos\tfrac{\alpha-\beta}{2}\sin\tfrac{\alpha+\beta}{2} \end{aligned}$$

With a minus between the arrows the bracket is a difference, and it gives $$2i\sin d$$:

$$e^{i\alpha} - e^{i\beta} = 2i\sin d \; e^{im}$$

Remember the move: **pull out the middle, and what is left in the bracket is a pair.**

### Step 9: Long sums

The move pays most when there are many waves. Take n arrows, each turned by the angle x against the one before:

$$1 + e^{ix} + e^{2ix} + \dots + e^{i(n-1)x}$$

This is a geometric sequence with the factor $$e^{ix}$$. Lesson 5.2 has the sum:

$$\frac{e^{inx} - 1}{e^{ix} - 1}$$

It is correct, but it does not show how long the result is. Take out the middle, above and below. Above, the middle between nx and 0 is $$\tfrac{nx}{2}$$. Below, it is $$\tfrac{x}{2}$$:

$$\frac{e^{inx} - 1}{e^{ix} - 1} = \frac{2i\sin\frac{nx}{2}\;e^{inx/2}}{2i\sin\frac{x}{2}\;e^{ix/2}} = \frac{\sin\frac{nx}{2}}{\sin\frac{x}{2}}\;e^{i(n-1)x/2}$$

Now you see everything. The fraction with the two sines says how long the sum is. The exponential says where it points: in the direction $$\tfrac{(n-1)x}{2}$$, which is the middle between the first and the last arrow. If the chain is so long that it winds round more than once, the fraction can become negative. Then the sum points the opposite way, and its length is the fraction without the minus.

{% include figure.html name="tfe-chain" caption="Eight arrows laid end to end, each turned by 25 degrees against the one before. Their sum has the length sin 100° / sin 12.5° = 4.55 and points in the middle direction, 87.5 degrees." %}

Real parts and imaginary parts give two formulas for nothing, for example

$$\begin{aligned} &1 + \cos x + \cos 2x + \dots + \cos (n-1)x \\[4pt] &\quad = \frac{\sin\frac{nx}{2}}{\sin\frac{x}{2}}\cos\frac{(n-1)x}{2} \end{aligned}$$

If x is a multiple of a full turn, the fraction is $$\tfrac00$$. Then do not use it. All arrows point in the same direction, and the sum is n.

### Step 10: Where the shortcut stops

There is a shorter way to write a cosine: $$\cos\theta$$ is the real part of $$e^{i\theta}$$. Steps 8 and 9 used it. You calculate with single arrows and take the real part at the end.

That is allowed as long as you only **add** waves and multiply them by **real** numbers. The real part of a sum is the sum of the real parts.

It is not allowed when you **multiply** two waves. The real part of $$e^{i\alpha} \cdot e^{i\beta}$$ is $$\cos(\alpha + \beta)$$. The product $$\cos\alpha\cos\beta$$ also has the part with $$\alpha - \beta$$, and the shortcut has lost it.

So: for sums, one arrow is enough. **For products and powers, use the pair.** Example 3 shows what it costs to forget this.

## Where the formula comes from

**The two formulas.** They come from Euler's formula, written twice. The cosine does not change if θ becomes −θ, and the sine changes its sign:

$$\begin{aligned} e^{i\theta} &= \cos\theta + i\sin\theta \\[4pt] e^{-i\theta} &= \cos\theta - i\sin\theta \end{aligned}$$

The sum of the lines is $$2\cos\theta$$. The difference is $$2i\sin\theta$$.

**Why the method never fails.** Take any expression that is built from $$\cos\theta$$ and $$\sin\theta$$ by adding and multiplying. Translate it. Products of exponentials $$e^{ij\theta} \cdot e^{ik\theta}$$ are again exponentials, so after multiplying out you always have a sum of the form

$$\begin{aligned} &c_{-n}\,e^{-in\theta} + \dots + c_{-1}\,e^{-i\theta} + c_0 + c_1\,e^{i\theta} \\[4pt] &\quad {} + \dots + c_n\,e^{in\theta} \end{aligned}$$

with ordinary complex numbers $$c_k$$. If the expression is real for every θ, the arrows come in mirror pairs: $$c_{-k}$$ is the conjugate of $$c_k$$. The reason is that a real number is its own conjugate. Taking the conjugate of the whole sum turns $$c_k\,e^{ik\theta}$$ into $$\overline{c_k}\,e^{-ik\theta}$$, and since the sum stays the same, this must be the arrow with the speed −k that was there already. (The next paragraph shows that the numbers in front are fixed.) A pair with $$c_k = a + bi$$ then gives

$$(a + bi)\,e^{ik\theta} + (a - bi)\,e^{-ik\theta} = 2a\cos k\theta - 2b\sin k\theta$$

so reading back always works too.

**Why there is only one answer.** Suppose two people reach two sums of this form for the same expression. Could both be right and still have different numbers $$c_k$$? No. Subtract the two sums. The difference is zero for every θ. Write u for $$e^{i\theta}$$ and multiply by $$u^n$$, so that no negative powers are left. The result is a polynomial in u which is zero at every point of the unit circle. A polynomial that is not zero everywhere has only finitely many zeros, at most as many as its degree (lesson 3.6). So all its coefficients are zero, and the two sums were the same.

This is what allows you to say "the wave of speed 3 **in** $$\cos^3\theta$$ has the strength $$\tfrac14$$". There is no second way to split the cube into pure waves.

**The long sum.** Step 9 used one new idea, the middle. Check it with the smallest case. For n = 2 the formula says $$\tfrac{\sin x}{\sin(x/2)}\,e^{ix/2}$$. By the double angle, $$\sin x = 2\sin\tfrac x2\cos\tfrac x2$$, so this is $$2\cos\tfrac x2\,e^{ix/2}$$. That is $$1 + e^{ix}$$, as in Step 8.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw an arrow at the angle θ and its mirror image at −θ. The sum lies on the real axis and is twice the cosine. The difference lies on the vertical axis and is 2i times the sine. That is all you have to keep. For a product or a power, write the pairs, multiply out, and collect the pairs again. For a sum of two arrows, pull out the middle direction. For a long sum, use the geometric series and pull out the middle above and below. After every calculation, look if the i has gone, and put in one angle that you know.
</div>

## Worked by hand

### Example 1: The station that does not exist

A driver passes between two strong radio transmitters. One sends on 97.3 MHz, the other on 98.1 MHz. On 98.9 MHz nobody transmits. But when she tunes the radio to 98.9, she hears both programmes at once. Two kilometres further on, the ghost is gone.

The input stage of her radio is an amplifier. For very strong signals it flattens the tips, like the one in the opening. For this radio

$$y = x - 0.02\,x^3$$

and near the masts the input is $$x = \cos\alpha + \cos\beta$$. The angle α makes 97.3 million turns a second and β makes 98.1 million.

**Asked.** Which false stations does the radio make, how strong are they, and what can the driver do?

**Plan.** The cube makes new speeds. Write x as four arrows and look at which speeds can come out when three of them are multiplied. Then keep only the ones that fall into the radio band, from 87.5 to 108 MHz.

**Work.** Write a for $$e^{i\alpha}$$ and b for $$e^{i\beta}$$. Then

$$\begin{aligned} &x = \frac{a + a^{-1} + b + b^{-1}}{2}, \\[4pt] &x^3 = \frac{\left(a + a^{-1} + b + b^{-1}\right)^3}{8} \end{aligned}$$

There are 64 products. You do not have to write them all. Multiplying three brackets means: choose one arrow from each bracket, and add their speeds. So ask what the choices can give.

- **Three times the same arrow**, such as a · a · a: the speed 3α, about 292 MHz. Far outside the band. The radio filters it out.
- **Two of one kind and one of the other**, such as b · b · a: the speed 2β + α, about 294 MHz. Also outside.
- **Two of one kind and the other one backwards**, b · b · a⁻¹: the speed 2β − α. In MHz that is $$2 \cdot 98.1 - 97.3 = 98.9$$. Here is the ghost.

The same choice with a and b exchanged gives $$2 \cdot 97.3 - 98.1 = 96.5$$. So there is a second ghost on the other side.

How strong? The arrow a⁻¹ can come from the first, the second or the third bracket. That is three ways, so the arrow of speed 2β − α has the strength $$\tfrac38$$. Its mirror image has the same. The pair is $$\tfrac38 \cdot 2\cos(2\beta - \alpha)$$, and with the factor 0.02:

$$0.02 \cdot \tfrac34 = 0.015$$

The stations themselves also get something from the cube. The speed α comes from a · a · a⁻¹ in 3 ways and from a · b · b⁻¹ in 6 ways. That is $$\tfrac98$$ for the arrow and $$\tfrac94$$ for the cosine. So each station keeps the strength

$$1 - 0.02 \cdot \tfrac94 = 0.955$$

{% include figure.html name="tfe-ghosts" caption="The radio band near the two stations. The ghosts are as far outside as the stations are apart. Their bars are drawn ten times too high, otherwise you would not see them." %}

**Close.** Test the cube at a moment that you know. If both waves are at their tip, then x = 2 and $$x^3 = 8$$. The parts are the waves with 3α and 3β, with the strength $$\tfrac14$$ each, four mixed waves with $$\tfrac34$$ each, and the two stations with $$\tfrac94$$ each. Together $$\tfrac12 + 3 + \tfrac92 = 8$$. Nothing was forgotten.

What can she do? Drive on, or make the signal weaker. That sounds odd, but some radios have a button for it. If both inputs are halved, the ghosts shrink with the cube, to an eighth: 0.0019. The stations only shrink to $$0.5 - 0.02 \cdot 0.125 \cdot \tfrac94 = 0.494$$. The ghost is now 0.4% of a station and no longer 1.6%. A stronger amplifier would have made it worse.

### Example 2: A clean heartbeat

A heart monitor measures a small voltage on the skin, 500 times a second. The cables in the walls disturb it with a hum of 50 turns a second, which can be larger than the heartbeat itself. The simplest cure is averaging: the monitor shows, at every moment, the mean of the last 10 readings.

**Asked.** How much of the hum is left? And how much of the heartbeat survives? The steep tip of a heartbeat needs waves up to 10 turns a second and more, so ask for 10.

**Plan.** Send one turning arrow through the averaging and see what comes out. Between two readings the arrow turns by $$x = 2\pi \cdot \tfrac{f}{500}$$, where f is the number of turns a second. The mean of ten arrows is a long sum, divided by 10.

**Work.** By Step 9 the mean of n arrows has the size

$$M = \frac{\sin\frac{nx}{2}}{n\,\sin\frac{x}{2}}$$

For the hum, $$x = \tfrac{2\pi}{10}$$ and $$\tfrac{nx}{2} = \pi$$. Since sin π = 0, the mean is **zero**. Ten readings are exactly one turn of the hum. The arrows are the ten roots of 1, and they balance (lesson 7.6).

For the wave with f = 10, $$x = 0.12566$$ and $$\tfrac{nx}{2} = 0.62832$$:

$$M = \frac{\sin 0.62832}{10\,\sin 0.06283} = \frac{0.58779}{0.62791} = 0.936$$

About 94% of it survives. The hum is gone, and the heartbeat is nearly untouched.

{% include figure.html name="tfe-window" caption="How much of a wave survives when 10 readings are averaged (solid) and when 25 are averaged (dashed). The first zero lies where the readings cover exactly one turn." %}

**Your move.** The hospital sends the monitor to Canada. There the hum has 60 turns a second. How much of it is left with 10 readings? A technician says: "Then we take the mean of 25 readings instead." Does that work, and what does it cost? Work it out. Then open.

<details class="check" markdown="1">
<summary>The rest of the example</summary>

With f = 60 the arrow turns by $$x = 2\pi \cdot \tfrac{60}{500} = 0.75398$$ between two readings. For n = 10, $$\tfrac{nx}{2} = 3.7699$$:

$$M = \frac{\sin 3.7699}{10\,\sin 0.37699} = \frac{-0.58779}{3.6812} = -0.160$$

So 16% of the hum is left. (The minus means that it now swings the other way.) If the hum is larger than the heartbeat, that is far too much.

With 25 readings, $$\tfrac{nx}{2} = 9.4248 = 3\pi$$. The sine is zero again: 25 readings are exactly three turns of the 60 hum. The technician is right.

But look at the wave with f = 10. Now $$\tfrac{nx}{2} = 25 \cdot 0.062832 = 1.5708$$:

$$M = \frac{\sin 1.5708}{25\,\sin 0.06283} = \frac{1}{1.5698} = 0.637$$

More than a third of it is lost. The tip of the heartbeat becomes lower and wider, and a doctor could read it as a sign of a weak heart.

**Close.** There is a better way. Let the monitor measure 600 times a second and average 10 readings. They cover exactly one turn of the hum again, because 600 = 10 · 60. The wave with f = 10 then turns by $$x = 0.10472$$ between readings, and

$$M = \frac{\sin 0.5236}{10\,\sin 0.05236} = \frac{0.5}{0.52336} = 0.955$$

The rule behind it: a mean removes a wave completely if the readings cover whole turns. To disturb the slow waves as little as possible, let them cover just one.

The formula also has the part $$e^{i(n-1)x/2}$$. It says that the mean belongs to the middle of the ten readings, and not to the last one. The curve on the screen is 4.5 readings late, which is 9 thousandths of a second at 500 readings a second. That is the same for every wave, so the shape does not suffer.

</details>

### Example 3: Off the usual path. The buoy that gives no power

A buoy rides on the sea and drives a generator. The waves push it up and down with the force F, and it moves with the speed v:

$$F = 12\cos\omega t \ \text{kN}, \qquad v = 0.8\cos(\omega t - 60°) \ \text{m/s}$$

The speed is a sixth of a turn behind the force. Power is force times speed. An engineer wants to know the mean power that the sea gives to the buoy.

**Asked.** The mean of $$F \cdot v$$.

Try it for ten minutes before you open the rest.

<details class="check" markdown="1">
<summary>The rest of the example</summary>

**The wrong turn.** The engineer has just learned to write waves as arrows. "F is the real part of $$12e^{i\omega t}$$, and v is the real part of $$0.8e^{i(\omega t - 60°)}$$. So I multiply the arrows and take the real part at the end."

$$\begin{aligned} &12e^{i\omega t} \cdot 0.8e^{i(\omega t - 60°)} = 9.6\,e^{i(2\omega t - 60°)}, \\[4pt] &\text{real part } 9.6\cos(2\omega t - 60°) \end{aligned}$$

This is a pure wave. It is above zero as often as below, and its mean is 0. "The buoy gives no power. We can stop the project."

**How to notice.** Common sense first. The force and the speed point the same way most of the time, so the sea must be doing work.

Then test one moment. A quarter turn after the start, $$\omega t = 90°$$, the force is $$12\cos 90° = 0$$. No force means no power. But the engineer's formula gives $$9.6\cos 120° = -4.8$$ kW. So it is wrong.

A test at the start would have missed it: at t = 0 both the true power and the formula give 4.8 kW. One test is not always enough. Take a moment at which one of the two waves is zero.

**The way out.** This is a product, so use the pairs (Step 6). The two arrows of F meet the two arrows of v. The speeds ω and ω give 2ω, and the speeds ω and −ω give 0. The arrows that turn against each other make something that stands still:

$$\begin{aligned} F \cdot v &= 12 \cdot 0.8 \cdot \frac{\cos(2\omega t - 60°) + \cos 60°}{2} \\[4pt] &= 4.8\cos(2\omega t - 60°) + 2.4 \end{aligned}$$

The wave has the mean 0. The constant stays: the mean power is 2.4 kW.

{% include figure.html name="tfe-buoy" caption="Force, speed and power over one wave. The power swings twice as fast as the force, around the mean of 2.4 kW. For a short time it is negative: then the buoy pushes the sea." %}

**Close.** The new formula gives $$4.8\cos 120° + 2.4 = 0$$ at $$\omega t = 90°$$, as it must. The engineer's shortcut kept the part that averages to nothing and lost the part that lights the lamps.

There is a correct shortcut for the mean. Turn one of the arrows around before you multiply, that is, take its conjugate. Then the speeds cancel, and only the constant is left:

$$\begin{aligned} \text{mean of } F \cdot v &= \tfrac12\,\text{Re}\left(12 \cdot 0.8\,e^{+i\,60°}\right) \\[4pt] &= \tfrac12 \cdot 9.6 \cdot 0.5 \\[4pt] &= 2.4 \ \text{kW} \end{aligned}$$

Lesson 7.9 on rotating arrows will use it all the time. Notice also what the 60° does. If the buoy moved in step with the force, the mean would be 4.8 kW. A quarter turn behind, it would really be zero. The builders of such buoys spend much of their effort on this one angle.

</details>

## What people get wrong

1. **Losing the i below the sine.** $$\sin^2\theta$$ is written as $$\tfrac14\left(e^{i\theta} - e^{-i\theta}\right)^2$$, and out comes $$\tfrac12\cos 2\theta - \tfrac12$$. That is never positive. *How to notice:* the square of a real number cannot be negative. The denominator is $$(2i)^2 = -4$$.

2. **Losing the 2 of a pair.** $$\tfrac18\left(e^{3i\theta} + e^{-3i\theta}\right)$$ is not $$\tfrac18\cos 3\theta$$. A pair is **two** cosines, so it is $$\tfrac14\cos 3\theta$$. *How to notice:* put in θ = 0. All arrows are 1, so the strengths of the arrows add up to the value there.

3. **Multiplying real parts.** The real part of $$e^{i\alpha}e^{i\beta}$$ is not $$\cos\alpha\cos\beta$$. *How to notice:* the result has one wave, and a product of two waves has two. The slow one is missing.

4. **Mixing up the power and the multiple.** $$\cos^3\theta$$ is not $$\cos 3\theta$$, and $$(e^{i\theta} + e^{-i\theta})^3$$ is not $$e^{3i\theta} + e^{-3i\theta}$$. *How to notice:* count. A cube of two terms has $$2^3 = 8$$ products, and the coefficients 1, 3, 3, 1 add up to 8.

5. **Using the long sum where it says nothing.** For x = 0 or x = 360° the formula has the form $$\tfrac00$$, and a calculator shows an error or, close by, nonsense from rounding. *How to notice:* ask what the arrows do. If each is turned by a full turn, or not at all, they all point the same way, and the sum is n.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Translate. Write (a) and (b) as pairs of arrows, and (c) to (f) without exponentials.

- (a) $$6\cos 5t$$
- (b) $$4\sin 3t$$
- (c) $$5e^{2ix} + 5e^{-2ix}$$
- (d) $$3ie^{ix} - 3ie^{-ix}$$
- (e) $$(2 - i)\,e^{ix} + (2 + i)\,e^{-ix}$$
- (f) $$e^{ix} + 2e^{-ix}$$. Is this a real number for every x?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A cosine is half a pair with a plus, so $$6\cos 5t = 3e^{5it} + 3e^{-5it}$$.

(b) Here the divisor is 2i, and $$\tfrac{4}{2i} = -2i$$. So $$4\sin 3t = -2i\,e^{3it} + 2i\,e^{-3it}$$.

(c) A pair with a plus is two cosines: $$5 \cdot 2\cos 2x = 10\cos 2x$$.

(d) Take 3i out. The pair has a minus, so it is $$2i\sin x$$, and $$3i \cdot 2i\sin x = -6\sin x$$.

(e) Sort by the numbers in front. The 2 stands before a pair with a plus, and −i before a pair with a minus:

$$\begin{aligned} &2\left(e^{ix} + e^{-ix}\right) - i\left(e^{ix} - e^{-ix}\right) \\[4pt] &\quad = 4\cos x - i \cdot 2i\sin x \\[4pt] &\quad = 4\cos x + 2\sin x \end{aligned}$$

(f) The two arrows are not mirror images, because the second one is twice as long. The parts with i do not cancel: $$e^{ix} + 2e^{-ix} = 3\cos x - i\sin x$$. It is real only where sin x = 0.

**Check.** Put x = 0 into (c), (d) and (e). The left sides are 10, 3i − 3i = 0 and (2 − i) + (2 + i) = 4. The right sides are 10, 0 and 4.

**Answer:** (a) $$3e^{5it} + 3e^{-5it}$$. (b) $$-2i\,e^{3it} + 2i\,e^{-3it}$$. (c) $$10\cos 2x$$. (d) $$-6\sin x$$. (e) $$4\cos x + 2\sin x$$. (f) $$3\cos x - i\sin x$$, which is not real for every x.

</details>

**2.** Write each power as a sum of pure waves.

- (a) $$\cos^4 x$$
- (b) $$\sin^4 x$$
- (c) $$\sin^2 x\cos^2 x$$
- (d) Subtract (b) from (a). Can you explain the short result without exponentials?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The coefficients of the fourth power are 1, 4, 6, 4, 1, and the denominator is $$2^4 = 16$$:

$$\begin{aligned} \cos^4 x &= \frac{e^{4ix} + 4e^{2ix} + 6 + 4e^{-2ix} + e^{-4ix}}{16} \\[4pt] &= \frac{2\cos 4x + 8\cos 2x + 6}{16} \\[4pt] &= \frac38 + \frac12\cos 2x + \frac18\cos 4x \end{aligned}$$

(b) The signs alternate, and $$(2i)^4 = 16$$, because $$i^4 = 1$$:

$$\begin{aligned} \sin^4 x &= \frac{e^{4ix} - 4e^{2ix} + 6 - 4e^{-2ix} + e^{-4ix}}{16} \\[4pt] &= \frac38 - \frac12\cos 2x + \frac18\cos 4x \end{aligned}$$

(c) First $$\sin x\cos x = \tfrac12\sin 2x$$. Then square:

$$\begin{aligned} \sin^2 x\cos^2 x &= \frac14\sin^2 2x \\[4pt] &= \frac14\left(\frac12 - \frac12\cos 4x\right) \\[4pt] &= \frac18 - \frac18\cos 4x \end{aligned}$$

(d) The constants and the waves with 4x cancel. $$\cos^4 x - \sin^4 x = \cos 2x$$. Without exponentials: this is a difference of two squares, $$(\cos^2 x - \sin^2 x)(\cos^2 x + \sin^2 x)$$. The second bracket is 1, and the first is $$\cos 2x$$.

**Check.** At x = 0: (a) gives $$\tfrac38 + \tfrac48 + \tfrac18 = 1$$, (b) gives $$\tfrac38 - \tfrac48 + \tfrac18 = 0$$, and (c) gives 0. All are right.

**Answer:** (a) $$\tfrac38 + \tfrac12\cos 2x + \tfrac18\cos 4x$$. (b) $$\tfrac38 - \tfrac12\cos 2x + \tfrac18\cos 4x$$. (c) $$\tfrac18 - \tfrac18\cos 4x$$. (d) $$\cos 2x$$, a difference of two squares.

</details>

**3.** Write each product as a sum.

- (a) $$\sin 5x\cos 2x$$
- (b) $$\sin 3x\sin x$$
- (c) $$\cos x\cos 2x\cos 4x$$
- (d) Use (c) to find the exact value of $$\cos 20°\cos 40°\cos 80°$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) One factor has the divisor 2i, the other 2, so the denominator is 4i. The speeds are ±5 ± 2, and the sign comes from the sine:

$$\begin{aligned} \sin 5x\cos 2x &= \frac{e^{7ix} + e^{3ix} - e^{-3ix} - e^{-7ix}}{4i} \\[4pt] &= \frac12\sin 7x + \frac12\sin 3x \end{aligned}$$

(b) The denominator is $$(2i)^2 = -4$$:

$$\begin{aligned} \sin 3x\sin x &= \frac{e^{4ix} - e^{2ix} - e^{-2ix} + e^{-4ix}}{-4} \\[4pt] &= \frac12\cos 2x - \frac12\cos 4x \end{aligned}$$

(c) Each factor has two arrows, so there are 8 arrows, each with the strength $$\tfrac18$$. Their speeds are ±1 ± 2 ± 4. With +4 these are 7, 5, 3 and 1, and with −4 they are the negatives. So there are four pairs:

$$\begin{aligned} &\cos x\cos 2x\cos 4x \\[4pt] &\quad = \frac14\left(\cos x + \cos 3x + \cos 5x + \cos 7x\right) \end{aligned}$$

(d) Put in x = 20°. The bracket is $$\cos 20° + \cos 60° + \cos 100° + \cos 140°$$. By Step 8, the first and the last one together are $$2\cos 60°\cos 80° = \cos 80°$$, and $$\cos 100° = -\cos 80°$$. So these three cancel and only $$\cos 60° = \tfrac12$$ is left. The product is $$\tfrac14 \cdot \tfrac12 = \tfrac18$$.

**Check.** A calculator gives 0.93969 · 0.76604 · 0.17365 = 0.12500.

**Answer:** (a) $$\tfrac12\sin 7x + \tfrac12\sin 3x$$. (b) $$\tfrac12\cos 2x - \tfrac12\cos 4x$$. (c) $$\tfrac14(\cos x + \cos 3x + \cos 5x + \cos 7x)$$. (d) $$\tfrac18$$.

</details>

**4.** The other way round. Write c for $$\cos x$$ and s for $$\sin x$$.

- (a) Multiply out $$(c + is)^4$$. Find $$\cos 4x$$ in terms of c alone.
- (b) Find $$\sin 4x$$ in terms of c and s.
- (c) An angle x in the first quadrant has $$\cos x = 0.6$$. Find $$\cos 4x$$ and $$\sin 4x$$ without a calculator for the angle.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With the coefficients 1, 4, 6, 4, 1 and the powers $$i^2 = -1$$, $$i^3 = -i$$, $$i^4 = 1$$:

$$(c + is)^4 = c^4 + 4ic^3s - 6c^2s^2 - 4ics^3 + s^4$$

The real part is $$\cos 4x = c^4 - 6c^2s^2 + s^4$$. Replace $$s^2$$ by $$1 - c^2$$:

$$c^4 - 6c^2 + 6c^4 + 1 - 2c^2 + c^4 = 8c^4 - 8c^2 + 1$$

(b) The part with i is $$\sin 4x = 4c^3s - 4cs^3$$.

(c) In the first quadrant $$s = \sqrt{1 - 0.36} = 0.8$$. Then

$$\begin{aligned} \cos 4x &= 8 \cdot 0.1296 - 8 \cdot 0.36 + 1 = -0.8432 \\[4pt] \sin 4x &= 4 \cdot 0.216 \cdot 0.8 - 4 \cdot 0.6 \cdot 0.512 = -0.5376 \end{aligned}$$

**Check.** The two must satisfy the circle's equation: $$0.8432^2 + 0.5376^2 = 0.71099 + 0.28901 = 1.00000$$.

**Answer:** (a) $$8c^4 - 8c^2 + 1$$. (b) $$4c^3s - 4cs^3$$. (c) −0.8432 and −0.5376.

</details>

**5.** Take out the middle.

- (a) Write $$e^{2ix} - 1$$ as a real number times an arrow of length 1, up to a factor i.
- (b) Write $$\sin 7x - \sin 3x$$ as a product.
- (c) Find all angles x between 0° and 360° with $$\cos x + \cos 3x = 0$$.
- (d) Add up $$\cos 10° + \cos 20° + \cos 30° + \dots + \cos 80°$$ with one formula.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The middle between 2x and 0 is x. $$e^{2ix} - 1 = e^{ix}\left(e^{ix} - e^{-ix}\right) = 2i\sin x\;e^{ix}$$.

(b) The arrows are $$e^{7ix}$$ and $$e^{3ix}$$, the middle is 5x, half the difference is 2x. $$e^{7ix} - e^{3ix} = 2i\sin 2x\;e^{5ix}$$. The part with i on the left is $$\sin 7x - \sin 3x$$. On the right, i times the real part of $$e^{5ix}$$ counts: $$2\sin 2x\cos 5x$$.

(c) The middle is 2x, half the difference is x. So $$\cos x + \cos 3x = 2\cos x\cos 2x$$. A product is zero if one of its factors is zero. $$\cos x = 0$$ gives 90° and 270°. $$\cos 2x = 0$$ gives 45°, 135°, 225° and 315°.

(d) There are 8 arrows, each turned by 10°. The length of their sum is $$\tfrac{\sin 40°}{\sin 5°}$$. It points in the middle direction, between 10° and 80°, which is 45°:

$$\frac{\sin 40°}{\sin 5°}\cos 45° = \frac{0.64279}{0.087156} \cdot 0.70711 = 5.215$$

**Check.** For (d), add in pairs from the outside. $$\cos 10° + \cos 80° = 1.1585$$, $$\cos 20° + \cos 70° = 1.2817$$, $$\cos 30° + \cos 60° = 1.3660$$, $$\cos 40° + \cos 50° = 1.4088$$. The sum is 5.2150.

**Answer:** (a) $$2i\sin x\;e^{ix}$$. (b) $$2\sin 2x\cos 5x$$. (c) 45°, 90°, 135°, 225°, 270°, 315°. (d) 5.215.

</details>

### In the wild

**6.** Many green laser pointers contain no green laser. Inside is a laser for infrared light with the wavelength 1064 nm, which nobody can see. It shines through a small crystal, and green light comes out. The crystal answers to a light wave x with

$$y = x + b\,x^2$$

where b is a small number.

- (a) Put in $$x = A\cos\theta$$. Which waves come out, and with what strength?
- (b) A wave that swings twice as fast has half the wavelength. Which wavelength does the new light have?
- (c) The infrared light is made stronger, so that A is doubled. What happens to the green wave?
- (d) In a second crystal of the same kind, both the infrared and the green light are sent in together: $$x = \cos\theta + \cos 2\theta$$. Which speeds come out? Which of them are new light, and with what wavelengths?
- (e) Glass looks the same from both sides. If the light wave is turned upside down, the answer is turned upside down too: the answer to −x is −y. Show that glass cannot make green light in this way.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\cos^2\theta = \tfrac12 + \tfrac12\cos 2\theta$$, so

$$y = A\cos\theta + \frac{bA^2}{2} + \frac{bA^2}{2}\cos 2\theta$$

The old wave comes out with the strength A, and with it a constant and a wave that swings twice as fast, both with the strength $$\tfrac{bA^2}{2}$$.

(b) $$\tfrac{1064}{2} = 532$$ nm. That is green.

(c) A² becomes four times as large, so the green wave is four times as strong. That is why the infrared laser has to be a strong one, and why such pointers can be dangerous for the eyes if the filter for the invisible light is missing.

(d) The square of a sum of two waves contains the squares of both and twice their product:

$$(\cos\theta + \cos 2\theta)^2 = \cos^2\theta + \cos^2 2\theta + 2\cos\theta\cos 2\theta$$

The squares give the speeds 0, 2 and 4. The product gives the sum and the difference, 3 and 1. The speeds 1 and 2 were there before. The speed 4 is the green light, doubled once more. The speed 3 needs both waves together. Its wavelength is $$\tfrac{1064}{3} = 354.7$$ nm, which is ultraviolet. The speed 4 has 266 nm, also ultraviolet.

(e) Suppose glass had a part $$bx^2$$. The square does not change if x becomes −x. So the answer to −x would be $$-x + bx^2$$. By the rule for glass it must be $$-y = -x - bx^2$$. Both can be true for every x only if b = 0. Without the square there is no wave of speed 2.

A part with $$x^3$$ would be allowed, because it changes its sign with x. So glass could make speed 3, but never speed 2. For the green light one needs a crystal with two different sides.

**Check.** For (a) take θ = 0. The input is A, so y must be $$A + bA^2$$. The formula gives $$A + \tfrac{bA^2}{2} + \tfrac{bA^2}{2}$$. Good.

**Answer:** (a) $$A\cos\theta + \tfrac{bA^2}{2} + \tfrac{bA^2}{2}\cos 2\theta$$. (b) 532 nm. (c) It becomes four times as strong. (d) The speeds 0 to 4; new are 3 (354.7 nm) and 4 (266 nm). (e) The rule forces b = 0.

</details>

**7.** A cheap sound chip has to make a tone. It must give out 48,000 numbers a second, the values $$\sin k\theta$$ for k = 0, 1, 2 and so on. Computing a sine each time is too slow. The chip has only one fast multiplication and one subtraction per number.

- (a) Show that $$\sin (k+1)\theta = 2\cos\theta\,\sin k\theta - \sin (k-1)\theta$$.
- (b) What must the chip store before it starts, and what does it do in each step?
- (c) For the tone A with 440 turns a second, find θ in radians and the stored number $$2\cos\theta$$ to six decimals.
- (d) To save memory, someone rounds the stored number to three decimals, 1.997. Which tone does the chip play now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiply the arrow $$e^{ik\theta}$$ by the pair $$2\cos\theta = e^{i\theta} + e^{-i\theta}$$:

$$2\cos\theta\;e^{ik\theta} = e^{i(k+1)\theta} + e^{i(k-1)\theta}$$

The number $$2\cos\theta$$ is real, so the parts with i give $$2\cos\theta\sin k\theta = \sin (k+1)\theta + \sin (k-1)\theta$$. Bring the last term to the other side.

(b) It stores the number $$2\cos\theta$$ and the first two values, $$\sin 0 = 0$$ and $$\sin\theta$$. In each step it multiplies the last value by $$2\cos\theta$$ and subtracts the one before.

(c) In one second the angle grows by 440 full turns, in 48,000 steps:

$$\begin{aligned} &\theta = 2\pi \cdot \frac{440}{48000} = 0.0575959, \\[4pt] &2\cos\theta = 1.996684 \end{aligned}$$

(d) The chip now plays the angle with $$2\cos\theta = 1.997$$. That is $$\theta = \arccos 0.9985 = 0.054779$$, and

$$\frac{0.054779}{2\pi} \cdot 48000 = 418.5$$

turns a second instead of 440. That is nearly a semitone too low, which everybody hears.

Why so much? The cosine of a small angle is $$1 - \tfrac{\theta^2}{2}$$ (lesson 6.14), so $$2\cos\theta = 2 - \theta^2$$. All the information about the tone is in the small difference from 2, which is 0.003316. Rounding changed it to 0.003, by almost 10%. It would be better to store the difference.

**Check.** Two steps by hand for (c). $$\sin\theta = 0.057564$$. Then $$1.996684 \cdot 0.057564 - 0 = 0.114937$$, and $$\sin 2\theta = \sin 0.115192 = 0.114937$$.

**Answer:** (a) See above. (b) $$2\cos\theta$$, 0 and $$\sin\theta$$; one multiplication and one subtraction per step. (c) θ = 0.0575959, stored number 1.996684. (d) 418.5 turns a second, nearly a semitone too low.

</details>

**8.** A photo app has a button "soften". It replaces the brightness of every pixel by

$$\tfrac14 \cdot \text{left neighbour} + \tfrac12 \cdot \text{itself} + \tfrac14 \cdot \text{right neighbour}$$

To see what the button does, look at a pattern of stripes. Along a row of pixels let the brightness be a wave in which neighbours are an angle θ apart. As an arrow, pixel number k has the value $$e^{ik\theta}$$.

- (a) Show that the button multiplies the whole wave by $$\cos^2\tfrac\theta2$$.
- (b) How much is left of stripes that repeat after 2 pixels, after 4 pixels and after 20 pixels?
- (c) You press the button ten times. What is left of the last two?
- (d) The button "sharpen" gives twice the old picture minus the softened one. By what does it multiply a wave? What does it do to the three kinds of stripes?
- (e) Can "soften" be undone by calculation?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put the neighbours in and take $$e^{ik\theta}$$ out:

$$\begin{aligned} &\tfrac14e^{i(k-1)\theta} + \tfrac12e^{ik\theta} + \tfrac14e^{i(k+1)\theta} \\[4pt] &\quad = e^{ik\theta}\left(\tfrac12 + \tfrac14\left(e^{i\theta} + e^{-i\theta}\right)\right) \\[4pt] &\quad = e^{ik\theta}\left(\tfrac12 + \tfrac12\cos\theta\right) \end{aligned}$$

By Step 3, read backwards with half the angle, $$\tfrac12 + \tfrac12\cos\theta = \cos^2\tfrac\theta2$$. The factor is the same for every pixel. It is a real number, so the stripes stay where they are and only become weaker.

(b) Stripes that repeat after p pixels have $$\theta = \tfrac{360°}{p}$$.

| repeat after | θ | the factor |
| --- | --- | --- |
| 2 pixels | 180° | cos² 90° = 0 |
| 4 pixels | 90° | cos² 45° = 0.5 |
| 20 pixels | 18° | cos² 9° = 0.9755 |

(c) Ten times means the tenth power. $$0.5^{10} = 0.00098$$, so stripes of 4 pixels are gone. $$0.97553^{10} = 0.781$$, so stripes of 20 pixels are still clearly there.

(d) The factor is $$2 - \cos^2\tfrac\theta2 = 1 + \sin^2\tfrac\theta2$$. For the three kinds of stripes that is 2, 1.5 and 1.024. Coarse stripes hardly change, and the finest are doubled. The finest pattern in a photo is often not the subject but the grain of a dark picture. That is why sharpening makes noise visible.

(e) Almost. Divide each wave by its factor, and it is back. But the factor of the finest stripes is 0, and nothing can be divided by 0. They are lost for good. And where the factor is very small, dividing by it also multiplies every rounding error by a large number.

**Check.** Try the button on the finest stripes, with the brightness 10, 0, 10, 0. A bright pixel becomes $$\tfrac14 \cdot 0 + \tfrac12 \cdot 10 + \tfrac14 \cdot 0 = 5$$, and a dark one $$\tfrac14 \cdot 10 + 0 + \tfrac14 \cdot 10 = 5$$. The stripes are gone, and an even grey is left.

**Answer:** (a) $$\tfrac12 + \tfrac12\cos\theta = \cos^2\tfrac\theta2$$. (b) 0, 0.5 and 0.9755. (c) 0.00098 and 0.781. (d) $$1 + \sin^2\tfrac\theta2$$, which is 2, 1.5 and 1.024. (e) Yes, except for the finest stripes, which are lost.

</details>

**9.** In a car engine each piston is joined to the crankshaft by a rod. The crank has the length r = 43 mm and the rod l = 140 mm. When the crank is at the angle θ from the top, the piston is at the height

$$\begin{aligned} h &= r\cos\theta + \sqrt{l^2 - r^2\sin^2\theta} \\[4pt] &\approx r\cos\theta + l - \frac{r^2}{2l}\sin^2\theta \end{aligned}$$

above the axle. The last form is good to a fifth of a millimetre.

- (a) Write h as a constant and two pure waves. How large is the second wave?
- (b) A four-cylinder engine has its cranks at θ, θ + 180°, θ + 180° and θ. Add the four heights. What happens to the two waves?
- (c) The crankshaft turns 3,000 times a minute. How often a second does the engine shake?
- (d) To move something in the wave $$A\cos n\theta$$ takes a force that is proportional to $$n^2A$$ (Stage 9 will show why). How large is the force of the second wave compared with the first, for one piston?
- (e) Better engines have two extra shafts with a weight on one side. They turn at twice the speed of the crankshaft, in opposite directions. Explain what they do.
- (f) A six-cylinder engine has two cranks each at θ, θ + 120° and θ + 240°. Does it shake?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By the method, $$\sin^2\theta = \tfrac12 - \tfrac12\cos 2\theta$$. So

$$h = l - \frac{r^2}{4l} + r\cos\theta + \frac{r^2}{4l}\cos 2\theta$$

The second wave has the strength $$\tfrac{43^2}{4 \cdot 140} = 3.30$$ mm. The first has 43 mm.

(b) Look at the arrows. In the first wave each arrow has the angle of its crank. Two point to θ, two to the opposite side. Their sum is zero. In the second wave all angles are doubled, and 2 · 180° is a full turn. So all four arrows point in the same direction. The sum is $$4 \cdot 3.30\cos 2\theta = 13.2\cos 2\theta$$ mm.

The large wave cancels, and the small one adds up.

{% include figure.html name="tfe-engine" caption="The four cranks as arrows. Left: at the speed of the crank they cancel in pairs. Right: with all angles doubled, the four arrows lie on top of each other." %}

(c) 3,000 turns a minute are 50 a second. The wave that is left swings twice in each turn, so the engine shakes 100 times a second.

(d) The first wave has $$1^2 \cdot 43 = 43$$, the second $$2^2 \cdot 3.30 = 13.2$$. The ratio is 0.307. That is $$\tfrac rl = \tfrac{43}{140}$$. So the shaking force of a four-cylinder engine is far from small.

(e) A weight on a turning shaft pulls outward, in the direction of an arrow $$e^{2i\theta}$$. The second shaft turns the other way: $$e^{-2i\theta}$$. Together they pull like $$2\cos 2\theta$$, only up and down, and the sideways parts cancel (Step 1). Set the weights so that they pull down when the four pistons pull up, and the shaking is gone.

(f) The first wave has arrows at θ, θ + 120° and θ + 240°, twice each. They are evenly spread, so the sum is zero. In the second wave the angles are doubled: 2θ, 2θ + 240° and 2θ + 480°, and 480° is the same direction as 120°. Again they are evenly spread, and the sum is zero. A six-cylinder engine of this kind does not shake in either wave. That is why it is famous for running smoothly.

**Check.** For (a) take θ = 0, the top. The height must be r + l = 183 mm. The formula gives 140 − 3.30 + 43 + 3.30 = 183.

**Answer:** (a) $$l - \tfrac{r^2}{4l} + r\cos\theta + \tfrac{r^2}{4l}\cos 2\theta$$, second wave 3.30 mm. (b) The first cancels, the second adds up to 13.2 mm. (c) 100 times a second. (d) 0.307 times as large. (e) Together they make a pure up-and-down pull that cancels the second wave. (f) No, both waves cancel.

</details>

**10.** Find the mistake. A trainee examines an electric heater with the resistance 50 Ω. The current is $$I = 2\sin x$$ amperes, with $$x = 100\pi t$$, and the power is $$50 \cdot I^2$$ watts. Each of these three lines of the report contains one error. Say how one could notice it, and give the right result.

- (a) "$$\sin^2 x = \tfrac14\left(e^{ix} - e^{-ix}\right)^2 = \tfrac14\left(e^{2ix} - 2 + e^{-2ix}\right) = \tfrac12\cos 2x - \tfrac12$$. So the power is $$100\cos 2x - 100$$ watts, and its mean is −100 watts."
- (b) "The control unit cuts the tips of the current, so a part with $$\sin^3 x$$ appears. As with the cosine, $$\sin^3 x = \tfrac34\sin x + \tfrac14\sin 3x$$."
- (c) "A second heater has the current $$2\sin(x - 60°)$$, and both currents flow back through one wire. The sum is $$2\sin x + 2\sin(x - 60°) = 2\cos 30°\,\sin(x - 30°)$$, with the amplitude 1.73 amperes."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *How to notice:* a heater with a negative power would cool the room. And $$\sin^2 x$$ is a square, so it cannot be negative. *The error:* the denominator is $$(2i)^2 = -4$$, not 4. *Right:* $$\sin^2 x = \tfrac12 - \tfrac12\cos 2x$$, the power is $$50 \cdot 4\sin^2 x = 100 - 100\cos 2x$$ watts, and the mean is +100 watts.

(b) *How to notice:* put in x = 90°. The left side is 1. The right side is $$\tfrac34 + \tfrac14 \cdot (-1) = \tfrac12$$. *The error:* the signs of the cosine were copied. With the sine, $$(2i)^3 = -8i$$ and the alternating signs change one of them. *Right:* $$\sin^3 x = \tfrac34\sin x - \tfrac14\sin 3x$$.

(c) *How to notice:* two arrows of length 2 that are only 60° apart point in nearly the same direction. Their sum must be longer than one of them, and 1.73 is shorter. *The error:* the pair in the bracket is $$2\cos 30°$$, and this 2 has to be multiplied by the 2 ampere in front. *Right:* $$2 \cdot 2\cos 30°\,\sin(x - 30°)$$, with the amplitude 3.46 amperes.

**Check.** For (c) take x = 0. The left side is $$2\sin(-60°) = -1.732$$. The right result is $$3.464\sin(-30°) = -1.732$$. The report's version would give −0.866.

**Answer:** (a) $$(2i)^2 = -4$$ was forgotten; the power is $$100 - 100\cos 2x$$ watts, mean 100 watts. (b) The sign is wrong; $$\tfrac34\sin x - \tfrac14\sin 3x$$. (c) A factor 2 was lost; the amplitude is 3.46 amperes.

</details>

### Stretch

**11.** The exact value of cos 18°.

- (a) Use $$(c + is)^5$$ to show that $$\cos 5\theta = 16c^5 - 20c^3 + 5c$$.
- (b) Put in θ = 18°. Why does that give an equation for c = cos 18°, and what is it?
- (c) Solve it. Which of the solutions is cos 18°, and what are the others?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The coefficients are 1, 5, 10, 10, 5, 1. The real terms are those with an even power of is:

$$\cos 5\theta = c^5 - 10c^3s^2 + 5cs^4$$

With $$s^2 = 1 - c^2$$ and $$s^4 = 1 - 2c^2 + c^4$$:

$$\begin{aligned} &c^5 - 10c^3 + 10c^5 + 5c - 10c^3 + 5c^5 \\[4pt] &\quad = 16c^5 - 20c^3 + 5c \end{aligned}$$

(b) 5 · 18° = 90°, and cos 90° = 0. So c = cos 18° satisfies $$16c^5 - 20c^3 + 5c = 0$$. Since cos 18° is not 0, divide by c:

$$16c^4 - 20c^2 + 5 = 0$$

(c) This is a quadratic equation for c²:

$$c^2 = \frac{20 \pm \sqrt{400 - 320}}{32} = \frac{20 \pm 4\sqrt5}{32} = \frac{5 \pm \sqrt5}{8}$$

The two values are 0.9045 and 0.3455. The angle 18° is smaller than 45°, so its cosine squared is larger than $$\tfrac12$$. That chooses the plus:

$$\cos 18° = \sqrt{\frac{5 + \sqrt5}{8}} = 0.95106$$

The other solutions belong to the other angles with cos 5θ = 0. $$\sqrt{0.3455} = 0.5878$$ is cos 54°, because 5 · 54° = 270°. The negative ones are cos 162° and cos 126°. The solution c = 0, which we divided away, is cos 90°.

**Check.** The five solutions are the cosines of 18°, 54°, 90°, 126° and 162°. Their sum must be zero, because the equation has no term with $$c^4$$ (Vieta, lesson 5.9). They cancel in pairs.

**Answer:** (a) See above. (b) cos 90° = 0, so $$16c^4 - 20c^2 + 5 = 0$$. (c) $$\cos 18° = \sqrt{\tfrac{5 + \sqrt5}{8}} = 0.95106$$; the others are cos 54°, cos 90°, cos 126° and cos 162°.

</details>

**12.** Many waves make a spike. Add a constant and n cosines with the strength 2:

$$D(x) = 1 + 2\cos x + 2\cos 2x + \dots + 2\cos nx$$

- (a) Show that this is a sum of 2n + 1 arrows, and that $$D(x) = \dfrac{\sin\left((n + \frac12)x\right)}{\sin\frac x2}$$.
- (b) What is D(0)?
- (c) Where is the first zero to the right of x = 0? How wide is the spike for n = 10?
- (d) What is the mean of D over a full turn, for every n?
- (e) A radar should send a pulse that is short in time. What does this problem say about the waves that it needs?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every $$2\cos kx$$ is the pair $$e^{ikx} + e^{-ikx}$$, and the 1 is the arrow with speed 0. So D is the sum of all $$e^{ikx}$$ from k = −n to k = n, which are 2n + 1 arrows. Each is turned by x against the one before, and the middle one has the angle 0. By Step 9 the length is $$\tfrac{\sin((2n+1)x/2)}{\sin(x/2)}$$, and the direction is that of the middle arrow, so the exponential is 1. And $$\tfrac{2n+1}{2} = n + \tfrac12$$.

(b) At x = 0 the fraction is $$\tfrac00$$, so count the arrows: D(0) = 2n + 1.

(c) The numerator is zero when $$(n + \tfrac12)x = 180°$$, so at $$x = \tfrac{360°}{2n + 1}$$. For n = 10 that is 17.1°. The spike reaches from −17.1° to 17.1° and has the height 21.

{% include figure.html name="tfe-spike" caption="The sum for n = 10. At x = 0 all 21 arrows point in the same direction. A little to the side they already cancel." %}

(d) Every cosine is above zero as often as below, so its mean over a full turn is 0. Only the 1 is left. The mean is 1, for every n. When n grows, the spike becomes higher and narrower in the same measure.

(e) The width is one full turn divided by 2n + 1. To make the pulse half as wide, you need twice as many waves. A short pulse is made of many frequencies. A radar with a narrow range of frequencies cannot send a short pulse, however strong it is. Stage 17 makes this exact.

**Check.** Take n = 1 and x = 90°. The sum is 1 + 2 · 0 = 1. The formula gives $$\tfrac{\sin 135°}{\sin 45°} = 1$$.

**Answer:** (a) See above. (b) 2n + 1. (c) At $$\tfrac{360°}{2n+1}$$; for n = 10 the spike reaches 17.1° to each side. (d) 1. (e) A shorter pulse needs a wider range of frequencies.

</details>

**13.** Waves and coins.

- (a) Show that $$\cos^n x$$ is the sum of all $$\dfrac{1}{2^n}\dbinom nk e^{i(n - 2k)x}$$ for k = 0, 1, …, n.
- (b) Find the mean of $$\cos^n x$$ over a full turn. When is it zero?
- (c) Calculate it for n = 4 and n = 10.
- (d) You toss a coin 10 times. How likely are exactly 5 heads? Compare with (c), and explain why the two numbers must agree.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The binomial theorem for $$\tfrac{1}{2^n}\left(e^{ix} + e^{-ix}\right)^n$$: from k of the n brackets take $$e^{-ix}$$, from the other n − k take $$e^{ix}$$. The exponent is $$(n - k) - k = n - 2k$$, and there are $$\tbinom nk$$ ways to choose the k brackets.

(b) The mean of a turning arrow over a full turn is 0. Only the arrow with the speed 0 stays, and that needs n = 2k. So for odd n the mean is 0. For even n it is the middle binomial coefficient, divided by $$2^n$$:

$$\frac{1}{2^n}\binom{n}{n/2}$$

(c) For n = 4: $$\tfrac{6}{16} = 0.375$$. For n = 10: $$\tfrac{252}{1024} = 0.246$$.

(d) There are $$2^{10} = 1024$$ equally likely series of tosses, and $$\tbinom{10}{5} = 252$$ of them have 5 heads. The chance is 0.246, the same number.

It is no accident. Multiplying out ten brackets means choosing in each bracket either $$e^{ix}$$, one step forward, or $$e^{-ix}$$, one step back. A coin does the same: heads is a step forward, tails is a step back. The speed 0 is left when there are as many steps forward as back, and that is 5 heads and 5 tails. The factor $$\tfrac12$$ in the cosine is the chance of each side.

**Check.** Problem 2 (a) found $$\cos^4 x = \tfrac38 + \dots$$, and $$\tfrac38 = 0.375$$.

**Answer:** (a) See above. (b) 0 for odd n, $$\tfrac{1}{2^n}\tbinom{n}{n/2}$$ for even n. (c) 0.375 and 0.246. (d) 0.246; every bracket is a coin toss.

</details>

## In a paper

J. M. Chowning, "The Synthesis of Complex Audio Spectra by Means of Frequency Modulation", Journal of the Audio Engineering Society 21, 1973.

In the opening, new tones were a fault. John Chowning, who worked on computer music at Stanford, made them into an instrument. A computer of that time could make one pure wave easily. A trumpet or a bell needs dozens of them at once. Chowning found that two waves are enough, if one of them shakes the angle of the other:

$$e = A\sin(\alpha t + I\sin\beta t)$$

This is equation (1) of the paper. The letter e is the sound here, not the number 2.718. The angle αt grows evenly, and I sin βt pushes it forward and back. The paper calls α the carrier frequency, β the modulating frequency and I the modulation index. Ten years later this one line was inside one of the most popular synthesizers of its time.

Which pure waves are in it? The paper gives the answer as equation (2), without a proof:

$$\begin{aligned} e = A\,\big\{\, &J_0(I)\sin\alpha t \\[4pt] {}+{} &J_1(I)\left[\sin(\alpha+\beta)t - \sin(\alpha-\beta)t\right] \\[4pt] {}+{} &J_2(I)\left[\sin(\alpha+2\beta)t + \sin(\alpha-2\beta)t\right] \\[4pt] {}+{} &J_3(I)\left[\sin(\alpha+3\beta)t - \sin(\alpha-3\beta)t\right] + \dots \big\} \end{aligned}$$

The $$J_n(I)$$ are called Bessel functions, and the paper reads their values from a diagram. You can find the whole pattern, and good values too, with this lesson.

**Do it by hand: where the waves come from.** The sound is A times the part with i of $$e^{i\alpha t} \cdot e^{iI\sin\beta t}$$. (This is not the forbidden shortcut of Step 10. The two exponentials are multiplied first, and only then one part is taken.) Look at the second factor and write u for the arrow $$e^{i\beta t}$$:

$$iI\sin\beta t = iI \cdot \frac{u - u^{-1}}{2i} = \frac I2\left(u - u^{-1}\right)$$

The i has gone. Now build $$e^z$$ from its layers, $$1 + z + \tfrac{z^2}{2} + \tfrac{z^3}{6} + \dots$$ (lesson 7.5):

$$\begin{aligned} 1 &+ \frac I2\left(u - u^{-1}\right) + \frac{I^2}{8}\left(u^2 - 2 + u^{-2}\right) \\[4pt] &+ \frac{I^3}{48}\left(u^3 - 3u + 3u^{-1} - u^{-3}\right) + \dots \end{aligned}$$

Collect by speeds and compare with equation (2):

| speed added to α | strength | for I = 1 | true value, J(1) |
| --- | --- | --- | --- |
| 0 | $$1 - \tfrac{I^2}{4}$$ | 0.750 | 0.765 |
| ±β | $$\pm\left(\tfrac I2 - \tfrac{I^3}{16}\right)$$ | ±0.438 | ±0.440 |
| ±2β | $$\tfrac{I^2}{8}$$ | 0.125 | 0.115 |
| ±3β | $$\pm\tfrac{I^3}{48}$$ | ±0.021 | ±0.020 |

Four layers, and you are within 0.02 of the exact values. The signs of the paper are there too: plus and minus for odd n, twice plus for even n. They come from the minus in $$u - u^{-1}$$.

**Do it by hand: folding.** The paper calls one case "simple but very useful". It has equal frequencies, 100 turns a second for both, and I = 4. Then α − 2β is −100. What is a tone of −100 turns a second? The paper says:

> These negative components reflect around 0 Hz and "mix" with the components in the positive domain.

You know why: $$\sin(-x) = -\sin x$$. The tone −100 is the tone 100 with the opposite sign. The values for I = 4 are

| n | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| J(4) | −0.397 | −0.066 | 0.364 | 0.430 | 0.281 | 0.132 |

At 100 there are two contributions: the carrier with −0.397, and α − 2β with +0.364, which changes its sign when it is folded. Together −0.761. In the same way:

| tone | from above | folded | sum |
| --- | --- | --- | --- |
| 100 | −0.397 | −0.364 | −0.761 |
| 200 | −0.066 | +0.430 | 0.364 |
| 300 | 0.364 | −0.281 | 0.083 |
| 400 | 0.430 | +0.132 | 0.562 |

{% include figure.html name="tfe-fm" caption="Left: the waves of equation (2) for 100 and 100 turns a second and I = 4. Bars to the left of zero have negative frequencies. Right: after folding, without signs. The third tone has nearly vanished." %}

Figure 4c of the paper shows exactly this: a tall first bar, a middle second one, almost nothing at three, and a tall fourth. To the ear these are the overtones of one instrument, and a small change of I gives another.

**Read the claims closely.** Two sentences of this paper are worth a test with your new tools.

The first is about the bar at zero. "The component at 0 Hz represents a constant in the wave." In equation (2) this component is $$-J_1\sin(\alpha - \beta)t$$ with α = β. That is $$-J_1\sin 0$$, and it is zero at every moment. So there is no constant. If only the outer sine of equation (1) were a cosine, there would be one: $$-J_1\cos 0 = -J_1$$. For the ear it makes no difference, because nobody hears a constant.

The second is a trick to make the sound livelier. Add 0.5 to the modulating frequency. The folded tones then miss the others by a little, "producing a beat frequency or tremulant of 1 c/s", one beat a second. Test it. For the paper's brass tone both frequencies are 440. With 440.5, the folded tone is 440 − 881 = −441. Beside the carrier of 440 this gives one beat a second, as promised. But for the paper's clarinet, with 900 and 600, the tones near 300 are 900 − 600.5 = 299.5 and 900 − 1201 = −301. They beat 1.5 times a second. The sentence follows after "In all of the above examples", but its number belongs to the first one only. Such a slip changes nothing in the method. You can now find it with a subtraction.

## In code

Optional. Nothing later depends on it.

The program does Step 3 for you. A wave is stored as a list of arrows, each with a speed and a strength. The function `times` lets every arrow meet every arrow and adds the speeds. The function `read` turns the pairs back into cosines and sines.

```python
"""Waves as lists of turning arrows. A list is {speed: strength}."""


def times(p, q):
    """Multiply two waves: the strengths multiply, the speeds add."""
    out = {}
    for j, a in p.items():
        for k, b in q.items():
            out[j + k] = out.get(j + k, 0) + a * b
    return out


def power(p, n):
    out = {0: 1}
    for _ in range(n):
        out = times(out, p)
    return out


def read(p):
    """Read the arrows back, pair by pair, as cosines and sines."""
    parts = []
    for k in sorted(k for k in p if k >= 0):
        a = complex(p[k])
        cos, sin = (2 * a.real, -2 * a.imag) if k else (a.real, 0)
        if abs(cos) > 1e-12:
            parts.append(f"{cos:+.4f} cos {k}x" if k else f"{cos:+.4f}")
        if abs(sin) > 1e-12:
            parts.append(f"{sin:+.4f} sin {k}x")
    return "  ".join(parts)


def cos(k):
    return {k: 0.5, -k: 0.5}


def sin(k):
    return {k: -0.5j, -k: 0.5j}


if __name__ == "__main__":
    print("cos^2 x        =", read(power(cos(1), 2)))
    print("cos^3 x        =", read(power(cos(1), 3)))
    print("sin^3 x        =", read(power(sin(1), 3)))
    print("sin^4 x        =", read(power(sin(1), 4)))
    print("sin 5x cos 2x  =", read(times(sin(5), cos(2))))
    for volume in (1, 0.5):
        x = times({0: volume}, cos(1))
        y = dict(x)
        for k, a in power(x, 3).items():
            y[k] = y.get(k, 0) - 0.3 * a
        print(f"amplifier, {volume:<4}=", read(y))
```

```text
cos^2 x        = +0.5000  +0.5000 cos 2x
cos^3 x        = +0.7500 cos 1x  +0.2500 cos 3x
sin^3 x        = +0.7500 sin 1x  -0.2500 sin 3x
sin^4 x        = +0.3750  -0.5000 cos 2x  +0.1250 cos 4x
sin 5x cos 2x  = +0.5000 sin 3x  +0.5000 sin 7x
amplifier, 1   = +0.7750 cos 1x  -0.0750 cos 3x
amplifier, 0.5 = +0.4719 cos 1x  -0.0094 cos 3x
```

The last two lines are the amplifier of the opening, at full and at half volume.

**Your turn.** Give the radio of Example 1 a third station, on 100.2 MHz. Its amplifier is still $$y = x - 0.02\,x^3$$. Print every frequency between 87.5 and 108 MHz that comes out, with its strength. (Use whole numbers for the speeds, in steps of 0.1 MHz.) How many ghosts are there now? Which are the strongest, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
stations = (973, 981, 1002)  # in steps of 0.1 MHz
x = {}
for f in stations:
    x.update(cos(f))
y = dict(x)
for k, a in power(x, 3).items():
    y[k] = y.get(k, 0) - 0.02 * a
for k in sorted(y):
    if 875 <= k <= 1080:
        kind = "station" if k in stations else "ghost"
        print(f"{k / 10:5.1f} MHz  {2 * abs(y[k]):.4f}  {kind}")
```

```text
 94.4 MHz  0.0150  ghost
 95.2 MHz  0.0300  ghost
 96.0 MHz  0.0150  ghost
 96.5 MHz  0.0150  ghost
 97.3 MHz  0.9250  station
 98.1 MHz  0.9250  station
 98.9 MHz  0.0150  ghost
 99.4 MHz  0.0300  ghost
100.2 MHz  0.9250  station
101.0 MHz  0.0300  ghost
102.3 MHz  0.0150  ghost
103.1 MHz  0.0150  ghost
```

There are nine ghosts from three stations. Six have the old form, twice one station minus another. The three strongest use all three stations, such as 97.3 + 98.1 − 100.2 = 95.2. They are twice as strong, because three different arrows can be taken from the three brackets in 6 orders and no longer in 3. With ten stations there are hundreds. This is why the engineers who hand out frequencies avoid certain sets of stations in one town.

</details>
