---
title: "Log Scales"
description: "How to read a plot whose axes multiply instead of add. You learn to read a value between the marks of a log axis, to recognise an exponential as a straight line on a semi-log plot and a power law as a straight line on a log-log plot, to read the rate or the exponent off the line, and to see what a log axis hides."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/exponentials-and-logarithms/power-laws-and-scaling/
next:
  - /math/exponentials-and-logarithms/mixed-practice/
---

## The problem

In September 2001, reading the three billion letters of one person's DNA cost about 95 million dollars. In May 2022 it cost 525 dollars. The National Human Genome Research Institute of the United States has published the cost a few times every year since 2001: 78 numbers in all. Here are six of them.

| | Sep 2001 | Oct 2004 | Oct 2007 | Jan 2010 | Oct 2015 | May 2022 |
| --- | --- | --- | --- | --- | --- | --- |
| cost in dollars | 95,263,072 | 18,519,312 | 7,147,571 | 46,774 | 1,245 | 525 |

Ask what a historian of the technology would ask: **in which years did the cost fall fastest?** The obvious approach is to plot all 78 numbers and look.

{% include figure.html name="logs-genome-plain" caption="The 78 published costs on ordinary axes. The plot seems to say that everything happened before 2005." %}

The plot gives a clear answer: at the very beginning. From September 2001 to October 2004 the cost fell by 77 million dollars. After 2008 the curve lies on the axis, and nothing seems to happen at all.

The table says something else. From 2001 to 2004 the cost fell to about a fifth: $$95{,}263{,}072 / 18{,}519{,}312 \approx 5.1$$. From October 2007 to January 2010, in a little over two years, it fell to one part in 153: $$7{,}147{,}571 / 46{,}774 \approx 153$$. Those were the years in which a new kind of sequencing machine replaced the old one. On the plot they are a last small step down to the axis, a fourteenth of its height.

The plot is not wrong. It answers the question "by how many dollars did the cost fall?", and by that measure nothing after 2005 can compete with a fall of 77 million. The question was about how fast, and "fast" for a cost that shrinks means the factor by which it shrinks. An axis made of equal steps of dollars is the wrong ruler for factors.

**How do you draw an axis that shows factors, and what can you read off a plot that is drawn on it?**

## Building the idea

### Step 1: An axis for factors

On an ordinary axis the position of a number is proportional to the number. Equal distances mean equal differences: from 20 to 40 is as far as from 60 to 80.

Build a different axis. Put a number at a position proportional to its logarithm. With the logarithm to base 10 from lesson [4.3](/math/exponentials-and-logarithms/logarithms/), the number 1 goes to position 0, because $$\log_{10} 1 = 0$$. The number 10 goes to position 1, the number 100 to position 2, and 1,000 to position 3. Every step of one unit multiplies by 10.

Where does 2 go? To $$\log_{10} 2 \approx 0.301$$. And 20 goes to $$\log_{10} 20 \approx 1.301$$. So the step from 1 to 2 has the length 0.301, and the step from 10 to 20 has the same length. This is the quotient law of lesson [4.4](/math/exponentials-and-logarithms/laws-of-logarithms/) at work.

$$\log_{10} 20 - \log_{10} 10 = \log_{10} \tfrac{20}{10} = \log_{10} 2$$

The same holds for any two numbers a and b. The distance between them is $$\log_{10} b - \log_{10} a = \log_{10} (b/a)$$, and that depends on the quotient $$b/a$$ alone.

**On a log axis, equal distances mean equal factors.**

{% include figure.html name="logs-ruler" caption="The same seven numbers on a plain axis and on a log axis. On the log axis the step from 1 to 2 is as long as the step from 10 to 20, because both are a doubling." %}

A stretch of a log axis over which the value becomes ten times as large is called a **decade**. People also say an **order of magnitude**: "three orders of magnitude" is three decades, a factor of 1,000.

Three things follow at once, and each of them matters later.

- **There is no zero.** To the left of 1 come 0.1, 0.01, 0.001, each one decade further on, and the marks never arrive at 0. Zero is infinitely far away, and a negative number has no place on the axis at all.
- **The axis can begin anywhere.** A log axis from 100 to 100 million is as good as one from 1 to a million. No value is "the bottom".
- **Numbers of very different size get the same room.** The decade from 100 to 1,000 is as long as the decade from 10 million to 100 million.

The third point is what the genome costs need. From 95 million dollars down to 525 dollars is a factor of about 181,500, which is 5.26 decades. On a log axis each of these decades gets the same height, about a sixth of the plot below.

{% include figure.html name="logs-genome-log" caption="The same 78 costs on a log axis. Every point can be read, and the steepest part is plain to see: 2008 and 2009." %}

Now the plot answers the question. The steepest stretch is the one after October 2007. A plot with one log axis and one ordinary axis, like this one, is called a **semi-log plot**.

### Step 2: Reading between the marks

A printed log axis labels the decades only: 1,000, then 10,000. Between two labels it has eight small marks without labels. They stand for 2,000, 3,000 and so on up to 9,000, and they crowd together towards the upper end.

{% include figure.html name="logs-decade" caption="One decade, drawn large. The number above each mark is its share of the way across, which is the logarithm of 2, 3, 4 and so on." %}

The position of each mark is a logarithm you already know.

| mark | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| share of the decade | 0 | 0.30 | 0.48 | 0.60 | 0.70 | 0.78 | 0.85 | 0.90 | 0.95 | 1 |

You need to remember one of these: **2 sits at 0.30**. The others can be rebuilt. Since $$4 = 2 \cdot 2$$, the mark for 4 sits at $$0.30 + 0.30 = 0.60$$, and 8 sits at 0.90. Since $$5 = 10/2$$, the mark for 5 sits at $$1 - 0.30 = 0.70$$. And 3 sits just below the middle, at 0.48, because $$3^2 = 9$$ is just below 10.

**From a position to a value.** Find the labelled mark below the point. Estimate the share f of the decade that the point has covered. Then

$$\text{value} = \text{lower mark} \cdot 10^{f}$$

A point halfway between 1,000 and 10,000 has $$f = 0.5$$, and $$10^{0.5} = \sqrt{10} \approx 3.16$$. So the value is 3,162. It is not 5,500, the number halfway between 1,000 and 10,000 on an ordinary axis. The middle of a decade on a log axis is the geometric mean of its two ends, $$\sqrt{1{,}000 \cdot 10{,}000}$$, which you met in lesson 4.4.

A point three tenths of the way across has the value $$1{,}000 \cdot 10^{0.3} \approx 2{,}000$$. This is worth knowing for itself: **three tenths of a decade is a doubling**, wherever you start.

**From a value to a position.** Divide by the lower mark and take the logarithm. The cost of 7,743 dollars in October 2011 lies in the decade from 1,000 to 10,000, at the share $$\log_{10} 7.743 \approx 0.89$$. The cost of 1,245 dollars lies in the same decade at $$\log_{10} 1.245 \approx 0.10$$.

Look at the second of these in the figure. The point for 1,245 sits a tenth of the way up from 1,000, and the point for 7,743 sits a tenth of the way down from 10,000. Read as on an ordinary axis, they would be about 1,900 and 9,000.

### Step 3: A straight line on a semi-log plot is an exponential

Take an exponential function, $$y = c \cdot b^x$$, and take the logarithm of both sides. The product law and the rule for the logarithm of a power give

$$\log_{10} y = \log_{10} c + x \cdot \log_{10} b$$

On a semi-log plot the height of a point is $$\log_{10} y$$. So read the equation as "height equals a constant plus x times a constant". That is the equation of a straight line, with the slope $$\log_{10} b$$ and the height $$\log_{10} c$$ at $$x = 0$$.

It works in the other direction too. If the points lie on a straight line, the height is $$A + m\,x$$ for two numbers A and m, and then $$y = 10^{A + mx} = 10^A \cdot (10^m)^x$$. That is an exponential with $$c = 10^A$$ and $$b = 10^m$$.

**A straight line on a semi-log plot means: every equal step in x multiplies y by the same factor.** A steeper line means a larger factor. A falling line means decay.

To read the rate, take two points on the line that are far apart, $$(x_1, y_1)$$ and $$(x_2, y_2)$$. Over the stretch between them, y is multiplied by $$y_2/y_1$$. In the second formula below, the base of the logarithm is left open on purpose: a quotient of two logarithms is the same in every base. From the factor you get whichever form of the rate you need, as in lessons [4.1](/math/exponentials-and-logarithms/exponential-growth-and-decay/) and [4.5](/math/exponentials-and-logarithms/exponential-and-logarithmic-equations/).

$$\begin{aligned} &b = \left(\frac{y_2}{y_1}\right)^{1/(x_2 - x_1)} \\[4pt] &\text{and}\quad T_{\text{double}} = (x_2 - x_1) \cdot \frac{\log 2}{\log (y_2/y_1)} \end{aligned}$$

For a falling line $$y_2/y_1$$ is below 1, its logarithm is negative, and the second formula gives a negative number: its size is the halving time.

There is a faster way that needs no formula. **Count the decades.** The slope of the line is a number of decades per unit of x. A doubling or a halving is 0.301 of a decade. So

$$T_{\text{half}} = \frac{0.301}{\text{decades per unit of } x}$$

Try it on the genome costs. Three stretches of the plot are close to straight.

| | Sep 2001 to Oct 2007 | Oct 2007 to Jan 2010 | Oct 2015 to May 2022 |
| --- | --- | --- | --- |
| years | 6.08 | 2.25 | 6.58 |
| cost at the start | 95,263,072 | 7,147,571 | 1,245 |
| cost at the end | 7,147,571 | 46,774 | 525 |
| decades | 1.125 | 2.184 | 0.375 |
| decades a year | 0.185 | 0.971 | 0.057 |
| halving time | 1.63 years | 0.31 years | 5.3 years |

Take the middle column. The cost fell by the factor $$7{,}147{,}571 / 46{,}774 \approx 152.8$$, and $$\log_{10} 152.8 \approx 2.184$$ decades. In 2.25 years that is $$2.184 / 2.25 \approx 0.971$$ decades a year: the cost fell to nearly a tenth, every year. The halving time is $$0.301 / 0.971 \approx 0.31$$ years, which is 3.7 months.

{% include figure.html name="logs-genome-rates" caption="Three stretches that are close to straight, and the halving time read off each. The dashed line shows a cost that halves every two years." %}

The dashed line is there for comparison. A cost that halves every two years falls $$0.301/2 \approx 0.15$$ decades a year. Before 2008 the cost of a genome fell a little faster than that. In 2008 and 2009 it fell more than six times as steeply, $$0.971 / 0.15 \approx 6.5$$. After 2015 it fell less than half as steeply. All of this is read from slopes, and none of it could be seen on the first plot.

Two honest remarks. The points on a "straight stretch" of real data do not lie exactly on the line, and the halving time you read depends on which two points you take. On the first two stretches it depends a little. On the third it depends a lot, because there the points jump up and down by a third while the whole fall is small. Start at the 1,356 dollars of November 2016 instead of October 2015, and you read 4.0 years. Start at the 1,844 dollars of November 2017, and you read 2.5. Every choice gives more than two years, so "slower than the dashed line" is safe. The number 5.3 is not. And the stretch from 2010 to 2015 is not straight at all, so no line is drawn there. A rate can be read off a line only where there is one.

### Step 4: A straight line on a log-log plot is a power law

Now take a power law from lesson [4.6](/math/exponentials-and-logarithms/power-laws-and-scaling/), $$y = c \cdot x^p$$, and take the logarithm of both sides.

$$\log_{10} y = \log_{10} c + p \cdot \log_{10} x$$

This time the logarithm of x appears on the right. So use a log axis for x as well. Then the position across is $$\log_{10} x$$, the height is $$\log_{10} y$$, and the equation says "height equals a constant plus p times the position across". A straight line again, and its slope is the exponent p. A plot with two log axes is called a **log-log plot**.

**A straight line on a log-log plot means: every equal factor in x multiplies y by the same factor.** That is the test for a power law from lesson 4.6, turned into a picture.

To read the exponent, take two points on the line. The exponent is the number of decades the line rises for each decade it runs across.

$$p = \frac{\log (y_2/y_1)}{\log (x_2/x_1)}$$

Here is a set of real numbers to try it on: the men's world records in running, as they were listed at the end of 2026, from 100 metres to the marathon of 42,195 metres.

{% include figure.html name="logs-records" caption="World record time against distance, on a log-log plot with decades of the same length on both axes. The line is drawn through the 1500 metres and the marathon." %}

The nine points look as if they lie on one line. Draw the line through the 1500 metres, run in 3:26.00, which is 206 seconds, and the marathon, run in 1:59:30, which is 7,170 seconds.

- Across: the distance grows by the factor $$42{,}195 / 1{,}500 = 28.13$$, and $$\log_{10} 28.13 \approx 1.449$$ decades.
- Up: the time grows by the factor $$7{,}170 / 206 \approx 34.81$$, and $$\log_{10} 34.81 \approx 1.542$$ decades.

So $$p \approx 1.542 / 1.449 \approx 1.064$$.

Read what the exponent says, with the rule about factors from lesson 4.6. Twice the distance takes $$2^{1.064} \approx 2.09$$ times as long, not twice as long. Each doubling of the distance makes the pace about 4.5% slower. Ten times the distance takes $$10^{1.064} \approx 11.6$$ times as long.

**Write the law through a point.** The constant c of $$y = c\,x^p$$ is the value at $$x = 1$$. Here that would be the record for a race of one metre, 0.086 seconds, which means nothing. On a log-log plot, $$x = 1$$ is often far outside the picture. So write the line through a point that is in the picture.

$$T = 206 \cdot \left(\frac{d}{1{,}500}\right)^{1.064}$$

Test it on a record that the line was not drawn through. For 10,000 metres it gives $$206 \cdot 6.667^{1.064} \approx 206 \cdot 7.53 \approx 1{,}551$$ seconds, which is 25:51. The record is 26:11. The line misses by 1.3%.

Runners use exactly this. The engineer Peter Riegel published the rule $$T_2 = T_1 \cdot (D_2/D_1)^{1.06}$$ in 1977, for races that last between about 3.5 minutes and 4 hours, and race-time calculators still use it with his exponent 1.06.

**A ruler works only if the decades match.** In the figure a decade is as long across as it is upward. On such a plot you can measure the slope with a ruler: millimetres up divided by millimetres across. Most printed plots are not like that. They stretch one axis to fill the page. Then a ruler gives a wrong exponent, and you have to count decades or compute from two points.

### Step 5: Which paper makes it straight?

Steps 3 and 4 fit into one table, together with two families you have known for longer. Ask two questions of your data: what do I do to x, and what happens to y?

| | y gains the same amount | y is multiplied by the same factor |
| --- | --- | --- |
| **equal amounts added to x** | linear, $$y = mx + c$$. Straight on plain axes. | exponential, $$y = c\,b^x$$. Straight with a log axis for y. |
| **x multiplied by equal factors** | logarithmic, $$y = a + k \log x$$. Straight with a log axis for x. | power law, $$y = c\,x^p$$. Straight with log axes for both. |

The rule behind the table: a quantity that changes by factors gets a log axis, and a quantity that changes by amounts gets a plain one.

{% include figure.html name="logs-three-papers" caption="The same two curves on three kinds of axes. Each family is straight on exactly one of them." %}

The logarithmic family in the lower left corner is the mirror image of the exponential, as the logarithm is the inverse of the exponential. An example is the search by halving from lesson 4.3. A sorted list of 1,000 names needs about 10 steps, a list of a million needs 20, and a list of a billion needs 30. Each factor of 1,000 in the length adds 10 steps. Plot the steps against the length with a log axis for the length, and you get a straight line that rises 3.32 steps per decade.

In practice you go through the table in order. Plot the data on plain axes. If it bends, try a log axis for y. If it still bends, try log axes for both. If y gains about the same amount for each doubling of x, try a log axis for x alone. The bend itself is a hint, as the figure shows. A power law flattens more and more on semi-log paper. An exponential gets steeper and steeper on log-log paper. Use the axes on which the data is straight, because a straight line is the one shape that the eye can judge, that two numbers describe, and that a ruler can carry on.

And be ready for the answer "none of them". Many curves are straight on no paper.

### Step 6: Axes that show the logarithm itself

There are two ways to draw a log axis, and papers use both.

- **A log scale.** The marks are spaced by the logarithm and labelled with the values: 1,000, 10,000, 100,000. All the figures above are drawn like this.
- **A plain axis for the logarithm.** The label says "$$\log_{10} N$$" and the marks read 3, 4, 5.

The picture is the same. The reading is different. On the second kind you have to undo the logarithm yourself: the mark 4 means $$N = 10^4$$, and a point halfway between the marks 3 and 4 means $$N = 10^{3.5} \approx 3{,}162$$.

The second kind has one advantage. The slope can be read as on any plain axis, and it has a direct meaning that depends on the base.

| the axis shows | one unit up means | the slope of a line against time is |
| --- | --- | --- |
| $$\log_{10} y$$ | ten times as much | decades per unit of time |
| $$\log_2 y$$ | twice as much | doublings per unit of time |
| $$\ln y$$ | e times as much, about 2.72 | the rate k in $$y = y_0\,e^{kt}$$ |

The last row is why chemists and pharmacologists plot the natural logarithm. If the points of $$\ln C$$ against the time lie on a line with the slope $$-0.2$$ per hour, then $$C = C_0\,e^{-0.2t}$$, and the rate constant of lesson [4.2](/math/exponentials-and-logarithms/the-number-e/) has been read straight off the plot.

To change between the rows, use one fact: a decade is $$\log_2 10 \approx 3.32$$ doublings, and it is $$\ln 10 \approx 2.30$$ units of the natural logarithm.

The **decibel**, written dB, is a unit of this kind. A level in decibels is ten times the logarithm to base 10 of a ratio of two powers. So 10 dB is one decade, a factor of 10 in power, and 3 dB is three tenths of a decade, a doubling.

One trap from lesson 4.3 comes back here. An axis labelled only "log" does not say which base. On a log-log plot the slope survives this, as "Why it works" shows. A value read from the marks does not.

### Step 7: What a log axis hides

A log axis shows factors well. It pays for this with four things that it shows badly or not at all.

**Zero and negative values vanish.** They have no position, and most plotting programs leave such points out without a word. If seven of your 50 servers had no failures this month, a plot of failures on a log axis shows 43 servers. Count the points.

**Height means nothing.** Since the axis can begin anywhere, the length of a bar from the bottom of the plot to a point is an accident of where the axis starts. On a log axis only the distance between two points carries meaning, and it means their quotient.

**A small gap is a large factor.** Suppose a decade is 20 mm long on the page. A point that sits 2 mm off a line is a tenth of a decade off, and $$10^{0.1} \approx 1.26$$: it misses by 26%. A point 6 mm off misses by a factor of 2. On a small plot, 60 mm high and covering six decades, a factor of 2 is 3 mm, not much more than the size of a dot.

**Sums bend.** A straight line needs one exponential or one power law. A sum of two is not straight. Take the running time from Example 3 of lesson 4.6, $$T(n) = 50n + 0.02n^2$$ milliseconds.

{% include figure.html name="logs-knee" caption="A sum of two power laws on a log-log plot. It follows the line of slope 1 on the left and the line of slope 2 on the right, and bends where the two terms are equal." %}

For small n the first term is far larger, and the curve follows a line of slope 1. For large n the second term wins, and the curve follows a line of slope 2. In between is a bend, a **knee**. It sits where the two terms are equal: $$50n = 0.02n^2$$ at $$n = 2{,}500$$. A reader who sees only the left part of this plot reads the exponent 1, and a reader who sees only the right part reads 2. Both have read correctly, and both are wrong about the other side.

The same happens on a semi-log plot when a constant is added to an exponential, as in $$y = A\,b^x + B$$ with b below 1. The line bends and flattens towards the level B, a **floor**. Example 3 below is about that.

And one caution about all of this: **a short stretch proves nothing**. Over less than one decade of x, nearly every smooth curve looks straight on a log-log plot. A power law that holds over four decades is a finding. One that is claimed over half a decade is a guess.

### Step 8: Take the trend out

Go back to the running records. On the log-log plot all nine points seemed to lie on the line. The line was drawn through the 1500 metres and the marathon only, and carried back to 100 metres it predicts $$206 \cdot (100/1{,}500)^{1.064} \approx 11.5$$ seconds. The record is 9.58 seconds. The line is 21% off, and on the plot this was a gap of 0.08 decades, hardly more than the width of the dot.

To see what the plot hid, remove the main trend. The time grows roughly in proportion to the distance, so divide the distance by the time. That is the average speed.

{% include figure.html name="logs-speed" caption="The same nine records as speeds. The log-log plot showed one line. With the trend divided out there are two regimes." %}

| distance | record | average speed in m/s |
| --- | --- | --- |
| 100 m | 9.58 s | 10.44 |
| 200 m | 19.19 s | 10.42 |
| 400 m | 43.03 s | 9.30 |
| 800 m | 1:40.91 | 7.93 |
| 1500 m | 3:26.00 | 7.28 |
| 5000 m | 12:35.36 | 6.62 |
| 10,000 m | 26:11.00 | 6.37 |
| half marathon | 56:51 | 6.19 |
| marathon | 1:59:30 | 5.88 |

Now there is something to see. Up to 200 metres the speed does not fall at all. From 200 to 800 metres it drops by a quarter. From 1500 metres on it slides slowly, and only there does the power law hold: the speed is proportional to $$d^{\,1 - 1.064} = d^{-0.064}$$, so 28 times the distance costs only 19% of the speed. A sprint and a long race are run on different fuel, and the log-log plot had pressed that whole story into a strip a quarter of a decade wide.

The method is general. When you have fitted a line, plot what is left: the quotient of each data point and the line, on an ordinary axis.

- If the quotients scatter around 1 without a pattern, the line describes the data.
- If they form a pattern, such as above 1 at both ends and below 1 in the middle, the data is curved, and the family is wrong or holds only on a part.

For a floor the cure is of the same kind: take the constant away first, then plot the rest on the log axis.

## Why it works

**A log axis is a slide rule.** The position of a number is its logarithm, and the logarithm turns multiplying into adding: $$\log(ab) = \log a + \log b$$. So laying two distances end to end multiplies the two factors. That is how the slide rule of lesson 4.4 multiplied, and it is why "equal distances, equal factors" holds everywhere on the axis.

**Logarithms turn both factor families into lines.** An exponential has x in the exponent, and the logarithm brings it down: $$\log(c\,b^x) = \log c + x \log b$$. A power law has x in the base, and the logarithm brings the exponent down in front of $$\log x$$: $$\log(c\,x^p) = \log c + p \log x$$. In the first the plain x is left, so x keeps a plain axis. In the second $$\log x$$ is left, so x gets a log axis too. There is nothing more behind the two kinds of plot than these two lines of algebra.

**The slope of a log-log plot does not depend on the base or on the units.** The slope is a quotient of two logarithms, $$\log(y_2/y_1) / \log(x_2/x_1)$$. Changing the base multiplies every logarithm by the same number, by the change of base formula, and that number cancels. Changing the unit of y multiplies $$y_1$$ and $$y_2$$ by the same number, which cancels inside the quotient $$y_2/y_1$$. So a change of units moves a line on a log-log plot up, down or sideways without turning it. The exponent is a property of the law, and c carries all the units, as lesson 4.6 said.

**On a semi-log plot the unit of x does matter for the number.** A line that falls 0.971 decades a year falls 0.081 decades a month. The slope has a unit, "per year" or "per month", like every rate. The halving time is the same length of time in both.

**Zero is missing because the logarithm has no value there.** As x shrinks towards 0, $$\log x$$ falls without limit. The axis would have to be infinitely long.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Write the formula of the family, take the logarithm of both sides, and read off what is plotted against what. If plain x is left, the plot is semi-log and the slope is the logarithm of the factor per step. If $$\log x$$ is left, the plot is log-log and the slope is the exponent.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The first eight censuses

The United States has counted its people every ten years since 1790. The figure shows the first eight counts, in millions, on a semi-log plot.

{% include figure.html name="logs-census" caption="The censuses of 1790 to 1860 on a semi-log plot. The marks on the log axis are 3, 4, 5, 6, 8, 10, 20, 30 and 40 million." %}

Read from the plot: by what percentage did the number of people grow each year, and how long did it take to double? Write a formula, and test it against the counts of 1820 and 1840, which were 9.64 and 17.07 million.

**Asked.** A yearly growth rate and a doubling time, from a picture, and a formula that can be tested.

**Plan.** The points lie on a straight line on a semi-log plot, so this is exponential growth (Step 3). Read two points on the line that are far apart, find the factor between them, and turn it into a doubling time. Then test the formula on counts that were not used.

**Work.** Read the two ends of the line. In 1790 the line is a little below the mark for 4: about 3.9. In 1860 it is a little above the mark for 30. The distance from the 30 to the 40 is $$\log_{10}(40/30) \approx 0.125$$ of a decade, and the line is about a sixth of the way up it, so the value is about $$30 \cdot 10^{0.02} \approx 31.4$$.

The factor over the 70 years is $$31.4 / 3.9 \approx 8.05$$, and the counts themselves, 31.44 and 3.93, give 8.00. A factor of 8 is three doublings, since $$2^3 = 8$$.

$$T_{\text{double}} = \frac{70}{3} \approx 23.3 \text{ years}$$

The factor for one year is $$b = 2^{1/23.3} = e^{\,0.6931/23.3} = e^{\,0.02975} \approx 1.0302$$. That is growth of 3.0% a year.

The formula, with t in years after 1790 and P in millions:

$$P(t) = 3.93 \cdot 2^{\,t/23.3}$$

**Close.** Test it. For 1820, $$t = 30$$: $$2^{30/23.3} = 2^{1.288} \approx 2.441$$, and $$3.93 \cdot 2.441 \approx 9.59$$. The count was 9.64, so the formula is 0.5% low. For 1840, $$t = 50$$: $$2^{50/23.3} = 2^{2.146} \approx 4.426$$, and $$3.93 \cdot 4.426 \approx 17.39$$. The count was 17.07, so the formula is 1.9% high.

**Check.** Count decades instead. The line rises from 3.93 to 31.44, which is $$\log_{10} 8 \approx 0.903$$ decades, in 70 years. That is 0.0129 decades a year, and $$0.301 / 0.0129 \approx 23.3$$ years for a doubling. The same.

**Answer:** from 1790 to 1860 the population grew by about 3.0% a year and doubled every 23.3 years, three times in a row. A formula with two numbers reproduces all eight counts to within 2%.

### Example 2: From a record to your own race

Use only two of the records of Step 4: 1500 metres in 3:26.00 and the marathon, 42,195 metres, in 1:59:30.

(a) Find the exponent of the power law through them. (b) Predict the records for 5000 metres and for the half marathon of 21,097.5 metres, and compare them with the real ones, 12:35.36 and 56:51. (c) A club runner has just run 10 kilometres in 50:00. Predict her time for a half marathon and for a marathon with Riegel's exponent 1.06.

**Asked.** An exponent from two points, two tests of the line, and one use of it.

**Plan.** Change the times to seconds. The exponent is decades up divided by decades across (Step 4). Write the law through a known point and put in the new distances. For (c) the known point is her own race.

<details class="check" markdown="1">
<summary>Your move: change the two times to seconds and find the exponent. Then open.</summary>

3:26.00 is $$3 \cdot 60 + 26 = 206$$ seconds. 1:59:30 is $$3{,}600 + 59 \cdot 60 + 30 = 7{,}170$$ seconds.

$$\begin{aligned} p &= \frac{\log_{10}(7{,}170/206)}{\log_{10}(42{,}195/1{,}500)} = \frac{\log_{10} 34.81}{\log_{10} 28.13} \\[4pt] &\approx \frac{1.542}{1.449} \approx 1.064 \end{aligned}$$

</details>

<details class="check" markdown="1">
<summary>Your move: write the law through the 1500 metres and do (b). Then open.</summary>

$$T = 206 \cdot \left(\frac{d}{1{,}500}\right)^{1.064}$$

For 5000 metres the distance is $$5{,}000/1{,}500 \approx 3.333$$ times as long. $$3.333^{1.064} = e^{\,1.064 \cdot \ln 3.333} = e^{\,1.064 \cdot 1.2040} = e^{\,1.2811} \approx 3.600$$. So $$T \approx 206 \cdot 3.600 \approx 741.7$$ seconds, which is 12:21.7. The record of 12:35.36 is 755.36 seconds. The line is 1.8% low.

For the half marathon the distance is $$21{,}097.5/1{,}500 = 14.065$$ times as long. $$14.065^{1.064} = e^{\,1.064 \cdot 2.6437} = e^{\,2.8129} \approx 16.66$$. So $$T \approx 206 \cdot 16.66 \approx 3{,}432$$ seconds, which is 57:12. The record of 56:51 is 3,411 seconds. The line is 0.6% high.

</details>

<details class="check" markdown="1">
<summary>Your move: do (c), check and close. Then open.</summary>

(c) Her known point is 10 kilometres in 50 minutes. The units can stay kilometres and minutes, since only quotients of distances enter.

Half marathon: $$50 \cdot \left(\tfrac{21.0975}{10}\right)^{1.06} = 50 \cdot e^{\,1.06 \cdot 0.7466} = 50 \cdot e^{\,0.7914} \approx 50 \cdot 2.206 \approx 110.3$$ minutes, which is 1:50:19.

Marathon: $$50 \cdot 4.2195^{1.06} = 50 \cdot e^{\,1.06 \cdot 1.4397} = 50 \cdot e^{\,1.5261} \approx 50 \cdot 4.600 \approx 230.0$$ minutes, which is 3:50:01.

**Check.** The marathon is twice the half marathon, so its time should be $$2^{1.06} \approx 2.085$$ times as long. $$110.3 \cdot 2.085 \approx 230.0$$. And both predictions are slower than plain proportion, which would give about 1:45 and 3:31.

**Answer:** the exponent is 1.064. The line through two records predicts two others to within 2%. For the club runner it predicts about 1:50 for the half marathon and about 3:50 for the marathon. The second is a statement about what her 10 kilometres are worth, if she trains for the longer distance. A law read from world records describes runners who did.

</details>

### Example 3: Off the happy path. The half-life that kept growing

A school laboratory has a sample of barium-137m. Its data sheet gives a half-life of 2.55 minutes. A class puts a Geiger counter next to the sample and writes down the counts per minute. (The numbers below are computed from the law of decay, without the random scatter that a real counter adds.)

| minutes | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| counts per minute | 1,540 | 911 | 546 | 334 | 210 | 139 | 97 | 73 | 59 | 47 |

Find the half-life from the measurements.

**Asked.** A halving time, from ten measurements of something that decays.

**Plan.** Radioactive decay is exponential, so on a semi-log plot the counts lie on a line. Take the first and the last point, which are as far apart as possible, and use the formula of Step 3.

Here is the plan. Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** From 1,540 to 47 in 20 minutes is the factor $$1{,}540/47 \approx 32.77$$, and $$\log_{10} 32.77 \approx 1.515$$.

$$T_{\text{half}} = 20 \cdot \frac{0.3010}{1.515} \approx 3.97 \text{ minutes}$$

The data sheet says 2.55. The result is 56% too long.

**The wrong turn.** The plan said "the counts lie on a line" and never looked. *How to notice:* an exponential has the same halving time on every stretch. Test two stretches.

- From 0 to 2 minutes: $$1{,}540/911 \approx 1.690$$, $$\log_{10} 1.690 \approx 0.2279$$, and $$T = 2 \cdot 0.3010/0.2279 \approx 2.64$$ minutes.
- From 12 to 20 minutes: $$97/47 \approx 2.064$$, $$\log_{10} 2.064 \approx 0.3147$$, and $$T = 8 \cdot 0.3010/0.3147 \approx 7.65$$ minutes.

The halving time triples along the data. On the plot the points do not lie on a line. They bend and flatten, as if towards a level above zero.

{% include figure.html name="logs-geiger" caption="As counted, the points bend towards the level of the background. With the background taken away they lie on a line." %}

That level is real. A Geiger counter counts everything that reaches it: rays from space, from the rock under the building, from the walls. This **background** is there with or without the sample. The class takes the sample away and counts again: 40 counts per minute.

So the counts are an exponential plus a constant, $$A \cdot 2^{-t/T} + 40$$, and Step 7 said that this is not a line on a semi-log plot. Take the constant away first.

| minutes | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| counts minus 40 | 1,500 | 871 | 506 | 294 | 170 | 99 | 57 | 33 | 19 | 7 |

From 0 to 12 minutes the factor is $$1{,}500/57 \approx 26.32$$, and $$\log_{10} 26.32 \approx 1.420$$.

$$T_{\text{half}} = 12 \cdot \frac{0.3010}{1.420} \approx 2.54 \text{ minutes}$$

**Check.** Test another stretch. From 0 to 8 minutes: $$1{,}500/170 \approx 8.82$$, $$\log_{10} 8.82 \approx 0.9455$$, and $$T = 8 \cdot 0.3010/0.9455 \approx 2.55$$ minutes. The two stretches agree, so now there is a line.

One caution for real measurements. The last values, 19 and 7, are small differences of two much larger numbers. A real counter scatters by several counts from minute to minute, and then these two points are worth little. Read the line from the early points, where the sample is far above the background.

**Answer:** the half-life is about 2.5 minutes, as on the data sheet, once the background of 40 counts per minute is taken away. Read from the raw counts it came out as anything from 2.6 to 7.7 minutes, depending on the stretch.

</details>

## What people get wrong

**"Halfway between 100 and 1,000 is 550."** On a log axis the midpoint of a decade is 316, the geometric mean of the two ends. *How to notice:* look for the small marks. They crowd towards the upper end, and the mark for 500 sits at 0.70 of the way, not in the middle.

**"The line falls steadily, so the cost drops by the same amount every year."** On a semi-log plot a straight line means the same factor every year. The amount shrinks all the time. *How to notice:* read the marks on the axis before you read the curve. Do they go 10, 20, 30 or 10, 100, 1,000?

**"The curve gets steeper, so the growth is speeding up."** On plain axes an exponential with a constant rate gets steeper for ever. Even growth that is slowing down can get steeper, as problem 7 shows. *How to notice:* a question about the rate of growth needs a log axis for y. There, steady growth is straight, and slowing growth bends down.

**"The slope is rise over run on my ruler."** Only if a decade is as long upward as it is across. *How to notice:* measure the length of one decade on each axis. If they differ, count decades.

**"The points hug the line, so the law is confirmed."** A log axis shrinks every miss. A tenth of a decade is 26%. *How to notice:* plot the quotient of data and line on a plain axis, as in Step 8.

**"The bar for B is twice as tall, so B is twice as large."** A log axis has no zero, and the foot of a bar is wherever the axis happens to begin. *How to notice:* in your head, move the start of the axis down by one decade. Every bar grows by the same length, and "twice as tall" is gone.

**"A straight line can be carried on."** A line on a log plot stands for a factor that repeats. Something must keep paying for it. *How to notice:* ask what limits the growth, and look whether the last few points all fall on the same side of the line.

## Your turn

Thirteen problems. Before you read a number off a plot, say for each axis whether it is plain or log, and if it is log, whether the marks show the values or the logarithms.

### Warm-up

**1.** (a) On a log axis, what share of the way from 10 to 100 are the values 20, 50 and 80? (b) Which values sit a quarter, a half and three quarters of the way from 100 to 1,000? (c) On a printed plot one decade is 40 mm long. A point lies 26 mm above the line for 1,000. What is its value? (d) On the same plot, how far apart are the values 3 and 300? And 0.5 and 50?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The shares are the logarithms of 2, 5 and 8: 0.30, 0.70 and 0.90.

(b) $$100 \cdot 10^{0.25} \approx 178$$, $$100 \cdot 10^{0.5} \approx 316$$ and $$100 \cdot 10^{0.75} \approx 562$$.

(c) The share is $$26/40 = 0.65$$. The value is $$1{,}000 \cdot 10^{0.65} \approx 4{,}470$$.

(d) From 3 to 300 is a factor of 100, two decades: 80 mm. From 0.5 to 50 is also a factor of 100: 80 mm. Only the quotient counts.

**Check.** In (b) the three values are spaced by equal factors: $$316/178 \approx 1.78$$ and $$562/316 \approx 1.78$$, which is $$10^{0.25}$$. In (c), 4,470 lies between the marks for 4,000 at 0.60 and 5,000 at 0.70, as a share of 0.65 must.

**Answer:** (a) 0.30, 0.70, 0.90. (b) 178, 316, 562. (c) about 4,470. (d) 80 mm both times.

</details>

**2.** Each line is straight on a semi-log plot with a log axis for y. Find the formula and the doubling or halving time. (a) The line passes through (0, 200) and (6, 12,800). (b) The line passes through (2, 500) and (10, 5).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The factor is $$12{,}800/200 = 64 = 2^6$$ over 6 units. So y doubles with every unit: $$y = 200 \cdot 2^x$$, and the doubling time is 1 unit.

(b) The factor is $$5/500 = 1/100$$ over 8 units: two decades down in 8 units, one decade in 4. So $$y = c \cdot 10^{-x/4}$$. The line passes through (2, 500): $$500 = c \cdot 10^{-0.5}$$, so $$c = 500 \cdot 10^{0.5} \approx 1{,}581$$. The halving time is $$0.301 \cdot 4 \approx 1.20$$ units.

$$y = 1{,}581 \cdot 10^{-x/4}$$

**Check.** (a) At $$x = 6$$: $$200 \cdot 64 = 12{,}800$$. (b) At $$x = 10$$: $$1{,}581 \cdot 10^{-2.5} = 1{,}581 \cdot 0.003162 \approx 5.0$$.

**Answer:** (a) $$y = 200 \cdot 2^x$$, doubling every unit. (b) $$y = 1{,}581 \cdot 10^{-x/4}$$, halving every 1.20 units.

</details>

**3.** Each line is straight on a log-log plot. Find the exponent and the formula. (a) Through (2, 3) and (200, 30,000). (b) Through (10, 80) and (1,000, 0.8). (c) Through (1, 5) and (100, 50).

<details class="check" markdown="1">
<summary>Solution</summary>

Count decades across and decades up.

(a) Across: from 2 to 200, two decades. Up: from 3 to 30,000, four decades. $$p = 4/2 = 2$$. Through (2, 3): $$c = 3/2^2 = 0.75$$. So $$y = 0.75\,x^2$$.

(b) Across: two decades. Up: from 80 to 0.8, two decades down. $$p = -2/2 = -1$$. Through (10, 80): $$c = 80 \cdot 10 = 800$$. So $$y = 800/x$$.

(c) Across: two decades. Up: one decade. $$p = 1/2$$. The line passes through $$x = 1$$, so c can be read directly: $$c = 5$$. So $$y = 5\sqrt{x}$$.

**Check.** (a) $$0.75 \cdot 200^2 = 0.75 \cdot 40{,}000 = 30{,}000$$. (b) $$800/1{,}000 = 0.8$$. (c) $$5 \cdot \sqrt{100} = 50$$.

**Answer:** (a) $$y = 0.75\,x^2$$. (b) $$y = 800/x$$. (c) $$y = 5\sqrt{x}$$.

</details>

**4.** For each table, say on which kind of axes the points lie on a straight line, name the family, and give the formula. One of the five is straight on none.

| A: x | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| y | 7 | 10 | 13 | 16 | 19 |

| B: x | 1 | 2 | 4 | 8 | 16 |
| --- | --- | --- | --- | --- | --- |
| y | 3 | 5 | 7 | 9 | 11 |

| C: x | 0 | 3 | 6 | 9 |
| --- | --- | --- | --- | --- |
| y | 80 | 40 | 20 | 10 |

| D: x | 1 | 3 | 9 | 27 |
| --- | --- | --- | --- | --- |
| y | 2 | 18 | 162 | 1,458 |

| E: x | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| y | 2 | 6 | 12 | 20 |

<details class="check" markdown="1">
<summary>Solution</summary>

Ask the two questions of Step 5: what is done to x from one column to the next, and what happens to y?

**A.** x gains 1, y gains 3. Amounts and amounts: linear, straight on plain axes. $$y = 3x + 4$$.

**B.** x is doubled, y gains 2. Factors and amounts: logarithmic, straight with a log axis for x. $$y = 3 + 2\log_2 x$$.

**C.** x gains 3, y is halved. Amounts and factors: exponential, straight with a log axis for y. $$y = 80 \cdot 2^{-x/3}$$.

**D.** x is tripled, y is multiplied by 9. Factors and factors: a power law, straight with log axes for both. Since $$9 = 3^2$$, the exponent is 2, and $$y = 2x^2$$.

**E.** x gains 1. The steps of y are 4, 6, 8, which are not equal, and its factors are 3, 2 and 1.67, which are not equal. Now take the columns where x is doubled, 1, 2 and 4: y gains 4 and then 14, and its factors are 3 and 3.33. None of the four tests holds. The table is $$y = x^2 + x$$, a sum of two power laws. On a log-log plot it bends from the slope 1 towards the slope 2, as in Step 7.

**Check.** Put the last column of each table into its formula. A: $$3 \cdot 5 + 4 = 19$$. B: $$3 + 2 \cdot 4 = 11$$. C: $$80 \cdot 2^{-3} = 10$$. D: $$2 \cdot 27^2 = 1{,}458$$. E: $$16 + 4 = 20$$.

**Answer:** A is linear, plain axes. B is logarithmic, log axis for x. C is exponential, log axis for y. D is a power law, log axes for both. E is straight on none.

</details>

**5.** These axes show the logarithm itself. (a) An axis is labelled $$\log_{10} N$$. A point lies halfway between the marks 3 and 4. What is N? (b) An axis is labelled $$\log_2$$ of a count. A point lies at 7.5. What is the count? (c) A plot of $$\ln C$$ against the time t in hours is a straight line through (0, 4.6) and (10, 2.6). Find C at the start, the formula for C, and the half-life. (d) One signal has 30 dB more power than another. By what factor? And for 3 dB?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$N = 10^{3.5} \approx 3{,}162$$.

(b) $$2^{7.5} = 2^7 \cdot \sqrt{2} = 128 \cdot 1.414 \approx 181$$.

(c) At the start $$\ln C = 4.6$$, so $$C = e^{4.6} \approx 99.5$$. The slope is $$(2.6 - 4.6)/10 = -0.2$$ per hour, and with the natural logarithm the slope is the rate: $$C = 99.5\,e^{-0.2t}$$. The half-life is $$\ln 2 / 0.2 \approx 0.6931/0.2 \approx 3.47$$ hours.

(d) 30 dB is three decades: a factor of 1,000. 3 dB is 0.3 of a decade: $$10^{0.3} \approx 2.0$$.

**Check.** (a) 3,162 lies between $$10^3$$ and $$10^4$$ and is their geometric mean. (c) At $$t = 10$$ the formula gives $$99.5 \cdot e^{-2} \approx 99.5 \cdot 0.1353 \approx 13.5$$, and $$e^{2.6} \approx 13.5$$.

**Answer:** (a) about 3,160. (b) about 181. (c) about 99.5 at the start, $$C = 99.5\,e^{-0.2t}$$, half-life 3.47 hours. (d) 1,000 and about 2.

</details>

### In the wild

**6.** A laboratory reports the amount of a virus in the blood as $$\log_{10}$$ of the number of copies in a millilitre. On the day a treatment begins the report reads 5.2. Fourteen days later it reads 2.4, and on the doctor's chart the readings in between lie on a straight line. (a) By what factor did the amount of virus fall? (b) What is its halving time? (c) What did the report read on day 7, and how many copies is that? (d) The test cannot detect fewer than 50 copies in a millilitre. On which day does the line reach that level?

<details class="check" markdown="1">
<summary>Solution</summary>

The chart is a semi-log plot of the second kind: a plain axis for the logarithm.

(a) The reading fell by $$5.2 - 2.4 = 2.8$$ decades. The factor is $$10^{2.8} \approx 631$$.

(b) The slope is $$2.8/14 = 0.2$$ decades a day. The halving time is $$0.301/0.2 \approx 1.5$$ days.

(c) Halfway along a straight line the reading is halfway: $$(5.2 + 2.4)/2 = 3.8$$. That is $$10^{3.8} \approx 6{,}310$$ copies. It is not the number halfway between $$10^{5.2} \approx 158{,}500$$ and $$10^{2.4} \approx 251$$, which would be about 79,400.

(d) $$\log_{10} 50 \approx 1.70$$. The line has to fall $$5.2 - 1.70 = 3.5$$ decades, which takes $$3.5/0.2 = 17.5$$ days.

**Check.** Fourteen days are $$14/1.505 \approx 9.3$$ halvings, and $$2^{9.3} \approx 630$$, the factor of (a). In (c), 6,310 is the geometric mean of 158,500 and 251: $$\sqrt{158{,}500 \cdot 251} \approx 6{,}310$$.

**Answer:** (a) by a factor of about 630. (b) about 1.5 days. (c) 3.8, which is about 6,300 copies. (d) after 17.5 days, halfway between day 17 and day 18, if the line goes on as before. It was seen up to day 14 only, and in real patients the fall often slows down after the first weeks. Doctors call the fall of (a) "a 2.8 log drop", and now you can read that.

</details>

**7.** Example 1 found $$P(t) = 3.93 \cdot 2^{\,t/23.3}$$ million for the people of the United States, with t in years after 1790. Later censuses counted 76.2 million in 1900, 308.7 million in 2010 and 331.4 million in 2020. (a) What does the formula predict for 1900 and for 2020? (b) Find the yearly growth and the doubling time from the counts of 2010 and 2020. (c) From 1850 to 1860 the count rose by 8.25 million, to 31.44 million. From 2010 to 2020 it rose by 22.7 million. On plain axes, is the curve steeper in the 1850s or in the 2010s? On a semi-log plot? Which plot shows that the growth has slowed?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For 1900, $$t = 110$$: $$2^{110/23.3} = 2^{4.721} \approx 26.4$$, and $$3.93 \cdot 26.4 \approx 104$$ million. The count was 76.2 million. The formula is 36% too high.

For 2020, $$t = 230$$: $$2^{230/23.3} = 2^{9.8712} \approx 937$$, and $$3.93 \cdot 937 \approx 3{,}680$$ million. The count was 331.4 million. The formula is 11 times too high.

(b) The factor for the ten years is $$331.4/308.7 \approx 1.0735$$, and $$\log_{10} 1.0735 \approx 0.0308$$. For one year, $$1.0735^{1/10} \approx 1.0071$$: growth of 0.71% a year. The doubling time is $$10 \cdot 0.3010/0.0308 \approx 98$$ years.

(c) On plain axes the slope is people added per year: 0.83 million a year in the 1850s and 2.27 million a year in the 2010s. The curve is nearly three times as steep in the 2010s.

On a semi-log plot the slope is the rate. In the 1850s the factor for ten years was $$31.44/(31.44 - 8.25) = 31.44/23.19 \approx 1.356$$, which is 3.1% a year. In the 2010s it was 0.71% a year. The line is more than four times as steep in the 1850s.

{% include figure.html name="logs-census-later" caption="All the censuses from 1790 to 2020. After 1860 the points fall further and further below the line of the first seventy years." %}

Both plots are right. The plain one shows that far more people were added in a year of the 2010s than in a year of the 1850s. The semi-log one shows that the rate of growth has fallen to a quarter. A reader who compares the two stretches on the plain plot only sees that the later one is steeper, and concludes that growth has sped up.

**Check.** Do (a) by counting doublings. 230 years are just under ten doubling times of 23.3 years, and ten doublings are a factor of 1,024. So the prediction must be a little under $$3.93 \cdot 1{,}024 \approx 4{,}000$$ million. It is.

**Answer:** (a) 104 million for 1900 and about 3,700 million for 2020, against 76.2 and 331.4 million counted. (b) 0.71% a year, doubling in about 98 years. (c) Steeper in the 2010s on plain axes, steeper in the 1850s on the semi-log plot, and only the semi-log plot shows the slowing. The line of Example 1 was a good description of seventy years and a bad forecast of the next hundred and sixty.

</details>

**8.** The gain of an audio filter is plotted in decibels against the frequency, with a log axis for the frequency. For a gain, the decibel value is $$20 \log_{10}$$ of the quotient of the amplitude that comes out and the amplitude that goes in. Above 1 kHz the plot is a straight line that falls 20 dB for every decade of frequency, and at 2 kHz it reads −6 dB. (a) How does the amplitude depend on the frequency on this line? Give the exponent. (b) Read the gain at 20 kHz and at 8 kHz. What share of the amplitude gets through at 20 kHz? (c) Engineers also describe this line as "6 dB per octave". An octave is a doubling of the frequency. Is that the same slope? (d) A steeper filter falls 40 dB per decade. What is its exponent?

<details class="check" markdown="1">
<summary>Solution</summary>

A decibel axis is a log axis in disguise, and the frequency axis is a log axis. (The 20 in place of the 10 of Step 6 is there because power goes with the square of the amplitude.) So this is a log-log plot, and a straight line on it is a power law.

(a) A fall of 20 dB means $$20 \log_{10}(\text{quotient}) = -20$$, so the quotient is $$10^{-1}$$: the amplitude falls to a tenth. That happens for every factor of 10 in the frequency. So the amplitude is proportional to $$f^{-1}$$. The exponent is −1.

(b) 20 kHz is one decade above 2 kHz: $$-6 - 20 = -26$$ dB. The share is $$10^{-26/20} = 10^{-1.3} \approx 0.050$$, a twentieth.

8 kHz is four times 2 kHz. With the exponent −1 the amplitude falls to a quarter, and $$20 \log_{10} 0.25 \approx -12.0$$ dB. The gain is about $$-6 - 12 = -18$$ dB.

(c) Doubling the frequency halves the amplitude, and $$20 \log_{10} 0.5 \approx -6.02$$ dB. Yes: 6 dB per octave and 20 dB per decade are the same slope, because a decade is 3.32 octaves and $$3.32 \cdot 6.02 \approx 20$$.

(d) 40 dB is a factor of $$10^{-2}$$ in amplitude for each decade: the exponent is −2.

**Check.** At 2 kHz the share is $$10^{-6/20} \approx 0.50$$. At ten times the frequency it must be a tenth of that, 0.050. That is the result of (b).

**Answer:** (a) the amplitude goes with $$f^{-1}$$. (b) −26 dB at 20 kHz, where a twentieth of the amplitude gets through, and −18 dB at 8 kHz. (c) Yes. (d) −2. To turn decibels per decade into an exponent, divide by 20 for amplitudes.

</details>

**9.** A simulation estimates a number by averaging random samples. A log-log plot of its typical error against the number of samples N is a straight line through (100, 0.05) and (1,000,000, 0.0005). (a) Find the exponent and the formula. (b) How many samples does an error of 0.0001 need? (c) How many times more samples does each further correct decimal digit cost? (d) The run with a million samples took 2 minutes. How long does the run of (b) take?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Across: from 100 to 1,000,000, four decades. Up: from 0.05 to 0.0005, two decades down. $$p = -2/4 = -\tfrac12$$. Through (100, 0.05): $$c = 0.05 \cdot \sqrt{100} = 0.5$$.

$$\text{error} = \frac{0.5}{\sqrt{N}}$$

(b) $$\sqrt{N} = 0.5/0.0001 = 5{,}000$$, so $$N = 25{,}000{,}000$$.

(c) One more digit means a tenth of the error. Run the power law backwards, as in lesson 4.6: the factor in N is $$(1/10)^{1/(-1/2)} = 10^2 = 100$$. Each digit costs 100 times the samples.

(d) 25 million samples are 25 times a million, so 25 times the time: 50 minutes.

**Check.** The formula at a million: $$0.5/\sqrt{1{,}000{,}000} = 0.5/1{,}000 = 0.0005$$, the second point. And on the plot: two decades across for each decade down, so one decade down costs a factor of 100 across.

**Answer:** (a) the exponent is $$-\tfrac12$$, and the error is $$0.5/\sqrt{N}$$. (b) 25 million. (c) 100 times. (d) 50 minutes. A slope of $$-\tfrac12$$ on such a plot is the mark of every method that averages random samples, and it is the reason these methods are easy to start and expensive to finish.

</details>

**10.** Find the mistake. A printed log-log plot has decades that are 30 mm long across and 10 mm long upward. A student lays a ruler on its straight line and finds that the line rises 30 mm over a run of 60 mm. "The slope is 30/60 = 0.5, so y grows like the square root of x." The line passes through the point (10, 2). Find the true exponent and the formula, and compare the student's value for $$x = 1{,}000$$ with the true one.

<details class="check" markdown="1">
<summary>Solution</summary>

**The mistake.** Millimetres up were divided by millimetres across, on a plot whose decades have different lengths. The slope of a log-log plot is decades up divided by decades across.

The run of 60 mm is $$60/30 = 2$$ decades. The rise of 30 mm is $$30/10 = 3$$ decades. So $$p = 3/2 = 1.5$$.

$$y = 2 \cdot \left(\frac{x}{10}\right)^{1.5}$$

At $$x = 1{,}000$$: $$2 \cdot 100^{1.5} = 2 \cdot 1{,}000 = 2{,}000$$. The student's law gives $$2 \cdot 100^{0.5} = 20$$, a hundred times too small.

*How to notice:* read two points off the axes and compute. From (10, 2) the line runs two decades across to 1,000 and three decades up to 2,000. No square root does that.

**Check.** $$\log_{10}(2{,}000/2) / \log_{10}(1{,}000/10) = 3/2$$.

**Answer:** the exponent is 1.5, and $$y = 2\,(x/10)^{1.5}$$. At 1,000 the true value is 2,000 and the student's is 20.

</details>

**11.** A plot in a paper has axes labelled "log x" and "log y". The paper does not say which logarithm. The straight line passes through the marks (2, 1) and (6, 4). (a) What is the exponent of the power law? (b) What is the constant c in $$y = c\,x^p$$? (c) A second plot in the same paper shows "log N" against the year, and its line rises by 0.3 a year. By how much does N grow in a year? For each part, give the answer or say that it cannot be decided, and say what would decide it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The slope is $$(4 - 1)/(6 - 2) = 0.75$$. On a log-log plot the slope does not depend on the base, as long as both axes use the same one. So $$p = 0.75$$.

(b) The line is $$\log y = \log c + 0.75 \log x$$. At the first mark, $$1 = \log c + 0.75 \cdot 2$$, so $$\log c = -0.5$$. With base 10 that is $$c = 10^{-0.5} \approx 0.316$$. With the natural logarithm it is $$c = e^{-0.5} \approx 0.607$$. **This cannot be decided.** Even the points themselves are unknown: the mark 2 on the first axis is $$x = 100$$ in one reading and $$x = e^2 \approx 7.4$$ in the other.

(c) With base 10, a rise of 0.3 a year is the factor $$10^{0.3} \approx 2.0$$: N doubles every year. With the natural logarithm it is $$e^{0.3} \approx 1.35$$: N grows by 35% a year. **This cannot be decided.** On a semi-log plot the slope depends on the base.

What would decide it: a sentence in the paper that names the base, one data point whose value is also given in the text or in a table, or one value that you know from elsewhere.

**Check.** The two readings of (c) differ by the factor that changes the base: $$0.3 \cdot \ln 10 \approx 0.69 = \ln 2$$. So "0.3 a year in base 10" is "0.69 a year in base e". The slopes differ, and the doubling does not.

**Answer:** (a) 0.75, whatever the base. (b) Cannot be decided: 0.316 or 0.607. (c) Cannot be decided: doubling every year, or 35% a year.

</details>

### Stretch

**12.** A piece of silver foil that has been exposed to neutrons holds two radioactive kinds of silver at once. A counter records these rates, with the background already taken away.

| seconds | 0 | 20 | 40 | 60 | 80 | 300 | 400 | 500 | 600 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| counts per second | 1,200 | 784.6 | 538.7 | 390.3 | 298.0 | 70.3 | 43.2 | 26.6 | 16.4 |

(a) Show that on a semi-log plot these points do not lie on one line: find the halving time from 0 to 20 seconds and from 500 to 600 seconds. (b) The last four points do lie on a line. Find its halving time, and the value at which it meets $$t = 0$$ when it is carried back. (c) Take the values of that line away from the first five measurements. Find the halving time of what is left. (d) Write the formula for the rate.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From 0 to 20: $$1{,}200/784.6 \approx 1.529$$, $$\log_{10} 1.529 \approx 0.1844$$, and $$T = 20 \cdot 0.3010/0.1844 \approx 32.6$$ seconds. From 500 to 600: $$26.6/16.4 \approx 1.622$$, $$\log_{10} 1.622 \approx 0.2101$$, and $$T = 100 \cdot 0.3010/0.2101 \approx 143$$ seconds. The halving time grows more than fourfold, so this is not one exponential.

(b) From 300 to 600: $$70.3/16.4 \approx 4.287$$, $$\log_{10} 4.287 \approx 0.6322$$, and $$T = 300 \cdot 0.3010/0.6322 \approx 143$$ seconds. The stretch from 500 to 600 gave the same, so the late points lie on a line. Carried back by 300 seconds it is higher by the factor $$2^{300/143} \approx 4.28$$: $$70.3 \cdot 4.28 \approx 301$$. Take 300.

The slow part is $$300 \cdot 2^{-t/143}$$.

(c) Its values at 0, 20, 40, 60 and 80 seconds are 300, 272.3, 247.1, 224.3 and 203.6. Take them away.

| seconds | 0 | 20 | 40 | 60 | 80 |
| --- | --- | --- | --- | --- | --- |
| measured | 1,200 | 784.6 | 538.7 | 390.3 | 298.0 |
| slow part | 300 | 272.3 | 247.1 | 224.3 | 203.6 |
| what is left | 900 | 512.3 | 291.6 | 166.0 | 94.4 |

From 0 to 80: $$900/94.4 \approx 9.53$$, $$\log_{10} 9.53 \approx 0.9791$$, and $$T = 80 \cdot 0.3010/0.9791 \approx 24.6$$ seconds.

(d) $$\text{rate} = 900 \cdot 2^{-t/24.6} + 300 \cdot 2^{-t/143}$$ counts per second.

**Check.** Is what is left one exponential? Test the first half of it: from 0 to 40, $$900/291.6 \approx 3.086$$, $$\log_{10} 3.086 \approx 0.4894$$, and $$T = 40 \cdot 0.3010/0.4894 \approx 24.6$$ seconds. The same. And the formula at $$t = 60$$: $$900 \cdot 2^{-2.439} + 300 \cdot 2^{-0.4196} \approx 166.0 + 224.3 = 390.3$$, the measured value.

**Answer:** (a) 32.6 seconds at the start and 143 seconds at the end. (b) 143 seconds, meeting $$t = 0$$ at 300. (c) 24.6 seconds. (d) $$900 \cdot 2^{-t/24.6} + 300 \cdot 2^{-t/143}$$. These are the half-lives of silver-110 and silver-108. The method is called peeling: read the slow line from the late points, where the fast part has died, take it away, and read the fast line from what is left. It is Example 3 with a sloping floor.

</details>

**13.** A sorting program needs $$T(n) = n \log_2 n$$ steps for n items. (a) Find the slope of the log-log plot of T against n between $$n = 10^3$$ and $$n = 10^6$$. (b) Find it between $$10^6$$ and $$10^{12}$$. (c) A colleague measures the slope 1.10 between $$10^3$$ and $$10^6$$ and concludes that the program needs $$c \cdot n^{1.1}$$ steps. If that law agrees with $$n \log_2 n$$ at $$n = 10^3$$, by what factor do the two differ at $$n = 10^{12}$$? (d) Name a plot on which $$n \log_2 n$$ is a straight line and $$c \cdot n^{1.1}$$ is not.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\log_2 10^3 \approx 9.966$$ and $$\log_2 10^6 \approx 19.93$$, exactly twice as much. So T grows by the factor $$10^3 \cdot 2 = 2{,}000$$, which is $$\log_{10} 2{,}000 \approx 3.301$$ decades, over 3 decades of n.

$$\text{slope} = \frac{3.301}{3} \approx 1.100$$

(b) From $$10^6$$ to $$10^{12}$$ the logarithm doubles again. T grows by $$10^6 \cdot 2$$, which is 6.301 decades, over 6 decades: the slope is $$6.301/6 \approx 1.050$$.

(c) The slope is not constant, so $$n \log_2 n$$ is not a power law, and the colleague's line holds only where it was measured. Fit c at $$10^3$$: $$c \cdot (10^3)^{1.1} = 10^3 \cdot 9.966$$, so $$c = 9.966/10^{0.3} \approx 4.995$$. At $$10^{12}$$ the power law gives $$4.995 \cdot 10^{13.2} \approx 7.92 \cdot 10^{13}$$, and $$n \log_2 n$$ gives $$10^{12} \cdot 39.86 \approx 3.99 \cdot 10^{13}$$. The power law is too high by a factor of 2.0.

(d) Take the main trend out, as in Step 8: divide by n. Then $$T/n = \log_2 n$$, which is the logarithmic family of Step 5. Plotted against n with a log axis for n, it is a straight line that rises 3.32 for every decade. The other law gives $$T/n = c \cdot n^{0.1}$$, which on the same axes is a curve that bends upward, an exponential in $$\log n$$.

**Check.** The slope between n and $$n^2$$ is $$1 + \log_{10} 2 / \log_{10} n$$, because T grows by the factor $$n \cdot 2$$ over $$\log_{10} n$$ decades. For $$n = 10^3$$ that is $$1 + 0.301/3 = 1.100$$, and for $$n = 10^6$$ it is $$1 + 0.301/6 = 1.050$$. The slope creeps down towards 1 and never gets there.

**Answer:** (a) 1.100. (b) 1.050. (c) By a factor of 2 at $$10^{12}$$. (d) $$T/n$$ against n, with a log axis for n. A slope a little above 1 on a log-log plot is what $$n \log n$$ looks like, and only a plot with the trend taken out tells it from a power law.

</details>

## In a paper

In 2020 a group at OpenAI trained language models of very different sizes and measured how well each predicted text. Their paper is "Scaling Laws for Neural Language Models" (Kaplan, McCandlish and eight others, 2020). The abstract begins:

> We study empirical scaling laws for language model performance on the cross-entropy loss. The loss scales as a power-law with model size, dataset size, and the amount of compute used for training, with some trends spanning more than seven orders of magnitude.

The first of the laws, for a model with N parameters that is trained until it stops improving, is their equation (1.1). In the notation of this page:

$$\begin{aligned} &L(N) = \left(\frac{N_c}{N}\right)^{\alpha_N} \\[4pt] &\text{with}\quad \alpha_N \sim 0.076 \\[4pt] &\text{and}\quad N_c \sim 8.8 \times 10^{13} \end{aligned}$$

And in the summary of the results:

> We observe no signs of deviation from these trends on the upper end, though performance must flatten out eventually before reaching zero loss.

Read it with this lesson.

- **"scales as a power-law"** says which plot to expect before you see it: log axes for both, and straight lines. The first figure of the paper is exactly that, three panels with a straight line in each. The loss L is the quantity that training makes small. It measures, in units of the natural logarithm, how surprised the model is by the next piece of text.
- **"seven orders of magnitude"** is seven decades: the largest value on that axis is ten million times the smallest. Step 7 said that a straight line over half a decade is a guess. This is the other end of that scale.
- **Equation (1.1)** is a power law written through a point, as in Step 4. The point is $$N = N_c$$, where the loss would be 1. The exponent of N is $$-\alpha_N = -0.076$$, and that is the slope of the line on the log-log plot.
- **"must flatten out eventually"** is a floor, announced by the authors themselves. Even a perfect model cannot predict text exactly, so the loss cannot go to zero, and a power law with a negative exponent does. The line has to bend somewhere beyond the measurements.

<details class="check" markdown="1">
<summary>Work it: (a) Over six decades of N, by how many decades does the line fall, and by what factor does the loss shrink? (b) Compute the loss for a million and for a billion parameters. (c) By what factor must N grow to halve the loss? (d) What does the answer to (c) say about the picture? Then open.</summary>

(a) The slope is −0.076 decades of loss for each decade of N. Over six decades: $$6 \cdot 0.076 = 0.456$$ decades down. The loss shrinks by the factor $$10^{0.456} \approx 2.86$$.

(b) For $$N = 10^6$$ the quotient is $$8.8 \times 10^{13} / 10^6 = 8.8 \times 10^7$$, and $$\ln(8.8 \times 10^7) \approx 18.29$$. So $$L = e^{\,0.076 \cdot 18.29} = e^{\,1.390} \approx 4.02$$.

For $$N = 10^9$$ the quotient is $$8.8 \times 10^4$$, and $$\ln(8.8 \times 10^4) \approx 11.39$$. So $$L = e^{\,0.076 \cdot 11.39} = e^{\,0.866} \approx 2.38$$.

A thousand times the parameters, three decades, takes the loss from 4.02 to 2.38. Check with the rule about factors: $$1{,}000^{0.076} = 10^{0.228} \approx 1.69$$, and $$4.02/1.69 \approx 2.38$$.

(c) Run the power law backwards: the factor in N is $$2^{1/0.076} = 2^{13.16} \approx 9{,}100$$. That is almost four decades.

(d) On the log-log plot the line looks like a firm, steady descent. In numbers it says that each halving of the loss costs nearly ten thousand times the model. Both are true. A log-log plot shows whether a law holds, and how many decades it holds for. What the law costs you is in the exponent, and a small exponent on a log-log plot is a line that hardly leaves the horizontal. In the paper's first figure, the axis for the loss in the panel for the parameters runs from about 2.4 to 5.6, less than half a decade, while the axis for N covers about four decades. Stretching one axis like that is what makes the line look steep, and it is one more reason to read the exponent from the numbers and not from the picture.

</details>

## In code

Optional. Nothing later depends on it.

The table of Step 5 as a program. It measures how much the data bends on each of the four kinds of axes.

```python
from math import log10


def bend(us, vs):
    """How far the points stray from the line through the first and last
    point, as a share of the whole rise. 0 means perfectly straight."""
    slope = (vs[-1] - vs[0]) / (us[-1] - us[0])
    miss = max(abs(v - vs[0] - slope * (u - us[0])) for u, v in zip(us, vs))
    return miss / abs(vs[-1] - vs[0])


def papers(xs, ys):
    """The bend of the data on each kind of axes, straightest first."""
    found = [(bend(xs, ys), "plain axes: linear")]
    log_y = [log10(y) for y in ys]
    found.append((bend(xs, log_y), "log axis for y: exponential"))
    if min(xs) > 0:
        log_x = [log10(x) for x in xs]
        found.append((bend(log_x, ys), "log axis for x: logarithmic"))
        found.append((bend(log_x, log_y), "log axes for both: power law"))
    return sorted(found)


def verdict(xs, ys, limit=0.01):
    """The family, or 'none' if the data bends on every kind of axes."""
    amount, name = papers(xs, ys)[0]
    return name if amount <= limit else "none of the four"


TABLES = {
    "A": ([1, 2, 3, 4, 5], [7, 10, 13, 16, 19]),
    "B": ([1, 2, 4, 8, 16], [3, 5, 7, 9, 11]),
    "C": ([0, 3, 6, 9], [80, 40, 20, 10]),
    "D": ([1, 3, 9, 27], [2, 18, 162, 1458]),
    "E": ([1, 2, 3, 4], [2, 6, 12, 20]),
}
LONG_RACES = ([1500, 5000, 10000, 21097.5, 42195],
              [206.0, 755.36, 1571.0, 3411.0, 7170.0])


if __name__ == "__main__":
    for name, (xs, ys) in TABLES.items():
        print(name, verdict(xs, ys))
    for amount, name in papers(*LONG_RACES):
        print(f"{amount:.3f}  {name}")
```

```text
A plain axes: linear
B log axis for x: logarithmic
C log axis for y: exponential
D log axes for both: power law
E none of the four
0.005  log axes for both: power law
0.021  plain axes: linear
0.363  log axis for y: exponential
0.373  log axis for x: logarithmic
```

The five tables of problem 4 come out as they did by hand. Table C has $$x = 0$$, and the program does what Step 7 said a log axis does: it cannot place that point, so it does not try a log axis for x. The five long races are straightest on log axes for both, with a bend of half a percent. On plain axes they bend by only 2%, because an exponent of 1.064 is close to 1, where a power law is a straight line through the origin.

**Task.** Write `halving_time(t1, y1, t2, y2)` for a line on a semi-log plot and `exponent(x1, y1, x2, y2)` for a line on a log-log plot. Use them on the three stretches of Step 3, on the 1500 metres and the marathon, and on the 100 and 200 metres.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def halving_time(t1, y1, t2, y2):
    """The halving time of the exponential through two points."""
    return (t2 - t1) * log10(2) / log10(y1 / y2)


def exponent(x1, y1, x2, y2):
    """The exponent of the power law through two points."""
    return log10(y2 / y1) / log10(x2 / x1)


STRETCHES = [(2001 + 8 / 12, 95263072, 2007 + 9 / 12, 7147571),
             (2007 + 9 / 12, 7147571, 2010, 46774),
             (2015 + 9 / 12, 1245, 2022 + 4 / 12, 525)]


if __name__ == "__main__":
    print([round(halving_time(*stretch), 2) for stretch in STRETCHES])
    print(round(exponent(1500, 206, 42195, 7170), 3))
    print(round(exponent(100, 9.58, 200, 19.19), 3))
```

```text
[1.63, 0.31, 5.28]
1.064
1.002
```

The halving times are those of the table in Step 3, in years. The last line is the first regime of Step 8 in one number: from 100 to 200 metres the exponent is 1.002, so twice the distance takes twice the time, and the speed does not fall.

</details>
