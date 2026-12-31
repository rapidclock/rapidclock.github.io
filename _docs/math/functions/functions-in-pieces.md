---
title: "Functions in Pieces"
description: "Many rules change from one range of inputs to the next: tax bands, tariffs, fees per started hour. You learn to write such a rule as one function given by cases, to evaluate, graph and invert it, to tell a kink from a jump, and to use floor, ceiling and remainder the way computer science papers do, negative numbers included."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/functions/rational-functions/
next:
  - /math/functions/choosing-a-function/
---

## The problem

A country taxes income in bands. Nothing is paid on the first 12,000 of a year's income. 20% is paid on the part between 12,000 and 50,000. 40% is paid on the part above 50,000.

A worker who earns 49,000 is offered a rise to 52,000 and thinks of refusing it. "Now I pay 20% of 49,000, which is 9,800. With the rise I would be in the 40% band and pay 40% of 52,000, which is 20,800. A rise of 3,000 would cost me 11,000."

Both figures are wrong, and the rule says so in the words "on the part". At 49,000 the tax is 20% of the 37,000 that lie above 12,000, which is 7,400. At 52,000 it is 20% of the 38,000 between the two limits and 40% of the 2,000 above the second:

$$0.2 \times 38{,}000 + 0.4 \times 2{,}000 = 7{,}600 + 800 = 8{,}400$$

The rise of 3,000 costs 1,000 in tax and leaves 2,000.

{% include figure.html name="piece-tax" caption="The tax against the income. Three straight pieces that join up. At a limit the graph gets steeper, and it does not jump." %}

The worker's mistake was to look for one formula, "tax = rate × income", where the rule has three. No single formula from the lessons so far describes this graph. Three formulas do, each on its own stretch of incomes.

**How do you write, evaluate, graph and reason about a function whose rule changes from one part of its domain to the next?**

## Building the idea

### Step 1: A function given by cases

Write x for the income and $$T(x)$$ for the tax. The rule in words becomes three formulas, each with the condition under which it holds.

$$T(x) = \begin{cases} 0 & \text{for } 0 \le x \le 12{,}000 \\[4pt] 0.2\,(x - 12{,}000) & \text{for } 12{,}000 < x \le 50{,}000 \\[4pt] 7{,}600 + 0.4\,(x - 50{,}000) & \text{for } x > 50{,}000 \end{cases}$$

This is a function **given by cases**, or a **piecewise** function. The brace does not mean "three functions". It is one function with one domain, and its rule says: look at the input, find the row whose condition it meets, and use the formula of that row and no other.

To evaluate it, do exactly that.

- $$T(9{,}000)$$: the first row applies. The tax is 0.
- $$T(30{,}000)$$: the second row. $$0.2 \times 18{,}000 = 3{,}600$$.
- $$T(80{,}000)$$: the third row. $$7{,}600 + 0.4 \times 30{,}000 = 19{,}600$$.

Where does the 7,600 in the third row come from? It is the tax on the first 50,000, which the second row gives at its upper end: $$0.2 \times 38{,}000$$. Each row starts with what the rows before it have collected. That is how every banded rule is built, and it is why the worker's sum was wrong: a higher band adds to the tax on the lower bands and does not replace it.

The conditions have two duties, and both come from the definition of a function in [lesson 3.1](/math/functions/what-a-function-is/): one output for every input of the domain.

- **They cover the domain.** Every income of 0 or more meets one of the three conditions.
- **They do not contradict each other.** No income meets two conditions with different results. That is the reason for the care with $$\le$$ and $$<$$ at 12,000 and at 50,000.

The inputs at which the formula changes, here 12,000 and 50,000, are called the **breakpoints**.

### Step 2: The graph, and what happens at a breakpoint

To draw the graph, draw each formula over its own stretch only. Then look at each breakpoint, because two things can happen there.

Put the breakpoint into the formulas on both sides of it.

| Breakpoint | Formula on the left gives | Formula on the right gives |
| --- | --- | --- |
| 12,000 | 0 | $$0.2 \times 0 = 0$$ |
| 50,000 | $$0.2 \times 38{,}000 = 7{,}600$$ | $$7{,}600 + 0.4 \times 0 = 7{,}600$$ |

Both times the two sides agree. The pieces meet, and the graph can be drawn without lifting the pen. Such a function is called **continuous**, a word that Stage 8 defines exactly. At the breakpoints the graph has a corner, a **kink**: the slope changes from 0 to 0.2 and from 0.2 to 0.4, and the height does not.

That settles the worker's fear in general. There is no jump, so nothing happens suddenly at a limit, and no piece is steeper than 0.4. So one unit more income never costs more than 0.40 in tax, at a breakpoint or anywhere else, and at least 0.60 of it stays with the worker. Both facts are needed. A tax without any jump, but with a slope above 1 on one piece, would still take more than the rise brings.

Two rates are hidden in the graph, and they are easy to confuse.

- The **marginal rate** is the slope of the piece you are on: the tax on the next unit of income. At 52,000 it is 40%.
- The **average rate** is the tax divided by the whole income. At 52,000 it is $$\frac{8{,}400}{52{,}000} \approx 16\%$$.

"I am in the 40% band" is a statement about the marginal rate. It says nothing about the share of the income that goes in tax.

### Step 3: Jumps

Pieces do not have to meet. A car park charges by this rule.

| Time parked | up to 1 hour | over 1, up to 2 hours | over 2, up to 4 hours | over 4 hours |
| --- | --- | --- | --- | --- |
| Fee | 2 | 4 | 6 | 10 |

$$P(t) = \begin{cases} 2 & \text{for } 0 < t \le 1 \\[4pt] 4 & \text{for } 1 < t \le 2 \\[4pt] 6 & \text{for } 2 < t \le 4 \\[4pt] 10 & \text{for } t > 4 \end{cases}$$

{% include figure.html name="piece-steps" caption="A function made of flat pieces. The filled dot says that the end belongs to the piece, and the open circle says that it does not." %}

At each breakpoint the two sides disagree. At $$t = 1$$ the left piece gives 2 and the right piece gives 4. The graph has a **jump**, and the function is not continuous there. A function made only of flat pieces is called a **step function**.

Two things about a graph with jumps.

- **The dots carry information.** At $$t = 1$$ the fee is 2, not 4, because the first row has $$\le$$. The filled dot sits on the piece that owns the breakpoint, and the open circle on the piece that does not. Above every input there is exactly one filled point, as the vertical line test demands.
- **A jump is where small changes have large effects.** One minute more, from 60 to 61, doubles the fee. If a rule has a jump, there are inputs near it at which a small step in the wrong direction costs a lot. That is the grain of truth in the worker's fear, and problem 9 shows a rule in which the fear would be justified.

So the first question about any rule in pieces is: **do the pieces meet?** Put each breakpoint into both of its formulas and compare.

### Step 4: Absolute value, max and min are functions in pieces

Some functions that are written in one line are given by cases underneath. You know one already, the absolute value of [lesson 1.5](/math/algebra-refresher/inequalities-and-absolute-value/):

$$\lvert x \rvert = \begin{cases} x & \text{for } x \ge 0 \\[4pt] -x & \text{for } x < 0 \end{cases}$$

Check the second row with $$x = -3$$: $$-(-3) = 3$$. Two more are in daily use.

- $$\max(a, b)$$ is the larger of the two numbers, and $$\min(a, b)$$ is the smaller. So $$\max(0, x)$$ is x for positive x and 0 otherwise: a flat piece, a kink at 0, and then the line $$y = x$$. The network of [lesson 3.4](/math/functions/composing-functions/) was built from this function. In that field it is called the ReLU, the name that the paper of [lesson 3.2](/math/functions/reading-a-graph/) used.
- $$\min(\max(x, -1), 1)$$ keeps x between −1 and 1: values below −1 are raised to −1, values above 1 are lowered to 1, and the rest pass unchanged. Programmers call this clamping.

{% include figure.html name="piece-abs" caption="Three functions in pieces that are written in one line. Each kink sits where the inside of a bar or of a max changes its sign." %}

**To work with such a function, split it into its cases.** The breakpoints are the inputs at which the contents of the bars, or the difference of the two entries of a max, are zero. For $$\lvert 2x - 6 \rvert$$ that is $$x = 3$$:

$$\lvert 2x - 6 \rvert = \begin{cases} 2x - 6 & \text{for } x \ge 3 \\[4pt] 6 - 2x & \text{for } x < 3 \end{cases}$$

It works in the other direction too. The tax of Step 1 can be written in one line:

$$\begin{aligned} T(x) &= 0.2\,\max(0,\ x - 12{,}000) \\[4pt] &\quad {} + 0.2\,\max(0,\ x - 50{,}000) \end{aligned}$$

Each max is switched off below its breakpoint and adds a slope of 0.2 above it. Below 12,000 both are off. Between the limits one is on, and the slope is 0.2. Above 50,000 both are on, and the slope is 0.4. Test it at 52,000: $$0.2 \times 40{,}000 + 0.2 \times 2{,}000 = 8{,}400$$. Any graph made of straight pieces that join up can be built like this: take the line of the first piece, and add one switch for each kink, multiplied by the change of the slope there. For example $$\lvert x \rvert = -x + 2\,\max(0, x)$$: the slope starts at −1 and goes up by 2 at the kink.

### Step 5: Floor and ceiling

Two step functions are so useful that they have signs of their own.

- The **floor** of x, written $$\lfloor x \rfloor$$, is the largest whole number that is not above x. It rounds down.
- The **ceiling** of x, written $$\lceil x \rceil$$, is the smallest whole number that is not below x. It rounds up.

| x | 2.7 | 2 | 0.4 | −0.4 | −2 | −2.7 |
| --- | --- | --- | --- | --- | --- | --- |
| $$\lfloor x \rfloor$$ | 2 | 2 | 0 | −1 | −2 | −3 |
| $$\lceil x \rceil$$ | 3 | 2 | 1 | 0 | −2 | −2 |

Look at the negative columns. "Down" means towards the left on the number line, so $$\lfloor -2.7 \rfloor$$ is −3 and not −2. **The floor does not cut off the decimals.** Cutting off gives −2, and for negative numbers that is the ceiling.

{% include figure.html name="piece-floor" caption="Floor and ceiling. Both are stairs with steps of height 1. The floor owns the left end of each step and the ceiling owns the right end." %}

The definitions in words become inequalities, and the inequalities are what you calculate with. For a whole number n:

$$\begin{aligned} &\lfloor x \rfloor = n \iff n \le x < n + 1 \\[4pt] &\lceil x \rceil = n \iff n - 1 < x \le n \end{aligned}$$

So an equation with a floor or a ceiling in it has a whole interval of solutions. $$\lfloor x \rfloor = 4$$ holds for every x with $$4 \le x < 5$$.

Which of the two you need is decided by the question, and by nothing else.

- 130 people travel in buses with 48 seats. How many buses are needed? $$\frac{130}{48} \approx 2.71$$, and nobody may be left behind: $$\lceil 2.71 \rceil = 3$$.
- How many of the buses are full? $$\lfloor 2.71 \rfloor = 2$$.
- The car park of Step 3 charges 2 per started hour for the first two hours: for $$0 < t \le 2$$ the fee is $$2\,\lceil t \rceil$$. "Per started unit" is always a ceiling.

Rounding to the nearest whole number can be written with a floor as well: $$\lfloor x + \frac{1}{2} \rfloor$$. It sends 2.4 to 2 and 2.5 to 3.

### Step 6: The remainder

Divide 17 sweets among 5 children. Each child gets 3, and 2 are left: $$17 = 3 \times 5 + 2$$. The 3 is the quotient and the 2 is the remainder. For a whole number a and a positive whole number n the same can always be done in exactly one way:

$$\begin{aligned} &a = q \cdot n + r \\[4pt] &\text{with whole numbers } q \ \text{ and } r, \\[4pt] &\quad \text{ and } 0 \le r < n \end{aligned}$$

The quotient is a floor, $$q = \left\lfloor \frac{a}{n} \right\rfloor$$, and the remainder is what the floor left behind. It is written $$a \bmod n$$, read "a mod n":

$$a \bmod n = a - n \left\lfloor \frac{a}{n} \right\rfloor$$

The remainder is what you need for everything that goes round in a circle. A clock: 9 hours after 22 o'clock it is $$(22 + 9) \bmod 24 = 31 \bmod 24 = 7$$ o'clock. Days of the week go round mod 7, and the ciphers of [lesson 3.5](/math/functions/inverse-functions/) worked with remainders on division by 33.

The definition also covers negative a, and here it parts company with many calculators and programs. Take $$-7 \bmod 3$$:

$$\begin{aligned} &\left\lfloor \frac{-7}{3} \right\rfloor = \lfloor -2.33 \rfloor = -3 \\[4pt] &\text{so}\quad -7 \bmod 3 = -7 - 3 \times (-3) = 2 \end{aligned}$$

Check it: $$-7 = (-3) \times 3 + 2$$, and 2 lies between 0 and 3. A program that cuts off the decimals instead takes the quotient −2 and is left with −1. Its line is true as well, $$-7 = (-2) \times 3 + (-1)$$, but its remainder is negative.

{% include figure.html name="piece-mod" caption="Remainders on division by 3. With the floor the pattern 0, 1, 2 runs on through zero without a break. With cutting off it is mirrored at zero, and the remainders of negative numbers are negative." %}

Mathematics and nearly all papers mean the remainder with $$0 \le r < n$$. Example 3 is about what happens when a program means the other one.

Two numbers that leave the same remainder on division by n are called **congruent** mod n, written $$a \equiv b \pmod{n}$$. For example $$31 \equiv 7 \pmod{24}$$. It says the same as "n divides $$a - b$$". Stage 19 builds a whole arithmetic on this sign.

### Step 7: Counting with floors

Floors and ceilings appear in papers mostly because they count things. Four patterns cover nearly all of it.

1. **Multiples.** Among the numbers 1, 2, ..., n there are $$\left\lfloor \frac{n}{k} \right\rfloor$$ multiples of k. Up to 100 there are $$\lfloor \frac{100}{7} \rfloor = 14$$ multiples of 7.
2. **Whole numbers in an interval.** From a to b, both included, there are $$\lfloor b \rfloor - \lceil a \rceil + 1$$ whole numbers. (It takes $$a \le b$$, and it gives 0 when there are none.) Between 2.5 and 7.2 lie 3, 4, 5, 6 and 7: $$7 - 3 + 1 = 5$$.
3. **Boxes.** n things in boxes of k need $$\left\lceil \frac{n}{k} \right\rceil$$ boxes. If things, boxes and places are all counted from 0, thing number i lies in box $$\left\lfloor \frac{i}{k} \right\rfloor$$ at the place $$i \bmod k$$. That is how a program finds the row and the column of a cell, the page of a search result, and the block of a file.
4. **Halves.** Every whole number splits as $$n = \left\lfloor \frac{n}{2} \right\rfloor + \left\lceil \frac{n}{2} \right\rceil$$. Algorithms that cut their input in two cut it like this: 7 becomes 3 and 4.

One more is worth knowing, because many languages have a whole-number division that rounds down and no division that rounds up. For whole numbers n and $$k > 0$$:

$$\left\lceil \frac{n}{k} \right\rceil = \left\lfloor \frac{n + k - 1}{k} \right\rfloor$$

With 130 people and 48 seats: $$\lfloor \frac{177}{48} \rfloor = \lfloor 3.69 \rfloor = 3$$.

### Step 8: Reading a rule in pieces

Put the steps together into a routine for any function in pieces, whether it comes as a brace, as a table or as a paragraph of small print.

1. **List the breakpoints** and say which piece owns each one.
2. **Check the conditions.** Do they cover every input that can occur? Do two of them overlap, and if so, do the formulas agree there?
3. **Test each breakpoint from both sides.** Equal values mean a kink at most. Different values mean a jump.
4. **To evaluate,** find the row first and calculate second.
5. **To solve backwards,** for the input that gives a certain output, work piece by piece. Solve with the formula of a piece, and then check that the solution meets the condition of that piece. A solution that does not is thrown away.

Move 5 is where most mistakes are made, and Example 1 is about it.

## Why it works

**Why a rule in pieces is still one function.** A function has to give exactly one output for each input of its domain. If the conditions cover the domain, each input gets an output at least. If no two conditions hold together, or the formulas agree where they do, it gets one output at most. Nothing in the definition of a function asks for a single formula.

**Why every number has exactly one floor.** The intervals $$[n, n + 1)$$, for all whole numbers n, cut the number line into pieces that do not overlap and leave nothing out. Every x lies in exactly one of them, and the n of that interval is its floor. The same holds for the intervals $$(n - 1, n]$$ and the ceiling.

**Why the remainder lies between 0 and n.** Write q for $$\left\lfloor \frac{a}{n} \right\rfloor$$. By the inequality of Step 5, $$q \le \frac{a}{n} < q + 1$$. Multiply by the positive number n: $$qn \le a < qn + n$$. Subtract $$qn$$: $$0 \le a - qn < n$$. The middle is the remainder.

**Why the trick for rounding up works.** Divide n by k with a remainder: $$n = qk + r$$ with $$0 \le r < k$$. If $$r = 0$$, then $$\frac{n}{k} = q$$ exactly, and $$\frac{n + k - 1}{k} = q + \frac{k - 1}{k}$$, whose floor is q. If $$r \ge 1$$, the ceiling of $$\frac{n}{k}$$ is $$q + 1$$, and $$\frac{n + k - 1}{k} = q + \frac{r + k - 1}{k}$$ with $$k \le r + k - 1 < 2k$$, so its floor is $$q + 1$$ as well.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A function in pieces is read row by row: condition first, formula second. At a breakpoint, put the number into both neighbours and compare: equal means a kink, different means a jump. Floor is "the whole number at or to the left", ceiling is "at or to the right", and both turn into a pair of inequalities. The remainder is what the floor leaves behind, so it lies from 0 up to, but not including, the divisor. If you are unsure about any of these for negative numbers, try −2.7 and −7.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: From the income after tax back to the income

Three people in the country of this lesson know what was left of their income after tax: 9,000, 40,000 and 48,400. What did each of them earn?

**Asked.** Three incomes before tax. The function is known in the direction from income to tax, and the question runs the other way.

**Plan.** Build the function "income after tax", $$N(x) = x - T(x)$$, by cases. It cannot be inverted with one formula, so use move 5 of Step 8. First find the outputs at the breakpoints. They say which piece an output belongs to. Then invert that piece only.

**Work.**

*The function.* Subtract each row of T from x.

$$N(x) = \begin{cases} x & \text{for } 0 \le x \le 12{,}000 \\[4pt] 0.8\,x + 2{,}400 & \text{for } 12{,}000 < x \le 50{,}000 \\[4pt] 0.6\,x + 12{,}400 & \text{for } x > 50{,}000 \end{cases}$$

The second row is $$x - 0.2\,(x - 12{,}000)$$ and the third is $$x - 7{,}600 - 0.4\,(x - 50{,}000)$$.

*The breakpoints, seen from the output side.* $$N(12{,}000) = 12{,}000$$ and $$N(50{,}000) = 0.8 \times 50{,}000 + 2{,}400 = 42{,}400$$. The next row gives the same two values, $$0.8 \times 12{,}000 + 2{,}400 = 12{,}000$$ and $$0.6 \times 50{,}000 + 12{,}400 = 42{,}400$$, so the pieces meet. Every piece rises and none of them starts lower than the one before it ended. So N is increasing as a whole, and each output comes from one input only.

| Income after tax | up to 12,000 | over 12,000, up to 42,400 | over 42,400 |
| --- | --- | --- | --- |
| Piece | first | second | third |

*9,000.* First piece: $$x = 9{,}000$$.

*40,000.* Second piece: $$0.8\,x + 2{,}400 = 40{,}000$$, so $$x = \frac{37{,}600}{0.8} = 47{,}000$$.

*48,400.* Third piece: $$0.6\,x + 12{,}400 = 48{,}400$$, so $$x = \frac{36{,}000}{0.6} = 60{,}000$$.

{% include figure.html name="piece-net" caption="The income after tax against the income before tax. To go backwards, find the height on the vertical axis first. The breakpoints tell you which piece it meets." %}

**Close.** *Forwards again:* $$T(47{,}000) = 0.2 \times 35{,}000 = 7{,}000$$, and $$47{,}000 - 7{,}000 = 40{,}000$$. $$T(60{,}000) = 7{,}600 + 0.4 \times 10{,}000 = 11{,}600$$, and $$60{,}000 - 11{,}600 = 48{,}400$$. *Conditions:* 47,000 lies between 12,000 and 50,000, and 60,000 lies above 50,000, so each solution belongs to the piece that produced it.

*What the wrong piece does.* Put 48,400 into the second formula and you get $$x = 57{,}500$$. The number looks reasonable, but it does not meet the condition $$x \le 50{,}000$$ of its row, and $$N(57{,}500)$$ is 46,900. The check against the condition is what catches it.

The three people earned 9,000, 47,000 and 60,000.

### Example 2: Two phone plans

Plan A costs 10 a month and includes 5 gigabytes of data. Every started gigabyte beyond that costs 3. Plan B costs 22 a month for as much data as you like.

(a) Write the monthly cost of plan A as a function $$A(g)$$ of the gigabytes used. (b) Find the cost for 4.2, 5, 5.1, 8 and 9.3 gigabytes. (c) For which use is A cheaper than B, for which do they cost the same, and for which is B cheaper? (d) In the last six months you used 4.2, 6.5, 8.3, 9.6, 5.0 and 10.4 gigabytes. Which plan would have been cheaper? (e) Your average use was 7.33 gigabytes a month. A friend works out the cost of plan A for 7.33 gigabytes and multiplies by 6. Is that the cost of plan A over the six months?

{% include figure.html name="piece-plan" caption="The two plans. Plan A is flat and then climbs in stairs. Plan B is a flat line." %}

**Asked.** A function by cases, five values, three ranges of g, a comparison over six months, and a judgement about a short cut.

**Plan.** "Every started gigabyte" is a ceiling. Write A with two rows, evaluate row by row, and turn the comparison with 22 into an inequality for the ceiling.

<details class="check" markdown="1">
<summary>Your move: the function, (a). Then open.</summary>

Up to 5 gigabytes the cost is 10. Beyond that, the extra use is $$g - 5$$ gigabytes, and each started one costs 3.

$$A(g) = \begin{cases} 10 & \text{for } 0 \le g \le 5 \\[4pt] 10 + 3\,\lceil g - 5 \rceil & \text{for } g > 5 \end{cases}$$

The breakpoint 5 belongs to the first row. Test it from both sides: the first row gives 10, and just above 5 the ceiling is 1 and the second row gives 13. There is a jump of 3 at 5, and another one at 6, at 7 and at every whole number after that.

</details>

<details class="check" markdown="1">
<summary>Your move: the five values, (b). Then open.</summary>

$$A(4.2) = 10$$ and $$A(5) = 10$$, both by the first row.

$$A(5.1) = 10 + 3\,\lceil 0.1 \rceil = 13$$. A tenth of a gigabyte is a started gigabyte.

$$A(8) = 10 + 3\,\lceil 3 \rceil = 19$$. The ceiling of a whole number is the number itself.

$$A(9.3) = 10 + 3\,\lceil 4.3 \rceil = 10 + 15 = 25$$.

</details>

<details class="check" markdown="1">
<summary>Your move: the comparison with plan B, (c). Then open.</summary>

Up to 5 gigabytes A costs 10 and is cheaper. Beyond 5, compare $$10 + 3\,\lceil g - 5 \rceil$$ with 22. They are equal when the ceiling is 4.

- *A is cheaper* when $$\lceil g - 5 \rceil \le 3$$. A ceiling is at most 3 exactly when the number itself is at most 3: $$g - 5 \le 3$$, so $$g \le 8$$.
- *They cost the same* when $$\lceil g - 5 \rceil = 4$$. By Step 5 that is $$3 < g - 5 \le 4$$, so $$8 < g \le 9$$.
- *B is cheaper* when $$g > 9$$.

</details>

<details class="check" markdown="1">
<summary>Your move: the six months, (d) and (e). Then open.</summary>

(d) Plan A month by month: 10, 16, 22, 25, 10 and 28. The sum is 111. Plan B: $$6 \times 22 = 132$$. Plan A would have been cheaper by 21, although it cost more than plan B in two of the six months.

(e) No. $$A(7.33) = 10 + 3\,\lceil 2.33 \rceil = 19$$, and $$6 \times 19 = 114$$, not 111. The cost of the average use is not the average of the costs. For a straight line the two would agree, with or without a fixed fee: at $$10 + 3g$$ from the first gigabyte on, the six months would cost $$6 \times 10 + 3 \times 44 = 192$$ either way. For a function with a flat part and stairs they need not, so each month has to be put through the function by itself.

</details>

**Close.** *The ranges against the values:* $$A(8) = 19$$ is below 22, and $$A(9.3) = 25$$ is above, as (c) says. *One value from the middle range:* $$A(8.5) = 10 + 3 \times 4 = 22$$.

$$A(g)$$ is 10 up to 5 gigabytes and $$10 + 3\,\lceil g - 5 \rceil$$ beyond. Plan A is cheaper up to 8 gigabytes, the plans cost the same above 8 and up to 9, and plan B is cheaper above 9. Over the six months plan A would have cost 111 against 132.

### Example 3: A clock that shows minus two

A program shows the time in other cities. From the hour in universal time and the shift of the city it works out the local hour as

$$\text{local} = (\text{hour} + \text{shift}) \bmod 24$$

For Tokyo the shift is +9, and for New York it is −5 in winter. The programmer writes the line in Python as `(hour + shift) % 24` and tests it at 3 o'clock universal time: Tokyo shows 12 and New York shows 22. A colleague copies the same line into a program in JavaScript. At 3 o'clock universal time, New York shows −2.

(a) Work out $$(3 - 5) \bmod 24$$ by the definition of Step 6. (b) Explain where the −2 comes from, and whether it is a wrong calculation. (c) Find a line that gives the right hour in both languages.

Here is the plan. Work it before you open the solution.

**Plan.** Divide −2 by 24 with a remainder, once with the floor and once by cutting off. Write both results in the form $$a = q \cdot n + r$$ and compare them with the conditions of Step 6.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\left\lfloor \frac{-2}{24} \right\rfloor = \lfloor -0.083 \rfloor = -1$$. So $$-2 \bmod 24 = -2 - 24 \times (-1) = 22$$. New York shows 22 o'clock, on the day before.

(b) JavaScript cuts off the decimals of $$-0.083$$ and takes the quotient 0. The remainder is then $$-2 - 24 \times 0 = -2$$.

$$\begin{aligned} &-2 = (-1) \times 24 + 22 \\[4pt] &-2 = 0 \times 24 + (-2) \end{aligned}$$

Both lines are true. They are two different divisions with a remainder, and only the first has a remainder between 0 and 24. The sign `%` stands for the first in Python and for the second in JavaScript, in C and in Java. For hours and shifts that are not negative the two agree, which is why the test with Tokyo showed nothing.

**The wrong turn.** "A remainder is a remainder, and `%` computes it." The colleague trusted a sign to mean in one language what it means in another, and tested with inputs for which the difference does not show.

*How to notice:* say what range the result must lie in before you run anything. An hour lies from 0 to 23. Then test with an input that makes the inside negative. For a rule with a remainder or a floor, a negative input belongs in every test.

(c) Add the divisor once, and take the remainder again:

$$\big((a \bmod 24) + 24\big) \bmod 24$$

In JavaScript: $$-2 + 24 = 22$$, and the remainder of 22 is 22. In Python: $$22 + 24 = 46$$, and the remainder of 46 is 22. For an input that is not negative, the 24 is added and taken away again. The line is right in both.

**Check.** The other city, by the definition: $$(3 + 9) \bmod 24 = 12$$. And New York at 7 o'clock universal time: $$(7 - 5) \bmod 24 = 2$$, with nothing negative inside, so both languages agree.

**Answer:** (a) 22. (b) The −2 is the remainder of a division that cuts off instead of rounding down. The arithmetic is right, and the remainder is not the one that the formula means. (c) `((hour + shift) % 24 + 24) % 24` gives 22 in both languages.

</details>

The same trap waits wherever a number is turned into a whole number. "Convert to an integer" cuts off in most languages, so −2.7 becomes −2, where the floor is −3. Problem 10 shows what that does to a chart.

## What people get wrong

- **Applying the rate of a band to everything.** A band rule taxes the part inside the band. *How to notice:* put a breakpoint into the formulas on both sides. If a rule in bands is fair, they agree.
- **Evaluating before choosing the row.** Putting the input into every row and picking the answer that looks best. *How to notice:* write the condition next to your calculation and check the input against it.
- **Getting the breakpoint itself wrong.** $$\le$$ and $$<$$ decide who owns it. *How to notice:* evaluate at the breakpoint as a matter of routine. On a graph, look for the filled dot.
- **Solving backwards without checking the condition.** Each formula gives a candidate, and only the candidates that lie in their own piece are solutions. *How to notice:* put the solution back into the function, row and all.
- **Reading the floor as "cut off the decimals".** It is, for positive numbers only. *How to notice:* try −2.7. The floor is −3.
- **Using a floor where the question needs a ceiling.** Buses, boxes, pages and started hours round up. *How to notice:* ask what happens to the leftover people, things or minutes.
- **Trusting `%` with negative numbers.** *How to notice:* state the range of the result, 0 up to the divisor, and test with a negative input.
- **Rounding up with "divide, cut off, add one".** It is one too many whenever the division comes out even. *How to notice:* test with an exact multiple.
- **Averaging the inputs and then applying the function.** *How to notice:* look at the graph between the smallest and the largest input. If it is one straight line there, the short cut is safe. If there is a kink, a jump or a bend, put each input through the function separately.

## Your turn

Thirteen problems. For every function in pieces, write down the breakpoints and who owns them before you calculate.

### Warm-up

**1.** Let $$f(x) = \begin{cases} x^2 & \text{for } x < 1 \\[4pt] 3 - x & \text{for } 1 \le x < 4 \\[4pt] 2 & \text{for } x \ge 4 \end{cases}$$

(a) Find $$f(-2)$$, $$f(0.5)$$, $$f(1)$$, $$f(3.9)$$, $$f(4)$$ and $$f(10)$$. (b) Does the graph have a kink or a jump at 1, and at 4? (c) Solve $$f(x) = 1$$. (d) What is the range of f?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f(-2) = 4$$ and $$f(0.5) = 0.25$$ by the first row. $$f(1) = 3 - 1 = 2$$ and $$f(3.9) = -0.9$$ by the second. $$f(4) = 2$$ and $$f(10) = 2$$ by the third.

(b) At 1 the left formula gives $$1^2 = 1$$ and the right one gives 2: a jump, up by 1. At 4 the left formula gives $$3 - 4 = -1$$ and the right one gives 2: a jump, up by 3.

(c) Piece by piece. First row: $$x^2 = 1$$ gives $$x = -1$$ or $$x = 1$$. Only −1 meets the condition $$x < 1$$. Second row: $$3 - x = 1$$ gives $$x = 2$$, which meets $$1 \le x < 4$$. Third row: 2 is never 1. The solutions are −1 and 2.

(d) The first piece takes every value from 0 upwards: for $$y \ge 0$$ the input $$-\sqrt{y}$$ is below 1 and gives y. The second piece runs from 2 at $$x = 1$$ down towards −1, which it does not reach: the values in $$(-1, 2]$$. The third piece adds nothing new. Together: $$(-1, \infty)$$.

**Check.** The candidate $$x = 1$$ in (c): $$f(1) = 2$$, not 1. The row that produced it does not own the input 1.

**Answer:** (a) 4, 0.25, 2, −0.9, 2, 2. (b) Jumps at both. (c) $$x = -1$$ and $$x = 2$$. (d) $$(-1, \infty)$$.

</details>

**2.** Write each function by cases, without bars and without max. (a) $$\lvert 2x + 4 \rvert$$ (b) $$x + \lvert x \rvert$$ (c) $$\lvert x - 1 \rvert - \lvert x + 1 \rvert$$ (d) $$\max(x,\ 2 - x)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The inside is zero at −2. $$\lvert 2x + 4 \rvert = 2x + 4$$ for $$x \ge -2$$, and $$-2x - 4$$ for $$x < -2$$.

(b) For $$x \ge 0$$: $$x + x = 2x$$. For $$x < 0$$: $$x - x = 0$$. This is $$2\,\max(0, x)$$.

(c) Two breakpoints, −1 and 1, so three pieces.

- $$x < -1$$: both insides are negative. $$(1 - x) - (-x - 1) = 2$$.
- $$-1 \le x \le 1$$: the first inside is negative or zero, the second is not negative. $$(1 - x) - (x + 1) = -2x$$.
- $$x > 1$$: both are positive. $$(x - 1) - (x + 1) = -2$$.

The graph is flat at 2, falls from 2 to −2 between −1 and 1, and is flat at −2.

(d) The two entries are equal when $$x = 2 - x$$, at $$x = 1$$. For $$x \ge 1$$ the larger one is x. For $$x < 1$$ it is $$2 - x$$.

**Check.** One value in each piece of (c): at −3, $$4 - 2 = 2$$. At 0, $$1 - 1 = 0 = -2 \times 0$$. At 5, $$4 - 6 = -2$$. The pieces meet at the breakpoints: $$-2 \times (-1) = 2$$ and $$-2 \times 1 = -2$$.

**Answer:** (a) $$2x + 4$$ for $$x \ge -2$$, $$-2x - 4$$ for $$x < -2$$. (b) $$2x$$ for $$x \ge 0$$, 0 for $$x < 0$$. (c) 2 for $$x < -1$$, $$-2x$$ for $$-1 \le x \le 1$$, −2 for $$x > 1$$. (d) x for $$x \ge 1$$, $$2 - x$$ for $$x < 1$$.

</details>

**3.** (a) Find the floor and the ceiling of 3.99, 3.01, −0.5, −4, $$\frac{7}{2}$$ and $$-\frac{7}{2}$$. (b) Round 2.5, 2.49 and −2.5 with the formula $$\lfloor x + \frac{1}{2} \rfloor$$. (c) For which x is $$\lfloor x \rfloor = \lceil x \rceil$$, and what is $$\lceil x \rceil - \lfloor x \rfloor$$ for all other x?

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| x | 3.99 | 3.01 | −0.5 | −4 | 3.5 | −3.5 |
| --- | --- | --- | --- | --- | --- | --- |
| $$\lfloor x \rfloor$$ | 3 | 3 | −1 | −4 | 3 | −4 |
| $$\lceil x \rceil$$ | 4 | 4 | 0 | −4 | 4 | −3 |

(b) $$\lfloor 3 \rfloor = 3$$, $$\lfloor 2.99 \rfloor = 2$$ and $$\lfloor -2 \rfloor = -2$$. The formula rounds a number that lies exactly halfway upwards, so 2.5 becomes 3 and −2.5 becomes −2.

(c) They are equal exactly when x is a whole number: then both are x. Otherwise x lies strictly between two neighbouring whole numbers, the floor is the lower one and the ceiling is the upper one, and the difference is 1.

**Check.** The floor is never above x and the ceiling never below: for −0.5, $$-1 \le -0.5 \le 0$$. For −3.5, $$-4 \le -3.5 \le -3$$.

**Answer:** (a) floors 3, 3, −1, −4, 3, −4 and ceilings 4, 4, 0, −4, 4, −3. (b) 3, 2 and −2. (c) Equal for whole numbers, and otherwise the difference is 1.

</details>

**4.** Work out with the definition of Step 6. (a) $$47 \bmod 5$$ (b) $$100 \bmod 7$$ (c) $$-1 \bmod 7$$ (d) $$-15 \bmod 4$$ (e) It is 9 o'clock. What time is it 100 hours from now? (f) Today is a Wednesday. Number the days from Monday = 0 to Sunday = 6. Which day of the week is it in 100 days, and which was it 100 days ago?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$47 = 9 \times 5 + 2$$: the remainder is 2.

(b) $$100 = 14 \times 7 + 2$$: the remainder is 2.

(c) $$\lfloor -\frac{1}{7} \rfloor = -1$$, so $$-1 = (-1) \times 7 + 6$$: the remainder is 6.

(d) $$\lfloor -3.75 \rfloor = -4$$, so $$-15 = (-4) \times 4 + 1$$: the remainder is 1.

(e) $$(9 + 100) \bmod 24 = 109 \bmod 24$$. $$109 = 4 \times 24 + 13$$: it is 13 o'clock, four days later.

(f) Wednesday is day 2. In 100 days: $$102 \bmod 7$$. $$102 = 14 \times 7 + 4$$: day 4, a Friday. 100 days ago: $$(2 - 100) \bmod 7 = -98 \bmod 7$$. $$-98 = (-14) \times 7 + 0$$: day 0, a Monday.

**Check.** Every remainder lies from 0 up to, but not including, its divisor: 2, 2, 6, 1, 13, 4 and 0. For (f): 100 days are 14 weeks and 2 days. Two days after a Wednesday is a Friday, and two days before it is a Monday.

**Answer:** (a) 2. (b) 2. (c) 6. (d) 1. (e) 13 o'clock. (f) A Friday, and a Monday.

</details>

**5.** Which of these rules define a function on the set given? Say what is wrong with those that do not.

(a) On all real numbers: $$g(x) = x + 1$$ for $$x \le 2$$, and $$g(x) = 2x$$ for $$x \ge 2$$.

(b) On all real numbers: $$h(x) = x + 2$$ for $$x \le 2$$, and $$h(x) = 2x$$ for $$x \ge 2$$.

(c) On all real numbers: $$k(x) = 1$$ for $$x < 0$$, and $$k(x) = 2$$ for $$x > 0$$.

(d) On the positive whole numbers: $$c(n) = \frac{n}{2}$$ if n is even, and $$c(n) = 3n + 1$$ if n is odd.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Not a function. The input 2 meets both conditions, and the rows give $$2 + 1 = 3$$ and $$2 \times 2 = 4$$. One input would have two outputs.

(b) A function. The input 2 meets both conditions again, but both rows give 4. An overlap is harmless when the formulas agree on it.

(c) Not a function on all real numbers: no row says what $$k(0)$$ is. It is a function on the smaller domain of all x other than 0.

(d) A function. Every positive whole number is even or odd and never both, so the conditions cover the domain without overlap. Conditions do not have to be intervals.

**Check.** For (d), follow one input: $$c(6) = 3$$, $$c(3) = 10$$, $$c(10) = 5$$, $$c(5) = 16$$, and then 8, 4, 2, 1. Every step used exactly one row.

**Answer:** (b) and (d) are functions on the sets given. (a) gives two outputs at 2. (c) gives no output at 0.

</details>

The rule in (d) is famous. Start with any positive whole number and apply c again and again. Every start that anyone has ever tried arrives at 1 in the end. Nobody has been able to prove that every start does. The question is called the Collatz problem, and it has been open since the 1930s.

**6.** Find a formula by cases for the function in the figure. Then give its domain and its range, and say where it has a kink and where a jump.

{% include figure.html name="piece-find" caption="The graph for problem 6." %}

<details class="check" markdown="1">
<summary>Solution</summary>

*First piece.* From $$(-3, 1)$$ to $$(0, 4)$$: the slope is $$\frac{4 - 1}{0 + 3} = 1$$, and the line is $$y = x + 4$$. The left end is filled and the right end is open: $$-3 \le x < 0$$.

*Second piece.* Flat at 2, with both ends filled: $$0 \le x \le 2$$.

*Third piece.* From $$(2, 2)$$ to $$(5, -1)$$: the slope is $$\frac{-1 - 2}{5 - 2} = -1$$, and the line is $$y = 4 - x$$. The point $$(2, 2)$$ already belongs to the second piece, and the right end is filled: $$2 < x \le 5$$.

$$f(x) = \begin{cases} x + 4 & \text{for } -3 \le x < 0 \\[4pt] 2 & \text{for } 0 \le x \le 2 \\[4pt] 4 - x & \text{for } 2 < x \le 5 \end{cases}$$

*Domain:* $$[-3, 5]$$. *Range:* the first piece gives $$[1, 4)$$, the second gives 2, and the third gives $$[-1, 2)$$. Together: $$[-1, 4)$$. The value 4 is not reached, because the circle at $$(0, 4)$$ is open.

*At 0* the left formula gives 4 and the right one gives 2: a jump. *At 2* both sides give 2: a kink.

**Check.** The filled dots: $$f(-3) = 1$$, $$f(0) = 2$$, $$f(2) = 2$$ and $$f(5) = -1$$, each by the row that owns the input.

**Answer:** the formula above, with the domain $$[-3, 5]$$ and the range $$[-1, 4)$$. A jump at 0 and a kink at 2.

</details>

### In the wild

**7.** A worker is paid 18 an hour for the first 40 hours of a week and 27 for every hour beyond.

(a) Write the week's pay $$P(h)$$ by cases, and test whether the pieces meet. (b) Write it in one line with a max. (c) Find the pay for 35, 40 and 46 hours. (d) In one week the pay was 963, and in another 540. How many hours were worked? (e) For weeks of more than 40 hours, find a formula for the average pay per hour. What does it do as the weeks get longer?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$P(h) = \begin{cases} 18h & \text{for } 0 \le h \le 40 \\[4pt] 720 + 27\,(h - 40) & \text{for } h > 40 \end{cases}$$

At 40 the first row gives 720 and the second gives $$720 + 0$$. The pieces meet in a kink.

(b) $$P(h) = 18h + 9\,\max(0,\ h - 40)$$. Every hour earns 18, and the hours beyond 40 earn 9 more.

(c) $$P(35) = 630$$. $$P(40) = 720$$. $$P(46) = 720 + 27 \times 6 = 882$$.

(d) The pay at the breakpoint is 720. 963 is more, so the second row applies: $$27\,(h - 40) = 243$$, and $$h = 49$$. 540 is less, so the first row applies: $$h = \frac{540}{18} = 30$$.

(e) For $$h > 40$$: $$P(h) = 27h - 360$$, so the average is

$$\frac{27h - 360}{h} = 27 - \frac{360}{h}$$

This is a rational function of the kind met in [lesson 3.7](/math/functions/rational-functions/). It rises towards 27 and never reaches it, because the first 40 hours stay in the average for ever. At 46 hours it is 19.17, and at 60 hours it is 21.

**Check.** (b) at 46 hours: $$18 \times 46 + 9 \times 6 = 828 + 54 = 882$$, as in (c). (d): 49 is above 40 and 30 is below, so each solution lies in the piece that produced it.

**Answer:** (a) $$18h$$ up to 40 hours and $$720 + 27\,(h - 40)$$ beyond, with a kink at 40. (b) $$18h + 9\,\max(0, h - 40)$$. (c) 630, 720 and 882. (d) 49 hours and 30 hours. (e) $$27 - \frac{360}{h}$$, which climbs towards 27 without reaching it.

</details>

**8.** A search finds 1,234 results and shows 25 on a page.

(a) How many pages are there, and how many results are on the last one? (b) Results are numbered from 0, and so are the pages and the places on a page. On which page, and at which place on it, are result 1,000 and result 1,233? (c) A colleague computes the number of pages as "divide by 25, cut off the decimals, add 1" and tests it with 1,234. Find an input for which the formula is wrong. How often is it wrong? (d) Give a formula that uses only a division that rounds down, and test it on your input from (c).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\left\lceil \frac{1{,}234}{25} \right\rceil = \lceil 49.36 \rceil = 50$$ pages. The first 49 pages hold $$49 \times 25 = 1{,}225$$ results, and the last holds $$1{,}234 \bmod 25 = 9$$.

(b) Result i is on page $$\left\lfloor \frac{i}{25} \right\rfloor$$ at the place $$i \bmod 25$$. Result 1,000: page 40, place 0. Result 1,233: page 49, place 8. That is the last of the 9 places on the last of the 50 pages, as it should be for the last result.

(c) For 1,234 the formula gives $$49 + 1 = 50$$, which is right. For 1,250 it gives $$50 + 1 = 51$$, where 50 pages are enough. The formula is wrong for every exact multiple of 25, which is one count in 25. It also gives one page for no results at all. A single test with a typical number does not find a mistake of this kind.

(d) By Step 7: $$\left\lfloor \frac{n + 24}{25} \right\rfloor$$. For 1,250: $$\lfloor \frac{1{,}274}{25} \rfloor = \lfloor 50.96 \rfloor = 50$$. For 1,234: $$\lfloor \frac{1{,}258}{25} \rfloor = \lfloor 50.32 \rfloor = 50$$. For 0: $$\lfloor \frac{24}{25} \rfloor = 0$$.

**Check.** Count the results back from pages and places: $$49 \times 25 + 8 = 1{,}233$$ and $$40 \times 25 + 0 = 1{,}000$$.

**Answer:** (a) 50 pages, with 9 results on the last. (b) Page 40, place 0, and page 49, place 8. (c) It is wrong for 1,250 and for every other multiple of 25. (d) $$\lfloor \frac{n + 24}{25} \rfloor$$.

</details>

**9.** A family receives a housing benefit of 2,400 a year as long as it earns at most 30,000 a year. Above 30,000 it receives nothing.

(a) Write what the family has in a year, earnings plus benefit, as a function $$R(x)$$ of its earnings x. Is there a kink or a jump at 30,000? (b) The parents are offered more work, which would raise the earnings from 30,000 to 31,500. Should they be afraid of earning more? Compare with the worker of this lesson's opening. (c) For which earnings above 30,000 is the family worse off than at exactly 30,000? (d) A reform takes the benefit away step by step: for every unit earned above 30,000, the benefit goes down by 0.40, until it is used up. Write the new benefit with a max and the new $$R(x)$$ by cases. At which earnings is the benefit gone? Can earning more still leave the family with less?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$R(x) = \begin{cases} x + 2{,}400 & \text{for } 0 \le x \le 30{,}000 \\[4pt] x & \text{for } x > 30{,}000 \end{cases}$$

At 30,000 the first row gives 32,400 and the second gives 30,000. The graph jumps down by 2,400.

(b) Yes. $$R(30{,}000) = 32{,}400$$ and $$R(31{,}500) = 31{,}500$$. The extra work would leave the family with 900 less. The worker of the opening feared exactly this and was wrong, because the tax had no jump and took at most 40% of each further unit. Here the rule has a jump, and the fear is justified. The way to tell the two apart is the test of Step 2: put the breakpoint into both formulas.

(c) Above 30,000 the family has x, and it is worse off as long as $$x < 32{,}400$$. So for earnings above 30,000 and below 32,400.

(d) The benefit is $$B(x) = \max\big(0,\ 2{,}400 - 0.4\,(x - 30{,}000)\big)$$ for $$x \ge 30{,}000$$. It is used up when $$0.4\,(x - 30{,}000) = 2{,}400$$, at $$x = 36{,}000$$.

$$R(x) = \begin{cases} x + 2{,}400 & \text{for } 0 \le x \le 30{,}000 \\[4pt] 0.6\,x + 14{,}400 & \text{for } 30{,}000 < x \le 36{,}000 \\[4pt] x & \text{for } x > 36{,}000 \end{cases}$$

The middle row is $$x + 2{,}400 - 0.4\,(x - 30{,}000)$$. All three pieces rise, and they meet: at 30,000 both sides give 32,400, and at 36,000 both give 36,000. So more earnings always leave more. Between 30,000 and 36,000 each extra unit earned leaves 0.60.

{% include figure.html name="piece-cliff" caption="The rule with the jump, and the reform without it. Between 30,000 and 32,400 the old rule punishes earning more." %}

**Check.** The offer of (b) under the reform: $$R(31{,}500) = 0.6 \times 31{,}500 + 14{,}400 = 33{,}300$$, which is 900 more than at 30,000 and 60% of the extra 1,500.

**Answer:** (a) $$x + 2{,}400$$ up to 30,000 and x above, with a jump down by 2,400. (b) Yes: the family would have 900 less. (c) For earnings above 30,000 and below 32,400. (d) The benefit is gone at 36,000, and R is continuous and rising, so earning more never leaves less.

</details>

**10.** A monitoring system sorts events into buckets of five minutes. An event at the time t, in seconds, goes into the bucket that starts at $$300 \left\lfloor \frac{t}{300} \right\rfloor$$. The reference moment is noon, on each day anew, so the times of the morning are negative.

(a) Find the bucket for $$t = 1{,}000$$, 299, 300, −100, −300 and −301. (b) A programmer writes the rule as "divide by 300, convert to an integer, multiply by 300". In the chart, the bucket that starts at 0 holds about twice as many events as its neighbours, day after day. Find the mistake. (c) Which times, in whole seconds, end up in the bucket 0 under the programmer's rule, and how many are they?

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| t | 1,000 | 299 | 300 | −100 | −300 | −301 |
| --- | --- | --- | --- | --- | --- | --- |
| $$\frac{t}{300}$$ | 3.33 | 0.997 | 1 | −0.33 | −1 | −1.003 |
| Floor | 3 | 0 | 1 | −1 | −1 | −2 |
| Bucket starts at | 900 | 0 | 300 | −300 | −300 | −600 |

(b) Converting to an integer cuts off the decimals. For $$t = -100$$ it turns −0.33 into 0, where the floor gives −1. So the events of the five minutes before the reference moment land in the bucket 0 together with the events of the five minutes after it. The bucket is not busier than the others. It is twice as wide.

(c) Cutting off gives 0 for every $$\frac{t}{300}$$ strictly between −1 and 1. That is $$-300 < t < 300$$: the whole seconds from −299 to 299, which are 599 values. A correct bucket holds 300.

**Check.** With the floor, every bucket is equally wide. The bucket −300 holds the t with $$-1 \le \frac{t}{300} < 0$$, which are the 300 seconds from −300 to −1. The bucket 0 holds the 300 seconds from 0 to 299.

**Answer:** (a) 900, 0, 300, −300, −300 and −600. (b) The conversion to an integer cuts off instead of rounding down, so two buckets are merged at zero. (c) The 599 seconds from −299 to 299.

</details>

### Stretch

**11.** Prove or disprove. x and y are real numbers and n is a whole number.

(a) $$\lceil x \rceil = -\lfloor -x \rfloor$$ (b) $$\lfloor x + n \rfloor = \lfloor x \rfloor + n$$ (c) $$\lfloor x + y \rfloor = \lfloor x \rfloor + \lfloor y \rfloor$$ (d) $$\lfloor 2x \rfloor = 2\,\lfloor x \rfloor$$

<details class="check" markdown="1">
<summary>Solution</summary>

The tool for the proofs is the inequality of Step 5: $$\lfloor x \rfloor = m$$ exactly when $$m \le x < m + 1$$, and $$\lceil x \rceil = m$$ exactly when $$m - 1 < x \le m$$.

(a) True. Let $$m = \lfloor -x \rfloor$$. Then $$m \le -x < m + 1$$. Multiply by −1, which turns the inequalities round: $$-m - 1 < x \le -m$$. By the second inequality of Step 5 this says $$\lceil x \rceil = -m$$.

(b) True. Let $$m = \lfloor x \rfloor$$, so $$m \le x < m + 1$$. Add n: $$m + n \le x + n < m + n + 1$$. The number $$m + n$$ is whole, so it is the floor of $$x + n$$.

(c) False. Take $$x = y = 0.5$$. The left side is $$\lfloor 1 \rfloor = 1$$ and the right side is $$0 + 0 = 0$$. The two parts after the decimal point can add up to 1 or more, and then the left side is 1 larger.

(d) False. Take $$x = 0.5$$: the left side is 1 and the right side is 0. It is the case $$x = y$$ of (c).

**Check.** (a) with $$x = 2.7$$: $$\lceil 2.7 \rceil = 3$$ and $$-\lfloor -2.7 \rfloor = -(-3) = 3$$. (b) with $$x = -2.7$$ and $$n = 5$$: $$\lfloor 2.3 \rfloor = 2$$ and $$-3 + 5 = 2$$.

**Answer:** (a) and (b) are true. (c) and (d) are false, with 0.5 as a counterexample for both.

</details>

A whole number can be moved out of a floor, by (b). A sum cannot be split, by (c). The first is used constantly, and the second is the mistake to avoid.

**12.** (a) How many of the numbers from 1 to 1,000 are multiples of 7? (b) How many are multiples of 7 or of 11? (c) How many whole numbers n satisfy $$13.2 \le n \le 57.9$$? (d) Show that $$n = \left\lfloor \frac{n}{2} \right\rfloor + \left\lceil \frac{n}{2} \right\rceil$$ for every whole number n. (e) Start with 1,000 and replace the number by the floor of its half, again and again. How many steps does it take to arrive at 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\left\lfloor \frac{1{,}000}{7} \right\rfloor = \lfloor 142.86 \rfloor = 142$$.

(b) Multiples of 11: $$\lfloor 90.9 \rfloor = 90$$. Adding 142 and 90 counts the numbers that are multiples of both twice. Those are the multiples of 77, because 7 and 11 have no factor in common: $$\lfloor 12.99 \rfloor = 12$$. (Do not make a habit of multiplying: a number is a multiple of both 4 and 6 when it is a multiple of 12, not only of 24.) So $$142 + 90 - 12 = 220$$.

(c) $$\lfloor 57.9 \rfloor - \lceil 13.2 \rceil + 1 = 57 - 14 + 1 = 44$$.

(d) Two cases. If n is even, $$\frac{n}{2}$$ is whole, both the floor and the ceiling are $$\frac{n}{2}$$, and their sum is n. If n is odd, $$\frac{n}{2}$$ lies exactly halfway between the whole numbers $$\frac{n - 1}{2}$$ and $$\frac{n + 1}{2}$$. The floor is the first, the ceiling is the second, and their sum is $$\frac{2n}{2} = n$$.

(e) 1,000, 500, 250, 125, 62, 31, 15, 7, 3, 1. That is 9 steps.

**Check.** (b) by another road for a small case: from 1 to 100 there are 14 multiples of 7, 9 of 11, and one of 77, so 22 in all, and listing them confirms it: 7, 11, 14, 21, 22, 28, 33, 35, 42, 44, 49, 55, 56, 63, 66, 70, 77, 84, 88, 91, 98, 99. (e): $$2^9 = 512 \le 1{,}000 < 1{,}024 = 2^{10}$$, so nine halvings is what one expects.

**Answer:** (a) 142. (b) 220. (c) 44. (d) Shown, by the cases even and odd. (e) 9 steps.

</details>

Part (e) is the reason why a search that halves a sorted list of 1,000 names is done after about ten looks. Stage 4 gives the count a name: it is the floor of the logarithm of n to the base 2.

**13.** The **fractional part** of x is $$\{x\} = x - \lfloor x \rfloor$$.

(a) Find the fractional parts of 2.7, 5, −2.7 and −0.25. (b) Describe the graph. What is the range, and what happens when x grows by 1? (c) Solve $$\left\lfloor \frac{x}{3} \right\rfloor = 4$$ and $$\lceil 2x \rceil = 7$$. (d) Someone tells you two things about a number x: rounded down it is 4, and rounded to the nearest whole number it is 5. What is x? And what about a number whose floor is 3 and whose ceiling is 5?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2.7 - 2 = 0.7$$. $$5 - 5 = 0$$. $$-2.7 - (-3) = 0.3$$. $$-0.25 - (-1) = 0.75$$.

(b) On each stretch from a whole number n to $$n + 1$$ the floor is n, so $$\{x\} = x - n$$: a straight line that rises from 0 to just below 1. At the next whole number it drops back to 0. The range is $$[0, 1)$$. By problem 11(b), adding 1 to x adds 1 to the floor as well, so the fractional part does not change: the graph repeats itself with every step of 1. A function that does this is called periodic, and Stage 6 is full of such functions.

{% include figure.html name="piece-saw" caption="The fractional part of x. The same tooth, again and again." %}

(c) $$\left\lfloor \frac{x}{3} \right\rfloor = 4$$ says $$4 \le \frac{x}{3} < 5$$, so $$12 \le x < 15$$. $$\lceil 2x \rceil = 7$$ says $$6 < 2x \le 7$$, so $$3 < x \le 3.5$$.

(d) The floor is 4: $$4 \le x < 5$$. The nearest whole number is 5: $$\lfloor x + \frac{1}{2} \rfloor = 5$$, so $$5 \le x + \frac{1}{2} < 6$$ and $$4.5 \le x < 5.5$$. Both hold for $$4.5 \le x < 5$$. The number cannot be found. Only this interval can. The second number does not exist: by problem 3(c) the ceiling and the floor of a number differ by 1 at most.

**Check.** (a): the fractional part of a negative number is not what stands after its decimal point. For −2.7 it is 0.3, and $$-3 + 0.3 = -2.7$$. (c): at the ends, $$\lfloor \frac{12}{3} \rfloor = 4$$ and $$\lfloor \frac{15}{3} \rfloor = 5$$. $$\lceil 7 \rceil = 7$$ and $$\lceil 6 \rceil = 6$$.

**Answer:** (a) 0.7, 0, 0.3 and 0.75. (b) A row of equal teeth that rise from 0 to just below 1, with the range $$[0, 1)$$, repeating with every step of 1. (c) $$12 \le x < 15$$, and $$3 < x \le 3.5$$. (d) It cannot be decided: x is anywhere from 4.5 up to, but not including, 5. A number with the floor 3 and the ceiling 5 does not exist.

</details>

## In a paper

> The algorithm offers both liveness and safety provided at most $$\left\lfloor \frac{n-1}{3} \right\rfloor$$ out of a total of n replicas are simultaneously faulty.

Miguel Castro and Barbara Liskov, "Practical Byzantine Fault Tolerance", *Proceedings of the Third Symposium on Operating Systems Design and Implementation*, 1999, from the introduction. A service that must not fail is run on several machines at once, the replicas, which vote on every step. The paper is about replicas that fail in the worst possible way: they do not just stop, they may send wrong answers, and different wrong answers to different machines. It is the basis of many later systems, among them the ones behind several digital currencies.

The sentence is a function in pieces. Read it as $$f(n) = \left\lfloor \frac{n - 1}{3} \right\rfloor$$, the number of faulty replicas that n replicas can survive, and tabulate it.

| Replicas n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Faults survived | 0 | 0 | 0 | 1 | 1 | 1 | 2 | 2 | 2 | 3 |

The floor makes stairs. Three machines survive no fault at all. The fourth machine buys the first fault, and the fifth and sixth buy nothing. A reader who wants to survive f faults reads the stairs backwards, at the left end of each step: $$n = 3f + 1$$. That is the form in which the paper states it later on.

Where does the floor come from? The paper gives the reason in a few sentences of its third section, and they can be followed with $$n = 4$$ and $$f = 1$$. A replica cannot wait for all four answers, since the faulty one may never answer. So it must be able to go on after three. But the missing answer may come from an honest machine that is only slow, and then one of the three answers in hand is from the faulty one. In general a replica goes on after $$n - f$$ answers. Up to f of these may be false, so the honest ones among them are only sure to number $$n - 2f$$. They must still be in the majority:

> Even so, there must still be enough responses that those from non-faulty replicas outnumber those from faulty ones, i.e., n−2f > f. Therefore n > 3f.

With $$n = 4$$ and $$f = 1$$: two honest answers against one. With $$n = 3$$ and $$f = 1$$ it would be one against one, and no decision.

The last step, from $$n > 3f$$ to the floor, is a pattern worth keeping. For whole numbers, "greater than" can be turned into "at least one more":

$$\begin{aligned} &3f < n \ \iff 3f \le n - 1 \\[4pt] &\quad \iff f \le \frac{n - 1}{3} \ \iff f \le \left\lfloor \frac{n - 1}{3} \right\rfloor \end{aligned}$$

The last step holds because f is whole: a whole number is at most $$\frac{n - 1}{3}$$ exactly when it is at most the floor of it. The $$-1$$ is what the strict inequality leaves behind. Without it, $$\lfloor \frac{n}{3} \rfloor$$ would promise that three machines survive one fault, and the table says that they do not.

## In code

Optional. Nothing later depends on it.

Python has both divisions with a remainder. The signs `//` and `%` use the floor, as Step 6 does. Converting with `int` cuts off.

```python
import math


def divide(a, n):
    """Quotient and remainder with the floor: a = q * n + r and 0 <= r < n."""
    q = math.floor(a / n)
    return q, a - q * n


def cut(a, n):
    """Quotient and remainder after cutting off the decimals, as C and Java do."""
    q = int(a / n)
    return q, a - q * n


if __name__ == "__main__":
    for a in (7, -7):
        print(a, divide(a, 3), cut(a, 3), (a // 3, a % 3))
    print(math.floor(-2.7), int(-2.7), math.ceil(-2.7))
    print((3 - 5) % 24, cut(3 - 5, 24)[1], (cut(3 - 5, 24)[1] + 24) % 24)
```

It prints

```text
7 (2, 1) (2, 1) (2, 1)
-7 (-3, 2) (-2, -1) (-3, 2)
-3 -2 -2
22 -2 22
```

For 7 all three agree. For −7 the floor gives the quotient −3 and the remainder 2, cutting off gives −2 and −1, and Python's own signs side with the floor. The third line shows that `int` is the ceiling for a negative number. The last line is Example 3: 22 by the definition, −2 by cutting off, and 22 again after the repair.

Task: write `tax(income, brackets)` for any rule in bands. The bands are given as a list of pairs (start, rate) in rising order, and each rate applies to the part of the income from its start to the next start. Test it with the rule of this lesson against the one-line formula of Step 4, and use it to check Example 1.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
def tax(income, brackets):
    """Tax on an income. brackets: (start, rate) pairs, in rising order of start."""
    total = 0.0
    for i, (start, rate) in enumerate(brackets):
        end = brackets[i + 1][0] if i + 1 < len(brackets) else float("inf")
        part = min(income, end) - start
        if part > 0:
            total += rate * part
    return total


def one_line(income):
    """The same tax for the rules of this lesson, written with max."""
    return 0.2 * max(0, income - 12000) + 0.2 * max(0, income - 50000)


if __name__ == "__main__":
    rules = [(0, 0.0), (12000, 0.2), (50000, 0.4)]
    incomes = (9000, 12000, 49000, 50000, 52000, 80000)
    print([round(tax(x, rules)) for x in incomes])
    print([round(one_line(x)) for x in incomes])
    print([round(x - tax(x, rules)) for x in (9000, 47000, 60000)])
```

It prints

```text
[0, 0, 7400, 7600, 8400, 19600]
[0, 0, 7400, 7600, 8400, 19600]
[9000, 40000, 48400]
```

The line `part = min(income, end) - start` is the phrase "on the part" of the rule: the piece of the income that lies inside the band. It is negative when the income does not reach the band, and then nothing is added. The program never asks which band the income "is in". It goes through all the bands and lets each one tax its own part, which is how the rule is meant.

</details>
