---
title: "Exponential Growth and Decay"
description: "What it means that a quantity is multiplied by the same factor in every equal step. You learn to turn percent language into a growth factor, to write and read a·b^t, to see why half a step needs a square root, to use doubling times and half-lives, to change the time unit without the classic mistake, and to recognise decay towards a level that is not zero."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/functions/choosing-a-function/
next:
  - /math/exponentials-and-logarithms/the-number-e/
---

## The problem

A hospital treats thyroid disease with iodine-131. The substance is radioactive, and its activity halves every 8 days. What is left over after a treatment goes into a locked store, and the rule of the house says: the container may leave the store when its activity is below 1% of what it was on the day it went in.

A new technician works out the date. "Half is gone after 8 days. So the other half is gone after 8 more days. The container can leave after 16 days."

It sounds like arithmetic. It is wrong by more than a month. On day 16 the container still has a quarter of its activity, 25 times as much as the rule allows.

{% include figure.html name="exp-iodine" caption="The share of iodine-131 that is left. The dashed line is the technician's picture: the same amount goes in every 8 days. The curve is what happens: the same fraction goes in every 8 days. The two agree on day 0 and day 8 and nowhere else." %}

The technician's mistake is the most common mistake about change, and it is not a slip in the arithmetic. It is the wrong picture. In the technician's picture, 8 days **take away** a fixed amount: 50 points of the 100. In fact 8 days **multiply** what is there by one half. The first 8 days turn 100 into 50. The next 8 days do the same thing to the 50, and leave 25.

The picture of "the same amount in every step" is so natural that people apply it without noticing, to loans, to populations and to forecasts, and are wrong by years. This lesson replaces it, for the cases where it does not belong, with the picture of "the same factor in every step".

**What does a quantity do when each equal step of time multiplies it by the same number, and how do you calculate with it?**

## Building the idea

### Step 1: Two ways to change

Put 1,000 into two accounts. Account A pays 50 a year, every year. Account B pays 5% a year, and 5% of 1,000 is also 50. For one year nobody can tell them apart.

| Year | 0 | 1 | 2 | 3 | 10 | 20 | 50 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A: add 50 each year | 1,000 | 1,050 | 1,100 | 1,150 | 1,500 | 2,000 | 3,500 |
| B: multiply by 1.05 each year | 1,000 | 1,050 | 1,102.50 | 1,157.63 | 1,628.89 | 2,653.30 | 11,467.40 |

In year 2, account B pays 5% of 1,050, which is 52.50, since last year's 50 now earns as well. The difference is 2.50, and it is easy to wave away. After 50 years account B holds more than three times as much as account A.

{% include figure.html name="exp-add-multiply" caption="Both graphs start at 1 and gain 5% of the start in the first step. The line goes on adding that same amount. The curve adds 5% of what is there, and what is there keeps growing." %}

Account A changes in the way of [lesson 1.6](/math/algebra-refresher/lines/): each step **adds** the same amount, and the graph is a line. Account B changes in a new way: each step **multiplies** by the same number. That number, 1.05 here, is the **growth factor** of one step.

You met the two tests for a table in [lesson 3.9](/math/functions/choosing-a-function/). Equal steps with equal **differences** mean a line. Equal steps with equal **ratios** mean an exponential. This stage is about the second kind.

<div class="callout callout-tip" markdown="1">
**The one question to ask.** When a quantity changes, ask: does a step add the same amount, or does it multiply by the same factor? A fixed fee, a fixed speed and a fixed wage per hour add. Interest, populations, radioactive decay, inflation and anything described with "percent per year" multiply. (Cooling is a case of its own, and Step 8 deals with it.)
</div>

### Step 2: The formula

Follow account B and do not multiply anything out.

$$\begin{aligned} &1{,}000 \;\to\; 1{,}000 \cdot 1.05 \;\to\; 1{,}000 \\[4pt] &\quad \cdot 1.05^2 \;\to\; 1{,}000 \cdot 1.05^3 \;\to\; \dots \end{aligned}$$

After t years there are t factors of 1.05. So the amount after t years is $$1{,}000 \cdot 1.05^t$$. Nothing in this depended on the numbers, and the general form has two letters.

$$f(t) = a \cdot b^t$$

- **a** is the **starting value**, the value at $$t = 0$$. No step has been taken, no factor has been applied, and $$b^0 = 1$$.
- **b** is the **growth factor**: what one step of size 1 multiplies the quantity by. It must be positive, and $$b = 1$$ is left out, since then nothing changes.
- **t** counts the steps. It sits in the **exponent**, and that gives the family its name: an **exponential function**.

If $$b > 1$$ the quantity grows: **exponential growth**. If $$0 < b < 1$$ each step leaves less than there was: **exponential decay**.

The iodine is the second case. Count time in periods of 8 days, and call the number of periods n. The start is 100 (percent), and the factor of one period is $$\tfrac{1}{2}$$.

$$A(n) = 100 \cdot \left(\tfrac{1}{2}\right)^n$$

| Periods of 8 days, n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Days | 0 | 8 | 16 | 24 | 32 | 40 | 48 | 56 |
| Percent left | 100 | 50 | 25 | 12.5 | 6.25 | 3.13 | 1.56 | 0.78 |

After 6 periods the activity is still above 1%, and after 7 periods, on day 56, it is below. So the line is crossed somewhere between day 48 and day 56, and day 56 is safe. (The table looks only once every 8 days. Step 4 shows how to look in between, and there you can test that day 53 is still just above 1% and day 54 is below.) The technician's 16 days were wrong by more than a month.

Compare this formula with a power such as $$t^2$$ from Stage 3. In $$t^2$$ the variable is the base and the exponent is fixed. In $$2^t$$ the base is fixed and the variable is the exponent. The two look alike on paper and behave in completely different ways. Lesson 4.6 of this stage is about telling them apart.

### Step 3: From percent to factor and back

Change by a factor is nearly always reported as a percentage, and the first move in every problem is to translate.

"Grows by 5%" means: the new value is the old value plus 5% of the old value.

$$\text{new} = \text{old} + 0.05 \cdot \text{old} = 1.05 \cdot \text{old}$$

"Loses 15%" means: the new value is the old value minus 15% of it, $$\text{new} = \text{old} - 0.15 \cdot \text{old} = 0.85 \cdot \text{old}$$. In general, with the rate r written as a decimal and counted as negative for a loss:

$$b = 1 + r \qquad\qquad r = b - 1$$

| In words | Rate r | Factor b |
| --- | --- | --- |
| grows by 5% | 0.05 | 1.05 |
| grows by 0.3% | 0.003 | 1.003 |
| loses 15% | −0.15 | 0.85 |
| halves | −0.50 | 0.5 |
| doubles (grows by 100%) | 1.00 | 2 |
| triples (grows by 200%) | 2.00 | 3 |
| grows by 250% | 2.50 | 3.5 |
| loses 100% | −1.00 | 0 (all gone in one step) |

Two rows are traps. "Grows **by** 200%" adds twice the old value to the old value, so the factor is 3 and not 2. And a loss of more than 100% is impossible for a quantity that cannot be negative.

Read a factor backwards in the same way. A factor of 0.93 is a loss of 7%. A factor of 1.4 is growth by 40%. A factor of 2.5 is growth by 150%.

The reason for this translation is that **factors multiply, and percentages do not add**. A price that rises by 50% and then falls by 50% is not back where it was. Its factors are 1.5 and 0.5, the product is 0.75, and the price is 25% lower than at the start.

### Step 4: Between the steps

The iodine does not wait for day 8 and then drop. How much is left on day 4, after half a period?

The technician's picture says 75%: half of the loss in half of the time. Test it. Whatever 4 days do, they do it again in the next 4 days, since no 4 days are special for an atom. If 4 days multiplied by 0.75, then 8 days would multiply by $$0.75 \cdot 0.75 = 0.5625$$. But 8 days multiply by 0.5. So 0.75 is wrong.

Call the unknown factor of 4 days c. The same test gives an equation for it.

$$c \cdot c = \tfrac{1}{2} \qquad\text{so}\qquad c = \sqrt{\tfrac{1}{2}} \approx 0.7071$$

{% include figure.html name="exp-half-step" caption="Two steps of 4 days must do together what one step of 8 days does. So the factor of 4 days is the number whose square is one half." %}

On day 4, 70.7% is left, not 75%. The decay is quicker in the first half of the period than in the second, since there is more to decay.

Now look at what happened in the formula. Half a period is $$n = \tfrac{1}{2}$$, and the factor came out as the square root of the base. That is exactly what [lesson 1.2](/math/algebra-refresher/powers-roots-scientific-notation/) said an exponent of one half must mean.

$$\left(\tfrac{1}{2}\right)^{1/2} = \sqrt{\tfrac{1}{2}}$$

There the fractional exponent came from asking what the rules for powers demand. Here it comes from asking what half a step must do. The two questions are the same question. In the same way a third of a step has the factor $$b^{1/3}$$, the cube root, since three of them must give b. And one step **back** in time has the factor $$b^{-1} = \tfrac{1}{b}$$, since it must undo one step forward: 8 days before the container went into the store, its activity was 200.

So the formula $$a \cdot b^t$$ is not only for whole t. It holds for every real number t. To use days instead of periods, write the number of periods as $$\tfrac{t}{8}$$.

$$A(t) = 100 \cdot \left(\tfrac{1}{2}\right)^{t/8} \qquad (t \text{ in days})$$

| Day t | −8 | 0 | 2 | 4 | 8 | 12 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Exponent $$\tfrac{t}{8}$$ | −1 | 0 | $$\tfrac{1}{4}$$ | $$\tfrac{1}{2}$$ | 1 | $$\tfrac{3}{2}$$ | 2 |
| Percent left | 200 | 100 | 84.1 | 70.7 | 50 | 35.4 | 25 |

Each entry needs only square roots. The exponent $$\tfrac{1}{4}$$ is a square root of a square root: $$\sqrt{0.7071} \approx 0.841$$. The exponent $$\tfrac{3}{2}$$ is one whole step and one half step: $$0.5 \cdot 0.7071 \approx 0.354$$.

What about an exponent such as $$\sqrt{2}$$, which is no fraction? The fractions 1.4, 1.41, 1.414 and so on close in on it, and the powers $$b^{1.4}$$, $$b^{1.41}$$, $$b^{1.414}$$ close in on one number. That number is what $$b^{\sqrt{2}}$$ means. A calculator does this without comment, and the careful statement belongs to the stage on limits. For this stage it is enough that the graph has no gaps.

### Step 5: The graph

{% include figure.html name="exp-shapes" caption="Graphs of b^t for five factors b. The solid curves grow. The dashed curves, with the factors one half and one third, decay, and each is the mirror image of the curve for 2 or 3." %}

Every graph of $$a \cdot b^t$$ with $$a > 0$$ has the same five features, and each can be read from the formula.

1. **It crosses the vertical axis at a.** At $$t = 0$$ the value is $$a \cdot b^0 = a$$. In the figure $$a = 1$$, so all five curves meet in the point (0, 1).
2. **It is always above the horizontal axis.** A positive number to any power is positive. The value is never 0 and never negative.
3. **It rises for $$b > 1$$ and falls for $$0 < b < 1$$**, and it does so on its whole domain. There are no turning points.
4. **On one side it comes as close to the axis as you like.** For decay, that is the right side. The horizontal axis is an **asymptote** in the sense of [lesson 3.7](/math/functions/rational-functions/): the graph approaches it and does not reach it.
5. **It bends upwards everywhere.** Growth gets steeper as it goes. Decay gets flatter.

The domain is all real numbers, and the range is all positive numbers, $$(0, \infty)$$.

The mirror images in the figure are a rule of powers that you can see: $$\left(\tfrac{1}{2}\right)^t = 2^{-t}$$. Decay with the factor $$\tfrac{1}{b}$$ is growth with the factor b, run backwards in time. In the language of [lesson 3.3](/math/functions/transformations/), replacing t by −t reflects the graph in the vertical axis.

Feature 2 has a practical side. In the model, the iodine is never completely gone. The honest question is never "when is it gone?" It is "when is it below the level that matters?" That is why the rule of the house names a level, 1%.

### Step 6: Doubling time and half-life

Here is the property that makes exponentials easy to think about. Take $$f(t) = 5 \cdot 2^{t/3}$$ and look at the times 0, 3, 6 and 9.

{% include figure.html name="exp-doubling" caption="The function 5 · 2^(t/3). Each step of 3 to the right doubles the height, wherever the step starts." %}

It takes 3 units of time to get from 5 to 10. It takes 3 again to get from 10 to 20, and 3 again from 20 to 40. The time to double does not depend on where you start. It is a property of the whole curve, and it has a name: the **doubling time**. For decay the matching number is the **half-life**: the time in which the quantity falls to half, from any starting moment.

A linear quantity has nothing like it. Account A of Step 1 needed 20 years to double from 1,000 to 2,000, and it needs 40 more to double again.

When the doubling time T or the half-life H is known, the formula can be written down at once.

$$f(t) = a \cdot 2^{t/T} \qquad\qquad f(t) = a \cdot \left(\tfrac{1}{2}\right)^{t/H}$$

The exponent $$\tfrac{t}{T}$$ counts how many doubling times have passed. This is the form that the iodine formula already had, with $$H = 8$$ days.

Two facts about powers of 2 are worth carrying in your head.

- $$2^{10} = 1{,}024$$, a little over a thousand. **Ten doublings multiply by about a thousand, and ten half-lives leave about a thousandth.** Twenty doublings give about a million.
- To get below 1% you need a power of 2 above 100. $$2^6 = 64$$ is too small and $$2^7 = 128$$ is enough. So it takes 7 half-lives, as the table in Step 2 found.

What is the doubling time of a quantity that grows by a given percentage in each step? For 5% it is the t with $$1.05^t = 2$$. The unknown sits in the exponent, and solving such an equation exactly needs the logarithm of lesson 4.3. For now, bracket it: $$1.05^{14} \approx 1.98$$ and $$1.05^{15} \approx 2.08$$, so the doubling time is a little over 14 years.

There is an old shortcut for this, the **rule of 70**.

$$\text{doubling time} \approx \frac{70}{\text{growth in percent per step}}$$

| Growth per step | 1% | 2% | 3.5% | 5% | 7% | 10% | 20% | 50% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Rule of 70 | 70 | 35 | 20 | 14 | 10 | 7 | 3.5 | 1.4 |
| True doubling time | 69.7 | 35.0 | 20.1 | 14.2 | 10.2 | 7.3 | 3.8 | 1.7 |

The rule is very good for small rates and drifts for large ones. Take it as an observation for now. Lesson 4.5 shows where the 70 comes from, and why the rule must drift.

### Step 7: Changing the time unit

A fund grows by 6% a year. By how much does it grow in a month?

The answer that everyone gives first is 0.5%, a twelfth of 6%. It is the technician's mistake again, in different clothes: it splits the **amount** of change evenly over the year. Test it as in Step 4. Twelve months with the factor 1.005 give $$1.005^{12} \approx 1.0617$$, which is 6.17% and not 6%.

The right question is: which monthly factor m, applied 12 times, gives 1.06?

$$m^{12} = 1.06 \qquad\text{so}\qquad m = 1.06^{1/12} \approx 1.00487$$

The fund grows by 0.487% a month. That is a little less than 0.5%, since each month's gain also earns in the months after it.

The rule has one line: **to change the size of the step, raise the factor to a power. Never multiply or divide the percentage.**

| From | To | Operation | Example |
| --- | --- | --- | --- |
| factor b per step | factor for k steps | $$b^k$$ | 1% a month is $$1.01^{12} \approx 1.1268$$ a year: 12.68%, not 12% |
| factor b per step | factor for $$\tfrac{1}{k}$$ of a step | $$b^{1/k}$$ | 6% a year is $$1.06^{1/12} \approx 1.00487$$ a month: 0.487%, not 0.5% |

The same move turns a doubling time into a factor. "Doubles every 3 days" has the daily factor $$2^{1/3} \approx 1.26$$. The quantity grows by 26% a day, not by 33%.

For small rates and few steps the difference between the right and the wrong way is small: 0.487% against 0.5%. That is why the wrong way survives. Over many steps or with large rates it is large: 12 months at 10% a month are a factor of $$1.1^{12} \approx 3.14$$, growth by 214%, not by 120%.

### Step 8: Decay towards a level

A cup of coffee at 90 °C stands in a room at 20 °C. Its temperature falls quickly at first and then ever more slowly. That is the shape of exponential decay. But the temperature will not go to 0 °C. It will go to 20 °C and stay there.

The fix is to ask what it is that decays. It is not the temperature. It is the **gap** between the coffee and the room: 70 degrees at the start, then less and less. The gap is what gets multiplied by the same factor in every equal step, and the temperature is the level plus the gap.

$$T(t) = L + a \cdot b^t \qquad (0 < b < 1)$$

Here L is the **level** that the quantity approaches, and a is the gap at the start. In the language of lesson 3.3 this is the graph of $$a \cdot b^t$$ shifted up by L, and the asymptote has moved with it from 0 to L.

{% include figure.html name="exp-level" caption="Decay towards a level from above, and from below. In both, the gap to the level is an ordinary decaying exponential." %}

The same idea covers a quantity that **rises** towards a level, such as a battery on a charger or a cold drink warming up. The gap is then below the level, and the formula is $$L - a \cdot b^t$$.

To recognise this in a table of readings, **subtract the level first, and then test the ratios**. The readings themselves will not have constant ratios. Example 3 below shows what goes wrong if you forget.

Pure decay to zero is the special case $$L = 0$$. It fits when "nothing left" is where the process ends: atoms of a radioactive substance, a drug in the blood, the charge in a capacitor that is short-circuited.

## Why it works

**Equal steps, equal factors.** Everything in this lesson follows from one calculation. Take $$f(t) = a \cdot b^t$$ and move on by a step h from any time t.

$$\frac{f(t + h)}{f(t)} = \frac{a \cdot b^{t + h}}{a \cdot b^t} = b^h$$

The t has dropped out. A step of length h multiplies the quantity by $$b^h$$, whenever it is taken and however much there is. This is the precise form of "the same factor in every equal step", and it is the rule $$b^{t+h} = b^t \cdot b^h$$ of lesson 1.2 read as a statement about time.

**Why the doubling time is constant.** Let T be a time with $$b^T = 2$$. By the calculation above with $$h = T$$, $$f(t + T) = 2 \cdot f(t)$$ for every t. The same T works at every moment. For a half-life, replace the 2 by one half.

**Why half a step is a square root.** Put $$h = \tfrac{1}{2}$$ twice: two half steps multiply by $$b^{1/2} \cdot b^{1/2} = b^1$$. So $$b^{1/2}$$ is forced to be the positive number whose square is b. Nothing else would make two half steps equal to one whole step.

**Why multiplying wins against adding.** In one step, the quantity changes by

$$f(t + 1) - f(t) = a \cdot b^{t+1} - a \cdot b^t = (b - 1) \cdot f(t)$$

The change in a step is a fixed fraction, $$b - 1$$, of the **present value**. More present value means a larger change, and a larger change means still more value. A line gains the same amount in every step, however large it has become. So a growing exponential overtakes every line in the end, however slow its start. Problem 11 shows that $$2^n$$ overtakes $$n^3$$ as well, and its argument works for every other power.

**Why the value is never zero.** The factor b is positive, and a product of positive numbers is positive. A decaying exponential gets below every positive level sooner or later, and it reaches none of them in the sense of touching 0.

This sentence, "the change is proportional to the amount that is there", is the real definition of the family. It is why exponentials appear wherever each unit of a quantity acts by itself: each atom decays without looking at the others, each cell divides, each unit of money earns interest. It is also the first differential equation of this track, and Stage 15 starts from it.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** If you forget whether half a half-life leaves 75% or 71%, or whether 6% a year is 0.5% a month, ask one question: what must two half steps, or twelve month steps, give together? They must give the whole step, and factors multiply. Every formula of this lesson comes out of that.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The age of a wooden beam

Living wood takes up carbon-14 from the air. When the tree is cut, no more comes in, and the carbon-14 that is there decays with a half-life of 5,730 years. A laboratory measures how much carbon-14 a piece of old wood has, as a share of what living wood has.

(a) A beam from a burial site has 25% of the carbon-14 of living wood. How old is it? (b) A second beam has 71%. How old is it? (c) What share is left in wood that is 20,000 years old?

**Asked.** Two ages from two shares, and one share from an age.

**Plan.** Decay to zero with a known half-life: the share after t years is $$\left(\tfrac{1}{2}\right)^{t/5730}$$. In (a) and (b), find how many half-lives give the share. In (c), count the half-lives and take the power.

**Work.**

(a) $$25\% = \tfrac{1}{4} = \left(\tfrac{1}{2}\right)^2$$. Two half-lives have passed: $$2 \cdot 5{,}730 = 11{,}460$$ years.

(b) 71% lies between 100% and 50%, so less than one half-life has passed. It is not half of one in the technician's sense, since that would be 75%. But $$\left(\tfrac{1}{2}\right)^{1/2} = \sqrt{0.5} \approx 0.707$$, and that is 71% to two figures. So half a half-life has passed: $$\tfrac{1}{2} \cdot 5{,}730 = 2{,}865$$ years.

(c) $$\tfrac{20{,}000}{5{,}730} \approx 3.49$$ half-lives, very nearly three and a half. Three half-lives leave $$\tfrac{1}{8} = 0.125$$. Half a half-life more multiplies by 0.707.

$$0.125 \cdot 0.707 \approx 0.088$$

**Close.** **Check.** In (b), 2,865 years is less than one half-life and the share is above 50%. In (c), 3.49 half-lives lie between 3 and 4, and 8.8% lies between 12.5% and 6.25%. A calculator gives $$0.5^{3.49} \approx 0.089$$.

**Answer:** the first beam is about 11,460 years old and the second about 2,900 years. Wood that is 20,000 years old still has about 9% of its carbon-14. The method reads ages from shares for as long as the share can be measured, and after ten half-lives, 57,300 years, only a thousandth is left.

### Example 2: A city runs out of water

A city uses 40 million cubic metres of water a year. The use grows by 3.5% a year. The supply can deliver 100 million cubic metres a year. A planner writes: "3.5% of 40 is 1.4. We have 60 to spare, and $$60 / 1.4 \approx 43$$, so the supply is enough for 43 years." When is the limit really reached?

**Asked.** The year in which the use reaches 100.

**Plan.** "Grows by 3.5% a year" is a factor of 1.035 a year, so the use is $$40 \cdot 1.035^t$$. Find the t at which this reaches 100. Without logarithms: use the doubling time to get close, and then bracket.

<details class="check" markdown="1">
<summary>Your move: by what factor must the use grow, and how many doubling times is that roughly? Then open.</summary>

From 40 to 100 is a factor of $$\tfrac{100}{40} = 2.5$$. That is more than one doubling and less than two.

The rule of 70 gives the doubling time: $$\tfrac{70}{3.5} = 20$$ years. So the answer is more than 20 years and less than 40.

</details>

<details class="check" markdown="1">
<summary>Your move: the use has doubled to about 80 after 20 years. Bracket the rest. Then open.</summary>

After 20 years the factor is $$1.035^{20} \approx 1.990$$, and the use is about 79.6. The factor still needed is

$$\frac{2.5}{1.990} \approx 1.256$$

Powers of 1.035: $$1.035^6 \approx 1.229$$ and $$1.035^7 \approx 1.272$$. The first is too small and the second is enough. So the limit is passed between year 26 and year 27.

| Year | 20 | 26 | 27 |
| --- | --- | --- | --- |
| Use, $$40 \cdot 1.035^t$$ | 79.6 | 97.8 | 101.3 |

</details>

<details class="check" markdown="1">
<summary>Your move: close. Check, answer, and say what the planner did wrong. Then open.</summary>

**Check.** $$40 \cdot 1.035^{27} = 40 \cdot 2.5316 \approx 101.3$$, just over 100, and the year before is just under. The answer lies between one and two doubling times, as predicted.

**Answer:** the use reaches the limit during the 27th year, not after 43 years. The planner added 1.4 a year, which is 3.5% of today's use. But in year 20 the use is 80, and 3.5% of 80 is 2.8 a year. The planner treated growth by a factor as growth by an amount, and lost 16 years of warning.

{% include figure.html name="exp-reservoir" caption="The planner's line and the curve start together and agree again after the first year. The line needs 43 years to reach the limit. The curve needs 27." %}

</details>

### Example 3: Off the happy path. The coffee that got colder than the room

A cup of coffee stands in a room at 20 °C. Its temperature is read every 5 minutes.

| Minutes | 0 | 5 | 10 | 15 |
| --- | --- | --- | --- | --- |
| Temperature (°C) | 90 | 76 | 64.8 | 55.8 |

Find a formula for the temperature, and predict the temperature after one hour.

**Asked.** A model for the readings, and its value at 60 minutes.

**Plan.** The readings fall, and fall more slowly each time. That looks like exponential decay. Test it before you fit it: equal steps, so look at the ratios.

Here is the plan. Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**The wrong turn.** The ratios of the readings are

$$\frac{76}{90} \approx 0.844 \qquad \frac{64.8}{76} \approx 0.853 \qquad \frac{55.8}{64.8} \approx 0.861$$

They are close to each other, and it is tempting to say "about 0.85, near enough" and to write $$T = 90 \cdot 0.844^{t/5}$$. One hour is 12 steps, and the prediction is

$$90 \cdot 0.844^{12} \approx 90 \cdot 0.131 \approx 11.8 \text{ °C}$$

The coffee would be 8 degrees colder than the room it stands in. A cup of coffee is not a refrigerator. The model is wrong.

*How to notice:* two signs were there before the absurd prediction. The ratios are not scattered around a value, as measuring errors would be. They **drift** one way: 0.844, 0.853, 0.861. And a pure exponential decays towards 0, while this quantity has a level that it cannot pass, the room.

**Work.** Subtract the level, and test again. The gaps to the room are

| Minutes | 0 | 5 | 10 | 15 |
| --- | --- | --- | --- | --- |
| Gap to 20 °C | 70 | 56 | 44.8 | 35.8 |

$$\frac{56}{70} = 0.800 \qquad \frac{44.8}{56} = 0.800 \qquad \frac{35.8}{44.8} \approx 0.799$$

The ratios are constant. The gap decays with the factor 0.8 in every 5 minutes, from a start of 70.

$$T(t) = 20 + 70 \cdot 0.8^{t/5} \qquad (t \text{ in minutes})$$

After one hour: $$0.8^{12} \approx 0.0687$$, and $$T(60) = 20 + 70 \cdot 0.0687 \approx 24.8$$ °C.

{% include figure.html name="exp-coffee" caption="Both curves pass close to the four readings. The dashed one treats the readings as decaying to zero and falls through the room temperature. The solid one lets the gap to the room decay." %}

**Check.** The model gives back the readings: $$20 + 70 \cdot 0.8 = 76$$, $$20 + 70 \cdot 0.64 = 64.8$$, and $$20 + 70 \cdot 0.512 = 55.84$$. Its prediction lies between the room and the last reading, where it has to be.

**Answer:** $$T(t) = 20 + 70 \cdot 0.8^{t/5}$$, and about 25 °C after an hour. Over the 15 minutes that were measured, the two models differ by less than two degrees. Over an hour they differ by 13 degrees, and one of them is impossible. A model is tested hardest where it is extended, and the level is the first thing to ask about.

</details>

## What people get wrong

- **"Half is gone in one half-life, so all is gone in two."** Each half-life halves what is **left**. Two half-lives leave a quarter, and seven are needed to get below 1%. *How to notice:* say what the step does to the present amount, not to the starting amount.
- **"5% a year for 10 years is 50%."** It is $$1.05^{10} \approx 1.63$$, growth by 63%. *How to notice:* you added percentages that were taken of different amounts. Multiply the factors.
- **"Up 50% and then down 50% is back to the start."** The factors are 1.5 and 0.5, and their product is 0.75. *How to notice:* the 50% that comes off is taken from a larger amount than the 50% that went on.
- **"6% a year is 0.5% a month."** The monthly factor is $$1.06^{1/12}$$, which is 0.487%. *How to notice:* apply your monthly factor 12 times and see whether the yearly factor comes back.
- **"Grows by 200% means it doubles."** It triples. Growth **by** 200% has the factor $$1 + 2 = 3$$. Growth **to** 200% has the factor 2. *How to notice:* read the small word, "by" or "to", and write the factor down before anything else.
- **"Exponential means fast."** The word says **how** a quantity grows, by a constant factor. It says nothing about speed. A quantity with the factor 1.001 a year is exponential and takes 700 years to double. *How to notice:* ask for the factor and the size of the step. Without both, "exponential" carries no number.
- **"A curve that falls and levels off decays to zero."** It decays to its level, which may be a room temperature, a background reading or a minimum charge. *How to notice:* ratios of the readings that drift in one direction, and a prediction that passes a value the quantity cannot pass.
- **"The model says the amount is never zero, so some iodine is there for ever."** The model describes a very large number of atoms. When only a few are left, they decay one at a time and at random, and the smooth curve no longer describes them. *How to notice:* ask whether the quantity comes in units that cannot be split.

## Your turn

Thirteen problems. In each one, write the factor down before anything else. A calculator is for the powers and roots only.

### Warm-up

**1.** Translate between words and factors. (a) A rent grows by 12% a year. (b) A glacier loses 4% of its ice a year. (c) A factor of 1.6 per step. (d) A factor of 0.25 per step. (e) A quantity that triples in each step: the factor, and the growth in percent. (f) A price that rises by 20% and then falls by 20%: the overall factor, and the overall change in percent.

<details class="check" markdown="1">
<summary>Solution</summary>

Use $$b = 1 + r$$, with r negative for a loss.

(a) $$1 + 0.12 = 1.12$$. (b) $$1 - 0.04 = 0.96$$. (c) $$1.6 - 1 = 0.6$$: growth by 60%. (d) $$0.25 - 1 = -0.75$$: a loss of 75%. (e) The factor is 3, and $$3 - 1 = 2$$: growth by 200%. (f) The factors multiply: $$1.2 \cdot 0.8 = 0.96$$, a loss of 4%.

**Check.** For (f), start from 100: up 20% gives 120, and 20% of 120 is 24, which leaves 96.

**Answer:** 1.12, 0.96, growth by 60%, a loss of 75%, factor 3 and growth by 200%, factor 0.96 and a loss of 4%. The last one is not zero, since the fall is taken from the larger amount.

</details>

**2.** Let $$f(t) = 200 \cdot 1.5^t$$ and $$g(t) = 64 \cdot \left(\tfrac{3}{4}\right)^t$$. (a) Find $$f(0)$$, $$f(1)$$, $$f(2)$$, $$f(3)$$ and $$f(-1)$$. (b) Find $$g(0)$$, $$g(1)$$, $$g(2)$$ and $$g(3)$$. (c) Which of the two grows? What is the first whole number t with $$f(t) > 1{,}000$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiply by 1.5 for each step forward, and divide by 1.5 for the step back: 200, 300, 450, 675, and $$f(-1) = \tfrac{200}{1.5} \approx 133.3$$.

(b) Multiply by $$\tfrac{3}{4}$$ each time: 64, 48, 36, 27.

(c) f grows, since $$1.5 > 1$$, and g decays, since $$\tfrac{3}{4} < 1$$. The next value of f is $$675 \cdot 1.5 = 1{,}012.5$$, so $$t = 4$$.

**Check.** The ratios of neighbours are constant: $$\tfrac{300}{200} = \tfrac{450}{300} = \tfrac{675}{450} = 1.5$$, and $$\tfrac{48}{64} = \tfrac{36}{48} = \tfrac{27}{36} = 0.75$$.

**Answer:** f takes the values 200, 300, 450, 675 and about 133.3 one step before the start. g takes the values 64, 48, 36, 27. f grows and first passes 1,000 at $$t = 4$$.

</details>

**3.** Without a calculator. For $$h(t) = 80 \cdot 4^t$$, find $$h\left(\tfrac{1}{2}\right)$$, $$h(-1)$$, $$h\left(\tfrac{3}{2}\right)$$ and $$h\left(-\tfrac{1}{2}\right)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Half a step has the factor $$4^{1/2} = \sqrt{4} = 2$$.

- $$h\left(\tfrac{1}{2}\right) = 80 \cdot 2 = 160$$.
- $$h(-1) = 80 \cdot 4^{-1} = \tfrac{80}{4} = 20$$.
- $$h\left(\tfrac{3}{2}\right)$$ is three half steps: $$80 \cdot 2^3 = 640$$.
- $$h\left(-\tfrac{1}{2}\right)$$ is half a step back: $$\tfrac{80}{2} = 40$$.

**Check.** In steps of one half, the values run 20, 40, 80, 160, 320, 640 from $$t = -1$$ to $$t = \tfrac{3}{2}$$. Each is twice the one before, as half steps of a function with the factor 4 must be.

**Answer:** 160, 20, 640 and 40.

</details>

**4.** Write a formula for each quantity, and use it. (a) A culture has 3,000 yeast cells, and the number grows by 40% an hour. How many are there after 2 hours? (b) A forest covers 2.5 million hectares and loses 3% of its area a year. What is left after 7 years? (c) A patient is given a tracer, technetium-99m, with an activity of 800 megabecquerels. Its half-life is 6 hours. What is the activity after 24 hours, and after 3 hours? (d) Five people know a rumour, and the number who know it triples every 2 days. How many know it after 6 days?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Factor 1.4 an hour: $$N(t) = 3{,}000 \cdot 1.4^t$$. $$N(2) = 3{,}000 \cdot 1.96 = 5{,}880$$.

(b) Factor 0.97 a year: $$F(t) = 2.5 \cdot 0.97^t$$. $$0.97^7 \approx 0.808$$, so $$F(7) \approx 2.02$$ million hectares.

(c) Half-life 6 hours: $$A(t) = 800 \cdot \left(\tfrac{1}{2}\right)^{t/6}$$. After 24 hours, 4 half-lives: $$\tfrac{800}{16} = 50$$. After 3 hours, half a half-life: $$800 \cdot 0.7071 \approx 566$$.

(d) A factor of 3 for every 2 days: $$R(t) = 5 \cdot 3^{t/2}$$. After 6 days, three such steps: $$5 \cdot 27 = 135$$.

**Check.** Each formula gives its starting value at $$t = 0$$. In (b), seven losses of 3% are a little less than 21% together, and 2.02 is 19% below 2.5. In (c), 566 is not 600: half a half-life leaves 70.7%, not 75%.

**Answer:** 5,880 cells, about 2.02 million hectares, 50 and about 566 megabecquerels, and 135 people.

</details>

**5.** Each function is exponential, $$f(t) = a \cdot b^t$$. Find a and b. (a) $$f(0) = 12$$ and $$f(3) = 96$$. (b) $$f(2) = 45$$ and $$f(4) = 405$$. (c) $$f(1) = 60$$ and $$f(3) = 15$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Divide the two values. The a cancels, and a power of b is left.

(a) $$a = f(0) = 12$$. Three steps multiply by $$\tfrac{96}{12} = 8$$, so $$b^3 = 8$$ and $$b = 2$$.

(b) Two steps multiply by $$\tfrac{405}{45} = 9$$, so $$b^2 = 9$$ and $$b = 3$$. The other solution, −3, is not allowed, since a growth factor is positive. Then $$a \cdot 3^2 = 45$$ gives $$a = 5$$.

(c) Two steps multiply by $$\tfrac{15}{60} = \tfrac{1}{4}$$, so $$b = \tfrac{1}{2}$$. Then $$a \cdot \tfrac{1}{2} = 60$$ gives $$a = 120$$.

**Check.** (a) $$12 \cdot 2^3 = 96$$. (b) $$5 \cdot 3^4 = 405$$. (c) $$120 \cdot \left(\tfrac{1}{2}\right)^3 = 15$$.

**Answer:** (a) $$12 \cdot 2^t$$, (b) $$5 \cdot 3^t$$, (c) $$120 \cdot \left(\tfrac{1}{2}\right)^t$$. Two points fix an exponential, as two points fix a line.

</details>

### In the wild

**6.** Water lilies spread on a pond. The area they cover doubles every day, and on day 30 the whole pond is covered. (a) On which day is half the pond covered? (b) What share is covered on day 20? (c) Which is the first day with more than 1% covered? (d) The keeper of the pond decides to act when a quarter is covered. How many days are then left?

<details class="check" markdown="1">
<summary>Solution</summary>

Work backwards from day 30. Each day back halves the cover, so the share on day d is $$\left(\tfrac{1}{2}\right)^{30 - d}$$.

(a) One day back: day 29.

(b) Ten days back: $$\left(\tfrac{1}{2}\right)^{10} = \tfrac{1}{1{,}024}$$, about 0.1%.

(c) $$\left(\tfrac{1}{2}\right)^6 \approx 1.56\%$$ and $$\left(\tfrac{1}{2}\right)^7 \approx 0.78\%$$. Six days back is the first day above 1%: day 24.

(d) A quarter is two days back: day 28. Two days are left.

**Check.** Forwards from day 24: 1.56, 3.1, 6.25, 12.5, 25, 50, 100 percent on days 24 to 30.

**Answer:** day 29, about a thousandth, day 24, and two days. For twenty-three of the thirty days less than 1% of the pond is covered, and a keeper who waits for a clear sign has two days. Half of the whole growth happens on the last day.

</details>

**7.** In a healthy adult the amount of caffeine in the body halves about every 5 hours. A cup of coffee has 120 mg. Take the caffeine to be in the body at once. (a) After one cup at 3 pm, how much caffeine is left at 8 pm, at 10:30 pm and at 1 am? (b) After one cup at 8 am and one at 1 pm, how much is in the body at 6 pm? (c) A friend says: "Half is gone after 5 hours, so after 10 hours I am free of caffeine." How much is left after 10 hours, and after how many hours is less than 1 mg left?

<details class="check" markdown="1">
<summary>Solution</summary>

The amount from one cup is $$120 \cdot \left(\tfrac{1}{2}\right)^{t/5}$$ after t hours.

(a) 8 pm is one half-life: 60 mg. 10:30 pm is 7.5 hours, one and a half half-lives: $$120 \cdot 0.5 \cdot 0.7071 \approx 42.4$$ mg. 1 am is two half-lives: 30 mg.

(b) Each cup decays by itself, and the amounts add. The first cup has had 10 hours: 30 mg. The second has had 5 hours: 60 mg. Together 90 mg.

(c) After 10 hours, a quarter is left: 30 mg, as much as in a quarter of a cup. For less than 1 mg, the cup must be divided by more than 120. $$2^6 = 64$$ is too little and $$2^7 = 128$$ is enough: 7 half-lives, 35 hours. Then $$\tfrac{120}{128} \approx 0.94$$ mg is left.

**Check.** The value at 10:30 pm lies between those at 8 pm and at 1 am, and it is not their average of 45. It is the number whose square is their product: $$42.4^2 \approx 1{,}800 = 60 \cdot 30$$.

**Answer:** 60 mg, about 42 mg and 30 mg. Two cups leave 90 mg at 6 pm. After 10 hours a quarter of a cup is still there, and it takes 35 hours to get below 1 mg.

</details>

**8.** Two countries each produce 100 units per person today. In one, production grows by 2% a year, and in the other by 7% a year. (a) Use the rule of 70 for the two doubling times. (b) By the rule, how many times larger is each after 70 years? (c) The exact factors are $$1.02^{70} \approx 4.00$$ and $$1.07^{70} \approx 114$$. Which estimate was off, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{70}{2} = 35$$ years and $$\tfrac{70}{7} = 10$$ years.

(b) In 70 years the first doubles twice: a factor of $$2^2 = 4$$. The second doubles 7 times: a factor of $$2^7 = 128$$.

(c) The first estimate is right to three figures. The second says 128, and the exact factor is 114. The rule of 70 drifts for larger rates: the true doubling time at 7% is 10.2 years, as the table in Step 6 shows, not 10. Then 70 years hold $$\tfrac{70}{10.24} \approx 6.8$$ doublings and not 7, and $$2^{6.8}$$ is about 114. An error of 2% in the doubling time has become an error of 12% in the result, since it is repeated in every doubling.

**Check.** $$1.07^{10} \approx 1.967$$, a little less than 2, so seven such decades give a little less than $$2^7$$: $$1.967^7 \approx 114$$.

**Answer:** 35 and 10 years. After 70 years the first country produces 4 times as much per person and the second about 114 times as much. A gap of five percentage points has become a factor of about 28 between them within one lifetime.

</details>

**9.** Change the time unit. (a) The orders of a shop grow by 0.8% a week. The owner tells a bank: "That is $$52 \cdot 0.8 = 41.6\%$$ a year." What is the growth in a year? (b) A phone battery loses 20% of its capacity in a year. What does it lose in a month? (c) The number of bacteria in warm milk triples every 2 hours. By what percentage does it grow in one hour?

<details class="check" markdown="1">
<summary>Solution</summary>

Raise the factor to a power. Do not multiply or divide the percentage.

(a) The weekly factor is 1.008, and a year has 52 weeks: $$1.008^{52} \approx 1.513$$. Growth by 51.3% a year, not 41.6%.

(b) The yearly factor is 0.8. The monthly factor is $$0.8^{1/12} \approx 0.9816$$: a loss of 1.84% a month, not $$\tfrac{20}{12} \approx 1.67\%$$.

(c) Two hours have the factor 3, so one hour has $$3^{1/2} = \sqrt{3} \approx 1.732$$: growth by 73% an hour. Growth by 200% in two hours is not growth by 100% in one.

**Check.** Run each one backwards. $$0.9816^{12} \approx 0.800$$. $$1.732^2 \approx 3.00$$. And the 52nd root of 1.513 is 1.008.

**Answer:** 51.3% a year, 1.84% a month, and 73% an hour. When the steps are joined, growth comes out larger than the sum of the percentages. When a step is split, each part is smaller in percent than the even share for growth, and larger than the even share for a loss.

</details>

**10.** Find the mistake. A report says: "The town has 20,000 people and grows by 10% a year. Ten years of 10% are 100%, so in ten years it will have doubled to 40,000." (a) What does the model give for ten years from now? (b) In which year does the town pass 40,000? (c) Name the mistake in one sentence.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The factor is 1.1 a year: $$20{,}000 \cdot 1.1^{10} \approx 20{,}000 \cdot 2.594 \approx 51{,}900$$.

(b) $$1.1^7 \approx 1.949$$ gives about 38,970, and $$1.1^8 \approx 2.144$$ gives about 42,870. The town passes 40,000 during the 8th year.

(c) The report added ten times 10% of **today's** population, while each year's 10% is taken of that year's population, which is larger every year.

**Check.** The rule of 70 gives a doubling time of $$\tfrac{70}{10} = 7$$ years, and the table in Step 6 gives 7.3. Both agree with "during the 8th year" and not with "after 10 years".

**Answer:** about 51,900 people after ten years, 11,900 more than the report says. The town doubles in a little over 7 years. The report treated a factor as an added amount.

</details>

### Stretch

**11.** An exponential against a power. (a) Make a table of $$2^n$$ and $$n^3$$ for $$n = 1$$ to 12. For which of these n is $$2^n > n^3$$? (b) Going from n to $$n + 1$$ multiplies $$2^n$$ by 2. Show that it multiplies $$n^3$$ by $$\left(1 + \tfrac{1}{n}\right)^3$$, and that this is less than 2 for every $$n \geq 4$$. (c) Explain why $$2^n > n^3$$ for every whole number $$n \geq 10$$. (d) One program needs $$n^3$$ steps for an input of size n, and another needs $$2^n$$. A computer does $$10^9$$ steps a second. How long does each take for $$n = 100$$? Use $$2^{10} \approx 10^3$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $$2^n$$ | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1,024 | 2,048 | 4,096 |
| $$n^3$$ | 1 | 8 | 27 | 64 | 125 | 216 | 343 | 512 | 729 | 1,000 | 1,331 | 1,728 |

$$2^n$$ is larger at $$n = 1$$, then smaller from 2 to 9, and larger again from 10 on.

(b) $$\dfrac{(n + 1)^3}{n^3} = \left(\dfrac{n + 1}{n}\right)^3 = \left(1 + \dfrac{1}{n}\right)^3$$. At $$n = 4$$ this is $$1.25^3 \approx 1.953$$, which is less than 2. For larger n, $$\tfrac{1}{n}$$ is smaller, so the cube is smaller still.

(c) At $$n = 10$$ the exponential is ahead: $$1{,}024 > 1{,}000$$. In each step after that, the larger number is multiplied by 2 and the smaller one by less than 2. So the larger stays the larger, step after step, and its lead grows.

(d) $$100^3 = 10^6$$ steps take $$\tfrac{10^6}{10^9}$$ of a second, a thousandth of a second. $$2^{100} = \left(2^{10}\right)^{10} \approx \left(10^3\right)^{10} = 10^{30}$$ steps take $$10^{21}$$ seconds. A year has about $$3.2 \times 10^7$$ seconds, so that is about $$3 \times 10^{13}$$ years.

**Check.** In (b), the factor at $$n = 3$$ is $$\left(\tfrac{4}{3}\right)^3 \approx 2.37$$, above 2, and indeed $$n^3$$ is still pulling ahead there: from 27 against 8 to 64 against 16. In (d), the universe is about $$1.4 \times 10^{10}$$ years old, so the second program needs over two thousand times that.

**Answer:** $$2^n$$ is larger for $$n = 1$$ and for every $$n \geq 10$$. A step multiplies the power by a factor that sinks towards 1, and the exponential by a factor that stays at 2. For $$n = 100$$ the first program needs a millisecond, and the second cannot finish. The argument in (c) is a proof by induction, which lesson 5.5 makes formal.

</details>

**12.** (a) Prove: if $$f(t) = a \cdot b^t$$, then $$f(t)^2 = f(t - h) \cdot f(t + h)$$ for every t and every h. (b) An exponential function with positive values has $$f(2) = 12$$ and $$f(6) = 27$$. Find $$f(4)$$, then $$f(0)$$ and $$f(8)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Work out the right side with the rule for a product of powers.

$$\begin{aligned} f(t - h) \cdot f(t + h) &= a\,b^{t - h} \cdot a\,b^{t + h} \\[4pt] &= a^2\,b^{(t - h) + (t + h)} \\[4pt] &= a^2\,b^{2t} \end{aligned}$$

The exponents were added, and the h has gone. What is left is a square: $$a^2\,b^{2t} = \left(a\,b^t\right)^2 = f(t)^2$$.

(b) Use (a) with $$t = 4$$ and $$h = 2$$: $$f(4)^2 = f(2) \cdot f(6) = 12 \cdot 27 = 324$$. The values are positive, so $$f(4) = 18$$.

Two units of time multiply by $$\tfrac{18}{12} = 1.5$$. So $$f(0) = \tfrac{12}{1.5} = 8$$ and $$f(8) = 27 \cdot 1.5 = 40.5$$.

**Check.** The five values 8, 12, 18, 27, 40.5 at $$t = 0, 2, 4, 6, 8$$ have the constant ratio 1.5. And 18 is not the average of 12 and 27, which is 19.5.

**Answer:** $$f(4) = 18$$, $$f(0) = 8$$ and $$f(8) = 40.5$$. The value in the middle of two times is the square root of the product of the two values. This is called their geometric mean, and it does for an exponential what the average does for a line.

</details>

**13.** A metal part comes out of an oven and cools in a workshop. Its temperature is read every 10 minutes: 80, 50 and 35 °C. (a) Show that the readings do not fit decay to zero. (b) Assume decay towards a level, $$T = L + a \cdot b^t$$. Find the level L. (c) Predict the next two readings. (d) If only the first two readings, 80 and 50, had been taken, which levels would be possible?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{50}{80} = 0.625$$ and $$\tfrac{35}{50} = 0.7$$. The ratios are not equal.

(b) The gaps $$80 - L$$, $$50 - L$$ and $$35 - L$$ must have equal ratios. By problem 12, the middle gap squared is then the product of the outer two.

$$(50 - L)^2 = (80 - L)(35 - L)$$

$$2{,}500 - 100L + L^2 = 2{,}800 - 115L + L^2$$

The $$L^2$$ cancels: $$15L = 300$$, so $$L = 20$$. The gaps are 60, 30 and 15, with the factor $$\tfrac{1}{2}$$ in every 10 minutes.

(c) The next gaps are 7.5 and 3.75: readings of 27.5 and 23.75 °C.

(d) With two readings, any level below 50 fits. The gap factor would be $$\tfrac{50 - L}{80 - L}$$, and this is a number between 0 and 1 for every $$L < 50$$. For $$L = 0$$ it is 0.625, for $$L = 20$$ it is 0.5, and for $$L = 40$$ it is 0.25. The question cannot be decided.

**Check.** $$20 + 60 \cdot \tfrac{1}{2} = 50$$ and $$20 + 60 \cdot \tfrac{1}{4} = 35$$. The level, 20 °C, is a sensible temperature for a workshop.

**Answer:** the workshop is at 20 °C, and the next readings are 27.5 and 23.75 °C. The model has three unknown numbers, L, a and b, so it needs three readings. Two readings fix a pure exponential, and they cannot tell you whether the decay goes to zero.

</details>

## In a paper

In 1899 Ernest Rutherford found that compounds of thorium give off something radioactive that a current of air could carry away. He called it the "emanation". Today it is known to be a gas, the isotope radon-220. He led it into a closed vessel and measured, as the minutes passed, how strongly it made the air in the vessel conduct electricity. His paper reports:

> The result shows that the intensity of the radiation has fallen to one-half its value after an interval of about one minute.

The paper is E. Rutherford, "A radio-active substance emitted from thorium compounds", Philosophical Magazine, series 5, volume 49, 1900. The sentence is generally taken to be the first measurement of what was later named a half-life.

Read it with this lesson.

- **"fallen to one-half its value"** is a factor, not an amount. The model is decay to zero, $$I(t) = I_0 \cdot \left(\tfrac{1}{2}\right)^{t/T}$$ with T about one minute.
- **"after an interval of"** does not say from when. It does not need to. The readings fell by the same factor in every equal interval, so any moment can serve as the start. This is the property of Step 6.
- The measurement did not need the amount of gas in the vessel, which nobody could have weighed. A half-life can be read from the ratio of two readings alone. That is why it became the fingerprint by which radioactive substances were told apart.

Rutherford wrote the law with the number e, as physicists still do. [The next lesson](/math/exponentials-and-logarithms/the-number-e/) is about that number.

<details class="check" markdown="1">
<summary>Work it: with a half-life of one minute, what share of the intensity is left after 2, 3, 5 and 10 minutes? Today's value of the half-life is 55.6 seconds. What does that change after 10 minutes?</summary>

With one minute: $$\left(\tfrac{1}{2}\right)^2 = 25\%$$, $$\left(\tfrac{1}{2}\right)^3 = 12.5\%$$, $$\left(\tfrac{1}{2}\right)^5 \approx 3.1\%$$ and $$\left(\tfrac{1}{2}\right)^{10} \approx 0.098\%$$.

With 55.6 seconds, 10 minutes are $$\tfrac{600}{55.6} \approx 10.8$$ half-lives, and $$\left(\tfrac{1}{2}\right)^{10.8} \approx 0.056\%$$.

"About one minute" was right to within 8%. After ten minutes the two values differ by a factor of about 1.7. A small error in a half-life sits in the exponent, and it grows with every half-life that passes. The same thing happened to the rule of 70 in problem 8.

</details>

## In code

Optional. Nothing later depends on it.

The whole lesson is repeated multiplication, and that is a loop.

```python
def grow(start, factor, steps):
    """The values after 0, 1, ..., steps steps of multiplying by factor."""
    values = [start]
    for _ in range(steps):
        values.append(values[-1] * factor)
    return values


def first_step_reaching(start, factor, target):
    """The first whole step at which the growing value is at least target."""
    step, value = 0, start
    while value < target:
        value *= factor
        step += 1
    return step


def per_part(factor, parts):
    """The factor of one part, when `parts` equal parts make one step."""
    return factor ** (1 / parts)


if __name__ == "__main__":
    print([round(v, 1) for v in grow(40, 1.035, 4)])
    print(first_step_reaching(40, 1.035, 100))
    print([first_step_reaching(1, 1 + r / 100, 2) for r in (1, 2, 5, 7, 10)])
    print(round(per_part(1.06, 12), 5), round(1.01**12, 4))
    print([round(100 * per_part(0.5, 8) ** day, 1) for day in (2, 4, 8, 16)])
```

```text
[40, 41.4, 42.8, 44.3, 45.9]
27
[70, 36, 15, 11, 8]
1.00487 1.1268
[84.1, 70.7, 50.0, 25.0]
```

The second line is Example 2. The third line holds the first whole step at which the value has doubled, for rates of 1, 2, 5, 7 and 10 percent. Compare it with the rule of 70: 70, 35, 14, 10 and 7. The program counts whole steps, so it rounds every doubling time up. The last line is the iodine table of Step 4, built from the factor of one day.

**Task.** Problem 13 found the level from three readings. Solving $$(r_1 - L)^2 = (r_0 - L)(r_2 - L)$$ for L gives one formula for every case.

$$L = \frac{r_0\,r_2 - r_1^2}{r_0 + r_2 - 2\,r_1}$$

Write `level(r0, r1, r2)`, and `gap_factor(r0, r1, r2)` for the factor by which the gap shrinks in one step. Test them on the metal part, on the first three readings of the coffee, and on the readings 100, 50, 25. Decide what should happen for 90, 80, 70.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
def level(r0, r1, r2):
    """The level that three equally spaced readings decay towards."""
    bottom = r0 + r2 - 2 * r1
    if bottom == 0:
        raise ValueError("equal differences: a line, with no level")
    return (r0 * r2 - r1 * r1) / bottom


def gap_factor(r0, r1, r2):
    """The factor by which the gap to the level shrinks in one step."""
    lev = level(r0, r1, r2)
    return (r1 - lev) / (r0 - lev)


if __name__ == "__main__":
    print(level(80, 50, 35), gap_factor(80, 50, 35))
    print(round(level(90, 76, 64.8), 2), round(gap_factor(90, 76, 64.8), 3))
    print(round(level(100, 50, 25), 2), gap_factor(100, 50, 25))
    try:
        level(90, 80, 70)
    except ValueError as err:
        print("no level:", err)
```

```text
20.0 0.5
20.0 0.8
0.0 0.5
no level: equal differences: a line, with no level
```

The readings 100, 50, 25 are a pure exponential, and the formula finds the level 0 by itself. The readings 90, 80, 70 have equal differences. The bottom of the formula is their second difference, which is 0 for a line, and a line approaches no level. With real readings the bottom is seldom exactly 0, but when it is close to 0 the level that comes out is far away and means nothing. Three readings that are nearly on a line cannot tell you where a curve will settle.

</details>
