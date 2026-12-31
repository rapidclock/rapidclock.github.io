---
title: "Antiderivatives"
description: "A sensor on a bridge says that the pier has moved by 80 centimetres in an earthquake. The pier stands where it always stood. The program has integrated twice without a mistake, and the answer is still wrong, because a rate does not know everything. You learn to read the table of derivatives backwards, to rewrite a function until the table fits, to guess, differentiate and repair, to find the constants from what is known about the start, the end or both ends, and to say which errors shrink and which grow when you integrate."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/integral-calculus/the-fundamental-theorem-of-calculus/
  - /math/differential-calculus/exponentials-and-logarithms/
  - /math/differential-calculus/trigonometric-inverse-and-hyperbolic-functions/
  - /math/trigonometry/angle-sums/
next:
  - /math/integral-calculus/substitution/
---

## The problem

A sensor sits on the pier of a road bridge. It measures acceleration. One night the ground shakes for 20 seconds, then everything is still, and in the morning the sensor delivers its record in metres per second squared:

$$1.5\cos(2.5\pi t) + 0.004 \qquad (0 \le t \le 20)$$

The office wants to know how far the pier has moved, at most and in the end. Acceleration is the derivative of the velocity, and the velocity is the derivative of the position. So the derivative has to be undone, twice.

- **Ana** drops the tiny 0.004 and works through the wave. The velocity is 0.191 sin(2.5πt), the position is −0.0243 cos(2.5πt). "It has swung by 2.4 centimetres to each side," she says. Then she puts in t = 0 and gets −2.4 centimetres. So the pier was somewhere else *before* the ground began to move?
- **Ben** feeds the whole record into a program. It reports that the pier is displaced by 80 centimetres at the end, and recommends closing the bridge.
- **Chen** drives there with a tape measure. The pier stands where it always stood.

Neither Ana nor Ben has made a mistake in the calculation. You can differentiate both results twice, and out comes what they started with. Still one is odd and the other is absurd. An acceleration does not contain everything that they wanted to know. What is missing, and where do you get it?

{% include figure.html name="ad-quake" caption="Above: the record of the sensor. The offset of 0.004 cannot be seen. Below: the position that the program makes of it, and the true one." %}

## Building the idea

### Step 1: A question that you can always check

[Lesson 10.3](/math/integral-calculus/the-fundamental-theorem-of-calculus/) turned every integral into a search: find a function F with F′ = f. Searching is harder than differentiating. For derivatives there are rules that always work. For antiderivatives there is a table, some tricks, and no guarantee. But there is one comfort, and it is large: *every answer can be tested in a minute.* Differentiate it. If f comes out, you are right, no matter how you found it.

All antiderivatives of f together are written with an integral sign without limits, the **indefinite integral**:

$$\int 3x^2\,dx = x^3 + C$$

The C is there because x³ + 5 and x³ − 100 have the same derivative. By [lesson 9.14](/math/differential-calculus/the-mean-value-theorem/) there are no others, as long as x runs through one unbroken stretch.

Do not confuse the two signs. $$\displaystyle\int_0^2 3x^2\,dx = 8$$ is a number. $$\displaystyle\int 3x^2\,dx$$ is a whole family of functions.

### Step 2: The constant is a missing reading

In a school book the "+ C" looks like a politeness. It is information. The rate says how things change. C says where they started, and *no rate knows that*.

A stone falls with the acceleration −9.8. Undo the derivative once and then again:

$$\begin{aligned} v &= -9.8\,t + C \\ y &= -4.9\,t^2 + C\,t + D \end{aligned}$$

Two steps back, two constants. C is the velocity at t = 0 and D is the height at t = 0. The same acceleration belongs to a stone that is dropped, one that is thrown up and one that is hurled down from a tower. To know which one it is, you need two readings from somewhere else.

They need not be readings at the start. A plank that rests on two supports has a known height at *both ends*. A lift is known to stand still at the *end*. Each fact gives one equation, and you need as many facts as you have constants. Not any two will do: two facts about the velocity say nothing about D.

This settles Ana's puzzle. The pier was at rest when the shaking began, and sin 0 = 0, so her first constant is 0. It was also at the place 0. But at t = 0 her cosine term is not 0, it is −0.0243. So D has to be +0.0243, and x = 0.0243 · (1 − cos 2.5πt). With the stone the constants *were* the values at the start, because all other terms were 0 there. In general the constant is the value at the start minus what the other terms give there. It swung between 0 and 4.9 centimetres and came back.

Try it with a few functions. The little strokes show the slope f(x) at each place. Every curve that follows them is an antiderivative. Move the point that the curve has to pass, and the family has only one member left.

{% include viz.html type="function-plot" family="flow" caption="A field of slopes. Each antiderivative follows the strokes. One known point picks one curve." %}

### Step 3: The table, read from right to left

| f(x) | F(x) | for |
| --- | --- | --- |
| xⁿ | xⁿ⁺¹/(n + 1) | n ≠ −1 |
| 1/x | $$\ln\lvert x\rvert$$ | x ≠ 0 |
| eˣ | eˣ | all x |
| aˣ | aˣ/ln a | a > 0, a ≠ 1 |
| cos x | sin x | all x |
| sin x | −cos x | all x |
| 1/cos² x | tan x | cos x ≠ 0 |
| cosh x | sinh x | all x |
| sinh x | cosh x | all x |
| 1/(1 + x²) | arctan x | all x |
| 1/√(1 − x²) | arcsin x | −1 < x < 1 |
| 1/√(1 + x²) | arsinh x | all x |

The first two lines belong together. The power rule gives everything but $$x^{-1}$$, where it would divide by 0, and just there the logarithm fills the gap. The lines with arctan and arcsin are the surprise that lesson 9.7 announced. A fraction or a root, with no angle in sight, has an *angle* as its antiderivative. In the last line only a sign is different, and the angle is gone: arsinh x is a logarithm, $$\ln(x + \sqrt{x^2 + 1})$$.

The absolute value in $$\ln\lvert x\rvert$$ is needed for negative x. There ln x does not exist, but ln(−x) does, and its derivative is $$\tfrac{-1}{-x} = \tfrac1x$$.

{% include figure.html name="ad-log" caption="Left: 1/x on both sides of 0. Right: its antiderivatives. The two branches do not touch, so each may have a constant of its own." %}

### Step 4: Sums go through, products do not

The rules of lesson 9.3 for sums and for constant factors can be read backwards. So you may integrate term by term and pull numbers out. There is *no* such rule for products, quotients or chains. The first question is therefore always the same: **can I rewrite f as a sum of things from the table?**

| given | rewritten |
| --- | --- |
| (x² + 1)²/x | x³ + 2x + 1/x |
| (x + 2)/√x | $$x^{1/2}$$ + 2$$x^{-1/2}$$ |
| sin² x | ½ − ½ cos 2x |
| tan² x | 1/cos² x − 1 |
| x²/(1 + x²) | 1 − 1/(1 + x²) |
| sin 3x · sin 5x | ½ cos 2x − ½ cos 8x |

Expand brackets. Divide by a single term. Turn roots into powers. Turn squares and products of waves into single waves with [lesson 6.8](/math/trigonometry/angle-sums/). If the top of a fraction is as large as the bottom, divide first. For the fifth line,

$$\int \frac{x^2}{1 + x^2}\,dx = x - \arctan x + C$$

None of this is calculus. Most of the work in finding an antiderivative is algebra that you do *before* you write the first integral.

### Step 5: A line inside

If F′ = f, what is an antiderivative of f(ax + b)? Try F(ax + b). The chain rule gives f(ax + b) · a, a factor a too many. It is a constant, so it can be divided out:

$$\int f(ax + b)\,dx = \frac1a\,F(ax + b) + C$$

With this one line the table grows by a large family. Four members that you will meet all the time:

$$\begin{aligned} \int e^{-kt}\,dt &= -\frac1k\,e^{-kt} + C \\[4pt] \int \cos(\omega t + \varphi)\,dt &= \frac1\omega\,\sin(\omega t + \varphi) + C \\[4pt] \int \frac{dx}{ax + b} &= \frac1a\,\ln\lvert ax + b\rvert + C \\[4pt] \int \frac{dx}{r^2 + x^2} &= \frac1r\,\arctan\frac xr + C \end{aligned}$$

The last one is worth a second look. Divide top and bottom by r², and you have $$\tfrac{1}{r^2} \cdot \tfrac{1}{1 + (x/r)^2}$$. Inside stands x/r, so the factor is r. Together 1/r.

**This works only for a line.** For $$e^{x^2}$$ the chain rule gives a factor 2x too many, and you cannot divide 2x out of an antiderivative, because it does not stand still while you differentiate.

### Step 6: Guess, differentiate, repair

Often you can see *roughly* what F must be. Then write it down, differentiate it, and look at what is wrong.

**A wrong number.** For $$x\sqrt{x^2 + 1}$$ guess $$(x^2 + 1)^{3/2}$$. The derivative is $$\tfrac32 (x^2 + 1)^{1/2} \cdot 2x = 3x\sqrt{x^2 + 1}$$. Three times too much. So F = ⅓ $$(x^2+1)^{3/2}$$.

**A term too many.** For ln x guess x ln x. The product rule gives ln x + 1. The 1 is too much, and its antiderivative is x. Take it off:

$$\int \ln x\,dx = x\ln x - x + C$$

For $$x\,e^{-x}$$ guess $$-x\,e^{-x}$$. The derivative is $$x\,e^{-x} - e^{-x}$$. The surplus $$-e^{-x}$$ has the antiderivative $$e^{-x}$$. Take it off: $$F = -x\,e^{-x} - e^{-x}$$.

**A sine and a cosine.** For $$e^{-t}\sin 2t$$ no single guess works, but both $$e^{-t}\sin 2t$$ and $$e^{-t}\cos 2t$$ turn into mixtures of the two when they are differentiated. So try $$e^{-t}(A\sin 2t + B\cos 2t)$$ and find A and B. The derivative is

$$e^{-t}\bigl((-A - 2B)\sin 2t + (2A - B)\cos 2t\bigr)$$

It should be sin alone: −A − 2B = 1 and 2A − B = 0. So A = −⅕ and B = −⅖.

In each case you repaired with a *number* or with a *term that you can integrate*. If the repair needs a factor with x in it, the guess was of the wrong kind. The next two lessons turn the first two repairs into methods: substitution and integration by parts.

### Step 7: What grows and what shrinks

Now Ben's 80 centimetres. Look at what two antiderivatives do to the parts of a record:

| acceleration | velocity | position |
| --- | --- | --- |
| A cos ωt | A/ω | A/ω² |
| offset c | ct | ½ct² |

The wave is divided by ω each time. Here ω = 7.85, so 1.5 becomes 0.191 and then 0.0243. A faster wave shrinks even more. The offset is no wave. It grows, first like t and then like t². After 20 seconds, ½ · 0.004 · 400 = 0.8 metres.

This is the mirror image of the trap in lesson 9.7. *Differentiating enlarges what is fast and hides what is slow. Integrating enlarges what is slow and hides what is fast.* The error in a record of positions that ruins the acceleration is a quick tremor. The error in a record of accelerations that ruins the position is a slow drift, one that is far too small to be seen.

What can be done? Use a fact that the record does not contain. After 20 seconds the ground is at rest, so the velocity must be 0. Ben's velocity is 0.004 · 20 = 0.08 metres per second. This one number shows that there is an offset, and how large it is: 0.08/20 = 0.004. Take it off, and the pier is back in its place.

{% include figure.html name="ad-drift" caption="One integration and two. The wave gets smaller, the offset gets larger. The velocity at the end, where the ground is known to be at rest, gives the offset away." %}

## Where the formula comes from

**Why the list is complete.** Suppose F and G are both antiderivatives of f on one stretch. Then F − G has the derivative 0 everywhere, and by the mean value theorem it does not change between any two places. So "+ C" is not a habit but a theorem. It needs the *one stretch*. The function that is ln x + 3 on the right of 0 and ln(−x) − 8 on the left has the derivative 1/x at every place where 1/x exists. Two stretches, two constants.

**Where the factorials come from.** [Lesson 4.2](/math/exponentials-and-logarithms/the-number-e/) computed e from layers, 1 + 1 + ½ + ⅙ + 1/24 + …, and explained them as interest on interest. There the sizes ⅙ and 1/24 had to be believed. Now you can produce them.

The function eˣ is its own derivative and has the value 1 at 0. By the fundamental theorem that is the same as

$$e^x = 1 + \int_0^x e^t\,dt$$

The unknown function stands on both sides. Start with a rough idea of it, put that in on the right, and see what comes out on the left. Then put *that* in. The roughest idea is that nothing grows: 1.

$$\begin{aligned} &1 + \int_0^x 1\,dt = 1 + x \\[4pt] &1 + \int_0^x (1 + t)\,dt = 1 + x + \frac{x^2}{2} \\[4pt] &1 + \int_0^x \left(1 + t + \frac{t^2}{2}\right)dt \\[4pt] &\qquad = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} \end{aligned}$$

Each round integrates the last layer once more. The power goes up by one, and one divides by the new exponent: first by 2, then by 3, then by 4. After n rounds one has divided by 2 · 3 · … · n, which is n!. In the language of the bank: the first layer is what the capital earns, the second is what these earnings earn, and so on. For x = 1 the sizes are 1, 1, ½, ⅙, 1/24. ✓

For a positive x every round gives a larger function, and never one above eˣ: if the function that is put in lies below $$e^t$$, then what comes out lies below $$e^x$$, by the rule of comparison. How fast the gap closes is a matter for Stage 11.

{% include figure.html name="ad-layers" caption="The rounds of the integral equation for x from 0 to 2. Each curve is 1 plus the area under the one before. They climb towards eˣ from below." %}

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Every line of the table is a derivative that you know, turned round. If you have forgotten whether it is +cos or −cos, or whether to multiply by a or to divide, do not search your memory. Differentiate what you have, and look.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The sag of a plank

In [lesson 9.3](/math/differential-calculus/powers-multiples-and-sums/) a loaded shelf sagged along the curve k · (L³x − 2Lx³ + x⁴). The formula fell from the sky. Here is how one gets it, for a plank of L = 3 metres that lies across a ditch and carries sandbags, 800 newtons on each metre.

The theory of bending says two things. The load tries to bend the plank at the distance x from one end with the moment M = ½w · x(L − x), where w is the load per metre. And the plank gives way with a bend, a second derivative, of −M/B. The number B is its stiffness, here 30,000 newton square metres. (y is the sag in metres, counted downwards.) So

$$\begin{aligned} y'' &= -\frac{800}{2 \cdot 30{,}000}\,(3x - x^2) \\[4pt] &= -\frac{1}{75}\,(3x - x^2) \end{aligned}$$

**Asked.** (a) What is the curve of the plank? (b) How deep is the sag in the middle? (c) How steep is the plank at its ends? (d) What does a third support in the middle do, if one takes each half as a plank by itself?

**Plan.** Integrate twice. That brings two constants. The plank lies on its supports, so y(0) = 0 and y(3) = 0. Two facts for two constants.

**Work.** (a) First once, then again:

$$\begin{aligned} y' &= -\frac{1}{75}\left(\frac{3x^2}{2} - \frac{x^3}{3}\right) + C \\[4pt] y &= -\frac{1}{75}\left(\frac{x^3}{2} - \frac{x^4}{12}\right) + C\,x + D \end{aligned}$$

At x = 0 everything but D is 0, so D = 0. At x = 3 the bracket is 13.5 − 6.75 = 6.75. So 0 = −0.09 + 3C and C = 0.03. That is

$$y = 0.03\,x - \frac{x^3}{150} + \frac{x^4}{900}$$

Take out the factor 1/900: y = (27x − 6x³ + x⁴)/900. With L = 3 the bracket is L³x − 2Lx³ + x⁴. ✓ It is the formula of lesson 9.3.

(b) y(1.5) = 0.045 − 0.0225 + 0.005625 = 0.028125 metres, or 28 millimetres.

(c) y′(0) = C = 0.03. The constant of the first integration is the slope at the left end: 3 centimetres to a metre, or 1.7°. At the other end it is −0.03, by symmetry.

(d) The sag goes with L⁴. Half the length has a sixteenth of the sag: 1.8 millimetres.

**Close.** Differentiate y twice: −x/25 + x²/75, and this is −(3x − x²)/75. ✓ The plank bends most in the middle and not at all at the ends, because y″ is 0 there. That is how a plank on two supports looks: straight at the ends, and curved in between. Notice also that the second fact was one about the *far end*. The slope at the start, which is 0.03, was the result and not the input.

{% include figure.html name="ad-plank" caption="The plank with its sag drawn ten times too large. Two integrations leave two constants, and the two supports fix them." %}

### Example 2: Your move. A bottle that flies

A plastic bottle, partly filled with water, is pumped up and released. For the first 0.2 seconds the water shoots out at the bottom and drives the bottle up. Its acceleration in this time is 240 − 900t. After that it flies on its own, with the acceleration −9.8. (Leave out the resistance of the air. The real bottle stays lower.)

- (a) Find the velocity and the height during the first 0.2 seconds. How fast and how high is it when the water is gone?
- (b) Find the velocity and the height after that, as functions of the time s since the water was gone. Which facts fix the constants?
- (c) How high does it get? When does it hit the ground?
- (d) Somebody writes for the second part "v = −9.8s, because the constant is 0 at the start". What would the bottle do?

<details class="check" markdown="1">
<summary>Part (a): the drive</summary>

v = 240t − 450t² + C, and C = 0, because the bottle starts from rest. h = 120t² − 150t³, with h(0) = 0. At t = 0.2: v = 48 − 18 = 30 metres per second and h = 4.8 − 1.2 = 3.6 metres.

</details>

<details class="check" markdown="1">
<summary>Part (b): the flight</summary>

v = −9.8s + 30 and h = −4.9s² + 30s + 3.6. The constants are the values at the end of the first part. Neither the speed nor the height of a bottle can jump, so the second piece has to start where the first one stopped.

</details>

<details class="check" markdown="1">
<summary>Part (c): the top and the ground</summary>

At the top v = 0, so s = 30/9.8 = 3.06 seconds. h = 3.6 + 30²/19.6 = 3.6 + 45.9 = 49.5 metres. On the ground h = 0: 4.9s² − 30s − 3.6 = 0 gives s = (30 + √970.56)/9.8 = 6.24 seconds, 6.44 seconds after the start.

</details>

<details class="check" markdown="1">
<summary>Part (d): the wrong constant</summary>

The speed would jump from 30 to 0 at the moment when the water is gone, and the bottle would simply drop. At s = 0 the term −9.8s is 0, so the constant is the speed at the start of *this* piece, and that is 30. **How to notice:** compute the value at the joint from both sides. They must agree.

</details>

{% include figure.html name="ad-bottle" caption="Acceleration, velocity and height of the bottle in its first second. The acceleration jumps. The velocity has a corner there and no jump, and the height is smooth." %}

### Example 3: Off the usual path. The wheel that always wins

A programmer builds a wheel of fortune for a website. A click sets it spinning, and friction slows it down evenly. After a click of medium strength it turns with 9 − 1.5t radians a second, so it stops after 6 seconds. To draw the wheel, the program needs the angle at every moment.

**Asked.** Which angle has to be drawn at the time t? How far does the wheel turn in all? What happens if after 4 seconds a stronger brake sets in and the speed is 3 − 3(t − 4) from then on?

**The wrong turn.** "Angle is speed times time." So the program draws the angle

$$(9 - 1.5\,t) \cdot t = 9t - 1.5t^2$$

The wheel spins, slows down, turns *backwards* and stops exactly where it began. And it does so for every click, whether weak or strong. All visitors win the same prize.

**How to notice.** The speed is positive until the end, but the drawn wheel runs backwards from t = 3 on. Differentiate the drawn angle: 9 − 3t. That is not the speed that was ordered. By the product rule the derivative of ω(t) · t is ω + t · ω′, and the second term is the damage. Even simpler: at the end the speed is 0, so "speed times time" is 0, whatever happened before.

*Rate times time is an antiderivative only if the rate is constant.* The same slip makes a test tone rise twice as fast as it should, in Problem 8 of [lesson 9.7](/math/differential-calculus/trigonometric-inverse-and-hyperbolic-functions/). There the task "find a function whose rate is 2πf(t)" was left for this stage.

**Work.** The angle is an antiderivative of the speed:

$$\varphi(t) = 9t - 0.75\,t^2$$

At t = 6 that is 54 − 27 = 27 radians or 4.30 turns. A stronger click with 12 − 1.5t lasts 8 seconds and turns 48 radians. Different clicks, different prizes.

With the second brake the pieces have to be joined. At t = 4 the wheel stands at 36 − 12 = 24. After that

$$\varphi(t) = 24 + 3(t - 4) - 1.5\,(t - 4)^2$$

It stops at t = 5 at 25.5 radians, 4.06 turns. If the 24 is forgotten, the wheel jumps back by nearly four turns at the moment when the brake sets in.

**Close.** The mean speed of the first spin is 4.5, over 6 seconds: 27. ✓ Programs that draw moving things mostly do not use a formula at all. In every picture they add speed times the time since the *last* picture. That is a sum of thin columns, and it is right for the same reason: the rate is as good as constant for a sixtieth of a second, and not for six seconds.

{% include figure.html name="ad-wheel" caption="The angle of the wheel. Speed times time comes back to 0. The antiderivative rises to the end and gets level there." %}

## What people get wrong

**Integrating a product factor by factor.** "∫ x cos x dx = ½x² sin x." **How to notice:** differentiate. The product rule gives two terms, x sin x + ½x² cos x, and neither is the one you wanted.

**Dividing by an inner derivative that is not constant.** "$$\displaystyle\int e^{-x^2}dx = \tfrac{e^{-x^2}}{-2x}$$." **How to notice:** differentiate, and the quotient rule brings a second term. The trick of Step 5 is for lines only.

**Multiplying by a where one has to divide.** $$\displaystyle\int \cos 3x\,dx$$ is ⅓ sin 3x and not 3 sin 3x. **How to notice:** a faster wave has narrower humps, and so smaller areas.

**ln of everything that stands in a denominator.** "$$\displaystyle\int \tfrac{dx}{x^2} = \ln(x^2)$$." **How to notice:** only the power −1 leads to a logarithm. Write the fraction as a power first.

**Forgetting C, or giving it the value 0 without asking.** **How to notice:** put in the start. If the result is not what you know about the start, the constant is missing. For two derivatives you need two facts.

**Believing that two different-looking results cannot both be right.** sin²x and −cos²x both have the derivative 2 sin x cos x. **How to notice:** subtract them. If the difference is a constant, here 1, both are right.

**Trusting a double integral of a measured record.** **How to notice:** ask how large ½ct² gets for an offset c that you could not see in the data.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. Test every antiderivative by differentiating it.

### Warm-up

**1.** Straight from the table, term by term. Find all antiderivatives.

- (a) 4x³ − 6x + 5
- (b) 3√x + 2/x³
- (c) 5/x − 2eˣ
- (d) 3 cos x + 4 sin x
- (e) 10ˣ
- (f) 6/(1 + x²) − 1/√(1 − x²)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x⁴ − 3x² + 5x + C.

(b) As powers: $$3x^{1/2} + 2x^{-3}$$. So $$2x^{3/2} - x^{-2} + C$$.

(c) $$5\ln\lvert x\rvert - 2e^x + C$$.

(d) 3 sin x − 4 cos x + C. The sine is the one that brings the minus.

(e) $$\dfrac{10^x}{\ln 10} + C$$. For the base 10 a derivative brings the factor 2.303, so going back divides by it.

(f) 6 arctan x − arcsin x + C, for x between −1 and 1.

**Check.** (b) The derivative of $$-x^{-2}$$ is $$2x^{-3}$$ ✓, and that of $$2x^{3/2}$$ is $$3x^{1/2}$$ ✓.

**Answer:** As above. One C is enough for the whole sum, however many terms it has. Only in (c) there are two stretches, and the C on the left of 0 may be another one than the C on the right.

</details>

**2.** Rewrite first. The table has no line for any of these as they stand.

- (a) $$\dfrac{(x - 2)^2}{x}$$
- (b) $$\dfrac{x^3 + 1}{\sqrt x}$$
- (c) $$(2^x + 1)^2$$
- (d) $$\cos^2 x$$
- (e) $$\dfrac{x^2 - 1}{x^2 + 1}$$
- (f) $$\sin 2x\,\cos 6x$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x - 4 + \tfrac4x$$, so $$\tfrac{x^2}{2} - 4x + 4\ln\lvert x\rvert + C$$.

(b) $$x^{5/2} + x^{-1/2}$$, so $$\tfrac27 x^{7/2} + 2\sqrt x + C$$.

(c) $$4^x + 2 \cdot 2^x + 1$$, so $$\dfrac{4^x}{\ln 4} + \dfrac{2 \cdot 2^x}{\ln 2} + x + C$$.

(d) ½ + ½ cos 2x, so $$\tfrac x2 + \tfrac14\sin 2x + C$$. The ¼ is one half from the formula and one half from the line inside.

(e) The top is the bottom minus 2: $$1 - \tfrac{2}{x^2 + 1}$$, so x − 2 arctan x + C.

(f) By lesson 6.8, sin α cos β = ½(sin(α + β) + sin(α − β)). That is ½ sin 8x − ½ sin 4x. So $$-\tfrac{1}{16}\cos 8x + \tfrac18\cos 4x + C$$.

**Check.** (f) Differentiate: ½ sin 8x − ½ sin 4x ✓. At x = π/8 that is 0 − ½, and sin 45° · cos 135° = −½ ✓.

**Answer:** (a) x²/2 − 4x + 4 $$\ln\lvert x\rvert$$. (b) (2/7)$$x^{7/2}$$ + 2√x. (c) 4ˣ/ln 4 + 2·2ˣ/ln 2 + x. (d) x/2 + ¼ sin 2x. (e) x − 2 arctan x. (f) ⅛ cos 4x − (1/16) cos 8x. Each with + C.

</details>

**3.** A line inside.

- (a) $$(3x - 5)^4$$
- (b) $$\dfrac{1}{7 - 2x}$$
- (c) $$\sin(\pi t + 1)$$
- (d) $$\dfrac{1}{x^2 + 25}$$
- (e) $$\dfrac{1}{\sqrt{16 - x^2}}$$
- (f) $$\dfrac{1}{x^2 + 6x + 13}$$ *Hint: complete the square.*

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{(3x - 5)^5}{5} \cdot \tfrac13 = \tfrac{(3x - 5)^5}{15}$$.

(b) The line has the slope −2: $$-\tfrac12\ln\lvert 7 - 2x\rvert$$.

(c) $$-\tfrac1\pi\cos(\pi t + 1)$$.

(d) r = 5: $$\tfrac15\arctan\tfrac x5$$.

(e) Take 4 out of the root: $$\tfrac14 \cdot \tfrac{1}{\sqrt{1 - (x/4)^2}}$$. The line x/4 has the slope ¼, so divide by ¼. The two factors cancel: $$\arcsin\tfrac x4$$. This is different from (d), where one factor 1/r is left over.

(f) $$x^2 + 6x + 13 = (x + 3)^2 + 4$$. The line is x + 3 and r = 2: $$\tfrac12\arctan\tfrac{x + 3}{2}$$.

**Check.** (e) At x = 0 the function is ¼. The slope of arcsin(x/4) at 0 is ¼ ✓.

**Answer:** (a) (3x − 5)⁵/15. (b) −½ ln of the size of 7 − 2x. (c) −cos(πt + 1)/π. (d) ⅕ arctan(x/5). (e) arcsin(x/4). (f) ½ arctan((x + 3)/2). Each with + C.

</details>

**4.** Five claims from a study group. Judge each by differentiating, and repair the wrong ones.

- (a) $$\displaystyle\int x\,e^{x^2}dx = \tfrac12\,e^{x^2} + C$$
- (b) $$\displaystyle\int \sin^2 x\,dx = \tfrac13\sin^3 x + C$$
- (c) $$\displaystyle\int x\sin x\,dx = \sin x - x\cos x + C$$
- (d) $$\displaystyle\int \frac{dx}{1 + 4x^2} = \arctan 2x + C$$
- (e) $$\displaystyle\int \frac{dx}{1 + e^x} = x - \ln(1 + e^x) + C$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ½ · $$e^{x^2}$$ · 2x = x $$e^{x^2}$$. Right.

(b) The derivative is sin²x · cos x, a cosine too many. Wrong. Repair: sin²x = ½ − ½ cos 2x, so $$\tfrac x2 - \tfrac14\sin 2x + C$$.

(c) cos x − (cos x − x sin x) = x sin x. Right. Somebody had a good guess.

(d) The derivative is 2/(1 + 4x²). Twice too much. Repair: ½ arctan 2x.

(e) $$1 - \tfrac{e^x}{1 + e^x} = \tfrac{1}{1 + e^x}$$. Right, although one would hardly have found it. (Adding and taking away eˣ in the top is the trick behind it.)

**Check.** (b) At x = π/2 the claim has the slope 0, but the function is 1 there. One value is enough to refute.

**Answer:** (a), (c) and (e) are right. (b) x/2 − ¼ sin 2x. (d) ½ arctan 2x.

</details>

**5.** Find the function.

- (a) F′(x) = 6x² − 4 and F(1) = 7
- (b) y′ = 3/x for x < 0, and y(−e) = 2
- (c) y″ = 12x, y(0) = 1 and y(2) = 5
- (d) y″ = −4 sin 2x, y(0) = 3 and y′(0) = 0

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2x³ − 4x + C, and 2 − 4 + C = 7. So C = 9.

(b) y = 3 ln(−x) + C, because x is negative. At −e that is 3 + C = 2, so C = −1.

(c) y′ = 6x² + C, y = 2x³ + Cx + D. D = 1, and 16 + 2C + 1 = 5 gives C = −6. So y = 2x³ − 6x + 1.

(d) y′ = 2 cos 2x + C, and at 0 that is 2 + C = 0. So C = −2. y = sin 2x − 2x + D with D = 3. It is easy to write C = 0 here by habit. The slope at the start is 0, but the constant is not.

**Check.** (c) y(2) = 16 − 12 + 1 = 5 ✓.

**Answer:** (a) 2x³ − 4x + 9. (b) 3 ln(−x) − 1. (c) 2x³ − 6x + 1. (d) sin 2x − 2x + 3.

</details>

### In the wild

**6.** A landfill site has room for one million tonnes. The town brings 40,000 tonnes a year at present, and the amount grows by 3 per cent a year, as 40,000 · $$e^{0.03t}$$.

- (a) How long would the site last without growth?
- (b) How long does it last with growth?
- (c) At what rate does the rubbish arrive on the day when the site is full? And how much has come in the last twelve months before that day?
- (d) A recycling plant could take the growth away completely, but not the 40,000. The mayor says: "That is only 3 per cent." How many years is it worth?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 25 years.

(b) The amount after T years is the antiderivative at T minus its value at 0. A line stands in the exponent, so divide by 0.03:

$$\frac{40{,}000}{0.03}\left(e^{0.03T} - 1\right) = 1{,}000{,}000$$

$$e^{0.03T} = 1.75$$ and T = ln 1.75/0.03 = 18.7 years.

(c) At the end the rate is 40,000 · 1.75 = 70,000 tonnes a year. The amount of the last twelve months is an integral of the rate and a little less, because the rate was lower before. The exponential is smaller by the factor $$e^{-0.03} = 0.97045$$ one year earlier, so the amount is $$\tfrac{70{,}000}{0.03}(1 - 0.97045) = 69{,}000$$ tonnes.

(d) 25 − 18.7 = 6.3 years, a quarter of the whole life. The 3 per cent apply to each year, and in the integral they pile up.

**Check.** The mean of the rate over the 18.7 years lies between 40,000 and 70,000. 1,000,000/18.65 = 53,600 ✓.

**Answer:** (a) 25 years. (b) 18.7 years. (c) 70,000 t a year, and 69,000 t. (d) 6.3 years.

</details>

**7.** Geologists send a bang into the ground and wait for the echo from a hard layer. The deeper the rock, the more it is pressed together, and the faster the sound: v(z) = 1.8 + 0.6z kilometres per second, z in kilometres.

- (a) How long does the sound take to go down to 3 kilometres? *Hint: how many seconds does one kilometre take at the depth z?*
- (b) An echo comes back after 2.4 seconds. How deep is the layer?
- (c) A beginner calculates with 1.8 kilometres per second all the way. By how much is the result wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At the depth z a kilometre takes 1/v(z) seconds. That is a rate, seconds per kilometre, and

$$\begin{aligned} T &= \int_0^3 \frac{dz}{1.8 + 0.6z} \\[4pt] &= \left[\frac{1}{0.6}\ln(1.8 + 0.6z)\right]_0^3 \\[4pt] &= \frac{1}{0.6}\ln\frac{3.6}{1.8} = \frac{\ln 2}{0.6} = 1.16 \end{aligned}$$

seconds.

(b) One way takes 1.2 seconds. So

$$\frac{1}{0.6}\ln\left(1 + \frac z3\right) = 1.2$$

$$1 + \tfrac z3 = e^{0.72} = 2.054$$ and z = 3.16 kilometres.

(c) 1.8 · 1.2 = 2.16 kilometres, a third too shallow. A borehole that was planned for 2.16 kilometres would stop a full kilometre above the layer.

**Check.** The mean speed on the way of (b) is 3.163/1.2 = 2.64, between 1.8 at the top and 3.70 at the bottom ✓.

**Answer:** (a) 1.16 s. (b) 3.16 km. (c) 1 km too shallow.

</details>

**8.** How far can an airliner fly? The heavier it is, the more thrust it needs, so it burns fuel in proportion to its mass: per kilometre, 0.000039 times its mass. At the start of the cruise it has 78 tonnes, 18 of which are fuel that may be used.

- (a) How many kilograms does it burn on the first kilometre? How many on the last?
- (b) How many kilometres does it fly on one kilogram of fuel when its mass is m? Find the range as an integral over m, and compute it.
- (c) What would you get with the consumption of the first kilometre for the whole way? And with the mean of the first and the last?
- (d) Two tonnes of cargo less, the same fuel. What does that do to the range?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.000039 · 78,000 = 3.04 kilograms, and at the end, with 60,000 kilograms, 2.34.

(b) 1/(0.000039 m) kilometres per kilogram. The mass runs from 78,000 down to 60,000. Each kilogram burnt adds its kilometres:

$$\begin{aligned} R &= \int_{60{,}000}^{78{,}000} \frac{dm}{0.000039\,m} \\[4pt] &= \frac{1}{0.000039}\ln\frac{78}{60} = 6{,}727 \text{ km} \end{aligned}$$

Only the *ratio* of the masses counts. Tonnes or kilograms, it is all the same.

(c) 18,000/3.042 = 5,917 kilometres, 12 per cent too little. With the mean consumption of 2.691: 6,689, close. Late in the flight each kilogram carries the aircraft further, because the aircraft has got lighter.

(d) From 76 to 58 tonnes: ln(76/58)/0.000039 = 6,931 kilometres, 204 more. This is called **Breguet's formula**, and it is why airlines count magazines.

**Check.** The range must lie between 18,000/3.042 = 5,917 and 18,000/2.34 = 7,692 ✓.

**Answer:** (a) 3.04 and 2.34 kg. (b) 6,727 km. (c) 5,917 and 6,689 km. (d) About 200 km more.

</details>

**9.** A buoy goes up and down with the swell and drives a generator. The power is 15v² kilowatts, where v is its speed in metres per second.

- (a) A clean swell gives v = 1.2 sin(0.9t), t in seconds. How much energy does the buoy deliver in an hour?
- (b) What is wrong with this: "The mean speed is 0, up and down cancel. So the mean power is 0"? And with this: "The mean *size* of the speed is 2/π of the top, 0.764. So the mean power is 15 · 0.764² = 8.8"?
- (c) A second, shorter swell comes in: v = 1.2 sin(0.9t) + 0.5 sin(2.3t). The square has a mixed term. Show that over a long time it brings nothing, so that the energies of the two waves simply add. What is the mean power now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 15 · 1.44 · sin²(0.9t) = 21.6 · (½ − ½ cos 1.8t). An antiderivative is 10.8t − 6 sin 1.8t. The energy after T seconds is 10.8T − 6 sin(1.8T). For an hour, T = 3,600, that is 38,880 kilojoules, give or take 6. A kilowatt-hour is 3,600 kilojoules, so 10.8 kilowatt-hours.

(b) In both cases somebody has taken a mean first and squared then. The power has to be squared first. The mean of sin² is ½, so the mean power is 10.8. The square of the mean size is 0.405 and not 0.5, because the fast moments count more than the slow ones make up for.

(c) The mixed term is 15 · 2 · 1.2 · 0.5 · sin(0.9t) sin(2.3t) = 18 · ½ (cos 1.4t − cos 3.2t). An antiderivative is $$9\left(\tfrac{\sin 1.4t}{1.4} - \tfrac{\sin 3.2t}{3.2}\right)$$. It never gets larger than 9 · (0.714 + 0.313) = 9.24 kilojoules, whether you wait a minute or a year. The other terms grow like t. The second wave alone brings 15 · 0.25 · ½ = 1.9 kilowatts. Together 12.7 kilowatts.

**Check.** (a) The buoy's power swings between 0 and 21.6, evenly around 10.8 ✓.

**Answer:** (a) 10.8 kWh. (b) The mean of a square is not the square of a mean. (c) The mixed term stays below 9.3 kJ. 12.7 kW.

</details>

This is worth keeping. *Waves of different frequencies do not disturb each other's energy.* Stage 17 is built on it.

**10.** A sensor on a pump finds three vibrations. In the acceleration they have these sizes:

| source | frequency | acceleration |
| --- | --- | --- |
| rotor out of balance | 5 Hz | 0.2 m/s² |
| blades | 50 Hz | 2 m/s² |
| worn bearing | 500 Hz | 20 m/s² |

- (a) Compute the size of each in the velocity and in the position.
- (b) Three technicians look at the same pump. One draws the acceleration, one the velocity, one the position. What does each of them see, and what do they report?
- (c) Which of the three would you use to look for a worn bearing? Which one for a rotor that is out of balance? Which one if you do not know yet what you are looking for?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ω = 2π times the frequency: 31.4, 314 and 3,142. Divide once for the velocity and once more for the position.

| source | velocity | position |
| --- | --- | --- |
| rotor | 6.4 mm/s | 0.20 mm |
| blades | 6.4 mm/s | 0.020 mm |
| bearing | 6.4 mm/s | 0.0020 mm |

(b) In the acceleration the bearing is a hundred times as large as the rotor: "The bearing is worn. Nothing else to report." In the position the rotor is a hundred times as large as the bearing: "The rotor is out of balance. The bearing is fine." In the velocity all three have the same size: "Three faults."

{% include figure.html name="ad-pump" caption="The three faults with powers of ten on both scales. Each integration divides by ω and turns the line down by one power of ten for each power of ten in the frequency." %}

(c) Acceleration for fast things, position for slow ones. Each integration tilts the picture by one factor of ω in favour of the slow. For a first look the velocity is a fair compromise, and in practice it is what vibration standards for machines mostly use.

**Check.** 20/3,142 = 0.00637 and 0.2/31.4 = 0.00637 ✓.

**Answer:** (a) All three 6.4 mm/s; 0.2, 0.02 and 0.002 mm. (b) Each sees another fault. (c) Bearing: acceleration. Rotor: position. Unknown: velocity.

</details>

### Stretch

**11.** Three people integrate 2 sin x cos x. They get sin²x, −cos²x and −½ cos 2x.

- (a) Show that all three are right. By how much do they differ?
- (b) For 1/(1 + x²), one gets arctan x and another −arctan(1/x). Are both right? What is the difference for x > 0? And for x < 0?
- (c) How can the difference in (b) be a constant and still have two values?
- (d) A program returns ½ ln(4x² + 4) for x/(x² + 1). You have ½ ln(x² + 1). Who is right?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) sin²x − (−cos²x) = 1. And −½ cos 2x = −½(1 − 2 sin²x) = sin²x − ½. The differences are the constants 1 and ½.

(b) The derivative of −arctan(1/x) is $$\tfrac{-1}{1 + 1/x^2} \cdot \tfrac{-1}{x^2} = \tfrac{1}{x^2 + 1}$$. Both are right where both exist. For x > 0 the angles arctan x and arctan(1/x) are the two acute angles of one right triangle, so together they are π/2. The difference arctan x − (−arctan(1/x)) is π/2. For x < 0 it is −π/2.

(c) At x = 0 the second function does not exist. The line is cut into two stretches, and "same derivative, so constant difference" holds on each of them for itself. It is the same as with $$\ln\lvert x\rvert$$. If you use −arctan(1/x) from −1 to 1, you get −π/4 − π/4, a negative area for a positive function.

(d) Both. 4x² + 4 = 4(x² + 1), so ½ ln(4x² + 4) = ½ ln(x² + 1) + ln 2. In a logarithm a constant *factor* is a constant *term*.

**Check.** (b) At x = 1: π/4 + π/4 = π/2 ✓.

**Answer:** (a) They differ by 1 and by ½. (b) Both right, π/2 for x > 0, −π/2 for x < 0. (c) Two stretches. (d) Both, the difference is ln 2.

</details>

**12.** The logarithm without a logarithm key. By the formula for a finite geometric sum (lesson 5.3),

$$\frac{1}{1 + t} = 1 - t + t^2 - t^3 + \frac{t^4}{1 + t}$$

- (a) Check this identity. Then integrate it from 0 to x, for x ≥ 0, and leave the last term as an integral.
- (b) Show that this last integral lies between 0 and x⁵/5.
- (c) Compute ln 1.2 by hand and give a guarantee. In [lesson 9.14](/math/differential-calculus/the-mean-value-theorem/) two pieces gave only "between 0.1742 and 0.1909".
- (d) How many terms would you need for ln 2 with an error below one thousandth? What do you do instead?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiply the right side by 1 + t: the first four terms give 1 − t⁴, the last one gives t⁴. ✓ Integrating from 0 to x,

$$\begin{aligned} \ln(1 + x) &= x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} \\[4pt] &\quad + \int_0^x \frac{t^4}{1 + t}\,dt \end{aligned}$$

(b) For t ≥ 0 the fraction lies between 0 and t⁴, because the bottom is at least 1. By comparison the integral lies between 0 and x⁵/5.

(c) 0.2 − 0.02 + 0.0026667 − 0.0004 = 0.1822667. The rest is between 0 and 0.00032/5 = 0.000064. So ln 1.2 lies between 0.18226 and 0.18234. (It is 0.18232.)

(d) With n terms in place of four, the rest at x = 1 is at most 1/(n + 1). That guarantee asks for 999 terms. The true rest is about half as large, because $$t^n$$ is of any size only near t = 1, and there 1/(1 + t) is about ½. So in fact some 500 terms are enough. Both are too many. Better: ln 2 = ln(4/3) + ln(3/2). For x = ⅓ and x = ½ the powers die out quickly. Short stretches near the known place are cheap. Long ones are not.

**Check.** (c) $$e^{0.1823}$$ = 1 + 0.1823 + 0.0166 + 0.0010 = 1.1999 ✓.

**Answer:** (a), (b) As shown. (c) 0.18226 < ln 1.2 < 0.18234. (d) 999 by the guarantee, about 500 in truth. Split the stretch instead.

</details>

**13.** Who has a formula? Lesson 10.3 said that $$e^{-x^2}$$ has no antiderivative made of the usual functions. Now look at its relatives.

- (a) Find an antiderivative of $$x\,e^{-x^2}$$.
- (b) Find one of $$x^3 e^{-x^2}$$. *Hint: try $$(ax^2 + b)\,e^{-x^2}$$.*
- (c) Try the same for $$x^2 e^{-x^2}$$ with $$(ax + b)\,e^{-x^2}$$. What happens? Show that if $$x^2 e^{-x^2}$$ had a formula, then $$e^{-x^2}$$ would have one too.
- (d) For which n = 0, 1, 2, 3, … does $$x^n e^{-x^2}$$ have one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$-\tfrac12 e^{-x^2}$$. The factor 2x from the chain rule is just what is needed.

(b) The derivative of $$(ax^2 + b)e^{-x^2}$$ is $$(2ax - 2ax^3 - 2bx)\,e^{-x^2}$$. For x³ take −2a = 1, so a = −½. The terms with x must vanish: 2a − 2b = 0, so b = a. The result is $$-\tfrac12(x^2 + 1)\,e^{-x^2}$$.

(c) The derivative is $$(a - 2ax^2 - 2bx)\,e^{-x^2}$$. For x² take a = −½, and b = 0. But then the term a is left over, and there is nothing to remove it. What you have found is

$$\left(-\tfrac12\,x\,e^{-x^2}\right)' = x^2 e^{-x^2} - \tfrac12\,e^{-x^2}$$

So $$\displaystyle\int x^2 e^{-x^2}dx = -\tfrac12 x\,e^{-x^2} + \tfrac12\displaystyle\int e^{-x^2}dx$$. If the left side had a formula, then so would the integral on the right. It has none, so neither has the left.

(d) The same step for any n lowers the exponent by 2: $$x^n$$ is tied to $$x^{n-2}$$. All odd n lead down to n = 1, which has a formula. All even n lead down to n = 0, which has none. So: exactly the odd ones.

**Check.** (b) With a = b = −½ the bracket 2ax − 2ax³ − 2bx is −x + x³ + x = x³ ✓.

**Answer:** (a) −½$$e^{-x^2}$$. (b) −½(x² + 1)$$e^{-x^2}$$. (c) A piece ½∫$$e^{-x^2}$$ is left. (d) For odd n only.

</details>

## In a paper

D. M. Boore, "Effect of Baseline Corrections on Response Spectra for Two Recordings of the 1999 Chi-Chi, Taiwan, Earthquake", *U.S. Geological Survey Open-File Report 99-545*, 1999. It is our bridge with real numbers. In September 1999 an earthquake of magnitude 7.6 shook Taiwan, and a dense net of digital sensors recorded it. When the records were integrated twice, something was wrong:

> Displacements derived from the accelerogram recordings [...] show drifts when only a simple baseline derived from the pre-event portion of the record is removed from the records.

The *baseline* is the zero of the sensor. Before the ground moves, the sensor shows its own offset, here 11.85 cm/s² at station TCU129. One takes the mean of these first seconds off. That repairs Ben's mistake from the beginning of this lesson. And still the east-west record of this station ends at a displacement of −1,924 centimetres, 19 metres, and it is, in the words of the report, "quadratically rather than linearly increasing with time".

**The fact from outside.** The report brings it in one sentence:

> A reasonable constraint on any ground motion recording is that the ground velocity should be essentially zero after the strong shaking has ceased.

But the velocity does not come to rest. In the last 30 seconds it falls along a straight line, by 1.305 cm/s in each second. So the zero of the sensor has *changed during the quake*. The author calculates what that does:

> The displacement at a time t after a step in acceleration of δa is 0.5δa t². For δa = 1.3 cm/s² this gives 1600 cm/s² after 50 s

{% include figure.html name="ad-boore" caption="The correction, drawn after the report's Figures 5 and 6. Above: one offset in the middle of the quake, another one from the time t₂ on. Below: its antiderivative. It must arrive at the dashed line, which was fitted to the end of the velocity record." %}

**The repair.** Nobody knows how the zero moved during the shaking. The report uses a proposal by Iwan and others: one offset $$a_m$$ between the times $$t_1$$ and $$t_2$$, and another one, $$a_f$$, from $$t_2$$ to the end $$t_f$$. The second is the slope of the straight line

$$v_f(t) = v_0 + a_f\,t$$

that was fitted to the last part of the velocity. The first is chosen so that the velocity ends at 0:

$$a_m = \frac{v_f(t_2)}{t_2 - t_1}$$

**Work it.**

- (a) How can you tell from the *shape* of the displacement, a parabola, that the acceleration has an offset? What would a straight line mean? Check the "1600 cm/s²".
- (b) Derive the formula for $$a_m$$. *Hint: find the velocity of the correction as an antiderivative in two pieces.*
- (c) The final displacement after the correction is the observed one, D, minus the displacement of the correction. The report gives it as $$D - \bigl(\tfrac12 v_f(t_2)(t_2 - t_1) + v_f(t_2)(t_f - t_2) + \tfrac12 a_f(t_f - t_2)^2\bigr)$$. Read the three terms off the velocity picture.
- (d) Nobody knows $$t_2$$ either. The report says "It is easy to show" that the corrected displacement can be made 0 with a certain $$t_2$$, and its Figure 8 draws the final displacement against $$t_2$$. The drawing shows a perfectly *straight line*, from −118 cm at $$t_2 = t_1$$ over 0 at 33.07 s to +541 cm at $$t_2 = t_f = 90$$ s. Why is it straight, although (c) is full of squares? What is its slope?
- (e) The report never says what $$v_0$$ and $$t_1$$ are. Find them from the numbers in (d). Then test your result: Figure 4 prints −71.675 cm/s as the lowest value of the uncorrected velocity.
- (f) The likely reason is that the sensor tilted. A tilt by θ turns a part g · sin θ of gravity (981 cm/s²) into the horizontal direction. Which tilt gives 1 cm/s², and what displacement does it make in 50 seconds?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A constant c in the acceleration becomes ct and then ½ct². So a parabola in the position means an offset in the acceleration. A straight line in the position means a constant velocity that should not be there, for example from a short jolt of the zero that has passed again. The number: ½ · 1.3 · 2,500 = 1,625, and that is *centimetres*. The unit cm/s² is a slip. Seconds squared have been multiplied in.

(b) The velocity of the correction starts at 0 at $$t_1$$, so it is $$a_m(t - t_1)$$ up to $$t_2$$. After that it is $$a_m(t_2 - t_1) + a_f(t - t_2)$$, with the constant from the joint. This must be the fitted line $$v_f(t)$$, so that nothing is left when it is taken off. The slopes agree already. The values at $$t_2$$ must agree too: $$a_m(t_2 - t_1) = v_f(t_2)$$.

(c) The displacement of the correction is the area under its velocity. From $$t_1$$ to $$t_2$$ that is a triangle with the height $$v_f(t_2)$$, the first term. After $$t_2$$ it is a box with this height, the second term, and on it a triangle that grows with the slope $$a_f$$, the third.

(d) Write $$v_f(t_2) = v_0 + a_f t_2$$, take twice the bracket of (c), and multiply out. The first two terms are

$$(v_0 + a_f t_2)(2t_f - t_1 - t_2)$$

and they contain $$-a_f t_2^2$$. The third is $$a_f(t_f^2 - 2t_f t_2 + t_2^2)$$ and contains $$+a_f t_2^2$$. The squares cancel, and so do the terms with $$t_f t_2$$. What is left is

$$v_0(2t_f - t_1) + a_f t_f^2 - (v_0 + a_f t_1)\,t_2$$

So the corrected displacement is a line in $$t_2$$ with the slope $$\tfrac12(v_0 + a_f t_1) = \tfrac12 v_f(t_1)$$. Setting it to 0 gives the report's formula (3) for $$t_2$$. (That is the "easy to show", in five lines.)

(e) From 0 to 541 in 90 − 33.07 = 56.93 seconds: the slope is 9.50 cm/s. Going back to −118 takes 118/9.50 = 12.4 seconds, so $$t_1$$ = 33.07 − 12.42 = 20.65 seconds. And $$v_f(t_1)$$ = 2 · 9.50 = 19.0, so $$v_0$$ = 19.0 + 1.305 · 20.65 = 45.95 cm/s. The test: at the end, $$v_f(90)$$ = 45.95 − 117.45 = −71.5 cm/s. Printed is −71.675. ✓ Two numbers that the report does not give, recovered from a straight line and confirmed by a third.

(f) sin θ = 1/981 gives θ = 0.00102 radians or 0.06°. That is one millimetre on a metre. In 50 seconds it makes ½ · 1 · 2,500 = 1,250 centimetres, more than 12 metres.

</details>

**What the report concludes.** Depending on $$t_2$$ the ground has moved by anything between −1.2 and +5.4 metres, and every one of these results has a velocity that ends at 0. The record does not contain the answer. For the *shaking* itself, waves with periods below about 20 seconds, all corrections give the same, because an offset hardly touches fast waves. Engineers who build houses can use the record. Whoever wants to know where the ground is now has to measure where it is now, from a satellite.

**Four things for a reader.**

- **The shape of an error tells its origin.** Constant, straight, parabola: count how many times it has been integrated.
- **Look for the fact from outside.** An integration needs one for each constant. A good paper says which one it uses.
- **"It is easy to show" is an invitation.** Here it takes five lines, and they explain a figure that would otherwise be a riddle.
- **If a free choice moves the result from −1.2 to 5.4 metres, the result is the choice.** Ask of every corrected number how much it depends on the correction.

## In code

Optional. Nothing later depends on it.

A tester for antiderivatives. It takes a claim, computes the slope of F at a dozen places and compares it with f. That proves nothing, but a wrong claim has little chance.

```python
from math import atan, cos, exp, log, sin, sqrt


def slope(F, x, h=1e-5):
    return (F(x + h) - F(x - h)) / (2 * h)


def test(F, f, places):
    """The largest miss of F' against f, and the place where it is."""
    return max((abs(slope(F, x) - f(x)), x) for x in places)


CLAIMS = [
    ("x cos x", lambda x: x * cos(x), lambda x: x * x / 2 * sin(x)),
    ("x cos x", lambda x: x * cos(x), lambda x: x * sin(x) + cos(x)),
    ("ln x", log, lambda x: x * log(x) - x),
    ("sin(x)^2", lambda x: sin(x) ** 2, lambda x: sin(x) ** 3 / 3),
    ("sin(x)^2", lambda x: sin(x) ** 2,
     lambda x: x / 2 - sin(2 * x) / 4),
    ("x^3 e^(-x^2)", lambda x: x**3 * exp(-x * x),
     lambda x: -(x * x + 1) / 2 * exp(-x * x)),
    ("1/(9 + x^2)", lambda x: 1 / (9 + x * x), lambda x: atan(x / 3)),
    ("x sqrt(x^2+1)", lambda x: x * sqrt(x * x + 1),
     lambda x: (x * x + 1) ** 1.5 / 3),
]

if __name__ == "__main__":
    places = [0.3 + 0.17 * k for k in range(12)]
    for name, f, F in CLAIMS:
        miss, x = test(F, f, places)
        word = "right" if miss < 1e-6 else f"wrong at {x:.2f} by {miss:.3f}"
        print(f"{name:14} {word}")
```

```text
x cos x        wrong at 2.00 by 1.819
x cos x        right
ln x           right
sin(x)^2       wrong at 1.83 by 1.174
sin(x)^2       right
x^3 e^(-x^2)   right
1/(9 + x^2)    wrong at 0.30 by 0.220
x sqrt(x^2+1)  right
```

**Your turn.** Integrate the record of the bridge twice on a grid of hundredths of a second, with the trapezoid sums of lesson 10.1. Do it once as it is, once with 0.004 taken off, and once with 0.0039 taken off, an offset that is known to within 3 per cent. Then get the offset from the last velocity.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from math import pi


def add_up(rates, dt):
    """Running total of a list of readings, with trapezoids."""
    total = [0.0]
    for u, v in zip(rates, rates[1:]):
        total.append(total[-1] + (u + v) / 2 * dt)
    return total


dt = 0.01
times = [k * dt for k in range(2001)]
record = [1.5 * cos(2.5 * pi * t) + 0.004 for t in times]
print("removed     v at the end   x at the end   largest x")
for name, c in (("nothing", 0.0), ("0.0040", 0.0040), ("0.0039", 0.0039)):
    v = add_up([a - c for a in record], dt)
    x = add_up(v, dt)
    print(f"{name:10} {v[-1]:10.4f} m/s {x[-1]:10.4f} m {max(x):9.4f} m")
print(f"offset from the last velocity: {add_up(record, dt)[-1] / 20:.4f}")
```

```text
removed     v at the end   x at the end   largest x
nothing        0.0800 m/s     0.8000 m    0.8190 m
0.0040         0.0000 m/s     0.0000 m    0.0486 m
0.0039         0.0020 m/s     0.0200 m    0.0678 m
offset from the last velocity: 0.0040
```

With the offset known to 3 per cent the pier still ends two centimetres from its place. The whole true swing is 4.9. The last velocity gives the offset away at once, because it holds twenty seconds of it added up.

</details>
