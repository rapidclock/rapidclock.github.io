---
title: "The Number e"
description: "Where the number 2.718… comes from, and why every paper writes its exponentials with it. You reach e by paying interest more and more often, see that e^x is the exponential whose rate of growth equals its value, learn to read a·e^(kt) and to move between a rate constant, a factor per step, a half-life and a time constant, and learn when e^x may be replaced by 1 + x."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/exponentials-and-logarithms/exponential-growth-and-decay/
next:
  - /math/exponentials-and-logarithms/logarithms/
---

## The problem

Four banks offer 12% interest a year on a deposit of 10,000.

- Bank A pays the interest once, at the end of the year.
- Bank B pays monthly: 1% at the end of each month, on whatever is in the account by then.
- Bank C pays daily: $$\tfrac{12}{365}\%$$ each day.
- Bank D advertises "interest paid every second".

Bank B is better than bank A, by [lesson 4.1](/math/exponentials-and-logarithms/exponential-growth-and-decay/): twelve factors of 1.01 are more than one factor of 1.12, since each month's interest earns interest in the months after it. So paying more often pays more. Bank D pays about 31.5 million times a year. How rich does it make you?

| Bank | Interest is paid | Factor for the year | Balance after a year |
| --- | --- | --- | --- |
| A | once | $$1.12$$ | 11,200.00 |
| B | 12 times | $$1.01^{12}$$ | 11,268.25 |
| C | 365 times | $$\left(1 + \tfrac{0.12}{365}\right)^{365}$$ | 11,274.75 |
| D | 31,536,000 times | $$\left(1 + \tfrac{0.12}{31{,}536{,}000}\right)^{31{,}536{,}000}$$ | 11,274.97 |

Going from once to monthly gained 68.25. Going from monthly to daily gained 6.50. Going from daily to every second, eighty-six thousand times as often, gained 22 cents.

The obvious idea was "more often is more, so much more often is much more". It fails. There is a ceiling, 11,274.97 to the cent, and no bank can get above it at 12% however often it pays. The same ceiling appears, with other numbers, for every rate.

**What is this ceiling, and why does the number behind it stand in almost every formula for growth and decay that you will meet in a paper?**

## Building the idea

### Step 1: Make the question as simple as it can be

Strip the problem down. Take a deposit of 1, a rate of 100% a year, and one year. If the interest is paid in n equal parts, each part is $$\tfrac{1}{n}$$ of what is there, so each payment multiplies the balance by $$1 + \tfrac{1}{n}$$, and there are n of them.

$$\text{balance after one year} = \left(1 + \frac{1}{n}\right)^n$$

For $$n = 1$$ this is 2. For $$n = 2$$ it is $$1.5^2 = 2.25$$: the first 50% is paid at midyear, and in the second half it earns 50% of itself, a quarter.

{% include figure.html name="e-compounding" caption="One unit at 100% a year. Each staircase is one way of paying: once, twice, four times, twelve times. The smooth curve is what the staircases close in on." %}

| Paid n times a year | $$\left(1 + \tfrac{1}{n}\right)^n$$ |
| --- | --- |
| 1 | 2 |
| 2 | 2.25 |
| 4 | 2.44141 |
| 12 | 2.61304 |
| 52 | 2.69260 |
| 365 | 2.71457 |
| 8,760 | 2.71813 |
| 1,000,000 | 2.71828 |

Two things pull against each other in this formula. The exponent n grows, which pushes the power up. The base $$1 + \tfrac{1}{n}$$ sinks towards 1, which pushes it down. Neither wins. The values rise, more and more slowly, and settle.

{% include figure.html name="e-limit" caption="The same values against the number of payments. Each step along the axis pays several times more often than the one before, and gains less." %}

### Step 2: The ceiling has a name

The number that $$\left(1 + \tfrac{1}{n}\right)^n$$ closes in on as n grows is called **e**.

$$e = 2.718281828459\ldots$$

It is a number like π: fixed, known to as many digits as anyone cares to compute, and not a fraction, so its digits never settle into a repeating block. It is not a variable. The letter was chosen by Leonhard Euler in the 18th century, and every scientific calculator has a key for its powers, marked $$e^x$$ or `exp`.

There is a second way to reach e, and it explains why the ceiling exists. Sort the money in the account at the end of the year, for interest paid without a pause, by where it came from.

{% include figure.html name="e-layers" caption="The final balance sorted by origin. Each layer is the interest earned by the layer before it." %}

- The **deposit**: 1.
- The **interest on the deposit**. The deposit is there all year at 100%: 1.
- The **interest on that interest**. The first layer of interest did not arrive at once. It built up evenly through the year, so on average it was in the account for half the year. It earned $$\tfrac{1}{2}$$.
- The **interest on the interest on the interest**. This layer comes from money that arrived late and so had even less time: $$\tfrac{1}{6}$$.
- And so on, each layer much thinner than the last: $$\tfrac{1}{24}$$, $$\tfrac{1}{120}$$, $$\tfrac{1}{720}$$.

$$e = 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} + \frac{1}{120} + \dots$$

The bottoms follow a pattern: $$2 = 1 \cdot 2$$, $$6 = 2 \cdot 3$$, $$24 = 6 \cdot 4$$, $$120 = 24 \cdot 5$$. Each is the one before times the next whole number. The first three numbers, 1, 1 and $$\tfrac{1}{2}$$, were argued here. The sizes of the later ones need an integral, and Stage 10 supplies it. Take them on credit for now, and check that the sum does what it should.

| Layers added | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sum | 2 | 2.5 | 2.66667 | 2.70833 | 2.71667 | 2.71806 | 2.71825 |

Eight layers give e to four decimals. The interest formula needed a million payments for five. This sum is how e is computed in practice.

The layers also show why there is a ceiling. Paying more often lets interest earn interest sooner, but each layer of "interest on interest" is a fraction of the layer before, and the fractions shrink fast. The gain from ever finer payment is the sum of ever thinner layers, and that sum is finite.

### Step 3: Other rates, other times

Bank D did not pay 100%. For a yearly rate r, written as a decimal, paid in n parts, each payment multiplies by $$1 + \tfrac{r}{n}$$. As n grows, the yearly factor closes in on a ceiling again, and the ceiling is a power of e.

$$\left(1 + \frac{r}{n}\right)^n \;\longrightarrow\; e^r \qquad \text{as n grows}$$

("Why it works" shows this in two lines.) For bank D, $$r = 0.12$$ and $$e^{0.12} \approx 1.127497$$, which is the ceiling of 11,274.97 on a deposit of 10,000.

| $$r = 0.05$$, paid n times | 1 | 4 | 12 | 365 | ceiling $$e^{0.05}$$ |
| --- | --- | --- | --- | --- | --- |
| Yearly factor | 1.05 | 1.050945 | 1.051162 | 1.051267 | 1.051271 |

If the growth goes on for t years, the yearly factor is applied t times: $$\left(e^r\right)^t = e^{rt}$$. A quantity that starts at a and grows without a pause at the rate r is

$$f(t) = a \cdot e^{rt}$$

This is called **continuous growth**, or for money **continuous compounding**. Nature compounds this way. A colony of bacteria does not wait for the end of the month to let new cells divide.

### Step 4: Every exponential can be written with e

Look at $$a \cdot e^{rt}$$ with the eyes of lesson 4.1. It is $$a \cdot \left(e^r\right)^t$$, an ordinary exponential $$a \cdot b^t$$ with the growth factor $$b = e^r$$. Nothing new has been added to the family. What is new is a second way of naming each member of it.

$$a \cdot b^t = a \cdot e^{kt} \qquad\text{where}\qquad b = e^k$$

The number k is the **rate constant**, or **continuous rate**. For decay it is negative, and papers usually show the sign: $$e^{-\lambda t}$$ with a positive **decay constant** λ (the Greek letter lambda).

| Rate constant k | Factor per step, $$b = e^k$$ | Change per step |
| --- | --- | --- |
| −1 | 0.3679 | −63.2% |
| −0.5 | 0.6065 | −39.3% |
| −0.1 | 0.9048 | −9.5% |
| −0.05 | 0.9512 | −4.9% |
| 0.01 | 1.0101 | +1.0% |
| 0.05 | 1.0513 | +5.1% |
| 0.1 | 1.1052 | +10.5% |
| 0.5 | 1.6487 | +64.9% |
| 1 | 2.7183 | +171.8% |

Read the table in both directions.

- From k to the factor: a rate constant of 0.05 a year is growth by 5.13% a year, not by 5%. A decay constant of 0.1 a day is a loss of 9.5% a day, not of 10%.
- From the factor to k: growth by 5.13% a year has $$k = 0.05$$. Growth by exactly 5% a year has a k a little below 0.05.

For small rates the two numbers nearly agree, and that is the first reason why k is a convenient label. For large rates they do not agree at all: $$k = 1$$ is growth by 172%, and $$k = -1$$ is a loss of 63%, not of 100%.

Every positive factor b has exactly one k. Going from b to k is the job of the natural logarithm, which is the next lesson. Until then, k is found from a table like this one, or by trying exponents on a calculator.

The iodine-131 of lesson 4.1 shows how the labels fit together. Its factor for one day is $$\left(\tfrac{1}{2}\right)^{1/8} \approx 0.9170$$, and $$e^{-0.0866} \approx 0.9170$$ as well. So the following three lines on a data sheet say the same thing.

| Half-life | Loss per day | Decay law |
| --- | --- | --- |
| 8 days | 8.30% | $$N(t) = N_0\,e^{-0.0866\,t}$$, t in days |

The third is the one that papers print. The rest of this lesson explains why.

### Step 5: What makes e natural

How fast does an exponential grow at a given moment? Measure it as in [lesson 3.2](/math/functions/reading-a-graph/): take a small step h, and divide the change by the step.

$$\frac{b^{x + h} - b^x}{h} = b^x \cdot \frac{b^h - 1}{h}$$

The right side has two parts. The first, $$b^x$$, is the present value. This is the statement of lesson 4.1 that the change is proportional to what is there. The second part does not contain x at all. It depends on the base and on the step, and it can be computed.

| Step h | 0.1 | 0.01 | 0.001 |
| --- | --- | --- | --- |
| $$\tfrac{b^h - 1}{h}$$ for $$b = 2$$ | 0.7177 | 0.6956 | 0.6934 |
| for $$b = e$$ | 1.0517 | 1.0050 | 1.0005 |
| for $$b = 3$$ | 1.1612 | 1.1047 | 1.0992 |

As the step shrinks, each row settles on a number: about 0.693 for base 2, about 1.099 for base 3, and for base e the number **1**.

So for a very small step, the rate of change of $$2^x$$ is 0.693 times its value, and the rate of change of $$3^x$$ is 1.099 times its value. Every base carries its own awkward constant, with one exception.

<div class="callout callout-tip" markdown="1">
**The property that singles out e.** The rate of change of $$e^x$$ is $$e^x$$. At every point of its graph, the steepness is equal to the height. Where the value is 1 it rises at a rate of 1 per unit, where the value is 5 at a rate of 5 per unit.
</div>

{% include figure.html name="e-slopes" caption="Near the point (0, 1) the curve for base e runs along the line 1 + x, which has the slope 1. The curve for base 2 is flatter there and the curve for base 3 is steeper." %}

For $$e^{kt}$$ the same calculation gives a rate of change of **k times the value**. That is what the rate constant means, and it is the second and deeper reason for writing exponentials with e.

> In $$a \cdot e^{kt}$$, the number k is the fraction of itself by which the quantity grows per unit of time, **at each instant**.

A physicist who writes $$N_0\,e^{-\lambda t}$$ can read λ straight off as "the fraction of the atoms that decays per unit of time, over a time short enough that N hardly changes". With base $$\tfrac{1}{2}$$ or base 10 the same sentence would need an extra constant every time. Base e is the one that makes the constant 1, and this is why it is called the **natural** base. Stage 9 turns "the rate of change at an instant" into the derivative, and this property is then the reason why $$e^x$$ is the easiest function in calculus.

### Step 6: Small exponents

The figure of Step 5 holds a practical rule. Near $$x = 0$$ the graph of $$e^x$$ is very close to the line $$1 + x$$.

$$e^x \approx 1 + x \qquad \text{for small } x$$

| x | −1 | −0.1 | 0.01 | 0.05 | 0.1 | 0.5 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $$e^x$$ | 0.3679 | 0.9048 | 1.01005 | 1.05127 | 1.10517 | 1.6487 | 2.7183 |
| $$1 + x$$ | 0 | 0.9 | 1.01 | 1.05 | 1.1 | 1.5 | 2 |
| $$1 + x + \tfrac{x^2}{2}$$ | 0.5 | 0.905 | 1.01005 | 1.05125 | 1.105 | 1.625 | 2.5 |

For $$x = 0.01$$ the line misses by 0.00005, a two-hundredth of a percent. For $$x = 0.1$$ it is off by half a percent. For $$x = 1$$ or $$x = -1$$ it is useless. The size of the miss is close to $$\tfrac{x^2}{2}$$, and adding that term gives the third row, which is good for much longer. At $$x = 0$$ the line meets the curve and has the same slope as the curve. From there the curve bends upwards, away from the line, on both sides. So the line is never above the curve: $$e^x \geq 1 + x$$ for every x, and the two are equal only at 0. (The equal slope is needed. The curve of $$2^x$$ bends upwards too, but it starts flatter, and between 0 and 1 it runs below the line.)

The terms 1, x, $$\tfrac{x^2}{2}$$ are the first layers of Step 2 again, now for a rate x in place of 1. The whole sum is

$$e^x = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \frac{x^4}{24} + \dots$$

with the same bottoms as before. Programs that compute $$e^x$$ work with short sums of this kind, after the rules for powers have made the exponent small. Stage 11 proves that the whole sum gives $$e^x$$, and for now it is a tool: it gives $$e^{0.4}$$ by hand in Example 1.

This rule is why the table of Step 4 looked as it did. $$e^{0.05} \approx 1 + 0.05$$, so a rate constant of 0.05 is nearly 5% per step. And it is the most used approximation in physics and engineering, so papers apply it without comment. Example 3 shows what happens when it is applied where x is not small.

### Step 7: Time constant, half-life and doubling time

A decay law written with e, $$a \cdot e^{-\lambda t}$$, has no half-life in sight. It has a different natural time. Put $$t = \tfrac{1}{\lambda}$$: the exponent is −1, and the quantity has fallen to $$\tfrac{1}{e}$$ of its start.

$$\tau = \frac{1}{\lambda} \qquad\qquad a \cdot e^{-t/\tau}$$

The time τ (the Greek letter tau) is the **time constant**. In each time constant the quantity is multiplied by $$\tfrac{1}{e} \approx 0.368$$.

| Time | τ | 2τ | 3τ | 4τ | 5τ |
| --- | --- | --- | --- | --- | --- |
| Share left, $$e^{-t/\tau}$$ | 36.8% | 13.5% | 5.0% | 1.8% | 0.67% |

Engineers carry two of these in their heads: "after one time constant, 37% is left" and "after five time constants it is over", since less than 1% remains.

The half-life is shorter than the time constant, since 50% is reached before 37%. To find it, ask which exponent of e gives 2. From the calculator, $$e^{0.69} \approx 1.994$$ and $$e^{0.70} \approx 2.014$$, and a finer search gives

$$e^{0.693} \approx 2$$

So $$e^{-\lambda t} = \tfrac{1}{2}$$ when $$\lambda t = 0.693$$. The same number serves for doubling.

$$\begin{aligned} &\text{half-life} = \frac{0.693}{\lambda} = 0.693 \cdot \tau \\[4pt] &\text{doubling time} = \frac{0.693}{k} \end{aligned}$$

The number 0.693 is the constant that base 2 carried in the table of Step 5, and that is no accident: it is the k of base 2, since $$2^x = e^{0.693\,x}$$. The next lesson gives it a name, ln 2.

The second formula is the **rule of 70** of lesson 4.1. With k as a percentage, the doubling time is $$\tfrac{69.3}{k}$$, and 70 is 69.3 rounded to a number with many divisors. With 69.3 the rule is exact for the rate constant k. It drifts for a percentage per step, since by Step 4 the two are only nearly equal, and they differ more as the rate grows.

For iodine-131: $$\lambda = \tfrac{0.693}{8} \approx 0.0866$$ per day, and $$\tau = \tfrac{1}{0.0866} \approx 11.5$$ days.

### Step 8: The same number where nothing grows

Replace the plus in the formula of Step 1 by a minus.

$$\left(1 - \frac{1}{n}\right)^n \;\longrightarrow\; \frac{1}{e} \approx 0.368 \qquad \text{as n grows}$$

This is the answer to a question about chance. Something has one chance in n of happening on each try, and you try n times. People tend to say that it is then sure to happen. The chance that it does **not** happen on one try is $$1 - \tfrac{1}{n}$$. The tries do not influence each other, so the chances multiply, and the chance that it never happens in n tries is $$\left(1 - \tfrac{1}{n}\right)^n$$. For any large n that is close to 37%.

So a one-in-a-hundred event, given a hundred tries, fails to happen at all 37% of the time, and a one-in-a-million event given a million tries likewise. The same 37% is the share of empty slots when n items are dropped at random into n slots, which is a fact that the design of hash tables rests on.

The number e turns up in many more places where nothing seems to be compounding: in the bell curve of statistics, $$e^{-x^2/2}$$, and in Stage 7 in the formula that ties exponentials to circles. In each case the reason can be traced back to the property of Step 5.

## Why it works

**Why there is a ceiling.** Compare the layers of Step 2 with a sum that is easier.

$$\begin{aligned} &1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} + \frac{1}{120} + \dots \; \\[4pt] &\quad <\; 1 + 1 + \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{16} + \dots \end{aligned}$$

From the fourth term on, each term on the left is smaller than the term in the same place on the right: $$\tfrac{1}{6} < \tfrac{1}{4}$$, $$\tfrac{1}{24} < \tfrac{1}{8}$$, and so on. The sum on the right is 1 plus a sum that halves at every step, $$1 + \tfrac{1}{2} + \tfrac{1}{4} + \dots$$, and such a sum never passes 2: each term covers half of what is still missing. So the right side never passes 3, and e lies between 2.5 and 3. The proof that $$\left(1 + \tfrac{1}{n}\right)^n$$ closes in on this very sum multiplies out the power, and the tool for that is the binomial theorem of lesson 5.8.

**Why the ceiling for a rate r is $$e^r$$.** Let r be positive. (Problem 11 treats $$r = -1$$.) In $$\left(1 + \tfrac{r}{n}\right)^n$$, write $$m = \tfrac{n}{r}$$, which need not be a whole number, so that $$\tfrac{r}{n} = \tfrac{1}{m}$$ and $$n = m \cdot r$$.

$$\left(1 + \frac{r}{n}\right)^n = \left(1 + \frac{1}{m}\right)^{m \cdot r} = \left[\left(1 + \frac{1}{m}\right)^m\right]^r$$

As n grows, m grows with it, and the square bracket closes in on e. So the whole expression closes in on $$e^r$$. Paying 12% in n parts is the same as paying 100% in $$\tfrac{n}{0.12}$$ parts, for 0.12 of a year.

**Why the rate of change of $$e^x$$ is $$e^x$$.** For a very large n, e is nearly $$\left(1 + \tfrac{1}{n}\right)^n$$. Take the nth root of both: $$e^{1/n}$$ is nearly $$1 + \tfrac{1}{n}$$. How nearly matters here, since any nth root is close to 1. For $$n = 1{,}000$$ the two numbers before the root differ by 0.05%. The root divides that difference by about 1,000, so what is left is tiny even next to $$\tfrac{1}{n}$$. (For the base 2 this fails at the start: 2 and $$\left(1 + \tfrac{1}{n}\right)^n$$ are not close.) With the small step $$h = \tfrac{1}{n}$$ that reads

$$e^h \approx 1 + h \qquad\text{so}\qquad \frac{e^h - 1}{h} \approx 1$$

In words: over a tiny time h, a quantity that grows as $$e^t$$ is multiplied by $$1 + h$$. It gains the fraction h of itself, which is a rate of exactly its own value per unit of time. The number e is built so that this comes out. This is the definition of e, read at the scale of a single small step.

**Why every exponential has a k.** The function $$e^k$$ rises on its whole domain and takes every positive value exactly once, by Step 5 of lesson 4.1. So for each factor $$b > 0$$ there is exactly one k with $$e^k = b$$, and then $$b^t = \left(e^k\right)^t = e^{kt}$$.

**Why the half-life is 0.693 time constants, for every decay.** The half-life H is defined by $$e^{-\lambda H} = \tfrac{1}{2}$$. That fixes the product $$\lambda H$$ and nothing else, and the product is the exponent that gives 2. No property of the substance enters.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** If you forget what e is: pay 100% interest in a million parts, $$1.000001^{1{,}000{,}000}$$. If you forget what the k in $$e^{kt}$$ means: over a short time h the quantity is multiplied by $$1 + kh$$, so k is the fraction gained per unit of time. If you forget the link to the half-life: ask which exponent of e gives 2.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: What "compounded continuously" is worth

A deposit of 5,000 earns 4% a year for 10 years. Compare three ways of paying the interest: once a year, monthly, and continuously. Find $$e^{0.4}$$ without the $$e^x$$ key.

**Asked.** Three balances after 10 years.

**Plan.** Yearly: the factor 1.04, ten times. Monthly: the factor $$1 + \tfrac{0.04}{12}$$, 120 times. Continuously: $$e^{rt}$$ with $$rt = 0.04 \cdot 10 = 0.4$$, from the sum of Step 6.

**Work.**

Yearly: $$1.04^{10} \approx 1.480244$$, and $$5{,}000 \cdot 1.480244 = 7{,}401.22$$.

Monthly: $$\left(1 + \tfrac{0.04}{12}\right)^{120} \approx 1.4908327$$, and $$5{,}000 \cdot 1.4908327 \approx 7{,}454.16$$.

Continuously, layer by layer with $$x = 0.4$$:

| Term | 1 | x | $$\tfrac{x^2}{2}$$ | $$\tfrac{x^3}{6}$$ | $$\tfrac{x^4}{24}$$ | $$\tfrac{x^5}{120}$$ |
| --- | --- | --- | --- | --- | --- | --- |
| Value | 1 | 0.4 | 0.08 | 0.010667 | 0.001067 | 0.000085 |

The sum is 1.491819, or 1.4918187 with one digit more. The next term, $$\tfrac{x^6}{720} \approx 0.0000057$$, brings it to 1.4918244, and the terms after that are too small to matter. So $$e^{0.4} \approx 1.4918$$, and the balance is $$5{,}000 \cdot 1.4918244 \approx 7{,}459.12$$. An error of one unit in the fifth decimal would be 5 cents, so it is worth keeping the digits until the end.

**Close.** **Check.** The three balances are in the right order: paying more often gives more. The calculator has $$e^{0.4} = 1.491825$$, six terms gave 1.491819, and seven gave 1.491824.

**Answer:** 7,401.22 with yearly interest, 7,454.16 with monthly interest and 7,459.12 with continuous interest. Going from yearly to monthly is worth 52.94. Going from monthly to the limit of what is possible is worth 4.96 more. "Compounded continuously" sounds like a great deal more than it is.

### Example 2: Reading a data sheet

A data sheet gives the decay law of iodine-131 as $$N(t) = N_0\,e^{-0.0866\,t}$$, with t in days. (a) What share decays in one day? (b) What are the time constant and the half-life? (c) What share decays in one hour? (d) A colleague reads the sheet as "8.66% decays per unit of time". For which stretches of time is that reading good enough?

**Asked.** Four readings of one formula.

**Plan.** The factor for a time t is $$e^{-0.0866\,t}$$. For small exponents use the terms of Step 6. For the times, use Step 7.

<details class="check" markdown="1">
<summary>Your move: find the factor for one day and the share that decays. Then open.</summary>

The exponent is −0.0866. With three terms:

$$\begin{aligned} e^{-0.0866} &\approx 1 - 0.0866 + \frac{0.0866^2}{2} \\[4pt] &= 1 - 0.0866 + 0.00375 \\[4pt] &= 0.91715 \end{aligned}$$

The calculator gives 0.91704. The share that decays in a day is $$1 - 0.917 = 8.3\%$$. It is a little less than 8.66%, since during the day there are fewer and fewer atoms left to decay.

</details>

<details class="check" markdown="1">
<summary>Your move: find the time constant and the half-life. Then open.</summary>

$$\begin{aligned} &\tau = \frac{1}{0.0866} \approx 11.5 \text{ days} \\[4pt] &\text{half-life} = \frac{0.693}{0.0866} \approx 8.0 \text{ days} \end{aligned}$$

After 11.5 days 36.8% is left, and after 8 days 50%.

</details>

<details class="check" markdown="1">
<summary>Your move: find the share for one hour, answer (d), and close. Then open.</summary>

One hour is $$\tfrac{1}{24}$$ of a day, and the exponent is $$-\tfrac{0.0866}{24} \approx -0.00361$$. That is so small that two terms are enough: $$e^{-0.00361} \approx 1 - 0.00361$$. In one hour about 0.36% decays, and that is also $$\tfrac{8.66\%}{24}$$ to two figures.

(d) Compare the reading "8.66% per day, in proportion to the time" with the truth.

| Stretch of time | 1 hour | 1 day | 10 days |
| --- | --- | --- | --- |
| Exponent $$\lambda t$$ | 0.0036 | 0.0866 | 0.866 |
| "In proportion": $$\lambda t$$ | 0.36% | 8.66% | 86.6% |
| True share decayed, $$1 - e^{-\lambda t}$$ | 0.36% | 8.30% | 57.9% |

**Check.** The factor for one day, applied 8 times, must give one half: $$0.917^8 \approx 0.500$$.

**Answer:** 8.3% decays in a day and 0.36% in an hour. The time constant is 11.5 days and the half-life 8 days. The colleague's reading is right for an hour, slightly off for a day and badly wrong for ten days. The decay constant is the fraction that decays per unit of time only while the exponent $$\lambda t$$ is small, which means for times much shorter than the time constant.

</details>

### Example 3: Off the happy path. The capacitor that was not empty

A capacitor is charged to 12 volts and then discharges through a resistor. Its voltage is $$V(t) = 12\,e^{-t/2}$$, with t in seconds. A student wants a simpler formula and writes: "$$e^x \approx 1 + x$$, so $$V \approx 12\left(1 - \tfrac{t}{2}\right) = 12 - 6t$$. The capacitor is empty after 2 seconds."

Find the voltage after 0.1, 1, 2 and 4 seconds. After what time is it below 0.1 volts?

**Asked.** Four voltages, and the time to reach 0.1 V.

**Plan.** Use the exponential law, and compare with the student's line at each time. For the last part, find which power of e exceeds 120.

Here is the plan. Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**The wrong turn.** The student's line gives $$12 - 6 \cdot 2 = 0$$ volts after 2 seconds, and $$12 - 6 \cdot 4 = -12$$ volts after 4 seconds. A capacitor that discharges through a resistor does not recharge itself the other way round. The line is wrong long before that.

*How to notice:* $$e^x \approx 1 + x$$ is a statement about **small** x. Here $$x = -\tfrac{t}{2}$$, and at $$t = 2$$ that is −1, which is not small against 1. Before using the rule, look at the size of the exponent, and estimate the miss as $$\tfrac{x^2}{2}$$: for $$x = -1$$ that is 0.5, half of the starting value.

**Work.**

| t (seconds) | 0.1 | 1 | 2 | 4 |
| --- | --- | --- | --- | --- |
| Exponent $$-\tfrac{t}{2}$$ | −0.05 | −0.5 | −1 | −2 |
| $$V = 12\,e^{-t/2}$$ | 11.41 | 7.28 | 4.41 | 1.62 |
| The line $$12 - 6t$$ | 11.40 | 6.00 | 0.00 | −12.00 |

At 0.1 seconds the two agree to a hundredth of a volt. After one second the line is 1.3 volts too low. After 2 seconds, when the student calls the capacitor empty, it still holds 4.4 volts, which is 36.8% of the start: 2 seconds is the time constant.

For 0.1 volts the factor must be $$\tfrac{0.1}{12} = \tfrac{1}{120}$$, so $$e^{t/2}$$ must reach 120. From the calculator, $$e^4 \approx 54.6$$ and $$e^5 \approx 148.4$$, so $$\tfrac{t}{2}$$ lies between 4 and 5. Trying further, $$e^{4.8} \approx 121.5$$. So $$t \approx 9.6$$ seconds.

{% include figure.html name="e-capacitor" caption="The discharge and the student's line. The line is the tangent at the start. It reaches zero after exactly one time constant, by which time the true voltage has fallen to 36.8%." %}

**Check.** $$12\,e^{-4.8} \approx 0.099$$ volts, just under 0.1. And 9.6 seconds is close to five time constants, in line with the table of Step 7.

**Answer:** 11.41, 7.28, 4.41 and 1.62 volts, and below 0.1 volts after about 9.6 seconds. The line is good for the first tenth of a second and wrong by the whole answer at 2 seconds. It is still worth something: the tangent at the start points at zero at exactly $$t = \tau$$, which is how a time constant is read off a recorded curve.

</details>

## What people get wrong

- **"e is an unknown, like x."** It is a fixed number, 2.718…, like π. *How to notice:* a formula with e and nothing else to solve for is already a number.
- **"Paying interest more often makes the balance grow without limit."** The yearly factor at a rate r never passes $$e^r$$. *How to notice:* compute monthly and daily and look at how little is gained between them.
- **"A rate constant of 0.05 means growth by 5% per step."** It means a factor of $$e^{0.05} \approx 1.0513$$ per step. The two agree only for small rates. *How to notice:* ask whether the number came from a formula with e in it, or from "percent per year". For $$k = 0.5$$ the growth is 65% per step.
- **"The time constant is the half-life."** After one time constant 36.8% is left, not 50%. The half-life is 0.693 time constants. *How to notice:* check which the source gives. A formula $$e^{-t/\tau}$$ shows a time constant, and a formula $$\left(\tfrac{1}{2}\right)^{t/H}$$ shows a half-life.
- **"$$e^x \approx 1 + x$$."** Only for small x. *How to notice:* estimate the miss, $$\tfrac{x^2}{2}$$, before you use it. For $$x = 0.1$$ it is 0.005 on a value of 1.1, half a percent. For $$x = 1$$ it is already 0.5, and the true miss is larger still: 0.72 on a value of 2.72.
- **"$$e^{a + b} = e^a + e^b$$."** The rule of powers gives a product: $$e^{a+b} = e^a \cdot e^b$$. *How to notice:* try $$a = b = 0$$. The left side is 1 and the wrong right side is 2.
- **"$$e^{-x}$$ is negative."** It is $$\tfrac{1}{e^x}$$, a positive number below 1 for positive x. *How to notice:* the minus sign is in the exponent. It turns the power upside down, not below zero.
- **"One chance in n, n tries: it is bound to happen."** The chance that it never happens is close to $$\tfrac{1}{e}$$, about 37%. *How to notice:* multiply the chances of missing, do not add the chances of hitting.

## Your turn

Thirteen problems. Use e ≈ 2.718 where a problem says "without the $$e^x$$ key", and a calculator for the other powers. Before you use $$e^x \approx 1 + x$$, look at the size of x.

### Warm-up

**1.** Work out $$\left(1 + \tfrac{1}{n}\right)^n$$ for $$n = 1, 2, 3, 4$$ as fractions, and then as decimals.

<details class="check" markdown="1">
<summary>Solution</summary>

$$\left(\tfrac{2}{1}\right)^1 = 2 \qquad\qquad \left(\tfrac{3}{2}\right)^2 = \tfrac{9}{4} = 2.25$$

$$\left(\tfrac{4}{3}\right)^3 = \tfrac{64}{27} \approx 2.370 \qquad\qquad \left(\tfrac{5}{4}\right)^4 = \tfrac{625}{256} \approx 2.441$$

**Check.** The values rise, each rise is smaller than the one before (0.25, 0.12, 0.07), and all are below 2.718.

**Answer:** 2, 2.25, about 2.370 and about 2.441. Four payments a year already give 90% of e.

</details>

**2.** Without the $$e^x$$ key, with $$e \approx 2.718$$ and the rules for powers, find to three significant figures: (a) $$e^2$$   (b) $$e^{-1}$$   (c) $$e^{1/2}$$   (d) $$e^0$$   (e) $$\dfrac{e^3}{e}$$   (f) $$e^{-2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2.718^2 \approx 7.39$$. (b) $$\tfrac{1}{2.718} \approx 0.368$$. (c) $$\sqrt{2.718} \approx 1.65$$. (d) 1, as for every base. (e) $$e^{3 - 1} = e^2 \approx 7.39$$. (f) $$\tfrac{1}{e^2} \approx \tfrac{1}{7.39} \approx 0.135$$.

**Check.** (b) times (c) squared must give 1, since $$e^{-1} \cdot e^{1/2} \cdot e^{1/2} = e^0$$: $$0.368 \cdot 1.65^2 \approx 1.00$$.

**Answer:** 7.39, 0.368, 1.65, 1, 7.39 and 0.135. The number e obeys every rule of lesson 1.2. It is a base like any other.

</details>

**3.** Simplify. (a) $$e^{2x} \cdot e^{3x}$$   (b) $$\left(e^x\right)^2$$   (c) $$\dfrac{e^x}{e^{-x}}$$   (d) $$\dfrac{e^{x + 1}}{e}$$   (e) $$\sqrt{e^{6x}}$$   (f) True or false: $$e^{a + b} = e^a + e^b$$ for all a and b.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Add the exponents: $$e^{5x}$$. (b) Multiply them: $$e^{2x}$$. (c) Subtract them: $$e^{x - (-x)} = e^{2x}$$. (d) $$e^{x + 1 - 1} = e^x$$. (e) A square root halves the exponent: $$e^{3x}$$. (f) False. With $$a = b = 0$$ the left side is $$e^0 = 1$$ and the right side is $$1 + 1 = 2$$. The true rule is $$e^{a + b} = e^a \cdot e^b$$.

**Check.** Put $$x = 1$$ into (c): $$\tfrac{e}{e^{-1}} = e \cdot e = e^2$$, and the answer $$e^{2x}$$ gives $$e^2$$ as well.

**Answer:** $$e^{5x}$$, $$e^{2x}$$, $$e^{2x}$$, $$e^x$$, $$e^{3x}$$, and false. One counterexample is enough to sink a rule, as in lesson 2.6.

</details>

**4.** Estimate each power with $$1 + x$$, and again with $$1 + x + \tfrac{x^2}{2}$$. Then compare with the calculator, and say which estimates are right to three significant figures. (a) $$e^{0.02}$$   (b) $$e^{-0.03}$$   (c) $$e^{0.1}$$   (d) $$e^{0.5}$$

<details class="check" markdown="1">
<summary>Solution</summary>

| | $$1 + x$$ | $$1 + x + \tfrac{x^2}{2}$$ | Calculator |
| --- | --- | --- | --- |
| $$e^{0.02}$$ | 1.02 | 1.0202 | 1.02020 |
| $$e^{-0.03}$$ | 0.97 | 0.97045 | 0.97045 |
| $$e^{0.1}$$ | 1.1 | 1.105 | 1.10517 |
| $$e^{0.5}$$ | 1.5 | 1.625 | 1.64872 |

To three significant figures the true values are 1.02, 0.970, 1.11 and 1.65. Two terms are right for (a) and (b) and wrong for (c) and (d). Three terms are right for (a), (b) and (c), and still wrong for (d), where they give 1.625.

**Check.** The miss of two terms should be near $$\tfrac{x^2}{2}$$. For (c): $$1.10517 - 1.1 = 0.0052$$, and $$\tfrac{0.1^2}{2} = 0.005$$. For (d): $$1.64872 - 1.5 = 0.149$$, and $$\tfrac{0.5^2}{2} = 0.125$$.

**Answer:** for exponents of a few hundredths, $$1 + x$$ is enough. At 0.1 the third term is needed, and at 0.5 even three terms miss the third figure.

</details>

**5.** (a) $$P(t) = 200\,e^{0.3\,t}$$. By what percentage does P grow in one unit of time, and what is its doubling time? (b) $$Q(t) = 50\,e^{-0.5\,t}$$. What share does Q lose in one unit of time? What are its time constant and its half-life?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The factor per unit is $$e^{0.3} \approx 1.350$$: growth by 35.0%, not by 30%. The doubling time is $$\tfrac{0.693}{0.3} = 2.31$$ units.

(b) The factor per unit is $$e^{-0.5} \approx 0.6065$$: a loss of 39.3%, not of 50%. The time constant is $$\tfrac{1}{0.5} = 2$$ units, and the half-life is $$0.693 \cdot 2 \approx 1.39$$ units.

**Check.** (a) $$e^{0.3 \cdot 2.31} = e^{0.693} \approx 2.00$$. (b) Half is lost in 1.39 units, so less than half must be lost in 1 unit, and 39.3% is.

**Answer:** P grows by 35% per unit and doubles every 2.31 units. Q loses 39.3% per unit, has the time constant 2 and the half-life 1.39.

</details>

### In the wild

**6.** A deposit of 2,000 earns 6% a year for 5 years. (a) Find the balance with interest paid yearly, monthly and continuously. (b) A bank that compounds continuously at 6% wants to state one honest yearly percentage. What is it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yearly: $$2{,}000 \cdot 1.06^5 \approx 2{,}000 \cdot 1.338226 = 2{,}676.45$$. Monthly: $$2{,}000 \cdot 1.005^{60} \approx 2{,}000 \cdot 1.34885 = 2{,}697.70$$. Continuously: $$2{,}000 \cdot e^{0.06 \cdot 5} = 2{,}000 \cdot e^{0.3} \approx 2{,}000 \cdot 1.34986 = 2{,}699.72$$.

(b) The factor for one year is $$e^{0.06} \approx 1.0618$$. Continuous compounding at 6% is the same as 6.18% paid once a year.

**Check.** The balances rise in the right order, and the step from monthly to continuous, 2.02, is far smaller than the step from yearly to monthly, 21.25. Three terms give $$e^{0.06} \approx 1 + 0.06 + 0.0018 = 1.0618$$.

**Answer:** 2,676.45, 2,697.70 and 2,699.72. The honest yearly rate is 6.18%.

</details>

**7.** In a lake, the light that reaches the depth d metres is $$I(d) = I_0\,e^{-0.2\,d}$$. (a) What share of the light at the surface is left at 1 m, at 5 m and at 10 m? (b) Water plants need about 1% of the surface light. Down to which depth can they grow? (c) A diver reasons: "18% is lost in the first metre, so after six metres it is dark." What is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$e^{-0.2} \approx 0.819$$, $$e^{-1} \approx 0.368$$ and $$e^{-2} \approx 0.135$$: 81.9%, 36.8% and 13.5%.

(b) Find the exponent that gives 0.01. $$e^{-4} \approx 0.0183$$ is too much and $$e^{-5} \approx 0.0067$$ too little, so $$0.2\,d$$ lies between 4 and 5. Trying further: $$e^{-4.6} \approx 0.01005$$. So $$0.2\,d \approx 4.6$$ and $$d \approx 23$$ m.

(c) The diver subtracts 18 points per metre. Each metre removes 18% of the light that reaches it, not 18% of the light at the surface. At 6 m, $$e^{-1.2} \approx 30\%$$ is left.

**Check.** The 5 m in (a) is the depth at which the exponent is −1. It plays the part of the time constant, and by the table of Step 7 less than 1% is left after 5 such lengths, 25 m. That agrees with 23 m.

**Answer:** 81.9%, 36.8% and 13.5%. Plants can grow down to about 23 m. The loss is a factor per metre, not an amount per metre.

</details>

**8.** Caesium-137 has a half-life of 30.1 years. (a) Find its decay constant and its time constant. (b) What share decays in one year? (c) What share of the caesium-137 released in an accident is still there 40 years later? Work it with e, and check it with the half-life.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\lambda = \tfrac{0.693}{30.1} \approx 0.0230$$ per year, and $$\tau = \tfrac{1}{\lambda} = \tfrac{30.1}{0.693} \approx 43.4$$ years.

(b) The exponent 0.0230 is small: $$e^{-0.0230} \approx 1 - 0.0230 + 0.0003 = 0.9773$$. About 2.3% decays in a year. With more digits it is 2.28%, a little less than the 2.30% that λ suggests.

(c) $$\lambda t = \tfrac{0.693}{30.1} \cdot 40 \approx 0.921$$, and $$e^{-0.921} \approx 0.398$$.

**Check.** With the half-life: 40 years are $$\tfrac{40}{30.1} \approx 1.33$$ half-lives, and $$\left(\tfrac{1}{2}\right)^{1.33} \approx 0.398$$. The two forms of the law agree. And 40 years is a little less than one time constant, so a little more than 36.8% should be left.

**Answer:** the decay constant is 0.0230 per year and the time constant 43.4 years. 2.28% decays in a year, and after 40 years about 40% is still there.

</details>

**9.** Chances that multiply. (a) A server has one chance in 365 of failing on any given day, and the days do not influence each other. What is the chance that it runs a whole year without a failure? Compare with $$\tfrac{1}{e}$$. (b) A program drops 1,000 keys at random into 1,000 slots. Each key misses a given slot with the chance $$\tfrac{999}{1000}$$. About how many slots stay empty? (c) Someone says: "One chance in 365 per day, so one failure a year is certain." Reply in one sentence.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The chance of no failure on one day is $$1 - \tfrac{1}{365}$$, and for 365 days in a row it is $$\left(1 - \tfrac{1}{365}\right)^{365} \approx 0.3674$$. That is close to $$\tfrac{1}{e} \approx 0.3679$$.

(b) A slot stays empty if all 1,000 keys miss it: $$\left(1 - \tfrac{1}{1000}\right)^{1000} \approx 0.3677$$. About 368 of the 1,000 slots stay empty.

(c) The chance of at least one failure is $$1 - 0.367 = 63\%$$, so in more than a third of all years there is no failure at all.

**Check.** Both values are a little below $$\tfrac{1}{e}$$, and the one with the larger n is closer, as it should be for a formula that closes in on $$\tfrac{1}{e}$$ from below.

**Answer:** 36.7% for a year without failure, and about 368 empty slots. "One in n, n tries" gives a chance of about 63%, not a certainty. And in (b), since 368 slots are empty, the 1,000 keys sit in only 632 slots, and many slots hold more than one.

</details>

**10.** Find the mistake. The probe of a thermometer is moved from cold water into a warm bath. The gap between its reading and the temperature of the bath is $$g(t) = g_0\,e^{-t/4}$$, with t in seconds. A technician notes: "Time constant 4 s. So the gap has halved after 4 s and is a quarter after 8 s. I read the value after 8 s." (a) What share of the gap is left after 4 s and after 8 s? (b) After what time has the gap halved? (c) How long must the technician wait for the gap to be under 1%?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) After 4 s the exponent is −1: $$e^{-1} \approx 36.8\%$$. After 8 s it is −2: $$e^{-2} \approx 13.5\%$$. The technician expected 50% and 25%.

(b) The half-life is $$0.693 \cdot 4 \approx 2.8$$ s.

(c) $$e^{-4.6} \approx 0.01$$, as in problem 7. So $$\tfrac{t}{4} = 4.6$$ and $$t \approx 18.4$$ s.

**Check.** After 5 time constants, 20 s, the table of Step 7 gives 0.67%, which is under 1%. And 18.4 s is a little less than 20 s.

**Answer:** 36.8% and 13.5% are left. The gap halves in 2.8 s, and it takes about 18 s to get under 1%. The technician took the time constant for a half-life. The mistake happened to be on the safe side for the first reading, since the gap after 4 s is smaller than expected, and reading after 8 s still leaves an error of 13.5% of the first gap.

</details>

### Stretch

**11.** (a) Work out $$\left(1 - \tfrac{1}{n}\right)^n$$ for $$n = 2$$, 10 and 100. (b) Show that $$1 - \tfrac{1}{n} = \dfrac{1}{1 + \tfrac{1}{n - 1}}$$. (c) Use (b) to explain why $$\left(1 - \tfrac{1}{n}\right)^n$$ closes in on $$\tfrac{1}{e}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$0.5^2 = 0.25$$, $$0.9^{10} \approx 0.3487$$ and $$0.99^{100} \approx 0.3660$$.

(b) $$1 - \dfrac{1}{n} = \dfrac{n - 1}{n}$$, and $$1 + \dfrac{1}{n - 1} = \dfrac{n}{n - 1}$$. One is the other turned upside down.

(c) Write $$m = n - 1$$. By (b),

$$\left(1 - \frac{1}{n}\right)^n = \frac{1}{\left(1 + \frac{1}{m}\right)^{m + 1}} = \frac{1}{\left(1 + \frac{1}{m}\right)^m \cdot \left(1 + \frac{1}{m}\right)}$$

As n grows, so does m. The first factor at the bottom closes in on e, and the second on 1. So the whole closes in on $$\tfrac{1}{e \cdot 1}$$.

**Check.** For $$n = 100$$: $$m = 99$$, and $$\left(1 + \tfrac{1}{99}\right)^{100} \approx 2.732$$, with $$\tfrac{1}{2.732} \approx 0.3660$$. It agrees with (a).

**Answer:** 0.25, 0.3487 and 0.3660, on the way to $$\tfrac{1}{e} \approx 0.3679$$. Shrinking by $$\tfrac{1}{n}$$, n times, is growing by $$\tfrac{1}{n - 1}$$, n times, turned upside down.

</details>

**12.** A calculator gives $$2^{0.001} = 1.000693387$$ and $$3^{0.001} = 1.001099216$$. (a) Find $$\tfrac{b^h - 1}{h}$$ with $$h = 0.001$$ for both bases. (b) Estimate how fast $$2^x$$ rises at $$x = 3$$, in units of height per unit of x. (c) Check (b) with $$2^{3.001} = 8.005547100$$. (d) Compute $$e^{0.693}$$ and $$e^{1.0986}$$, and say what the two constants of (a) are.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{0.000693387}{0.001} \approx 0.6934$$ and $$\tfrac{0.001099216}{0.001} \approx 1.0992$$.

(b) The rate of change is the constant times the value: $$0.6934 \cdot 2^3 \approx 5.55$$ per unit.

(c) $$\tfrac{8.005547100 - 8}{0.001} = 5.5471$$. It agrees.

(d) $$e^{0.693} \approx 2.000$$ and $$e^{1.0986} \approx 3.000$$. The constant of a base b is the rate constant k with $$e^k = b$$. This must be so: $$2^x = e^{0.693\,x}$$, and by Step 5 the rate of change of $$e^{kx}$$ is k times its value.

**Check.** The constant for base 2 is below 1 and that for base 3 is above 1, so the base whose constant is exactly 1 lies between 2 and 3. It is e.

**Answer:** 0.693 and 1.099. $$2^x$$ rises at about 5.55 per unit at $$x = 3$$. Each base carries the constant that turns it into a power of e.

</details>

**13.** From a percentage to a rate constant without logarithms. A quantity grows by 3% per year, so $$e^k = 1.03$$. (a) Use $$e^k \approx 1 + k + \tfrac{k^2}{2}$$ to argue that $$k \approx r - \tfrac{r^2}{2}$$ for a small rate r, and find k for 3%. (b) Do the same for 7%, and use the result for the doubling time. Compare with the rule of 70 and with the true value, 10.24 years. (c) Try the formula for growth by 50%. The true k is 0.405. What went wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) We need $$k + \tfrac{k^2}{2} = r$$. Since k is close to r, the small term $$\tfrac{k^2}{2}$$ is close to $$\tfrac{r^2}{2}$$, and so $$k \approx r - \tfrac{r^2}{2}$$. For $$r = 0.03$$: $$k \approx 0.03 - 0.00045 = 0.02955$$.

(b) For $$r = 0.07$$: $$k \approx 0.07 - 0.00245 = 0.06755$$. The doubling time is $$\tfrac{0.693}{0.06755} \approx 10.26$$ years. The rule of 70 gives 10, and the true value is 10.24.

(c) $$k \approx 0.5 - 0.125 = 0.375$$, against the true 0.405. The formula came from three terms of the sum for $$e^k$$, and those are good only for small k. At 0.4 the fourth term, $$\tfrac{k^3}{6} \approx 0.011$$, matters.

**Check.** For (a), put k back: $$1 + 0.02955 + \tfrac{0.02955^2}{2} = 1.029987$$, which is 1.03 to five figures. The calculator has $$e^{0.02955} = 1.029991$$.

**Answer:** $$k \approx 0.0296$$ for 3% and 0.0676 for 7%, with a doubling time of 10.26 years. The rate constant is always a little smaller than the percentage per step, by about $$\tfrac{r^2}{2}$$. That is the reason why the rule of 70 gives doubling times that are too short from about 2% on, and why it drifts further as the rate grows. (Below 2% it is a touch too long, because 70 is a little more than 69.3.) For large rates the shortcut fails, and the logarithm of the next lesson is needed.

</details>

## In a paper

A neural network that sorts pictures into classes ends by computing one number per class, called a logit. The numbers can be anything, positive or negative. They have to be turned into probabilities: positive numbers that add up to 1. The standard tool for that is built from powers of e. G. Hinton, O. Vinyals and J. Dean describe it in "Distilling the Knowledge in a Neural Network" (2015):

> Neural networks typically produce class probabilities by using a "softmax" output layer that converts the logit, $$z_i$$, computed for each class into a probability, $$q_i$$, by comparing $$z_i$$ with the other logits.

Their formula (1), in which exp(x) is another way of writing $$e^x$$ and the sum runs over all the classes:

$$q_i = \frac{\exp(z_i / T)}{\sum_j \exp(z_j / T)}$$

> where T is a temperature that is normally set to 1. Using a higher value for T produces a softer probability distribution over classes.

Read it with this lesson.

- **Why a power of e at all.** $$e^x$$ is positive for every x, so any logit becomes a positive number. Dividing by the sum makes the results add up to 1.
- **"by comparing $$z_i$$ with the other logits".** Divide two of the probabilities. The sums cancel, and the rule of powers leaves $$\tfrac{q_i}{q_j} = e^{(z_i - z_j)/T}$$. A **difference** of two logits becomes a **ratio** of two probabilities. Adding the same number to every logit changes nothing.
- **Why base e and not base 2 or 10.** By Step 4 every base is a power of e: $$b^z = e^{kz}$$. So another base would give the same formula with another temperature, $$T = \tfrac{1}{k}$$. The base is a convention. The temperature is the real choice.

<details class="check" markdown="1">
<summary>Work it: three classes have the logits 2, 1 and 0. Find the three probabilities for T = 1 and for T = 2. What does "softer" mean?</summary>

For $$T = 1$$ the powers are $$e^2 \approx 7.389$$, $$e^1 \approx 2.718$$ and $$e^0 = 1$$, with the sum 11.107.

$$\begin{aligned} q &\approx \frac{7.389}{11.107},\ \frac{2.718}{11.107},\ \frac{1}{11.107} \\[4pt] &\approx 0.665,\ 0.245,\ 0.090 \end{aligned}$$

For $$T = 2$$ the exponents are halved: $$e^1 \approx 2.718$$, $$e^{0.5} \approx 1.649$$ and $$e^0 = 1$$, with the sum 5.367.

$$q \approx 0.506,\ 0.307,\ 0.186$$

Each set adds up to 1. At $$T = 1$$ neighbouring classes differ by the factor $$e \approx 2.72$$. At $$T = 2$$ they differ by $$e^{0.5} \approx 1.65$$. "Softer" means that the probabilities are closer together: the order stays, and the ratios shrink. As T grows, every exponent goes to 0, every power to 1, and the three probabilities to one third each.

</details>

## In code

Optional. Nothing later depends on it.

The three roads to e of this lesson, as three short functions.

```python
import math


def compound(rate, times):
    """One unit after a year at `rate`, with interest paid `times` times."""
    return (1 + rate / times) ** times


def layers(x, count):
    """The sum 1 + x + x^2/2 + x^3/6 + ... with `count` terms."""
    total, term = 0.0, 1.0
    for k in range(count):
        total += term
        term *= x / (k + 1)
    return total


def slope_constant(base, h=1e-6):
    """(base^h - 1) / h for a small h: the steepness of base^x at x = 0."""
    return (base**h - 1) / h


if __name__ == "__main__":
    print([round(compound(1, n), 5) for n in (1, 12, 365, 10**6)])
    print([round(layers(1, n), 5) for n in (3, 5, 8, 12)], round(math.e, 5))
    print([round(slope_constant(b), 4) for b in (2, math.e, 3)])
    print(round(layers(0.4, 6), 6), round(math.exp(0.4), 6))
    print(round(10_000 * compound(0.12, 365), 2), round(10_000 * math.exp(0.12), 2))
```

```text
[2.0, 2.61304, 2.71457, 2.71828]
[2.5, 2.70833, 2.71825, 2.71828] 2.71828
[0.6931, 1.0, 1.0986]
1.491819 1.491825
11274.75 11274.97
```

The first two lines are the two tables of Steps 1 and 2: a million payments against twelve layers. The third line is the table of Step 5 with a much smaller step. The fourth is Example 1, and the last is banks C and D of the opening.

**Task.** Write `softmax(logits, temperature)` for the formula of the paper above. Run it on the logits 2, 1, 0 at the temperatures 1, 2, 100 and 0.1. Then add 5 to every logit and run it again at temperature 1.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
import math


def softmax(logits, temperature=1.0):
    """Probabilities from logits: powers of e, divided by their sum."""
    powers = [math.exp(z / temperature) for z in logits]
    total = sum(powers)
    return [p / total for p in powers]


if __name__ == "__main__":
    for temperature in (1, 2, 100, 0.1):
        print(temperature, [round(q, 3) for q in softmax([2, 1, 0], temperature)])
    print([round(q, 3) for q in softmax([7, 6, 5])])
    print(round(sum(softmax([2, 1, 0], 2)), 12))
```

```text
1 [0.665, 0.245, 0.09]
2 [0.506, 0.307, 0.186]
100 [0.337, 0.333, 0.33]
0.1 [1.0, 0.0, 0.0]
[0.665, 0.245, 0.09]
1.0
```

A high temperature flattens the probabilities towards one third each. A low temperature puts nearly everything on the largest logit, since the ratio between neighbours is then $$e^{10}$$, about 22,000. Adding 5 to every logit multiplies every power by $$e^5$$, top and bottom, and changes nothing. Only the differences count.

</details>
