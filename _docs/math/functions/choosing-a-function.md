---
title: "Choosing a Function"
description: "A description or a table of numbers does not come with its formula. You learn the fingerprint of each family of functions, the tests that find it in a table, how to fit the numbers of the formula, how to judge the fit by its errors, and how to say honestly when the data cannot decide."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/functions/functions-in-pieces/
next:
  - /math/functions/mixed-practice/
---

## The problem

A pizzeria sells round pizzas in three sizes: 20 cm across for 6.00, 30 cm for 13.50 and 40 cm for 24.00.

A customer reasons like this. "From 20 to 30 centimetres the price goes up by 7.50. So ten more centimetres cost 7.50, and the 40 should cost 21.00. It costs 24.00. The large one is overpriced."

The customer has chosen a family of functions without noticing it. "Equal steps in the diameter add equal amounts to the price" is the description of a straight line. Try another family. You eat the area of a pizza, and the area grows with the square of the diameter. Divide each price by the square of its diameter:

$$\begin{aligned} &\frac{6.00}{20^2} = 0.015 \\[4pt] &\frac{13.50}{30^2} = 0.015 \\[4pt] &\frac{24.00}{40^2} = 0.015 \end{aligned}$$

The three quotients are equal. The price is $$0.015\,d^2$$, exactly, and every size costs the same for each bite. No size is overpriced.

{% include figure.html name="choose-pizza" caption="Three prices and two families. The straight line through the first two prices misses the third. The curve through the origin that grows with the square of the diameter meets all three." %}

The arithmetic of the customer was correct. The mistake was made before the first calculation, in the choice of the kind of function, and nothing in the arithmetic could reveal it.

**Given a description or a table of numbers, how do you decide which family of functions fits it, find the numbers of its formula, and know how far to trust the result?**

## Building the idea

### Step 1: The families and their fingerprints

A **family** of functions is a formula with letters in it that are still free, the **parameters**. "$$y = mx + b$$" is the family of all lines, and each choice of m and b is one member. Choosing a function takes two decisions in this order: first the family, then its parameters.

This stage and Stage 1 have collected these families. Each has a fingerprint: what happens to the output when the input changes in a simple way.

| Family | Formula | Its fingerprint |
| --- | --- | --- |
| Linear | $$y = mx + b$$ | Equal steps in x **add** the same amount to y |
| Quadratic | $$y = ax^2 + bx + c$$ | The amounts added grow by the same amount each step |
| Power | $$y = c\,x^p$$ | **Multiplying** x by a number multiplies y by a fixed number |
| Exponential | $$y = a\,b^x$$ | Equal steps in x **multiply** y by the same number |
| Saturation | $$y = \dfrac{ax}{x + b}$$ | Starts like a line and levels off below a ceiling |
| In pieces | rows with conditions | The rule changes at a threshold |

Three remarks on the table.

- **Proportional** means the special line $$y = mx$$ through the origin, which is also the power function with $$p = 1$$. Only for it does twice the input give twice the output.
- The **power** family holds many old friends. $$p = 2$$ and $$p = 3$$ are the square and the cube, $$p = \frac{1}{2}$$ is the square root, $$p = -1$$ is inverse proportion $$y = \frac{c}{x}$$, and $$p = -2$$ is the inverse square.
- The **exponential** family is the subject of Stage 4. For now, read $$b^x$$ for whole x as a product of x factors b, as in [lesson 1.2](/math/algebra-refresher/powers-roots-scientific-notation/). It is in this table already because it is the family most often confused with the others.

{% include figure.html name="choose-families" caption="Six families at a glance. The shapes help, but the upper three can look alike over a short stretch. The fingerprints tell them apart." %}

### Step 2: From a description to a family

Often no table is given, only a sentence. Certain words point to a family.

| The description says | Family |
| --- | --- |
| "a fixed fee plus so much per unit", "for each", "at a steady rate" | Linear |
| "proportional to", "twice as much costs twice as much" | $$y = mx$$ |
| "proportional to the square of", "grows with the area", "with the volume" | Power |
| "inversely proportional to", "shared equally among" | $$y = \frac{c}{x}$$ |
| "grows by 5% a year", "doubles every three days", "loses a tenth each hour" | Exponential |
| "levels off", "at most", "each further unit helps less" | Saturation |
| "up to ... and beyond that", "per started", "free until" | In pieces |

When the words do not settle it, four questions about the situation usually do. Each family answers them differently.

1. **What is the output when the input is 0?** A proportional rule, a power with $$p > 0$$ and a saturation curve give 0. A power with $$p < 0$$, such as inverse proportion, has no value there: it grows without bound as the input comes close to 0. A line may give a fixed fee. An exponential gives its starting amount, never 0.
2. **What happens for a very large input?** Lines, powers with $$p > 0$$ and growing exponentials have no bound. Saturation has a ceiling. Inverse proportion dies away.
3. **Does twice the input give twice the output?** Only for $$y = mx$$.
4. **Can the output be negative, or pass a limit, in the situation?** If not, a family that does so can serve on a limited stretch at best.

The pizza answers the first three: no pizza costs nothing, the price has no bound, and twice the diameter is four times the pizza. That is a power with $$p = 2$$.

### Step 3: Equal differences mean a line

Now the tables. Suppose the inputs are **equally spaced**. Subtract each output from the next. These are the **first differences**.

| x | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| y | 7 | 10 | 13 | 16 | 19 |
| First differences | | 3 | 3 | 3 | 3 |

If the first differences are all equal, the table fits a line. The slope is the difference divided by the step in x, here $$m = \frac{3}{1} = 3$$, and b is the output at 0: $$y = 3x + 7$$.

If the inputs are not equally spaced, differences mean nothing. Use the slopes between neighbouring points instead, $$\frac{\text{step in } y}{\text{step in } x}$$, from [lesson 1.6](/math/algebra-refresher/lines/). A line is the family for which all of them are equal. Problem 10 shows what happens to someone who forgets this.

### Step 4: Equal second differences mean a quadratic

If the first differences are not equal, take their differences. These are the **second differences**.

| x | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| y | 3 | 4 | 9 | 18 | 31 |
| First differences | | 1 | 5 | 9 | 13 |
| Second differences | | | 4 | 4 | 4 |

If the second differences are all equal, the table fits a quadratic. With a step of h between the inputs, the second difference equals $$2a\,h^2$$ (problem 11 proves it). Here $$h = 1$$, so $$2a = 4$$ and $$a = 2$$.

The other two parameters are found by taking away what is known. Subtract $$2x^2$$ from each output: $$3,\ 4 - 2,\ 9 - 8,\ 18 - 18,\ 31 - 32$$, which is 3, 2, 1, 0, −1. That is the line $$3 - x$$. So $$y = 2x^2 - x + 3$$.

The pattern goes on. If the third differences are equal, the table fits a cubic, and in general equal n-th differences mean a polynomial of the degree n. Every round of differences lowers the degree by one. But look at how many numbers are left. Each round also makes the row shorter by one, and a row with a single number in it is always "all equal". Only a row with several equal numbers, the more the better, is evidence.

### Step 5: Equal ratios mean an exponential

If differences of no order settle down, divide instead. With equally spaced inputs, divide each output by the one before it.

| x | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| y | 2 | 6 | 18 | 54 | 162 |
| Ratios | | 3 | 3 | 3 | 3 |

If the ratios are all equal, the table fits an exponential $$y = a\,b^x$$. The number b is the ratio for a step of 1, and a is the output at 0: $$y = 2 \cdot 3^x$$. If the inputs are 2 apart, two steps of 1 lie between neighbours, so the ratio you see is $$b^2$$ and not b. A ratio above 1 is growth, and a ratio between 0 and 1 is decay.

Lines and exponentials are the two families that people mix up most, and the difference is one word. A line **adds** the same amount in each step. An exponential **multiplies** by the same number in each step. "The count went up by 50 a week" and "the count went up by 50% a week" describe different families.

### Step 6: The doubling test finds a power

A power function reacts to **multiplying the input**. If $$y = c\,x^p$$, then doubling x multiplies y by $$2^p$$, wherever you start. So look for inputs in the table that are twice, or three times, other inputs, and compare their outputs.

| x | 1 | 2 | 4 | 8 |
| --- | --- | --- | --- | --- |
| y | 3 | 12 | 48 | 192 |
| y divided by the y before | | 4 | 4 | 4 |

Each doubling of x multiplies y by 4, and $$4 = 2^2$$. So $$p = 2$$. Then one point gives c: at $$x = 1$$, $$c = 3$$. The function is $$y = 3x^2$$.

The exponent is read from the factor that a doubling produces.

| Doubling x multiplies y by | $$\frac{1}{4}$$ | $$\frac{1}{2}$$ | 1.41 | 2 | 2.83 | 4 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Exponent p | −2 | −1 | $$\frac{1}{2}$$ | 1 | $$\frac{3}{2}$$ | 2 | 3 |

For a factor that is not in this little table you need the logarithm of Stage 4.

Two short cuts follow from the same idea. If you suspect $$y = c\,x^p$$ with a certain p, divide each y by $$x^p$$ and see whether the result is the same every time. That is what settled the pizza. For inverse proportion the test is that the product $$x \cdot y$$ is the same every time. Neither test needs equally spaced inputs.

### Step 7: Fitting the parameters

Once the family is chosen, its parameters come from the data. The principle is the one behind [lesson 1.7](/math/algebra-refresher/systems-of-linear-equations/): each point put into the formula gives one equation, and you need as many equations as there are parameters.

| Family | Parameters | Points needed | A quick way |
| --- | --- | --- | --- |
| $$y = mx$$, or $$y = c\,x^p$$ with p known | 1 | 1 | divide |
| Line | 2 | 2 | slope, then one point |
| Exponential | 2 | 2 | ratio, then one point |
| Saturation | 2 | 2 | two equations, as in [lesson 3.7](/math/functions/rational-functions/) |
| Quadratic | 3 | 3 | second difference, then take $$ax^2$$ away |

**Every point beyond the number needed is a test.** A formula with two parameters can be made to pass through any two points, so two points prove nothing about the family. The third point, and the fourth, show whether the family was right.

Measured numbers carry errors, so the test is never "does the formula hit every point exactly". Form the **residuals**: for each point, the measured output minus the output of the formula. Then ask two things.

- **Are they small,** compared with the errors that the measurement can have?
- **Do they have a pattern?** Errors of measurement fall now above and now below, in no order. If the residuals are positive in a run, then negative in a run, the data bend away from the formula, and the family is wrong.

{% include figure.html name="choose-residuals" caption="The same kind of line through two sets of points. On the left the errors scatter to both sides. On the right they all lie on one side between the ends, which says that the points follow a curve." %}

A pattern in small residuals is stronger evidence against a family than large residuals without a pattern.

### Step 8: What a fit can and cannot tell you

Three limits apply to every fitted function, however good the fit.

1. **Inside the data it is a summary. Outside, it is a guess.** Between the measured inputs a good fit can be trusted. Beyond them, the families that agreed on the data part ways, as the cubic forecast of [lesson 3.6](/math/functions/polynomial-functions/) did.
2. **Several families can fit the same points.** Through three points there is a quadratic, and often an exponential plus a constant, and a saturation curve plus a constant as well. Over a short stretch, any smooth curve looks like a line. Example 3 has two families that agree on every count.
3. **The reason decides, when there is one.** If you know why the quantity behaves as it does, as with the area of the pizza, that knowledge outranks the table. A family chosen for a reason can be carried further than a family chosen because it happened to fit.

So the full routine has five moves.

1. **Sense.** Ask the four questions of Step 2 about the situation.
2. **Test.** Differences, ratios, doubling, products.
3. **Fit** the parameters with as many points as needed.
4. **Check** with every point that is left, by the residuals.
5. **Say how far it holds:** over which inputs, and what you would measure to be surer.

## Why it works

**Why a line has equal differences.** For $$f(x) = mx + b$$ and a step h: $$f(x + h) - f(x) = mh$$. The x has dropped out, so the difference is the same wherever the step is taken.

**Why a round of differences lowers the degree.** For $$f(x) = ax^2 + bx + c$$:

$$\begin{aligned} f(x + h) - f(x) &= a\,(2xh + h^2) + bh \\[4pt] &= 2ah \cdot x + (ah^2 + bh) \end{aligned}$$

The squares have cancelled, and a line in x is left, with the slope $$2ah$$. Its own differences are constant by the paragraph above: $$2ah \cdot h = 2ah^2$$. The same happens to every power: in $$(x + h)^n - x^n$$ the term $$x^n$$ cancels and the highest power left is $$x^{n-1}$$.

**Why an exponential has equal ratios.** For $$f(x) = a\,b^x$$ and a step of 1: $$\dfrac{f(x + 1)}{f(x)} = \dfrac{a\,b^{x+1}}{a\,b^x} = b$$. Again the x has dropped out.

**Why the doubling test works.** For $$f(x) = c\,x^p$$: $$f(2x) = c\,(2x)^p = 2^p \cdot c\,x^p = 2^p\,f(x)$$. The factor $$2^p$$ does not depend on x. The same holds for any multiplier k in place of 2, with the factor $$k^p$$.

**Why it also works backwards.** So far this shows that every member of a family passes the test of the family. You use the test the other way round: the table passes, so the family fits. That is the converse, and it needs its own reason. Take a table that starts at $$y_0$$ and has the inputs 0, 1, 2 and so on. If every difference is m, then after n steps the output is $$y_0 + n\,m$$, which is the line $$mx + y_0$$ at $$x = n$$. If every ratio is b, then after n steps it is $$y_0 \cdot b^n$$, an exponential. If every second difference is D, take $$\frac{D}{2}x^2$$ away. That leaves second differences of 0, so equal first differences, so a line, as in Step 4. Notice what this proves. The formula hits every point **of the table**. What happens between the points and beyond them, no test on the table can say.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Each test comes from putting $$x + h$$, or $$2x$$, into the formula of the family and seeing what drops out. A line turns a step into an added constant. An exponential turns a step into a constant factor. A power turns a factor into a factor. If you forget which test belongs to which family, make a small table for $$y = 2x + 1$$, $$y = x^2$$ and $$y = 2^x$$ and try all the tests on all three.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A wind turbine

The operator of a wind turbine records its power at five wind speeds.

| Wind speed v, in m/s | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- |
| Power P, in kW | 32 | 108 | 256 | 500 | 864 |

A planner has only the first two readings, draws a line through them and expects 336 kW at 12 m/s. Find the family and the formula. Then say for which wind speeds the formula can be used.

**Asked.** A family, its parameters, and the stretch of inputs on which it holds.

**Plan.** The five moves of Step 8.

**Work.**

*1. Sense.* No wind, no power, so the output at 0 is 0. More wind gives more power. Nothing says that twice the wind gives twice the power.

*2. Test.* The inputs are equally spaced, so start with differences.

| P | 32 | 108 | 256 | 500 | 864 |
| --- | --- | --- | --- | --- | --- |
| First differences | | 76 | 148 | 244 | 364 |
| Second differences | | | 72 | 96 | 120 |
| Third differences | | | | 24 | 24 |

The first differences are far from equal: not a line. The third differences are equal, which points to a cubic. With only two of them the evidence is thin, so apply a second test. The table has inputs that are twice other inputs.

- From 4 to 8 m/s: $$\frac{256}{32} = 8$$.
- From 6 to 12 m/s: $$\frac{864}{108} = 8$$.

Twice the wind gives 8 times the power both times, and $$8 = 2^3$$. That is a power function with $$p = 3$$, which agrees with the cubic and says more: no lower terms are needed.

*3. Fit.* One parameter, one point. At $$v = 4$$: $$32 = c \cdot 64$$, so $$c = 0.5$$.

$$P = 0.5\,v^3$$

*4. Check.* The four points that were not used: $$0.5 \times 216 = 108$$, $$0.5 \times 512 = 256$$, $$0.5 \times 1{,}000 = 500$$ and $$0.5 \times 1{,}728 = 864$$. All residuals are zero.

*5. How far it holds.* The formula has a reason behind it. Air that moves twice as fast carries four times the energy in each kilogram, and twice as many kilograms reach the blades each second. So the cube can be trusted between the readings. Outside them the machine sets limits that the readings do not show. The formula gives about 7,800 kW at 25 m/s, but the generator of this turbine is built for 864 kW. Above 12 m/s the blades are turned partly out of the wind and the power is held at 864. Above 25 m/s the turbine is stopped to protect it, and below 3 m/s the wind is too weak to turn it. The whole rule is a function in pieces, as in [lesson 3.8](/math/functions/functions-in-pieces/):

$$P(v) = \begin{cases} 0 & \text{for } v < 3 \\[4pt] 0.5\,v^3 & \text{for } 3 \le v \le 12 \\[4pt] 864 & \text{for } 12 < v \le 25 \\[4pt] 0 & \text{for } v > 25 \end{cases}$$

{% include figure.html name="choose-turbine" caption="The readings, the planner's line, and the whole rule. The cube holds on one stretch of wind speeds only." %}

**Close.** *The planner's line:* through $$(4, 32)$$ and $$(6, 108)$$ the slope is 38, and at 12 m/s the line gives $$32 + 38 \times 8 = 336$$. The turbine delivers 864, more than two and a half times as much. *A test of sense for the cube:* a little more wind should matter a great deal, and it does. From 10 to 11 m/s the power goes from 500 to $$0.5 \times 1{,}331 \approx 666$$ kW, a third more for a tenth more wind.

The readings follow $$P = 0.5\,v^3$$ exactly. The formula holds from 3 to 12 m/s. Above that the power is held at 864 kW, and above 25 m/s and below 3 m/s it is zero.

### Example 2: Cables between computers

A small network joins every computer to every other computer by a cable of its own.

{% include figure.html name="choose-cables" caption="Every pair of computers has its own cable." %}

| Computers n | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- |
| Cables | 1 | 3 | 6 | 10 | 15 |

(a) Which family fits the table? (b) Find the formula. (c) Give a reason for the formula that does not use the table. (d) How many cables do 100 computers need, and how does that compare with a network in which every computer has one cable to a central switch? (e) What happens to the number of cables, roughly, when a large network doubles in size?

**Asked.** A family, a formula, a reason, two numbers and a rule of thumb.

**Plan.** Differences first, since the inputs are equally spaced. Fit as in Step 4. Then look for the reason, because a formula with a reason can be trusted at $$n = 100$$, far outside the table.

<details class="check" markdown="1">
<summary>Your move: the family, (a). Then open.</summary>

First differences: 2, 3, 4, 5. Second differences: 1, 1, 1. They are equal, so the table fits a quadratic.

The ratios, for comparison: 3, 2, 1.67, 1.5. They are not equal, so it is not an exponential.

</details>

<details class="check" markdown="1">
<summary>Your move: the formula, (b). Then open.</summary>

The step is 1 and the second difference is 1, so $$2a = 1$$ and $$a = \frac{1}{2}$$.

Take $$\frac{1}{2}n^2$$ away from each count: $$1 - 2 = -1$$, $$3 - 4.5 = -1.5$$, $$6 - 8 = -2$$, $$10 - 12.5 = -2.5$$, $$15 - 18 = -3$$. That is the line $$-\frac{1}{2}n$$, with nothing left over.

$$C(n) = \frac{1}{2}n^2 - \frac{1}{2}n = \frac{n\,(n - 1)}{2}$$

</details>

<details class="check" markdown="1">
<summary>Your move: a reason, (c). Then open.</summary>

Each of the n computers has a cable to each of the other $$n - 1$$. That makes $$n\,(n - 1)$$ cable ends at computers. Every cable has two ends, so the number of cables is half of that.

The reason gives the same formula as the fit. It also shows that the formula holds for every n, which five rows of a table cannot show.

</details>

<details class="check" markdown="1">
<summary>Your move: 100 computers, and doubling, (d) and (e). Then open.</summary>

(d) $$C(100) = \frac{100 \times 99}{2} = 4{,}950$$ cables. With a central switch each computer needs one cable: 100. That count is a line, $$S(n) = n$$.

(e) For large n the term $$\frac{1}{2}n^2$$ dominates, as [lesson 3.6](/math/functions/polynomial-functions/) showed for every polynomial. So the count behaves like a power with $$p = 2$$: twice the computers need about four times the cables. $$C(200) = \frac{200 \times 199}{2} = 19{,}900$$, which is 4.02 times 4,950.

</details>

**Close.** *The rows that the fit did not need:* $$C(5) = \frac{5 \times 4}{2} = 10$$ and $$C(6) = \frac{6 \times 5}{2} = 15$$. *The small cases:* $$C(1) = 0$$, one computer needs no cable, and $$C(2) = 1$$.

The table fits the quadratic $$C(n) = \frac{n\,(n - 1)}{2}$$, because each of n computers is joined to $$n - 1$$ others and each cable is counted twice. A hundred computers need 4,950 cables against 100 with a central switch, and a large network that doubles needs about four times the cables.

### Example 3: Three counts and a forecast

A new app has 100 users after its first month, 200 after the second and 400 after the third. The founders write to an investor: "Our users double every month. After twelve months we shall have 204,800."

Is the claim supported by the three counts? What does the app have after twelve months?

Here is the plan. Work it before you open the solution.

**Plan.** Test the three counts for the family that the founders have chosen, and for one other family at least. Fit each family that passes, and compare the forecasts.

<details class="check" markdown="1">
<summary>Solution</summary>

*The founders' family.* The ratios are $$\frac{200}{100} = 2$$ and $$\frac{400}{200} = 2$$. They are equal, so an exponential fits: $$U(t) = 100 \cdot 2^{\,t - 1}$$, which gives 100, 200 and 400. For month 12 it gives $$100 \times 2^{11} = 204{,}800$$. The founders have calculated correctly.

*Another family.* The first differences are 100 and 200, and there is one second difference, 100. One number is always "equal", so a quadratic fits as well. By Step 4, $$2a = 100$$ and $$a = 50$$. Taking $$50t^2$$ away leaves 50, 0 and −50, which is the line $$100 - 50t$$.

$$Q(t) = 50t^2 - 50t + 100$$

It gives $$50 - 50 + 100 = 100$$, $$200 - 100 + 100 = 200$$ and $$450 - 150 + 100 = 400$$. For month 12 it gives $$7{,}200 - 600 + 100 = 6{,}700$$.

Both functions pass through all three counts with residuals of zero. Their forecasts differ by a factor of 30.

{% include figure.html name="choose-fork" caption="Two families through the same three counts. They agree where there are data, and they part as soon as the data end." %}

**The wrong turn.** "The formula fits every count, so the formula is how the app grows." Three points test a family with two parameters only once, and they do not test a family with three parameters at all. The founders checked that their family fits. They did not ask what else fits.

*How to notice:* count the parameters and the points. Then try a second family on purpose. If it fits as well, the data have not decided.

**What would decide.** Two things.

- *One more count.* For month 4 the exponential says 800 and the quadratic says 700. The next count is worth more than any amount of arithmetic on the first three.
- *A reason.* If each user brings in one new user a month, every count is twice the one before, and the exponential has a mechanism behind it. If the users come from an advertising budget that grows by a fixed sum each month, the gains grow evenly, which is the fingerprint of a quadratic. And whatever the mechanism, the number of people who could ever want the app is a ceiling that neither formula knows about.

**Check.** A third family, to see that two is not the limit. The cubic $$Q(t) + (t - 1)(t - 2)(t - 3)$$ passes through the same three counts as well, because the added term is zero at 1, 2 and 3. For month 12 it adds $$11 \times 10 \times 9 = 990$$ and forecasts 7,690.

**Answer:** the counts are consistent with doubling, and equally consistent with a quadratic that reaches 6,700 where doubling reaches 204,800. The number of users after twelve months cannot be decided from three counts. The count of month 4, or knowledge of how the users arrive, would begin to decide it.

</details>

An honest forecast names its family and says why that family was chosen. "If the doubling goes on" is a different sentence from "we shall have", and the difference is the assumption that the three counts could not test.

## What people get wrong

- **Assuming a line without saying so.** "Ten more centimetres cost 7.50" is a choice of family. *How to notice:* ask the four questions of Step 2 before you calculate, above all "does twice the input give twice the output?".
- **Confusing "adds the same" with "multiplies by the same".** *How to notice:* compute both the differences and the ratios. Only one of the two rows can be constant, unless the table is constant itself.
- **Taking differences when the inputs are not equally spaced.** *How to notice:* look at the top row of the table first. If its steps differ, use slopes, products or the doubling test.
- **Trusting a fit that used every point.** A family with as many parameters as there are points always fits. *How to notice:* count the parameters, and keep a point back as a test.
- **Judging a fit by the size of the errors only.** *How to notice:* write the signs of the residuals in a row. A long run of equal signs is a warning, and it has two possible causes: the family cannot follow the data, or a parameter was taken from too few points. Fit again with a parameter that uses all the points. If the run goes away, it was the parameter. If it stays, it is the family.
- **Carrying a fitted formula beyond the data.** *How to notice:* ask what limits the real thing: a rated power, a ceiling, a population. The formula does not know them.
- **Stopping at the first family that fits.** *How to notice:* try a second one on purpose, as in Example 3.
- **Fitting the one parameter to a single point and forgetting that the point has an error too.** *How to notice:* all residuals come out with the same sign. "In a paper" shows it in a famous table.

## Your turn

Thirteen problems. Make the five moves: sense, test, fit, check, say how far it holds.

### Warm-up

**1.** Find the family of each table and its formula. The inputs of (a), (b), (c) and (e) are $$x = 0, 1, 2, 3, 4$$.

(a) 4, 9, 14, 19, 24

(b) 80, 40, 20, 10, 5

(c) 0, 1, 8, 27, 64

(d) For $$x = 1, 2, 3, 4, 6$$: 60, 30, 20, 15, 10

(e) 5, 6, 11, 20, 33

(f) For $$x = 0, 2, 4, 6$$: 1, 7, 25, 55

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First differences 5, 5, 5, 5. A line with the slope 5 and the value 4 at 0: $$y = 5x + 4$$.

(b) The differences −40, −20, −10, −5 are not equal. The ratios are $$\frac{1}{2}$$ every time. An exponential that starts at 80: $$y = 80 \cdot \left(\frac{1}{2}\right)^x$$.

(c) First differences 1, 7, 19, 37. Second differences 6, 12, 18. Third differences 6, 6. A cubic. The outputs are the cubes of the inputs: $$y = x^3$$.

(d) The inputs are not equally spaced, so differences are of no use. The products $$x \cdot y$$ are 60, 60, 60, 60, 60. Inverse proportion: $$y = \dfrac{60}{x}$$.

(e) First differences 1, 5, 9, 13. Second differences 4, 4, 4. A quadratic with $$2a = 4$$, so $$a = 2$$. Taking $$2x^2$$ away leaves 5, 4, 3, 2, 1, which is $$5 - x$$. So $$y = 2x^2 - x + 5$$.

(f) The step is $$h = 2$$. First differences 6, 18, 30. Second differences 12, 12. A quadratic with $$2a\,h^2 = 8a = 12$$, so $$a = 1.5$$. Taking $$1.5x^2$$ away leaves 1, 1, 1, 1. So $$y = 1.5x^2 + 1$$.

**Check.** One row of each formula that the fit did not use. (a) $$5 \times 4 + 4 = 24$$. (b) $$80 \times \frac{1}{16} = 5$$. (d) $$\frac{60}{6} = 10$$. (e) $$2 \times 16 - 4 + 5 = 33$$. (f) $$1.5 \times 36 + 1 = 55$$.

**Answer:** (a) the line $$5x + 4$$. (b) the exponential $$80 \cdot (\frac{1}{2})^x$$. (c) the cubic $$x^3$$. (d) inverse proportion $$\frac{60}{x}$$. (e) the quadratic $$2x^2 - x + 5$$. (f) the quadratic $$1.5x^2 + 1$$.

</details>

**2.** Name the family for each description, and write the formula with letters for the numbers that are not given. Say what each letter means.

(a) A plumber charges a fee for coming and then a rate for each hour. (b) The weight of a steel ball is proportional to the cube of its diameter. (c) A savings account pays 3% interest on the balance each year. (d) The time for a journey is inversely proportional to the speed. (e) Each further hour of revision raises the score by less, and nobody can pass 100 points. (f) Electricity costs one price per unit up to 300 units a month, and a higher price for each unit above. (g) A car loses 15% of its value every year. (h) The number of square slabs needed to pave a square yard grows with the square of its side.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Linear: $$C = f + r\,t$$, with the fee f and the hourly rate r.

(b) Power with $$p = 3$$: $$W = k\,d^3$$. The constant k is the weight of a ball with the diameter 1. Twice the diameter weighs 8 times as much.

(c) Exponential: $$B = B_0 \cdot 1.03^{\,t}$$, with the starting balance $$B_0$$ and t in years. Each year multiplies the balance by 1.03.

(d) Inverse proportion: $$t = \dfrac{d}{v}$$. The constant d is the distance.

(e) Saturation: $$S = \dfrac{100\,h}{h + b}$$, with the ceiling 100. The constant b is the number of hours that brings 50 points.

(f) In pieces, and continuous: $$E = p_1 u$$ for $$u \le 300$$, and $$E = 300\,p_1 + p_2\,(u - 300)$$ for $$u > 300$$, with the two prices $$p_1 < p_2$$.

(g) Exponential decay: $$V = V_0 \cdot 0.85^{\,t}$$, with the value when new $$V_0$$. Losing 15% means keeping 85%.

(h) Power with $$p = 2$$: $$N = k\,s^2$$. The constant k is the number of slabs for a yard with the side 1.

**Check.** The question about 0 from Step 2, for three of them. (a) gives the fee f at 0 hours: the plumber has come. (c) gives $$B_0$$ at 0 years, not 0. (e) gives 0 points for 0 hours.

**Answer:** (a) linear. (b) power, cube. (c) exponential growth. (d) inverse proportion. (e) saturation. (f) in pieces. (g) exponential decay. (h) power, square.

</details>

**3.** Fit a power function to each table, and check it with the points that you did not use.

(a) For $$x = 1, 3, 9$$: $$y = 2, 54, 1{,}458$$

(b) For $$x = 1, 4, 9, 16$$: $$y = 5, 10, 15, 20$$

(c) For $$x = 2, 4, 8$$: $$y = 12, 3, 0.75$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Here the inputs triple. Each tripling multiplies y by 27: $$\frac{54}{2} = 27$$ and $$\frac{1{,}458}{54} = 27$$. Since $$27 = 3^3$$, the exponent is 3. At $$x = 1$$: $$c = 2$$. So $$y = 2x^3$$.

(b) The outputs go up by 5 each time, which looks like a line. But the inputs are not equally spaced, so that means nothing. Use the factor test: from 1 to 4 and from 4 to 16 the input is multiplied by 4, and the output by 2 both times. $$2 = 4^{1/2}$$, so $$p = \frac{1}{2}$$. At $$x = 1$$: $$c = 5$$. So $$y = 5\sqrt{x}$$.

(c) Each doubling multiplies y by $$\frac{1}{4} = 2^{-2}$$. So $$p = -2$$, and $$y = \dfrac{c}{x^2}$$. At $$x = 2$$: $$12 = \frac{c}{4}$$, so $$c = 48$$.

**Check.** (a) $$2 \times 9^3 = 2 \times 729 = 1{,}458$$. (b) the point that the test did not use: $$5\sqrt{9} = 15$$. (c) $$\frac{48}{16} = 3$$ and $$\frac{48}{64} = 0.75$$.

**Answer:** (a) $$y = 2x^3$$. (b) $$y = 5\sqrt{x}$$. (c) $$y = \dfrac{48}{x^2}$$.

</details>

**4.** (a) A culture of bacteria is counted every hour: 500, 600, 720, 864. Find the formula and the count after 6 hours. (b) The level of a medicine in the blood is measured every two hours: 80, 51.2 and 32.768 units. Find the formula with t in hours, and the level after 1 hour and after 3 hours.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The ratios are $$\frac{600}{500} = 1.2$$, $$\frac{720}{600} = 1.2$$ and $$\frac{864}{720} = 1.2$$. An exponential: $$N(t) = 500 \cdot 1.2^{\,t}$$. After 6 hours: $$500 \times 1.2^6 = 500 \times 2.986 \approx 1{,}493$$.

(b) The ratios are $$\frac{51.2}{80} = 0.64$$ and $$\frac{32.768}{51.2} = 0.64$$. That is the factor for a step of two hours. The factor b for one hour, applied twice, must give 0.64: $$b^2 = 0.64$$, so $$b = 0.8$$.

$$L(t) = 80 \cdot 0.8^{\,t}$$

After 1 hour: $$80 \times 0.8 = 64$$. After 3 hours: $$80 \times 0.8^3 = 40.96$$.

**Check.** (b) The formula at the measured times: $$L(2) = 80 \times 0.64 = 51.2$$ and $$L(4) = 80 \times 0.4096 = 32.768$$. The level after 1 hour, 64, lies between 80 and 51.2, but not halfway: an exponential does not fall evenly.

**Answer:** (a) $$N(t) = 500 \cdot 1.2^{\,t}$$, about 1,493 after 6 hours. (b) $$L(t) = 80 \cdot 0.8^{\,t}$$, with 64 after 1 hour and 40.96 after 3 hours.

</details>

**5.** Build a function to order. (a) A line with the slope −3 through the point $$(2, 7)$$. (b) A hill with zeros at 0 and 10 and the height 20 at its top. (c) A curve that starts at 0, levels off at 100 and is at 50 when $$x = 30$$. (d) A quantity that starts at 500 and loses a tenth in every step. (e) A quantity that is proportional to the cube of x and equals 40 at $$x = 2$$. (f) A fee of 4 for each started hour, and never more than 20.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$y = 7 - 3\,(x - 2) = 13 - 3x$$.

(b) A quadratic with the zeros 0 and 10: $$y = a\,x\,(x - 10)$$. The top lies halfway between the zeros, at 5: $$a \times 5 \times (-5) = 20$$, so $$a = -0.8$$. $$y = -0.8\,x\,(x - 10)$$.

(c) Saturation with the ceiling 100 and the half-way point 30: $$y = \dfrac{100x}{x + 30}$$.

(d) Losing a tenth means keeping nine tenths: $$y = 500 \cdot 0.9^{\,x}$$.

(e) $$y = c\,x^3$$ with $$40 = 8c$$, so $$y = 5x^3$$.

(f) $$y = \min(20,\ 4\,\lceil t \rceil)$$ for $$t > 0$$.

**Check.** (a) at 2: $$13 - 6 = 7$$. (b) at 5: $$-0.8 \times 5 \times (-5) = 20$$. (c) at 30: $$\frac{3{,}000}{60} = 50$$. (d) after one step: 450. (e) at 2: $$5 \times 8 = 40$$. (f) for 2.5 hours: $$\min(20, 12) = 12$$, and for 7 hours: $$\min(20, 28) = 20$$.

**Answer:** (a) $$13 - 3x$$. (b) $$-0.8\,x\,(x - 10)$$. (c) $$\frac{100x}{x + 30}$$. (d) $$500 \cdot 0.9^{\,x}$$. (e) $$5x^3$$. (f) $$\min(20, 4\lceil t \rceil)$$.

</details>

**6.** A student measures three points, $$(1, 3)$$, $$(2, 6)$$ and $$(4, 12)$$, and has to choose between a line, a power function and an exponential. Test all three families. Which of them fit?

<details class="check" markdown="1">
<summary>Solution</summary>

*Line.* The inputs are not equally spaced, so use slopes: $$\frac{6 - 3}{2 - 1} = 3$$ and $$\frac{12 - 6}{4 - 2} = 3$$. Equal: the line $$y = 3x$$ fits.

*Power.* Each doubling of x doubles y, and $$2 = 2^1$$: $$p = 1$$ and $$c = 3$$. That is $$y = 3x$$ again. The line through the origin is a member of both families.

*Exponential.* An exponential multiplies by the same factor for equal steps. The step from 1 to 2 multiplies by 2. The step from 2 to 4 is two such steps and would have to multiply by $$2 \times 2 = 4$$, to 24. It multiplies by 2. An exponential does not fit.

**Check.** The exponential through the first two points is $$y = 1.5 \cdot 2^x$$. At 4 it gives $$1.5 \times 16 = 24$$, not 12.

**Answer:** the line and the power function fit, and they are the same function, $$y = 3x$$. The exponential does not fit.

</details>

### In the wild

**7.** A cookery book for mountain huts gives the temperature at which water boils.

| Altitude, in m | 0 | 1,000 | 2,000 | 3,000 | 4,000 |
| --- | --- | --- | --- | --- | --- |
| Boiling point, in °C | 100.0 | 96.7 | 93.4 | 90.0 | 86.8 |

(a) Which family fits? (b) Fit it with the first and the last column, and give the residuals at the three columns between. (c) At what temperature does water boil in a hut at 2,500 m? (d) Someone uses the formula for the top of a mountain at 8,849 m. What does it give, and how far would you trust it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The altitudes are equally spaced. The first differences are −3.3, −3.3, −3.4 and −3.2. They are not exactly equal, but they scatter around −3.3 without a trend, by one tenth of a degree, which is the last digit of the table. A line fits as well as these numbers allow.

(b) The slope is $$\frac{86.8 - 100.0}{4{,}000} = -0.0033$$ degrees per metre, so $$B(h) = 100 - 0.0033\,h$$. It gives 96.7, 93.4 and 90.1 for the middle columns. The residuals, table minus formula, are 0, 0 and −0.1.

(c) $$B(2{,}500) = 100 - 8.25 = 91.75$$, so about 91.8 °C. This is between two columns of the table and can be trusted to a tenth or two.

(d) $$B(8{,}849) = 100 - 29.2 = 70.8$$ °C. The altitude is more than twice the highest one in the table. Nothing in the table says that the line goes on that far, so the figure is a rough estimate. To be surer one would need a measurement at a higher altitude, or the physical law behind the table.

**Check.** The slope against the differences: −0.0033 per metre is −3.3 per 1,000 m, the middle of the four differences. The residuals are as small as the rounding of the table and do not all have one sign.

**Answer:** (a) A line. (b) $$B(h) = 100 - 0.0033\,h$$, with the residuals 0, 0 and −0.1 °C. (c) About 91.8 °C. (d) About 71 °C, as a rough estimate only, because it lies far outside the table.

</details>

**8.** A light meter is held at four distances from a small lamp.

| Distance, in m | 1 | 2 | 4 | 5 |
| --- | --- | --- | --- | --- |
| Brightness, in lux | 400 | 100 | 25 | 16 |

(a) Find the family and the formula. (b) How bright is it at 3 m? (c) At which distance is the brightness 4 lux? (d) A desk needs 100 lux and now gets 25. A second lamp of the same kind would double the light. What else could you do, and which is more effective? (e) Give a reason for the exponent.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The distances are not equally spaced. Use the doubling test: from 1 to 2 m the brightness is divided by 4, and from 2 to 4 m again. A factor of $$\frac{1}{4} = 2^{-2}$$ means $$p = -2$$. Test it on all four points with the product $$y \cdot x^2$$: $$400 \times 1$$, $$100 \times 4$$, $$25 \times 16$$ and $$16 \times 25$$ are all 400.

$$E(x) = \frac{400}{x^2}$$

(b) $$E(3) = \frac{400}{9} \approx 44$$ lux.

(c) $$\frac{400}{x^2} = 4$$ gives $$x^2 = 100$$, so $$x = 10$$ m.

(d) The desk gets 25 lux, so it is 4 m from the lamp. For 100 lux it must be 2 m away. Halving the distance multiplies the light by 4, where a second lamp only multiplies it by 2. Moving the lamp is twice as effective as buying another.

(e) The light of the lamp spreads in all directions. At the distance x it is spread over a sphere with the radius x, and the area of a sphere grows with the square of its radius. The same light on four times the area is a quarter as bright.

**Check.** The point at 5 m was not used to find the exponent: $$\frac{400}{25} = 16$$. It fits.

**Answer:** (a) An inverse square, $$E = \frac{400}{x^2}$$. (b) About 44 lux. (c) At 10 m. (d) Move the lamp from 4 m to 2 m: that gives four times the light, against twice for a second lamp. (e) The light spreads over a sphere whose area grows with the square of the distance.

</details>

**9.** A farmer tries three amounts of nitrogen on a field and records how much more grain the field yields than without any.

| Nitrogen x, in kg per hectare | 20 | 60 | 160 |
| --- | --- | --- | --- |
| Extra yield y, in tonnes per hectare | 2.0 | 3.6 | 4.8 |

(a) Why is a line a poor choice, and a saturation curve a sensible one? (b) Fit $$y = \dfrac{ax}{x + b}$$ with the first two points. (c) Test the fit. (d) A kilogram of nitrogen costs 1 and a tonne of grain sells for 200. Is it worth going from 20 to 60 kg? From 160 to 320 kg?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Sense:* a plant cannot use unlimited nitrogen, so the yield must level off. *Test:* the slopes between neighbouring points are $$\frac{1.6}{40} = 0.04$$ and $$\frac{1.2}{100} = 0.012$$ tonnes per kilogram. They fall steeply, so it is not a line. No nitrogen gives no extra yield, each further kilogram helps less, and there is a ceiling: the description of a saturation curve.

(b) Multiply each equation by its bottom.

$$2.0\,(20 + b) = 20a \qquad\qquad 3.6\,(60 + b) = 60a$$

Three times the first is $$120 + 6b = 60a$$. Set it equal to the second: $$120 + 6b = 216 + 3.6b$$, so $$2.4b = 96$$ and $$b = 40$$. Then $$20a = 2.0 \times 60$$, so $$a = 6$$.

$$y = \frac{6x}{x + 40}$$

(c) The third point was not used: $$\frac{6 \times 160}{200} = 4.8$$. The residual is zero. One test is not much, but the family was chosen for a reason and has passed the only test available.

(d) *From 20 to 60 kg:* 40 kg cost 40, and the yield rises by 1.6 tonnes, worth 320. Well worth it. *From 160 to 320 kg:* $$y(320) = \frac{1{,}920}{360} \approx 5.33$$, a gain of 0.53 tonnes, worth about 107, for 160 kg that cost 160. Not worth it.

**Check.** The meaning of the parameters: the ceiling is 6 tonnes, and at $$x = b = 40$$ the yield should be half of it: $$\frac{240}{80} = 3$$. And 3 lies between the measured 2.0 at 20 kg and 3.6 at 60 kg.

**Answer:** (a) The gains per kilogram fall, and a yield has a ceiling. (b) $$y = \frac{6x}{x + 40}$$. (c) It predicts the third point exactly. (d) From 20 to 60 kg it pays, 320 for 40. From 160 to 320 kg it does not, about 107 for 160.

</details>

**10.** A student is given this table and writes: "The first differences are 3, 6, 9 and 12. The second differences are 3, 3 and 3. Equal second differences: the function is a quadratic."

| x | 1 | 2 | 4 | 7 | 11 |
| --- | --- | --- | --- | --- | --- |
| y | 5 | 8 | 14 | 23 | 35 |

Find the mistake, and find the function.

<details class="check" markdown="1">
<summary>Solution</summary>

The inputs are not equally spaced. Their steps are 1, 2, 3 and 4. The difference tests of Steps 3 and 4 are only valid for equal steps. Here the outputs grow by more each time only because the steps in x get longer.

Use slopes: $$\frac{3}{1}$$, $$\frac{6}{2}$$, $$\frac{9}{3}$$ and $$\frac{12}{4}$$. All four are 3. The function is a line with the slope 3. From the first point: $$5 = 3 \times 1 + b$$, so $$b = 2$$.

$$y = 3x + 2$$

**Check.** All five rows: $$3 + 2 = 5$$, $$6 + 2 = 8$$, $$12 + 2 = 14$$, $$21 + 2 = 23$$ and $$33 + 2 = 35$$.

**Answer:** the student took differences although the inputs are unequally spaced. The slopes are all 3, and the function is the line $$y = 3x + 2$$.

</details>

### Stretch

**11.** (a) Show that for $$f(x) = ax^2 + bx + c$$ and equally spaced inputs with the step h, every second difference equals $$2a\,h^2$$. (b) Show that for $$f(x) = ax^3$$ every third difference equals $$6a\,h^3$$. (c) Why do the lower terms of a cubic not change its third differences?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first difference at x is

$$\begin{aligned} D(x) &= f(x + h) - f(x) \\[4pt] &= a\,(x + h)^2 - a\,x^2 + b\,h \\[4pt] &= 2ah\,x + ah^2 + bh \end{aligned}$$

This is a line in x with the slope $$2ah$$. The second difference is the difference of two neighbouring first differences: $$D(x + h) - D(x) = 2ah \cdot h = 2a\,h^2$$. It does not contain x.

(b) $$(x + h)^3 = x^3 + 3x^2h + 3xh^2 + h^3$$, so the first difference of $$ax^3$$ is

$$a\,(3h\,x^2 + 3h^2\,x + h^3)$$

This is a quadratic in x with the leading coefficient $$3ah$$. By (a), the second differences of a quadratic with the leading coefficient A are $$2A\,h^2$$. With $$A = 3ah$$ that is $$6a\,h^3$$. These are the third differences of $$ax^3$$.

(c) The lower terms form a quadratic. By (a) its second differences are constant, so its third differences are zero. Differences of a sum are the sums of the differences, so the lower terms add nothing.

**Check.** With problem 1. In (c), $$y = x^3$$ and $$h = 1$$: the third differences were 6, and $$6 \times 1 \times 1 = 6$$. In (f), $$a = 1.5$$ and $$h = 2$$: the second differences were 12, and $$2 \times 1.5 \times 4 = 12$$.

**Answer:** (a) the first differences form a line with the slope $$2ah$$, so the second differences are $$2a\,h^2$$. (b) the first differences form a quadratic with the leading coefficient $$3ah$$, so the third differences are $$6a\,h^3$$. (c) the lower terms are a quadratic, whose third differences are zero.

</details>

**12.** A news site reports: "Cases rose from 40 in the first week to 80 in the second. The outbreak is growing exponentially."

(a) Fit a line, an exponential and a quadratic to the two counts. For the quadratic, choose any third condition you like. What does each say for week 3? (b) Can a saturation curve $$\frac{ax}{x + b}$$ with positive a and b pass through the two counts? (c) Is the report right?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Line.* The slope is 40, and $$y = 40x$$. Week 3: 120.

*Exponential.* The ratio is 2, so $$y = a \cdot 2^x$$ with $$2a = 40$$: $$y = 20 \cdot 2^x$$. Week 3: 160.

*Quadratic.* Two points cannot fix three parameters, so there are many. One of them is $$y = 10x^2 + 10x + 20$$: it gives $$10 + 10 + 20 = 40$$ and $$40 + 20 + 20 = 80$$. Week 3: $$90 + 30 + 20 = 140$$. Another is $$y = 40x + 100\,(x - 1)(x - 2)$$, which gives 320 for week 3. A quadratic can be made to say anything.

(b) No. The two equations are $$40\,(1 + b) = a$$ and $$80\,(2 + b) = 2a$$. Putting the first into the second: $$160 + 80b = 80 + 80b$$, so $$160 = 80$$, which is false. The reason can be seen without algebra: the counts doubled when the input doubled, and a saturation curve that starts at the origin always bends below that.

(c) No. Two counts fit a line, an exponential and any number of quadratics equally well, and a quadratic can be found for any forecast for week 3 that you like, a fall among them. "Exponentially" is a claim about the family, and two points cannot support a claim about a family. The report would be right to say that the cases doubled in a week. Whether they double again is what the third week will show.

**Check.** The line and the exponential at the two given weeks: $$40 \times 1 = 40$$ and $$40 \times 2 = 80$$. $$20 \times 2 = 40$$ and $$20 \times 4 = 80$$.

**Answer:** (a) 120 by the line, 160 by the exponential, and 140 or any other number by a quadratic. (b) No. (c) It cannot be decided from two counts. They are consistent with exponential growth and do not show it.

</details>

**13.** After the first night of frost, the ice on a pond is measured every second day.

| Days of frost t | 2 | 4 | 6 | 8 |
| --- | --- | --- | --- | --- |
| Thickness, in cm | 4.2 | 6.0 | 7.3 | 8.5 |

(a) Fit a line through the first and the last measurement and find the residuals at days 4 and 6. What do they tell you? (b) Square the thicknesses and divide by the days. Which family does that test, and what is the formula? (c) Find the residuals of the new formula. (d) A skating club waits for 15 cm of ice. When does each of the two formulas promise it? (e) Why might ice grow like this?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The slope is $$\frac{8.5 - 4.2}{6} \approx 0.717$$ cm per day. The line gives $$4.2 + 2 \times 0.717 = 5.63$$ for day 4 and $$4.2 + 4 \times 0.717 = 7.07$$ for day 6. The residuals are $$6.0 - 5.63 = 0.37$$ and $$7.3 - 7.07 = 0.23$$ cm. Both are positive, and both are larger than a measurement to the millimetre can be wrong. The points arch above the line: the family is wrong. The differences say the same: 1.8, 1.3 and 1.2 cm, falling.

(b) $$\frac{y^2}{t}$$: $$\frac{17.64}{2} = 8.82$$, $$\frac{36}{4} = 9.00$$, $$\frac{53.29}{6} = 8.88$$ and $$\frac{72.25}{8} = 9.03$$. All are close to 9. If $$y^2 = 9t$$, then $$y = 3\sqrt{t}$$: a power function with $$p = \frac{1}{2}$$.

(c) The formula gives 4.24, 6.00, 7.35 and 8.49. The residuals are −0.04, 0.00, −0.05 and 0.01 cm. They are as small as the rounding of the measurements, and their signs are mixed.

(d) *The root:* $$3\sqrt{t} = 15$$ gives $$\sqrt{t} = 5$$, so day 25. *The line:* $$4.2 + 0.717\,(t - 2) = 15$$ gives $$t - 2 = 15.07$$, so day 17. The line promises safe ice eight days too early.

(e) The ice that is already there insulates the water below it from the cold air. The thicker the ice, the more slowly the next layer freezes. A rate of growth that falls as the thickness rises produces a curve of this shape.

**Check.** The doubling test on the data, as a second opinion: from day 2 to day 4 the factor is $$\frac{6.0}{4.2} = 1.43$$, and from day 4 to day 8 it is $$\frac{8.5}{6.0} = 1.42$$. Both are close to 1.41, the factor for $$p = \frac{1}{2}$$ in the table of Step 6.

**Answer:** (a) The residuals are +0.37 and +0.23 cm, both on the same side: not a line. (b) A square root: $$y = 3\sqrt{t}$$. (c) −0.04, 0.00, −0.05 and 0.01 cm. (d) Day 25 by the root, day 17 by the line. (e) The ice insulates the water, so it grows more slowly as it gets thicker.

</details>

## In a paper

> What that pressure should be according to the Hypothesis, that supposes the pressures and expansions to be in reciprocal proportion.

Robert Boyle, *A Defence of the Doctrine Touching the Spring and Weight of the Air*, 1662. This is the heading of the last column of a table, quoted here from a modern transcription of it. The table is one of the first in science to set measurements next to the values that a formula predicts for them, which is exactly move 4 of this lesson.

Boyle trapped a parcel of air in the short, closed leg of a glass tube bent like the letter J, and poured mercury into the long leg. The more mercury, the more the air was squeezed. His column A is the space that the air took up, in marks on the tube. Column D is the pressure on it, in inches of mercury. Column E is the prediction. "Reciprocal proportion" is inverse proportion: pressure $$= \frac{c}{\text{space}}$$. Six of his 25 rows:

| A: space | 48 | 40 | 32 | 24 | 16 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| D: pressure measured | $$29\tfrac{2}{16}$$ | $$35\tfrac{5}{16}$$ | $$44\tfrac{3}{16}$$ | $$58\tfrac{13}{16}$$ | $$87\tfrac{14}{16}$$ | $$117\tfrac{9}{16}$$ |
| E: pressure predicted | $$29\tfrac{2}{16}$$ | 35 | $$43\tfrac{11}{16}$$ | $$58\tfrac{2}{8}$$ | $$87\tfrac{3}{8}$$ | $$116\tfrac{4}{8}$$ |

{% include figure.html name="choose-boyle" caption="All 25 of Boyle's measurements, with the curve of his hypothesis. Half the space, twice the pressure, and again." %}

Now do what the lesson says.

*Test.* The doubling test: from 48 to 24 the space is halved, and the pressure goes from 29.125 to 58.8125, a factor of 2.02. From 24 to 12 the factor is 2.00. Half the space, twice the pressure: $$p = -1$$. The product test says the same. $$A \times D$$ for the six rows is 1,398, 1,412.5, 1,414, 1,411.5, 1,406 and 1,410.75. The products agree to about 1%.

*Fit.* The family has one parameter. Boyle took it from his first row: $$c = 48 \times 29\tfrac{2}{16} = 1{,}398$$. Column E is $$\frac{1{,}398}{A}$$. Try it: $$\frac{1{,}398}{32} = 43.6875 = 43\tfrac{11}{16}$$ and $$\frac{1{,}398}{12} = 116.5$$, as he printed. He rounded to the fractions of an inch that he could read: $$\frac{1{,}398}{40} = 34.95$$ stands in the table as 35.

*Check.* The residuals D − E for the six rows are 0, 0.31, 0.50, 0.56, 0.50 and 1.06 inches. They are small, none more than 1.2% of its pressure, and Boyle took the agreement as good. A reader of this lesson sees one thing more: after the first, they are all positive. That is a pattern, and it has a plain cause. The single parameter was fitted to a single row, so whatever error that row carries is passed on to every prediction. Take the average of all 25 products instead, about 1,408, and the residuals of the six rows become −0.21, 0.11, 0.18, 0.14, −0.13 and 0.22: smaller, and of both signs.

*How far it holds.* Boyle's table runs from 48 marks down to 12, a compression to a quarter. The law that carries his name is used far beyond that, and it fails in the end: at very high pressures a real gas takes up more space than the formula allows, because its molecules have a size of their own. The table could not show this, and Boyle did not claim it.

## In code

Optional. Nothing later depends on it.

The tests of this lesson are a few lines each.

```python
def differences(values):
    """The differences between neighbouring values."""
    return [b - a for a, b in zip(values, values[1:])]


def ratios(values):
    """The ratios of neighbouring values."""
    return [b / a for a, b in zip(values, values[1:])]


def rounds(values):
    """How many rounds of differences it takes until all values are equal."""
    count = 0
    while max(values) != min(values):
        values = differences(values)
        count += 1
    return count


if __name__ == "__main__":
    turbine = [32, 108, 256, 500, 864]
    print(differences(turbine), differences(differences(turbine)))
    print(rounds([4, 9, 14, 19, 24]), rounds([1, 3, 6, 10, 15]), rounds(turbine))
    print([round(r, 3) for r in ratios([500, 600, 720, 864])])
    print(rounds([2, 6, 18, 54, 162]))
```

It prints `[76, 148, 244, 364] [72, 96, 120]`, then `1 2 3`, then `[1.2, 1.2, 1.2]`, then `4`. One round of differences for the line, two for the cables, three for the turbine. The last line is a warning. The exponential table needs four rounds, and that is only because a table with five values has nothing left after four rounds. A count that equals the number of values minus one means "the differences never settled". A polynomial of the degree 4 does run through these five points, but one runs through any five points, so that says nothing.

Task: put the six rows of Boyle's table from "In a paper" into a program. Print the products $$A \times D$$, the residuals for Boyle's constant 1,398, and the residuals for the average of the six products.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
from fractions import Fraction as F

ROWS = [
    (48, 29 + F(2, 16)),
    (40, 35 + F(5, 16)),
    (32, 44 + F(3, 16)),
    (24, 58 + F(13, 16)),
    (16, 87 + F(14, 16)),
    (12, 117 + F(9, 16)),
]


def residuals(rows, constant):
    """Measured pressure minus constant / space, for each row."""
    return [round(float(d - constant / F(a)), 2) for a, d in rows]


if __name__ == "__main__":
    products = [a * d for a, d in ROWS]
    print([float(p) for p in products])
    print(residuals(ROWS, 1398))
    average = sum(products) / len(products)
    print(round(float(average), 1), residuals(ROWS, average))
```

It prints

```text
[1398.0, 1412.5, 1414.0, 1411.5, 1406.0, 1410.75]
[0.0, 0.36, 0.5, 0.56, 0.5, 1.06]
1408.8 [-0.22, 0.09, 0.16, 0.11, -0.17, 0.16]
```

Two numbers differ a little from the text. The second residual is 0.36 here and 0.31 there, because Boyle printed 35 where the exact prediction is 34.95. And the average of these six products is 1,408.8, a little above the 1,408 of all 25 rows. The picture is the same: with the constant taken from one row, every other row lies above its prediction. With the constant taken from all the rows, the rows lie on both sides.

</details>
