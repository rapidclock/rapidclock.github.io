---
title: "First-Order Linear Equations"
description: "An old church opens its doors on the first warm day of spring, and the water runs down its walls. The church is late: inside it is still winter. You learn to calculate how late a thing follows the world around it. The answer is a mean over the past in which yesterday counts more than last week. The trick behind it is to multiply by the right factor, and it solves every linear equation of the first order. With it you make a cistern drinkable again, pay a choir's rent for ever, heat a cottage by the clock and date a wooden track in a bog. The paper lets a phone run sixteen times as fast as it is allowed to, for one second."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/differential-equations/what-a-differential-equation-says/
  - /math/integral-calculus/integration-by-parts/
  - /math/complex-numbers/eulers-formula/
next:
  - /math/differential-equations/second-order-linear-equations/
---

## The problem

A village church has walls more than a metre thick. In winter it was 6 °C inside for weeks, and it smells of damp. Then comes the first warm day. Outside it is 16 °C, and the caretaker opens all the doors to let the mild air in.

An hour later the walls are wet. Water runs down the pillars, and the old paintings are covered with drops.

What has happened is what happens to a cold bottle on a summer table. Warm air carries water with it. This air drops its water on everything that is colder than 11.6 °C (its *dew point*). And inside the church it was still winter.

So the doors should have stayed closed for a while. **But for how long?** The church follows the weather, only late. How warm is it in there after five mild days? When is it warmer than 11.6? And how does one calculate that if the weather goes up and down, as it always does?

The law is simple. The greater the difference between outside and inside, the faster the church warms up:

$$T' = \frac{A(t) - T}{\tau}$$

T is the temperature inside. A(t) is the temperature outside, the mean of each day. And τ (tau) is the time constant. For this church it is 10 days. In lesson 10.15 the level was a fixed number, and one could separate the variables. Here the level itself is moving. Try to bring all T to one side and all t to the other, and you will not succeed.

This equation is one of the most frequent in all of science. A thermometer, a battery, a lake, the blood with a medicine in it, a price, a memory: each runs after something, and each comes late.

## Building the idea

### Step 1: Something runs after something

Before you calculate, read. If the outside is warmer, T′ is positive, and the church warms up. If it is colder, it cools down. T′ is 0 only at the moment when both are equal. So the inside curve has its highest and lowest points exactly *where it crosses the outside curve*. And that is late: when the inside is at its highest, the outside has long been on its way down.

{% include figure.html name="fl-church" caption="Forty days of weather, and the church behind it. It turns round only when the outside curve crosses its own." %}

Now the mild days. As long as A stays at 16, you know the solution from lesson 10.15: the distance to the level fades.

$$T = 16 - 10\,e^{-t/10}$$

After five days it is 16 − 10 · 0.607 = 9.9. That is still too cold. The walls reach 11.6 when $$e^{-t/10}$$ = 0.44, so after 10 · ln(1/0.44) = 8.2 days. *After nine mild days the doors may be opened.* And before that? Open them in a cold night. Then the air outside carries little water, and it takes some away.

### Step 2: Each day leaves a trace, and the trace fades

Now let the weather change. Think of one single day on which it was one degree warmer outside than usual. During this day the church gets a tenth of a degree warmer, a little less to be exact. From then on this small gain fades, as every difference fades here: after 10 days 37 per cent of it are left, after 20 days 14.

The equation is linear, so the traces of all days simply add up. What you feel in the church today is the sum of all that has not yet faded. A day that lies s days back counts with the weight

$$\frac{1}{\tau}\,e^{-s/\tau}$$

for each day, and the whole is

$$T(\text{today}) = \int_0^\infty \frac{1}{\tau}\,e^{-s/\tau}\,A(\text{today} - s)\,ds$$

The weights have the sum 1. So this is a **mean of the past**, in which yesterday counts more than last week. Engineers and economists call it **exponential smoothing**. *The church has a memory, and the memory fades.*

{% include figure.html name="fl-memory" caption="What the past days count for a church with a time constant of 10 days." %}

You can calculate with these weights in your head, block by block. The last 5 days have together 1 − $$e^{-0.5}$$ = 39 per cent. The 5 days before them have $$e^{-0.5} - e^{-1}$$ = 24 per cent. All that came earlier has $$e^{-1}$$ = 37 per cent. Say that the last five days had 16 degrees, the five before them 10, and earlier it was 6:

$$0.393\cdot16 + 0.239\cdot10 + 0.368\cdot6 = 10.9$$

Not once did you solve an equation. And you see what the caretaker needs to know: the weather of about the last month. What was before counts for less than 5 per cent.

{% include viz.html type="function-plot" family="latecomer" caption="Above: outside and inside. Below: how much each past day counts for the chosen day." %}

*Try it:* leave the warm and cold spells, choose day 30 and move the time constant from 10 to 2. The church becomes a tent. It follows at once, and its memory is short. Then choose "ups and downs of 4 days" with 10 days: the inside hardly moves. With "ups and downs of 50 days" it goes along, but late.

### Step 3: The trick

How does one find this without thinking of days and traces? There is a way that works for every weather and for every linear equation of the first order.

Write the equation with y on the left side:

$$y' + a\,y = q(t)$$

(For the church a = 1/τ and q = A/τ.) The left side looks a little like a product rule. In a product rule there are also two terms, one with y′ and one with y. Only the factor is missing. So give it one. Multiply everything by $$e^{at}$$:

$$e^{at}y' + a\,e^{at}y = e^{at}q(t)$$

Now the left side *is* a product rule: the derivative of $$e^{at}\,y$$. So

$$\bigl(e^{at}\,y\bigr)' = e^{at}\,q(t)$$

The right side contains no y any more. One integral, and it is done:

$$y(t) = e^{-at}\left(y_0 + \int_0^t e^{as}\,q(s)\,ds\right)$$

What does the factor do? Everything in this equation fades like $$e^{-at}$$. So one measures with a rod that fades in the same way. Measured with this rod, nothing fades any more, and what comes in is just added up. In the end one changes back to the honest rod. People do the same with money. To compare prices from different years they take the inflation out, add up, and put it in again.

You have met this already. In lesson 15.1 the boat drifted in the wind, and the product x · H had a simple law. The depth H was the right factor there.

### Step 4: The same with a rate that changes

The factor a may itself depend on the time. Then take

$$y' + p(t)\,y = q(t), \qquad \mu(t) = e^{\int p\,dt}$$

The Greek letter μ (mu) is the usual name for the **integrating factor**. It does its job because μ′ = pμ. So μy′ + pμy = μy′ + μ′y = (μy)′.

The recipe has five moves.

1. **Standard form.** The factor in front of y′ must be 1. Divide if it is not.
2. **The factor:** integrate p, put it into the exponent. A constant of integration is not needed here.
3. **Multiply**, and write the left side as (μy)′. *Check this by differentiating.*
4. **Integrate** the right side, now with a constant C.
5. **Divide by μ, all of it**, also the C. Then put in the starting value.

An example: t y′ + 2y = 4t², for t > 0. Standard form: y′ + (2/t) y = 4t. The integral of 2/t is 2 ln t, so μ = $$e^{2\ln t}$$ = t². Now (t²y)′ = 4t³, so t²y = t⁴ + C, and

$$y = t^2 + \frac{C}{t^2}$$

The check: t y′ + 2y = 2t² − 2C/t² + 2t² + 2C/t² = 4t². It fits for every C.

### Step 5: One path, and a part that fades

Look at the solutions so far. y = t² + C/t². In lesson 15.1: y = t − 1 + $$Ce^{-t}$$. They always have the same shape:

$$\begin{aligned} y &= \text{one solution} \\ &\quad + C\cdot\text{the solution without } q \end{aligned}$$

You know this from lesson 12.6. The solutions of A**x** = **b** are one solution plus the null space. It is the same here, and for the same reason. If two paths obey the same linear equation, then their difference obeys the equation with q = 0. Books call the first part a **particular solution** and the second the **homogeneous solution**.

This is useful in two ways. First, for the long run you need only the one solution, if the other part fades. Second, you may *guess* the one solution. It mostly looks like q itself. For y′ + ay = q with a fixed a that is not 0, try

| if q is | try |
| --- | --- |
| a number | K |
| b + ct | K + Lt |
| $$e^{kt}$$, k ≠ −a | $$Ke^{kt}$$ |
| $$e^{-at}$$ | $$Kt\,e^{-at}$$ |
| cos ωt or sin ωt | K cos ωt + L sin ωt |

Put the guess in, and compare the terms. If q is a sum, take the sum of the guesses. The fourth line looks odd. Example 3 shows what happens if one does not know it.

Take spring as an example. From day 0 on, it gets 0.3 degrees warmer every day: A = 6 + 0.3t. Try T = K + Lt in 10T′ + T = 6 + 0.3t. It gives 10L + K + Lt, so L = 0.3 and K = 3. In the long run

$$T = 3 + 0.3\,t = A(t) - 3 = A(t - 10)$$

*The church is 3 degrees too cold, and that is the temperature from 10 days ago.* If something changes evenly, the time constant is the delay itself.

### Step 6: Waves come through smaller and later

Weather goes up and down. What does the church make of a wave cos ωt?

The quickest way is with the turning arrows of Stage 7. Let the outside be the arrow $$e^{i\omega t}$$. Its real part is the cosine. The inside is then an arrow that turns equally fast, T = $$Ge^{i\omega t}$$. Each derivative brings a factor iω, so τT′ + T = A becomes (iωτ + 1)G = 1, and

$$G = \frac{1}{1 + i\omega\tau}$$

This one complex number says everything. Its length is the factor by which the wave gets smaller. Its angle is −arctan ωτ. The minus says that the arrow inside turns *behind* the one outside, and an arrow with the speed ω needs the time angle/ω to make up for it. That is the delay.

$$\text{size} = \frac{1}{\sqrt{1 + \omega^2\tau^2}} \qquad \text{delay} = \frac{\arctan \omega\tau}{\omega}$$

{% include figure.html name="fl-wave" caption="Left: the number 1 + iωτ as an arrow. Its length divides the wave, its angle holds it back. Right: the wave outside and inside, for ωτ = 1.05." %}

What counts is only the product ωτ. For the church with τ = 10 days:

| wave | ωτ | size | delay |
| --- | --- | --- | --- |
| a day | 63 | 0.016 | 6 hours |
| 8 days | 7.9 | 0.13 | 1.8 days |
| a year | 0.17 | 0.99 | 9.9 days |

Between day and night it may differ by 12 degrees outside, 6 up and 6 down. Inside this is 6 · 0.016 = 0.1 degree up and down. Nobody feels it. But summer and winter come through almost whole. *The church is a sieve. It lets slow things pass and holds back fast ones.* In electronics this is called a **low-pass filter**, and it consists of one resistor and one capacitor. The equation is the same.

Look at the delays. For fast waves the delay is almost a quarter of a period, and it is never more, for the arrow 1 + iωτ then points almost straight up. For slow waves the delay is τ. This fits Step 5.

### Step 7: With the other sign, the present looks ahead

What if the y pushes itself? Then the sign is the other one:

$$y' = a\,y - q(t)$$

This is an account that earns interest and from which one pays. Now differences do not fade. They grow like $$e^{at}$$, and all paths flee from each other. Multiply by $$e^{-at}$$, and the law becomes ($$e^{-at}$$ y)′ = −$$e^{-at}$$ q. So the account, measured in the money of today, loses exactly what is paid. What is left of it in the far future should be 0: less would mean debts, more would mean money that nobody needs. So the account of today must be equal to all payments that are still to come, each measured in the money of today:

$$y(\text{today}) = \int_0^\infty e^{-as}\,q(\text{today} + s)\,ds$$

Here s is the time from today on. Compare this with Step 2. There, today was a weighted mean of the *past*. Here it is a weighted sum of the *future*: a payment in the far future counts little today, because the money for it has a long time to grow. It is the same formula, and only the sign of the time has turned round. Of all the paths this is the only one without a part that grows like $$e^{at}$$. (If the payments rise, it rises too, but with them and not with the interest.)

Example 2 lives in this world. In it one must be much more careful, because no mistake fades.

## Where the formula comes from

The trick in Step 3 fell from the sky. Here are two ways to come upon it yourself.

**First way: let the constant go.** Without q the equation y′ = −ay has the solution $$Ce^{-at}$$, and C is a constant. With q something comes in all the time. So let C no longer be constant. Try

$$y = C(t)\,e^{-at}$$

The product rule gives y′ = C′$$e^{-at}$$ − aC$$e^{-at}$$ = C′$$e^{-at}$$ − ay. Put this into y′ + ay = q. The two terms with a cancel each other, and what remains is

$$C' = e^{at}\,q(t)$$

So C(t) is the store of what has come in, measured with the fading rod. Euler had sketched this way and Lagrange made it famous, and it bears the strange name **variation of the constant**. It also works for equations of a higher order.

**Second way: ask for the factor.** We want a function μ such that μy′ + μpy is the derivative of μy. That derivative is μy′ + μ′y. So we need μ′ = pμ. This is again a differential equation, but one that separates: μ′/μ = p, so ln μ = ∫p dt. That is all.

From here to the memory of Step 2 it is one line. Take p = 1/τ and q = A/τ, let the start lie far back, and call s = t − u the time that has passed since the moment u:

$$\begin{aligned} T(t) &= e^{-t/\tau}\int_{-\infty}^t e^{u/\tau}\,\frac{A(u)}{\tau}\,du \\[4pt] &= \int_0^\infty \frac{e^{-s/\tau}}{\tau}\,A(t - s)\,ds \end{aligned}$$

And is there nothing else, no solution that we have missed? No. From the equation (μy)′ = μq it follows that μy is an integral of μq, and integrals differ only by a constant. *Every solution is in this formula.* Do not rely on this with other equations. For every C, y = 1/(C − t) solves y′ = y². But y = 0 solves it too, and no C gives it.

One warning about the places where p or q break down. For t y′ + 2y = 4t² the factor 2/t is infinite at t = 0. The solutions hold for t > 0 or for t < 0, and with C ≠ 0 none of them leads across.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Without the q the thing would fade like $$e^{-at}$$. So multiply by $$e^{at}$$, and the fading is gone. What is left is only adding up. And before you calculate, say in words what runs after what, and how late.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Sea water in the cistern

**Asked.** On a small island people live on rain water. A storm has thrown sea spray and waves over the roofs, and in the cistern of the guest house there are now 20 cubic metres with 5 grams of salt in each litre. The cistern holds 40. In the rainy season 2 cubic metres of rain come in per day, and they still bring 0.1 grams a litre from the salty roof. The house takes out 1 cubic metre a day. It is used for washing, for it cannot be drunk. Above about 1 gram a litre water tastes unpleasant. When is it good again?

**Plan.** Do not write a law for the concentration. *Count what is conserved*, and that is the salt. A gram a litre is a kilogram a cubic metre, so we count S in kilograms and the days in t. Then find the factor, because this equation does not have a fixed rate: the volume grows.

**Work.** *The volume.* 2 in, 1 out: V = 20 + t.

*The law of the salt.* What comes in is 2 · 0.1 = 0.2 kilograms a day. What goes out is 1 cubic metre with the concentration S/V. So

$$S' = 0.2 - \frac{S}{20 + t}$$

*Standard form.* S′ + S/(20 + t) = 0.2. The factor in front of S′ is 1.

*The factor.* The integral of 1/(20 + t) is ln(20 + t), and so μ = 20 + t.

*Multiply and integrate.*

$$\bigl((20 + t)\,S\bigr)' = 0.2\,(20 + t)$$

$$(20 + t)\,S = 0.1\,(20 + t)^2 + C$$

*The start.* At t = 0 there are 20 · 5 = 100 kilograms. So 20 · 100 = 40 + C, and C = 1960.

*Divide*, first by (20 + t) for S and once more for the concentration c = S/V:

$$c = 0.1 + \frac{1960}{(20 + t)^2}$$

After 20 days it is 0.1 + 1960/1600 = 1.33. The cistern is full now, and the water is still not good.

*A new law from day 20 on.* The volume stays 40. Two cubic metres come in per day, one is used, and one runs over. If all is well mixed, 2 of 40 cubic metres are exchanged each day, and the concentration runs after the rain with τ = 20 days:

$$c = 0.1 + 1.225\,e^{-(t-20)/20}$$

It is 1 when the exponential is 0.9/1.225 = 0.735, which is 20 · 0.308 = 6.2 days later. *So the water is good after 26 days.*

**Close.** Read the formula before you believe it. For large t only 0.1 would remain, and that is the rain. Fine. The old salt goes down with the *square* of the volume. Why the square? One factor comes from thinning, the other from the water that is taken out, for it carries salt away. If nobody used the water, all the salt would stay, and the full cistern would have 0.1 + 4.9 · 20/40 = 2.55. It would be full after 10 days already. From then on the rain would have to wash the salt out over the rim, and the water would be good only after 30 days and not after 26. *Using the bad water helps.*

This shows a better way. Let half of the water run off at the start. Then 10 cubic metres with 50 kilograms are left, and the same calculation gives c = 0.1 + 490/(10 + t)². It is good after 13.3 days, in half the time, and after 20 days it is 0.64. The advice sounds wrong to everybody who sits on an island without water. (And you must be sure of the rain.)

### Example 2: Your move. Rent for ever

A choir has a rehearsal room. The rent is 10,000 a year, and it rises by 2 per cent a year. The choir puts its savings into bonds that bring 4 per cent. The rent is taken from this account, and nothing else is paid in. Count money in thousands and time in years, and treat all as continuous.

- (a) Write the law for the account W. "10 is 4 per cent of 250. So with 250 we can live on the interest for ever." What is wrong with this?
- (b) Find one solution by a guess, and then all of them.
- (c) How much must there be at the start so that it lasts for ever? Get the same number once more with the integral of Step 7.
- (d) How long do 480, 400 and 300 last? What does the account with 400 look like after 40 years?
- (e) The interest falls to 3 per cent. How much is needed now?

<details class="check" markdown="1">
<summary>Part (a): the law</summary>

After t years the rent is 10$$e^{0.02t}$$. So

$$W' = 0.04\,W - 10\,e^{0.02t}$$

With W = 250 the slope is 10 − 10 = 0, but only on the first day. A year later the rent is higher, and the interest is still 10. Then the account shrinks, then there is less interest, and it goes down faster and faster. The sentence would be true for a rent that never rises.

</details>

<details class="check" markdown="1">
<summary>Part (b): all solutions</summary>

The input is like $$e^{0.02t}$$, so try W = K$$e^{0.02t}$$. The left side is 0.02K$$e^{0.02t}$$. The right side is (0.04K − 10)$$e^{0.02t}$$. So 0.02K = 10 and K = 500. To this belong the solutions without rent, C$$e^{0.04t}$$:

$$W = 500\,e^{0.02t} + C\,e^{0.04t}$$

At the start W₀ = 500 + C, so C = W₀ − 500.

</details>

<details class="check" markdown="1">
<summary>Part (c): for ever</summary>

The second part grows faster than the first. If C is negative, it wins some day, and the account is empty. If C is 0 or more, it never is. So **500 thousand** are needed.

With the integral, each future rent is counted back to today:

$$\begin{aligned} \int_0^\infty e^{-0.04s}\cdot10\,e^{0.02s}\,ds &= \int_0^\infty 10\,e^{-0.02s}\,ds \\[4pt] &= \frac{10}{0.02} = 500 \end{aligned}$$

It is the double of 250. Half of the money pays today's rent, and the other half pays for its rise.

</details>

<details class="check" markdown="1">
<summary>Part (d): how long it lasts</summary>

Empty means 500$$e^{0.02t}$$ = (500 − W₀)$$e^{0.04t}$$. Divide by $$e^{0.02t}$$:

$$\begin{aligned} e^{0.02t} &= \frac{500}{500 - W_0} \\[4pt] t &= 50\ln\frac{500}{500 - W_0} \end{aligned}$$

With 480 it is 50 ln 25 = 161 years. With 400 it is 50 ln 5 = 80 years, and with 300 it is 50 ln 2.5 = 46 years.

And the account with 400 after 40 years? It holds 500 · 2.2255 − 100 · 4.953 = 617. *It has grown for forty years.* The members of that time will say that all is well, and will perhaps lower the ticket prices. It keeps growing until year 46, and it is empty at year 80.

{% include figure.html name="fl-rent" caption="Five accounts with the same rent. Only from 500 on does the money last for ever. The one with 400 grows for 46 years before it falls." %}

</details>

<details class="check" markdown="1">
<summary>Part (e): less interest</summary>

Now K(0.03 − 0.02) = 10, so K = 1,000. One per cent less interest, and *twice* the money is needed. In the formula stands the difference of two rates, and both are guesses about the next fifty years. If the difference is small, the answer is worth little. No honest adviser gives this number without a range.

</details>

**Close.** In this example no mistake fades. Two accounts that differ by 1 at the start differ by $$e^{0.04\cdot50}$$ = 7.4 after 50 years. This is why one looks at such plans again every few years and corrects them. A plan that is corrected all the time has the sign of the church again, and it forgets its mistakes.

### Example 3: Off the usual path. The formula says nothing

**Asked.** On a field above a pond 40 kilograms of fertiliser lie in the soil. The rain washes a twentieth of the rest into the pond each day. In the pond plants use it up and the brook carries it away, also a twentieth a day. At the start the pond is clean. How much is in it at most, and when?

**The wrong turn.** After t days the field still has 40$$e^{-0.05t}$$, so it gives 2$$e^{-0.05t}$$ kilograms a day. The law of the pond is P′ = 2$$e^{-0.05t}$$ − 0.05P. A student had solved the same task before with another rate k for the pond, and takes the finished formula:

$$P = \frac{2}{k - 0.05}\left(e^{-0.05t} - e^{-kt}\right)$$

With k = 0.05 it says 2 · 0/0. The spreadsheet shows an error. So the student starts again with a guess, as in Step 5: P = K$$e^{-0.05t}$$. Put in, the left side P′ + 0.05P is 0, for every K. The right side is 2$$e^{-0.05t}$$. "So there is no solution. Such a pond is impossible."

**What went wrong.** The pond is not impossible. Only the guess is. The input fades at exactly the same rate as the pond itself, so K$$e^{-0.05t}$$ is already a solution *without* any input. It can carry nothing.

**How to notice.** Before you guess, write down the solution without input, here C$$e^{-0.05t}$$. If your guess has the same shape, it will fail. And a formula with a difference below the line, such as k − 0.05, always asks the question: what if both are equal?

**The right way.** The factor never fails. Multiply by $$e^{0.05t}$$:

$$\bigl(e^{0.05t}P\bigr)' = 2 \qquad\text{so}\qquad P = 2t\,e^{-0.05t}$$

Measured with the fading rod, the same amount comes in every day. The slope of P is 2(1 − 0.05t)$$e^{-0.05t}$$, and it is 0 at t = 20. *The top is on day 20, with 40/e = 14.7 kilograms.*

{% include figure.html name="fl-pond" caption="The pond for three rates k. At k = 0.05 nothing special happens. The curve lies between its neighbours." %}

**Close.** Nature knows no jump here. With k = 0.051 the old formula gives 14.6 kilograms on day 20, almost the same. The two exponentials become equal, their difference becomes 0, and the quotient goes to a derivative. That is where the factor t comes from, as in lesson 9.15. In practice two rates are never equal to the last digit. But if they are close, then the old formula subtracts two nearly equal numbers, and a computer loses its digits there. So use t$$e^{-at}$$ then as well. In lesson 15.4 the same factor t brings a wine glass to breaking.

## What people get wrong

- **The factor is taken before the standard form.** In t y′ + 2y = 4t² the factor is not $$e^{2t}$$. *How to notice:* after multiplying, differentiate μy. If it does not give back your left side, μ is wrong.
- **The constant is put on at the end.** People write y = t² + C and not t² + C/t². But C stands inside the bracket and is divided by μ as well. *How to notice:* put your solution in with C = 1. If it holds only for C = 0, the constant is in the wrong place.
- **The starting value goes into only one part.** One solves the part without input, fits C to y(0), and then adds the particular solution. Now the start is wrong. *How to notice:* put t = 0 into the finished formula.
- **"At noon it is warmest outside, so it is warmest inside at noon."** What follows comes late. It turns only where the curves cross. *How to notice:* in a table of two measured series, compare the days of the highest values. If one of them is late at every top and at every bottom, it is probably the follower.
- **Smoothing without counting the delay.** A smoothed curve looks calm and trustworthy. But it shows the state from τ ago. *How to notice:* ask of every smoothed number how old it is. For a mean over the last n days the answer is about n/2, for the fading memory it is τ.
- **"The account grows, so all is well."** With the sign of Step 7 the present state says little. *How to notice:* look at the sign in front of y. If it is positive on the right side, the future decides, and you must calculate to the end.
- **Trusting a guess near the same rate.** See Example 3. *How to notice:* a coefficient that becomes very large, with two large terms that nearly cancel.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Bring each equation into standard form and give the factor μ, if there is one. Take t > 0. Two of the five are traps.

- (a) y′ = 3y + t
- (b) t y′ − y = t³
- (c) y′ + y cos t = 1
- (d) y′ + y² = t
- (e) (1 + t²) y′ + 2t y = 1

<details class="check" markdown="1">
<summary>Solution</summary>

(a) y′ − 3y = t. The factor in front of y is −3, with its sign. So μ = $$e^{-3t}$$.

(b) Divide by t: y′ − y/t = t². The integral of −1/t is −ln t, so μ = $$e^{-\ln t}$$ = 1/t.

(c) It is in standard form. The integral of cos t is sin t, so μ = $$e^{\sin t}$$.

(d) First trap. Because of y² it is not linear, and no factor μ(t) helps.

(e) Second trap. Divided by 1 + t², one gets p = 2t/(1 + t²) with the integral ln(1 + t²), and μ = 1 + t². So you divide by 1 + t² and then multiply by it again. *The left side was a product rule from the start:* it is ((1 + t²) y)′. Then (1 + t²) y = t + C.

**Check.** Differentiate μy in (b): (y/t)′ = y′/t − y/t². And the standard form times 1/t is y′/t − y/t². It fits.

**Answer:** (a) $$e^{-3t}$$. (b) 1/t. (c) $$e^{\sin t}$$. (d) None, it is not linear. (e) 1 + t², but nothing has to be done.

</details>

**2.** Solve with the factor.

- (a) y′ + 2y = 6, y(0) = 0
- (b) y′ + y = $$e^{-t}$$, y(0) = 2
- (c) t y′ − y = t³, y(1) = 1
- (d) y′ + 2t y = 2t, y(0) = 3

<details class="check" markdown="1">
<summary>Solution</summary>

(a) μ = $$e^{2t}$$. Then ($$e^{2t}$$ y)′ = 6$$e^{2t}$$, so $$e^{2t}$$ y = 3$$e^{2t}$$ + C. From y(0) = 0 comes C = −3. So y = 3 − 3$$e^{-2t}$$.

(b) μ = $$e^{t}$$. Then ($$e^{t}$$ y)′ = 1, so $$e^{t}$$ y = t + C with C = 2. So y = (t + 2)$$e^{-t}$$. This is the case of equal rates of Example 3, and the factor did not even notice.

(c) From problem 1(b): μ = 1/t, and (y/t)′ = t²/t = t. So y/t = t²/2 + C. At t = 1 it says 1 = 1/2 + C, so C = 1/2. So y = t³/2 + t/2.

(d) μ = $$e^{t^2}$$. Then ($$e^{t^2}$$ y)′ = 2t$$e^{t^2}$$, and the integral of the right side is $$e^{t^2}$$ + C. With y(0) = 3 it is C = 2. So y = 1 + 2$$e^{-t^2}$$.

**Check.** (c): t y′ = 3t³/2 + t/2. Subtract y = t³/2 + t/2, and t³ is left. (d): y′ = −4t$$e^{-t^2}$$ and 2t y = 2t + 4t$$e^{-t^2}$$. The sum is 2t.

**Answer:** (a) 3 − 3$$e^{-2t}$$. (b) (t + 2)$$e^{-t}$$. (c) t³/2 + t/2. (d) 1 + 2$$e^{-t^2}$$.

</details>

**3.** For y′ + 3y = q(t), find the solution that remains in the long run by a guess.

- (a) q = 6t + 5
- (b) q = 10$$e^{2t}$$
- (c) q = 10 cos t
- (d) q = 6t + 5 + 10 cos t
- (e) For which q would the guess of the same shape fail?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Try K + Lt. Put in: L + 3K + 3Lt = 6t + 5. So 3L = 6, L = 2, and 3K = 5 − 2, K = 1. The solution is 2t + 1.

(b) Try K$$e^{2t}$$: 2K + 3K = 10, K = 2. The solution is 2$$e^{2t}$$.

(c) Try K cos t + L sin t. The derivative is −K sin t + L cos t. The cosines say L + 3K = 10. The sines say −K + 3L = 0. So K = 3L, 10L = 10, L = 1 and K = 3. The solution is 3 cos t + sin t.

(d) The equation is linear, so the answers add: 2t + 1 + 3 cos t + sin t.

(e) For q = $$e^{-3t}$$ (and its multiples), because $$e^{-3t}$$ solves the equation with q = 0.

**Check.** (c) with Step 6: here τ = 1/3 and ω = 1. In front of the cosine stands 10/3 for a follower. The size is (10/3)/√(1 + 1/9) = √10 = 3.162. And 3 cos t + sin t has the amplitude √(9 + 1) = 3.162.

**Answer:** (a) 2t + 1. (b) 2$$e^{2t}$$. (c) 3 cos t + sin t. (d) The sum of (a) and (c). (e) For multiples of $$e^{-3t}$$.

</details>

**4.** The church again, τ = 10 days. It was 2 °C inside and outside for a long time.

- (a) Now ten days at 12 °C follow. How warm is it inside after them? Calculate it once with the fading distance and once with the weights.
- (b) Then come two days at −8 °C. And now?
- (c) What counts more for today's temperature: that it was 5 degrees warmer than usual yesterday, or that it was 12 degrees warmer than usual on the day a week before yesterday?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The distance to 12 was 10 at the start, and after one time constant 10 · 0.368 = 3.68 is left. So it is 12 − 3.68 = 8.3. With the weights: the last ten days have 63.2 per cent, and all before them 36.8. That gives 0.632 · 12 + 0.368 · 2 = 8.3.

(b) The distance to −8 is 16.32. After two days $$e^{-0.2}$$ = 0.819 of it is left, which is 13.36. So it is 13.36 − 8 = 5.4.

(c) Yesterday has some weight w. The day a week before has w · $$e^{-0.7}$$ = 0.497w. So compare 5w with 12 · 0.497w = 5.96w. The older day counts more.

**Check.** In (b) the law gives the slope at the beginning: (−8 − 8.32)/10 = −1.63 degrees a day. Two days at this slope would bring it to 5.1. The true value is a little higher, for the slope gets weaker.

**Answer:** (a) 8.3 °C. (b) 5.4 °C. (c) The warm day a week earlier.

</details>

**5.** True or false? A follower obeys T′ = (A(t) − T)/τ.

- (a) If A jumps to a new value and stays there, T reaches it after the time τ.
- (b) At a highest point of T, the values of A and T are equal.
- (c) If A and the starting value are both doubled, T is doubled at all times.
- (d) If τ is doubled, every wave comes twice as late.
- (e) Two followers with the same τ and the same A, but different starting values, end up equal.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. After τ it has made 63 per cent of the way, after 3τ 95 per cent, and it never arrives exactly.

(b) True, if the top lies inside and A has no jump there. At a top T′ = 0, and the law says A = T.

(c) True. The equation is linear. Put 2A and 2T in, and both sides double.

(d) False. For slow waves, yes. But for fast waves the delay is already almost a quarter of a period and cannot get much bigger. There, the wave becomes half as large instead.

(e) True in every practical sense. Their difference fades like $$e^{-t/\tau}$$. After 5τ it is 0.7 per cent of what it was. It never becomes exactly 0, for paths do not meet.

**Check.** For (d) take ωτ = 10 and then 20. The delays are 1.471/ω and 1.521/ω, almost the same. The sizes are 0.0995 and 0.0499.

**Answer:** (a) False. (b) True. (c) True. (d) False. (e) True, up to a difference that fades.

</details>

### In the wild

**6.** *The calm curve.* A dashboard shows how long a website takes to answer. The raw numbers jump, so the program shows a smoothed value. Each second it takes 0.9 times the old smoothed value plus 0.1 times the new measurement.

- (a) What is the time constant of this follower?
- (b) For hours the site answered in 100 milliseconds. Suddenly it takes 600. The alarm goes off when the smoothed value reaches 500. After how many seconds?
- (c) On another day the site gets slower by 5 milliseconds every second. By how much is the shown value behind?
- (d) The single measurements scatter with σ = 30, independently of each other. How much does the smoothed value scatter?
- (e) Somebody proposes 0.5 and 0.5. What does one win, and what does one lose?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "A share of the old plus a share of the new" is the church in steps of one second.

(a) In each second the distance to the new value is multiplied by 0.9. So $$e^{-1/\tau}$$ = 0.9 and τ = −1/ln 0.9 = 9.5 seconds.

(b) The distance to 600 is 500 · 0.9ⁿ. The value reaches 500 when this is 100, so 0.9ⁿ = 0.2, and n = ln 0.2/ln 0.9 = 15.3. The alarm comes in second 16.

(c) In the long run the shown value also rises by 5 each second, and it is behind by a fixed distance d. After a new measurement the distance is 0.9 · (d + 5), and this must be d again. So 0.1d = 4.5 and d = 45 milliseconds. (The continuous law says rate times τ = 47. With steps it is a little less.)

(d) The smoothed value is a weighted sum with the weights 0.1, 0.1 · 0.9, 0.1 · 0.9², and so on. Variances add with the squares of the weights (lesson 14.5): 0.01 · (1 + 0.81 + 0.81² + …) = 0.01/0.19 = 0.0526. The root is 0.229. The scatter is 30 · 0.229 = 6.9 milliseconds.

(e) Now 0.5ⁿ = 0.2, so n = 2.3, and the alarm comes in second 3. The scatter is 30 · √(0.25/0.75) = 17 milliseconds. One is five times as fast and two and a half times as restless.

**Check.** The two wishes are against each other for every choice. Speed asks for a short memory, calm for a long one. Whoever sells you a smoothing without delay has looked into the future, or has only shown you old data.

**Answer:** (a) 9.5 s. (b) In second 16. (c) 45 ms. (d) About 6.9 ms. (e) Alarm in second 3, scatter 17 ms.

</details>

**7.** *Heating by the clock.* A holiday cottage has a stove that a time switch turns on for 8 hours a day and off for 16. Outside it is 0 °C all the time. With the stove always on, the cottage would become 60 °C warm. Its time constant is 40 hours. The guests come after weeks of this.

- (a) Each day is now like the one before. What is the highest and what is the lowest temperature?
- (b) What is the mean over the day? Guess before you calculate.
- (c) A guest says: "Let the switch run from noon to 8 in the evening, then I have it warmest at noon." Is that right?
- (d) Instead, the stove could burn all day at a third of its power. Does this need more wood?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The input jumps between two levels, 60 and 0. In each part the distance to the level fades. What is new is that the end of the day must be equal to its beginning.

(a) Call the lowest value L, at the moment of switching on. After 8 hours the distance to 60 is (60 − L)$$e^{-0.2}$$, so the highest value is H = 60 − (60 − L) · 0.8187. After 16 more hours L = H$$e^{-0.4}$$ = 0.6703H. Put it in:

$$H = 60\cdot0.1813 + 0.8187\cdot0.6703\,H$$

$$H = \frac{10.88}{1 - 0.5488} = 24.1$$

And L = 0.6703 · 24.1 = 16.2.

{% include figure.html name="fl-cottage" caption="Three days with the time switch. The marks below show when the stove burns. The dashed line is the mean." %}

(b) The input is 60 for a third of the time, so its mean is 20. The mean inside is **exactly 20** as well. Problem 11 proves it for every follower.

(c) No. It is *coldest* at noon and warmest at 8 in the evening. The temperature rises as long as the stove burns.

(d) Both ways use the same wood, and both have the mean 20. This is no accident: what the walls lose depends on the mean difference to the outside. You save wood only if the mean goes down.

**Check.** The curves are bent, so (24.1 + 16.2)/2 = 20.15 is not exactly the mean, only nearly.

**Answer:** (a) 24.1 and 16.2 °C. (b) 20 °C. (c) No, warmest at 8 in the evening. (d) No, the same.

</details>

**8.** *A track in the bog.* A bog grows by half a millimetre of peat a year. But the peat that is there rots slowly, one ten-thousandth of it a year. At 1 metre below the surface people find a wooden track.

- (a) Write the law for the thickness h of the peat that has grown since some year. How thick can a bog become?
- (b) How thick is the layer after 5,000 years? How old would one think it is if one forgot the rotting?
- (c) How old is the track?
- (d) Somewhere the peat is 4 metres deep, and radiocarbon says that the bottom is 9,000 years old. What do you conclude?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A fixed gain and a loss in proportion to what is there: a follower with a fixed level.

(a) In metres and years, h′ = 0.0005 − h/10,000. The level is where the slope is 0, at h = 5 metres, and τ = 10,000 years. Then h = 5(1 − $$e^{-t/10000}$$). A bog of this kind never gets thicker than 5 metres. In the long run it rots as fast as it grows.

(b) After 5,000 years it is 5 · (1 − 0.6065) = 1.97 metres. At 0.5 millimetres a year one would say 3,900 years.

(c) The metre above the track began to grow when the track was laid. It obeys the same law, whatever lies below. So 5(1 − $$e^{-t/10000}$$) = 1, and $$e^{-t/10000}$$ = 0.8, and t = 10,000 · 0.2231 = 2,230 years. Without the rotting one would say 2,000.

(d) By this law, 4 metres need 10,000 · ln 5 = 16,000 years. In 9,000 years only 2.97 metres would have grown. So there the bog grew faster or rotted more slowly. The law may be right and its two numbers wrong for this place. They were taken from another bog, or from today, and nine thousand years had other weather.

**Check.** For small t the loss does not matter yet, and the wrong age is nearly right: 2,000 against 2,230. The deeper, the worse: at 4 metres it is 8,000 against 16,000.

**Answer:** (a) h′ = 0.0005 − h/10,000, at most 5 m. (b) 1.97 m, one would say 3,900 years. (c) About 2,230 years. (d) The numbers of the law do not hold there.

</details>

**9.** *The warm wall.* In a vineyard the air goes up and down by 8 degrees in the course of the day, like a cosine, with its top at 15:00. A stone wall behind the vines follows it with τ = 6 hours.

- (a) By how much does the temperature of the wall go up and down, and when is it warmest?
- (b) Another wall goes up and down by 4 degrees. How large is its τ? And when must it be warmest, if it is a follower of this kind?
- (c) A thermometer in the ground is warmest at 1:00 at night. Can that be such a follower?
- (d) How do the walls follow the seasons?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A wave comes in, so the number 1 + iωτ of Step 6 answers all the questions. Here ω = 2π/24 = 0.2618 per hour.

(a) ωτ = 1.571. The size is 1/√(1 + 2.468) = 0.537, so it is 8 · 0.537 = 4.3 degrees up and down. The delay is arctan(1.571)/0.2618 = 1.0039/0.2618 = 3.8 hours. The wall is warmest at about 18:50. This is why people plant vines in front of a wall: it warms them in the evening.

(b) Half the size means √(1 + ω²τ²) = 2, so ωτ = √3 and τ = 1.732/0.2618 = 6.6 hours. The angle with the tangent √3 is 60 degrees, a sixth of a turn. So the delay is exactly 4 hours, and it is warmest at 19:00.

(c) From 15:00 to 1:00 it is 10 hours. A follower of this kind can be late by at most a quarter of a period, 6 hours. So it is not one. In the ground the warmth goes from layer to layer, and each layer follows the one above it. The delays add up.

(d) A year has 8,766 hours, so ωτ = 2π · 6/8766 = 0.0043. The size is 1.00, and the delay is 6 hours. The seasons come through whole.

**Check.** In (b) you have measured one number, the size, and it told you a second one, the time. If the clock says something else, the model is wrong. *That is a real test, and it costs one look at the clock.*

**Answer:** (a) 4.3 degrees, warmest at about 18:50. (b) τ = 6.6 h, warmest at 19:00. (c) No, it is more than 6 hours late. (d) Whole, and 6 hours late.

</details>

**10.** *Holding a place in the wind.* A small survey boat should stay at one point. Gusts push it about at random. Without its motor, the variance of its place grows by s² = 0.02 square metres every second. The motor brings it back: in each second it takes away the share 1/τ of the distance, with τ = 4 seconds.

- (a) In a short time dt the motor multiplies the distance by 1 − dt/τ, and the gusts add something independent with the variance s² dt. Write down the law of the variance V.
- (b) How far away is the boat typically (σ) after a long time?
- (c) It starts exactly at its point. When has V reached 90 per cent of its final value?
- (d) How far away would it typically be after a minute without a motor?
- (e) A stronger motor halves τ. What does it bring?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Something pushes apart, and something pulls back. The variance is a follower with a fixed level.

(a) A distance multiplied by 1 − dt/τ has a variance multiplied by (1 − dt/τ)², and that is 1 − 2dt/τ up to dt². Independent variances add. So the change is

$$V' = s^2 - \frac{2V}{\tau}$$

(b) At the level, V = s²τ/2 = 0.02 · 4/2 = 0.04, so σ = 0.2 metres.

(c) The rate is 2/τ, so the variance runs with the time constant τ/2 = 2 seconds. 90 per cent need 2 · ln 10 = 4.6 seconds.

(d) Without the pull V = s²t = 0.02 · 60 = 1.2, and σ = 1.1 metres. It grows like √t and has no level.

(e) V is halved, but σ only goes down by √2, to 0.14 metres. To halve the distance one needs a quarter of τ. And a very strong motor will also react to every mistake of the position sensor, which this law leaves out.

**Check.** The units: s² is in square metres per second, times seconds gives square metres.

**Answer:** (a) V′ = s² − 2V/τ. (b) 0.2 m. (c) After 4.6 s. (d) 1.1 m. (e) σ = 0.14 m.

</details>

*A word on this last problem.* You have met the same balance in lesson 14.14, in steps: from one generation to the next the heights are pulled towards the mean, and new scatter comes in. There the level was where both are equal, as here.

### Stretch

**11.** *The mean stays.* A follower obeys τT′ = A(t) − T.

- (a) Integrate this equation from 0 to P. What does it say about the area between the two curves?
- (b) Show: if T stays between two fixed bounds for ever, then T and A have the same mean in the long run.
- (c) The outside jumps by 10 degrees and stays there. How large is the whole area between the curves, if τ = 10 days?
- (d) A is the same every day. Why is the mean of T over one day exactly the mean of A, once all days are alike?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the left stands τ times the integral of T′, and this is τ(T(P) − T(0)):

$$\int_0^P (A - T)\,dt = \tau\,\bigl(T(P) - T(0)\bigr)$$

The area between the curves is τ times what the follower has gained. The form of A does not matter at all.

(b) Divide by P. On the left stands the mean of A minus the mean of T. On the right stands τ(T(P) − T(0))/P. If T stays between two bounds that are D apart, this is at most τD/P, and it goes to 0.

(c) The follower gains 10 degrees in the end. The area is 10 · 10 = 100, in degrees times days. Directly: the integral of 10$$e^{-t/10}$$ from 0 to ∞ is 100.

(d) Once all days are alike, T(P) = T(0) for P = one day. The right side is exactly 0.

**Check.** The cottage of problem 7: over a day the input has the mean 20. In the 8 hours of heating, T gains 7.95 degrees, so the area there is 40 · 7.95 = 318. The mean of T in these hours is then 60 − 318/8 = 20.25. In the other 16 hours the area is −318, the input is 0, and the mean of T is 318/16 = 19.875. Together (8 · 20.25 + 16 · 19.875)/24 = 20.

**Answer:** (a) It is τ(T(P) − T(0)). (b) The difference of the means is at most τD/P. (c) 100 degree-days. (d) Because T(P) = T(0).

</details>

**12.** *A linear equation in disguise.* In lesson 10.15 a quantity grew up to a limit K. Now the limit itself goes up and down with the season:

$$\begin{aligned} y' &= y\left(1 - \frac{y}{K(t)}\right) \\[4pt] \frac{1}{K(t)} &= 1 + \tfrac12\cos t \end{aligned}$$

- (a) It is not linear. Put u = 1/y, and find the equation for u.
- (b) Say in words what follows what.
- (c) Find the u that remains in the long run.
- (d) Between which values does y move? Between which values does K move?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) u′ = −y′/y² = −(1/y)(1 − y/K) = −1/y + 1/K. So

$$u' = -u + \frac{1}{K(t)}$$

It is linear.

(b) 1/y is a follower of 1/K, with the time constant 1.

(c) The number 1 comes through as it is. The wave ½ cos t has ω = 1 and τ = 1, so its size is multiplied by 1/√2, and it is late by the angle π/4:

$$u = 1 + \frac{\sqrt2}{4}\cos\left(t - \frac{\pi}{4}\right)$$

(d) √2/4 = 0.3536. So u moves between 0.6464 and 1.3536, and y between 1/1.3536 = 0.739 and 1/0.6464 = 1.547. The limit K moves between 1/1.5 = 0.667 and 1/0.5 = 2. *The quantity never gets as high as the limit in its best time*, and it comes late.

**Check.** Put u into the law at t = π/4. There cos(0) = 1 and u′ = 0. The right side is −1.3536 + 1 + ½ · 0.7071 = 0. It fits.

**Answer:** (a) u′ = −u + 1/K. (b) 1/y follows 1/K with time constant 1. (c) 1 + (√2/4) cos(t − π/4). (d) y between 0.739 and 1.547, K between 0.667 and 2.

</details>

The trick works for every y′ = p(t)y + q(t)yⁿ, with u = 1/yⁿ⁻¹. (For n = 1 the equation is linear already.) Jakob Bernoulli asked for it in 1695, and the equation bears the name of the family.

**13.** *Only one start is good.* Consider y′ = y − 1/(1 + t) for t ≥ 0.

- (a) Use the factor to write down y(t) for a start y₀.
- (b) Exactly one start gives a path that stays bounded. Give it as an integral.
- (c) The value of this integral is 0.596347. Somebody types 0.5963. When is the path wrong by 1?
- (d) Find a way to calculate the good path that does not suffer from this. (Hint: what happens if the time runs backwards?)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) μ = $$e^{-t}$$, so ($$e^{-t}$$ y)′ = −$$e^{-t}$$/(1 + t), and

$$y = e^{t}\left(y_0 - \int_0^t \frac{e^{-s}}{1 + s}\,ds\right)$$

(b) The factor $$e^{t}$$ grows without end. So the bracket must go to 0:

$$y_0 = \int_0^\infty \frac{e^{-s}}{1 + s}\,ds$$

Then the bracket is the rest of the integral from t on, and y = $$\int_0^\infty e^{-v}/(1 + t + v)\,dv$$. This is smaller than 1/(1 + t), so it is bounded and even goes to 0. For every other start the bracket goes to a number that is not 0, and y runs away.

(c) The start is wrong by 0.000047. The error grows like $$e^{t}$$. It is 1 when $$e^{t}$$ = 1/0.000047 = 21,300, so at t = ln 21,300 = 10. *Four correct digits last for ten units of time.* With twelve digits it would be about 28.

(d) Backwards, the same error *shrinks* by $$e^{t}$$. Start far out, at t = 20, with a crude guess, say y = 0. The true value there is below 1/21, so the guess is wrong by less than 0.05. Now go back to 0. The error becomes less than 0.05 · $$e^{-20}$$ = 0.0000000001. *One gets the right start by not knowing the end.*

**Check.** The bounds: 1/(1 + s) lies below 1, so y₀ is less than the integral of $$e^{-s}$$, which is 1. And 1/(1 + s) is bent upwards, so by Jensen (lesson 9.10) the weighted mean is at least 1/(1 + 1) = 0.5. The value 0.596 lies between.

**Answer:** (a) See above. (b) The integral of $$e^{-s}$$/(1 + s) from 0 to ∞. (c) At about t = 10. (d) Start at a late time with any guess, and go backwards.

</details>

## In a paper

Arun Raghavan, Yixin Luo, Anuj Chandawalla, Marios Papaefthymiou, Kevin P. Pipe, Thomas F. Wenisch and Milo M. K. Martin, "Computational Sprinting", 18th Symposium on High Performance Computer Architecture (HPCA), 2012. The question is how fast a phone may be for one second. The answer is about heat, and it is the equation of the church.

**The task.** The chip of a phone has many computing cores, but it may only run one of them for long. With all sixteen it would get too hot, for a phone has no fan. Yet most of the time a phone waits for a finger. When it is asked, it should answer at once. So the authors ask:

> What would a system look like if designed to provide responsiveness during bursts rather than with a … focus on sustained performance?

**The idea.** The heat does not have to leave the phone during the burst. It only has to be *stored*, and it can leave later. A sprinter does the same with breath. The paper speaks of the *TDP*, the power that the phone can give off for ever. Here it is 1 watt. The sprint takes 16 cores with 1 watt each, about 1 second long.

**Count along.** The first design in the paper is a block of copper on the chip:

> … copper has a volumetric heat capacity of 3.45 J/cm³K, so absorbing 16 joules with a 7.2 mm thick block of copper … over a 64 mm² die will result in a temperature rise of 10° C.

The block has 0.72 · 0.64 = 0.461 cubic centimetres (about 4 grams), and it needs 3.45 · 0.461 = 1.59 joules for each degree. This is its heat capacity C. Sixteen joules give 16/1.59 = 10.1 degrees. It fits.

Now the law. Let T be the temperature above that of the room. The heat 1.59 T changes by what comes in, the power P, and by what goes out, T/R:

$$1.59\,T' = P - \frac{T}{R}$$

What is R, the resistance on the way out? The paper allows 70 °C, and we take a room of 25 °C. With 1 watt for ever the chip may just reach this limit, 45 degrees above the room. So R = 45 degrees per watt. Multiply the law by R:

$$71.5\,T' = 45P - T$$

*A follower with τ = 1.59 · 45 = 71.5 seconds.* With 1 watt it runs after 45, with 16 watts after 720.

**Work it.** Use this copper block.

- (a) The phone is as cold as the room, and all sixteen cores start. How long until the limit?
- (b) The phone has been working with one core for a long time. How long can it sprint now?
- (c) After a sprint up to the limit all is switched off. How warm is it after one and after three time constants?
- (d) How much can one compute in a day at most, with sprints or without?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The distance to 720 fades: 720 − 720$$e^{-t/71.5}$$ = 45. So $$e^{-t/71.5}$$ = 675/720 = 15/16, and t = 71.5 · ln(16/15) = 71.5 · 0.0645 = 4.6 seconds. In this short time almost nothing leaves the phone. Without any loss it would be 45 · 1.59/16 = 4.5 seconds.

(b) Not at all. It is at the limit already. The store is full before the sprint begins.

(c) After one time constant, 45 · 0.368 = 16.6 degrees above the room. After three, 45 · 0.0498 = 2.2.

(d) By problem 11, the mean of T is 45 times the mean of P, up to a small term at the ends. T never goes above 45, so the mean power is at most 1 watt. In a day it is 86,400 joules and at most 45 · 1.59 = 72 more that are still stored in the evening. That is less than a tenth of a per cent. *With sprints one gets practically no more done in the day.* Only the waiting changes.

{% include figure.html name="fl-sprint" caption="A sprint with the copper block. It takes 4.6 seconds to fill the store and minutes to empty it. The height is in degrees above the room." %}

</details>

**What came out.** The authors say the same as (b) and (d). They name as the first drawback of copper that after a long time with one core "the metal temperature will already be elevated, limiting the potential headroom available for sprinting". And: "Sprinting improves responsiveness; it does not, however, improve sustained performance." So in place of copper they take a wax that melts at 60 °C. While it melts, its temperature stays the same, and it takes in heat all the time. A piece of 150 milligrams takes in about as much as those 4 grams of copper do over 10 degrees. In their simulation the plateau lasts 0.95 seconds, and the whole sprint "a little over 1s".

For the pause they give a rule for the head: multiply the length of the sprint by the ratio of the two powers. One second at 16 watts needs a pause of about 16 seconds.

**Read closely.** Three things.

*First*, the wax. "150 milligrams of PCM", with 100 joules a gram, "can absorb approximately 16 J". But 0.15 · 100 is 15. (PCM is phase change material, the wax.) So the wax alone does not carry a sprint of one second. The simulation agrees: the plateau ends after 0.95 seconds. The rest of the second comes from warming the chip and the wax, up to 60 °C and then from there to 70. *An "approximately" that rounds upwards in favour of the design deserves a look.* Here it does no harm.

*Second*, the rule of the 16 seconds. It says that after the sprint the store empties with 1 watt. But the wax sits at 60 °C and not at 70. It is 35 degrees above the room and not 45, so it gives off only 35/45 = 0.78 watts. For its 15 joules it needs 15/0.78 = 19 seconds until it is solid again. In their own Figure 4(b), read with a ruler, the plateau ends at about 20 seconds. And after the plateau comes a tail, the fading of an exponential. The text says "close to ambient after about 24s". So the 16 seconds are short by a fifth to a third. A phone that sprints again after 16 seconds finds some of its wax still liquid.

*Third*, a sentence that cannot be true together with this figure. The melting point is chosen, they write, such that the wax "melts during sprints but not during sustained single-core operation". A single core gives 1 watt for ever. For the wax to stay below 60 °C, the way out must have a resistance of at most 35 degrees per watt. But then it would give off a full watt while it freezes, and the plateau would end after 15 seconds. The figure shows about 20. With the resistance of the figure, one core for a long time would warm the wax to about 70 °C. *It would melt without any sprint.* The authors see the danger, for in the same sentence they say that the power of the single core "must be selected" so that this does not happen. For a room of 25 °C and the resistance of the figure that would be 0.78 watts, and not 1.

**Four things for a reader.**

1. If something is "allowed for a short time", ask where the surplus is stored, how large the store is, and how fast it empties.
2. A follower has the same long-run mean as its input. No clever pattern of sprinting and resting changes a mean.
3. A rule for the head has a hidden assumption about a level. Look for the height at which the thing really sits.
4. When a text gives two demands on one number, calculate the number from both.

## In code

Optional. Nothing later depends on it.

If the outside is constant during one step, then the step of a follower is known exactly: the distance is multiplied by $$e^{-h/\tau}$$. The function `follower` does this, and `memory` calculates the same day with the weights of the past.

```python
import math


def follower(outside, tau, start, h=1.0):
    """The follower at the end of each step. Exact for constant steps."""
    keep = math.exp(-h / tau)
    values = [start]
    for a in outside:
        values.append(a + (values[-1] - a) * keep)
    return values


def memory(outside, tau, before, h=1.0):
    """Today's value as a weighted mean. 'before' is the time before."""
    total, left = 0.0, 1.0
    for a in reversed(outside):
        weight = left * (1 - math.exp(-h / tau))
        total += weight * a
        left -= weight
    return total + left * before


def rent(start, interest=0.04, rise=0.02, first=10.0):
    """Years until the account is empty (None after 300 years)."""
    money, day = start, 1 / 365
    for k in range(300 * 365):
        pay = first * math.exp(rise * k * day)
        money = money * math.exp(interest * day) - pay * day
        if money < 0:
            return round(k * day, 1)
    return None


if __name__ == "__main__":
    # From 1 March: means of the day outside.
    days = [6] * 14 + [14] * 5 + [5] * 9 + [12] * 8 + [17] * 25
    church = follower(days, 10, 6)
    print("day  outside  inside")
    for d in (14, 19, 28, 36, 41, 46, 61):
        print(f"{d:3}  {days[d - 1]:7}  {church[d]:6.1f}")
    print("with the weights, day 61:", f"{memory(days, 10, 6):.1f}")
    print("above 11.6 from day",
          next(d for d in range(1, 62)
               if all(v > 11.6 for v in church[d:])))

    print("rent: start (thousands), empty after (years)")
    for start in (300, 400, 480, 501):
        print(f"  {start}  {rent(start)}")
```

It prints:

```text
day  outside  inside
 14        6     6.0
 19       14     9.1
 28        5     6.7
 36       12     9.6
 41       17    12.5
 46       17    14.3
 61       17    16.4
with the weights, day 61: 16.4
above 11.6 from day 40
rent: start (thousands), empty after (years)
  300  45.8
  400  80.5
  480  161.0
  501  None
```

Both ways give the same church. Day 40 is the 9th of April, and from then on the doors may stay open. The five warm days in the middle of March were a false friend: outside it was 14 degrees, and inside only 9. The last lines are Example 2 with one payment a day, and the accounts are empty in the years that the formula gave.

**Your turn.** Let the phone of the paper run in rounds: 16 watts until the limit is reached, then a pause until it is only 10 degrees above the room, and so on for an hour. Count the sprints, the seconds of sprinting and the mean power. Then change the 10 to 40 and to 1.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def rounds(low, limit=45.0, tau=71.5, hour=3600, h=0.01):
    """Sprint at 16 W up to the limit, rest until 'low', and repeat."""
    keep = math.exp(-h / tau)
    warm, running = 0.0, True
    sprints, busy = 1, 0
    for _ in range(int(hour / h)):
        level = 16 * limit if running else 0.0
        warm = level + (warm - level) * keep
        busy += running
        if running and warm >= limit:
            running = False
        elif not running and warm <= low:
            running = True
            sprints += 1
    seconds = busy * h
    return sprints, seconds / sprints, 16 * seconds / hour


print("rest until  sprints  seconds each  mean power (W)")
for low in (40, 10, 1):
    number, each, power = rounds(low)
    print(f"{low:10}  {number:7}  {each:12.2f}  {power:14.2f}")
```

It prints:

```text
rest until  sprints  seconds each  mean power (W)
        40      401          0.54            0.96
        10       33          3.65            0.54
         1       14          4.34            0.27
```

Whoever rests until the phone is almost cold gets the longest sprints and only a quarter of the work. Whoever rests briefly gets nearly the full watt, but in slices of half a second. No row reaches more than 1. The mean power is the mean temperature divided by 45, as in problem 11, and a pattern that keeps the phone warm does the most.

</details>
