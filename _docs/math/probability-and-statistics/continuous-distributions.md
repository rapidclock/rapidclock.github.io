---
title: "Continuous Distributions"
description: "On night duty in a pharmacy a customer comes every half hour on the average. How likely is it that the next one comes at exactly 23:17? The answer is 0, for that moment and for every other, and yet somebody comes. You learn to calculate with chances that are spread over a line like butter on bread: per minute, per gram, per metre. An area takes the place of a sum. You meet the three curves that everybody uses, find out which of them has no memory, and why a repair that has already taken long will take longer still. In the paper 100,000 hard disks show what a lifetime of a million hours means."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/probability-and-statistics/variance-and-covariance/
  - /math/integral-calculus/improper-integrals/
next:
  - /math/probability-and-statistics/several-random-variables/
---

## The problem

You are alone on night duty in a pharmacy. After ten in the evening a customer rings the bell every 30 minutes on the average, some sooner after the last one, some later. Your soup is on the stove. It takes 20 minutes to eat it in peace.

**How likely is it that nobody rings in the next 20 minutes?**

From the [lesson on random variables](/math/probability-and-statistics/random-variables-and-their-distributions/) you know how to begin: write down all possible values with their weights. The random number is the time T until the next ring. So what is the weight of "17 minutes"?

Exactly 17 minutes, that means 17.000000… minutes. Not a tenth of a second more. *The chance for that is 0.* And it is 0 for every other time you can name. Yet somebody will come, at some moment, and that moment had the chance 0.

The list of values with their weights has broken down. There are too many values, and none of them has any weight. We need something else, and you already know it from a different place: a wire has a mass, although each single point of it weighs nothing.

## Building the idea

### Step 1: Chance per minute

Do not ask for a moment, ask for a stretch. How often does the next customer come between minute 0 and 10, between 10 and 20, and so on? That has an answer. Somebody who notes it for a year can draw it in columns. *Let the area of each column be the share*, not its height.

Then make the columns narrower: five minutes, two minutes, one. Each column gets less area, but it also gets narrower, and the *height*, share divided by width, hardly changes. In 28 of 100 cases the next customer comes within 10 minutes: the first column has the height 28/10 = 2.8 per cent per minute. Within 5 minutes it is 15.4 per cent, that is 3.1 per cent per minute. Within one minute it is 3.3 per cent, so 3.3 per cent per minute. In the end a curve is left.

{% include figure.html name="cd-finer" caption="The time until the next customer, in columns of 20, 10 and 4 minutes. The area of a column is the share of the nights. The narrower the columns are, the closer their tops come to one curve." %}

This curve is called the **probability density**, or density for short, and its letter is f. Its height is not a chance. It is a chance *per minute*. The chance for a stretch is the area above it:

$$P(a \le T \le b) = \int_a^b f(t)\,dt$$

Everything that a list of weights could do, a density can do with an integral. The total area is 1. Nowhere is f negative. The expected value is

$$E(X) = \int x\,f(x)\,dx$$

the sum of "value times weight", with f(x) dx as the weight of a tiny strip. The variance is the integral of (x − μ)² f(x).

Two habits need to change. The first: f may be *larger than 1*. If something falls evenly between 0 and 0.1 metres, then f = 10 per metre. That is no more strange than 10 kilograms per metre for a short wire. The second: "less than 5" and "at most 5" are now the same, since the point 5 has no weight.

### Step 2: The curve that collects

There is a second way to describe the same thing, and it is often the better one. For each x, how likely is it that the value is *at most* x?

$$F(x) = P(X \le x)$$

This is the **cumulative distribution function**. It starts at 0, it never falls, and it ends at 1. The chance for a stretch is a difference of two heights, F(b) − F(a). By the [fundamental theorem](/math/integral-calculus/the-fundamental-theorem-of-calculus/) the two curves belong together:

$$F' = f$$

*Where many values lie, F is steep.* (Where f jumps, F has a corner and no derivative. That does no harm, since a single point has no weight.) You can read F in both directions. From x to F(x): what share lies below 40? And from the height to x: which value has 90 per cent below it? At the height ½ stands the median.

{% include figure.html name="cd-pair" caption="Above the density, below the cumulative curve of the same random number. The shaded area above is the difference of the two heights below." %}

*When you look for a density, look for F first.* F is a chance, so you can think about it in words. Then take the derivative. Example 1 shows how.

### Step 3: Evenly spread

The simplest case. A tram runs every 12 minutes, and you come to the stop without a plan. Your waiting time lies between 0 and 12, and no stretch is preferred. The density is level, and as the area must be 1, its height is 1/12. In general, between a and b:

$$f(x) = \frac1{b-a}$$

This is the **uniform distribution**. The average is the middle. The variance is (b − a)²/12, as you found for the rounding errors of the till: there b − a was 1, and the variance 1/12.

This pays an old debt. In [lesson 9.15](/math/differential-calculus/lhopitals-rule/) a manager had 100 heat pumps that failed within the first five years, and it was said that their mean age is uncertain by 0.14 years just by chance. If failures are rare, they are spread evenly over the five years. So one age has σ = 5/√12 = 1.44, and the mean of a hundred has 1.44/√100 = 0.14.

### Step 4: The next event

Back to the soup. On the average λ = 2 customers come per hour, independently of each other. The number of customers in t hours has the Poisson distribution with the average λt. "Nobody comes" is the case 0:

$$P(T > t) = e^{-\lambda t}$$

There it is, without any density. For the 20 minutes, a third of an hour: $$e^{-2/3}$$ = 0.51. *About every second time you can eat your soup in peace.*

So F(t) = 1 − $$e^{-\lambda t}$$, and the derivative is the density:

$$f(t) = \lambda e^{-\lambda t}$$

This is the **exponential distribution**. Its average is 1/λ, half an hour here, and its standard deviation is 1/λ as well. The typical distance from the average is as large as the average itself. The median is (ln 2)/λ, only 21 minutes. *Most waits are shorter than the average. A few long ones make up for it.*

Now suppose that nobody has come for 40 minutes. Is a customer overdue?

$$P(T > s + t \mid T > s) = \frac{e^{-\lambda(s+t)}}{e^{-\lambda s}} = e^{-\lambda t}$$

No. It is as at the beginning. The exponential distribution *has no memory*. It is the geometric distribution with infinitely many, infinitely small tries.

{% include figure.html name="cd-memory" caption="Cut off the exponential curve at 40 minutes and enlarge what is left until its area is 1. It is the same curve again." %}

Another way to say this: divide the density by the chance to get that far.

$$h(t) = \frac{f(t)}{P(T > t)}$$

This is the **hazard rate**: the chance per minute that it happens *now*, given that it has not happened yet. For the exponential distribution it is λ, always. For people and machines that wear out it rises. For things that show their faults early it falls. *Before you use the exponential distribution, ask whether the past really does not matter.*

### Step 5: The bell

The third curve you know from [lesson 13.13](/math/multivariable-calculus/the-gaussian-integral/):

$$f(x) = \frac1{\sigma\sqrt{2\pi}}\,e^{-(x-\mu)^2/(2\sigma^2)}$$

This is the **normal distribution**. It appears wherever many small independent causes add up, and lesson 14.10 will show why. There is no formula for its F, so one uses a table or a machine. Four numbers are worth knowing by heart. Within one σ of the average lie 68 per cent, within two 95, within three 99.7. And exactly 95 per cent lie within 1.96σ.

So that is where the "two in three" and "19 in 20" of [lesson 9.9](/math/differential-calculus/linear-approximation-and-error-propagation/) came from. They hold for the bell. For another curve they are only a rough guide: with the exponential distribution 86 per cent lie within one σ.

{% include viz.html type="function-plot" family="shade" %}

*Try it:* take the exponential curve, from 0 to 20 minutes. Then from 40 to 60. This area is smaller. But divide it by the area to the right of 40. What do you get? Then try the same with the uniform curve.

## Where the formula comes from

**The average of the exponential distribution.** By parts, or shorter with the tails. For a number that is never negative, E(T) is the area under P(T > t). (That is the picture of the columns and tails in the [lesson on expectation](/math/probability-and-statistics/expectation/), with infinitely narrow columns.)

$$\begin{aligned} E(T) &= \int_0^\infty P(T>t)\,dt \\[4pt] &= \int_0^\infty e^{-\lambda t}\,dt = \frac1\lambda \end{aligned}$$

For E(T²) integrate by parts once. It gives 2/λ², and so the variance is 2/λ² − 1/λ² = 1/λ².

**The variance of the uniform distribution.** Put the middle at 0 and call half the width c. Then the variance is the average of x² from −c to c, which is c²/3. With c = (b − a)/2 this is (b − a)²/12.

**When you change the scale.** X has the density f. What is the density of Y = g(X), for a g that only rises? Go through F: P(Y ≤ y) = P(X ≤ x) with y = g(x). Take the derivative with the chain rule:

$$f_Y(y) = f_X(x)\cdot\frac{dx}{dy} = \frac{f_X(x)}{g'(x)}$$

*Think of a strip.* It carries its weight f(x) dx with it. If g stretches it to twice its width, it becomes half as high. For a g that falls take $$\lvert g'(x)\rvert$$. The rule is the substitution of [Stage 10](/math/integral-calculus/substitution/) again. Forgetting the factor is the most common mistake with densities. *A density is not simply carried over like a value.*

**Any curve from even random numbers.** Let U be spread evenly from 0 to 1, and let F be a cumulative curve that rises. Put X = F⁻¹(U), so F(X) = U. Then X ≤ x happens exactly if U ≤ F(x), and that has the chance F(x). So X has the distribution that you wanted. For the exponential distribution: T = −ln(1 − U)/λ.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A density is a chance *per* something. So it is always an area that counts, and the units help: 1/minute times minutes. If you need a density, say in words what "at most x" means, write its chance as F(x), and take the derivative. For waiting times ask for "longer than t" instead: nobody has come yet. For events without memory that is $$e^{-\lambda t}$$, and everything else about them follows from it.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The breadstick

**Asked.** Two children share a breadstick. One of them breaks it at a random place, and the other one chooses first. The other one takes the longer piece, of course. How large is the short piece on the average, compared with the long one? In other words, what is the average of the ratio R = short/long?

**Plan.** Let the length be 1 and the break be at U, evenly spread between 0 and 1. The short piece is S, the long one 1 − S. First find the distribution of S. Then that of R, through the cumulative curve. Then the average.

**Work.** *The short piece.* S ≤ s means that the break is less than s away from the left end or from the right end. For s up to ½ this has the chance 2s. So S is evenly spread between 0 and ½. On the average the short piece is ¼ and the long one ¾.

It is tempting to say now: so the ratio is ⅓ on the average. *That is the average put into a formula*, and R = S/(1 − S) is not a straight line. So do it properly.

*The ratio.* For r between 0 and 1:

$$\begin{aligned} R \le r &\iff S \le r(1-S) \\[4pt] &\iff S \le \frac{r}{1+r} \end{aligned}$$

So $$F(r) = \tfrac{2r}{1+r}$$, and the derivative is the density $$f(r) = \tfrac{2}{(1+r)^2}$$. It is largest at 0, with the height 2, and falls to ½ at r = 1. So a ratio between 0 and 0.01 is about four times as likely as one between 0.99 and 1. But do not say "unfair breaks are more likely": the short piece S is spread evenly. The same breaks are only counted on another scale. Near the middle of the stick the ratio changes four times as fast, and so fewer breaks fall into each hundredth of it. *A high density always belongs to a scale.*

*The average.* Write r as (1 + r) − 1:

$$\begin{aligned} E(R) &= \int_0^1\frac{2r}{(1+r)^2}\,dr \\[4pt] &= 2\int_0^1\Bigl(\frac1{1+r} - \frac1{(1+r)^2}\Bigr)dr \\[4pt] &= 2\bigl(\ln2 - \tfrac12\bigr) = 0.386 \end{aligned}$$

**Close.** Checks: F(0) = 0 and F(1) = 2/2 = 1. ✓ The median is where 2r/(1 + r) = ½, so at r = ⅓. This is the ratio for the average break, and the average of the ratios lies above it. The order of work was always the same: *say in words what "at most r" means, trace it back to something you know, and only at the very end differentiate.* (And for the children: the one who breaks should aim for the middle. The rule "one divides, the other chooses" works because nobody breaks at random.)

### Example 2: Your move. Shooting stars

On a clear night in August you see a shooting star every 4 minutes on the average, independently of each other and at an even rate.

- (a) How likely is it that you see one within the first minute?
- (b) How long do you have to look so that you see at least one with 95 per cent certainty?
- (c) What is the median of the waiting time? What does it mean?
- (d) You have been looking for ten minutes and have seen nothing. How long will it take on the average now?
- (e) How likely is it that after one shooting star the next follows within 30 seconds?
- (f) Your friend looks at another part of the sky, where one comes every 6 minutes. How long does it take on the average until one of you calls out?

<details class="check" markdown="1">
<summary>Part (a): the first minute</summary>

λ = ¼ per minute. 1 − $$e^{-1/4}$$ = 0.22.

</details>

<details class="check" markdown="1">
<summary>Part (b): with 95 per cent</summary>

$$e^{-t/4} = 0.05$$, so t = 4 · ln 20 = 12.0 minutes. Three times the average. *Remember it: after three averages 95 per cent are through.*

</details>

<details class="check" markdown="1">
<summary>Part (c): the median</summary>

4 · ln 2 = 2.8 minutes. In half of all waits the next one comes before that.

</details>

<details class="check" markdown="1">
<summary>Part (d): ten minutes of nothing</summary>

4 minutes, as at the beginning. But look at the assumption: you have been told that the average is 4. If you are not sure of that, for example because of thin clouds, then ten empty minutes are *news*, and the average should go up. With the right rate they happen in $$e^{-2.5}$$ = 8 of 100 cases.

</details>

<details class="check" markdown="1">
<summary>Part (e): two in quick succession</summary>

1 − $$e^{-0.5/4}$$ = 0.12. About every eighth one. *Independent events look as if they came in groups.* The density is highest at 0, so short gaps are the most common ones.

</details>

<details class="check" markdown="1">
<summary>Part (f): the first of two</summary>

Nobody has seen anything after t minutes with the chance $$e^{-t/4}\cdot e^{-t/6} = e^{-(1/4+1/6)t}$$. The rates add up: 5/12 per minute. So 12/5 = 2.4 minutes on the average.

</details>

### Example 3: Off the usual path. The repair that will not end

**Asked.** A technician repairs heating systems. Four jobs out of five are small and take half an hour on the average. One in five is large and takes four hours on the average. The office plans with the average of all jobs, 0.8 · 0.5 + 0.2 · 4 = 1.2 hours. At a customer's house the technician has now been at work for two hours. The next customer calls: "When will you come?"

**The wrong turn.** "On the average a job takes 1.2 hours. Two have already passed. So it must be finished any moment now." A colleague who has read this lesson says: "No, waiting has no memory. It will take 1.2 hours more on the average." Both are wrong.

**What went wrong.** The colleague used the exponential distribution with the average of all jobs. But the jobs are a *mixture*. Within each kind the past may be of no importance. For the mixture it is, because the two hours tell you *which kind it is*.

**How to notice.** Ask what a long wait tells you. If there are different kinds of cases, and one of them takes longer, then a long wait is news about the kind. *A constant rate that you do not know is not the same as a constant rate.*

**The right way.** Turn it around with Bayes' rule. After two hours a small job is still going on with $$e^{-4}$$ = 0.0183, a large one with $$e^{-0.5}$$ = 0.6065. (Say that both kinds are exponential in themselves.)

- small: 0.8 · 0.01832 = 0.0147
- large: 0.2 · 0.6065 = 0.1213

So it is a large job with 0.1213/0.1360 = 0.892. And what remains is on the average

$$0.892\cdot4 + 0.108\cdot0.5 = 3.6\text{ hours}$$

{% include figure.html name="cd-rest" caption="How much longer the repair will take on the average, against the time it has already taken. At the beginning it is 1.2 hours. The longer it has lasted, the longer it will last, up to the 4 hours of a large job." %}

**Close.** The honest answer on the phone is: "Not today." *The longer it has already taken, the longer it will still take.* That is often so with repairs, phone queues, roadworks and software projects, where short and long cases are mixed. The hazard rate falls, although nothing gets better. (It needs that a single kind has little memory of its own. If every large job took exactly four hours, then after three hours there would be one hour left, and not more.) With things that wear out it is the other way round, and only in between, with a single constant rate, the past does not matter.

## What people get wrong

**Reading the density as a chance.** f(3) = 0.2 does not mean that 3 comes in one case out of five. *How to notice:* say the unit. A density has a "per" in it. Only an area is a chance.

**Being shocked by a density above 1.** *How to notice:* check the total area, not the height.

**Carrying a density over without the factor.** If X is even between 0 and 1, then X² is not. *How to notice:* you have put a new letter into the old f. Test whether the new area is still 1.

**Thinking that something is overdue.** With a constant rate nothing ever is. *How to notice:* you argue with how long it has not happened. Ask what in the world would remember that.

**Thinking that nothing is ever overdue.** Brake pads, batteries and people do wear out. *How to notice:* ask whether you would rather have a new one than an old one. If so, the exponential distribution is wrong.

**Using the bell for everything.** Waiting times, incomes and repair costs have a long tail on one side. *How to notice:* compute average minus two standard deviations. If that is a value that cannot exist, such as −30 minutes, then the bell does not fit.

**Mixing up the rate and the average.** λ = 2 per hour means half an hour, not two hours. *How to notice:* units.

**Taking the average for the usual case.** With the exponential distribution 63 per cent of the values lie below the average. *How to notice:* the density is lopsided. Then give the median too.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. Draw the density first, even if it is only a rough sketch, and shade the area that is asked for.

### Warm-up

**1.** The delivery van comes within the next 6 hours, and rather sooner than later. Its density falls in a straight line: f(t) = c(6 − t) for t between 0 and 6.

- (a) Find c.
- (b) How likely is it that the van comes within the first two hours?
- (c) Find F(t).
- (d) Find the average and the median.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The area is a triangle with the base 6 and the height 6c: 18c = 1, so c = 1/18.

(b) The rest is a triangle from 2 to 6: ½ · 4 · 4/18 = 4/9. So 1 − 4/9 = 5/9 = 0.56.

(c) In the same way with t instead of 2: $$F(t) = 1 - \tfrac{(6-t)^2}{36}$$.

(d) The average: $$\int_0^6\tfrac{t(6-t)}{18}\,dt = \tfrac1{18}\bigl(108 - 72\bigr) = 2$$ hours. The median: (6 − t)² = 18, so t = 6 − 4.24 = 1.76 hours.

**Check.** F(0) = 0, F(6) = 1, and F' = 2(6 − t)/36 = f. ✓ The balance point of a triangle lies a third of the way from its high side. ✓

**Answer:** (a) 1/18. (b) 0.56. (c) 1 − (6 − t)²/36. (d) 2 hours and 1.76 hours.

</details>

**2.** A tram runs every 12 minutes exactly. You come to the stop at a random moment.

- (a) How likely is it that you wait for more than 8 minutes?
- (b) What are the average and the standard deviation of the wait?
- (c) You have already waited for 8 minutes. How long will it still take on the average?
- (d) Compare (c) with an exponential distribution that has the same average. Which of the two has a memory, and where does it sit?
- (e) How large is the hazard rate after t minutes?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 4/12 = ⅓.

(b) 6 minutes and 12/√12 = 3.46 minutes.

(c) The rest is evenly spread between 0 and 4: 2 minutes.

(d) With the exponential distribution it would still be 6. The tram has a memory: the timetable. *Here waiting pays off.*

(e) (1/12)/((12 − t)/12) = 1/(12 − t). It grows without bound, since at 12 minutes the tram must be there.

**Check.** (e) at t = 0 is 1/12, the density itself. ✓

**Answer:** (a) ⅓. (b) 6 and 3.46. (c) 2. (e) 1/(12 − t).

</details>

**3.** A small web shop gets an order every 5 hours on the average, day and night at the same rate, and the orders have nothing to do with each other.

- (a) How likely is it that no order comes for more than 5 hours?
- (b) How likely is one within the next hour?
- (c) How likely is it that the next one comes between hour 5 and hour 10?
- (d) What is the median of the waiting time?
- (e) How likely are three or more orders within 5 hours?

<details class="check" markdown="1">
<summary>Solution</summary>

λ = 0.2 per hour.

(a) $$e^{-1}$$ = 0.368.

(b) 1 − $$e^{-0.2}$$ = 0.181.

(c) $$e^{-1} - e^{-2}$$ = 0.368 − 0.135 = 0.233.

(d) 5 · ln 2 = 3.47 hours.

(e) That is a question for the Poisson distribution, with the average 1: 1 − 0.368 − 0.368 − 0.184 = 0.080.

**Check.** (b) is a little less than 1 hour · 0.2 per hour = 0.2. For a short stretch density times width is nearly right. ✓

**Answer:** (a) 0.37. (b) 0.18. (c) 0.23. (d) 3.5 hours. (e) 0.08.

</details>

**4.** A machine fills bottles. The contents have a normal distribution with σ = 3 millilitres. The label says 500 ml. (Use the table: below −1.667 lie 0.048, below −2.326 lie 0.010, above 1.282 lie 0.100.)

- (a) The machine is set to 505. Which share of the bottles is below 500?
- (b) To what must it be set so that only one bottle in a hundred is below 500?
- (c) With the setting 505: between which two values do 95 per cent of all bottles lie?
- (d) With 505: above which value are the fullest ten per cent?
- (e) A better machine has σ = 1. What does it save on a million bottles, with the rule of (b)?

<details class="check" markdown="1">
<summary>Solution</summary>

Always the same step: how many σ away from the average is the value?

(a) (500 − 505)/3 = −1.667. So 4.8 per cent.

(b) 500 must lie 2.326σ below the average: 500 + 2.326 · 3 = 507.0.

(c) 505 ± 1.96 · 3: from 499.1 to 510.9.

(d) 505 + 1.282 · 3 = 508.8.

(e) It needs only 502.3 instead of 507.0. That is 4.65 ml for each bottle, 4,650 litres for a million. *Less scatter is worth money, although the average bottle gets no better.*

**Check.** 507.0 − 500 = 7.0, and 7.0/3 = 2.33. ✓

**Answer:** (a) 4.8 per cent. (b) 507.0. (c) 499.1 to 510.9. (d) 508.8. (e) 4,650 litres.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) A density can be larger than 1.
- (b) If P(X = 3) = 0, then the value 3 is impossible.
- (c) A cumulative curve can fall in places.
- (d) If the density is a mirror image of itself around the point 7, the median is 7.
- (e) If X has a density, then so has X².
- (f) If the average of X is 10, then half of the values lie below 10.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. Evenly spread between 0 and ½: the height is 2.

(b) False. With a density every single value has the chance 0, and one of them comes.

(c) False. "At most 5" includes "at most 4", so it cannot be less likely.

(d) True. Left and right of 7 lie equal areas.

(e) True. Through F: P(X² ≤ y) = F(√y) − F(−√y), and that has a derivative for y > 0 wherever f is continuous. What would go wrong is a g with a level stretch: then many values fall on one point, and that point gets a weight.

(f) False. With the exponential distribution it is 63 per cent.

**Check.** (f): 1 − $$e^{-1}$$ = 0.632. ✓

**Answer:** True: (a), (d), (e). False: (b), (c), (f).

</details>

### In the wild

**6.** The chain of a bicycle wears out. From experience it lasts longer than t years with the chance $$P(T > t) = e^{-(t/4)^2}$$.

- (a) How likely is it that a new chain survives the first year? And three years?
- (b) A chain is three years old and still in one piece. How likely is it that it survives the *next* year?
- (c) Find the density and the hazard rate.
- (d) A chain that breaks on the road is annoying. Is it worth replacing it as a precaution? What would you say if the lifetime had an exponential distribution?
- (e) Find the average lifetime. *Hint: tails, and the integral of lesson 13.13.*

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The chance to survive is given. So everything about ages is a quotient of two such numbers.

(a) $$e^{-1/16}$$ = 0.94 and $$e^{-9/16}$$ = 0.57.

(b) $$e^{-1}/e^{-9/16} = e^{-7/16}$$ = 0.65. For the new chain it was 0.94. *It has a memory: the wear.*

(c) F = 1 − $$e^{-t^2/16}$$, so $$f(t) = \tfrac t8e^{-t^2/16}$$, and h(t) = t/8 per year. It rises in a straight line.

(d) It can be. A new chain is better than an old one, and the difference grows. So replacing it buys something, and it pays as soon as a breakdown on the road costs you clearly more than a chain. With an exponential lifetime the new one would be no better than the old one, and replacing it would be money thrown away.

(e) $$E(T) = \int_0^\infty e^{-t^2/16}\,dt = \tfrac12\sqrt{16\pi} = 2\sqrt\pi = 3.54$$ years.

**Check.** The median: (t/4)² = ln 2, so t = 4 · 0.833 = 3.33 years, near the average. The curve is only a little lopsided. ✓

**Answer:** (a) 0.94, 0.57. (b) 0.65. (c) h = t/8. (d) It can be. With an exponential lifetime never. (e) 3.54 years.

</details>

**7.** A cheap string of fairy lights has 10 lamps in a row. If one burns out, all go dark. Each lamp lives for 1,000 hours on the average, exponentially and independently of the others.

- (a) How long does it take on the average until the string goes dark?
- (b) How likely is it that it lasts for 100 hours?
- (c) In a better string each lamp burns by itself. How long does it take on the average until the *last* one is out?
- (d) A server room has 2,000 fans, each with an average life of 100,000 hours, more than eleven years. A broken one is replaced at once. How often does one fail?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The first of many" means: none has failed yet. The chances are multiplied, so the rates are added.

(a) $$P(\text{all alive}) = (e^{-t/1000})^{10} = e^{-t/100}$$. So 100 hours.

(b) $$e^{-1}$$ = 0.37.

(c) With 10 lamps the first one goes after 1000/10 hours. Then nine are left, *as good as new*, and the next goes after 1000/9, and so on: 1000 · (1 + ½ + … + 1/10) = 2,929 hours. It is the sticker album, read backwards.

(d) Every 100,000/2,000 = 50 hours, every other day. *A rare failure is no longer rare if you have many of the thing.*

**Check.** With one lamp both (a) and (c) give 1,000. ✓

**Answer:** (a) 100 hours. (b) 0.37. (c) 2,929 hours. (d) Every 50 hours.

</details>

**8.** Take any long list of numbers that grow by factors: the inhabitants of towns, amounts on invoices, lengths of rivers. Nearly a third of them begin with the digit 1, and hardly any with 9. Why? Say that only the logarithm is spread evenly: X = $$10^U$$ with U even between 0 and 1.

- (a) Find F(x) for x between 1 and 10, and the density.
- (b) How likely is it that X begins with 1? With 9? With the digit d?
- (c) The numbers are converted into another currency, all multiplied by 3.7. Does the share of the first digits change?
- (d) A tax inspector sees a list of invoices in which every first digit is equally frequent. What does the inspector suspect? And when would the suspicion be wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A new scale for an evenly spread number. So through the cumulative curve.

(a) P(X ≤ x) = P(U ≤ log₁₀ x) = log₁₀ x. The density is $$\tfrac1{x\ln10}$$, largest at 1.

(b) log₁₀ 2 − log₁₀ 1 = 0.301. For 9: 1 − log₁₀ 9 = 0.046. In general log₁₀(1 + 1/d).

(c) No. U moves by log₁₀ 3.7, and what goes beyond 1 comes in again at 0, since only the first digit counts. An even spread around a circle stays even when you turn the circle. *That is the deeper reason: a law about "all kinds of numbers" must not depend on the currency.*

(d) That somebody invented the numbers. People spread digits too evenly. It would be wrong for numbers that do not run through several powers of ten: heights of people in centimetres nearly all begin with 1, and prices just below a limit begin with 9.

This is called Benford's law.

**Check.** All nine together: log₁₀(2/1 · 3/2 · … · 10/9) = log₁₀ 10 = 1. ✓

**Answer:** (a) log₁₀ x and 1/(x ln 10). (b) 0.30, 0.046, log₁₀(1 + 1/d). (c) No.

</details>

**9.** A computer can only make even random numbers U between 0 and 1. You want customers for the night in the pharmacy, two per hour.

- (a) Which formula turns U into a waiting time?
- (b) Compute the waiting times for U = 0.30, 0.72 and 0.05.
- (c) When do these three customers come, if the night begins at 22:00?
- (d) A colleague uses −ln(U)/λ instead of −ln(1 − U)/λ. Is that wrong?
- (e) How would you make a number with the density of Problem 1?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Set the cumulative curve equal to U and solve for the value.

(a) 1 − $$e^{-2t}$$ = U, so t = −ln(1 − U)/2 hours, or −30 · ln(1 − U) minutes.

(b) 30 · 0.3567 = 10.7 minutes, 30 · 1.2730 = 38.2 minutes, 30 · 0.0513 = 1.5 minutes.

(c) After 10.7, 48.9 and 50.4 minutes: at 22:10, 22:48 and 22:50. The last two come one right after the other. Such is chance.

(d) No. 1 − U is spread just as evenly as U. The single numbers are different, the distribution is the same. (In a program 1 − U is a little safer. Most generators can return exactly 0, but never 1, and ln 0 does not exist.)

(e) 1 − (6 − t)²/36 = U, so t = 6 − 6√(1 − U).

**Check.** (e): U = 0 gives 0, U = 1 gives 6, and U = ½ gives 6 − 4.24 = 1.76, the median. ✓

**Answer:** (a) −30 ln(1 − U) minutes. (b) 10.7, 38.2, 1.5. (c) About 22:10, 22:48, 22:50. (d) No. (e) 6 − 6√(1 − U).

</details>

**10.** A household insurance pays for burst water pipes. The damage is exponentially distributed with the average 2,000. The contract says that you pay the first 500 yourself.

- (a) Which share of the cases does the insurance not have to pay for at all?
- (b) What does it pay on the average in those cases in which it pays?
- (c) What does it pay on the average per case?
- (d) Another contract has no such share, but pays at most 5,000. What does it cost on the average per case? *Hint: tails.*
- (e) Does the first 500 cost you 500 per case on the average?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Only the part above 500" is waiting time after 500 minutes of waiting. No memory.

(a) 1 − $$e^{-500/2000}$$ = 1 − $$e^{-0.25}$$ = 0.22.

(b) 2,000. *The part above 500 is distributed just like the whole damage.*

(c) 0.7788 · 2000 = 1,558.

(d) The payment is larger than x with $$e^{-x/2000}$$, as long as x < 5000. So the average is $$\int_0^{5000}e^{-x/2000}dx = 2000(1 - e^{-2.5})$$ = 1,836.

(e) No, only 2,000 − 1,558 = 442. In small cases you pay less than 500.

**Check.** (e) by (d)'s formula with the limit 500: 2000(1 − $$e^{-0.25}$$) = 442. ✓

**Answer:** (a) 0.22. (b) 2,000. (c) 1,558. (d) 1,836. (e) No, 442.

</details>

### Stretch

**11.** Which waiting times have no memory? Let G(t) = P(T > t), and suppose that G(s + t) = G(s)G(t) for all s, t > 0, with 0 < G(1) < 1.

- (a) Show that G(n) = G(1)ⁿ for whole n, and find G(½) and G(m/n).
- (b) Why does it follow that $$G(t) = e^{-\lambda t}$$ for *every* t > 0? *Hint: G never rises.*
- (c) What does this say about "the exponential distribution has no memory"?
- (d) Do it once more with calculus, if G has a derivative.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) G(2) = G(1)G(1), and so on. G(½)² = G(1), so G(½) = √G(1) (G is a chance, so not negative). In the same way G(1/n) = $$G(1)^{1/n}$$ and G(m/n) = $$G(1)^{m/n}$$.

(b) Put G(1) = $$e^{-\lambda}$$, with a λ > 0. For all fractions G(t) = $$e^{-\lambda t}$$. Take any t and a fraction just below it and one just above. As G never rises, G(t) lies between two values of $$e^{-\lambda x}$$ that are as close together as you like, since that curve has no jump. So nothing else is possible.

(c) That it is the *only* continuous one. "No memory" and "exponential" are the same thing, as "no memory" and "geometric" were for whole numbers.

(d) Take the derivative with respect to s at s = 0: G'(t) = G'(0)G(t). A rate in proportion to the value itself is an exponential function (lesson 9.6). With G(0) = 1 and −λ = G'(0) it is $$e^{-\lambda t}$$.

**Check.** The hazard rate is −G'(t)/G(t) = λ, constant. ✓

**Answer:** (a) $$G(1)^{m/n}$$. (c) It is the only one.

</details>

**12.** A lighthouse stands 1 kilometre off a straight coast. Its lamp turns evenly and flashes at random moments. Each flash lights up one point of the coast. (Count only the flashes towards the land.) Let X be the distance along the coast from the nearest point, with a sign.

- (a) The angle A of the beam is evenly spread between −π/2 and π/2, and X = tan A. Find F(x) and the density.
- (b) How likely is it that a flash falls within 1 kilometre of the nearest point? Within 10?
- (c) Try to compute the average of $$\lvert X\rvert$$. What happens?
- (d) What do you fear for somebody who wants to find out where the lighthouse is by averaging many flash points?
- (e) What should they take instead of the average?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) P(X ≤ x) = P(A ≤ arctan x), and that is

$$F(x) = \frac12 + \frac1\pi\arctan x$$

The derivative is $$f(x) = \tfrac1{\pi(1+x^2)}$$.

{% include figure.html name="cd-coast" caption="Eleven beams at equal angles. Straight ahead their points lie close together, to the sides they are drawn apart, and the outermost ones land far outside the picture." %}

(b) arctan 1 = π/4, so F(1) − F(−1) = ½. For 10: (2/π) · 1.4711 = 0.937. *More than 6 per cent land beyond ten kilometres.*

(c) $$\tfrac2\pi\int_0^\infty\tfrac{x}{1+x^2}\,dx = \tfrac1\pi\ln(1+x^2)$$ taken from 0 to ∞. That grows without end. *There is no average.*

(d) That it never settles. Again and again a flash goes almost parallel to the coast, lands 1,000 kilometres away and throws the average over. Lesson 14.10 shows that the average of a thousand such points is no better than a single one.

(e) The median. Half of the flashes fall to the left of the nearest point, and it does not matter how far.

**Check.** F(0) = ½, and for large x arctan x goes to π/2, so F goes to 1. ✓

**Answer:** (a) 1/(π(1 + x²)). (b) 0.5 and 0.94. (c) It is infinite. (e) The median.

</details>

**13.** On the night duty you want to lock the door as soon as three customers have been there. They come at the rate λ. T is the time until the third.

- (a) Say in words what T > t means, and find P(T > t).
- (b) Find the density. What is striking when you take the derivative?
- (c) What are the average and the variance of T? *You do not need an integral.*
- (d) λ = 2 per hour: how likely is it that the third one has not come after an hour and a half?
- (e) What does the density look like for the third customer, compared with the first? And for the hundredth?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In the time t at most two have come. By the Poisson distribution:

$$P(T>t) = e^{-\lambda t}\Bigl(1 + \lambda t + \frac{(\lambda t)^2}2\Bigr)$$

(b) In the derivative nearly everything cancels. What remains is

$$f(t) = \frac{\lambda^3t^2}{2}\,e^{-\lambda t}$$

You can read it: two customers somewhere in the time t, and then one right now.

(c) Three waits one after the other, each exponential and independent. So 3/λ and 3/λ².

(d) λt = 3: $$e^{-3}(1 + 3 + 4.5)$$ = 0.0498 · 8.5 = 0.42.

(e) It starts at 0, because two others must come first, then it rises to a hill and falls. For the hundredth the average is 100/λ, and the standard deviation only 10/λ: a narrow hill that looks nearly like a bell. *The more independent waits you add, the more the bell comes through.*

**Check.** (c) with (b): E(T) = $$\tfrac{\lambda^3}{2}\int_0^\infty t^3e^{-\lambda t}dt = \tfrac{\lambda^3}2\cdot\tfrac{6}{\lambda^4} = \tfrac3\lambda$$. ✓

**Answer:** (a) At most two customers in the time t. (b) λ³t²$$e^{-\lambda t}$$/2. (c) 3/λ, 3/λ². (d) 0.42.

</details>

## In a paper

Bianca Schroeder and Garth Gibson, "Disk failures in the real world: What does an MTTF of 1,000,000 hours mean to you?", *5th USENIX Conference on File and Storage Technologies*, 2007. On the data sheet of a hard disk stands a number: "MTTF 1,000,000 hours". That is the mean time to failure, the average lifetime. A million hours are 114 years. *Nobody has ever watched a hard disk for 114 years.* So what does the number say?

**Count along.** The makers do not measure lifetimes. They run very many disks for a short time and count the failures. From this they get a rate, and then they divide:

> The MTTF is estimated as the number of power on hours per year divided by the AFR.

(The AFR, annualized failure rate, is the share of the disks that fail in a year.) A year has 8,760 hours. So one million hours mean 8,760/1,000,000 = 0.88 per cent a year. That is Step 4 backwards: average = 1/rate. *It is correct if the rate is constant, for ever.* It does not say that a disk lives for 114 years. It says that of 10,000 disks about 88 fail in a year.

The authors collected what had really been replaced in large computer systems, seven sets of data with about 100,000 disks. On the average it was 3.01 per cent a year.

**Work it.**

- (a) A data centre has 10,000 disks. How many must be replaced in a year by the data sheet, and how many by experience?
- (b) How likely is it that one disk survives five years, with the rate from the data sheet and with the one from experience? (Take the rates as constant.)
- (c) In one of the clusters a disk was replaced every 4 days on the average, so every 96 hours. If the replacements had no memory, how likely would it be that another one follows within one hour? Within ten?
- (d) The authors fitted a curve to the real gaps: $$P(T > t) = e^{-0.049\,t^{0.71}}$$, with t in hours. Do (c) with it.
- (e) What is the hazard rate of this curve? Does it rise or fall?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 88 and 301. *That is not one disk every four days but nearly one every day.*

(b) $$e^{-5\cdot0.0088}$$ = 0.957 and $$e^{-5\cdot0.0301}$$ = 0.860.

(c) 1 − $$e^{-1/96}$$ = 0.010 and 1 − $$e^{-10/96}$$ = 0.099.

(d) For t = 1: 1 − $$e^{-0.049}$$ = 0.048. For t = 10: $$10^{0.71}$$ = 5.13 and 0.049 · 5.13 = 0.251, so 1 − $$e^{-0.251}$$ = 0.222. That is 4.6 times and 2.2 times as much as in (c). The paper says "four times larger" and "two times larger".

(e) The density is f = −(d/dt) P(T > t). So f/P(T > t) is minus the derivative of the *logarithm* of P(T > t), and here the logarithm is simply −0.049 · $$t^{0.71}$$. So h(t) = 0.049 · 0.71 · $$t^{-0.29}$$ = $$0.035\,t^{-0.29}$$. It falls.

</details>

**What came out.** The one hour is important. When a disk fails in such a system, its contents are rebuilt from the others, and that takes hours. If a second one from the same small group fails during this time, data can be lost. (The numbers in (c) and (d) are for a second failure *anywhere* in the cluster, so the danger for the data is smaller. But the factor of 4 is a warning.) Whoever calculates with the exponential distribution believes in a safety that is not there.

And the waiting has a memory. In the first moment after a replacement the next one was 4 days away on the average. After ten quiet days the average rest "had grown from initially 4 to 10 days", and after 20 quiet days to 15. *It is the repair of Example 3.* Good weeks and bad weeks are mixed. A long quiet stretch tells you that this is a good one.

**Read closely.** Three things.

*A puzzle that is none.* The same paper reports that disks fail more and more often as they get older. So the hazard rate *rises* with age. And now it falls? Both are true, since they are about two different random numbers: the lifetime of one disk, and the gap between two replacements anywhere in the whole cluster. The authors say it themselves: "Note, that the above result is not in contradiction with the increasing replacement rates". *Before you argue about a distribution, ask what the random number is.*

*A parameter with a misleading name.* In the table of the paper the curve has "shape 0.71" and "scale 0.049". In textbooks the scale s of this curve (it is called the Weibull distribution) is a *time*: $$P(T>t) = e^{-(t/s)^{0.71}}$$. With s = 0.049 hours the average gap would be four minutes. So here the number must stand in front of $$t^{0.71}$$, as in Problem (d). Then the average is 87 hours, 3.6 days, and it fits. *If a paper gives parameters without a formula, compute the average first and see which reading makes sense.*

*The better curve is not the truth either.* It fits better than the exponential one. But from it the rest after 10 quiet days would be 6.7 days, not 10, and after 20 days 7.8, not 15. (The program computes it.) The real data have an even longer memory. The paper shows its curve and the data in different pictures, and does not mention it.

**Four things for a reader.** First, an average lifetime that is longer than anybody can watch is a rate in disguise. Turn it back into "so many per year". Second, if a calculation multiplies chances or uses $$e^{-\lambda t}$$, it claims that nothing has a memory. Look for the place where this was tested. Third, look at the short times. Two curves with the same average can differ there by a factor of 4, and that is where the harm is done. Fourth, "replaced" is not "broken". The paper reports of a maker that found nothing wrong with 43 per cent of the disks that were sent back. A careful paper says what exactly was counted.

## In code

Optional. Nothing later depends on it.

First the nights in the pharmacy, all of them and then only those in which nobody has come for 40 minutes. Then the technician. Then the disks, with the curve of the paper.

```python
import random
from math import exp


def wait(mean):
    """One waiting time of the exponential distribution."""
    return random.expovariate(1 / mean)


def repair():
    """One job: four out of five are small. In hours."""
    return wait(0.5) if random.random() < 0.8 else wait(4)


def still(t):
    """The curve of the paper: no replacement for t hours."""
    return exp(-0.049 * t**0.71)


def average(curve, end=6000, n=60000):
    """The area under a curve of tails."""
    step = end / n
    return step * sum(curve((i + 0.5) * step) for i in range(n))


if __name__ == "__main__":
    random.seed(2317)
    nights = [wait(30) for _ in range(200_000)]
    late = [t - 40 for t in nights if t > 40]
    for name, list_ in (("fresh", nights), ("after 40", late)):
        quiet = sum(t > 20 for t in list_) / len(list_)
        print(f"{name}: 20 quiet minutes in {quiet:.3f} of the cases")
    jobs = [repair() for _ in range(1_000_000)]
    rest = [t - 2 for t in jobs if t > 2]
    print(f"repairs: {sum(jobs) / len(jobs):.2f} hours,",
          f"after 2 hours {sum(rest) / len(rest):.2f} more")
    print(f"disks: {average(still) / 24:.1f} days on the average")
    for t in (1, 10):
        flat = 1 - exp(-t / 96)
        print(f"next within {t:2} h: {1 - still(t):.3f},",
              f"without memory {flat:.3f}, factor {(1 - still(t)) / flat:.1f}")
```

It prints:

```text
fresh: 20 quiet minutes in 0.514 of the cases
after 40: 20 quiet minutes in 0.511 of the cases
repairs: 1.20 hours, after 2 hours 3.64 more
disks: 3.6 days on the average
next within  1 h: 0.048, without memory 0.010, factor 4.6
next within 10 h: 0.222, without memory 0.099, factor 2.2
```

**Your turn.** For the curve of the paper compute the average time that is left after 0, 10 and 20 quiet days, and compare it with the data. *Hint: the area under the tail from there on, divided by the tail.*

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def left(days):
    """The average time that is left after so many quiet days."""
    past = 24 * days
    return average(lambda t: still(past + t)) / still(past) / 24


print("fitted curve:", *(f"{d} days {left(d):.1f}" for d in (0, 10, 20)))
print("in the data:  0 days 4, 10 days 10, 20 days 15")
```

```text
fitted curve: 0 days 3.6 10 days 6.7 20 days 7.8
in the data:  0 days 4, 10 days 10, 20 days 15
```

</details>
