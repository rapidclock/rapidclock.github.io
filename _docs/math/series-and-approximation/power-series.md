---
title: "Power Series"
description: "Divide 100 by 9,899, and the Fibonacci numbers come out of the calculator, one after the other. A function can carry an endless list of numbers inside it. You learn to read such a list and to write one, to see where a polynomial that never ends has a value and where it runs wild, and to add, multiply, differentiate and integrate it like an ordinary polynomial. Then you find out how tall a wire can stand before it bends under its own weight, why a mountain altimeter showed nonsense above 5,500 metres, and how one function decides whether a rumour reaches a whole town."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/series-and-approximation/tests-for-convergence/
  - /math/advanced-algebra/binomial-theorem/
  - /math/integral-calculus/first-differential-equations/
next:
  - /math/series-and-approximation/taylor-polynomials/
---

## The problem

Take a calculator with many digits and divide 100 by 9,899. Read the result in pairs:

$$\frac{100}{9899} = 0.\,01\,01\,02\,03\,05\,08\,13\,21\,34\,55\,\dots$$

1, 1, 2, 3, 5, 8, 13, 21, 34, 55. These are the Fibonacci numbers of lesson 5.6. Each one is the sum of the two before it. Somebody seems to have hidden them in an ordinary fraction.

Here is another one:

$$\frac{10100}{970299} = 0.\,01\,04\,09\,16\,25\,36\,49\,64\,\dots$$

The square numbers. That is no accident either. There is such a fraction for every list in which each number is made from the few before it, always with the same factors. (Not for every simple list. Problem 11 has one that refuses.)

How do the numbers get in there? And could you find the fraction for a list of your own?

The key is what a decimal number *is*. 0.010203… means 1 hundredth, plus 2 hundredths of a hundredth, plus 3 of the next size. With x = 1/100 that is

$$1 \cdot x + 2 \cdot x^2 + 3 \cdot x^3 + \dots$$

A list of numbers, each multiplied by one more power of x. It is a polynomial, except that it never ends. And the fraction is the *value* of this endless polynomial at x = 0.01. So the question becomes: which function has the coefficients 1, 1, 2, 3, 5, 8, …?

This idea works in both directions, and both are worth a great deal.

- **From the list to the function.** An endless list becomes one short formula. You can calculate with it, and it tells you things about the list that you cannot see in the numbers.
- **From the function to the list.** A function that no formula can integrate, or that is only known through an equation, becomes a list of numbers. And with a list you can do everything with plus and times. That is how most computer programs find a sine or a logarithm.

## Building the idea

### Step 1: A polynomial that never ends

A **power series** is an expression

$$c_0 + c_1 x + c_2 x^2 + c_3 x^3 + \dots = \sum_{n=0}^{\infty} c_n x^n$$

The numbers $$c_0, c_1, c_2, \dots$$ are fixed. They are the list. The x may change. For *each* x you get a different endless sum, and each of these sums has a value or has none. Where it has one, the series is a function of x.

You have known one of them for a long time. All coefficients are 1:

$$1 + x + x^2 + x^3 + \dots = \frac{1}{1-x}$$

It holds for −1 < x < 1. This is the geometric series of lesson 5.4, only read in another way. There x was a fixed ratio. Now it is a variable, and the two sides are one function in two costumes. Nearly everything in this lesson is made from this one line.

At x = 0.01 it says 1/0.99 = 1.01010101… At x = 0.001 it says 1/0.999 = 1.001001001… You see the coefficients, as long as x is so small that they do not run into each other. (With 100/9899 they do after 55. The next ones are 89 and 144. The 144 does not fit into two digits, and its 1 is carried over to the 89.)

### Step 2: Where does it have a value?

Take any power series and ask the ratio test (lesson 11.2). The ratio of two neighbouring terms is

$$\left\lvert \frac{c_{n+1}\,x^{n+1}}{c_n\,x^n} \right\rvert = \left\lvert \frac{c_{n+1}}{c_n} \right\rvert \cdot \lvert x \rvert$$

If the first factor goes to a number q, then the series converges when $$q \lvert x \rvert$$ is below 1, and it diverges when it is above 1. So there is a border at the distance R = 1/q from 0. On this side everything converges, and absolutely. On the other side nothing does.

| series | ratio of the coefficients | R |
| --- | --- | --- |
| $$\sum x^n$$ | 1 | 1 |
| $$\sum \tfrac{x^n}{2^n}$$ | ½ | 2 |
| $$\sum n^2 x^n$$ | goes to 1 | 1 |
| $$\sum \tfrac{x^n}{n!}$$ | 1/(n + 1), goes to 0 | no border |
| $$\sum n!\,x^n$$ | n + 1, grows without end | 0 |

R is called the **radius of convergence**. The fourth series converges for *every* x, and one writes R = ∞. The last one has a value only at x = 0. It is useless as a function.

{% include figure.html name="ps-line" caption="Every power series has a stretch from −R to R. Inside it converges, outside it does not. The two ends must be tested one by one." %}

Three things are worth keeping.

**The stretch is always the same length on both sides.** There is no power series that converges from −3 to 5 and nowhere else. (The proof is below, and it does not need the ratio.)

**The two ends are special.** There $$q \lvert x \rvert$$ is exactly 1, and the ratio test is silent. You must look at each end by itself. Take $$x + \tfrac{x^2}{2} + \tfrac{x^3}{3} + \dots$$ with R = 1. At x = 1 it is the harmonic series and has no sum. At x = −1 the signs take turns, and it has one.

**The ends are also slow.** At x = 0.5 the terms of 1/(1 − x) halve each time. At x = 0.99 you need about 700 terms for three digits. A power series is a tool for the *middle* of its stretch.

### Step 3: New ones from the old one

You hardly ever need the ratio test. You can build most series out of 1/(1 − x) by putting something else in the place of x, or by multiplying.

*Put −x for x.* The signs take turns:

$$\frac{1}{1+x} = 1 - x + x^2 - x^3 + \dots$$

*Put −x² for x.* Only even powers are left:

$$\frac{1}{1+x^2} = 1 - x^2 + x^4 - x^6 + \dots$$

*Bring it into shape first.* 1/(2 − x) does not begin with a 1. So take the 2 out:

$$\begin{aligned} \frac{1}{2-x} &= \frac12 \cdot \frac{1}{1 - \frac x2} \\[4pt] &= \frac12 + \frac x4 + \frac{x^2}{8} + \frac{x^3}{16} + \dots \end{aligned}$$

The border moves along. The rule needs the thing that you put in to be smaller than 1 in size. For −x² that means $$\lvert x \rvert < 1$$. For x/2 it means $$\lvert x \rvert < 2$$. So you get R for nothing.

*Multiply by a power.* x³/(1 − x) = x³ + x⁴ + x⁵ + … The list moves three places to the right. Dividing by x moves it to the left, if the first number is 0.

### Step 4: Why does it stop there?

For 1/(1 − x) the border at 1 is no surprise. The function has a pole there. Nothing that is made of finite pieces could get past it.

But look at 1/(1 + x²). It is a gentle hill. There is no pole, no gap, no corner, at no x at all. And still its series breaks down at x = 1 and at x = −1. At x = 1.1 the partial sums run away. What stops it?

The answer is not on the line. 1 + x² is 0 for x = i and for x = −i. These are the numbers of Stage 7, and they lie at the distance 1 from 0, above and below the line. A power series does not only live on the line. It lives in a *disc*: everything above works for complex x as well, with $$\lvert x \rvert$$ as the distance from 0. And the disc grows until it touches the first place where the function breaks.

{% include figure.html name="ps-disc" caption="Left: 1/(1 + x²) on the line, with partial sums of its series. Nothing explains why they stop at 1 and −1. Right: the plane of the complex numbers. The poles at i and −i explain it." %}

*The radius is the distance from 0 to the nearest bad place, and the bad place may be off the line.* That is why it is called a radius. For fractions, roots, logarithms and all that is built from them you can use this rule, and it saves a lot of work: 1/(x² + 4x + 13) is bad at −2 ± 3i, and these lie √13 = 3.6 away. So R = 3.6. Stage 18 shows why the rule holds.

{% include viz.html type="function-plot" family="reach" caption="A function and the first terms of its series. Add terms and watch where the two agree. The shaded stretch is the one in which the series converges." %}

### Step 5: Differentiate and integrate, term by term

A polynomial is differentiated term by term. Can you do that with an endless one? Inside the radius, yes. And integrate too. The new series has the same R. (Why this needs a proof at all, you see in Step 7.)

*Differentiate* 1/(1 − x) = 1 + x + x² + x³ + …:

$$\frac{1}{(1-x)^2} = 1 + 2x + 3x^2 + 4x^3 + \dots$$

Now the numbers 1, 2, 3, 4, … are stored in a function. Multiply by x, and each number stands at its own power: x + 2x² + 3x³ + … = x/(1 − x)². Differentiate again and multiply by x again. Each $$n x^n$$ becomes $$n^2 x^n$$:

$$x + 4x^2 + 9x^3 + 16x^4 + \dots = \frac{x(1+x)}{(1-x)^3}$$

At x = 0.01 the right side is 0.0101/0.970299. That is the second fraction from the beginning.

*Integrate* 1/(1 + x) = 1 − x + x² − … from 0 to x:

$$\ln(1+x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \dots$$

A logarithm, made of plus and times. And from 1/(1 + x²):

$$\arctan x = x - \frac{x^3}{3} + \frac{x^5}{5} - \frac{x^7}{7} + \dots$$

An angle, made of plus and times. For x = 0.2 three terms give 0.2 − 0.002667 + 0.000064 = 0.197397. The true value is 0.197396.

{% include figure.html name="ps-family" caption="One series and its relatives. Every arrow is one line of calculation, and every arrow keeps the radius 1." %}

### Step 6: One function, one list

Can the same function have two different lists? No. If two power series have the same values on some stretch around 0, however short, then *all their coefficients are equal*. Put x = 0, and only $$c_0$$ is left, so these agree. Differentiate, put x = 0, and only $$c_1$$ is left. And so on.

This makes power series a tool for finding unknown functions. Write the function with unknown coefficients, put it into what you know about it, and compare the two sides power by power.

**A list with a rule.** Let F = x + x² + 2x³ + 3x⁴ + 5x⁵ + … carry the Fibonacci numbers. Multiplying by x moves the list one place, multiplying by x² two places. The rule "each is the sum of the two before" says that F is the sum of the two moved lists, except for the first x:

$$\begin{aligned} F &= x + xF + x^2F \\[4pt] F &= \frac{x}{1 - x - x^2} \end{aligned}$$

At x = 0.01 this is 0.01/0.9899 = 100/9899. The puzzle is solved. Such a function is called a **generating function** of the list. (In the paper of lesson 5.11 Euler went the other way: he took such a fraction and got a formula for the numbers.)

It knows more. Its nearest bad place is where 1 − x − x² = 0, at x = 0.618. So R = 0.618. By Step 2 there is only one number to which the ratio of neighbours can go, and that is 1/0.618 = 1.618. (R alone does not promise that the ratio settles. For 1, 2, 1, 2, … it jumps for ever, and R is still 1. Here it does settle, as the formula of lesson 5.6 shows.) *How fast a list grows can be read off the function*, without one number of the list.

**A root.** Which series has the square 1 + x? Try $$1 + c_1 x + c_2 x^2 + c_3 x^3 + \dots$$ Its square is

$$\begin{aligned} 1 &+ 2c_1\,x + (2c_2 + c_1^2)\,x^2 \\[4pt] &+ (2c_3 + 2c_1c_2)\,x^3 + \dots \end{aligned}$$

This must be 1 + x. So $$2c_1 = 1$$, and all other brackets are 0. One after the other: $$c_1 = \tfrac12$$, $$c_2 = -\tfrac18$$, $$c_3 = \tfrac1{16}$$.

$$\sqrt{1+x} = 1 + \frac x2 - \frac{x^2}{8} + \frac{x^3}{16} - \frac{5x^4}{128} + \dots$$

In lesson 5.8 there was a rule for the row of the binomial coefficients: multiply by (n − k)/(k + 1) to get the next. For n = ½ this row never ends. It is 1, ½, −⅛, 1/16, −5/128, … The same numbers. Newton saw that, and lesson 11.5 of this stage proves it for every exponent.

**An equation with a derivative.** Which function is its own derivative and starts at 1? With $$y = c_0 + c_1 x + c_2 x^2 + \dots$$ the equation y′ = y says

$$\begin{aligned} & c_1 + 2c_2 x + 3c_3 x^2 + \dots \\[4pt] &\quad = c_0 + c_1 x + c_2 x^2 + \dots \end{aligned}$$

So $$c_1 = c_0 = 1$$, then $$c_2 = \tfrac12$$, $$c_3 = \tfrac{1}{2 \cdot 3}$$, and in general $$c_n = \tfrac{1}{n!}$$. The only function with y′ = y and y(0) = 1 is $$e^x$$ (lesson 10.15). So

$$e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \frac{x^4}{4!} + \dots$$

with R = ∞. In lesson 5.8 you had this for x = 1 only, and with a promise. Now it is proved, for every x. And the method does not depend on the equation being one that you can solve. In Example 1 it finds a function that has no name.

### Step 7: What had to be proved

In the mixed practice of Stage 10 you integrated $$e^{-x^2}$$ term by term, and Problem 24 asked what would have to be shown. Here is why the question is not fussy. Look at this sum on the stretch from 0 to 1:

$$(1 - x) + (x - x^2) + (x^2 - x^3) + \dots$$

It folds up. After n terms it is $$1 - x^n$$. For every x below 1 that goes to 1. At x = 1 every term is 0, so the sum is 0. Every single term is a smooth curve. The sum has a *jump*. An endless sum can lose a property that every one of its partial sums has.

{% include figure.html name="ps-jump" caption="The partial sums 1 − xⁿ for n = 1, 2, 5, 20, 100. Each is a smooth curve down to 0 at x = 1. The limit is 1 everywhere, except at the last point." %}

The reason is the word *slow*. At x = 0.5 ten terms are enough. At x = 0.999 you need thousands. There is no number of terms that is enough for all x at once.

Inside the radius this cannot happen, if you keep a little away from the edge. Choose any ρ below R. For all x between −ρ and ρ the terms are at most $$\lvert c_n \rvert \rho^n$$, and that is a series of plain numbers with a sum. So its tail is a ceiling for the tail at *every* such x. One number of terms serves all of them. Then the curve of the partial sum lies in a thin ribbon around the whole function, and the area below it is wrong by no more than the area of the ribbon.

For $$e^{-x^2}$$ put −x² into the series of eˣ. There R = ∞, so any stretch is well inside, and the area may be added up term by term. The debt is paid.

## Where the formula comes from

**Why the stretch is even.** Let the series converge at some place $$x_0$$. Then its terms go to 0, so none of them is larger in size than some number M: $$\lvert c_n x_0^n \rvert \le M$$. Now take any x that is closer to 0. Then

$$\lvert c_n x^n \rvert = \lvert c_n x_0^n \rvert \cdot \left\lvert \frac{x}{x_0} \right\rvert^n \le M \left\lvert \frac{x}{x_0} \right\rvert^n$$

The right side is a geometric series with a ratio below 1. So the series converges at x, and absolutely. *Convergence at one place spreads to everything that is closer to 0, on both sides.* So there is one border R, or none.

**The integral.** Let ρ be below R, and let $$t_N$$ be the tail of $$\sum \lvert c_n \rvert \rho^n$$ after N terms. For every x from −ρ to ρ the function f and its partial sum $$S_N$$ differ by at most $$t_N$$. So for the areas from 0 to x

$$\left\lvert \int_0^x f\,dt - \int_0^x S_N\,dt \right\rvert \le \lvert x \rvert \cdot t_N$$

The right side goes to 0. The integrals of the partial sums are the partial sums of the integrated series. Done. (The same ribbon shows that f has no jumps, so that the integral exists.)

**The derivative.** Go backwards. Let g be the series of the derivatives, $$c_1 + 2c_2x + 3c_3x^2 + \dots$$ It has the same R: a factor n in front cannot hold out against a ratio below 1. By the result above, g may be integrated term by term, and that gives $$f(x) - c_0$$. So f is an antiderivative of g, and by the fundamental theorem f′ = g.

**The product.** Multiply two series as you multiply two polynomials, and collect equal powers:

$$\begin{aligned} &(a_0 + a_1x + \dots)(b_0 + b_1x + \dots) \\[4pt] &\quad = a_0b_0 + (a_0b_1 + a_1b_0)\,x \\[4pt] &\qquad + (a_0b_2 + a_1b_1 + a_2b_0)\,x^2 + \dots \end{aligned}$$

Here endlessly many products are put into another order. Inside both radii the series converge absolutely, and then order does not matter (lesson 11.1).

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Keep 1/(1 − x) = 1 + x + x² + … and three moves: put something in for x, differentiate, integrate. For the logarithm think "integral of 1/(1 + x)", for the arctangent "integral of 1/(1 + x²)". For eˣ think "its own derivative", and let the coefficients follow. For the radius ask how far it is to the nearest place where the function breaks, also off the line.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How tall can a wire stand?

Clamp a steel wire, 1 millimetre thick, upright in a vice. A short piece stands straight. A long piece bends over under its own weight, however carefully you set it up. Where is the border?

Measure x from the *top* of the wire down. Let θ(x) be the angle by which the wire leans at that place. At the depth x the piece above has the weight w · x, where w is the weight per metre. Go down by a small step dx. Because the wire leans, the weight above now hangs θ · dx farther to the side, and its bending force (weight times sideways distance) grows by w · x · θ · dx. What holds against it is the stiffness B of the wire times its curvature θ′. So

$$B\,\theta'' = -w\,x\,\theta$$

The minus says that the wire gets steeper on the way down to the clamp. At the top nothing bends the wire yet: θ′(0) = 0. At the clamp it stands straight: θ = 0 there.

For steel of 1 mm the quotient B/w is 0.162 cubic metres.

**Asked.** The length L for which a leaning wire can stay in balance. For shorter wires only θ = 0 is possible, and the wire springs back.

**Plan.** None of the methods of lesson 10.15 fits this equation. So write θ as a power series and compare coefficients. Then find the first place where θ is 0.

**Work.** First get rid of the numbers. With $$x = t \cdot (B/w)^{1/3}$$ the equation becomes

$$\theta'' = -t\,\theta$$

Let $$\theta = c_0 + c_1 t + c_2 t^2 + \dots$$ Differentiate twice, and below it write −tθ:

$$\begin{aligned} \theta'' = {} & 2c_2 + 6c_3 t + 12c_4t^2 \\[4pt] & + 20c_5t^3 + 30c_6t^4 + \dots \\[8pt] -t\theta = {} & - c_0 t - c_1 t^2 \\[4pt] & - c_2 t^3 - c_3 t^4 - \dots \end{aligned}$$

Compare power by power.

- No t: $$2c_2 = 0$$.
- t: $$6c_3 = -c_0$$.
- t²: $$12c_4 = -c_1$$, and $$c_1 = 0$$ because θ′(0) = 0. So $$c_4 = 0$$.
- t³: $$20c_5 = -c_2 = 0$$.
- t⁴: $$30c_6 = -c_3$$, so $$c_6 = \tfrac{c_0}{180}$$.

Only every third coefficient is not 0, and from one to the next you divide by −(2 · 3), −(5 · 6), −(8 · 9), −(11 · 12), … So

$$\begin{aligned} \frac{\theta}{c_0} = {} & 1 - \frac{t^3}{6} + \frac{t^6}{180} - \frac{t^9}{12960} \\[4pt] & + \frac{t^{12}}{1710720} - \dots \end{aligned}$$

The divisors grow without end, so R = ∞. The series is good for every length.

Now find the zero. Write u for t³:

| u | the five terms, with u for t³ |
| --- | --- |
| 7 | 0.0805 |
| 8 | −0.0149 |
| 7.8 | 0.0035 |
| 7.84 | −0.0002 |

So u = 7.837, and t is its cube root, 1.986. That is a pure number. It holds for every pole of even thickness, of any material:

$$L = 1.986 \cdot \left(\frac Bw\right)^{1/3}$$

For the wire: 1.986 · $$0.162^{1/3}$$ = 1.986 · 0.545 = 1.08 metres.

{% include figure.html name="ps-wire" caption="Left: a wire only 11 per cent too long to stand. Its tip already points sideways. Right: the angle, from the top down to the clamp, with the first partial sums. With four or five terms the crossing no longer moves." %}

**Close.** Test the series by putting it back: the second derivative of −t³/6 is −t, which is −t times the 1 ✓. The second derivative of t⁶/180 is t⁴/6, which is −t times −t³/6 ✓.

What does the formula say? For a round rod B/w grows with the *square* of the thickness, so L grows with the power ⅔ of it. A rod eight times as thick may be only four times as tall. For a wooden trunk of 50 cm the formula gives about 50 metres. And that is one reason why tall trees are not just larger copies of small ones. They must be thicker in proportion.

George Greenhill worked this out in 1881, with a pine in mind.

### Example 2: Your move. A robot picks strawberries

A picking robot grabs a berry. The grab holds with the chance 0.7. If not, it tries again, as often as it needs to. Every grab, good or not, bruises the berry with the chance 0.1.

- (a) What is the chance $$p_n$$ that exactly n grabs are needed? Put these chances into a power series $$G(x) = p_1x + p_2x^2 + \dots$$ and find a short formula. What is G(1)?
- (b) What share of the berries comes out without a bruise? (What is the chance after n grabs? Do you see your series in that?)
- (c) How many grabs does a berry need on average? Write this as a value of G′.
- (d) A tray takes two berries. With which chance does the robot need exactly four grabs for it?

<details class="check" markdown="1">
<summary>Part (a): the chances in one function</summary>

n − 1 misses and then a hit: $$p_n = 0.7 \cdot 0.3^{n-1}$$. So

$$\begin{aligned} G(x) &= 0.7x\,(1 + 0.3x + 0.3^2x^2 + \dots) \\[4pt] &= \frac{0.7x}{1 - 0.3x} \end{aligned}$$

G(1) = 0.7/0.7 = 1. All chances together make 1, as they must. (R is 1/0.3 = 3.33, so x = 1 is well inside.)

</details>

<details class="check" markdown="1">
<summary>Part (b): without a bruise</summary>

After n grabs the berry is whole with the chance $$0.9^n$$. So the share is $$p_1 \cdot 0.9 + p_2 \cdot 0.9^2 + p_3 \cdot 0.9^3 + \dots$$ That is G(0.9) = 0.63/0.73 = 0.863. About 86 of 100.

This is what the x can *mean*: a chance that something goes well in each single step. G(x) is then the chance that it goes well all the way.

</details>

<details class="check" markdown="1">
<summary>Part (c): the mean</summary>

The mean is $$1 \cdot p_1 + 2 \cdot p_2 + 3 \cdot p_3 + \dots$$ Differentiating brings each n down in front, and x = 1 makes the powers vanish. So the mean is G′(1).

$$\begin{aligned} G'(x) &= \frac{0.7}{(1 - 0.3x)^2} \\[4pt] G'(1) &= \frac{0.7}{0.49} = 1.43 \end{aligned}$$

</details>

<details class="check" markdown="1">
<summary>Part (d): two berries</summary>

Four grabs in all can be 1 + 3, 2 + 2 or 3 + 1. The chance is $$p_1p_3 + p_2p_2 + p_3p_1$$. That is exactly what stands before x⁴ when you multiply G by itself. *Adding two independent numbers means multiplying their functions.*

G² = 0.49x² · 1/(1 − 0.3x)². From Step 5, 1/(1 − y)² = 1 + 2y + 3y² + … with y = 0.3x. The x² in that is 3 · 0.09 = 0.27. So the chance is 0.49 · 0.27 = 0.132.

</details>

{% include figure.html name="ps-chance" caption="One function knows everything about the robot. Its height at 1 is the sum of the chances, its height at 0.9 the share of whole berries, its slope at 1 the mean." %}

### Example 3: Off the usual path. The altimeter that dived

A maker of hiking watches builds in a pressure sensor. The height above the sea follows from the air pressure p and the pressure $$p_0$$ at sea level:

$$h = 8000\ \text{m} \cdot \ln\frac{p_0}{p}$$

The chip in the watch can only add, subtract, multiply and divide. So the programmer writes $$p_0/p = 1 + x$$ and uses the series from Step 5, up to the sixth term:

$$\ln(1+x) \approx x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \frac{x^5}{5} - \frac{x^6}{6}$$

She tests it in the hills. At 500 metres it is exact, at 1,500 metres too. The watch is sold. Then a letter arrives from the Andes, and one from Nepal.

| true height | the watch shows |
| --- | --- |
| 1,500 | 1,500 |
| 3,000 | 2,997 |
| 4,500 | 4,403 |
| 5,500 | 4,932 |
| 8,000 | −12,320 |

**The wrong turn.** "Six terms are not enough up there. We take eight." With eight terms it shows 1,500 at 1,500 metres and 2,999 at 3,000. At 8,000 metres it now shows −37,768.

**What went wrong.** The series of ln(1 + x) has R = 1. At 8,000 metres $$p_0/p$$ is 2.72, so x = 1.72. That is outside. Out there the terms xⁿ/n *grow*, and every further term makes the result worse. The formula has been proved, but only for x between −1 and 1. The border is at $$p_0/p$$ = 2, and that is a height of 8000 · ln 2 = 5,545 metres. A little below it the series converges, but slowly: at 4,500 metres x is 0.755, and the first term that is left out is still 0.020.

{% include figure.html name="ps-altimeter" caption="What the watch shows with four, six and eight terms, against the true height. On the left of the border more terms help. On the right they do harm in the end, and the farther out, the sooner. Just behind the border the first few still seem to help, and that makes it treacherous." %}

**The right way.** Do not add terms. *Change the x.* There are two ways to do it.

*Turn the fraction over.* ln(p₀/p) = −ln(p/p₀), and p/p₀ lies between 0 and 1. With z = 1 − p/p₀

$$h = 8000\left(z + \frac{z^2}{2} + \frac{z^3}{3} + \dots\right)$$

z is always below 1. Now the series converges at every height, and all terms are positive. But at 8,000 metres z = 0.632, so it still takes some fifteen terms.

*Better: use both sides at once.* Take ln(1 + y) and subtract ln(1 − y). The even powers cancel:

$$\ln\frac{1+y}{1-y} = 2\left(y + \frac{y^3}{3} + \frac{y^5}{5} + \dots\right)$$

Which y gives (1 + y)/(1 − y) = p₀/p? Solve it: $$y = \tfrac{p_0 - p}{p_0 + p}$$. At the top of Mount Everest the pressure is about a third of that at sea level. Then y = ½, and four terms are

$$\begin{aligned} & 2\,(0.5 + 0.041667 \\[4pt] &\quad + 0.00625 + 0.001116) = 1.09807 \end{aligned}$$

against ln 3 = 1.09861. The watch would show 8,785 instead of 8,789 metres. Four terms, and four metres.

**How to notice.** Before you use a series, ask two things. *What is R?* And *how large can my x become?* Not in the test, but in the life of the thing. A series that is perfect in the middle gives no sign that there is an edge. If you see the terms of a sum growing, stop. And if somebody proposes more terms, ask first what the terms do.

## What people get wrong

**The formula is used outside.** 1 + 2 + 4 + 8 + … = 1/(1 − 2) = −1. A sum of positive numbers that is negative. *How to notice:* write the stretch next to every series, always: "for $$\lvert x \rvert < 1$$". It belongs to the formula like a unit to a number.

**Something is put in, and the radius stays.** "ln(1 + x) works up to 1, so ln(1 + 3x) works up to 1." No: 3x must be below 1. *How to notice:* say what must be small. It is not x. It is the thing in the place of x.

**The constant is lost.** 1/(2 + x) is integrated, and somebody writes ln(2 + x) = x/2 − x²/8 + … At x = 0 the left side is 0.69 and the right side 0. *How to notice:* put in x = 0. Integrals start at 0, so the value at 0 must be added: ln 2 + x/2 − x²/8 + …

**The list is one place off.** Differentiating $$\sum x^n$$ gives $$\sum n x^{n-1}$$. The number before x³ is 4, not 3. *How to notice:* write out the first three terms. Always. Never trust a sum sign that you have not opened.

**Two series are multiplied place by place.** (1 + x + x² + …)² is not 1 + x² + x⁴ + …, and also not 1 + x + x² + … *How to notice:* do it with two polynomials of three terms. Every term meets every other.

**The ends are taken along.** $$\sum \tfrac{x^n}{n^2}$$ converges at x = 1. Its derivative $$\sum \tfrac{x^{n-1}}{n}$$ does not. *How to notice:* differentiating and integrating keep R, but not the ends. Test the ends anew each time.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** For which x do these series have a value? Find R first, then look at the two ends. All sums start at n = 1.

- (a) $$\sum \frac{x^n}{3^n}$$
- (b) $$\sum \frac{x^n}{\sqrt n}$$
- (c) $$\sum \frac{x^n}{n^2 \, 5^n}$$
- (d) $$\sum \frac{x^{2n}}{4^n}$$
- (e) $$\sum \frac{x^{2n}}{(2n)!}$$
- (f) $$\sum n^n x^n$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A geometric series with the ratio x/3. R = 3. At both ends the terms are 1 or −1 in size. They do not go to 0. So −3 < x < 3.

(b) The ratio of the coefficients √n/√(n + 1) goes to 1. R = 1. At x = 1 it is a p-series with p = ½: no sum. At x = −1 the signs take turns and the terms sink to 0: a sum. So −1 ≤ x < 1.

(c) R = 5. At x = 5 and at x = −5 the terms are 1/n² in size: both ends belong to it. So −5 ≤ x ≤ 5.

(d) Here the power goes up by *two* at each step. The ratio is x²/4. It is below 1 for $$\lvert x \rvert < 2$$. R = 2, not 4. At the ends every term is 1. So −2 < x < 2.

(e) The ratio is x²/((2n + 1)(2n + 2)) and goes to 0 for every x. R = ∞.

(f) Take the root: $$\sqrt[n]{n^n \lvert x \rvert^n} = n \lvert x \rvert$$. It grows without end for every x except 0. R = 0.

**Check.** (d) with x = 1.9: 3.61/4 = 0.9025, below 1 ✓. With x = 3 the ratio would be 2.25, so R = 4 cannot be right ✓.

**Answer:** (a) −3 < x < 3. (b) −1 ≤ x < 1. (c) −5 ≤ x ≤ 5. (d) −2 < x < 2. (e) all x. (f) only x = 0.

</details>

**2.** Build these series from 1/(1 − x). Give the first four terms that are not 0, and R. No ratio test.

- (a) $$\frac{1}{1 + 5x}$$
- (b) $$\frac{1}{4 - x}$$
- (c) $$\frac{x^2}{1 - x^3}$$
- (d) $$\frac{3}{2 + x^2}$$
- (e) $$\frac{1}{(1-x)^3}$$
- (f) $$\ln(1 - x)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put −5x in. 1 − 5x + 25x² − 125x³ + … The 5x must be below 1: R = 1/5.

(b) Take out the 4: ¼ · 1/(1 − x/4) = 1/4 + x/16 + x²/64 + x³/256 + … R = 4.

(c) Put x³ in, then move two places: x² + x⁵ + x⁸ + x¹¹ + … R = 1.

(d) 3/2 · 1/(1 + x²/2) = 3/2 − 3x²/4 + 3x⁴/8 − 3x⁶/16 + … Here x²/2 must be below 1: R = √2 = 1.41.

(e) The derivative of 1/(1 − x)² is 2/(1 − x)³. So differentiate 1 + 2x + 3x² + 4x³ + 5x⁴ + … to 2 + 6x + 12x² + 20x³ + … and halve it: 1 + 3x + 6x² + 10x³ + … These are the triangular numbers. R = 1.

(f) Put −x into the series of ln(1 + x): −x − x²/2 − x³/3 − x⁴/4 − … All signs are minus. R = 1.

**Check.** Bad places: (a) −1/5. (b) 4. (d) $$\pm\sqrt2\,i$$. Their distances from 0 are the radii ✓. (e) at x = 0.1: 1/0.729 = 1.3717, and 1 + 0.3 + 0.06 + 0.01 = 1.37 ✓.

**Answer:** (a) 1 − 5x + 25x² − 125x³, R = 0.2. (b) 1/4 + x/16 + x²/64 + x³/256, R = 4. (c) x² + x⁵ + x⁸ + x¹¹, R = 1. (d) 3/2 − 3x²/4 + 3x⁴/8 − 3x⁶/16, R = √2. (e) 1 + 3x + 6x² + 10x³, R = 1. (f) −x − x²/2 − x³/3 − x⁴/4, R = 1.

</details>

**3.** Four functions (thick) with two partial sums of their power series, one with few terms and one with many (dashed).

{% include figure.html name="ps-read" caption="Four functions, each with a short and a long partial sum." %}

- (a) Read R in each picture.
- (b) In which picture does the longer partial sum help everywhere?
- (c) In which picture can you *not* see on the line why the series stops there?
- (d) In picture D the function goes on to the right without any trouble. Why does the series stop at 1 on the right side?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A: the dashed curves leave the function near −1 and near 1. R = 1. B: they follow it up to nearly 2 and leave it at about −2. R = 2. C: the longer one is right on the whole picture. R = ∞. D: they leave it at 1, and on the left the function falls away at −1. R = 1.

(b) In C. In the others the long sum is better inside and *worse* outside.

(c) In A. The function is a smooth hill. Its bad places are i and −i, beside the line.

(d) Because the stretch is always even. ln(1 + x) has a bad place at −1. That sets R = 1, and then the series ends at 1 as well, although nothing happens there.

**Check.** B is 1/(2 − x). Its pole at 2 fits ✓.

**Answer:** (a) 1, 2, ∞, 1. (b) C. (c) A. (d) The pole-like fall at −1 fixes the radius for both sides.

</details>

**4.** Which numbers are these? In each sum look for a known series, and for the x that was put in.

- (a) $$\frac13 + \frac29 + \frac{3}{27} + \frac{4}{81} + \dots$$
- (b) $$\frac12 + \frac{1}{2 \cdot 4} + \frac{1}{3 \cdot 8} + \frac{1}{4 \cdot 16} + \dots$$
- (c) $$1 + 2 + \frac{4}{2} + \frac{8}{6} + \frac{16}{24} + \dots$$
- (d) $$\frac14 + \frac{4}{16} + \frac{9}{64} + \frac{16}{256} + \dots$$
- (e) $$1 - \frac{1}{3 \cdot 3} + \frac{1}{5 \cdot 9} - \frac{1}{7 \cdot 27} + \dots$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x + 2x² + 3x³ + … = x/(1 − x)² with x = 1/3: (1/3)/(4/9) = 3/4.

(b) x + x²/2 + x³/3 + … = −ln(1 − x) with x = ½: −ln ½ = ln 2.

(c) $$1 + x + \tfrac{x^2}{2!} + \dots = e^x$$ with x = 2: e² = 7.389.

(d) x + 4x² + 9x³ + … = x(1 + x)/(1 − x)³ with x = ¼: (5/16)/(27/64) = 20/27.

(e) The odd numbers point to the arctangent. arctan x = x − x³/3 + x⁵/5 − … Take one x out: arctan(x)/x = 1 − x²/3 + x⁴/5 − … With x² = 1/3 this is our sum. So x = 1/√3, and the angle with this tangent is π/6. The sum is √3 · π/6 = 0.9069.

**Check.** (a) 0.3333 + 0.2222 + 0.1111 + 0.0494 + 0.0206 + 0.0082 = 0.745, and the rest is small ✓. (e) 1 − 0.1111 + 0.0222 − 0.0053 + 0.0014 = 0.9072 ✓.

**Answer:** (a) 3/4. (b) ln 2 = 0.693. (c) e² = 7.389. (d) 20/27 = 0.741. (e) √3 · π/6 = 0.907.

</details>

**5.** What does it do to a list when you multiply its function by 1/(1 − x)?

- (a) Multiply $$(c_0 + c_1x + c_2x^2 + \dots)(1 + x + x^2 + \dots)$$ and write down the first four coefficients. Say in words what happened to the list.
- (b) Start with 1/(1 − x) and multiply by 1/(1 − x) again and again. Write down four lists. Where have you seen these numbers?
- (c) Which list belongs to $$\frac{-\ln(1-x)}{1-x}$$?
- (d) What is $$\frac{1}{2} + \frac{1 + \frac12}{4} + \frac{1 + \frac12 + \frac13}{8} + \dots$$?
- (e) Which multiplication undoes the step, and what does it do to a list?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$c_0$$, then $$c_0 + c_1$$, then $$c_0 + c_1 + c_2$$, then $$c_0 + c_1 + c_2 + c_3$$. The list turns into its *running totals*.

(b) 1, 1, 1, 1, … then 1, 2, 3, 4, … then 1, 3, 6, 10, … then 1, 4, 10, 20, … Each is the running total of the one before. They are the slanting lines in Pascal's triangle.

(c) −ln(1 − x) carries 0, 1, ½, ⅓, … So the running totals are 0, 1, 1 + ½, 1 + ½ + ⅓, … the harmonic numbers $$H_n$$ of lesson 5.3.

(d) That is (c) at x = ½: (ln 2)/(½) = 2 ln 2 = 1.386.

(e) Multiply by 1 − x. The coefficients become $$c_n - c_{n-1}$$: the *differences* of the list. Totals and differences undo each other, as integral and derivative do.

**Check.** (d) 0.5 + 0.375 + 0.2292 + 0.1302 + 0.0714 + 0.0383 = 1.344 after six terms, and it still grows a little ✓.

**Answer:** (a) Running totals. (b) 1, 1, 1, 1; 1, 2, 3, 4; 1, 3, 6, 10; 1, 4, 10, 20, from Pascal's triangle. (c) The harmonic numbers. (d) 2 ln 2 = 1.386. (e) Multiplying by 1 − x. It gives the differences.

</details>

### In the wild

**6.** A village pumps drinking water out of a well. Around it the ground water sinks. How far has it sunk at a farm 100 metres away? Charles Theis found the formula in 1935:

$$\begin{aligned} s &= \frac{Q}{4\pi T}\,W(u) \\[4pt] W(u) &= \int_u^{\infty} \frac{e^{-t}}{t}\,dt \end{aligned}$$

Q is the pumped water per second, T says how easily the ground lets water through, and u = r²S/(4Tt) gets smaller with the time t. The integral has no formula. In lesson 10.13 a similar one turned up, and with it one can write

$$W(u) = -0.5772 - \ln u + \int_0^u \frac{1 - e^{-t}}{t}\,dt$$

- (a) Find the power series of (1 − e⁻ᵗ)/t, and integrate it. What is R?
- (b) Calculate W(0.1). How many terms does it need for four digits?
- (c) Q = 0.01 cubic metres per second, T = 0.005 square metres per second, S = 0.0002, r = 100 metres. How far has the water sunk after one day, after 10 days, after 100 days?
- (d) From one of these numbers to the next it is always the same step. Why? What does that say about the hope that the water will soon stop sinking?
- (e) A colleague always leaves the integral away and calculates with −0.5772 − ln u. When is that all right? What does it give for u = 1?

{% include figure.html name="ps-well" caption="The water level at the farm. On an ordinary time axis it seems to settle. On a logarithmic axis you see that it sinks by the same step for every factor of 10." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) e⁻ᵗ = 1 − t + t²/2 − t³/6 + t⁴/24 − … So 1 − e⁻ᵗ = t − t²/2 + t³/6 − … and, divided by t, 1 − t/2 + t²/6 − t³/24 + … Integrate from 0 to u:

$$u - \frac{u^2}{4} + \frac{u^3}{18} - \frac{u^4}{96} + \dots$$

In general the term is $$\pm\tfrac{u^n}{n \cdot n!}$$. R = ∞. (The 1/t looked dangerous at 0. In the series it has gone.)

(b) −0.57722 + 2.30259 = 1.72537. Then + 0.1 − 0.0025 + 0.00006 gives 1.82293. Three terms.

(c) Q/(4πT) = 0.01/0.06283 = 0.1592 metres. One day is 86,400 seconds: u = 10,000 · 0.0002/(4 · 0.005 · 86,400) = 2/1,728 = 0.001157.

W = −0.5772 + 6.7615 + 0.0012 = 6.1855, so s = 0.984 metres. After 10 days u is a tenth: W = 8.487 and s = 1.351 metres. After 100 days W = 10.790 and s = 1.717 metres.

(d) For small u only the logarithm counts. A factor of 10 in the time makes −ln u larger by ln 10 = 2.303. That is 0.366 metres each time, for ever. From day 100 to day 1,000 it sinks as far as from day 1 to day 10. It seems to come to rest, but this formula never lets it rest. (In reality rain or a river stops it. If there is neither, the well is living off its savings.)

(e) As long as u is small, so late and near the well. At u = 0.01 it leaves out 0.01 of 4.04, which is a quarter of a percent. At u = 1 it gives −0.577, a *negative* sinking. True is −0.5772 + 1 − 0.25 + 0.0556 − 0.0104 + 0.0017 − 0.0002 = 0.219.

**Check.** The unit of Q/T is (m³/s)/(m²/s) = m ✓.

**Answer:** (a) u − u²/4 + u³/18 − …, R = ∞. (b) 1.8229, three terms. (c) 0.98, 1.35 and 1.72 metres. (d) ln u changes by the same amount for each factor of 10. It never stops by itself. (e) For u below about 0.01. At u = 1 it gives −0.58 instead of 0.22.

</details>

**7.** A radio host must fill a gap of n minutes with jingles. She has one of 1 minute, one of 2 and one of 3 minutes, and each may be played as often as she likes. How many different programmes are there? (1 + 2 and 2 + 1 are different.)

- (a) Let $$a_n$$ be the number of programmes, with $$a_0 = 1$$. Look at the *first* jingle and find a rule for $$a_n$$.
- (b) Turn the rule into an equation for $$A = a_0 + a_1x + a_2x^2 + \dots$$ and solve it.
- (c) How many programmes are there for 10 minutes?
- (d) The nearest bad place of A is at x = 0.5437. By which factor does the number grow with each further minute? Compare with (c).
- (e) The 1-minute jingle is lost. Which lengths can no longer be filled? How many programmes of 10 minutes are left?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) After a first jingle of 1, 2 or 3 minutes there are n − 1, n − 2 or n − 3 minutes left. So $$a_n = a_{n-1} + a_{n-2} + a_{n-3}$$, where numbers with a negative index count as 0.

(b) A = 1 + xA + x²A + x³A. So

$$A = \frac{1}{1 - x - x^2 - x^3}$$

(There is another way to see this. Let J = x + x² + x³ be the function of one jingle. Then J² belongs to two jingles, J³ to three, and all together 1 + J + J² + … = 1/(1 − J).)

(c) 1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274. So 274.

(d) The terms $$a_nx^n$$ neither shrink nor grow much at the border, so $$a_n$$ grows like $$(1/0.5437)^n = 1.839^n$$. And 274/149 = 1.839 ✓.

(e) Now A = 1/(1 − x² − x³) and $$a_n = a_{n-2} + a_{n-3}$$: 1, 0, 1, 1, 1, 2, 2, 3, 4, 5, 7. Only 1 minute cannot be filled. For 10 minutes there are 7.

**Check.** (c) n = 3: 3, 1 + 2, 2 + 1, 1 + 1 + 1, that is 4 ✓. (e) n = 10: from five times 2 there is 1 way, from two 2s and two 3s there are 6. Together 7 ✓.

**Answer:** (a) $$a_n = a_{n-1} + a_{n-2} + a_{n-3}$$. (b) 1/(1 − x − x² − x³). (c) 274. (d) 1.839 per minute. (e) Only 1 minute. 7 programmes.

</details>

**8.** Square roots without a calculator. You know $$\sqrt{1+x} = 1 + \tfrac x2 - \tfrac{x^2}{8} + \tfrac{x^3}{16} - \dots$$

- (a) Write √26 as $$5\sqrt{1 + x}$$. Calculate it with the four terms given above.
- (b) Write √1000 as $$32\sqrt{1 - x}$$. (32² is 1,024.) Again four terms.
- (c) For √2 somebody puts x = 1. Calculate the sums with one, two, three, four and five terms. What do you think of it?
- (d) 1.4² = 1.96. Use this for √2, and compare.
- (e) Make a recipe out of it: how do you find a good series for the root of N?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 26 = 25 · 1.04. So x = 0.04: 1 + 0.02 − 0.0002 + 0.000004 = 1.019804. Times 5: 5.09902. True: 5.0990195.

(b) 1000/1024 = 0.9765625, so x = 0.0234375 with a minus. With the minus *all* terms are negative: 1 − 0.0117188 − 0.0000687 − 0.0000008 = 0.9882117. Times 32: 31.62277. True: 31.6227766.

(c) 1, 1.5, 1.375, 1.4375, 1.3984. The sums swing around 1.4142 and come closer very slowly. x = 1 is the *end* of the stretch. It still converges there, but after five terms not even the second digit is safe.

(d) 2/1.96 = 1.020408 = 1 + 1/49. So √2 = 1.4 · (1 + 1/98 − 1/19,208 + …) = 1.4 · (1 + 0.0102041 − 0.0000521) = 1.4142128. Three terms, and the error is below a millionth.

(e) Look for a number a whose square is near N. Then

$$\sqrt N = a\sqrt{1 + x} \qquad\text{with}\qquad x = \frac{N - a^2}{a^2}$$

The nearer a² is to N, the smaller x, and each term gives as many new digits as x has zeros. Do not bring more terms. Bring a better a.

**Check.** (a) 5.09902² = 26.000005 ✓. (d) 1.4142128² = 1.999998 ✓.

**Answer:** (a) 5.09902. (b) 31.62277. (c) 1, 1.5, 1.375, 1.4375, 1.3984: far too slow. (d) 1.414213. (e) Split off the square of a good guess.

</details>

**9.** A memory chip stores bytes of 8 bits. Through cosmic rays and age each bit has the chance p of being flipped, one independent of the other. A parity check looks whether the number of ones is still even or odd as before. So it notices every *odd* number of flips. An even number slips through.

- (a) Let $$g_k$$ be the chance of exactly k flips. Why is $$g_0 + g_1x + g_2x^2 + \dots = (1 - p + px)^8$$?
- (b) Call this function G. What does (G(1) + G(−1))/2 calculate?
- (c) p = 0.01. With which chance is the byte wrong and the check does not notice it?
- (d) The line is quite dead: p = ½. What does the check say then? And what if you protect 1,000 bits with one single check at p = 0.01?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) One bit has the function (1 − p) + p · x: no flip with the chance 1 − p, one flip with the chance p. Numbers of independent things are added by multiplying their functions (Example 2). Eight bits: the eighth power.

(b) G(1) is the sum of all $$g_k$$. In G(−1) the odd ones have a minus. In the sum the odd ones cancel, and the even ones count double. Halved, it is $$g_0 + g_2 + g_4 + \dots$$: the chance of an *even* number of flips. *This is how one takes every second term out of a series.*

(c) G(1) = 1 and G(−1) = (1 − 2p)⁸ = 0.98⁸ = 0.85076. So an even number has the chance 0.92538. Among these is the case without a flip: 0.99⁸ = 0.92274. The difference is 0.00264. Of 10,000 bytes about 26 are wrong without anybody noticing.

(d) At p = ½ G(−1) = 0. An even number has the chance ½, whatever the data were. The check is a coin toss. With 1,000 bits at p = 0.01 G(−1) = 0.98¹⁰⁰⁰, about 0.000000002. That is a coin toss too. One parity bit is good for a *short* piece with rare faults.

**Check.** (c) Mostly there are exactly two flips: 28 pairs · 0.01² · 0.99⁶ = 0.00264 ✓.

**Answer:** (a) One factor for each bit. (b) The chance of an even number. (c) 0.0026. (d) Half of all cases pass, so the check says nothing. The same for the long block.

</details>

**10.** Hold a chain of 1 metre at its upper end and let it swing gently as a whole. How long does one swing take? A stick or a ball on a thread would be easy. In a chain the tension grows from bottom to top.

Let x be the height above the free lower end, and y(x) how far the chain is off to the side there at the turning point. At the height x the piece below pulls with its weight w · x, where w is the weight per metre. The sideways part of this pull is w · x · y′. On a small piece of the chain it pulls at the upper end one way and at the lower end the other way, so w · (x y′)′ · dx is left over. By Newton's law that is the mass w · dx/g times the acceleration, and in a swing with the period P the acceleration is −ω²y. So

$$(x\,y')' = -\frac{\omega^2}{g}\,y \qquad\text{with}\qquad \omega = \frac{2\pi}{P}$$

- (a) With u = ω²x/g it becomes (u y′)′ = −y. Find the power series with y = 1 at u = 0.
- (b) What is R?
- (c) The upper end is held fast, so y = 0 there. Find the first zero of the series to three digits. (Six terms, with u = 1.4 and u = 1.45.)
- (d) How long is the period of the chain of 1 metre? Compare it with a ball on a thread of 1 metre, $$P = 2\pi\sqrt{L/g}$$. Try it with a necklace.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let $$y = c_0 + c_1u + c_2u^2 + \dots$$ Then $$u\,y' = c_1u + 2c_2u^2 + 3c_3u^3 + \dots$$ and the derivative of that is $$c_1 + 4c_2u + 9c_3u^2 + \dots$$ This must be −y. So $$c_1 = -c_0$$, $$4c_2 = -c_1$$, $$9c_3 = -c_2$$. Each step divides by −n²:

$$\begin{aligned} y = {} & 1 - u + \frac{u^2}{4} - \frac{u^3}{36} \\[4pt] & + \frac{u^4}{576} - \frac{u^5}{14400} + \dots \end{aligned}$$

(b) The ratio of the coefficients is 1/(n + 1)² and goes to 0. R = ∞.

(c) At u = 1.4: 1 − 1.4 + 0.49 − 0.07622 + 0.00667 − 0.00037 = 0.0201. At u = 1.45: 1 − 1.45 + 0.52563 − 0.08468 + 0.00767 − 0.00045 = −0.0018. The zero lies at 1.4 + 0.05 · 0.0201/0.0219 = 1.446.

(d) ω²L/g = 1.446, so $$P = 2\pi\sqrt{L/(1.446\,g)}$$. For 1 metre: 2π · √(1/14.19) = 1.67 seconds. The ball on the thread needs 2.01 seconds. The chain swings like a pendulum of 1/1.446 = 0.69 of its length.

**Check.** Compare with a stiff rod. It swings like a pendulum of ⅔ of its length. The chain is close to it, which is sensible ✓.

**Answer:** (a) $$\sum (-1)^n \tfrac{u^n}{(n!)^2}$$. (b) ∞. (c) 1.446. (d) 1.67 seconds against 2.01 seconds.

Daniel Bernoulli studied this chain in the 1730s. The function is known today under the name of Bessel, whose measurement of a star you read in Stage 6.

</details>

### Stretch

**11.** More messages in fractions.

- (a) Find a fraction that shows the cubes: 0.001 008 027 064 125 …
- (b) 1/998,001 = 0.000 001 002 003 004 … Why? And which of the numbers from 000 to 999 is missing in the row? Why just this one?
- (c) What do the digits of 1/98 show? How far does it go well? What would you divide by to get farther?
- (d) Is there a fraction that shows 1, 1, 2, 6, 24, 120, 720, …, the factorials, if you give each number enough places? Is there any function that carries this list?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From n² to n³ it is one more "differentiate and multiply by x". The function of the squares is (x + x²)/(1 − x)³. By the quotient rule its derivative is

$$\begin{aligned} & \frac{(1 + 2x)(1 - x) + 3(x + x^2)}{(1-x)^4} \\[4pt] &\quad = \frac{1 + 4x + x^2}{(1-x)^4} \end{aligned}$$

So the cubes belong to x(1 + 4x + x²)/(1 − x)⁴. At x = 0.001 this is 0.001004001/0.996005996001, or 1004001000/996005996001.

(b) 998,001 = 999². So the fraction is x²/(1 − x)² with x = 0.001, and that is x² + 2x³ + 3x⁴ + … The first block is empty, then come 1, 2, 3, … It goes well up to 997. The number 1,000 has four digits. Its 1 is carried to the block of the 999. That becomes 1,000 too, so it shows 000 and hands a 1 to the 998. The 998 shows 999. So the row ends 996 997 999 000, and then it begins again with 001. The missing number is 998.

(c) 1/98 = 0.01 · 1/(1 − 0.02) = 0.01 + 0.0002 + 0.000004 + … These are the powers of two: 0.01 02 04 08 16 32 65 … The 64 has already got a 1 from the 128. With 1/998 it goes well up to 256: 0.001 002 004 008 016 032 064 128 256 513 …

(d) No. The series $$\sum n!\,x^n$$ has R = 0. However small x is, the terms begin to grow some day. You may give each number k digits: from some place on n! has more than k · n digits, and everything runs into everything. No function has this as its converging power series.

**Check.** (a) The first blocks of 1004001000/996005996001 on a calculator: 0.001008027064 ✓. (b) 999² = 998,001 ✓.

**Answer:** (a) 1004001000/996005996001. (b) It is 1/999², which carries 1, 2, 3, … The 998 is missing, because of the carry. (c) Powers of 2, right up to 32. 1/998 is right up to 256. (d) No, R = 0.

</details>

**12.** 2n people sit round a table. All at once, everybody shakes hands with one other person, so there are n handshakes. No two pairs of arms may cross. In how many ways can that be done?

- (a) Find the number $$C_n$$ for n = 1, 2 and 3 by drawing.
- (b) Look at the handshake of one fixed person. It cuts the table into two sides. Show that $$C_n = C_0C_{n-1} + C_1C_{n-2} + \dots + C_{n-1}C_0$$ with $$C_0 = 1$$.
- (c) Turn that into an equation for C(x) and solve it. A quadratic equation has two solutions. Which one is right?
- (d) Use the series of the root and find the first six numbers. How many ways are there for ten people?
- (e) By about which factor does the number grow for each further pair, if there are many?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1, 2 and 5.

{% include figure.html name="ps-hands" caption="The five ways for six people." %}

(b) The person's partner must leave an *even* number on each side, or somebody there would find no partner without crossing. Let 2i people sit on one side. Then 2(n − 1 − i) sit on the other. The sides have nothing to do with each other: $$C_iC_{n-1-i}$$ ways. Add over all i.

(c) The sum on the right is what stands before $$x^{n-1}$$ in C². (Multiplying two series is just this.) With one x more, and with the $$C_0 = 1$$ that no rule gives:

$$\begin{aligned} C &= 1 + x\,C^2 \\[4pt] C &= \frac{1 \pm \sqrt{1 - 4x}}{2x} \end{aligned}$$

At x = 0 we need C = 1. With the plus the top is 2 and the bottom 0. That goes to infinity. So take the minus.

(d) Put −4x into √(1 + x). You need two more coefficients than Step 6 gave. The row goes on with the rule "multiply by (½ − k)/(k + 1)": after −5/128 come 7/256 and −21/1024. So

$$\begin{aligned} \sqrt{1 - 4x} = {} & 1 - 2x - 2x^2 - 4x^3 \\[4pt] & - 10x^4 - 28x^5 - 84x^6 - \dots \end{aligned}$$

Subtract from 1 and divide by 2x: C = 1 + x + 2x² + 5x³ + 14x⁴ + 42x⁵ + … For ten people n = 5: 42 ways.

(e) The root has its bad place at x = ¼. So R = ¼, and the number grows by a factor that goes to 4.

**Check.** With (b): $$C_5$$ = 1 · 14 + 1 · 5 + 2 · 2 + 5 · 1 + 14 · 1 = 42 ✓.

**Answer:** (a) 1, 2, 5. (b) As shown. (c) $$C = \tfrac{1 - \sqrt{1-4x}}{2x}$$. (d) 1, 1, 2, 5, 14, 42. Ten people: 42. (e) Nearly 4.

</details>

**13.** At the very edge. At x = 1 the series of the arctangent becomes 1 − ⅓ + ⅕ − ¹⁄₇ + … In lesson 11.2 you saw that it has a sum. Is the sum arctan 1 = π/4? The proofs above only hold for x < 1.

Let $$s_n = c_0 + \dots + c_n$$ go to s. For x < 1 let $$f(x) = \sum c_nx^n$$.

- (a) Use Problem 5 to show: $$f(x) = (1 - x)(s_0 + s_1x + s_2x^2 + \dots)$$
- (b) Show: $$f(x) - s = (1 - x)\sum (s_n - s)\,x^n$$
- (c) Choose a small ε. From some N on all $$\lvert s_n - s \rvert$$ are below ε. Split the sum there, and show that f(x) goes to s when x goes to 1 from below.
- (d) What follows for 1 − ⅓ + ⅕ − …? And for 1 − ½ + ⅓ − …?
- (e) Now 1 − 1 + 1 − 1 + … What is f, and where does it go for x → 1? Is that a contradiction to (c)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiplying by 1/(1 − x) turns the list $$c_n$$ into its running totals $$s_n$$. So $$\tfrac{f(x)}{1-x} = \sum s_nx^n$$. Multiply by 1 − x.

(b) $$(1 - x)\sum x^n = 1$$. So s is the same as $$(1 - x)\sum s\,x^n$$. Subtract this from (a).

(c) Split at N:

$$\begin{aligned} \lvert f(x) - s \rvert \le {} & (1 - x)\sum_{n<N} \lvert s_n - s \rvert \\[4pt] & + (1 - x)\sum_{n \ge N} \varepsilon\,x^n \end{aligned}$$

The second part is at most ε, for every x, because $$(1-x)\sum x^n = 1$$. The first sum has a fixed number of terms, so it is a fixed number, and in front of it stands 1 − x, which goes to 0. So near 1 the whole is below 2ε. And ε was as small as we liked.

(d) The function is arctan x, and it goes to arctan 1 = π/4. So the sum is π/4. In the same way 1 − ½ + ⅓ − … = ln 2. In lesson 10.13 you found this in another way.

(e) f(x) = 1 − x + x² − … = 1/(1 + x), and it goes to ½. But the sums $$s_n$$ are 1, 0, 1, 0, … and have no limit. (c) says: *if* there is a sum, then f goes to it. The other direction is not true. The function can have a value at the edge although the series has none.

**Check.** (d) 1 − 0.3333 + 0.2 − 0.1429 + 0.1111 − 0.0909 = 0.744. The next is 0.821. The middle is 0.782, and π/4 = 0.785 ✓.

**Answer:** (a) to (c) as shown. (d) π/4 and ln 2. (e) f(x) = 1/(1 + x) goes to ½, but the series has no sum. No contradiction: the reverse was never claimed.

This is **Abel's theorem**. It is why you may trust a power series at an end of its stretch, once you know that it converges there.

</details>

## In a paper

**The paper.** M. E. J. Newman, S. H. Strogatz and D. J. Watts, "Random graphs with arbitrary degree distributions and their applications", *Physical Review E* 64, 2001. Nineteen pages.

**The question.** Some people know many others, some know few. Everybody's number of contacts is given, but who knows whom is chance. How large are the groups in which everybody can reach everybody through others? When does one group appear that takes in a good part of the whole town? A rumour, a disease or a computer virus can go only as far as the group in which it starts.

**The tool.** Let $$p_k$$ be the share of people with exactly k contacts. The paper packs these numbers into one function,

$$G_0(x) = p_0 + p_1x + p_2x^2 + \dots$$

and writes:

> Thus the one function $$G_0(x)$$ encapsulates all the information contained in the discrete probability distribution $$p_k$$.

It names the same tools that you used for the strawberries in Example 2. The derivative at 1 is the mean number of contacts, z. A power of the function belongs to a sum. And here is the example that we shall work with. In a community of 1,000 people

> each person knows between zero and five of the others, the exact numbers of people in each category being, from zero to five: {86, 150, 363, 238, 109, 54}.

So $$G_0(x) = 0.086 + 0.150x + 0.363x^2 + 0.238x^3 + 0.109x^4 + 0.054x^5$$.

**Who stands behind a line?** Now comes the thought that everything hangs on. Do not choose a *person* at random. Choose a contact, and follow it to its end. You will meet people with many contacts more often, because more lines lead to them. A person with k contacts is met k times as often. And of these k contacts one is the line on which you came, so k − 1 lead further. Weight with k, and take one x away: that is a derivative.

$$G_1(x) = \frac{G_0'(x)}{G_0'(1)}$$

It carries the chances that 0, 1, 2, … lines lead on.

**The groups.** Follow a line. How many people are there behind it, with all who hang on them? Call the function of this number $$H_1$$. There is the person at the end of the line, which gives one x. Behind the person are 0, 1, 2, … further lines, each with a group of the same kind behind it, and sums of numbers are products of functions. So

$$H_1(x) = x\,G_1(H_1(x)) \qquad\text{(26)}$$

The unknown stands on both sides, as in C = 1 + xC² with the handshakes. For a person chosen at random it is

$$H_0(x) = x\,G_0(H_1(x)) \qquad\text{(27)}$$

The equation (26) can hardly ever be solved. The authors do what you did in Step 6: they let the coefficients follow one after the other. Start with $$H_1 = 1$$, put it in on the right, take what comes out, put it in again. Each round makes one more coefficient right.

**The large group.** All chances of a function add up to its value at 1. But $$H_0(1)$$ turns out to be smaller than 1. The missing part is the chance to be in no *finite* group. That is the share S of the large group:

> S = 1 − $$G_0(u)$$, where u ≡ $$H_1(1)$$ is the smallest non-negative real solution of u = $$G_1(u)$$.

u is the chance that a line leads into a small group, where the way ends. That happens exactly if *all* lines behind it end too, and this is what u = $$G_1(u)$$ says. But u = 1 is always a solution as well, because $$G_1(1) = 1$$. Why the smallest one? Ask for the chance that the way ends after at most 0, 1, 2, … steps. It starts at 0, and each further step puts the last number into $$G_1$$. So it climbs from 0, and it stops at the first solution that it meets.

{% include figure.html name="ps-cut" caption="The number u is where the curve of G₁ meets the diagonal. Left: the community of the paper. The staircase from 0 ends at 0.10. Right: the same people, but only 4 of 10 contacts pass a rumour on. The curve meets the diagonal at 1 only, and there is no large group." %}

**Work it.**

- (a) How many contacts does a person have on average? How many lines lead on, on average, behind a line? Why is this so many?
- (b) Write down $$G_1$$ with numbers.
- (c) Find u: begin with 0, put it into $$G_1$$, and again, until three digits stay. How large is S? How many of the 1,000 can a rumour never reach, although it started in the large group?
- (d) Calculate the chances to live in a group of exactly 1, 2 and 3 people by comparing coefficients in (26) and (27).
- (e) Now each contact passes the rumour on only with the chance t. Why must $$G_1(x)$$ be replaced by $$G_1(1 - t + tx)$$? Below which t is there no large outbreak?
- (f) Two sentences for a careful reader. On page 4 the authors look at $$p_k = Ck^{-\tau}e^{-k/\kappa}$$ and say that the second factor "makes the distribution normalizable for all τ, and not just τ ≥ 2". On page 3 they say that $$G_0$$ is "absolutely convergent for all" x with $$\lvert x \rvert \le 1$$, "and hence has no singularities in this region". Test both with what you know from this lesson and the last.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) z = 0.150 + 2 · 0.363 + 3 · 0.238 + 4 · 0.109 + 5 · 0.054 = 2.296.

Behind a line it is $$G_1'(1) = G_0''(1)/z$$. $$G_0''(1)$$ = 2 · 0.363 + 6 · 0.238 + 12 · 0.109 + 20 · 0.054 = 4.542. So 4.542/2.296 = 1.978.

Your acquaintance has on average 1 + 1.978 = 2.98 contacts, and a person chosen at random only 2.30. That is no riddle. People with many contacts stand at the end of many lines. (So on average your friends have more friends than you.)

(b) The derivative of $$G_0$$ is 0.150 + 0.726x + 0.714x² + 0.436x³ + 0.270x⁴. Divided by 2.296:

$$\begin{aligned} G_1(x) = {} & 0.0653 + 0.3162x + 0.3110x^2 \\[4pt] & + 0.1899x^3 + 0.1176x^4 \end{aligned}$$

(c) 0, 0.0653, 0.0874, 0.0955, 0.0985, 0.0997, 0.1001, 0.1003, 0.1004, 0.1004. So u = 0.1004. $$G_0(0.1004)$$ = 0.086 + 0.0151 + 0.0037 + 0.0002 = 0.1050, and S = 0.895. About 105 people are never reached. 86 of them know nobody.

(d) $$H_1 = q_0x + q_0q_1x^2 + \dots$$ with $$q_0 = 0.0653$$ and $$q_1 = 0.3162$$. Put it into (27):

$$\begin{aligned} H_0 = {} & p_0\,x + p_1q_0\,x^2 \\[4pt] & + (p_1q_0q_1 + p_2q_0^2)\,x^3 + \dots \end{aligned}$$

One person: 0.086. Two: 0.150 · 0.0653 = 0.0098. Three: 0.0031 + 0.0015 = 0.0046. The small groups are *very* small. Either you are in the large group, or you are nearly alone.

(e) A line that is given passes with the chance t and does not with 1 − t. Its function is 1 − t + tx. It stands in the place where every line had an x, in $$G_1$$ and also in $$G_0$$. The mean number of lines that lead on is now $$t \cdot G_1'(1) = 1.978\,t$$. If each person infects fewer than one further person on average, it dies out. So the border is t = 1/1.978 = 0.506.

{% include figure.html name="ps-share" caption="Share of people whom a rumour can reach, against the chance t that a contact passes it on. Below 0.506 it stays among a few. Shortly above it, a little more t makes a great difference." %}

At t = 0.6 the share is 40 per cent, at t = 0.8 it is 77. *Near the border small measures do most.*

(f) The sum of $$k^{-\tau}$$ is a p-series. It converges for every τ above 1 (lesson 11.2). So one can make chances of it for τ > 1, and not only from 2 on. What breaks at 2 is something else: the *mean* is a sum of $$k^{1-\tau}$$, and it is infinite for all τ up to 2, with 2 itself. The border of a sentence and the border of a series are worth checking.

The second sentence is right about the convergence, but the "hence" goes too far at the edge. Take the chances ½, ⅛, 1/16, 5/128, … for k = 1, 2, 3, 4, … These are the coefficients of $$1 - \sqrt{1-x}$$. They are positive, their sum at x = 1 is 1, and still the function has a vertical tangent at x = 1. A power series can converge at an end of its stretch, and the bad place can sit right there. For the community of 1,000 nothing of that matters: a polynomial has no bad places.

(A small slip of the pen is on page 6: the coefficients are said to follow from "s + 1 iterations of Eq. (27)". It must be (26). Only there does the unknown stand on both sides.)

</details>

**Four things for a reader.** When a paper introduces a function "that generates" numbers, ask what the x stands for, and what the value at 1, the slope at 1 and a product mean. When a sum of chances is not 1, do not look for a mistake first. Ask where the rest went. When you read "chosen at random", ask *what* was chosen, a person or a line. And remember the word *random* in the title: in a real town your friends know each other, and the lines run in circles. The authors compare their theory with real nets, and write that it fits some of them surprisingly well, while in others it does not.

## In code

Optional. Nothing later depends on it.

The program treats a power series as what it is, a list of numbers. It multiplies two of them, puts one into another, and finds the group sizes of the community by going round the equation (26). Even the derivative is only a line about a list: multiply each number by its place, and drop the first (`slope`).

```python
PEOPLE = [86, 150, 363, 238, 109, 54]    # how many know 0, 1, ..., 5 others
TERMS = 9                                # powers of x that we keep


def times(a, b):
    """The product of two power series, cut off after TERMS terms."""
    out = [0.0] * TERMS
    for i, left in enumerate(a):
        for j, right in enumerate(b[:TERMS - i]):
            out[i + j] += left * right
    return out


def put_into(outer, inner):
    """outer(inner(x)) for a polynomial outer, from the inside out."""
    out = [0.0] * TERMS
    for number in reversed(outer):
        out = times(out, inner)
        out[0] += number
    return out


def value(series, x):
    """The value at x, also from the inside out."""
    out = 0.0
    for number in reversed(series):
        out = out * x + number
    return out


def lists(people):
    """The coefficients of G0 (a person) and G1 (behind a contact)."""
    first = [n / sum(people) for n in people]
    slope = [k * p for k, p in enumerate(first)][1:]
    return first, [s / sum(slope) for s in slope]


def group_sizes(g0, g1):
    """The chances to live in a group of 0, 1, 2, ... people."""
    behind = [1.0] + [0.0] * (TERMS - 1)
    for _ in range(TERMS):
        behind = [0.0] + put_into(g1, behind)[:-1]
    return [0.0] + put_into(g0, behind)[:-1]


def cut_off(g1):
    """The chance u that a contact does not lead to the large group."""
    u = 0.0
    for _ in range(5000):
        u = value(g1, u)
    return u


if __name__ == "__main__":
    g0, g1 = lists(PEOPLE)
    print("a person     ", " ".join(f"{p:.4f}" for p in g0))
    print("behind a line", " ".join(f"{q:.4f}" for q in g1))
    u = cut_off(g1)
    print(f"\nu = {u:.4f}, large group S = {1 - value(g0, u):.4f}")
    print("\n people in the group   chance to live in it")
    sizes = group_sizes(g0, g1)
    for size in range(1, TERMS):
        print(f"{size:11d}{sizes[size]:26.5f}")
    print(f"        all{sum(sizes):26.5f}")
```

```text
a person      0.0860 0.1500 0.3630 0.2380 0.1090 0.0540
behind a line 0.0653 0.3162 0.3110 0.1899 0.1176

u = 0.1004, large group S = 0.8950

 people in the group   chance to live in it
          1                   0.08600
          2                   0.00980
          3                   0.00465
          4                   0.00223
          5                   0.00110
          6                   0.00056
          7                   0.00029
          8                   0.00016
        all                   0.10478
```

The small groups up to 8 people hold 10.48 per cent, the large one 89.50. Together that is 99.98. Hardly anybody lives in between.

**Your turn.** The theory is made for an endless town. Test it by experiment. Give everybody as many open hands as they have contacts, shuffle all the hands, and join them two by two. Then count the groups, for 1,000 people and for towns 10 times and 200 times as large.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


import random
from collections import Counter


def simulate(people, larger, seed):
    """Join open hands at random. Return the sizes of all groups."""
    contacts = [k for k, n in enumerate(people) for _ in range(n * larger)]
    hands = [i for i, k in enumerate(contacts) for _ in range(k)]
    random.Random(seed).shuffle(hands)
    head = list(range(len(contacts)))

    def find(i):
        while head[i] != i:
            head[i] = head[head[i]]
            i = head[i]
        return i

    for left, right in zip(hands[::2], hands[1::2]):
        head[find(left)] = find(right)
    return Counter(find(i) for i in range(len(contacts))).values()


g0, g1 = lists(PEOPLE)
theory = group_sizes(g0, g1)
print("people   largest     1       2       3       4")
for larger in (1, 10, 200):
    groups = simulate(PEOPLE, larger, seed=3)
    total = sum(groups)
    row = [sum(g for g in groups if g == s) / total for s in (1, 2, 3, 4)]
    print(f"{total:6d}{max(groups) / total:9.4f}",
          "".join(f"{share:8.4f}" for share in row))
print(f"theory{1 - value(g0, cut_off(g1)):9.4f}",
      "".join(f"{share:8.4f}" for share in theory[1:5]))
```

```text
people   largest     1       2       3       4
  1000   0.8910   0.0860  0.0080  0.0060  0.0040
 10000   0.8955   0.0860  0.0088  0.0051  0.0020
200000   0.8943   0.0860  0.0101  0.0048  0.0026
theory   0.8950   0.0860  0.0098  0.0046  0.0022
```

Already with 1,000 people the large group is right to half a per cent. The rare groups of 2, 3 and 4 need the larger towns: in a town of 1,000 a share of 0.0098 is about five pairs, and chance makes it four or six. (With other dice you get slightly other numbers.)

</details>
