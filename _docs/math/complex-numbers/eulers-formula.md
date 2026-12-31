---
title: "Euler's Formula"
description: "A bank balance whose interest rate is a real number grows. What happens to a number whose rate is imaginary? It goes round in a circle, at a steady speed, and the formula that says so is the one behind every sentence about waves, signals and rotations you will read. This lesson reaches it from many small turns, one after another, until you could have found it yourself. Then it uses it: a falcon spirals towards its prey, a scanner tells fat from water, a thin coat of glass lets more sunlight into a panel, and a satellite measures how far a slope has moved."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/complex-numbers/multiplying-is-turning-and-stretching/
  - /math/exponentials-and-logarithms/the-number-e/
  - /math/trigonometry/small-angles/
next:
  - /math/complex-numbers/powers-and-roots/
---

## The problem

A drone films an old water tower. The tower is at the origin of the map, and right now the drone is at $$30 + 40i$$, in metres. That is 30 m to the east and 40 m to the north, so its distance is 50 m. The autopilot has one order: fly at 10 m/s, always at a right angle to the direction of the tower, with the tower on your left.

Write that order as a formula. The drone is at the number z. An arrow at a right angle to z, turned to the left, is $$i\,z$$. It is 50 m long, and the drone needs 10 m in each second, which is a fifth of that. So the drone's change per second is

$$0.2i \cdot z$$

Now look at a savings account from [lesson 4.2](/math/exponentials-and-logarithms/the-number-e/), with interest that is added at every moment. At a rate of 0.05 a year, the balance y changes per year by

$$0.05 \cdot y$$

The two sentences have the same form. **The change is a fixed number times what is there.** For the account you know what follows. After t years the balance has been multiplied by $$e^{0.05t}$$. If the same rule holds for the drone, then after t seconds its place has been multiplied by

$$e^{0.2i\,t}$$

{% include figure.html name="eul-drone" caption="The drone, the tower and the order. The flight direction is the arrow to the drone, turned by a quarter turn and shortened to a fifth. The question is where the drone is ten seconds later." %}

Here you should stop and object. $$e^3$$ is e times e times e. The number $$e^{0.5}$$ is the number whose square is e. But what should $$e^{2i}$$ be? Nobody can multiply e by itself 2i times.

**What can e with an imaginary exponent mean, and where is the drone after ten seconds?**

## Building the idea

### Step 1: Go back to how e was made

In lesson 4.2 the number $$e^r$$ did not come from multiplying e by itself. It came from growth in small steps. Cut the year into n parts. In each part the balance is multiplied by $$1 + \tfrac{r}{n}$$, and after n parts by

$$\left(1 + \frac{r}{n}\right)^n$$

As n grows, this product settles, and the number where it settles is $$e^r$$.

This recipe has no trouble with an imaginary rate. It only asks you to add, to divide by n, and to multiply. You can do all three with complex numbers. So do it for the drone. In ten seconds the rate 0.2i per second gives $$10 \cdot 0.2i = 2i$$, and in n small steps the place is multiplied by

$$\left(1 + \frac{2i}{n}\right)^n$$

Take the first three by hand. One step gives $$1 + 2i$$. Two steps give $$(1 + i)^2 = 2i$$. For four steps, square twice:

$$\begin{aligned} &(1 + 0.5i)^2 = 0.75 + i, \\[4pt] &(0.75 + i)^2 = -0.4375 + 1.5i \end{aligned}$$

A calculator does the rest. The last two columns are the size and the angle of the product.

| n | the product | size | angle |
| --- | --- | --- | --- |
| 1 | 1 + 2i | 2.2361 | 63.43° |
| 2 | 2i | 2.0000 | 90.00° |
| 4 | −0.4375 + 1.5i | 1.5625 | 106.26° |
| 10 | −0.4773 + 1.1191i | 1.2167 | 113.10° |
| 100 | −0.4243 + 0.9278i | 1.0202 | 114.58° |
| 1000 | −0.4170 + 0.9111i | 1.0020 | 114.59° |

The parts in the second column wander about. Size and angle do not. The size falls towards 1, and the angle settles at 114.59°. That angle is known to you from Stage 6: 114.59° is 2 radians.

So the rate 2i does not make the number larger. It turns it, by 2 radians.

### Step 2: One step under the microscope

Why does this happen? Look at a single factor, $$1 + \tfrac{2i}{n}$$. It is the arrow 1 with a short stroke of length $$\tfrac{2}{n}$$ at its tip, straight up, at a right angle.

{% include figure.html name="eul-step" caption="One factor. The stroke at the tip is at a right angle to the arrow. It turns the arrow by a small angle and makes it a very little longer." %}

By lesson 7.4, multiplying by this factor turns by its angle and stretches by its size.

- **The angle.** It has the tangent $$\tfrac{2}{n}$$. For a small angle in radians, the angle and its tangent are nearly the same. So one step turns by almost exactly $$\tfrac{2}{n}$$, and n steps turn by almost exactly 2.
- **The size.** By Pythagoras it is $$\sqrt{1 + \tfrac{4}{n^2}}$$. The stroke is at a right angle, so it adds hardly any length: the excess goes with the square of $$\tfrac{2}{n}$$. With n = 1000 one step stretches by 0.0002%, and a thousand steps stretch by 0.2%.

The turns are of the order $$\tfrac1n$$, there are n of them, and together they give a fixed angle. The stretches are of the order $$\tfrac{1}{n^2}$$, there are n of them as well, and together they give nothing.

{% include figure.html name="eul-steps" caption="The products for 2, 4 and 10 steps, with every step drawn. The path of short strokes winds round the origin. With more steps it comes closer to the arc of the circle, and its end comes closer to the angle of 2 radians on the circle." %}

This is a picture to keep. **A real rate pushes along the arrow, so the arrow grows. An imaginary rate pushes sideways, so the arrow turns.** A push that is sideways at every moment never changes the length.

{% include figure.html name="eul-two-laws" caption="The same law with two kinds of rate. Left: a real rate, the change points along the arrow. Right: an imaginary rate, the change is at a right angle to it." %}

### Step 3: Euler's formula

Nothing in Step 2 needed the number 2. For any angle θ, the product $$\left(1 + \tfrac{i\theta}{n}\right)^n$$ approaches the number with size 1 and argument θ. In lesson 7.3 you wrote that number in parts. It is $$\cos\theta + i\sin\theta$$. So

$$e^{i\theta} = \cos\theta + i\sin\theta$$

This is **Euler's formula**. Read it from left to right as a sentence: start at 1, let yourself be pushed sideways at the rate i for the time θ, and you are at the angle θ on the unit circle.

**The angle must be in radians.** The stroke in Step 2 has the length $$\tfrac{\theta}{n}$$, and the arrow turns by that length divided by the distance 1. An angle that is measured as a length on the unit circle is an angle in radians. In degrees the formula is false.

Now the drone. After ten seconds the place is multiplied by $$e^{2i}$$:

$$e^{2i} = \cos 2 + i\sin 2 = -0.4161 + 0.9093i$$

$$(30 + 40i)(-0.4161 + 0.9093i) = -48.9 + 10.6i$$

It is 48.9 m to the west and 10.6 m to the north of the tower. Its distance is $$\sqrt{48.9^2 + 10.6^2} = 50.0$$ m, as it must be.

The rate itself can be read without any calculation. $$0.2i$$ per second means 0.2 radians per second. One round is $$2\pi$$ radians, so it takes $$\tfrac{2\pi}{0.2} = 31.4$$ seconds. That fits a circle of $$2\pi \cdot 50 = 314$$ m at 10 m/s.

### Step 4: Meet the values you know

Four of the values need no calculator, because the angles are quarter turns.

| θ | 0 | $$\tfrac{\pi}{2}$$ | $$\pi$$ | $$\tfrac{3\pi}{2}$$ | $$2\pi$$ |
| --- | --- | --- | --- | --- | --- |
| $$e^{i\theta}$$ | 1 | i | −1 | −i | 1 |

The third one is famous. $$e^{i\pi} = -1$$ is often shown as a mystery, because it ties together e, i and π. After Step 3 it says something simple: half a turn takes 1 to −1. The number π is in it because half a turn is π radians. The number e is in it because the turn is made of many small steps, each in proportion to what is there.

{% include figure.html name="eul-landmarks" caption="Values of the exponential on the unit circle. The exponent is i times the angle in radians." %}

The angles of the two set squares are worth knowing too:

$$\begin{aligned} &e^{i\pi/6} = \frac{\sqrt3}{2} + \frac{i}{2}, \\[4pt] &e^{i\pi/4} = \frac{1 + i}{\sqrt2}, \\[4pt] &e^{i\pi/3} = \frac12 + \frac{\sqrt3}{2}\,i \end{aligned}$$

Two consequences will matter often.

**The size of $$e^{i\theta}$$ is always 1.** Even $$e^{1000i}$$ is on the unit circle. An imaginary exponent, however large, makes nothing large.

**Different exponents can give the same number.** After a full turn you are back: $$e^{i(\theta + 2\pi)} = e^{i\theta}$$. For real exponents this never happens. It means that you cannot always get the exponent back from the number. Example 2 shows what a scanner does about that.

### Step 5: Polar form in its shortest dress

Lesson 7.4 wrote a number with size r and angle θ as $$r(\cos\theta + i\sin\theta)$$, or for short $$r\,\angle\,\theta$$. Now there is a way to write it that also calculates:

$$z = r\,e^{i\theta}$$

This is the form you will meet in papers. For example, $$-1 + \sqrt3\,i$$ has the size 2 and the angle 120°, which is $$\tfrac{2\pi}{3}$$, so it is $$2e^{2\pi i/3}$$. And $$3 + 4i = 5\,e^{0.9273\,i}$$.

The rules of lesson 7.4 become the rules of exponents that you have used since Stage 1:

$$\begin{aligned} r_1e^{i\alpha} \cdot r_2e^{i\beta} &= r_1r_2\,e^{i(\alpha + \beta)} \\[4pt] \frac{r_1e^{i\alpha}}{r_2e^{i\beta}} &= \frac{r_1}{r_2}\,e^{i(\alpha - \beta)} \\[4pt] \left(r\,e^{i\alpha}\right)^n &= r^n\,e^{in\alpha} \end{aligned}$$

"Sizes multiply and angles add" and "the exponents add" are the same statement. That is the reason why the angle belongs in an exponent.

The conjugate is the mirror image, with the opposite angle:

$$\overline{r\,e^{i\theta}} = r\,e^{-i\theta}$$

So $$e^{-i\theta} = \cos\theta - i\sin\theta$$, and $$e^{i\theta}\,e^{-i\theta} = e^0 = 1$$. A turn and the turn back cancel.

**Which form for which job?** Use $$a + bi$$ to add and subtract. Use $$r\,e^{i\theta}$$ to multiply, divide, take powers, turn, and compare two angles. Many tasks need both, and going back and forth is no detour. It is the method.

### Step 6: A rate with two parts

What if the rate is a complex number like $$-0.3 + 2i$$? Then the push has a part along the arrow and a part sideways. The exponents still add, so the two effects come apart:

$$e^{(a + bi)t} = e^{at} \cdot e^{ibt}$$

The first factor is a real number and changes only the size. The second has the size 1 and only turns. **The real part of the rate grows or shrinks. The imaginary part turns.** Neither disturbs the other.

{% include figure.html name="eul-rates" caption="Paths of a number that starts at 1, for four rates. A positive real part leads outwards, a negative one inwards. The sign of the imaginary part gives the sense of turning." %}

Read the rate $$s = -0.3 + 2i$$ per second. The size is multiplied by $$e^{-0.3t}$$, so it halves every $$\tfrac{\ln 2}{0.3} = 2.31$$ seconds. The angle grows by 2 radians per second, so one round takes $$\tfrac{2\pi}{2} = 3.14$$ seconds. In one round the size shrinks to $$e^{-0.3 \cdot 3.14} = 0.39$$. The path is a spiral towards zero.

In lesson 7.3 an engineer judged the design of a lift by looking where some complex numbers lie. Numbers to the left of the vertical axis were good. Now you can see why. A negative real part is a rate of dying out. Lesson 7.9 explains why the swing of a lift, which only goes up and down, has such a number at all.

### Step 7: A second road to the same place

Lesson 4.2 built $$e^x$$ in layers: the start, the interest, the interest on the interest, and so on.

$$e^x = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \frac{x^4}{24} + \frac{x^5}{120} + \dots$$

Put $$x = i\theta$$. The powers of i run through 1, i, −1, −i, and each layer points a quarter turn further than the one before:

$$e^{i\theta} = 1 + i\theta - \frac{\theta^2}{2} - \frac{i\theta^3}{6} + \frac{\theta^4}{24} + \frac{i\theta^5}{120} - \dots$$

{% include figure.html name="eul-layers" caption="The layers for 1 radian, laid end to end. Each stroke is at a right angle to the one before, and the strokes shrink fast. The walk ends on the unit circle at the angle of 1 radian." %}

Every second stroke is horizontal, and the others are vertical. Collect the horizontal ones, and collect the vertical ones:

$$\begin{aligned} e^{i\theta} &= \left(1 - \frac{\theta^2}{2} + \frac{\theta^4}{24} - \dots\right) \\[4pt] &\quad {} + i\left(\theta - \frac{\theta^3}{6} + \frac{\theta^5}{120} - \dots\right) \end{aligned}$$

You have met the beginnings of both brackets. In [lesson 6.14](/math/trigonometry/small-angles/) they were the rules for small angles: $$\cos\theta \approx 1 - \tfrac{\theta^2}{2}$$ with an error of about $$\tfrac{\theta^4}{24}$$, and $$\sin\theta \approx \theta - \tfrac{\theta^3}{6}$$. The rules come out of the exponential, without any triangle.

For θ = 1 three horizontal strokes give $$1 - \tfrac12 + \tfrac{1}{24} = 0.5417$$, and the true cosine is 0.5403. Three vertical strokes give $$1 - \tfrac16 + \tfrac{1}{120} = 0.8417$$, and the true sine is 0.8415.

This road has a gap. It has to be shown that infinitely many layers can be added, and that they may be sorted into two heaps. Lesson 11.6 closes it. Until then, the small turns of Step 2 are the proof, and the layers are a second witness.

## Where the formula comes from

Step 2 argued with "almost exactly" and "hardly any". Here is the argument with walls on both sides. Take θ > 0. For a negative angle, everything is mirrored in the horizontal axis.

**The size goes to 1.** After n steps the size is $$\left(\sqrt{1 + \tfrac{\theta^2}{n^2}}\right)^n = \left(1 + \tfrac{\theta^2}{n^2}\right)^{n/2}$$. It is at least 1. Lesson 4.2 showed that $$1 + x \leq e^x$$ for every x. With $$x = \tfrac{\theta^2}{n^2}$$:

$$1 \;\leq\; \left(1 + \frac{\theta^2}{n^2}\right)^{n/2} \;\leq\; e^{\theta^2/(2n)}$$

The right side goes to $$e^0 = 1$$, so the size has nowhere else to go. For θ = 2 and n = 1000 the wall is $$e^{0.002} = 1.0020$$, and that is the value in the table.

**The angle goes to θ.** Let u be the angle of one step. In the small triangle, $$\tan u = \tfrac{\theta}{n}$$. The longest side is $$\sqrt{1 + \tfrac{\theta^2}{n^2}}$$, so $$\sin u = \tfrac{\theta}{n} \big/ \sqrt{1 + \tfrac{\theta^2}{n^2}}$$. Lesson 6.14 compared three areas and found $$\sin u < u < \tan u$$. Multiply by n:

$$\frac{\theta}{\sqrt{1 + \theta^2/n^2}} \;<\; n\,u \;<\; \theta$$

The left side goes to θ. So does the angle after n steps, because it is caught between the two.

Size 1 and angle θ: that is the number $$\cos\theta + i\sin\theta$$.

**The exponents do add.** This was used in Step 5, and it is the angle sum rule of lesson 6.8 in new clothes. By lesson 7.4 the product of $$\cos\alpha + i\sin\alpha$$ and $$\cos\beta + i\sin\beta$$ has the size 1 and the angle $$\alpha + \beta$$. So $$e^{i\alpha}e^{i\beta} = e^{i(\alpha + \beta)}$$.

**The order is obeyed at every moment.** Let the angle grow from θ to θ + ε, with a small ε. The change is

$$e^{i(\theta + \varepsilon)} - e^{i\theta} = e^{i\theta}\left(e^{i\varepsilon} - 1\right) \approx e^{i\theta} \cdot i\varepsilon$$

because $$\cos\varepsilon - 1$$ is only about $$-\tfrac{\varepsilon^2}{2}$$ and $$\sin\varepsilon$$ is about ε. So the change per unit of the angle is i times what is there. The drone obeys its autopilot not only at the start but all the way round.

**A rate with two parts.** The square of the size of $$1 + \tfrac{a + bi}{n}$$ is

$$\left(1 + \frac{a}{n}\right)^2 + \frac{b^2}{n^2} = 1 + \frac{2a + (a^2 + b^2)/n}{n}$$

After n steps the size is this number to the power $$\tfrac{n}{2}$$. The part $$\tfrac{a^2 + b^2}{n}$$ fades away as n grows. Lesson 4.2 spoke of a fixed rate, so put up two walls again. The number above the line is never below 2a, and from some n on it is below 2a + 0.001. So the size ends up between $$e^{2a/2} = e^a$$ and $$e^{a + 0.0005}$$. In place of 0.001 you may name any smaller number, so the size goes to $$e^a$$. The angle of one step has the tangent $$\tfrac{b/n}{1 + a/n}$$, and n times this tangent goes to b. For small angles the angle and its tangent agree better and better, as above, so n such angles go to b too. Together: $$e^{a + bi} = e^a\,e^{ib}$$.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw the arrow 1 and put a short stroke at a right angle at its tip. That is one step of $$e^{i\theta}$$: a small turn and no stretch worth speaking of. Many of them take you round the circle by θ, and the point at the angle θ has the parts $$\cos\theta$$ and $$\sin\theta$$. If you forget which part is the cosine, put θ = 0: the answer must be 1, so the cosine is the real part. If the rate also has a real part, the stroke leans, and the arrow grows or shrinks while it turns.
</div>

## Worked by hand

### Example 1: The falcon that does not fly straight

A peregrine falcon has spotted a pigeon on a field, 1200 m away. A falcon sees sharpest not straight ahead but about 40° to the side. It could fly straight and hold its head turned, but a turned head brakes hard at that speed. In 2000 Vance Tucker and his colleagues described another way in the Journal of Experimental Biology: keep the head straight, and fly so that the prey is always 40° to the side. Then the path is a curve. Leave out the height, and let the pigeon sit still.

**Asked.** (a) A formula for the path. (b) Where is the falcon when it is 50 m from the pigeon? (c) How much longer is this path than the straight one?

**Plan.** Put the pigeon at the origin and the falcon at 1200, to the east. Split the flight into a part towards the pigeon, which shrinks the arrow, and a part sideways, which turns it. Both are proportional to the distance, so the path is an exponential. The only number needed is its rate per radian of turning.

**Work.** (a) Between the flight direction and the direction to the pigeon there are always 40°. For every metre of flight the falcon comes $$\cos 40° = 0.766$$ m closer and moves $$\sin 40° = 0.643$$ m sideways.

{% include figure.html name="eul-falcon" caption="The falcon keeps the pigeon 40 degrees to the side. Each short piece of the path has a part towards the pigeon and a part at a right angle to that." %}

Let the arrow turn by a small angle ε. For that the falcon moves sideways by $$r\varepsilon$$, where r is the distance now. In the same time it comes closer by

$$\frac{r\varepsilon}{\tan 40°} = 1.1918\,r\varepsilon$$

So per radian the arrow shrinks at the rate 1.1918 and turns at the rate 1. The complex rate is $$-1.1918 + i$$, and the path is

$$z = 1200\,e^{(-1.1918 + i)\varphi}$$

where φ is the angle that the falcon has gone round the pigeon.

(b) The size is $$1200\,e^{-1.1918\varphi}$$. It is 50 when $$e^{1.1918\varphi} = 24$$, so

$$\varphi = \frac{\ln 24}{1.1918} = \frac{3.1781}{1.1918} = 2.6666$$

That is 152.8°. The falcon is at $$50\,e^{2.6666i} = -44.5 + 22.9i$$. It started to the east of the pigeon, and now it is on the other side, to the west and a little north.

(c) The distance has fallen by 1150 m, and each metre of flight brings 0.766 m. So the falcon has flown $$\tfrac{1150}{0.766} = 1501$$ m. That is 31% more than the straight way.

**Close.** Check one point of the curve. After one radian the distance should be $$1200\,e^{-1.1918} = 364$$ m, and the falcon has then flown $$\tfrac{1200 - 364}{0.766} = 1091$$ m. After one radian and the next, the distance is $$364 \cdot 0.3037 = 111$$ m. Equal turns, equal factors: that is an exponential. The detour of 31% pays off if the straight head saves more time than the longer way costs. That is what the authors proposed, and they observed wild falcons on curved paths that resemble this one.

### Example 2: Fat or water

An MRI scanner listens to the hydrogen in your body. From each spot it receives one complex number, an arrow that turns and fades. The scanner is tuned so that the arrow of water stands still. In a scanner of 1.5 tesla the arrow of fat falls behind by about 220 turns per second. If the magnetic field is a little too strong or too weak at some spot, everything there turns faster or slower.

For one spot the scanner has two readings, 3 ms apart:

$$A = 4 + 3i, \qquad B = -4.23 + 1.60i$$

**Asked.** (a) The size fades like $$e^{-t/T}$$. What is T? (b) How fast does the arrow turn? (c) Is it fat?

**Plan.** From A to B the arrow was multiplied by $$\tfrac{B}{A} = e^{(a + bi) \cdot 3}$$, with t in milliseconds. The size of the quotient gives a, and its angle gives b.

**Your move.** Work out $$\tfrac{B}{A}$$, its size and its angle in turns. Then ask what else the angle could be. Then open.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** With the conjugate of A, and $$\lvert A \rvert^2 = 25$$:

$$\begin{aligned} \frac{B}{A} &= \frac{(-4.23 + 1.60i)(4 - 3i)}{25} \\[4pt] &= \frac{-12.12 + 19.09i}{25} \\[4pt] &= -0.4848 + 0.7636i \end{aligned}$$

(a) The size is $$\sqrt{0.4848^2 + 0.7636^2} = 0.9045$$. So $$e^{-3/T} = 0.9045$$, and $$T = \tfrac{3}{-\ln 0.9045} = 29.9$$ ms.

(b) The number is in the upper left quarter. Its angle is $$180° - 57.6° = 122.4°$$, which is 0.340 of a turn. In 3 ms that would be $$\tfrac{0.340}{0.003} = 113$$ turns per second, forwards.

But the arrow can have made full turns that nobody saw. The true turn can be 0.340, or 1.340, or −0.660, or −1.660. Divided by 0.003 s:

| full turns added | −2 | −1 | 0 | 1 |
| --- | --- | --- | --- | --- |
| turns per second | −553 | −220 | 113 | 447 |

(c) So there are two stories. It is fat, at −220. Or it is water in a spot where the field is a little too strong, at 113. **The two readings cannot decide this.** No calculation with A and B can.

{% include figure.html name="eul-scanner" caption="Two ways from A to B. Forwards by 122.4 degrees, or backwards by 237.6 degrees. The readings show only the two ends." %}

A third reading can. One millisecond after A the scanner has $$C = 3.58 - 3.26i$$. Then

$$\frac{C}{A} = \frac{(3.58 - 3.26i)(4 - 3i)}{25} = 0.1816 - 0.9512i$$

Its angle is −79.2°, which is −0.220 of a turn in 1 ms, or −220 turns per second. The other story would have predicted $$0.113 \cdot 360° = 41°$$. So the rate is −220, exactly that of fat in a correct field. (Water could show the same rate only in a spot where the field is off by 220 turns per second. That is rare, and the neighbouring spots would give it away.) It is fat.

**Close.** Strictly, C also leaves full turns open. But one more turn in 1 ms would mean 1000 turns per second more or less, and no tissue in a scanner is that far off. The gap between two readings decides how much stays open: a short gap leaves few stories, and a long gap measures the rate more finely. Scanners use both. As a check on the sizes, $$\left\lvert \tfrac{C}{A} \right\rvert = 0.968$$, and $$e^{-1/29.9} = 0.967$$.

</details>

### Example 3: Off the usual path. The coat that lets the light in

The glass in front of a solar panel sends 4.3% of the light back. To save some of it, makers put a very thin coat of porous quartz on the glass. Now the light is reflected twice, at the front of the coat and at the glass behind it. The coat is chosen so that both reflections are equally strong: each has 0.104 of the size of the incoming wave.

The second reflection has travelled through the coat and back, which counts as a detour of 270.6 nm. The arrow of a light wave makes one full turn per wavelength λ. So the second arrow is turned against the first by $$\delta = \tfrac{2\pi \cdot 270.6}{\lambda}$$, and the total is

$$R = 0.104\left(1 + e^{i\delta}\right)$$

The share of the light that comes back is $$\lvert R \rvert^2$$. (Lesson 7.9 explains the square.)

**Asked.** What share comes back for violet light (400 nm), green light (541.2 nm) and red light (700 nm)?

Try it for ten minutes before you open the rest.

<details class="check" markdown="1">
<summary>The rest of the example</summary>

**The wrong turn.** The number 1 is $$e^{i \cdot 0}$$. Exponents add, so $$1 + e^{i\delta} = e^{i(0 + \delta)} = e^{i\delta}$$, and that has the size 1. So $$\lvert R \rvert^2 = 0.104^2 = 1.1\%$$ for every colour.

**How to notice.** Test the claim where you know the answer. For δ = 0 both arrows point the same way, and their sum is 2. The claim says 1. The rule $$e^{i\alpha}e^{i\beta} = e^{i(\alpha + \beta)}$$ is about a **product**. There is no such rule for a sum. A second warning: the result is the same for all colours, but coated glass shimmers in colour.

**The way out.** Two arrows of equal size have a sum that lies exactly in the middle between them, at the angle $$\tfrac{\delta}{2}$$. So take the middle angle out as a factor:

$$1 + e^{i\delta} = e^{i\delta/2}\left(e^{-i\delta/2} + e^{i\delta/2}\right)$$

In the bracket stand a number and its mirror image. The imaginary parts cancel, and what is left is twice the real part, $$2\cos\tfrac{\delta}{2}$$. So

$$1 + e^{i\delta} = 2\cos\frac{\delta}{2} \cdot e^{i\delta/2}$$

{% include figure.html name="eul-middle" caption="Two arrows of size 1 and their sum. The sum lies in the middle, and its length is twice the cosine of half the angle between them." %}

The factor $$e^{i\delta/2}$$ has the size 1, so

$$\lvert R \rvert^2 = 4 \cdot 0.104^2 \cdot \cos^2\frac{\delta}{2} = 0.0433\,\cos^2\frac{\delta}{2}$$

| colour | λ in nm | $$\tfrac{\delta}{2}$$ | $$\cos\tfrac{\delta}{2}$$ | share sent back |
| --- | --- | --- | --- | --- |
| violet | 400 | 2.1253 | −0.5265 | 1.20% |
| green | 541.2 | 1.5708 | 0 | 0 |
| red | 700 | 1.2144 | 0.3489 | 0.53% |

**Close.** For green light the detour is exactly half a wavelength. The second arrow is a half turn behind, $$e^{i\pi} = -1$$, and the two reflections cancel. The light is not lost. It goes into the panel. At all three colours the panel gets at least 3% of the light more than behind bare glass. The remaining violet and red together look purple, and you can see that shimmer on the lens of almost any camera.

Check red without the trick: $$1 + e^{2.4289i} = 1 - 0.7566 + 0.6539i$$, with the size $$\sqrt{0.2434^2 + 0.6539^2} = 0.698$$, and $$2 \cdot 0.3489 = 0.698$$. **When you add two exponentials of the same size, take out the middle.** You will need this move in lesson 7.7 and in many papers.

</details>

## What people get wrong

1. **Degrees in the exponent.** A turn by 60° is $$e^{i\pi/3}$$. The number $$e^{60i}$$ is a turn by 60 radians, which is nine full turns and 197.7° more. *How to notice:* look for π, or for an angle below about 6.3. A large plain number in the exponent of a turn is suspicious.

2. **Looking for the size in the imaginary part.** $$e^{2i}$$ is not near $$e^2 = 7.39$$. Its size is 1. The size of $$e^{a + bi}$$ is $$e^a$$, and b has no say in it. *How to notice:* cover the imaginary part of the exponent. What is left gives the size.

3. **Using the rule for products on a sum.** $$e^{i\alpha} + e^{i\beta}$$ is not $$e^{i(\alpha + \beta)}$$. *How to notice:* put both angles to zero. The sum must be 2.

4. **Dropping the exponential on both sides.** From $$e^{i\alpha} = e^{i\beta}$$ it does not follow that α = β. The angles can differ by full turns. *How to notice:* ask if you need a place or a history. A place needs only the angle up to full turns. A speed needs the full turns too.

5. **Doing only half of a power.** $$\left(3e^{0.5i}\right)^2$$ is $$9e^{i}$$. Common slips are $$3e^{i}$$, where the size was forgotten, and $$9e^{0.25i}$$, where the angle was squared. *How to notice:* say the rule for the size and the rule for the angle separately. The size is multiplied by itself. The angle is added to itself.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. All angles in exponents are in radians.

### Warm-up

**1.** Write each number in the form a + bi. (a) $$e^{i\pi/2}$$. (b) $$2e^{i\pi/3}$$. (c) $$\sqrt2\,e^{-i\pi/4}$$. (d) $$3e^{i\pi}$$. (e) $$e^{4\pi i}$$. (f) $$e^{1 + i\pi/2}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Go to the angle on the unit circle, read off the two parts, and multiply by the size.

(a) A quarter turn: i.

(b) $$2\left(\tfrac12 + \tfrac{\sqrt3}{2}i\right) = 1 + \sqrt3\,i$$.

(c) An eighth of a turn clockwise: $$\sqrt2 \cdot \tfrac{1 - i}{\sqrt2} = 1 - i$$.

(d) Half a turn: −3.

(e) Two full turns: 1.

(f) The exponent has two parts. The real part gives the size: $$e^1 \cdot e^{i\pi/2} = e\,i = 2.718i$$.

**Check.** The sizes must be 1, 2, √2, 3, 1 and e. For (b): $$\sqrt{1 + 3} = 2$$. For (c): $$\sqrt{1 + 1} = \sqrt2$$.

**Answer:** (a) i; (b) 1 + √3 i; (c) 1 − i; (d) −3; (e) 1; (f) 2.718i

</details>

**2.** Write each number in the form $$r\,e^{i\theta}$$ with θ between −π and π. (a) $$1 + i$$. (b) −5. (c) $$-2i$$. (d) $$-\sqrt3 + i$$. (e) $$3 - 4i$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Size by Pythagoras, angle from a sketch, as in lesson 7.3.

(a) Size √2, halfway between right and up: $$\sqrt2\,e^{i\pi/4}$$.

(b) Size 5, pointing left: $$5\,e^{i\pi}$$. The size is never negative. The minus sign has moved into the angle.

(c) Size 2, pointing down: $$2\,e^{-i\pi/2}$$.

(d) Size $$\sqrt{3 + 1} = 2$$. The arrow is in the upper left quarter, and its small angle with the horizontal axis has the tangent $$\tfrac{1}{\sqrt3}$$, so it is $$\tfrac{\pi}{6}$$. The argument is $$\pi - \tfrac{\pi}{6} = \tfrac{5\pi}{6}$$: $$2\,e^{5\pi i/6}$$.

(e) Size 5, in the lower right quarter. $$\arctan\tfrac43 = 0.9273$$, so $$5\,e^{-0.9273i}$$.

**Check.** For (d), go back: $$2\cos\tfrac{5\pi}{6} = -\sqrt3$$ and $$2\sin\tfrac{5\pi}{6} = 1$$.

**Answer:** (a) √2 at π/4; (b) 5 at π; (c) 2 at −π/2; (d) 2 at 5π/6; (e) 5 at −0.9273

</details>

**3.** Calculate with exponentials, and give the result in the form $$r\,e^{i\theta}$$ or as a plain number. (a) $$2e^{0.4i} \cdot 3e^{0.9i}$$. (b) $$6e^{2i} \div 4e^{-i}$$. (c) $$(1 + i)^6$$. (d) $$\left\lvert 5e^{3i} \right\rvert$$. (e) The conjugate of $$2e^{0.7i}$$. (f) $$e^{0.3i} \cdot e^{-0.3i}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2 \cdot 3 = 6$$ and $$0.4 + 0.9 = 1.3$$: $$6e^{1.3i}$$.

(b) $$\tfrac64 = 1.5$$ and $$2 - (-1) = 3$$: $$1.5e^{3i}$$.

(c) First into polar form: $$1 + i = \sqrt2\,e^{i\pi/4}$$. The sixth power has the size $$(\sqrt2)^6 = 8$$ and the angle $$\tfrac{6\pi}{4} = \tfrac{3\pi}{2}$$. That points down: $$-8i$$.

(d) The factor $$e^{3i}$$ has the size 1, so the size is 5.

(e) The mirror image has the opposite angle: $$2e^{-0.7i}$$.

(f) $$e^0 = 1$$. A turn and the turn back.

**Check.** For (c), multiply out: $$(1 + i)^2 = 2i$$, and $$(2i)^3 = 8i^3 = -8i$$.

**Answer:** (a) 6 at 1.3; (b) 1.5 at 3; (c) −8i; (d) 5; (e) 2 at −0.7; (f) 1

</details>

**4.** Half a turn in four steps. (a) Work out $$\left(1 + \tfrac{i\pi}{4}\right)^4$$ by squaring twice. (b) The number should be near $$e^{i\pi} = -1$$. How large are its size and its angle in degrees? (c) From which n on is the size of $$\left(1 + \tfrac{i\pi}{n}\right)^n$$ wrong by less than 1%? Use the wall $$e^{\theta^2/(2n)}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With $$\tfrac{\pi}{4} = 0.7854$$:

$$\begin{aligned} (1 + 0.7854i)^2 &= 1 - 0.61685 + 1.5708i \\[4pt] &= 0.38315 + 1.5708i \end{aligned}$$

$$\begin{aligned} (0.38315 + 1.5708i)^2 &= 0.1468 - 2.4674 + 1.2037i \\[4pt] &= -2.3206 + 1.2037i \end{aligned}$$

(b) The size is $$\sqrt{2.3206^2 + 1.2037^2} = 2.614$$. The angle is $$180° - \arctan\tfrac{1.2037}{2.3206} = 180° - 27.4° = 152.6°$$. It should be 1 and 180°. Four steps are far too few.

(c) The size is at most $$e^{\pi^2/(2n)}$$, and this is below 1.01 if $$\tfrac{\pi^2}{2n} < \ln 1.01 = 0.0099503$$. So $$n > \tfrac{9.8696}{0.0199007} = 495.9$$, and n = 496 is enough.

**Check.** For (b) without squaring: each step has the size $$\sqrt{1 + 0.61685} = 1.27155$$ and the angle 38.15°. Four steps give $$1.27155^4 = 2.614$$ and 152.6°.

**Answer:** (a) −2.321 + 1.204i; (b) size 2.614, angle 152.6°; (c) n = 496

</details>

**5.** A number z follows $$z(t) = 2e^{st}$$, with t in seconds. For each rate, say if z grows or shrinks, in which direction it turns, how long one round takes, and after what time the size has halved or doubled. (a) $$s = -0.5 + 3i$$. (b) $$s = 4i$$. (c) $$s = 0.1 - 2i$$. (d) $$s = -0.7$$.

<details class="check" markdown="1">
<summary>Solution</summary>

The real part answers "how fast does the size change", the imaginary part "how fast does it turn".

(a) It shrinks and halves every $$\tfrac{\ln 2}{0.5} = 1.39$$ s. It turns counter-clockwise, one round in $$\tfrac{2\pi}{3} = 2.09$$ s.

(b) The size stays at 2. It turns counter-clockwise, one round in $$\tfrac{2\pi}{4} = 1.57$$ s.

(c) It grows and doubles every $$\tfrac{\ln 2}{0.1} = 6.93$$ s. It turns clockwise, one round in $$\tfrac{2\pi}{2} = 3.14$$ s.

(d) It shrinks and halves every $$\tfrac{\ln 2}{0.7} = 0.99$$ s. It does not turn. It slides along the real axis from 2 towards 0.

The start value 2 plays no part in any of these times.

**Check.** For (a), after one round the size should be $$2e^{-0.5 \cdot 2.09} = 0.70$$. In 2.09 s there are $$\tfrac{2.09}{1.39} = 1.5$$ halvings, and $$2 \cdot 0.5^{1.5} = 0.71$$.

**Answer:** (a) halves every 1.39 s, round 2.09 s counter-clockwise; (b) constant, round 1.57 s counter-clockwise; (c) doubles every 6.93 s, round 3.14 s clockwise; (d) halves every 0.99 s, no turning

</details>

### In the wild

**6.** Is the slope moving? A radar satellite passes over a volcano, and twelve days later it passes over it again. For every patch of ground it stores a complex number. The angle of that number turns by a full turn for every 2.77 cm by which the ground has come closer to the satellite, counter-clockwise. The air above the volcano has changed too, and it turns all numbers of the region by the same unknown angle.

| patch | first pass | second pass |
| --- | --- | --- |
| slope | 40 + 9i | −24 + 33i |
| old rock, which does not move | 52 + 39i | 33 + 56i |

(a) By what angle did each number turn? (b) What part of the turn of the slope is due to the ground? (c) How much closer has the slope come? Give all possible answers between −5 cm and 5 cm. (d) A GPS station on the slope says: 3.4 cm closer, give or take 0.3 cm. What is the best value now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) To get from the first number to the second, multiply the second by the conjugate of the first. The angles subtract, and the size does not matter here.

$$\begin{aligned} &(-24 + 33i)(40 - 9i) = -663 + 1536i, \\[4pt] &\text{angle } 113.35° \end{aligned}$$

$$\begin{aligned} &(33 + 56i)(52 - 39i) = 3900 + 1625i, \\[4pt] &\text{angle } 22.62° \end{aligned}$$

(b) The rock has not moved, so its 22.62° come from the air. The slope has the same air above it. What is left is $$113.35° - 22.62° = 90.73°$$.

(c) That is $$\tfrac{90.73}{360} = 0.2520$$ of a turn, or $$0.2520 \cdot 2.77 = 0.70$$ cm. But full turns leave no trace. The ground could have come closer by $$0.70 + 2.77k$$ cm for any whole number k: −4.84, −2.07, 0.70 or 3.47 cm.

(d) Only 3.47 lies between 3.1 and 3.7. So the best value is 3.47 cm. GPS chose the full turn, and the radar supplied the fine part. Neither could do it alone.

**Check.** 3.47 cm is $$\tfrac{3.47}{2.77} = 1.253$$ turns: one full turn and 91°.

**Answer:** (a) 113.35° and 22.62°; (b) 90.73°; (c) −4.84, −2.07, 0.70 or 3.47 cm; (d) 3.47 cm

</details>

**7.** The jammed rudder. A motor boat drives north at 5 m/s. Its rudder jams, and from now on its heading turns by 2.5° per second to the left. Put the boat at the origin at that moment, with east as the real direction.

(a) The boat drives a circle. How large is its radius, and where is its centre? (b) Write the place of the boat after t seconds with an exponential. (c) Where is it after 40 s? (d) A harbour wall runs from north to south, 220 m to the west. Does the boat hit it, and if so, when?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2.5° = 0.04363$$ radians. In one second the boat moves 5 m along the circle, and that is an arc of 0.04363 radians. So the radius is $$\tfrac{5}{0.04363} = 114.6$$ m. The boat turns to the left, so the centre is on its left, to the west: at −114.6.

(b) Seen from the centre, the boat starts at +114.6, and its arrow turns at 0.04363 radians per second. As in lesson 7.4: subtract the centre, turn, add the centre.

$$\begin{aligned} z(t) &= -114.6 + 114.6\,e^{0.04363it} \\[4pt] &= 114.6\left(e^{0.04363it} - 1\right) \end{aligned}$$

(c) After 40 s the angle is 100°. $$e^{i\theta} = \cos 100° + i\sin 100° = -0.1736 + 0.9848i$$, so $$z = 114.6\,(-1.1736 + 0.9848i) = -134.5 + 112.9i$$. The boat is 134.5 m to the west and 112.9 m to the north.

{% include figure.html name="eul-boat" caption="The path of the boat with the jammed rudder, the centre of the circle, and the harbour wall." %}

(d) The real part must be −220: $$114.6\,(\cos\theta - 1) = -220$$, so $$\cos\theta = 1 - \tfrac{220}{114.6} = -0.920$$ and $$\theta = 156.9°$$. At 2.5° per second that takes 62.8 s. It hits the wall. If the wall were more than $$2 \cdot 114.6 = 229.2$$ m away, the boat would miss it.

**Check.** For small t the formula must give the drive to the north. $$e^{i\varepsilon} - 1 \approx i\varepsilon$$, so after one second $$z \approx 114.6 \cdot 0.04363i = 5i$$. That is 5 m to the north.

**Answer:** (a) 114.6 m, centre 114.6 m to the west; (b) z = 114.6 ($$e^{0.04363 i t}$$ − 1); (c) −134.5 + 112.9i; (d) yes, after 62.8 s

</details>

**8.** Into the storm. Near the sea, the air of a hurricane does not blow in circles. It also flows inwards. Zhang and Uhlhorn (Monthly Weather Review, 2012) measured 18 hurricanes with about 1,600 falling probes: on average the wind points 22.6° further inwards than the direction of the circle. Take this angle as constant. The storm is on the northern half of the Earth, so it turns counter-clockwise.

(a) Find the complex rate per radian of turning. (b) A parcel of air starts 200 km from the centre. How many turns does it make until it is 40 km from the centre? (c) How long is its path? (d) On a satellite picture a band of rain goes from 300 km to 60 km while it winds round by 270°. At what angle does it lean inwards?

<details class="check" markdown="1">
<summary>Solution</summary>

This is the falcon again, but look where the angle is measured. The falcon's 40° was between the path and the line to the prey. Here 22.6° is between the path and the circle.

(a) For a small angle ε the parcel moves by rε along the circle, and inwards by $$r\varepsilon\tan 22.6° = 0.4163\,r\varepsilon$$. The rate is $$-0.4163 + i$$.

(b) The size must fall to a fifth: $$e^{-0.4163\varphi} = \tfrac{1}{5}$$, so $$\varphi = \tfrac{\ln 5}{0.4163} = \tfrac{1.6094}{0.4163} = 3.866$$. That is $$\tfrac{3.866}{2\pi} = 0.615$$ of a turn.

(c) Each kilometre of the path brings $$\sin 22.6° = 0.3843$$ km towards the centre. The parcel has to come closer by 160 km, so its path is $$\tfrac{160}{0.3843} = 416$$ km long.

(d) 270° is 4.7124 radians, and the size falls again to a fifth. So $$\tan\beta = \tfrac{1.6094}{4.7124} = 0.3415$$ and $$\beta = 18.9°$$.

{% include figure.html name="eul-storm" caption="The path of the air from 200 km to 40 km. At every point it leans inwards by the same angle against the circle." %}

**Check.** If you use the cotangent in (a), as for the falcon, you get the rate −2.40, and the air would fall almost straight into the centre. A wind that leans only 22.6° inwards must turn much more than it approaches.

**Answer:** (a) −0.4163 + i; (b) 0.615 turns; (c) 416 km; (d) 18.9°

</details>

**9.** Two rulers for one rate. A Wi-Fi receiver and its router never have exactly the same clock. As a result, every number the receiver measures turns at a steady rate of f turns per second, which it does not know. So each message begins with patterns that repeat. The receiver compares a pattern with its repetition and gets the turn between them.

- The short pattern repeats after 0.8 µs. The measured turn is 0.95 radians, give or take 0.05.
- The long pattern repeats after 3.2 µs. The measured turn is −2.664 radians, give or take 0.05.

(a) What f does the short pattern give, and how uncertain is it? (b) Which values of f does the long pattern allow, and how uncertain is each? (c) Find f. (d) By what factor must a number that comes 4 µs after the start be multiplied, to take the turn out?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f turns per second make $$2\pi f \cdot 0.8 \cdot 10^{-6}$$ radians. So $$f = \tfrac{0.95}{5.027 \cdot 10^{-6}} = 189{,}000$$ per second, or 189 kHz. The uncertainty of 0.05 radians means 10 kHz.

(b) Now the divisor is $$2\pi \cdot 3.2 \cdot 10^{-6} = 20.11 \cdot 10^{-6}$$, and full turns may be hidden:

$$f = \frac{-2.664 + 2\pi k}{20.11 \cdot 10^{-6}}$$

This gives −445, −132, 180 or 493 kHz for k = −1, 0, 1, 2. The steps are 312.5 kHz. Each value is uncertain by only 2.5 kHz, a quarter of the uncertainty in (a), because the time is four times as long.

(c) The short pattern allows 179 to 199 kHz. Only 180 kHz is in this range. So f = 180 kHz, give or take 2.5.

(d) In 4 µs the numbers have turned by $$2\pi \cdot 180{,}000 \cdot 4 \cdot 10^{-6} = 4.524$$ radians. The factor that turns back is $$e^{-4.524i}$$.

**Check.** 180 kHz over 0.8 µs would give $$2\pi \cdot 0.144 = 0.905$$ radians. The measured value was 0.95 ± 0.05. That fits.

**Answer:** (a) 189 kHz ± 10 kHz; (b) −445, −132, 180, 493 kHz, each ± 2.5 kHz; (c) 180 kHz; (d) $$e^{-4.524i}$$

</details>

**10.** Find the mistake. After a loudspeaker is switched off, its cone goes on swinging for a moment. An engineer describes the swing by the turning arrow $$z(t) = 4e^{(-30 + 400i)t}$$, in millimetres, with t in seconds. A colleague wants to know how large the swing still is after 0.05 s. He writes:

> The size of the rate is $$\sqrt{30^2 + 400^2} = 401.1$$. Times 0.05 that is 20.06. The swing dies out, so the exponent must be negative: $$4e^{-20.06} = 0.000000008$$ mm. The cone is still.

Find the mistake, say how he could have noticed it, and give the right value.

<details class="check" markdown="1">
<summary>Solution</summary>

He took the size of the **exponent**. But the size of $$e^{a + bi}$$ is $$e^a$$. The two parts of the rate do different work, and mixing them by Pythagoras destroys exactly that difference. The 400 only says how fast the arrow turns.

The right size is $$4e^{-30 \cdot 0.05} = 4e^{-1.5} = 0.893$$ mm. The cone still moves by almost a millimetre, and it has made $$\tfrac{400 \cdot 0.05}{2\pi} = 3.2$$ swings. That can be heard as a dull boom.

He had two warnings. First, he had to put in a minus sign by hand, because his number for the rate had lost its sign. A size cannot tell growing from shrinking. Second, take the test case of the rate $$400i$$: a swing without any loss. His method would let it die out in the same time, although nothing slows it down.

**Check.** The time constant is $$\tfrac{1}{30} = 0.033$$ s. After 0.05 s one and a half time constants have passed, so the size should be between $$\tfrac1e$$ and $$\tfrac{1}{e^2}$$ of the start, between 1.47 and 0.54 mm.

**Answer:** He took the size of the exponent. The size is set by the real part alone: 0.893 mm.

</details>

### Stretch

**11.** A step that keeps the distance. A program moves the drone from the beginning of this lesson in small steps. The plain step, $$z_{\text{new}} = z + i\varepsilon z$$, pushes the drone outwards, because it uses the direction at the start of the step for the whole step. A fairer step uses the mean of the old and the new place:

$$z_{\text{new}} = z + i\varepsilon \cdot \frac{z + z_{\text{new}}}{2}$$

(a) Solve for $$z_{\text{new}}$$. (b) Show that the size stays exactly the same, for every ε. (c) By what angle does one step turn? (d) For one round the program takes 63 steps with ε = 0.1. Compare both methods: how wrong is the distance at the end, and how wrong is the angle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Collect the new place on the left: $$z_{\text{new}}\left(1 - \tfrac{i\varepsilon}{2}\right) = z\left(1 + \tfrac{i\varepsilon}{2}\right)$$, so

$$z_{\text{new}} = \frac{1 + i\varepsilon/2}{1 - i\varepsilon/2}\;z$$

(b) The denominator is the conjugate of the numerator. A number and its conjugate have the same size, so the size of the quotient is exactly 1.

(c) The numerator has the angle $$\arctan\tfrac{\varepsilon}{2}$$, the denominator has the opposite angle, and in a quotient the angles subtract. The step turns by $$2\arctan\tfrac{\varepsilon}{2}$$. This is a little less than ε.

{% include figure.html name="eul-fairstep" caption="The factor of the fair step as a quotient of two mirror images. Its size is 1, whatever the length of the stroke." %}

(d) The true angle after 63 steps is 6.3 radians.

- Plain step: the size of a step is $$\sqrt{1.01}$$, so the distance grows by the factor $$1.01^{31.5} = 1.368$$. The angle is $$63\arctan 0.1 = 6.2791$$, too small by 0.0209 radians, or 1.2°.
- Fair step: the distance is exactly right. The angle is $$63 \cdot 2\arctan 0.05 = 6.2948$$, too small by 0.0052 radians, or 0.3°.

So the drone of the plain program ends 68 m from the tower in place of 50. The fair one is on the circle, and a quarter of a metre late.

**Check.** For the angle, $$\arctan x \approx x - \tfrac{x^3}{3}$$: the plain step loses $$\tfrac{\varepsilon^3}{3}$$, the fair step loses $$2 \cdot \tfrac{(\varepsilon/2)^3}{3} = \tfrac{\varepsilon^3}{12}$$. That is a quarter as much, and $$\tfrac{0.0209}{4} = 0.0052$$.

This step has a name in books on simulation (the trapezoid rule, or Crank and Nicolson's method). Its inventors wanted it for the flow of heat, because it does not blow up even with large steps. Where something turns or swings, as in a wave, it is chosen for exactly the property in (b).

**Answer:** (a) $$z_{\text{new}} = z\,(1 + i\varepsilon/2)/(1 - i\varepsilon/2)$$; (b) numerator and denominator are conjugates; (c) 2 arctan(ε/2); (d) plain: factor 1.368 and 1.2° behind; fair: factor 1 and 0.3° behind

</details>

**12.** One, none or many. Find all complex numbers z with (a) $$e^z = 1$$, (b) $$e^z = -2$$, (c) $$e^z = 0$$, (d) $$e^z = 3 + 4i$$. (e) What could $$i^i$$ mean? Write the base as an exponential, and find a value. Is it the only one?

<details class="check" markdown="1">
<summary>Solution</summary>

Write $$z = a + bi$$. Then $$e^z = e^a \cdot e^{ib}$$ has the size $$e^a$$ and the angle b. So match the size, and then match the angle up to full turns.

(a) Size 1 means a = 0. Angle 0 means b = 2πk. So $$z = 2\pi k\,i$$ for every whole number k.

(b) Size 2 means $$a = \ln 2 = 0.6931$$. Angle π means $$b = \pi + 2\pi k$$. So $$z = 0.6931 + (\pi + 2\pi k)\,i$$. For real exponents $$e^z = -2$$ has no solution. Here it has infinitely many.

(c) The size $$e^a$$ is never 0. There is no solution, not even a complex one.

(d) Size 5 and angle 0.9273: $$z = 1.6094 + (0.9273 + 2\pi k)\,i$$.

(e) $$i = e^{i\pi/2}$$, so $$i^i = e^{i \cdot i\pi/2} = e^{-\pi/2} = 0.2079$$. It is a real number. But i is also $$e^{i(\pi/2 + 2\pi k)}$$, and then $$i^i = e^{-\pi/2 - 2\pi k}$$. For k = 1 that is 0.00039, and for k = −1 it is 111.3. So $$i^i$$ has infinitely many values, and all of them are real. Whoever writes $$i^i = 0.2079$$ has chosen the angle between −π and π, usually without saying so.

**Check.** For (d) with k = 0: $$e^{1.6094} = 5$$, and $$5(\cos 0.9273 + i\sin 0.9273) = 3 + 4i$$.

**Answer:** (a) 2πk i; (b) 0.6931 + (π + 2πk) i; (c) none; (d) 1.6094 + (0.9273 + 2πk) i; (e) 0.2079, one of infinitely many real values

</details>

**13.** Only one function can do it. Suppose a function E gives a complex number for every real t, and three things hold: $$E(s + t) = E(s)\,E(t)$$ always, the size of E(t) is always 1, and for small t the value E(t) differs from $$1 + it$$ by at most $$t^2$$. Prove that E(t) must be $$e^{it}$$.

(a) Show that $$\lvert a^n - b^n \rvert \leq n\,\lvert a - b \rvert$$ if $$\lvert a \rvert = \lvert b \rvert = 1$$. (b) Cut t into n parts and use (a).

<details class="check" markdown="1">
<summary>Solution</summary>

**The plan in words.** Two functions that agree almost exactly for tiny steps, and that are both built up from tiny steps, must agree everywhere. Part (a) says how much n small differences can add up to.

(a) From Stage 5 you know the factoring

$$a^n - b^n = (a - b)\left(a^{n-1} + a^{n-2}b + \dots + b^{n-1}\right)$$

The bracket has n terms. Each is a product of numbers of size 1, so each has the size 1. By the triangle inequality of lesson 7.3 the bracket has at most the size n. That gives the claim.

(b) By the first property, $$E(t) = E\!\left(\tfrac{t}{n}\right)^n$$. The exponential has the same three properties, so $$e^{it} = \left(e^{it/n}\right)^n$$. With (a):

$$\left\lvert E(t) - e^{it} \right\rvert \leq n \cdot \left\lvert E\!\left(\tfrac{t}{n}\right) - e^{it/n} \right\rvert$$

For large n the step $$\tfrac{t}{n}$$ is small. Then both values differ from $$1 + \tfrac{it}{n}$$ by at most $$\tfrac{t^2}{n^2}$$, so they differ from each other by at most twice that:

$$\left\lvert E(t) - e^{it} \right\rvert \leq n \cdot \frac{2t^2}{n^2} = \frac{2t^2}{n}$$

This holds for every large n. The left side does not depend on n, and the right side can be made as small as you like. So the left side is 0, and $$E(t) = e^{it}$$.

It remains to see that $$e^{it}$$ has the third property. Its difference from $$1 + it$$ has the parts $$\cos t - 1$$ and $$\sin t - t$$. By lesson 6.14 they are at most $$\tfrac{t^2}{2}$$ and $$\tfrac{\lvert t \rvert^3}{6}$$ in size, and for small t both together are below $$t^2$$.

**Check.** Where would the proof break if the third property were left out? $$E(t) = e^{5it}$$ has the first two. It turns at another speed. So the third property is what fixes the speed at one radian per unit of t.

**Answer:** The difference is at most 2t²/n for every large n, so it is 0.

</details>

## In a paper

A. Rahimi and B. Recht, "Random Features for Large-Scale Kernel Machines", Advances in Neural Information Processing Systems 20, 2007.

Many programs that learn from examples judge a new case by its similarity to the known ones: this patient is like those, this photo is like that. For two measurements x and y, a common measure is

$$k(x - y) = e^{-(x - y)^2/2}$$

It is 1 when they are equal, and it falls to 0 as they move apart. The trouble is the work. With half a million known cases, every new case needs half a million similarities. The authors ask if each case can be turned into a short list of numbers once, so that the similarities come out of the lists.

Their answer starts with Euler's formula. They define, for a rate ω and a measurement x,

$$\zeta_\omega(x) = e^{j\omega' x}$$

and then comes their equation (2), which is, written for a single measurement,

$$k(x - y) = E_\omega\!\left[\zeta_\omega(x)\,\zeta_\omega(y)^*\right]$$

Translate the signs first. The letter j is our i, as in all of electrical engineering. The star is the conjugate. The letter ω is a rate (the paper's small stroke matters only for lists of several measurements), and $$E_\omega$$ means: draw ω at random many times, and take the average. The paper writes the same average also as an integral, the subject of Stage 10. The caption of its first figure says in plain words what the exponential does. It takes the line of all values and

> wraps this line onto the unit circle

That is the picture of this lesson. The value x says how far you walk, ω says how fast you turn, and $$e^{i\omega x}$$ is where you stand on the circle.

{% include figure.html name="eul-wrap" caption="Two measurements, 1.0 and 1.5, on the line and wrapped onto the circle with a slow and a fast rate. The angle between the two arrows is the rate times their distance." %}

**Do the product by hand.** The conjugate turns back, so

$$e^{i\omega x} \cdot e^{-i\omega y} = e^{i\omega(x - y)}$$

Only the difference is left. If both measurements are shifted by the same amount, nothing changes. It is the same move that took the air out of the radar picture in Problem 6.

Next, the paper says that this exponential "may be replaced with" $$\cos\omega(x - y)$$. Why? The random rates are negative as often as positive, and for a pair ω and −ω the middle trick of Example 3 gives

$$\frac{e^{i\omega\Delta} + e^{-i\omega\Delta}}{2} = \cos\omega\Delta$$

**Try it with four rates.** Take ω = ±0.32 and ±1.15, which stand for the four quarters of the bell curve from which the paper draws. For the difference Δ, the average is $$\tfrac12(\cos 0.32\Delta + \cos 1.15\Delta)$$.

| Δ | true similarity | average of four turns |
| --- | --- | --- |
| 0.5 | 0.882 | 0.913 |
| 1 | 0.607 | 0.679 |
| 2 | 0.135 | 0.068 |
| 3 | 0.011 | −0.190 |

For near neighbours the average is already useful. For distant ones it is poor. All the arrows start together at Δ = 0. To cancel at a large distance they must point in all directions, and for that four are too few.

**Read the claim closely.** How many rates are enough? The paper says: for a fixed pair of points and D random rates, the chance that the average misses the true value by ε or more is at most $$2e^{-D\varepsilon^2/2}$$. Solve for D, as you solved exponential equations in Stage 4. For a miss of 0.1 and a chance of 5%:

$$D = \frac{2\ln 40}{0.1^2} = 738$$

For a miss of 0.01 it is 73,778. Every further decimal costs a hundred times as many rates. Now look at the authors' own table of experiments: there D is between 50 and 5000. For D = 300 and a miss of 0.1 the formula only promises a chance below $$2e^{-1.5} = 0.45$$, which is next to nothing. The experiments still went well. That is no contradiction. The formula is a guarantee for the worst case, and a program that adds up many similarities also lets many misses cancel.

There is one slip in the paper that you can find with a pencil. It defines the real version of its list as $$[\cos(x)\ \sin(x)]$$, and says that the product of two such lists is $$\cos\omega(x - y)$$. But

$$\cos x\cos y + \sin x\sin y = \cos(x - y)$$

and there is no ω in it. The list must be $$[\cos(\omega x)\ \sin(\omega x)]$$, and in the paper's own Algorithm 1 it is written that way. Checking the line below a definition is the quickest way to find such slips, and to be sure that you have read the definition as it was meant.

## In code

Optional. Nothing later depends on it.

Python writes i as `1j`, and `cmath.exp` accepts complex exponents. The first part of the program makes the turn by 2 radians out of many small steps, as in the table of Step 1. The second part flies the drone once round the tower.

```python
"""Turn a number in many small steps, then fly the drone round the tower."""

import cmath
import math


def turn_in_steps(theta, n):
    """Multiply 1 by the factor 1 + i * theta / n, n times over."""
    z = 1
    for _ in range(n):
        z *= 1 + 1j * theta / n
    return z


def main():
    print("steps     product                size     angle")
    for n in (1, 2, 4, 10, 100, 1000, 10000):
        z = turn_in_steps(2, n)
        degrees = math.degrees(cmath.phase(z))
        print(f"{n:5}  {z.real:8.4f} {z.imag:+8.4f} i  {abs(z):7.4f}"
              f"  {degrees:7.2f}")
    goal = cmath.exp(2j)
    print(f" e^2i  {goal.real:8.4f} {goal.imag:+8.4f} i  {abs(goal):7.4f}"
          f"  {math.degrees(cmath.phase(goal)):7.2f}")

    print("\nthe drone, starting at 30 + 40i, rate 0.2i per second")
    for t in (0, 5, 10, 15, 20, 25, 30):
        z = (30 + 40j) * cmath.exp(0.2j * t)
        print(f"{t:3} s  {z.real:6.1f} {z.imag:+6.1f} i"
              f"   distance {abs(z):.1f} m")


if __name__ == "__main__":
    main()
```

```text
steps     product                size     angle
    1    1.0000  +2.0000 i   2.2361    63.43
    2    0.0000  +2.0000 i   2.0000    90.00
    4   -0.4375  +1.5000 i   1.5625   106.26
   10   -0.4773  +1.1191 i   1.2167   113.10
  100   -0.4243  +0.9278 i   1.0202   114.58
 1000   -0.4170  +0.9111 i   1.0020   114.59
10000   -0.4162  +0.9095 i   1.0002   114.59
 e^2i   -0.4161  +0.9093 i   1.0000   114.59

the drone, starting at 30 + 40i, rate 0.2i per second
  0 s    30.0  +40.0 i   distance 50.0 m
  5 s   -17.4  +46.9 i   distance 50.0 m
 10 s   -48.9  +10.6 i   distance 50.0 m
 15 s   -35.3  -35.4 i   distance 50.0 m
 20 s    10.7  -48.8 i   distance 50.0 m
 25 s    46.9  -17.4 i   distance 50.0 m
 30 s    40.0  +30.0 i   distance 50.0 m
```

The size needs many steps to come down to 1. The angle is right much sooner. The last line of the first part shows what `cmath.exp` gives at once, and the drone, which uses it, never leaves its circle.

**Your turn.** Rebuild the paper. Write a function `wrap(x, rates)` that returns the list of the numbers $$e^{i\omega x}$$ for all rates, and a function `estimate(a, b)` that averages the products of one list with the conjugate of the other. Draw the rates with `random.gauss(0, 1)`. Compare with the true similarity for 200 random pairs between −2 and 2, for 10, 100, 1000 and 10,000 rates.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def similarity(x, y):
    return math.exp(-((x - y) ** 2) / 2)


def wrap(x, rates):
    """Wrap x round the unit circle once for every rate."""
    return [cmath.exp(1j * w * x) for w in rates]


def estimate(a, b):
    turns = [p * q.conjugate() for p, q in zip(a, b)]
    return sum(turns).real / len(turns)


random.seed(7)
pairs = [(random.uniform(-2, 2), random.uniform(-2, 2)) for _ in range(200)]
print("rates   mean error   worst error")
for count in (10, 100, 1000, 10000):
    rates = [random.gauss(0, 1) for _ in range(count)]
    misses = [abs(estimate(wrap(x, rates), wrap(y, rates)) - similarity(x, y))
              for x, y in pairs]
    print(f"{count:5}   {sum(misses) / len(misses):10.4f}"
          f"   {max(misses):11.4f}")
```

```text
rates   mean error   worst error
   10       0.0856        0.2780
  100       0.0393        0.0839
 1000       0.0081        0.0336
10000       0.0016        0.0031
```

From 10 to 1000 rates the mean error falls from 0.086 to 0.008. A hundred times as many rates make it roughly ten times smaller, as the formula suggests. The guarantee allowed a miss of 0.1 with 738 rates. With 1000 rates the worst of 200 pairs missed by 0.034, so the wall was far from being touched. Note what the lists have won: `wrap` is called once for each case, and after that a similarity costs only a sum of products.

</details>
