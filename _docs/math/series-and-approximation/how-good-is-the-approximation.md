---
title: "How Good Is the Approximation?"
description: "A crane inspector does not ask how large the error of a display is. The question is how large it can be at most, and in which direction. You learn to answer with a number: take the first term that you left out, and put in the worst value of the derivative instead of the one at the start. You see what alternating signs give for nothing, how fast the layers of the exponential close, and why road builders may use their short rule. And you learn to read the small words of papers, to first order, to leading order, O(x²), negligible, as promises with a price: small compared with what, which constant, over which range?"
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/series-and-approximation/taylor-polynomials/
  - /math/series-and-approximation/the-series-everyone-uses/
  - /math/differential-calculus/the-mean-value-theorem/
  - /math/limits-and-continuity/orders-of-growth/
next:
  - /math/series-and-approximation/stirling-and-asymptotic-formulas/
---

## The problem

A crane has an arm of 40 metres. When the arm is raised to the angle θ, the hook hangs 40 · cos θ metres in front of the foot of the arm. This distance is called the reach, and lives depend on it. The farther out the hook, the less the crane may lift. A small chip works out the reach and takes the permitted load from a table.

The chip can only add and multiply. So the programmer has used the series of the last lessons:

$$\cos\theta \approx 1 - \frac{\theta^2}{2} + \frac{\theta^4}{24}$$

The arm goes from 0° up to 70°. Today an inspector has come.

"How far can the display be off?"

"The next term is $$\tfrac{\theta^6}{720}$$. At 70° that is 18 centimetres for our arm. So about 18 centimetres."

"I did not ask *about*. I asked how far *at most*."

The programmer has tried 100 angles. The largest error was 18 centimetres, at 70°.

"And between your angles? And will you do it all again when the arm is 50 metres long?" The inspector looks at the older cranes on the site. Their chips stop after θ²/2. "And those?"

| angle | true reach | with θ² | with θ⁴ |
| --- | --- | --- | --- |
| 10° | 39.392 | 39.391 | 39.392 |
| 30° | 34.641 | 34.517 | 34.642 |
| 50° | 25.712 | 24.769 | 25.736 |
| 70° | 13.681 | 10.147 | 13.861 |

{% include figure.html name="gd-crane" caption="The arm at 70 degrees, and where the hook hangs. The old chip believes that the hook is three and a half metres nearer than it is. The new one puts it a little too far out." %}

Look at the last row. Both chips are wrong, but not in the same way. The new one shows a little *more* reach than there is. So it allows a little less load than it could, and nobody gets hurt. The old one shows 10.1 metres when the hook is 13.7 metres out. It allows a load that the crane cannot hold. For this inspector the direction of an error matters as much as its size.

Lesson 11.4 told you that the miss is *about* the first term that you leave out. That is an estimate. **How do you turn it into a guarantee: at most so much, in this direction, for every angle in the range?**

## Building the idea

### Step 1: "About" is not "at most"

Take $$e^2$$, and stop the series after the square:

$$1 + 2 + \frac{2^2}{2} = 5$$

The next term is $$\tfrac{2^3}{6} = 1.33$$. So the miss is about 1.33? The true value is 7.389. The miss is 2.39, almost twice as much.

Nothing was wrong with the rule. It speaks about *small* steps, and 2 is not small here. After the first missing term come more of them, and for a positive step they all pull in the same direction. The rule cannot warn you, because it does not know where "small" ends.

{% include figure.html name="gd-about" caption="The miss of 1 + h + h²/2, the next term, and the guarantee that you will find in Step 2. For small steps all three run together. At h = 2 the next term promises far too little." %}

And testing? The programmer has looked at 100 angles. Between them the curve could do anything, as far as the tests know. An argument that covers *every* angle must come from somewhere else.

### Step 2: Only one thing can drive them apart

Two cars start side by side. They have the same place, the same speed and the same acceleration. One of them is the *polynomial car*. It knows nothing else, so it keeps its acceleration for ever. The other one is the true car. What can come between them?

Only a *change* of the acceleration, that is, the third derivative. Suppose you know that it is never larger than M. Then look at what the difference can do after the time t:

- the accelerations differ by at most M · t
- so the speeds differ by at most M · t²/2
- so the places differ by at most M · t³/6

Each line is the one above, added up over the time (lesson 10.3). Nothing about the true car was used, except that one number M.

{% include figure.html name="gd-ladder" caption="How a limit for the third derivative climbs down. Each picture is the area under the one before it. The shaded part is where the true car can be, compared with the polynomial car." %}

This is the ladder of lesson 9.14, and it has as many rungs as you like. Stop a Taylor polynomial at order n. Let M be a number that the *next* derivative, number n + 1, never exceeds in size on the way from a to a + h. Then you climb down n + 1 rungs, and

$$\lvert\text{miss}\rvert \le \frac{M\,\lvert h\rvert^{\,n+1}}{(n+1)!}$$

Read it slowly, because you know almost all of it. It is the next term of the series. Only one thing has changed. In the next term stands the derivative *at the start*. Here stands its *worst value on the way*.

> **The guarantee.** Take the first term that you left out, and put in the worst value of the derivative instead of the value at the start.

For the car that ran away from $$1 + h + \tfrac{h^2}{2}$$: the third derivative of $$e^x$$ is $$e^x$$. On the way from 0 to 2 it is worst at the end, and there it is 7.39. So the miss is at most 7.39 · 8/6 = 9.9. The true miss is 2.39. The guarantee is generous, but it holds.

### Step 3: Find an M

You do not need the exact largest value. *Any number that is certainly not too small will do.* A clumsy M gives a true guarantee, only a weaker one.

- **Sine and cosine: M = 1.** Every derivative is a sine or a cosine again, with a sign. That is why they are so pleasant.
- **The exponential: its value at the upper end.** Going to the left from 0, that is 1. Going to the right it is $$e^h$$, and you may take $$3^h$$ if you have no calculator.
- **Roots, logarithms, 1/x: the end that lies nearer to the bad place.** These functions get wilder towards 0. For √x between 100 and 104 the worst place is 100. Between 96 and 100 it is 96.
- **No formula at all.** Then M comes from the world. A motor has a largest force. A lift may not jerk harder than some rule allows. This is the most useful case of all, and Problem 8 is about it.

Now the crane. The new chip stops at θ⁴. The cosine has no θ⁵, so the polynomial is also the one of order 5, and the next derivative is number 6. With M = 1:

$$\begin{aligned} \lvert\text{miss of the reach}\rvert & \le 40 \cdot \frac{\theta^6}{720} \\[4pt] & \le 40 \cdot \frac{1.2218^6}{720} \\[4pt] & = 0.185 \text{ m} \end{aligned}$$

The bound grows with θ. So its value at 70° covers *every* angle below. There is no "between the test points" any more. And for an arm of 50 metres you change the 40 into a 50, and get 23.2 centimetres. No new tests.

(70° is 1.22173 radians. A guarantee is always rounded to the safe side, so take 1.2218, and in the end write 19 centimetres, not 18.)

### Step 4: In which direction?

The ladder works from below as well. If the derivative number n + 1 lies between m and M on the way, then for a step to the right

$$\begin{aligned} \frac{m\,h^{n+1}}{(n+1)!} & \le \text{truth} - \text{polynomial} \\[4pt] & \le \frac{M\,h^{n+1}}{(n+1)!} \end{aligned}$$

So if that derivative keeps *one sign*, you know the direction of the miss.

For the new chip it is the sixth derivative of the cosine, which is −cos. From 0° to 70° it is negative. So truth minus display is negative: *the display never shows too little.* That is the safe side. For the old chip it is the fourth derivative, which is +cos, positive all the way. Truth minus display is positive: the display always shows too little, by up to 40 · θ⁴/24. At 70° that is 3.72 metres. The inspector takes the old cranes out of service.

{% include figure.html name="gd-walls" caption="The reach of the arm, and the two chips. Each guarantee is a band, and it lies on one side only. The band of the old chip opens fast. At 70 degrees it is almost four metres wide." %}

**When the signs alternate, you get all this for nothing.** Lesson 11.2 showed it: if the terms take turns in sign, and their sizes fall to 0, then the truth lies between any two neighbouring sums. So *the miss is smaller than the next term, and it has the sign of the next term.* No derivative, no M. This works for the sine and the cosine, and for x between 0 and 1 also for ln(1 + x), 1/(1 + x), √(1 + x) and the arctangent.

An old debt can be paid here. Lesson 8.6 asked you to believe that h − sin h ~ h³/6. The two neighbours say, for a small positive h,

$$\frac{h^3}{6} - \frac{h^5}{120} \le h - \sin h \le \frac{h^3}{6}$$

Divide by h³/6. The quotient lies between 1 − h²/20 and 1, so it goes to 1. That is what ~ means.

**When all signs are the same, use a geometric cap.** For $$e^2$$ the missing terms are 8/6, 16/24, 32/120 and so on. Each is at most half of the one before, because the factor is 2/4, then 2/5, then 2/6. So together they are at most

$$\frac86\left(1 + \frac12 + \frac14 + \dots\right) = 2 \cdot \frac86 = 2.67$$

The true miss is 2.39. This is much closer than the 9.9 from Step 2, for the same amount of work. In general: *if from the first missing term on every factor is at most q, and q is below 1, the miss is at most that term divided by 1 − q.*

You have three tools now. Look at the signs first.

| the missing terms | the miss is at most |
| --- | --- |
| take turns in sign and fall | the first of them |
| have factors of at most q | the first of them, divided by 1 − q |
| are not known | the next term with the worst derivative |

### Step 5: The miss itself

So far you have a fence around the miss. Can you say what it *is*?

Go back to the two cars, with order 1. Both have the same place and the same speed at the start. The polynomial car keeps its speed. The true car presses the pedal, now more, now less. The acceleration f″ at the time t adds a little to the speed, namely f″ dt. And this extra speed then lasts *for the rest of the time*, h − t. So it adds f″ · (h − t) dt to the way. Add up all of it:

$$\text{miss} = \int_0^h (h - t)\,f''(a + t)\,dt$$

*An early push counts more than a late one.* A push at the last moment changes the speed, but it has no time left to change the place.

For the order n the rest of the time enters n times:

$$\text{miss} = \int_0^h \frac{(h - t)^n}{n!}\,f^{(n+1)}(a + t)\,dt$$

This is not a bound. It is exactly the miss. (Textbooks call the miss the **remainder**, and this is its *integral form*. In papers it is often the **truncation error**.)

{% include figure.html name="gd-weight" caption="How much a push at each moment counts at the end, for the orders 1, 2 and 5. Each curve is drawn with its own largest value as 1. The higher the order, the more only the beginning matters." %}

An integral with a weight is an average (lesson 10.12). The weight here is never negative, and altogether it is h to the power n + 1, divided by (n + 1)!. So the miss is that number, times *some average value* of the derivative on the way. And a derivative without jumps takes its average value somewhere. Call this place ξ, the Greek letter xi. Then

$$\text{miss} = \frac{f^{(n+1)}(\xi)}{(n+1)!}\,h^{n+1}$$

This is **Lagrange's form** of the miss. It is *exactly* the next term, only that the derivative is taken at a place that nobody tells you. That does not make it useless. You know that ξ lies between a and a + h, and that is all you need to put in the worst value.

It also explains why the rough rule of lesson 11.4 is so good. The weight sits near the start. So for steps that are not too large ξ lies near a, and the higher the order, the nearer (Problem 11). For the crane at 70° it is ξ = 13°. For √104 from the tangent at 100 it is 101.3.

### Step 6: More terms, or a smaller step?

The guarantee has two knobs: the order n and the step h.

**The step.** Halve h, and the bound falls by the factor $$2^{n+1}$$. The higher the order, the more a smaller step pays. There is a cheap way to get one: do not put a at the edge of the range, but in the *middle*. Then no place is farther away than half the range (Problem 10).

**The order.** Does the miss always go to 0 if you take more and more terms? For the exponential the bound is at most $$e^h$$ times

$$\frac{h^{n+1}}{(n+1)!}$$

With each new layer this number gets the factor $$\tfrac{h}{n + 1}$$. While n + 1 is smaller than h, the factor is above 1, and the terms still *grow*. But n goes on and h stays. Sooner or later the factor is below ½, then below a tenth. In the end the factorial beats every power. Lesson 10.4 asked how fast the layers close. This is the answer: *first you have to pay your way up to n = h. After that it goes faster and faster.*

{% include figure.html name="gd-layers" caption="The part of e to the power x that is still missing after n layers, on a logarithmic scale. For a larger x the curve stays at the top for a while. Then it drops, and it gets steeper and steeper." %}

For ten correct digits you need the powers of x up to the 12th at x = 1, up to the 16th at x = 2, the 36th at x = 10 and the 54th at x = 20. With M = 1 the sine and the cosine work in the same way. So for these three functions the miss goes to 0 for *every* x. Lesson 11.5 proved this with a quantity that does not change. Here is a second proof, and it also tells you how many terms you need.

But it is not always so. The derivatives of 1/(1 + x²) at 0 grow as fast as the factorial. Then M/(n + 1)! does not shrink, and only the power of h is left. For h = 1 or more it does not help. There the knob "order" is broken, and you must turn the other one (lesson 11.3 told you where the border is).

{% include viz.html type="function-plot" family="walls" caption="A curve, its polynomial and the band in which the guarantee keeps the truth. Move the point of contact, change the order, and see where the band becomes worthless." %}

### Step 7: The small words in papers

Papers rarely write bounds. They use a few fixed phrases instead. Each of them is a promise, and each of them leaves something out.

**"To first order in x."** The terms up to x¹ are kept. The miss is of the size of x². (Second order: x² is kept too.)

**"To leading order."** Only the first term that is not 0 is kept, *whatever its power is*. To leading order x − sin x is x³/6. That is a term of third order.

**"1 + x + O(x²)."** There is *some* number C and *some* range around 0 in which the miss is at most C · x². The paper does not tell you C. It does not tell you the range. If C is 1,000, then at x = 0.01 the miss can be 0.1, ten times as large as the x that was kept.

**"f ~ g."** The quotient goes to 1. So the *relative* miss goes to 0. The difference may even grow. The next lesson lives from that.

**"Higher-order terms are negligible."** Somebody has decided this. Ask: compared with what?

**"Uniformly for all x between 0 and 1."** *One* C serves the whole range. Without this word there may be a C for every single x, and no C that works for all of them.

So three questions turn a phrase into a guarantee:

1. *Small compared with what?* Find the ratio that is small. A time of 0.05 seconds is not small. It can be small compared with a second, or large compared with a thousandth.
2. *Which constant?* It is the worst value of the next derivative, divided by a factorial.
3. *Over which range?* Go to its worst end, and put it in.

The programmer can answer now: "At most 19 centimetres too far out and never too near, for every angle from 0° to 70°, with an arm of 40 metres." The inspector signs.

## Where the formula comes from

**The ladder.** Let R(h) be the truth minus the polynomial at the step h. At h = 0 the function R and its first n derivatives are all 0, because the polynomial was built like that (lesson 11.4). The derivative number n + 1 of R is the one of f, because the polynomial is used up. Let it be at most M on the way, and let h be positive.

Now run races as in lesson 9.14. Two functions start together, and the one with the smaller rate stays behind.

$$\begin{aligned} & R^{(n+1)}(h) \le M \\[4pt] & R^{(n)}(h) \le M h \\[4pt] & R^{(n-1)}(h) \le M\,\tfrac{h^2}{2} \\[4pt] & \quad\dots \\[4pt] & R(h) \le M\,\tfrac{h^{n+1}}{(n+1)!} \end{aligned}$$

In each line both sides are 0 at h = 0, and the line above compares their rates. With −M in place of M the same ladder bounds R from below, and with any m it gives the double inequality of Step 4. For a step to the left, look at the function in a mirror: f(a − h) has the same derivatives, up to signs.

**The exact miss.** Start with the fundamental theorem and use integration by parts:

$$f(a + h) = f(a) + \int_0^h 1 \cdot f'(a + t)\,dt$$

You need an antiderivative of 1 with respect to t. You may choose any (lesson 10.6). Take −(h − t), because it is 0 at the upper end. Then

$$\begin{aligned} & \int_0^h f'(a + t)\,dt \\[4pt] &\quad = \Big[-(h - t)\,f'(a + t)\Big]_0^h \\[4pt] &\qquad + \int_0^h (h - t)\,f''(a + t)\,dt \\[4pt] &\quad = h\,f'(a) \\[4pt] &\qquad + \int_0^h (h - t)\,f''(a + t)\,dt \end{aligned}$$

There is the tangent, and there is its miss. Do it again. The antiderivative of h − t is −½(h − t)². The edge gives ½h² f″(a), the next Taylor term, and the new integral contains ½(h − t)² f‴. Each round takes one Taylor term out of the integral. After n rounds you have the formula of Step 5.

So the whole Taylor polynomial with its miss is nothing but the fundamental theorem, integrated by parts n times.

**Lagrange's form.** On the way the derivative lies between its smallest value m and its largest value M. The weight is not negative, so the integral lies between m and M times the total weight, and that is

$$\int_0^h \frac{(h - t)^n}{n!}\,dt = \frac{h^{n+1}}{(n+1)!}$$

So the miss divided by this number lies between m and M. A function without jumps takes every value between its smallest and its largest (lesson 8.7). So there is a place ξ where the derivative has just this value.

**The geometric cap.** If each missing term is at most q times the one before, the missing terms are at most T, Tq, Tq², and so on. Together that is T/(1 − q), by lesson 5.4.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Write down the first term that you left out. Do the signs take turns? Then that is your guarantee, with its sign. If not, ask what the next derivative can be at its worst between a and a + h, and put that in. If you forget why, think of the two cars: only the next derivative can drive them apart, and it has to be added up n + 1 times.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The rule of the road builders

A tram cannot go from a straight track into a circle at once. The passengers would fall over. So the builders lay a *transition curve* between the two. Its bend grows evenly from 0 to the bend of the circle (lessons 9.10 and 10.14). But this curve needs room. The whole circle has to move aside a little, away from the straight track. The builders know by heart how far:

$$p \approx \frac{L^2}{24\,R}$$

L is the length of the transition and R the radius of the circle. In lesson 10.14 the computer found 0.3329 metres for R = 50 and L = 20, and the rule says 0.3333. You were promised that you would be able to derive it.

{% include figure.html name="gd-spiral" caption="A straight track, a transition curve and the circle. Without the transition the circle would touch the straight line. With it, the circle has to move aside by p. The bend is drawn much sharper than in reality." %}

**Asked.** Where does the rule come from? How wrong can it be at most? For which curves may you use it?

**Plan.** After s metres of the transition the track has turned by the angle u = s²/(2RL). At its end that is θ = L/(2R). A track that points in the direction u moves aside by sin u for each metre. So the transition moves aside by

$$y = \int_0^L \sin\frac{s^2}{2RL}\,ds$$

A circle that begins at the straight track has moved aside by R(1 − cos θ) when it reaches the same direction. The circle must fit to the end of the transition, so p = y − R(1 − cos θ). Put in the first term of each series. Then ask for the misses.

**Work.** *The first terms.* With sin u ≈ u you get

$$y \approx \int_0^L \frac{s^2}{2RL}\,ds = \frac{L^2}{6R}$$

With 1 − cos θ ≈ θ²/2 the circle gives R · L²/(8R²) = L²/(8R). The difference is

$$\left(\frac16 - \frac18\right)\frac{L^2}{R} = \frac{L^2}{24\,R}$$

There is the rule.

*The guarantee.* The signs of both series alternate. So sin u lies between u − u³/6 and u. Integrate the u³/6 as well, and y is smaller than L²/(6R) by at most

$$\int_0^L \frac{1}{6}\left(\frac{s^2}{2RL}\right)^3 ds = \frac{L^4}{336\,R^3}$$

In the same way the circle's part is smaller than L²/(8R) by at most R · θ⁴/24 = L⁴/(384R³). The first miss makes p smaller, the second makes it larger. In the worst case only one of them happens. So

$$\left\lvert\,p - \frac{L^2}{24R}\right\rvert \le \frac{L^4}{336\,R^3}$$

For the tram: 160,000/42,000,000 = 0.0038 metres. The rule is right to 4 millimetres, and for a tram that is enough. You could stop here.

*One term more.* But the true miss was only about 0.0005. The guarantee is eight times too careful. Why? Take one more term in both series, and look:

$$\frac{1}{336} - \frac{1}{384} = \frac{1}{2688}$$

The two misses do not only have the same form. They are nearly equal, and seven eighths of them cancel. A guarantee must assume the worst of each part, and it cannot see that. So with the next terms

$$p \approx \frac{L^2}{24\,R} - \frac{L^4}{2688\,R^3}$$

For the tram that is 0.333333 − 0.000476 = 0.332857. For the railway of lesson 10.14, with R = 300 and L = 60, it is 0.5 − 0.000179 = 0.499821. The computer said 0.3329 and 0.4998 ✓.

**Close.** When may you use the short rule? Divide its miss by p itself: the relative miss is

$$\frac{L^4}{2688R^3} \cdot \frac{24R}{L^2} = \frac{1}{112}\left(\frac LR\right)^2$$

So the quantity that has to be small is L/R. For L = R this is 0.9 per cent, and the terms after it add less than 0.1 per cent. (The next terms are L⁶/(42,240R⁵) from the transition and L⁶/(46,080R⁵) from the circle, again with opposite signs. So together they are at most L⁶/(42,240R⁵), which is 0.06 per cent of p for L = R.) *As long as the transition is not longer than the radius, the rule is right to 1 per cent.* Now the rule has everything that a rule needs: what is small compared with what, a constant, and a range.

### Example 2: Your move. How far do the short forms reach?

Lesson 11.5 gave you a list of short forms, such as sin x ≈ x and $$e^x \approx 1 + x$$. They are "for small x". You want to hang a table over your desk that says *how* small. Let the rule be: at most 1 per cent of the true value.

- (a) sin x ≈ x. Up to which angle? Give it in degrees too.
- (b) cos x ≈ 1, and cos x ≈ 1 − x²/2.
- (c) $$e^x \approx 1 + x$$ for x > 0.
- (d) √(1 + x) ≈ 1 + x/2 for x > 0, and 1/(1 + x) ≈ 1 − x.
- (e) ln(1 + x) ≈ x for x > 0. The reach is much shorter than for the others. Why?

<details class="check" markdown="1">
<summary>Part (a): the sine</summary>

The signs alternate. So x is too large, by at most x³/6. And the true value is at least x − x³/6. You need

$$\frac{x^3}{6} \le 0.01\left(x - \frac{x^3}{6}\right)$$

Divide by x and collect: 1.01 · x²/6 ≤ 0.01. So x² ≤ 0.0594 and x ≤ 0.2437. That is 13.9°.

(The true border lies at 13.99°. The guarantee gives away almost nothing.)

</details>

<details class="check" markdown="1">
<summary>Part (b): the cosine</summary>

*With 1.* The miss is at most x²/2, and the cosine is at least 1 − x²/2. So 1.01 · x²/2 ≤ 0.01, and x ≤ 0.1407. That is 8.0°.

*With 1 − x²/2.* The miss is at most x⁴/24. You need x⁴/24 ≤ 0.01 · (1 − x²/2). Try it. At 0.65 there stands 0.0074 ≤ 0.0079 ✓. At 0.66 there stands 0.0079 ≤ 0.0078, no. So the reach is 0.65, which is 37°.

*One more term, and the angle is more than four times as large.*

</details>

<details class="check" markdown="1">
<summary>Part (c): the exponential</summary>

The signs do not alternate. The second derivative is $$e^x$$, and it is worst at the end. So the miss is at most $$e^x \cdot \tfrac{x^2}{2}$$. That looks bad, but you want it as a part of the true value, and that is $$e^x$$ too. It cancels:

$$\frac{\text{miss}}{e^x} \le \frac{x^2}{2} \le 0.01$$

So x ≤ 0.1414. (The true border is 0.1486.)

</details>

<details class="check" markdown="1">
<summary>Part (d): the root and the fraction</summary>

*The root.* √(1 + x) = 1 + x/2 − x²/8 + … The signs alternate from the second term on. So the miss is at most x²/8, and the root is at least 1. From x²/8 ≤ 0.01 you get x ≤ 0.2828. (The true border is 0.327.)

*The fraction.* Here you can write the miss down exactly:

$$\frac{1}{1 + x} - (1 - x) = \frac{1 - (1 - x^2)}{1 + x} = \frac{x^2}{1 + x}$$

As a part of the true value 1/(1 + x) that is just x². So the reach is 0.1, exactly.

</details>

<details class="check" markdown="1">
<summary>Part (e): the logarithm</summary>

The miss is at most x²/2, and ln(1 + x) is at least x − x²/2. You need 1.01 · x²/2 ≤ 0.01 · x, so x ≤ 0.0198. That is only 2 per cent.

The miss is not larger than for the exponential. But the *value* is much smaller. $$e^x$$ is near 1, and ln(1 + x) is near x. The same x²/2 is compared with 1 in one case, and with x in the other. *A relative miss asks how large the answer is.*

And the sine? It is near x as well. But its x² term is 0, so its miss is x³/6. That saves it.

{% include figure.html name="gd-reach" caption="Where nine short forms are right to 1 per cent, for positive x. The bars show the true borders. The numbers that you found by hand lie a little to the left of them." %}

</details>

### Example 3: Off the usual path. The motor that ran away

You have built a small drone. Before you let it fly, you want to fly it in the computer. The simulator needs the motors. A motor does not reach the ordered speed at once. The gap g between the ordered and the true speed closes at a rate that is proportional to the gap, with a time constant of 20 milliseconds (lesson 10.15):

$$g' = -\frac{g}{0.02}$$

The flight controller gives 20 orders in a second. So you let the simulator make a step every h = 0.05 seconds, and each step uses the first order: the new gap is g + g′ · h. A tutorial on the web says: "The error of one step is O(h²)."

**The wrong turn.** "h is 0.05, so h² is 0.0025. A quarter of a per cent. That is more than good enough."

You order 1,000 turns a minute more. The gap is 1,000. The simulator prints

$$\begin{aligned} & 1{,}000 \quad -1{,}500 \quad 2{,}250 \\[4pt] & -3{,}375 \quad 5{,}063 \quad \dots \end{aligned}$$

After half a second it is 57,665. You search for the mistake in the motor, in the controller and in your wiring diagram. You find none.

**What went wrong.** Ask the three questions. *Which constant?* The second derivative is g/0.02², that is 2,500 · g. On the way it is worst at the start. So the miss of one step is at most

$$\tfrac12 \cdot 2{,}500\,g \cdot 0.0025 = 3.125\,g$$

*The miss can be three times as large as the gap itself.* The sentence with the O was not false. It only did not tell you that a 1,250 was hidden in it. *Small compared with what?* With the time constant. And h/0.02 = 2.5. The step was never small.

In truth the gap shrinks to $$e^{-2.5} = 0.082$$ of itself. The first order says 1 − 2.5 = −1.5.

{% include figure.html name="gd-motor" caption="The gap of the motor and what the simulator makes of it. Each step follows the tangent for 50 milliseconds. But after 20 milliseconds the tangent has already arrived at zero." %}

**How to notice.** There are three alarms.

*The unit.* h² is not 0.0025. It is 0.0025 seconds squared. In milliseconds the same thing is 2,500. A number that becomes large or small when you change the unit cannot be "small". Only a ratio can.

*The sign.* In this equation the gap closes more and more slowly and never jumps over the goal. Your numbers change their sign at every step.

*Halve the step.* If the answer changes completely, you never were in the region of small steps.

**The right way.** Compare h with the time constant, and let x = h/0.02.

| step | x | 1 − x | truth |
| --- | --- | --- | --- |
| 2 ms | 0.1 | 0.90 | 0.905 |
| 10 ms | 0.5 | 0.50 | 0.607 |
| 20 ms | 1 | 0 | 0.368 |
| 40 ms | 2 | −1 | 0.135 |
| 50 ms | 2.5 | −1.5 | 0.082 |

With 2 milliseconds the miss is at most ½ · 0.1² = 0.005 of the gap. With 40 the simulated motor swings to and fro for ever. Above 40 it runs away. And there is a third way that costs nothing: multiply by $$e^{-x}$$. For this equation that is exact for a step of any length.

## What people get wrong

**The derivative is taken at the start.** Then you have the estimate, not the guarantee. *How to notice:* ask at which place on the way the next derivative is at its worst. If it is at the far end, the far end belongs into the formula.

**O(h²) is read as "tiny".** It means "at most C · h², for some C that I do not tell you". *How to notice:* you cannot name C. Then you do not have a guarantee yet.

**The bound is taken for the error.** For $$e^2$$ the guarantee was 9.9 and the miss was 2.39. A bad guarantee does not make a bad approximation. It only means that you have not proved enough. *How to notice:* before you throw a formula away, test it at one point.

**The alternating rule is used too early.** Lesson 11.2 had the series ½ − 1 + ⅛ − ¼ + 1/32 − 1/16 + … The signs take turns and the terms go to 0. But they do not fall *steadily*. After the first term the sums are −0.5, −0.375, −0.625, −0.594, and the value is −0.667. It lies between none of them. *How to notice:* compare each size with the one before. (The sine and the cosine are better than the rule. There the ladder shows that it holds for every x, even where the terms still grow.)

**One place is tested, a whole range is promised.** *How to notice:* the sentence contains "for all", but the argument contains one number. Go to the worst end of the range.

**Misses are allowed to cancel.** "One part is too large and the other too small, so together it is fine." That may be true, as with the tram. But a guarantee has to *add* the sizes, unless you can prove that they cancel. *How to notice:* there is a minus sign between two misses.

**Degrees.** The bound θ⁶/720 with θ = 70 gives 163 million. *How to notice:* M = 1 holds for the derivatives in radians only.

**The world is forgotten.** The crane's display is right to 19 centimetres *if* the arm is 40 metres long, straight and stiff. Under a load it bends. *How to notice:* your bound speaks about a formula. Ask what the formula leaves out.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Say how large the miss can be at most, and on which side of the approximation the truth lies.

- (a) sin 0.3 ≈ 0.3 − 0.3³/6 = 0.2955
- (b) cos 0.5 ≈ 1 − 0.5²/2 = 0.875
- (c) $$e^{0.2} \approx 1 + 0.2 + 0.02 = 1.22$$
- (d) √26 ≈ 5.1, from the tangent at 25

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The signs alternate. The next term is +0.3⁵/120 = 0.00002025. So the truth lies above, by at most 0.0000203.

(b) The next term is +0.5⁴/24 = 0.0026042. The truth lies above, by at most 0.00261.

(c) All signs are plus. The third derivative is $$e^x$$. At its worst, at the upper end, it is $$e^{0.2}$$, and that is below $$3^{0.2} = 1.246$$. So take 1.25. The miss is at most 1.25 · 0.008/6 = 0.00167, and the truth lies above. (At the lower end the derivative is 1. So the miss is also at least 0.00133.)

(d) The second derivative of √x is $$-\tfrac14x^{-3/2}$$. It is negative, so the truth lies below. It is worst at 25, where $$x^{3/2} = 125$$, and there its size is 1/500. So the miss is at most ½ · 1/500 · 1² = 0.001.

**Check.** The true values are 0.29552021, 0.877583, 1.221403 and 5.099020. The misses are 0.0000202, 0.00258, 0.00140 and −0.00098 ✓. All four guarantees hold, and none gives much away.

**Answer:** (a) at most 0.0000203, truth above. (b) At most 0.00261, above. (c) At most 0.00167, above. (d) At most 0.001, below.

</details>

**2.** You want an error below one millionth. Up to which power do you have to go?

- (a) e, from $$1 + 1 + \tfrac12 + \tfrac16 + \dots$$ You may use that e < 3.
- (b) cos 1
- (c) ln 1.5, from the series for ln(1 + x) with x = 0.5
- (d) ln 1.5 again, but as ln((1 + y)/(1 − y)) with y = 0.2. That is 2(y + y³/3 + y⁵/5 + …).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) After the power n the miss is at most 3/(n + 1)!. For n = 8 that is 3/362,880 = 0.0000083, too much. For n = 9 it is 3/3,628,800 = 0.00000083. So go up to the 9th power.

(b) The signs alternate. The first missing term must be below one millionth. 1/8! = 0.000025 is not, 1/10! = 0.00000028 is. So 1/10! may be missing, and you go up to the 8th power. That is five terms.

(c) Again the signs alternate. The terms are 0.5ⁿ/n. For n = 15 you get 0.0000020, for n = 16 you get 0.00000095. So go up to the 15th power. Here no factorial helps.

(d) All signs are plus, so use the cap. From one term to the next the factor is a little less than y² = 0.04. The y⁷ term is 2 · 0.2⁷/7 = 0.0000037, too large to be left out. The y⁹ term is 2 · 0.2⁹/9 = 0.000000114. With the cap 1/(1 − 0.04) the miss is at most 0.00000012. So go up to the 7th power. That is four terms instead of fifteen.

**Check.** 2(0.2 + 0.0026667 + 0.000064 + 0.0000018286) = 0.4054650. The true value is 0.4054651 ✓.

**Answer:** (a) the 9th. (b) The 8th. (c) The 15th. (d) The 7th, with four terms only.

</details>

**3.** A paper says: "For small h we have f(h) = 3 + 2h + O(h²)." Which of these sentences follow from it? Say why.

- (a) f(0) = 3.
- (b) At h = 0.1 the miss of 3 + 2h is at most 0.01.
- (c) If you halve h, the paper's limit for the miss falls to a quarter.
- (d) f(h) = 3 + O(h).
- (e) f(h) = 3 + 2h + O(h³) is false.
- (f) The slope of f at 0 is 2.

<details class="check" markdown="1">
<summary>Solution</summary>

The sentence says: there is some number C and some range around 0, with $$\lvert f(h) - 3 - 2h\rvert \le C\,h^2$$ in it.

(a) Yes. At h = 0 the right side is 0, so nothing may be missing.

(b) No. That would be C = 1, and nobody told you C. It could be 50. Besides, 0.1 may lie outside the range.

(c) Yes. C · (h/2)² is a quarter of C · h². It is the *limit* that falls. The miss itself mostly does the same, but it need not.

(d) Yes. 2h + C · h² is at most (2 + C) · h as long as h is between 0 and 1. You may always say less than you know.

(e) No. O(h²) says "at most". If the h² term happens to be 0, the better statement is true as well. An O never says that the miss is really so large.

(f) Yes. The quotient (f(h) − 3)/h differs from 2 by at most C times the size of h, and that goes to 0.

**Check.** The function 3 + 2h + 50h² fits the paper's sentence. It breaks (b), because at 0.1 it misses by 0.5. The function 3 + 2h + h³ fits too, and it breaks (e) ✓.

**Answer:** (a), (c), (d) and (f) follow. (b) and (e) do not.

</details>

**4.** Two old debts.

- (a) Lesson 8.5 looked at $$\left(1 + \tfrac1n\right)^n$$ on its way to e. At n = 100 it is still 0.0135 too small. Take the logarithm, and use the series for ln(1 + x). Show that to leading order the error is e/(2n).
- (b) In the same lesson Henry Briggs calculated ln 10 as $$2^k\left(\sqrt[2^k]{10} - 1\right)$$, with k square roots. Why does the error halve with each further root? How large is it for k = 10?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The logarithm is

$$\begin{aligned} n\ln\left(1 + \tfrac1n\right) &= n\left(\tfrac1n - \tfrac1{2n^2} + \tfrac1{3n^3} - \dots\right) \\[4pt] &= 1 - \tfrac1{2n} + \tfrac1{3n^2} - \dots \end{aligned}$$

So the number itself is e · $$e^{-1/(2n) + \dots}$$, and that is e(1 − 1/(2n)) to first order in 1/n. The error is e/(2n). For n = 100 this is 2.71828/200 = 0.01359. The true error is 0.01347.

(b) Let h = 1/2ᵏ. The root is $$10^h = e^{h\ln 10}$$. So

$$\frac{e^{h\ln 10} - 1}{h} = \ln 10 + \frac{(\ln 10)^2}{2}\,h + \dots$$

To leading order the error is proportional to h. One more root halves h, so it halves the error. For k = 10 it is 2.302585²/2/1,024 = 0.00259.

**Check.** Lesson 8.5 found 2.305176 against 2.302585 for k = 10. The difference is 0.00259 ✓.

**Answer:** (a) The logarithm is 1 − 1/(2n) + …, so e/(2n) is missing. (b) The error is ½(ln 10)² · h with h = 1/2ᵏ. For k = 10 it is 0.0026.

</details>

**5.** Four students have each written a program for $$e^h$$ near 0. Somebody has measured the misses for many steps h and drawn them on two logarithmic scales. The four programs are:

- *Ada* uses 1 + h.
- *Ben* uses 1 + h + h²/2.
- *Cem* wants to use the same as Ben, but one number in his program is wrong.
- *Dee* uses the same as Ben, but rounds everything to six decimals.

{% include figure.html name="gd-lines" caption="The misses of four programs for the exponential, on two logarithmic scales. Between two neighbouring grid lines lies a factor of ten." %}

- (a) Which line belongs to whom?
- (b) How can you tell that Cem has made a mistake, without looking into the program?
- (c) Read a number off Ada's line and check it.
- (d) Why does Dee's line stop falling?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Read the slopes. If the miss is C · hᵏ, then ten times less h gives 10ᵏ times less miss. Lines 1 and 2 fall by two decades for each decade of h: order 2. Line 3 falls by three decades: order 3. Coming from the right, line 4 goes together with line 3 at first. Then it stops falling and only jumps about.

Ben has the full order 3, so he is line 3. Dee is line 4. Ada and Cem are lines 1 and 2. Ada's first missing term is h²/2. At h = 0.1 that is 0.005. Line 1 is there. So line 1 is Ada, and line 2 is Cem.

(b) A program that keeps the h² term must have a miss of order h³. This one has order 2. So the h² term is not right. Its line lies at about a third of Ada's: the wrong number is not far from ½, but it is wrong.

(c) At h = 0.01 line 1 is at 0.00005. That is ½ · 0.01² ✓.

(d) Rounding to six decimals makes a miss of its own, up to half a millionth, sometimes by luck much less. Once Ben's miss is smaller than that, you see the rounding and not the mathematics. A smaller step does not help any more.

**Check.** For Cem, 1 + h + h²/3 has the miss h²/6. At h = 0.1 that is 0.0017, a third of 0.005 ✓.

**Answer:** (a) 1 Ada, 2 Cem, 3 Ben, 4 Dee. (b) The slope is 2 and should be 3. (c) 0.00005 at h = 0.01. (d) Rounding.

</details>

### In the wild

**6.** To find out how high a floor is, a builder looks through a level at a tall ruler, the staff. A helper holds it upright. If the staff leans by the angle δ, the line of sight cuts it higher up. Instead of 3,000 millimetres you read 3,000/cos δ.

- (a) Write 1/cos δ to second order. In which direction is the reading wrong?
- (b) The second derivative of 1/cos δ is at most 1.02 for all angles up to 5°. (Take that on trust.) How far may the staff lean so that the error is guaranteed to be below 1 millimetre?
- (c) A bubble on the staff shows a lean of 0.5° and more. What is the largest error that you may overlook?
- (d) Old builders use no bubble. The helper rocks the staff slowly to and fro, and the builder notes the *smallest* number. Why does that work? And why does it not matter that nobody hits the upright position exactly?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) cos δ ≈ 1 − δ²/2, and 1/(1 − u) ≈ 1 + u. So 1/cos δ ≈ 1 + δ²/2. The reading is too large, to whichever side the staff leans.

(b) The slope of 1/cos δ at 0 is 0. So the error is at most ½ · 1.02 · δ² · 3,000 = 1,530 · δ². This must be at most 1, so δ ≤ 0.02556. That is 1.46°.

(c) 0.5° is 0.0087266 radians. The error is at most 1,530 · 0.0087266² = 0.117 millimetres. So write: at most 0.12.

(d) Leaning can only make the number larger. So the smallest number that appears is the best one. And near the upright position the error grows only with the *square* of the angle. If the staff passes at 0.3° from the upright, the error is 0.04 millimetres, and nobody can read that. A flat bottom forgives.

**Check.** At 1.46° the exact error is 3,000 · (1/cos 1.46° − 1) = 0.97 millimetres, below 1 ✓.

**Answer:** (a) 1 + δ²/2, always too large. (b) Up to 1.46°. (c) 0.12 mm. (d) The true reading is the least one, and near the least one the error is of second order.

</details>

**7.** In a waterworks a lamp shines through the water. Behind it sits a light sensor. The dirt takes away the share y = 1 − $$e^{-x}$$ of the light, and x is proportional to the amount of dirt. The cheap instrument on the wall simply shows y and calls it x.

- (a) In which direction is it wrong, and by how much at most?
- (b) Up to which x is its error guaranteed to be at most 5 per cent of x?
- (c) From the shown y you can calculate x = −ln(1 − y). Write this to second order in y. The instrument shows 0.20. How much dirt is there, and how good is your second-order value?
- (d) After a storm it shows 0.95. What does the formula of (c) give, and what is true? What does this mean for people who drink the water?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$1 - e^{-x} = x - \tfrac{x^2}{2} + \dots$$ The signs alternate. So the instrument shows too little, by at most x²/2.

(b) As a part of x that is x/2. It is at most 0.05 for x ≤ 0.1.

(c) −ln(1 − y) = y + y²/2 + y³/3 + … So x ≈ 0.20 + 0.02 = 0.22. All signs are plus, so use the cap. The first missing term is 0.008/3 = 0.00267, and from there on each term is at most 0.2 times the one before. So at most 0.00267/0.8 = 0.0034 is missing. The amount lies between 0.22 and 0.2234.

(d) The formula gives 0.95 + 0.45 = 1.40. The truth is −ln 0.05 = 3.00. The first missing term is 0.286, and the factor is up to 0.95. So the cap is 0.286/0.05 = 5.7, and it says honestly that you know nothing.

The instrument can never show more than 1, however dirty the water gets. It is good when the water is clean, and it plays down the danger just when it is needed. With y near 1, a tiny change of the display means a large change of the dirt.

**Check.** −ln 0.80 = 0.22314, between 0.22 and 0.2234 ✓.

**Answer:** (a) Too little, by at most x²/2. (b) Up to x = 0.1. (c) 0.22, and at most 0.0034 is missing. (d) 1.40 instead of 3.00: it warns too weakly when the water is worst.

</details>

**8.** You wear a headset that shows an artificial world. When you turn your head, the picture must turn as well. But the computer needs 20 milliseconds to draw it. So it must draw the world for the place where your head *will be*. It measures the angle of the head and its speed, and goes on in a straight line.

- (a) There is no formula for a head. But a neck can only do so much. Say it cannot accelerate the head by more than 50 radians per second squared. By how many degrees can the picture be wrong at most?
- (b) People feel sick if the picture is wrong by more than 0.1° (say). How short does the delay have to be?
- (c) A new model measures the acceleration too. Now only its *change* matters. Say the neck can change it by at most 2,000 radians per second cubed. How wrong can the picture be after 20 milliseconds? Which delay is allowed now?
- (d) An engineer suggests to measure more and more derivatives, until 100 milliseconds are no problem. What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First order, so the miss is at most ½ · M · h² = ½ · 50 · 0.02² = 0.01 radians. That is 0.573°, so at most 0.58°.

(b) 0.1° is 0.0017453 radians. From 25 · h² ≤ 0.0017453 you get h ≤ 0.00835 seconds. So 8.3 milliseconds.

(c) Second order: 2,000 · 0.02³/6 = 0.002667 radians = 0.153°, so at most 0.16°. For 0.1° you need h³ ≤ 6 · 0.0017453/2,000 = 0.000005236. So h ≤ 0.01736 seconds, and 17.3 milliseconds are allowed. The delay may be twice as long as before.

(d) The derivatives at the start know only what has been decided *up to now*. In 100 milliseconds the person can decide to turn round. A push that comes later is in none of the numbers at the start. Mathematically: for higher derivatives nobody can name an M any more, because a muscle can switch on quite suddenly. Besides, each further derivative of measured numbers becomes noisier (lesson 11.4). The only sure way is a shorter delay.

**Check.** 25 · 0.0083² = 0.00172 radians = 0.099° ✓. And 2,000 · 0.0173³/6 = 0.00173 radians = 0.099° ✓.

**Answer:** (a) 0.58°. (b) 8.3 ms. (c) 0.16°, and 17.3 ms. (d) No: the future push is not contained in the derivatives of now.

</details>

**9.** Find the mistake. The report of a fund does not add up gains in per cent, but their logarithms. In the appendix it says:

> "For a gain x we use ln(1 + x) ≈ x. The second derivative of ln(1 + x) is −1/(1 + x)². At x = 0 its size is 1. So the error is at most x²/2. Even in our worst year, with x = −0.5, it was at most 0.125."

- (a) Calculate the true error for x = −0.5. What is wrong in the appendix?
- (b) Correct the guarantee with the worst value of the derivative.
- (c) Give a better one with the geometric cap.
- (d) For a gain of x = +0.5 the sentence of the appendix is right. Why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ln 0.5 = −0.6931. The error is 0.193, more than the "at most" 0.125. The derivative was taken at the start, x = 0. But on the way to −0.5 it grows, because 1 + x comes nearer to 0. *The estimate was sold as a guarantee.*

(b) At x = −0.5 the size of the second derivative is 1/0.25 = 4. So the error is at most ½ · 4 · 0.25 = 0.5.

(c) For negative x all terms have the same sign: −0.5 − 0.125 − 0.0417 − 0.0156 − … Each is less than half of the one before. So the error is at most 0.125/(1 − 0.5) = 0.25.

(d) For a positive x the signs alternate. Or in the other language: on the way to the right 1 + x grows, so the derivative is at its worst *at the start*. There the estimate and the guarantee are the same.

**Check.** For x = 0.5: ln 1.5 = 0.4055, and 0.5 − 0.4055 = 0.0945, below 0.125 ✓. For x = −0.5: 0.193 lies below 0.25 and below 0.5 ✓.

**Answer:** (a) 0.193; the derivative was taken at 0 and not at its worst place. (b) 0.5. (c) 0.25. (d) To the right the worst place is the start.

</details>

**10.** The green sign over an emergency exit goes on glowing when the lights fail. In ten minutes its brightness falls like $$e^{-u}$$, where u runs from 0 to 1. A cheap tester works with a polynomial of order 2.

- (a) The first engineer takes the polynomial at u = 0. How wrong can it be at most, from u = 0 to 1? How wrong is it at the end?
- (b) The second engineer takes it at u = ½. Write it with s = u − ½. How wrong can it be at most?
- (c) What does the second one cost more?
- (d) By which factor is the guarantee better, and why just this one? What would the factor be with order 5?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 − u + u²/2. The third derivative has the size $$e^{-u}$$, at most 1. So the miss is at most 1/6 = 0.167. At u = 1 the tester shows 0.5 instead of 0.3679, and the miss is 0.132. That is a third too bright.

(b) $$e^{-u} = e^{-1/2} \cdot e^{-s}$$, so the polynomial is 0.6065 · (1 − s + s²/2). Now s is never larger than ½ in size. The third derivative is at most 1, at u = 0. So the miss is at most (½)³/6 = 1/48 = 0.0209.

(c) Nothing. It is a polynomial of order 2 as before. Only the three numbers in the program are different.

(d) By the factor 8 = 2³. The largest step has become half as long, and the bound contains its third power. With order 5 it would be 2⁶ = 64.

**Check.** At u = 0 the second polynomial gives 0.6065 · 1.625 = 0.9856, so the miss is 0.0144. At u = 1 it gives 0.6065 · 0.625 = 0.3791 instead of 0.3679, so the miss is 0.0112 ✓. Both are below 0.0209.

**Answer:** (a) At most 0.167, at the end 0.132. (b) At most 0.0209. (c) Nothing. (d) 8, because h is halved and stands in the third power. With order 5 it is 64.

</details>

### Stretch

**11.** Where is ξ? Lagrange's form is exact, but it does not tell you the place.

- (a) Take f(x) = x³, the tangent at a, and a step h. Calculate the miss exactly. Where is ξ?
- (b) Take f(x) = $$x^{n+2}$$ at a = 0, and the polynomial of order n. Show that ξ = h/(n + 2).
- (c) So for small steps ξ should be near a + h/(n + 2). Use this as a trick: go to first order, and take the second derivative at a + h/3 instead of at a. Try it with $$e^1$$, from a = 0. Compare it with the Taylor polynomials of order 2 and 3.
- (d) For the crane of this lesson n is 5, so ξ should be 70°/7 = 10°. But it is 13°. Which condition is broken?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (a + h)³ − a³ − 3a²h = 3ah² + h³. And ½f″(ξ)h² = 3ξh². Divide by 3h²: ξ = a + h/3, exactly.

(b) At 0 all derivatives up to order n are 0, so the polynomial is 0, and the miss is $$h^{n+2}$$. The derivative number n + 1 is (n + 2)! · x. So

$$h^{n+2} = \frac{(n+2)!\;\xi}{(n+1)!}\,h^{n+1} = (n + 2)\,\xi\,h^{n+1}$$

and ξ = h/(n + 2). In lesson 10.12 you found the centre of mass of a triangle at a third of its height. That is the same thirds: the weight h − t of the order 1 is a triangle.

(c) $$1 + 1 + \tfrac12 e^{1/3} = 2 + \tfrac12 \cdot 1.3956 = 2.6978$$. Order 2 gives 2.5, order 3 gives 2.6667. The truth is 2.7183. With *one* second derivative, taken at a clever place, you are better than with two more derivatives at the start.

(d) The rule comes from the term after the next. If that is 0, ξ is decided by something else. For the cosine the seventh derivative at 0 is a sine, and it is 0. The sixth derivative is −cos ξ, which is flat at 0, and so what counts is the average of t² and not that of t. With the weight (h − t)⁵ that average is 2h²/(7 · 8) = h²/28. Its root is 70°/√28 = 13.2°, and there is the 13°.

**Check.** For √104 from a = 100 the trick gives $$10.2 - \tfrac{2}{101.333^{3/2}} = 10.198039$$. The truth is 10.198039 ✓.

**Answer:** (a) a + h/3. (b) See above. (c) 2.6978, better than both 2.5 and 2.6667. (d) The next derivative after the sixth is 0 at the start.

</details>

**12.** How many terms does $$e^x$$ need?

- (a) Take x = 10. How large does a term become before the terms start to shrink?
- (b) Show n! > (n/e)ⁿ, with *one* term of a series that you know. Conclude that the term xⁿ/n! is smaller than (ex/n)ⁿ.
- (c) So from n = 2ex on, each term is below 2⁻ⁿ. What does this say about the number of terms for a large x?
- (d) Lesson 11.5 advised you to shrink first. Take x = 10/1,024, and square the result ten times. Each squaring doubles the relative error, so you need a relative error of 10⁻¹³ before. Which power do you have to go to, for ten digits in the end? Compare with the 36 powers from Step 6.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The factor from one term to the next is 10/n. It is above 1 up to n = 9, and exactly 1 at n = 10. So the largest terms are number 9 and number 10, with $$\tfrac{10^{10}}{10!} = 2{,}756$$.

(b) $$e^n$$ is the sum of all terms $$\tfrac{n^k}{k!}$$. All of them are positive. So $$e^n$$ is larger than each single one, and the one with k = n is $$\tfrac{n^n}{n!}$$. From $$e^n > \tfrac{n^n}{n!}$$ you get $$n! > \left(\tfrac ne\right)^n$$. Then

$$\frac{x^n}{n!} < x^n\left(\frac en\right)^n = \left(\frac{ex}{n}\right)^n$$

(c) At n = 2ex the bracket is ½, and after that it is smaller. So after about 5.4 · x terms, plus a few for the digits that you want, you are done. *The number of terms grows in proportion to x*, not faster.

(d) x = 0.0097656. The relative miss is about $$\tfrac{x^{n+1}}{(n+1)!}$$. For n = 4 it is $$\tfrac{x^5}{120} = 7.4 \cdot 10^{-13}$$, too much. For n = 5 it is $$\tfrac{x^6}{720} = 1.2 \cdot 10^{-15}$$. So go up to the 5th power, and then square ten times. That is about 15 multiplications of any size instead of 36 powers, and no term is ever large.

**Check.** For (b) with n = 10: (10/e)¹⁰ = 454,000, and 10! = 3,628,800 is larger ✓.

**Answer:** (a) 2,756. (b) See above. (c) It grows like x, with about 5.4 · x as a safe number. (d) Up to the 5th power, then ten squarings.

</details>

**13.** The best line is not the tangent. You want to replace $$e^x$$ on the whole range from −1 to 1 by a line.

- (a) How wrong is the tangent at 0, 1 + x, at its worst?
- (b) Take the slope of the chord from −1 to 1, and move the line up or down until the miss is equally large at both ends and in the middle. How wrong is it now?
- (c) Show that no line can do better. (Suppose that one could. Look at the difference of the two lines at the three places.)
- (d) So what is the tangent good for?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The curve lies above the tangent, and the gap grows to both sides. At x = 1 it is 2.7183 − 2 = 0.7183. At x = −1 it is 0.3679. So 0.718.

(b) The slope of the chord is (2.71828 − 0.36788)/2 = 1.17520. The curve is farthest below the chord where its own slope is 1.17520, that is at x = ln 1.17520 = 0.16144. The chord has the height 1.54308 at x = 0. At 0.16144 it has the height 1.54308 + 0.18972 = 1.73280, and the curve has 1.17520. The gap is 0.55760. Move the chord down by half of it, 0.27880. The line is

$$1.26428 + 1.17520\,x$$

At both ends the curve is now 0.2788 *above* the line, and in the middle 0.2788 *below* it.

{% include figure.html name="gd-cheb" caption="The curve, its tangent at 0, and the line that shares its miss evenly. The even line is less than half as wrong at its worst." %}

(c) Suppose that another line misses by less than 0.2788 everywhere. At the left end it must lie above our line, because it comes nearer to the curve. In the middle it must lie below our line, and at the right end above. So the difference of the two lines is positive, negative and positive again. It would be 0 at two places at least. But the difference of two lines is a line, and a line that is not 0 everywhere has at most one zero. So there is no such line.

(d) Near 0 the tangent is far better. At x = 0.1 it misses by 0.0052, and the even line by 0.277. *The tangent is the best line for small steps. The even line is the best one for a whole range.* So before you approximate, ask which of the two you need. Programs that work out a sine or an exponential use such polynomials, with more terms. The Russian mathematician Pafnuty Chebyshev began this theory in the 1850s, when he was thinking about steam engines.

**Check.** At x = −1: 1.26428 − 1.17520 = 0.08908, and 0.36788 − 0.08908 = 0.27880 ✓.

**Answer:** (a) 0.718. (b) 0.279 with 1.2643 + 1.1752x. (c) Two lines would cross twice. (d) For small steps around one point.

</details>

## In a paper

Andrew Cotter, Joseph Keshet and Nathan Srebro, "Explicit Approximations of the Gaussian Kernel", arXiv 1109.4603, 2011.

A program learns to recognise the sounds of speech. From each hundredth of a second it gets a list x of 39 numbers. It compares a new list x with all the lists x′ that it has stored, and gives each pair a mark for similarity:

$$K = e^{-d^2/(2\sigma^2)}$$

Here d is the distance between the two lists, taken as points in space. Equal lists get the mark 1. The number σ, the *bandwidth*, says from which distance on two lists count as strangers.

The trouble is the word "all". With 1.1 million stored lists, each new list costs 1.1 million comparisons. The authors want to get rid of them. In the distance the two lists are mixed. By the law of cosines (lesson 6.10) d² is the squared length of x, plus the squared length of x′, minus twice the product ⟨x, x′⟩. (That is x₁x₁′ + x₂x₂′ + …) So the mark splits into three factors. Two of them contain only one of the lists. The third is $$e^z$$ with z = ⟨x, x′⟩/σ². And of this they take the Taylor polynomial of order r:

> we take a low-order Taylor expansion of the exponential, resulting in features that are scaled monomials in the coordinates of the input vectors.

A polynomial in x and x′ can be sorted: everything with x to one side, everything with x′ to the other. So all the stored lists can be added up *once*. After that a new list costs only as much as the polynomial has terms. With 39 numbers and r = 3 these are 11,480, instead of 1.1 million comparisons. (A term is a product of at most 3 of the 39 numbers, and a number may come twice. With stars and bars, lesson 5.7, that makes $$\tbinom{39 + 3}{3}$$.)

**The guarantee.** You can read their argument now without help. By Taylor's theorem the missing terms

> are bounded by $$\tfrac{z^{r+1}}{(r+1)!}\,e^{\alpha}$$ for some $$\lvert\alpha\rvert \le \lvert z\rvert$$.

That is Lagrange's form, with α for our ξ. Then the worst case is put in, and they get their equation (11):

$$\lvert K - \tilde K\rvert \le \frac{1}{(r+1)!}\left(\frac{\lVert x\rVert\,\lVert x'\rVert}{\sigma^2}\right)^{r+1}$$

‖x‖ is the length of x, and K with the wave is the approximation. What has to be small? Not the lists themselves, but *their length compared with σ*.

**Work it.** Take two equal lists, so that the true mark is 1. Then z = ‖x‖²/σ², and the approximation is $$e^{-z}$$ times the sum of the first r + 1 terms of $$e^z$$. (a) Let z = 1 and r = 4. What is the approximation, how large is the miss, and what does (11) promise? (b) The same for z = 8. (c) Which r does (11) demand for z = 8, if the miss should be below 0.01? You may use that 8²³/23! = 0.0228. (d) In the first line of their calculation there still stands the factor that you get from $$e^{\alpha} \le e^z$$ and the two outer factors together. Which quantity is it? What have the authors given away?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 + 1 + ½ + 1/6 + 1/24 = 2.70833. Times $$e^{-1} = 0.367879$$ that is 0.99634. The miss is 0.0037. The promise is 1/120 = 0.0083 ✓.

(b) 1 + 8 + 32 + 85.33 + 170.67 = 297. Times $$e^{-8} = 0.00033546$$ that is 0.0996. *Two equal lists get the mark 0.10 instead of 1.* The miss is 0.90. The promise is 8⁵/120 = 273. That is true, and worth nothing, for a mark is never above 1.

(c) The bound is $$\tfrac{8^{r+1}}{(r+1)!}$$. For r = 22 it is 0.0228. For r = 23 it gets the factor 8/24, and it is 0.0076. So r = 23. With lists of 39 numbers such a polynomial would have about 6 · 10¹⁶ terms.

(d) It is the mark K itself:

$$e^{-\lVert x\rVert^2/(2\sigma^2)}\,e^{-\lVert x'\rVert^2/(2\sigma^2)}\,e^{z} = K$$

In the second line K ≤ 1 is used. So for positive z a sharper sentence is true: the *relative* miss of the mark is at most $$\tfrac{z^{r+1}}{(r+1)!}$$.

</details>

{% include figure.html name="gd-paper" caption="What equation (11) promises and what is really missing, for two equal lists. For z = 1 both fall from the first term on. For z = 8 the promise first climbs to about 400." %}

**What the experiments say.** Do the numbers of the paper fit to this? Its Table 2 gives the share of wrong answers in tests.

| data | σ² | exact mark | Taylor |
| --- | --- | --- | --- |
| persons | 100 | 14.9 % | 14.7 % |
| speech | 40 | 10.8 % | 11.4 % |
| forest | 0.03125 | 3.3 % | 12.3 % |

In the first two rows the polynomials of order 4 and 3 are nearly as good as the exact mark. On the full set of speech data, the training took 53 hours instead of 313, and 69.6 per cent of the answers were right instead of 69.8.

In the last row it fails. For the forest data the exact mark works best with a very small σ. Then the lists are long *compared with σ*, z is large, and order 4 is far too low. With the polynomial, the best that the authors found was σ² = 0.5, sixteen times as much, and it was wrong almost four times as often. They say it openly: the theoretical analysis "deteriorates significantly when the bandwidth decreases". And they name the region in which their method is meant to work:

> where the kernel bandwidth is on the same order as the radius of the data (as is often the case).

That is the honest form of "for small x".

**Read closely.** Two slips have stayed in the text. *First:* "We may bound $$\lvert\alpha\rvert \le \langle x, x'\rangle/\sigma^2$$." The product can be negative, for lists that point in opposite directions. Then a size would have to be smaller than a negative number. Take z = −1 and r = 2, and the first line of their calculation contains (−1)³: it promises a miss below zero. The last line, equation (11), is nevertheless correct, because there only lengths appear. (For negative z the worst value of $$e^\alpha$$ is 1, and the two outer factors are at most 1.) *Second:* below their equation (9), K is written with two signs ∏, for products. It must be sums. You see it at once if you multiply out: a series is a *sum* of terms.

**Four things for a reader.** *First,* look for the ratio that has to be small. Here it is z, and σ stands in it. *Second,* put two numbers into every bound, one harmless and one bad. A bound of 273 for something that is at most 1 tells you where a method ends. *Third,* follow where a factor has been replaced by 1. Often a better sentence lies there. *Fourth,* compare the bound with the experiments. If a method fails in just that row in which the ratio is large, you have understood the paper.

## In code

Optional. Nothing later depends on it.

The programmer of the crane wants to show the inspector both: the guarantee, and a search through ten thousand angles. The first table does this for chips with more and more terms. The second one compares the three tools of Step 4 for $$e^2$$.

```python
"""Put a guarantee beside the largest miss that a search can find."""
from math import cos, exp, factorial, radians

ARM = 40.0
TOP = radians(70)


def cosine(t, order):
    """Return the series of the cosine up to the power `order`."""
    total = term = 1.0
    for k in range(2, order + 1, 2):
        term *= -t * t / ((k - 1) * k)
        total += term
    return total


def search(order, places=10_000):
    """Return the largest misses of the display, below and above."""
    misses = []
    for i in range(places + 1):
        t = TOP * i / places
        misses.append(ARM * (cosine(t, order) - cos(t)))
    return -min(misses), max(misses)


def layers(x, order):
    """Return the series of the exponential up to the power `order`."""
    return sum(x ** k / factorial(k) for k in range(order + 1))


if __name__ == "__main__":
    print("The reach of the crane, from 0 to 70 degrees, in metres")
    print("up to power   guarantee   shows too little   too much")
    for order in (2, 4, 6, 8, 10):
        after = order + 2
        bound = ARM * TOP ** after / factorial(after)
        little, much = search(order)
        print(f"{order:11} {bound:11.7f} {little:18.7f} {much:10.7f}")

    print()
    print("e to the power 2: how much is missing")
    print("up to power   next term       cap   worst place       truth")
    x = 2.0
    for order in (2, 3, 4, 6, 8, 10):
        term = x ** (order + 1) / factorial(order + 1)
        cap = term / (1 - x / (order + 2))
        worst = term * exp(x)
        print(f"{order:11} {term:11.6f} {cap:9.6f} {worst:13.6f}"
              f" {exp(x) - layers(x, order):11.6f}")
```

```text
The reach of the crane, from 0 to 70 degrees, in metres
up to power   guarantee   shows too little   too much
          2   3.7132174          3.5333129  0.0000000
          4   0.1847481          0.0000000  0.1799046
          6   0.0049243          0.0048435  0.0000000
          8   0.0000817          0.0000000  0.0000808
         10   0.0000009          0.0000009  0.0000000

e to the power 2: how much is missing
up to power   next term       cap   worst place       truth
          2    1.333333  2.666667      9.852075    2.389056
          3    0.666667  1.111111      4.926037    1.055723
          4    0.266667  0.400000      1.970415    0.389056
          6    0.025397  0.033862      0.187659    0.033501
          8    0.001411  0.001764      0.010425    0.001755
         10    0.000051  0.000062      0.000379    0.000061
```

In the first table look at the last two columns. One of them is always 0: the display errs on one side only, and the side changes with each new term. No miss is above the guarantee, not even by a hair. The more terms, the closer the two are: at the eighth power they differ by one per cent only.

In the second table the *next term* is always too small. It is an estimate. The other two are guarantees. The cap is much the better one. The worst place gives away a factor of up to e² = 7.4. That sounds like a lot. But one or two more terms make up for it, so a clumsy M is seldom a reason to give up.

**Your turn.** In Example 2 you found by hand how far five short forms reach. Let the program find the true borders for nine short forms, for positive x. For a border use halving (lesson 8.7): the form is good at one end and bad at the other. Then change the 1 per cent to 0.1 per cent. By which factor do the reaches shrink, and why not all by the same?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


from math import log, sin, sqrt, tan

FORMS = [
    ("sin x = x", sin, lambda x: x),
    ("tan x = x", tan, lambda x: x),
    ("cos x = 1", cos, lambda x: 1),
    ("cos x = 1 - x^2/2", cos, lambda x: 1 - x * x / 2),
    ("e^x = 1 + x", exp, lambda x: 1 + x),
    ("ln(1 + x) = x", lambda x: log(1 + x), lambda x: x),
    ("root(1 + x) = 1 + x/2", lambda x: sqrt(1 + x), lambda x: 1 + x / 2),
    ("1/(1 + x) = 1 - x", lambda x: 1 / (1 + x), lambda x: 1 - x),
    ("1/root(1 + x) = 1 - x/2",
     lambda x: 1 / sqrt(1 + x), lambda x: 1 - x / 2),
]


def border(true, short, share):
    """Return where the short form misses by this share of the truth."""
    good, bad = 1e-6, 1.5
    for _ in range(60):
        middle = (good + bad) / 2
        if abs(short(middle) / true(middle) - 1) <= share:
            good = middle
        else:
            bad = middle
    return good


print("short form                  1 %     0.1 %   factor")
for name, true, short in FORMS:
    far, near = (border(true, short, s) for s in (0.01, 0.001))
    print(f"{name:24} {far:7.4f}   {near:7.4f} {far / near:8.2f}")
```

```text
short form                  1 %     0.1 %   factor
sin x = x                 0.2441    0.0774     3.15
tan x = x                 0.1730    0.0548     3.16
cos x = 1                 0.1408    0.0447     3.15
cos x = 1 - x^2/2         0.6620    0.3866     1.71
e^x = 1 + x               0.1486    0.0454     3.27
ln(1 + x) = x             0.0201    0.0020    10.03
root(1 + x) = 1 + x/2     0.3266    0.0936     3.49
1/(1 + x) = 1 - x         0.1000    0.0316     3.16
1/root(1 + x) = 1 - x/2   0.1676    0.0521     3.22
```

Your hand values lie a little on the safe side of the first column, or exactly on the border.

Look at the last column. If the relative miss grows like x, then a tenth of the tolerance gives a tenth of the reach. That is the logarithm. If it grows like x², the reach shrinks by √10 = 3.2 only. That holds for most of them. For cos x ≈ 1 − x²/2 the miss is of the fourth order, and the factor is near the fourth root of 10, which is 1.8. *So you can read the order of a miss from the last column, without a single derivative.*

</details>
