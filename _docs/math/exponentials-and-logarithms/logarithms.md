---
title: "Logarithms"
description: "A logarithm is an exponent: the answer to the question which power of the base gives this number. You learn to read and write logarithms in both directions, to evaluate and estimate them without a calculator, to tell the three bases apart that papers use, to see what has no logarithm, and to solve for an unknown exponent with ln."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/exponentials-and-logarithms/the-number-e/
next:
  - /math/exponentials-and-logarithms/laws-of-logarithms/
---

## The problem

A laboratory dates a bone by its carbon-14, as in [lesson 4.1](/math/exponentials-and-logarithms/exponential-growth-and-decay/). The half-life is 5,730 years, and the share that is left after n half-lives is $$\left(\tfrac{1}{2}\right)^n$$.

A beam with 25% was easy: $$\tfrac{1}{4}$$ is $$\left(\tfrac{1}{2}\right)^2$$, so two half-lives. A beam with 71% worked as well, since 0.707 happens to be $$\left(\tfrac{1}{2}\right)^{1/2}$$. Both answers were recognised, not calculated.

The bone has 38%.

$$\left(\tfrac{1}{2}\right)^n = 0.38$$

Every tool of Stage 1 fails on this equation. Dividing, subtracting and taking roots all move things around the unknown, and here the unknown is the exponent itself. To undo $$n^2 = 0.38$$ you would take a square root. To undo $$\left(\tfrac{1}{2}\right)^n = 0.38$$ there is no root to take.

What is left is what the last two lessons did again and again: guess and bracket. One half-life leaves 0.5, and two leave 0.25, so n lies between 1 and 2. $$0.5^{1.5} \approx 0.354$$ is too little, so n is below 1.5. $$0.5^{1.4} \approx 0.379$$ is very close. The bone has been dead for about 1.4 half-lives, 8,000 years.

That works, and it is slow, and it had to be done from scratch for the doubling time of 5%, for the exponent of e that gives 2, and for the depth at which 1% of the light is left. Each time the question was the same.

**Which exponent turns this base into that number? Is there a function that answers it directly, and how do you work with it?**

## Building the idea

### Step 1: A name for the exponent

The question "which exponent turns the base b into the number y?" has exactly one answer for every positive y, by lesson 4.1. (Here and from now on the base b is positive and not 1. Every power of 1 is 1, so with that base the question has no answer, or too many.) An answer that always exists and is unique deserves a name. It is called the **logarithm of y to the base b**.

$$\log_b y = \text{the exponent that b needs to give y}$$

Read $$\log_2 8$$ as "log base 2 of 8", and think "2 to the what is 8?". The answer is 3.

| Question | In symbols | Answer | Because |
| --- | --- | --- | --- |
| 2 to the what is 8? | $$\log_2 8$$ | 3 | $$2^3 = 8$$ |
| 10 to the what is 1,000? | $$\log_{10} 1{,}000$$ | 3 | $$10^3 = 1{,}000$$ |
| 3 to the what is 81? | $$\log_3 81$$ | 4 | $$3^4 = 81$$ |
| 2 to the what is $$\tfrac{1}{4}$$? | $$\log_2 \tfrac{1}{4}$$ | −2 | $$2^{-2} = \tfrac{1}{4}$$ |
| 10 to the what is 0.01? | $$\log_{10} 0.01$$ | −2 | $$10^{-2} = 0.01$$ |
| 4 to the what is 2? | $$\log_4 2$$ | $$\tfrac{1}{2}$$ | $$4^{1/2} = 2$$ |
| 7 to the what is 1? | $$\log_7 1$$ | 0 | $$7^0 = 1$$ |
| 7 to the what is 7? | $$\log_7 7$$ | 1 | $$7^1 = 7$$ |

The whole subject rests on one translation. The two sentences below say the same thing, once as a power and once as a logarithm.

$$b^x = y \qquad\Longleftrightarrow\qquad x = \log_b y$$

<div class="callout callout-tip" markdown="1">
**A logarithm is an exponent.** Whenever a logarithm confuses you, say the sentence: "$$\log_b y$$ is the exponent that b needs to give y." Then write the matching power. Nearly every question about logarithms becomes easy in that form.
</div>

The last two rows of the table hold for every base: $$\log_b 1 = 0$$, since any base to the power 0 is 1, and $$\log_b b = 1$$.

The bone's equation now has an answer that can at least be written down: $$n = \log_{1/2} 0.38$$. Step 6 turns it into a number.

### Step 2: The inverse of the exponential

In the language of [lesson 3.5](/math/functions/inverse-functions/), the logarithm is an inverse function. The exponential $$x \mapsto b^x$$ takes an exponent and returns a number. The logarithm takes the number and returns the exponent. Each undoes the other.

$$\log_b\left(b^x\right) = x \qquad\qquad b^{\log_b y} = y$$

The first says: the exponent that b needs to give $$b^x$$ is x. The second says: b, raised to the exponent that gives y, gives y. Both are the definition, read once from each side. They are the rules by which an exponent is brought down out of a power, and a logarithm is removed.

Lesson 3.5 also said what the graph of an inverse looks like: the mirror image in the line $$y = x$$, with the two coordinates of every point swapped.

{% include figure.html name="log-mirror" caption="The exponential with base 2 and its inverse. The point (3, 8) on one curve says that 2 to the power 3 is 8. Its mirror image (8, 3) on the other says that the logarithm of 8 is 3." %}

Everything about the graph of a logarithm with $$b > 1$$ comes from mirroring the five features of the exponential in lesson 4.1.

| The exponential $$b^x$$ | The logarithm $$\log_b x$$ |
| --- | --- |
| passes through (0, 1) | passes through (1, 0) |
| domain: all real numbers | range: all real numbers |
| range: positive numbers only | domain: positive numbers only |
| the x-axis is an asymptote on the left | the y-axis is an asymptote, downwards |
| rises, ever faster | rises, ever more slowly |

The last row is the character of the function. The exponential is the fastest-growing function you have met, and its inverse is the slowest. A logarithm never stops rising, and it has no ceiling, but it takes its time: $$\log_{10}$$ of a million is 6, and of a million million it is 12.

### Step 3: What has a logarithm

A power of a positive base is positive, whatever the exponent. So no exponent can give 0 or a negative number, and those have **no logarithm**.

| The number y | $$\log_b y$$ for a base $$b > 1$$ | Example with base 10 |
| --- | --- | --- |
| greater than 1 | positive | $$\log_{10} 500 \approx 2.7$$ |
| equal to 1 | 0 | $$\log_{10} 1 = 0$$ |
| between 0 and 1 | negative | $$\log_{10} 0.002 \approx -2.7$$ |
| 0 or negative | does not exist | $$\log_{10} 0$$ and $$\log_{10}(-5)$$ are undefined |

Two confusions sit in this table, and both are worth clearing now.

- A **negative logarithm** does not mean a negative number. It means a number between 0 and 1: a negative exponent turns the base upside down, $$10^{-2.7} \approx 0.002$$.
- $$\log 0$$ is not 0. The number whose logarithm is 0 is 1. As y sinks towards 0, its logarithm sinks without limit, and at 0 itself there is none.

A calculator answers $$\log(-5)$$ with an error message. That message is information: the equation that led there asks for something that the model cannot do. Example 3 follows one such case to its source.

### Step 4: Three bases, and one word for all of them

Any positive number except 1 can be a base. Three are in use.

| Base | Name | Written | Where you meet it |
| --- | --- | --- | --- |
| 10 | common logarithm | $$\log_{10}$$, log, lg | chemistry, engineering, anything in digits or decibels |
| e | natural logarithm | ln, $$\log_e$$, log | mathematics, physics, statistics, machine learning |
| 2 | binary logarithm | $$\log_2$$, lg, lb, log | computer science, information theory |

{% include figure.html name="log-three-bases" caption="The three logarithms in use. All pass through (1, 0), and each reaches the height 1 at its own base: at 2, at e, and at 10. They have the same shape, and Step 6 shows that each is a fixed multiple of the others." %}

Look at the third column again. The bare word **log** appears in all three rows. An engineer who writes log means base 10. A mathematician who writes log usually means base e, and so does nearly every programming language: `log(x)` in Python, C or R is the natural logarithm. A computer scientist who writes log n in the running time of an algorithm means base 2.

So before you calculate with a "log" from a paper, find out which one it is.

1. Look for a statement, often in a section on notation or in a footnote.
2. Test it on a number in the paper. If the paper says that log 2 is 0.69, it is ln. If log 1,000 is 3, it is base 10. If log 8 is 3, it is base 2.
3. Go by the field, as in the table, and treat this as the weakest of the three.

This track writes ln for base e, $$\log_2$$ and $$\log_{10}$$ with the base shown, and never a bare log without saying which.

A few values of ln are worth knowing by heart, as you know a few square roots.

| y | $$\tfrac{1}{e}$$ | $$\tfrac{1}{2}$$ | 1 | 2 | e | 3 | 10 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ln y | −1 | −0.693 | 0 | 0.693 | 1 | 1.099 | 2.303 | 4.605 |

You have met three of them already. The 0.693 is the "exponent of e that gives 2" of [lesson 4.2](/math/exponentials-and-logarithms/the-number-e/), the number in the half-life formula and behind the rule of 70. It has its name now: **ln 2**. The 1.099 was the awkward constant of base 3 in that lesson, and the 4.605 was the exponent that leaves 1% of the light in a lake.

### Step 5: Estimating without a calculator

A logarithm can be bracketed in your head, and often that is all you need.

**Base 10: count the digits.** Put the number between two powers of ten.

{% include figure.html name="log-bracket" caption="4,700 lies between 1,000 and 10,000, so its logarithm to base 10 lies between 3 and 4. The scale is laid out so that the logarithm can be read as a position." %}

$$10^3 < 4{,}700 < 10^4 \qquad\text{so}\qquad 3 < \log_{10} 4{,}700 < 4$$

The exponent of the number in scientific notation is the lower one of the two neighbours: $$4{,}700 = 4.7 \times 10^3$$ gives 3 and 4. It works below 1 as well: $$0.002 = 2 \times 10^{-3}$$ has a logarithm between −3 and −2. For a number above 1, the lower neighbour is the part of the logarithm before the point. For a whole number it is one less than the number of digits. For the part after the point, two anchors go a long way.

- $$\log_{10} 2 \approx 0.30$$. This follows from $$2^{10} = 1{,}024 \approx 10^3$$: if $$2 = 10^x$$, then $$2^{10} = 10^{10x} \approx 10^3$$, so $$x \approx 0.3$$.
- $$\log_{10} 3 \approx 0.48$$, since $$3^2 = 9$$ is just under 10, and so $$10^{0.5} \approx 3.16$$ is just over 3.

Other numbers follow from these two. 5 is 10 divided by 2, so its exponent is $$1 - 0.30 = 0.70$$. And 4.7 is a little under 5, so $$\log_{10} 4{,}700$$ is a little under 3.7. The calculator has 3.672.

**Base 2: count the doublings.** $$2^{10} = 1{,}024$$ gives $$\log_2 1{,}000 \approx 10$$, then $$\log_2$$ of a million is about 20 and of a thousand million about 30. For a number in between, put it between powers of 2: $$64 < 100 < 128$$, so $$\log_2 100$$ is between 6 and 7.

**Base e: use the anchors of Step 4.** $$e^2 \approx 7.4$$ and $$e^3 \approx 20$$, so ln 10 lies between 2 and 3, and it is 2.303.

For numbers close to 1 there is a rule that needs no table. Lesson 4.2 found $$e^x \approx 1 + x$$ for small x. Read backwards, it says which exponent gives $$1 + x$$.

$$\ln(1 + x) \approx x \qquad \text{for small } x$$

| x | −0.1 | −0.05 | 0.01 | 0.05 | 0.1 | 0.5 |
| --- | --- | --- | --- | --- | --- | --- |
| $$\ln(1 + x)$$ | −0.1054 | −0.0513 | 0.00995 | 0.0488 | 0.0953 | 0.405 |

For a few percent the rule is excellent, at 10% it is off by a twentieth, and at 50% it has broken down. The true value is always a little below x.

### Step 6: The logarithm finds the rate constant, and solves the equation

Lesson 4.2 showed that every exponential can be written with e: $$b^t = e^{kt}$$, where k is the number with $$e^k = b$$. That lesson could only find k by trial. Now it is one key.

$$e^k = b \qquad\Longleftrightarrow\qquad k = \ln b$$

$$b^t = e^{t \cdot \ln b}$$

Growth by 5% a step has the rate constant $$\ln 1.05 \approx 0.0488$$. A loss of 20% a step has $$\ln 0.8 \approx -0.223$$. A half-life H has the decay constant $$\tfrac{\ln 2}{H}$$. The table of lesson 4.2 that was read "in both directions" is the table of $$e^x$$ in one direction and of ln in the other.

The same idea solves the equation of the opening. Take any equation with the unknown in the exponent.

$$b^x = y$$

Write the left side with e, as above: $$e^{x \cdot \ln b} = y$$. Now ask the defining question, "e to the what is y?" The exponent on the left must be ln y.

$$x \cdot \ln b = \ln y \qquad\text{so}\qquad x = \frac{\ln y}{\ln b}$$

<div class="callout callout-tip" markdown="1">
**The recipe for an unknown exponent.** If $$b^x = y$$, then $$x = \dfrac{\ln y}{\ln b}$$. In words: the logarithm of the number, divided by the logarithm of the base. It is also how to get a logarithm to any base out of a calculator that only has ln: $$\log_b y = \dfrac{\ln y}{\ln b}$$.
</div>

For the bone: $$n = \dfrac{\ln 0.38}{\ln 0.5} = \dfrac{-0.9676}{-0.6931} \approx 1.396$$ half-lives, and $$1.396 \cdot 5{,}730 \approx 8{,}000$$ years. Both logarithms are negative, since both numbers are below 1, and the quotient is positive.

The recipe also explains the caption of the last figure. For a fixed base, $$\log_b y$$ is ln y divided by the constant ln b. So every logarithm is the natural logarithm, rescaled: $$\log_2 y = \tfrac{\ln y}{0.693}$$ and $$\log_{10} y = \tfrac{\ln y}{2.303}$$. The next lesson returns to this under the name "change of base", together with the laws for logarithms of products and powers.

### Step 7: What a logarithm counts

So far the logarithm is the inverse of something. It also has a meaning by itself, and this meaning is why it is everywhere.

$$\begin{aligned} &\log_b y \text{ counts how many factors of } b \\[4pt] &\quad \text{it takes to build } y \text{, starting from 1.} \end{aligned}$$

$$\log_2 y$$ counts doublings. $$\log_{10} y$$ counts factors of ten, which is to say places of digits. The count need not be whole: $$\log_{10} 4{,}700 \approx 3.67$$ says "three factors of ten, and two thirds of the way to the fourth".

{% include figure.html name="log-ladder" caption="A logarithm turns steps of multiplying into steps of adding. Each factor of 10 in the number is one more in its logarithm to base 10." %}

This is the property that the rest of the stage uses.

> Multiplying the number by b **adds 1** to its logarithm to base b. Equal **ratios** of numbers are equal **differences** of logarithms.

The second sentence is the first one for any factor. A factor c is itself some power of b, say $$c = b^d$$. Multiplying by it adds d to the exponent, whatever the exponent was before. So a factor c always adds the same amount, $$\log_b c$$.

A few consequences, each of which is a common use.

- **Sizes that span many factors of ten** become manageable. The number of atoms in a gram of carbon is about $$5 \times 10^{22}$$, and its $$\log_{10}$$ is 22.7. Scales for sound, earthquakes and acidity are logarithms for this reason, and lesson 4.7 is about them.
- **"How many times can I halve this?"** is $$\log_2$$. A search that halves a sorted list at every look needs about $$\log_2 n$$ looks for n entries: 20 looks for a million entries, and only 30 for a thousand million.
- **"How many digits?"** is $$\log_{10}$$, and "how many bits?" is $$\log_2$$. A number n needs about $$\log_2 n$$ binary digits.
- **Slow growth.** Since each +1 in the logarithm costs a whole factor of b in the number, a $$\log_{10}$$ of 100 is beyond anything that can be counted: $$10^{100}$$ is more than the number of atoms in the visible universe, which is about $$10^{80}$$.

### Step 8: Differences of logarithms are relative changes

Combine Steps 5 and 7. If a quantity grows by a small percentage, from y to $$y \cdot (1 + x)$$, its natural logarithm goes up by $$\ln(1 + x)$$, which is close to x.

> A change of 0.01 in ln y is a change of about 1% in y, whatever the size of y.

A share price that goes from 40 to 42 and a national income that goes from 2.0 to 2.1 million million have both moved by 5%, and both have moved by about 0.049 in ln. On a logarithm, equal steps mean equal percentages. This is why economists and data scientists so often take the logarithm of a quantity before doing anything else with it, and why a difference of logarithms in a paper should be read as "the ratio of the two things".

The reading holds for small changes. A step of 0.7 in ln is a doubling, not growth by 70%, and a step of 2.3 is a factor of ten.

## Why it works

**Why the logarithm is a function.** By lesson 4.1, $$b^x$$ with $$b > 1$$ rises on its whole domain, so two different exponents never give the same number. And it takes every positive value. So for each positive y there is exactly one exponent x with $$b^x = y$$: one input, one output. In the words of lesson 3.5, the exponential passes the horizontal line test, and its inverse exists on the whole of its range, the positive numbers.

**Why the two cancelling rules hold.** They are the definition. $$\log_b(b^x)$$ asks: which exponent does b need to give $$b^x$$? It needs x. And $$b^{\log_b y}$$ raises b to the exponent that gives y, so the result is y.

**Why 0 and negative numbers have no logarithm.** The range of $$b^x$$ is the set of positive numbers. A number outside the range of a function is outside the domain of its inverse.

**Why the recipe works.** In $$b^x = y$$, replace b by $$e^{\ln b}$$, which is b by the second cancelling rule. The power of a power multiplies the exponents: $$\left(e^{\ln b}\right)^x = e^{x \ln b}$$. So $$e^{x \ln b} = y$$, and by the definition the exponent is $$\ln y$$. Nothing in this used the special nature of e. With any other base c in its place the same steps give $$x = \tfrac{\log_c y}{\log_c b}$$, and that is why the recipe works with the $$\log_{10}$$ key as well.

**Why $$\ln(1 + x) \approx x$$.** The exponential and the logarithm are mirror images in the line $$y = x$$. Near (0, 1) the exponential $$e^x$$ runs along the line $$1 + x$$ of slope 1. Its mirror image, near (1, 0), runs along the mirror image of that line, which also has slope 1: an input of $$1 + x$$ gives an output near x. The exponential bends away upwards from its line, so the logarithm bends away downwards from its line, and $$\ln(1 + x)$$ is always a little less than x.

**Why a logarithm grows so slowly.** To raise $$\log_b y$$ by 1, y has to be multiplied by b. To raise it by 1 again, y has to be multiplied by b again, from a starting point that is already b times larger. Each equal step up costs b times as much as the step before.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Everything here comes from one sentence: a logarithm is the exponent that the base needs. If you forget whether log 1 is 0 or 1, ask "base to the what is 1?". If you forget the recipe for an unknown exponent, write the base as e to its own ln and compare exponents.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Exact values without a calculator

Find (a) $$\log_2 32$$   (b) $$\log_{10} 0.001$$   (c) $$\log_9 27$$   (d) $$\log_8 \tfrac{1}{4}$$   (e) $$\ln\left(e^5\right)$$   (f) $$\ln \tfrac{1}{\sqrt{e}}$$

**Asked.** Six exponents.

**Plan.** Each time, say the question as "base to the what is the number?", and write the number as a power of the base. Where the number is not an obvious power of the base, write **both** as powers of one smaller number and compare exponents.

**Work.**

(a) $$32 = 2^5$$, so the answer is 5.

(b) $$0.001 = 10^{-3}$$, so the answer is −3.

(c) 27 is not a whole power of 9, but both are powers of 3. The question $$9^x = 27$$ becomes $$\left(3^2\right)^x = 3^3$$, that is $$3^{2x} = 3^3$$. So $$2x = 3$$ and $$x = \tfrac{3}{2}$$.

(d) Both are powers of 2: $$\left(2^3\right)^x = 2^{-2}$$, so $$3x = -2$$ and $$x = -\tfrac{2}{3}$$.

(e) The exponent that e needs to give $$e^5$$ is 5. This is the first cancelling rule.

(f) $$\tfrac{1}{\sqrt{e}} = e^{-1/2}$$, so the answer is $$-\tfrac{1}{2}$$.

**Close.** **Check.** Turn each answer back into a power. (c) $$9^{3/2} = \left(\sqrt{9}\right)^3 = 27$$. (d) $$8^{-2/3} = \tfrac{1}{\left(\sqrt[3]{8}\right)^2} = \tfrac{1}{4}$$. The signs fit Step 3: the numbers below 1, in (b), (d) and (f), have negative logarithms.

**Answer:** 5, −3, $$\tfrac{3}{2}$$, $$-\tfrac{2}{3}$$, 5 and $$-\tfrac{1}{2}$$. Evaluating a logarithm exactly is the art of writing the number as a power of the base.

### Example 2: The city's water, without bracketing

In lesson 4.1 a city's water use was $$40 \cdot 1.035^t$$ million cubic metres after t years, and the supply could deliver 100. Bracketing showed that the limit is reached "during the 27th year". Find the time directly, and the time at which the use has doubled.

**Asked.** The t with $$40 \cdot 1.035^t = 100$$, and the t with $$1.035^t = 2$$.

**Plan.** Get the power alone on one side. Then use the recipe: the logarithm of the number, divided by the logarithm of the base. Estimate first.

<details class="check" markdown="1">
<summary>Your move: isolate the power, and estimate the answer from the rule of 70. Then open.</summary>

Divide by 40: $$1.035^t = 2.5$$.

The doubling time is about $$\tfrac{70}{3.5} = 20$$ years. A factor of 2.5 is more than one doubling and less than two, so t lies between 20 and 40, and nearer to 20.

</details>

<details class="check" markdown="1">
<summary>Your move: apply the recipe to both questions. Then open.</summary>

$$t = \frac{\ln 2.5}{\ln 1.035} = \frac{0.9163}{0.03440} \approx 26.6 \text{ years}$$

For the doubling time the number is 2 instead of 2.5.

$$t = \frac{\ln 2}{\ln 1.035} = \frac{0.6931}{0.03440} \approx 20.1 \text{ years}$$

Notice the bottom line: $$\ln 1.035 \approx 0.0344$$, a little less than 0.035, as Step 5 promised.

</details>

<details class="check" markdown="1">
<summary>Your move: close. Check and answer. Then open.</summary>

**Check.** Put the answer back: $$1.035^{26.6} \approx 2.497$$, and $$40 \cdot 2.497 \approx 99.9$$. The answer lies between years 26 and 27, where lesson 4.1 put it, and the doubling time of 20.1 years is the value in that lesson's table.

**Answer:** the limit is reached after about 26.6 years, and the use doubles in 20.1 years. What took a table and four trial powers in lesson 4.1 is now one division. The rule of 70 is this division with the top rounded to 0.70 and the bottom replaced by the rate.

</details>

### Example 3: Off the happy path. The equation with no answer

In lesson 4.1 a cup of coffee in a room at 20 °C had the temperature $$T(t) = 20 + 70 \cdot 0.8^{t/5}$$ after t minutes. A student is asked when the coffee is at 25 °C, and then when it is at 15 °C. For the second question the calculator shows an error. The student looks at the keystrokes, sees a minus sign under the logarithm, decides it was a slip, removes it and reports "59 minutes".

Find both times.

**Asked.** The t with $$T(t) = 25$$, and the t with $$T(t) = 15$$.

**Plan.** Isolate the power $$0.8^{t/5}$$. Before taking a logarithm, look at the number on the other side.

Here is the plan. Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work, for 25 °C.** $$20 + 70 \cdot 0.8^{t/5} = 25$$ gives $$70 \cdot 0.8^{t/5} = 5$$, so $$0.8^{t/5} = \tfrac{1}{14}$$.

$$\begin{aligned} &\frac{t}{5} = \frac{\ln\frac{1}{14}}{\ln 0.8} = \frac{-2.639}{-0.2231} \approx 11.83 \\[4pt] &\text{so}\quad t \approx 59.1 \text{ minutes} \end{aligned}$$

**The wrong turn, for 15 °C.** The same steps give $$70 \cdot 0.8^{t/5} = -5$$, so

$$0.8^{t/5} = -\tfrac{1}{14}$$

The recipe now asks for $$\ln\left(-\tfrac{1}{14}\right)$$, and the calculator refuses. The student removed the minus sign and computed $$\tfrac{\ln(1/14)}{\ln 0.8}$$ again. That is the answer to the first question. The coffee is at 25 °C after 59 minutes, not at 15 °C.

*How to notice:* the error message was right, and it was the answer. A power of a positive base is never negative, so $$0.8^{t/5} = -\tfrac{1}{14}$$ has no solution. Look at the number before you take its logarithm. If it is zero or negative, do not repair the keystrokes. Go back and ask what the equation was asking for.

Here it asked when a cup of coffee in a room at 20 °C will be at 15 °C. It will not be. The model falls towards 20 and stays above it.

**Check.** $$T(59.1) = 20 + 70 \cdot 0.8^{11.83} \approx 20 + 70 \cdot 0.0714 \approx 25.0$$. And asking for the level itself, $$T = 20$$, gives $$0.8^{t/5} = 0$$, which needs the logarithm of 0. That does not exist either: the coffee comes as close to 20 °C as you like and is never exactly there.

**Answer:** the coffee is at 25 °C after about 59 minutes, and it is never at 15 °C. An undefined logarithm in the middle of a calculation is nearly always the mathematics reporting that a quantity is being asked to go where it cannot go: below its level, below zero, or back before its start.

{% include figure.html name="exp-coffee" caption="The solid curve is the model. It crosses 25 °C near one hour, and it has no point at 15 °C." %}

</details>

## What people get wrong

- **"$$\log_2 8 = 4$$, since 8 divided by 2 is 4."** A logarithm counts factors, it does not divide. $$\log_2 8 = 3$$, since three factors of 2 make 8. *How to notice:* say "2 to the what is 8?" and check $$2^4 = 16$$.
- **"log 0 = 0."** $$\log 1 = 0$$. The logarithm of 0 does not exist. *How to notice:* "base to the what is 0?" has no answer, and "base to the what is 1?" has the answer 0.
- **"A negative logarithm belongs to a negative number."** It belongs to a number between 0 and 1. Negative numbers have no logarithm at all. *How to notice:* $$10^{-2}$$ is 0.01, not −100.
- **"log means base 10."** It depends on who is writing. In most mathematics, statistics and machine learning papers, and in most programming languages, log is the natural logarithm. *How to notice:* test it on a number in the source, as in Step 4.
- **"ln is something other than a logarithm."** ln is $$\log_e$$, the logarithm to the base e. *How to notice:* ln e = 1, as $$\log_b b = 1$$ for every base.
- **"$$\log(a + b) = \log a + \log b$$."** There is no rule for the logarithm of a sum. *How to notice:* try $$a = b = 1$$ with base 10: the left side is $$\log_{10} 2 \approx 0.3$$ and the right side is $$0 + 0$$. The true rule is about products, and the next lesson is about it.
- **"Twice the number has twice the logarithm."** Doubling the number **adds** a constant, $$\log_b 2$$. To double the logarithm you must square the number. *How to notice:* $$\log_{10} 100 = 2$$ and $$\log_{10} 200 \approx 2.3$$, while $$\log_{10} 10{,}000 = 4$$.
- **"The calculator shows an error, so I mistyped."** Perhaps. Or the equation has no solution. *How to notice:* look at the sign of the number under the logarithm, and ask what the model can reach.

## Your turn

Thirteen problems. For each logarithm, say the question first: "base to the what is the number?" Estimate before you reach for the calculator, and look at the sign of a number before you take its logarithm.

### Warm-up

**1.** Translate each sentence into the other form. (a) $$2^5 = 32$$   (b) $$10^{-3} = 0.001$$   (c) $$5^0 = 1$$   (d) $$e^{1.386} \approx 4$$   (e) $$\log_7 49 = 2$$   (f) $$\log_{10} 0.1 = -1$$   (g) $$\ln 1 = 0$$   (h) $$\log_4 8 = \tfrac{3}{2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

A power $$b^x = y$$ becomes $$\log_b y = x$$, and back.

(a) $$\log_2 32 = 5$$. (b) $$\log_{10} 0.001 = -3$$. (c) $$\log_5 1 = 0$$. (d) $$\ln 4 \approx 1.386$$. (e) $$7^2 = 49$$. (f) $$10^{-1} = 0.1$$. (g) $$e^0 = 1$$. (h) $$4^{3/2} = 8$$.

**Check.** For (h): $$4^{3/2} = \left(\sqrt{4}\right)^3 = 2^3 = 8$$. For (d): ln 4 should be twice ln 2, since $$4 = 2^2$$ needs twice the exponent, and $$2 \cdot 0.693 = 1.386$$.

**Answer:** as listed. In every pair the base stays the base, and the exponent and the logarithm are the same number.

</details>

**2.** Find each value exactly, without a calculator. (a) $$\log_2 64$$   (b) $$\log_3 \tfrac{1}{9}$$   (c) $$\log_{10} 10^7$$   (d) $$\log_5 \sqrt{5}$$   (e) $$\log_2 0.125$$   (f) $$\ln e^3$$   (g) $$\log_{16} 8$$   (h) $$\log_{1/2} 8$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$64 = 2^6$$: 6. (b) $$\tfrac{1}{9} = 3^{-2}$$: −2. (c) 7. (d) $$\sqrt{5} = 5^{1/2}$$: $$\tfrac{1}{2}$$. (e) $$0.125 = \tfrac{1}{8} = 2^{-3}$$: −3. (f) 3.

(g) Both are powers of 2: $$\left(2^4\right)^x = 2^3$$ gives $$4x = 3$$, so $$x = \tfrac{3}{4}$$.

(h) $$\left(\tfrac{1}{2}\right)^x = 8$$ is $$2^{-x} = 2^3$$, so $$x = -3$$.

**Check.** (g) $$16^{3/4} = \left(\sqrt[4]{16}\right)^3 = 2^3 = 8$$. (h) $$\left(\tfrac{1}{2}\right)^{-3} = 2^3 = 8$$.

**Answer:** 6, −2, 7, $$\tfrac{1}{2}$$, −3, 3, $$\tfrac{3}{4}$$ and −3. With a base below 1, as in (h), a number above 1 has a negative logarithm: the table of Step 3 is turned round.

</details>

**3.** Without a calculator, find the two neighbouring whole numbers that each logarithm lies between. (a) $$\log_{10} 4{,}700$$   (b) $$\log_2 100$$   (c) $$\log_{10} 0.03$$   (d) $$\ln 10$$   (e) $$\log_3 200$$   (f) $$\log_2 \tfrac{1}{1000}$$

<details class="check" markdown="1">
<summary>Solution</summary>

Put the number between two neighbouring powers of the base.

(a) $$10^3 < 4{,}700 < 10^4$$: between 3 and 4. (b) $$2^6 = 64 < 100 < 128 = 2^7$$: between 6 and 7. (c) $$10^{-2} = 0.01 < 0.03 < 0.1 = 10^{-1}$$: between −2 and −1. (d) $$e^2 \approx 7.4 < 10 < 20.1 \approx e^3$$: between 2 and 3. (e) $$3^4 = 81 < 200 < 243 = 3^5$$: between 4 and 5. (f) $$2^{10} = 1{,}024$$, so $$\tfrac{1}{1000}$$ is a little more than $$2^{-10}$$ and less than $$2^{-9}$$: between −10 and −9.

**Check.** The calculator has 3.67, 6.64, −1.52, 2.30, 4.82 and −9.97. Each lies in its bracket.

**Answer:** (3, 4), (6, 7), (−2, −1), (2, 3), (4, 5) and (−10, −9).

</details>

**4.** Which of these exist? For those that do, say without a calculator whether they are positive, negative or zero. (a) $$\log_{10}(-100)$$   (b) $$\log_2 0$$   (c) $$\ln 0.5$$   (d) $$\log_{10} 10^{-9}$$   (e) $$\ln(-e)$$   (f) $$\log_5 1$$   (g) $$\log_2 1.0001$$

<details class="check" markdown="1">
<summary>Solution</summary>

Only positive numbers have a logarithm. With a base above 1, numbers above 1 have a positive logarithm and numbers between 0 and 1 a negative one.

(a) Does not exist. (b) Does not exist. (c) Exists and is negative: it is −0.693. (d) Exists and is negative: it is −9. A tiny positive number is still positive. (e) Does not exist. (f) Zero. (g) Exists and is positive, though very small.

**Check.** For (g), Step 5 gives $$\ln 1.0001 \approx 0.0001$$, and $$\log_2$$ of it is that divided by 0.693, about 0.00014.

**Answer:** (a), (b) and (e) do not exist. (c) and (d) are negative, (f) is zero and (g) is positive.

</details>

**5.** Solve for x. (a) $$2^x = 128$$   (b) $$10^x = 0.0001$$   (c) $$3^{2x} = 81$$   (d) $$e^x = 1$$   (e) $$\log_2 x = 5$$   (f) $$\log_{10} x = -2$$   (g) $$\ln x = 0$$   (h) $$\log_x 64 = 3$$

<details class="check" markdown="1">
<summary>Solution</summary>

In (a) to (d) the unknown is an exponent: take the logarithm. In (e) to (g) the unknown is inside a logarithm: write the power.

(a) $$x = \log_2 128 = 7$$. (b) $$x = \log_{10} 0.0001 = -4$$. (c) $$2x = \log_3 81 = 4$$, so $$x = 2$$. (d) $$x = \ln 1 = 0$$.

(e) $$x = 2^5 = 32$$. (f) $$x = 10^{-2} = 0.01$$. (g) $$x = e^0 = 1$$.

(h) Here the base is unknown: $$x^3 = 64$$, so $$x = 4$$.

**Check.** (c) $$3^{2 \cdot 2} = 3^4 = 81$$. (h) $$4^3 = 64$$.

**Answer:** 7, −4, 2, 0, 32, 0.01, 1 and 4. The three letters in $$b^x = y$$ can each be the unknown. Finding y is a power, finding b is a root, and finding x is a logarithm.

</details>

### In the wild

**6.** A sorted list of names is searched by opening it in the middle, seeing which half the name is in, and repeating on that half. (a) At most how many looks are needed for 1,000,000 names? (b) For 1,000,000,000 names? (c) The list doubles in size. How many more looks are needed? (d) A second method reads the list from the front, one name per look. For a million names, how many times more looks does it need in the worst case?

<details class="check" markdown="1">
<summary>Solution</summary>

Each look halves the number of names that are still possible. After k looks at most $$\tfrac{n}{2^k}$$ are left, and the search is over when that is down to 1. So k must reach $$\log_2 n$$.

(a) $$\log_2 10^6 \approx 19.93$$: 20 looks. (b) $$\log_2 10^9 \approx 29.9$$: 30 looks. (c) One more: doubling n adds 1 to $$\log_2 n$$. (d) Reading from the front needs up to 1,000,000 looks, which is 50,000 times as many as 20.

**Check.** $$2^{20} = 1{,}048{,}576$$ is just over a million, and $$2^{19} = 524{,}288$$ is not enough. $$2^{30} \approx 1.07 \times 10^9$$.

**Answer:** 20 looks, 30 looks, and one more look for a list of twice the size. A thousand times more data costs ten more looks. This is why a logarithm in the running time of a program is good news.

</details>

**7.** A deposit of 8,000 earns 6% a year, paid once a year. (a) After how many years has it grown to 20,000? Estimate first. (b) How long would it take with continuous compounding at the rate constant 0.06? (c) Why can the rule of 70 not answer (a) directly?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$8{,}000 \cdot 1.06^t = 20{,}000$$ gives $$1.06^t = 2.5$$. Estimate: the doubling time is about $$\tfrac{70}{6} \approx 12$$ years, and 2.5 is between one and two doublings, so between 12 and 24 years.

$$t = \frac{\ln 2.5}{\ln 1.06} = \frac{0.9163}{0.05827} \approx 15.7 \text{ years}$$

(b) $$e^{0.06\,t} = 2.5$$ gives $$0.06\,t = \ln 2.5$$, so $$t = \tfrac{0.9163}{0.06} \approx 15.3$$ years.

(c) The rule of 70 has the number ln 2 built into it. It answers "when has it doubled?" and nothing else. For a factor of 2.5 the top must be $$\ln 2.5 \approx 0.92$$: a "rule of 92".

**Check.** $$1.06^{15.7} \approx 2.50$$. The continuous account is a little faster, as it must be.

**Answer:** about 15.7 years with yearly interest and 15.3 years with continuous interest. With interest paid only at the end of each year, the balance first exceeds 20,000 at the end of year 16.

</details>

**8.** The activity of a radioactive tracer falls from 600 to 450 counts per minute in 5 hours. Find its half-life. Estimate first whether it is more or less than 5 hours.

<details class="check" markdown="1">
<summary>Solution</summary>

In 5 hours the activity is multiplied by $$\tfrac{450}{600} = 0.75$$. That is more than one half, so less than one half-life has passed, and the half-life is longer than 5 hours.

Let n be the number of half-lives in 5 hours: $$\left(\tfrac{1}{2}\right)^n = 0.75$$.

$$n = \frac{\ln 0.75}{\ln 0.5} = \frac{-0.2877}{-0.6931} \approx 0.415$$

So 5 hours are 0.415 half-lives, and one half-life is $$\tfrac{5}{0.415} \approx 12.0$$ hours.

**Check.** With a half-life of 12 hours, 5 hours leave $$0.5^{5/12} \approx 0.749$$ of the activity, and $$600 \cdot 0.749 \approx 449$$.

**Answer:** about 12 hours. Two readings and one division of logarithms give a half-life, and no reading had to be taken at the moment when half was left.

</details>

**9.** Lesson 4.2 could turn a rate constant into a percentage, and the other way only by trial. Do it directly. (a) Growth by 3% a year: the rate constant. (b) Growth by 50% a year: the rate constant. (c) A loss of 20% a year: the decay constant. (d) The exact doubling time at 3% a year, and what the rule of 70 says.

<details class="check" markdown="1">
<summary>Solution</summary>

The rate constant of a factor b is ln b.

(a) $$\ln 1.03 \approx 0.02956$$. (b) $$\ln 1.5 \approx 0.4055$$. (c) $$\ln 0.8 \approx -0.2231$$, so the decay constant is 0.2231 a year. (d) $$\tfrac{\ln 2}{\ln 1.03} = \tfrac{0.6931}{0.02956} \approx 23.45$$ years. The rule of 70 says $$\tfrac{70}{3} \approx 23.3$$.

**Check.** Problem 13 of lesson 4.2 estimated the first as 0.02955 and gave the true value of the second as 0.405. And $$e^{-0.2231} \approx 0.800$$.

**Answer:** 0.0296, 0.405 and 0.223 a year, and a doubling time of 23.45 years. For 3% the rate constant is nearly the rate. For 50% it is a fifth smaller, and for a loss of 20% the decay constant is larger than 0.20.

</details>

**10.** Find the mistake. A student reads in a machine learning paper that "the loss for a prediction of 0.5 is $$-\log 0.5 = 0.693$$". A chemistry text says that "$$\log 0.5 = -0.301$$". A text on information says that "an event of probability 0.5 carries $$-\log 0.5 = 1$$ bit". The student concludes that at least two of the three have made a mistake. (a) Which base does each use? (b) Find the number that turns each of the three values into each of the others.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Test each on 0.5. $$\ln 0.5 = -0.693$$: the first is base e. $$\log_{10} 0.5 = -0.301$$: the second is base 10. $$\log_2 0.5 = -1$$: the third is base 2. Nobody made a mistake. All three wrote "log", and each meant a different base.

(b) By Step 6, $$\log_b y = \tfrac{\ln y}{\ln b}$$, so the logarithms differ by constant factors.

$$\log_2 y = \frac{\ln y}{0.693} \qquad\qquad \log_{10} y = \frac{\ln y}{2.303}$$

$$\log_2 y = \frac{\log_{10} y}{0.301} \approx 3.32 \cdot \log_{10} y$$

**Check.** $$\tfrac{-0.693}{0.693} = -1$$, $$\tfrac{-0.693}{2.303} \approx -0.301$$, and $$3.32 \cdot (-0.301) \approx -1.00$$.

**Answer:** base e, base 10 and base 2. The student's mistake was to read one word as one function. The three values of "log 0.5" are the same quantity in three units, as a length is the same in metres, feet and inches.

</details>

### Stretch

**11.** (a) Use $$2^{10} = 1{,}024 \approx 10^3$$ to estimate $$\log_{10} 2$$. (b) From it, and with the rules for powers only, estimate $$\log_{10} 5$$ and $$\log_{10} 8$$. (c) How many digits does $$2^{100}$$ have? Use $$\log_{10} 2 = 0.30103$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let $$2 = 10^x$$. Then $$2^{10} = 10^{10x}$$, and this is about $$10^3$$. So $$10x \approx 3$$ and $$x \approx 0.3$$.

(b) $$5 = \tfrac{10}{2} \approx \tfrac{10^1}{10^{0.3}} = 10^{0.7}$$, so $$\log_{10} 5 \approx 0.7$$. And $$8 = 2^3 \approx \left(10^{0.3}\right)^3 = 10^{0.9}$$, so $$\log_{10} 8 \approx 0.9$$.

(c) $$2^{100} = \left(10^{0.30103}\right)^{100} = 10^{30.103}$$. That is $$10^{30}$$ times $$10^{0.103}$$, a number between 1 and 10. So $$2^{100}$$ is a number between $$10^{30}$$ and $$10^{31}$$, and it has 31 digits.

**Check.** The calculator has $$\log_{10} 2 = 0.3010$$, $$\log_{10} 5 = 0.6990$$ and $$\log_{10} 8 = 0.9031$$. And $$2^{100}$$ is 1,267,650,600,228,229,401,496,703,205,376, which has 31 digits and starts with $$10^{0.103} \approx 1.27$$.

**Answer:** about 0.3, 0.7 and 0.9, and 31 digits. Problem 12 of lesson 1.2 reached the 31 digits by comparing powers. A logarithm to base 10 is that comparison made into a function.

</details>

**12.** (a) Prove from the definition that $$\log_b \tfrac{1}{y} = -\log_b y$$. (b) Prove that $$\log_{1/b} y = -\log_b y$$. (c) Which is larger, $$\log_b 5$$ or $$\log_b 7$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let $$x = \log_b y$$, which means $$b^x = y$$. Then $$b^{-x} = \tfrac{1}{b^x} = \tfrac{1}{y}$$. So the exponent that b needs to give $$\tfrac{1}{y}$$ is −x.

(b) With the same x: $$\left(\tfrac{1}{b}\right)^{-x} = b^x = y$$. So the exponent that $$\tfrac{1}{b}$$ needs to give y is −x.

(c) It cannot be decided without knowing the base. For $$b > 1$$ the logarithm rises, and $$\log_b 7$$ is larger. For $$0 < b < 1$$, part (b) says that the logarithm is the negative of one that rises, so it falls, and $$\log_b 5$$ is larger.

**Check.** (a) $$\log_2 \tfrac{1}{8} = -3 = -\log_2 8$$. (b) $$\log_{1/2} 8 = -3$$, as in problem 2. (c) With base 2: 2.32 against 2.81. With base $$\tfrac{1}{2}$$: −2.32 against −2.81, and −2.32 is the larger.

**Answer:** turning the number upside down, or the base, changes the sign of the logarithm. A logarithm with a base below 1 falls where the others rise. This is why the bone in the opening could be written with either base: $$\log_{1/2} 0.38 = -\log_2 0.38 = \log_2 \tfrac{1}{0.38}$$.

</details>

**13.** Let $$f(x) = \log_2(x - 3) + 1$$. (a) Find its domain, and the asymptote of its graph. (b) Find $$f(11)$$, and the x with $$f(x) = 0$$. (c) Find a formula for the inverse function, with its domain and range. (d) Describe the graph of f as the graph of $$\log_2 x$$, moved.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The logarithm needs a positive input: $$x - 3 > 0$$, so the domain is $$x > 3$$, the interval $$(3, \infty)$$. As x sinks towards 3 the input of the logarithm sinks towards 0 and the value falls without limit: the vertical line $$x = 3$$ is the asymptote.

(b) $$f(11) = \log_2 8 + 1 = 4$$. For the zero: $$\log_2(x - 3) = -1$$, so $$x - 3 = 2^{-1} = \tfrac{1}{2}$$ and $$x = 3.5$$.

(c) Solve $$y = \log_2(x - 3) + 1$$ for x, as in lesson 3.5. $$y - 1 = \log_2(x - 3)$$, so $$x - 3 = 2^{y - 1}$$ and $$x = 2^{y - 1} + 3$$. Renaming the input: $$f^{-1}(x) = 2^{x - 1} + 3$$. Its domain is all real numbers, the range of f. Its range is $$(3, \infty)$$, the domain of f.

(d) By lesson 3.3: the graph of $$\log_2 x$$, moved 3 to the right and 1 up.

**Check.** $$f^{-1}(4) = 2^3 + 3 = 11$$ and $$f^{-1}(0) = 2^{-1} + 3 = 3.5$$, which are the two points of (b) with their coordinates swapped. The point (1, 0) of $$\log_2 x$$ has moved to (4, 1), and $$f(4) = \log_2 1 + 1 = 1$$.

**Answer:** the domain is $$x > 3$$ with the asymptote $$x = 3$$. $$f(11) = 4$$, and the zero is at 3.5. The inverse is $$2^{x - 1} + 3$$. The inverse of a shifted logarithm is a shifted exponential, with the shifts swapped between the two directions.

</details>

## In a paper

Claude Shannon's paper of 1948, "A Mathematical Theory of Communication" (Bell System Technical Journal, volume 27), founded information theory. On its first page it has to decide how to measure an amount of information, and it chooses a logarithm. One of the reasons it gives:

> adding one relay to a group doubles the number of possible states of the relays. It adds 1 to the base 2 logarithm of this number.

A relay is a switch with two positions. And then the paper names the unit:

> The choice of a logarithmic base corresponds to the choice of a unit for measuring information. If the base 2 is used the resulting units may be called binary digits, or more briefly bits, a word suggested by J. W. Tukey. A device with two stable positions, such as a relay or a flip-flop circuit, can store one bit of information. N such devices can store N bits, since the total number of possible states is $$2^N$$ and $$\log_2 2^N = N$$.

Read it with this lesson.

- **"doubles the number of possible states … adds 1 to the base 2 logarithm"** is the ladder of Step 7: multiplying the number by the base adds 1 to its logarithm. Shannon wants a measure for which three switches hold three times as much as one. The number of states does not do that: one switch has 2, two have 4 and three have 8, not 6. Its logarithm does: 1, 2, 3.
- **"$$\log_2 2^N = N$$"** is the first cancelling rule of Step 2, used as the definition of a unit. A bit is the answer to "2 to the what is the number of possibilities?".
- **"The choice of a logarithmic base corresponds to the choice of a unit"** is Step 6 and problem 10: logarithms to different bases differ by a constant factor, as metres and feet do.

<details class="check" markdown="1">
<summary>Work it: (a) How many bits does it take to store one of 256 possible values? One of a million? (b) A lock has 4 wheels with 10 digits each. How many bits of information is its combination? (c) How many relays are needed to hold a number between 1 and 1,000?</summary>

(a) $$\log_2 256 = 8$$ bits, since $$256 = 2^8$$. And $$\log_2 10^6 \approx 19.93$$ bits, so 20 devices.

(b) There are $$10^4$$ combinations. $$\log_2 10^4 = \tfrac{\ln 10^4}{\ln 2} = \tfrac{9.210}{0.693} \approx 13.3$$ bits. Each wheel carries $$\log_2 10 \approx 3.32$$ bits, and four wheels carry four times as much.

(c) $$\log_2 1{,}000 \approx 9.97$$, and relays come whole: 10 relays, which have $$2^{10} = 1{,}024$$ states.

</details>

## In code

Optional. Nothing later depends on it.

Bracketing was the method of the opening. A program can do it to any precision by halving the bracket again and again, and that is one way of getting a logarithm out of a machine that only knows powers.

```python
import math


def log_by_bracketing(base, y, steps=40):
    """The exponent x with base**x = y, for base > 1 and y > 0."""
    if y <= 0:
        raise ValueError("only positive numbers have a logarithm")
    low, high = -1.0, 1.0
    while base**low > y:
        low *= 2
    while base**high < y:
        high *= 2
    for _ in range(steps):
        middle = (low + high) / 2
        if base**middle < y:
            low = middle
        else:
            high = middle
    return (low + high) / 2


if __name__ == "__main__":
    print(round(log_by_bracketing(2, 8), 6), round(log_by_bracketing(10, 4700), 4))
    print(round(log_by_bracketing(math.e, 2), 6), round(math.log(2), 6))
    print(round(math.log(0.38) / math.log(0.5), 4), round(math.log(0.38, 0.5), 4))
    print(math.log2(10**6), math.log10(2**100))
    try:
        log_by_bracketing(10, -5)
    except ValueError as err:
        print("error:", err)
```

```text
3.0 3.6721
0.693147 0.693147
1.3959 1.3959
19.931568569324174 30.10299956639812
error: only positive numbers have a logarithm
```

In Python, `math.log(y)` is the natural logarithm, `math.log(y, b)` takes a base, and `math.log2` and `math.log10` are the other two. The third line is the bone of the opening, once by the recipe and once directly.

**Task.** Write `halvings(n)`, which counts how many times a whole number n can be halved, rounding down, until 1 is left. Write `digits(n)`, which counts the decimal digits of n by dividing by 10. Compare both with `math.log2` and `math.log10` for 1,000, 1,024, 1,000,000 and $$2^{100}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
import math


def halvings(n):
    """How many times n can be halved, rounding down, until 1 is left."""
    count = 0
    while n > 1:
        n //= 2
        count += 1
    return count


def digits(n):
    """The number of decimal digits of the whole number n >= 1."""
    count = 0
    while n >= 1:
        n //= 10
        count += 1
    return count


if __name__ == "__main__":
    for n in (1000, 1024, 10**6, 2**100):
        print(halvings(n), round(math.log2(n), 2), digits(n), round(math.log10(n), 2))
```

```text
9 9.97 4 3.0
10 10.0 4 3.01
19 19.93 7 6.0
100 100.0 31 30.1
```

`halvings(n)` is $$\log_2 n$$ rounded down, and `digits(n)` is $$\log_{10} n$$ rounded down, plus 1. Both loops are the ladder of Step 7 walked one rung at a time: each pass removes one factor of the base and adds 1 to the count. A search by halving, counted as in problem 6, needs $$\log_2 n$$ looks rounded **up**, since there are no parts of a look. For a million names that is 20, one more than `halvings(n)`. For 1,024 names the logarithm is whole, and both are 10.

</details>
