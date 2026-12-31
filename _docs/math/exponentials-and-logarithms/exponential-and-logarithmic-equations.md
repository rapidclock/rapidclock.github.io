---
title: "Exponential and Logarithmic Equations"
description: "How to solve an equation whose unknown stands in an exponent or inside a logarithm: in which order to undo the layers, what to do with two exponentials at once, why some results of correct algebra are not solutions and how to catch them, and what to do when no rearrangement works at all."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/exponentials-and-logarithms/laws-of-logarithms/
next:
  - /math/exponentials-and-logarithms/power-laws-and-scaling/
---

## The problem

Natural uranium is a mixture of two kinds of atoms. Today 0.72% of them are uranium-235, and 99.28% are uranium-238. The fuel of most power reactors holds 3% to 5% uranium-235, so uranium has to be enriched before it can be used in them.

It was not always so. Both kinds decay, and uranium-235 decays faster. Its half-life is 0.704 billion years, against 4.468 billion years for uranium-238. Going back in time, the amount of each grows by its own factor, and the share of uranium-235 goes up.

**How long ago did natural uranium hold 3% uranium-235, as reactor fuel does today?**

Take 1,000 atoms of today's uranium: 7.2 of uranium-235 and 992.8 of uranium-238. An amount that halves every 0.704 billion years was twice as large 0.704 billion years ago. So t billion years ago there were $$7.2 \cdot 2^{t/0.704}$$ atoms of the first kind and $$992.8 \cdot 2^{t/4.468}$$ of the second. A share of 3% means 30 atoms of uranium-235 for every 970 of uranium-238.

$$\frac{7.2 \cdot 2^{\,t/0.704}}{992.8 \cdot 2^{\,t/4.468}} = \frac{30}{970}$$

[Lesson 4.3](/math/exponentials-and-logarithms/logarithms/) gave a recipe for an unknown in an exponent: from $$b^x = y$$ follows $$x = \tfrac{\ln y}{\ln b}$$. It does not fit here. The unknown stands in two exponents at once, with two different half-lives, and one is above a fraction bar and one below.

You can try values. For $$t = 1$$ the share comes out as 1.6%, and for $$t = 2$$ as 3.7%. So the answer is between 1 and 2 billion years, nearer to 2. You could go on guessing. But a guess does not show how the answer depends on the two half-lives, and the next equation needs new guesses.

**How do you solve an equation whose unknown stands in an exponent, in two exponents at once or inside a logarithm? And how do you know that what comes out really is a solution?**

## Building the idea

An equation is solved by undoing, one layer at a time, what was done to the unknown ([lesson 1.4](/math/algebra-refresher/equations-and-formulas/)). This stage has brought two new layers: "raise b to this power" and "take the logarithm to base b". Each undoes the other. Most of this lesson is about the order in which to undo, and about what can go wrong on the way.

### Step 1: One exponential. Peel it bare, then take the logarithm

After a long meeting the air of a room holds 1,200 parts per million (ppm) of carbon dioxide. The air outside holds 420 ppm. The ventilation replaces the air of the room steadily, so the excess over the outside level decays, here with a time constant of 15 minutes ([lesson 4.2](/math/exponentials-and-logarithms/the-number-e/)).

$$C(t) = 420 + 780\,e^{-t/15}$$

When is the room below 600 ppm?

List what is done to t, from the inside out: divide by −15, raise e to that power, multiply by 780, add 420. Undo it from the outside in.

$$420 + 780\,e^{-t/15} = 600 \qquad\text{so}\qquad 780\,e^{-t/15} = 180$$

$$e^{-t/15} = \frac{180}{780} \approx 0.2308$$

Now the exponential stands alone, and the logarithm undoes it.

$$\begin{aligned} &-\frac{t}{15} = \ln 0.2308 \approx -1.466 \\[4pt] &\text{so}\quad t \approx 15 \cdot 1.466 \approx 22.0 \end{aligned}$$

After 22 minutes the room is below 600 ppm. Check in the first line: $$420 + 780 \cdot e^{-22/15} \approx 420 + 780 \cdot 0.2307 \approx 599.9$$.

{% include figure.html name="eq-co2" caption="The excess over the outside air decays. The curve meets the target of 600 after 22 minutes and comes closer and closer to 420 without reaching it." %}

The order matters. If you take the logarithm in the first line, you get $$\ln\left(420 + 780\,e^{-t/15}\right)$$, the logarithm of a sum, and there is no law for that ([lesson 4.4](/math/exponentials-and-logarithms/laws-of-logarithms/), Step 5). **An added term has to go before the logarithm comes.** A factor may stay, since the product law deals with it: from $$3 \cdot 2^x = 48$$ you may go to $$2^x = 16$$, or to $$\ln 3 + x \ln 2 = \ln 48$$. Both give $$x = 4$$. What you may not do is join the 3 and the 2 into $$6^x$$. The exponent belongs to the 2 alone.

In general, an equation $$a \cdot b^{kx} + c = d$$ is peeled in the same order.

$$b^{kx} = \frac{d - c}{a} \qquad\text{so}\qquad kx = \log_b \frac{d - c}{a} = \frac{\ln \frac{d - c}{a}}{\ln b}$$

### Step 2: The same base on both sides. Compare the exponents

DNA is written with four letters, so there are $$4^n$$ different strings of n letters. A program can test $$2^{40}$$ strings in a day, about a trillion. Up to which length can it test every string?

$$4^n = 2^{40}$$

No logarithm is needed. Write 4 as $$2^2$$. Then the left side is $$\left(2^2\right)^n = 2^{2n}$$, and the equation says that two powers of 2 are equal.

$$2^{2n} = 2^{40} \qquad\text{so}\qquad 2n = 40 \qquad\text{so}\qquad n = 20$$

Why may you drop the base and compare the exponents? An exponential function never takes the same value twice. It is one-to-one ([lesson 3.5](/math/functions/inverse-functions/)): it only rises, or only falls. Different exponents give different powers, so equal powers must have equal exponents.

$$b^u = b^v \qquad\text{forces}\qquad u = v \qquad (b > 0,\ b \ne 1)$$

Two more, to see the range of it.

- $$8^x = 4^{x+1}$$. Both are powers of 2: $$2^{3x} = 2^{2x + 2}$$, so $$3x = 2x + 2$$ and $$x = 2$$. Check: $$8^2 = 64 = 4^3$$.
- $$9^x = \tfrac{1}{27}$$. Both are powers of 3: $$3^{2x} = 3^{-3}$$, so $$x = -\tfrac{3}{2}$$. A negative exponent is an ordinary answer.

Look for this first. It is exact, and it needs no calculator. The numbers 4, 8, 16 and 32 are powers of 2, the numbers 9, 27 and 81 are powers of 3, and 25 and 125 are powers of 5. A root and "one over" are powers too.

### Step 3: Two different bases. Take the logarithm of both sides

$$5 \cdot 2^x = 3^x$$

The numbers 2, 3 and 5 are not whole powers of one common base, so Step 2 is out. And the unknown stands in two exponents, so there is no single exponential to peel bare.

Take the natural logarithm of both sides. That is allowed, as both sides are positive and the logarithm is a function: equal numbers have equal logarithms. The logarithm is one-to-one as well, so no solution is lost and none is added. Then the laws of lesson 4.4 bring both exponents down.

$$\ln 5 + x \ln 2 = x \ln 3$$

Look at what has happened. The numbers $$\ln 2$$, $$\ln 3$$ and $$\ln 5$$ are constants. This is a linear equation in x, of the kind of lesson 1.4. Collect the terms with x.

$$\begin{aligned} &\ln 5 = x\,(\ln 3 - \ln 2) \\[4pt] &\text{so}\quad x = \frac{\ln 5}{\ln 3 - \ln 2} = \frac{\ln 5}{\ln 1.5} \end{aligned}$$

In numbers, $$x \approx \tfrac{1.6094}{0.4055} \approx 3.969$$.

Check: $$5 \cdot 2^{3.969} \approx 78.3$$ and $$3^{3.969} \approx 78.3$$.

There is a second way, and it shows what the result means. Divide both sides by $$2^x$$. A quotient of two exponentials is one exponential, $$\tfrac{3^x}{2^x} = 1.5^x$$, and the equation becomes $$1.5^x = 5$$. The recipe of lesson 4.3 now gives the same $$x = \tfrac{\ln 5}{\ln 1.5}$$.

Now the uranium of the opening. Both exponentials have the base 2, so the quotient rule for powers joins them: the exponents are subtracted. And $$\tfrac{1}{0.704} - \tfrac{1}{4.468} \approx 1.4205 - 0.2238 = 1.1966$$.

$$\frac{2^{\,t/0.704}}{2^{\,t/4.468}} = 2^{\,t/0.704 \,-\, t/4.468} = 2^{\,1.1966\,t}$$

The fraction $$\tfrac{7.2}{992.8}$$ is 0.007252, and $$\tfrac{30}{970}$$ is 0.03093. So the equation of the opening is an equation with one exponential, and Step 1 finishes it.

$$\begin{aligned} &0.007252 \cdot 2^{\,1.1966\,t} = 0.03093 \\[4pt] &\text{so}\quad 2^{\,1.1966\,t} \approx 4.265 \end{aligned}$$

$$1.1966\,t = \frac{\ln 4.265}{\ln 2} \approx 2.093$$

That gives $$t \approx 1.75$$. **About 1.75 billion years ago natural uranium was as rich as today's reactor fuel.**

{% include figure.html name="eq-uranium" caption="The share of uranium-235 in natural uranium, going back in time. It was 3% about 1.75 billion years ago." %}

Read the middle line again, since it says more than the number. The ratio of the two kinds of uranium is itself an exponential in t. Going back, it doubles every $$\tfrac{1}{1.1966} \approx 0.84$$ billion years. From 0.00725 to 0.0309 is a factor of 4.3, a little more than two doublings, and two doublings are 1.7 billion years. You can see the answer before you compute it.

The result has a history. In 1956 the chemist Paul Kuroda proposed that a rich body of uranium ore, soaked with groundwater, could once have run as a nuclear reactor without any help. In 1972 the French atomic energy commission announced that this had happened at Oklo in Gabon, about two billion years ago. For $$t = 2$$ the formula gives a share of 3.7%.

### Step 4: A sum of exponentials. A quadratic in disguise

A cable hangs between two masts that stand 24 metres apart. Its height above the ground, x metres from the middle, is

$$h(x) = 5\left(e^{x/10} + e^{-x/10}\right)$$

In the middle that is $$5 \cdot (1 + 1) = 10$$ metres. Where is the cable 12.5 metres above the ground?

Write u for $$\tfrac{x}{10}$$ and divide by 5.

$$e^{u} + e^{-u} = 2.5$$

Taking the logarithm does not help: the left side is a sum. But the two exponentials are related, since $$e^{-u} = \tfrac{1}{e^{u}}$$. Give the exponential a name, $$w = e^{u}$$. The equation becomes one in w.

$$\begin{aligned} &w + \frac{1}{w} = 2.5 \\[4pt] &\text{so}\quad w^2 + 1 = 2.5\,w \\[4pt] &\text{so}\quad w^2 - 2.5\,w + 1 = 0 \end{aligned}$$

That is a quadratic ([lesson 1.8](/math/algebra-refresher/quadratics/)). Its solutions are $$w = \tfrac{2.5 \pm \sqrt{6.25 - 4}}{2} = \tfrac{2.5 \pm 1.5}{2}$$, so $$w = 2$$ or $$w = 0.5$$. Now go back from w to u, with a logarithm each time.

- $$e^u = 2$$ gives $$u = \ln 2 \approx 0.693$$.
- $$e^u = 0.5$$ gives $$u = \ln 0.5 \approx -0.693$$.

So $$x \approx 6.93$$ or $$x \approx -6.93$$: the cable is 12.5 metres up at 6.93 metres to the right and to the left of the middle. Two solutions, and both are real, since the cable is symmetric.

{% include figure.html name="eq-chain" caption="The hanging cable. The height 12.5 is reached twice, at the same distance on both sides of the lowest point." %}

The new name has a condition, and it is the first place in this lesson where a result of correct algebra has to be thrown away. A power of e is positive, so **w must be positive**. Take

$$e^{2x} - 3e^{x} - 10 = 0$$

Since $$e^{2x} = \left(e^x\right)^2$$, with $$w = e^x$$ this is $$w^2 - 3w - 10 = 0$$, or $$(w - 5)(w + 2) = 0$$. So $$w = 5$$ or $$w = -2$$. The first gives $$x = \ln 5 \approx 1.609$$. The second asks for an x with $$e^x = -2$$, and there is none. The equation has one solution.

How to recognise the kind: two exponentials are added or subtracted, and one exponent is twice the other, or its opposite. $$e^{2x}$$ with $$e^{x}$$, $$4^x$$ with $$2^x$$, $$e^{x}$$ with $$e^{-x}$$.

### Step 5: One logarithm. Undo it with the exponential

A rocket gains speed by throwing mass out of its engine. How much speed it can gain is given by the rocket equation, published by Konstantin Tsiolkovsky in 1903.

$$\Delta v = v_e \cdot \ln \frac{m_0}{m_1}$$

Here $$\Delta v$$ is the speed gained, $$v_e$$ is the speed of the exhaust, $$m_0$$ is the mass at the start and $$m_1$$ the mass when the propellant is used up. To reach a low orbit a rocket has to gain about 9.4 km/s, the losses to gravity and air included. An engine that burns kerosene with oxygen has an exhaust speed of about 3.1 km/s. What must $$\tfrac{m_0}{m_1}$$ be?

The unknown stands inside a logarithm. Peel the logarithm bare, then undo it with its inverse, the exponential.

$$\begin{aligned} &\ln \frac{m_0}{m_1} = \frac{9.4}{3.1} \approx 3.032 \\[4pt] &\text{so}\quad \frac{m_0}{m_1} = e^{3.032} \approx 20.7 \end{aligned}$$

The rocket on the pad must be 20.7 times as heavy as what arrives. Only $$\tfrac{1}{20.7} \approx 4.8\%$$ of it may be tanks, engines and payload, and more than 95% must be propellant. With hydrogen as fuel the exhaust speed is about 4.4 km/s. Then the ratio is $$e^{9.4/4.4} = e^{2.136} \approx 8.5$$, and 88% is propellant.

The move is the definition of the logarithm, read from left to right.

$$\log_b(\text{something}) = c \qquad\text{says}\qquad \text{something} = b^{\,c}$$

Three small ones.

- $$\log_{10} x = 2.5$$ gives $$x = 10^{2.5} \approx 316$$.
- $$\ln(2x - 1) = 3$$ gives $$2x - 1 = e^3 \approx 20.09$$, so $$x \approx 10.54$$.
- $$\log_2(x + 3) = -1$$ gives $$x + 3 = 2^{-1} = 0.5$$, so $$x = -2.5$$. The solution is negative, and it is a solution: what goes into the logarithm is 0.5.

An unknown that comes out of an exponential reacts strongly to small changes. If the rocket needs 1 km/s more, the mass ratio is multiplied by $$e^{1/3.1} \approx 1.38$$. This is why rockets are built in stages, and why you keep four digits in anything that will become an exponent.

### Step 6: The two fences

Two facts decide whether an equation of this lesson can have a solution at all.

- **What comes out of an exponential is positive.** $$b^x > 0$$ for every x. A power of a positive base is never 0 and never negative.
- **What goes into a logarithm is positive.** $$\log_b u$$ exists only for $$u > 0$$.

{% include figure.html name="log-mirror" caption="The picture of lesson 4.3, read for its edges. The exponential stays above the horizontal axis: every output is positive. The logarithm stays to the right of the vertical axis: every input is positive." %}

The first fence shows early that some questions have no answer. When is the room of Step 1 below 400 ppm?

$$420 + 780\,e^{-t/15} = 400 \qquad\text{so}\qquad e^{-t/15} = -\frac{20}{780}$$

A power of e is not negative. There is no such time, and you know it before you touch a logarithm. The room cannot become cleaner than the air that is blown into it. It does not even reach 420 exactly: that would need $$e^{-t/15} = 0$$.

The second fence is a condition on the unknown, and you can write it down before any algebra. For each logarithm in the equation, write that its input is positive.

$$\begin{aligned} &\ln(x - 5) + \ln(2 - x) = 1 \\[4pt] &\text{needs}\quad x > 5 \ \text{ and } \ x < 2 \end{aligned}$$

No number is above 5 and below 2. The left side does not exist for any x, so the equation has no solution, whatever the algebra may produce.

Write the fences first. They cost one line, and in the next step they are the test that every result has to pass.

### Step 7: Several logarithms. Condense, undo, and test every candidate

$$\log_2 x + \log_2(x - 6) = 4$$

**Fences.** $$x > 0$$ and $$x > 6$$. Together: $$x > 6$$.

**Condense.** There are two logarithms, and Step 5 needs one. The product law joins them.

$$\log_2\bigl(x(x - 6)\bigr) = 4$$

**Undo.** The input is 2 to the power 4, so $$x(x - 6) = 16$$. Bring everything to one side and factor.

$$x^2 - 6x - 16 = 0 \qquad\text{so}\qquad (x - 8)(x + 2) = 0$$

So $$x = 8$$ or $$x = -2$$. These are **candidates**, and not yet solutions.

**Test.** 8 is above 6, and $$\log_2 8 + \log_2 2 = 3 + 1 = 4$$. It is a solution. −2 is not above 6. In the first line it would ask for $$\log_2(-2)$$, which does not exist. It is not a solution.

The equation has one solution, $$x = 8$$.

Where did −2 come from? There is no slip in the algebra. The condensed line is a different equation from the first line. It asks only that the product $$x(x - 6)$$ is positive, and a product is positive when both factors are negative too: $$(-2) \cdot (-8) = 16$$. The product law $$\log(uv) = \log u + \log v$$ is true for positive u and v. Used from right to left, it lets pairs of negative numbers in.

{% include figure.html name="eq-strangers" caption="The solid curve is the left side of the equation, which exists only to the right of 6. The single logarithm that replaces it has a second branch on the left of 0. That branch meets the height 4 at −2." %}

A candidate that solves a later line and not the first line is called an **extraneous solution**. You cannot see it in the algebra. You find it only by testing.

The opposite accident is worse. Take

$$\ln\left(x^2\right) = 4$$

Undo the logarithm: $$x^2 = e^4$$, so $$x = e^2 \approx 7.39$$ or $$x = -e^2 \approx -7.39$$. Both are solutions, since the square is positive for both. Now solve it the other way, with the power law first: $$2 \ln x = 4$$, so $$\ln x = 2$$ and $$x = e^2$$. The negative solution has gone, and no test at the end brings it back, because it is not among the candidates. The power law $$\ln\left(x^2\right) = 2 \ln x$$ is true for positive x only. For every x other than 0 the true statement is $$\ln\left(x^2\right) = 2 \ln \lvert x \rvert$$.

So the two directions are not alike.

| Direction | What happens to the allowed numbers | Risk | Remedy |
| --- | --- | --- | --- |
| Condense: many logarithms into one | More numbers are allowed | Extra candidates | Test at the end |
| Expand: one logarithm into many | Fewer numbers are allowed | Lost solutions | None afterwards |

**When the unknown is inside a logarithm, condense. Do not expand.** (In Step 3 you did expand, $$\ln(5 \cdot 2^x) = \ln 5 + x \ln 2$$. That was safe, since 5 and $$2^x$$ are positive for every x, so no number is lost. The danger is a piece that can be negative, such as the x in $$x^2$$.)

The same test belongs to equations of the form "logarithm = logarithm". The logarithm is one-to-one, so equal logarithms have equal inputs, and the logarithms can be dropped. From $$\ln\left(x^2 - 8\right) = \ln(2x)$$ follows $$x^2 - 8 = 2x$$, so $$x = 4$$ or $$x = -2$$. Test: for 4 both sides are $$\ln 8$$. For −2 the right side would be $$\ln(-4)$$. One solution.

### Step 8: When no rearrangement works

A company's stored data doubles every two years. Its budget buys storage at a steady rate. In terabytes, after t years:

$$\text{demand: } 50 \cdot 2^{\,t/2} \qquad\qquad \text{capacity: } 400 + 150\,t$$

When does the demand overtake the capacity?

$$50 \cdot 2^{\,t/2} = 400 + 150\,t$$

The unknown stands in an exponent and also outside it. Take the logarithm, and the t on the right moves inside a logarithm. Undo that, and the t on the left is back in an exponent. Every move frees one t and locks up the other. No rearrangement with the operations you know gets t alone, and this is not a gap in your skill. Equations of this kind have no such formula.

They still have solutions, and three steps find them.

**Sketch.** Draw both sides, or make a table, and see how often they cross.

| t | 0 | 4 | 8 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| demand | 50 | 200 | 800 | 1,600 | 2,263 | 3,200 |
| capacity | 400 | 1,000 | 1,600 | 1,900 | 2,050 | 2,200 |

**Bracket.** At $$t = 10$$ the demand is below the capacity. At $$t = 11$$ it is above. Both sides change without jumps, so they are equal somewhere between 10 and 11.

**Halve.** Try the middle of the bracket, and keep the half in which the order still changes.

| t | demand | capacity | The crossing is |
| --- | --- | --- | --- |
| 10.5 | 1,903 | 1,975 | above 10.5 |
| 10.75 | 2,075 | 2,013 | below 10.75 |
| 10.625 | 1,987 | 1,994 | above 10.625 |
| 10.6875 | 2,030 | 2,003 | below 10.6875 |

The demand overtakes the capacity after about 10.6 to 10.7 years. Each halving cuts the doubt in two. Ten more halvings would give three more decimal places, since $$2^{10} \approx 1{,}000$$.

{% include figure.html name="eq-storage" caption="For eight years the demand looks harmless. It crosses the capacity once, after about 10.6 years." %}

The sketch is not decoration. It tells you how many solutions to look for. A line and an exponential can cross twice, once or not at all, and a bracket finds only the crossing that it encloses.

## Why it works

**Two facts carry every step.**

The first is that the exponential and the logarithm to the same base are inverses. Each undoes the other.

$$\begin{aligned} &\log_b\left(b^x\right) = x \ \text{ for every } x, \\[4pt] &b^{\,\log_b u} = u \ \text{ for every } u > 0 \end{aligned}$$

The second is that each of them is one-to-one. Neither takes any value twice. So

$$\begin{aligned} &b^u = b^v \ \text{ forces } \ u = v, \\[4pt] &\log_b u = \log_b v \ \text{ forces } \ u = v \end{aligned}$$

"Take the logarithm of both sides" and "raise b to both sides" are therefore safe moves, as long as both sides exist: the new equation has exactly the solutions of the old one. Steps 1, 2, 3 and 5 use nothing else.

**Why a candidate can fail.** A solution written line under line is a chain of statements of the form "if x solves this line, then x solves the next line" ([lesson 2.3](/math/reading-and-reasoning/statements/)). At the end of the chain stand the numbers that a solution must be among. That is all the chain proves. Whether each of them is a solution depends on whether every step can be walked backwards.

| Step | Can it be walked backwards? |
| --- | --- |
| Add the same number to both sides, or multiply both by a number that is not 0 | Yes |
| Raise b to both sides | Yes |
| Take the logarithm of both sides, when both are positive | Yes |
| Drop the logarithms: from $$\log_b u = \log_b v$$ to $$u = v$$ | Only where u and v are positive |
| Condense logarithms with the product or quotient law | Only where every input is positive |
| Square both sides ([lesson 1.9](/math/algebra-refresher/algebraic-fractions-and-roots/)) | No: $$u^2 = v^2$$ also holds for $$u = -v$$ |

After a step of the last three kinds, the last line can hold more numbers than the first. So you test them in the first line. (With one logarithm and a number, $$\log_b u = c$$, there is no such danger: $$u = b^c$$ is positive by itself.) The test is part of the solution, and without it the work is not finished.

**Why a solution can get lost.** A law with a condition, used where the condition fails, makes the statement "if x solves this line, then x solves the next" false for those x. The chain says nothing about them, and they drop out without a trace. $$\ln\left(x^2\right) = 2\ln x$$ has the condition $$x > 0$$, and Step 7 lost the negative solution with it.

**The general solution for two exponentials.** For positive a, b, c and d with $$b \ne d$$, take the logarithm of both sides of $$a \cdot b^x = c \cdot d^x$$ and collect the terms with x.

$$\ln a + x \ln b = \ln c + x \ln d$$

$$x\,(\ln b - \ln d) = \ln c - \ln a \qquad\text{so}\qquad x = \frac{\ln \frac{c}{a}}{\ln \frac{b}{d}}$$

The top is the logarithm of the gap that has to be closed. The bottom is the logarithm of the factor by which the gap closes for each step of x. It is the recipe of lesson 4.3 for the equation $$\left(\tfrac{b}{d}\right)^x = \tfrac{c}{a}$$.

**The moves on one page.**

| The equation looks like | Move |
| --- | --- |
| One exponential, with factors and added terms | Peel it bare, then take the logarithm |
| Powers of one base on both sides | Compare the exponents |
| Two exponentials with different bases, multiplied or divided | Take the logarithm of both sides, or divide them into one exponential |
| Exponentials added, one exponent twice the other or its opposite | Name the exponential w, solve the quadratic, keep $$w > 0$$ |
| One logarithm | Peel it bare, then raise the base to both sides |
| Several logarithms | Fences, condense, undo, test |
| The unknown inside and outside an exponent or a logarithm | Sketch, bracket, halve |

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Ask two questions of every equation. What was done to the unknown, and in which order? Undo it from the outside in. And what has to be positive? Write that down first, and test every candidate against it in the first line.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Trout in a lake

A lake is stocked with 400 trout. The fishery's model for the number of trout after t years is

$$P(t) = \frac{12{,}000}{1 + 29\,e^{-0.6\,t}}$$

(a) Does the model start at 400? (b) When are there 6,000 trout? (c) When are there 11,000? (d) When are there 12,000?

**Asked.** One value of the model, and three times at which it reaches a given level.

**Plan.** The unknown t stands in one exponential, wrapped in several layers: multiply by −0.6, raise e to it, multiply by 29, add 1, divide 12,000 by the result. Undo them from the outside in until the exponential is bare, then take the logarithm.

**Work.**

(a) $$P(0) = \tfrac{12{,}000}{1 + 29 \cdot 1} = \tfrac{12{,}000}{30} = 400$$.

(b) Set the model equal to 6,000. The outermost layer is "12,000 divided by". Undo it: the bottom must be $$\tfrac{12{,}000}{6{,}000} = 2$$.

$$\begin{aligned} &1 + 29\,e^{-0.6t} = 2 \\[4pt] &\text{so}\quad 29\,e^{-0.6t} = 1 \\[4pt] &\text{so}\quad e^{-0.6t} = \frac{1}{29} \end{aligned}$$

$$\begin{aligned} &-0.6\,t = \ln\frac{1}{29} = -\ln 29 \approx -3.367 \\[4pt] &\text{so}\quad t \approx \frac{3.367}{0.6} \approx 5.61 \end{aligned}$$

(c) The bottom must be $$\tfrac{12{,}000}{11{,}000} = \tfrac{12}{11}$$.

$$29\,e^{-0.6t} = \frac{12}{11} - 1 = \frac{1}{11} \qquad\text{so}\qquad e^{-0.6t} = \frac{1}{319}$$

$$t = \frac{\ln 319}{0.6} \approx \frac{5.765}{0.6} \approx 9.61$$

(d) The bottom must be 1, so $$29\,e^{-0.6t} = 0$$ and $$e^{-0.6t} = 0$$. A power of e is never 0. There is no such time.

**Close.** Check (b) and (c) in the model. $$e^{-0.6 \cdot 5.61} = e^{-3.366} \approx 0.03453$$, and $$\tfrac{12{,}000}{1 + 29 \cdot 0.03453} \approx 5{,}996$$. $$e^{-0.6 \cdot 9.61} = e^{-5.766} \approx 0.003132$$, and $$\tfrac{12{,}000}{1 + 29 \cdot 0.003132} \approx 11{,}001$$. Both are right to the rounding of t.

{% include figure.html name="eq-fish" caption="The model of the lake. Half of the ceiling is reached after 5.6 years and 11,000 after 9.6 years. The ceiling itself is never reached." %}

**Answer:** the model starts at 400. There are 6,000 trout after about 5.6 years and 11,000 after about 9.6 years. The model never gives 12,000: that is the number the lake can feed, and the curve only comes closer to it. A question such as "when is the lake full?" has to be asked as "when is it within 1% of full?" before it has an answer.

### Example 2: Three equations with several logarithms

Solve each equation.

(a) $$\log_2(x - 2) + \log_2(x - 5) = 2$$   (b) $$\log_2(x + 2) - \log_2(x - 5) = 3$$   (c) $$\ln(x - 4) + \ln(1 - x) = \ln 2$$

**Asked.** All solutions of each equation, or the statement that there is none.

**Plan.** For each: the fences, then condense into one logarithm on each side, undo, solve what is left, and test every candidate against the fences and in the first line.

<details class="check" markdown="1">
<summary>Your move: write the fences of all three equations. Then open.</summary>

(a) $$x - 2 > 0$$ and $$x - 5 > 0$$. Together: $$x > 5$$.

(b) $$x + 2 > 0$$ and $$x - 5 > 0$$. Together: $$x > 5$$.

(c) $$x - 4 > 0$$ and $$1 - x > 0$$, so $$x > 4$$ and $$x < 1$$. No number does both. Equation (c) has no solution, and you are done with it before you start.

</details>

<details class="check" markdown="1">
<summary>Your move: condense and undo (a) and (b), and solve the equations that are left. For practice, do the same with (c) and see what comes out. Then open.</summary>

(a) Product law: $$\log_2\bigl((x - 2)(x - 5)\bigr) = 2$$. Undo: $$(x - 2)(x - 5) = 2^2 = 4$$. Multiply out: $$x^2 - 7x + 10 = 4$$, so $$x^2 - 7x + 6 = 0$$, or $$(x - 1)(x - 6) = 0$$. Candidates: 1 and 6.

(b) Quotient law: $$\log_2 \tfrac{x + 2}{x - 5} = 3$$. Undo: $$\tfrac{x + 2}{x - 5} = 2^3 = 8$$. So $$x + 2 = 8x - 40$$, and $$7x = 42$$. Candidate: 6.

(c) Product law: $$\ln\bigl((x - 4)(1 - x)\bigr) = \ln 2$$. Equal logarithms have equal inputs: $$(x - 4)(1 - x) = 2$$. Multiply out: $$-x^2 + 5x - 4 = 2$$, so $$x^2 - 5x + 6 = 0$$, or $$(x - 2)(x - 3) = 0$$. Candidates: 2 and 3.

</details>

<details class="check" markdown="1">
<summary>Your move: test every candidate, and close. Then open.</summary>

(a) 6 is above 5. In the first line: $$\log_2 4 + \log_2 1 = 2 + 0 = 2$$. A solution. The candidate 1 is not above 5: the first line would ask for $$\log_2(-1)$$. Not a solution, although it is a positive number.

(b) 6 is above 5. In the first line: $$\log_2 8 - \log_2 1 = 3 - 0 = 3$$. A solution.

(c) Neither 2 nor 3 is above 4. For $$x = 2$$ the first line would ask for $$\ln(-2)$$ and $$\ln(-1)$$. For $$x = 3$$ it would ask for $$\ln(-1)$$ and $$\ln(-2)$$. Both fail. They solve the condensed line because two negative factors have a positive product: $$(-2) \cdot (-1) = 2$$.

**Check.** The tests above are the check. Each candidate was put into the first line, and not into a later one.

**Answer:** (a) $$x = 6$$. (b) $$x = 6$$. (c) No solution. In (c) the algebra delivers two harmless-looking whole numbers, and neither is a solution. The fences said so in one line.

</details>

### Example 3: Off the happy path. Two lakes in a chain

A solvent spills into a small lake. The small lake drains into a large lake below it. A model for the concentration in the large lake, in micrograms per litre, t years after the spill:

$$c(t) = 20\left(e^{-0.2\,t} - e^{-1.5\,t}\right)$$

The limit for drinking water is 5 micrograms per litre. During which time is the large lake above the limit?

**Asked.** The times at which the concentration equals 5, and what it does between them.

**Plan.** Set the model equal to 5 and divide by 20: $$e^{-0.2t} - e^{-1.5t} = 0.25$$. Then decide which kind of equation this is before you choose a move.

Here is the plan. Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**The wrong turn.** Take the logarithm of both sides and apply it to each term.

$$-0.2\,t - (-1.5\,t) = \ln 0.25$$

That is $$1.3\,t = -1.386$$, so $$t \approx -1.07$$.

*How to notice:* the time is negative, a year before the spill. And the test in the first line fails badly: $$c(-1.07) = 20\left(e^{0.214} - e^{1.605}\right) \approx 20 \cdot (1.239 - 4.978) \approx -75$$, not 5. The logarithm of a difference is not the difference of the logarithms. The left side has two terms, and there is no law that takes a logarithm through a sum or a difference.

**Which kind is it?** Two exponentials are subtracted. Step 4 needs one exponent to be twice the other, or its opposite. Here the exponents are $$-0.2t$$ and $$-1.5t$$, and 1.5 is 7.5 times 0.2. With $$w = e^{-0.2t}$$ the equation is $$w - w^{7.5} = 0.25$$, which is no quadratic. This is an equation of Step 8: sketch, bracket, halve.

**Sketch.** A few values of the model.

| t | 0 | 0.2 | 0.3 | 1 | 2 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| c(t) | 0 | 4.40 | 6.08 | 11.91 | 12.41 | 6.02 | 4.93 |

The concentration starts at 0, rises fast while the solvent arrives, and falls slowly while the large lake is flushed. It passes 5 twice: between 0.2 and 0.3 on the way up, and between 6 and 7 on the way down.

**The second crossing.** After six years the fast term is tiny: $$e^{-1.5 \cdot 6} = e^{-9} \approx 0.0001$$, next to $$e^{-0.2 \cdot 6} \approx 0.301$$. Leave it out. What is left is an equation of Step 1.

$$\begin{aligned} &20\,e^{-0.2t} = 5 \\[4pt] &\text{so}\quad e^{-0.2t} = 0.25 \\[4pt] &\text{so}\quad t = \frac{\ln 4}{0.2} \approx 6.93 \end{aligned}$$

Leaving a term out is allowed only with a test in the full model: $$c(6.93) = 20\left(e^{-1.386} - e^{-10.4}\right) \approx 20 \cdot (0.2500 - 0.00003) \approx 5.00$$.

**The first crossing.** Here both terms matter, so halve the bracket.

| t | c(t) | The crossing is |
| --- | --- | --- |
| 0.25 | 5.28 | below 0.25 |
| 0.225 | 4.85 | above 0.225 |
| 0.2375 | 5.07 | below 0.2375 |

So the first crossing is at about 0.23 years, which is 12 weeks.

{% include figure.html name="eq-lakes" caption="The model of the large lake. It passes the limit on the way up after 0.23 years and on the way down after 6.93 years. From about three years on, the fast term no longer matters and the curve follows the slow term alone." %}

**Check.** Both times were put into the full model: 5.07 and 4.85 enclose 5 at the first crossing, and 5.00 comes out at the second.

**Answer:** the large lake is above the limit from about 12 weeks after the spill until about 6.9 years after it. The equation has two solutions and no formula. One was found by halving a bracket. The other was found by leaving out a term that had become negligible, and by checking that it had.

</details>

## What people get wrong

- **"Take the logarithm at once."** From $$420 + 780\,e^{-t/15} = 600$$ people write $$\ln 420 - \tfrac{t}{15} \ln 780 = \ln 600$$, or something like it. The logarithm does not pass through a sum. Peel the added terms off first. *How to notice:* put the result into the first line.
- **"$$3 \cdot 2^x$$ is $$6^x$$."** The exponent belongs to the 2 alone. *How to notice:* for $$x = 2$$ the first is 12 and the second is 36.
- **"$$\tfrac{\ln 7}{\ln 3}$$ is $$\ln \tfrac{7}{3}$$, or $$\ln 7 - \ln 3$$."** A quotient of logarithms is a change of base and cannot be simplified. *How to notice:* $$\tfrac{\ln 7}{\ln 3} \approx 1.771$$ and $$\ln \tfrac{7}{3} \approx 0.847$$.
- **"Every number that comes out is a solution."** The algebra delivers candidates. Condensing logarithms, dropping them on both sides, and squaring can add some. *How to notice:* test each one in the first line, not in a later one.
- **"A negative candidate has to go."** What has to be positive is the input of each logarithm, not the unknown. $$\log_2(x + 3) = -1$$ has the solution −2.5. And a positive candidate can fail, as the 1 in Example 2 did. *How to notice:* test against the fences, not against the sign.
- **"The logs cancel."** From $$\log x + \log 3 = \log 12$$ people write $$x + 3 = 12$$. Logarithms can be dropped only when each side is one single logarithm. Condense first: $$\log(3x) = \log 12$$, so $$x = 4$$. *How to notice:* test 9 in the first line.
- **"$$e^x = -2$$ gives $$x = -\ln 2$$."** It gives nothing. $$-\ln 2$$ is the solution of $$e^x = \tfrac{1}{2}$$. *How to notice:* a power of e is positive, whatever the exponent.
- **"If I cannot rearrange it, it has no solution."** $$50 \cdot 2^{t/2} = 400 + 150t$$ cannot be rearranged and has a solution near 10.6. *How to notice:* sketch both sides and look for crossings.
- **"Rounding a rate early does no harm."** A rate stands in an exponent, where it is multiplied by the time. With the decay constant of iodine-131 rounded from 0.0866 to 0.09 a day, the share left after 80 days comes out as $$e^{-7.2} \approx 0.00075$$ in place of $$e^{-6.93} \approx 0.00098$$. A rounding of 4% has become an error of 24%. *How to notice:* keep four digits in everything that ends up in an exponent, and round at the end.

## Your turn

Thirteen problems. For each one, say first what was done to the unknown and in which order. If there is a logarithm, write the fences before you start. Test every candidate in the first line.

### Warm-up

**1.** Solve. (a) $$5 \cdot 3^x = 405$$   (b) $$200\,e^{-0.4t} + 30 = 50$$   (c) $$4^{x+1} = 8^{2x-3}$$   (d) $$10^{2x-1} = 7$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Divide by 5: $$3^x = 81 = 3^4$$. Equal powers of 3 have equal exponents, so $$x = 4$$.

(b) Take 30 away, then divide by 200: $$e^{-0.4t} = \tfrac{20}{200} = 0.1$$. Logarithm: $$-0.4t = \ln 0.1 = -2.3026$$, so $$t \approx 5.756$$.

(c) Both sides are powers of 2: $$2^{2(x+1)} = 2^{3(2x-3)}$$, so $$2x + 2 = 6x - 9$$, and $$x = \tfrac{11}{4} = 2.75$$.

(d) The exponential is bare. Logarithm to base 10: $$2x - 1 = \log_{10} 7 \approx 0.8451$$, so $$x \approx 0.9225$$.

**Check.** (a) $$5 \cdot 81 = 405$$. (b) $$200 \cdot e^{-2.3026} + 30 = 200 \cdot 0.1 + 30 = 50$$. (c) $$4^{3.75} = 2^{7.5}$$ and $$8^{2.5} = 2^{7.5}$$. (d) $$10^{0.8451} \approx 7.00$$.

**Answer:** (a) $$x = 4$$. (b) $$t \approx 5.76$$. (c) $$x = 2.75$$. (d) $$x \approx 0.9225$$.

</details>

**2.** Solve. (a) $$2^x = 3^{x-1}$$   (b) $$7 \cdot 1.2^t = 2 \cdot 1.5^t$$   (c) $$5^{x+2} = 3 \cdot 2^{3x}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Logarithm of both sides: $$x \ln 2 = (x - 1) \ln 3$$. Multiply out and collect: $$\ln 3 = x\,(\ln 3 - \ln 2)$$, so $$x = \tfrac{\ln 3}{\ln 1.5} \approx \tfrac{1.09861}{0.40547} \approx 2.7095$$.

(b) Divide both sides by $$1.2^t$$ and by 2: $$\left(\tfrac{1.5}{1.2}\right)^t = \tfrac{7}{2}$$, so $$1.25^t = 3.5$$ and $$t = \tfrac{\ln 3.5}{\ln 1.25} \approx \tfrac{1.25276}{0.22314} \approx 5.614$$.

(c) Write $$5^{x+2} = 25 \cdot 5^x$$ and $$2^{3x} = 8^x$$. Then $$25 \cdot 5^x = 3 \cdot 8^x$$, so $$\left(\tfrac{8}{5}\right)^x = \tfrac{25}{3}$$ and $$x = \tfrac{\ln 8.333}{\ln 1.6} \approx \tfrac{2.1203}{0.4700} \approx 4.511$$.

**Check.** (a) $$2^{2.7095} \approx 6.541$$ and $$3^{1.7095} \approx 6.541$$. (b) $$7 \cdot 1.2^{5.614} \approx 19.48$$ and $$2 \cdot 1.5^{5.614} \approx 19.48$$. (c) Both sides are about 35,560.

**Answer:** (a) $$x \approx 2.7095$$. (b) $$t \approx 5.614$$. (c) $$x \approx 4.511$$.

</details>

**3.** Solve. (a) $$\log_{10}(3x + 1) = 2$$   (b) $$\ln(x - 4) = -1$$   (c) $$\log_2\left(x^2\right) = 6$$   (d) $$3 \ln(2x) + 1 = 10$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Fence: $$x > -\tfrac{1}{3}$$. Undo: $$3x + 1 = 10^2 = 100$$, so $$x = 33$$.

(b) Fence: $$x > 4$$. Undo: $$x - 4 = e^{-1} \approx 0.3679$$, so $$x \approx 4.368$$. The right side −1 is negative, and that is no obstacle. It is the value of the logarithm, not its input.

(c) Fence: $$x \ne 0$$. Undo: $$x^2 = 2^6 = 64$$, so $$x = 8$$ or $$x = -8$$. Both are inside the fence.

(d) Fence: $$x > 0$$. Peel: $$3 \ln(2x) = 9$$, so $$\ln(2x) = 3$$. Undo: $$2x = e^3 \approx 20.09$$, so $$x \approx 10.04$$.

**Check.** (a) $$\log_{10} 100 = 2$$. (b) $$\ln 0.3679 \approx -1$$. (c) $$\log_2 64 = 6$$ for both, since $$(-8)^2 = 64$$. (d) $$3 \cdot 3 + 1 = 10$$.

**Answer:** (a) $$x = 33$$. (b) $$x \approx 4.368$$. (c) $$x = 8$$ or $$x = -8$$. If you wrote $$2 \log_2 x = 6$$ first, you lost −8. (d) $$x \approx 10.04$$.

</details>

**4.** Solve. (a) $$\log_{10} x + \log_{10}(x - 3) = 1$$   (b) $$\ln(x + 2) - \ln(x - 1) = \ln 4$$   (c) $$\log_2(x - 1) = \log_2(2x + 3)$$   (d) $$\log_3 x + \log_3(x + 6) = 3$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Fence: $$x > 3$$. Condense: $$\log_{10}\bigl(x(x - 3)\bigr) = 1$$. Undo: $$x^2 - 3x = 10$$, so $$(x - 5)(x + 2) = 0$$. Candidates 5 and −2. Only 5 is above 3.

(b) Fence: $$x > 1$$. Condense: $$\ln \tfrac{x + 2}{x - 1} = \ln 4$$. Equal logarithms: $$x + 2 = 4(x - 1)$$, so $$3x = 6$$ and $$x = 2$$. It is above 1.

(c) Fences: $$x > 1$$ and $$x > -\tfrac{3}{2}$$, together $$x > 1$$. Equal logarithms: $$x - 1 = 2x + 3$$, so $$x = -4$$. It is not above 1. No solution.

(d) Fence: $$x > 0$$. Condense: $$\log_3\bigl(x(x + 6)\bigr) = 3$$. Undo: $$x^2 + 6x = 27$$, so $$(x + 9)(x - 3) = 0$$. Candidates −9 and 3. Only 3 is above 0.

**Check.** (a) $$\log_{10} 5 + \log_{10} 2 = \log_{10} 10 = 1$$. (b) $$\ln 4 - \ln 1 = \ln 4$$. (c) For −4 the left side would be $$\log_2(-5)$$. (d) $$\log_3 3 + \log_3 9 = 1 + 2 = 3$$.

**Answer:** (a) $$x = 5$$. (b) $$x = 2$$. (c) No solution. (d) $$x = 3$$.

</details>

**5.** Solve. (a) $$e^{2x} - 7e^x + 12 = 0$$   (b) $$4^x - 2^{x+1} - 8 = 0$$   (c) $$e^x + 6e^{-x} = 5$$   (d) $$e^{2x} + 3e^x + 2 = 0$$

<details class="check" markdown="1">
<summary>Solution</summary>

In each one, name the exponential w and remember that w is positive.

(a) $$w = e^x$$: $$w^2 - 7w + 12 = 0$$, so $$(w - 3)(w - 4) = 0$$. Both are positive: $$x = \ln 3 \approx 1.099$$ or $$x = \ln 4 \approx 1.386$$.

(b) $$w = 2^x$$. Then $$4^x = w^2$$ and $$2^{x+1} = 2w$$: $$w^2 - 2w - 8 = 0$$, so $$(w - 4)(w + 2) = 0$$. Only 4 is positive: $$2^x = 4$$, so $$x = 2$$.

(c) $$w = e^x$$: $$w + \tfrac{6}{w} = 5$$. Multiply by w: $$w^2 - 5w + 6 = 0$$, so $$(w - 2)(w - 3) = 0$$. Both are positive: $$x = \ln 2 \approx 0.693$$ or $$x = \ln 3 \approx 1.099$$.

(d) $$w = e^x$$: $$w^2 + 3w + 2 = 0$$, so $$(w + 1)(w + 2) = 0$$. Both roots are negative. No solution. You can see it without the quadratic: all three terms on the left are positive, so their sum is not 0.

**Check.** (a) For $$e^x = 3$$: $$9 - 21 + 12 = 0$$. For $$e^x = 4$$: $$16 - 28 + 12 = 0$$. (b) $$16 - 8 - 8 = 0$$. (c) For $$e^x = 2$$: $$2 + 3 = 5$$. For $$e^x = 3$$: $$3 + 2 = 5$$.

**Answer:** (a) $$x = \ln 3$$ or $$x = \ln 4$$. (b) $$x = 2$$. (c) $$x = \ln 2$$ or $$x = \ln 3$$. (d) No solution.

</details>

### In the wild

**6.** A new variant of a virus makes up 2% of the cases in a region. Its number of cases grows by 8% a day. The number of cases of the old variant falls by 3% a day. (a) After how many days does the new variant make up half of all cases? (b) After how many days does it make up 90%? (c) How long does it take the ratio of new to old cases to double?

<details class="check" markdown="1">
<summary>Solution</summary>

Of 100 cases today, 2 are new and 98 are old. After t days there are $$2 \cdot 1.08^t$$ new cases and $$98 \cdot 0.97^t$$ old ones. Their ratio is one exponential.

$$\frac{2 \cdot 1.08^t}{98 \cdot 0.97^t} = \frac{1}{49} \cdot \left(\frac{1.08}{0.97}\right)^t = \frac{1}{49} \cdot 1.1134^{\,t}$$

(a) Half of all cases means that the ratio is 1: $$1.1134^t = 49$$, so $$t = \tfrac{\ln 49}{\ln 1.1134} \approx \tfrac{3.8918}{0.10742} \approx 36.2$$.

(b) A share of 90% means 9 new cases for 1 old one, so the ratio is 9: $$1.1134^t = 441$$, so $$t = \tfrac{\ln 441}{0.10742} \approx \tfrac{6.0890}{0.10742} \approx 56.7$$.

(c) The ratio is multiplied by 1.1134 each day. It doubles in $$\tfrac{\ln 2}{0.10742} \approx 6.45$$ days.

**Check.** After 36.2 days: $$2 \cdot 1.08^{36.2} \approx 32.4$$ and $$98 \cdot 0.97^{36.2} \approx 32.5$$, equal to the rounding. From (a) to (b) the ratio grows by a factor of 9, which is a little more than three doublings, and $$56.7 - 36.2 = 20.5$$ days is a little more than three times 6.45.

**Answer:** half after about 36 days, 90% after about 57 days. The ratio doubles every 6.45 days. Note the trap in (b): 90% is a ratio of 9, not of 0.9.

</details>

**7.** A model turns a score z into a probability with the function $$p = \dfrac{1}{1 + e^{-z}}$$. (a) Solve for z. (b) Which scores give $$p = 0.5$$, $$p = 0.9$$ and $$p = 0.99$$? (c) Which score gives $$p = 1$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Undo from the outside in. The outermost layer is "1 divided by", so the bottom is $$\tfrac{1}{p}$$.

$$1 + e^{-z} = \frac{1}{p} \qquad\text{so}\qquad e^{-z} = \frac{1}{p} - 1 = \frac{1 - p}{p}$$

Take the logarithm: $$-z = \ln \tfrac{1 - p}{p}$$. A minus sign in front of a logarithm turns its input upside down, so $$z = \ln \dfrac{p}{1 - p}$$.

(b) $$p = 0.5$$: $$z = \ln 1 = 0$$. $$p = 0.9$$: $$z = \ln 9 \approx 2.197$$. $$p = 0.99$$: $$z = \ln 99 \approx 4.595$$.

(c) $$p = 1$$ would need $$e^{-z} = 0$$. No score gives it. In the formula of (a) the bottom $$1 - p$$ would be 0.

**Check.** For $$z = 2.197$$: $$e^{-2.197} \approx 0.1111$$, and $$\tfrac{1}{1.1111} = 0.9$$. The fence of the logarithm, $$\tfrac{p}{1 - p} > 0$$, holds for every p between 0 and 1, and for no other p. Those are the values that the function can give.

**Answer:** $$z = \ln \tfrac{p}{1 - p}$$. The scores are 0, 2.197 and 4.595. No score gives certainty. From 0.9 to 0.99 the score grows by about 2.4, and each further 9 costs about $$\ln 10 \approx 2.3$$ more: 0.999 needs 6.907.

</details>

**8.** The speed of many chemical reactions, the spoiling of food among them, depends on the temperature as $$k = A\,e^{-E/(RT)}$$. Here T is the temperature in kelvin, $$R = 8.314$$ joules per mole and kelvin, and A and E belong to the reaction. Take $$E = 50{,}000$$ joules per mole. (a) By what factor is the reaction faster at 308 K (35 °C) than at 298 K (25 °C)? (b) At which temperature is it twice as fast as at 298 K? (c) A kitchen rule says "ten degrees warmer, twice as fast". Test it for a fridge at 277 K (4 °C).

<details class="check" markdown="1">
<summary>Solution</summary>

A is not known. Divide two speeds, and it cancels. For temperatures $$T_1$$ and $$T_2$$:

$$\begin{aligned} &\frac{k_2}{k_1} = \frac{e^{-E/(RT_2)}}{e^{-E/(RT_1)}} = e^{\frac{E}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)} \\[4pt] &\text{with}\quad \frac{E}{R} = \frac{50{,}000}{8.314} \approx 6{,}014 \end{aligned}$$

(a) $$\tfrac{1}{298} - \tfrac{1}{308} = 0.0033557 - 0.0032468 = 0.0001089$$. The exponent is $$6{,}014 \cdot 0.0001089 \approx 0.655$$, and $$e^{0.655} \approx 1.93$$.

(b) The factor is to be 2. Undo the exponential with a logarithm, then peel $$\tfrac{1}{T_2}$$ bare.

$$6{,}014\left(\frac{1}{298} - \frac{1}{T_2}\right) = \ln 2$$

$$\begin{aligned} \frac{1}{T_2} &= 0.0033557 - \frac{0.6931}{6{,}014} \\[4pt] &= 0.0033557 - 0.0001152 \\[4pt] &= 0.0032405 \end{aligned}$$

So $$T_2 = \tfrac{1}{0.0032405} \approx 308.6$$ K, which is 10.6 degrees warmer.

(c) The same from 277 K: $$\tfrac{1}{T_2} = 0.0036101 - 0.0001152 = 0.0034949$$, so $$T_2 \approx 286.1$$ K, which is 9.1 degrees warmer. Or test the rule the other way round: ten degrees more, to 287 K, give the exponent $$6{,}014 \cdot 0.0001258 \approx 0.756$$ and the factor $$e^{0.756} \approx 2.13$$, a little more than twice.

**Check.** (a) and (b) agree: 10 degrees give a factor of 1.93, a little under 2, and a factor of 2 needs a little over 10 degrees. In (b), put 308.6 back: $$6{,}014 \cdot (0.0033557 - 0.0032405) = 0.693 = \ln 2$$.

**Answer:** (a) 1.93 times as fast. (b) At 308.6 K, 10.6 degrees warmer. (c) From the fridge the doubling takes 9.1 degrees. The kitchen rule is close for a reaction with this E near room temperature. It is not a law: the number of degrees depends on E and on where you start.

</details>

**9.** Find the mistake. A student solves $$2 \ln x = \ln(x + 6)$$.

> Line 1: by the power law, $$\ln\left(x^2\right) = \ln(x + 6)$$.
>
> Line 2: equal logarithms have equal inputs, so $$x^2 = x + 6$$.
>
> Line 3: $$x^2 - x - 6 = 0$$, so $$(x - 3)(x + 2) = 0$$, and $$x = 3$$ or $$x = -2$$.
>
> Line 4: test in line 1. For 3: $$\ln 9 = \ln 9$$. For −2: $$\ln 4 = \ln 4$$. Both are solutions.

<details class="check" markdown="1">
<summary>Solution</summary>

Every line follows from the one before, and the mistake is in the test. The student tested in line 1, which is already a changed equation. The given equation has $$\ln x$$ in it, so its fences are $$x > 0$$ and $$x > -6$$. Line 1 has $$\ln\left(x^2\right)$$, which exists for negative x too. The step from the given equation to line 1 let the negative numbers in.

Test in the given equation. For 3: $$2 \ln 3 = \ln 9$$ and $$\ln(3 + 6) = \ln 9$$. A solution. For −2: $$2 \ln(-2)$$ does not exist. Not a solution.

**Check.** $$2 \ln 3 \approx 2 \cdot 1.0986 = 2.1972$$ and $$\ln 9 \approx 2.1972$$.

**Answer:** the only solution is $$x = 3$$. The candidate −2 is extraneous. It came in with the power law in line 1, and the student's test could not find it, because the test started one line too late.

</details>

**10.** In a simple model, the speed of a skydiver t seconds after the jump is $$v(t) = 55\left(1 - e^{-t/5.6}\right)$$ metres per second. (a) When is the speed 50 m/s? (b) When is it 60 m/s? (c) How long does it take to get from 90% of the final speed to 99% of it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Peel: $$1 - e^{-t/5.6} = \tfrac{50}{55} = \tfrac{10}{11}$$, so $$e^{-t/5.6} = \tfrac{1}{11}$$. Logarithm: $$-\tfrac{t}{5.6} = -\ln 11 \approx -2.398$$, so $$t \approx 13.43$$ seconds.

(b) Peel: $$e^{-t/5.6} = 1 - \tfrac{60}{55} = -\tfrac{1}{11}$$. A power of e is not negative. The speed is never 60 m/s. The bracket $$1 - e^{-t/5.6}$$ stays below 1, so the speed stays below 55.

(c) The final speed is 55. "90% of it" means $$e^{-t/5.6} = 0.1$$, so $$t = 5.6 \ln 10 \approx 12.89$$. "99% of it" means $$e^{-t/5.6} = 0.01$$, so $$t = 5.6 \ln 100 \approx 25.79$$. The difference is 12.89 seconds.

**Check.** (a) $$55\left(1 - e^{-13.43/5.6}\right) = 55 \cdot (1 - 0.0909) \approx 50.0$$. (c) $$\ln 100 = 2 \ln 10$$, so the second time is twice the first.

**Answer:** (a) after about 13.4 seconds. (b) Never: the model's final speed is 55 m/s. (c) 12.9 seconds, as long as it took to reach 90% from the start. Each further 9 costs the same time, $$5.6 \ln 10$$ seconds.

</details>

**11.** The froth on a glass of beer decays exponentially. Two minutes after pouring, 80% of its height is left. (a) When is half of the height left? (b) When is the froth 1 cm high?

<details class="check" markdown="1">
<summary>Solution</summary>

The height is $$H(t) = H_0\,e^{-kt}$$, with the height $$H_0$$ at the start.

(a) From the reading: $$e^{-2k} = 0.8$$, so $$k = -\tfrac{\ln 0.8}{2} \approx \tfrac{0.2231}{2} \approx 0.1116$$ per minute. Half is left when $$e^{-kt} = 0.5$$, so $$t = \tfrac{\ln 2}{k} \approx \tfrac{0.6931}{0.1116} \approx 6.21$$ minutes.

(b) $$H_0\,e^{-kt} = 1$$ gives $$t = \tfrac{\ln H_0}{k}$$, with $$H_0$$ in centimetres. The height at the start is not given, so this cannot be decided. With 4 cm at the start it would be $$\tfrac{\ln 4}{0.1116} \approx 12.4$$ minutes, and with 2 cm it would be 6.2 minutes.

**Check.** (a) Three steps of two minutes give $$0.8^3 = 0.512$$, a little over half after 6 minutes. That fits 6.21.

**Answer:** (a) after about 6.2 minutes. (b) It cannot be decided from what is given. A question about a share needs only the rate. A question about an amount needs the starting amount too.

</details>

### Stretch

**12.** A sorting program makes about $$n \log_2 n$$ comparisons to sort n items. In the time allowed, the machine can make $$10^9$$ comparisons. (a) Why can $$n \log_2 n = 10^9$$ not be solved by rearranging? (b) Estimate n, using $$2^{30} \approx 10^9$$. (c) Improve the estimate until two figures are certain.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The unknown stands inside a logarithm and outside it. Undoing the logarithm puts the other n into an exponent. It is an equation of Step 8.

(b) If n were $$10^9$$, its logarithm would be 30. The n we look for is smaller, and a logarithm changes slowly, so $$\log_2 n$$ is somewhat below 30. As a first estimate, take 30: $$n \approx \tfrac{10^9}{30} \approx 3.3 \times 10^7$$.

(c) Use the estimate to get a better logarithm, and the logarithm to get a better estimate. On a calculator, $$\log_2 n = \tfrac{\ln n}{\ln 2}$$.

| n | $$\log_2 n$$ | New n, as $$10^9$$ divided by it |
| --- | --- | --- |
| $$3.33 \times 10^7$$ | 24.99 | $$4.00 \times 10^7$$ |
| $$4.00 \times 10^7$$ | 25.25 | $$3.96 \times 10^7$$ |
| $$3.96 \times 10^7$$ | 25.24 | $$3.96 \times 10^7$$ |

The estimate has stopped moving at $$3.96 \times 10^7$$.

**Check.** Bracket it. For $$n = 3.95 \times 10^7$$: $$3.95 \times 10^7 \cdot 25.235 \approx 9.97 \times 10^8$$, below $$10^9$$. For $$n = 3.97 \times 10^7$$: $$3.97 \times 10^7 \cdot 25.243 \approx 1.002 \times 10^9$$, above. The solution is between them, and every number between them is $$4.0 \times 10^7$$ to two figures.

**Answer:** about 40 million items, more exactly $$3.96 \times 10^7$$. The repeated substitution works here because the logarithm hardly reacts to an error in n: the first estimate was 16% off, and the logarithm that it gave was 1% off.

</details>

**13.** Three equations that are not of the kinds of the lesson. (a) The unknown is the base: solve $$\log_x 16 = 2$$ and $$\log_x \tfrac{1}{8} = -\tfrac{3}{2}$$. (b) Solve $$(\ln x)^2 - \ln x - 2 = 0$$. (c) Solve $$\log_2(\log_3 x) = 1$$ and $$\log_2(\log_3 x) = -1$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By the definition, $$\log_x 16 = 2$$ says $$x^2 = 16$$. So $$x = 4$$ or $$x = -4$$. A base is positive and not 1, so only 4 is left. The second says $$x^{-3/2} = \tfrac{1}{8}$$, so $$x^{3/2} = 8$$. Raise both sides to the power $$\tfrac{2}{3}$$: $$x = 8^{2/3} = 2^2 = 4$$.

(b) Name the logarithm: $$w = \ln x$$. Then $$w^2 - w - 2 = 0$$, so $$(w - 2)(w + 1) = 0$$, and $$w = 2$$ or $$w = -1$$. Here w is a logarithm, and a logarithm may be negative. Both stay: $$x = e^2 \approx 7.389$$ or $$x = e^{-1} \approx 0.368$$. The fence is $$x > 0$$, and both are inside.

(c) Fences: the inner logarithm needs $$x > 0$$, and the outer one needs $$\log_3 x > 0$$, which is $$x > 1$$. Undo from the outside in. $$\log_3 x = 2^1 = 2$$, so $$x = 3^2 = 9$$. And $$\log_3 x = 2^{-1} = \tfrac{1}{2}$$, so $$x = 3^{1/2} = \sqrt{3} \approx 1.732$$. Both are above 1.

**Check.** (a) $$4^2 = 16$$ and $$4^{-3/2} = \tfrac{1}{8}$$. (b) For $$\ln x = 2$$: $$4 - 2 - 2 = 0$$. For $$\ln x = -1$$: $$1 + 1 - 2 = 0$$. (c) $$\log_3 9 = 2$$ and $$\log_2 2 = 1$$. $$\log_3 \sqrt{3} = \tfrac{1}{2}$$ and $$\log_2 \tfrac{1}{2} = -1$$.

**Answer:** (a) $$x = 4$$ in both. (b) $$x = e^2$$ or $$x = e^{-1}$$. (c) $$x = 9$$, and $$x = \sqrt{3}$$. Compare (b) with problem 5: there the new name stood for an exponential and had to be positive. Here it stands for a logarithm and may have any sign. Which results go depends on what the name stands for.

</details>

## In a paper

Adam is one of the most widely used methods for training neural networks. Diederik Kingma and Jimmy Ba introduced it in "Adam: A Method for Stochastic Optimization" (International Conference on Learning Representations, 2015). The method keeps two running averages. At every step, the new average is β times the old average plus $$(1 - \beta)$$ times the newest value, with a number β just below 1. Both averages start at 0, so in the first steps they are too small. The paper gives its usual settings in the caption of its algorithm:

> Good default settings for the tested machine learning problems are $$\alpha = 0.001$$, $$\beta_1 = 0.9$$, $$\beta_2 = 0.999$$ and $$\epsilon = 10^{-8}$$.

It then works out by how much an average is too small after t steps, and ends:

> What is left is the term $$(1 - \beta_2^t)$$ which is caused by initializing the running average with zeros. In algorithm 1 we therefore divide by this term to correct the initialization bias.

Read it with this lesson.

- **"$$(1 - \beta_2^t)$$"** has the number of steps t in an exponent. While the values that are averaged stay about the same, the average after t steps is this share of what it should be. It is the curve of problem 10, which rises towards 1 and never reaches it.
- **"we therefore divide by this term"** puts the missing factor back. The question for anyone who uses the method is how long this matters, and that is an exponential equation of Step 1.

<details class="check" markdown="1">
<summary>Work it: (a) For the second average, with 0.999, by what factor is the average too small after the first step? (b) After how many steps is each average within 1% of its right value without the correction? (c) After how many steps has the second average reached half of its right value? Then open.</summary>

(a) For $$t = 1$$ the term is $$1 - 0.999 = 0.001$$. The average is a thousand times too small, and the correction divides by 0.001.

(b) "Within 1%" means $$1 - \beta^t \ge 0.99$$, so $$\beta^t \le 0.01$$. Take the logarithm: $$t \ln \beta \le \ln 0.01$$. The logarithm of a number below 1 is negative, and dividing by a negative number turns the inequality round ([lesson 1.5](/math/algebra-refresher/inequalities-and-absolute-value/)): $$t \ge \tfrac{\ln 0.01}{\ln \beta}$$.

For 0.9: $$\tfrac{-4.6052}{-0.10536} \approx 43.7$$, so from step 44 on. For 0.999: $$\tfrac{-4.6052}{-0.0010005} \approx 4{,}602.9$$, so from step 4,603 on.

(c) $$0.999^t = 0.5$$ gives $$t = \tfrac{\ln 0.5}{\ln 0.999} = \tfrac{0.6931}{0.0010005} \approx 692.8$$, so after 693 steps. It is the half-life of lesson 4.2: 0.693 divided by the rate, and the rate here is 0.001 per step.

The first average has forgotten its start after a few dozen steps. The second needs thousands, and a run of training can be shorter than that. Without the division, the method would work with a wrong number for a large part of the run.

</details>

## In code

Optional. Nothing later depends on it.

Step 8 as a program. `bisect` is handed a function and a bracket, and halves the bracket forty times.

```python
import math


def bisect(f, low, high, steps=40):
    """A zero of f between low and high, where f changes its sign."""
    if f(low) * f(high) > 0:
        raise ValueError("f has the same sign at both ends")
    for _ in range(steps):
        middle = (low + high) / 2
        if f(low) * f(middle) <= 0:
            high = middle
        else:
            low = middle
    return (low + high) / 2


def storage_gap(t):
    """Demand minus capacity after t years, in terabytes."""
    return 50 * 2 ** (t / 2) - (400 + 150 * t)


def lake_gap(t):
    """Concentration in the large lake minus the limit."""
    return 20 * (math.exp(-0.2 * t) - math.exp(-1.5 * t)) - 5


if __name__ == "__main__":
    print(round(bisect(storage_gap, 10, 11), 3))
    print(round(bisect(lake_gap, 0, 1), 4), round(bisect(lake_gap, 6, 8), 4))
    print(round(math.log(4) / 0.2, 4))
    try:
        bisect(storage_gap, 0, 8)
    except ValueError as problem:
        print("no bracket:", problem)
```

```text
10.638
0.2337 6.9309
6.9315
no bracket: f has the same sign at both ends
```

The first line is the crossing of Step 8. The second holds both crossings of Example 3. The third is what Example 3 got for the later crossing by leaving out the fast term: 6.9315 against 6.9309, a difference of five hours in seven years. The last line shows the limit of the method. Between 0 and 8 years the demand stays below the capacity, and `bisect` refuses a bracket with no change of sign. To write "equation = 0" as "left side minus right side" is the whole preparation. Finding a bracket is still your part, and the sketch does it.

**Task.** Write `uranium_share(t)` straight from the opening, with both exponentials and without joining them, and let `bisect` find when the share was 3%. Then let it solve problem 12.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def uranium_share(t):
    """The share of uranium-235, t billion years before today."""
    light = 7.2 * 2 ** (t / 0.704)
    heavy = 992.8 * 2 ** (t / 4.468)
    return light / (light + heavy)


def sort_gap(n):
    """Comparisons needed for n items, minus the billion allowed."""
    return n * math.log2(n) - 1e9


if __name__ == "__main__":
    print(round(bisect(lambda t: uranium_share(t) - 0.03, 0, 3), 3))
    print(round(100 * uranium_share(2), 2))
    print(round(bisect(sort_gap, 1e6, 1e9)))
```

```text
1.749
3.67
39620078
```

The program agrees with the algebra of Step 3: 1.749 billion years, and 3.67% two billion years ago. It did not need the idea of joining the two exponentials. That is the trade: the program gives a number for this one case, and the formula $$t = \tfrac{\log_2 4.265}{1.1966}$$ shows where the number comes from and what happens if a half-life changes.

</details>
