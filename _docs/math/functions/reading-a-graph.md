---
title: "Reading a Graph"
description: "A graph holds more than any table: where a quantity is zero, where it rises and falls, how high it gets and when, how fast it changes, and whether it is speeding up or levelling off. You learn to read each of these exactly, to state a rate of change with its unit and its sign, and to see what a graph does not tell you."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/functions/what-a-function-is/
next:
  - /math/functions/transformations/
---

## The problem

A weather station logs the air temperature through one winter day. Its daily summary is a single line:

> 00:00: −3 °C. 24:00: −2 °C. Change over the day: +1 °C.

Three people need to know about that day.

- A road crew has to grit the roads while the air is below freezing. *When was the temperature below 0 °C?*
- A gardener has plants that die below −4 °C. *How cold did it get, and when?*
- An engineer is testing how a bridge copes with changes of temperature. *How fast did the air warm up in the morning?*

The summary answers none of them. "+1 °C over the day" sounds like a day on which nothing happened. Here is the whole day.

{% include figure.html name="graphs-day" caption="The air temperature T, in °C, against the time t, in hours after midnight." %}

The temperature sank to −5 °C, climbed 11 degrees to +6 °C, and came most of the way down again. The summary was not wrong. It compared two moments and threw away everything between them.

The graph has thrown nothing away, and all three answers are in it. But a graph does not answer in sentences. You have to know where to look and what exactly to read off.

**What does a graph tell you, how do you read it exactly, and what does it not tell you?**

## Building the idea

### Step 1: Read the axes before the curve

Before you look at the curve, read three things.

| Read | On this graph |
| --- | --- |
| the horizontal axis: what is the input, and in what unit? | the time t, in hours after midnight |
| the vertical axis: what is the output, and in what unit? | the temperature T, in °C |
| the scales: what is one grid step worth, and where does each axis start? | 1 hour and 1 °C. The vertical axis runs from below −6 to above 8 |

So the graph shows a function T with the domain $$[0, 24]$$. Two kinds of question can be put to it, and they are read in opposite directions.

**From input to output.** "How warm was it at noon?" Go to 12 on the horizontal axis, up to the curve, and across to the vertical axis: $$T(12) = 4$$. One input, one answer, as [lesson 3.1](/math/functions/what-a-function-is/) promised.

**From output to input.** "When was it 4 °C?" Go to 4 on the vertical axis and across. The horizontal line meets the curve twice: at $$t = 12$$ and at about $$t = 17.2$$, a little after five in the afternoon. This is solving the equation $$T(t) = 4$$ on the graph. Such an equation can have several solutions or none: the line at 8 °C meets nothing.

{% include figure.html name="graphs-day-reading" caption="Up and across gives the output for an input. Across and down gives the inputs for an output, and there can be two of them, or none." %}

"About 17.2" is as good as this graph gets. A reading between grid lines is an estimate, and the honest way to write it is with the word "about".

### Step 2: Zeros, and where the function is positive

The road crew's question is about the sign of T.

A **zero** of a function f is an input x with $$f(x) = 0$$. On the graph, the zeros are the places where the curve meets the horizontal axis. Three words are in use for nearly the same thing: the *zero* of a function, the *root* of an equation, and the *x-intercept* of a graph.

This curve meets the axis at $$t = 9$$ and at $$t = 21$$. A curve drawn in one unbroken stroke cannot get from below the axis to above it without crossing. So between two neighbouring zeros the sign cannot change. The zeros cut the domain into stretches, and on each stretch the function has one sign throughout.

| Stretch | Sign of T | In words |
| --- | --- | --- |
| $$0 \le t < 9$$ | negative | frost |
| $$9 < t < 21$$ | positive | above freezing |
| $$21 < t \le 24$$ | negative | frost again |

The crew's answer: frost from midnight until 9 in the morning, and again from 9 in the evening.

Notice the form of that answer. The question "when?" asks for inputs. So the answer is a set of times, written with the [intervals](/math/reading-and-reasoning/sets-and-intervals/) of Stage 2: $$T(t) < 0$$ on $$[0, 9)$$ and on $$(21, 24]$$.

One more point of a graph has a name. The **y-intercept** is the place where the curve meets the vertical axis: the output for the input 0. Here it is $$T(0) = -3$$. A function has at most one y-intercept, because it gives one output for the input 0. It can have any number of zeros.

### Step 3: Rising and falling

Read a graph the way you read a line of text: from left to right.

A function f is **increasing** on an interval if its outputs grow as the input grows:

$$\text{for all } a < b \text{ in the interval:} \quad f(a) < f(b)$$

It is **decreasing** on the interval if $$f(a) > f(b)$$ for all such a and b. On the graph, increasing means that the curve climbs as you walk to the right, and decreasing means that it descends.

For the day's temperature:

| Interval | Behaviour |
| --- | --- |
| $$[0, 6]$$ | decreasing |
| $$[6, 15]$$ | increasing |
| $$[15, 24]$$ | decreasing |

Three remarks about this table.

*The intervals are intervals of the input.* "The temperature rose from −5 to 6" is a true sentence about outputs. "T is increasing on $$[6, 15]$$" is the answer to the question where it rises. Both are useful, and they are different statements.

*The turning points belong to both sides.* The input 6 is in the first interval and in the second. That fits the definition: for all $$a < b$$ in $$[6, 15]$$ the later temperature is the higher one, and for all $$a < b$$ in $$[0, 6]$$ the later one is the lower one. Some books write the open intervals $$(0, 6)$$ and $$(6, 15)$$ and mean the same stretches.

*Three words from papers.* A function that is increasing on its whole domain, or decreasing on its whole domain, is called **monotonic**. If flat stretches are allowed, so that only $$f(a) \le f(b)$$ is demanded, papers say **non-decreasing**, and **non-increasing** for the other direction. Authors do not agree here. Many call a function with flat stretches "monotonic" or even "increasing" too, and write **strictly increasing** when they mean $$f(a) < f(b)$$. When it matters, look for the word "strictly". The day's temperature is not monotonic: it turns twice.

### Step 4: Peaks and valleys

Where a rise turns into a fall, the graph has a peak. The gardener asked about the opposite, the deepest valley.

- The **maximum** of f on a set is the largest output that f takes there. The **minimum** is the smallest.
- A **local maximum** is an output that is the largest among its neighbours: nothing nearby is larger, though something far away may be. A **local minimum** is the smallest among its neighbours. In this course both words are kept for places inside the domain, with neighbours on both sides. The edges are looked at separately. (Some books count an edge as a local maximum or minimum too.)

For the day: the minimum is −5 °C, reached at $$t = 6$$. The maximum is 6 °C, reached at $$t = 15$$. The gardener's answer: it got down to −5 °C at six in the morning. That is below the −4 °C which the plants can take.

Every such statement has two parts, and they answer different questions.

| Question | Answer for the day | Read on | Papers write |
| --- | --- | --- | --- |
| How large does it get? | the value 6 | the vertical axis | $$\max_t T(t) = 6$$ |
| Where does it get that large? | the place 15 | the horizontal axis | $$\arg\max_t T(t) = 15$$ |

"arg max" is short for "the argument of the maximum": the input at which the maximum is reached. In the same way $$\min_t T(t) = -5$$ and $$\arg\min_t T(t) = 6$$. A sentence such as "the maximum is 15" has mixed the two up.

One warning: **edges count.** The largest value on an interval can sit at an end of the interval, where the curve has no peak at all. Take only the evening, $$[15, 24]$$. There T is decreasing, so its maximum is at the left edge and its minimum, −2, is at the right edge. A peak is a feature of the shape. A maximum is the largest value, wherever it sits.

{% include figure.html name="graphs-day-features" caption="Steps 2 to 4 in one picture: two zeros, three stretches of one sign, three stretches of rise and fall, one valley and one peak." %}

The day has one peak and one valley. A graph with several peaks has several local maxima, and the largest of them, or an edge, gives the maximum. Example 1 has such a graph.

### Step 5: How fast? The average rate of change

The engineer's question is about speed: how fast did the air warm up in the morning, say between 6 and 12 o'clock?

At 6 it was −5 °C, and at 12 it was 4 °C. The temperature rose by 9 degrees, and that took 6 hours:

$$\begin{aligned} &\frac{\text{change in temperature}}{\text{change in time}} = \frac{4 - (-5)}{12 - 6} = \frac{9}{6} \\[4pt] &\quad = 1.5 \text{ °C per hour} \end{aligned}$$

This is the **average rate of change** of T from 6 to 12. In general, for a function f and two inputs $$a < b$$:

$$\begin{aligned} &\text{average rate of change of } f \\[4pt] &\quad \text{ from } a \text{ to } b \;=\; \frac{f(b) - f(a)}{b - a} \;=\; \frac{\Delta f}{\Delta x} \end{aligned}$$

The last form uses the $$\Delta$$ of [lesson 2.1](/math/reading-and-reasoning/reading-a-formula-aloud/): the change in the output over the change in the input. Three things to hold on to.

**It is a slope.** The formula is the slope formula of [lesson 1.6](/math/algebra-refresher/lines/), applied to the two points $$(a, f(a))$$ and $$(b, f(b))$$ of the graph. The straight line through two points of a graph is called a **secant line**. So the average rate of change from a to b is the slope of the secant line through the two points.

**It has a unit.** The unit of the output, divided by the unit of the input: here °C per hour. The unit tells you what the number means: on average, each hour of the morning brought 1.5 degrees. A rate without its unit is not an answer.

**It has a sign.** From 15 to 21 o'clock the rate is $$\frac{0 - 6}{21 - 15} = -1$$ °C per hour. It is negative because the temperature fell. Always take "later minus earlier", on the top and on the bottom, in the same order.

{% include figure.html name="graphs-day-secants" caption="Two secant lines. The steep one joins the points at 6 and at 12 o'clock: 9 degrees up for 6 hours across. The other one joins midnight to midnight and is almost flat." %}

### Step 6: What an average hides

Now the summary line of the weather station can be put in its place. Over the whole day,

$$\begin{aligned} \frac{T(24) - T(0)}{24 - 0} &= \frac{-2 - (-3)}{24} \\[4pt] &= \frac{1}{24} \\[4pt] &\approx 0.04 \text{ °C per hour} \end{aligned}$$

The secant line from midnight to midnight is almost flat. An average rate of change is computed from two points of the graph and from nothing else. Whatever the function did between them has no effect on it.

So a small average rate does not mean "little happened". It means "it ended near where it started". To see more, take shorter intervals.

| Hours | 0 to 3 | 3 to 6 | 6 to 9 | 9 to 12 | 12 to 15 | 15 to 18 | 18 to 21 | 21 to 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Change in T (°C) | −1 | −1 | +5 | +4 | +2 | −3 | −3 | −2 |
| Rate (°C per hour) | −0.33 | −0.33 | +1.67 | +1.33 | +0.67 | −1 | −1 | −0.67 |

Now the day is visible in numbers: slow cooling through the night, a fast rise after 6, slower warming towards the afternoon, and steady cooling in the evening. The steeper the curve on a stretch, the larger the size of the rate there. The fastest warming among these stretches was between 6 and 9 o'clock, at about 1.67 °C per hour.

How short can the intervals be made? As short as you like. The question what the rate becomes "at one single moment" is where differential calculus starts, in Stage 9. Until then a rate of change always belongs to an interval, and you say which.

A warning about pictures. How steep a curve *looks* depends on how the axes are drawn. Stretch the time axis to twice its width, and every slope on the paper is halved. The rate does not change, because it is computed from the numbers on the axes and never from the look. Example 3 is about a graph that lives on this difference.

### Step 7: Bending: faster and faster, or levelling off

Look again at the rates of the three stretches from 6 to 15 o'clock: +1.67, +1.33, +0.67. The temperature rises on all three, and it rises more slowly each time. The curve climbs and flattens. That is a property of its own, separate from rising, and it has a name.

- If the rates **grow** from stretch to stretch, the curve bends upward, like a bowl. The function is called **convex** there.
- If the rates **shrink** from stretch to stretch, the curve bends downward, like a dome. The function is called **concave** there.

"Grow" and "shrink" are meant with the sign: a rate that goes from −3 to −1 has grown.

{% include figure.html name="graphs-bending" caption="Rising or falling, and bending upward or downward, are two separate questions. That gives four shapes. The vertical bars are the changes over three equal steps." %}

The four combinations are worth being able to say aloud, because papers describe curves in exactly these words.

| | Bends upward: convex | Bends downward: concave |
| --- | --- | --- |
| **Increasing** | rising faster and faster | rising, but levelling off |
| **Decreasing** | falling, but levelling off | falling faster and faster |

Around the night's minimum the temperature curve is convex: the rates −0.33, −0.33, +1.67 do not shrink anywhere and grow at the end. Around the afternoon's maximum it is concave: +1.33, +0.67, −1 shrink. A valley sits in a bowl, and a peak sits on a dome.

A quantity that is decreasing and convex still falls, but ever more slowly: a hot drink cooling towards the temperature of the room, or the error of a model during training. Papers say that such a curve "levels off", "saturates" or "reaches a plateau". Some calculus books call convex "concave up" and concave "concave down".

### Step 8: What a graph does not tell you

A graph is a drawing, and it has limits. Four of them matter every time.

- **Only the window.** This graph shows the inputs from 0 to 24. About the day before and the day after it says nothing. Continuing a curve beyond its window is called **extrapolating**, and it is a guess.
- **Only as fine as you can read.** "About 17.2" could be 17.1 or 17.3. If you need more, you need the numbers behind the graph, or a formula.
- **Dots or line?** A station measures at certain times. If this curve was drawn through nine readings, three hours apart, then only nine of its points are data. The rest is a smooth guess between them, called **interpolation**. A shower at half past one that cooled the air for twenty minutes would be invisible. A careful graph shows its data points as dots. When you see only a line, ask where the data are.
- **The look depends on the scales.** The same numbers can be drawn flat or steep. Read the numbers on the axes, and where each axis starts.

## Why it works

Why is $$\frac{f(b) - f(a)}{b - a}$$ called an *average*? There are two reasons, and each is one line of algebra.

**It is the constant rate that would do the same job.** Call the average rate r. Multiply its definition by $$b - a$$ and add $$f(a)$$:

$$f(b) = f(a) + r\,(b - a)$$

Read it: start at $$f(a)$$, change at the constant rate r for the whole interval, and you arrive exactly at $$f(b)$$. The real function may have wandered. A straight line with the slope r gets from the same start to the same end, and that line is the secant line.

**It is the average of the rates on the pieces, weighted by their lengths.** Cut the interval $$[a, c]$$ at a point b. Let $$r_1$$ be the rate on $$[a, b]$$ and $$r_2$$ the rate on $$[b, c]$$. The total change is the sum of the two changes:

$$f(c) - f(a) = r_1\,(b - a) + r_2\,(c - b)$$

Divide by $$c - a$$:

$$\text{rate on } [a, c] \;=\; \frac{b - a}{c - a}\; r_1 \;+\; \frac{c - b}{c - a}\; r_2$$

The two fractions are the shares of the two pieces in the whole interval, and they add up to 1. A long piece counts for more than a short one. Only if the pieces are equally long is the rate on the whole the plain mean $$\frac{r_1 + r_2}{2}$$.

Test it on the day. From 6 to 12 the rate was 1.5, and from 12 to 15 it was $$\frac{2}{3}$$. The pieces are 6 and 3 hours long, so their shares are $$\frac{6}{9}$$ and $$\frac{3}{9}$$:

$$\frac{6}{9} \times 1.5 + \frac{3}{9} \times \frac{2}{3} = 1 + \frac{2}{9} = \frac{11}{9} \approx 1.22$$

Directly: $$\frac{T(15) - T(6)}{15 - 6} = \frac{6 - (-5)}{9} = \frac{11}{9}$$. The plain mean of 1.5 and $$\frac{2}{3}$$ would have given 1.08, which is wrong.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Read the axes first. "Where" and "when" ask for inputs, "how much" asks for outputs. The zeros of an unbroken curve cut the axis into stretches of one sign. (A curve with a gap, such as $$\frac{1}{x}$$, can change its sign without a zero.) A rate of change is the change in the output over the change in the input, between two named points, with a unit and a sign. It is a slope, and it knows nothing of what happened in between.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A graph and its formula

The figure shows the graph of $$f(x) = \frac{x^3}{4} - 3x$$ on the domain $$[-4, 4]$$.

{% include figure.html name="graphs-cubic" caption="The graph of f on the interval from −4 to 4, with two secant lines." %}

Read off: the zeros, where f is positive, where it is increasing and decreasing, the local maxima and minima, the largest and the smallest value on the domain, and the average rate of change from −2 to 2 and from −4 to 4. Then confirm with the formula whatever the formula can confirm.

**Asked.** A complete reading of the graph, and a check of the reading against the formula.

**Plan.** Go through the steps in order: zeros and sign, rise and fall, peaks and valleys and edges, then the rates. The grid gives exact values at whole numbers, and estimates everywhere else.

**Work.**

*Zeros and sign.* The curve meets the axis at $$x = 0$$, and at about $$x = -3.5$$ and $$x = 3.5$$. It is above the axis between −3.5 and 0, and to the right of 3.5. It is below the axis to the left of −3.5, and between 0 and 3.5.

*Rise and fall.* Walking to the right, the curve climbs until $$x = -2$$, descends until $$x = 2$$, and climbs again. So f is increasing on $$[-4, -2]$$, decreasing on $$[-2, 2]$$, and increasing on $$[2, 4]$$.

*Peaks, valleys and edges.* There is a local maximum 4 at $$x = -2$$, and a local minimum −4 at $$x = 2$$. Now the edges: $$f(-4) = -4$$ and $$f(4) = 4$$. So the largest value on the domain is 4, and it is reached at two places: at the peak $$x = -2$$ and at the right edge $$x = 4$$. The smallest value is −4, at the valley $$x = 2$$ and at the left edge $$x = -4$$.

*Rates.*

$$\begin{aligned} \text{from } -2 \text{ to } 2: \ & \frac{f(2) - f(-2)}{2 - (-2)} = \frac{-4 - 4}{4} = -2 \\[4pt] \text{from } -4 \text{ to } 4: \ & \frac{f(4) - f(-4)}{4 - (-4)} = \frac{4 - (-4)}{8} = 1 \end{aligned}$$

**Close.** *The zeros, by formula.* Factor:

$$\begin{aligned} &\frac{x^3}{4} - 3x = \frac{x}{4}\,\left(x^2 - 12\right) = 0 \\[4pt] &\text{exactly when}\quad x = 0 \ \text{ or } \ x^2 = 12 \end{aligned}$$

So the zeros are 0 and $$\pm\sqrt{12} \approx \pm 3.46$$. The reading "about 3.5" was right to the precision of the graph. The formula gives the exact value.

*The values, by formula.* $$f(-2) = -2 + 6 = 4$$, $$f(2) = 2 - 6 = -4$$, $$f(4) = 16 - 12 = 4$$, and $$f(-4) = -16 + 12 = -4$$. All four agree with the reading.

*The valley, proved.* On both sides of 2 the values are a little above −4: $$f(1.9) \approx -3.985$$ and $$f(2.1) \approx -3.985$$. But two test values say nothing about all the others. Ask instead how far f is above −4 at any x:

$$f(x) - (-4) = \frac{x^3 - 12x + 16}{4} = \frac{(x - 2)^2\,(x + 4)}{4}$$

(Multiply the right side out to check it.) A square is never negative, and $$x + 4$$ is not negative on the domain $$[-4, 4]$$. So f is never below −4 there, and it equals −4 only where a factor is 0: at $$x = 2$$ and at $$x = -4$$. The graph made the guess, and algebra confirmed it. How to *find* such a place without a graph is a question for Stage 9.

*The two rates, read together.* Through the middle the function falls at an average of 2 units per unit of x. Over the whole domain it rises at an average of 1, although it spends half of the domain falling. The secant line from edge to edge sees only the two edges.

One trap in the wording. f is increasing on $$[-4, -2]$$ **and** on $$[2, 4]$$. It is not increasing on the union $$[-4, -2] \cup [2, 4]$$. Take $$a = -2$$ and $$b = 2$$ from the union: $$a < b$$, but $$f(a) = 4$$ is not less than $$f(b) = -4$$. "Increasing on" is a statement about one interval at a time.

### Example 2: A long ride

A cyclist's computer stores the distance covered at certain times of a long ride.

| Minutes after the start | 0 | 20 | 40 | 60 | 90 | 120 | 180 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Distance (km) | 0 | 9 | 17 | 24 | 33 | 40 | 51 |

{% include figure.html name="graphs-ride" caption="The seven stored points of the ride. The faint line between them is drawn by hand and is not data." %}

(a) Find the average rate of change of the distance over the first hour and over the last hour, with units. What is this rate called in everyday language? (b) About when did the rider pass the 20 km mark, and the 45 km mark? (c) Describe the shape of the graph in the words of Step 7, and say what it means for the rider.

**Asked.** Two rates with units, two inputs for given outputs, and a description in words.

**Plan.** A rate is a change in distance over a change in time, between two named points. For (b), solve "distance = 20" between the two nearest entries of the table. For (c), compare the rates on the stretches. The stretches are not equally long, so compare rates and not changes.

<details class="check" markdown="1">
<summary>Your move: the two rates of (a), with units. Then open.</summary>

$$\begin{aligned} \text{first hour: } & \frac{24 - 0}{60 - 0} = 0.4 \text{ km per minute} \\[4pt] \text{last hour: } & \frac{51 - 40}{180 - 120} = \frac{11}{60} \approx 0.18 \text{ km per minute} \end{aligned}$$

A change of distance per time is a speed. These are the **average speeds** on the two stretches. In the usual unit: 0.4 km per minute is $$0.4 \times 60 = 24$$ km per hour, and $$\frac{11}{60}$$ km per minute is 11 km per hour.

Average speed is the first rate of change that everybody learns. Every other rate in this track is the same idea with other units.

</details>

<details class="check" markdown="1">
<summary>Your move: the two times of (b). Then open.</summary>

*20 km* lies between the entries 17 km (at 40 minutes) and 24 km (at 60 minutes). On that stretch the rate is $$\frac{24 - 17}{20} = 0.35$$ km per minute. The missing 3 km take about $$\frac{3}{0.35} \approx 8.6$$ minutes. So the rider passed 20 km at about minute 48.6.

*45 km* lies between 40 km (at 120 minutes) and 51 km (at 180 minutes). The rate there is $$\frac{11}{60}$$ km per minute. The missing 5 km take about $$5 \div \frac{11}{60} \approx 27.3$$ minutes. So the rider passed 45 km at about minute 147.

Both are estimates. Between two entries we assumed a constant speed, which is the straight line between two dots. On the last stretch the dots are an hour apart, so the second estimate is the shakier one.

</details>

<details class="check" markdown="1">
<summary>Your move: the shape, (c). Then open.</summary>

The rates on the six stretches, in km per minute:

| Stretch (min) | 0 to 20 | 20 to 40 | 40 to 60 | 60 to 90 | 90 to 120 | 120 to 180 |
| --- | --- | --- | --- | --- | --- | --- |
| Change (km) | 9 | 8 | 7 | 9 | 7 | 11 |
| Length (min) | 20 | 20 | 20 | 30 | 30 | 60 |
| Rate (km per min) | 0.45 | 0.40 | 0.35 | 0.30 | 0.23 | 0.18 |

All the rates are positive and they shrink. The function is increasing and concave: rising, but levelling off. In words: the rider's average speed falls from stretch to stretch, from 27 km per hour on the first to 11 km per hour on the last. More than that the seven points do not say. A rest of ten minutes somewhere in the last hour would be invisible (Step 8), and it might even be the reason for the 11.

Look at the row of changes: 9, 8, 7, 9, 7, 11. Read alone it says that the last stretch was the best of the ride. It was the slowest. It only lasted three times as long as the first.

</details>

**Close.** *Units:* kilometres divided by minutes, and times 60 for km per hour. *Size:* between 11 and 27 km per hour is what a person on a bicycle does. *Check with the weighted average of "Why it works":* the first hour consists of three equal stretches, so its rate is the plain mean $$\frac{0.45 + 0.40 + 0.35}{3} = 0.40$$. It agrees with (a).

The average speed was 24 km per hour in the first hour and 11 km per hour in the last. The rider passed 20 km after about 49 minutes and 45 km after about 147 minutes. The graph is increasing and concave.

One more reading, and it is a wrong one. "24 km in the first hour, so a ride of 100 km will take a little over four hours." After three hours the rider has covered 51 km, and not 72. An average rate describes its own interval. It promises nothing about the next one.

### Example 3: The graph that fell off a cliff

A town's newsletter prints this graph under the headline "Burglaries collapse".

{% include figure.html name="graphs-newsletter" caption="The graph as the newsletter printed it." %}

By how much did the number of burglaries fall from 2019 to 2023: in burglaries, in burglaries per year, and in percent? Is "collapse" a fair word? And is anything in the graph really worth noticing?

Here is the plan. Work it before you open the solution.

**Plan.** Step 1 comes first: read the axes, and where they start. Take the numbers from the labels of the axis, and compute the change and the rate from the numbers. Judge the picture only after that.

<details class="check" markdown="1">
<summary>Solution</summary>

**The wrong turn.** The eye measures heights on the paper. The first point is near the top of the frame, and the last point is almost on the bottom line. It looks as if nine tenths of the burglaries had gone, and the headline says so.

*How to notice:* look at the number at the foot of the vertical axis. It is 1,140 and not 0. The bottom line of the frame does not mean "no burglaries". A height on this paper means "the number minus 1,140", and a ratio of two such heights means nothing.

**Work**, with the numbers: 1,240 in 2019 and 1,150 in 2023.

$$\begin{aligned} \text{change} &= 1150 - 1240 = -90 \\[4pt] \text{rate} &= \frac{-90}{2023 - 2019} \\[4pt] &= -22.5 \text{ burglaries per year} \\[4pt] \text{share} &= \frac{90}{1240} \approx 7.3\% \end{aligned}$$

A fall of 7.3% in four years is no collapse. Drawn with a vertical axis that starts at 0, the same five numbers make an almost flat line.

{% include figure.html name="graphs-newsletter-zero" caption="The same five numbers on two vertical axes. Neither graph is false. They answer different questions." %}

Is the newsletter's graph a lie, then? Not quite. An axis that is cut off works like a magnifying glass, and this one shows something which the flat graph hides. The yearly changes are −15, −15, −20 and −40. The rates shrink: the curve is decreasing and concave, falling faster and faster. That may be the real news. It may also be one unusual year, and a single point cannot tell which.

**Check.** The four yearly changes must add up to the total: $$-15 - 15 - 20 - 40 = -90$$. And the four stretches are equally long, so the rate over the four years is the plain mean of the yearly rates: $$\frac{-90}{4} = -22.5$$.

**Answer:** the number fell by 90, from 1,240 to 1,150. That is 22.5 burglaries per year on average, or 7.3%. "Collapse" is not supported. What the graph does show is that the yearly fall has grown from 15 to 40.

</details>

Papers cut their axes all the time, and with good reason: a plot of accuracies between 94% and 95% would show nothing on an axis from 0 to 100. So the rule is not "distrust a cut axis". The rule is Step 1: read the axis, and then compute.

## What people get wrong

- **"Steep on the paper means fast."** The steepness on the paper depends on the scales of the two axes, and on where they start. *How to notice:* before you believe your eye, compute one rate from the numbers on the axes.
- **Answering "where?" with a height.** "It is increasing from −5 to 6" gives outputs where inputs were asked. *How to notice:* "where" and "when" are answered on the horizontal axis. "How much" and "how high" are answered on the vertical axis.
- **"The maximum is at the peak."** An edge of the domain can be higher than every peak, and a local maximum need not be the maximum. *How to notice:* compare the values at all the peaks and at both edges before you name the largest.
- **Taking the plain mean of two rates.** It is right only when the two pieces are equally long. *How to notice:* do the end check. Start value plus rate times length must give the end value.
- **"The average rate is 0, so nothing changed."** It only says that the function ended where it began. *How to notice:* look between the two points, or compute the rates on shorter stretches.
- **Comparing changes over unequal gaps.** Tables often have uneven steps: 0, 20, 40, 60, 90, 120, 180. *How to notice:* look at the input row first, and divide every change by its gap.
- **A rate without a unit or without a sign.** "The rate is 1.5" of what, per what, and up or down? *How to notice:* say the sentence with "per" in it. If you cannot, something is missing.
- **Reading "the rates shrink" from their sizes.** The rates −40, −24, −14 are growing, because −24 is greater than −40. *How to notice:* put the rates on a number line, with their signs.
- **Trusting the line between the dots, or beyond them.** Between the data the curve is a guess, and beyond the window it is a bigger one. *How to notice:* ask which points of the graph were measured.

## Your turn

Fourteen problems. Read the axes before each one. Where a reading falls between grid lines, an answer close to the one given here is right.

### Warm-up

Problems 1 to 3 use this graph of a function g with the domain $$[-5, 6]$$.

{% include figure.html name="graphs-zigzag" caption="The graph of g for problems 1 to 3. It consists of straight pieces, and it ends at the two dots." %}

**1.** From the graph of g: (a) Find $$g(-1)$$, $$g(1)$$ and $$g(4)$$. (b) Solve $$g(x) = 1$$. (c) Solve $$g(x) = -4$$. (d) What is the range of g?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Up from the input, across to the vertical axis: $$g(-1) = 3$$ and $$g(1) = -1$$. The input 4 lies halfway between the corners $$(3, -3)$$ and $$(5, 1)$$, so $$g(4) = -1$$.

(b) Across at the height 1: the line meets the graph three times, at $$x = -3$$, $$x = 0$$ and $$x = 5$$.

(c) Across at the height −4: the line meets nothing. The equation has no solution.

(d) The lowest point of the graph has the height −3, and the highest, at the right edge, has the height 4. The graph is unbroken, so it takes every height between them. The range is $$[-3, 4]$$.

**Check.** For (b), the point with $$x = 0$$ lies halfway between $$(-1, 3)$$ and $$(1, -1)$$, and halfway between the heights 3 and −1 is 1. For (c): −4 is not in the range found in (d), as it must be.

**Answer:** (a) 3, −1 and −1, (b) $$x = -3$$, 0 or 5, (c) no solution, (d) $$[-3, 4]$$

</details>

**2.** For the same g: (a) Find the zeros. (b) Where is g positive? (c) Where is g increasing, and where decreasing? (d) Give the local maxima and minima, and the maximum and the minimum on the whole domain, each with its place.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The graph meets the axis at $$x = -4$$, at $$x = 0.5$$ and at $$x = 4.5$$.

(b) The zeros cut the domain into four stretches. g is negative on $$[-5, -4)$$, positive on $$(-4, 0.5)$$, negative on $$(0.5, 4.5)$$ and positive on $$(4.5, 6]$$. So g is positive on $$(-4, 0.5)$$ and on $$(4.5, 6]$$.

(c) Increasing on $$[-5, -1]$$ and on $$[3, 6]$$. Decreasing on $$[-1, 3]$$.

(d) A local maximum 3 at $$x = -1$$, and a local minimum −3 at $$x = 3$$. On the whole domain the maximum is 4, and it is at the right edge $$x = 6$$, not at the peak. The minimum is −3 at $$x = 3$$. The left edge, with $$g(-5) = -1$$, is higher than that.

In the notation of papers: $$\max g = 4$$ and $$\arg\max g = 6$$, $$\min g = -3$$ and $$\arg\min g = 3$$.

**Check.** Each zero lies on a straight piece between a negative and a positive corner. For example 0.5 is a quarter of the way from $$(1, -1)$$ back to $$(-1, 3)$$, and a quarter of the way from −1 up to 3 is 0. The signs alternate from stretch to stretch, which fits a graph that crosses the axis at each zero.

**Answer:** (a) −4, 0.5 and 4.5, (b) on $$(-4, 0.5)$$ and on $$(4.5, 6]$$, (c) increasing on $$[-5, -1]$$ and on $$[3, 6]$$, decreasing on $$[-1, 3]$$, (d) local maximum 3 at −1, local minimum −3 at 3, maximum 4 at the edge 6, minimum −3 at 3

</details>

**3.** For the same g, find the average rate of change (a) from −5 to −1, (b) from −1 to 3, (c) from −3 to 5, (d) from −5 to 6. (e) Name an interval on which the average rate of change is 2.

<details class="check" markdown="1">
<summary>Solution</summary>

Each time: later output minus earlier output, over later input minus earlier input.

(a) $$\dfrac{g(-1) - g(-5)}{-1 - (-5)} = \dfrac{3 - (-1)}{4} = 1$$

(b) $$\dfrac{g(3) - g(-1)}{3 - (-1)} = \dfrac{-3 - 3}{4} = -1.5$$

(c) $$\dfrac{g(5) - g(-3)}{5 - (-3)} = \dfrac{1 - 1}{8} = 0$$. Between −3 and 5 the function climbs to 3 and drops to −3. The rate sees none of it, because the two ends are equally high.

(d) $$\dfrac{g(6) - g(-5)}{6 - (-5)} = \dfrac{4 - (-1)}{11} = \dfrac{5}{11} \approx 0.45$$

(e) On a straight piece the rate is the slope of the piece. The piece from $$(3, -3)$$ to $$(5, 1)$$ has the slope $$\frac{1 - (-3)}{5 - 3} = 2$$. So $$[3, 5]$$ works, and so does every interval inside it.

**Check.** The weighted average: $$[-5, 3]$$ consists of two pieces of length 4 with the rates 1 and −1.5, so its rate must be their plain mean, −0.25. Directly: $$\frac{g(3) - g(-5)}{8} = \frac{-3 - (-1)}{8} = -0.25$$.

**Answer:** (a) 1, (b) −1.5, (c) 0, (d) $$\frac{5}{11} \approx 0.45$$, (e) for example $$[3, 5]$$

</details>

**4.** Let $$f(x) = x^2$$. (a) Find the average rate of change from 1 to 3, from 1 to 2, from 1 to 1.5 and from 1 to 1.1. (b) Show that the average rate of change from 1 to $$1 + h$$ is $$2 + h$$, for every $$h > 0$$. (c) What happens to the rate as the interval shrinks?

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

$$\begin{aligned} &\frac{9 - 1}{3 - 1} = 4 \\[4pt] &\frac{4 - 1}{2 - 1} = 3 \\[4pt] &\frac{2.25 - 1}{1.5 - 1} = 2.5 \\[4pt] &\frac{1.21 - 1}{1.1 - 1} = 2.1 \end{aligned}$$

(b) Put in, with brackets, as in [lesson 3.1](/math/functions/what-a-function-is/):

$$\begin{aligned} \frac{f(1 + h) - f(1)}{(1 + h) - 1} &= \frac{(1 + h)^2 - 1}{h} \\[4pt] &= \frac{2h + h^2}{h} \\[4pt] &= 2 + h \end{aligned}$$

(c) The shorter the interval, the closer the rate comes to 2. It never equals 2 for any interval, since $$h > 0$$. But it comes as close as you like.

**Check.** The formula of (b) with $$h = 2$$, 1, 0.5 and 0.1 gives 4, 3, 2.5 and 2.1: the four numbers of (a).

**Answer:** (a) 4, 3, 2.5 and 2.1, (b) see above, (c) the rate approaches 2. Stage 9 will call that number the rate of change of $$x^2$$ *at* the input 1.

</details>

**5.** Sketch the graph of a function h with the domain $$[0, 10]$$ and all of these properties: $$h(0) = 2$$. h is increasing on $$[0, 3]$$, and $$h(3) = 6$$. h is decreasing on $$[3, 8]$$, with $$h(6) = 0$$ and $$h(8) = -2$$. h is increasing on $$[8, 10]$$, and $$h(10) = 0$$. Then answer from the description: (a) What are the zeros of h? (b) Where is h positive? (c) What are the maximum and the minimum, and where? (d) What is the average rate of change from 0 to 10? (e) Is $$h(5)$$ fixed by the description?

<details class="check" markdown="1">
<summary>Solution</summary>

Mark the five given points, and join them by pieces that only rise or only fall, as the description demands.

{% include figure.html name="graphs-sketch" caption="Two of the many graphs that fit the description. Every one of them goes through the five dots." %}

(a) On $$[0, 3]$$ the function is increasing from 2, so it stays at 2 or above: no zero. On $$[3, 8]$$ it is decreasing, so it can take the value 0 only once, and that is at $$x = 6$$. On $$[8, 10]$$ it is increasing towards $$h(10) = 0$$, so it is below 0 before the end. The zeros are 6 and 10, in every graph that fits.

(b) Positive on $$[0, 6)$$. Between 6 and 10 it is negative.

(c) The maximum is 6, at $$x = 3$$. The minimum is −2, at $$x = 8$$.

(d) $$\dfrac{h(10) - h(0)}{10 - 0} = \dfrac{0 - 2}{10} = -0.2$$

(e) No. The description only says that h is decreasing between $$h(3) = 6$$ and $$h(6) = 0$$, so $$0 < h(5) < 6$$. In the figure one graph has $$h(5) = 2$$ and the other has $$h(5) = 3.5$$.

**Check.** The answers to (a) to (d) used only the given values and the words "increasing" and "decreasing". So they must be the same for every sketch, and yours should agree whatever it looks like.

**Answer:** (a) 6 and 10, (b) on $$[0, 6)$$, (c) maximum 6 at 3, minimum −2 at 8, (d) −0.2, (e) no, only $$0 < h(5) < 6$$

</details>

### In the wild

**6.** For each pair of readings, find the average rate of change with its unit, and say in one sentence what it means. (a) A car's tank holds 42 litres when the odometer shows 12,300 km, and 18 litres at 12,700 km. (b) A town had 48,200 inhabitants in 2010 and 51,800 in 2022. (c) A balloon is 1,350 m above the ground at 10:20 and 900 m above it at 10:35.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Input: the distance driven. Output: the fuel in the tank.

$$\frac{18 - 42}{12700 - 12300} = \frac{-24}{400} = -0.06 \text{ litres per km}$$

The tank loses 0.06 litres for each kilometre: the car uses 6 litres per 100 km.

(b) $$\dfrac{51800 - 48200}{2022 - 2010} = \dfrac{3600}{12} = 300$$ inhabitants per year. On average the town grew by 300 people a year.

(c) $$\dfrac{900 - 1350}{15} = \dfrac{-450}{15} = -30$$ metres per minute. The balloon sinks at 30 metres per minute on average, which is half a metre per second.

**Check.** Signs: the tank empties and the balloon sinks, so (a) and (c) are negative, and the town grows. Sizes: 6 litres per 100 km is an ordinary car. And $$300 \times 12 = 3600$$, $$30 \times 15 = 450$$.

**Answer:** (a) −0.06 litres per km, (b) 300 inhabitants per year, (c) −30 metres per minute

</details>

**7.** A glacier's length has been measured since 1900.

| Year | 1900 | 1950 | 1980 | 2000 | 2010 | 2020 |
| --- | --- | --- | --- | --- | --- | --- |
| Length (km) | 12.4 | 11.9 | 11.3 | 10.6 | 10.1 | 9.4 |

(a) Find the average rate of change on each of the five stretches, in metres per year. (b) A report says: "In every period on record the glacier lost between 0.5 and 0.7 km. The retreat is steady." Comment. (c) Is the length increasing or decreasing, and is it convex or concave? Say it in words.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Divide each change by the length of its stretch, and turn kilometres into metres.

| Stretch | Change (km) | Years | Rate (m per year) |
| --- | --- | --- | --- |
| 1900 to 1950 | −0.5 | 50 | −10 |
| 1950 to 1980 | −0.6 | 30 | −20 |
| 1980 to 2000 | −0.7 | 20 | −35 |
| 2000 to 2010 | −0.5 | 10 | −50 |
| 2010 to 2020 | −0.7 | 10 | −70 |

(b) The numbers in the report are right, and the conclusion is wrong. The five periods are 50, 30, 20, 10 and 10 years long. Losing half a kilometre in fifty years and losing it in ten years are different things. The rate has gone from 10 to 70 metres per year. The retreat is seven times as fast as it was.

(c) Decreasing, and the rates −10, −20, −35, −50, −70 shrink. So the length is concave: it is falling faster and faster.

**Check.** The whole record: $$\frac{9.4 - 12.4}{2020 - 1900} = \frac{-3}{120} = -0.025$$ km per year, which is −25 metres per year. That lies between the slowest rate, −10, and the fastest, −70, as a weighted average must.

**Answer:** (a) −10, −20, −35, −50 and −70 metres per year, (b) the periods are unequal, and the rate has grown sevenfold, (c) decreasing and concave: falling faster and faster

</details>

**8.** A child was 86 cm tall at the age of 2 and 138 cm tall at the age of 10. (a) Find the average rate of growth. (b) Use it to estimate the height at the age of 6 and at the age of 30. (c) Which of the two estimates do you trust, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\dfrac{138 - 86}{10 - 2} = \dfrac{52}{8} = 6.5$$ cm per year.

(b) Start value plus rate times time:

$$\begin{aligned} &\text{age 6: } 86 + 6.5 \times 4 = 112 \text{ cm} \\[4pt] &\text{age 30: } 86 + 6.5 \times 28 = 268 \text{ cm} \end{aligned}$$

(c) The age 6 lies inside the interval from 2 to 10. The estimate assumes that the child grew evenly between the two measurements. That is roughly what children of these ages do, so 112 cm is a fair estimate, though still an estimate. The age 30 lies twenty years outside the data. The estimate assumes that the child goes on growing at 6.5 cm a year for ever. Nobody is 268 cm tall. The first is interpolation, and the second is extrapolation.

**Check.** The rate must lead from the first measurement to the second: $$86 + 6.5 \times 8 = 138$$.

**Answer:** (a) 6.5 cm per year, (b) 112 cm and 268 cm, (c) the first is reasonable, because it lies between the measurements. The second is absurd: an average rate says nothing outside its interval

</details>

**9.** An oven is switched on at 20 °C. For the first 2 minutes it heats at 30 °C per minute, and for the next 8 minutes at 15 °C per minute. A student writes: "The average rate over the ten minutes is $$\frac{30 + 15}{2} = 22.5$$ °C per minute. So the oven is now at $$20 + 22.5 \times 10 = 245$$ °C." Find the mistake, and give the right rate and the right temperature.

<details class="check" markdown="1">
<summary>Solution</summary>

**The mistake.** The plain mean of two rates is right only if the two pieces are equally long. Here they are 2 and 8 minutes long. The slow piece lasts four times as long and must count four times as much.

**The right way.** Add up the changes:

$$\begin{aligned} 2 \times 30 + 8 \times 15 &= 60 + 120 = 180 \text{ °C} \\[4pt] \text{rate} &= \frac{180}{10} = 18 \text{ °C per minute} \end{aligned}$$

The oven is at $$20 + 180 = 200$$ °C.

**Check.** With the shares of "Why it works": $$\frac{2}{10} \times 30 + \frac{8}{10} \times 15 = 6 + 12 = 18$$. And 18 lies nearer to 15 than to 30, as it should when the slow piece is the long one.

**Answer:** the two pieces are unequal, so the mean must be weighted. The rate is 18 °C per minute, and the oven is at 200 °C, not at 245 °C

</details>

**10.** A car's fuel consumption c was measured at five steady speeds v.

| Speed v (km per hour) | 50 | 70 | 90 | 110 | 130 |
| --- | --- | --- | --- | --- | --- |
| Consumption c (litres per 100 km) | 5.9 | 5.2 | 5.4 | 6.3 | 7.8 |

(a) Give $$\min_v c(v)$$ and $$\arg\min_v c(v)$$ for this table. (b) The driver says: "The minimum is 70." Correct the sentence. (c) Find the average rate of change of c from 90 to 130, with its unit, and say what it means. (d) Does the table show that 70 km per hour is the most economical speed of this car?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The smallest output is 5.2, and it belongs to the input 70. So $$\min_v c(v) = 5.2$$ litres per 100 km, and $$\arg\min_v c(v) = 70$$ km per hour.

(b) "The minimum is 5.2 litres per 100 km, and it is reached at 70 km per hour." The 70 is the place, not the value.

(c) $$\dfrac{7.8 - 5.4}{130 - 90} = \dfrac{2.4}{40} = 0.06$$ litres per 100 km, per km per hour. Between 90 and 130, each extra km per hour of speed costs on average 0.06 litres more on every 100 km.

(d) No. The table has five inputs. Among these five, 70 is the best. The true best speed could be 65 or 78, and the table cannot tell. A minimum is always a minimum over some set, and here the set is $$\{50, 70, 90, 110, 130\}$$.

**Check.** For (c): going from 90 to 130 is 40 steps of 1 km per hour, and $$40 \times 0.06 = 2.4$$, the difference between 5.4 and 7.8.

**Answer:** (a) 5.2 litres per 100 km, at 70 km per hour, (b) the minimum is 5.2, and 70 is where it is reached, (c) 0.06 litres per 100 km for each km per hour, (d) no: it is the best of five measured speeds only

</details>

**11.** Two water filters, A and B, are tested on equal tanks of muddy water. The table shows the cloudiness of the water, in a unit called NTU, after t hours.

| Hours | 0 | 2 | 4 | 6 | 12 | 18 |
| --- | --- | --- | --- | --- | --- | --- |
| Filter A | 80 | 40 | 20 | 10 | 1.25 | 0.16 |
| Filter B | 80 | 63.5 | 50.4 | 40 | 20 | 10 |

(a) How long does each filter need to bring the cloudiness down to 40? To 10? (b) After 6 hours, how do the two tanks compare? And after 12 hours? (c) An advert says: "Filter A: three times cleaner water than B." Which reading of the table gives a 3, and what would be a correct sentence?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) This reads from output to input. Down to 40: A needs 2 hours and B needs 6. Down to 10: A needs 6 hours and B needs 18. Each time B needs three times as long.

(b) This reads from input to output. After 6 hours: A is at 10 and B is at 40, so B's water is 4 times as cloudy. After 12 hours: A is at 1.25 and B is at 20, which is 16 times as cloudy.

(c) The 3 comes from (a): it compares *times* for the same cloudiness. A correct sentence is "Filter A reaches a cloudiness of 40, of 20 and of 10 in a third of the time that B needs", or, in short, "down to these levels, A is three times as fast". (Whether the 3 holds at every level, the table cannot say. It holds at the three levels that both filters have in the table.) "Three times cleaner water" compares *cloudiness* at the same time. That is the reading of (b), and it gives 4 after six hours and 16 after twelve, a number that depends on when you look.

**Check.** $$6 \div 2 = 3$$ and $$18 \div 6 = 3$$. $$40 \div 10 = 4$$ and $$20 \div 1.25 = 16$$.

**Answer:** (a) A: 2 and 6 hours, B: 6 and 18 hours, (b) B is 4 times as cloudy after 6 hours and 16 times after 12, (c) the 3 compares times at an equal level. "A is three times as fast" is right, and "three times cleaner" is not

</details>

### Stretch

**12.** About a function f you know two things: $$f(0) = 1$$, and the average rate of change of f from 0 to 4 is 3. For each statement decide: it follows, or it cannot be decided. (a) $$f(4) = 13$$ (b) $$f(2) = 7$$ (c) f is increasing on $$[0, 4]$$ (d) f takes a value greater than 10 somewhere on $$[0, 4]$$ (e) f has no zero in $$[0, 4]$$

<details class="check" markdown="1">
<summary>Solution</summary>

The rate fixes the end value: $$f(4) = f(0) + 3 \times 4 = 13$$. About everything between the two ends it is silent.

{% include figure.html name="graphs-same-rate" caption="Two functions with f(0) = 1 and the average rate 3 from 0 to 4. One of them goes down to (1, −2) first." %}

(a) Follows.

(b) Cannot be decided. The straight line has $$f(2) = 7$$. The red graph goes from $$(1, -2)$$ to $$(4, 13)$$ with the slope 5, so it has $$f(2) = -2 + 5 = 3$$.

(c) Cannot be decided. The line is increasing. The red graph falls on $$[0, 1]$$.

(d) Follows: $$f(4) = 13$$ is such a value.

(e) Cannot be decided. The line stays above 1. The red graph crosses the axis twice, at $$x = \frac{1}{3}$$ and at $$x = 1.4$$.

**Check.** The red graph really has the rate 3: $$\frac{13 - 1}{4 - 0} = 3$$. Its zeros: on the first piece $$1 - 3x = 0$$ gives $$x = \frac{1}{3}$$. On the second piece $$-2 + 5\,(x - 1) = 0$$ gives $$x = 1.4$$.

**Answer:** (a) and (d) follow. (b), (c) and (e) cannot be decided: the straight line makes each of them true, and the red graph makes each of them false

</details>

**13.** (a) Prove: for a line, $$f(x) = mx + c$$, the average rate of change is m on every interval. (b) Prove: for $$f(x) = x^2$$, the average rate of change from a to b is $$a + b$$. (c) On which intervals is the average rate of change of $$x^2$$ equal to 0? What do these intervals look like on the graph?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let $$a < b$$ be any two inputs.

$$\begin{aligned} \frac{f(b) - f(a)}{b - a} &= \frac{(mb + c) - (ma + c)}{b - a} \\[4pt] &= \frac{m\,(b - a)}{b - a} \\[4pt] &= m \end{aligned}$$

The c cancels, and so does $$b - a$$. Nothing of a or b is left over.

(b) Let $$a < b$$. With the difference of squares from [lesson 1.3](/math/algebra-refresher/expressions/):

$$\frac{b^2 - a^2}{b - a} = \frac{(b - a)(b + a)}{b - a} = a + b$$

(c) The rate is 0 exactly when $$a + b = 0$$, that is $$a = -b$$. These are the intervals $$[-b, b]$$ with the origin in the middle. On the graph, the parabola is equally high at $$-b$$ and at b, so the secant line is level.

**Check.** (b) against problem 4: from 1 to 3 it gives 4, and from 1 to 1.1 it gives 2.1. Both agree. (a) with $$m = 0$$ says that a constant function has the rate 0 everywhere, which is right.

**Answer:** (a) and (b) see above, (c) on the intervals $$[-b, b]$$. A line is the one kind of function whose rate does not depend on the interval, and that is what "straight" means

</details>

**14.** Four functions are given by tables with equal steps.

| x | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $$p(x)$$ | 2 | 5 | 7 | 8 | 8.5 |
| $$q(x)$$ | 100 | 60 | 36 | 21.6 | 12.96 |
| $$r(x)$$ | 1 | 3 | 5 | 7 | 9 |
| $$s(x)$$ | 0 | −1 | −4 | −9 | −16 |

(a) For each function: is it increasing or decreasing on these inputs, and does it bend upward, downward, or not at all? (b) About q a student writes: "The differences are 40, 24, 14.4 and 8.64. They shrink, so q is concave." Find the mistake.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The steps are equal, so the differences from one entry to the next are the rates.

| Function | Differences | Rise or fall | Do the rates grow or shrink? | Shape |
| --- | --- | --- | --- | --- |
| p | 3, 2, 1, 0.5 | increasing | shrink | concave: rising, levelling off |
| q | −40, −24, −14.4, −8.64 | decreasing | grow | convex: falling, levelling off |
| r | 2, 2, 2, 2 | increasing | neither | a straight line |
| s | −1, −3, −5, −7 | decreasing | shrink | concave: falling faster and faster |

(b) The differences of q are −40, −24, −14.4 and −8.64. The student dropped the signs. With the signs, the rates grow: −24 is greater than −40. So q bends upward and is convex. What shrinks is the *size* of the fall, and that is exactly what "falling, but levelling off" means.

**Check.** s is $$-x^2$$, a parabola that opens downward: a dome, so concave. r is $$2x + 1$$, a line. For q, each value is 0.6 times the one before, which keeps getting closer to 0 without reaching it: levelling off.

**Answer:** (a) p: increasing and concave. q: decreasing and convex. r: increasing, a line. s: decreasing and concave. (b) the signs were dropped: −40, −24, −14.4, −8.64 grow, so q is convex

</details>

## In a paper

> A four-layer convolutional neural network with ReLUs (solid line) reaches a 25% training error rate on CIFAR-10 six times faster than an equivalent network with tanh neurons (dashed line).

Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton, "ImageNet Classification with Deep Convolutional Neural Networks", 2012, from the caption of Figure 1. With this paper, deep neural networks took over image recognition. The figure is its argument for one design choice: which simple function, "ReLU" or "tanh", each unit of the network should apply. It plots the training error rate of two networks against the number of epochs, which are passes through the training data. Both curves fall.

You do not need to know what the two functions are to check the sentence. You need Step 1.

- **"reaches a 25% training error rate"** fixes an *output*: the height 0.25 on the vertical axis.
- **"six times faster"** compares two *inputs*. Go across at the height 0.25, read off the epoch at which each curve gets there, and divide the larger by the smaller. That is solving $$e(t) = 0.25$$ on the graph, once for each curve.

{% include figure.html name="graphs-across" caption="The two ways to compare two falling curves. This is a sketch of the idea with invented curves, not the paper's data." %}

Now read what the sentence does *not* say. It does not say that the ReLU network has one sixth of the error. That would compare outputs at an equal input: up and down, not across. Problem 11 showed that the two comparisons give different numbers, and that the second one changes from moment to moment.

Three questions are worth asking whenever a paper says "x times faster" about two curves. At which level was it measured? Would another level give another factor? And is the axis what you think it is: here it is the error on the training data, which is not the error on new images.

## In code

Optional. Nothing later depends on it.

A table of points is all a program needs to read a graph the way this lesson does.

```python
DAY = [(0, -3), (3, -4), (6, -5), (9, 0), (12, 4), (15, 6), (18, 3), (21, 0), (24, -2)]


def rate(p, q):
    """Average rate of change between two points (x, y)."""
    return (q[1] - p[1]) / (q[0] - p[0])


def rates(points):
    """The rate on each stretch between neighbouring points."""
    return [rate(p, q) for p, q in zip(points, points[1:])]


def extremes(points):
    """(minimum, where) and (maximum, where)."""
    low = min(points, key=lambda p: p[1])
    high = max(points, key=lambda p: p[1])
    return (low[1], low[0]), (high[1], high[0])


def zeros(points):
    """Inputs with the output 0, taking a straight line between neighbouring points."""
    found = []
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        if y1 == 0:
            found.append(x1)
        elif y1 * y2 < 0:
            found.append(x1 - y1 * (x2 - x1) / (y2 - y1))
    if points[-1][1] == 0:
        found.append(points[-1][0])
    return found


if __name__ == "__main__":
    print([round(r, 2) for r in rates(DAY)])
    print(extremes(DAY))
    print(round(rate(DAY[0], DAY[-1]), 3))
    print(zeros(DAY))
```

It prints `[-0.33, -0.33, 1.67, 1.33, 0.67, -1.0, -1.0, -0.67]`, then `((-5, 6), (6, 15))`, then `0.042` and `[9, 21]`: the table of Step 6, the valley and the peak with their places, the rate over the whole day, and the two zeros.

Look at the line `elif y1 * y2 < 0`. Two outputs with opposite signs have a negative product. That is how a program sees that the graph crosses the axis between two points, and it is the sign argument of Step 2.

Task: write `solve(points, level)` that returns the inputs at which a table reaches a given level, and use it to find when the rider of Example 2 passed 20 km and 45 km. Do not write a new search. Reuse `zeros`.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
RIDE = [(0, 0), (20, 9), (40, 17), (60, 24), (90, 33), (120, 40), (180, 51)]


def solve(points, level):
    """Inputs where the table reaches the level: the zeros of 'output minus level'."""
    return zeros([(x, y - level) for x, y in points])


if __name__ == "__main__":
    print([round(t, 1) for t in solve(RIDE, 20)])
    print([round(t, 1) for t in solve(RIDE, 45)])
    print(solve(DAY, 4))
```

It prints `[48.6]`, `[147.3]` and `[12, 17.0]`.

The trick is one subtraction. "Where is the output 20?" is the same question as "where is the output minus 20 equal to zero?". Subtracting 20 from every output moves the whole graph down by 20, and the old level becomes the new axis. The next lesson is about moves of this kind.

The last line gives 17.0 for the afternoon, where the smooth curve of the figure gave 17.2. The program joins the readings at 15 and 18 o'clock by a straight line, and the figure joined them by a curve. Both are guesses about what happened between two readings, which is the third warning of Step 8.

</details>
