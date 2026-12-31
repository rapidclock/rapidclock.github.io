---
title: "Solving by Steps"
description: "In 1909 two astronomers in Greenwich sent Halley's comet once round the Sun, on paper. No formula exists for its path, so they went in steps, long ones far out and short ones near the Sun. They missed the return by three days in 76 years. And they knew, without waiting for the comet, how much of this was the fault of their steps. You learn to walk along any law by hand, first badly and then well. You learn to say how large the miss is although nobody knows the truth, why a walk can explode where nothing happens, and why a planet flies away from a careless calculator. The paper makes pictures out of noise in ten steps instead of a thousand, by an idea that you will have used on a light bulb."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/differential-equations/nonlinear-models/
  - /math/integral-calculus/first-differential-equations/
  - /math/integral-calculus/numerical-integration/
next:
  - /math/differential-equations/partial-differential-equations/
---

## The problem

Halley's comet comes back about every 76 years. "About" is the trouble. Out in the cold it passes Jupiter and Saturn, and they pull it forward or hold it back, by months. When Alexis Clairaut, Nicole-Reine Lepaute and Jérôme Lalande calculated the return of 1759, it took the three of them half a year, and they missed it by a month.

For the next but one return, in 1910, Philip Cowell and Andrew Crommelin in Greenwich tried something that sounds naive. *They sent the comet round the Sun on paper, step by step.* Here it is, this fast it flies, so strongly is it pulled. Where is it two days later? Then again from there. Near the Sun a step was 2 days long, and far out 256 days.

{% include figure.html name="ss-comet" caption="The path of Halley's comet from above, with the paths of the Earth, Jupiter, Saturn and Uranus. The dots show steps that fit the place: long far out, short near the Sun." %}

They said: closest to the Sun on 17 April 1910. It came on 20 April. That is three days in 76 years.

And now the best part. After the comet had been sighted again, they did the whole work once more, *with steps half as long*. The date moved by 0.4 of a day. So they could write that at least two of the missing days were not the fault of the calculation. Something was pushing the comet that was not in their law. (They were right. Its ice boils off in the sunlight, and the jets of gas push it like a small rocket. That was understood in 1950.)

Most laws of nature have no formula for a solution. Pictures as in lesson 15.7 say what kind of thing will happen, but not on which day. So how do you walk along a law? How far off are you at the end? And how can you know it without knowing the truth?

## Building the idea

### Step 1: One step, and why it is late

We need a comet that is simple enough for paper. Let it fall straight towards the Sun from very far away. We measure its distance r in units of the distance from the Earth to the Sun, and the time in years. The energy of motion that it has gained gives its speed:

$$r' = -\frac{8.9}{\sqrt r}$$

(With 4π² for the pull of the Sun in these units, the number is √(8π²) = 8.9.) It is now at r = 9, near the path of Saturn. Where will it be after one year?

This law we can solve, and that is the reason for choosing it. We want to see how large each miss is. Separate the variables: $$r^{3/2}$$ falls evenly, by 13.35 each year. It starts at 27. So the truth is $$r(1) = 13.65^{2/3} = 5.712$$, and after 2.02 years the comet is in the Sun.

Now forget the solution. **Euler's method** of lesson 10.15 says: take the rate that you have now and keep it for the whole step.

$$\text{new } y = y + h \cdot (\text{rate at the start})$$

At r = 9 the rate is −8.9/3 = −2.967. After one step of a year r = 6.033. The truth is 5.712, so we are 0.32 behind.

*Behind, and not by accident.* The comet gets faster all the time, and we used the oldest speed of the year. Whoever drives by looking at the start of each stretch is late in every curve. The next steps show how bad it can get: 6.033, then 2.410, then −3.32. The third step has jumped right through the Sun.

{% include figure.html name="ss-first" caption="The falling comet. Curve: the truth. Straight pieces: Euler's method with steps of one year. The third step ends behind the Sun." %}

### Step 2: Ask in the middle

Which speed would be right for the whole year? A mean one. And a good guess for the mean is the speed *in the middle of the year*. But for this we need to know where the comet is in the middle, and we do not.

So go there on trial. Half a step with the old rate:

$$9 - \tfrac12 \cdot 2.967 = 7.517$$

Ask for the rate there: 8.9/√7.517 = 3.246. Now go back to the start and do the whole step with *this* rate:

$$9 - 3.246 = 5.754$$

The miss is now 0.042 instead of 0.32. This is the **midpoint method**. The half step was itself not quite right, but it was only used for a question, and not for the answer.

$$\begin{aligned} k_1 &= \text{rate at the start} \\[4pt] k_2 &= \text{rate in the middle, using } k_1 \\[4pt] \text{new } y &= y + h\,k_2 \end{aligned}$$

*We pay with questions.* A **question** is one use of the law: here is a time and a place, what is the rate? For a comet between eight planets, or for the paper at the end of this page, a question is what costs time. Everything else is free. Euler asks once in each step, the midpoint method twice.

{% include figure.html name="ss-middle" caption="The next year, from 6.03 on, where the path bends more. Dashed: Euler, and the trial walk to the middle. The rate found there is used for the whole step from the start. It ends at 1.70, Euler at 2.41, and the truth is 1.29." %}

### Step 3: Four questions

If a trial point in the middle helps so much, use the better rate for a better trial. And ask at the end as well. In 1901 Wilhelm Kutta, building on Carl Runge, found the mixture that is used most today:

$$\begin{aligned} k_1 &= \text{rate at the start} \\[4pt] k_2 &= \text{rate in the middle, using } k_1 \\[4pt] k_3 &= \text{rate in the middle, using } k_2 \\[4pt] k_4 &= \text{rate at the end, using } k_3 \\[4pt] \text{new } y &= y + \tfrac h6\,(k_1 + 2k_2 + 2k_3 + k_4) \end{aligned}$$

This is the **Runge-Kutta method**. For the comet:

| | from | rate |
| --- | --- | --- |
| k₁ | 9 | −2.967 |
| k₂ | 9 − 1.483 = 7.517 | −3.246 |
| k₃ | 9 − 1.623 = 7.377 | −3.277 |
| k₄ | 9 − 3.277 = 5.723 | −3.720 |

The weighted mean is −(2.967 + 6.492 + 6.554 + 3.720)/6 = −3.289, and r = 5.7112. The truth is 5.7116. *Four square roots, and after a whole year the comet is only 0.0004 off, less than one part in ten thousand of its distance.*

You have seen the weights 1, 4, 1 before. If the rate depends on the time alone, then k₂ and k₃ are the same, and the step is Simpson's rule of lesson 10.9.

### Step 4: Half the step, how much less miss?

One number tells you more about a method than anything else. Do the same year again, in 2, 4 and 8 steps, and look at the misses:

| steps | Euler | midpoint | Runge-Kutta |
| --- | --- | --- | --- |
| 1 | 0.32 | 0.042 | 0.0004 |
| 2 | 0.18 | 0.013 | 0.00003 |
| 4 | 0.098 | 0.0034 | 0.000003 |
| 8 | 0.051 | 0.0009 | |

Read downwards. With half the step, Euler's miss gets nearly 2 times smaller, that of the midpoint method nearly 4 times, and that of Runge-Kutta more than 10 times, on the way to 16. These are 2¹, 2² and 2⁴. The exponent is the **order of a method**. The miss at the end goes like $$h$$, $$h^2$$ and $$h^4$$.

What does it buy? Suppose that you want three more digits. Euler needs a thousand times as many steps. The midpoint method needs 32 times as many, and Runge-Kutta 6 times.

{% include figure.html name="ss-order" caption="The miss after one year against the number of questions. Both scales are logarithmic. The steeper the line, the more a question buys." %}

But look at the left end of the drawing, where there are few questions. The order says how fast the miss *falls*. It does not say how large it is to begin with. With steps that are much too long, a high order is no help.

### Step 5: How to know the miss without the truth

Cowell and Crommelin had no truth to compare with. They walked twice. Here is what one can get out of that. Take the midpoint method with 1 step and with 2 steps:

$$5.754 \quad\text{and}\quad 5.724$$

The order is 2, so the second walk should be about 4 times closer to the truth. Then the difference, 0.030, is about three quarters of the first miss. The second miss is *a third of the difference*, 0.010. So the truth should be near 5.724 − 0.010 = 5.714. It is 5.712.

$$\text{miss of the finer walk} \approx \frac{\text{difference}}{2^p - 1}$$

Here p is the order. For p = 1 divide by 1, for p = 2 by 3, for p = 4 by 15. (With tables you did the same thing in lesson 8.2.)

One condition: the steps must already be so short that the order shows. A third walk tells you. With half the step once more, the difference should be about $$2^p$$ times smaller than before. Here the walk with 4 steps gives 5.715. So the difference of 0.030 is followed by one of 0.009, about 3 times smaller, and the next one would be 0.0025. That is on the way to 4. If the differences do not shrink like this, do not trust the formula.

A good program does this at every step. If the miss of a step is too large, it takes the step back and tries half of it. If it is much smaller than needed, it doubles the next one. *The steps fit themselves to the place.* In 1909 there was no program, but the idea was the same: 2 days near the Sun, 256 days far out.

How would one choose by hand? The comet has a clock at each place: r divided by its speed, the time in which it would arrive if it did not get faster. A step should be a certain share of this clock, say a quarter. At r = 9 that is a quarter of 9/2.967 = 3 years, so 277 days. At r = 0.05 it is less than 3 hours. With such steps Euler's walk cannot jump through the Sun, for each step takes away only a quarter of the distance.

### Step 6: A walk that explodes where nothing happens

In lesson 10.15 you saw the walk 1, −2, 4, −8 for the law y′ = −10y with h = 0.3, while the truth falls quietly to 0. Now we can say what is behind it. One Euler step makes y into

$$y + h\,(-10y) = (1 - 10h)\,y$$

*Every step multiplies by the same factor.* The truth is multiplied by $$e^{-10h}$$, a number between 0 and 1. The factor 1 − 10h also begins at 1, but it goes down in a straight line and does not stop at 0. For h = 0.1 it is 0. For h = 0.2 it is −1. Beyond that it is larger than 1 in size, and each step makes the miss larger.

**The rule for Euler: a step must be shorter than twice the clock.** The clock is again y divided by the size of its rate, y/(10y) = 0.1. For such a law it is the time constant of lesson 15.2. So here h < 0.2. For the midpoint method the limit is the same, and for Runge-Kutta it is 2.785 clocks. A higher order hardly helps.

The nasty part is that the clock may belong to something that has long been over. Remember the drug in lesson 15.6, with a quick root and a slow one. After an hour the quick motion is dead. The solution is smooth and slow, and long steps would be accurate enough. But if h is 2.5 times the *quick* clock, the smallest trace of the quick motion is multiplied by −1.5 in each step, and after fifty steps it is everything. Such laws are called **stiff**. *The quickest clock in the system dictates the step, even when it has nothing more to say.*

{% include figure.html name="ss-growth" caption="By which factor does one step multiply? The product of step and rate runs to the left. The truth stays between 0 and 1. A walk explodes as soon as its curve leaves the grey band." %}

The way out is to ask at the *end* of the step. "Which new y has such a rate that I came from y?"

$$\text{new } y = y + h\cdot(\text{rate at the new } y)$$

For our law: new y = y − 10h · (new y), so new y = y/(1 + 10h). This factor is between 0 and 1 for *every* h. This is the **backward Euler method**. Its price: the new y stands on both sides, and you must solve an equation in each step. With h = 0.3 the walk is 1, 0.25, 0.06, 0.02. Not accurate, but calm.

### Step 7: A planet that flies away

Now a planet on a circle. Two unknowns for the place and two for the velocity. Choose the units so that the radius is 1, the speed is 1, and the pull at the distance r is 1/r². The truth: it goes round for ever, at the distance 1.

Take h = ½. The planet starts at (1, 0) with the velocity (0, 1), and the pull is (−1, 0). Euler moves the place with the old velocity and the velocity with the old pull:

- place (1, 0.5), velocity (−0.5, 1). The distance is 1.118.
- place (0.75, 1). The distance is 1.25.
- Then 1.447, 1.705, 2.007.

*The planet flies away.* Shorter steps only make it slower. Again the reason is simple: each step runs along the tangent, and a tangent leads out of a circle.

Now change one single thing. First change the velocity. Then move the place with the *new* velocity:

- velocity (−0.5, 1), place (0.75, 0.5). The distance is 0.901.
- velocity (−1.012, 0.659), place (0.244, 0.829). The distance is 0.864.
- Then 0.910, 1.013, 1.131, and so on.

It goes up to 1.385 and comes back, and so it goes on, for thousands of steps. The orbit is no circle, for the step is very long. But the planet stays. This is the **new-speed-first** rule, in books semi-implicit or symplectic Euler. It asks once in each step, just like Euler, and it costs nothing.

{% include figure.html name="ss-round" caption="A planet, thirteen steps of one half. Euler's method leads outwards. If the velocity is changed first, the planet stays. Thin circle: the truth." %}

Why does it stay? The pull points to the Sun, and the rule treats it as a kick at the place where the planet is. Isaac Newton drew exactly this picture in 1687. In "Where the formula comes from" you see what is kept.

So there are two different questions about a method. *How close is it after one round?* And *does it stay close after a million?* A high order answers the first. The second depends on whether the method keeps what the law keeps.

{% include viz.html type="function-plot" family="walker" caption="Three laws, four methods. Curve: the truth. Dots: the walk. The fourth method is a repair of Euler that fits the law." %}

*Try it:* take the quick follower and make the number of steps smaller, until the walk explodes. Do this with Euler and with Runge-Kutta. Then try the repair. After that send the planet round with Euler and 100 steps, and then with Runge-Kutta and 10. Which one asks more, and which one comes home?

## Where the formula comes from

**Why Euler's miss goes with h.** In one step the truth is given by Taylor's polynomial (lesson 11.4):

$$y(t + h) = y + h\,y' + \tfrac12 h^2 y'' + \dots$$

Euler takes the first two terms. So one step misses by about ½h²y″. A walk over the time T has T/h steps. The misses add up to about (T/h) · ½h²y″ = ½T h y″. *One power of h is lost because small steps are many.* That is why the order at the end is one less than the exponent for one step.

"Add up" is not the whole story. After a miss you are on the path of a neighbour, and from there the law carries you on. If neighbours run apart, as in lesson 15.1, an early miss grows. If they come together, it is forgotten.

**Why the middle is better.** Let the rate change evenly during the step. Then its mean is exactly the rate in the middle, and the miss begins only with the next term, h³. The trial point is wrong by about h²/8 · y″. The rate there is therefore wrong by something with h², and in the step this is multiplied by h: again h³. So each step misses by h³, and the walk by h².

**Why Runge-Kutta has order four.** Test it on the law y′ = λy, and write z = hλ. Then k₁ = λy, k₂ = λ(1 + z/2)y, and so on. Put everything together, and one step multiplies y by

$$1 + z + \frac{z^2}{2} + \frac{z^3}{6} + \frac{z^4}{24}$$

*These are the first five terms of $$e^z$$.* The truth is $$e^z$$. For Euler the factor is 1 + z, for the midpoint method 1 + z + z²/2. Each method is a piece of the same series. With z = 1 and one single step you get e as 2, as 2.5 and as 2.7083.

(This test is not a proof for all laws. For these, Kutta had to make eight equations for the weights come out right.)

**Why twice the clock.** For λ = −1/clock and z = −h/clock the factor of Euler is 1 − h/clock. It is smaller than 1 in size as long as h < 2 clocks. If λ is complex, as for a swing, z is a point in the plane, and $$\lvert 1+z\rvert$$ ≤ 1 is a disc of the radius 1 around −1. A swing without friction has a purely imaginary z, and such points lie *outside* of this disc for every h. That is the planet that flies away.

**What the new-speed-first rule keeps.** Take the triangle that the line from the Sun to the planet sweeps over in one step. Twice its area is h(xv − yu), where (u, v) is the velocity with which the planet moves in this step. (This is the determinant of lesson 12.8.) The kick changes the velocity in the direction of the Sun, along the line itself. That changes nothing in the determinant. The move changes the place in the direction of the velocity. That changes nothing either. So the area is *exactly* the same in every step, however long the steps are. This is Kepler's law of equal areas. With Euler both changes happen at once, and the area grows in each step.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** One step: the place where I am plus h times a rate. The whole art is which rate. At the start: Euler. At the middle, reached on trial: midpoint. A mean with the weights 1, 2, 2, 1: Runge-Kutta. For the miss, walk twice and compare: the difference divided by 1, 3 or 15. For the length of a step ask for the quickest clock and stay below twice of it, or ask at the end of the step. And if something is kept in the law, choose a walk that keeps it.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Ten centimetres of ice

A village lake has 4 cm of ice. Nobody goes on it with less than 10. The winter festival is in three days. Today there are 10 degrees of frost, and the forecast takes away 3 degrees each day.

Ice grows from below, and the ice that is there keeps the cold away from the water. So thick ice grows slowly. A little warmth comes from the water. In centimetres and days:

$$x' = \frac{6\,(10 - 3t)}{x + 11} - 0.2$$

(The 11 stands for the layer of air on the ice. It holds back the cold as well as 11 cm of ice.)

**Asked.** How thick is the ice after three days? And how far can you trust the answer?

**Plan.** The equation is not linear, and it cannot be separated. So walk. Use the midpoint method with one step of 3 days, then with two steps of 1.5 days, and compare.

**Work.** *One step, h = 3.*

- k₁ = 60/15 − 0.2 = 3.8. On trial to day 1.5: 4 + 1.5 · 3.8 = 9.7.
- There the frost is 5.5 degrees, so k₂ = 33/20.7 − 0.2 = 1.394.
- x(3) = 4 + 3 · 1.394 = 8.18.

*Two steps, h = 1.5.*

- k₁ = 3.8, on trial to 4 + 0.75 · 3.8 = 6.85. Frost 7.75: k₂ = 46.5/17.85 − 0.2 = 2.405. x(1.5) = 7.608.
- k₁ = 33/18.608 − 0.2 = 1.573, on trial to 7.608 + 0.75 · 1.573 = 8.788. Frost 3.25: k₂ = 19.5/19.788 − 0.2 = 0.785. x(3) = 7.608 + 1.178 = 8.79.

*The miss.* The two walks differ by 0.61. The order is 2, so the finer one is off by about 0.61/3 = 0.2, and in the same direction as before. The best estimate is 8.79 + 0.20 = 8.99.

**Close.** Nine centimetres, give or take a tenth or two. *Not ten.* (With very small steps it is 9.02. And it never gets thicker than 9.03, for then the thaw begins.)

Somebody in the village had done it with Euler, day by day: 4, 7.8, 9.8, and on the third day 10.8. "It holds." Look at why this is too much. The frost gets weaker and the ice gets thicker, so the growth slows down all the time. And Euler always uses the rate from the *beginning* of the day, when it was still fast. Half-day steps would have given 9.87. Two walks that differ by nearly one centimetre say clearly: *do not believe the second digit yet.*

{% include figure.html name="ss-ice" caption="The ice on the lake. Curve: the truth. Squares: Euler, day by day, passes the ten. Dots: the midpoint method with two steps." %}

### Example 2: Your move. The moment in which light bulbs die

An old light bulb has a thin wire that glows at 2,700 kelvin. Let u be its temperature as a share of this. A cold wire has u = 0.1. The current heats it, and it radiates with the fourth power of the temperature. Cold metal conducts better, so a cold wire takes more current:

$$u' = 10\left(\frac1u - u^4\right) \text{ per second}$$

- (a) What is the rate at u = 0.1, at 0.5 and at 1?
- (b) Take two Euler steps of 0.01 s. What does this say about the wire after a hundredth of a second? Do you believe it?
- (c) Take w = u² as the new unknown. Find its law, and take one Euler step of 0.01 s.
- (d) Go on to 0.05 s. When does the bulb reach 90 per cent of its temperature?
- (e) Why do such bulbs mostly die at the moment when they are switched on?

<details class="check" markdown="1">
<summary>Part (a): three rates</summary>

10(10 − 0.0001) = 100 per second. 10(2 − 0.0625) = 19.4 per second. At u = 1 it is 0: that is the state of rest.

</details>

<details class="check" markdown="1">
<summary>Part (b): too hot at once</summary>

0.1 + 0.01 · 100 = 1.1. Then the rate is 10(0.909 − 1.464) = −5.55, and u = 1.044.

So the wire would be *hotter than its end temperature* after a hundredth of a second, and then cool down to it. That is impossible. A law with one unknown cannot pass its own level (lesson 15.1). *And yet the walk looks healthy.* It ends near 1, as it should. Whoever looks only at the end will not notice anything.

The clock says it at once: u divided by its rate is 0.1/100 = 0.001 s. The step is ten clocks long.

</details>

<details class="check" markdown="1">
<summary>Part (c): a better unknown</summary>

w′ = 2uu′ = 20(1 − u⁵) = 20(1 − $$w^{5/2}$$).

The wild 1/u has gone. At the start w = 0.01 and w′ = 20.0, and this rate changes slowly. One step: w = 0.01 + 0.20 = 0.21, so u = 0.458. The truth is 0.457.

*The same method, the same step, the same effort.* In the first unknown the miss was 0.64, now it is 0.001.

</details>

<details class="check" markdown="1">
<summary>Part (d): up to 90 per cent</summary>

| t | w | 20(1 − $$w^{2.5}$$) | u |
| --- | --- | --- | --- |
| 0.01 | 0.210 | 19.6 | 0.458 |
| 0.02 | 0.406 | 17.9 | 0.637 |
| 0.03 | 0.585 | 14.8 | 0.765 |
| 0.04 | 0.733 | 10.8 | 0.856 |
| 0.05 | 0.841 | | 0.917 |

So a little before 0.05 s. Now the rate falls, and Euler runs ahead. With the midpoint method in w you get 0.894 at 0.05 s, and the truth is 0.895. It is 90 per cent after 0.051 s.

</details>

<details class="check" markdown="1">
<summary>Part (e): the first hundredth</summary>

The current goes with 1/u. At the start it is ten times the normal one. After a hundredth of a second it is only 1/0.457 = 2.2 times as large. A thin spot in the wire gets hot first, and the great current of the first moment melts it.

</details>

**Answer:** (a) 100, 19.4 and 0. (b) 1.1 and 1.044; no, it cannot pass 1. (c) w′ = 20(1 − $$w^{2.5}$$); u = 0.458. (d) At about 0.05 s. (e) Ten times the current.

{% include figure.html name="ss-bulb" caption="The wire in the first tenth of a second. Curve: the truth. Squares: Euler in u, too hot at once. Dots: Euler in w = u², with the same steps." %}

*Before you take a better method, look for a better unknown.* The part that is hard for the walk was a part that one can solve by hand. The paper at the end lives on this idea.

### Example 3: Off the usual path. The greenhouse that burned on the screen

A student simulates a greenhouse for a whole year. The soil follows with a clock of days, the air with a clock of two hours, and the glass panes, which are thin, with a clock of two minutes. Euler's method with steps of 3 minutes runs well. But a year has 175,000 such steps. So the student doubles the step to 6 minutes. On the first quiet night, when nothing changes at all, a pane goes to 532 °C within one hour, and a little later the computer writes "nan".

**Asked.** What has happened, and what should be done?

**The wrong turn.** "Six minutes are too coarse for Euler. It is only of order one. So take a really good method." The student puts in Runge-Kutta with the same step. Now the first hour looks passable. The pane is 12 degrees off. After three hours it is 7,000 degrees.

**What went wrong.** The student took the trouble for a lack of *accuracy*. But at night there is nothing that would have to be followed accurately. The truth is a constant. Look at one step. For the pane, y′ = 30(20 − y) per hour, and h = 0.1 hours. With the difference d = y − 20:

- Euler: d is multiplied by 1 − 3 = −2 in each step.
- Runge-Kutta: 1 − 3 + 4.5 − 4.5 + 3.375 = 1.375.

Half a degree too warm becomes 0.5 · 2¹⁰ = 512 degrees too warm in ten steps with Euler. With Runge-Kutta it becomes 0.5 · 1.375¹⁰ = 12 degrees. *A better method only takes longer to explode.*

**How to notice.** There are three signs. The miss grows by a fixed factor in every step. (With Euler the factor is negative, so the numbers also swing from one side to the other. With Runge-Kutta it is +1.375, and they run away to one side.) It happens where the solution is calm. And there is a sharp border: at 3 minutes all is well (the factor is −0.5), at 4 minutes it tips over. Lack of accuracy never looks like this. It comes gradually.

**The right way.** There are three, and they have different prices.

1. *Shorter steps:* below 4 minutes with Euler. It works, and it costs most. The panes dictate the step for the whole year, although nobody asked about them.
2. *Ask at the end of the step.* new y = (y + 3 · 20)/4. The factor is ¼, for any step it lies between 0 and 1. Then one can take an hour at night.
3. *Do not simulate what has long arrived.* A pane follows the air and the sky within minutes. For a question about days it *is* always at its level. Strike out its equation, and put the level into the others (lesson 15.2: a quick follower only runs a little late).

{% include figure.html name="ss-pane" caption="A pane in a quiet night, half a degree off at the start. Euler with steps of 6 minutes, and the same with the rate at the end of the step." %}

**Close.** First ask *which* of the two troubles you have. If the walk is inaccurate, take a higher order or shorter steps. If it explodes, look for the quickest clock.

## What people get wrong

**Trusting one walk.** A single walk always gives a number, with many digits. *How to notice:* you cannot say what the miss is. Walk again with half the step. Only the digits that stay are yours.

**Taking the smoothness of the curve for a proof.** The bulb in Example 2 had a nice curve, and it was wrong by a factor of two. *How to notice:* test the walk with something that you know for certain: a level that must not be passed, an energy that is kept, a quantity that cannot be negative.

**Stepping over a switch.** All the orders in Step 4 assume that the rate changes smoothly. If a pump goes off or a rope goes tight in the middle of a step, even Runge-Kutta falls back to order 1 (Problem 8). *How to notice:* halve the step. If the miss does not get 16 times smaller, look for a corner in the law. Let a step end exactly there.

**Believing that shorter is always better.** Each step also rounds. With a million steps there are a million roundings. *How to notice:* at some point the result gets worse again when you halve the step (Problem 7).

**Mixing two moments.** In a system all unknowns must belong to the same moment, except where a rule says otherwise. Many programs change x first, then use the new x to change v, and believe that this is Euler. (For place and speed it happens to be the good rule of Step 7, seen from the other side. Elsewhere it can spoil what the law keeps. In the epidemic of the last lesson s + i + r is always 1, and with Euler it stays 1. If the new s is already used for i, a few people vanish in every step.) *How to notice:* write down for each number at which time it holds.

**Confusing the miss of the walk with the miss of the law.** Cowell and Crommelin could tell them apart, because they walked twice. If two walks agree and the comet does not, the law is incomplete. No shorter step will help.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** The law y′ = y − t with y(0) = 2. We want y(1).

- (a) One step of Euler, then two steps with h = ½.
- (b) One step of the midpoint method.
- (c) One step of Runge-Kutta.
- (d) Show that y = t + 1 + $$e^t$$ is the truth, and compare.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rate is 2, so 2 + 2 = 4. In two steps: 2 + 1 = 3, then the rate 3 − 0.5 = 2.5 and 3 + 1.25 = 4.25.

(b) On trial to 2 + 1 = 3 at t = ½. The rate there is 2.5. So 2 + 2.5 = 4.5.

(c) k₁ = 2 and k₂ = 2.5. From k₂: 2 + 1.25 = 3.25, so k₃ = 2.75. From k₃: 2 + 2.75 = 4.75 at t = 1, so k₄ = 3.75. The mean is (2 + 5 + 5.5 + 3.75)/6 = 2.7083, and y = 4.7083.

(d) y′ = 1 + $$e^t$$, and y − t = 1 + $$e^t$$. y(0) = 2. The truth is 2 + e = 4.7183. The misses are 0.72, 0.47, 0.22 and 0.010.

**Check.** The exponential part goes 1 → 2.7083, which is the piece 1 + 1 + ½ + ⅙ + 1/24 of the series for e.

**Answer:** (a) 4 and 4.25. (b) 4.5. (c) 4.7083. (d) 4.7183.

</details>

**2.** Four programs solve the same equation with a known solution. These are the misses at the end:

| steps | A | B | C | D |
| --- | --- | --- | --- | --- |
| 10 | 0.0800 | 0.0120 | 0.0500 | 0.0300 |
| 20 | 0.0410 | 0.0031 | 0.0032 | 0.0172 |
| 40 | 0.0205 | 0.00078 | 0.00020 | 0.0170 |

- (a) Which order do A, B and C have?
- (b) How many steps does each need for a miss of 0.000001?
- (c) A asks once in each step, B twice, C four times. You may ask 40 questions. Which one do you take?
- (d) What is the matter with D?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From row to row A gets 2 times better, B 4 times, C 16 times. The orders are 1, 2 and 4.

(b) A: 0.0205 is 20,500 times too much, so 40 · 20,500 = 820,000 steps. B: 780 times too much, √780 = 27.9, so about 1,120 steps. C: 200 times too much, the fourth root is 3.76, so about 150 steps.

(c) A with 40 steps: 0.0205. B with 20 steps: 0.0031. C with 10 steps: 0.0500. *B.* The highest order loses when questions are few.

(d) It stops at 0.017. Shorter steps do not help, so this miss does not come from the steps. Look for a wrong constant, a wrong starting value or a misprint in the law.

**Check.** For (b), C: 0.0002 · (40/150)⁴ = 0.000001.

**Answer:** (a) 1, 2, 4. (b) 820,000; 1,120; 150. (c) B. (d) A miss that has nothing to do with the steps.

</details>

**3.** The law y′ = −4y.

- (a) By which factor does one step multiply, with Euler, the midpoint method and backward Euler? Write z = −4h.
- (b) For which h does each of them stay calm?
- (c) Walk with Euler and h = 0.75 from 1, three steps. Then with h = 0.4. What is the difference?
- (d) Below which h does Euler's walk not even change its sign?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 + z; 1 + z + z²/2; 1/(1 − z).

(b) Euler: $$\lvert 1-4h\rvert$$ < 1 means h < 0.5. Midpoint: 1 + z + z²/2 is below 1 as long as z(1 + z/2) < 0, so −2 < z < 0: again h < 0.5. (It is never below ½, so there is no trouble at the other side.) Backward Euler: 1/(1 + 4h), for all h.

(c) Factor −2: 1, −2, 4, −8. Factor −0.6: 1, −0.6, 0.36, −0.216. Both swing, but the second one dies out. It is wrong, but not dangerous.

(d) 1 − 4h > 0: h < 0.25, *one* clock.

**Check.** The clock is ¼, and two clocks are ½.

**Answer:** (a) As above. (b) h < 0.5, h < 0.5, all h. (c) −8 and −0.216. (d) h < 0.25.

</details>

**4.** A swing without friction: x′ = v and v′ = −x, from (x, v) = (1, 0). Take the very long step h = 1.

- (a) Go six steps with Euler.
- (b) Go six steps with the new speed first: v becomes v − x, and then x becomes x + v with the new v.
- (c) After how many steps does (b) come back? What would be right?
- (d) By which factor does x² + v² grow in each step of (a)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (1, 0), (1, −1), (0, −2), (−2, −2), (−4, 0), (−4, 4), (0, 8).

(b) (1, 0), (0, −1), (−1, −1), (−1, 0), (0, 1), (1, 1), (1, 0).

(c) After 6 steps exactly. The truth is 2π = 6.28. *With steps as long as this, one round is right to 5 per cent, and the swing never grows.*

(d) 1, 2, 4, 8, 16, 32, 64: the factor 2, which is 1 + h².

**Check.** For (a): (x + v)² + (v − x)² = 2x² + 2v².

**Answer:** (a) It ends at (0, 8). (b) It is back at (1, 0). (c) 6, instead of 6.28. (d) 2.

</details>

**5.** True or false? Give a reason or an example against it.

- (a) With half the step, the miss of the midpoint method at the end gets about 8 times smaller.
- (b) If the walks with h and with h/2 agree in five digits, then nature agrees with them in five digits.
- (c) For the law y′ = 5 Euler makes no miss, however long the step is.
- (d) Backward Euler cannot explode for y′ = −10y. So its results are right for every step.
- (e) For y′ = 2t the midpoint method makes no miss.
- (f) At the same step a method of order 4 is always closer than one of order 2.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. In each step it gets 8 times smaller, but there are twice as many steps: 4 times.

(b) False. They agree about the *law*. The law may be wrong, or the starting value.

(c) True. The rate never changes, so the old rate is the right one.

(d) False. With h = 0.3 the first step gives 0.25 and the truth is $$e^{-3}$$ = 0.05. Calm is not the same as right.

(e) True. The rate changes evenly, so its mean is the rate in the middle. From t to t + h: h(2t + h) = (t + h)² − t².

(f) False. Problem 2: with 10 steps C is worse than B.

**Check.** For (e) in numbers: from t = 1 with h = 2 the rate in the middle is 4, and 1 + 8 = 9 = 3².

**Answer:** (a) false, (b) false, (c) true, (d) false, (e) true, (f) false.

</details>

### In the wild

**6.** *The bridge that throws you off.* In a computer game there is a bridge on ropes. It swings by x″ = −400x. The game calculates one step for each picture. The first version uses Euler.

- (a) Show that Euler multiplies x² + (v/20)² by 1 + 400h² in each step.
- (b) At 60 pictures a second, how much larger is the swing after one second?
- (c) The second version changes the speed first. Then $$x_{n+1} = (2 - 400h^2)\,x_n - x_{n-1}$$. Show this.
- (d) A player has an old phone with 8 pictures a second. Try $$x_n = r^n$$ and find r. What does the player see?
- (e) How do good games avoid this?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A quick swing, and a step that is not chosen by the one who wrote the program, but by the machine.

(a) New x = x + hv, new v = v − 400hx. So the new x² + v²/400 is x² + 2hxv + h²v² + v²/400 − 2hxv + 400h²x². The mixed terms cancel, and the rest is (1 + 400h²)(x² + v²/400).

(b) 400/3600 = 1/9. The square grows by (10/9)⁶⁰, the swing by (10/9)³⁰ = 23.6. *In one second.*

(c) The move is $$x_{n+1} - x_n = hv_{n+1}$$, and one step earlier $$x_n - x_{n-1} = hv_n$$. Subtract: h times the change of v is −400h²$$x_n$$.

(d) h = ⅛: 400/64 = 6.25, so $$r^2 = -4.25\,r - 1$$. The solutions are r = −4 and r = −¼. The first wins. Each picture shows the bridge on the other side, and 4 times farther out. After five pictures a centimetre has become 10 metres.

(e) They separate the step from the picture. The step is fixed, say 1/120 of a second, and for each picture they do as many steps as fit into the time.

**Check.** For (d): −4 · (−¼) = 1 and −4 − ¼ = −4.25.

**Answer:** (a) as shown. (b) 23.6 times. (c) as shown. (d) r = −4: it explodes. (e) Steps of a fixed length.

</details>

**7.** *The clock that was too slow.* In February 1991 a battery of Patriot missiles in Dhahran did not fire at a rocket that hit a barracks and killed 28 people. The report of the American audit office found the reason. The computer counted tenths of a second. It multiplied by 0.1 to get seconds, and in its 24 binary digits 0.1 was a little too small. The report gives a table:

| hours | clock late (s) | looks wrong by (m) |
| --- | --- | --- |
| 8 | 0.0275 | 55 |
| 20 | 0.0687 | 137 |
| 100 | 0.3433 | 687 |

- (a) How large is the miss for one tenth of a second?
- (b) Show that the table goes up in proportion to the time. Which speed of the rocket was used?
- (c) If the misses fell to both sides by chance, how large would the sum be after 100 hours? (Lesson 14.10.)
- (d) Now a walk. Euler with n = 1/h steps misses by about h/2. Each step also rounds, always downwards, by about 0.0000001. What is the best h, and how good does the result get?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Very many very small misses. The question is whether they cancel.

(a) 100 hours are 3,600,000 tenths. 0.3433/3,600,000 = 0.000000095 s.

(b) 0.0275/8, 0.0687/20 and 0.3433/100 are all 0.0034 seconds per hour. And 687/0.3433 = 2,000 metres per second.

(c) Then it grows like the root of the number: √3,600,000 = 1,900 instead of 3,600,000. That gives 0.00018 s or 0.36 m. *Nobody would have noticed.* It was always the same digit that was cut off, so all misses had the same sign.

(d) The sum is h/2 + 0.0000001/h. The derivative ½ − 0.0000001/h² is 0 at h = 0.00045. The miss is then 0.000224 + 0.000224 = 0.00045. With shorter steps it gets *worse*.

**Check.** For (d) with h = 0.0001: 0.00005 + 0.001 = 0.00105, more than twice as bad.

**Answer:** (a) About one ten-millionth of a second. (b) 2,000 m/s. (c) Less than half a metre. (d) h = 0.00045, miss 0.00045.

</details>

**8.** *The pump that switches itself off.* A pump fills a tank with 6 m³ an hour. After 1.25 hours it goes off. So y′ = 6 before 1.25 and y′ = 0 from then on. We want y(2).

- (a) What is the truth?
- (b) Take Runge-Kutta with one step of 2 hours, with two of 1 hour, with four of ½ hour.
- (c) How would the misses have to look for a method of order 4? What do you see?
- (d) How do you get it exactly right with two steps?
- (e) In reality the pump goes off when the tank is *full*. Then you do not know the time beforehand. What now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The law has a jump. Everything that was said about orders needs a smooth rate.

(a) 1.25 · 6 = 7.5.

(b) One step asks at 0, 1, 1 and 2: 2 · (6 + 12 + 12 + 0)/6 = 10. Two steps: the first gives 6, the second asks at 1, 1.5, 1.5 and 2 and gives 1 · (6 + 0 + 0 + 0)/6 = 1. Together 7. Four steps: 3 + 3, then from 1 to 1.5 the questions at 1, 1.25, 1.25, 1.5 give ½ · 6/6 = 0.5. Together 6.5.

(c) Each should be about 16 times smaller. They are +2.5, −0.5 and −1. *They do not even fall.* On average such a miss goes down only like h.

(d) One step from 0 to 1.25, one from 1.25 to 2. The last question of the first step must be asked just *before* the switch, so that it says 6. Then 7.5 + 0.

(e) Walk until the tank is too full. Then go back and halve the last step again and again, until its end is at the moment when the tank is full. Go on from there with the new law. Programs call this finding an *event*.

**Check.** For (d): 1.25 · (6 + 12 + 12 + 6)/6 = 7.5.

**Answer:** (a) 7.5 m³. (b) 10, 7 and 6.5. (c) No order at all. (d) Let a step end at 1.25. (e) Search for the moment.

</details>

**9.** *Strike out the quick one.* An enzyme catches a molecule, holds it, and lets it go, changed or unchanged. Let s be the free molecules and c the enzymes that are holding one (both in micromoles per litre). There is 1 unit of enzyme, and s begins at 1,000. In seconds:

$$c' = s\,(1 - c) - 500\,c$$

Of the 500, 100 are for "lets it go changed". So s falls in the long run at the rate 100c.

- (a) How long is the clock of c at the start? Which steps may Euler take? We want to follow the reaction for 15 seconds, until about three quarters of the molecules are changed. How many steps is this?
- (b) Put c at its level. Which law follows for s?
- (c) Take one midpoint step of 5 seconds with this law.
- (d) The law separates. Show that 500 ln(1000/s) + 1000 − s = 100t, and test (c).
- (e) When would it be wrong to put c at its level?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A quick follower and a slow leader. The quick one dictates the steps, and it is the slow one that we want to know about.

(a) c′ = s − (s + 500)c, so the clock is 1/1,500 s. Euler: h < 2/1,500 = 0.00133 s. That is 15/0.00133, more than 11,000 steps.

(b) c = s/(s + 500), so s′ = −100s/(s + 500). *This is the equation of Michaelis and Menten* (lesson 10.8).

(c) k₁ = −100,000/1,500 = −66.7. Trial: 1,000 − 166.7 = 833.3. k₂ = −83,333/1,333.3 = −62.5. s = 1,000 − 312.5 = 687.5.

(d) (1 + 500/s) ds = −100 dt. Integrate from 1,000. With s = 687.5: 500 · 0.3747 + 312.5 = 499.85, and it should be 500. One step was enough.

(e) In the first thousandths of a second, when c is still on its way. Or if there were as much enzyme as s. Then the catching itself would use up much of s, and nothing would be slow any more.

**Check.** For (b): at the start c = 1,000/1,500 = ⅔ of the enzymes are busy, so s′ = −66.7.

**Answer:** (a) 1/1,500 s; h < 0.0013 s; 11,000 steps. (b) s′ = −100s/(s + 500). (c) 687.5. (d) 499.85 of 500. (e) At the very start, or with much enzyme.

</details>

**10.** *Will it hit us?* An asteroid comes close to the Earth in 2041. Three runs of the same program say how far from the centre of the Earth it will pass: 41,200 km with steps of 8 days, 37,000 km with 4 days, 35,950 km with 2 days.

- (a) Which order does the program have? Judge it from the three numbers alone.
- (b) What is the best estimate, and how far is the last run off?
- (c) The position of today is known to 100 km. With a start at one end of this uncertainty the program says 29,000 km, at the other end 42,500 km. What do you report?
- (d) A colleague wants a large computer for steps of one hour. What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** No truth, only walks. And two sources of misses.

(a) The differences are 4,200 and 1,050. The second is 4 times smaller, so the order is 2.

(b) The rest is a third of the last difference: 350 km. So 35,950 − 350 = 35,600 km.

(c) "Between 29,000 and 42,500 km. The Earth has a radius of 6,400 km, so it will not hit." Not "35,600 km". (The two ends alone would not be enough. It could pass on one side of the Earth for the first start and on the other side for the second, and hit for one in between. But the start in the middle gives 35,600, close to the mean of the two ends, 35,750. So the distance changes evenly from end to end and does not go through 0.)

(d) The steps now cost 350 km, and we even know in which direction. The uncertain start costs 7,000 km. *Pay for a telescope, not for a computer.*

**Check.** For (b): the first run would be off by 16 · 350 = 5,600, and 35,600 + 5,600 = 41,200.

**Answer:** (a) 2. (b) 35,600 km; 350 km. (c) 29,000 to 42,500 km, no hit. (d) Better observations.

</details>

### Stretch

**11.** *Fly away, fall in, or stay.* An arrow that turns: y′ = iy (lesson 7.9). The truth is $$e^{it}$$, with the length 1.

- (a) By which factor does Euler multiply, and how long is it? And backward Euler?
- (b) How long is the arrow after one round with 60 steps, in both cases?
- (c) Now take the mean of the rate at the start and the rate at the end: new y = y + ½h(iy + i · new y). Find the factor and its length.
- (d) By which angle does (c) turn in one step? How far is it behind after one round of 60 steps?
- (e) Use (c) for y′ = −10y with very long steps. What does it do there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 + ih with the length √(1 + h²): *it flies away.* 1/(1 − ih) with the length 1/√(1 + h²): *it falls in.*

(b) h = 2π/60 = 0.1047 and 1 + h² = 1.01097. To the power 30: 1.387. The other one: 0.721.

(c) (1 + ih/2)/(1 − ih/2). Top and bottom are mirror images, so they have the same length, and the factor has the length 1 *exactly*. It stays.

(d) Twice the angle of 1 + ih/2, so 2 arctan(h/2) ≈ h − h³/12. In one round it falls behind by 2π · h²/12 = 0.0057, which is a third of a degree.

(e) The factor is (1 − 5h)/(1 + 5h). Its size is always below 1, but for very long steps it is nearly −1. So it does not explode, but it swings from side to side for a long time. *Good for a planet is not the same as good for a pane of glass.*

**Check.** For (b): 1.387 · 0.721 = 1.000.

**Answer:** (a) √(1 + h²) and its reciprocal. (b) 1.387 and 0.721. (c) Length 1. (d) 0.33 degrees behind. (e) It is calm, but it swings.

</details>

**12.** *What the good rule keeps.* The swing of Problem 4 with any h: the new v is v − hx, and the new x is x + h · (new v).

- (a) Show that x² − hxv + v² does not change in a step.
- (b) Which curve is this for h < 2? For h = 2? For h > 2? What follows for the walk?
- (c) Use $$x_{n+1} + x_{n-1} = (2 - h^2)\,x_n$$ and $$x_n = \cos n\theta$$ to find the angle θ for one step.
- (d) Test it with h = 1. How many steps does a round take for h = 0.1, and how many should it be?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write w = v − hx for the new v. The new x is x + hw. Then (x + hw)² − h(x + hw)w + w² = x² + hxw + w². Put in w: x² + hxv − h²x² + v² − 2hxv + h²x² = x² − hxv + v².

(b) h < 2: an ellipse, so the walk stays for ever. h = 2: (x − v)² is kept, that is a pair of straight lines, on which one can walk away. h > 2: a hyperbola, and the walk runs off to infinity.

(c) cos(n + 1)θ + cos(n − 1)θ = 2 cos nθ cos θ (lesson 6.8). So 2 cos θ = 2 − h², or sin(θ/2) = h/2.

(d) h = 1: cos θ = ½, so 60 degrees and 6 steps. h = 0.1: θ = 0.100042, so 62.81 steps instead of 62.83. The clock of this swing runs 0.04 per cent too fast, in every round. *The size is safe. The timing is not.*

**Check.** For (a) with h = 1 and the points of Problem 4: (0, −1) gives 1, and (−1, −1) gives 1 − 1 + 1 = 1.

**Answer:** (a) as shown. (b) Ellipse, lines, hyperbola. (c) sin(θ/2) = h/2. (d) 6; 62.81 instead of 62.83.

</details>

**13.** *Remember what you have asked.* Euler throws the old rates away. Keep the last one, $$f_{n-1}$$, and the present one, $$f_n$$.

- (a) Put a straight line through these two rates and extend it to the middle of the next step. Show that this gives $$y_{n+1} = y_n + h\left(\tfrac32 f_n - \tfrac12 f_{n-1}\right)$$.
- (b) How many questions does a step cost? Which order do you expect?
- (c) Test it on y′ = y with h = ½ from y₀ = 1. Take y₁ = 1.625 from the midpoint method. Compare y₂ with e.
- (d) For y′ = −y/clock look for the h at which the walk just changes its sign in every step without growing. How does it compare with Euler?
- (e) What is awkward about this method?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The line changes by $$f_n - f_{n-1}$$ in one step. Half a step on, it is at $$f_n + \tfrac12(f_n - f_{n-1})$$.

(b) Only one, for the old rate is still there. It aims at the rate in the middle, and for a rate that changes evenly it is exact. So order 2, *for the price of Euler*.

(c) y₂ = 1.625 + ½(1.5 · 1.625 − 0.5) = 1.625 + 0.969 = 2.594. The truth is 2.718. Euler has 2.25, and the midpoint method, with twice as many questions, 2.641.

(d) Put $$y_n = (-1)^n$$. Then −2 = −(h/clock)(3/2 + 1/2), so h = 1 clock. *The limit is half that of Euler.*

(e) It cannot start by itself. And if you change the step, the old rate is no longer one step away. That is why programs with steps that fit themselves often prefer Runge-Kutta.

**Check.** For (a) with the rates 3 and 5: the line reaches 6 in the middle, and 1.5 · 5 − 0.5 · 3 = 6.

**Answer:** (a) as shown. (b) One; order 2. (c) 2.594. (d) One clock. (e) The start, and every change of the step.

</details>

## In a paper

Cheng Lu, Yuhao Zhou, Fan Bao, Jianfei Chen, Chongxuan Li and Jun Zhu, "DPM-Solver: A Fast ODE Solver for Diffusion Probabilistic Model Sampling in Around 10 Steps", *Advances in Neural Information Processing Systems* 35 (2022), read in the version of 13 October 2022.

**The task.** Lesson 15.1 told how a computer makes pictures: it starts with pure noise and follows a differential equation back to a picture. The law contains a large neural network, and each step has to ask it. Usually, the authors say, this takes hundreds or thousands of questions, one after the other. They want ten.

**The idea.** Take a picture $$x_0$$ and mix it with noise. At the time t the mixture is

$$x = \alpha\,x_0 + \sigma\,\varepsilon$$

Here α is the share of the picture that is left, σ the size of the noise, and ε a number drawn from the bell curve, for each point of the picture. α falls with time and σ grows, and always α² + σ² = 1. The network looks at x and guesses the noise ε in it. With this guess the law is

$$x' = \frac{\alpha'}{\alpha}\,x + \left(\sigma' - \frac{\alpha'}{\alpha}\,\sigma\right)\varepsilon(x, t)$$

It has two parts. The first is as simple as a law can be, and we could solve it by hand. Only the second part needs the network. The usual methods do not look at this. They throw both parts into one rate and walk. The authors write: "Such structure is omitted in previous training-free samplers [3, 20], which directly use black-box DE solvers." *They do what you did with the light bulb.*

**Count along.** Take the new unknown y = x/α, so undo the shrinking of the picture. And take a new clock, q = σ/α, noise per picture. Then for a single picture y = $$x_0$$ + qε: a straight line.

**Work it.**

- (a) Show from the law that y′ = q′ · ε(x, t), so dy/dq = ε.
- (b) Take one Euler step in y and q from the time s to the time t. Turn it back into x.
- (c) The world has one single picture, the number 1. At the start α = 0.6 and σ = 0.8, at the end α = 0.8 and σ = 0.6. Start at x = 1.0. What does the network say? What does one step give, and what is the truth?
- (d) Now the opposite. The pictures are pure noise themselves, bell-shaped with the size 1. Then the best guess is ε = σx. In the paper's clock λ = ln(α/σ) the law is dx/dλ = σ²x − σε. What does it say now? What does the step of (b) give for the numbers of (c)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) y′ = x′/α − xα′/α². Put in the law. The terms with x cancel, and (σ′/α − α′σ/α²)ε is left. The bracket is the derivative of σ/α.

(b) $$y_t = y_s - (q_s - q_t)\,\varepsilon$$. Multiply by $$\alpha_t$$:

$$x_t = \frac{\alpha_t}{\alpha_s}\,x_s - \alpha_t\left(\frac{\sigma_s}{\alpha_s} - \frac{\sigma_t}{\alpha_t}\right)\varepsilon$$

This is the formula (4.1) of the paper.

(c) 1.0 = 0.6 · 1 + 0.8ε, so ε = 0.5. The two q are 1.3333 and 0.75. One step: 1.3333 · 1.0 − 0.8 · 0.5833 · 0.5 = 1.3333 − 0.2333 = 1.1. The truth is 0.8 · 1 + 0.6 · 0.5 = 1.1. *Exact, in one step,* for the network says the same ε all along the way.

(d) dx/dλ = σ²x − σ · σx = 0. *Nothing happens at all.* The truth is x = 1.0. A plain Euler step in λ gives exactly this. But the step of (b) gives 1.3333 − 0.8 · 0.5833 · 0.8 = 1.3333 − 0.3733 = 0.96. It misses by 4 per cent, because it calculates one part exactly and the other one not, and they no longer cancel.

</details>

So the new method is not better by nature. *It is better where the guess ε hardly changes along the way.* For real pictures it is so, and that is a fact about pictures and not about differential equations.

The formula of (b) had been known for two years. It was called DDIM and had been found by thinking about chance. The authors show that it is their method of order 1, and now they know how to go on: ask once more in the middle (measured in λ), and the order is 2. With three questions it is 3.

{% include figure.html name="ss-clock" caption="One number of a picture on the way from noise to picture. Left with the time as the clock, right as y against q. In the new unknown the paths are nearly straight, so few steps are enough." %}

**What came out.** The quality of 50,000 pictures is measured by a number called FID, the distance of their crowd from the crowd of real pictures. Smaller is better. From Table 1, small pictures of the collection CIFAR-10:

| questions | 12 | 24 | 48 |
| --- | --- | --- | --- |
| order 2, clock t | 16.40 | 3.90 | 3.54 |
| order 2, clock λ | 107.81 | 17.71 | 3.17 |
| DPM-Solver-2 | 5.28 | 3.02 | 2.69 |
| order 3, clock t | 48.75 | 10.90 | 4.12 |
| order 3, clock λ | 34.29 | 3.50 | 2.69 |
| DPM-Solver-3 | 6.03 | 2.75 | 2.65 |

With 12 questions the new methods are far ahead. With 48 the lead is small, and order 3 in the clock λ has caught up. *Whoever has time to ask needs no special method.*

**Read closely.** Three things.

First, look at the orders. With the clock t, order 3 is *worse* than order 2 in every column. And with 12 questions DPM-Solver-3 is worse than DPM-Solver-2. The text says that the higher order "converges faster" and that this "matches the order analysis". That is true from 18 questions on. For the few questions in the title of the paper it is not the order that helps, but the exact part.

Second, *the miss of the walk and the miss of the law*. One does not go down to the time 0, but stops a little before, at 0.001 or at 0.0001. This is Table 3. It belongs to a third version of the method: steps of order 3, and at the end one or two of a lower order, so that the questions come out even. (So the numbers for 12 are not those of the table above.)

| questions | 10 | 12 | 15 | 20 |
| --- | --- | --- | --- | --- |
| stop at 0.001 | 4.70 | 3.75 | 3.24 | 3.99 |
| stop at 0.0001 | 6.96 | 4.93 | 3.35 | 2.87 |

In the first row 20 questions are worse than 15. That alone proves little. With order 2 throughout, in Table 6 of the paper, 20 questions are better than 15 (3.94 and 4.30). But look where it ends. With 1,000 questions order 2 is at 3.74 if it stops at 0.001, and at 2.59 if it stops at 0.0001. The walk is as good as perfect both times, and what is left is not its fault. At 0.001 there is still a noise of σ = 0.01 in the picture, about one step of brightness in 256, and no walk can remove it, for the law ends there. (Why 15 questions are better than 20, the paper does not explain.) It is the comet's jet of gas once more.

Third, the summary says "4.70 FID in 10 function evaluations and 2.87 FID in 20 function evaluations". The first number is from the first row, the second from the second. Both are honest. But no single setting gives both, and you learn it only on page 24.

**Four things for a reader.**

1. If a paper promises "ten steps", ask how many questions one step costs. Here ten steps mean ten questions. That is fair.
2. Look for the part of a law that can be solved by hand. Take it out before you walk.
3. "Order k" is a statement about short steps. For long steps look at the table.
4. A better method for the law is not always a better result. Ask where the law itself ends.

## In code

Optional. Nothing later depends on it.

The program sends Halley's comet once round the Sun with Runge-Kutta, without any planets. Each step is walked twice, whole and in halves, and the difference decides about the next step. After one round the comet must be back at its start. The last column shows the same number of questions with steps of equal length, and how far from the start they end, in distances from the Earth to the Sun.

```python
import math

PULL = 4 * math.pi**2          # the Sun, in Earth distances and years


def comet(state):
    """The law: place and speed in, rates of both out."""
    x, y, u, v = state
    cube = math.hypot(x, y) ** 3
    return [u, v, -PULL * x / cube, -PULL * y / cube]


def push(state, h, rate):
    return [a + h * b for a, b in zip(state, rate)]


def runge_kutta(law, state, h):
    k1 = law(state)
    k2 = law(push(state, h / 2, k1))
    k3 = law(push(state, h / 2, k2))
    k4 = law(push(state, h, k3))
    mean = [(a + 2 * b + 2 * c + d) / 6 for a, b, c, d in zip(k1, k2, k3, k4)]
    return push(state, h, mean)


def even_walk(law, state, end, steps):
    for _ in range(steps):
        state = runge_kutta(law, state, end / steps)
    return state


def fitted_walk(law, state, end, allowed, h=0.001):
    """Every step is walked twice: once whole and once in two halves."""
    t, used, asked = 0.0, [], 0
    while t < end:
        h = min(h, end - t)
        whole = runge_kutta(law, state, h)
        half = runge_kutta(law, state, h / 2)
        halves = runge_kutta(law, half, h / 2)
        asked += 12
        miss = max(abs(a - b) for a, b in zip(whole, halves)) / 15
        if miss <= allowed:
            state, t = halves, t + h
            used.append(h)
            if miss < allowed / 40:
                h *= 2
        else:
            h /= 2
    return state, used, asked


def start(a, e):
    """The point nearest to the Sun, and the speed there."""
    near = a * (1 - e)
    return [near, 0.0, 0.0, math.sqrt(PULL * (1 + e) / near)]


if __name__ == "__main__":
    a, e = 17.83, 0.967        # Halley's comet
    period = a**1.5
    home = start(a, e)
    print(f"once round: {period:.2f} years, farthest {a * (1 + e):.1f}")
    print("allowed  steps  days from   to  questions  off by days  even steps")
    for allowed in (1e-5, 1e-7, 1e-9):
        last, used, asked = fitted_walk(comet, home, period, allowed)
        even = even_walk(comet, home, period, asked // 4)
        gap, gap2 = (math.dist(p[:2], home[:2]) for p in (last, even))
        days = [365.25 * h for h in used[:-1]]
        off = 365.25 * gap / home[3]
        print(f"{allowed:7.0e} {len(used):6d} {min(days):10.2f} {max(days):4.0f}"
              f" {asked:10d} {off:12.3f} {gap2:11.1f}")
```

It prints:

```text
once round: 75.29 years, farthest 35.1
allowed  steps  days from   to  questions  off by days  even steps
  1e-05     85       0.37 1496       1128        5.525       706.9
  1e-07    201       0.37  748       2532        0.131       824.8
  1e-09    483       0.37  374       5904        0.004         9.9
```

The steps choose themselves: a few days near the Sun, a year or more far out. (The shortest is always the first one, 0.37 days, which was given.) With 201 steps the comet is three hours off after 75 years. The same work in equal steps throws it far out of the solar system. *Cowell and Crommelin could not have used equal steps. A step of 2 days for the whole round would have meant 14,000 steps by hand.*

**Your turn.** Test the claim about the paper. A "picture" is one number. In one world all pictures are exactly +1 or −1. In another they are blurred by 0.4. Compare the midpoint method in λ with DPM-Solver-2, for 12, 24 and 48 questions.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def crowd(x, a, s, blur):
    """The best guess of the noise in x = a * picture + s * noise."""
    wide = (a * blur) ** 2 + s * s
    return s * (x - a * math.tanh(a * x / wide)) / wide


def mix(q):
    """Picture and noise share for q = log(picture share / noise share)."""
    noise = 1 / math.sqrt(1 + math.exp(2 * q))
    return noise * math.exp(q), noise


def midpoint_step(q, x, h, blur):
    def rate(q, x):
        a, s = mix(q)
        return s * s * x - s * crowd(x, a, s, blur)
    return x + h * rate(q + h / 2, x + h / 2 * rate(q, x))


def solver_step(q, x, h, blur):
    """Algorithm 1 of the paper: the straight part exactly."""
    (a, s), (am, sm), (b, r) = mix(q), mix(q + h / 2), mix(q + h)
    u = am / a * x - sm * math.expm1(h / 2) * crowd(x, a, s, blur)
    return b / a * x - r * math.expm1(h) * crowd(u, am, sm, blur)


def walk(step, x, steps, blur, q=-5.0, end=4.6):
    h = (end - q) / steps
    for k in range(steps):
        x = step(q + k * h, x, h, blur)
    return x


starts = [0.05 + 0.1 * k for k in range(25)]
print("blur  questions   midpoint   DPM-Solver-2")
for blur in (0, 0.4):
    truth = [walk(midpoint_step, x, 2000, blur) for x in starts]
    for asked in (12, 24, 48):
        misses = []
        for step in (midpoint_step, solver_step):
            ends = [walk(step, x, asked // 2, blur) for x in starts]
            total = sum((p - t) ** 2 for p, t in zip(ends, truth))
            misses.append(math.sqrt(total / len(starts)))
        print(f"{blur:4} {asked:9d} {misses[0]:12.4f} {misses[1]:12.4f}")
```

It prints:

```text
blur  questions   midpoint   DPM-Solver-2
   0        12       0.0653       0.0103
   0        24       0.0073       0.0014
   0        48       0.0013       0.0002
 0.4        12       0.0710       0.2214
 0.4        24       0.0060       0.0447
 0.4        48       0.0016       0.0098
```

In the world of two sharp pictures DPM-Solver-2 is five or six times better, and in this it agrees with the table of the paper. In the blurred world it is three to seven times *worse*. The same methods, the same number of questions. *Before you believe that a method is good, ask for whom.*

</details>
