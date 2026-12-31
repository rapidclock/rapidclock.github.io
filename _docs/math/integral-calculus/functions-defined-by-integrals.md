---
title: "Functions Defined by Integrals"
description: "How deep must a water pipe lie so that a month of frost does not reach it? The formula contains an integral, and nobody will ever find an antiderivative for it. That is no reason to give up. An area that ends at x is a function of x, whether it has a formula or not. You learn to give such a function a name, a table, a slope and a shape. The logarithm turns out to be one of them, the bell curve needs another, and a third one says what ½! is. Then you lay a tram line that nobody feels, find out why the air in a classroom does not get better by itself in a formula with a common mistake, and take apart the activation function of the first large language models."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/integral-calculus/the-fundamental-theorem-of-calculus/
  - /math/integral-calculus/integration-by-parts/
  - /math/integral-calculus/improper-integrals/
next:
  - /math/integral-calculus/first-differential-equations/
---

## The problem

In early January the frost comes. Until then the ground had 10 degrees at every depth. Now the surface has −10 degrees, and it stays like that. The cold moves down slowly. How deep must a water pipe lie so that it does not freeze within 30 days?

Physicists have known the answer for two hundred years. At the depth x (in metres) and after t days the ground has the temperature

$$\begin{aligned} T &= -10 + 20 \cdot \frac{2}{\sqrt\pi}\int_0^{u} e^{-s^2}\,ds \\[4pt] u &= \frac{x}{\sqrt{0.2\,t}} \end{aligned}$$

The number 0.2 belongs to moist soil. (Where the formula comes from is a matter for Stage 15. Here we use it.)

{% include figure.html name="fi-pipe" caption="The temperature in the ground after 1, 7 and 30 days of frost. The dashed line is the freezing point. It moves down more and more slowly." %}

So you need the integral. You look for an antiderivative of $$e^{-s^2}$$. Substitution does not help, because the factor s is missing. By parts it gets worse. Lesson 10.4 found that no attempt of this kind works.

It is not your fault. In the 1830s Joseph Liouville *proved* that there is no such formula. No combination of powers, roots, exponentials, logarithms and trigonometric functions has the derivative $$e^{-s^2}$$. You can search for a hundred years.

But the pipe has to go into the ground, and the ground has a temperature. The area under $$e^{-s^2}$$ from 0 to u exists. It is a number for every u. So it *is* a function of u, only without a formula made of the old ones.

What do you do with a function that has no formula? The same as with ln and with the sine. You give it a name. You make a table. And you find out how it behaves.

## Building the idea

### Step 1: An area is a function

Take any continuous curve f and a fixed starting point a. For every x there is one area:

$$F(x) = \int_a^x f(t)\,dt$$

You put in an x, and a number comes out. That is all a function has to do. A formula is only *one* way to describe what comes out.

And look how much you know about F, although you cannot write it down:

- F(a) = 0, because there is no area yet.
- The slope of F at x is f(x). That is the fundamental theorem (lesson 10.3).
- So F rises where f is positive, and it has a peak where f changes from plus to minus.
- F is bent upwards where f rises.
- If f is the same on both sides of 0 and a = 0, then F(−x) = −F(x).

With an ordinary formula you must first differentiate to learn such things. Here the derivative is the first thing you get. *You know this function better than most others.*

### Step 2: You have known one for a long time

What is the antiderivative of 1/x? "ln x", you say. But imagine that nobody had invented the logarithm yet. Then you would stand before 1/x just as you stand before $$e^{-s^2}$$. You would have to *define* a function:

$$L(x) = \int_1^x \frac{dt}{t}$$

Can you discover the laws of logarithms without knowing what a logarithm is? Yes, with one picture. Take the area from 1 to 2. Stretch it to three times its width and press it down to a third of its height. The area stays the same. But the curve 1/t does not notice: three times the t is a third of the height, so the stretched piece lies exactly under the curve again, now from 3 to 6.

{% include figure.html name="fi-ln" caption="Two pieces under the curve 1/t. The second is three times as wide and a third as high. Their areas are equal." %}

So the area from 3 to 6 is L(2). Then the area from 1 to 6 is L(3) + L(2). In general

$$L(ab) = L(a) + L(b)$$

This is the law that made the logarithm famous, because it turns products into sums. Here it is a fact about areas. The function ln was a function defined by an integral all along. You just had a name for it and a key on the calculator.

### Step 3: The area under the bell

Now $$e^{-t^2}$$. The curve is a hill around 0. Its area over the whole line is finite (lesson 10.10), and it is √π = 1.7725. Take this number on credit. Stage 13 finds it with a beautiful trick. One half is $$\tfrac12\sqrt\pi$$ = 0.8862.

The function with a name is this one:

$$\operatorname{erf}(x) = \frac{2}{\sqrt\pi}\int_0^x e^{-t^2}\,dt$$

It is called the **error function**, because it was first used for errors in measurements. The factor in front divides by the area of half the hill. So erf(x) says *what share* of the right half you have collected when you get to x.

{% include figure.html name="fi-erf" caption="Left: the hill, with the area from 0 to 1. Right: the share of the right half that has been collected up to x. At 1 it is 0.84." %}

Its behaviour follows from Step 1. It is 0 at 0. It rises everywhere, fastest at 0, with the slope 2/√π = 1.128. It comes close to 1 on the right and to −1 on the left. For the table one needs Simpson's rule once and for all:

| x | erf(x) |
| --- | --- |
| 0.25 | 0.2763 |
| 0.5 | 0.5205 |
| 0.75 | 0.7112 |
| 1 | 0.8427 |
| 1.5 | 0.9661 |
| 2 | 0.9953 |
| 3 | 0.99998 |

In lesson 10.2 the area under $$e^{-x^2}$$ from 0 to 1 was 0.747, and nobody could say what kind of number that is. Now you can: it is 0.8862 · 0.8427 = 0.7468.

Every programming language has this function. On most calculators you find a relative of it under "normal distribution".

### Step 4: One table for all bells

Bell curves come in all widths. Must you make a table for each? No. Change the ruler (lesson 10.5). For example

$$\int_0^{b} e^{-(x/w)^2}\,dx = w\int_0^{b/w} e^{-u^2}\,du$$

with u = x/w. The width w goes out in front, and the limit is measured in widths. So

$$\int_0^{b} e^{-(x/w)^2}\,dx = 0.8862\,w\,\operatorname{erf}\!\left(\frac bw\right)$$

This is why the frost formula contains the odd expression x/√(0.2t). The cold front has a width, √(0.2t), and this width grows with the root of the time. The only thing that counts is *how many widths* deep the pipe lies.

In statistics the usual bell is $$e^{-z^2/2}$$, with w = √2. The share of the *whole* bell to the left of z is called Φ(z):

$$\Phi(z) = \tfrac12\left[1 + \operatorname{erf}\!\left(\frac{z}{\sqrt2}\right)\right]$$

One half is the left half of the hill. The rest is what you collect from the middle to z. So Φ(0) = 0.5, Φ(1) = 0.841 and Φ(2) = 0.977.

### Step 5: The limit moves

You know from lesson 10.3 what happens when the ends of an integral move:

$$\begin{aligned} & \frac{d}{dx}\int_{v(x)}^{u(x)} f(t)\,dt \\[4pt] &\quad = f(u)\,u'(x) - f(v)\,v'(x) \end{aligned}$$

Height at the front times the speed of the front, minus the same at the back. For this you never need a formula for the area. How fast does the pipe cool down? The end u depends on t, so dT/dt = 20 · (2/√π) · $$e^{-u^2}$$ · du/dt. No erf is left in it.

But be careful if x stands in *two* places. An example: a cart stands still, and at the time s it gets the acceleration a(s). Where is it at the time t? The push at the moment s gives the speed a(s) ds, and this speed has t − s seconds to work. Add up:

$$y(t) = \int_0^t (t - s)\,a(s)\,ds$$

The t is the upper limit, and it is also inside. If you only put t in at the upper end, you get (t − t) · a(t) = 0, and the cart never moves. The rule above is only for an inside that does not know t.

The way out: *bring t outside first.*

$$y(t) = t\int_0^t a(s)\,ds - \int_0^t s\,a(s)\,ds$$

Now the product rule works: y′ = ∫a ds + t · a(t) − t · a(t) = ∫a ds. This is the speed, as it must be. Once more, and y″ = a.

### Step 6: The letter inside: what is ½!?

There is a second way to make a function from an integral. Keep the limits fixed, and put the letter *into the curve*. The most useful example is

$$\Gamma(x) = \int_0^\infty t^{\,x-1}\,e^{-t}\,dt$$

It is called the **gamma function**. For each x you get another curve, and Γ(x) is its whole area. The power lifts it, and the exponential always wins in the end.

{% include figure.html name="fi-gamma" caption="Left: the curves for x = 1, 2, 3 and 4. Right: their areas as a function of x. At whole numbers the areas are factorials, and the curve connects them." %}

By parts (lesson 10.6) one power after the other comes down, and

$$\Gamma(x + 1) = x\,\Gamma(x)$$

And Γ(1) = 1. So Γ(2) = 1, Γ(3) = 2 · 1, Γ(4) = 3 · 2 · 1, and in general *Γ(n + 1) = n!*. The factorial was only defined for whole numbers. The integral does not care. It has a value for every x > 0.

So what is ½!? It is Γ(1.5) = ½ · Γ(½). For Γ(½) set t = u²:

$$\int_0^\infty t^{-1/2}\,e^{-t}\,dt = 2\int_0^\infty e^{-u^2}\,du = \sqrt\pi$$

It is the bell again. So ½! = ½√π = 0.886. This is not a joke of notation. You need it as soon as you calculate the mean energy of the wind (Problem 6).

For your daily work, remember the form with a rate a > 0, for every p > −1. Set u = at. The power then gives $$1/a^{\,p}$$, and dt gives one more factor 1/a:

$$\int_0^\infty t^{\,p}\,e^{-at}\,dt = \frac{\Gamma(p+1)}{a^{\,p+1}}$$

{% include viz.html type="function-plot" family="made" caption="Above is the curve inside the integral, below the function that it makes. For the first three the end of the area moves. For the gamma function the whole curve changes." %}

### Step 7: A road made of two integrals

A track or a road can be defined in this way as well. Drive along it with the distance s that you have covered. At every point the road has a direction, the angle θ(s). On a short piece ds you move by cos θ ds forwards and by sin θ ds sideways. So

$$\begin{aligned} x(s) &= \int_0^s \cos\theta(r)\,dr \\[4pt] y(s) &= \int_0^s \sin\theta(r)\,dr \end{aligned}$$

In lesson 9.10 a tram went from a straight line into a circle, and the sideways force jumped. The cure is a piece whose curvature grows evenly along the way. The curvature is the rate of θ. If it is s/(RL), then θ = s²/(2RL), and the track is

$$x(s) = \int_0^s \cos\frac{r^2}{2RL}\,dr$$

and the same with the sine for y. There is no formula for it. Engineers have built railways and roads with this curve for more than a hundred years all the same. It is called a clothoid, and you will lay one in Example 2.

### Step 8: Getting numbers out

Three tools are enough.

**Near the start: Simpson.** A handful of strips gives four or five digits (lesson 10.9).

**Far out: the tail.** erf(4) differs from 1 only in the eighth decimal place. The interesting number is the rest. For large x

$$\int_x^\infty e^{-t^2}\,dt \approx \frac{e^{-x^2}}{2x}$$

It is always a little less than that. At x = 2 the formula says 0.00458, and the true value is 0.00415. The further out, the better it gets. The rule behind it is the one from lesson 10.9 for tails: first height divided by the rate at which the curve falls, here 2x.

**Backwards: Newton.** For which x is erf(x) = 0.9? Newton's method needs the function and its slope (lesson 9.16). The slope of a function that is defined by an integral costs nothing: it is the curve inside. There is no other class of functions that suits Newton so well.

## Where the formula comes from

**The law of the logarithm.** Cut the area from 1 to ab at a:

$$L(ab) = \int_1^a \frac{dt}{t} + \int_a^{ab} \frac{dt}{t}$$

The first part is L(a). In the second set t = as. Then dt = a ds, and s runs from 1 to b:

$$\int_a^{ab} \frac{dt}{t} = \int_1^b \frac{a\,ds}{a\,s} = \int_1^b \frac{ds}{s} = L(b)$$

Everything else follows. $$L(a^n)$$ = n L(a). Because L(2) is positive, L(2ⁿ) = n L(2) passes every bound, and L(1/2ⁿ) = −n L(2) goes below every bound. L has no jumps and always rises. So it takes every value exactly once, and exactly one number has L = 1. Call it e. The inverse function of L has the slope 1/L′ = its own value (lesson 9.7). And that is eˣ. From a single area you have the whole theory of Stage 4.

**The factorial.** With the roles u = $$t^x$$ and dv = $$e^{-t}$$ dt:

$$\begin{aligned} & \int_0^\infty t^{\,x} e^{-t}\,dt \\[4pt] &\quad = \Bigl[-t^{\,x}e^{-t}\Bigr]_0^\infty + x\int_0^\infty t^{\,x-1}e^{-t}\,dt \end{aligned}$$

The bracket is 0 at both ends if x > 0. What remains is Γ(x + 1) = x Γ(x).

**The tail.** To the right of x we have t/x > 1. So put this factor in, and the curve gets a little higher:

$$\int_x^\infty e^{-t^2}\,dt < \int_x^\infty \frac tx\,e^{-t^2}\,dt = \frac{e^{-x^2}}{2x}$$

The factor t is exactly what was missing for a substitution. Close to x it is almost 1, and further out there is no area left. That is why the bound is so good.

{% include figure.html name="fi-tail" caption="The tail of the hill to the right of 1.5. The upper curve has the extra factor t/1.5. It has an antiderivative, and it is only slightly higher." %}

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** If an integral has no formula, write down four things about the function that it defines: where it is 0, its slope (the curve inside), what it comes to at the far end, and one value from Simpson's rule. With these four you can sketch it, solve equations with it, and check any table.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The pipe in the frost

The ground had 10 degrees. The surface has −10 degrees since the beginning of the month. How deep must the pipe lie to be safe for 30 days? And how fast is the ground at a depth of one metre cooling down on day 30?

**Asked.** First the depth x at which T = 0 after 30 days. Then the rate dT/dt at x = 1 and t = 30.

**Plan.** The formula is T = −10 + 20 erf(u), with u = x/√(0.2t). For the depth I need the value u for which erf(u) = ½. The table gets me close, and one step of Newton's method does the rest. For the rate I differentiate the integral by its limit.

**Work.** T = 0 means erf(u) = 0.5. From the table erf(0.5) = 0.5205. That is too much by 0.0205. The slope there is

$$\frac{2}{\sqrt\pi}\,e^{-0.25} = 1.1284 \cdot 0.7788 = 0.8788$$

So Newton says u = 0.5 − 0.0205/0.8788 = 0.4767. After 30 days √(0.2 · 30) = √6 = 2.449, and

$$x = 0.4767 \cdot 2.449 = 1.17 \text{ metres}$$

Now the rate. At x = 1 the end of the integral is u = 1/√(0.2t). It moves with the time: du/dt = −u/(2t), because u goes with $$t^{-1/2}$$. On day 30, u = 0.4082 and du/dt = −0.00680. So

$$\begin{aligned} \frac{dT}{dt} &= 20 \cdot 1.1284 \cdot e^{-0.1667} \cdot (-0.00680) \\[4pt] &= -0.13 \text{ degrees per day} \end{aligned}$$

**Close.** Does the depth make sense? The front has the depth 0.4767 · √(0.2t). After one day that is 21 centimetres, after 30 days 1.17 metres, after 90 days 2.02 metres. Twice the depth takes *four times* as long. A little more depth buys a lot of time. At one and a half metres u = 0.612 and T = −10 + 20 · 0.6135 = +2.3 degrees after 30 days, and the formula lets the frost arrive there only after 49 days without a break. Few winters have that.

What is missing in the formula? When wet soil freezes, it gives off heat, and snow keeps the ground warm. Both slow the front down, so there the calculation is on the safe side. But two other things speed the front up. In January the upper ground has usually cooled below 10 degrees already, and frozen soil conducts better than wet soil. So the 1.17 metres are an estimate and no guarantee. For every simplification ask in which direction it errs, and write the answer into the first sentence of your report.

And look at the second result. There is no erf in it. As long as the letter stands only in the limit, the slope is simpler than the function: it contains no integral.

### Example 2: Your move. A curve that nobody feels

A tram line goes from a straight piece into a circle with the radius R = 50 metres. In between lies a transition of L = 20 metres. Along it the curvature grows evenly from 0 to 1/50, measured *along the track*. In lesson 9.10 this was only done approximately, with the curve y = x³/6,000.

{% include figure.html name="fi-tram" caption="The straight line, the transition and the circle. The curve begins to bend at the first mark and has its full curvature at the second." %}

- (a) What is the angle θ(s) between the track and the straight line after s metres? How large is it at the end?
- (b) Where does the transition end? Use Simpson's rule with four strips for x and for y.
- (c) How far is the approximate curve y = x³/6,000 from the exact one at this place?
- (d) Where is the centre of the circle? How far must the whole circle be moved away from the straight line, compared with a circle that touches it?
- (e) The two straight pieces meet at an angle of 60 degrees. There is a transition on both sides. How long is the piece of the circle in between?

<details class="check" markdown="1">
<summary>Part (a): the angle</summary>

The curvature is the rate of the angle along the way, dθ/ds. It is s/(RL) = s/1,000. Add up from 0:

$$\theta(s) = \frac{s^2}{2{,}000}$$

At s = 20 that is 0.2, or 11.46 degrees.

</details>

<details class="check" markdown="1">
<summary>Part (b): the end of the transition</summary>

| s | θ | cos θ | sin θ |
| --- | --- | --- | --- |
| 0 | 0 | 1 | 0 |
| 5 | 0.0125 | 0.99992 | 0.01250 |
| 10 | 0.05 | 0.99875 | 0.04998 |
| 15 | 0.1125 | 0.99368 | 0.11226 |
| 20 | 0.2 | 0.98007 | 0.19867 |

Simpson with the weights 1, 4, 2, 4, 1 and the factor 5/3:

$$\begin{aligned} x &= \tfrac53\,(1 + 3.99968 + 1.99750 \\[4pt] &\qquad + 3.97472 + 0.98007) = 19.920 \end{aligned}$$

and for y in the same way 5/3 · (0.05 + 0.09996 + 0.44904 + 0.19867) = 1.3295.

The transition ends 19.92 metres forwards and 1.33 metres to the side. It is 20 metres long and has lost only 8 centimetres by bending.

</details>

<details class="check" markdown="1">
<summary>Part (c): the old curve</summary>

At x = 19.92 the curve x³/6,000 has the height 1.3174. The exact one is at 1.3295. They are 1.2 centimetres apart. The direction there is x²/2,000 = 0.1984 for the slope of the old curve, and tan 0.2 = 0.2027 for the exact one.

A centimetre is nothing for a drawing. But the rails are welded to a circle at this point, and there position, direction and curvature must fit. The machine that lays the rails uses the exact curve.

</details>

<details class="check" markdown="1">
<summary>Part (d): the circle</summary>

From the end of the transition go 50 metres at a right angle to the track. That is by −50 sin 0.2 = −9.933 in the direction of x and by 50 cos 0.2 = 49.003 in the direction of y. The centre is at (9.99, 50.33).

A circle that touches the straight line would have its centre 50 metres away. This one has it at 50.33. So the circle moves away by 33 centimetres. And its centre stands at x = 9.99, almost exactly in the middle of the transition. A road builder must know this *before* the first stone is laid.

</details>

<details class="check" markdown="1">
<summary>Part (e): what is left of the circle</summary>

Each transition turns the track by 11.46 degrees. For the circle 60 − 22.92 = 37.08 degrees remain, or 0.6472. That makes 50 · 0.6472 = 32.4 metres of circle between two transitions of 20 metres each.

</details>

### Example 3: Off the usual path. The air that never gets better

A classroom holds 200 cubic metres of air. Every hour 25 pupils breathe out 450 litres of carbon dioxide. Through the windows a part of it leaves again: of every litre in the room, the share $$e^{-2h}$$ is still there after h hours. So the litres that come in at the time s have had t − s hours to leave. At the time t the room holds

$$A(t) = \int_0^t r(s)\,e^{-2(t - s)}\,ds$$

litres more than the fresh air. Here r(s) is 450 per hour while the pupils are in the room.

A pupil writes a program that shows the amount on a screen. It adds up A′(t) step by step. For A′ the pupil uses the fundamental theorem: "The derivative of an integral by its upper limit is the function at the upper limit. At s = t the exponential is 1. So A′(t) = r(t)."

**The wrong turn.** Look at the break. After 45 minutes all the pupils leave the room, and r = 0. The program now says A′ = 0. The screen stands still for the whole break. According to the program, the air never gets better, even if the windows are open all night.

{% include figure.html name="fi-air" caption="The carbon dioxide in the room during a lesson of 45 minutes and a break of 15. The dashed line is what the program shows. It never falls." %}

What went wrong? The t stands in two places. It is the upper limit, and it is also in the exponent. A new moment brings a new strip at the right end. But *all the old strips shrink* as well, and the theorem was told nothing about that.

**The repair.** Bring t outside first:

$$A(t) = e^{-2t}\int_0^t r(s)\,e^{2s}\,ds$$

Now the inside does not know t any more. The product rule gives

$$\begin{aligned} A'(t) &= -2\,e^{-2t}\int_0^t r(s)\,e^{2s}\,ds \\[4pt] &\quad + e^{-2t}\,r(t)\,e^{2t} \\[4pt] &= r(t) - 2A(t) \end{aligned}$$

In words: what comes in, minus what leaves. That is what everybody would have written down without any integral.

Now the numbers. In the lesson A(t) = 225(1 − $$e^{-2t}$$). After 45 minutes that is 225 · 0.7769 = 174.8 litres, or 874 millionths of the air in the room on top of what is outside. In the break A′ = −350 litres per hour at first, and after 15 minutes $$174.8 \cdot e^{-0.5}$$ = 106 litres are left. The break removes less than half. So the next lesson starts with bad air.

**How to notice.** Two habits. First: before you differentiate an integral, *look for the letter inside*. Is the t only at the limit? Then the theorem applies. If it is inside as well, bring it out, or add up what happens to the old strips. Second: ask what the formula says when the source is turned off. A thing with a leak must become less.

This last equation, A′ = r − 2A, contains the unknown function on both sides. That is a new kind of question, and it is the subject of the next lesson.

## What people get wrong

**"There is no formula, so the integral cannot be calculated."** There is no *antiderivative made of the old functions*. The number is there, and Simpson's rule finds it. Whether something has a formula depends on which functions have been given a name.

**"d/dx of the integral from x to 5 is f(x)."** It is −f(x). When the back end moves to the right, the area gets smaller.

**"The derivative of the integral from 0 to x² is f(x²)."** The end moves at the speed 2x. So it is f(x²) · 2x.

**Two letters with the same name.** In "∫ from 0 to x of x² dx" the x at the limit is a fixed number, and the x inside runs. Write t inside. Many mistakes with moving limits begin with this.

**"erf is the area under the bell."** There are at least three conventions. erf uses $$e^{-t^2}$$, starts at 0 and is scaled to 1. Φ uses $$e^{-z^2/2}$$ and starts at −∞. Some tables start at 0 but use $$e^{-z^2/2}$$. Before you use a table, look up its value for 1. If it says 0.8427, it is erf. If it says 0.8413, it is Φ. If it says 0.3413, it is Φ − ½. The first two look alike, and that has already cost many people a day.

**"Γ(n) = n!."** It is (n − 1)!. The shift by one is an old convention, and everybody forgets it. Test it with Γ(1) = 1 and Γ(3) = 2.

**1 − erf(x) for a large x on a computer.** For x = 6 the result is exactly 0, because the difference is smaller than the rounding of 1. Use the function for the tail (erfc in most languages), or the formula of Step 8.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Differentiate with respect to x. You do not need any formula for the areas.

- (a) the integral of $$e^{-t^2}$$ from 0 to x
- (b) the integral of √(1 + t³) from x to 5
- (c) the integral of $$e^{-t^2}$$ from 0 to √x
- (d) the integral of 1/t from x to 3x
- (e) the integral of (x − t) cos t from 0 to x

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$e^{-x^2}$$, the curve inside at the upper end.

(b) −√(1 + x³). The *lower* end moves.

(c) The end moves with the speed 1/(2√x), and at the end the curve has the height $$e^{-x}$$. Together $$\dfrac{e^{-x}}{2\sqrt x}$$.

(d) (1/(3x)) · 3 − 1/x = 0. The area does not change at all. By Step 2 it is ln 3 for every x.

(e) x stands in two places. Bring it out: x · ∫cos t dt − ∫t cos t dt. The derivative is ∫cos t dt + x cos x − x cos x = sin x.

**Check.** (e) By Step 5 the function itself has the second derivative cos x. It is 1 − cos x, and its derivative is sin x ✓.

**Answer:** (a) $$e^{-x^2}$$. (b) −√(1 + x³). (c) $$e^{-x}/(2\sqrt x)$$. (d) 0. (e) sin x.

</details>

**2.** You know only two areas under 1/t: from 1 to 2 it is 0.6931, from 1 to 3 it is 1.0986. You have never heard of logarithms. Find these areas.

- (a) from 1 to 12
- (b) from 1/9 to 1
- (c) from 6 to 18
- (d) under 5/t, from 2 to 6
- (e) Explain without a formula why the area from 10 to 20 is the same as the one from 1 to 2.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 12 = 2 · 2 · 3, so 2 · 0.6931 + 1.0986 = 2.4848.

(b) Stretch the piece from 1/9 to 1 to nine times its width. It then lies between 1 and 9. That is L(9) = 2 · 1.0986 = 2.1972. (Read from 1 *down* to 1/9 it would be −2.1972.)

(c) 18 is three times 6: 1.0986.

(d) Five times the area from 2 to 6, and 6 is three times 2: 5.4931.

(e) Stretch the piece from 1 to 2 to ten times its width, and press it to a tenth of its height. The area stays. The new piece reaches from 10 to 20. A point (t, 1/t) has become (10t, 1/(10t)), and that is a point of the same curve.

**Check.** ln 12 = 2.4849 on a calculator. The difference comes from the rounded values ✓.

**Answer:** (a) 2.485. (b) 2.197. (c) 1.099. (d) 5.493. (e) Stretching does not change the area, and the curve is mapped onto itself.

</details>

**3.** Use only the table in Step 3 and ½√π = 0.8862.

- (a) the integral of $$e^{-t^2}$$ from 0 to ½
- (b) the integral of $$e^{-t^2}$$ from −1 to 1
- (c) the integral of $$e^{-t^2}$$ from 1 to infinity
- (d) the integral of $$e^{-4t^2}$$ from 0 to 1
- (e) the integral of $$e^{-(t/2)^2}$$ from 0 to 3

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.8862 · 0.5205 = 0.4613.

(b) Twice 0.8862 · 0.8427, so 1.4936.

(c) 0.8862 · (1 − 0.8427) = 0.1394.

(d) $$e^{-4t^2} = e^{-(2t)^2}$$. With u = 2t we have dt = ½ du, and the end is at 2: ½ · 0.8862 · 0.9953 = 0.4410.

(e) With u = t/2 we have dt = 2 du, and the end is at 1.5: 2 · 0.8862 · 0.9661 = 1.7123.

**Check.** (d) The curve starts at 1 and is almost 0 at 1, so an area below ½ is right. (e) The curve is wide, and at 3 it is still 0.1. The area must be a bit less than its full value 2 · 0.8862 = 1.772 ✓.

**Answer:** (a) 0.4613. (b) 1.4936. (c) 0.1394. (d) 0.4410. (e) 1.712.

</details>

**4.** Find these numbers with the gamma function.

- (a) Γ(6)
- (b) Γ(7/2)
- (c) the integral of $$t^4 e^{-2t}$$ from 0 to infinity
- (d) the integral of $$x^3 e^{-x^2}$$ from 0 to infinity
- (e) the integral of (ln(1/x))³ from 0 to 1

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 5! = 120.

(b) Go down in steps of 1: 5/2 · 3/2 · 1/2 · √π = 1.875 · 1.7725 = 3.3234.

(c) p = 4 and a = 2: 4!/2⁵ = 24/32 = 0.75.

(d) Set t = x², dt = 2x dx. Then x³ dx = ½ t dt, and the integral is ½ Γ(2) = ½.

(e) Set x = $$e^{-t}$$. Then ln(1/x) = t and dx = −$$e^{-t}$$ dt. From x = 0 to 1 becomes from t = ∞ to 0. The result is Γ(4) = 6.

**Check.** (b) must lie between Γ(3) = 2 and Γ(4) = 6 ✓.

**Answer:** (a) 120. (b) 3.323. (c) 0.75. (d) 0.5. (e) 6.

</details>

**5.** A function without a formula: S(x) is the integral of (sin t)/t from 0 to x. (At t = 0 the curve has the value 1.)

- (a) Where does S have peaks, and where hollows, for x > 0? Which peak is the highest?
- (b) Find S(π) and S(2π) with Simpson's rule, four strips for each half wave.
- (c) What is S(−π)?
- (d) What does S do for very large x? Use the areas of the single half waves.
- (e) Sketch S.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The slope is (sin x)/x. It changes from plus to minus at π, 3π, 5π, …: peaks. At 2π, 4π, … it changes back: hollows. Each half wave has a smaller area than the one before, because it is divided by a larger t. So S rises to π, loses less than it has gained, wins back less than it has lost, and so on. The first peak is the highest.

(b) The values at 0, π/4, π/2, 3π/4, π are 1, 0.9003, 0.6366, 0.3001, 0. With the factor π/12:

S(π) = 0.2618 · (1 + 3.6013 + 1.2732 + 1.2004 + 0) = 1.852

In the second half wave the values are 0, −0.1801, −0.2122, −0.1286, 0, and the area is 0.2618 · (−0.7203 − 0.4244 − 0.5145) = −0.434. So S(2π) = 1.418.

(c) The curve is the same on both sides of 0. So S(−π) = −1.852.

(d) The areas of the half waves have alternating signs, they shrink, and they go to 0. So the peaks come down, the hollows go up, and they meet. S comes to a limit between 1.418 and 1.852. (It is π/2 = 1.571. You will see why in Stage 18.)

{% include figure.html name="fi-si" caption="The integral of (sin t)/t. It has a peak or a hollow wherever the curve inside is 0, and it swings around its limit more and more weakly." %}

**Check.** Near 0 the slope is 1, so S(x) ≈ x there. At π it would be 3.14 with this slope. The real value is less, because the slope falls ✓.

**Answer:** (a) Peaks at π, 3π, …; hollows at 2π, 4π, …; the first peak is the highest. (b) 1.852 and 1.418. (c) −1.852. (d) It settles at a limit.

</details>

### In the wild

**6.** *What a windy place is worth.* At most places the wind speeds follow a simple law. The share of the time in which the speed lies between v and v + dv is

$$f(v)\,dv = \frac{2v}{c^2}\,e^{-(v/c)^2}\,dv$$

where c is a number that belongs to the place. At a certain hill the mean wind speed is 6 metres per second.

- (a) Show that the whole area under f is 1.
- (b) The mean of v is the integral of v f(v). Show that it is c · Γ(3/2). What is c for this hill?
- (c) The power of the wind goes with v³. Find the mean of v³. How many times larger is it than the cube of the mean?
- (d) A planner calculates the energy for a year with 6 metres per second. What do you tell the planner?
- (e) A turbine needs at least 3 metres per second to turn. For what share of the time does it stand still?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With t = (v/c)² we have dt = 2v dv/c², and the integral becomes ∫$$e^{-t}$$ dt = 1.

(b) In the same substitution v = c√t. So the mean is c ∫ $$t^{1/2} e^{-t}$$ dt = c Γ(3/2) = 0.8862c. From 0.8862c = 6 follows c = 6.77.

(c) Now v³ = c³ $$t^{3/2}$$, and the mean is c³ Γ(5/2) = c³ · 3/2 · 0.8862 = 1.3293c³ = 412.5. The cube of the mean is 216. The quotient is 1.3293/0.8862³ = 1.91.

{% include figure.html name="fi-wind" caption="The shares of the wind speeds, and the energy that each speed brings. The speeds between 7 and 13 fill a third of the time, and they bring almost two thirds of the energy." %}

(d) The place is worth almost twice as much as the planner believes: 1.91 times. The mean of the cubes is not the cube of the mean (lesson 10.12). The strong hours bring far more than the weak hours lose. And the factor is the same at every place with such a law, because c cancels. (This is the energy in the wind. A real turbine gains nothing more above the speed at which it reaches full power, often about 12 metres per second. With such a ceiling the factor here is about 1.7.)

(e) The area from 0 to 3 is 1 − $$e^{-(3/6.77)^2}$$ = 1 − $$e^{-0.1964}$$ = 0.178. For 18 per cent of the time it stands still. That is more than an hour in every six. But the energy that is lost in these hours is tiny.

**Check.** c is a little more than the mean ✓. The factor 1.91 = 6/π exactly, because Γ(5/2)/Γ(3/2)³ = 1.5/(π/4).

**Answer:** (b) c = 6.77. (c) 412.5, and that is 1.91 times 216. (d) The energy is almost twice as large. (e) 18 per cent.

</details>

**7.** *Bags of rice.* A machine fills bags of 1,000 grams. The weights are spread like a bell curve. If the machine is set to the mean m, then the share of the bags below the weight g is Φ((g − m)/σ), with the spread σ. The rule in many countries says two things. The mean must be at least 1,000 grams. And at most 2.5 per cent of the bags may weigh less than 985 grams. The machine is old and has σ = 12 grams.

- (a) The owner sets m = 1,000. Is that allowed?
- (b) Which m is the smallest that is allowed? For this, solve erf(u) = 0.95 with Newton's method, starting at u = 1.5.
- (c) The company fills 3 million bags a year. How much rice does it give away? A kilogram costs 1.50 dollars.
- (d) A new machine has σ = 6 grams. What is the smallest m now?

<details class="check" markdown="1">
<summary>Solution</summary>

By symmetry the share below g is ½[1 − erf(u)] with u = (m − g)/(σ√2).

(a) u = 15/(12 · 1.4142) = 0.884. The table gives erf between 0.71 and 0.84; the calculator says 0.789. The share is ½ · 0.211 = 10.6 per cent. That is four times too many. It is not allowed.

(b) ½[1 − erf(u)] = 0.025 means erf(u) = 0.95. At 1.5 erf is 0.9661, too much by 0.0161, and the slope is 1.1284 · $$e^{-2.25}$$ = 0.1189. So u = 1.5 − 0.0161/0.1189 = 1.365. There erf is 0.9464 and the slope is 0.1753, which gives u = 1.365 + 0.0036/0.1753 = 1.386. So

m = 985 + 1.386 · 12 · 1.4142 = 1,008.5 grams

(c) 8.5 grams in each bag, times 3 million: 25.5 tonnes, or 38,000 dollars a year.

(d) By this rule m = 985 + 1.386 · 6 · 1.4142 = 996.8. But then the *first* rule comes in: the mean must be at least 1,000. So m = 1,000. The new machine saves the whole 25.5 tonnes.

{% include figure.html name="fi-rice" caption="The old and the new machine, both set to the smallest mean that is allowed. The area to the left of 985 may be 2.5 per cent. For the new machine it is much less." %}

**Check.** 1.386 · √2 = 1.96. This is a number that you will meet again and again in Stage 14: 95 per cent of a bell lie within 1.96 spreads of the middle ✓.

**Answer:** (a) No, 10.6 per cent are too light. (b) 1,008.5 g. (c) 25.5 tonnes, 38,000 dollars. (d) 1,000 g.

</details>

**8.** *Noise on a line.* A line carries ones as +1 volt and zeros as −1 volt. Noise is added to it, with a bell curve of the spread σ. The receiver decides by the sign. So it makes a mistake if the noise is stronger than 1 volt in the wrong direction. The share of wrong bits is p = ½[1 − erf(u)], with u = 1/(σ√2).

- (a) How many bits are wrong for σ = 0.5? (The calculator gives erf(1.4142) = 0.9545.)
- (b) For σ = 0.2 a pupil calculates 1 − erf(3.5355) with a calculator that shows five decimal places, and gets 0. Find p with the formula for the tail.
- (c) The line is to make at most one mistake in 10⁹ bits. How large may σ be? Solve it by trying.
- (d) By how much must the noise fall from (b) to (c), and by which factor does the number of mistakes fall?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ½ · (1 − 0.9545) = 2.3 per cent. About one bit in 44.

(b) 1 − erf(u) is 2/√π times the tail, and the tail is about $$e^{-u^2}/(2u)$$. So

$$p \approx \frac{e^{-u^2}}{2u\sqrt\pi}$$

With u² = 12.5: $$e^{-12.5}$$ = 3.727 · 10⁻⁶, and 2 · 3.5355 · 1.7725 = 12.53. So p ≈ 3.0 · 10⁻⁷. (True: 2.87 · 10⁻⁷.) That is three mistakes in ten million bits. It is not 0. On a line with a million bits per second it is one mistake every three seconds.

(c) Try u = 4: $$e^{-16}$$/(8 · 1.7725) = 7.9 · 10⁻⁹. Too much. u = 4.3: $$e^{-18.49}$$/15.24 = 6.1 · 10⁻¹⁰. Good. u = 4.24: 1.04 · 10⁻⁹. So u ≈ 4.245, and σ = 1/(4.245 · 1.4142) = 0.167.

(d) From 0.2 to 0.167, that is 17 per cent less noise. The mistakes fall from 2.9 · 10⁻⁷ to 10⁻⁹, by a factor of almost 300.

**Check.** The factor $$e^{-u^2}$$ alone goes from $$e^{-12.5}$$ to $$e^{-18.0}$$. That is a factor of $$e^{5.5}$$ = 245, and the u in the denominator adds a little ✓.

**Answer:** (a) 2.3 per cent. (b) 3 · 10⁻⁷. (c) σ = 0.167. (d) 17 per cent less noise, almost 300 times fewer mistakes.

</details>

**9.** *Counting primes with an area.* Lesson 8.6 said that near a large number t about one number in ln t is a prime. It estimated the number of primes up to x by x/ln x. But this takes the density at the *end* for all the numbers. It is better to add up the density along the way:

$$\operatorname{Li}(x) = \int_2^x \frac{dt}{\ln t}$$

- (a) Is Li(x) larger or smaller than x/ln x? Give a reason without calculating.
- (b) There is no formula for Li. Integrate by parts, with u = 1/ln t and v = t, and show that the first correction is x/(ln x)². Continue twice.
- (c) Use this for x = 1,000,000. The true number is 78,498.
- (d) How many primes lie between 1,000,000 and 1,001,000? The exact number is 75.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Larger, as soon as x is not very small. 1/ln t falls, so along the way the primes are denser than at the end. (Only below x = 7 the piece from 0 to 2 counts more, which Li leaves out.)

(b) The derivative of 1/ln t is −1/(t (ln t)²). So

$$\int \frac{dt}{\ln t} = \frac{t}{\ln t} + \int \frac{dt}{(\ln t)^2}$$

The remaining integral has the same form with one power more. By parts again: $$t/(\ln t)^2 + 2\int dt/(\ln t)^3$$, and so on:

$$\begin{aligned} & \operatorname{Li}(x) \approx \\[4pt] &\quad \frac{x}{\ln x}\left(1 + \frac{1}{\ln x} + \frac{2}{(\ln x)^2} + \frac{6}{(\ln x)^3}\right) \end{aligned}$$

The factorials come in, because each round brings down one more power.

(c) ln x = 13.8155 and x/ln x = 72,382. The bracket is 1 + 0.07238 + 0.01048 + 0.00228 = 1.08514. So about 78,545. The exact value of Li is 78,627. Both are within 0.2 per cent of 78,498. The old estimate, 72,382, was 8 per cent too small.

(d) The density there is 1/13.8 = 0.0724, and 1,000 numbers contain about 72 primes. For a short stretch a rectangle is enough.

**Check.** In (a), Li is 78,627 and x/ln x is 72,382 ✓.

**Answer:** (a) Larger. (b) Terms 1, 1/ln x, 2/(ln x)², 6/(ln x)³. (c) About 78,545. (d) About 72.

</details>

**10.** *How many spare pumps?* A research station in the Antarctic needs one pump that runs all the time. Such a pump lasts 4 months on average, and it breaks by pure chance. A ship comes every 6 months. If the station has n − 1 spare pumps, it is in trouble at the n-th failure. Measure the time in units of 4 months. Then the n-th failure comes between x and x + dx with the probability

$$\frac{x^{\,n-1}e^{-x}}{(n-1)!}\,dx$$

- (a) Show that the whole area is 1, and that the mean time until the n-th failure is n units.
- (b) The station takes two spares. On average the third failure comes after 12 months, and the ship comes after 6. "So we are twice on the safe side." How likely is trouble all the same?
- (c) How many spares are needed for a risk below 2 per cent?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The area of $$x^{n-1}e^{-x}$$ is Γ(n) = (n − 1)!. Divided by the same number that is 1. The mean is Γ(n + 1)/(n − 1)! = n!/(n − 1)! = n.

(b) 6 months are 1.5 units. For n = 3 we need the integral of ½x²$$e^{-x}$$ from 0 to 1.5. By parts twice, or by looking for (ax² + bx + c)$$e^{-x}$$, the antiderivative is −(½x² + x + 1)$$e^{-x}$$. So

1 − $$e^{-1.5}$$(1 + 1.5 + 1.125) = 1 − 0.2231 · 3.625 = 0.191

Nineteen per cent. In almost one half-year out of five the station is without a pump. The mean says little about the danger.

(c) Each further spare adds one more term of the series of $$e^x$$ to the bracket: 1.5³/6 = 0.5625, then 1.5⁴/24 = 0.2109. With three spares 1 − 0.2231 · 4.1875 = 0.066. With four 1 − 0.2231 · 4.3984 = 0.019. So four spares.

**Check.** The full series is $$e^{1.5}$$ = 4.4817. If the bracket had all the terms, the risk would be 1 − $$e^{-1.5}e^{1.5}$$ = 0 ✓.

**Answer:** (b) 19 per cent. (c) Four.

</details>

### Stretch

**11.** *A letter inside helps to integrate.* The integral

$$I(a) = \int_0^1 \frac{x^a - 1}{\ln x}\,dx$$

looks hopeless for a = 1. But the letter a makes it a function. You may differentiate inside the integral, with respect to a.

- (a) What is the derivative of $$x^a$$ with respect to a? Find I′(a).
- (b) What is I(0)? Find I(a), and then the integral for a = 1.
- (c) Check the case a = 1 with Simpson's rule and four strips. Why is it not very good here?
- (d) Use the same idea on $$\int_0^\infty e^{-at}\,dt = \tfrac1a$$. Differentiate n times with respect to a. What do you find?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x^a = e^{a\ln x}$$, so the derivative is $$x^a \ln x$$. The ln x cancels, and I′(a) = ∫ $$x^a$$ dx = 1/(a + 1).

(b) I(0) = 0, because the numerator is 0. So I(a) = ln(a + 1), and for a = 1 the integral is ln 2 = 0.693.

(c) The curve (x − 1)/ln x is 0 at x = 0 and 1 at x = 1. In between it has the values 0.5410, 0.7213, 0.8690. Simpson: (0 + 2.1640 + 1.4427 + 3.4761 + 1)/12 = 0.674. That is 3 per cent too small. At 0 the curve starts vertically, and there Simpson's parabolas are a bad picture (lesson 10.9).

(d) Each derivative brings a factor −t inside, and outside 1/a becomes −1/a², then 2/a³, then −6/a⁴. The signs cancel:

$$\int_0^\infty t^n e^{-at}\,dt = \frac{n!}{a^{n+1}}$$

It is the formula of Step 6, without integration by parts.

**Check.** (b) For a = 3: (x³ − 1)/ln x is always between 1 and 3 times (x − 1)/ln x, and ln 4 is twice ln 2 ✓.

**Answer:** (a) 1/(a + 1). (b) ln(a + 1), so ln 2. (c) 0.674. (d) $$n!/a^{n+1}$$.

</details>

**12.** *How fast does the factorial grow?* A sequence like 1, 2, 6, 24, … has no slope. But Γ has one.

- (a) Differentiate Γ(x) with respect to x, inside the integral. What do you get at x = 1?
- (b) Problem 13 of lesson 10.13 found γ as the difference of two areas. Use integration by parts on both, with ln t as one of the parts, and show that Γ′(1) = −γ = −0.5772.
- (c) Differentiate Γ(x + 1) = xΓ(x). Find Γ′(2). Why must Γ have its lowest point between 1 and 2?
- (d) Show that Γ′(n + 1)/Γ(n + 1) = $$H_n$$ − γ for whole n. What does this say about the growth of n! for large n?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$t^{x-1} = e^{(x-1)\ln t}$$, so each derivative brings a factor ln t:

$$\Gamma'(x) = \int_0^\infty t^{\,x-1}\,\ln t\;e^{-t}\,dt$$

and Γ′(1) is the integral of ln t · $$e^{-t}$$.

(b) γ is ∫(1 − $$e^{-t}$$)/t dt from 0 to 1 minus ∫$$e^{-t}$$/t dt from 1 to ∞. The part 1/t integrates to ln t. In the first integral the bracket [(1 − $$e^{-t}$$) ln t] is 0 at 1, and at 0 as well, because 1 − $$e^{-t}$$ is about t and t ln t goes to 0. There remains −∫ln t · $$e^{-t}$$ dt from 0 to 1. In the second the bracket [$$e^{-t}$$ ln t] is 0 at both ends. There remains +∫ln t · $$e^{-t}$$ dt from 1 to ∞. The difference is −∫ln t · $$e^{-t}$$ dt over the whole half-line. So γ = −Γ′(1).

(c) Γ′(x + 1) = Γ(x) + xΓ′(x). At x = 1: Γ′(2) = 1 − 0.5772 = 0.4228. At 1 the slope is negative, at 2 it is positive. In between it is 0 at some place. And this is the lowest point of all: a second derivative brings (ln t)² into the integral, so Γ″ is positive, and the slope only rises. Γ falls before this place and rises after it. (It is at 1.4616, and there Γ = 0.8856.)

(d) Divide Γ′(x + 1) = Γ(x) + xΓ′(x) by Γ(x + 1) = xΓ(x):

$$\frac{\Gamma'(x+1)}{\Gamma(x+1)} = \frac1x + \frac{\Gamma'(x)}{\Gamma(x)}$$

Start at −γ for x = 1 and go up n times: $$1 + \tfrac12 + \dots + \tfrac1n - \gamma$$. For large n this is close to ln n. So the relative growth rate of the factorial at n is ln n. That is right: one step further it is multiplied by n + 1.

**Check.** At n = 10: 2.9290 − 0.5772 = 2.3518, and ln 10.5 = 2.3514 ✓.

**Answer:** (b) −0.5772. (c) 0.4228. (d) The growth rate is about ln n.

</details>

**13.** *The tail, more exactly.* Let R(x) be the integral of $$e^{-t^2}$$ from x to infinity.

- (a) Write $$e^{-t^2}$$ as $$\tfrac{1}{2t} \cdot 2t\,e^{-t^2}$$ and integrate by parts. Show that

$$R(x) = \frac{e^{-x^2}}{2x} - \frac12\int_x^\infty \frac{e^{-t^2}}{t^2}\,dt$$

- (b) Use this to show that R(x) lies between $$\left(1 - \tfrac{1}{2x^2}\right)$$ times the formula of Step 8 and the formula itself.
- (c) Give the two bounds for x = 2 and x = 5.
- (d) Go on. The next factors are 1 − 1/(2x²) + 3/(4x⁴) − 15/(8x⁶) + … Calculate the first six terms for x = 2. What do you notice?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With u = 1/(2t) and dv = 2t $$e^{-t^2}$$ dt we have v = −$$e^{-t^2}$$ and du = −1/(2t²) dt. The bracket gives $$e^{-x^2}/(2x)$$, because at infinity it is 0.

(b) The integral that is taken away is positive, so R is smaller than the formula. And in it 1/t² is at most 1/x², so it is at most R/x², and R is again smaller than the formula:

$$\frac12\int_x^\infty \frac{e^{-t^2}}{t^2}\,dt < \frac{1}{2x^2} \cdot \frac{e^{-x^2}}{2x}$$

(c) x = 2: between 0.875 · 0.0045789 = 0.0040065 and 0.0045789. The true value is 0.0041455. x = 5: $$e^{-25}/10$$ = 1.3888 · 10⁻¹², and the lower bound is 0.98 times that, 1.3610 · 10⁻¹². The two differ by only 2 per cent.

(d) Each new integration by parts brings the next odd number and one more 2x² below. So every term is the one before times −1/(2x²), then −3/(2x²), then −5/(2x²), and so on. For x = 2 these factors have the sizes 1/8, 3/8, 5/8, 7/8, 9/8: 1 − 0.1250 + 0.0469 − 0.0293 + 0.0256 − 0.0288 … As long as the factor is below 1, the terms shrink. From the sixth on it is above 1, and they *grow*. This happens for every x, only later if x is larger. The sum has no end. Still, the first few terms come close: 1 − 0.125 + 0.0469 − 0.0293/2 = 0.907, and the true factor is 0.0041455/0.0045789 = 0.905.

**Check.** Each stop gives a bound, once above and once below ✓.

**Answer:** (c) 0.00401 and 0.00458; 1.361 · 10⁻¹² and 1.389 · 10⁻¹². (d) The terms shrink at first and then grow without end. It is a useful sum that does not converge. Stage 11 comes back to it.

</details>

## In a paper

**The paper.** Dan Hendrycks and Kevin Gimpel, "Gaussian Error Linear Units (GELUs)", 2016.

**The question.** A neural network is built from simple parts. Each part gets a number x, and passes on a number that depends on x in some bent way. For a long time the usual rule was the ReLU: pass x on if it is positive, and pass on 0 if it is not. The authors propose a softer rule. BERT and the first GPT models use it.

**The idea.** Do not decide by the sign. Let chance decide, but let large inputs have a better chance. The input x is passed on with the probability Φ(x), and otherwise a 0 is passed on. For x = 2 it almost always gets through, for x = −2 almost never. Then take the average of this game:

> which is Φ(x) × Ix + (1 − Φ(x)) × 0x = xΦ(x).

This average is the new function, **GELU(x) = xΦ(x)**. (I means "leave it as it is".) Why Φ? Φ(x) is the share of a bell curve to the left of x. If the inputs of a layer are spread like a bell, it says *how many of the other inputs are smaller*. The paper: "we scale x by how much greater it is than other inputs".

{% include figure.html name="fi-gelu" caption="The ReLU, the GELU and one of the two short cuts, x σ(1.702x). The GELU dips below 0 and comes back to it. The short cut comes back much more slowly." %}

**The formula.** Then comes the line that you can now read:

$$\operatorname{GELU}(x) = x \cdot \tfrac12\left[1 + \operatorname{erf}\!\left(\frac{x}{\sqrt2}\right)\right]$$

By hand, for x = 1: Φ(1) = 0.841, so GELU(1) = 0.841. For x = −1: Φ(−1) = 1 − 0.841 = 0.159, so GELU(−1) = −0.159. And for x = −3: −3 · 0.00135 = −0.004.

**The slope.** A network learns by slopes, so the slope is the important thing. The product rule, and the integral by its limit:

$$\operatorname{GELU}'(x) = \Phi(x) + x\,\varphi(x)$$

where φ(x) = 0.3989 $$e^{-x^2/2}$$ is the curve inside. The erf does not get any worse by differentiating, it disappears. A second time, with φ′ = −xφ:

$$\operatorname{GELU}''(x) = (2 - x^2)\,\varphi(x)$$

So the bend changes at ±√2, and these are the places where the slope is largest and smallest. At √2 it is 0.9214 + 1.4142 · 0.1468 = 1.129. A slope of a ReLU is never more than 1. A GELU can make a change larger by up to 13 per cent. In a network with many layers these factors multiply, and that is one of the reasons why the scale of the numbers must be watched. The paper does not mention it.

**Two short cuts.** In 2016 erf was slow on many machines. So the paper offers two replacements, "if greater feedforward speed is worth the cost of exactness":

$$\begin{aligned} & 0.5x\left(1 + \tanh\!\left[\sqrt{2/\pi}\,(x + 0.044715x^3)\right]\right) \\[4pt] & \text{or } \; x\,\sigma(1.702x) \end{aligned}$$

Here σ is the logistic function. The paper does not say how good they are, and it does not say where 0.044715 comes from. Both can be found out.

*The second one.* σ(1.702x) follows Φ with an error of at most 0.0095, and that sounds good. But look at the far left. Φ falls like $$e^{-x^2/2}$$, and σ falls only like $$e^{-1.702\lvert x\rvert}$$. At x = −3 the true value is −0.0040. The short cut gives −0.0181, more than four times as much. The largest error is 0.020, at x = −2.3 and at x = 2.3.

*The first one.* Its largest error is 0.0005. If you exchange GELU for this version in a finished network, you change almost nothing. With the other one you do. Programs often call both of them "GELU". If a network gives slightly different results on two machines, this is one of the first things to look at.

**Work it.** You need φ(x) = 0.3989 $$e^{-x^2/2}$$.

- (a) Φ(x) is the integral of φ from −∞ to x. Derive the bracket ½[1 + erf(x/√2)] from this. Take the area to the left of 0 as ½.
- (b) Where does the GELU have its lowest point? Start at x = −0.75, where Φ = 0.2266, and do one step of Newton's method. How low is it?
- (c) Where does the constant 0.044715 come from? Write both functions near 0 as a·x + b·x³, and choose c in √(2/π)(x + cx³) so that both agree. Use $$e^{-t^2}$$ ≈ 1 − t² and tanh u ≈ u − u³/3.
- (d) Your c is not exactly the one in the paper. What could be the reason?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From 0 to x set z = √2 · t, so dz = √2 dt, and the end is at x/√2:

$$\begin{aligned} & \frac{1}{\sqrt{2\pi}}\int_0^x e^{-z^2/2}\,dz \\[4pt] &\quad = \frac{1}{\sqrt\pi}\int_0^{x/\sqrt2} e^{-t^2}\,dt = \tfrac12\operatorname{erf}\!\left(\frac{x}{\sqrt2}\right) \end{aligned}$$

Together with the left half ½ that is the bracket. (0.3989 is 1/√(2π).)

(b) We need the zero of g(x) = Φ(x) + xφ(x). At −0.75: φ = 0.3989 · $$e^{-0.28125}$$ = 0.3011, so g = 0.2266 − 0.2258 = 0.0008. Its slope is (2 − 0.5625) · 0.3011 = 0.4328. Newton: x = −0.75 − 0.0008/0.4328 = −0.752. There GELU = −0.752 · 0.226 = −0.170.

(c) Integrate 1 − t²: erf(t) ≈ (2/√π)(t − t³/3). With t = x/√2:

$$\operatorname{erf}\!\left(\frac{x}{\sqrt2}\right) \approx \sqrt{\frac2\pi}\left(x - \frac{x^3}{6}\right)$$

Now k = √(2/π), and tanh[k(x + cx³)] ≈ kx + kcx³ − k³x³/3. The terms with x agree. That is why √(2/π) stands there. For x³ we need c − k²/3 = −1/6, so

$$c = \frac{2}{3\pi} - \frac16 = 0.0455$$

(d) Our c makes the two curves agree as well as possible *at 0*. The paper's number is a little smaller. It gives up a bit at 0 and wins further out. The program below shows it: the largest error falls from 0.00075 to 0.00047. It was probably found by trying numbers until the worst place was as good as possible. A formula that fits at one point and a formula that fits on a whole stretch are two different aims.

</details>

**Four things for a reader.** If a formula contains a function that you do not know, look for its definition by an integral, and differentiate: the slope is often simpler than the function. If a paper offers a "short cut", ask how large the error is and *where* it is largest. If a constant falls from the sky, try to derive it from the first terms near 0. And if two programs use the same name, check that they use the same function.

## In code

Optional. Nothing later depends on it.

The program knows nothing about erf. It gets only the curve inside. From this it makes the function with Simpson's rule, and solves equations with Newton's method, where the curve inside is the slope. Then it compares the GELU with its short cuts.

```python
"""Functions made from the curve inside the integral, and nothing else."""
from math import cos, erf, exp, pi, sin, sqrt, tanh


def area(f, a, x, strips=200):
    """The integral of f from a to x, with Simpson's rule."""
    h = (x - a) / strips
    total = f(a) + f(x)
    for k in range(1, strips):
        total += (4 if k % 2 else 2) * f(a + k * h)
    return total * h / 3


def solve(f, a, target, x):
    """The x at which the area from a reaches the target: Newton."""
    for _ in range(20):
        x -= (area(f, a, x) - target) / f(x)
    return x


def bell(t):
    return 2 / sqrt(pi) * exp(-t * t)


def gelu(x):
    return x * (1 + erf(x / sqrt(2))) / 2


def by_tanh(c):
    return lambda x: x * (1 + tanh(sqrt(2 / pi) * (x + c * x ** 3))) / 2


def by_sigma(x):
    return x / (1 + exp(-1.702 * x))


if __name__ == "__main__":
    print("   x   own table     library")
    for x in (0.5, 1, 2, 3):
        print(f"{x:4} {area(bell, 0, x):11.7f} {erf(x):11.7f}")
    for target in (0.5, 0.95):
        print(f"area {target} is reached at {solve(bell, 0, target, 1):.4f}")

    print("\nshort cut          largest error      at x")
    places = [k / 100 for k in range(-600, 1)]
    for name, f in (("tanh, 0.044715", by_tanh(0.044715)),
                    ("tanh, 0.0455", by_tanh(2 / (3 * pi) - 1 / 6)),
                    ("sigma(1.702x)", by_sigma)):
        worst = max(places, key=lambda x: abs(f(x) - gelu(x)))
        print(f"{name:16} {abs(f(worst) - gelu(worst)):13.5f} "
              f"{worst:13.2f}")
```

```text
   x   own table     library
 0.5   0.5204999   0.5204999
   1   0.8427008   0.8427008
   2   0.9953223   0.9953223
   3   0.9999779   0.9999779
area 0.5 is reached at 0.4769
area 0.95 is reached at 1.3859

short cut          largest error      at x
tanh, 0.044715         0.00047         -2.70
tanh, 0.0455           0.00075         -2.47
sigma(1.702x)          0.02033         -2.27
```

The first two columns agree in all digits. The solutions 0.4769 and 1.3859 are the ones for the pipe and for the rice.

**Your turn.** Lay tram lines and railways. For R = 50 and L = 20, and then for R = 300 and L = 60, find the end of the transition and the distance by which the circle has to move. Compare this distance with L²/(24R), a formula that road builders know by heart.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def transition(radius, length):
    """End of the transition, and the shift of the circle."""
    def turn(s):
        return s * s / (2 * radius * length)

    x = area(lambda s: cos(turn(s)), 0, length)
    y = area(lambda s: sin(turn(s)), 0, length)
    return x, y, y + radius * cos(turn(length)) - radius


print("   R    L   forwards   sideways    shift   L^2/(24R)")
for R, L in ((50, 20), (300, 60)):
    x, y, shift = transition(R, L)
    print(f"{R:4} {L:4} {x:10.3f} {y:10.3f} {shift:8.4f} "
          f"{L * L / (24 * R):10.4f}")
```

```text
   R    L   forwards   sideways    shift   L^2/(24R)
  50   20     19.920      1.330   0.3329     0.3333
 300   60     59.940      1.999   0.4998     0.5000
```

The formula of the road builders is very good. You will be able to derive it in Stage 11, from the first two terms of the sine and the cosine.

</details>
