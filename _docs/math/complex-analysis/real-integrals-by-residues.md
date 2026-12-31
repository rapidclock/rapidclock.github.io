---
title: "Real Integrals by Residues"
description: "After a hard landing a petrol gauge shows too much. Has a tube moved inside the tank, and how far? The answer hangs on an integral with a cosine in the denominator, and on the real line it takes a page and a trap. In the plane it takes three lines. You learn to turn a round trip into a ring, to put a lid on an endless road, to walk round a nail that stands in the way, and to go there and back along a seam. On the way you prove at last that the integral of sin x/x is π/2. Then you find the best damper for a cello in a van, you see where a rail lifts off the ground, and you measure light behind a slit. The paper is by a mathematician who gave marks to seven proofs of one and the same formula."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/complex-analysis/residues/
  - /math/integral-calculus/improper-integrals/
next:
  - /math/complex-analysis/mixed-practice/
---

## The problem

Lumi flies a small old aeroplane. Its petrol gauge has no float. In the tank stand two thin metal tubes, one inside the other, and the petrol rises in the gap between them. The instrument measures how much electric charge the two tubes hold. Petrol helps them to hold more than air does, so more charge means more petrol.

{% include figure.html name="ri-gauge" caption="Left, the tank from the side. Right, the two tubes from above, with the gap drawn much too wide. The inner tube has moved." %}

After a hard landing something is wrong. With a full tank the tubes hold 25 per cent *more* than the handbook says. The mechanic has a suspicion: the inner tube has been knocked aside. But to look, they would have to take the tank apart, and that costs two days. *How far would the tube have to have moved?*

Let the gap be 1 millimetre wide all round, as long as the tubes share one centre. If the inner tube moves by e millimetres, the gap at the angle θ is 1 + e cos θ. A narrow strip of the tubes holds the more, the closer the other tube is: its share is 1/gap. So the whole changes by the factor

$$M(e) = \frac{1}{2\pi}\int_0^{2\pi}\frac{d\theta}{1+e\cos\theta}$$

The first guess is that nothing changes. On one side the gap is narrower, on the other side it is wider by the same amount, and that should cancel. But the picture says no.

{% include figure.html name="ri-mean" caption="The share of each strip for e = 0.6, once round. On the narrow side the strips win more than they lose on the wide side." %}

So we need the integral. Lesson 10.7 has a tool for a cosine in the denominator. It costs a page of work, and there is a trap at 180 degrees, where its new variable becomes infinite.

And there are integrals that no such tool can help with. Lesson 10.14 calculated

$$\int_0^\infty\frac{\sin x}{x}\,dx$$

with a machine and got 1.571. It promised that you would see in this stage why this is π/2. The function has no antiderivative that you could write down. *How can one know a sum exactly, if one cannot add it up?*

Both questions have the same answer: leave the line, walk a loop in the plane, and read price tags.

## Building the idea

### Step 1: A round trip is a ring

The angle θ goes once round. So let a *point* go once round:

$$z = e^{i\theta}$$

It walks on the ring with the radius 1. Everything that was said with θ can now be said with z. The cosine is the mean of an arrow and its mirror image (lesson 7.5), and on this ring the mirror image of z is 1/z. The step dz is iz dθ. So this is the dictionary:

$$\begin{aligned} \cos\theta &= \frac12\left(z+\frac1z\right) \\[4pt] \sin\theta &= \frac1{2i}\left(z-\frac1z\right) \\[4pt] d\theta &= \frac{dz}{iz} \end{aligned}$$

Take e = 0.6. The gap becomes

$$\begin{aligned} 1+0.3\left(z+\frac1z\right) &= \frac{0.3}{z}\left(z^2+\tfrac{10}{3}z+1\right) \\[4pt] &= \frac{0.3}{z}\,(z+3)\left(z+\tfrac13\right) \end{aligned}$$

Put it in. The z from the gap and the z from dθ cancel:

$$M = \frac1{2\pi i}\oint\frac{dz}{0.3\,(z+3)\left(z+\frac13\right)}$$

There is no cosine left. There is a loop, and there are two nails.

{% include figure.html name="ri-ring" caption="The ring and the two nails. Only one of them is inside." %}

The nail at −3 is outside and does not count. Read the tag at −⅓. Cover its bracket and put −⅓ into the rest: 1/(0.3 · 8/3) = 1/0.8. The loop is 2πi times the tag, and 2πi is just what stands below. So

$$M = \text{the tag} = \frac1{0.8} = 1.25$$

**That is the 25 per cent.** The tube has moved by 0.6 millimetres. Lumi's mechanic now has a good reason to open the tank.

For any other e nothing changes but the numbers. The bracket is z² + (2/e)z + 1. The product of its two zeros is 1 (lesson 1.9), so if one of them is a, the other is 1/a: *exactly one of them is inside the ring.* The solution formula says that they are 2√(1 − e²)/e apart, and the tag is

$$\frac{1}{\frac e2\cdot\frac2e\sqrt{1-e^2}}$$

So for 0 ≤ e < 1

$$\boxed{\frac1{2\pi}\int_0^{2\pi}\frac{d\theta}{1+e\cos\theta} = \frac1{\sqrt{1-e^2}}}$$

| moved by e | factor |
| --- | --- |
| 0.1 | 1.005 |
| 0.2 | 1.021 |
| 0.4 | 1.091 |
| 0.6 | 1.250 |
| 0.8 | 1.667 |
| 0.9 | 2.294 |

A small shift does almost nothing, and near the wall the factor runs away. Now see what it means for a pilot. The gauge was set to a dry tank and to a full one, and petrol lets the tubes hold 2.1 times as much as air. So it counts from 1 to 2.1. But now an *empty* tank gives 1.25, and the gauge shows 0.25/1.1. **An empty tank is shown as 23 per cent full.**

(What the model leaves out: it treats each strip as if it were flat. The tubes have the radii 10 and 11 millimetres. The map of lesson 18.2 takes two round tubes as they are and gives 1.2498. The strips were good enough.)

*Every fraction of sines and cosines, taken over a whole round, is a ring with nails.* Look at the bottom first: it must not become 0 anywhere on the ring itself.

### Step 2: Put a lid on an endless road

Now a road that never ends:

$$\int_{-\infty}^\infty\frac{dx}{1+x^4}$$

An antiderivative exists. It fills three lines with logarithms and arctangents, and nobody would want to calculate it twice. And a road is not a loop, so there is nothing to count. *Then make it a loop.* Walk from −R to R, and go back to the start through the air, on a half circle. We call it the **lid**.

{% include figure.html name="ri-lid" caption="Road and lid together are a loop. Of the four nails of 1/(1 + z⁴) two are inside." %}

$$\text{road}+\text{lid} = 2\pi i\cdot(\text{tags inside})$$

This helps only if we know what the lid costs. It has the length πR. Up there z⁴ has the size R⁴, so the function is at most 1/(R⁴ − 1). Length times largest value (lesson 18.3):

$$\lvert\text{lid}\rvert \le \frac{\pi R}{R^4-1}$$

For R = 10 that is 0.003, and it goes to 0. **The lid is free.** So the endless road alone is worth all the tags.

The nails above are at 45 and at 135 degrees. Take top over slope: the tag is 1/(4z³). Here is a small trick: z⁴ = −1, so 1/(4z³) = z/(4z⁴) = −z/4. The two nails add up to i√2, and the two tags to −i√2/4. Then

$$\int_{-\infty}^\infty\frac{dx}{1+x^4} = 2\pi i\cdot\left(-\frac{i\sqrt2}4\right) = \frac{\pi}{\sqrt2}$$

That is 2.221. Is it possible? Between −1 and 1 the function lies between ½ and 1, so this piece brings between 1 and 2. The two ends together bring less than 2∫x⁻⁴ dx from 1 on, that is ⅔. So the result must lie between 1 and 2.67 ✓.

**When is a lid free?** Its length grows like R. So the function must shrink *faster* than 1/R. For a fraction of polynomials: the bottom must have a degree that is higher by at least 2. With 1/z itself the lid costs πi, however large it is.

You may also hang the lid *below* the road. Then the loop runs with the clock, the tags of the other two nails count with a minus sign, and the result must be the same. That is a check for free.

### Step 3: A wave wants the quiet side

$$\int_{-\infty}^\infty\frac{\cos x}{1+x^2}\,dx$$

The bottom is good. So put a lid on it. A machine compares the two pieces:

| R | road | lid |
| --- | --- | --- |
| 2 | 1.457 | 3.391 |
| 5 | 1.086 | 3.762 |
| 10 | 1.149 | 3.699 |
| 20 | 1.160 | 3.688 |

This lid is not free at all. It costs three times as much as the road is worth. The reason is the cosine. It is a tame wave on the line, and only there. At the height y above the line it contains $$e^{y}$$.

But a cosine is only the shadow of an arrow (lesson 7.5): cos x is the real part of $$e^{ix}$$. And *one* arrow has a quiet side. The size of $$e^{iz}$$ at z = x + iy is $$e^{-y}$$.

{% include figure.html name="ri-sides" caption="The size of the wave at different heights. Above the road it dies away, below it grows." %}

So calculate with the arrow, put the lid on the side where it is quiet, and take the shadow at the very end. The nail above is at i. Top over slope: the tag of $$e^{iz}/(1+z^2)$$ is $$e^{-1}/(2i)$$. So

$$\int_{-\infty}^\infty\frac{e^{ix}}{1+x^2}\,dx = 2\pi i\cdot\frac{e^{-1}}{2i} = \frac\pi e$$

The real part is the integral with the cosine: **π/e = 1.156**. The imaginary part is 0, and it has to be: it is the integral with the sine, and that function is odd. Without the wave the value is π. So the wave takes away almost two thirds of it.

With $$e^{ikx}$$ in place of $$e^{ix}$$ the tag is $$e^{-k}/(2i)$$, as long as k is positive. For a negative k the arrow is quiet *below*, and the lid must hang there. Both together give

$$\int_{-\infty}^\infty\frac{e^{ikx}}{1+x^2}\,dx = \pi\,e^{-\lvert k\rvert}$$

This is a Fourier transform (lesson 17.4), and now you know where such formulas come from. *A nail at the height 1 makes a transform that dies like* $$e^{-\lvert k\rvert}$$*. The nearer the nail is to the road, the slower it dies.*

There is a present on top. On the quiet side the lid is cheap, and so it is enough if the rest of the function goes to 0 *at all*, even as slowly as 1/R. This is **Jordan's lemma**, and you prove it below. We need it at once.

### Step 4: A nail on the road

Now sin x/x. The sine is loud on both sides, so take the arrow:

$$\frac{e^{iz}}{z}$$

But now there is a nail at 0, in the middle of the road. (With the sine there was none: sin x/x has the value 1 there. It was the cosine that we took on board that brings the trouble.) So walk round it, on a small half circle above:

{% include figure.html name="ri-dent" caption="The road with a dent. The nail stays outside, so the whole loop is worth 0." %}

There is no nail inside the loop. So the four pieces add up to 0. What is each of them worth?

**The two straight pieces.** Here $$e^{ix}/x$$ is cos x/x + i sin x/x. The part with the cosine is odd. The pieces are mirror images of each other, so it cancels. What remains is i times the integral that we want.

**The lid.** 1/R goes to 0, and the arrow is quiet above. By Jordan's lemma it is free.

**The dent.** Near the nail the function is nearly 1/z. A whole ring to the left would bring 2πi times the tag, and the tag is $$e^0 = 1$$. This is *half* a ring, and it runs with the clock. So it brings −πi.

$$i\cdot I+0-\pi i = 0$$

So I = π for the whole line, and half of it from 0 on:

$$\boxed{\int_0^\infty\frac{\sin x}{x}\,dx = \frac\pi2}$$

The promise of lesson 10.14 is kept, and nobody has found an antiderivative. *The road was worth what the dent was worth. All the waves out to infinity add up to one small half circle round 0.*

Remember the rule: **half a ring reads half the tag.** It holds for simple nails only, and the proof below shows why.

### Step 5: A seam, there and back

$$\int_0^\infty\frac{dx}{\sqrt x\,(1+x)}$$

This road begins at 0 and has no left half. And the root has a *seam*: if you go once round 0 with √z, you come back with −√z (lesson 7.11). Until now a seam was a nuisance. Here it is the tool. Lay the seam along the road itself, go out on its upper side, once round, and come back on its lower side.

{% include figure.html name="ri-seam" caption="Out above the seam, once round, back below it. The nail at −1 is inside." %}

**Out.** The angle is 0 and √z is √x. This piece brings I.

**Back.** The angle is now 360 degrees, half of it is 180, so √z is −√x. And you walk in the other direction. Two minus signs: this piece brings I *once more*.

**The large ring** has the length 2πR, and the function has about the size 1/(R√R). Free. **The tiny ring** has the length 2πr, and the size there is 1/√r. Free as well.

**The nail** is at −1, at the angle 180 degrees. There √z is i, so the tag is 1/i. Together

$$2I = 2\pi i\cdot\frac1i = 2\pi,\quad\text{so}\quad I = \pi$$

Without the seam the way back would have cancelled the way out. *It is just because the function comes back changed that something is left.* With another power than the root it comes back turned by another angle, and that gives a whole family: for 0 < a < 1

$$\int_0^\infty\frac{x^{a-1}}{1+x}\,dx = \frac{\pi}{\sin\pi a}$$

### Step 6: Choose the road

All these integrals are done in the same four moves. *Close the road. Show that the closing piece is free, or worth a known multiple of the road. List the nails inside. Read their tags.* Only the first move needs an idea, and there are few to choose from:

| what you see | the road |
| --- | --- |
| sines and cosines, a whole round | ring, z for the arrow |
| a fraction from −∞ to ∞ | lid, on either side |
| the same with a wave | arrow, lid on its quiet side |
| a nail on the road | a dent, half the tag |
| a root or a power, from 0 on | there and back along the seam |
| only powers of x to the n | a slice of the cake |
| the function repeats higher up | a box |

(The slice is Problem 8, the box Problem 11.) In books the closed road is called a *contour*, and the whole method **contour integration**. The loop of Step 5 is the **keyhole contour**.

And sometimes no road fits. *The method answers questions about whole roads.* If you need sin x/x from 0 to 2, there is no loop to close, and you add strips (lesson 10.9). The bell curve $$e^{-x^2}$$ has no nail at all, and straight up it grows like $$e^{y^2}$$, so no lid is free. There the trick with the square is the short way (lesson 13.13).

{% include viz.html type="function-plot" family="lid" caption="A road and its lid. The thicker a piece of the lid, the more it could bring. The panels show what road and lid are worth and what the tags inside say." %}

*Try it:* begin with 1/(1 + z⁴) and make R larger: the lid fades away. Then take the cosine: the lid costs more than the road. Then the arrow $$e^{ikz}$$ in its place, with k = 1, and then with k = −1. Turn the lid over.

## Where the formula comes from

**Why the quiet side is so cheap (Jordan's lemma).** Let M be the largest size of the function f on the lid, without the arrow. On the lid z has the height R sin t, where t is the angle from 0 to π. So the arrow has the size $$e^{-R\sin t}$$ there. A step on the lid has the length R dt, and

$$\lvert\text{lid}\rvert \le M R\int_0^\pi e^{-R\sin t}\,dt$$

This integral cannot be done, but it can be bounded. The arch of the sine lies above the tent:

{% include figure.html name="ri-jordan" caption="Up to 90 degrees sin t is at least 2t/π. The arch bends down, so it stays above the straight line between two of its points." %}

Both halves of the lid are alike. So replace the arch by the tent, and the exponential function can be integrated:

$$\begin{aligned} \lvert\text{lid}\rvert &\le 2MR\int_0^{\pi/2}e^{-2Rt/\pi}\,dt \\[4pt] &= \pi M\left(1-e^{-R}\right) < \pi M \end{aligned}$$

The R has gone. *The lid becomes longer and longer, but only its two feet near the road count, and they do not grow.* So if M goes to 0, the lid goes to 0, however slowly. ∎

**Why half a ring reads half the tag.** Near a simple nail at 0 the list of the function begins with c/z, and the rest g(z) has no nail (lesson 18.6). On a ring with the radius r, z = $$re^{it}$$ and dz = iz dt. So c/z · dz = ic dt, and *the radius does not matter, only the angle*: half a round brings iπc, and any other share α brings iαc. The rest g is bounded near 0, say by B. On the half ring it brings at most πr · B, and that goes to 0 with r. ∎

At a double nail the rule fails. The term 1/z² brings 0 on a *whole* ring. But on half a ring, from −r to r, it brings −2/r, and that goes to minus infinity as r goes to 0. *Before you use half a tag, make sure that the nail is simple.*

**Why equal steps to both sides.** The road goes from −R to R, and the dent leaves out the same length on both sides. Where each half has a value of its own, as with 1/(1 + x⁴), this makes no difference. Where it has none, the result is a principal value (lesson 10.10), an agreement. For sin x/x both halves have a value, and the cosine that we took on board drops out in the end.

<details class="check" markdown="1">
<summary>The whole family of the seam</summary>

With $$z^{a-1}$$ in place of 1/√z, the way back is multiplied by $$e^{2\pi i(a-1)}$$, and that is $$e^{2\pi ia}$$. It runs backwards. So the two straight pieces bring

$$\left(1-e^{2\pi ia}\right)I$$

The large ring is at most 2πR · $$R^{a-1}/(R-1)$$, and this goes to 0 for a < 1. The tiny ring is about 2πr · $$r^{a-1}$$, and this goes to 0 for a > 0. The nail is at −1 = $$e^{i\pi}$$, and its tag is $$e^{i\pi(a-1)} = -e^{i\pi a}$$. So

$$\begin{aligned} I &= \frac{-2\pi i\,e^{i\pi a}}{1-e^{2\pi ia}} \\[4pt] &= \frac{2\pi i}{e^{i\pi a}-e^{-i\pi a}} = \frac\pi{\sin\pi a} \end{aligned}$$

For a = ½ it is π ✓. At a = 0 and at a = 1 it is infinite, and so is the integral: once at 0, once far out.

</details>

(This is also how the subject began. In 1814 the young Augustin-Louis Cauchy wanted to know when one may trust the bold calculations by which others had found real integrals through imaginary numbers. The theorems of this stage grew out of that question.)

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Four moves: close the road, show that the closing piece is free, list the nails inside, read the tags. A lid is free if the function falls faster than 1/R, or if a wave stands beside it and you are on its quiet side. For the quiet side ask what $$e^{ikz}$$ does at z = i. For a round trip write the cosine as half of z + 1/z. If you forget the value at a nail on the road, remember that half a ring makes half a turn. And always ask at the end: is the sign possible, and is the size?
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The best damper for a cello

Wim drives the van of an orchestra. The cello travels in a crate, and the crate with the cello has 20 kilograms. It stands on a soft spring with k = 3,158 newtons per metre. Left to itself it would bounce twice a second. Beside the spring sits a damper, which pushes back with c newtons for each metre per second.

{% include figure.html name="ri-crate" caption="The crate on a spring and a damper. The floor of the van shakes with all frequencies at once." %}

**Asked.** The shop sells dampers of every strength. "Take the strongest", says the seller, "then nothing wobbles." Is that right? The floor shakes with all frequencies from 0 to 100 hertz, and all are equally strong: each hertz adds 0.1 to the mean square of the acceleration, in (m/s²)². (Together 10, so the floor itself has a typical 3.2 m/s².)

**Plan.** Take one frequency at a time, with arrows. Add up the squares over all frequencies, because waves of different frequencies do not disturb each other in the mean (lesson 17.5). The sum is an integral from −∞ to ∞ over a fraction. So put a lid on it.

**Work.** *One frequency.* The floor moves like $$e^{i\omega t}$$. Spring and damper pull at the crate with k and c times the difference between floor and crate. Each slope is a factor iω. So the crate answers with

$$H = \frac{k+ic\omega}{D(\omega)},\quad D(\omega) = k-m\omega^2+ic\omega$$

*The sum.* We need the square of its size. On the real line the mirror image of D(ω) is D(−ω). So

$$\lvert H\rvert^2 = \frac{k^2+c^2\omega^2}{D(\omega)\,D(-\omega)}$$

*The nails.* Now let ω be any number z in the plane. D has two zeros, a and b. We do not need them one by one. Sum and product are enough (lesson 1.9):

$$a+b = \frac{ic}m \qquad ab = -\frac km$$

Both lie *above* the road. (That is what a damper does: above means that $$e^{izt}$$ dies away.) And D(−z) has the zeros −a and −b, both below. So exactly a and b count.

*The tags.* The bottom is m²(z² − a²)(z² − b²). First with a 1 on top. Top over slope at a and at b, added up:

$$\begin{aligned} &\frac1{2m^2(a^2-b^2)}\left(\frac1a-\frac1b\right) \\[4pt] &\quad= \frac{-1}{2m^2\,ab\,(a+b)} = \frac1{2ick} \end{aligned}$$

Then with z² on top:

$$\frac{a-b}{2m^2(a^2-b^2)} = \frac1{2m^2(a+b)} = \frac1{2icm}$$

The functions fall like 1/z⁴ and 1/z², so both lids are free. Times 2πi:

$$\int_{-\infty}^\infty\frac{d\omega}{\lvert D\rvert^2} = \frac{\pi}{ck} \qquad \int_{-\infty}^\infty\frac{\omega^2\,d\omega}{\lvert D\rvert^2} = \frac{\pi}{cm}$$

Look how little is left. There is no root, and no question whether the damper is weak or strong. (For c = 2√(km) alone a and b fall together, and the nail is double. The result holds there as well: both sides change without a jump when c passes this value.) Now k² times the first and c² times the second:

$$\int_{-\infty}^\infty\lvert H\rvert^2\,d\omega = \pi\left(\frac kc+\frac cm\right)$$

*The unit.* We were given a strength for each hertz, from 0 up. One hertz is 2π in ω, and our integral counts every frequency twice, at ω and at −ω. So the mean square is 0.1/(4π) times the integral:

$$0.025\left(\frac kc+\frac cm\right)$$

*The best damper.* One part falls with c, the other rises.

{% include figure.html name="ri-damper" caption="The two parts and their sum. The bottom is where both parts are equal." %}

The product of the two parts is k/m and does not depend on c. So the sum is smallest when they are equal (lesson 5.10), at

$$c = \sqrt{km} = 251$$

| damper c | typical shaking of the crate |
| --- | --- |
| 50 | 1.28 m/s² |
| 100 | 0.96 m/s² |
| 251 | **0.79 m/s²** |
| 600 | 0.94 m/s² |
| 1,250 | 1.28 m/s² |

**Close.** The seller is wrong. With a weak damper the crate bounces at its own pace, and each bump finds it still moving. With a strong one it is as good as bolted to the floor, and the damper hands every shock on. A damper that is five times too strong is exactly as bad as one that is five times too weak. In the words of lesson 15.3 the best damping ratio is ½. And the best value itself, $$2\sqrt{k/m}$$, says: *a softer spring helps more than any damper.* But then the crate needs more room to move. Check the units: k/c and c/m are both 1/s ✓. What is left out: above 100 hertz our floor is quiet, but the integral goes on. For the best damper that is less than one per cent of the mean square. A strong damper lets more of the fast shaking through, and for c = 1,250 it is six per cent. So there the true value is 1.24 and not 1.28. And no real road shakes equally at all frequencies.

### Example 2: Your move. Where a rail lifts off the ground

In lesson 7.6 an engineer let a rail bend by 22 metres. You found the right rates and were told what the textbooks say about the shape. Now you can derive it. Yael looks after a railway line. A rail resists bending with EI = 6.4 million N·m². The ground below it pushes back with K = 40 million newtons for each metre of length and each metre of depth. A wheel presses at x = 0 with P = 100,000 newtons. The depth y(x) of the rail obeys

$$EI\,y''''+K\,y = P\cdot(\text{a push at } 0)$$

- (a) Turn the equation into an integral.
- (b) Set β⁴ = K/(4EI). Where are the nails? Which ones count for x > 0, and which for x < 0?
- (c) Read the tags and find y(x) for x > 0.
- (d) How deep is the rail below the wheel, and how deep one metre away?
- (e) From where on does the rail stand *above* its place? Where most, and by how much?
- (f) The next wheel stands 2.5 metres behind. Does it press the rail under the first wheel deeper?

<details class="check" markdown="1">
<summary>Part (a): the integral</summary>

Go over to waves (lesson 17.5). Each slope is a factor iω, so four of them are ω⁴. A push at one point contains all waves equally (lesson 17.4). So Y = P/(EIω⁴ + K), and back again

$$y(x) = \frac P{2\pi}\int_{-\infty}^\infty\frac{e^{i\omega x}}{EI\,\omega^4+K}\,d\omega$$

**Answer:** The integral above.

</details>

<details class="check" markdown="1">
<summary>Part (b): the nails</summary>

The bottom is 0 for z⁴ = −4β⁴. The four solutions stand at the corners of a square: **z = β(±1 ± i)**.

For x > 0 the arrow $$e^{izx}$$ is quiet above. So the lid goes up, and the upper two count, **β(1 + i) and β(−1 + i)**. For x < 0 it goes down, and **the lower two** count. The bottom contains only z⁴, so the rail is the same on both sides.

**Answer:** β(±1 ± i); the upper two for x > 0, the lower two for x < 0.

</details>

<details class="check" markdown="1">
<summary>Part (c): the shape</summary>

Top over slope is $$e^{izx}/(4EIz^3)$$. The trick of Step 2 again: multiply by z above and below, and use EIz⁴ = −K. So each tag is $$-z\,e^{izx}/(4K)$$. With θ = βx the two add up to

$$-\frac{\beta e^{-\theta}}{4K}\left[(1+i)e^{i\theta}+(-1+i)e^{-i\theta}\right]$$

The bracket is 2i sin θ + 2i cos θ. Times 2πi and times P/(2π):

$$\boxed{y(x) = \frac{P\beta}{2K}\,e^{-\beta x}\left(\cos\beta x+\sin\beta x\right)}$$

**Answer:** The formula above. It is the shape that the textbooks give.

</details>

<details class="check" markdown="1">
<summary>Part (d): the depth</summary>

β⁴ = 40/25.6 = 1.5625, so β² = 1.25 and β = 1.118 per metre. Below the wheel

$$\frac{P\beta}{2K} = \frac{100{,}000\cdot1.118}{80{,}000{,}000}$$

That is 0.00140 metres, **1.40 millimetres**. One metre away the factor is $$e^{-1.118}$$ · (0.437 + 0.899) = 0.437, and the depth is **0.61 millimetres**.

**Answer:** 1.40 mm, and 0.61 mm one metre away.

</details>

<details class="check" markdown="1">
<summary>Part (e): lifted</summary>

{% include figure.html name="ri-rail" caption="The rail near the wheel, bent far too much in the drawing." %}

cos θ + sin θ is 0 at θ = 3π/4, so at x = 2.356/1.118 = **2.11 metres**. The slope of y is a multiple of $$e^{-\theta}\sin\theta$$, so it is 0 at θ = π, at **2.81 metres**. There the factor is $$-e^{-\pi}$$ = −0.043, and the rail stands **0.060 millimetres** too high.

It looks like nothing. But the ground pulls it back with 40 million times 0.00006, that is 2,400 newtons on each metre. The rail itself weighs only about 600 newtons a metre. It is the heavy sleepers, screwed to it, that hold it down.

**Answer:** Beyond 2.11 m; most at 2.81 m, by 0.060 mm.

</details>

<details class="check" markdown="1">
<summary>Part (f): two wheels</summary>

The equation is linear, so the depths add up. At 2.5 metres θ = 2.795, and the factor is $$e^{-2.795}$$ · (−0.941 + 0.340) = −0.037. So the second wheel *lifts* the rail under the first by 3.7 per cent: **1.35 instead of 1.40 millimetres**.

**Answer:** No. It relieves it a little: 1.35 mm.

</details>

**Close.** One line of thought from the nails to the track: the height of a nail says how fast the bump dies away (β), and its place along the road says how fast it swings (β as well). *That is why a rail dies away and swings at the same pace, and why the second bump is so small.*

### Example 3: Off the usual path. The light that was nothing

Zev sends laser light through a narrow slit. On a wall behind it there is a bright stripe in the middle, with weaker stripes on both sides. If x is measured so that the first dark place lies at π, the brightness at x is (sin x/x)² (lesson 17.4).

{% include figure.html name="ri-slit" caption="The brightness on the wall. Which share of the light is in the middle stripe?" %}

**Asked.** Zev wants to use only the middle stripe. How much of the light is lost? Strips (lesson 10.9) give 2.836 for the stripe from −π to π. What is missing is the whole sum,

$$\int_{-\infty}^\infty\left(\frac{\sin x}x\right)^2dx$$

**The wrong turn.** Zev has read about lids. *The function sin z/z is harmless at 0, its value there is 1. So the square has no nail, not at 0 and not anywhere else. I close the road with a lid. There is no nail inside, so the loop is 0.* And so there is no light on the wall at all, and the share of the middle stripe is 2.836/0.

**What went wrong.** The loop *is* 0. Every word about the nails is right. But a loop is road *plus lid*, and nobody has asked what the lid costs. Up there the sine is loud. At the height y its square has about the size $$e^{2y}/4$$. A machine says:

| R | road | lid |
| --- | --- | --- |
| 2 | 2.690 | −2.690 |
| 5 | 2.949 | −2.949 |
| 10 | 3.037 | −3.037 |

The theorem has told Zev that the lid is worth minus the road. That is true and useless.

**How to notice.** The brightness is never negative, and a sum of such numbers cannot be 0. But better than to be caught at the end is one question at the beginning. *Before you write a 0 for the lid, say aloud why it is free.* Here nobody could have said it.

**The right way.** Go over to the arrow. sin²x is half of 1 − cos 2x, and that is the real part of

$$\frac{1-e^{2ix}}2$$

So take the function $$\frac{1-e^{2iz}}{2z^2}$$. Its top is at most 2 on the quiet side, and the bottom grows like R². *This* lid is free. In return there is now a nail on the road. The list of the top begins with −2iz, so near 0 the function is −i/z + 1 and so on: a simple nail with the tag −i. Walk round it with a dent. Inside the loop there is nothing:

$$I - \pi i\cdot(-i) = 0,\quad\text{so}\quad I = \pi$$

(The imaginary part is odd and cancels.) So 2.836/π = **90.3 per cent** of the light is in the middle stripe, and Zev loses less than a tenth.

**Close.** Test it with another tool. sin ω/ω is the transform of a block with the height ½ from −1 to 1. By the energy law of lesson 17.5 the sum of the squares is 2π times the energy of the block, 2π · ½ = π ✓. And note why Zev must not take 1 and cos 2x apart: each of the two integrals alone has a *double* nail on the road, and each is infinite.

## What people get wrong

1. **They put the cosine on the lid.** It is loud above and below. *How to notice:* put z = 10i into the function. If the size is 11,000, this is no quiet side. Take the arrow, and the shadow at the end.
2. **They count every nail.** With 1/(1 + x²) somebody reads the tags at i and at −i and gets 0. *How to notice:* draw the loop first, then the nails, and mark those inside.
3. **They forget the lid.** "No nails inside, so 0." *How to notice:* write a line for the lid in every calculation, even if it only says "free, because it falls like 1/R²".
4. **They count a nail on the road fully, or not at all.** Half a ring reads half the tag, and only at a simple nail. *How to notice:* before you begin, look for zeros of the bottom on the road itself.
5. **They take the real part too early.** The tag of the wave in Step 3 is $$e^{-1}/(2i)$$, and its real part is 0. *How to notice:* the shadow comes last, after 2πi.
6. **They hang the lid below and forget the clock.** Then the tags count with a minus sign. *How to notice:* a positive function has come out negative.
7. **They halve a road that has no halves.** From 0 to ∞ is half of the whole only if the function is even. With 1/(1 + x³) the other half is not even finite. *How to notice:* put −x into the function. If it changes, you need a slice or a seam.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Round trips. Turn each integral into a ring, find the nails inside, and read the tags.

- (a) $$\int_0^{2\pi}\tfrac{d\theta}{5+4\cos\theta}$$
- (b) $$\int_0^{2\pi}\tfrac{d\theta}{2+\sin\theta}$$
- (c) $$\int_0^{2\pi}\tfrac{\cos\theta}{5+4\cos\theta}\,d\theta$$, without a new ring.
- (d) $$\int_0^{2\pi}\tfrac{d\theta}{(5+4\cos\theta)^2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 5 + 2(z + 1/z) = (2/z)(z² + (5/2)z + 1) = (2/z)(z + 2)(z + ½). With dθ = dz/(iz) the z cancels, and the tag of 1/(2(z + 2)(z + ½)) at −½ is 1/3. Times 2πi and divided by i: **2π/3**.

(b) 2 + (z − 1/z)/(2i) = (1/(2iz))(z² + 4iz − 1). The zeros are i(−2 ± √3), and i(−2 + √3) is inside. The function is 2/(z² + 4iz − 1), its tag by top over slope is 2/(2z + 4i) = 1/(i√3). Times 2πi: **2π/√3** = 3.628.

(c) 4 cos θ/(5 + 4 cos θ) = 1 − 5/(5 + 4 cos θ). So the integral is ¼(2π − 5 · 2π/3) = **−π/3**.

(d) Now the function is z/(4i(z + 2)²(z + ½)²), and the nail at −½ is double. Take the slope of z/(z + 2)², which is (2 − z)/(z + 2)³. At −½ it is 2.5/3.375 = 20/27. So the integral is 2πi/(4i) · 20/27 = **10π/27** = 1.164.

**Check.** The largest value in (d) is 1 (at 180°), the smallest 1/81, and the mean is 5/27 = 0.185 ✓. In (c) the minus sign is right: the denominator is small where the cosine is negative.

**Answer:** (a) 2π/3. (b) 2π/√3. (c) −π/3. (d) 10π/27.

</details>

**2.** Which lids are free? Say for each function whether the upper lid goes to 0, whether the lower one does, and why. Where neither does, say what goes wrong.

- (a) 1/(z² + 9)
- (b) z/(z² + 9)
- (c) $$z\,e^{iz}/(z^2+9)$$
- (d) $$e^{-2iz}/(z^2+9)$$
- (e) sin z/(z² + 9)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **Both.** It falls like 1/R², and the length grows like R.

(b) **Neither.** It falls only like 1/R. Far out it is 1/z, and half a ring is worth πi above, −πi below, however large R is.

(c) **Only the upper one.** The factor z/(z² + 9) goes to 0, if slowly, and the arrow is quiet above. That is Jordan's lemma. Below the arrow grows like $$e^R$$.

(d) **Only the lower one.** $$e^{-2iz}$$ at z = −iy is $$e^{-2y}$$.

(e) **Neither.** The sine contains both arrows, and one of them is loud on each side.

**Check.** For (b): the road from −R to R brings 0, because the function is odd. The tag at 3i is ½, so road and lid together are πi ✓.

**Answer:** (a) both. (b) neither, it is worth πi or −πi. (c) only above. (d) only below. (e) neither, a sine is loud on both sides.

</details>

**3.** Straight roads. Calculate.

- (a) $$\int_{-\infty}^\infty\tfrac{dx}{x^2+4x+13}$$
- (b) $$\int_{-\infty}^\infty\tfrac{dx}{(x^2+1)^2}$$
- (c) $$\int_{-\infty}^\infty\tfrac{x^2}{(x^2+1)(x^2+4)}\,dx$$
- (d) $$\int_0^\infty\tfrac{dx}{x^2+9}$$, and why (b) could be halved in the same way, but not (a).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (x + 2)² + 9 = 0 at −2 ± 3i. Above: slope 2z + 4 = 6i, tag 1/(6i). **π/3**.

(b) The nail at i is double. The slope of 1/(z + i)² is −2/(z + i)³, at i it is −2/(−8i) = 1/(4i). **π/2**.

(c) At i: −1/(2i · 3) = −1/(6i). At 2i: −4/(−3 · 4i) = 1/(3i). Together 1/(6i). **π/3**.

(d) The function is even, so it is half of the whole: ½ · 2πi/(6i) = **π/6**. The function in (b) is even as well. The function in (a) has its top at −2 and not at 0, so the two halves are different.

**Check.** (a) without the plane: it is 1/(x² + 9) moved to the side by 2, and ∫dx/(x² + 9) = π/3 ✓.

**Answer:** (a) π/3. (b) π/2. (c) π/3. (d) π/6; only an even function may be halved.

</details>

**4.** Roads with a wave. Say first on which side the lid hangs.

- (a) $$\int_{-\infty}^\infty\tfrac{\cos 2x}{x^2+9}\,dx$$
- (b) $$\int_{-\infty}^\infty\tfrac{x\sin x}{x^2+1}\,dx$$
- (c) $$\int_{-\infty}^\infty\tfrac{e^{-3ix}}{x^2+1}\,dx$$
- (d) $$\int_{-\infty}^\infty\tfrac{\cos x}{x^2+2x+5}\,dx$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Above, with $$e^{2iz}$$. The tag at 3i is $$e^{-6}/(6i)$$ and the integral **(π/3)e⁻⁶** = 0.0026.

(b) Above, with $$z\,e^{iz}/(z^2+1)$$. The lid is free by Jordan's lemma. Tag at i: $$i\,e^{-1}/(2i) = \tfrac{1}{2e}$$. The loop is πi/e. We want the *imaginary* part, because the sine is the other shadow: **π/e** = 1.156.

(c) Below. Tag at −i: $$e^{-3}/(-2i)$$. The loop runs with the clock, so times −2πi: **πe⁻³** = 0.156.

(d) Above. The nail is −1 + 2i, the slope is 4i, the tag $$e^{-2}e^{-i}/(4i)$$. The loop is $$\tfrac\pi2e^{-2}e^{-i}$$, and its real part is **(π/2)e⁻² cos 1** = 0.115.

**Check.** Without the wave (a) would be π/3 = 1.05. At half its height the bump is 6 wide, and about two waves of the cosine fit into it. They cancel almost completely ✓.

**Answer:** (a) (π/3)e⁻⁶. (b) π/e. (c) πe⁻³, lid below. (d) (π/2)e⁻² cos 1.

</details>

**5.** Nails on the road.

- (a) Find $$\int_{-\infty}^\infty\tfrac{\sin 3x}{x}\,dx$$. Does the 3 matter?
- (b) Find $$\int_{-\infty}^\infty\tfrac{\sin x}{x(x^2+1)}\,dx$$.
- (c) Find $$\int_{-\infty}^\infty\tfrac{\cos(\pi x/2)}{1-x^2}\,dx$$. Why is this not infinite at x = 1?
- (d) A friend calculates the principal value of 1/(x − 2) on the whole line with a dent and gets πi. The true value is 0. What is missing?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The arrow is $$e^{3iz}/z$$. The tag at 0 is again 1. **π**. The 3 only pushes the wave together, and x along with it. (For −3 it would be −π.)

(b) Half the tag at 0, which is 1, and the whole tag at i, which is $$e^{-1}/(i\cdot2i) = -\tfrac1{2e}$$. Together πi − πi/e, and of this the imaginary part: **π(1 − 1/e)** = 1.986.

(c) At 1 the cosine is 0 as well, so the function has a value there, π/4. With the arrow there are two simple nails on the road. At 1 the tag is $$e^{i\pi/2}/(-2)$$ = −i/2, at −1 it is $$e^{-i\pi/2}/2$$ = −i/2. Half of both: πi · (−i) = **π**.

(d) The lid. The function falls only like 1/R, so the lid is worth πi, and no wave makes it quiet. Road + lid − πi = 0 gives **road = 0** ✓.

**Check.** (b) must be less than π, because the factor 1/(x² + 1) makes the central bump smaller ✓.

**Answer:** (a) π, for every positive factor. (b) π(1 − 1/e). (c) π. (d) The lid is worth πi.

</details>

### In the wild

**6.** *The shaft that floats.* Arlo runs a small hydropower station. The shaft of the turbine turns in a bearing and never touches it: oil fills the gap. The weight of the shaft pushes it aside by the share e of the gap, so at the angle θ the gap is h = 1 + e cos θ (in tenths of a millimetre). Where the gap becomes narrow, the oil is squeezed, and its pressure carries the shaft. Arnold Sommerfeld solved this in 1904. The pressure p has the slope

$$p' = \frac1{h^2}-\frac{h_0}{h^3}$$

(up to a factor), with a number $$h_0$$ that nobody has told us. Write $$J_n$$ for the mean of 1/hⁿ over a round. You know $$J_1$$.

- (a) Once round, the pressure must be back at its value. What does this say about $$h_0$$?
- (b) Find $$J_2$$ and $$J_3$$. (Take the slope of the mean of 1/(a + e cos θ) with respect to a.)
- (c) Find $$h_0$$ for e = 0.8.
- (d) The load that the oil carries is the mean of p′ · cos θ. Show that it is $$(J_1-h_0J_2)/e$$, and compare e = 0.5, 0.8 and 0.95.
- (e) The oil brakes the shaft with 4/h − 3h₀/h² at each place. By what factor is the loss at e = 0.8 larger than with a shaft in the middle? Compare with the factor of Lumi's gauge.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Round trips with a cosine in the denominator, now with powers. One ring is enough for all of them.

(a) The mean of p′ over the round must be 0: $$J_2 = h_0J_3$$, so **$$h_0 = J_2/J_3$$**.

(b) With a in place of 1 the mean is $$(a^2-e^2)^{-1/2}$$. Its slope is the mean of −1/(a + e cos θ)². So the second mean is $$a(a^2-e^2)^{-3/2}$$. Once more, with a factor −2 on the left. At a = 1, with q = 1 − e²:

$$J_2 = q^{-3/2} \qquad J_3 = \tfrac12(2+e^2)\,q^{-5/2}$$

(c) $$h_0 = \frac{2(1-e^2)}{2+e^2}$$ = 0.72/2.64 = **0.273**.

(d) cos θ = (h − 1)/e. So the mean of cos θ/h² is $$(J_1-J_2)/e$$, and that of cos θ/h³ is $$(J_2-J_3)/e$$. Because of (a) the two terms with $$J_2$$ alone and $$h_0J_3$$ cancel. So $$(J_1-h_0J_2)/e$$ remains, and with (b) and (c) that is

$$\frac{e}{(2+e^2)\sqrt{1-e^2}}$$

**0.257, 0.505 and 1.048.** The load may double again and again, and the shaft only creeps closer to the wall. It grows without limit as e goes to 1. *The heavier the shaft, the harder it is to press it down further.*

(e) $$4J_1-3h_0J_2$$ = 6.667 − 3.788 = **2.88**. The gauge factor, 1.67, would count only the dragging of the oil. The pressure that carries the shaft also pushes back against its turning. *Nothing is carried for free.*

**Check.** For e = 0: $$h_0$$ = 1, no load, loss 4 − 3 = 1 ✓. In a real bearing the oil film tears where the pressure would become negative. So this is the ideal case.

**Answer:** (a) $$h_0 = J_2/J_3$$. (c) 0.273. (d) 0.257, 0.505, 1.048. (e) 2.88 against 1.67.

</details>

**7.** *Noise that cannot be bought off.* Suki designs the chip of a camera. In each pixel a tiny capacitor, C = 5·10⁻¹⁵ farads, is emptied through a wire with the resistance R before the picture is taken. But the electrons in every wire tremble with heat. In a stripe of one hertz they make a mean square voltage of 4kTR (Johnson and Nyquist, 1928), with kT = 4.14·10⁻²¹ joules at 27 °C. Of a wave with the frequency f only the share 1/(1 + 2πifRC) arrives at the capacitor.

- (a) Write the mean square voltage on the capacitor as an integral over f from 0 to ∞.
- (b) Calculate it with a lid.
- (c) What happens if Suki uses a better wire with half the resistance? Explain.
- (d) How many electrons is that? (Charge = C · voltage, one electron has 1.60·10⁻¹⁹ coulombs.)
- (e) Suki doubles C. What happens to the volts, and what to the electrons?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum of squares over all frequencies, as with the cello.

(a) $$\int_0^\infty\frac{4kTR}{1+(2\pi fRC)^2}\,df$$

(b) The function is even: half of the whole road. With b = 2πRC the nail is at i/b, slope 2b²z = 2ib, tag 1/(2ib). So the whole road is π/b, half of it π/(2b) = 1/(4RC). Times 4kTR: **kT/C**.

(c) **Nothing.** R has dropped out. Half the resistance makes half the noise in each hertz, but lets through twice as many hertz. *A better wire does not help, and a worse one does no harm, as long as there is time to empty the capacitor.*

(d) √(4.14·10⁻²¹/5·10⁻¹⁵) = 0.91 millivolts. Times C and divided by one charge: **28 electrons**. The light of a faint star may bring no more than that.

(e) The mean square voltage is halved, so the volts go down by √2. But the electrons are C times the volts, √(kTC), and go **up** by √2: 40. *In a camera what counts is electrons, so small is good.*

**Check.** kT/C has the unit joules per farad = volts squared ✓. In practice one measures the capacitor twice, just after it is emptied and again after the picture, and subtracts. The chance voltage is the same both times.

**Answer:** (b) kT/C. (c) Nothing changes. (d) 0.91 mV, 28 electrons. (e) Volts down, electrons up by √2.

</details>

**8.** *How long does a battery last?* Orla hires out electric bikes. Half of the batteries are dead after 4 years. From experience the share that still lives after t years is

$$\frac{1}{1+(t/4)^3}$$

Orla has to put money aside and needs the *mean* life. It is the area under this curve.

- (a) Set t = 4x. Which integral remains? Why is it no use to put a half circle over it?
- (b) Go out along the real line, along a rim, and back on the ray at the angle 120 degrees. Why this angle? What is the way back worth?
- (c) Find the nail, its tag, and the mean life.
- (d) What comes out if the 3 is replaced by another number n?
- (e) For which n is the mean life infinite? How can that be, if half of them die within 4 years?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** From 0 to ∞, only the power x³, and not even. That calls for a slice of the cake.

(a) 4 times $$I = \int_0^\infty\frac{dx}{1+x^3}$$. The other half of the line is no copy: the function is not even, and there is a nail at −1.

(b) On the ray z = $$xe^{2\pi i/3}$$ the third power is again x³. So the function has *the same values* as on the road. Only the step is turned, and one walks inwards. The way back is worth $$-e^{2\pi i/3}I$$.

{% include figure.html name="ri-slice" caption="The slice. One nail is inside." %}

(c) The nail inside is at 60 degrees, $$w = e^{i\pi/3}$$. The tag is 1/(3w²) = w/(3w³) = −w/3. The rim is free. So

$$I = \frac{-2\pi i\,w/3}{1-w^2} = \frac{\pi/3}{\sin(\pi/3)}$$

(Divide top and bottom by w, as with the seam.) That is 1.209, and the mean life is **4.84 years**.

(d) The slice has the angle 2π/n, and everything goes through: 4 times $$\frac{\pi/n}{\sin(\pi/n)}$$.

(e) For **n ≤ 1**. Then the curve falls so slowly that the area is infinite. Half of them die early, but a few live so absurdly long that they pull the mean up without limit. *With such a law the mean is of no use, and one plans with the half-life.*

**Check.** For n = 2: 4 · π/2 = 6.28, the area under 1/(1 + x²) from 0 on, times 4 ✓. For very large n all batteries die at 4 years, and the formula gives 4 ✓.

**Answer:** (a) 4∫dx/(1 + x³), not even. (b) x³ is the same there; $$-e^{2\pi i/3}I$$. (c) 4.84 years. (d) $$4\cdot\frac{\pi/n}{\sin(\pi/n)}$$. (e) n ≤ 1.

</details>

**9.** *The best shape of lift.* Idris builds a glider. Air whirls round the wing, and the strength Γ of the whirl gives the lift (lesson 18.7). At the two tips there is no lift. Where Γ changes along the wing, whirls are shed into the air behind, and they push the air at the wing *down*. Write the place along the wing with the span b as y = −(b/2) cos θ, with θ from 0 to π. Then the air at the place φ goes down with the speed

$$w(\varphi) = \frac1{2\pi b}\int_0^\pi\frac{\Gamma'(\theta)}{\cos\theta-\cos\varphi}\,d\theta$$

(as a principal value, since the bottom is 0 at θ = φ).

- (a) Show for every whole number n ≥ 0 that the principal value of $$\int_0^\pi\tfrac{\cos n\theta}{\cos\theta-\cos\varphi}\,d\theta$$ is $$\pi\,\tfrac{\sin n\varphi}{\sin\varphi}$$.
- (b) Take Γ = Γ₀ sin θ. Which shape does the lift have along the wing? Find w.
- (c) The glider with its pilot weighs 4,000 newtons, b = 15 m, v = 25 m/s, and air has 1.2 kg/m³. The lift is ρv times the sum of Γ along the wing. Find Γ₀ and w.
- (d) The wing meets air that goes down, so its lift is tilted back by the share w/v. How large is this drag? What does a span of 18 m give?
- (e) Add a wave: Γ = Γ₀(sin θ + s sin 3θ). The lift is the same. Show that the drag is larger by the factor 1 + 3s², whatever the sign of s.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A round trip with nails *on* the ring. The whole round is twice the half.

(a) Take the arrow $$e^{in\theta}$$ and a whole round. The bottom is (z² − 2z cos φ + 1)/(2z) = (z − a)(z − ā)/(2z), with $$a = e^{i\varphi}$$ on the ring. The z cancels:

$$\oint\frac{2z^n}{i\,(z-a)(z-\bar a)}\,dz$$

Inside there is no nail. On the ring there are two, and each counts half. The two tags add up to $$\frac{2}{i}\cdot\frac{a^n-\bar a^n}{a-\bar a}$$, and that is $$\frac2i\cdot\frac{\sin n\varphi}{\sin\varphi}$$. Times πi: 2π sin nφ/sin φ. Half of it is **π sin nφ/sin φ** ✓. For n = 0 it is 0.

(b) y = −(b/2) cos θ and Γ = Γ₀ sin θ: **half an ellipse**. Here Γ′ = Γ₀ cos θ, so n = 1, and w = **Γ₀/(2b)**. *It is the same all along the wing.*

{% include figure.html name="ri-wing" caption="Lift in the shape of half an ellipse. The air behind the wing goes down like a board." %}

(c) The area of half an ellipse is Γ₀bπ/4. So Γ₀ = 4 · 4,000/(1.2 · 25 · 15 · π) = **11.3 m²/s**, and w = **0.38 m/s**.

(d) 4,000 · 0.377/25 = **60 newtons**. Γ₀ goes like 1/b, and w like 1/b². So with 18 m: 60 · (15/18)² = **42 newtons**. *That is why gliders have long wings.*

(e) Now w = Γ₀/(2b) · (1 + 3s sin 3φ/sin φ). The drag is the sum of w · Γ along the wing, with dy = (b/2) sin φ dφ. So it is the integral of (sin φ + 3s sin 3φ)(sin φ + s sin 3φ). The mixed terms bring 0 (lesson 17.2), and π/2 · **(1 + 3s²)** is left. The lift uses only sin φ · sin φ, so it does not change.

**Check.** An extra wave of any sign costs drag and brings no lift. So the half ellipse is the best shape for a given span. Ludwig Prandtl found this in 1918 ✓.

**Answer:** (b) Half an ellipse; w = Γ₀/(2b). (c) 11.3 m²/s and 0.38 m/s. (d) 60 N; 42 N. (e) 1 + 3s².

</details>

**10.** *Tubes over the seedlings.* Tove raises young plants in a cellar, under a row of long parallel light tubes. The distance from tube to tube is 1 (take it as the unit), and they hang at the height h over the table. One long tube gives, on a table at the side distance x, a brightness in proportion to h/(h² + x²). So below a tube Tove gets

$$B = \sum_{n=-\infty}^\infty\frac{h}{h^2+n^2}$$

- (a) The function π cot πz has a nail at every whole number. What is its tag there?
- (b) Take π cot πz · h/(h² + z²). On huge squares that pass between the whole numbers the cotangent stays bounded. What do all tags together give? Find B. (cot iy = −i coth y.)
- (c) In the middle between two tubes the sum runs over h/(h² + (n + ½)²). Use −π tan πz.
- (d) The tubes hang 40 centimetres apart. How high must they hang if the brightness between them is to be at least 90 per cent of that below them? And for 99 per cent?
- (e) Is it darker on the whole if they hang higher?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum over the whole numbers, and a function that has a nail at each of them. The sum is a list of tags.

(a) Top over slope: π cos πz/(π cos πz) = **1**.

(b) The nails at n carry h/(h² + n²), and together that is B. The nail at ih carries π cot(iπh) · h/(2ih) = π · (−i) coth πh/(2i) = −½π coth πh, and the one at −ih the same. The function falls like 1/R² on the squares, so all tags together are 0:

$$B = \pi\coth\pi h$$

(c) −π tan πz has its nails at n + ½, with the tag 1 (top over slope again). tan iy = i tanh y, and the same way gives **π tanh πh**.

(d) The ratio is tanh²πh. For 0.9: tanh πh = 0.949, πh = 1.818, h = 0.579. That is **23 centimetres**. For 0.99: tanh πh = 0.995, πh = 2.993, h = 0.953, that is **38 centimetres**. *Hang them as high as they are apart, and the light is even to within one per cent.*

{% include figure.html name="ri-tubes" caption="The brightness along the table, divided by its mean, for h = ¼, ½ and 1." %}

(e) **No**, not under an endless row of endless tubes. The mean is π for every h, since the light has nowhere else to go. In a real cellar some escapes at the edges.

**Check.** For large h both sums must be near ∫h/(h² + x²)dx = π, and coth and tanh go to 1 from both sides ✓.

**Answer:** (a) 1. (b) π coth πh. (c) π tanh πh. (d) 23 cm and 38 cm. (e) No.

</details>

### Stretch

**11.** *A shape that is its own partner.* You want

$$I(k) = \int_{-\infty}^\infty\frac{e^{ikx}}{\cosh x}\,dx$$

- (a) Where are the nails of 1/cosh z? Why is a lid a bad idea?
- (b) What is cosh(x + iπ)? Draw a box with the lower side on the road and the upper one at the height π. What is the way back worth?
- (c) Find I(k). What is the area under 1/cosh x?
- (d) Stretch x so that the function and its transform have exactly the same shape. Which other curve do you know that can do this?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) cosh z = 0 at z = iπ/2, 3iπ/2, 5iπ/2 and so on, above and below. A growing lid runs over one nail after the other.

(b) cosh(x + iπ) = −cosh x (lesson 7.8), and $$e^{ik(x+i\pi)} = e^{-k\pi}e^{ikx}$$. On the way back there is another minus sign. So it is worth $$+e^{-k\pi}I$$.

{% include figure.html name="ri-box" caption="The box. As it gets longer, its two short sides become worthless, and always exactly one nail is inside." %}

(c) Tag at iπ/2, top over slope: $$e^{-k\pi/2}/\sinh(i\pi/2) = e^{-k\pi/2}/i$$. So $$I\,(1+e^{-k\pi}) = 2\pi e^{-k\pi/2}$$, and

$$I(k) = \frac{\pi}{\cosh(\pi k/2)}$$

For k = 0 the area is **π**.

(d) Take 1/cosh(πt) and frequencies f in hertz (lesson 17.4). With x = πt and k = −2f the transform is 1/cosh(πf). *Exactly the same curve.* The bell $$e^{-\pi t^2}$$ can do it as well (lesson 17.4).

**Check.** (c) at k = 1: π/cosh(1.571) = 1.252, and strips give 1.252 ✓. For large k the transform falls like $$2\pi e^{-\pi k/2}$$, as it must with the nearest nail at the height π/2 (Step 3).

**Answer:** (a) iπ/2 times the odd numbers. (b) −cosh x; $$e^{-k\pi}I$$. (c) π/cosh(πk/2); the area is π. (d) 1/cosh(πt); the bell.

</details>

**12.** *Lumi's tube and the lost wanderer.* A wanderer stands at home on an endless street. Every minute they toss a coin and go one house to the left or to the right.

- (a) Show that the chance to be at home after n minutes is the mean of cosⁿθ over a round. (Expand ((z + 1/z)/2)ⁿ. Which term survives the ring?)
- (b) After every step the wanderer gives up with the chance 1 − s. Show that they are at home $$1/\sqrt{1-s^2}$$ times on average, counting the start. Where have you seen this?
- (c) Let r be the chance to come home at least once more. Then the mean number of visits is 1 + r + r² and so on. Why? Find r for s = 0.6.
- (d) What does s → 1 say about a wanderer who never gives up?
- (e) Multiply out: which list in s² does the square root have, and what does it tell you about the chance after 2m minutes?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let z stand for a step to the right and 1/z for one to the left. In ((z + 1/z)/2)ⁿ the number at zᵏ is the chance to be at house k after n steps. The mean over the ring keeps only the number at z⁰. And (z + 1/z)/2 is cos θ ✓.

(b) The chance to be still walking after n steps is sⁿ. So the mean number of visits is the sum of all sⁿ times the mean of cosⁿθ, that is the mean of 1/(1 − s cos θ). **It is Lumi's integral**, with the tube moved to the other side: $$1/\sqrt{1-s^2}$$.

(c) Each return starts the same story again, so the chance for at least k returns is rᵏ, and the mean is the sum 1/(1 − r). So r = 1 − √(1 − s²). For s = 0.6 the visits are 1.25, and r = **0.2**.

(d) √(1 − s²) goes to 0, so **r goes to 1**. Whoever never gives up comes home, with certainty. And the visits are endless.

(e) By the binomial series (lesson 11.5) or from (a): the number at $$s^{2m}$$ is $$\binom{2m}{m}/4^m$$, so 1/2, 3/8, 5/16 and so on. For an odd number of minutes it is 0.

**Check.** After 2 minutes: LR and RL out of four, ½ ✓.

**Answer:** (b) The mean of 1/(1 − s cos θ). (c) r = 1 − √(1 − s²), 0.2. (d) They come home with certainty. (e) The chances 1/2, 3/8, 5/16 and so on.

</details>

**13.** *A pattern that breaks.* You know that ∫ sin x/x dx over the whole line is π. A machine multiplies more and more factors to it, sin(x/3)/(x/3), then sin(x/5)/(x/5), and so on. It gets π, π, π, π, π, π, π. With the factor for 1/15 it gets 0.99999999998529 · π.

- (a) Find $$\int_{-\infty}^\infty\tfrac{\sin x}{x}\,e^{ikx}dx$$ for every real k. (Split the sine into its two arrows. Each has its own nail and its own quiet side.)
- (b) Show that sin(ax)/(ax) is the mean of $$e^{ikx}$$ over all k from −a to a.
- (c) So what is the integral with *several* factors a, b, …? Say it with chances.
- (d) Why does the pattern hold up to 1/13 and break at 1/15?
- (e) Calculate how much is missing. (Seven numbers, each spread evenly from −a to a. How likely is a sum above 1? Measure each of them down from its upper end.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) sin x · $$e^{ikx}$$ is $$\tfrac1{2i}(e^{i(k+1)x}-e^{i(k-1)x})$$. Go round 0 on a dent. An arrow with a positive factor brings πi, one with a negative factor −πi, by the lid on its quiet side. If k is between −1 and 1, the first is positive and the second negative: (πi + πi)/(2i) = **π**. If k is outside, both have the same sign: **0**. For k = ±1 one of them stands still, and it is π/2.

(b) $$\frac1{2a}\int_{-a}^ae^{ikx}\,dk = \frac{e^{iax}-e^{-iax}}{2iax}$$ ✓.

(c) Every factor is a mean over its own k. The product is the mean over all of them of $$e^{i(k_1+k_2+\dots)x}$$. With (a): the integral is **π times the chance that the sum k₁ + k₂ + … lies between −1 and 1**.

(d) The sum is largest when each number is at its upper end: ⅓ + ⅕ and so on.

{% include figure.html name="ri-steps" caption="The largest possible sum, factor by factor." %}

Up to 1/13 it is 0.955. It *cannot* leave the stretch from −1 to 1, and the chance is exactly 1. With 1/15 it can reach **1.0218**.

(e) The sum is above 1 only if the seven gaps to the upper ends together are less than d = 0.0218. The gaps fill a corner with the volume d⁷/7! (lesson 13.11, Problem 13). The whole box has the volume (2/3)(2/5)…(2/15). The share is

$$\frac{d^7}{5040}\cdot\frac{2{,}027{,}025}{128}$$

That is 7.35·10⁻¹². The other end does the same. So the integral is π · (1 − 1.47·10⁻¹¹) ✓.

**Check.** 1 − 1.47·10⁻¹¹ = 0.9999999999853, the number of the machine ✓. *Seven equal results were no proof. The reason was a sum below 1, and it had an end.* (David and Jonathan Borwein published this in 2001.)

**Answer:** (a) π for k between −1 and 1, 0 outside. (c) π times the chance that the sum stays between −1 and 1. (d) 0.955 < 1 < 1.022. (e) 1.47·10⁻¹¹ of the whole.

</details>

## In a paper

G. H. Hardy, "The Integral $$\int_0^\infty\tfrac{\sin x}{x}\,dx$$", The Mathematical Gazette 5, 1909, pages 98–103.

**The task.** One formula, seven proofs. Which of them is the best? Hardy was annoyed that school books treated such integrals as if they were easy. So he took "the particular integral" of Step 4 and gave each known proof *marks*, as in an examination. Only here many marks are bad: "The proof obtaining least marks is to be regarded as the simplest and best."

**The idea.** For what does one give marks? Not for the length. Hardy writes:

> Practically all methods of evaluating any definite integral depend ultimately upon the inversion of two or more operations of procedure to a limit

To integrate means to go to a limit. To add up an endless series, to let a number go to 0, to integrate up to infinity: each of them is a limit. A proof has two of them after each other and *exchanges* them. Often this happens without a word. But it is just the place where a proof can break. Look at the function $$a\,e^{-ax}$$ from 0 to ∞. Its integral is 1 for every a > 0. Now let a go to 0. If you integrate first, you get 1. If you first let a go to 0, you integrate the function 0 and get 0. *The order matters.* So there are 10 marks for each exchange, and a few more, "in a more capricious way", for tricks that nobody could have thought of.

| proof | marks |
| --- | --- |
| one series for all pieces (Berry) | 28 |
| half circles (Hardy) | 32 |
| lid and dent (Berry's way) | 34 |
| a brake that is taken off (Berry) | 40 |
| half circles (Michell) | 40 |
| lid and dent (usual way) | 42 |
| a differential equation (Nanson) | 108 |

**Count along.** Here is Hardy's own proof, the one with 32 marks. He had used it for years in his teaching. It has three lines:

$$\begin{aligned} \int_0^\infty\frac{\sin x}x\,dx &= \frac1{2i}\int_0^\infty dx\int_0^\pi e^{i(t+xe^{it})}\,dt \\[6pt] &= \frac1{2i}\int_0^\pi e^{it}\,dt\int_0^\infty e^{ixe^{it}}\,dx \\[6pt] &= \frac12\int_0^\pi dt = \frac12\pi \end{aligned}$$

It looks like magic. In the plane it is a picture. The point $$w = xe^{it}$$ has the distance x from 0 and the angle t. If x runs from 0 to ∞ and t from 0 to π, it covers the upper half plane, the quiet side of $$e^{iw}$$.

{% include figure.html name="ri-lines" caption="The same half plane, covered in two orders. Left, half circle by half circle. Right, ray by ray." %}

*First line: half circles.* Keep x and let t run. The slope of $$e^{ixe^{it}}$$ with respect to t is −x times the function that stands there. So the inner integral is the difference of the two ends of the half circle, divided by −x:

$$-\frac{e^{-ix}-e^{ix}}{x} = \frac{2i\sin x}{x}$$

That is the function of the title. *Second line: rays.* Keep t and let x run outwards. On the quiet side the function dies away, so only the start counts, and the inner integral is $$i\,e^{-it}$$. Times $$e^{it}$$ that is i. **Every ray brings the same.** There are π of them, so to speak, and 1/(2i) · i · π = π/2 ✓.

You know this number from the dent of Step 4: it was the *angle* of half a round, and it is the angle again.

What does it cost? The exchange is one of integrals, and one of them is endless: 20 marks. Then 15 for the first line, since nobody would think of it. And then something that does not happen in every examination: "deducting 3 on account of the extreme shortness and elegance of the subsequent work".

**Work it.** The proof with lid and dent is on page 101. Take your own Step 4 beside it.

- (a) For the two straight pieces Hardy uses the "fact" that

$$\begin{aligned} &\lim_{R=\infty}\,\lim_{\epsilon=0}\left(\int_{-R}^{-\epsilon}+\int_\epsilon^R\right)\frac{e^{ix}}x\,dx \\[4pt] &\quad= \int_{-\infty}^\infty\frac{\sin x}x\,dx \end{aligned}$$

Can that be right?

- (b) The marks are 10 + 8 + 8 + 16. Which mark belongs to which part of Step 4?
- (c) On page 102 the author looks back at "the 40, 28, 42, 36 which we have obtained for the others". Is that right?
- (d) At the end of his own proof he shows that what lies beyond x = X is small:

$$\begin{aligned} \left\lvert\int_0^\pi e^{iXe^{it}}dt\right\rvert &< \int_0^\pi e^{-X\sin t}\,dt \\[4pt] &< 2\int_0^{\pi/2}e^{-X\sin t}\,dt \\[4pt] &< 2\int_0^{\pi/2}e^{-2Xt/\pi}\,dt \\[4pt] &< \pi\left(1-e^{-X}\right)/X \end{aligned}$$

You know this chain. Which of the four signs should be equals signs? (There is more than one.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **No, a factor i is missing.** The part with the cosine cancels, and what remains is i sin x/x. You can see it without calculating: the left side is imaginary, the right side is real. The proof itself is right. With i · I − iπ = 0 the result is π.

(b) 10 for Cauchy's theorem: the loop is 0. (To *prove* the theorem would cost 20, he says, but to use a known one costs only half.) 8 for the two straight pieces, where the cosine cancels. 8 for the dent. And **16 for the lid**, the most expensive part. Berry found an easier way to bound it, and Hardy gives 8 for that: 34 instead of 42.

(c) **No.** The four marks were 40, 28, 42 and **34**. The table on the next page has it right.

(d) **The second and the fourth.** The arch of the sine is the same on both sides of 90 degrees, so both halves are equally large, and twice the half is the whole. And the last integral is not only smaller than the last line, it *is* the last line. The first and the third are true inequalities: arrows cancel, and the tent lies below the arch.

**Check.** For X = 5 the five numbers are 0.042, 0.421, 0.421, 0.624 and 0.624 ✓.

**Answer:** (a) A factor i is missing on the right. (b) Cauchy's theorem, straight pieces, dent, lid. (c) 36 should be 34. (d) The second and the fourth.

</details>

**What came out.** The winner has 28 marks. It cuts the line into pieces of the length π and lays them on top of each other. On each piece the sine is the same up to its sign, and only the denominator changes. So all of them together are

$$\frac12\int_0^\pi\sin x\cdot\left(\sum_n\frac{(-1)^n}{x-n\pi}\right)dx$$

The sum in the bracket is 1/sin x, written as the list of all its nails with their tags. The product is 1, and the result is π/2. "I conclude, however, with some confidence that Mr. Berry's second proof is distinctly the best." Seven years later Hardy came back to the question with a second article.

**Read closely.** Three things.

*Short is not easy.* The proof with the lid takes four lines in Step 4, and it gets more marks than most. That is no contradiction. The marks count the places where somebody has to give a reason, and two of our four lines had one that filled half a page further down.

*The marks measure one goal.* Nanson's proof is punished with 108 marks. But Hardy adds at once that the comparison is "hardly fair", because on the way it finds three other integrals. The same can be said for the lid. It is not the best proof of *this* formula. But it is the only idea in the table that has also done the cello, the rail and the light behind the slit. *For one lock a hairpin may be enough. For a house full of doors you want the key.*

*The copy that was read here* is a later reprint. At its end there is a list with three corrections. One of them is the last sign in (d). The other sign in (d), the i in (a) and the 36 in (c) are not in it. Here a master writes five pages, many people have read them, and an editor has checked them. None of the slips does any harm. *But you found them, and only because you calculated along.*

**Four things for a reader.**

- When a proof exchanges two limits, stop. Name both, and ask why they may be exchanged.
- Test every printed equation by its kind first: real or imaginary, positive or negative, which unit.
- If a number appears twice, compare.
- Look for a list of corrections, use it, and do not take it for complete.

## In code

Optional. Nothing later depends on it.

The program walks along a road and along its lid with 20,000 small steps, and reads the tags off small rings.

```python
"""Road, lid and tags: is the lid free?"""
import cmath
import math

PI = math.pi


def along(f, way, places=20000):
    """Sum of f(z) times the step, along way(t) with t from 0 to 1."""
    total = 0
    for k in range(places):
        a, b = way(k / places), way((k + 1) / places)
        total += f((a + b) / 2) * (b - a)
    return total


def road(f, R):
    return along(f, lambda t: complex(-R + 2 * R * t))


def lid(f, R):
    return along(f, lambda t: R * cmath.exp(1j * PI * t))


def tag(f, nail, r=0.01, places=16):
    """What a small ring round a nail brings, divided by 2 pi i."""
    steps = [r * cmath.exp(2j * PI * k / places) for k in range(places)]
    return sum(f(nail + u) * u for u in steps) / places


CASES = {
    "1/(1 + z^4)": (lambda z: 1 / (1 + z**4),
                    [cmath.exp(0.25j * PI), cmath.exp(0.75j * PI)]),
    "cos z/(1 + z^2)": (lambda z: cmath.cos(z) / (1 + z * z), [1j]),
    "e^(iz)/(1 + z^2)": (lambda z: cmath.exp(1j * z) / (1 + z * z), [1j]),
}


if __name__ == "__main__":
    for name, (f, nails) in CASES.items():
        inside = 2j * PI * sum(tag(f, a) for a in nails)
        print(f"{name}: the tags say {inside.real:.4f}")
        for R in (2, 5, 10, 20):
            print(f"  R = {R:2}  road {road(f, R).real:7.4f}"
                  f"  lid {lid(f, R).real:7.4f}")

    print("the gauge, mean over a few places of the ring:")
    for places in (4, 8, 16, 32):
        turns = [2 * PI * k / places for k in range(places)]
        mean = sum(1 / (1 + 0.6 * math.cos(t)) for t in turns) / places
        print(f"  {places:2} places  {mean:.9f}")
```

It prints:

```text
1/(1 + z^4): the tags say 2.2214
  R =  2  road  2.1403  lid  0.0812
  R =  5  road  2.2161  lid  0.0053
  R = 10  road  2.2208  lid  0.0007
  R = 20  road  2.2214  lid  0.0001
cos z/(1 + z^2): the tags say 4.8477
  R =  2  road  1.4571  lid  3.3907
  R =  5  road  1.0863  lid  3.7615
  R = 10  road  1.1485  lid  3.6993
  R = 20  road  1.1600  lid  3.6877
e^(iz)/(1 + z^2): the tags say 1.1557
  R =  2  road  1.4571  lid -0.3013
  R =  5  road  1.0863  lid  0.0695
  R = 10  road  1.1485  lid  0.0072
  R = 20  road  1.1600  lid -0.0043
the gauge, mean over a few places of the ring:
   4 places  1.281250000
   8 places  1.250381098
  16 places  1.250000058
  32 places  1.250000000
```

Road plus lid is what the tags say, in every line. Only where the lid goes to 0 does this tell you something about the road. And look at the gauge: on a ring 16 places give six digits after the point. That is the miracle of lesson 18.4.

**Your turn.** Check Problem 13. Let the program multiply the factors 1, 1/3, 1/5 and so on up to 1/15 and add up. Can you see a gap of 1.5·10⁻¹¹?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def product(x, factors):
    """sin(x)/x times sin(x/3)/(x/3) and so on, for the given factors."""
    value = 1.0
    for d in factors:
        value *= math.sin(x / d) / (x / d)
    return value


ODD = [1, 3, 5, 7, 9, 11, 13, 15]
print("last factor   integral / pi    largest sum")
for n in range(4, 9):
    factors = ODD[:n]
    # A sum over whole numbers is exact here (lesson 17.7).
    far = 200000 if n < 6 else 4000
    total = 1 + 2 * math.fsum(product(x, factors) for x in range(1, far))
    reach = sum(1 / d for d in factors[1:])
    print(f"      1/{factors[-1]:<3} {total / PI:17.12f} {reach:12.4f}")
gap = sum(1 / d for d in ODD[1:]) - 1
box = math.prod(2 / d for d in ODD[1:])
missing = 2 * gap**7 / math.factorial(7) / box
print(f"by hand: 1 - {missing:.3e}")
```

```text
last factor   integral / pi    largest sum
      1/7      1.000000000000       0.6762
      1/9      1.000000000000       0.7873
      1/11     1.000000000000       0.8782
      1/13     1.000000000000       0.9551
      1/15     0.999999999985       1.0218
by hand: 1 - 1.471e-11
```

The product contains no frequency above 2.03, and a look at every whole number is more than enough for that. So by lesson 17.7 the sum over the whole numbers *is* the integral, with no error at all. That is why a gap in the eleventh digit can be seen. The number by hand and the number by machine agree: 1 − 0.999999999985 = 1.5·10⁻¹¹ ✓.

</details>
