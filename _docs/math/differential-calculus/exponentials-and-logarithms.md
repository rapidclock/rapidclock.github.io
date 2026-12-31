---
title: "Exponentials and Logarithms"
description: "The exponential function has a slope equal to its own height, and the logarithm has the slope one over x. A pot that a vacuum pump empties shows both facts, one from each axis of the same graph. From them come the derivative of every exponential and every logarithm, the power rule for every exponent, the logarithm as the scale of relative change, and the habit of taking the logarithm before you differentiate."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/differential-calculus/the-chain-rule/
  - /math/differential-calculus/products-and-quotients/
  - /math/limits-and-continuity/limits-of-sequences/
  - /math/exponentials-and-logarithms/the-number-e/
  - /math/exponentials-and-logarithms/laws-of-logarithms/
next:
  - /math/differential-calculus/trigonometric-inverse-and-hyperbolic-functions/
---

## The problem

A model maker casts small parts in resin. Stirring fills the resin with bubbles, so she sets the cup into a steel pot, closes the lid and pumps the air out. The bubbles swell, rise and burst. For that the pressure in the pot has to come down from 1,000 millibars, the pressure of the room, to 30.

The pot holds 30 litres, and the pump moves 1.5 litres a second. On the first run she writes down two readings of the gauge: 1,000 millibars at the start, and 607 after ten seconds.

"That is 393 millibars in ten seconds," says a friend who is watching. "You have 577 to go. Fifteen seconds more."

Fifteen seconds later the gauge shows 287. It reaches 30 after 70 seconds.

{% include figure.html name="dexp-pot" caption="The pressure in the pot, and the friend's forecast: a straight line through the first two readings. The line reaches 30 millibars after 25 seconds. The curve needs 70." %}

The friend treated the pump as a machine that removes a fixed amount of air each second. It does something else. Each second it draws 1.5 litres out of the pot, whatever those litres hold. At the start they hold air at 1,000 millibars. Later the same 1.5 litres hold air at 100 millibars, a tenth as much air. The pump removes a fixed share of what is there: 1.5 litres of 30, a twentieth, each second.

Here is the record of the run. The third column is the pressure lost in the second that follows, and the fourth divides that loss by the pressure.

| time | pressure | lost | share |
| --- | --- | --- | --- |
| 0 s | 1,000 | 48.8 | 0.049 |
| 10 s | 607 | 29.6 | 0.049 |
| 20 s | 368 | 17.9 | 0.049 |
| 40 s | 135 | 6.6 | 0.049 |
| 70 s | 30.2 | 1.47 | 0.049 |

The share is the same in every row, as it should be. But it is 0.049 and not a twentieth, 0.050. The pump does take a twentieth of the pot each second. During that second the pressure is already falling, so the last of the 1.5 litres are thinner than the first. Only at one instant is the rate exactly a twentieth of the pressure:

$$p'(t) = -\frac{p(t)}{20}$$

That one line describes the whole run, and it is a statement about a derivative. At the start the pressure falls at 50 millibars a second. The friend's 39.3 was the average of the first ten seconds, and during them the rate had already sunk from 50 to 30. At the end, at 30 millibars, the rate is 1.5 millibars a second.

Two questions are in this pot, and they are the two halves of the lesson.

**Which function has a slope that is a fixed multiple of its own height?** Lesson 4.2 answered from a table: the exponentials, and among them $$e^x$$, whose slope is exactly its height. That was evidence. Lesson 8.5 has since proved the limit behind it. This lesson makes the rule, and with it the pressure in the pot is $$1{,}000\,e^{-t/20}$$ and nothing else.

**How long does the next millibar take?** The maker does not wait for a time. She waits for a pressure, and so she reads the same graph from the other axis: the time as a function of the pressure. At 1,000 millibars a millibar is gone in 0.02 seconds. At 30 it takes 0.67 seconds. At 1 millibar it would take 20 seconds at the rate of that moment, a thousand times as long as at the start, and really longer still, because the rate goes on sinking. The time that a millibar costs at the rate of the moment is 20 divided by the pressure. The function with such a slope, one over the place where you stand, is the logarithm.

The two facts are one fact seen from two sides, as the pot will show. Out of them come the things that three earlier lessons have had to promise: the derivative of $$2^x$$, the power rule for an exponent like $$\sqrt2$$, and a scale on which changes of any size add up exactly. The second half of the lesson is about that scale, because it is where most of the practical use lies. A growth rate in per cent is the slope of a logarithm, and a formula with many factors is best differentiated after the logarithm has turned it into a sum.

## Building the idea

### Step 1: A slope equal to the height

Take the difference quotient of $$e^x$$ at a place x. Lesson 4.2 did this once, for every base.

$$\frac{e^{x+h} - e^x}{h} = e^x \cdot \frac{e^h - 1}{h}$$

The law $$e^{x+h} = e^x \cdot e^h$$ has split the quotient into two factors. The first is the height of the curve at x, and it does not contain h. The second does not contain x: it is the difference quotient at the place 0, where the height is 1. So the slope at every place is the height times one fixed number, the slope at 0.

Lesson 4.2 watched that number close in on 1 in a table. Lesson 8.5 proved that $$\tfrac{e^h - 1}{h}$$ has the limit 1, starting from the definition of e as the limit of $$\left(1 + \tfrac1n\right)^n$$. With that, the limit of the quotient is $$e^x \cdot 1$$.

> $$\left(e^x\right)' = e^x$$

The exponential function is its own derivative. At every point of its graph, the slope is the height.

*Check with numbers, at x = 2.* The height is $$e^2 = 7.389056$$. A little to the right, $$e^{2.001} = 7.396449$$. The difference is 0.007393, and divided by 0.001 that is 7.393. The symmetric quotient of lesson 9.1, with the same step, gives 7.38906. ✓

Read the result in three ways.

**As a slope.** Where the curve is 1 high, at x = 0, it climbs with the slope 1. Where it is 7.39 high, it climbs with the slope 7.39. Far to the left, where it is almost on the axis, it is almost level.

**As a tangent line.** A tangent with the slope $$e^a$$ that starts at the height $$e^a$$ comes down to the axis after a run of exactly 1, because height divided by slope is 1. So the tangent at any point of the curve cuts the axis one unit to the left of that point. This is a test with a ruler, and it holds at every point.

{% include figure.html name="dexp-own" caption="Three tangents to the curve of e to the x. Each one meets the axis exactly one unit to the left of the point where it touches, because at every point the slope is equal to the height." %}

**As a factor for small changes.** Move the input by a small step h. The output becomes $$e^{x+h} = e^x \cdot e^h$$, and for a small h the factor $$e^h$$ is about 1 + h. So the output gains the share h of itself. A step of 0.01 in the exponent adds 1 per cent to the value, wherever on the curve you stand.

That third reading is the one to carry into practice. Whenever a quantity is written as e to something, a small change of that something is a relative change of the quantity. A language model is judged by a number called perplexity, which is e to the power of its loss. A loss that falls by 0.02 is a perplexity that falls by about 2 per cent, whether the perplexity was 20 or 200.

Two more things follow at once.

*The exponential is never used up.* Lesson 9.3 noted that every derivative of a polynomial has a lower degree, until nothing is left. Differentiate $$e^x$$ as often as you like, and it is still $$e^x$$.

*Multiples keep the property.* By the multiple rule, $$5e^x$$ has the derivative $$5e^x$$, and so has every $$C\,e^x$$. The section on where the formulas come from shows that there are no other functions with this property.

### Step 2: Every exponential, and what the constant means

**A constant in the exponent.** $$e^{kx}$$ is a chain: first kx, then e to the result. The outer link has the derivative e to the same thing, and the inner link has the rate k. By the chain rule:

> $$\left(e^{kx}\right)' = k\,e^{kx}$$

The rate is k times the value. A constant in front stays in front, so $$A\,e^{kx}$$ has the derivative $$k \cdot A\,e^{kx}$$, again k times the value.

*The pot.* Its pressure is $$p(t) = 1{,}000\,e^{-t/20}$$, with $$k = -\tfrac{1}{20}$$. The derivative is $$-\tfrac{1}{20} \cdot 1{,}000\,e^{-t/20}$$, which is $$-\tfrac{p}{20}$$. That is the line of the opening. At t = 10 it gives −30.3 millibars a second, and at t = 70 it gives −1.51.

**What k is.** k has a unit: one over the unit of x. For the pot it is $$-\tfrac{1}{20}$$ per second: the pot loses pressure at a rate of a twentieth of what it has, per second. Its reciprocal is a time, 20 seconds, the time constant τ of lesson 4.2. The tangent shows what that time means. At any moment the curve has the height p and falls with the slope $$\tfrac{p}{20}$$. A line that keeps this slope reaches zero after a run of p divided by $$\tfrac{p}{20}$$, which is 20 seconds, whatever p was.

> The tangent to an exponential decay, drawn at any moment, reaches zero one time constant later.

{% include figure.html name="dexp-tau" caption="The pressure in the pot, with tangents at 0, 20 and 40 seconds. Each tangent reaches zero 20 seconds after the moment at which it touches. That run is the time constant, and it can be read off any part of the record." %}

Lesson 4.2 used this at the start of a discharge. It works at any point of a record, so one piece of a curve and a ruler are enough to find τ. In words: at every moment the pump is 20 seconds away from emptying the pot, if it could keep its present rate. It never keeps it.

**Constant per second, factor per second.** The table of the opening showed a loss of 4.9 per cent in each full second, 4.88 to be exact, where the pump's share is 5. Now the two numbers can be told apart. The factor for one second is $$e^{-0.05} = 0.9512$$. The rate constant, 5 per cent per second, belongs to an instant. The other way round, a gauge that lost exactly 5 per cent in each full second would have the constant $$\ln 0.95 = -0.0513$$. For small rates the two numbers are close, and Step 8 will say why.

**Any base.** $$b^x$$ is an exponential in disguise. Lesson 4.3 wrote b as $$e^{\ln b}$$, so that $$b^x = e^{x \ln b}$$. That is $$e^{kx}$$ with k = ln b.

> $$\left(b^x\right)' = \ln b \cdot b^x$$

| base b | ½ | 2 | e | 3 | 10 |
| --- | --- | --- | --- | --- | --- |
| ln b | −0.693 | 0.693 | 1 | 1.099 | 2.303 |

Lesson 4.2 found 0.693 and 1.099 for the bases 2 and 3 in a table and said that every base carries its own "awkward constant". The constants were ln 2 and ln 3. Three debts are paid with this line.

- Lesson 8.2 found that $$\tfrac{2^h - 1}{h}$$ goes to 0.693. That is the slope of $$2^x$$ at 0, which is $$\ln 2 \cdot 2^0$$.
- Lesson 9.3 could not differentiate $$3^x$$ and measured its slope at 1 as about 3.30. It is $$\ln 3 \cdot 3 = 3.296$$.
- A quantity that halves once in every unit of time is $$\left(\tfrac12\right)^t$$. Its rate is −0.693 times its value. If it halves in every T units, the rate is $$-\tfrac{0.693}{T}$$ times the value. Every formula that turns a half-life into a rate carries the number 0.693, and this is where it comes from.

**A function in the exponent.** For $$e^{g(x)}$$ the chain rule gives

> $$\left(e^{g(x)}\right)' = g'(x) \cdot e^{g(x)}$$

The exponential comes back unchanged, and the rate of the exponent steps out in front.

- $$e^{3x + 1}$$ has the derivative $$3e^{3x + 1}$$.
- $$e^{-x^2/2}$$ has the derivative $$-x\,e^{-x^2/2}$$.
- $$e^{\sqrt{x}}$$ has the derivative $$\tfrac{1}{2\sqrt{x}}\,e^{\sqrt{x}}$$.
- $$2^{x^2}$$ is $$e^{x^2 \ln 2}$$ and has the derivative $$2x \ln 2 \cdot 2^{x^2}$$.

Divide any of these derivatives by the function, and what is left is $$g'(x)$$. In the language of lesson 9.4: the relative rate of e to something is the slope of that something. Step 4 turns this sentence round and makes a tool of it.

<div class="callout callout-warning" markdown="1">
**Where is the x?** In $$x^5$$ the base moves and the exponent is fixed: the power rule, $$5x^4$$. In $$5^x$$ the exponent moves and the base is fixed: this step, $$\ln 5 \cdot 5^x$$. The two rules give different answers, and each is nonsense on the other's ground. $$x \cdot 5^{x-1}$$ is not the derivative of $$5^x$$: at x = 0 it gives 0, for a curve that is plainly rising there.
</div>

### Step 3: The slope of the logarithm

Go back to the pot and read it from the other axis. Solving $$p = 1{,}000\,e^{-t/20}$$ for the time gives

$$t = 20 \ln\frac{1{,}000}{p} = 20 \ln 1{,}000 - 20 \ln p$$

The maker's question was how the time changes with the pressure, which is the derivative of this function. The pot answers it without any new rule. In one second the pressure falls by $$\tfrac{p}{20}$$ millibars. So one millibar takes $$\tfrac{20}{p}$$ seconds. The two rates are reciprocals of each other, each taken at the same state of the pot. Problem 11 of lesson 9.5 found this for every pair of functions that undo each other.

If the time $$20 \ln 1{,}000 - 20 \ln p$$ changes at the rate $$-\tfrac{20}{p}$$, then ln p must change at the rate $$\tfrac1p$$. The same argument works without a pot. Write y = ln x. By the definition of the logarithm that means $$e^y = x$$. Differentiate both sides by x, the left side with the chain rule:

$$e^y \cdot y' = 1 \qquad\text{so}\qquad y' = \frac{1}{e^y} = \frac1x$$

> $$\left(\ln x\right)' = \frac1x \qquad \text{for } x > 0$$

This argument takes for granted that the logarithm has a derivative at all. The section on where the formulas come from proves it straight from a limit of lesson 8.5.

**The picture.** The graph of ln x is the mirror image of the graph of $$e^x$$ in the line y = x, as for every pair of inverse functions (lesson 3.5). The mirror swaps rise and run, so a slope m becomes the slope $$\tfrac1m$$. The point $$(a,\, e^a)$$ of the exponential, where the slope is $$e^a$$, becomes the point $$(e^a,\, a)$$ of the logarithm, where the slope is $$\tfrac{1}{e^a}$$: one over the place.

{% include figure.html name="dexp-mirror" caption="The exponential curve and the logarithm are mirror images in the dashed line. The tangent at the point (ln 2, 2) of the exponential has the slope 2. Its mirror image touches the logarithm at (2, ln 2) and has the slope one half." %}

| x | ½ | 1 | 2 | 4 | 10 |
| --- | --- | --- | --- | --- | --- |
| slope of ln x | 2 | 1 | ½ | ¼ | 0.1 |

*Check at x = 4.* ln 4.001 − ln 4 is ln 1.00025, which is 0.00024997. Divided by the step 0.001: 0.24997. ✓

{% include viz.html type="function-plot" family="expo" caption="Choose the constant k and a place. The solid curve is e to the power kx, with its tangent. The tangent always meets the axis 1 ÷ k to the side. The dashed curve is the mirror image, a logarithm, and the slope of its tangent is one over the slope of the first. Try a negative k as well, and then k = 0." %}

Four readings of this small formula do most of the work in practice.

**The slope is positive everywhere and never 0.** The logarithm climbs for ever, more and more slowly. At x = 1,000 it gains a thousandth for each step of 1. Lesson 8.4 said of this curve that flat is not settled: a slope that goes to 0 does not make a ceiling.

**The logarithm counts in per cent.** A small step Δx changes ln x by about $$\tfrac{\Delta x}{x}$$, the step as a share of the place. Raise x by 1 per cent, and ln x goes up by 0.01, whether x was 2 or 2 million. (Exactly, by ln 1.01 = 0.00995.) Lesson 4.7 said that equal distances on a log scale are equal factors. The derivative says the same of small steps: on a log scale a small step is a relative change.

**Another base costs a constant.** By the change of base of lesson 4.4, $$\log_b x = \tfrac{\ln x}{\ln b}$$, so

$$\left(\log_b x\right)' = \frac{1}{x \ln b}$$

For base 10 the constant is $$\tfrac{1}{\ln 10} = 0.4343$$, and for base 2 it is 1.4427. A sound level in decibels is $$10 \log_{10}$$ of a power, so its slope is $$\tfrac{4.343}{P}$$: one per cent more power is 0.043 decibels more. A binary search in n records takes about $$\log_2 n$$ steps, and the slope $$\tfrac{1.4427}{n}$$ says that a thousand more records in a table of a million cost 0.0014 steps.

**A factor inside costs nothing.** ln(7x) is a chain, and the chain rule gives $$\tfrac{1}{7x} \cdot 7 = \tfrac1x$$. The 7 has gone. It had to go: ln(7x) = ln 7 + ln x, and ln 7 is a constant. A change of unit shifts a logarithm up or down and leaves every slope as it was. The same holds for the pot: $$20 \ln\tfrac{1{,}000}{p}$$ has the slope $$-\tfrac{20}{p}$$, and the 1,000 is not in it.

| pressure | 1,000 | 100 | 30 | 1 |
| --- | --- | --- | --- | --- |
| seconds for a millibar, at the rate of the moment | 0.02 | 0.2 | 0.67 | 20 |

The last column is why nobody pumps a pot like this one down to 1 millibar for a casting. From 1,000 to 30 takes 70 seconds. From 30 to 1 takes 68 more, for 29 millibars.

*Negative numbers.* ln x exists only for positive x. For a negative x the function ln(−x) exists, and the chain rule gives $$\tfrac{1}{-x} \cdot (-1) = \tfrac1x$$ again. So $$\ln \lvert x \rvert$$ has the derivative $$\tfrac1x$$ on both sides of 0, a fact that Stage 10 will need.

### Step 4: The slope of a logarithm is a growth rate

Put a function inside the logarithm. The chain rule gives

> $$\left(\ln f(x)\right)' = \frac{f'(x)}{f(x)}$$

The right side has a name already. Lesson 9.4 called it the relative rate: the rate of f as a share of the present value of f. So here is a second way to get it, and often the quicker one.

> To find how fast something grows in per cent, differentiate its logarithm.

Try it on three functions.

- $$f = e^{kx}$$. Then ln f = kx, with the slope k. An exponential grows at a constant relative rate, and its logarithm is a straight line. That is why lesson 4.7 could recognise an exponential on a log chart with a ruler.
- $$f = x^3$$. Then ln f = 3 ln x, with the slope $$\tfrac3x$$. A power law grows ever faster in absolute terms and ever slower in relative terms.
- $$f = x\,e^{-x}$$. Then ln f = ln x − x, with the slope $$\tfrac1x - 1$$. It is positive up to x = 1 and negative after: the function rises to x = 1 and falls from there.

**From a record, without a formula.** A grower of giant pumpkins measures one fruit every ten days and turns the tape readings into weights.

| day | weight | gain | change of ln |
| --- | --- | --- | --- |
| 20 | 25.3 kg | | |
| 30 | 79.8 kg | 54.5 | 1.149 |
| 40 | 209.2 kg | 129.4 | 0.964 |
| 50 | 390.8 kg | 181.6 | 0.625 |
| 60 | 520.2 kg | 129.4 | 0.286 |
| 70 | 574.7 kg | 54.5 | 0.100 |

The third column is the gain in kilograms over the ten days before. The fourth is the change of the logarithm of the weight over the same days, which is the logarithm of the ratio: $$\ln\tfrac{79.8}{25.3} = 1.149$$.

Is the pumpkin speeding up or slowing down around day 40? The gain says it is speeding up: 54.5 kilograms, then 129.4, then 181.6. The logarithm says it has been slowing down from the first reading: 1.149, then 0.964, then 0.625. Both are right. The gain is the slope of the weight, and it rises until about day 45. The change of ln is the slope of the logarithm of the weight, the relative rate, and it only falls: 11.5 per cent a day at first, then 9.6, then 6.25, 2.9, and 1.0 at the end.

{% include figure.html name="dexp-pumpkin" caption="The same pumpkin twice. On the left its weight, which is steepest near day 45. On the right the logarithm of its weight, which is steepest at the start and flattens all the way. The slope on the left is a gain in kilograms a day. The slope on the right is a growth rate in per cent a day." %}

Which of the two matters depends on who asks. The grower who has to build a crate asks for kilograms a day. A breeder who compares this fruit with a smaller one asks for per cent a day. The last step of lesson 9.2 asked you to say which curve you mean. Here there are two curves again, the weight and its logarithm, and a sentence like "growth is slowing" is about the second.

One detail of the table is worth a look. From day 20 to day 30 the weight rose by 215 per cent. That is not 21.5 per cent a day. The logarithm rose by 1.149 in ten days, so its average slope was 0.115 a day, and that is the growth rate, averaged over the ten days: 11.5 per cent a day, in the sense of a rate at an instant. A change of a logarithm divided by the time is an average growth rate that is exactly right, for a step of any size. Counted from each day to the next, the same growth is $$e^{0.115} - 1$$, which is 12.2 per cent. Both figures are honest. The 21.5 is neither of them.

**A scale on which changes add.** Lesson 9.4 found that the relative rates of two factors add for a product and subtract for a quotient, and it had to warn that this holds for small changes only. With the logarithm both the rule and the cure for its weakness take one line. Because ln(u · v) = ln u + ln v, the derivative of the left side is the sum of the derivatives on the right:

$$\frac{(uv)'}{uv} = \frac{u'}{u} + \frac{v'}{v}$$

In the same way $$\ln\tfrac{u}{v} = \ln u - \ln v$$ gives the difference, and $$\ln u^n = n \ln u$$ gives n times the relative rate of u, the per cent rule of lesson 9.3.

For changes that are not small, measure a change by the change of the logarithm, $$\ln\tfrac{\text{new}}{\text{old}}$$. These numbers add and subtract exactly, because logarithms turn factors into sums. Example 3 of lesson 9.4 had wages that rose by 80 per cent while prices rose by 60, and subtracting the per cents gave 20 where the truth was 12.5. On the log scale:

$$\begin{aligned} \ln 1.8 - \ln 1.6 &= 0.5878 - 0.4700 \\[4pt] &= 0.1178 \\[4pt] &= \ln 1.125 \end{aligned}$$

The answer is exact. And a rise of 25 per cent followed by a fall of 20 per cent is 0.2231 − 0.2231 = 0, as it should be, since 1.25 · 0.8 = 1. Economists call a hundred times such a number "log points". For small changes a log point and a per cent are the same thing: ln 1.03 = 0.0296. For large ones they part: a rise of 80 per cent is 58.8 log points.

**The slope on log-log paper.** Lesson 4.6 showed that a power law is a straight line between ln x and ln y, with the exponent as its slope, and lesson 4.7 drew it on paper with two log scales. Now any curve can be put on that paper. Its slope there is the rate of ln y against ln x. Both logarithms move with x, the first at the rate $$\tfrac{y'}{y}$$ and the second at the rate $$\tfrac1x$$, and the rate of one against the other is the quotient of the two:

$$\frac{d(\ln y)}{d(\ln x)} = \frac{x\,y'}{y}$$

That is the elasticity of lesson 9.5: the per cent by which y changes when x changes by 1 per cent. For $$y = c\,x^p$$ it is p at every place. For other functions it changes from place to place, and it says which power law the function looks like there. Take $$y = x^2(1 + x)$$. Then ln y = 2 ln x + ln(1 + x), and

$$\frac{x\,y'}{y} = x\left(\frac2x + \frac{1}{1 + x}\right) = 2 + \frac{x}{1 + x}$$

For small x that is close to 2, and for large x it is close to 3. The function behaves like x² where the bracket is nearly 1 and like x³ where the bracket is nearly x, and on log-log paper its slope slides from 2 to 3.

### Step 5: The power rule for every exponent, and x in both places

Four lessons have used the rule $$\left(x^a\right)' = a\,x^{a-1}$$ on trust for some of its exponents. Lessons 8.3 and 9.1 met the pattern, lesson 9.3 made a rule of it and proved it for whole numbers and for roots, and lesson 9.5 for every fraction. An exponent like $$\sqrt2$$ is no fraction, and the first question is what $$x^{\sqrt2}$$ means at all. Lesson 4.1 said it: the powers with the exponents 1.4, 1.41, 1.414 and so on close in on one number. Lesson 4.4 gave a handier form of the same number. For a positive x,

$$x^a = e^{a \ln x}$$

That is a chain, and by now both of its links can be differentiated. The outer link gives e to the same thing back. The inner link, a ln x, has the rate $$\tfrac{a}{x}$$.

$$\left(x^a\right)' = e^{a \ln x} \cdot \frac{a}{x} = x^a \cdot \frac{a}{x} = a\,x^{a-1}$$

One line, and it does not ask whether a is whole, a fraction or neither. The power rule holds for every real exponent, at every positive x.

*Check with $$x^{\sqrt2}$$ at x = 4.* The rule gives $$\sqrt2 \cdot 4^{\sqrt2 - 1} = 1.41421 \cdot 1.77575 = 2.5113$$. From the values $$4^{\sqrt2} = 7.102993$$ and $$4.001^{\sqrt2} = 7.105505$$ the quotient is 2.512. ✓

The middle of that line is worth a second look: $$x^a \cdot \tfrac{a}{x}$$. The relative rate of $$x^a$$ is $$\tfrac{a}{x}$$, which is a times the relative rate of x itself. This is the per cent rule of lesson 9.3, a per cent for each per cent, and Step 4 has shown where it comes from: the logarithm turns the power into the multiple a ln x.

Lesson 8.6 used the rule for small changes, $$(1 + h)^a \approx 1 + a\,h$$, and said that Stage 9 would prove it for every a. The right side is the tangent line of $$x^a$$ at the place 1, where the height is 1 and the slope is a. How large the error of such a line can get is the subject of lesson 9.9.

**Four kinds of power.** Before you differentiate anything with an exponent, ask which part moves.

| moves | example | derivative |
| --- | --- | --- |
| the base | $$x^3$$ | $$3x^2$$ |
| the exponent | $$3^x$$ | $$\ln 3 \cdot 3^x$$ |
| neither | $$3^3$$ | 0 |
| both | $$x^x$$ | see below |

The third row looks too easy to be worth a line. It is the one that goes wrong under pressure: $$e^3$$, ln 5 and $$\pi^2$$ are numbers, and their derivative is 0.

**Both move.** For $$x^x$$ neither rule fits, and both wrong answers are tempting. Write it as e to something, as before: $$x^x = e^{x \ln x}$$. The exponent x ln x is a product, with the rate $$1 \cdot \ln x + x \cdot \tfrac1x = \ln x + 1$$.

$$\left(x^x\right)' = x^x\left(\ln x + 1\right)$$

*Check at x = 2.* The formula gives 4 · 1.69315 = 6.7726. The symmetric quotient with the step 0.001 gives 6.7726 as well. ✓

Look at the two parts of the answer. The part $$x^x \cdot 1$$ is what the power rule gives if the exponent is held still: $$x \cdot x^{x-1}$$. The part $$x^x \ln x$$ is what the rule for $$b^x$$ gives if the base is held still. The true derivative is the sum of the two. The product rule had the same shape, one factor moving while the other waits, and Stage 13 will make a general rule of it. For now there is no need to remember any of this. Every power with a moving exponent is e to the power of (exponent times ln of the base), and from there the chain rule does the work:

$$u^v = e^{v \ln u}$$

*Where is $$x^x$$ level?* Where ln x + 1 = 0, at $$x = \tfrac1e = 0.368$$. Lesson 8.2 found in a table that $$x^x$$ goes to 1 as x goes to 0 from the right, and at x = 1 it is 1 again. In between it dips, and the lowest point is at $$\tfrac1e$$, where the value is 0.692.

{% include figure.html name="dexp-xx" caption="The curve of x to the power x. It starts near 1, dips to 0.692 at x = 0.368, which is 1 ÷ e, passes through 1 at x = 1 and then climbs faster than any exponential with a fixed base." %}

### Step 6: Take the logarithm first

Some formulas are products and quotients of many factors, each with its own exponent. The quotient rule, the product rule and the chain rule can handle them, at the price of half a page. Step 4 offers a shorter way: differentiate the logarithm of the formula, which is a sum, and multiply by the formula at the end. The method is called **logarithmic differentiation**.

Take

$$y = \frac{x^3 \sqrt{x + 1}}{(2x - 1)^2}$$

*First the logarithm.* The laws of lesson 4.4 turn the product into a sum and the exponents into factors.

$$\ln y = 3 \ln x + \tfrac12 \ln(x + 1) - 2 \ln(2x - 1)$$

*Then the derivative, term by term.* The left side becomes $$\tfrac{y'}{y}$$, by Step 4.

$$\frac{y'}{y} = \frac3x + \frac{1}{2(x + 1)} - \frac{4}{2x - 1}$$

*Then multiply by y.* At x = 3 the right side is 1 + 0.125 − 0.8 = 0.325, and y is $$\tfrac{27 \cdot 2}{25} = 2.16$$. So $$y'(3) = 2.16 \cdot 0.325 = 0.702$$.

*Check.* y(3.001) = 2.160702, and the quotient is 0.702. ✓

Often the middle line is the answer that was wanted, and the last step is not needed. It says that at x = 3 the quantity grows by 32.5 per cent of itself for each unit of x, and it shows what each factor adds to that: the cube 100 per cent, the root 12.5, and the bottom takes away 80.

**Read it off the exponents.** Look at how each term arose: the exponent of a factor, times the relative rate of that factor. For a formula that is a product of powers there is nothing more to it.

> If $$y = m \cdot A^a \cdot B^b \cdot C^c$$ with a fixed number m, then the relative rate of y is a times the relative rate of A, plus b times that of B, plus c times that of C.

Engineers use this line daily, and without writing a logarithm. A river engineer estimates the flow in a channel that is much wider than it is deep with Manning's formula,

$$Q = \frac{1}{n} \cdot b \cdot h^{5/3} \cdot S^{1/2}$$

where b is the width and h the depth in metres, S is the slope of the bed, and n is a number for the roughness of the bed. For a channel 20 metres wide and 0.8 metres deep with S = 0.0009 and n = 0.025 the flow is $$40 \cdot 20 \cdot 0.6894 \cdot 0.03 = 16.5$$ cubic metres a second. The exponents are 1 for the width, $$\tfrac53$$ for the depth, $$\tfrac12$$ for the slope and −1 for the roughness.

- *Rain.* The depth rises by 2 per cent an hour, and nothing else changes. The flow rises by $$\tfrac53 \cdot 2 = 3.3$$ per cent an hour, which is 0.55 cubic metres a second in each hour.
- *Summer.* Weeds grow, and the roughness rises by 1.5 per cent a week. At the same depth the flow would fall by 1.5 per cent a week. If the same water has to pass, the depth must rise until the two terms cancel: $$\tfrac53$$ times the relative rate of h equals 1.5 per cent, so the depth rises by 0.9 per cent a week, about 7 millimetres.

**Where the method stops.** Three things can go wrong.

*A sum.* The logarithm splits products, and it does not split sums: ln(u + v) is not ln u + ln v. For $$x^2 + e^x$$ the method brings nothing, and the sum rule is the right tool.

*A negative value.* ln y does not exist where y is negative. Use $$\ln \lvert y \rvert$$ instead. By Step 3 its derivative is $$\tfrac{y'}{y}$$ as well, so every line of the method stays as it is. The same goes for a single factor. For x between 0 and ½ the y of the example is positive, but 2x − 1 is negative and ln(2x − 1) does not exist. With $$\ln \lvert 2x - 1 \rvert$$ in its place the result holds there too.

*A zero.* Where y = 0, the quotient $$\tfrac{y'}{y}$$ does not exist, even when $$y'$$ does. The formula above has y = 0 at x = 0, and $$\tfrac3x$$ cannot be evaluated there. The derivative at such a place has to come from the ordinary rules or from the definition.

**The same trick finds the best place.** A positive quantity y and its logarithm rise together and fall together, because the logarithm is a rising function. So they have their highest points at the same place, and $$\tfrac{y'}{y}$$ is 0 exactly where $$y'$$ is 0. To find where $$x^n e^{-x}$$ is largest, write ln y = n ln x − x and set its slope to 0: $$\tfrac{n}{x} - 1 = 0$$, so x = n. Statistics rests on this: a likelihood is a product of many small probabilities, and everyone maximises its logarithm. Example 2 does it once in full.

### Step 7: Five shapes that papers build from e

A handful of functions made from $$e^x$$ fill the pages of physics, statistics and machine learning. Each of them has a derivative that is worth knowing by sight, and each can be rebuilt in two lines.

**1. Decay towards a level.** $$y = L + (y_0 - L)\,e^{-t/\tau}$$ starts at $$y_0$$ and approaches the level L. Its derivative is

$$y' = -\frac{1}{\tau}\,(y_0 - L)\,e^{-t/\tau} = -\frac{y - L}{\tau}$$

The rate is proportional to the distance from the level, and not to the quantity itself. A cup of tea cools towards the temperature of the room, a capacitor charges towards the voltage of its supply, and neither is an exponential until the level has been subtracted. The tangent at any moment points at the level, one time constant ahead. Example 3 shows what happens when the level is forgotten.

**2. The bell.** $$y = e^{-x^2/2}$$ has the derivative $$-x\,e^{-x^2/2}$$, which is −x times y. It is level at x = 0, the top. Its relative rate is −x, so the further out you are, the larger the share that the next step removes. A plain decay loses the same share everywhere, and this is why the tails of the bell die faster than any exponential.

**3. The pulse.** $$y = x\,e^{-x}$$ starts at 0, rises, and dies away. By the product rule

$$y' = e^{-x} - x\,e^{-x} = (1 - x)\,e^{-x}$$

The top is at x = 1 with the height $$\tfrac1e = 0.368$$. With a time constant, $$t\,e^{-t/\tau}$$ has its top at t = τ. Step 6 found that $$x^n e^{-x}$$ has its top at x = n. Lesson 8.3 met this shape as the amount of a drug in the body when it is absorbed and removed at the same rate k, namely $$D\,k\,t\,e^{-kt}$$. Its top is at $$t = \tfrac1k$$, five hours after the dose for the k = 0.2 per hour of that problem.

{% include figure.html name="dexp-shapes" caption="The bell and the pulse, each with its derivative drawn dashed in the same picture. The bell is level at 0 and steepest near 1 on either side. The pulse is level at 1, where the dashed curve crosses zero." %}

**4. The sigmoid.** The function

$$\sigma(x) = \frac{1}{1 + e^{-x}}$$

turns any number into a number between 0 and 1. Problem 7 of lesson 4.5 used it to turn a score into a probability. By the reciprocal rule of lesson 9.4, with the bottom $$1 + e^{-x}$$ and its rate $$-e^{-x}$$:

$$\sigma'(x) = \frac{e^{-x}}{\left(1 + e^{-x}\right)^2} = \frac{1}{1 + e^{-x}} \cdot \frac{e^{-x}}{1 + e^{-x}}$$

The first factor is σ. The second is 1 − σ, because $$1 - \tfrac{1}{1 + e^{-x}} = \tfrac{e^{-x}}{1 + e^{-x}}$$.

> $$\sigma' = \sigma\,(1 - \sigma)$$

The slope is the value times the room that is left. It needs no exponential once the value is known: where σ is 0.9, the slope is 0.09. Two numbers that add up to 1 have the largest product when both are ½, so the slope is never more than ¼, and it is ¼ only at x = 0. That is the bound "1/4" for the sigmoid that the paper of lesson 9.5 quoted. Far from 0 the curve is flat: the slope is 0.018 at x = 4 and 0.0025 at x = 6. A unit that works out there passes almost nothing on, in the words of lesson 9.5.

The same curve, stretched, is the usual model of growth that runs out of room. The pumpkin of Step 4 was made with it:

$$\begin{aligned} &W(t) = 600\,\sigma\!\left(\frac{t - 45}{8}\right) \\[4pt] &\text{and so}\quad W' = \frac18\,W\left(1 - \frac{W}{600}\right) \end{aligned}$$

Divide by W, and the relative rate is $$\tfrac18\left(1 - \tfrac{W}{600}\right)$$. A small fruit grows at 12.5 per cent a day. The rate falls in step with the room that is left, and at 600 kilograms it is 0. The gain in kilograms is largest where W is half of 600, on day 45, and it is $$\tfrac{600}{4 \cdot 8} = 18.75$$ kilograms a day there. The table of Step 4 had all of this in it.

**5. The softplus.** $$y = \ln\left(1 + e^x\right)$$ is a chain: the logarithm of a bracket whose rate is $$e^x$$.

$$y' = \frac{e^x}{1 + e^x} = \frac{1}{1 + e^{-x}} = \sigma(x)$$

The sigmoid is the slope of the softplus. Far to the left the softplus is almost 0 and level, far to the right it is almost x and climbs with the slope 1, and around 0 it bends from one to the other. It is a smooth copy of the function max(0, x), which a problem of lesson 9.2 differentiated, corner and all.

{% include figure.html name="dexp-sigmoid" caption="On the left the sigmoid and its slope, which is the value times the room left and never more than a quarter. On the right the softplus, a smooth bend from level to the slope 1. The slope of the softplus is the sigmoid." %}

With this, one more debt can be paid. Example 3 of lesson 8.9 trained a classifier with a single weight w. Its loss was $$L(w) = \ln\left(1 + e^{-w}\right)$$, and the lesson took the training step $$w \leftarrow w + \tfrac{1}{1 + e^{w}}$$ on trust. The loss is a softplus of −w. Its derivative is the sigmoid at −w, times the rate −1 of the inside:

$$L'(w) = -\frac{1}{1 + e^{w}}$$

A training step moves the weight against the slope of the loss, $$w \leftarrow w - L'(w)$$, and that is the rule of lesson 8.9. The formula also shows why that training never came to an end: the slope gets small, and it is never 0.

### Step 8: Where these rules stop

**The ground under the functions.** ln x exists for positive x only, and its slope $$\tfrac1x$$ grows without bound as x comes down to 0. $$b^x$$ needs a positive base. $$x^a$$ with an arbitrary exponent needs a positive x. For a negative x it is defined only for special exponents, such as whole numbers and fractions with an odd bottom, and the proof above does not reach them. For whole exponents the proof of lesson 9.3 covers negative x. For a fraction with an odd bottom, as in $$\sqrt[3]{x}$$, the curve on the left of 0 is the curve on the right turned or mirrored, so its slopes are known as well, and the power rule holds there too.

**A logarithm of something that can reach 0.** The rate of ln f is $$\tfrac{f'}{f}$$, and it explodes where f comes near 0. A loss of the form −ln p, with p the probability that a model gives to the right answer, has the slope $$-\tfrac1p$$: −10 at p = 0.1 and −1,000,000 at one in a million. That is wanted, because a confident mistake should be corrected hard. It is also a source of trouble, because a program that reaches p = 0 has to take the logarithm of 0. The section on a paper below turns on exactly this slope.

**"Exponential" is a claim that can be tested.** In daily speech the word means "fast". Here it means one thing: the relative rate is constant. There are three equivalent tests. The logarithm of the record is a straight line. The share lost or gained in equal times is the same. The tangent, drawn anywhere, runs the same distance to the axis. Three kinds of curve pass for exponentials at a glance and fail these tests: a power law, whose relative rate falls like $$\tfrac1x$$; a growth that runs out of room, which looks exponential while it is small; and a decay towards a level that is not 0.

**A forecast is as good as its k.** Differentiate $$e^{kt}$$ by k instead of t, with t held still. The rate is $$t\,e^{kt}$$, which is t times the value. So an error of Δk in the rate constant is a relative error of about t · Δk in the forecast, and it grows with the distance. A growth rate that is known to within 0.01 a day gives a forecast that is uncertain by about 10 per cent after 10 days and by 35 per cent after 30. (For 30 days the rule t · Δk says 30 per cent. The exact factor is $$e^{0.3} = 1.35$$, because a change of that size is no longer small.) This is the reason why long forecasts of anything exponential deserve little trust, however good the data at the start.

**The shortcut for small rates.** The tangent of ln x at 1 is the line x − 1, so ln(1 + r) is about r. Step 2 leaned on this when it called 5 per cent per second and a factor of 0.95 per second nearly the same thing. The shortcut is good for small r and bad for large: ln 1.05 = 0.0488, but ln 1.5 = 0.405, and a doubling is 0.693 and not 1.

**Which logarithm?** In mathematics and in most of machine learning "log" means ln. In engineering it often means $$\log_{10}$$, and in information theory $$\log_2$$. The derivatives differ by the constants of Step 3, 0.4343 and 1.4427. A formula from a paper differentiates correctly only after you know which logarithm its author wrote.

**On a machine.** $$e^x$$ overflows the usual number format for x above 709, long before the mathematics has any difficulty. A program that needs ln(1 + $$e^x$$) for x = 800 must not compute $$e^{800}$$. It uses the identity $$\ln\left(1 + e^x\right) = x + \ln\left(1 + e^{-x}\right)$$, whose right side is harmless. The programs of lessons 4.4 and 8.4 guarded against the same danger.

## Where the formula comes from

**The exponential.** The whole proof is the line of Step 1 and one limit.

$$\frac{e^{x+h} - e^x}{h} = e^x \cdot \frac{e^h - 1}{h} \;\longrightarrow\; e^x \cdot 1$$

The limit of the second factor is the work, and lesson 8.5 did it. That lesson built a cage for the logarithm out of the two sequences that close in on e, got from it that $$\tfrac{\ln(1 + u)}{u}$$ goes to 1 as u goes to 0, and renamed $$u = e^h - 1$$ to reach $$\tfrac{e^h - 1}{h} \to 1$$. Nothing in it used a derivative, so nothing here runs in a circle.

For another base the same split gives $$b^x$$ times the limit of $$\tfrac{b^h - 1}{h}$$. Write $$b^h$$ as $$e^{h \ln b}$$ and the step h ln b as u: the quotient is ln b times $$\tfrac{e^u - 1}{u}$$, and its limit is ln b. So e is the one base for which the constant is 1. That is a second way to say what the number e is.

**The logarithm, straight from a limit.** Step 3 assumed that ln x has a derivative. Here is the proof. For a positive x and a small step h,

$$\begin{aligned} &\frac{\ln(x + h) - \ln x}{h} = \frac1h \ln\!\left(1 + \frac{h}{x}\right) \\[4pt] &\quad = \frac1x \cdot \frac{\ln(1 + u)}{u} \\[4pt] &\text{with } u = \frac{h}{x} \end{aligned}$$

The first step uses the law for the logarithm of a quotient. The second multiplies and divides by x. As h goes to 0, so does u, and the last fraction goes to 1 by lesson 8.5. The limit is $$\tfrac1x$$.

The inequality $$e^u \ge 1 + u$$ of lesson 8.6 says a little more, and it says it without a limit. For u above −1, take the logarithm of both sides, and it reads ln(1 + u) ≤ u. Put $$-\tfrac{u}{1 + u}$$ in the place of u, and the same inequality turns into $$\ln(1 + u) \ge \tfrac{u}{1 + u}$$. With $$u = \tfrac{h}{x}$$ and a positive step h, the two together are

$$\frac{h}{x + h} \le \ln(x + h) - \ln x \le \frac{h}{x}$$

Divide by h. The average slope of the logarithm between x and x + h lies between $$\tfrac{1}{x + h}$$ and $$\tfrac1x$$, which are its slopes at the two ends. For x = 1 and h = 0.1 this reads 0.0909 < ln 1.1 < 0.1, and ln 1.1 is 0.0953.

**Either one gives the other.** If g undoes f, then g(f(x)) = x, and the chain rule gives $$g'(f(x)) \cdot f'(x) = 1$$. That was Problem 11 of lesson 9.5. With $$f = e^x$$ and g = ln it reads $$\ln'(e^x) \cdot e^x = 1$$, so the slope of the logarithm at the place $$e^x$$ is one over that place. Run the other way round, it gets the derivative of $$e^x$$ from that of ln x. The two proofs above did not need this, and it is a good check that they agree.

**Only the exponentials.** Step 1 claimed that no other function is a constant multiple of its own derivative. Suppose a function y has $$y' = k\,y$$ at every place of an interval. Look at the product $$q = y \cdot e^{-kx}$$, and differentiate it with the product rule and the chain rule.

$$q' = y' \cdot e^{-kx} + y \cdot (-k)\,e^{-kx} = \left(y' - k\,y\right) e^{-kx} = 0$$

A function whose derivative is 0 everywhere on an interval is a constant. That is one of the two sentences that lesson 9.2 left owing, and lesson 9.14 will prove it. With it, q is a constant C, and $$y = C\,e^{kx}$$.

This is why the model for the pot was not a guess. Once you know that the pressure falls at a twentieth of itself per second, the function is fixed: $$C\,e^{-t/20}$$, with C the pressure at the start. Whenever a quantity changes at a rate proportional to itself, it is an exponential, whether it is air in a pot, atoms that decay or money at interest. And whenever the rate is proportional to the distance from a level L, the distance y − L is an exponential, by the same argument.

**The powers.** For a positive x and any real a, Step 5 wrote $$x^a = e^{a \ln x}$$ and used the chain rule. Each link has been proved differentiable above, so the proof is complete. Nothing in it distinguishes the exponent $$\sqrt2$$ from the exponent 2.

**Rebuild, do not memorise.**

- *$$e^x$$.* Split the difference quotient with $$e^{x+h} = e^x \cdot e^h$$. What is left over is the slope at 0, and e is the base for which that slope is 1.
- *Anything with a moving exponent.* Write it as e to something. $$b^x = e^{x \ln b}$$, $$x^a = e^{a \ln x}$$, $$x^x = e^{x \ln x}$$. Then the exponential comes back unchanged and the rate of the exponent steps out in front.
- *ln x.* Write $$e^y = x$$ and differentiate both sides. Or think of the pot: seconds for each millibar are one over millibars for each second.
- *The logarithm of anything.* Its rate is the relative rate of the inside, $$\tfrac{f'}{f}$$. The logarithm of a product is a sum, so relative rates add.
- *The sigmoid.* Reciprocal rule, then find σ and 1 − σ in the result.

## Worked by hand

### Example 1: The tablet again, with real exponentials

Lesson 9.2 followed a tablet through the body with the level $$\tfrac{20t}{t^2 + 4}$$ and admitted at the end that this fraction fades too slowly: real levels fall off like exponentials. The standard model has two rates. The drug passes from the gut into the blood at the rate constant 1.2 per hour, and the body removes it from the blood at 0.15 per hour. Lesson 8.3 met the formula. For one patient and one tablet it comes to

$$C(t) = 8\left(e^{-0.15t} - e^{-1.2t}\right)$$

in milligrams per litre, t hours after the tablet. The 8 collects the dose and the volume it spreads over, 7 milligrams per litre, and the factor $$\tfrac{1.2}{1.2 - 0.15}$$ that the model puts in front.

**Asked.** (a) When is the level highest, and how high? (b) How fast is it falling 12 hours after the tablet, in milligrams per litre per hour and in per cent per hour? (c) The next tablet is due when the level is down to 0.8. When is that? (d) A second patient's kidneys remove the drug half as fast, at 0.075 per hour, and for him the factor in front is 7.467. What changes?

**Plan.** Differentiate term by term with Step 2. The top is where the two terms of the derivative cancel, and that is an equation with exponentials of the kind that lesson 4.5 solved. For the late hours, see which term is left. Use the relative rate as a check on what the curve has become.

**Work.** *The derivative.* Each exponential comes back with its constant in front.

$$C'(t) = 8\left(-0.15\,e^{-0.15t} + 1.2\,e^{-1.2t}\right)$$

*(a) The top.* The level is highest where $$C' = 0$$:

$$1.2\,e^{-1.2t} = 0.15\,e^{-0.15t}$$

Divide both sides by $$0.15\,e^{-1.2t}$$. The left side is 8, and the right side is $$e^{1.05t}$$. So

$$t = \frac{\ln 8}{1.05} = \frac{2.0794}{1.05} = 1.98 \text{ hours}$$

At that time $$e^{-0.15t} = e^{-0.2971} = 0.7430$$, and the other exponential is exactly an eighth of it, 0.0929. That is what the equation for the top says. The level is

$$C = 8\,(0.7430 - 0.0929) = 5.20 \text{ mg/L}$$

Before the top the derivative is positive, and after it negative: at t = 1.9 it is 0.080, and at t = 2.1 it is −0.103.

*What "level" means here.* At the top nothing has stopped. The two terms of $$C'$$ are the two flows: the gut delivers $$8 \cdot 1.2 \cdot 0.0929 = 0.89$$ milligrams per litre per hour, and the body removes $$8 \cdot 0.15 \cdot 0.7430 = 0.89$$. The level is highest at the moment when supply has sunk to the size of removal.

*(b) Twelve hours on.* Now $$e^{-0.15 \cdot 12} = e^{-1.8} = 0.1653$$, and $$e^{-1.2 \cdot 12} = e^{-14.4}$$ is below a millionth. The gut is empty, and only the first term counts.

$$\begin{aligned} &C(12) = 8 \cdot 0.1653 = 1.322 \\[4pt] &C'(12) = -0.15 \cdot 1.322 = -0.198 \end{aligned}$$

The level falls by 0.198 milligrams per litre per hour, which is 15 per cent of itself per hour. The relative rate is the removal constant and nothing else.

It has not always been 15 per cent. At t = 4 the two exponentials are 0.5488 and 0.0082. The level is 8 · 0.5406 = 4.325, the derivative is $$8\,(-0.08232 + 0.00988) = -0.580$$, and the relative rate is −0.134. The gut was still delivering a little. On a chart of ln C the record bends at first and then runs into a straight line with the slope −0.15. A pharmacologist reads the removal constant off that straight tail, and the half-life with it: $$\tfrac{0.693}{0.15} = 4.6$$ hours.

{% include figure.html name="dexp-tablet" caption="On the left the level of the drug, with its top two hours after the tablet, and dashed the fraction of lesson 9.2, which fades far too slowly. On the right the logarithm of the level. Its tail is a straight line, and the slope of that line is the removal constant." %}

*(c) The next tablet.* Late in the day the level is $$8\,e^{-0.15t}$$. It is 0.8 when $$e^{0.15t} = 10$$:

$$t = \frac{\ln 10}{0.15} = \frac{2.3026}{0.15} = 15.35 \text{ hours}$$

*(d) The second patient.* His level is $$7.467\left(e^{-0.075t} - e^{-1.2t}\right)$$. The same steps give a top where $$e^{1.125t} = \tfrac{1.2}{0.075} = 16$$, at $$t = \tfrac{2.7726}{1.125} = 2.46$$ hours, with $$e^{-0.075t} = 0.8312$$ and the other exponential a sixteenth of that, 0.0520. The level there is 7.467 · 0.7792 = 5.82. His tail is $$7.467\,e^{-0.075t}$$, and it reaches 0.8 when $$e^{0.075t}$$ is 7.467 ÷ 0.8 = 9.33, at $$t = \tfrac{\ln 9.33}{0.075} = \tfrac{2.233}{0.075} = 29.8$$ hours.

So the top is half an hour later and 12 per cent higher. That is hardly a change. The tail is the change: the wait for the next tablet almost doubles. If he takes it at 15.35 hours like the first patient, his level at that moment is still $$7.467\,e^{-1.151} = 2.36$$, three times what it should be, and the tablets pile up.

**Close.** *Check the top with numbers.* C(1.9) = 5.1978, C(1.98) = 5.2010 and C(2.1) = 5.1946. The middle one is the largest. ✓ *Check the units.* The constants in front of the exponentials are per hour, and they turn milligrams per litre into milligrams per litre per hour. ✓ *Check against lesson 9.2.* The fraction of that lesson gave 0.83 after 24 hours. This model gives $$8\,e^{-3.6} = 0.22$$. The two curves agree near the top and part in the tail, and lesson 9.2 had warned of the tail. *What to keep.* A difference of two exponentials has a fast part that sets the rise and a slow part that sets everything after. The top depends on both. The tail depends on the slow one only, and a change of the slow constant shows late.

**Answer:** (a) After 1.98 hours, at 5.20 milligrams per litre. (b) By 0.198 milligrams per litre per hour, which is 15 per cent per hour. (c) After 15.35 hours. (d) The top moves to 2.46 hours and 5.82. The next tablet is due after 29.8 hours, not 15.35.

### Example 2: Your move. Why a failure rate is failures over hours

A maker of bicycle lamps runs five lamps until each one fails. They last 310, 520, 880, 1,240 and 2,050 hours. The engineers use the simplest model there is: a lamp that is still burning fails at a constant rate λ per hour, whatever its age. By the section on where the formulas come from, the share of lamps still burning after t hours is then $$e^{-\lambda t}$$, and the share that has failed is $$1 - e^{-\lambda t}$$. The derivative of that share,

$$\lambda\,e^{-\lambda t}$$

is the rate at which lamps fail at the age t. For a short stretch of time around t, it is the chance per hour that a lamp fails just then.

Nobody knows λ. The method of maximum likelihood chooses it like this: for every candidate λ, work out how probable the record of the test would be, and take the λ for which it is most probable. The five lamps failed independently, so their chances multiply. The **likelihood** of the record is

$$\begin{aligned} L(\lambda) &= \lambda e^{-310\lambda} \cdot \lambda e^{-520\lambda} \cdot \lambda e^{-880\lambda} \\[4pt] &\quad \cdot \lambda e^{-1240\lambda} \cdot \lambda e^{-2050\lambda} \\[4pt] &= \lambda^5\,e^{-5000\lambda} \end{aligned}$$

**Asked.** (a) Write ln L and find the λ at which it is largest. Say the result in words. (b) Check with a value of λ on either side. (c) Do it again without the logarithm: differentiate L itself. Why does it give the same place? (d) A second test is stopped after 1,500 hours. Four lamps have failed by then, after 310, 520, 880 and 1,240 hours, and the fifth is still burning. What is the best λ now?

Work each part before you open it.

<details class="check" markdown="1">
<summary>Part (a): the logarithm and its top</summary>

The logarithm turns the product into a sum and the power into a factor.

$$\ln L = 5 \ln \lambda - 5000\,\lambda$$

Its derivative by λ is

$$\frac{5}{\lambda} - 5000$$

and it is 0 at $$\lambda = \tfrac{5}{5000} = 0.001$$ per hour. Below that value the derivative is positive and above it negative, so ln L rises to this place and falls after it.

In words: the best estimate of the failure rate is the number of failures divided by the total number of hours that the lamps burned. One failure in a thousand lamp-hours. The mean life, 1 ÷ λ, is 1,000 hours, which is the plain average of the five lives.

</details>

<details class="check" markdown="1">
<summary>Part (b): a check on both sides</summary>

| λ | 0.0008 | 0.001 | 0.0012 |
| --- | --- | --- | --- |
| 5 ln λ | −35.654 | −34.539 | −33.627 |
| 5000 λ | 4 | 5 | 6 |
| ln L | −39.654 | −39.539 | −39.627 |

The middle value is the largest. ✓

Look at the size of these numbers. L itself is $$e^{-39.539}$$, about $$7 \cdot 10^{-18}$$. With 200 lamps in place of five it would be far below the smallest number that a machine can hold. Lesson 4.4 met this with a product of 300 word probabilities. The logarithm is not only the easier function to differentiate. It is the only one of the two that can be computed.

</details>

<details class="check" markdown="1">
<summary>Part (c): without the logarithm</summary>

By the product rule and the chain rule,

$$\begin{aligned} L' &= 5\lambda^4 e^{-5000\lambda} - 5000\,\lambda^5 e^{-5000\lambda} \\[4pt] &= \lambda^4 e^{-5000\lambda}\left(5 - 5000\lambda\right) \end{aligned}$$

The bracket is 0 at λ = 0.001. The other factor is 0 only at λ = 0, where L is 0 as well: that is the lowest value and not the highest.

The two ways must agree. By Step 4 the derivative of ln L is $$\tfrac{L'}{L}$$, and L is positive for every positive λ. A fraction with a positive bottom is 0 where its top is 0, and it has the sign of its top. So ln L and L rise together, fall together and turn at the same place. The logarithm changes the height of the hill and not the place of its top.

{% include figure.html name="dexp-likelihood" caption="The likelihood of the record, above, and its logarithm, below, against the failure rate. The two curves have different shapes and the same highest place, at one failure in a thousand hours." %}

</details>

<details class="check" markdown="1">
<summary>Part (d): a lamp that has not failed yet</summary>

The fifth lamp did not fail at any moment. What the record says about it is that it survived 1,500 hours, and the chance of that is $$e^{-1500\lambda}$$, with no factor λ in front. So

$$L = \lambda^4\,e^{-(310 + 520 + 880 + 1240)\lambda} \cdot e^{-1500\lambda} = \lambda^4\,e^{-4450\lambda}$$

Then $$\ln L = 4 \ln \lambda - 4450\,\lambda$$, with the derivative $$\tfrac{4}{\lambda} - 4450$$. It is 0 at

$$\lambda = \frac{4}{4450} = 0.00090 \text{ per hour}$$

and the mean life is 4,450 ÷ 4, about 1,110 hours. The rule in words survives: failures divided by hours on test. The hours of the lamp that did not fail count in the bottom, and it adds nothing to the top.

Two shortcuts suggest themselves, and both are wrong. Leave the survivor out, and you get 4 failures in 2,950 hours, a mean life of about 740 hours. That throws away 1,500 hours of good service. Count the survivor as failed at 1,500 hours, and you get 5 in 4,450, a mean life of 890 hours. That invents a failure. The likelihood does neither. It uses exactly what is known of each lamp.

</details>

**Close.** The method had three moves, and they return in every paper that fits a model to data: write the chance of the record as a product, take the logarithm, set the derivative to 0. Whether the model is right is a different question. A constant failure rate means that the share of survivors is an exponential, and Step 8 said how to test that: the logarithm of the share against the time must be a straight line. Five lamps cannot show it. Lamps that wear out fail at a rate that rises with age, and Problem 11 meets such a rate.

**Answer:** (a) $$\ln L = 5 \ln \lambda - 5000\lambda$$, largest at λ = 0.001 per hour: failures divided by total hours. (b) −39.654, −39.539, −39.627. (c) $$L' = \lambda^4 e^{-5000\lambda}(5 - 5000\lambda)$$, the same place, because $$(\ln L)' = \tfrac{L'}{L}$$ and L is positive. (d) λ = 4 ÷ 4,450 = 0.00090 per hour, a mean life of about 1,110 hours.

### Example 3: Off the usual path. The pot that stalls

**Asked.** A month later the maker wants a better vacuum for a new resin, 2 millibars, and the pot will not give it. The gauge creeps and stops near 4. She records a run.

| seconds | 0 | 40 | 80 | 120 | 160 | 200 |
| --- | --- | --- | --- | --- | --- | --- |
| mbar | 1,000 | 139 | 22.2 | 6.47 | 4.33 | 4.05 |

Is the pump worn out?

**The wrong turn.** She has read Step 4, and she does what it says: take the logarithm, and its slope is the relative rate.

| seconds | mbar | ln p |
| --- | --- | --- |
| 0 | 1,000 | 6.908 |
| 40 | 139 | 4.934 |
| 80 | 22.2 | 3.100 |
| 120 | 6.47 | 1.867 |
| 160 | 4.33 | 1.466 |
| 200 | 4.05 | 1.399 |

The slopes of ln p between neighbours are −0.049, −0.046, −0.031, −0.010 and −0.002 per second. "When the pump was new it took a twentieth of the air each second, 0.05. It still does that at the start. By two minutes it takes a hundredth, and at the end almost nothing. The pump has lost its grip at low pressure." She looks up the price of a new pump.

The arithmetic is right. The slope of ln p is the relative rate of the pressure, and it has fallen to nearly 0. The mistake is in what she takes the relative rate to mean.

**Plan.** A falling relative rate says that the pressure is no longer an exponential. It does not say why. Step 7 has a shape that fits a gauge that stops at a value other than 0: decay towards a level. Subtract the level, take the logarithm again, and see whether a straight line comes back. Then find out what in a pot could make such a level, and think of a test that tells that cause from a worn pump.

**Work.** *Subtract the level.* The record settles near 4.0. Take p − 4.

| seconds | p − 4 | ln (p − 4) |
| --- | --- | --- |
| 0 | 996 | 6.904 |
| 40 | 135 | 4.905 |
| 80 | 18.2 | 2.901 |
| 120 | 2.47 | 0.904 |
| 160 | 0.33 | −1.109 |
| 200 | 0.05 | −3.0 |

The slopes are −0.0500, −0.0501, −0.0499 and −0.0503, and then −0.047 for the last pair, where 0.05 is a difference of two readings and has one digit left. That is a straight line with the slope −0.05, the slope of the new pump. The pump still takes a twentieth each second. It takes a twentieth of the pressure above 4 millibars.

{% include figure.html name="dexp-leak" caption="On the left the logarithm of the pressure, which bends and settles at ln 4, with the straight line of the healthy pot drawn dashed. On the right the logarithm of the pressure above 4 millibars. It is a straight line with the old slope." %}

*What the formula says.* A decay towards the level 4 from the start 1,000 with the time constant 20 is $$p = 4 + 996\,e^{-t/20}$$. Differentiate it:

$$p' = -\frac{996}{20}\,e^{-t/20} = -\frac{p - 4}{20} = -\frac{p}{20} + 0.2$$

Read the right side as two flows. The first is the pump, which removes a twentieth of the pressure each second, exactly as when it was new. The second adds 0.2 millibars each second, whatever the pressure. Something is letting air in at a steady rate. The record cannot say where: air that comes in through the lid and air that leaks back through a worn pump give the same curve. The gauge stops where the two cancel, at $$\tfrac{p}{20} = 0.2$$, which is p = 4.

*A test that tells the two causes apart.* Close the valve between the pump and the pot. If the pump were worn and the pot tight, the pressure would stay where it is. If air is coming in at 0.2 millibars a second, the pressure rises by 12 millibars in a minute. She closes the valve at 4 millibars, and a minute later the gauge shows 16. The seal of the lid has a cut in it. A new seal costs a fiftieth of a new pump.

**Close.** *How to notice:* the slope of the logarithm drifts towards 0 while the quantity settles at a value that is not 0. A process that has only become slower still gives a straight line on the log chart, a flatter one. A bend that ends in a level line is the mark of a floor. Before you take the logarithm of a decaying record, ask what the quantity is heading for: the temperature of the room, the voltage of the charger, the leak in the pot, the background that a counter ticks at with no sample in it. Subtract that, and then take the logarithm. *Check.* At 80 seconds the formula gives $$4 + 996\,e^{-4} = 22.24$$, and the record says 22.2. ✓ *When the level is not known,* because the record ends too early, three readings at equal distances in time are enough to find it. The program at the end of the lesson does that.

**Answer:** No. The pump removes a twentieth of the pressure each second, as before. A leak adds 0.2 millibars a second, and the two balance at 4 millibars. The pressure above 4 millibars is still an exponential with the time constant 20 seconds.

## What people get wrong

- **The power rule works on anything with an exponent.** It works when the base moves. For $$2^x$$ it gives $$x \cdot 2^{x-1}$$, which is 0 at x = 0, where the curve is rising with the slope 0.693. *How to notice:* ask where the x is. Downstairs: power rule. Upstairs: ln of the base, times the function.
- **The derivative of e to something is e to the same thing.** That is true for $$e^x$$ alone. For $$e^{g(x)}$$ the rate of the exponent comes out in front, and without it the answer is wrong for every exponent except x plus a constant. *How to notice:* divide your answer by the function. What is left must be the slope of the exponent. For $$e^{3x}$$ it has to be 3.
- **ln(3x) has the derivative 1 over 3x.** The chain rule puts a 3 on top, and the derivative is $$\tfrac1x$$. *How to notice:* ln(3x) is ln 3 + ln x, a logarithm that has been shifted up. A shift does not change a slope.
- **The logarithm of a sum is the sum of the logarithms.** That is the law for a product. ln(x + $$e^x$$) is not ln x + x, and taking the logarithm first does nothing for a sum. *How to notice:* try numbers. ln(1 + 1) is 0.693, and ln 1 + ln 1 is 0.
- **A log is a log.** The slope of ln x is $$\tfrac1x$$. The slope of $$\log_{10} x$$ is $$\tfrac{0.4343}{x}$$, and that of $$\log_2 x$$ is $$\tfrac{1.4427}{x}$$. A sensitivity worked out with the wrong logarithm is wrong by a factor of 2.3 or 1.44. *How to notice:* test the paper's "log" on a number. If its text gives log 2 as 0.69, it is ln. If 0.30, it is base 10. If 1, it is base 2.
- **Five per cent a year means k = 0.05.** A growth of 5 per cent from each year to the next is a factor of 1.05, and $$k = \ln 1.05 = 0.0488$$. For small rates the difference does not matter. For large ones it does: a doubling in each step is k = 0.693, and not 1. *How to notice:* ask whether the per cent is counted over a whole step or at an instant.
- **A rise of 215 per cent in ten days is 21.5 per cent a day.** Per cents over long stretches do not divide. The logarithm of the ratio does: ln 3.15 = 1.15, which is 0.115 a day. *How to notice:* run the claim forward. Ten days at 21.5 per cent a day is $$1.215^{10} = 7.0$$, a rise of 600 per cent.
- **If it grows fast, it is exponential.** x³ grows fast, and its relative rate falls like $$\tfrac3x$$. A curve that runs out of room looks exponential while it is young. *How to notice:* take the logarithm of the record. Only a straight line is an exponential.
- **A decay that settles above zero has become slow.** More often it is heading for a level, and the process is as fast as it ever was. *How to notice:* subtract the level and take the logarithm again. If the line is straight now, the rate constant never changed, and something is holding the quantity up.
- **Maximising the logarithm is an approximation.** It is exact. A positive function and its logarithm have their highest points at the same place, because the logarithm rises. Only the height of the hill is different, and so is its shape. *How to notice:* $$(\ln L)' = \tfrac{L'}{L}$$. With L positive, one side is 0 exactly where the other is.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Differentiate, and work out the slope at the place given.

- (a) $$4e^{-3x}$$ at x = 0.5
- (b) $$5 \cdot 2^x$$ at x = 3
- (c) ln(7x) at x = 2
- (d) $$x^2 e^{-x}$$ at x = 1 and at x = 2
- (e) $$\ln\left(x^2 + 4\right)$$ at x = 2
- (f) $$e^{\sqrt{x}}$$ at x = 4

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The exponent has the rate −3. The derivative is $$-12e^{-3x}$$, and at 0.5 that is −12 · 0.22313 = −2.678.

(b) $$5 \ln 2 \cdot 2^x$$. At 3: 5 · 0.69315 · 8 = 27.73.

(c) $$\tfrac{1}{7x} \cdot 7 = \tfrac1x$$. At 2: 0.5.

(d) Product rule: $$2x\,e^{-x} + x^2 \cdot (-e^{-x}) = \left(2x - x^2\right) e^{-x}$$. At 1 that is $$e^{-1} = 0.368$$. At 2 the bracket is 0, and the curve is level: this is the pulse $$x^n e^{-x}$$ of Step 7 with n = 2, and its top is at x = 2.

(e) $$\tfrac{2x}{x^2 + 4}$$. At 2: $$\tfrac48 = 0.5$$.

(f) The exponent $$\sqrt{x}$$ has the rate $$\tfrac{1}{2\sqrt{x}}$$. The derivative is $$\tfrac{e^{\sqrt{x}}}{2\sqrt{x}}$$, and at 4 that is $$\tfrac{e^2}{4} = 1.847$$.

**Check.** For (b), $$5 \cdot 2^{3.001} = 40.02774$$, and the quotient is 27.74. ✓ For each of the others, divide the answer by the function: (a) −3 and (f) $$\tfrac{1}{2\sqrt{x}}$$ are the slopes of the exponents, as they should be.

**Answer:** (a) $$-12e^{-3x}$$, −2.678. (b) $$5 \ln 2 \cdot 2^x$$, 27.73. (c) $$\tfrac1x$$, 0.5. (d) $$(2x - x^2)\,e^{-x}$$, 0.368 and 0. (e) $$\tfrac{2x}{x^2 + 4}$$, 0.5. (f) $$\tfrac{e^{\sqrt{x}}}{2\sqrt{x}}$$, 1.847.

</details>

**2.** Which part moves? Find the slope of each at x = 4.

- (a) $$x^{2.5}$$
- (b) $$2.5^x$$
- (c) $$2.5^{2.5}$$
- (d) $$x^x$$
- (e) A student uses the power rule on (b). What does he get at x = 4, and what does a difference quotient with the step 0.001 say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The base moves: $$2.5\,x^{1.5}$$. At 4: 2.5 · 8 = 20.

(b) The exponent moves: $$\ln 2.5 \cdot 2.5^x$$. At 4: 0.9163 · 39.0625 = 35.79.

(c) Nothing moves. It is the number 9.88, and its slope is 0.

(d) Both move. $$x^x = e^{x \ln x}$$ has the derivative $$x^x(\ln x + 1)$$. At 4: 256 · 2.3863 = 610.9.

(e) The power rule would give $$x \cdot 2.5^{x-1}$$, which is 4 · 15.625 = 62.5 at x = 4. The quotient is $$\tfrac{2.5^{4.001} - 2.5^4}{0.001} = 35.81$$. It agrees with (b) and not with 62.5.

**Check.** (d) by its two parts, as in Step 5: the power rule alone gives $$4 \cdot 4^3 = 256$$, the exponential rule alone gives 256 · ln 4 = 354.9, and the sum is 610.9. ✓

**Answer:** (a) 20. (b) 35.79. (c) 0. (d) 610.9. (e) 62.5 from the wrong rule. The quotient gives 35.81.

</details>

**3.** Two tangent lines carry most of the mental arithmetic with e and ln.

- (a) Write down the tangent line of $$e^x$$ at x = 0 and the tangent line of ln x at x = 1.
- (b) Use them to estimate $$e^{0.03}$$, $$e^{-0.2}$$, ln 1.02, ln 0.97 and ln 1.5. Compare with a calculator.
- (c) A quantity grows by r per cent from each year to the next. Its doubling time is $$\tfrac{\ln 2}{\ln(1 + r/100)}$$ years. Use a tangent line to turn this into a rule that needs no logarithm, and test the rule for 2, 8 and 20 per cent.
- (d) Bankers use 72 in the place of 69.3. For which rates is that better? And why is the error of the rule with 69.3 always on the same side?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$e^x$$ has the height 1 and the slope 1 at 0: the tangent is 1 + x. ln x has the height 0 and the slope 1 at 1: the tangent is x − 1. Written with a small u: $$e^u \approx 1 + u$$ and $$\ln(1 + u) \approx u$$.

(b)

| | estimate | calculator |
| --- | --- | --- |
| $$e^{0.03}$$ | 1.03 | 1.0305 |
| $$e^{-0.2}$$ | 0.8 | 0.8187 |
| ln 1.02 | 0.02 | 0.0198 |
| ln 0.97 | −0.03 | −0.0305 |
| ln 1.5 | 0.5 | 0.4055 |

Good for a step of a few hundredths, fair at 0.2, poor at 0.5.

(c) With $$\ln(1 + u) \approx u$$ and $$u = \tfrac{r}{100}$$ the doubling time is about $$\tfrac{0.693}{r/100} = \tfrac{69.3}{r}$$ years.

| rate | 2 % | 8 % | 20 % |
| --- | --- | --- | --- |
| exact | 35.00 | 9.01 | 3.80 |
| 69.3 ÷ r | 34.65 | 8.66 | 3.47 |
| 72 ÷ r | 36 | 9 | 3.6 |

(d) The rule with 69.3 is always too short. The derivation showed that ln(1 + u) ≤ u: the logarithm lies below its tangent line. So the true bottom of the fraction is smaller than $$\tfrac{r}{100}$$, and the true doubling time is longer than $$\tfrac{69.3}{r}$$. A larger number on top makes up for it. 70 is right near 2 per cent, and 72 is right near 8 per cent, where money rates used to lie. The two rules change places near 4 per cent: there the exact time is 17.67 years, 69.3 gives 17.33 and 72 gives 18.00, and the two misses are about equal. Below that 69.3 is closer, and above it 72. 72 also divides by 2, 3, 4, 6, 8, 9 and 12. At 20 per cent no fixed number is good enough: 72 gives 3.6 where the truth is 3.8.

**Check.** 1.08 to the power 9 is 1.999, a doubling in 9 years. ✓

**Answer:** (a) 1 + x and x − 1. (b) 1.03, 0.8, 0.02, −0.03 and 0.5, against 1.0305, 0.8187, 0.0198, −0.0305 and 0.4055. (c) About 69.3 ÷ r years: 34.65, 8.66 and 3.47 against 35.00, 9.01 and 3.80. (d) 72 is better from about 4 per cent up, and best near 8. The rule with 69.3 always gives too short a time, because ln(1 + u) is below u.

</details>

**4.** Find the mistakes. Each line is from a student's sheet. Test it at the place given, say what went wrong, and give the right derivative.

- (a) $$\left(3^x\right)' = x \cdot 3^{x-1}$$, at x = 0
- (b) $$\left(\ln(3x)\right)' = \tfrac{1}{3x}$$, at x = 1
- (c) $$\left(e^{x^2}\right)' = e^{x^2}$$, at x = 1
- (d) $$\left(\ln(x + e^x)\right)' = \tfrac1x + 1$$, at x = 0
- (e) $$\left(e^5\right)' = 5e^4$$
- (f) $$\left(\log_{10} x\right)' = \tfrac1x$$, at x = 10

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The line gives 0 at x = 0. But $$3^{0.001} = 1.0011$$: the curve rises there with a slope near 1.1. The power rule was used with the variable upstairs. Right: $$\ln 3 \cdot 3^x$$, which is 1.099 at 0.

(b) The line gives $$\tfrac13$$. From ln 3.003 − ln 3 = ln 1.001 = 0.0009995 the quotient with the step 0.001 is 0.9995, as good as 1. The inner rate 3 was left out. Right: $$\tfrac1x$$.

(c) The line gives e = 2.718. The quotient: $$e^{1.001^2} = e^{1.002001} = 2.72373$$, minus 2.71828, divided by 0.001, is 5.45. The rate of the exponent, 2x, is missing. Right: $$2x\,e^{x^2}$$, which is 2e = 5.437 at 1.

(d) The line cannot even be evaluated at x = 0, while the function is ln 1 = 0 there and perfectly smooth. The logarithm of a sum was split as if it were a product. Right: the chain rule, $$\tfrac{1 + e^x}{x + e^x}$$, which is 2 at 0.

(e) $$e^5$$ is the number 148.4. Nothing in it moves, and its derivative is 0.

(f) The line gives 0.1. From $$\log_{10} 10.01 = 1.000434$$ the quotient with the step 0.01 is 0.0434. The constant of the base is missing. Right: $$\tfrac{1}{x \ln 10} = \tfrac{0.4343}{x}$$, which is 0.0434 at 10.

**Check.** The quotient with the step 0.001 for (d): ln(0.001 + $$e^{0.001}$$) = ln 1.0020005 = 0.0019985, and divided by 0.001 that is 2.00. ✓

**Answer:** (a) $$\ln 3 \cdot 3^x$$. (b) $$\tfrac1x$$. (c) $$2x\,e^{x^2}$$. (d) $$\tfrac{1 + e^x}{x + e^x}$$. (e) 0. (f) $$\tfrac{0.4343}{x}$$.

</details>

**5.** Take the logarithm first.

- (a) For $$y = x^3\,e^{-x}\sqrt{2x + 1}$$ find the relative rate $$\tfrac{y'}{y}$$, and from it $$y'(2)$$.
- (b) For which positive x is the y of (a) largest?
- (c) For $$y = \left(x^2 + 1\right)^x$$ find $$y'(1)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\ln y = 3 \ln x - x + \tfrac12 \ln(2x + 1)$$. The logarithm of $$e^{-x}$$ is the exponent itself. Term by term:

$$\frac{y'}{y} = \frac3x - 1 + \frac{1}{2x + 1}$$

At x = 2 this is 1.5 − 1 + 0.2 = 0.7. And $$y(2) = 8 \cdot 0.13534 \cdot 2.23607 = 2.4210$$, so $$y'(2) = 2.4210 \cdot 0.7 = 1.695$$.

(b) y is positive for every positive x, so it is largest where its relative rate is 0. Multiply $$\tfrac3x - 1 + \tfrac{1}{2x + 1} = 0$$ by x(2x + 1):

$$\begin{aligned} &3(2x + 1) - x(2x + 1) + x = 0 \\[4pt] &\text{which is}\quad 2x^2 - 6x - 3 = 0 \end{aligned}$$

The positive solution is $$x = \tfrac{6 + \sqrt{60}}{4} = 3.436$$. For smaller x the relative rate is positive, for larger x negative, so this is the top.

(c) Base and exponent both move. $$\ln y = x \ln(x^2 + 1)$$, a product:

$$\frac{y'}{y} = \ln(x^2 + 1) + x \cdot \frac{2x}{x^2 + 1}$$

At x = 1 that is ln 2 + 1 = 1.6931, and y(1) = 2. So $$y'(1) = 3.386$$.

**Check.** (b): y(3.3) = 3.654, y(3.436) = 3.664 and y(3.6) = 3.651. The middle one is the largest. ✓ (c): $$y(1.0001) = 2.000339$$, and the quotient is 3.39. ✓

**Answer:** (a) $$\tfrac3x - 1 + \tfrac{1}{2x + 1}$$, and $$y'(2) = 1.695$$. (b) At x = 3.436. (c) 3.386.

</details>

### In the wild

**6.** A bell founder judges a bell by how long its deepest tone, the hum, goes on sounding. A sensor on the rim follows the amplitude of the hum, which dies away as an exponential. Two seconds after the stroke the amplitude is 0.80 micrometres, and at that moment it is falling by 0.16 micrometres a second.

- (a) What is the time constant? You need no more than the two numbers.
- (b) Write the amplitude as a function of the time since the stroke. What was it at the stroke, and what is it after 10 seconds?
- (c) When has it fallen to 0.05 micrometres?
- (d) The energy of the hum goes with the square of the amplitude. What is the relative rate of the energy, and what is its time constant?
- (e) A sound level in decibels is $$10 \log_{10}$$ of the energy, plus a constant. By how many decibels a second does the hum fall, and how long does it take to fall by 60 decibels?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For an exponential decay the rate is the value divided by the time constant. So $$\tau = \tfrac{0.80}{0.16} = 5$$ seconds. In the picture of Step 2: the tangent at t = 2 reaches zero at t = 7.

(b) $$A(t) = 0.80\,e^{-(t - 2)/5}$$. At the stroke, $$A(0) = 0.80\,e^{0.4} = 1.19$$ micrometres. After 10 seconds, $$A(10) = 0.80\,e^{-1.6} = 0.162$$.

(c) $$e^{-(t - 2)/5} = \tfrac{0.05}{0.80} = \tfrac{1}{16}$$, so $$t = 2 + 5 \ln 16 = 2 + 13.86 = 15.9$$ seconds.

(d) The energy is a constant times A². The logarithm turns the square into a factor 2, so the relative rate of the energy is twice that of the amplitude: $$-\tfrac25 = -0.4$$ per second. The energy is an exponential with the time constant 2.5 seconds.

(e) The level is $$10 \log_{10} E$$ plus a constant. By Step 3 its rate is $$\tfrac{10}{\ln 10}$$ times the relative rate of E:

$$4.343 \cdot (-0.4) = -1.74 \text{ decibels a second}$$

That rate is the same at every moment. On a level recorder the dying hum is a straight line, and the founder reads its slope. A fall of 60 decibels takes $$\tfrac{60}{1.737} = 34.5$$ seconds.

**Check.** (e) the long way: in 34.5 seconds the energy falls by the factor $$e^{-0.4 \cdot 34.5} = e^{-13.8} = 1.0 \cdot 10^{-6}$$, and a millionth is 60 decibels. ✓

**Answer:** (a) 5 seconds. (b) $$0.80\,e^{-(t-2)/5}$$: 1.19 micrometres at the stroke and 0.162 after 10 seconds. (c) After 15.9 seconds. (d) −0.4 per second, a time constant of 2.5 seconds. (e) 1.74 decibels a second, and 34.5 seconds for 60 decibels.

</details>

**7.** The mixed practice of Stage 8 had a model for the readers of a news article: t hours after it appears, new readers arrive at the rate

$$v(t) = 4{,}000\,t \cdot 2^{-t} \quad\text{readers an hour}$$

That page proved that there is a highest rate and put it between 1.4 and 1.5 hours with a table. Now find it.

- (a) Differentiate v.
- (b) When is the rate highest, to the minute, and how high is it?
- (c) Find the relative rate $$\tfrac{v'}{v}$$. What is it after 3 hours and after 6? What does it settle at, and what does that number mean?
- (d) Test the signs of $$v'$$ at 1.4 and at 1.5.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Product rule, with $$\left(2^{-t}\right)' = -\ln 2 \cdot 2^{-t}$$:

$$\begin{aligned} v' &= 4{,}000\left(2^{-t} - t \ln 2 \cdot 2^{-t}\right) \\[4pt] &= 4{,}000 \cdot 2^{-t}\left(1 - t \ln 2\right) \end{aligned}$$

(b) The bracket is 0 at $$t = \tfrac{1}{\ln 2} = 1.4427$$ hours, which is 1 hour and 27 minutes. Before that the bracket is positive and after it negative, so this is the top. There $$2^{-t} = e^{-t \ln 2} = e^{-1}$$, and

$$v = \frac{4{,}000}{e \ln 2} = \frac{4{,}000}{1.8842} = 2{,}123 \text{ readers an hour}$$

(c) ln v = ln 4,000 + ln t − t ln 2, so

$$\frac{v'}{v} = \frac1t - \ln 2$$

After 3 hours that is 0.333 − 0.693 = −0.360, and after 6 hours −0.526. It settles at −ln 2 = −0.693. That is the relative rate of $$2^{-t}$$ alone: in the long run the factor t no longer counts, and the rate of new readers simply halves in every hour.

(d) $$v'(1.4) = 4{,}000 \cdot 0.3789 \cdot 0.0296 = 44.9$$, positive. $$v'(1.5) = 4{,}000 \cdot 0.3536 \cdot (-0.0397) = -56.2$$, negative. The top lies between, as the table of Stage 8 said.

**Check.** The values on either side: v(1.4) = 2,122.0 and v(1.5) = 2,121.3, both just below 2,123. ✓

**Answer:** (a) $$4{,}000 \cdot 2^{-t}(1 - t \ln 2)$$. (b) After 1.4427 hours, 1 hour 27 minutes, at 2,123 readers an hour. (c) $$\tfrac1t - \ln 2$$: −0.360 and −0.526, settling at −0.693, a halving in each hour. (d) 44.9 and −56.2.

</details>

**8.** What exponent will a benchmark show? A sorting routine needs about $$T(n) = c\,n \ln n$$ steps for n records. An experimenter times it for several n, plots the times on log-log paper and reads off the slope, expecting to find "the exponent".

- (a) Find the slope on log-log paper, which is the elasticity $$\tfrac{n\,T'}{T}$$, as a function of n.
- (b) What is it for a thousand records, for a million, for a thousand million?
- (c) She times the routine at $$n = 10^5$$ and $$n = 10^6$$ only and puts a straight line through the two points. Which exponent does she report?
- (d) A colleague says: "1.08. So the routine is of the order $$n^{1.08}$$." From a million records to a thousand million, by what factor does the time grow according to him, and by what factor according to the formula? How could a measurement decide?
- (e) Lesson 4.7 drew $$T(n) = 50n + 0.02n^2$$ on log-log paper and found a knee at n = 2,500. What is the slope at 100, at the knee and at 100,000?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ln T = ln c + ln n + ln(ln n). Differentiate by n: $$\tfrac{T'}{T} = \tfrac1n + \tfrac{1}{n \ln n}$$, where the last term is the chain rule on ln(ln n). Multiply by n:

$$\frac{n\,T'}{T} = 1 + \frac{1}{\ln n}$$

(b) ln 1,000 = 6.908, so the slope is 1.145. For a million it is $$1 + \tfrac{1}{13.816} = 1.072$$, and for a thousand million $$1 + \tfrac{1}{20.723} = 1.048$$. The slope is a little above 1 everywhere, and it creeps towards 1 without reaching it.

(c) The slope of the line through two points on log-log paper is the change of ln T divided by the change of ln n. The times stand in the ratio $$\tfrac{10^6 \ln 10^6}{10^5 \ln 10^5} = 10 \cdot \tfrac65 = 12$$, and the sizes in the ratio 10.

$$\frac{\ln 12}{\ln 10} = \frac{2.4849}{2.3026} = 1.079$$

It lies between the slopes at the two ends, 1.087 and 1.072, as an average slope should.

(d) According to him the factor is $$1{,}000^{1.08} = 10^{3.24} = 1{,}738$$. According to the formula it is $$1{,}000 \cdot \tfrac{\ln 10^9}{\ln 10^6} = 1{,}000 \cdot 1.5 = 1{,}500$$. The two differ by 16 per cent. Inside the measured range they cannot be told apart, so the measurement has to go outside it. Or measure the slope at two distant sizes: a true power law shows the same slope at both, and n ln n shows a slope that falls.

(e) Here $$T' = 50 + 0.04n$$, and

$$\frac{n\,T'}{T} = \frac{50n + 0.04n^2}{50n + 0.02n^2} = 1 + \frac{0.02n}{50 + 0.02n}$$

At n = 100 that is $$1 + \tfrac{2}{52} = 1.04$$. At the knee the two terms of T are equal, and the slope is $$1 + \tfrac{50}{100} = 1.5$$, half way between the two exponents. At 100,000 it is $$1 + \tfrac{2{,}000}{2{,}050} = 1.98$$.

**Check.** (a) at n = e: the formula gives the slope 2. Directly: $$T' = c(\ln n + 1) = 2c$$ at n = e, and T = c · e, so $$\tfrac{n\,T'}{T} = \tfrac{e \cdot 2c}{c\,e} = 2$$. ✓

**Answer:** (a) $$1 + \tfrac{1}{\ln n}$$. (b) 1.145, 1.072 and 1.048. (c) 1.079. (d) 1,738 against 1,500. Measure at sizes far apart: the slope of n ln n falls, and that of a power law does not. (e) 1.04, 1.5 and 1.98.

</details>

**9.** Astronomers measure the brightness of a star on a scale that is two thousand years old. In its modern form the magnitude is

$$m = -2.5 \log_{10} F + \text{constant}$$

where F is the flux, the light that arrives from the star each second. The minus sign makes a brighter star a smaller number. A planet that passes in front of its star dims it a little, and most planets around other stars were found by that dip.

- (a) Find the rate of m against F. By how much does the magnitude change when the flux falls by 1 per cent? Compare with the exact value.
- (b) A giant planet close to its star dims it by 1.5 per cent. A planet of the size of the Earth dims a star like the Sun by 0.0084 per cent. What are the two dips in magnitudes?
- (c) The camera of a small telescope is steady to 0.002 magnitudes. What is the smallest dip, in per cent, that it can show? Which of the two planets can it find?
- (d) A nova brightens by 5 magnitudes. A student puts −5 into the result of (a). What does she get for the change of the flux, what is true, and what went wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With the constant of Step 3 for the base 10, which is 0.43429 with one more digit:

$$\frac{dm}{dF} = -\frac{2.5 \cdot 0.43429}{F} = -\frac{1.0857}{F}$$

So a small change of the flux gives $$\Delta m \approx -1.0857 \cdot \tfrac{\Delta F}{F}$$. A fall of 1 per cent raises m by 0.0109. Exactly: $$-2.5 \log_{10} 0.99 = 0.01091$$. The factor 1.0857 is so close to 1 that astronomers read a hundredth of a magnitude as one per cent, and a thousandth, a millimagnitude, as a tenth of a per cent.

(b) 1.0857 · 0.015 = 0.0163 magnitudes for the giant. 1.0857 · 0.000084 = 0.000091 magnitudes for the planet of the size of the Earth, less than a tenth of a millimagnitude.

(c) $$\tfrac{0.002}{1.0857} = 0.0018$$, a dip of 0.18 per cent. The giant, at 1.5 per cent, is eight times larger than that and easy. The dip of the small planet, at 0.0084 per cent, is about 22 times too small.

(d) The line of (a) gives $$\tfrac{\Delta F}{F} = \tfrac{5}{1.0857} = 4.6$$: a rise of 460 per cent, to 5.6 times the old flux. The truth comes from the function itself. Five magnitudes are a factor of $$10^{5/2.5} = 100$$ in flux. A derivative is a statement about small changes, and here "small" means much less than one magnitude. For large changes there is nothing to estimate: on a log scale differences are ratios, exactly.

**Check.** One whole magnitude is already too large a step for the line: it says 92 per cent more flux, and the truth is $$10^{0.4} = 2.512$$, which is 151 per cent more.

**Answer:** (a) $$-\tfrac{1.0857}{F}$$. One per cent less flux is 0.0109 magnitudes more. (b) 0.0163 and 0.000091 magnitudes. (c) 0.18 per cent. The giant, but not the small planet. (d) 460 per cent by the line, against a true factor of 100. The derivative is for small changes only.

</details>

**10.** A classifier with one weight w turns an input x into a probability for the answer "yes": $$p = \sigma(w\,x)$$, with the sigmoid of Step 7. For a training example whose right answer is yes, the loss is −ln p. For one whose right answer is no, it is −ln(1 − p).

- (a) Differentiate each of the two losses by w. Write the results with p and x only.
- (b) Put both results into one formula, with a target t that is 1 for yes and 0 for no.
- (c) Lesson 8.9 trained on two examples: x = 1 with the answer yes, and x = −1 with the answer no. Show that each of them has the loss $$\ln\left(1 + e^{-w}\right)$$ and the same slope. Take three training steps $$w \leftarrow w - L'(w)$$ from w = 0, with L the loss of one example. Can the slope ever be 0?
- (d) A third example arrives: x = 1 with the answer no. It contradicts the first. Add the three losses, and find the w at which the slope of the sum is 0. Which probability does the model then give for yes at x = 1, and why is that number no surprise?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each loss is a chain of three links: w to the score wx, the score to p, and p to the loss. Their rates are x, then p(1 − p) by Step 7, then the rate of the logarithm.

For yes: $$-\tfrac1p \cdot p(1 - p) \cdot x = -(1 - p)\,x$$.

For no: $$\tfrac{1}{1 - p} \cdot p(1 - p) \cdot x = p\,x$$.

The steepness of the logarithm, $$\tfrac1p$$ or $$\tfrac{1}{1-p}$$, has cancelled one factor of the flat sigmoid. This loss and this function are used together for that reason.

(b) Both are $$(p - t)\,x$$: the error of the prediction, times the input. For t = 1 that is −(1 − p)x, and for t = 0 it is px.

(c) First example: $$p = \sigma(w)$$, and the loss is $$-\ln\tfrac{1}{1 + e^{-w}} = \ln\left(1 + e^{-w}\right)$$. Second example: $$p = \sigma(-w)$$, the answer is no, and $$1 - \sigma(-w) = \sigma(w)$$, so the loss is the same. The slopes, from (b): $$(\sigma(w) - 1) \cdot 1$$ and $$(\sigma(-w) - 0) \cdot (-1)$$. Both are $$-(1 - \sigma(w)) = -\tfrac{1}{1 + e^{w}}$$, as Step 7 found.

| w | 0 | 0.5 | 0.8775 |
| --- | --- | --- | --- |
| slope | −0.5 | −0.3775 | −0.2937 |
| next w | 0.5 | 0.8775 | 1.1712 |

The slope is negative for every w and never 0. The weight grows for ever, in smaller and smaller steps. That was the finding of lesson 8.9.

(d) The third example has $$p = \sigma(w)$$ and the answer no. Its loss is $$-\ln(1 - \sigma(w)) = \ln\left(1 + e^{w}\right)$$, with the slope $$\sigma(w)$$. The slope of the sum is

$$-2\,(1 - \sigma) + \sigma = 3\sigma - 2$$

It is 0 where $$\sigma(w) = \tfrac23$$. By problem 7 of lesson 4.5 that is at $$w = \ln\tfrac{2/3}{1/3} = \ln 2 = 0.693$$. Below it the slope is negative and above it positive, so the loss has its lowest point there, and training has a place to stop.

The model then says "yes with probability two thirds" at x = 1. Of the three examples, two speak for yes at x = 1: the first directly, and the second because a model of this form treats "no at −1" as "yes at 1". One speaks against. The best probability is the share that was seen, two out of three. It is the result of Example 2 again, failures over hours, in another dress.

**Check.** The slope of the sum at w = 0.6 is 3 · 0.6457 − 2 = −0.063, and at w = 0.8 it is 3 · 0.6900 − 2 = 0.070. It changes sign between them. ✓

**Answer:** (a) −(1 − p)x and px. (b) (p − t)x. (c) Both have the slope $$-\tfrac{1}{1 + e^w}$$. The steps lead to 0.5, 0.8775 and 1.1712, and the slope is never 0. (d) At w = ln 2 = 0.693, where p = ⅔, the share of the examples that say yes.

</details>

### Stretch

**11.** A function inside a function inside a function. In 1825 the actuary Benjamin Gompertz noticed that from early adult life on, the yearly death rate of people grows like an exponential. A modern rule of thumb says that it doubles about every 8 years. Take a rate of 0.001 a year at the age of 30, and count t in years from that age:

$$\begin{aligned} &h(t) = 0.001 \cdot 2^{t/8} = 0.001\,e^{Bt} \\[4pt] &\text{with } B = \frac{\ln 2}{8} = 0.0866 \end{aligned}$$

Let S(t) be the share of the 30-year-olds who are still alive t years later. The death rate is the relative rate at which S falls: $$h = -\tfrac{S'}{S}$$.

- (a) Show by differentiating that $$S(t) = \exp\!\left(-\tfrac{0.001}{B}\left(e^{Bt} - 1\right)\right)$$ has this death rate, and that S(0) = 1.
- (b) Find the death rate at the ages of 50, 80 and 90, and the share that reaches 80.
- (c) The deaths in each year of age, as a share of the starting group, are $$d = -S' = h \cdot S$$. Show that $$\tfrac{d'}{d} = B - h$$. At which age do the most deaths happen?
- (d) Example 2 had lamps with a constant failure rate. At which age do the failures of those come thickest, counted for each hour of age? What does the answer of (c) say about a component that wears out?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) S is e to an exponent $$g(t) = -\tfrac{0.001}{B}\left(e^{Bt} - 1\right)$$. The exponent has the rate

$$g'(t) = -\frac{0.001}{B} \cdot B\,e^{Bt} = -0.001\,e^{Bt} = -h(t)$$

By Step 2, $$S' = g' \cdot S = -h\,S$$, so $$-\tfrac{S'}{S} = h$$. At t = 0 the bracket is 0, and $$S = e^0 = 1$$.

(b) At 50, t = 20: $$0.001 \cdot 2^{2.5} = 0.0057$$ a year. At 80, t = 50: $$0.001 \cdot 2^{6.25} = 0.0761$$. At 90, t = 60: $$0.001 \cdot 2^{7.5} = 0.181$$. For the share alive at 80, the bracket in the exponent is $$2^{6.25} - 1 = 75.11$$, and

$$\begin{aligned} \frac{0.001}{B} &= 0.011542 \\[4pt] S(50) &= \exp\left(-0.011542 \cdot 75.11\right) \\[4pt] &= e^{-0.8669} = 0.420 \end{aligned}$$

(c) Take the logarithm of the product: ln d = ln h + ln S. The first term is ln 0.001 + Bt, with the slope B. The second has the slope $$\tfrac{S'}{S} = -h$$. So

$$\frac{d'}{d} = B - h$$

The deaths in a year of age rise as long as the death rate is below B, and fall once it is above. The top is where h = B, and B is 0.08664 with one more digit:

$$\begin{aligned} 0.001 \cdot 2^{t/8} &= 0.08664 \qquad\text{so}\qquad 2^{t/8} = 86.64 \\[4pt] t &= 8 \cdot \frac{\ln 86.64}{\ln 2} = 8 \cdot 6.437 = 51.5 \end{aligned}$$

That is the age of 81.5. There $$S = \exp(-0.011542 \cdot 85.64) = 0.372$$ and d = 0.0866 · 0.372 = 0.0322: about 3.2 per cent of the starting group die in that single year of age.

{% include figure.html name="dexp-gompertz" caption="The share that is still alive, falling from 1, and below it the deaths in each year of age. The deaths rise while the death rate is below 0.0866 a year and fall once it is above. The top is at the age of 81.5." %}

(d) For a constant rate, h does not change, B is 0, and $$\tfrac{d'}{d} = -h$$ is negative from the start. The failures come thickest when the lamps are new, simply because that is when most of them are still there to fail. That does not mean that most lamps fail young: with a mean life of 1,000 hours, half of them outlast 693 hours. A hump of failures at a late age cannot come from a constant rate. It is the mark of a rate that rises, which means wear. The hump sits where the failure rate has grown as large as its own relative rate of growth.

**Check.** d at the ages of 75, 81.5 and 88 is 0.0282, 0.0322 and 0.0266. The middle one is the largest. ✓ And the quotient for (a): $$-\tfrac{S(50.001) - S(49.999)}{0.002 \cdot S(50)} = 0.0761$$, which is h(50). ✓

**Answer:** (a) The exponent has the rate −h, so $$S' = -hS$$. (b) 0.0057, 0.0761 and 0.181 a year, and 42 per cent reach 80. (c) At the age of 81.5, where the death rate equals B. (d) At age zero. A late hump of failures shows a rising rate.

</details>

**12.** The function $$y = x^{1/x}$$, for positive x, is the x-th root of x.

- (a) Differentiate it.
- (b) Where is it largest, and how large?
- (c) Among the whole numbers, which n has the largest n-th root of n? Which two have the same?
- (d) Decide without a calculator which is larger, $$e^{\pi}$$ or $$\pi^e$$.
- (e) $$2^4 = 4^2$$. Is there another pair of different positive whole numbers with $$x^y = y^x$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$y = e^{(\ln x)/x}$$. The exponent is a quotient, with the rate $$\tfrac{\frac1x \cdot x - \ln x \cdot 1}{x^2} = \tfrac{1 - \ln x}{x^2}$$. So

$$y' = x^{1/x} \cdot \frac{1 - \ln x}{x^2}$$

(b) The first factor and x² are positive, so the sign is that of 1 − ln x: positive below x = e, 0 at e, negative above. The function rises up to e and falls after it. Its largest value is $$e^{1/e} = 1.4447$$.

(c) The whole numbers on either side of e are 2 and 3: $$\sqrt2 = 1.4142$$ and $$\sqrt[3]{3} = 1.4422$$. From 3 on the function falls, so 3 beats every larger number, and it beats 2. The largest is n = 3. And $$\sqrt[4]{4} = \left(2^2\right)^{1/4} = \sqrt2$$: the numbers 2 and 4 have the same.

(d) The top is at e, and π is another place, so $$e^{1/e} > \pi^{1/\pi}$$. Raise both sides to the power e · π, which is positive and keeps the order: $$e^{\pi} > \pi^{e}$$.

(e) Take the $$\tfrac{1}{xy}$$-th power of both sides: $$x^y = y^x$$ is the same as $$x^{1/x} = y^{1/y}$$. So the question is where the curve of (a) takes the same height twice. It rises up to e and falls after it, so two different places with the same height must lie on different sides of e. The only whole number between 1 and e is 2, and x = 1 is out, because $$1^y = 1$$ and $$y^1 = y$$. So the left place is 2, and its partner is 4. There is no other pair. The word "positive" matters: $$(-2)^{-4}$$ and $$(-4)^{-2}$$ are both $$\tfrac{1}{16}$$, and the curve of (a) knows nothing of negative numbers.

**Check.** (d) on a calculator: $$e^{\pi} = 23.14$$ and $$\pi^e = 22.46$$. ✓ (b): $$2.7^{1/2.7} = 1.44466$$ and $$2.75^{1/2.75} = 1.44463$$, both just below 1.44467. ✓

**Answer:** (a) $$x^{1/x} \cdot \tfrac{1 - \ln x}{x^2}$$. (b) At x = e, where it is 1.4447. (c) n = 3. The numbers 2 and 4 tie. (d) $$e^{\pi}$$ is larger. (e) No.

</details>

**13.** Lesson 8.7 solved the equation $$x = 5\left(1 - e^{-x}\right)$$ and said that Stage 9 would show where it comes from. By Planck's law, the glow of a hot body at the wavelength λ is proportional to

$$\frac{\lambda^{-5}}{e^{c/(\lambda T)} - 1}$$

where T is the temperature in kelvins and c = 0.014388 metre-kelvins. Put $$x = \tfrac{c}{\lambda T}$$. Then $$\lambda = \tfrac{c}{xT}$$, and at a fixed temperature the glow is a constant times

$$B(x) = \frac{x^5}{e^x - 1}$$

- (a) Find the relative rate $$\tfrac{B'}{B}$$ by taking the logarithm first.
- (b) Show that B is level exactly where $$x = 5\left(1 - e^{-x}\right)$$.
- (c) Lesson 8.7 found x = 4.9651. Test with values of B on either side that this is a top.
- (d) Physicists also plot the glow against the frequency of the light, and then it is proportional to $$\tfrac{x^3}{e^x - 1}$$, with the same x. Find the equation for its top. Solve it by iteration, as lesson 8.5 did for Kepler's equation: start from x = 3 and put each result back into the right side.
- (e) The Sun's surface is at 5,772 kelvins. At which wavelength is its glow strongest according to (b), and according to (d)? Both answers are right. How can that be?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\ln B = 5 \ln x - \ln\left(e^x - 1\right)$$. The second logarithm has the inside $$e^x - 1$$, with the rate $$e^x$$.

$$\frac{B'}{B} = \frac5x - \frac{e^x}{e^x - 1}$$

(b) B is positive for positive x, so it is level where the relative rate is 0: $$\tfrac5x = \tfrac{e^x}{e^x - 1}$$. Cross-multiply: $$5\left(e^x - 1\right) = x\,e^x$$. Divide by $$e^x$$:

$$x = 5\left(1 - e^{-x}\right)$$

(c) B(4.9) = 21.1926, B(4.9651) = 21.2014 and B(5.0) = 21.1989. The middle one is the largest. ✓

(d) The same steps with 3 in the place of 5 give $$x = 3\left(1 - e^{-x}\right)$$. Iterate:

| x | $$3(1 - e^{-x})$$ |
| --- | --- |
| 3 | 2.8506 |
| 2.8506 | 2.8266 |
| 2.8266 | 2.8224 |
| 2.8224 | 2.8216 |
| 2.8216 | 2.8215 |

It settles at x = 2.8214.

(e) $$\lambda = \tfrac{c}{xT}$$. With x = 4.9651: $$\tfrac{0.014388}{4.9651 \cdot 5{,}772} = 5.02 \cdot 10^{-7}$$ metres, which is 502 nanometres, green light. With x = 2.8214: $$8.835 \cdot 10^{-7}$$ metres, 883.5 nanometres, in the infra-red.

Both are right, because the two curves answer different questions. The first is the glow for each nanometre of wavelength, and the second the glow for each hertz of frequency. A nanometre is not a fixed number of hertz. The frequency is the speed of light divided by λ, and by the power rule its rate against λ is the speed of light times $$-\lambda^{-2}$$. So a band of one nanometre covers four times as many hertz at 500 nanometres as at 1,000. Going from "per nanometre" to "per hertz" multiplies the curve by a factor proportional to λ², which is proportional to $$x^{-2}$$, and that is how $$x^5$$ became $$x^3$$. The factor is larger for long waves, so it pushes the top towards the red.

A spectrum is a density, an amount for each unit of something. Where a density has its top depends on the unit it is counted in. "The Sun shines brightest in the green" is a statement about one choice of axis.

**Check.** (d): with x = 2.8214, $$3\left(1 - e^{-2.8214}\right) = 3 \cdot 0.94048 = 2.8214$$. ✓

**Answer:** (a) $$\tfrac5x - \tfrac{e^x}{e^x - 1}$$. (b) Setting it to 0 gives $$x = 5(1 - e^{-x})$$. (c) 21.1926, 21.2014, 21.1989. (d) $$x = 3(1 - e^{-x})$$, with the solution 2.8214. (e) 502 nanometres and 883.5 nanometres. The top of a density depends on the unit against which it is counted.

</details>

## In a paper

Ian Goodfellow and seven co-authors, "Generative Adversarial Nets" (2014; quoted here from the version on arXiv). The paper sets two networks against each other. A generator G turns random numbers z into samples G(z), for example pictures. A discriminator D looks at a sample and answers with one number between 0 and 1. In the quotations below, an index, a power and a fraction that the paper typesets are written on the line. In the paper's words, "D(x) represents the probability that x came from the data rather than p\_g", where p\_g is the distribution of the generator's samples. The two are trained against each other:

> We train D to maximize the probability of assigning the correct label to both training examples and samples from G. We simultaneously train G to minimize log(1 − D(G(z)))

Both aims are packed into one expression, which D tries to make large and G tries to make small:

$$V(D, G) = \mathbb{E}\left[\log D(x)\right] + \mathbb{E}\left[\log\left(1 - D(G(z))\right)\right]$$

The first average runs over real samples x, the second over the generator's samples. "log" is the natural logarithm. Three places in this paper are worked with the two derivatives of this lesson and nothing else.

**The best discriminator.** The paper's first result says what D should answer at each sample if G is held fixed. Its proof rests on one sentence.

> For any (a, b) ∈ R^2 \ {0, 0}, the function y → a log(y) + b log(1 − y) achieves its maximum in [0, 1] at a/(a + b).

No proof is given, and none is needed by a reader of this lesson. The derivative of a ln y + b ln(1 − y) by y is

$$\frac{a}{y} - \frac{b}{1 - y}$$

It is 0 where a(1 − y) = b y, which is $$y = \tfrac{a}{a + b}$$. For positive a and b it is positive below that place and negative above, so the function rises to it and falls after. Try a = 0.3 and b = 0.1, where the place is 0.75. The values of 0.3 ln y + 0.1 ln(1 − y) on either side are lower:

| y | 0.70 | 0.75 | 0.80 |
| --- | --- | --- | --- |
| value | −0.2274 | −0.2249 | −0.2279 |

In the proof, a is the density of the real data at a sample x, a number that says how often real data turn up close to x. In the same way b is the density of the generator's samples there, and y is D(x). So the best answer of the discriminator is the paper's equation (2), the share of the real data at that place:

$$D^*(x) = \frac{p_{\text{data}}(x)}{p_{\text{data}}(x) + p_g(x)}$$

A sample that turns up three times as often among the real data as among the fakes should get 0.75. This is the calculation of Example 2 and of Problem 10 once more, and the paper says so itself: "the training objective for D can be interpreted as maximizing the log-likelihood".

*A reader's test of the word "any".* As printed, a and b may be any two numbers that are not both 0. Try the corners. With a = b = −1 the function is −ln y − ln(1 − y). The place $$\tfrac{a}{a + b}$$ is ½, the function is 1.386 there, and that is its lowest value, since at y = 0.1 it is 2.408. With a = 1 and b = −1 the place does not exist at all. With a = 1 and b = 0 the function is ln y, and its largest value on the interval is at the end, y = 1. That agrees with $$\tfrac{a}{a + b}$$, but the derivative there is 1 and not 0: a largest value at the edge of an interval needs no level tangent, a point that lesson 9.11 takes up. So the sentence is true when a and b are not negative, and wider than the truth as it stands. In the proof they are densities, which are never negative, and the result is safe.

**A loss that saturates.** The second place is a remark about practice.

> In practice, equation 1 may not provide sufficient gradient for G to learn well. Early in learning, when G is poor, D can reject samples with high confidence because they are clearly different from the training data. In this case, log(1 − D(G(z))) saturates. Rather than training G to minimize log(1 − D(G(z))) we can train G to maximize log D(G(z)). This objective function results in the same fixed point of the dynamics of G and D but provides much stronger gradients early in learning.

"Saturates" means: goes flat. A flat curve has a derivative near 0, and by lesson 9.5 a link with a rate near 0 lets nothing through. To see the flatness, something has to be said about how D makes its number. The paper only says that D "outputs a single scalar". Suppose, as is usual, that the network computes a score s for the sample and ends with a sigmoid, D = σ(s). Whatever the generator changes, it reaches the loss through s. So the rate that counts is the rate of the loss against s.

*The loss of equation 1.* It is ln(1 − σ(s)), a chain of two links. The logarithm has the rate $$-\tfrac{1}{1 - \sigma}$$, and the sigmoid has the rate σ(1 − σ).

$$\frac{d}{ds}\,\ln(1 - \sigma(s)) = -\frac{1}{1 - \sigma} \cdot \sigma\,(1 - \sigma) = -\sigma(s)$$

*The replacement.* It is ln σ(s). The logarithm has the rate $$\tfrac1\sigma$$.

$$\frac{d}{ds}\,\ln \sigma(s) = \frac{1}{\sigma} \cdot \sigma\,(1 - \sigma) = 1 - \sigma(s)$$

In the table, "first" is the rate of ln(1 − D) against the score, and "second" is the rate of ln D.

| score | D | first | second |
| --- | --- | --- | --- |
| −6 | 0.0025 | −0.0025 | 0.9975 |
| −4 | 0.018 | −0.018 | 0.982 |
| −2 | 0.119 | −0.119 | 0.881 |
| 0 | 0.5 | −0.5 | 0.5 |
| 2 | 0.881 | −0.881 | 0.119 |

Read the first row. Early in training the discriminator is sure of itself: it gives a fake the probability 0.0025. The loss of equation 1 then passes on a rate of 0.0025. The generator is as wrong as it can be, and it is told so in a whisper. The replacement passes on 0.9975, four hundred times as much.

{% include figure.html name="dexp-gan" caption="The two losses of the generator against the score that the discriminator gives to a fake. On the left, where the fake is rejected, the curve of ln(1 − D) lies flat along zero, and the curve of ln D is steep. On the right the roles are exchanged." %}

The two do not disagree about the direction. The first loss is to be made small and has a negative rate, so the score should go up. The second is to be made large and has a positive rate, so the score should go up. They pull the same way at every score and differ only in how hard, which is the least that the paper's "same fixed point" needs.

Where does the difference come from? Take the two links apart at D = 0.0025. The sigmoid is nearly flat there: its rate is D(1 − D) = 0.0025. The logarithm ln(1 − D) has the rate $$-\tfrac{1}{1 - D}$$, about −1, and does nothing to help. The logarithm ln D has the rate $$\tfrac1D = 400$$. It is exactly as steep as the sigmoid is flat, and the product is 1 − D. Step 8 called the unbounded slope of a logarithm near 0 both wanted and dangerous. Here it is wanted: the cure for a saturated sigmoid is a logarithm that is steep at the same place.

Now read the last row. When the generator is winning and D gives its fakes 0.881, the replacement is the flat one. The paper's words "early in learning" are exact. The replacement is the better loss while the generator is losing, and each of the two is weak at one end.

**The value at the end.** The paper's main theorem says what the game is worth when the generator is perfect.

> Theorem 1. The global minimum of the virtual training criterion C(G) is achieved if and only if p\_g = p\_data. At that point, C(G) achieves the value − log 4.

If the fakes are distributed exactly like the data, the two densities are equal everywhere, and the best discriminator of equation (2) answers ½ at every sample. Each of the two logarithms in V is then ln ½ = −0.693, and their sum is −1.386, which is −ln 4. A reader with a training log can use the number. A discriminator whose two averages add up to about −1.39, or whose loss stands near 0.69 for each kind of sample, does no better, by this measure, than one that answers ½ every time. Often that means that it has stopped telling real from fake and is tossing a coin. But the number alone does not prove it. A discriminator that gives the right answer 0.9 on eight samples of ten and 0.048 on the other two has the same average loss of 0.69. Look at a few single answers before you decide.

**Three things for a reader.**

- "Saturates", "vanishing gradient", "does not provide sufficient gradient": each of these phrases is a claim that some derivative is near 0. Find the chain, differentiate it link by link, and look for the flat link.
- A logarithm and a sigmoid belong together. The rates of ln σ and of ln(1 − σ) against the score are 1 − σ and −σ, with no exponential left in them. When a paper pairs a sigmoid with another loss, or a logarithm with another squashing function, work out what the product of the two rates does at both ends.
- A proof that takes a derivative, sets it to 0 and stops has found a level place. Whether it is a highest or a lowest point, and whether the edges of the interval do better, are separate questions. The signs of a and b decided the first one here.

## In code

Optional. Nothing later depends on it.

The program takes the two pots of this lesson, the tight one and the one with a leak, and finds the relative rate of the pressure between readings as the change of the logarithm divided by the time.

```python
"""A decay record: growth rates from logarithms, and what a floor does."""
import math


def rel_rates(times, values):
    """Average relative rate between neighbours: change of ln over time."""
    rates = []
    for i in range(len(times) - 1):
        change = math.log(values[i + 1]) - math.log(values[i])
        rates.append(change / (times[i + 1] - times[i]))
    return rates


def pot(t, floor=0.0, start=1000.0, tau=20.0):
    """Pressure in the pot: a decay from start towards floor."""
    return floor + (start - floor) * math.exp(-t / tau)


def row(label, numbers, form):
    print(f"  {label:<14}" + " ".join(format(v, form) for v in numbers))


if __name__ == "__main__":
    times = [0, 40, 80, 120, 160, 200]
    for floor in (0.0, 4.0):
        p = [pot(t, floor) for t in times]
        print(f"floor {floor:.0f} mbar")
        row("pressure", p, "8.3f")
        row("rate of ln p", rel_rates(times, p), "8.4f")
        if floor:
            above = [v - floor for v in p]
            row("floor removed", rel_rates(times, above), "8.4f")
```

```text
floor 0 mbar
  pressure      1000.000  135.335   18.316    2.479    0.335    0.045
  rate of ln p   -0.0500  -0.0500  -0.0500  -0.0500  -0.0500
floor 4 mbar
  pressure      1000.000  138.794   22.242    6.469    4.334    4.045
  rate of ln p   -0.0494  -0.0458  -0.0309  -0.0100  -0.0017
  floor removed  -0.0500  -0.0500  -0.0500  -0.0500  -0.0500
```

For the tight pot the rate of ln p is −0.05 in every stretch, as an exponential demands. For the leaking pot it drifts from −0.0494 towards 0, which is the mistaken "worn pump" of Example 3. With the floor removed the old −0.05 is back in every stretch. The program does in three rows what the example did by hand, and it would do the same for a record of three hundred readings.

**Your turn.** The floor of 4 millibars was read off the end of the record. Suppose the record stops too early for that. For a decay towards a level f, the excess over the level shrinks by the same factor in equal times. So for three readings $$p_1$$, $$p_2$$, $$p_3$$ at equal steps of time, $$\tfrac{p_2 - f}{p_1 - f} = \tfrac{p_3 - f}{p_2 - f}$$. Solve this for f. Write a function that returns f, and test it on the leaking pot with the readings at 80, 120 and 160 seconds, and then with the readings at 0, 40 and 80 seconds. How much does the answer move if the middle reading is 0.05 millibars too high? And if the gauge shows only three digits?

<details class="check" markdown="1">
<summary>Solution</summary>

Cross-multiply: $$(p_2 - f)^2 = (p_1 - f)(p_3 - f)$$. Multiplied out, the terms with f² cancel, and

$$f = \frac{p_1\,p_3 - p_2^2}{p_1 + p_3 - 2\,p_2}$$

```python
# Goes below the program above.
def floor_from_three(p1, p2, p3):
    """Level of a decay, from three readings at equal steps of time."""
    return (p1 * p3 - p2 * p2) / (p1 + p3 - 2 * p2)


if __name__ == "__main__":
    late = [pot(t, 4.0) for t in (80, 120, 160)]
    early = [pot(t, 4.0) for t in (0, 40, 80)]
    for name, (p1, p2, p3) in (("late ", late), ("early", early)):
        exact = floor_from_three(p1, p2, p3)
        nudged = floor_from_three(p1, p2 + 0.05, p3)
        rough = floor_from_three(*(float(f"{v:.3g}") for v in (p1, p2, p3)))
        print(f"{name} readings: exact {exact:.3f}, "
              f"middle +0.05 {nudged:.3f}, three digits {rough:.3f}")
```

```text
late  readings: exact 4.000, middle +0.05 3.982, three digits 3.993
early readings: exact 4.000, middle +0.05 3.982, three digits 3.869
```

With exact readings both sets of three give the floor of 4.000. A gauge error of 0.05 in the middle reading moves the answer by 0.018 in either case. Rounding is another matter. The late readings 22.2, 6.47 and 4.33 still give 3.993. The early readings 1,000, 139 and 22.2 give 3.869, because a reading of 139 that is good to half a millibar says very little about a floor of 4. The level of a decay shows in the readings that are near it, and a record that stops early holds it only faintly.

</details>
