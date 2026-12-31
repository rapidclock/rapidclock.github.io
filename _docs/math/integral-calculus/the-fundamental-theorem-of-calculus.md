---
title: "The Fundamental Theorem of Calculus"
description: "A road climbs over a pass, and its gradient is known at every kilometre. One engineer adds up sixty pieces to find the height. Another writes down one line, subtracts two numbers and has the exact answer. You learn why the thousands of columns collapse into two readings, why an area grows at a rate equal to its last height, how to get exact integrals from the table of derivatives, what to do when both ends of the stretch move, and the three ways in which a careful calculation with this theorem gives nonsense."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/integral-calculus/the-definite-integral/
  - /math/differential-calculus/the-mean-value-theorem/
  - /math/differential-calculus/exponentials-and-logarithms/
  - /math/differential-calculus/trigonometric-inverse-and-hyperbolic-functions/
next:
  - /math/integral-calculus/antiderivatives/
---

## The problem

A road is to be built from a village over a pass to a station on the other side. It is 12 kilometres long. The drawing gives its gradient. At x kilometres from the village the road rises by

$$g(x) = 30x - 3x^2$$

metres per kilometre. After 5 kilometres that is 75, a slope of 7.5 per cent. After 10 kilometres it is 0. From there on it is negative, and the road goes down. How high does the station lie above the village? And the pass?

- **Ana** knows what to do since lesson 10.1. She cuts the road into 60 pieces of 200 metres, takes the gradient in the middle of each and adds up. After half an hour she has 432.1 metres for the station.
- **Ben** does not add anything. "I am looking for a road that has this gradient. The function 15x² has the slope 30x, and x³ has the slope 3x². So the height is 15x² − x³. At 12 that is 2,160 − 1,728 = 432. Done."
- **Chen** objects: "You have *a* road with this gradient. There are others. The village lies 640 metres above the sea. The height 640 + 15x² − x³ has exactly the same gradient. How do you know which one to take?"
- **The driver** of the survey car has never heard of the gradient. She looks at her altimeter in the village and again at the station, and subtracts.

All three arrive at 432. Ana's way is the definition of the integral, and her 0.1 goes away with more pieces. Ben and the driver need two numbers, one for each end. What happened to everything in between?

The answer is the most important theorem of calculus. It joins the two questions of [lesson 8.1](/math/limits-and-continuity/two-questions-algebra-cannot-answer/), the slope and the area, which had looked like two different subjects.

{% include figure.html name="ft-road" caption="Above: the gradient. Below: the height above the village. The area above, up to some place, is the height below at that place. The part under the axis takes height away again." %}

## Building the idea

### Step 1: Let the end move

Up to now an integral was a number, because both ends of the stretch were fixed. Now hold the left end in the village and let the right end move. Then there is a number for every place x, and that is a function:

$$A(x) = \int_0^x g(t)\,dt$$

In words: the area so far, or the height gained so far. The letter inside is now a t. It runs from 0 to x, while x stands still and marks the end. The two have different jobs, so they get different names.

| x | 0 | 2 | 4 | 5 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| g(x) | 0 | 48 | 72 | 75 | 48 | 0 | −72 |
| A(x) | 0 | 52 | 176 | 250 | 448 | 500 | 432 |

Read the two rows together. As long as g is positive, A grows. It grows fastest at 5, where g is largest. At 10, where g goes through 0, A stops growing: that is the pass, 500 metres above the village. After it g is negative, and A gets smaller. Everything that [lesson 9.13](/math/differential-calculus/sketching-a-curve-from-its-formula/) said about a function and its derivative fits these two rows. A behaves as if g were its derivative.

Move the end yourself. The dot on the second curve is the area so far, and the short line through it is its slope. Compare the slope with the height of f above it.

{% include viz.html type="function-plot" family="sweep" caption="A function f and the area that has been swept since the start. Move the end x and compare the slope of the second curve with the height of the first." %}

### Step 2: The last strip

Is g really the derivative of A? A derivative asks for the change over a short step. Go from x to x + h. The area grows by one thin strip:

$$A(x + h) - A(x) = \int_x^{x+h} g(t)\,dt$$

From 4 to 4.1 kilometres, the height grows from 176 to 183.229 metres. That is 7.229 metres on 0.1 kilometres, a rate of 72.29. And the gradient on this piece runs from 72 to 72.57. So the rate lies between two heights of the curve above the strip.

It always does. By Step 7 of the [last lesson](/math/integral-calculus/the-definite-integral/), the strip has the same area as a box with the height of the curve at some place c in it: strip = h · g(c). Divide by h, and the average rate of A over the step is g(c). Now let h go to 0. The place c is caught between x and x + h and has to go to x. If g is continuous, g(c) goes to g(x).

{% include figure.html name="ft-strip" caption="The strip between x and x + h, much enlarged. The curve goes up and down in it. The box with the same area has the height of the curve at some place c, and c has nowhere to go but to x." %}

> **First half.** If f is continuous and $$A(x) = \displaystyle\int_a^x f(t)\,dt$$, then $$A'(x) = f(x)$$.

*An area grows at a rate equal to its last height.* Lesson 8.1 proved this in its Problem 12, but only for a function that rises, because there the strip had to lie between its two ends. The word "rising" is no longer needed.

### Step 3: Ben's road and Ana's area

Now there are two functions with the slope g: the area A, by the first half, and Ben's height function, which he found by reading a table backwards. Are they the same?

By [lesson 9.14](/math/differential-calculus/the-mean-value-theorem/), two functions with the same derivative on a stretch differ by a constant. Let F be *any* function with F′ = f. Then A(x) = F(x) + C, with the same C for all x. At the start x = a no area has been swept: A(a) = 0. So C = −F(a), and

> **Second half.** If f is continuous on the stretch from a to b, and F′ = f there, then
>
> $$\int_a^b f(x)\,dx = F(b) - F(a)$$

The two halves together are the **fundamental theorem of calculus**. A function F with F′ = f is called an **antiderivative** of f. The difference on the right is written with a bracket:

$$\begin{aligned} \int_0^{12} (30x - 3x^2)\,dx &= \Bigl[15x^2 - x^3\Bigr]_0^{12} \\[4pt] &= 432 - 0 \end{aligned}$$

This settles Chen's objection. His 640 stands in F(b) and in F(a), and the subtraction removes it. *Every* antiderivative gives the same result. So take the simplest one.

It also shows a slip that Ben got away with. He only put in 12. That was right because his function happens to be 0 at 0. From kilometre 2 to kilometre 6 the road climbs 324 − 52 = 272 metres, and here the 52 cannot be left out.

{% include figure.html name="ft-shift" caption="Four functions with the same slope at every place. They are shifted copies of each other. The rise from a to b is the same for all, and it is the area under f." %}

### Step 4: What the table of derivatives is worth now

Each line of the tables of Stage 9 can be read from right to left. Then it says how to find an area.

| f(x) | F(x) | allowed for |
| --- | --- | --- |
| xⁿ | xⁿ⁺¹/(n + 1) | n ≠ −1, and for negative n no 0 in the stretch |
| 1/x | ln x | x > 0 |
| $$e^{kx}$$ | $$e^{kx}$$/k | k ≠ 0 |
| cos kx | sin(kx)/k | k ≠ 0 |
| sin kx | −cos(kx)/k | k ≠ 0 |
| 1/(1 + x²) | arctan x | all x |

You do not have to trust a table. Differentiate the right column, and the left one must come out.

With it the open accounts of the last lesson are paid. The hump of the night at the pool lay between 6 and 8.49. Exactly it is

$$\begin{aligned} \int_{-6}^{6} \cos\frac{\pi s}{12}\,ds &= \left[\frac{12}{\pi}\,\sin\frac{\pi s}{12}\right]_{-6}^{6} \\[4pt] &= \frac{12}{\pi}\,\bigl(1 - (-1)\bigr) \\[4pt] &= \frac{24}{\pi} = 7.64 \end{aligned}$$

And here are two results that nobody would guess from the picture:

$$\int_0^{\pi} \sin x\,dx = \bigl[-\cos x\bigr]_0^{\pi} = 1 + 1 = 2$$

$$\int_0^1 \frac{dx}{1 + x^2} = \bigl[\arctan x\bigr]_0^1 = \frac\pi4$$

One hump of a sine has an area of exactly 2. And a curve without any circle in it hides a quarter of π.

How to find F when the table does not have it is a craft of its own. Lessons 10.4 to 10.8 teach it.

### Step 5: Where everything in between has gone

The proof with the constant is short, but it does not show what became of the sixty columns. This does. Cut the road into pieces and look at one of them. Gradient times length is the *rise* of the road on this piece, so it is the height at its end minus the height at its start. (With the mean gradient of the piece this is exact. Ana took the gradient in the middle, which is nearly the mean. That is where her 0.1 comes from.) Now add up all the pieces:

$$\begin{aligned} &\bigl(h_1 - h_0\bigr) + \bigl(h_2 - h_1\bigr) + \bigl(h_3 - h_2\bigr) + \dots \\ &\quad + \bigl(h_n - h_{n-1}\bigr) = h_n - h_0 \end{aligned}$$

Every height in the middle is counted twice, once as the end of a piece and once as the start of the next, with opposite signs. The sum collapses. You have seen this with the probe that was lifted into space, in [lesson 5.11](/math/advanced-algebra/partial-fractions/). There it looked like a lucky trick with the fraction 1/r². It is the normal case.

{% include figure.html name="ft-collapse" caption="Left: columns under the gradient. Right: the same numbers as steps of a staircase that follows the road. Stacked on each other, the steps reach from the first height to the last." %}

So the theorem is a sentence about anything that changes:

> The integral of a *rate* from a to b is the *net change* of the quantity from a to b.

| rate | its integral |
| --- | --- |
| speed along a line | change of position |
| flow into a tank | change of the contents |
| power | energy delivered |
| cost of one more unit | cost of all the extra units |
| slope of a road | difference in height |

Three things are easy to overlook in it.

- **Net.** The road climbs 500 metres and loses 68 again. The integral of g is 432. The metres that a cyclist has in the legs, up and down, are the integral of the absolute value of g, and that is 568.
- **Change.** The gradient does not know that the village lies at 640 metres. Whoever wants the height itself needs one reading in addition.
- **Two look-ups.** If you have a table of F, then the integral over *any* stretch costs one subtraction. Programs use the same idea for lists. They store the running totals once, and then the sum of any part of the list is the difference of two entries.

### Step 6: When both ends move

Which kilometre of the road is the hardest? The climb between x and x + 1 is

$$K(x) = \int_x^{x+1} g(t)\,dt = A(x + 1) - A(x)$$

Differentiate the right side: K′(x) = g(x + 1) − g(x). In words: when the window moves on, it gains at its front and loses at its back. The climb is largest where the two are equal. By symmetry around 5 that is the kilometre from 4.5 to 5.5, with a climb of 74.75 metres.

If an end moves as a function of x, the chain rule of [lesson 9.5](/math/differential-calculus/the-chain-rule/) adds its speed. For an upper end u(x) and a lower end v(x),

$$\begin{aligned} &\frac{d}{dx}\int_{v(x)}^{u(x)} f(t)\,dt \\[4pt] &\qquad = f\bigl(u(x)\bigr)\,u'(x) - f\bigl(v(x)\bigr)\,v'(x) \end{aligned}$$

Height at the front times the speed of the front, minus height at the back times the speed of the back. For example, $$\displaystyle\int_0^{x^2} \cos t\,dt$$ has the derivative $$\cos(x^2) \cdot 2x$$. You never need the antiderivative for this.

{% include figure.html name="ft-window" caption="A window that moves to the right. It gains the strip at its front and loses the strip at its back." %}

### Step 7: What it needs, and what it does not promise

**The function must be continuous for the first half.** If f jumps at some place, the area has a corner there and no slope. In Problem 12 of lesson 8.1 a pump was switched on, and the graph of the volume got a kink. On both sides of the jump all is well.

**F must be an antiderivative on the whole stretch.** This is the condition that is forgotten most. Look at

$$\int_{-1}^{1} \frac{dx}{x^2} \;\overset{?}{=}\; \left[-\frac1x\right]_{-1}^{1} = -1 - 1 = -2$$

A function that is positive everywhere is supposed to have a negative area. The derivative of −1/x is 1/x², that part is right. But at 0 there is neither an f nor an F. The heights on the left of the hole and on the right of it belong to two different roads, and the difference between them says nothing about any climb. Always look at the stretch before you use the bracket.

{% include figure.html name="ft-hole" caption="Left: 1/x², everywhere positive. Right: −1/x. It rises on both sides, and yet it is lower at 1 than at −1, because it fell through a hole at 0." %}

**It promises a function, not a formula.** Take $$f(x) = e^{-x^2}$$. It is continuous, so by the first half it has an antiderivative, namely the area $$\displaystyle\int_0^x e^{-t^2}dt$$. You can draw it, make a table of it and differentiate it. But nobody will ever write it with powers, roots, exponentials, logarithms and trigonometric functions. This has been proved. The second half is wonderful when you can find F as a formula. When you cannot, the integral exists all the same, and lesson 10.9 gets its value from columns.

## Where the formula comes from

**The first half, with nothing left to belief.** Let f be continuous, and look at a place x. Somebody names a tolerance ε. Continuity ([lesson 8.8](/math/limits-and-continuity/the-exact-definition/)) gives a δ, so that all heights of f within δ of x differ from f(x) by less than ε. Take a step h that is shorter than δ. The whole strip between x and x + h then lies between the heights f(x) − ε and f(x) + ε. By the rule of comparison so does its mean height:

$$f(x) - \varepsilon < \frac{A(x+h) - A(x)}{h} < f(x) + \varepsilon$$

That is exactly what it means to say that the quotient has the limit f(x). For a negative h the strip lies on the other side of x. Its area is taken away and h is negative, so both signs change and the quotient is again the mean height of the strip.

Only the heights close to x were used. That is why a jump somewhere else does no harm.

**The second half, without the first.** The proof in Step 3 went through the area function and needed a continuous f. There is a second proof that needs less, and it is the collapsing sum of Step 5 done properly. Let F′ = f at every place of the stretch from a to b. Cut the stretch at $$a = x_0 < x_1 < \dots < x_n = b$$ in any way you like. The change of F is the sum of its changes over the pieces:

$$F(b) - F(a) = \sum_{k=1}^{n} \bigl(F(x_k) - F(x_{k-1})\bigr)$$

By the mean value theorem of [lesson 9.14](/math/differential-calculus/the-mean-value-theorem/), each piece has a place $$c_k$$ inside it at which the slope of F is exactly the average slope over the piece. So

$$F(b) - F(a) = \sum_{k=1}^{n} f(c_k)\,(x_k - x_{k-1})$$

On the right there is a Riemann sum of f, with these cuts and with readings at the places $$c_k$$. So for *every* choice of cuts the number F(b) − F(a) lies between the lower sum and the upper sum. If f is integrable, only one number does that, and it is called the integral. So F(b) − F(a) *is* the integral.

{% include figure.html name="ft-secant" caption="One piece of the road. The chord has the average slope. At some place c the road itself has this slope, so gradient at c times length is exactly the rise." %}

Nothing in this proof is approximate. For every cut there are readings that give the exact integral, even for a cut into one single piece. Only nobody tells you where they are.

**What the two halves say together.** Start with f, take the area up to x, take the slope of that: you have f back. Start with F, take the slope, take the area under that from a to x: you have F back, except for its value at the start. Each operation undoes the other, like squaring and taking the root, and with a similar small print. The root loses the sign. The derivative loses the starting height.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Two pictures. For the first half: one more thin strip, height f(x), width h. For the second half: a staircase that follows F, each step a slope times a width, and the total is top minus bottom. If you are not sure which way round a formula goes, put in the road.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Bricks full of heat

A night storage heater is a box of heavy bricks. At night, when electricity is cheap, they are heated to more than 600 °C, and during the day a fan takes the heat out. To make a kilogram of such brick one degree hotter you need about one kilojoule. But the hotter it is, the more you need. Engineers describe this by a formula of the kind

$$c(T) = 1.06 + 0.00018\,T - \frac{15{,}000}{T^2}$$

kilojoules per kilogram and degree, where T is the temperature in kelvin (degrees Celsius plus 273). The heater has 120 kilograms of brick. It goes from 350 to 900 kelvin.

**Asked.** (a) How much heat does it store? (b) What error does somebody make who takes c from the start, 1.0006, for the whole way? (c) At which temperature is it half full? (d) The heating wires give 2.6 kilowatts. How fast does the temperature rise at the start and at the end?

**Plan.** c(T) is a rate: kilojoules per degree. So the heat for a stretch of temperature is an integral, and an antiderivative can be read off term by term. For (d) go the other way. The stored heat H grows with the temperature at the rate m · c(T), by the first half.

**Work.** (a) The antiderivative of T is T²/2. The antiderivative of $$-T^{-2}$$ is $$T^{-1}$$, because $$(T^{-1})' = -T^{-2}$$. So

$$Q(T) = 1.06\,T + 0.00009\,T^2 + \frac{15{,}000}{T}$$

Q(900) = 954 + 72.9 + 16.667 = 1,043.567 and Q(350) = 371 + 11.025 + 42.857 = 424.882. The difference is 618.685 kilojoules for a kilogram. For 120 kilograms it is 74,242 kilojoules. A kilowatt-hour is 3,600 kilojoules, so the heater stores 20.6 kilowatt-hours.

(b) 1.0006 · 550 = 550.3 instead of 618.7. That is 11 per cent too little. The mean of the values at the two ends, 1.0006 and 1.2035, gives 1.102 · 550 = 606.1, and this is only 2 per cent too little. It is the trapezoid sum with one piece, and c is dome-shaped, so it had to come out low.

(c) Half of the heat is reached when Q(T) is halfway between 424.882 and 1,043.567, at 734.22. This is an equation for T. The middle of the temperatures, 625 kelvin, is a good first guess: Q(625) = 662.5 + 35.16 + 24 = 721.66. That is 12.56 too low. Q grows by c(625) = 1.134 for each degree, so go up by 12.56/1.134 = 11.1 degrees. At 636.1 kelvin Q is 734.26, close enough. The heater is half full at 636 kelvin or 363 °C. (This was one step of [Newton's method](/math/differential-calculus/newtons-method/). The derivative of Q came for nothing.)

(d) The chain rule: heat per second = m · c(T) · (degrees per second). With 2.6 kilojoules per second,

$$\frac{dT}{dt} = \frac{2.6}{120\,c(T)}$$

At 350 kelvin that is 0.02165 degrees a second or 1.30 degrees a minute. At 900 kelvin it is 1.08 degrees a minute. The bricks warm up more and more slowly, although the wires always give the same.

**Close.** The heat must lie between the cold value and the hot value of c, times 550: between 550 and 662 kilojoules a kilogram. ✓ Filling takes 74,242/2.6 = 28,555 seconds, a little under 8 hours, about the length of a cheap night. ✓ And notice what a constant would have done: 1,000 added to Q changes neither (a) nor (c).

{% include figure.html name="ft-heater" caption="The heat that a kilogram of brick takes for each degree. The area under the curve is the stored heat. The line at 636 kelvin halves the area, and it lies to the right of the middle." %}

### Example 2: Your move. A bow

An archer draws a bow. The further the string is pulled back, the harder it pulls. For one bow the force was measured at every draw x from 0 to 0.5 metres. In newtons, the readings are described well by

$$F(x) = 600x - 480x^2$$

- (a) How large is the force at full draw, 0.5 metres? How much energy is stored there?
- (b) Three quarters of the energy go into the arrow. It has a mass of 25 grams. How fast does it leave the bow? (The energy of motion is ½mv², in joules, with the mass in kilograms.)
- (c) A tired archer draws only to 0.4 metres. Which share of the energy is lost? Which share of the speed?
- (d) A plain spring that also needs 180 newtons at 0.5 metres has the force 360x. How much energy does it store? Why does a bow maker want a curve that bends the other way?
- (e) What does the last centimetre of the draw add? Give an estimate in one line.

<details class="check" markdown="1">
<summary>Part (a): the energy at full draw</summary>

F(0.5) = 300 − 120 = 180 newtons, about the weight of 18 kilograms. Work is force times distance, and the force changes along the way, so the energy is the integral of F:

$$\begin{aligned} \int_0^{0.5} F(x)\,dx &= \Bigl[300x^2 - 160x^3\Bigr]_0^{0.5} \\[4pt] &= 75 - 20 = 55 \end{aligned}$$

55 joules. Look at the unit: newtons times metres.

</details>

<details class="check" markdown="1">
<summary>Part (b): the speed of the arrow</summary>

Three quarters of 55 joules are 41.25 joules. From ½ · 0.025 · v² = 41.25 follows v² = 3,300 and v = 57.4 metres per second, about 207 kilometres per hour.

</details>

<details class="check" markdown="1">
<summary>Part (c): the short draw</summary>

W(0.4) = 300 · 0.16 − 160 · 0.064 = 48 − 10.24 = 37.76 joules. That is 0.687 of 55, so 31 per cent of the energy is gone. The speed goes with the root of the energy: √0.687 = 0.829. The arrow is 17 per cent slower. A fifth of the draw costs nearly a third of the energy, because the last part of the way is the one with the large force.

</details>

<details class="check" markdown="1">
<summary>Part (d): bow and spring</summary>

The spring stores [180x²] from 0 to 0.5, which is 45 joules. That is the triangle ½ · 0.5 · 180. The bow stores 55, a good fifth more, with the same force at the end. The archer's arm has to hold only the *final* force. The energy is the *whole area*. So a good bow is stiff at the start and gets softer later: its curve lies above the chord.

</details>

<details class="check" markdown="1">
<summary>Part (e): the last centimetre</summary>

By the first half, the energy grows at the rate F(x). At full draw that is 180 joules per metre, so the last centimetre adds about 180 · 0.01 = 1.8 joules, 3 per cent of the whole. No integral is needed. (Exactly it is 1.79.)

</details>

{% include figure.html name="ft-bow" caption="Force against draw for a bow and for a spring with the same final force. The energy is the area. The part between the two curves is what the shape of the bow is worth." %}

### Example 3: Off the usual path. A joint that turns back?

The shaft of a tractor drives a machine behind it. Because the machine moves up and down, there is a joint in the shaft, a cross with four pins, that lets the two halves meet at an angle. For an angle of 36.9° between them (its cosine is 0.8), the geometry of the joint gives this rate for the second shaft, compared with the first:

$$r(\alpha) = \frac{0.8}{0.64\cos^2\alpha + \sin^2\alpha}$$

Here α is the angle through which the first shaft has turned. At α = 0 the second shaft runs 1.25 times as fast as the first, at 90° only 0.8 times as fast. So the machine shakes, although the tractor turns evenly.

**Asked.** The first shaft makes half a turn, from α = 0 to α = π. Through which angle does the second shaft turn? And while the first goes from 0 to 120°?

**Plan.** The angle is the integral of the rate. A computer algebra program gives an antiderivative, and it can be tested by hand:

$$F(\alpha) = \arctan(1.25\,\tan\alpha)$$

**The wrong turn.** Put in the ends. tan π = 0 and tan 0 = 0, so

$$\int_0^{\pi} r\,d\alpha = \arctan 0 - \arctan 0 = 0$$

"After half a turn of the tractor the machine has not moved." And from 0 to 120°: arctan(1.25 · (−1.7321)) = −65.2°. The machine is supposed to have turned *backwards*.

**How to notice.** The rate r is never below 0.8. By comparison, the integral from 0 to π is at least 0.8π. A positive rate cannot give 0. So something is wrong, whatever the program says. The derivative of F is r, check it:

$$\begin{aligned} F'(\alpha) &= \frac{1}{1 + 1.25^2\tan^2\alpha} \cdot \frac{1.25}{\cos^2\alpha} \\[4pt] &= \frac{1.25}{\cos^2\alpha + 1.5625\sin^2\alpha} = r(\alpha) \end{aligned}$$

(The last step multiplies top and bottom by 0.64.) That is right, wherever F exists. And there it is: at α = 90° the tangent does not exist. When α comes to 90° from the left, F goes to +90°. On the right of it F begins at −90°. The function r has no hole there, but F jumps. *An antiderivative with a jump is not an antiderivative on the whole stretch.*

**Work.** Use F on each side of the jump for itself, with the one-sided limits as the values at the break:

$$\begin{aligned} \int_0^{\pi/2} r\,d\alpha &= \frac\pi2 - 0 \\[4pt] \int_{\pi/2}^{\pi} r\,d\alpha &= 0 - \left(-\frac\pi2\right) \end{aligned}$$

Together π. After half a turn of the first shaft the second has also made half a turn. From 0 to 120° it is 90° + (−65.2° − (−90°)) = 114.8°.

There is a second way. Lift the right-hand branch by 180°, so that the two branches join without a jump. The repaired function is an antiderivative on the whole stretch, because a constant does not change the slope. It gives −65.2° + 180° = 114.8° directly.

**Close.** The two shafts are joined, so after a full turn they must be together again. And the rate r repeats after 180°, so both halves of the turn are alike. So they are together after each half turn as well. ✓ The second one was ahead at first and then fell back: after 45° of the first it stands at 51.3°. The mean rate is exactly 1. And the bounds hold: 0.8 · 120° = 96° and 1.25 · 120° = 150° lie on both sides of 114.8°. ✓

{% include figure.html name="ft-joint" caption="Above: the rate of the second shaft, always between 0.8 and 1.25. Below: the antiderivative of the program with its jump, and the right-hand branch lifted by 180°, which makes one unbroken curve." %}

Programs return such broken antiderivatives to this day, because the formula is correct at every place where it exists. The bracket is your responsibility.

## What people get wrong

**Leaving out the lower end.** "$$\displaystyle\int_0^2 e^x\,dx = e^2$$." The antiderivative is 1 at 0, not 0. **How to notice:** let the upper end go to the lower one. The integral over no width must be 0, and e⁰ is not.

**Putting the ends into f instead of F.** f(b) − f(a) is the change of the *rate*. **How to notice:** check the unit. An integral has the unit of f times the unit of x.

**Using the bracket across a hole or a jump.** The result can be negative for a positive function, or 0 for a shaft that turns. **How to notice:** before you write the bracket, look for places in the stretch where F has a zero in a denominator, a tangent at 90° or a logarithm of 0. And compare with the smallest and largest height.

**Thinking that the integral gives the quantity.** The integral of the flow is the *change* of the contents. **How to notice:** ask what the quantity was at the start. If the answer is not in the data, only a difference can come out.

**Losing the speed of the end.** The derivative of $$\displaystyle\int_0^{3x} f(t)\,dt$$ is 3f(3x) and not f(3x). **How to notice:** the end moves three times as fast as x, so the strip is three times as wide.

**Looking for the antiderivative when only the derivative was asked.** "Differentiate $$\displaystyle\int_0^x \sqrt{1 + t^5}\,dt$$." There is no formula for the integral, and none is needed. The answer is $$\sqrt{1 + x^5}$$. **How to notice:** integral first and derivative after it undo each other.

**The same letter for the end and for the running place.** In $$\displaystyle\int_0^x f(x)\,dx$$ the x at the top stands still and the x inside runs. **How to notice:** put in x = 3 everywhere. "d3" makes no sense.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Evaluate each integral, and hold the result against a rough picture.

- (a) $$\displaystyle\int_0^2 (3x^2 - 4x + 1)\,dx$$
- (b) $$\displaystyle\int_1^4 \frac{6}{\sqrt x}\,dx$$
- (c) $$\displaystyle\int_0^{\ln 3} e^{2x}\,dx$$
- (d) $$\displaystyle\int_0^{\pi/6} \sin 3x\,dx$$
- (e) $$\displaystyle\int_2^{2e} \frac{dx}{x}$$
- (f) $$\displaystyle\int_0^{\sqrt3} \frac{dx}{1 + x^2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\bigl[x^3 - 2x^2 + x\bigr]_0^2 = 8 - 8 + 2 = 2$$.

(b) $$\tfrac{6}{\sqrt x} = 6x^{-1/2}$$, with the antiderivative $$12x^{1/2}$$. So 12 · 2 − 12 · 1 = 12. The heights run from 6 down to 3 over a width of 3, so the area must lie between 9 and 18.

(c) $$\bigl[\tfrac12 e^{2x}\bigr]_0^{\ln 3} = \tfrac12(9 - 1) = 4$$. The lower end gives ½ and not 0.

(d) $$\bigl[-\tfrac13\cos 3x\bigr]_0^{\pi/6} = 0 + \tfrac13 = \tfrac13$$. At π/6 the angle 3x is a right angle. The box around it is 0.524 wide and 1 high.

(e) $$\bigl[\ln x\bigr]_2^{2e} = \ln\tfrac{2e}{2} = 1$$. The 2 has no influence. A stretch that begins at a and ends at e·a has the area 1 under 1/x for every positive a.

(f) $$\arctan\sqrt3 - \arctan 0 = \tfrac\pi3 = 1.047$$.

**Check.** Differentiate each bracket. In (d): the derivative of −⅓ cos 3x is ⅓ · 3 sin 3x = sin 3x. ✓

**Answer:** (a) 2. (b) 12. (c) 4. (d) ⅓. (e) 1. (f) π/3.

</details>

**2.** Differentiate with respect to x. Do not look for antiderivatives.

- (a) $$\displaystyle\int_1^x \frac{\sin t}{t}\,dt$$
- (b) $$\displaystyle\int_x^5 \sqrt{1 + t^3}\,dt$$
- (c) $$\displaystyle\int_0^{x^2} e^{-t^2}\,dt$$
- (d) $$\displaystyle\int_0^3 \cos(t^2)\,dt$$
- (e) $$\displaystyle\int_x^{2x} \frac{dt}{t}$$ for x > 0. What does the result tell you?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{\sin x}{x}$$. That is the first half, and nothing else.

(b) $$-\sqrt{1 + x^3}$$. Here x is the *lower* end. If it moves to the right, the stretch loses a strip.

(c) The end is x² and moves with the speed 2x. The height there is $$e^{-(x^2)^2} = e^{-x^4}$$. So the derivative is $$2x\,e^{-x^4}$$.

(d) 0. No x occurs. The integral is a number.

(e) The front gains $$\tfrac{1}{2x} \cdot 2 = \tfrac1x$$, the back loses $$\tfrac1x$$. The derivative is 0, so the area is the same for every x. It is ln 2x − ln x = ln 2. The window gets twice as wide when x doubles, and half as high.

**Check.** (b) At x = 5 the integral is 0, and just below 5 it is positive. So it falls. ✓

**Answer:** (a) (sin x)/x. (b) −√(1 + x³). (c) 2x·$$e^{-x^4}$$. (d) 0. (e) 0: the area is always ln 2.

</details>

**3.** A pond behind a factory takes the rain from the roofs, and a pump empties it into the sewer. The figure shows the net flow f into the pond, in cubic metres per hour, over ten hours. All pieces are straight. A(x) is the integral of f from 0 to x.

{% include figure.html name="ft-pond" caption="The net flow into the pond. Below the axis the pump is faster than the rain." %}

- (a) Make a table of A at 0, 2, 4, 6, 8, 9 and 10 hours.
- (b) When is the pond fullest? When is it emptiest after that? How do you see this in f, without any area?
- (c) Where is the curve of A steepest? Where does it change its bend?
- (d) Sketch A. At the start there were 5 cubic metres in the pond. What changes?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Triangles and boxes: from 0 to 2 the area is ½ · 2 · 4 = 4, from 2 to 4 again 4, from 4 to 6 it is −2, from 6 to 8 it is −4, from 8 to 9 it is −1, from 9 to 10 it is +1.

| x | 0 | 2 | 4 | 6 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 0 | 4 | 8 | 6 | 2 | 1 | 2 |

(b) Fullest at 4 hours, where f goes from plus to minus. After that emptiest at 9 hours, where f goes from minus to plus. These are the rules for hills and valleys from [lesson 9.11](/math/differential-calculus/maxima-and-minima/), with f in the role of the derivative.

(c) Steepest where f is furthest from 0: at 2 hours, with 4 cubic metres per hour. The bend changes where the slope of A, which is f, changes from rising to falling or back. At 2 hours f has its peak, so A changes there from a bowl to a dome. From 6 to 8 hours f is level, and A is a straight line. After 8 hours f rises, and A is a bowl. So the bend changes a second time, from dome to bowl, with the two straight hours in between.

{% include figure.html name="ft-pond2" caption="The area so far. A hill where f goes down through 0, a valley where f goes up through 0, a straight piece where f is level." %}

(d) The whole curve moves up by 5. Its shape stays. The pond is at its emptiest with 6 cubic metres.

**Check.** The differences in the table are the areas of the pieces, and they add up to 4 + 4 − 2 − 4 − 1 + 1 = 2. ✓

**Answer:** (a) 0, 4, 8, 6, 2, 1, 2. (b) Fullest at 4 h, emptiest at 9 h: zeros of f with a change of sign. (c) Steepest at 2 h, change of bend at 2 h, straight from 6 to 8 h. (d) The curve shifts up by 5.

</details>

**4.** Five calculations from a homework forum. One is right. Find the mistakes in the others *before* you compute, by a sign or a size that cannot be. In one of them sign and size are possible, and you need another test. Then correct them.

- (a) $$\displaystyle\int_{-2}^{3} \frac{dx}{x^2} = \left[-\frac1x\right]_{-2}^{3} = -\frac13 - \frac12 = -\frac56$$
- (b) $$\displaystyle\int_0^{\pi/4} \sin 2x\,dx = \bigl[-\cos 2x\bigr]_0^{\pi/4} = 1$$
- (c) $$\displaystyle\int_{-3}^{1} \lvert x \rvert\,dx = \left[\frac{x^2}{2}\right]_{-3}^{1} = -4$$
- (d) $$\displaystyle\int_{-2}^{-1} \frac{dx}{x} = \bigl[\ln\lvert x \rvert\bigr]_{-2}^{-1} = -0.693$$
- (e) $$\displaystyle\int_0^1 (x^2 + 1)^2\,dx = \left[\frac{(x^2 + 1)^3}{3}\right]_0^1 = \frac73$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A positive function, a negative result: impossible. There is a hole at 0. The area to the right of 0, from h to 3, is 1/h − 1/3, and it grows beyond every bound as h goes to 0. There is no number to give.

(b) The function is at most 1 and the stretch is 0.785 wide, so 1 is too much. The factor from the chain rule is missing: the antiderivative is −½ cos 2x, and the integral is ½.

(c) A function that is nowhere negative, and −4. For x < 0 the function is −x, with the antiderivative −x²/2. In pieces: 9/2 from −3 to 0, ½ from 0 to 1, together 5. Two triangles say the same.

(d) Right. The function is negative there. Both ends lie on the same side of 0, so there is no hole in the stretch, and for negative x the derivative of $$\ln\lvert x\rvert$$ is 1/x as well ([lesson 9.6](/math/differential-calculus/exponentials-and-logarithms/)).

(e) The heights run from 1 to 4, so 7/3 is possible. Only differentiating shows it: the derivative of the bracket is (x² + 1)² · 2x, with a factor 2x too many. Such a factor cannot be divided out of an antiderivative, because it is not a constant. Multiply out: x⁴ + 2x² + 1 gives 1/5 + 2/3 + 1 = 28/15 = 1.867.

**Check.** (e) At the middle of the stretch the height is 1.5625, and the curve is a bowl, so the integral must be a little more than that. ✓

**Answer:** (d) is right. (a) has no value. (b) ½. (c) 5. (e) 28/15.

</details>

**5.** True or false? Give a reason or a counterexample. All functions are defined on the whole line.

- (a) Every continuous function has an antiderivative.
- (b) If F and G are both antiderivatives of f, then F(x) = G(x).
- (c) If the area A(x) from 0 to x rises, then f rises.
- (d) If f(c) = 0, then A has a hill or a valley at c.
- (e) If f and g are continuous and have the same area from 0 to x for *every* x, then f = g.
- (f) If f is even, then A, measured from 0, is odd.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. The area from 0 to x is one. Whether it has a formula is another question.

(b) False. x² and x² + 7. They differ by a constant.

(c) False. A rises where f is *positive*. $$e^{-x}$$ falls, and its area grows all the time.

(d) False. f must also change its sign. For f = x² the area is x³/3, and it runs level through 0 and goes on rising.

(e) True. The two area functions are the same function, so they have the same derivative, and by the first half the derivatives are f and g.

(f) True. For even f the strip from −x to 0 is the mirror image of the strip from 0 to x. A(−x) is the integral from 0 *to the left*, so it gets a minus: A(−x) = −A(x). An example: cos and sin.

**Check.** (f) With f = 1: A(x) = x, which is odd. ✓

**Answer:** (a) True. (b) False. (c) False. (d) False. (e) True. (f) True.

</details>

### In the wild

**6.** An engineer wants to know how strong the magnet in a loudspeaker is. She holds a tiny coil of 100 turns, each with an area of 1.5 square centimetres, in the gap of the magnet and pulls it out. While the field in the coil changes, a voltage appears. It is the rate at which N · a · B falls, where N is the number of turns, a the area of a turn in square metres and B the strength of the field in tesla. The recorder shows a bump that lasts 0.2 seconds:

$$U(t) = 135\,t^2\,(0.2 - t) \quad\text{volts}$$

- (a) What is the highest voltage?
- (b) How strong is the field in the gap?
- (c) She repeats it and pulls in half the time, so that the voltage is 2 · U(2t). What does the recorder show now, and what does she compute? Show that *no* way of pulling changes the result.
- (d) She pulls the coil out, waits and puts it back. The integral over the whole record should be 0. She gets 0.0006 volt-seconds. The record is 6 seconds long. What is the likely reason?
- (e) In Problem 6 of [lesson 9.13](/math/differential-calculus/sketching-a-curve-from-its-formula/) a magnet fell through a ring. The voltage was U = −g′, where g is the field through the ring. Far away from the ring g is as good as 0, and in the middle of the ring it is 1. The second swing of the voltage was shorter and higher than the first, and it was claimed that the two have equal areas. Prove it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) U = 27t² − 135t³, U′ = 54t − 405t², which is 0 at t = 54/405 = 0.133 seconds. There U = 135 · 0.01778 · 0.0667 = 0.16 volts.

(b) The integral of the voltage is the total fall of N · a · B. In the gap it is 100 · 0.00015 · B = 0.015 · B, outside it is 0. The integral:

$$\begin{aligned} \Bigl[9t^3 - 33.75t^4\Bigr]_0^{0.2} &= 0.072 - 0.054 \\ &= 0.018 \text{ volt-seconds} \end{aligned}$$

So B = 0.018/0.015 = 1.2 tesla.

(c) The bump is twice as high, 0.32 volts, and half as long, so its area is the same. In general the integral of a rate is start minus end, here of N · a · B, and in between it may do what it likes. Whoever reads the *peak* measures how fast she pulled. Whoever takes the *area* measures the magnet.

(d) A small constant error of the recorder. Over 6 seconds it adds up to 0.0006 if it is 0.0001 volts. The true bumps cancel and the offset does not. This is the drift of lesson 10.1. She can measure it with the coil at rest and take it off.

(e) U = −g′. The first swing runs from far out, where g is as good as 0, to the hill g = 1. Its integral is −(1 − 0) = −1. The second runs from the hill to far out: −(0 − 1) = +1. The magnet is faster in the second half, but neither the time nor the speed occurs in these two lines.

**Check.** The bump as a rough triangle: ½ · 0.2 · 0.16 = 0.016 volt-seconds, near 0.018. ✓

**Answer:** (a) 0.16 V. (b) 1.2 tesla. (c) Twice as high, half as long, the same area. (d) An offset of 0.1 millivolts. (e) Both areas are the height of the hill of g.

</details>

**7.** How well do a patient's kidneys work? A doctor injects a harmless substance that leaves the body only through the kidneys. They clean a certain volume V of blood plasma in each minute. So the substance goes over into the urine at the rate V · C(t), where C is its concentration in the plasma. Blood samples give C(t) = 80·$$e^{-0.008t}$$ milligrams per litre, t in minutes. After four hours 870 milligrams have been collected in the urine.

- (a) Find V in millilitres per minute. (Around 100 is normal.)
- (b) How much was injected in all?
- (c) A nurse uses only one sample: "870 milligrams in 240 minutes are 3.625 a minute. In the middle, at 120 minutes, the concentration was 30.6. So V is 118." How large is the error, and why does it have this sign?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The amount in the urine is the integral of V · C, and V is a constant. An antiderivative of $$80e^{-0.008t}$$ is $$-10{,}000\,e^{-0.008t}$$. So

$$\begin{aligned} \int_0^{240} C\,dt &= 10{,}000\,\bigl(1 - e^{-1.92}\bigr) \\ &= 10{,}000 \cdot (1 - 0.1466) = 8{,}534 \end{aligned}$$

The unit is milligrams per litre times minutes. V = 870/8,534 = 0.1019 litres per minute, or 102 millilitres per minute.

(b) After a long time $$e^{-0.008t}$$ is as good as 0, and the integral reaches 10,000. So 0.1019 · 10,000 = 1,019 milligrams will come out in the end, and that is what was injected.

(c) 118 is 16 per cent too large. She has taken 240 times the value in the middle, the midpoint sum with a single piece: 7,350 instead of 8,534. The curve of C is a bowl, and for a bowl the midpoint sum is too small (lesson 10.1). It stands in the denominator, so V comes out too large.

**Check.** After 240 minutes 1 − 0.1466 = 85 per cent are out: 0.853 · 1,019 = 870. ✓

**Answer:** (a) 102 ml a minute. (b) About 1,020 mg. (c) 16 per cent too high: one midpoint under a bowl.

</details>

**8.** A sweets factory covers hazelnuts with chocolate. The nuts are balls with a radius of 7 millimetres. They roll in a drum and grow layer by layer to a radius of 9 millimetres.

- (a) A layer of the thickness dr on a ball of radius r has the volume 4πr² · dr. Why? Add up the layers and find the volume of the chocolate on one nut. Compare it with the nut.
- (b) Each nut takes up 160 cubic millimetres of chocolate a minute. How fast does the radius grow at the start and at the end? How long does it take?
- (c) The derivative of the volume of a ball is its surface, and the derivative of the area πr² of a disc is its edge 2πr. But the derivative of the area s² of a square is 2s, and its edge is 4s. What has gone wrong with the square? Repair it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A thin layer is as good as flat: surface times thickness. The surface of a ball is 4πr². So the chocolate is

$$\begin{aligned} \int_7^9 4\pi r^2\,dr &= \left[\frac{4\pi}{3}r^3\right]_7^9 \\[4pt] &= \frac{4\pi}{3}(729 - 343) = 1{,}617 \end{aligned}$$

cubic millimetres. The nut has 4π/3 · 343 = 1,437. So more than half of the sweet, 53 per cent, is chocolate, in a layer of 2 millimetres.

(b) By the chain rule 160 = 4πr² · r′. At r = 7 the radius grows by 160/615.8 = 0.26 millimetres a minute, at r = 9 by 160/1,017.9 = 0.16. The time is 1,617/160 = 10.1 minutes.

(c) If the side s grows by ds, the square grows only on *two* sides, if a corner is held fixed. The strips are 2s · ds. A disc grows all around by dr. To let the square grow all around, measure it from its centre: let r be half the side. The area is 4r², its derivative is 8r, and the edge is 4 · 2r = 8r. ✓ The rule "derivative of the area is the edge" holds if the edge moves outwards by dr everywhere, measured at right angles to it.

{% include figure.html name="ft-layers" caption="Left: a ball grows layer by layer, each as large as the surface that it covers. Right: a square whose side grows gets strips on two sides, a square whose half side grows gets them on all four." %}

**Check.** The layer at the mean radius 8: 4π · 64 · 2 = 1,608, close to 1,617. ✓

**Answer:** (a) 1,617 mm³, more than the nut. (b) 0.26 and 0.16 mm a minute, 10.1 minutes. (c) s grows on two sides only. With half the side it works.

</details>

**9.** A bay is closed by a dam with turbines. At high tide the gates open, and the water flows out through the turbines for 6.2 hours. The flow is described by

$$Q(t) = 900\,\sin\frac{\pi t}{6.2}$$

cubic metres per second, with t in hours. The bay has an area of 5.2 square kilometres.

- (a) How much water flows out in all, and by how much does the level in the bay fall?
- (b) How much has flowed out after the first two hours? They are 32 per cent of the time.
- (c) When does the level fall fastest, and how fast?
- (d) A report says: "The average flow is 450 cubic metres per second, half of the largest one." Correct it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Watch the units: Q is given per second, and t runs in hours. In cubic metres per hour the flow is 900 · 3,600 = 3,240,000 times the sine.

$$\begin{aligned} \int_0^{6.2} \sin\frac{\pi t}{6.2}\,dt &= \left[-\frac{6.2}{\pi}\cos\frac{\pi t}{6.2}\right]_0^{6.2} \\[4pt] &= \frac{6.2}{\pi} \cdot 2 = 3.947 \end{aligned}$$

So 3,240,000 · 3.947 = 12.79 million cubic metres. Divided by 5.2 million square metres that is a fall of 2.46 metres.

(b) $$\tfrac{6.2}{\pi}\left(1 - \cos\tfrac{2\pi}{6.2}\right) = 1.9735 \cdot (1 - 0.5290) = 0.9296$$. Times 3,240,000 this is 3.01 million cubic metres, 24 per cent of the whole. The flow has to get going first.

(c) The level falls at the rate Q divided by the area. This is largest when Q is, after 3.1 hours: 3,240,000/5,200,000 = 0.62 metres an hour. By the first half, the steepest place of the level curve belongs to the top of the flow curve.

(d) The mean value of a hump of a sine is its area divided by its width: 2/π = 0.637 of its top. So the average flow is 573 cubic metres per second. One half would be right for a triangle. The dome of the sine lies above the triangle.

**Check.** 573 · 3,600 · 6.2 = 12.79 million. ✓

**Answer:** (a) 12.8 million m³, 2.46 m. (b) 3.0 million m³, 24 per cent. (c) After 3.1 h, 0.62 m an hour. (d) 2/π of the top: 573.

</details>

**10.** A bakery follows its sales with the average over the last seven days,

$$M(x) = \frac17\int_{x-7}^{x} f(t)\,dt$$

where f(t) is the rate of the sales in euros a day.

- (a) Find M′(x). What is the only thing that decides whether the average rises today?
- (b) "Today we sold more than yesterday. But the average has fallen. The program must be broken." Explain it, with numbers of your own.
- (c) Every week the same: high on Saturday, low on Monday. What does M look like? What if the window had five days?
- (d) A second bakery opens next door, and the sales drop from one day to the next from 2,000 to 1,400 a day. What does M do in the following ten days? When is M's curve level again?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both ends move with the speed 1. So

$$M'(x) = \frac{f(x) - f(x - 7)}{7}$$

The average rises exactly if today is better than *the same day a week ago*, the one that drops out of the window. Yesterday does not matter.

(b) Yesterday 1,800, today 1,900, a week ago 2,600 because of a village fair. Today's strip brings 1,900 and the back loses 2,600. The average falls by 100. The program is right.

(c) f(x) = f(x − 7) for all x. So M′ = 0, and M is constant. That is why seven days are taken: a window of one full period removes the wave completely. With five days, front and back stand at different places of the week, and the average wobbles, although nothing has changed.

(d) During seven days the front brings 1,400 and the back still loses 2,000. M falls by 600/7 = 86 a day along a straight line. After seven days the last of the old days has left, M stands at 1,400 and stays there. The jump of f has become two corners of M, at day 0 and at day 7. The integral makes a function one step smoother, and it makes the news seven days old: halfway, after 3.5 days, M shows 1,700, a rate of sales that never was.

{% include figure.html name="ft-average" caption="The sales jump. The average over seven days comes down along a straight line and arrives a week later." %}

**Check.** 7 · 86 = 602, which is the drop of 600 but for rounding. ✓

**Answer:** (a) (f(x) − f(x − 7))/7. (b) A better day has dropped out. (c) Constant with seven days, wobbling with five. (d) A straight fall for seven days, then level at 1,400.

</details>

### Stretch

**11.** Equations in which the unknown function stands under the integral. Find all continuous f, or show that there is none. *Hint: differentiate, and then do not forget to put in a value.*

- (a) $$\displaystyle\int_2^x f(t)\,dt = x^2 - 4$$ for all x
- (b) $$\displaystyle\int_1^x f(t)\,dt = x^2$$ for all x
- (c) $$f(x) = 1 + 2\displaystyle\int_0^x f(t)\,dt$$ for all x. In which situation would you meet such an equation?
- (d) $$\displaystyle\int_0^x f(t)\,dt = f(x)^2$$ for all x > 0, where f is positive and has a derivative

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Differentiate: f(x) = 2x. Test: $$\bigl[t^2\bigr]_2^x = x^2 - 4$$ ✓.

(b) Differentiating gives f(x) = 2x again. But then the integral is x² − 1 and not x². There is no such f, and one look shows why: at x = 1 the left side is 0 and the right side is 1. The derivative does not see the constant. So the value at one place has to be tested as well.

(c) f′ = 2f, and at x = 0 the integral is 0, so f(0) = 1. The function that is twice its own rate is $$f(x) = e^{2x}$$. Test: $$1 + 2 \cdot \tfrac12(e^{2x} - 1) = e^{2x}$$ ✓. The sentence reads: what is there now is what was there at the start, plus everything that has grown, and it grows in proportion to what is there. Money with interest, cells, a rumour. (That there is no other solution follows from the quotient f/$$e^{2x}$$, whose derivative is 0.)

(d) Differentiate, on the right with the chain rule: f = 2f · f′. f is positive, so divide: f′ = ½ and f = x/2 + C. Near x = 0 the integral goes to 0, so f(x)² does, and C = 0. Test: the integral of t/2 from 0 to x is x²/4 = (x/2)² ✓.

**Check.** (d) At x = 6: the triangle ½ · 6 · 3 = 9, and f(6)² = 3² = 9. ✓

**Answer:** (a) 2x. (b) None. (c) $$e^{2x}$$. (d) x/2.

</details>

**12.** Three functions that test the small print, on the stretch from −1 to 1.

- (a) s(x) = −1 for x < 0, s(0) = 0, s(x) = 1 for x > 0. Find the area A(x) from 0 to x. Is it an antiderivative of s? Can there be another one?
- (b) $$F(x) = x^2\sin\tfrac1x$$ with F(0) = 0. Show that F has a derivative at every place, 0 included, and that this derivative is not continuous at 0. Does the second half hold for it all the same?
- (c) The function of Problem 12 in the last lesson: 1/q at a fraction p/q, 0 at all other places. All its integrals are 0. What is its A? At which places is A′(x) = f(x)?
- (d) Put it in order: which of "f is continuous", "f is integrable" and "f has an antiderivative" follow from which?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For x > 0 the area is x, for x < 0 it is (−1) · x counted backwards, so −x: together $$A(x) = \lvert x\rvert$$. It has a corner at 0 and no slope there. So it is not an antiderivative on the whole stretch. Another one would have to be −x + C on the left and x + D on the right. It must be continuous, so C = D, and the corner is back. There is none. An integral exists, an antiderivative does not.

(b) Away from 0 the rules give $$F' = 2x\sin\tfrac1x - \cos\tfrac1x$$. At 0 use the definition: $$\tfrac{F(h) - F(0)}{h} = h\sin\tfrac1h$$ goes to 0, between the walls ±h. So F′(0) = 0. But near 0 the term $$\cos\tfrac1x$$ swings between −1 and 1 without end, so F′ does not go to 0 there. F′ is bounded and has one bad place. Put one very short piece around it. The doubt there is small, and on the rest F′ is continuous. So it is integrable, as sin(1/x) was in Problem 4 (e) of the last lesson. The second proof of this lesson asks for no more: the integral of F′ from −1 to 1 is F(1) − F(−1) = 2 sin 1 = 1.683.

(c) A(x) = 0 for all x, so A′ = 0 everywhere. This equals f at the places that are not fractions, and those are exactly the places where f is continuous. There the first half promises it. At each fraction it is wrong. About a place where f is not continuous the first half says nothing, and it can also go well there: the function F′ of (b) is not continuous at 0, and yet the slope of its area at 0 is F′(0).

(d) From "continuous" both others follow. "Integrable" does not give an antiderivative: (a). An antiderivative does not give continuity: (b). (It does not even give integrability. The derivative of $$x^2\sin\tfrac{1}{x^2}$$ has no bound near 0.)

**Check.** (b) F is odd, because x² is even and the sine of 1/x is odd. So F(−1) = −sin 1, and the difference is 2 sin 1. ✓

**Answer:** (a) $$\lvert x\rvert$$, no, no. (b) Yes: 2 sin 1. (c) A = 0, right wherever f is continuous. (d) Only "continuous" gives the other two.

</details>

**13.** The same theorem without any limit. For a sequence $$F_0, F_1, F_2, \dots$$ let ΔF be the sequence of its differences, $$\Delta F_k = F_{k+1} - F_k$$.

- (a) Show that $$\displaystyle\sum_{k=a}^{b-1} \Delta F_k = F_b - F_a$$. Which words of this lesson correspond to Δ, to Σ and to F?
- (b) What are the differences of $$2^k$$? Which function plays this part in calculus?
- (c) Find the differences of k(k − 1) and of k(k − 1)(k − 2). Use them to get a formula for 0² + 1² + … + (n − 1)² without induction. *Hint: k² = k(k − 1) + k.*
- (d) A program runs through n rounds, and round k takes $$k \cdot 2^k$$ steps, for k from 0 to n − 1. Find the total. *Hint: try $$F_k = (k + c) \cdot 2^k$$.*

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Written out, the sum is

$$\begin{aligned} &(F_{a+1} - F_a) + (F_{a+2} - F_{a+1}) \\ &\quad + \dots + (F_b - F_{b-1}) \end{aligned}$$

and it collapses. Δ is the derivative, Σ is the integral, and F is the antiderivative. The upper limit is b − 1, because the last difference begins there and ends at b.

(b) $$2^{k+1} - 2^k = 2^k$$. The sequence is its own difference, as $$e^x$$ is its own derivative. So $$1 + 2 + 4 + \dots + 2^{n-1} = 2^n - 1$$, in one line.

(c) (k + 1)k − k(k − 1) = 2k. And (k + 1)k(k − 1) − k(k − 1)(k − 2) = k(k − 1) · 3. These products are the powers of this calculus: the exponent comes down, and the degree falls by one. So k has the antiderivative k(k − 1)/2, and k(k − 1) has k(k − 1)(k − 2)/3. With k² = k(k − 1) + k,

$$\begin{aligned} \sum_{k=0}^{n-1} k^2 &= \frac{n(n-1)(n-2)}{3} + \frac{n(n-1)}{2} \\[4pt] &= \frac{n(n-1)(2n-1)}{6} \end{aligned}$$

This is the formula of [lesson 5.3](/math/advanced-algebra/sums-worth-knowing/), up to n − 1.

(d) The difference of $$(k + c) \cdot 2^k$$ is

$$\begin{aligned} &2\,(k + 1 + c) \cdot 2^k - (k + c) \cdot 2^k \\ &\qquad = (k + 2 + c) \cdot 2^k \end{aligned}$$

It should be $$k \cdot 2^k$$, so c = −2. The total is $$F_n - F_0 = (n - 2) \cdot 2^n + 2$$. For large n that is about twice as much as the last round alone, which takes $$(n - 1) \cdot 2^{n-1}$$ steps.

**Check.** (d) n = 4: 0 + 2 + 8 + 24 = 34, and 2 · 16 + 2 = 34. ✓

**Answer:** (a) It collapses. (b) $$2^k$$ itself, like eˣ. (c) n(n − 1)(2n − 1)/6. (d) (n − 2) · 2ⁿ + 2.

</details>

## In a paper

Mukund Sundararajan, Ankur Taly and Qiqi Yan, "Axiomatic Attribution for Deep Networks", *Proceedings of the 34th International Conference on Machine Learning*, 2017. The method in it is called Integrated Gradients, and it is in the standard toolbox of people who want to know *why* a network gave an answer.

**The question.** A network looks at a photograph, or at the data of a person who wants a loan, and gives a number F(x). The input x is a list of features $$x_1, \dots, x_n$$. The authors want to share out the answer among them:

> We study the problem of attributing the prediction of a deep network to its input features

Such a share is always a comparison. So they need a second input x′, the *baseline*, which stands for "nothing there", for example a black image. The change F(x) − F(x′) is what has to be shared out.

**Why not the derivative?** The first idea is to ask how fast F reacts to each feature *at the input*, and to multiply by the feature. The paper shows with one line why this fails. Write ReLU(z) for the larger of z and 0, and take f(x) = 1 − ReLU(1 − x), the baseline 0 and the input 2:

> The function changes from 0 to 1, but because f becomes flat at x = 1, the gradient method gives attribution of 0 to x.

Somebody who stands on the flat pass and asks the ground "how did I get up here?" gets the answer "you did not". A slope at one place does not know the road.

**Their repair is this lesson.** Walk in a straight line from x′ to x, look at the slope all along the way, and integrate:

$$\text{share}_i = (x_i - x_i') \int_0^1 s_i(\alpha)\,d\alpha$$

Here α runs from 0 (baseline) to 1 (input), and $$s_i(\alpha)$$ says how fast F reacts at that place of the way if only feature i is moved. (It is the partial derivative of [lesson 9.9](/math/differential-calculus/linear-approximation-and-error-propagation/), and the paper writes it with the same sign, $$\tfrac{\partial F}{\partial x_i}$$.)

**Why the shares add up.** Along the way F is a function of α alone. In a short step dα, feature i moves by $$(x_i - x_i')\,d\alpha$$ and changes F by $$s_i$$ times as much. For small steps such changes simply add up. That is the differential of lesson 9.9, there with two letters and here with n. So the sum of all the integrands is the rate of F along the way, and the integral of a rate is the net change:

$$\text{share}_1 + \dots + \text{share}_n = F(x) - F(x')$$

The paper calls this *completeness* and says about its Proposition 1 that it "instantiates the fundamental theorem of calculus for path integrals". The proposition reads:

> If F : Rⁿ → R is differentiable almost everywhere then [the sum of the shares] = F(x) − F(x′)

A footnote explains the words "almost everywhere": F is continuous everywhere, and its rates satisfy "Lebesgue's integrability condition, i.e., the set of discontinuous points has measure zero". **Measure zero** means that the exceptional places can be covered by pieces whose total length is as small as you like.

{% include figure.html name="ft-path" caption="The way from the baseline to the input (3, 1) for the network of the paper's Figure 7. In the shaded part the network answers, outside it is silent. The way enters it exactly halfway." %}

**Work it.**

- (a) For the function f above, compute the share of x from the baseline 0 to the input 2.
- (b) The paper's Figure 7 has a network with two features, $$F(x_1, x_2) = \text{ReLU}\bigl(\text{ReLU}(x_1) - 1 - \text{ReLU}(x_2)\bigr)$$, the baseline (0, 0) and the input (3, 1). Compute both shares. The figure says 1.5 and −0.5.
- (c) On a computer the integral becomes a sum. The paper's formula (3) takes m steps and the slope at the *end* of each. It says: "somewhere between 20 and 300 steps are enough to approximate the integral (within 5%)". Test it for the input (2.5, 0.8) with m = 20. How would you notice the error if you did not know the true shares?
- (d) Here is a function that tests the proposition. The **devil's staircase** D goes from D(0) = 0 to D(1) = 1. On the middle third of the stretch it is level, at the height ½. On the middle thirds of the two remaining parts it is level at ¼ and at ¾. On the middle thirds of the four remaining parts it is level at ⅛, ⅜, ⅝ and ⅞, and so on without end. It is continuous, because the steps between neighbouring levels become as small as you like. How long are all the level pieces together? What is the share of x for the baseline 0 and the input 1? Compare with the proposition.
- (e) The paper promises more: two networks that compute the same function always get the same shares. Take the larger of two numbers, written once as $$x_2 + \text{ReLU}(x_1 - x_2)$$ and once as $$x_1 + \text{ReLU}(x_2 - x_1)$$. Programs count the slope of ReLU at 0 as 0. Find the shares for the baseline (0, 0) and the input (1, 1).

{% include figure.html name="ft-stairs" caption="The devil's staircase. It is level almost everywhere, it never jumps, and it climbs from 0 to 1." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For x < 1 the function is f = x with the slope 1. For x > 1 it is 1 with the slope 0. The way is x = 2α, so the slope is 1 up to α = ½ and 0 after it. The share is 2 · ½ = 1, and that is f(2) − f(0). ✓

(b) On the way the features are 3α and α. The network answers when 3α − 1 − α > 0, so for α > ½. There it reacts to x₁ with the slope 1 and to x₂ with −1. Before that both slopes are 0. So the shares are 3 · ½ = 1.5 and 1 · (−½) = −0.5. Together 1, and F(3, 1) = 1. ✓ The minus says: the second feature spoke against the answer.

(c) The network answers when 1.7α > 1, so for α > 0.588. The exact shares are 2.5 · 0.4118 = 1.029 and −0.8 · 0.4118 = −0.329, together 0.700 = F(2.5, 0.8). With 20 steps the ends k/20 lie beyond 0.588 for k = 12 to 20. That is 9 of 20. The shares become 1.125 and −0.36, and their sum is 0.765, off by 9 per cent. The slope jumps in the middle of a step, and the sum counts this step in full. You notice it because the sum of the shares must be F(x) − F(x′), two values that you have anyway. The paper recommends exactly this test, and tells you to take more steps if it fails. So the test is worth more than the number 20.

(d) One third, then two pieces of a ninth, then four of a twenty-seventh: a geometric series,

$$\frac13 + \frac29 + \frac4{27} + \dots = \frac{1/3}{1 - 2/3} = 1$$

The level pieces fill the whole length. What is left over has the length 0. So D is differentiable almost everywhere, with the slope 0. It is continuous. Its slope is discontinuous at most at the places left over, and they have measure zero. Every condition of the proposition and of its footnote holds. The integral of the slope is 0, so the share of x is 0. But D(1) − D(0) = 1. *The proposition, as it is printed, is not true.*

Our second proof shows where it breaks. It needed F′ = f at *every* place. Here the whole climb takes place at the exceptional places, which have no length. What is missing is a limit for the steepness, as in [lesson 9.14](/math/differential-calculus/the-mean-value-theorem/): if F never changes by more than K times the distance, a set without length cannot hide a climb. Networks made of ReLUs and sigmoids have such a K. So where the authors use the method, the shares do add up, and only the sentence is too generous. (Whether each single share is the right one is another question. Part (e) is about that.)

(e) The way is $$x_1 = x_2 = \alpha$$, so the inside of the ReLU is 0 all along, and its slope is counted as 0. The first form reacts only to x₂, which gives the shares 0 and 1. The second gives 1 and 0. One function, two answers. The promise fails because the *whole way* runs along the edge on which the function has no slope. An edge has no area in the plane, so "almost everywhere" does not see it. A fair answer would be ½ and ½. This is not far-fetched: networks take the largest of several neighbouring pixels all the time, and in an even patch of an image these pixels are equal.

</details>

**Four things for a reader.**

- **Shares that add up to a total are the fundamental theorem in disguise.** Look for the way that is walked and for the rate along it.
- **Use the balance as a test.** Start and end are known. A sum of a thousand pieces that does not match them is wrong, and you need no expert to see it.
- **Stop at the words "almost everywhere".** Ask where the exceptions are, whether the way can run along them, and whether something can happen in them.
- **A slope at the goal does not explain the way there.** This holds for networks, for company figures and for mountain roads.

## In code

Optional. Nothing later depends on it.

The program computes the shares of part (c) with the paper's formula, once with the slope at the end of each step and once in its middle.

```python
def network(x1, x2):
    """The network f of the paper's Figure 7."""
    relu = lambda z: max(z, 0)
    return relu(relu(x1) - 1 - relu(x2))


def slopes(x1, x2):
    """How fast the network answers to x1 alone and to x2 alone."""
    on = network(x1, x2) > 0
    return (1, -1) if on else (0, 0)


def shares(x, steps, where):
    """The paper's formula (3). where = 1: ends of the steps, 0.5: middles."""
    total = [0, 0]
    for k in range(steps):
        a = (k + where) / steps
        for i, slope in enumerate(slopes(a * x[0], a * x[1])):
            total[i] += x[i] * slope / steps
    return total


if __name__ == "__main__":
    x = (2.5, 0.8)
    change = network(*x) - network(0, 0)
    print(f"the network changes by {change:.3f}")
    print("steps   place    share 1  share 2      sum   error")
    for steps in (20, 100, 300, 10000):
        for where, name in ((1, "end"), (0.5, "middle")):
            s = shares(x, steps, where)
            off = sum(s) / change - 1
            print(f"{steps:5}   {name:6} {s[0]:9.4f} {s[1]:8.4f}"
                  f" {sum(s):8.4f} {off:7.1%}")
```

```text
the network changes by 0.700
steps   place    share 1  share 2      sum   error
   20   end       1.1250  -0.3600   0.7650    9.3%
   20   middle    1.0000  -0.3200   0.6800   -2.9%
  100   end       1.0500  -0.3360   0.7140    2.0%
  100   middle    1.0250  -0.3280   0.6970   -0.4%
  300   end       1.0333  -0.3307   0.7027    0.4%
  300   middle    1.0333  -0.3307   0.7027    0.4%
10000   end       1.0295  -0.3294   0.7001    0.0%
10000   middle    1.0295  -0.3294   0.7001    0.0%
```

The formula of the paper needs more than 20 steps here. The middles do better at first, and then both suffer from the same thing: the slope jumps, and one step has to be counted in full or not at all. So the error shrinks only like one step, as 1/m, and not like the square of it. Smooth functions behave better, and lesson 10.9 will say how much.

**Your turn.** Write the devil's staircase as a function that calls itself: on the left third it is half of itself, three times as fast. The same on the right third, but half a unit higher. Then cut the stretch into 3, 9, 81, 729 and 6,561 equal pieces. On how many does the staircase climb at all? How long are these pieces together, and how much do they climb? Use fractions, so that the thirds are exact.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from fractions import Fraction


def stairs(x, depth=40):
    """The devil's staircase, for x from 0 to 1."""
    if depth == 0 or x in (0, 1):
        return Fraction(x)
    if x < Fraction(1, 3):
        return stairs(3 * x, depth - 1) / 2
    if x > Fraction(2, 3):
        return Fraction(1, 2) + stairs(3 * x - 2, depth - 1) / 2
    return Fraction(1, 2)


print("pieces  climbing  their length  their climb")
for n in (1, 2, 4, 6, 8):
    N = 3**n
    ends = [stairs(Fraction(k, N)) for k in range(N + 1)]
    rises = [v - u for u, v in zip(ends, ends[1:]) if v > u]
    print(f"{N:6} {len(rises):9} {len(rises) / N:13.3f}"
          f" {float(sum(rises)):12.3f}")
```

```text
pieces  climbing  their length  their climb
     3         2         0.667        1.000
     9         4         0.444        1.000
    81        16         0.198        1.000
   729        64         0.088        1.000
  6561       256         0.039        1.000
```

The third column goes to 0, the last one stays at 1. The staircase does all its climbing on pieces that together have less and less length. Any sum of slopes that is taken with a fixed number of random readings will almost surely find only level ground.

</details>
