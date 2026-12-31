---
title: "Linear Approximation and Error Propagation"
description: "Close to a place where you know it, a function can be replaced by its tangent line, and the slope of that line is the factor by which a small error of the input is enlarged or shrunk on its way to the output. You learn to use the line for nearby values and to decode rules of thumb, how wrong the line can be and how to bound that with the second derivative, what dx and dy mean and why dy over dx then is a true fraction, how to carry one doubt and several doubts through a formula, when doubts add and when they add in squares, how to turn the question round into a tolerance and an error budget, and the cases in which the line must not be trusted."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/differential-calculus/the-derivative-at-a-point/
  - /math/differential-calculus/the-chain-rule/
  - /math/differential-calculus/exponentials-and-logarithms/
  - /math/differential-calculus/implicit-differentiation-and-related-rates/
  - /math/trigonometry/small-angles/
next:
  - /math/differential-calculus/the-second-derivative/
---

## The problem

A laboratory dates old wood and charcoal by their carbon-14, the method of lesson 4.1. Living wood holds a fixed share of carbon-14. From the day the tree dies, that share halves every 5,730 years. The laboratory measures the share s that is left, as a part of the share in living wood, and turns it into an age. With the logarithm of lesson 4.3, the age is

$$t = -8{,}267\,\ln s \text{ years}$$

where 8,267 is 5,730 divided by ln 2. A share of 0.5 gives 5,730 years, and a share of 0.25 gives twice that.

The counter of this laboratory finds a share to within 0.003, and that doubt is about the same for every sample. It comes from the traces of modern carbon that get into each sample on the bench, and they do not care how old the sample is. The laboratory subtracts the usual amount of these traces. What is left over is an error to either side.

Three samples come in on the same day, and a student on a placement is to write the reports. The head of the laboratory has left a sheet with the ages and a note in the margin: "the doubt in years is 24.8 divided by the share."

| sample | share s | age | 24.8 ⁄ s |
| --- | --- | --- | --- |
| A, charcoal from a hearth | 0.670 | 3,311 | 37 |
| B, wood from a bog | 0.050 | 24,766 | 496 |
| C, charcoal from a cave | 0.004 | 45,646 | 6,200 |

The student does not trust a rule that she cannot derive, so she does the slow thing. For each sample she puts the two ends of the doubt, s + 0.003 and s − 0.003, into the formula.

| sample | youngest | oldest | around the age |
| --- | --- | --- | --- |
| A | 3,274 | 3,348 | −37 and +37 |
| B | 24,284 | 25,277 | −482 and +511 |
| C | 41,020 | 57,106 | −4,626 and +11,460 |

For A the note in the margin is right to the year. For B it says 496, and the truth is 482 on one side and 511 on the other: close enough for a report. For C it says 6,200, and the truth is 4,600 on one side and 11,500 on the other. No single number after a ± describes that. And had the share of C been 0.002, the lower end would be a share of −0.001, which has no logarithm and no age.

{% include figure.html name="lin-dating" caption="Left: the age against the share, with the three samples and what the doubt of 0.003 does to each. The curve is nearly level at A and nearly upright at C. Right: the neighbourhood of sample C, enlarged. The doubt of the share is carried up to the curve and across to the age. The curve bends so strongly inside the doubt that the two ends land at very different distances from the middle, and the dashed tangent puts them somewhere else altogether." %}

So one instrument with one doubt gives 37 years for the first sample and more than ten thousand for the third, a rule on one line predicts the first two cases and fails in the third, and the student still does not know where the rule comes from.

(A real laboratory makes one more correction, against tree rings, because the air has not held the same share of carbon-14 at all times. It changes the dates and not the arithmetic of this lesson.)

**Where does the one-line rule come from, why does the same doubt grow from 37 years to thousands, and how can you tell in advance whether such a rule may be trusted?**

## Building the idea

### Step 1: The tangent line as a tool

Lesson 9.1 read the derivative in three ways, and the third was a factor: near a place a, a small change h of the input changes the output by about $$f'(a)$$ times h. Written for the output itself, that is

$$f(a + h) \approx f(a) + f'(a)\,h$$

or, with x for the place a + h,

$$L(x) = f(a) + f'(a)\,(x - a)$$

L is the tangent line at a, written as a function. It is called the **linear approximation** of f at a, or its linearisation, and to use it is to work "to first order". Read it as a sentence: *the value that you know, plus the rate at that place times the distance that you have gone.*

{% include figure.html name="lin-line" caption="The three parts of the line. The value at a is known. The rate at a, times the step, is the rise along the tangent. What is left between the tangent and the curve is the miss, and for a short step it is small against the rise." %}

In lesson 9.1 the rate had to be found by a limit each time. Since then lessons 9.3 to 9.8 have made derivatives cheap, and now the line can be written down at once for any formula.

Take the laboratory. The age is $$f(s) = -8{,}267 \ln s$$, and by lesson 9.6 its derivative is $$f'(s) = -\tfrac{8{,}267}{s}$$. At sample A this is $$-\tfrac{8{,}267}{0.670} = -12{,}339$$. So near the share 0.670

$$t \approx 3{,}311 - 12{,}339\,(s - 0.670)$$

In words: near this sample each thousandth of share is worth 12.3 years, and more share means a younger sample. A doubt of three thousandths is worth $$12{,}339 \cdot 0.003 = 37$$ years. For any share s the same product is $$\tfrac{8{,}267 \cdot 0.003}{s} = \tfrac{24.8}{s}$$. The note in the margin was the slope of the tangent line, multiplied by the doubt.

Why work with a line when the exact formula is known and every calculator has a key for the logarithm? There are four reasons, and this lesson uses each of them.

- **A line can be read.** "12.3 years for each thousandth" says what a better counter would buy. The formula $$-8{,}267 \ln s$$ does not say it.
- **Lines combine.** A sum of lines is a line, and a line can be solved for its input in one move. When a result depends on five measurements, the exact formula has to be worked out at 32 combinations of ends. The lines need five slopes. That is Step 6.
- **A line exists where no formula does.** Lesson 9.8 studied the equation x = a cos x, which nobody can solve for x. For a = 1 the solution is 0.739085, and it moves at the rate 0.4416 for each unit of a. So for a = 1.05 the solution is near $$0.739085 + 0.4416 \cdot 0.05 = 0.7612$$. Solving the equation again from the start gives 0.7606.
- **A line can be more exact than the exact formula.** Lesson 6.14 showed that a calculator returns 0 for 1 − cos x at x = 0.00001, while the rule $$\tfrac{x^2}{2}$$ is right to ten digits. Problem 10 comes back to this.

**Values by hand.** To find f(x), choose a place a near x at which both the value and the slope are known without work. For $$\sqrt{26}$$ that place is 25. The slope of the root is $$\tfrac{1}{2\sqrt{x}}$$, which is 0.1 at 25, and the step is 1:

$$\sqrt{26} \approx 5 + 0.1 \cdot 1 = 5.1$$

The calculator says 5.0990. For the cube root of 8.3 start at 8, where the value is 2 and the slope $$\tfrac13 x^{-2/3}$$ is $$\tfrac{1}{12}$$. The step is 0.3, so the estimate is $$2 + \tfrac{0.3}{12} = 2.025$$, against a true 2.0247.

| wanted | start at | the line gives | true value |
| --- | --- | --- | --- |
| $$\sqrt{26}$$ | 25 | 5.1 | 5.09902 |
| $$\sqrt[3]{8.3}$$ | 8 | 2.025 | 2.02469 |
| $$\tfrac{1}{0.98}$$ | 1 | 1.02 | 1.02041 |
| ln 1.05 | 1 | 0.05 | 0.04879 |
| $$e^{0.1}$$ | 0 | 1.1 | 1.10517 |
| tan 46° | 45° | 1.03491 | 1.03553 |

Each row took one multiplication, and no line is off by more than 0.006. Two remarks on the table.

The last row needs care. The slope of the tangent at 45° is $$\tfrac{1}{\cos^2 45°} = 2$$, and by lesson 9.7 that slope holds for an angle in radians. One degree is 0.017453, so the line gives $$1 + 2 \cdot 0.017453 = 1.03491$$. With a step of "1" it would give 3.

And the misses are not alike. The line for $$e^{0.1}$$ is off by 0.005, and the line for the cube root by 0.0003, which is 17 times less. Some of the lines are too high and some too low. Step 3 explains both the sizes and the signs.

### Step 2: Lines worth knowing by heart

A handful of tangent lines are used so often that they are worth carrying in the head. Each is taken at the simplest place there is, and the step is written h.

| function | near h = 0 | slope from |
| --- | --- | --- |
| $$(1 + h)^p$$ | 1 + p h | lesson 9.6 |
| $$e^h$$ | 1 + h | lesson 9.6 |
| ln(1 + h) | h | lesson 9.6 |
| sin h and tan h | h | lesson 9.7 |
| cos h | 1 | lesson 9.7 |

Every entry is "the value at 0 plus the slope at 0 times h". The first row holds for every real exponent p, which lesson 9.6 proved, and it has members that look quite different from each other:

$$\begin{aligned} \frac{1}{1 + h} &\approx 1 - h \\[4pt] \sqrt{1 + h} &\approx 1 + \tfrac{h}{2} \\[4pt] \frac{1}{\sqrt{1 + h}} &\approx 1 - \tfrac{h}{2} \end{aligned}$$

They are p = −1, p = ½ and p = −½. The three lines for sine, tangent and cosine are the small-angle rules of lesson 6.14, which found them from the unit circle. They are tangent lines at 0, and the line for the cosine is level. Step 9 comes back to that case.

**Bring the problem to the form 1 + h.** The lines of the table sit at one place. A product moves any problem there. For $$\sqrt{50}$$:

$$\begin{aligned} \sqrt{50} &= \sqrt{49\left(1 + \tfrac{1}{49}\right)} = 7\sqrt{1 + \tfrac{1}{49}} \\[4pt] &\approx 7\left(1 + \tfrac{1}{98}\right) = 7.0714 \end{aligned}$$

The true value is 7.0711. The same move on a formula with letters:

$$\frac{1}{R + r} = \frac{1}{R} \cdot \frac{1}{1 + \tfrac{r}{R}} \approx \frac{1}{R}\left(1 - \frac{r}{R}\right)$$

for an r that is small against R. Notice what h became: $$\tfrac{1}{49}$$ and $$\tfrac{r}{R}$$. It is a pure number, a share. "Small" in these rules always means small against 1, and a quantity with a unit has to be divided by something of its own kind before it can be small.

**Small shares add.** Multiply two factors that are each close to 1:

$$(1 + a)(1 + b) = 1 + a + b + ab$$

If a and b are small, their product is much smaller than either, and to first order it is dropped. Lesson 1.3 drew this product as a garden that grows by two strips and a corner. The first order keeps the strips and lets the corner go. Three rules follow, and all three are tangent lines:

$$\begin{aligned} (1 + a)(1 + b) &\approx 1 + a + b \\[4pt] \frac{1 + a}{1 + b} &\approx 1 + a - b \\[4pt] (1 + a)^n &\approx 1 + n\,a \end{aligned}$$

Lesson 9.4 said that per cents add in a product and subtract in a quotient, and lesson 9.3 that a power takes n per cent for each per cent. Those were statements about rates. Here they are again as statements about small changes of any kind, and the piece that is thrown away is in plain view.

- Wages rise by 5 per cent and prices by 3 per cent. The rule says that the wage buys about 2 per cent more. Exactly, $$\tfrac{1.05}{1.03} = 1.0194$$.
- A photograph is enlarged by 3 per cent in each direction. Its area grows by about 6 per cent. Exactly, $$1.03^2 = 1.0609$$.
- A driver goes 10 per cent faster. The rule says that the journey takes 10 per cent less time. Exactly, $$\tfrac{1}{1.1} = 0.909$$, which is 9.1 per cent less. The rule is off by about a hundredth, and a hundredth is the square of the tenth that went in.

A rule of thumb is very often a tangent line that somebody has learnt by heart. Like every tangent line it belongs to one place, and it gets worse as you move away from that place.

**The trap in the third rule.** $$1.0001^{100}$$ is 1.01005, and the rule gives 1.01. But $$1.01^{100}$$ is 2.70, and the rule gives 2. In both cases a is small. What has to be small is the whole first-order term n a. In the first case it is 0.01, and in the second it is 1. Lesson 6.14 listed the same trap among the ways in which its rules fail: a large factor comes first.

### Step 3: How wrong is the line?

Work out $$\sqrt{25 + h}$$ from 25 for four steps, each half as long as the one before. The line is 5 + 0.1 h.

| step h | $$\sqrt{25 + h}$$ | the line | too high by |
| --- | --- | --- | --- |
| 4 | 5.385165 | 5.4 | 0.014835 |
| 2 | 5.196152 | 5.2 | 0.003848 |
| 1 | 5.099020 | 5.1 | 0.000980 |
| 0.5 | 5.049752 | 5.05 | 0.000248 |

Each time the step is halved, the miss falls to about a quarter. In the words of lesson 6.14 the miss is of the second order, and in the sign of lesson 8.6 it is O(h²). Lesson 9.1 proved that the miss of a tangent line shrinks faster than the step. The table shows how much faster: with the square of the step. Two more things can be said about the miss, its sign and its size, and both come from one observation.

**The line misses because the slope does not stand still.** The line takes the slope 0.1 with it all the way from 25. The curve does not keep that slope. At 26 its slope is $$\tfrac{1}{2\sqrt{26}} = 0.0981$$, and at 29 it is 0.0928. The curve gains less on every stretch than the line has promised, so it falls behind.

How fast the slope changes is itself a rate: the derivative of the derivative. It is called the **second derivative** and written $$f''$$. Lessons 9.5 and 9.7 have used it already, and lesson 9.10 is given to it. For the root,

$$f'(x) = \tfrac12\,x^{-1/2} \qquad f''(x) = -\tfrac14\,x^{-3/2}$$

At 25 the second derivative is $$-\tfrac{1}{4 \cdot 125} = -0.002$$. The slope loses 0.002 for each unit of x.

Now follow the slope along a step of length h. At the start it is still the slope of the line. At the end it has moved away from that by about $$f''(a)\,h$$. On the average over the step it has moved away by about half of that. The gain of the curve over the step is its average slope times the length of the step, so the curve differs from the line by about

$$f(a + h) - L(a + h) \approx \tfrac12\,f''(a)\,h^2$$

{% include figure.html name="lin-gap" caption="Left: the root and its tangent at 25. The gap opens slowly at first and then faster. Right: the slope of the curve against the constant slope of the line. The stray of the slope grows with the distance from 25, nearly in proportion at first, so over a short step its average is about half of its value at the end. The shaded region is what the curve has lost against the line by then." %}

Test it on the table. For h = 1 the formula gives $$\tfrac12 \cdot (-0.002) \cdot 1 = -0.001$$, and the true miss is −0.00098. For h = 4 it gives −0.016 against a true −0.0148. The estimate is good for short steps and gets rough for long ones, because over a long step the second derivative changes as well.

The formula can be read like a sentence.

- **The sign.** Where the second derivative is negative, the slope is falling, the curve bends downwards and lies below its tangent. The line is too high, and it is too high on both sides of a, because h² is positive either way. Where the second derivative is positive, the curve lies above its tangent and the line is too low. The root and the logarithm bend down, so 5.1 and 0.05 in the table of Step 1 are too high. The exponential and $$\tfrac1x$$ bend up, so 1.1 and 1.02 are too low.
- **The size.** Half the bend, times the square of the step. Twice the step, four times the miss. Ten times the step, a hundred times the miss. Example 2 of lesson 9.8 laid a water channel along a tangent, found that a step of a tenth of the length gave an error of a hundredth, and left the reason to this lesson.

**A guarantee.** Two "about"s in a row are not a promise. Two rules are. Both are proved in the section on where the formula comes from.

> **The stray of the slope.** If on the whole way from a to a + h the slope of f never differs from $$f'(a)$$ by more than D, then the miss of the line at a + h is at most D times the length of the step.
>
> **The bend.** If on the whole way from a to a + h the second derivative stays between −M and M, then the miss of the line at a + h is at most $$\tfrac12 M h^2$$.

Use the second rule on $$\sqrt{29}$$. The size of the second derivative, $$\tfrac14 x^{-3/2}$$, is largest at the left end, where it is 0.002. So M = 0.002, and the miss is at most $$\tfrac12 \cdot 0.002 \cdot 16 = 0.016$$. The curve bends down, so the line is too high. Together:

$$5.384 \le \sqrt{29} \le 5.4$$

That is a statement without an "about" in it, found without ever taking a root. The true value is 5.3852.

Notice that M is the largest bend on the whole way, and not the bend at the start. Lesson 9.7 met a case where that matters. A satellite's angle E follows from the clock by Kepler's equation, and the tangent line at the nearest point, with the slope 3.846, gave E = 0.3846 for the clock reading 0.1. The true angle was 0.3622, and the lesson said that this one would put a bound on the overshoot. The first rule does it. The slope is $$\tfrac{1}{1 - 0.74\cos E}$$, it is largest at E = 0, and it falls as E grows. Since the slope never exceeds 3.846, the angle cannot have gone beyond 0.3846, and there the slope is still

$$\frac{1}{1 - 0.74\cos 0.3846} = \frac{1}{0.3141} = 3.184$$

So the slope has strayed by at most 3.846 − 3.184 = 0.662, and the miss is at most $$0.662 \cdot 0.1 = 0.066$$. The true miss is 0.022. A bound is a promise and not an estimate. It may be three times too generous, and it holds.

**Small against what?** Divide the miss by the rise of the line, $$f'(a)\,h$$. That is the share by which the line's own answer is wrong:

$$\frac{\text{miss}}{\text{rise}} \approx \frac12 \cdot \frac{f''(a)}{f'(a)} \cdot h$$

For a power $$x^p$$ the quotient of the two derivatives is $$\tfrac{p - 1}{a}$$, and for the logarithm it is $$-\tfrac1a$$. In both cases the share is a fixed number times $$\tfrac{h}{a}$$. So for powers and logarithms a step is small when it is small against a itself, which is the distance to 0. For $$e^{kx}$$ the quotient is k, and a step is small when it is small against $$\tfrac1k$$, the time constant of lesson 9.6.

That answers the third question of the opening. For the laboratory the share is $$\tfrac12 \cdot \tfrac{0.003}{s}$$.

| sample | doubt ⁄ share | the ± is off by |
| --- | --- | --- |
| A | 0.0045 | 0.2 per cent |
| B | 0.06 | 3 per cent |
| C | 0.75 | 37.5 per cent |

For A the rule in the margin is as good as exact. For B it is off by 15 years in 496. For C the doubt is three quarters of the way to the place where the logarithm has no value, and a tangent line knows nothing of that place. Lesson 6.14 said of the tangent near 90°: "One degree is a fifth of the way to the place where the tangent has no value." This is the same warning. **Before you trust a line, compare the step with the distance to the nearest place where the function does something drastic.**

**The rule for small changes, with its error.** Lesson 8.6 wrote $$(1 + h)^p = 1 + p\,h + O(h^2)$$, and lesson 9.6 asked how large the error of that line can get. The second derivative of $$(1 + h)^p$$ at h = 0 is p(p − 1), so the miss is about

$$\tfrac12\,p\,(p - 1)\,h^2$$

For p = ½ that is $$-\tfrac{h^2}{8}$$, for p = −1 it is $$+h^2$$, and for p = 2 it is exactly h², the corner of the garden. For a p between 0 and 1 the line is too high, and for a p below 0 or above 1 it is too low.

### Step 4: dx and dy

There is a way of writing all this that papers use constantly, and it settles a question that lesson 9.2 left open.

Stand at a point of the curve y = f(x). Let **dx** be a change of x, of any size that you like. Define **dy** as the change that the tangent line makes of it:

$$dy = f'(x)\,dx$$

The two are called **differentials**. dy is not the change of y. The true change of y is written Δy, and it is the change along the curve. dy is the change along the tangent. The difference between them is the miss of Step 3.

{% include figure.html name="lin-dy" caption="A step dx to the right of a point. The tangent rises by dy, and the curve by Δy. The gap between the two is the miss of the line. Halve dx, and the gap falls to about a quarter, while dy only halves." %}

For y = x² at x = 3 and dx = 0.1: the tangent has the slope 6, so dy = 0.6. The true change is 3.1² − 9 = 0.61. The difference, 0.01, is dx². It is the corner of the garden again.

Lesson 9.2 warned that $$\tfrac{dy}{dx}$$ "is one symbol and not a fraction", and promised that this lesson would say why it so often behaves like one. Here is the reason. With the definition above, dy and dx are two numbers, and their quotient is $$f'(x)$$ exactly, for any dx that is not 0. The symbol has become a fraction, by a definition that was chosen to make it one. What makes the definition useful is Step 3: for a small dx the number dy is very nearly the true change Δy.

So some moves are now allowed that were forbidden before. You may multiply by dx. You may write the chain rule as $$dy = \tfrac{dy}{du}\,du$$ and see a factor cancel. One thing stays forbidden. The symbol $$\tfrac{d^2y}{dx^2}$$ for the second derivative is not a quotient of two numbers, and nothing in it may be cancelled.

**Every rule of differentiation has a twin for differentials.**

$$\begin{aligned} d(u + v) &= du + dv \\[4pt] d(u\,v) &= u\,dv + v\,du \\[4pt] d\!\left(\frac{u}{v}\right) &= \frac{v\,du - u\,dv}{v^2} \\[4pt] d(u^n) &= n\,u^{n-1}\,du \\[4pt] d(e^u) &= e^u\,du \\[4pt] d(\ln u) &= \frac{du}{u} \end{aligned}$$

What is gained is evenness. A derivative needs to be told which letter is the input. A differential does not. Take the circle $$x^2 + y^2 = 25$$ of lesson 9.8 and write the differential of both sides:

$$2x\,dx + 2y\,dy = 0$$

Nobody had to decide whether y is a function of x, or x of y, or both of the time. Divide by dx and you have the slope $$-\tfrac{x}{y}$$. Divide by dt and you have the related rates. Lesson 9.8 wrote such a line as A dx + B dy = 0 for a shoreline, and it was a line of differentials.

**A differential is a thin layer.** A ball of radius 10 centimetres gets a coat of paint 0.1 millimetres thick. How much paint is that? The volume is $$V = \tfrac43\pi r^3$$, so

$$\begin{aligned} dV &= 4\pi r^2\,dr = 4\pi \cdot 100 \cdot 0.01 \\[4pt] &= 12.57 \text{ cm}^3 \end{aligned}$$

Look at what the formula says: the surface of the ball, times the thickness of the coat. The exact difference of the two volumes is 12.58. Whenever a quantity grows by a thin layer, its differential is the size of the surface that grows, times the thickness. Lesson 9.5 used that for the ring of a tree: its length times its width.

**The last twin is the important one.** $$d(\ln y) = \tfrac{dy}{y}$$. The right side is the change of y as a share of y: its relative change. So the differential of a logarithm *is* a relative change. That is the reason behind the laboratory's rule. The age is −8,267 times the logarithm of the share, so

$$dt = -8{,}267 \cdot \frac{ds}{s}$$

A doubt of one per cent of the share is worth 83 years, at any age. A young sample and an old one differ only in what one per cent of the share is.

For a product of powers the logarithm does the work of lesson 9.6 for several letters at once. If $$z = x^a\,y^b$$, then ln z = a ln x + b ln y, and taking differentials gives

$$\frac{dz}{z} = a\,\frac{dx}{x} + b\,\frac{dy}{y}$$

Relative changes add, each weighted with its exponent. Step 6 builds on this line.

**How papers write it.** You will meet dx, δx and Δx for small changes, often without a word on which is meant, and phrases such as "to first order", "to leading order", "linearising about the operating point" and "for small perturbations". All of them announce the same move: the function has been replaced by its tangent, and terms with squares and products of small quantities have been dropped. The honest ones say how small.

### Step 5: One doubt through a formula

A measurement is a value with a doubt: x = a ± Δx. A result that is computed from it inherits a doubt, and the differential says how large:

$$\Delta y \approx \lvert f'(a) \rvert \cdot \Delta x$$

Carrying doubts through a formula in this way is called **error propagation**. The bars are there because a doubt has no direction. The factor $$\lvert f'(a) \rvert$$ is the **sensitivity** of the result to the input at the working point, the word of lesson 9.8. It has a unit, the unit of the output for each unit of the input, and it belongs to the place a. A formula does not have a sensitivity. A formula at a working point has one.

The routine has three moves and a check.

1. Work out the value f(a).
2. Work out the sensitivity $$\lvert f'(a) \rvert$$, with its unit.
3. Multiply the sensitivity by the doubt of the input.
4. Check that the doubt is a small step in the sense of Step 3. If you are not sure, work out the two ends as well.

**A formula that enlarges.** Sample B has the share 0.050. The sensitivity is $$\tfrac{8{,}267}{0.050} = 165{,}340$$ years for each unit of share, or 165 years for each thousandth. Three thousandths are 496 years. The share 0.003 ⁄ 0.050 is 6 per cent, which is small, and the ends confirm the answer to within 3 per cent.

**A formula that shrinks.** Lesson 9.1 took the speed of a car from the length of its skid mark, $$v = \sqrt{13.734\,d}$$, at a mark of 30 metres. The sensitivity there was 0.338 metres a second for each metre of mark. A doubt of half a metre in the tape became 0.17 metres a second in a speed of 20.3. The root has taken a doubt of 1.7 per cent and handed on 0.8 per cent.

**In per cent.** Often both doubts are best given as shares. Divide the rule by the size of y and expand with a:

$$\frac{\Delta y}{\lvert y \rvert} \approx \left\lvert \frac{a\,f'(a)}{f(a)} \right\rvert \cdot \frac{\Delta x}{\lvert a \rvert}$$

The factor in the middle is the elasticity of lesson 9.5: the per cents of output for each per cent of input. People who compute on machines call its size the **condition number** of the formula at a. A formula with a large condition number is called ill-conditioned there: it turns good inputs into poor outputs, and no care in the arithmetic can repair that.

| formula | per cent out for each per cent in |
| --- | --- |
| $$x^p$$ | p |
| $$\sqrt{x}$$ | ½ |
| $$\tfrac1x$$ | 1 |
| $$e^x$$ | x |
| ln x | 1 ⁄ ln x |
| x − c | x ⁄ (x − c) |

The first three rows are the power rule in the form of lesson 9.3. A cube triples a relative doubt, a root halves it, and a reciprocal passes it on unchanged. The last three rows are the dangerous ones.

- For $$e^x$$ the factor is x itself. At x = 20 it is 20: one per cent of the input becomes about 20 per cent of the output.
- For the logarithm the factor is large near x = 1, where the logarithm is close to 0. At x = 1.05 it is about 20.
- For a difference x − c the factor is large when x is close to c. Subtracting two numbers that nearly agree makes a small result out of large inputs, and the result carries the doubts of the inputs at their full size. Example 1 is built on this row.

**The logarithm changes the kind of doubt.** Step 4 found that $$d(\ln x) = \tfrac{dx}{x}$$. A formula with a logarithm in it takes a relative doubt in and gives an absolute doubt out: one per cent of the share is 83 years. An exponential does the reverse. The loudness of a sound in decibels is $$L = 10 \log_{10}\tfrac{I}{I_0}$$, where I is the power that the sound carries through each square metre. Turned round, $$I = I_0\,10^{L/10}$$, and

$$\frac{dI}{I} = \frac{\ln 10}{10}\,dL = 0.2303\,dL$$

A simple sound level meter is good to about 1.5 decibels. That absolute doubt of the reading is a relative doubt of $$0.2303 \cdot 1.5 = 0.345$$, about 35 per cent, in the power, at every loudness. Here the fourth move matters. The ends are $$10^{0.15} = 1.41$$ and $$10^{-0.15} = 0.71$$: 41 per cent up and 29 per cent down. The line gave 35 for both, because a step of 1.5 decibels is not small against the $$\tfrac{1}{0.2303} = 4.3$$ decibels over which an exponential changes its slope by its own size.

This is why quantities that are known to a fixed number of per cent are drawn on logarithmic axes, as in lesson 4.7. On such an axis equal relative doubts are bars of equal length.

### Step 6: Several doubts through one formula

Most results come from more than one measurement. A driver fills the tank, drives until the next stop and fills it again: 41.3 litres for 612 kilometres. The consumption is

$$\begin{aligned} c &= \frac{100\,V}{s} = \frac{4{,}130}{612} \\[4pt] &= 6.75 \text{ litres for 100 km} \end{aligned}$$

Both numbers carry a doubt. The pump shuts off at a slightly different level each time, so the volume is good to 0.5 litres. The odometer is good to 1 per cent, which is 6 kilometres.

Lesson 9.8 met the tool for a formula with two letters: change one letter while the other is held still. The rate found in that way is a **partial derivative**. And the differential of the whole formula is the sum of the two effects:

$$dc = \frac{\partial c}{\partial V}\,dV + \frac{\partial c}{\partial s}\,ds$$

The curly ∂ says "the other letters are held still". The reason why the two effects may simply be added is the dropped corner of Step 2 once more, and the section on where the formula comes from spells it out. Stage 13 treats functions of several variables in full.

Here the two partial derivatives are

$$\begin{aligned} \frac{\partial c}{\partial V} &= \frac{100}{s} = 0.1634 \\[4pt] \frac{\partial c}{\partial s} &= -\frac{100\,V}{s^2} = -0.01103 \end{aligned}$$

The first is in litres for 100 km for each litre of doubt, and the second for each kilometre. Multiply each by its doubt: the pump contributes $$0.1634 \cdot 0.5 = 0.082$$, and the odometer contributes $$0.01103 \cdot 6 = 0.066$$.

**The worst case.** The two errors can push the same way: the pump high and the odometer low both raise c. Then the sizes add:

$$\begin{aligned} \Delta c &= \left\lvert \frac{\partial c}{\partial V} \right\rvert \Delta V + \left\lvert \frac{\partial c}{\partial s} \right\rvert \Delta s \\[4pt] &= 0.082 + 0.066 = 0.148 \end{aligned}$$

So c = 6.75 ± 0.15 at the worst. The slow way agrees: with the volume at 41.8 and the distance at 606, the formula gives 6.90, and with 40.8 and 618 it gives 6.60.

{% include figure.html name="lin-box" caption="The doubts of the two inputs span a rectangle. The lines are places of equal consumption. Near the working point they are nearly straight and evenly spaced, so the largest and the smallest value sit at two opposite corners, and each side of the rectangle adds its own share." %}

For n inputs the rectangle becomes a box with 2ⁿ corners. The slow way has to visit them. The differential needs n slopes.

**Three patterns cover most formulas.**

*Sums and differences: absolute doubts add.* If z = x + y or z = x − y, both partial derivatives have the size 1, so

$$\Delta z = \Delta x + \Delta y$$

The doubts add in a difference too. A minus sign in the formula does not make a doubt negative.

*Products and quotients: relative doubts add.* Step 4 gave $$\tfrac{dz}{z} = \tfrac{dx}{x} + \tfrac{dy}{y}$$ for a product and the same with a minus for a quotient. With sizes:

$$\frac{\Delta z}{\lvert z \rvert} = \frac{\Delta x}{\lvert x \rvert} + \frac{\Delta y}{\lvert y \rvert}$$

For the tank: 0.5 in 41.3 is 1.21 per cent, the odometer has 0.98 per cent, together 2.19 per cent, and 2.19 per cent of 6.75 is 0.148. That is the whole calculation again, on one line and without a derivative in sight.

*Powers: the exponent is a weight.* For $$z = x^a\,y^b$$,

$$\frac{\Delta z}{\lvert z \rvert} = \lvert a \rvert\,\frac{\Delta x}{\lvert x \rvert} + \lvert b \rvert\,\frac{\Delta y}{\lvert y \rvert}$$

A length that enters with the third power counts three times, and one under a root counts half. Look at the exponents of a formula before you measure anything, and put the care where the exponent is large.

**Is the difference real?** The driver takes the empty roof box off and measures again: 39.9 litres for 605 kilometres, which is 6.60 with a doubt of 0.15 by the same calculation. The saving is

$$\begin{aligned} 6.75 - 6.60 &= 0.15 \\[4pt] \text{with a doubt of}\quad 0.15 + 0.15 &= 0.30 \end{aligned}$$

The doubt is twice the saving. On this evidence the change may have saved 0.45 litres or cost 0.15. Whenever two results are compared, the doubt of the difference is the sum of the two doubts, while the difference itself is small. That one line is the most useful thing to carry into the results section of a paper: before you believe that method A beats method B, find the two doubts and add them.

### Step 7: Do doubts really add?

The worst case needs both errors at their limits and both pushing the same way. If the pump and the odometer have nothing to do with each other, that is the exception.

Make the simplest model of it. Suppose the pump throws the result off by +a or by −a, with equal chances, and the odometer by +b or −b, with equal chances, and neither knows of the other. Then four outcomes are equally likely. With a = 0.082 and b = 0.066:

| pump | odometer | the result is off by |
| --- | --- | --- |
| + | + | +0.148 |
| + | − | +0.016 |
| − | + | −0.016 |
| − | − | −0.148 |

In half of the cases the two errors nearly cancel. What single number describes the size of such an error fairly? The average of the four is 0, which says nothing. Square them first, take the mean, and then the root. The mean of the squares is

$$\begin{aligned} & \tfrac14\big[(a + b)^2 + (a - b)^2 \\[4pt] &\quad + (-a + b)^2 + (-a - b)^2\big] = a^2 + b^2 \end{aligned}$$

because the middle products +2ab and −2ab cancel in pairs. So the typical size of the combined error is

$$\sqrt{a^2 + b^2} = \sqrt{0.082^2 + 0.066^2} = 0.105$$

against 0.148 in the worst case.

> Doubts from separate causes add in squares:
>
> $$\Delta z = \sqrt{\left(\frac{\partial f}{\partial x}\,\Delta x\right)^2 + \left(\frac{\partial f}{\partial y}\,\Delta y\right)^2}$$

For products and powers the same holds with the relative doubts. The model with two coins is crude, but the cancelling of the middle products is not special to it, and Stage 14 shows that the rule holds for independent errors of any shape.

{% include figure.html name="lin-legs" caption="Two doubts as the legs of a right triangle. Laid end to end they give the worst case. The hypotenuse is their typical sum when the causes are separate. On the right, a long leg and a short one: the hypotenuse is hardly longer than the long leg." %}

The picture to keep is a right triangle. Separate doubts combine like its two legs, and the result is the hypotenuse. Three things follow from that picture.

**The largest doubt decides.** With legs of 3 and 1 the hypotenuse is 3.16. The smaller doubt has added 5 per cent. Halving it would bring the total from 3.16 to 3.04. Step 8 turns this into a rule for spending money.

**Many small doubts grow with the root of their number.** For n doubts of the same size u:

| number of doubts | worst case | typical |
| --- | --- | --- |
| 1 | u | u |
| 4 | 4 u | 2 u |
| 16 | 16 u | 4 u |
| 100 | 100 u | 10 u |

**Averaging helps, slowly.** Add n readings that each have the doubt u, and the sum has the typical doubt $$\sqrt{n}\,u$$. Divide by n for the mean:

$$\text{doubt of the mean} = \frac{u}{\sqrt{n}}$$

Four times as many readings halve the doubt. Ten trips that have no stop in common bring the 1.21 per cent of the pump down to 0.38 per cent.

Ten trips in a row do better still, because their doubts are not separate. A tank that was filled too high at one stop takes that much less at the next. In the sum every level between the first and the last cancels, and the doubt of the total stays at 0.5 litres. Of 413 litres that is 0.12 per cent. The root of n is for separate readings only.

**What the number means.** A doubt that was added in squares is a typical size and not a limit. For errors with the bell-shaped spread that Stage 14 studies, about two results in three lie within one such doubt of the truth, and about 19 in 20 within two. This holds if typical sizes went into the squares. If limits went in, as with "good to 0.5 litres", the root of the squares is larger than the typical error, which is the safe side. So when a paper writes 6.75 ± 0.11, find out which kind of ± it is. A worst-case limit, a typical size ("standard uncertainty", "one sigma") and twice a typical size are all in use, and they differ by factors of two.

**Three cases in which squares are the wrong sum.**

- **A shared cause.** Two numbers that come from one instrument carry the same error. Then nothing is random between them, and they add in full or cancel in full, depending on the formula. The driver's two trips were measured with the same odometer on the same tyres. If it reads 1 per cent high, it does so on both trips, and it changes the small difference between them by 1 per cent of that difference, which is nothing. Only the pump is left, with 0.082 and 0.083, which is 0.12 in squares. The saving of 0.15 is now a little larger than its doubt. Step 6 was too gloomy, because it counted a shared error as if it were two separate ones. Example 3 is about the opposite case, in which a shared error does more harm than the squares admit.
- **An error that repeats.** A tape that has stretched is wrong by the same amount every time. Averaging a hundred readings removes the scatter and leaves that error exactly as it was. The root of n helps against chance only.
- **An opponent.** If somebody is free to choose the errors, within their limits, to do the most harm, then the worst case is not rare. It is what will happen. The paper at the end of this lesson is about that.

So the rule in squares is not a piece of arithmetic that is always available. It is a claim about the world: that the causes are separate and have no will. Check the claim before you use the rule.

### Step 8: The question turned round

So far the doubts of the inputs were given. In design the question comes the other way: the result must be good to a stated amount, and you have to say what that asks of the measurements.

**A tolerance.** Solve the rule of Step 5 for the input:

$$\Delta x \approx \frac{\Delta y}{\lvert f'(a) \rvert}$$

Lesson 8.8 did this for a straight line and found "an error of the input is multiplied by the size of the slope", so that δ is ε divided by the slope. On a curve it had to find a new ceiling for every function. Near the working point the tangent line now gives the same answer for all of them: the allowed doubt of the input is the allowed doubt of the output divided by the sensitivity.

A steel ball for a bearing has a diameter of 12.7 millimetres and, at 0.00785 grams for each cubic millimetre, a mass of

$$m = \tfrac{\pi}{6}\,\rho\,d^3 = 8.419 \text{ g}$$

A workshop wants to sort such balls by diameter without touching them with a gauge, by weighing. Its balance is good to 0.005 grams. The sensitivity of the mass to the diameter is

$$\frac{dm}{dd} = \tfrac{\pi}{2}\,\rho\,d^2 = 1.989 \text{ g for each mm}$$

so the balance resolves $$\tfrac{0.005}{1.989} = 0.0025$$ millimetres. A good calliper reads to 0.02. Weighing is the finer gauge by a factor of eight, and the reason is the third power: the relative doubt of the mass, 0.06 per cent, is divided by 3 on its way to the diameter. (This is for telling balls of one steel apart. The density stands in the formula too. For the diameter itself it would have to be known to 0.06 per cent as well, and a small difference between two steels is more than that.) To measure a quantity well, measure something that depends on a high power of it.

**An error budget.** With several inputs, write their contributions side by side. A student finds the density of a metal cylinder from its mass, diameter and height, $$\rho = \tfrac{4m}{\pi d^2 h}$$, each read to one step of the instrument.

| input | reading | per cent | square |
| --- | --- | --- | --- |
| mass | 152.3 ± 0.1 g | 0.066 | 0.004 |
| diameter | 25.2 ± 0.1 mm | 0.794 | 0.630 |
| height | 38.9 ± 0.1 mm | 0.257 | 0.066 |

The third column is the relative doubt of the reading, times its exponent in the formula. For the diameter that is twice 0.397. The density comes out as 7.85 grams for each cubic centimetre. The squares add to 0.700, and the root is 0.84 per cent. The worst case would be 1.12 per cent.

{% include figure.html name="lin-budget" caption="The budget of the cylinder. Top: the three contributions in per cent. Bottom: their squares, which are what the total is made of. The diameter owns nine tenths of it." %}

Now read the last column as a budget. The diameter owns 90 per cent of the total. If the student buys a balance that is ten times better, the result improves from 0.837 to 0.834 per cent. If she measures the height twice as well, it improves to 0.81. If she measures the diameter twice as well, it falls to 0.48. Money and care belong with the largest square, and the diameter has it for two reasons: it is the shortest length, so one step of the calliper is the largest share of it, and it enters with the exponent 2.

**A better working point.** The sensitivity belongs to a place, so sometimes the place can be chosen.

- Lesson 6.14 found that when a height is taken from an angle, one degree of doubt costs least at 45° and far more near 5° or 85°. A surveyor who can choose where to stand chooses the distance that makes the angle about 45°.
- A reaction time of 0.2 seconds is 10 per cent of one swing of a pendulum that takes 2 seconds, and 0.5 per cent of twenty swings timed together. The stopwatch has not changed. The quantity that it has to measure has grown.
- A difference of two nearly equal numbers has a large condition number. If the difference can be measured directly, do that. Example 1 does it.

**A doubt with a one-sided price.** Sometimes an error in one direction costs far more than in the other. Then the answer is not a better measurement but a shifted target. A road race course that turns out too short costs every runner the record that was set on it. So the rules for measuring such courses add a thousandth to every measured kilometre, on purpose, and a marathon is laid out about 42 metres long. The doubt is as large as before. It has been moved to the side where it does no harm.

### Step 9: Where the line must not be trusted

The tangent line fails in a small number of ways, and each can be seen coming.

1. **The tangent is level.** If $$f'(a) = 0$$, the rule says that a doubt of the input does nothing at all. That is too good to be true. The change is of the second order, about $$\tfrac12 f''(a)\,h^2$$, and it has one sign whichever way the input moves, unless the second derivative is 0 there as well. Lesson 9.3 found that a godwit flies with the least power at 11.4 metres a second. A bird that is 10 per cent too fast or too slow needs about 1.5 per cent more power, and never less. This is the kind face of the level tangent: near a best value, a formula forgives. Its other face is that a worst-case estimate of exactly 0 is always wrong.
2. **The tangent is upright, or there is a corner.** The root at 0 has no finite slope. An input of 0 ± 0.01 gives a root between 0 and 0.1, ten times the doubt, and the factor grows without limit as the doubt shrinks. Lesson 9.7 met this at the tilt sensor that reads an angle from its sine: near 90° a hundredth in the sine cost several degrees. At a corner there are two slopes, one to each side, and each end of the doubt goes with its own. No single sensitivity can be quoted at such a place.
3. **The step is not small.** This was sample C. The signs are a doubt that is a large share of the distance to a drastic place, and ends that lie at unequal distances from the middle. Then report the two ends, or the nearer end as a limit: "older than 41,000 years".
4. **A doubtful number in the bottom.** A divisor of 0.20 ± 0.15 turns a top of 1 into anything from 2.9 to 20. If the doubt reaches across 0, the result has no bounds at all. Before you divide by a measured number, look at how many of its own doubts it stands away from 0.
5. **A jump.** A pass mark, a legal limit, a rounding and the decision of a classifier are functions that jump. Away from the jump their sensitivity is 0, and at the jump no finite number describes it. A body mass index of 24.8 ± 0.4 is "normal" or "overweight" at the line of 25, and no differential will say which. When a result is fed into a threshold, give the distance to the threshold in units of the doubt.
6. **Many steps in a row.** One step with a sensitivity of 2 is harmless. Lesson 9.5 followed two starts of the rule 4v(1 − v) that differed by one part in ten thousand million. The gap doubled on average with every round, and after about 33 rounds it was as large as the values themselves. A tangent line describes one step. Along a chain the sensitivities multiply, and a statement about the first order holds only as long as their product, times the doubt at the start, is still small.
7. **The doubt that is not on the list.** The method carries the doubts that you give it and no others. The skid mark of lesson 9.1 gave the speed that the skid used up, and a car that hit a wall was faster than its mark. No derivative of the formula knows that. The largest error in a careful calculation is often in what the formula leaves out.

{% include figure.html name="lin-fail" caption="Four places where a doubt cannot be carried by the tangent. A level tangent: the result moves to one side only, by the square of the doubt. An upright tangent: a narrow doubt becomes a wide one. A long step on a strongly bent curve: the two ends land unevenly. A jump: the result is one value or the other." %}

There is one check that catches the first four at once, and it costs two evaluations: work out the two ends. If they lie evenly about the middle, at the distance that the sensitivity predicts, the line is good. If not, the ends are your answer, with two exceptions. If the curve has its top or its bottom inside the doubt, that value belongs to the answer as well: for x² at 0 ± 0.1 both ends give 0.01, and the result lies between 0 and 0.01. And if the formula has no value somewhere inside the doubt, as with a divisor of 0.10 ± 0.15, the two ends say nothing.

{% include viz.html type="function-plot" family="doubt" caption="Choose one of three curves, move the working point and widen the doubt. The picture carries the doubt through the curve itself and through the tangent, and the panels give both answers. Find a place where the two agree to within a hundredth, a place where the tangent predicts no doubt at all, and a place where one end of the true answer is more than twice as far out as the other." %}

## Where the formula comes from

The line itself was justified in lesson 9.1: among all lines through the point, the tangent is the only one whose miss vanishes faster than the step. Three claims of this lesson are still open. They are the two guarantees of Step 3 with the estimate that goes with them, the adding of effects for two letters, and the adding in squares.

**One borrowed sentence.** Lesson 9.2 left two sentences as debts to lesson 9.14. One of them reads: if $$f'$$ is positive at every place of an interval, f rises on that interval. This section needs it in a slightly different form: *if the derivative of g is never negative on an interval, g never falls there.* The second form follows from the first. Take any positive number c, as small as you like. The function g(x) + c x has the derivative $$g'(x) + c$$, which is positive, so it rises. For two places p and q with p to the left of q,

$$\begin{aligned} g(q) + c\,q &> g(p) + c\,p \\[4pt] \text{so}\quad g(q) &> g(p) - c\,(q - p) \end{aligned}$$

This holds for every positive c. If g(q) were smaller than g(p), a small enough c would contradict it. So g(q) is at least g(p).

**The stray of the slope.** Write E(x) for the miss of the line at the place x:

$$E(x) = f(x) - f(a) - f'(a)\,(x - a)$$

Two facts about it. At a the miss is 0. And its derivative is $$E'(x) = f'(x) - f'(a)$$: the slope of the miss is the stray of the slope. Suppose that the stray stays between −D and D on the way from a to the right. Compare the miss with the straight line D (x − a) by looking at their difference:

$$G(x) = D\,(x - a) - E(x)$$

G starts at 0, and its derivative $$D - E'(x)$$ is never negative. By the borrowed sentence G never falls, so it stays at or above 0, and that says E(x) ≤ D (x − a). The same comparison with the line −D (x − a) bounds the miss from below. To the left of a the argument is the same with the directions exchanged. That is the first guarantee.

As a picture: a walker who never moves faster than D cannot be further than D t from the start after the time t.

**The bend.** Now suppose that the second derivative stays between two numbers m and M on the way. The miss has $$E''(x) = f''(x)$$, since a line has no bend, and it starts with the value 0 and with the slope 0. Compare it with the parabola $$\tfrac12 M (x - a)^2$$, which also starts with the value 0 and the slope 0 and has the bend M all the way:

$$G(x) = \tfrac12 M\,(x - a)^2 - E(x)$$

Its second derivative is $$M - f''(x)$$, which is never negative. So $$G'$$ never falls. It starts at 0, so to the right of a it is never negative. So G never falls there either. It starts at 0 as well, so it stays at or above 0, and that says $$E(x) \le \tfrac12 M (x - a)^2$$. The sentence was used twice, once for the slope and once for the value. With m in the place of M the same steps bound the miss from below, and to the left of a they run with the directions exchanged. Together, for a step h to either side:

$$\tfrac12 m h^2 \le f(a + h) - L(a + h) \le \tfrac12 M h^2$$

With m = −M this is the second guarantee.

As a picture: two cars run side by side at the same speed. If one of them keeps its speed and the other never accelerates by more than M, the second cannot be more than $$\tfrac12 M t^2$$ ahead after the time t. The school formula for the distance under a steady acceleration is the extreme case of this bound.

**The estimate.** Suppose that $$f''$$ is continuous at a. Then on a short way all its values are close to $$f''(a)$$, so m and M can both be taken close to $$f''(a)$$. Divide the double inequality by h². The quotient in the middle is squeezed between $$\tfrac12 m$$ and $$\tfrac12 M$$, and by the squeeze of lesson 8.3

$$\lim_{h \to 0} \frac{f(a + h) - f(a) - f'(a)\,h}{h^2} = \tfrac12\,f''(a)$$

That is the exact meaning of "the miss is about half the bend times the square of the step". Stage 11 takes the next step: it adds the term $$\tfrac12 f''(a)\,h^2$$ to the line and asks for the miss of the result.

**Two letters.** Go from (x, y) to (x + dx, y + dy) in two moves, first x and then y. The whole change is the sum of the two changes:

$$\begin{aligned} & \bigl[f(x + dx,\, y) - f(x,\, y)\bigr] \\[4pt] {}+{} & \bigl[f(x + dx,\, y + dy) - f(x + dx,\, y)\bigr] \end{aligned}$$

In the first bracket only x moves. By the rule for one letter it is $$\tfrac{\partial f}{\partial x}\,dx$$, up to a miss of the second order. In the second bracket only y moves, but the move is made at the place x + dx and not at x. The rate with respect to y there differs from the rate at x by something of the size of dx, as long as that rate changes smoothly. Multiplied by dy this is a product of two small numbers: a corner. To first order it is dropped, and what is left is the sum of the two effects, each taken at the starting point.

Check it on the tank of Step 6. From (41.3, 612) to (41.8, 606) the consumption changes by 0.1493. The two effects were 0.0817 + 0.0662 = 0.1479. About 0.0014 is left over, and it is all of the second order: a corner of 0.0008 and the bend of the reciprocal, 0.0006. A full proof belongs to Stage 13.

**Squares.** Let n separate causes act on a result, and let cause number i throw it off by $$+a_i$$ or by $$-a_i$$ with equal chances. Square the sum of all the errors. It consists of the squares $$a_i^2$$ and of the products $$\pm 2\,a_i\,a_j$$ for every pair. For each pair the four combinations of signs are equally likely. Two of them give $$+2\,a_i\,a_j$$ and two give $$-2\,a_i\,a_j$$, so on the average the product contributes nothing. The mean of the squared error is the sum of the squares alone, and its root is

$$\sqrt{a_1^2 + a_2^2 + \dots + a_n^2}$$

Look at where "separate" was used: in the sentence that the four combinations of signs are equally likely. If two causes tend to push the same way, the plus signs outnumber the minus signs for that pair, the product does not average out, and the root of the sum of squares is too small. Example 3 lives in that gap.

**Rebuild, do not memorise.**

- The line: the value that you know, plus the rate there times the step.
- The miss: the slope strays at the rate $$f''$$, the average stray over the step is half of the final one, so the miss is half the bend times the square of the step.
- A doubt: the size of the slope times the doubt of the input. In per cent: the elasticity times the per cent of the input.
- Several inputs: move one at a time and add the effects. The corners are of the second order.
- Worst case: the sizes add. Separate causes: the squares add, like the legs of a right triangle.
- The differential of a logarithm is a relative change. Every rule about per cents is this one sentence.

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Is the ring 18 carat?

A jeweller is offered a plain ring that is stamped as 18-carat gold. A quick test that does no damage is the density of the metal. Pure gold has 19.3 grams for each cubic centimetre, and the metals that are mixed into an alloy are much lighter, so the density tells the gold content. Her table gives about 15.2 to 15.9 for 18-carat yellow gold and about 12.9 to 14.6 for 14-carat gold. The ranges are there because the other metals vary.

The test goes back to Archimedes. A body under water loses as much weight as the water that it pushes aside. A cubic centimetre of water weighs a gram, so the loss in grams is the volume in cubic centimetres. With the reading a in air and the reading w when the ring hangs in water, the density is

$$\rho = \frac{a}{a - w}$$

She reads a = 7.52 grams and w = 7.03 grams. Her balance is good to 0.01 grams.

{% include figure.html name="lin-ring" caption="Two ways to the same density. Left: the ring is weighed in air and then hanging in water from a hook under the balance, and the two readings are subtracted. Right: a glass of water stands on the balance, the display is set to zero, and the ring is lowered into the water on a thread. The display then shows the weight of the water that the ring has pushed aside." %}

**Asked.** (a) The density and its doubt, in the worst case and in the typical case. (b) Why the doubt is so much larger, in per cent, than the doubt of the balance. (c) A second way of weighing: a glass of water stands on the balance, the display is set to zero, and the ring is lowered into the water on a thread until it is covered and touches nothing. The display now shows the weight of the displaced water directly, b = 0.49 grams, and the density is a divided by b. Its doubt. (d) The verdict, and what a balance that is good to 0.1 grams could say.

**Plan.** For (a) the formula has two inputs, so two partial derivatives, each by the quotient rule, each times 0.01. The sizes add for the worst case and the squares for the typical one. For (b), the elasticities. For (c) the formula is a plain quotient, so the relative doubts add. For (d), compare the intervals with the table.

**Work.** (a) The value first: $$\rho = \tfrac{7.52}{0.49} = 15.35$$.

For the partial derivative with respect to a, hold w still. The quotient rule gives

$$\begin{aligned} \frac{\partial \rho}{\partial a} &= \frac{(a - w) - a}{(a - w)^2} = -\frac{w}{(a - w)^2} \\[4pt] &= -\frac{7.03}{0.2401} = -29.28 \end{aligned}$$

With respect to w, hold a still. The bottom has the inner derivative −1:

$$\frac{\partial \rho}{\partial w} = \frac{a}{(a - w)^2} = \frac{7.52}{0.2401} = 31.32$$

Both are in units of density for each gram. A hundredth of a gram in a moves the density by 0.293, and a hundredth in w moves it by 0.313.

$$\begin{aligned} \text{worst case:}\quad & 0.293 + 0.313 = 0.606 \\[4pt] \text{typical:}\quad & \sqrt{0.293^2 + 0.313^2} = 0.429 \end{aligned}$$

So the density is 15.35 ± 0.61 at the worst: between 14.74 and 15.96. The check with the ends: the least favourable readings are 7.53 with 7.02, which give $$\tfrac{7.53}{0.51} = 14.76$$, and 7.51 with 7.04, which give $$\tfrac{7.51}{0.47} = 15.98$$. The line is good.

(b) The balance is good to 0.01 in 7.52, which is 0.13 per cent. The result is good to 0.606 in 15.35, which is 3.9 per cent: thirty times worse. The elasticities say why. For the reading w,

$$\frac{w}{\rho} \cdot \frac{\partial \rho}{\partial w} = \frac{w}{a - w} = \frac{7.03}{0.49} = 14.3$$

and for the reading a the size is the same. Each per cent of either reading becomes 14.3 per cent of the density. The cause is in the bottom of the formula. The difference a − w is 0.49, a fifteenth of either reading, and it carries the doubts of both readings at their full size. This is the last row of the table in Step 5.

(c) Now $$\rho = \tfrac{a}{b}$$, a plain quotient, and the relative doubts add. The reading a has 0.13 per cent. The reading b has $$\tfrac{0.01}{0.49} = 2.04$$ per cent.

$$\begin{aligned} \text{worst case:}\quad & 0.13 + 2.04 = 2.17 \\[4pt] \text{typical:}\quad & \sqrt{0.13^2 + 2.04^2} = 2.04 \end{aligned}$$

Both are per cents of the density. Of 15.35 that is 0.33 at the worst and 0.31 typically. The density is 15.35 ± 0.33: between 15.02 and 15.68. The doubt has nearly halved, with the same balance and the same ring. The first way formed the small difference from two readings, each with its doubt of 0.01. The second way reads the difference once. And in the typical case the reading in air no longer counts at all: the long leg of the triangle is 2.04, the short one is 0.13, and the hypotenuse is 2.04.

(d) Both intervals lie above 14.6, so the ring is not 14-carat gold. Both overlap the range from 15.2 to 15.9, so the stamp may be right. The first way clears the limit of 14.6 by 0.14 and the second by 0.42.

With a balance that is good to 0.1 grams the readings would be 7.5 and 0.5, each ± 0.1. The displaced water is then known to 20 per cent, and the ends are $$\tfrac{7.6}{0.4} = 19.0$$ and $$\tfrac{7.4}{0.6} = 12.3$$. That is no longer a small step, the ends lie unevenly, and the interval covers every alloy from 14 carat to 22 carat. It still lies far above 8.5, the density of brass, so even this balance tells a gold ring from a gilded one.

**Close.** *Does the result make sense?* The value lies where gold alloys lie. The doubt came out the same by the differentials and by the ends.

*What the derivative did here.* It said, before any second measurement, that this formula asks for a balance thirty times better than the answer that is wanted, and it pointed at the reason, the difference in the bottom. From the reason came the cure: do not compute a small difference from two large readings if you can read the difference itself. The same thought stands behind every bridge circuit and every measurement "against a reference".

*What it did not do.* The method carried the doubt of the balance and nothing else. An air bubble of 2 millimetres that clings to the ring pushes aside another 0.0042 grams of water, which lowers the density by 0.13. That is more than a third of the doubt of the better method, from something that is on no list. A hollow ring, a stone or a core of another metal would mislead the test completely. And the test cannot tell pure gold from tungsten, which has nearly the same density.

**Answer:** (a) 15.35, with a doubt of 0.61 in the worst case and 0.43 typically. (b) Each reading enters with an elasticity of 14.3, because the formula divides by the difference of two nearly equal readings. (c) 15.35, with a doubt of 0.33 in the worst case and 0.31 typically. (d) Not 14 carat, and consistent with 18 carat. A balance that reads to 0.1 grams could only tell gold from brass.

### Example 2: Your move. The clocks of a navigation satellite

A satellite of a navigation system tells a receiver where it is and what time it is, and the receiver turns the delay of the signal into a distance. For that the clock on the satellite has to agree with the clocks on the ground. Two effects pull them apart, and both formulas come from the theory of relativity. They are taken on trust here. The question is what they say in numbers.

*Speed.* A clock that moves at the speed v ticks more slowly than one at rest, by the factor

$$\sqrt{1 - \frac{v^2}{c^2}}$$

where c is the speed of light.

*Height.* A clock that sits higher in the gravity of the Earth ticks faster than one on the ground. If the ground clock is at the distance R from the centre of the Earth and the high clock at the distance r, the high clock gains the share

$$\frac{GM}{c^2}\left(\frac1R - \frac1r\right)$$

The quotient in front is the mass of the Earth, written as a length. It is 4.435 millimetres.

The data: c = 299,792,458 metres a second. The satellite moves at 3,874 metres a second, at r = 26,560 kilometres. The ground is at R = 6,371 kilometres. A day has 86,400 seconds.

**Asked.** (a) Write the speed factor as a line in $$u = \tfrac{v^2}{c^2}$$, and find how much the satellite clock loses in a day. (b) How good is that line? Give a bound on its miss, and say what a calculator with eight digits makes of the exact formula. (c) How much does the clock gain in a day through its height? (d) A handbook gives the height effect as g h ⁄ c², where h is the height above the ground and g is the acceleration of gravity there, GM ⁄ R². Show that this is a tangent line of the exact formula. Apply it to an airliner at 10 kilometres and to the satellite, and explain what you find. (e) Put the two effects together. How far does light travel in the time by which the clocks disagree after one day?

Work each part before you open it.

<details class="check" markdown="1">
<summary>Part (a): the speed</summary>

The factor is $$(1 - u)^{1/2}$$. By the first line of Step 2, with p = ½ and h = −u,

$$\sqrt{1 - u} \approx 1 - \tfrac{u}{2}$$

The clock loses the share $$\tfrac{u}{2}$$. In numbers:

$$\begin{aligned} \frac{v}{c} &= \frac{3{,}874}{299{,}792{,}458} = 1.29223 \cdot 10^{-5} \\[4pt] u &= 1.6699 \cdot 10^{-10} \\[4pt] \tfrac{u}{2} &= 8.35 \cdot 10^{-11} \end{aligned}$$

Over a day that is $$8.35 \cdot 10^{-11} \cdot 86{,}400 = 7.21 \cdot 10^{-6}$$ seconds. The satellite clock falls behind by 7.2 millionths of a second a day.

</details>

<details class="check" markdown="1">
<summary>Part (b): how good the line is</summary>

The function is $$f(u) = (1 - u)^{1/2}$$, and the line was taken at u = 0. Two derivatives:

$$\begin{aligned} f'(u) &= -\tfrac12\,(1 - u)^{-1/2} \\[4pt] f''(u) &= -\tfrac14\,(1 - u)^{-3/2} \end{aligned}$$

For every u between 0 and 0.01 the size of the second derivative is below 0.26. So the miss of the line is at most

$$\begin{aligned} \tfrac12 \cdot 0.26 \cdot u^2 &= 0.13 \cdot \left(1.67 \cdot 10^{-10}\right)^2 \\[4pt] &= 3.6 \cdot 10^{-21} \end{aligned}$$

The line gives the factor to twenty digits. As a share of the answer $$\tfrac{u}{2}$$ the miss is about $$4 \cdot 10^{-11}$$.

A calculator with eight digits holds 1 − u as 0.99999999983 and has to round it to 1.0000000. The root of that is 1, and the effect has vanished. The "exact" formula has returned nothing, and the line has returned twenty digits. The line also shows what the formula hides: the loss is half of u, so it goes with the square of the speed, and a satellite at half the speed would lose a quarter as much.

</details>

<details class="check" markdown="1">
<summary>Part (c): the height</summary>

$$\begin{aligned} \frac1R &= \frac{1}{6.371 \cdot 10^6} = 1.5696 \cdot 10^{-7} \\[4pt] \frac1r &= \frac{1}{2.656 \cdot 10^7} = 0.3765 \cdot 10^{-7} \\[4pt] \frac1R - \frac1r &= 1.1931 \cdot 10^{-7} \text{ for each metre} \end{aligned}$$

Times 0.004435 metres: the share is $$5.291 \cdot 10^{-10}$$. Over a day, $$5.291 \cdot 10^{-10} \cdot 86{,}400 = 45.7 \cdot 10^{-6}$$ seconds. Through its height the clock runs ahead by 45.7 millionths of a second a day.

</details>

<details class="check" markdown="1">
<summary>Part (d): the handbook rule in the wrong place</summary>

Put r = R + h and bring the bracket to one fraction:

$$\frac1R - \frac{1}{R + h} = \frac{h}{R\,(R + h)} = \frac{h}{R^2} \cdot \frac{1}{1 + \tfrac{h}{R}}$$

For an h that is small against R the last factor is close to 1. Then the bracket is $$\tfrac{h}{R^2}$$, which is of the first order in h, and the share becomes

$$\frac{GM}{c^2} \cdot \frac{h}{R^2} = \frac{g\,h}{c^2}$$

So the handbook rule is the tangent line of the exact formula at h = 0. Its step is h, and "small" means small against R.

The airliner: $$\tfrac{h}{R} = \tfrac{10}{6{,}371} = 0.0016$$. The rule gives

$$0.004435 \cdot \frac{10^4}{\left(6.371 \cdot 10^6\right)^2} = 1.093 \cdot 10^{-12}$$

which is 94 thousand-millionths of a second a day. The exact formula gives $$1.091 \cdot 10^{-12}$$. The rule is too large by the factor 1.0016.

The satellite: h = 26,560 − 6,371 = 20,189 kilometres, and $$\tfrac{h}{R} = 3.17$$. The rule gives

$$0.004435 \cdot \frac{2.0189 \cdot 10^7}{\left(6.371 \cdot 10^6\right)^2} = 2.206 \cdot 10^{-9}$$

which would be 191 millionths of a second a day. The truth of part (c) is 45.7. The rule is too large by the factor $$1 + \tfrac{h}{R} = 4.17$$.

Nothing is wrong with the rule. It is a tangent line at the ground, and the satellite is three Earth radii away from the place where the line was taken. The identity above gives the factor of the miss exactly, $$1 + \tfrac{h}{R}$$ in both cases, and that one number tells you in advance whether the rule may be used.

</details>

<details class="check" markdown="1">
<summary>Part (e): together</summary>

Both effects are shares of the size 10⁻¹⁰. By Step 2, small shares add, and their product, of the size 10⁻²⁰, is dropped.

$$(5.291 - 0.835) \cdot 10^{-10} = 4.456 \cdot 10^{-10}$$

The satellite clock runs ahead by this share: $$4.456 \cdot 10^{-10} \cdot 86{,}400 = 38.5 \cdot 10^{-6}$$ seconds a day. In that time light travels

$$38.5 \cdot 10^{-6} \cdot 299{,}792{,}458 = 11{,}540 \text{ metres}$$

</details>

**Close.** A clock error of 38.5 millionths of a second sounds like nothing. Turned into a distance it is eleven and a half kilometres, and it would grow by that much every day. So the clocks of such satellites are set to tick slow by this share before they are launched.

Every part of this example was first-order work. In (a) the line replaced a root that a small calculator cannot even evaluate, and the bound of (b) showed that nothing was lost. In (e) two effects were simply added, because both were tiny shares. And (d) is the warning: the same kind of line, used three Earth radii from its place, was wrong by a factor of four. The line of (a) was used at a u of 10⁻¹⁰ where it holds up to a u of about a hundredth. The line of (d) was used at an h ⁄ R of 3 where it holds up to about a hundredth. The two formulas look alike. The difference was in the size of the step, and in both cases one division showed it.

**Answer:** (a) $$\sqrt{1 - u} \approx 1 - \tfrac{u}{2}$$, and the clock loses 7.2 millionths of a second a day. (b) The miss of the line is below $$4 \cdot 10^{-21}$$. A calculator with eight digits returns exactly 1 from the exact formula. (c) It gains 45.7 millionths of a second a day. (d) g h ⁄ c² is the exact formula with the factor $$1 + \tfrac{h}{R}$$ replaced by 1. For the airliner it is right to 0.16 per cent, and for the satellite it is 4.17 times too large. (e) The satellite clock gains 38.5 millionths of a second a day, in which light travels 11.5 kilometres.

### Example 3: Off the usual path. One tape, two readings

A floor layer measures a sports hall for a new floor. He uses the long fibreglass tape that has been in the van for years: 24.54 metres by 13.37 metres. The maker's sheet for such tapes says "good to a quarter of a per cent". The floor comes in packs, each pack covers 2 square metres, and he wants to order as little as he can.

**The wrong turn.** "The area is 24.54 times 13.37, which is 328.1 square metres. Each reading is good to a quarter of a per cent. In a product the relative doubts add, but these are two separate readings, so they add in squares: the root of 0.25² + 0.25² is 0.354 per cent, about 1.16 square metres. And an error is as likely to be up as down, so on the average 328.1 is right. I order 165 packs, which cover 330, and that leaves room for the doubt."

Every rule in this is quoted correctly, and the floor will be short. Before you read on, find the sentence that does not hold.

**Plan.** Ask of each doubt where it comes from. Then decide whether the two errors are separate, and whether they have a direction.

**Work.** A fibreglass tape does not misread at random. It stretches, with the years and with every hard pull, and a tape that has stretched shows too few metres for every length. Whatever its error is, it is the same error in both readings, with the same sign. "Two separate readings" was the false sentence. There were two readings and one cause.

Call the error e: every true length is 1 + e times its reading. Then the true area is

$$\begin{aligned} \text{area} &= 24.54\,(1 + e) \cdot 13.37\,(1 + e) \\[4pt] &= 328.1\,(1 + e)^2 \approx 328.1\,(1 + 2e) \end{aligned}$$

The errors add in full, as in the worst case of Step 6, and not in squares. With e = 0.0025 the area is off by 0.5 per cent, which is 1.64 square metres, and not by the 0.354 per cent of the wrong turn.

The second mistake is the direction. Wear stretches a tape and does not shrink it, so e is positive, the readings are too small, and the true area is larger than 328.1 by up to 1.64. "As likely up as down" was wrong as well.

The floor layer checks the tape against a steel tape and finds its 20-metre mark at 20.05 metres. So e is 0.0025, the full quarter per cent. The hall is 24.60 by 13.40 metres, and its area is

$$\begin{aligned} 328.10 \cdot 1.0025^2 &= 328.10 \cdot 1.005006 \\[4pt] &= 329.74 \text{ m}^2 \end{aligned}$$

Against the 330 that 165 packs cover, that leaves a quarter of a square metre for every cut along 76 metres of wall. He needs another pack at least.

**What the shared error does to other results.** The same e sits in every length that this tape has measured, and what it does depends on the formula.

| result | formula | effect of e |
| --- | --- | --- |
| area | length × width | 2e: doubled |
| run of skirting | 2 (length + width) | e: passed on |
| shape of the hall | length ⁄ width | none: cancelled |

The quotient of the two readings, 1.8355, is the true quotient of the sides, whatever the tape. In a quotient a shared factor cancels. In a product it counts twice.

Now look back at Example 1. The jeweller's density was a quotient of two readings of one balance. If her balance shows 1 per cent too much for every weight, the density does not change at all. She needs a balance that repeats well, and it does not have to be right. The floor layer needs a tape that is right.

**Close.** The method of Step 7 was not wrong. It was fed a false statement about the world. The rule in squares rests on separate causes with no preferred direction, and neither held.

Three more things follow from "one cause". Measuring the hall ten times and averaging would have changed nothing, since the tape is as long the tenth time as the first. The error was not a doubt to be quoted but a fault to be corrected: one comparison with a good tape turned "± 0.25 per cent" into "multiply by 1.0025". And the comparison cost two minutes, against a hall with a strip of bare concrete.

*How to notice:* for every ± in a calculation ask two questions. Would this error come out the same if I measured again with the same instrument? If yes, it is a fault that repeats, and averaging will not touch it. Do two of my numbers come from the same instrument, the same table or the same assumption? If yes, do not add them in squares. Work out what the shared error does to the formula: it may double, and it may cancel.

**Answer:** The two readings share one error, so the area is off by twice the tape's error and not by 1.4 times: up to 0.5 per cent, which is 1.64 square metres, and always to the short side. After the check against a steel tape the area is 329.74 square metres. A quotient of two readings of the same tape has no error from the tape at all.

## What people get wrong

- **A small doubt going in is a small doubt coming out.** The formula decides that, at its working point. The jeweller's balance was good to 0.13 per cent and her density to 3.9 per cent. *How to notice:* work out the elasticity before you trust a result. Look for a difference of two nearly equal numbers, a logarithm of a number near 1, a large exponent, and a doubtful number in the bottom.
- **In a difference the doubts subtract.** They add. The minus sign belongs to the values, and a doubt has no sign. *How to notice:* work out the two ends. The largest difference pairs the high end of one number with the low end of the other.
- **Per cents always add.** They add in products and quotients, weighted with the exponents. In sums and differences the absolute doubts add, and the per cents can come out smaller or far larger than either. *How to notice:* name the last operation of the formula before you choose a rule.
- **The ± of the result is as even as the ± of the input.** Only for a small step. The oldest sample of the laboratory came out as 4,600 years younger or 11,500 years older. *How to notice:* compare the doubt with the distance to the nearest drastic place, and work out both ends when it is more than a tenth of that distance.
- **A slope of zero means no doubt.** It means no doubt of the first order. The change is then of the second order, and it goes to one side only. *How to notice:* a sensitivity of exactly 0 is a warning and not a result. Take the second derivative, or the two ends.
- **More readings always shrink the doubt.** They shrink scatter, by the root of their number. An error that repeats is in every reading and in their mean. *How to notice:* ask whether the error would come out the same in the next reading with the same instrument.
- **Doubts add in squares.** Only when their causes are separate. Two readings of one tape, two runs on one test set and two prices from one supplier share their errors. *How to notice:* for every pair of numbers ask whether one instrument, one table or one assumption stands behind both. Then work out what a shared error does to the formula.
- **The first-order rule is a rough copy of the exact formula.** Near its place it is what the exact formula says, in a form that can be read, and on a machine it can be the more exact of the two. Far from its place it is a different function. *How to notice:* every such rule has a place and a step. Find both, and divide the step by the distance over which the function changes its slope noticeably.
- **dy ⁄ dx is a fraction, so every symbol with d's in it is one.** The first derivative became a quotient of two differentials by a definition. The symbol for the second derivative is not a quotient of anything. *How to notice:* cancel only in expressions of the first order.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Values by the line. For each number choose a starting place at which the value and the slope cost nothing, and work out the line's value. Say in advance, from the bend of the curve, whether the line will be too high or too low. Then compare with a calculator.

- (a) $$\sqrt{83}$$
- (b) $$\sqrt[3]{26}$$
- (c) $$\tfrac{1}{4.1}$$
- (d) ln 0.97
- (e) $$e^{-0.04}$$
- (f) cos 62°

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Start at 81. The slope of the root there is $$\tfrac{1}{2 \cdot 9} = \tfrac{1}{18}$$, and the step is 2: $$9 + \tfrac{2}{18} = 9.1111$$. The root bends down, so the line is too high.

(b) Start at 27. The slope of the cube root is $$\tfrac13 \cdot 27^{-2/3} = \tfrac{1}{27}$$, and the step is −1: $$3 - \tfrac{1}{27} = 2.9630$$. The cube root bends down for positive x, so the line is too high. A step to the left does not change that.

(c) Start at 4. The slope of $$\tfrac1x$$ is $$-\tfrac{1}{16}$$, and the step is 0.1: $$0.25 - \tfrac{0.1}{16} = 0.24375$$. This curve bends up, so the line is too low.

(d) Start at 1, where the logarithm is 0 and its slope is 1. The step is −0.03, and the line gives −0.03. The logarithm bends down: too high.

(e) Start at 0: $$1 - 0.04 = 0.96$$. The exponential bends up: too low.

(f) Start at 60°. The slope of the cosine is $$-\sin 60° = -0.8660$$, and the step is 2° = 0.034907 in radians: $$0.5 - 0.8660 \cdot 0.034907 = 0.46977$$. The second derivative of the cosine is −cos x, which is negative at 60°: too high.

| wanted | line | calculator | line is |
| --- | --- | --- | --- |
| $$\sqrt{83}$$ | 9.11111 | 9.11043 | high |
| $$\sqrt[3]{26}$$ | 2.96296 | 2.96250 | high |
| $$\tfrac{1}{4.1}$$ | 0.24375 | 0.24390 | low |
| ln 0.97 | −0.03 | −0.03046 | high |
| $$e^{-0.04}$$ | 0.96 | 0.96079 | low |
| cos 62° | 0.46977 | 0.46947 | high |

**Check.** The size of one miss from the formula of Step 3. For (e), half the bend times the square of the step is $$\tfrac12 \cdot 1 \cdot 0.04^2 = 0.0008$$, and the table shows 0.00079. ✓ In (d) "high" means nearer to zero: −0.03 lies above −0.03046.

**Answer:** (a) 9.1111. (b) 2.9630. (c) 0.24375. (d) −0.03. (e) 0.96. (f) 0.46977. The lines of (a), (b), (d) and (f) are too high, and those of (c) and (e) too low.

</details>

**2.** To first order. Replace each expression by a line in h, for small h, with the lines of Step 2 and the rule that small shares add. Then test your line at h = 0.01.

- (a) $$(1 + h)^7$$
- (b) $$\tfrac{1}{(1 + h)^3}$$
- (c) $$\sqrt{1 - 4h}$$
- (d) $$\tfrac{1 + 2h}{1 - h}$$
- (e) $$\tfrac{e^{3h}}{\sqrt{1 + h}}$$
- (f) $$\ln\tfrac{1 + h}{1 - h}$$
- (g) $$\sqrt{9 + h}$$
- (h) $$(2 + h)^5$$
- (i) Somebody applies the pattern of (a) to $$1.01^{1000}$$ and gets 11. What went wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 + 7h. (b) The exponent is −3: 1 − 3h. (c) The small share is −4h and the exponent ½: 1 − 2h. (d) Top over bottom: the shares subtract, 2h − (−h), so 1 + 3h. (e) The top is 1 + 3h and the bottom $$1 + \tfrac{h}{2}$$: 1 + 2.5h. (f) A logarithm of a quotient is a difference: ln(1 + h) − ln(1 − h) is about h − (−h) = 2h.

(g) Bring it to the form 1 + small: $$\sqrt{9 + h} = 3\sqrt{1 + \tfrac{h}{9}} \approx 3\left(1 + \tfrac{h}{18}\right) = 3 + \tfrac{h}{6}$$.

(h) $$(2 + h)^5 = 32\left(1 + \tfrac{h}{2}\right)^5 \approx 32\left(1 + \tfrac{5h}{2}\right) = 32 + 80h$$.

| | line at 0.01 | true value |
| --- | --- | --- |
| (a) | 1.07 | 1.07214 |
| (b) | 0.97 | 0.97059 |
| (c) | 0.98 | 0.97980 |
| (d) | 1.03 | 1.03030 |
| (e) | 1.025 | 1.02534 |
| (f) | 0.02 | 0.0200007 |
| (g) | 3.001667 | 3.001666 |
| (h) | 32.8 | 32.80804 |

(i) The small share is 0.01, but the first-order term is n a = 1000 · 0.01 = 10, and that is not small. The true value is about 20,959. The rule needs n a to be small, and a small a is not enough.

**Check.** Each line can also be found as "value at 0 plus slope at 0 times h". For (d) the quotient rule gives the slope $$\tfrac{2\,(1 - h) + (1 + 2h)}{(1 - h)^2}$$, which is 3 at h = 0. ✓ Line (f) misses by less than a millionth, far less than the others. Its function is odd: changing h to −h changes only the sign. So its second derivative at 0 is 0, and its miss is of the third order.

**Answer:** (a) 1 + 7h. (b) 1 − 3h. (c) 1 − 2h. (d) 1 + 3h. (e) 1 + 2.5h. (f) 2h. (g) $$3 + \tfrac{h}{6}$$. (h) 32 + 80h. (i) The term n a was 10, and the rule holds only while n a is small.

</details>

**3.** Guarantees. Each part asks for a statement without an "about" in it.

- (a) Use the line at 100 for $$\sqrt{102}$$. Bound its miss and give two numbers between which the root must lie.
- (b) Use the line at 0 for $$e^{0.2}$$. The second derivative of $$e^x$$ is $$e^x$$ itself, which is what you are looking for. Start from the rough fact that $$e^{0.2}$$ is below 3 and bound the miss. Then use your result to get a better bound, and repeat once more.
- (c) Bound the miss of sin 0.3 ≈ 0.3 with the rule for the bend. Compare with the true miss. Why is the bound so generous here?
- (d) For which positive h does the rule guarantee that ln(1 + h) ≈ h is off by at most 0.001? Does the same range hold for negative h?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The line: $$10 + \tfrac{2}{20} = 10.1$$. The second derivative of the root is $$-\tfrac14 x^{-3/2}$$. Between 100 and 102 its size is largest at 100, where it is $$\tfrac{1}{4 \cdot 1000} = 0.00025$$. So the miss is at most $$\tfrac12 \cdot 0.00025 \cdot 2^2 = 0.0005$$, and since the root bends down the line is too high:

$$10.0995 \le \sqrt{102} \le 10.1$$

The calculator gives 10.099505.

(b) The line is 1 + 0.2 = 1.2. The exponential bends up, so the line is too low, and 1.2 is a floor. For the ceiling, the second derivative $$e^x$$ rises, so on the way from 0 to 0.2 it is largest at the end, where it is $$e^{0.2}$$ itself.

With M = 3: the miss is at most $$\tfrac12 \cdot 3 \cdot 0.04 = 0.06$$, so $$e^{0.2} \le 1.26$$.

Now M may be taken as 1.26: the miss is at most $$\tfrac12 \cdot 1.26 \cdot 0.04 = 0.0252$$, so $$e^{0.2} \le 1.2252$$.

Once more with M = 1.2252: the miss is at most 0.02451, so

$$1.2 \le e^{0.2} \le 1.2246$$

The true value is 1.2214. A rough ceiling was enough to start with, and each round made it better. A guarantee is rounded outward: the ceiling 1.22451 becomes 1.2246 and not 1.2245.

(c) The second derivative of the sine is −sin x. Between 0 and 0.3 its size is at most sin 0.3, which is below 0.3. So M = 0.3 and the miss is at most $$\tfrac12 \cdot 0.3 \cdot 0.09 = 0.0135$$. The true miss is 0.3 − 0.29552 = 0.0045, a third of the bound.

The bound uses the largest bend on the way. Here the bend is 0 at the start and grows to 0.3 only at the end, so on most of the way it is far below M. Lesson 6.14 found that the miss of this line is of the third order, $$\tfrac{x^3}{6}$$, which is $$\tfrac{0.027}{6} = 0.0045$$.

(d) The second derivative of ln(1 + h) is $$-\tfrac{1}{(1 + h)^2}$$. For positive h its size is below 1, so M = 1 and the condition is

$$\begin{aligned} \tfrac12\,h^2 &\le 0.001 \\[4pt] \text{so}\quad h &\le \sqrt{0.002} = 0.0447 \end{aligned}$$

For negative h the bottom is smaller than 1, and the bend is larger. At h = −0.0447 it is $$\tfrac{1}{0.9553^2} = 1.096$$, and the bound becomes 0.0011, which is too much. The condition is now $$\tfrac12 \cdot \tfrac{h^2}{(1 + h)^2} \le 0.001$$. Take the root: the size of $$\tfrac{h}{1 + h}$$ may be at most 0.04472. For h = −k this reads k ≤ 0.04472 (1 − k), so $$k \le \tfrac{0.04472}{1.04472} = 0.0428$$. The guaranteed range is from −0.0428 to 0.0447. It is shorter on the side where the curve bends more, the side of the place where the logarithm has no value.

**Check.** The true misses at the ends of (d): 0.0447 − ln 1.0447 = 0.00097, and −0.0428 − ln 0.9572 = 0.00094. Both are just below 0.001. ✓

**Answer:** (a) Between 10.0995 and 10.1. (b) Between 1.2 and 1.2246. (c) At most 0.0135, against a true 0.0045, because the bend starts at 0. (d) For h up to 0.0447, and for negative h only down to −0.0428.

</details>

**4.** One doubt through six formulas. For each, give the result with its doubt, and say whether the formula has enlarged or shrunk the relative doubt.

- (a) The area of a round table top from its radius, 60.0 ± 0.5 centimetres.
- (b) The area of the same top from its circumference, which a tape gives as 377.0 ± 0.5 centimetres.
- (c) The frequency of a tone from its period, 2.50 ± 0.02 thousandths of a second.
- (d) Light fades in sea water as $$e^{-0.35\,d}$$ with the depth d in metres. The share of the light that reaches a diver at 8.0 ± 0.5 metres. Work out the ends as well.
- (e) The number of bits that are needed to tell N items apart is $$\log_2 N$$. The bits for N = 1,000,000 ± 10 per cent.
- (f) The side of a square plot from its area, 2,500 ± 30 square metres.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$A = \pi r^2 = 11{,}310$$ square centimetres. The sensitivity is $$2\pi r = 376.99$$ square centimetres for each centimetre, so the doubt is $$376.99 \cdot 0.5 = 188.5$$, or 188 in round numbers. In per cent: 0.833 in, 1.667 out. The square has doubled it.

(b) $$A = \tfrac{C^2}{4\pi} = 11{,}310$$ again. The sensitivity is $$\tfrac{C}{2\pi} = 60.0$$, so the doubt is $$60.0 \cdot 0.5 = 30$$. In per cent: 0.133 in, 0.265 out. The square doubles the relative doubt here too. But the same half centimetre is a far smaller share of the circumference than of the radius, smaller by the factor 2π, so this way is about six times better with the same tape.

(c) $$f = \tfrac1T = \tfrac{1}{0.00250} = 400$$ hertz. The sensitivity is $$\tfrac{1}{T^2}$$, and the doubt is $$\tfrac{0.00002}{0.00250^2} = 3.2$$ hertz. In per cent: 0.8 in and 0.8 out. A reciprocal passes a relative doubt on unchanged.

(d) The share is $$e^{-2.8} = 0.0608$$. The derivative of $$e^{-0.35d}$$ is −0.35 times the function, so the relative doubt is $$0.35 \cdot 0.5 = 0.175$$, which is 17.5 per cent, and the doubt is 0.0106. An absolute doubt in the depth has become a relative doubt in the light. The ends are $$e^{-2.625} = 0.0724$$ and $$e^{-2.975} = 0.0510$$: 19 per cent up and 16 per cent down. The step in the exponent, 0.175, is not small against 1, and it shows.

(e) $$\log_2 10^6 = 19.93$$ bits. Since $$\log_2 N = \tfrac{\ln N}{\ln 2}$$, the differential is $$\tfrac{1}{\ln 2} \cdot \tfrac{dN}{N}$$, and the doubt is $$\tfrac{0.10}{0.693} = 0.14$$ bits. A relative doubt of 10 per cent has become an absolute doubt of a seventh of a bit, for any N.

(f) The side is $$\sqrt{2{,}500} = 50$$ metres, with the sensitivity $$\tfrac{1}{2 \cdot 50} = 0.01$$ metres for each square metre. The doubt is 0.3 metres. In per cent: 1.2 in, 0.6 out. The root has halved it.

**Check.** The ends for (e): $$\log_2 1{,}100{,}000 = 20.07$$ and $$\log_2 900{,}000 = 19.78$$, at 0.14 and 0.15 from the middle. ✓ In practice the count of bits is then rounded up to a whole number, which is a jump in the sense of Step 9: every N from 524,289 to 1,048,576 needs 20 bits, and the upper end of this doubt lies beyond that range and needs 21.

**Answer:** (a) 11,310 ± 188 cm², doubled. (b) 11,310 ± 30 cm², doubled, from a doubt that was six times smaller. (c) 400 ± 3.2 Hz, unchanged. (d) 0.061 ± 0.011, with the true ends 0.051 and 0.072. (e) 19.93 ± 0.14 bits. (f) 50 ± 0.3 m, halved.

</details>

**5.** Find the mistakes. Each line was handed in. Say what is wrong and give the right result.

- (a) "sin 32° ≈ sin 30° + 2 · cos 30° = 0.5 + 1.732 = 2.232."
- (b) "The ring weighs 7.52 ± 0.01 in air and 7.03 ± 0.01 in water. Both readings have the same doubt, so in the difference it cancels: 0.49 ± 0.00."
- (c) "A beam of 120 cm ± 1 per cent is joined to one of 30 cm ± 2 per cent. Together: 150 cm ± 3 per cent."
- (d) "The edge of a cube is known to 2 per cent, so its volume is known to 2 per cent."
- (e) "A ball thrown at the speed v and the angle θ lands at the distance $$R = \tfrac{v^2}{g}\sin 2\theta$$. At 45° the derivative with respect to θ is $$\tfrac{2v^2}{g}\cos 90° = 0$$. So if the angle is 45° ± 2°, the range has no doubt from the angle."
- (f) "y = 1 ⁄ x with x = 0.50 ± 0.25. The sensitivity is 1 ⁄ x² = 4, so y = 2 ± 1."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The step was put in as 2, in degrees. The slope cos 30° belongs to an angle in radians, and 2° is 0.0349: $$0.5 + 0.0349 \cdot 0.8660 = 0.5302$$. The calculator says 0.5299. A sine of 2.232 should have stopped the writer at once.

(b) Doubts do not cancel in a difference. They add: 0.49 ± 0.02 at the worst, when one reading is high and the other low, and $$\sqrt{0.01^2 + 0.01^2} = 0.014$$ typically. What does cancel in a difference is an error that both readings share with the same sign and the same size, such as a wrong zero of the balance. A doubt is not known to have the same sign in both.

(c) In a sum the absolute doubts add: 1.2 cm and 0.6 cm give 1.8 cm, and 1.8 in 150 is 1.2 per cent. For a sum of positive parts the per cent lies between the per cents of the parts, nearer to that of the larger part.

(d) The exponent is a weight: 3 · 2 = 6 per cent. Exactly, $$1.02^3 = 1.0612$$.

(e) The first-order doubt is 0, and the range still changes. At 43° or at 47° the sine of twice the angle is sin 86° = 0.99756. The throw is shorter by 0.24 per cent, on either side. The second order gives it: the second derivative of sin 2θ is −4 sin 2θ, which is −4 at 45°, and $$\tfrac12 \cdot 4 \cdot 0.0349^2 = 0.0024$$. The honest statement is "between 0 and 0.24 per cent shorter, and never longer".

(f) The step 0.25 is half of the distance from 0.5 to 0, the place where the reciprocal has no value. The ends are $$\tfrac{1}{0.75} = 1.33$$ and $$\tfrac{1}{0.25} = 4$$. The result lies between 1.33 and 4, which is 0.67 below 2 and 2 above it.

**Check.** For (c) at the ends: 121.2 + 30.6 = 151.8 and 118.8 + 29.4 = 148.2, which is 150 ± 1.8. ✓ For (b): the largest difference is 7.53 − 7.02 = 0.51 and the smallest 7.51 − 7.04 = 0.47. ✓

**Answer:** (a) The step must be in radians: 0.5302. (b) The doubts add: 0.49 ± 0.02 at the worst. (c) 150 ± 1.8 cm, which is 1.2 per cent. (d) 6 per cent. (e) Up to 0.24 per cent shorter and never longer. (f) Between 1.33 and 4.

</details>

### In the wild

**6.** The skid mark, with both doubts. Lesson 9.1 took the speed of a car from a skid mark of 30 metres with the formula $$v = \sqrt{2\,\mu\,g\,d}$$, where g = 9.81 and the grip μ of the road was 0.7. It found 73.1 kilometres an hour, carried the doubt of the tape, which was 0.5 metres, and concluded that "faster than 70" stands. It left the doubt of the grip to this lesson. The expert who examined the road gives the grip as 0.70 ± 0.05.

- (a) Find the relative doubts of the two inputs, and the weights with which they enter the speed.
- (b) Find the doubt of the speed in kilometres an hour, in the worst case and in the typical case.
- (c) Does "faster than 70" still stand?
- (d) Write the budget. Which share of it belongs to the grip? The police own a laser instrument that measures a mark to 5 centimetres. What would it buy? What would a test skid buy that fixes the grip to ± 0.02?
- (e) Which doubt is on no list, and in which direction does it work?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mark: $$\tfrac{0.5}{30} = 1.67$$ per cent. The grip: $$\tfrac{0.05}{0.70} = 7.14$$ per cent. The speed is $$(2g)^{1/2}\,\mu^{1/2}\,d^{1/2}$$, so both enter with the weight ½.

(b) In the worst case the relative doubts add, each with its weight:

$$\tfrac12\,(1.67 + 7.14) = 4.40 \text{ per cent}$$

Of 73.07 kilometres an hour that is 3.22. In the typical case the squares add:

$$\begin{aligned} \tfrac12\sqrt{1.67^2 + 7.14^2} &= \tfrac12 \cdot 7.333 \\[4pt] &= 3.67 \text{ per cent} \end{aligned}$$

which is 2.68 kilometres an hour.

(c) In the worst case the speed may have been 73.07 − 3.22 = 69.85. The sentence "faster than 70" can no longer be said with certainty. In the typical case, 70 lies 3.07 below the estimate, which is $$\tfrac{3.07}{2.68} = 1.15$$ typical doubts. That is weak support: an error of more than one typical doubt in a given direction is nothing unusual. Lesson 9.1 was sure of its conclusion because it had carried the small doubt and left the large one out.

(d) The squares are $$1.67^2 = 2.79$$ for the mark and $$7.14^2 = 50.98$$ for the grip. The grip owns $$\tfrac{50.98}{53.77} = 95$$ per cent of the budget.

The laser brings the doubt of the mark to $$\tfrac{0.05}{30} = 0.17$$ per cent. The total becomes $$\tfrac12\sqrt{0.17^2 + 7.14^2} = 3.57$$ per cent, down from 3.67. It buys nothing.

A test skid that fixes the grip to ± 0.02 brings its doubt to 2.86 per cent. The total becomes

$$\begin{aligned} \tfrac12\sqrt{1.67^2 + 2.86^2} &= \tfrac12 \cdot 3.312 \\[4pt] &= 1.66 \text{ per cent} \end{aligned}$$

which is 1.21 kilometres an hour. Then 70 lies two and a half typical doubts below the estimate.

(e) The formula gives the speed that the skid used up. If the car was still moving at the end of the mark, because it hit something, or if it had slowed down before the wheels locked, it was faster than the mark says. This error has one direction only. For that reason, and not because of any ±, the result is a floor.

**Check.** The slow way for (b): with μ = 0.65 and d = 29.5 the formula gives $$\sqrt{376.2} = 19.396$$ metres a second, which is 69.83 kilometres an hour. With 0.75 and 30.5 it gives 76.27. That is 3.24 below and 3.20 above the middle, against 3.22 from the differentials. ✓

**Answer:** (a) 1.67 and 7.14 per cent, both with the weight ½. (b) 3.22 kilometres an hour at the worst and 2.68 typically. (c) No longer with certainty: the worst case reaches down to 69.85. (d) The grip owns 95 per cent of the budget. The laser changes nothing, and a test skid would bring the doubt to 1.21. (e) The speed that was not lost in the skid, which makes the true speed higher.

</details>

**7.** A gauge that is blind in the middle. A maker of electric bicycles uses lithium iron phosphate cells. For a cell at rest the voltage depends on the charge as in the table. The values are rounded and of the kind that data sheets for such cells show.

| charge | voltage at rest |
| --- | --- |
| 0% | 2.50 V |
| 10% | 3.00 V |
| 20% | 3.20 V |
| 40% | 3.26 V |
| 60% | 3.29 V |
| 80% | 3.32 V |
| 90% | 3.34 V |
| 100% | 3.45 V |

{% include figure.html name="lin-battery" caption="The voltage of the cell against its charge. The curve is steep at both ends and nearly level in between. A gauge reads this picture from the vertical axis to the horizontal one." %}

A cheap gauge measures the voltage to within 0.01 volts, looks the charge up in this table, and reads between two rows along a straight line.

- (a) Find the slope of the voltage against the charge on each of the seven stretches, in thousandths of a volt for each per cent of charge.
- (b) The gauge uses the table backwards. Find the sensitivity of the charge to the voltage on each stretch, and the doubt of the charge that comes from 0.01 volts.
- (c) The gauge shows 60 per cent. Between which values may the charge lie?
- (d) While the motor draws current, the voltage of the cell sags by about 0.03 volts. The gauge does not know that. What does it show for a cell that is truly at 60 per cent?
- (e) Better gauges count the charge that flows in and out, and they consult the voltage only at certain moments. At which moments, and why is the counting not enough by itself?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Rise over run for each pair of neighbouring rows. From 0 to 10 per cent the voltage rises by 0.50 volts, which is 50 thousandths for each per cent. The other stretches go the same way.

(b) The gauge needs the inverse function: the charge as a function of the voltage. By the rule for inverse functions of lesson 9.7, its rate is 1 divided by the slope of (a). On the first stretch that is $$\tfrac{1}{50} = 0.02$$ per cent of charge for each thousandth of a volt, and ten thousandths are worth 0.2 per cent. The table gives the slope of each stretch and the doubt of the charge that 0.01 volts stands for.

| stretch | mV for each % | doubt |
| --- | --- | --- |
| 0 to 10% | 50 | 0.2% |
| 10 to 20% | 20 | 0.5% |
| 20 to 40% | 3 | 3.3% |
| 40 to 60% | 1.5 | 6.7% |
| 60 to 80% | 1.5 | 6.7% |
| 80 to 90% | 2 | 5% |
| 90 to 100% | 11 | 0.9% |

The gauge is sharp at both ends and nearly blind in between, with the same voltmeter throughout.

(c) The display of 60 per cent means that the gauge has read 3.29 volts, and the true voltage lies between 3.28 and 3.30. On the stretch below, 3.28 belongs to $$40 + \tfrac{0.02}{0.0015} = 53.3$$ per cent. On the stretch above, 3.30 belongs to $$60 + \tfrac{0.01}{0.0015} = 66.7$$ per cent. The charge lies between 53 and 67 per cent.

(d) The gauge reads 3.29 − 0.03 = 3.26 volts and shows 40 per cent. A sag of three hundredths of a volt has taken a third off the display. At the top of the hill the motor rests, the voltage recovers, and the display climbs back to 60.

(e) At the two ends, where the curve is steep. There a voltage pins the charge down to a per cent or better. So the gauge sets its count to 100 when the charger reports a full cell, and corrects it again when the voltage falls onto the steep stretch at the bottom.

The counting cannot stand alone, because it builds a quantity up from its rate. Lesson 9.2 warned what that does: it adds up errors. Take a current sensor whose zero is wrong by a thousandth of the current that would empty the cell in one hour. It adds 0.1 per cent to the count in every hour, also in the hours in which the bicycle stands in the shed. After four days the count is off by 10 per cent, and nothing in the count itself will ever say so. The voltage has no memory. It is poor in the middle and good at the ends, and the count is good over a short time and poor over a long one. A sound gauge uses each where it is strong.

**Check.** The units of (b): per cent for each volt, times volts, gives per cent. ✓ The interval of (c) is 6.7 per cent to either side, as the table says for those two stretches. ✓ The seven rises of (a), each multiplied by the length of its stretch, must add up to the whole rise of the table: 0.50 + 0.20 + 0.06 + 0.03 + 0.03 + 0.02 + 0.11 = 0.95 volts, which is 3.45 − 2.50. ✓

**Answer:** (a) 50, 20, 3, 1.5, 1.5, 2 and 11 thousandths of a volt for each per cent. (b) 0.2, 0.5, 3.3, 6.7, 6.7, 5 and 0.9 per cent of charge. (c) Between 53 and 67 per cent. (d) It shows 40 per cent. (e) At full charge and near empty, where the curve is steep. Counting alone adds up the error of the current sensor without limit.

</details>

**8.** A watch that was built on a level tangent. The quartz crystal of a wrist watch swings 32,768 times a second at 25 °C. At any other temperature it swings more slowly, and data sheets give the loss as about

$$L = 0.035\,(T - 25)^2 \text{ parts in a million}$$

with T in degrees Celsius. One part in a million is 0.0864 seconds a day.

- (a) Find the sensitivity of the loss to the temperature at 25 °C and at 5 °C.
- (b) On a wrist the watch stays between 20 and 30 °C. What does the first-order rule say about its error, and what is true?
- (c) The watch lies in a car in winter, at 5 ± 5 °C. Give the loss and its doubt by the rule, and then the two ends.
- (d) A crystal can be cut so that the top of its curve lies at another temperature. Why did the makers choose 25 °C? And why is it sensible to set a new watch slightly fast?
- (e) A clock with a brass pendulum: brass grows longer by 19 parts in a million for each degree, and the time of a swing goes with the root of the length. Find its error for a room at 20 ± 5 °C, and compare with (b).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$L'(T) = 0.07\,(T - 25)$$. At 25 °C this is 0. At 5 °C it is −1.4: each degree of warming removes 1.4 parts in a million of loss. The sensitivity is 1.4 parts in a million for each degree.

(b) The rule says: sensitivity 0, so no error. In truth the loss at 20 °C and at 30 °C is $$0.035 \cdot 25 = 0.875$$ parts in a million, which is 0.076 seconds a day. The watch is slow by something between 0 and 0.076 seconds a day, and never fast.

(c) The loss at 5 °C is $$0.035 \cdot 400 = 14$$ parts in a million, or 1.21 seconds a day. By the rule the doubt is $$1.4 \cdot 5 = 7$$. The ends are $$0.035 \cdot 625 = 21.9$$ at 0 °C and $$0.035 \cdot 225 = 7.9$$ at 10 °C: 7.9 above the middle and 6.1 below it. The rule's 7 lies between the two, as it should for a step that is a quarter of the way to the level place.

(d) A watch that is worn spends its life between about 20 and 30 °C. With the top of the curve in the middle of that range, the temperature costs at most 0.875 parts in a million. With the top at 5 °C, the same watch on the same wrist would lose 14 parts in a million, give or take 7. The makers have put the working point where the tangent is level, and a level tangent forgives a doubt of the input.

Away from 25 °C the watch is slow whichever way the temperature goes. An error with one direction can be met by moving the target, as in Step 8: a watch that is set a little fast at 25 °C is right on the average over the temperatures that it will meet.

(e) The time of a swing goes with $$l^{1/2}$$, so its relative change is half that of the length: 9.5 parts in a million for each degree. For ± 5 degrees that is ± 47.5 parts in a million, which is ± 4.1 seconds a day. The watch of (b) stays within 0.875. The pendulum is worse by a factor of $$\tfrac{47.5}{0.875} = 54$$, with the same swing of temperature. The pendulum responds to temperature in the first order and the crystal in the second.

**Check.** A value inside the range of (b): at 22 °C the loss is $$0.035 \cdot 9 = 0.315$$, between 0 and 0.875. ✓ In (c) the middle of the two ends is $$\tfrac{21.9 + 7.9}{2} = 14.9$$, above the loss at 5 °C by 0.9. Problem 11 explains that shift.

**Answer:** (a) 0 at 25 °C and 1.4 parts in a million for each degree at 5 °C. (b) The rule says no error. The truth is a loss between 0 and 0.875 parts in a million, at most 0.076 seconds a day. (c) 14 ± 7 by the rule, and between 7.9 and 21.9 in truth. (d) Because a worn watch lives near that temperature, and the error is then of the second order. Its sign is always the same, so a small offset the other way balances it. (e) ± 47.5 parts in a million, or ± 4.1 seconds a day, 54 times the worst error of the watch.

</details>

**9.** Is the improvement real? A paper proposes a change to the training of a network, method B, and compares it with the usual way, method A. Each method is trained five times with five different random starts and tested on the same set of pictures. The table gives the share of right answers in per cent. Run 1 of A and run 1 of B began from the same random start, and so on down the table.

| run | A | B |
| --- | --- | --- |
| 1 | 76.1 | 76.6 |
| 2 | 76.9 | 77.5 |
| 3 | 76.4 | 76.9 |
| 4 | 77.2 | 77.9 |
| 5 | 76.4 | 77.1 |

Measure a scatter in the way in which lesson 5.1 measured the error of a forecast: as the root of the mean of the squared distances from the mean.

- (a) Find the mean and the scatter of each column. The abstract of the paper says that B "improves accuracy from 76.6 ± 0.4 to 77.2 ± 0.5". A reader objects: "The doubt of the difference is the root of 0.4² + 0.5², which is 0.64. The improvement of 0.6 is no larger than its doubt." Which doubt has the reader used?
- (b) Find the doubt of each mean of five runs, and from them the doubt of the difference of the two means. How many of its doubts is the difference away from 0?
- (c) Now use the pairing. Work out B − A for each run, then the mean and the scatter of these five numbers, and the doubt of their mean. How many doubts is it now?
- (d) Parts (b) and (c) are honest calculations from the same ten numbers. Why do they differ by a factor of seven, and which one is right?
- (e) Write down three questions that you would put to any ± in a table of results.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Column A adds up to 383.0, so its mean is 76.6. The distances from the mean are −0.5, 0.3, −0.2, 0.6 and −0.2. Their squares add to 0.78, the mean of the squares is 0.156, and the root is 0.395.

Column B adds up to 386.0, so its mean is 77.2. The distances are −0.6, 0.3, −0.3, 0.7 and −0.1. The squares add to 1.04, their mean is 0.208, and the root is 0.456.

These are the 0.4 and 0.5 of the abstract. They say how far a single run lies from the mean of its method. The reader has worked out the doubt of the difference between one run of A and one run of B. The paper did not compare single runs. It compared means of five.

(b) By Step 7 the mean of five readings has the doubt of one reading divided by $$\sqrt5 = 2.236$$: 0.177 for A and 0.204 for B. For the difference the squares add:

$$\sqrt{0.177^2 + 0.204^2} = 0.270$$

The difference of 0.6 lies $$\tfrac{0.6}{0.270} = 2.2$$ doubts from 0.

(c) The five differences are 0.5, 0.6, 0.5, 0.7 and 0.7. Their mean is 0.6. The distances from it are −0.1, 0, −0.1, 0.1 and 0.1, the squares add to 0.04, their mean is 0.008, and the root is 0.089. The doubt of the mean is $$\tfrac{0.089}{2.236} = 0.040$$. The difference of 0.6 lies 15 doubts from 0.

(d) Look across the rows. Run 1 is low for both methods, and run 4 is high for both. A random start that is unlucky for A is unlucky for B as well. Most of the scatter in each column is this shared luck of the start. In the difference of a pair it cancels, exactly as the error of the tape cancelled in the quotient of two readings.

Part (b) added the two doubts in squares, and that rule is for separate causes. Here the two columns share one. This time the shared cause works in favour of the result: the difference is far more certain than either column suggests. Part (c) is the right calculation, provided that the pairing is real, with the same starts and the same test pictures in both columns.

(e) Is this ± the scatter of single runs, or the doubt of the mean? From how many runs was it found? Are the rows that are being compared paired, and if they are, where is the scatter of the differences?

One more caution belongs here. A scatter that is found from five numbers is itself known only roughly, and Stage 14 says how roughly. "15 doubts" should be read as "very clearly", and "2.2 doubts" as "probably".

**Check.** The mean of the differences must be the difference of the means: 0.6 = 77.2 − 76.6. ✓ The scatter of the differences, 0.089, is far below the scatter of either column, which is the mark of a shared cause. Had the columns been separate, it would have come out near the root of 0.395² + 0.456², which is 0.60.

**Answer:** (a) 76.6 with a scatter of 0.395, and 77.2 with 0.456. The reader used the scatter of single runs. (b) 0.177 and 0.204, together 0.270, so 2.2 doubts. (c) The differences have the mean 0.6 and the scatter 0.089, the doubt of their mean is 0.040, so 15 doubts. (d) The two columns share the luck of the random start, which cancels in each pair. The paired calculation is right. (e) Single runs or mean, how many runs, and paired or not.

</details>

**10.** The size of a cancellation. Lesson 8.3 read Goldberg's survey of machine arithmetic, with its toy machine that keeps three digits. The example was b² − 4ac with b² = 11.1556 and 4ac = 11.1264. The machine rounds the two numbers to 11.2 and 11.1 and returns 0.1, where the truth is 0.0292. The paper says of it: "The subtraction did not introduce any error, but rather exposed the error introduced in the earlier multiplications." This problem puts a number on "exposed".

- (a) Find the elasticity of the difference z = x − y with respect to x and with respect to y, in general and for the example.
- (b) Find the relative errors that the rounding gave to the two numbers. Carry them through the difference with (a), and compare your prediction with what the machine returned.
- (c) Find the condition number of each of these at the place named: $$\sqrt{x}$$ at any x, $$x^{10}$$ at any x, $$e^x$$ at x = 50, ln x at x = 1.0000001, and tan x at x = 1.5707. Which are harmless?
- (d) A machine with sixteen digits stores every number with a relative error of up to about $$1.1 \cdot 10^{-16}$$. It computes ln(1 + h) for $$h = 10^{-10}$$ by first forming 1 + h. How many digits of the result can be trusted? Compare with the line ln(1 + h) ≈ h.
- (e) Find the elasticity of the function ln(1 + h) with respect to h itself, at $$h = 10^{-10}$$. What does it say about the source of the trouble in (d)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The partial derivative of x − y with respect to x is 1, so the elasticity is $$\tfrac{x}{z} = \tfrac{x}{x - y}$$. With respect to y the partial derivative is −1, and the size of the elasticity is $$\tfrac{y}{x - y}$$. In the example:

$$\frac{11.1556}{0.0292} = 382 \qquad \frac{11.1264}{0.0292} = 381$$

(b) The first number was stored as 11.2, which is 0.0444 too large: 0.398 per cent. The second was stored as 11.1, which is 0.0264 too small: 0.237 per cent. A first number that is too large makes the difference too large, and so does a second number that is too small. The two effects add:

$$\begin{aligned} & 382 \cdot 0.398 + 381 \cdot 0.237 \\[4pt] &\quad = 152 + 90 = 242 \text{ per cent} \end{aligned}$$

The machine returned 0.1 for 0.0292, which is too large by $$\tfrac{0.0708}{0.0292} = 242$$ per cent. The prediction is exact, because a difference is a linear formula and is its own tangent. Each multiplication was right to within 0.4 per cent. The subtraction multiplied those errors by 380.

(c) The root: ½. The tenth power: 10. The exponential: x, which is 50. The logarithm: $$\tfrac{1}{\ln x}$$, and ln 1.0000001 is 10⁻⁷, so the condition number is 10⁷. The tangent has the derivative $$\tfrac{1}{\cos^2 x}$$, so its elasticity is

$$\frac{x}{\tan x \cdot \cos^2 x} = \frac{x}{\sin x\,\cos x}$$

At 1.5707 the cosine is 0.0000963 and the sine is nearly 1, which gives 16,300.

A condition number of 10ᵏ costs k digits. The first three cost at most two of sixteen. The logarithm near 1 costs seven, and the tangent near a right angle costs four. The two bad cases are the two drastic places of this lesson: a result near 0 that comes from inputs that are not small, and a function close to the place where it has no value.

(d) The stored 1 + h is off by a share of up to $$1.1 \cdot 10^{-16}$$. The logarithm is then taken at a number very close to 1, where its condition number is

$$\frac{1}{\ln(1 + h)} \approx \frac{1}{h} = 10^{10}$$

The result is off by a share of up to $$1.1 \cdot 10^{-16} \cdot 10^{10} = 1.1 \cdot 10^{-6}$$. Six digits can be trusted. On a real machine the result comes out as $$1.00000008 \cdot 10^{-10}$$. The true value begins 0.99999999995, so the result is off by 8 parts in a hundred million, inside the bound.

The line gives h itself. By Step 3 its miss is about $$\tfrac12 h^2 = 5 \cdot 10^{-21}$$, a share of $$5 \cdot 10^{-11}$$ of the result. Ten digits can be trusted. The first-order rule beats the formula that it approximates by three or four digits.

(e) The derivative of ln(1 + h) with respect to h is $$\tfrac{1}{1 + h}$$, so the elasticity is

$$\frac{h}{(1 + h)\,\ln(1 + h)} \approx \frac{h}{h} = 1$$

The function is as well conditioned as a function can be: a small relative error in h gives the same small relative error in the result. So the question was never hard. The trouble came from the route. On the way through 1 + h, the sixteen digits of the machine are spent on the leading 1 and on zeros, and only six digits of h survive. A route that never forms 1 + h loses nothing, and numerical libraries offer one under the name log1p.

It is the lesson of Example 1 in another workshop. The jeweller's first method formed a small difference from two large readings, and her second read the small quantity directly.

**Check.** The elasticities of (a) differ by exactly 1, as they must: $$\tfrac{x}{x - y} - \tfrac{y}{x - y} = 1$$. ✓ For (c), a test of the tangent: raise 1.5707 by one part in a million, to 1.57070157. The tangent goes from 10,381 to 10,553, which is 1.66 per cent, or 16,600 times the change of the input. That is close to the 16,300 of the rule, and a little above it because the curve bends upward. ✓

**Answer:** (a) $$\tfrac{x}{x - y}$$ and $$\tfrac{y}{x - y}$$, here 382 and 381. (b) 0.398 and 0.237 per cent, which become 242 per cent, exactly what the machine shows. (c) ½, 10, 50, 10⁷ and 16,300. The first three are harmless. (d) Six digits, against ten for the line. (e) About 1. The problem is well conditioned, and the loss comes from forming 1 + h on the way.

</details>

### Stretch

**11.** The middle is not the average. The first-order rule gives a doubt that reaches equally far to both sides. The opening showed that the true ends do not: for sample B they lay 482 years below the result and 511 above it. This problem finds out what that lopsidedness does.

Take an input that is a − u on half of all occasions and a + u on the other half, and a smooth function f.

- (a) Use the estimate of Step 3 at both ends to show that the average of the two results is about $$f(a) + \tfrac12 f''(a)\,u^2$$. What happened to the first-order terms?
- (b) Test (a) on sample B of the opening, with the share 0.050 ± 0.003 and the ends 24,284.0 and 25,277.2 years around 24,765.7. Then test it on sample C, with 0.004 ± 0.003 and the ends 41,020 and 57,106 around 45,646. What do you find?
- (c) A file of 100 megabytes comes over a link that gives 5 megabytes a second on half of all days and 10 on the other half. Find the average waiting time, the waiting time at the average speed, and the difference that (a) predicts.
- (d) A resistor of 50 ohms takes the power $$P = \tfrac{V^2}{50}$$ watts from a voltage V. The voltage is 9.5 volts half of the time and 10.5 volts the other half. Compare the average power with the power at the average voltage. Why is the estimate of (a) exact here?
- (e) A laboratory cuts a sample into a hundred pieces, prepares and measures each piece by itself, turns each reading into a result and averages the hundred results. Which part of the doubt has the averaging removed, and which part is untouched? What should the laboratory have done with sample B? And what should the engineer of (d) do, who wants to know how hot the resistor gets?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Step 3 gives the value of f at the end of a step h as the line plus the miss:

$$f(a + h) \approx f(a) + f'(a)\,h + \tfrac12 f''(a)\,h^2$$

Put h = u and then h = −u, and add:

$$f(a + u) + f(a - u) \approx 2 f(a) + f''(a)\,u^2$$

Half of that is the average of the two results: $$f(a) + \tfrac12 f''(a)\,u^2$$. The first-order terms were $$f'(a)\,u$$ and $$-f'(a)\,u$$, and they cancelled. The terms with the square have the same sign at both ends, and they stayed.

So where the curve bends upward, the results lie higher on the average than the result of the middle input, and where it bends downward they lie lower. The first-order rule cannot see this. It is a statement about the line, and for a line the two are equal.

(b) For $$t = -8{,}267 \ln s$$ the second derivative is $$\tfrac{8{,}267}{s^2}$$, which is positive. For sample B the prediction is

$$\tfrac12 \cdot \frac{8{,}267}{0.0025} \cdot 0.000009 = 14.9 \text{ years}$$

The middle of the two ends is $$\tfrac12(24{,}284.0 + 25{,}277.2) = 24{,}780.6$$, which lies 14.9 above 24,765.7. ✓

For sample C the prediction is $$\tfrac12 \cdot \tfrac{8{,}267}{0.000016} \cdot 0.000009 = 2{,}325$$ years. The middle of the ends is 49,063, which lies 3,417 above 45,646. The estimate has the right sign and the wrong size: it is a third too small. The step of 0.003 is three quarters of the way from 0.004 to the wall at 0, and there the bend itself changes along the step. The second-order estimate fails in the same place as the first-order one, and for the same reason.

(c) The waiting time is $$\tfrac{100}{x}$$ seconds at x megabytes a second. On the slow days it is 20 seconds and on the fast days 10, so the average is 15 seconds. At the average speed of 7.5 it would be 13.3 seconds. The user waits 1.7 seconds longer, on the average, than the average speed suggests.

The second derivative of $$\tfrac{100}{x}$$ is $$\tfrac{200}{x^3}$$, which is 0.474 at 7.5. With u = 2.5:

$$\tfrac12 \cdot 0.474 \cdot 6.25 = 1.48 \text{ seconds}$$

That is the right sign and nine tenths of the size, for a step that is a third of the way to the wall.

(d) The powers are $$\tfrac{90.25}{50} = 1.805$$ and $$\tfrac{110.25}{50} = 2.205$$ watts, with the average 2.005. At 10 volts the power is 2.000. The noisy supply delivers 0.005 watts more.

The prediction: the second derivative is $$\tfrac{2}{50} = 0.04$$, and $$\tfrac12 \cdot 0.04 \cdot 0.25 = 0.005$$. It is exact, because for a function of the second degree the second derivative is constant, and the estimate of Step 3 holds with an equals sign.

(e) Averaging a hundred results divides their scatter by ten. The shift of (a) is the same in every one of the hundred results, so it is an error that repeats, in the sense of Step 7, and the average carries it in full. For sample B the scatter of the average is about 50 years and the shift is 15. With ten thousand readings the scatter would be 5, and the shift would be the larger part.

The laboratory should average the hundred shares and take the logarithm once. The scatter sits in the share. (It averages out only because every piece was prepared by itself. The doubt of the opening comes from traces of modern carbon that get in on the bench. A hundred readings of one prepared piece would all carry the same traces, and their mean would carry them too.) The average share has a doubt of 0.0003, and for that small step the shift is $$\tfrac12 \cdot 3{,}306{,}800 \cdot 0.0003^2 = 0.15$$ years.

The engineer needs the opposite order. The heat is the average of the power, and the power at the average voltage is too low. The squares must be averaged. So no order is right in general. Averaging the inputs first answers the question "what belongs to the true input". Averaging the results answers "what happens on the average". The two questions have different answers whenever the curve bends, and the difference is $$\tfrac12 f''(a)\,u^2$$.

**Check.** The watch of Problem 8 at 5 ± 5 °C: the second derivative of $$0.035\,(T - 25)^2$$ is 0.07, so the shift is $$\tfrac12 \cdot 0.07 \cdot 25 = 0.875$$, and the middle of the ends was 14.875 against 14. ✓ Exact again, for the same reason as in (d). In (c), the true difference of 1.67 must be larger than the estimate, because the bend of $$\tfrac{100}{x}$$ grows towards the wall faster than it falls away from it. ✓

**Answer:** (a) The average lies $$\tfrac12 f''(a)\,u^2$$ above f(a). The first-order terms cancel. (b) 14.9 years for B, as predicted. For C the truth is 3,417 against a predicted 2,325, because the step reaches most of the way to the wall. (c) 15 seconds against 13.3, with a predicted difference of 1.48 and a true one of 1.67. (d) 2.005 against 2.000 watts, and the estimate is exact for a function of the second degree. (e) The scatter is reduced and the shift is not. Average the shares first for the age. Average the squares for the heat.

</details>

**12.** Where to put the working point. A thermistor is a resistor whose resistance R falls steeply as it gets warmer. To read it, an engineer puts it in a row with a fixed resistor R₀ across a steady supply $$V_s$$ and measures the voltage across the fixed one:

$$V = V_s \cdot \frac{R_0}{R + R_0}$$

A converter then turns V into a whole number from 0 to 1,023, in 1,024 equal steps over the range of the supply. The engineer is free to choose R₀.

- (a) Write $$x = \tfrac{R}{R_0}$$. Show that a small relative change of the thermistor moves the output by $$dV = -V_s \cdot S(x) \cdot \tfrac{dR}{R}$$ with $$S(x) = \tfrac{x}{(1 + x)^2}$$.
- (b) Find the x at which S is largest, without a derivative. Lesson 5.10 has what is needed.
- (c) How much of the best sensitivity is left if R₀ is wrong by a factor of 2? By a factor of 10? What does the answer say about the shape of S near its top, and why is that good news?
- (d) The thermistor of a refrigerator follows $$R = 10{,}000 \cdot e^{\,3950\left(\frac{1}{T} - \frac{1}{298.15}\right)}$$ ohms, with T in kelvin. Find R at 4 °C, which is 277.15 K, and the per cent by which R changes for each kelvin there.
- (e) Find the number of converter steps for each kelvin at 4 °C with R₀ = 27,000 ohms, with 10,000 and with 1,000. With which of them can the refrigerator hold its temperature to a tenth of a degree?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Divide the top and the bottom of the fraction by R₀: $$V = \tfrac{V_s}{1 + x}$$. By the reciprocal rule and the chain rule,

$$dV = -\frac{V_s}{(1 + x)^2}\,dx$$

R₀ is fixed, so x changes by the same per cent as R: $$dx = x \cdot \tfrac{dR}{R}$$. Together:

$$dV = -V_s \cdot \frac{x}{(1 + x)^2} \cdot \frac{dR}{R}$$

The minus sign says that a warmer thermistor, with a smaller R, gives a higher voltage.

(b) Divide the top and the bottom of S by x:

$$S(x) = \frac{1}{x + 2 + \frac{1}{x}}$$

A fraction with a fixed top is largest where its bottom is smallest. Lesson 5.10 showed that $$x + \tfrac1x \ge 2$$ for every positive x, with equality at x = 1 only. So the bottom is at least 4, and

$$S(x) \le \tfrac14 \quad\text{with equality at } x = 1$$

The best fixed resistor is as large as the thermistor is at the temperature that matters. The output then stands at half the supply.

(c) $$S(2) = \tfrac{2}{9} = 0.222$$, and $$S(\tfrac12) = \tfrac{0.5}{2.25} = 0.222$$ as well: 89 per cent of the best. $$S(10) = \tfrac{10}{121} = 0.083$$, the same as $$S(0.1)$$: 33 per cent of the best.

The formula of (b) does not change when x and $$\tfrac1x$$ change places, so too large and too small by the same factor cost the same. And the top is broad: a resistor that is wrong by a factor of two costs a ninth of the sensitivity. This is the level tangent of Step 9 as a friend. Near its largest value S hardly responds to x, so the choice of R₀ need not be exact, and a resistor from the standard range will do.

(d) The exponent is $$3950 \cdot \left(\tfrac{1}{277.15} - \tfrac{1}{298.15}\right) = 3950 \cdot 0.000254138 = 1.0038$$, and $$e^{1.0038} = 2.729$$. So R = 27,290 ohms, nearly three times its value at 25 °C.

For the per cent, take the logarithm first: $$\ln R = \ln 10{,}000 + 3950\left(\tfrac1T - \tfrac{1}{298.15}\right)$$. Then

$$\begin{aligned} \frac{dR}{R} &= -\frac{3950}{T^2}\,dT = -\frac{3950}{76{,}812}\,dT \\[4pt] &= -0.0514\,dT \end{aligned}$$

The resistance falls by 5.14 per cent for each kelvin.

(e) The chain has three links: kelvin to a share of R, a share of R to a share of the supply, and a share of the supply to steps. The rates multiply:

$$\text{steps for a kelvin} = 0.0514 \cdot S(x) \cdot 1{,}024$$

| R₀ | x | S(x) | steps |
| --- | --- | --- | --- |
| 27,000 | 1.011 | 0.2500 | 13.2 |
| 10,000 | 2.729 | 0.1963 | 10.3 |
| 1,000 | 27.29 | 0.0341 | 1.8 |

One step of the converter is worth $$\tfrac{1}{13.2} = 0.076$$ kelvin with the first resistor and $$\tfrac{1}{10.3} = 0.097$$ with the second. Both can see a tenth of a degree, the second only just. With 1,000 ohms a step is 0.56 kelvin, and no program that reads the converter can repair that. The information was lost before the converter.

Two doubts are not on this list. The current through the thermistor warms it a little, always upward, and more so when both resistors are small. And the rule of 5.14 per cent holds at 4 °C. At the −18 °C of a freezer the thermistor is several times larger again, and an R₀ that was chosen for 4 °C stands far from x = 1.

**Check.** For (b), try the neighbours of 1: $$S(0.9) = \tfrac{0.9}{3.61} = 0.2493$$ and $$S(1.1) = \tfrac{1.1}{4.41} = 0.2494$$, both just below 0.25. ✓ For (d), by the slow way: at 278.15 K the formula gives 25,925 ohms, which is 5.0 per cent below 27,290. The rule said 5.14 for a small step, and the curve flattens as it falls. ✓ The units of (e): a share for each kelvin, times a pure number, times steps for the whole supply. ✓

**Answer:** (a) As shown, from $$V = \tfrac{V_s}{1 + x}$$ and $$dx = x\,\tfrac{dR}{R}$$. (b) x = 1, where S = ¼. (c) 89 per cent and 33 per cent. The top is broad, so R₀ need not be exact. (d) 27,290 ohms and −5.14 per cent for each kelvin. (e) 13.2, 10.3 and 1.8 steps. The first two reach a tenth of a degree, and the third does not.

</details>

**13.** A small error that repeats against a large one that does not. A walker measures distances by counting her steps. A step is 0.75 metres long. Two errors enter.

The steps are not all alike: each one differs from 0.75 by a typical 0.05 metres, to either side, with no connection between one step and the next.

And the 0.75 itself came from a calibration that was not perfect. The true average step is longer by 0.005 metres. This error is the same in every step.

- (a) Find the two errors of a distance of 100 steps, and of 10,000 steps. Add the first kind in squares, as Step 7 says. How does the second kind add?
- (b) After how many steps are the two equal? Give the answer for a scatter u and a repeating error b in general.
- (c) Express both errors of (a) as shares of the distance. Which one does a longer walk improve?
- (d) The walker calibrates again. She walks a measured kilometre and counts 1,325 steps. What is her average step, and how well does she now know it? After how many steps does the error of the new calibration overtake the scatter? What is remarkable about that number?
- (e) A good pendulum clock gains or loses a typical 0.3 seconds on a day as the weather changes, with no connection between the days, and it runs fast by a steady 0.05 seconds a day. After how many days does the steady error dominate? Which of the two would you rather have, and why?
- (f) In 2015 the two large experiments at CERN combined their measurements of the mass of the Higgs particle. The summary of their paper gives it as 125.09 ± 0.21 (stat.) ± 0.11 (syst.), in the unit GeV. Why does the paper keep the two apart, where this lesson says that they add in squares to 0.24?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For n separate errors of the same size u, the squares add to $$n u^2$$, and the root is $$\sqrt{n}\,u$$. The repeating error has the same sign in every step, so nothing cancels, and it adds in full: n b.

| steps | distance | scatter | repeating |
| --- | --- | --- | --- |
| 100 | 75 m | 0.5 m | 0.5 m |
| 10,000 | 7,500 m | 5 m | 50 m |

The error of a single step from the scatter is ten times that from the calibration. After 10,000 steps the order is reversed, by a factor of ten.

(b) $$\sqrt{n}\,u = n\,b$$ gives $$\sqrt{n} = \tfrac{u}{b}$$, so

$$n = \left(\frac{u}{b}\right)^2$$

Here that is 10² = 100 steps, as the table shows. Before that number the scatter is the larger error, and after it the repeating one.

(c) Divide by the distance, 0.75 n. The scatter is $$\tfrac{0.05}{0.75\sqrt{n}}$$: 0.67 per cent for 100 steps and 0.067 per cent for 10,000. The repeating error is $$\tfrac{0.005}{0.75} = 0.67$$ per cent for every n. A longer walk improves the first and does nothing for the second. That is the second of the three cases of Step 7, with numbers.

(d) Her average step is the kilometre divided by the count: $$\tfrac{1{,}000}{1{,}325} = 0.7547$$ metres, close to the true 0.755. The kilometre is exact, and the count carries the scatter of 1,325 steps. By the root of n, the average of 1,325 steps has the doubt

$$\frac{0.05}{\sqrt{1{,}325}} = \frac{0.05}{36.4} = 0.0014 \text{ metres}$$

Her new b is 0.0014, a quarter of the old one. It overtakes the scatter after

$$\left(\frac{0.05}{0.0014}\right)^2 \approx 1{,}300 \text{ steps}$$

That is the length of the calibration walk, and it is no accident. With $$b = \tfrac{u}{\sqrt{N}}$$ for a calibration over N steps, the formula of (b) gives n = N. A calibration is good for measurements up to its own length. Beyond that, the measurement is limited by its calibration, however carefully the steps are counted. Whoever wants to pace out ten kilometres to the accuracy that the steps allow must calibrate over ten kilometres.

(e) $$\left(\tfrac{0.3}{0.05}\right)^2 = 36$$ days. After a year the scatter has grown to $$\sqrt{365} \cdot 0.3 = 5.7$$ seconds and the steady error to $$365 \cdot 0.05 = 18$$ seconds.

The steady error is the better one to have, although it ends up larger. It can be measured and then removed: compare the clock with a time signal after a year, find it 18 seconds fast, give or take the 5.7 of the scatter, and correct by 0.05 seconds a day from then on. The rate is then known to within $$\tfrac{5.7}{365} = 0.016$$ seconds a day, a third of the error that the correction removes. As in (d), the calibration is as good as it was long. The scatter cannot be removed by any correction, because nobody knows its next value. So the first question about an error is whether it repeats, before the question of its size. An error that repeats is a calibration that has not been done yet.

(f) Because the two behave differently under everything that happens next. The statistical part, 0.21, is scatter: it shrinks with the root of the number of events, and the next run of the machine will make it smaller. The systematic part, 0.11, is the doubt of the calibration: more events leave it where it is, and only a better understanding of the instrument reduces it. A reader who wants to know what more data will bring needs the two numbers separately. The sum in squares, 0.24, answers one question only: how far is this result from the truth, typically, today.

There is a second reason. When two experiments are combined, their statistical errors are separate, and the squares rule applies. Their systematic errors may share a cause, such as the same model of the detector. Then the first case of Step 7 applies, and the combination must treat that part by itself.

**Check.** The table against (b): at n = 100 the two columns are equal. ✓ In (c), the two shares at n = 100 must be equal as well, and both are 0.67 per cent. ✓ In (d), $$1{,}325 \cdot 0.7547 = 999.98$$ metres, so the step fits the kilometre. ✓ The sum in (f): $$\sqrt{0.21^2 + 0.11^2} = \sqrt{0.0562} = 0.24$$. ✓

**Answer:** (a) 0.5 and 0.5 metres after 100 steps, 5 and 50 metres after 10,000. The repeating error adds in full. (b) After $$(u/b)^2$$ steps, here 100. (c) 0.67 and 0.067 per cent for the scatter, 0.67 per cent always for the repeating error. (d) To 0.0014 metres. The calibration overtakes the scatter after about 1,300 steps, the length of the calibration itself. (e) After 36 days. The steady error, because it can be measured and removed. (f) The statistical part shrinks with more data and the systematic part does not, and in combinations the systematic parts may share a cause.

</details>

## In a paper

Ian J. Goodfellow, Jonathon Shlens and Christian Szegedy, "Explaining and Harnessing Adversarial Examples" (International Conference on Learning Representations, 2015; quoted here from the third version on arXiv). A network that names the content of photographs can be right on a picture and wrong on a second picture that no person can tell from the first. Such a second picture is called an adversarial example. The first explanations blamed the opposite of straightness: a network is a strongly curved function, it was said, and it has fitted its training pictures too closely. This paper turns that round, and its abstract puts it in one sentence:

> We argue instead that the primary cause of neural networks' vulnerability to adversarial perturbation is their linear nature.

The argument is this lesson, with one change. Until now the errors came from instruments, which do not care about the result. Here somebody chooses them.

**The doubt of the input.** The paper begins where Step 5 began, with an input that is known only to within a tolerance:

> digital images often use only 8 bits per pixel so they discard all information below 1/255 of the dynamic range.

A picture is a list of numbers x, one for each pixel. A changed picture is $$\tilde{x} = x + \eta$$, where η is the list of the changes. The paper's demand on a sensible classifier is that

> we expect the classifier to assign the same class to $$x$$ and $$\tilde{x}$$ so long as $$\lVert \eta \rVert_\infty < \epsilon$$, where $$\epsilon$$ is small enough to be discarded by the sensor or data storage apparatus associated with our problem.

The sign $$\lVert \eta \rVert_\infty$$ is called the max norm. It stands for the size of the largest entry of η. So $$\lVert \eta \rVert_\infty < \epsilon$$ says in four symbols what this lesson says in words: every input is doubted by less than ε, each one separately.

**A sum in which nothing cancels.** The simplest classifier multiplies every input by a weight and adds: $$w^\top x$$ in the paper's notation, which is the dot product of lesson 6.12, $$w_1 x_1 + w_2 x_2 + \dots + w_n x_n$$. The paper calls the result the activation. For the changed picture,

$$w^\top \tilde{x} = w^\top x + w^\top \eta$$

This is Step 6 for a formula that is its own tangent. The partial derivative with respect to the input $$x_i$$ is the weight $$w_i$$, and the change of the result is $$w_1 \eta_1 + \dots + w_n \eta_n$$, exactly. The paper goes on:

> The adversarial perturbation causes the activation to grow by $$w^\top \eta$$. We can maximize this increase subject to the max norm constraint on $$\eta$$ by assigning $$\eta = \text{sign}(w)$$. If $$w$$ has $$n$$ dimensions and the average magnitude of an element of the weight vector is $$m$$, then the activation will grow by $$\epsilon m n$$.

The function sign gives +1 for a positive number and −1 for a negative one. To assign each change the sign of its weight makes every product $$w_i \eta_i$$ positive, so nothing cancels. That is the worst case of Step 6, in which the sizes of all the parts are added.

Try it with six pixels. Let the weights be 0.8, −0.5, 0.3, −0.9, 0.6 and −0.4, and the picture 0.9, 0.1, 0.8, 0.2, 0.7 and 0.1.

$$\begin{aligned} w^\top x &= 0.72 - 0.05 + 0.24 \\[4pt] &\quad - 0.18 + 0.42 - 0.04 = 1.11 \end{aligned}$$

Let each pixel be doubted by ε = 0.1. Somebody who wants the sum to be small lowers every pixel with a positive weight by 0.1 and raises every pixel with a negative weight by 0.1. The picture becomes 0.8, 0.2, 0.7, 0.3, 0.6 and 0.2, and

$$\begin{aligned} w^\top \tilde{x} &= 0.64 - 0.10 + 0.21 \\[4pt] &\quad - 0.27 + 0.36 - 0.08 = 0.76 \end{aligned}$$

The sum has fallen by 0.35. The sizes of the six weights add up to 3.5, so their average is m = 0.583, and $$\epsilon m n = 0.1 \cdot 0.583 \cdot 6 = 0.35$$. ✓

The hand calculation shows something about the printed sentence. With $$\eta = \text{sign}(w)$$, as printed, every change would have the size 1 and the sum would move by 3.5, which is mn. The growth εmn of the next sentence belongs to $$\eta = \epsilon\,\text{sign}(w)$$. A factor ε is missing in the formula, and the next section of the paper has it. A reader who puts numbers in finds such a slip in a minute. A reader who does not carries it along.

**n against the root of n.** Now compare with chance. If the six errors of size 0.1 had signs that were thrown with a coin, Step 7 would add them in squares. The squares of the six weights are 0.64, 0.25, 0.09, 0.81, 0.36 and 0.16, which add up to 2.31, so the typical change is

$$0.1 \cdot \sqrt{2.31} = 0.152$$

The opponent gets 0.35 from the same six errors, 2.3 times as much. With six inputs that is a modest factor. It does not stay modest. For n weights of about the same size m, the worst case is εmn and the sum in squares is $$\epsilon m \sqrt{n}$$. Their ratio is $$\sqrt{n}$$.

{% include figure.html name="lin-adv" caption="How far n errors of the same size can move a sum, in units of one error times one weight. Errors with signs chosen by chance move it by about the root of n. Errors with signs chosen by an opponent move it by n. For the 784 pixels of a small picture the two differ by a factor of 28." %}

A small picture of a handwritten digit has 28 times 28 pixels, n = 784. Chance moves the sum by the worth of 28 pixels and the opponent by the worth of 784. A colour photograph of 224 by 224 pixels has 150,528 numbers, and the factor is 388. This is the third case of Step 7, in which the squares are the wrong sum, and it is the centre of the paper:

> for high dimensional problems, we can make many infinitesimal changes to the input that add up to one large change to the output.

The words "add up" carry the argument. Chance does not add up, and that is why noise of the same size per pixel does so little. A network that stands firm against random noise has been tested against the root of n.

**The tangent as a weapon.** Real networks are not sums. They have a cost J, which measures how wrong the answer is and which depends on the weights θ, the picture x and the right answer y. The paper treats J as this lesson treats every function:

> We can linearize the cost function around the current value of $$\theta$$

and it obtains the change

$$\eta = \epsilon\,\text{sign}\left(\nabla_x J(\theta, x, y)\right)$$

which it names the "fast gradient sign method". The sign $$\nabla_x J$$ stands for the list of the partial derivatives of J with respect to the inputs, one for each pixel. Stage 13 studies it under the name gradient. Read with that, the formula is the six-pixel calculation again. To linearize is to replace J by its tangent. The tangent is a sum with the partial derivatives as weights. The worst change for a sum gives every pixel the step ε with the sign of its weight.

Two remarks on the sentence. The words "around the current value of θ" name the letter that is held fixed. The line is a line in x, as the small x under the ∇ says. And "optimal", in the words that follow in the paper, means optimal for the tangent. Whether it is optimal for J is exactly the question of this lesson.

The best-known result is the paper's first figure. A photograph is named "panda" with "57.7% confidence". After a change with ε = .007 it is named "gibbon" with "99.3 % confidence", and the two pictures look the same. Take a photograph of 150,528 numbers and a sum with weights of the average size m. There that ε is worth $$0.007 \cdot 150{,}528 = 1{,}054$$ weights if the signs are chosen, and $$0.007 \cdot 388 = 2.7$$ weights if they are thrown.

**Is the tangent to be trusted here?** Step 9 warned against long steps, and a step with 150,528 parts is long in its own way. The paper has two answers.

For the simplest model the answer is exact. Take one unit with the output $$\sigma(z)$$, where $$z = w^\top x + b$$, and the cost $$\zeta(-z)$$ for a picture of the class y = 1, where $$\zeta(z) = \ln(1 + e^z)$$ is the softplus of lesson 9.6. The paper says: "In this case, the fast gradient sign method is exact." Put numbers in. Let a digit be recognised with z = 4, which is a probability of σ(4) = 0.982, and let the 784 weights have the average size 0.051. With ε = .25, the paper's value for these pictures, the opponent moves z by

$$\epsilon m n = 0.25 \cdot 0.051 \cdot 784 = 10.0$$

from 4 to −6. The probability of the right class falls from 0.982 to 0.0025. Chance, with the same size of error on every pixel, would move z by $$0.25 \cdot 0.051 \cdot 28 = 0.36$$, and the probability would stay between 0.974 and 0.987.

Now ask the tangent for the size of the damage. The cost is $$\zeta(-4) = 0.0181$$, and its derivative with respect to z is $$-\sigma(-4) = -0.0180$$. For the step of −10 the line predicts a rise of the cost by 0.18. The true cost after the step is $$\zeta(6) = 6.0025$$, a rise by 5.98. The line is wrong by a factor of 33.

So what is "exact"? The choice of the signs. The cost is a rising function of −z, and z is a sum. To do the most harm one has to make that sum as small as possible, and for a sum the signs settle that without any approximation. The tangent was used to find a direction and not to predict a size, and for the size it errs on the side of the opponent: the softplus bends upward, so the true rise is larger than the line's. A reader should keep the two uses apart. A tangent that is poor at saying how much can be perfect at saying which way.

For deep networks the paper's answer is an experiment. It takes the ten numbers that a network computes for the ten digits, just before they are turned into probabilities, and follows them along the direction of the signs, for small and large ε. The caption of its fourth figure reports that they

> are conspicuously piecewise linear with $$\epsilon$$ and that the wrong classifications are stable across a wide region of $$\epsilon$$ values

Such networks are built from pieces that are straight, because straight pieces are easy to train. Lesson 9.5 showed why: a flat link deadens the chain of rates. So the tangent of a network holds over far longer steps than the tangent of a curve chosen at random. Hence the paper's hypothesis "that neural networks are too linear to resist linear adversarial perturbation". The first-order rule of this lesson works so well on them that it can be used against them.

**Small against what?** One more check from Step 3. The paper's ε was introduced as "small enough to be discarded by the sensor", which for 8 bits is $$\tfrac{1}{255} = 0.0039$$. For the panda, .007 is of that kind. The caption says that it "corresponds to the magnitude of the smallest bit of an 8 bit image encoding" after the network's own scaling of the picture. For the digits, the paper reports "an error rate of 99.9% with an average confidence of 79.3%" at ε = .25, for a simple classifier with one layer, and 89.4% for a deeper network. That is 64 brightness levels of 255, far above anything a sensor discards. A footnote gives another reason for calling it small: the digit pictures "are essentially binary", ink or no ink, and people read the changed pictures without trouble. The two meanings of "small" are different claims, and the second is about people and not about storage. Both are honest. A reader has to notice which one a given number rests on.

**Four things for a reader.**

- "Linearize" means: replace the function by its tangent. Ask at once in which letter, at which point, and whether the tangent is then used for a direction or for a size.
- A bound on every input separately, $$\lVert \eta \rVert_\infty < \epsilon$$, turns into ε times the sum of the sizes of the sensitivities. That sum is written $$\lVert w \rVert_1$$, and the paper uses the fact in the form $$w^\top \text{sign}(w) = \lVert w \rVert_1$$.
- Ask of every error who chooses it. Chance gives the root of n, an opponent gives n, and with many inputs the two answers are different worlds. A test with random noise says nothing about the second.
- Put small numbers into a printed formula and into the sentence after it. Here the two differ by a factor ε, and six pixels are enough to see it.

## In code

Optional. Nothing later depends on it.

The program carries doubts through a formula in two ways. The first is this lesson's: partial derivatives, each times its doubt, added in full and added in squares. The second uses no calculus. It puts every input at one end of its doubt, in all combinations, and looks at what comes out. For n inputs there are 2ⁿ such corners. The corners give the true lowest and highest result, and the root of the mean of their squared changes is the two-coin model of Step 7 with n coins.

```python
from itertools import product
from math import log, sqrt


def slopes(f, x, step=1e-6):
    """Partial derivatives of f at x: move one input at a time."""
    out = []
    for i in range(len(x)):
        up = list(x)
        down = list(x)
        up[i] += step
        down[i] -= step
        out.append((f(up) - f(down)) / (2 * step))
    return out


def by_line(f, x, u):
    """The tangent's answer: the worst case and the sum in squares."""
    parts = [abs(s) * d for s, d in zip(slopes(f, x), u)]
    return sum(parts), sqrt(sum(p * p for p in parts))


def by_corners(f, x, u):
    """The true answer: every input at one end of its doubt."""
    base = f(x)
    changes = []
    for signs in product((-1, 1), repeat=len(x)):
        moved = [xi + s * d for xi, s, d in zip(x, signs, u)]
        changes.append(f(moved) - base)
    rms = sqrt(sum(c * c for c in changes) / len(changes))
    return min(changes), max(changes), rms


def ring(v):
    return v[0] / (v[0] - v[1])


def fuel(v):
    return 100 * v[0] / v[1]


def age(v):
    return -8267 * log(v[0])


def show(v):
    """Three decimals for small numbers, none for large ones."""
    digits = 3 if abs(v) < 10 else 1 if abs(v) < 1000 else 0
    return f"{v:,.{digits}f}"


if __name__ == "__main__":
    cases = [
        ("ring", ring, [7.52, 7.03], [0.01, 0.01]),
        ("fuel", fuel, [41.3, 612.0], [0.5, 6.0]),
        ("age A", age, [0.670], [0.003]),
        ("age C", age, [0.004], [0.003]),
        ("ten inputs", sum, [1.0] * 10, [0.1] * 10),
    ]

    print("              the line          the corners")
    print("case         worst  squares    lowest  highest  squares")
    for name, f, x, u in cases:
        worst, typical = by_line(f, x, u)
        low, high, rms = by_corners(f, x, u)
        print(f"{name:10} {show(worst):>7} {show(typical):>8}"
              f" {show(low):>9} {show(high):>8} {show(rms):>8}")
```

```text
              the line          the corners
case         worst  squares    lowest  highest  squares
ring         0.606    0.429    -0.582    0.632    0.430
fuel         0.148    0.105    -0.146    0.149    0.105
age A         37.0     37.0     -36.9     37.1     37.0
age C        6,200    6,200    -4,626   11,460    8,739
ten inputs   1.000    0.316    -1.000    1.000    0.316
```

Read the rows as a list of this lesson's cases. For the ring and the fuel the line is close on both sides, and its sum in squares agrees with the coins. For sample A the line is as good as exact. For sample C the line says 6,200 years to either side, and the truth is 4,626 down and 11,460 up. The last row is the paper: ten inputs with a weight of 1 and a doubt of 0.1 each. The worst case is 1 and the sum in squares is 0.316. Of the 1,024 corners, exactly two reach the worst case, the one with all signs up and the one with all signs down. Chance would have to throw ten coins alike. An opponent simply picks that corner.

**Your turn.** Example 3 measured a hall of 24.54 by 13.37 metres with a tape that read every length short by the same share, 0.25 per cent. Add a function that moves all inputs by one shared relative error, down and then up. Apply it to the area of the hall, to the length of its skirting, which is twice the sum of the sides, and to its shape, which is the long side divided by the short one. Print the result beside the sum in squares that treats the two readings as separate.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def by_shared(f, x, share):
    """One relative error, the same in every input: down, then up."""
    base = f(x)
    down = f([xi * (1 - share) for xi in x]) - base
    up = f([xi * (1 + share) for xi in x]) - base
    return down, up


def area(v):
    return v[0] * v[1]


def skirting(v):
    return 2 * (v[0] + v[1])


def shape(v):
    return v[0] / v[1]


hall = [24.54, 13.37]
share = 0.0025
doubts = [share * side for side in hall]

print("hall        value   squares    shared: down       up")
for name, f in [("area", area), ("skirting", skirting), ("shape", shape)]:
    worst, typical = by_line(f, hall, doubts)
    down, up = by_shared(f, hall, share)
    print(f"{name:10} {show(f(hall)):>6} {show(typical):>9}"
          f" {show(down):>15} {show(up):>8}")
```

```text
hall        value   squares    shared: down       up
area        328.1     1.160          -1.638    1.643
skirting     75.8     0.140          -0.190    0.190
shape       1.835     0.006           0.000    0.000
```

For the area the shared error does more than the squares admit: 1.64 square metres against 1.16. For the skirting it is 0.19 metres against 0.14. For the shape the squares give a doubt of 0.006 and the truth is no error at all, because a shared factor cancels in a quotient. The sum in squares is too small twice and too large once, with the same two readings and the same tape. Which of the cases applies is decided by the cause of the error and the form of the formula, and no rule for adding can find it out from the sizes alone.

</details>
