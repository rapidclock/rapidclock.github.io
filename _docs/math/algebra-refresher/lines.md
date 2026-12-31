---
title: "Lines and the Coordinate Plane"
description: "How a steady rate of change becomes a straight line, what slope and intercept mean and how to read them with their units, how to write the equation of a line from two measurements, and how to tell whether a line is the right model at all. Afterwards you can go between a table, a graph, an equation and a sentence, in any direction."
level: Beginner
time: 100 min
math: true
prereqs:
  - /math/algebra-refresher/equations-and-formulas/
next:
  - /math/algebra-refresher/systems-of-linear-equations/
---

## The problem

A print shop quotes 1,900 for 200 copies of a book, and 3,100 for 500 copies. What will 800 copies cost?

The obvious way: 500 copies cost 3,100, so one copy costs $$3{,}100 \div 500 = 6.20$$, and 800 copies cost $$800 \times 6.20 = 4{,}960$$.

Before you trust that, test the rule on the other quote. 200 copies at 6.20 would cost 1,240. The shop says 1,900. The rule does not even reproduce the numbers it was made from. Starting from the other quote is no better: $$1{,}900 \div 200 = 9.50$$ per copy, which would make 800 copies cost 7,600. One shop, two "prices per copy", two answers that are 2,640 apart.

So there is no fixed price per copy. Suppose that something else is fixed: that every additional copy costs the same. Then look at the *difference* between the quotes. 300 more copies cost 1,200 more. That is 4 for each **additional** copy.

**How do you describe something that starts at one value and then changes at a steady rate, and how do you calculate with it?**

## Building the idea

### Step 1: Two number lines make a map

One number line shows one quantity. To show two quantities at once, the number of copies and the cost, put a second number line at a right angle to the first. The horizontal line is the **x-axis**, the vertical one is the **y-axis**, and they cross at the **origin**, where both are zero.

Every point of the plane now has an address of two numbers, its **coordinates** $$(x, y)$$: first how far to the right, then how far up. A negative first number means left, a negative second number means down.

{% include figure.html name="lines-plane" caption="The point (3, 2) is 3 to the right and 2 up. The order matters: (2, 3) is a different point." %}

The order is a convention, and a strict one: along first, then up. To plot $$(-2, 3)$$, walk 2 to the left along the x-axis, then 3 up.

### Step 2: A steady rate draws a straight line

Back to the print shop. Each additional copy costs 4. Then 200 copies contain $$200 \times 4 = 800$$ of copy costs, and the quote was 1,900. The remaining 1,100 is there before a single copy is printed: setting up the press.

$$\text{cost} = 1{,}100 + 4 \times \text{copies}$$

Check it on both quotes: $$1{,}100 + 4 \times 200 = 1{,}900$$ and $$1{,}100 + 4 \times 500 = 3{,}100$$. And the answer to the question: $$1{,}100 + 4 \times 800 = 4{,}300$$. That holds if the shop really charges the same for every additional copy. Two quotes cannot prove it, and Example 3 shows what happens when such an assumption fails.

Now plot the copies along x and the cost along y.

{% include figure.html name="lines-print-shop" caption="Every 100 copies further right, the cost is 400 higher. Equal steps to the right always give equal steps up, and that is what makes the points lie on a straight line. The dashed line is the 'price per copy' guess: it passes through one quote and misses the other." %}

The picture shows what went wrong with the obvious way. "So much per copy" is a line through the origin: no copies, no cost. The real line starts at 1,100. A rule of the form "twice as many, twice as much" holds only for lines through the origin. This is the single most common mistake with lines, and it is worth remembering how to catch it: test the rule on a second data point.

### Step 3: Slope: how much up for one step to the right

The number 4 in the print shop is the **slope** of the line: how much y changes when x grows by 1. To measure it, take any two points on the line. Call the first $$(x_1, y_1)$$ and the second $$(x_2, y_2)$$. The small numbers below are labels, "of point 1" and "of point 2", and nothing is multiplied by them. Divide the change in y, the **rise**, by the change in x, the **run**:

$$m = \frac{\text{rise}}{\text{run}} = \frac{y_2 - y_1}{x_2 - x_1}$$

With the two quotes, $$(200, 1900)$$ and $$(500, 3100)$$:

$$m = \frac{3100 - 1900}{500 - 200} = \frac{1200}{300} = 4$$

Three things to read off a slope, every time:

- **Its unit.** Rise is in currency and run is in copies, so the slope is 4 *currency per copy*. A slope is always "units of y per unit of x": kilometres per hour, degrees per metre, cost per item.
- **Its sign.** Positive: the line rises to the right. Negative: it falls. Zero: it is flat.
- **Its size.** A larger size, positive or negative, means steeper.

{% include figure.html name="lines-slope-signs" caption="Four lines and their slopes. For the vertical line the run is zero, and dividing by zero is not possible: a vertical line has no slope." %}

### Step 4: Where it starts: the intercept

The number 1,100 is where the line crosses the y-axis, the value of y when x is 0. It is called the **y-intercept**. Slope and intercept together fix the line completely:

$$y = mx + b$$

Here m is the slope and b is the y-intercept. For the print shop, $$y = 4x + 1100$$. This way of writing a line is the **slope-intercept form**, and both numbers in it have a meaning you can say in words: start at b, then add m for every step.

Move the sliders, and predict before each move what the line will do.

{% include viz.html type="function-plot" family="line" caption="Set b to 0 and move m: the line turns about the origin. Then fix m and move b: the line slides up and down without turning." %}

Try these with the sliders. Which m makes the line flat? What does changing the sign of m do? Find m and b so that the line passes through $$(0, -2)$$ and $$(4, 0)$$.

<details class="check" markdown="1">
<summary>Check the last one</summary>

It crosses the y-axis at −2, so $$b = -2$$. From $$(0, -2)$$ to $$(4, 0)$$ it rises 2 over a run of 4, so $$m = \frac{2}{4} = 0.5$$. The line is $$y = 0.5x - 2$$.

</details>

Where a line crosses the x-axis is its **x-intercept**. There y is 0, so you find it by solving $$mx + b = 0$$. In general, every linear equation from the [lesson on equations](/math/algebra-refresher/equations-and-formulas/) is a question about a line: solving $$4x + 1100 = 4300$$ asks how far to the right the line reaches the height 4,300.

### Step 5: The equation from a point and a slope, or from two points

You rarely know the intercept in advance. What you usually have is two measurements, as with the two quotes. The route is always the same.

**First the slope**, from the two points. **Then use one of the points.** If the line has slope m and passes through $$(x_1, y_1)$$, then walking from that point to any other point $$(x, y)$$ on the line gives a run of $$x - x_1$$ and a rise of m times that:

$$y - y_1 = m(x - x_1)$$

This is the **point-slope form**. For the print shop, with $$m = 4$$ and the point $$(200, 1900)$$:

$$\begin{aligned} y - 1900 &= 4(x - 200) \\ y &= 4x - 800 + 1900 \\ y &= 4x + 1100 \end{aligned}$$

The same line as before, and this time the intercept 1,100 came out of the algebra without any thought about printing presses.

### Step 6: Flat, upright, parallel, at right angles

- A **horizontal** line has slope 0. Its equation is $$y = b$$: y has the same value whatever x is.
- A **vertical** line has no slope, and it cannot be written as $$y = mx + b$$. Its equation is $$x = a$$: x has the same value whatever y is.
- **Parallel** lines have the same slope, or are both upright. They climb at the same rate, so the gap between them never changes.
- **Perpendicular** lines, lines at a right angle, have slopes that multiply to −1, unless one of them is upright: then the other is flat, and there is nothing to multiply. If one has slope $$\frac{2}{3}$$, the other has slope $$-\frac{3}{2}$$: turn the fraction over and change the sign.

{% include figure.html name="lines-perpendicular" caption="Turn a slope triangle by a quarter turn. Its run becomes the rise, and its rise becomes a run to the left. So the slope 2/3 turns into 3/(−2)." %}

One form covers every line, upright ones included: $$ax + by = c$$. For example $$3x - 2y = 12$$. (The letters start afresh here. This b is only the number in front of y, and not the intercept, and a and b must not both be 0.) It is the form that appears when a line comes from a condition ("3 of these and 2 of those add up to 12"), and the next lesson uses it all the time.

### Step 7: Distance and midpoint

How far apart are $$(1, 2)$$ and $$(5, 5)$$? Draw the run and the rise between them. Together with the direct path they form a right-angled triangle, and for such a triangle the theorem of Pythagoras says: the square of the long side is the sum of the squares of the other two.

{% include figure.html name="lines-distance" caption="Run 4, rise 3. The direct distance is the long side of a right-angled triangle." %}

$$\begin{aligned} d &= \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2} = \sqrt{4^2 + 3^2} \\[4pt] &= \sqrt{25} = 5 \end{aligned}$$

The **midpoint** is simpler still. Halfway between two points is halfway in x and halfway in y, so average the coordinates:

$$\left( \frac{1 + 5}{2},\ \frac{2 + 5}{2} \right) = (3,\ 3.5)$$

## Where the formulas come from

**Why any two points give the same slope.** Take two different pairs of points on one line and draw the slope triangle for each. The two triangles have the same angles: a right angle, and the angle at which the line crosses the horizontal. Triangles with the same angles are scaled copies of each other, so rise and run are scaled by the same factor, and the ratio rise over run is the same. That is what "straight" means: **the slope between any two points is the same.** A curve is exactly a path where this fails.

**The equation $$y = mx + b$$.** Let the line cross the y-axis at $$(0, b)$$, and let $$(x, y)$$ be any other point on it. The slope between these two points must be m:

$$\frac{y - b}{x - 0} = m \quad\text{so}\quad y - b = mx \quad\text{so}\quad y = mx + b$$

**The point-slope form** is the same argument from a different starting point. The slope between $$(x_1, y_1)$$ and $$(x, y)$$ is m:

$$\frac{y - y_1}{x - x_1} = m \quad\text{so}\quad y - y_1 = m(x - x_1)$$

**Perpendicular slopes.** Take a line through the origin with a slope triangle of run a and rise b, so its slope is $$\frac{b}{a}$$ (neither a nor b is 0). Its tip is at $$(a, b)$$. Turn the whole picture a quarter turn to the left. The tip moves to $$(-b, a)$$: what was the run now points up, and what was the rise now points left. The turned line has rise a over run −b:

$$\begin{aligned} &m_2 = \frac{a}{-b} = -\frac{a}{b} \\[4pt] &\text{and}\quad m_1 \times m_2 = \frac{b}{a} \times \left(-\frac{a}{b}\right) = -1 \end{aligned}$$

It works in reverse as well. For a slope m that is not 0, only one number multiplies it to −1, and the perpendicular line has exactly that slope. So two lines whose slopes multiply to −1 are perpendicular.

**Pythagoras.** Draw a square with the side a + b. In each corner put one copy of the right-angled triangle with the short sides a and b, turned so that every side of the square is made of one a and one b.

{% include figure.html name="lines-pythagoras" caption="Four copies of one right-angled triangle in the corners of a square with the side a + b. The tilted square in the middle stands on their long sides c." %}

The four long sides, each of length c, enclose a tilted shape with four equal sides. Its corners are right angles: the two smaller angles of the triangle add up to a right angle, and together with the corner of the tilted shape they make a straight line, so the corner is a right angle, too. The shape is a square with the area c². Now count the area of the big square in two ways:

$$\begin{aligned} (a + b)^2 &= c^2 + 4 \times \tfrac{1}{2}ab \\ a^2 + 2ab + b^2 &= c^2 + 2ab \\ a^2 + b^2 &= c^2 \end{aligned}$$

**Distance.** The run $$x_2 - x_1$$ and the rise $$y_2 - y_1$$ are the two short sides of a right-angled triangle. Pythagoras gives $$d^2 = (x_2 - x_1)^2 + (y_2 - y_1)^2$$. The differences are squared, so it does not matter which point is called first.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** All of this page comes from one sentence: *on a line, rise over run is the same between any two points.* Write that sentence as an equation between a known point and an unknown point $$(x, y)$$, and you have the equation of the line. No form needs to be learnt by heart.
</div>

## Worked by hand

The four moves again: say what is **asked**, make a **plan**, do the **work** one true line at a time, and **close** with a check and an answer in words.

### Example 1: The line through two points

Find the equation of the line through $$(-2, 7)$$ and $$(4, -5)$$, and the point where it crosses the x-axis.

**Asked.** The slope and intercept, written as $$y = mx + b$$, and then the x for which y is 0.

**Plan.** Slope from the two points. Then point-slope form with one of them. Then solve for $$y = 0$$.

**Work.**

$$m = \frac{-5 - 7}{4 - (-2)} = \frac{-12}{6} = -2$$

With the point $$(-2, 7)$$:

$$\begin{aligned} y - 7 &= -2\,(x - (-2)) \\ y - 7 &= -2x - 4 \\ y &= -2x + 3 \end{aligned}$$

For the x-intercept, $$0 = -2x + 3$$ gives $$x = 1.5$$.

**Close.** The second point went into the slope only, so putting it into the finished equation tests the arithmetic: at $$x = 4$$, $$-2 \times 4 + 3 = -5$$. It fits. And it makes sense: from x = −2 to x = 4 the y-value falls from 7 to −5, so the slope must be negative, and the line must cross zero somewhere in between, which 1.5 is. The line is $$y = -2x + 3$$, and it crosses the x-axis at $$(1.5, 0)$$.

### Example 2: Two readings from a tank

A tank is drained at a steady rate. 10 minutes after the valve was opened it holds 340 litres. After 25 minutes it holds 250 litres. (a) How much was in it at the start? (b) When is it empty?

**Asked.** The volume at t = 0, and the time at which the volume is 0. Both are intercepts.

**Plan.** "Steady rate" means a line. Take t in minutes along x and the volume V in litres along y. Slope first, then the equation, then the two intercepts.

<details class="check" markdown="1">
<summary>Your move: find the slope, with its unit and its sign. Then open.</summary>

$$m = \frac{250 - 340}{25 - 10} = \frac{-90}{15} = -6$$

The tank loses 6 litres per minute. The sign is negative because the volume goes down.

</details>

<details class="check" markdown="1">
<summary>Your move: write the equation, and read off (a). Then open.</summary>

With the point $$(10, 340)$$:

$$V - 340 = -6(t - 10) \quad\text{so}\quad V = -6t + 400$$

The intercept is 400: at the start the tank held 400 litres. That fits the story. In the first 10 minutes it lost $$10 \times 6 = 60$$ litres, and $$340 + 60 = 400$$.

</details>

<details class="check" markdown="1">
<summary>Your move: find (b). Then open.</summary>

$$0 = -6t + 400 \quad\text{so}\quad t = \frac{400}{6} = 66.666\ldots$$

Two thirds of a minute is 40 seconds. The tank is empty 66 minutes and 40 seconds after the valve was opened.

</details>

**Close.** The unused point: at $$t = 25$$, $$-6 \times 25 + 400 = 250$$. It fits. One more thought before you write the answer down. The line itself goes on below zero: at t = 70 it says −20 litres. The formula does not know that a tank cannot hold less than nothing. **A line is a model with a range in which it holds**, here from t = 0 to t = 66.7, and you have to supply that range yourself.

### Example 3: When a line is the wrong tool

The British Highway Code gives these typical stopping distances for a car:

| Speed (mph) | 20 | 30 | 40 | 50 | 60 | 70 |
| --- | --- | --- | --- | --- | --- | --- |
| Stopping distance (m) | 12 | 23 | 36 | 53 | 73 | 96 |

Suppose you had only the first two columns, 20 and 30 mph, and wanted the stopping distance at 70 mph.

The method of this lesson runs without complaint. Slope: $$\frac{23 - 12}{30 - 20} = 1.1$$ metres per mph. Equation: $$d - 12 = 1.1(v - 20)$$, so $$d = 1.1v - 10$$. At 70 mph: $$1.1 \times 70 - 10 = 67$$ metres.

The table says 96. The prediction is 29 metres short, which is about seven car lengths.

Here is the plan. Work it before you open the solution.

**Plan.** Nothing in the algebra was wrong, so the algebra cannot reveal the problem. Use the rest of the table to test the *assumption* instead: is the slope the same between every pair of neighbouring points?

<details class="check" markdown="1">
<summary>Solution</summary>

The slopes between neighbours, each over a run of 10 mph:

| From, to (mph) | 20, 30 | 30, 40 | 40, 50 | 50, 60 | 60, 70 |
| --- | --- | --- | --- | --- | --- |
| Rise (m) | 11 | 13 | 17 | 20 | 23 |
| Slope (m per mph) | 1.1 | 1.3 | 1.7 | 2.0 | 2.3 |

On a line these would all be equal. Here they grow steadily: the faster the car, the more each extra mph costs. The points lie on a curve that bends upwards, and a line through its first two points falls further and further below it.

{% include figure.html name="lines-stopping" caption="The line through the first two points agrees with the table nearby and is 29 metres short at 70 mph." %}

**The wrong turn** was not a calculation. It was the unspoken first step, "assume it is a line". Two points *always* lie on a line, so two points can never tell you whether a line is the right model. It takes at least a third.

**Close.** Even the third point would have warned you: at 40 mph the line says $$1.1 \times 40 - 10 = 34$$, and the table says 36. A small miss close to the data becomes a large one far from it. Predicting inside the range of your data (**interpolation**) is usually safe. Predicting far outside it (**extrapolation**) is where models fail. The reason for this particular curve is physics: the braking part of the distance grows with the *square* of the speed, and squares are the subject of the lesson after next.

</details>

## What people get wrong

- **"Twice as many copies, twice the cost."** True only for a line through the origin. *How to notice:* test the rule on a second data point, or ask what the value is at x = 0.
- **Slope upside down, run over rise.** *How to notice:* the unit. Cost per copy must have the cost on top.
- **Subtracting in a different order on top and at the bottom.** $$\frac{y_2 - y_1}{x_1 - x_2}$$ gives the right size and the wrong sign. *How to notice:* look at the points. If y falls as x grows, the slope must be negative.
- **Swapping the coordinates.** $$(3, 2)$$ is not $$(2, 3)$$. Along, then up.
- **"A vertical line has slope 0."** A *horizontal* line has slope 0. A vertical line has no slope at all.
- **Judging steepness by eye.** A line looks steep or flat depending on how the axes are scaled. Stretch the y-axis and every line looks steeper. Read the numbers on the axes and compute the slope.
- **Reading the intercept from a graph whose x-axis does not start at 0.** The line then meets the left edge of the picture at some other x. The y-intercept is the value at $$x = 0$$, wherever the picture begins.
- **Trusting a line far beyond the data.** See Example 3.

## Your turn

For every line you find from two points, put the second one, which went into the slope only, into the finished equation. That tests your arithmetic. Whether a line is the right model at all takes a third point.

### Warm-up

**1.** Find the slope of the line through each pair of points: (a) $$(1, 2)$$ and $$(4, 11)$$   (b) $$(-3, 5)$$ and $$(2, -5)$$   (c) $$(2, 7)$$ and $$(9, 7)$$   (d) $$(4, 1)$$ and $$(4, 6)$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$\dfrac{11 - 2}{4 - 1} = \dfrac{9}{3} = 3$$

**(b)** $$\dfrac{-5 - 5}{2 - (-3)} = \dfrac{-10}{5} = -2$$

**(c)** $$\dfrac{7 - 7}{9 - 2} = \dfrac{0}{7} = 0$$. The line is horizontal.

**(d)** $$\dfrac{6 - 1}{4 - 4} = \dfrac{5}{0}$$, which is not defined. Both points have x = 4: the line is vertical, with equation $$x = 4$$.

**Check.** In (b), y falls from 5 to −5 while x grows, so a negative slope is right.

**Answer:** (a) 3, (b) −2, (c) 0, (d) no slope: a vertical line

</details>

**2.** Write the equation of the line with slope $$\frac{3}{4}$$ through the point $$(8, -1)$$ in the form $$y = mx + b$$.

<details class="check" markdown="1">
<summary>Solution</summary>

$$\begin{aligned} y - (-1) &= \tfrac{3}{4}(x - 8) \\ y + 1 &= \tfrac{3}{4}x - 6 \\ y &= \tfrac{3}{4}x - 7 \end{aligned}$$

**Check.** At $$x = 8$$: $$6 - 7 = -1$$. And one step further, at $$x = 12$$, the equation gives 2: a run of 4 and a rise of 3, as the slope says.

**Answer:** $$y = \frac{3}{4}x - 7$$

</details>

**3.** Find the equation of the line through $$(-1, 4)$$ and $$(3, -2)$$, and both of its intercepts.

<details class="check" markdown="1">
<summary>Solution</summary>

Slope: $$\dfrac{-2 - 4}{3 - (-1)} = \dfrac{-6}{4} = -\dfrac{3}{2}$$.

With the point $$(-1, 4)$$:

$$\begin{aligned} &y - 4 = -\tfrac{3}{2}(x + 1) \\[4pt] &\text{so}\quad y = -\tfrac{3}{2}x - \tfrac{3}{2} + 4 = -\tfrac{3}{2}x + \tfrac{5}{2} \end{aligned}$$

y-intercept: $$\frac{5}{2}$$. x-intercept: $$0 = -\frac{3}{2}x + \frac{5}{2}$$ gives $$x = \frac{5}{2} \div \frac{3}{2} = \frac{5}{3}$$.

**Check.** The unused point: at $$x = 3$$, $$-\frac{9}{2} + \frac{5}{2} = -2$$.

**Answer:** $$y = -\frac{3}{2}x + \frac{5}{2}$$, crossing the y-axis at $$2.5$$ and the x-axis at $$\frac{5}{3}$$

</details>

**4.** A line is given as $$3x - 2y = 12$$. Find its slope and both intercepts, and say how you would sketch it in ten seconds.

<details class="check" markdown="1">
<summary>Solution</summary>

Solve for y:

$$-2y = -3x + 12 \quad\text{so}\quad y = \tfrac{3}{2}x - 6$$

Slope $$\frac{3}{2}$$, y-intercept −6.

The intercepts come even faster from the original form. Put $$x = 0$$: $$-2y = 12$$, so $$y = -6$$. Put $$y = 0$$: $$3x = 12$$, so $$x = 4$$.

**The ten-second sketch:** mark $$(0, -6)$$ and $$(4, 0)$$ and join them. Two points fix a line.

**Check.** The slope between the two intercepts: $$\dfrac{0 - (-6)}{4 - 0} = \dfrac{3}{2}$$. It agrees.

**Answer:** slope $$\frac{3}{2}$$, y-intercept −6, x-intercept 4

</details>

**5.** A line has the equation $$y = 2x - 5$$. Find the line through $$(3, 4)$$ that is (a) parallel to it, (b) perpendicular to it.

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Parallel means the same slope, 2:

$$y - 4 = 2(x - 3) \quad\text{so}\quad y = 2x - 2$$

**(b)** Perpendicular means the slope $$-\frac{1}{2}$$, since $$2 \times (-\frac{1}{2}) = -1$$:

$$y - 4 = -\tfrac{1}{2}(x - 3) \quad\text{so}\quad y = -\tfrac{1}{2}x + \tfrac{11}{2}$$

**Check.** Both at $$x = 3$$: $$6 - 2 = 4$$ and $$-1.5 + 5.5 = 4$$.

**Answer:** (a) $$y = 2x - 2$$, (b) $$y = -\frac{1}{2}x + \frac{11}{2}$$

</details>

### In the wild

**6.** On a calm day the air gets colder at a steady rate as you climb. A hut at 600 m reports 14 °C, and a station at 2,100 m reports 4.25 °C. (a) By how much does the temperature drop per 100 m? (b) What do you expect at a summit of 3,000 m? (c) At what height does it reach freezing?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** A slope, a value of T at a given height h, and a height for a given T.

**Work.** Height h in metres along x, temperature T along y.

$$m = \frac{4.25 - 14}{2100 - 600} = \frac{-9.75}{1500} = -0.0065$$

That is −0.0065 degrees per metre, or **0.65 degrees colder per 100 m**.

With the point $$(600, 14)$$: $$T = 14 - 0.0065\,(h - 600)$$.

**(b)** At 3,000 m: $$14 - 0.0065 \times 2400 = 14 - 15.6 = -1.6$$ °C.

**(c)** $$0 = 14 - 0.0065(h - 600)$$ gives $$h - 600 = \dfrac{14}{0.0065} \approx 2154$$, so $$h \approx 2754$$ m.

**Check.** The unused point: at 2,100 m, $$14 - 0.0065 \times 1500 = 4.25$$. And (b) and (c) agree with each other: freezing is reached a little below the summit, and the summit is a little below zero. Notice that the point-slope form was left as it was. There was no need to find the intercept, the temperature at sea level, which nobody asked for.

**Answer:** (a) 0.65 °C per 100 m, (b) about −1.6 °C, (c) at about 2,750 m

</details>

**7.** A machine is bought for 48,000 and is worth 30,000 four years later. The accountant assumes that it loses the same amount every year. (a) What is it worth after 7 years? (b) When is it worth 12,000? (c) When does this model say it is worth nothing, and what happens to the model after that?

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** Time t in years, value V. The points are $$(0, 48000)$$ and $$(4, 30000)$$.

$$\begin{aligned} &m = \frac{30000 - 48000}{4 - 0} = -4500 \\[4pt] &V = 48000 - 4500\,t \end{aligned}$$

This time the intercept is given directly: the value at t = 0.

**(a)** $$48000 - 4500 \times 7 = 16{,}500$$.

**(b)** $$12000 = 48000 - 4500t$$ gives $$4500t = 36000$$, so $$t = 8$$.

**(c)** $$0 = 48000 - 4500t$$ gives $$t = 10.666\ldots$$, which is 10 years and 8 months. After that the line gives negative values, which mean nothing for a machine. The model holds from t = 0 to t = 10⅔.

**Check.** At t = 4: $$48000 - 18000 = 30000$$.

**Answer:** (a) 16,500, (b) after 8 years, (c) after 10 years and 8 months, where the model ends

</details>

**8.** From the length f of a thigh bone, in centimetres, forensic scientists estimate the height h of an adult. A classic formula, from a study by Trotter and Gleser in 1952 and made for white American men, is

$$h = 2.38\,f + 61.4$$

(a) What does the number 2.38 mean, with its unit? (b) Estimate the height for a thigh bone of 45 cm. (c) Two men's thigh bones differ by 3 cm. By how much do their estimated heights differ? (d) Does the formula claim that a man with no thigh bone is 61.4 cm tall?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** It is the slope: for each additional centimetre of thigh bone, the estimated height is 2.38 cm greater. Its unit is cm of height per cm of bone.

**(b)** $$2.38 \times 45 + 61.4 = 107.1 + 61.4 = 168.5$$ cm.

**(c)** A difference in x is multiplied by the slope only: $$2.38 \times 3 = 7.14$$ cm. The intercept plays no part in a difference.

**(d)** No. The formula was fitted to adults, whose thigh bones are roughly 38 to 55 cm long. The intercept 61.4 is where the line *would* cross the y-axis if it were extended far outside the data. It is needed to put the line at the right height, and it has no meaning as a prediction. This is extrapolation again, as in Example 3.

And the range is not only about x. A formula that was fitted to one group of people need not fit another, and even within the group it is off by 3 cm or more for about one man in three.

**Check.** 168.5 cm is a plausible height for a man.

**Answer:** (a) 2.38 cm of height per cm of bone, (b) about 168.5 cm, (c) 7.14 cm, (d) no: x = 0 is far outside the range of the formula

</details>

**9.** On a map grid marked in kilometres, a drone flies in a straight line from $$(2, -1)$$ to $$(10, 5)$$. (a) How far does it fly? (b) Where is it at the halfway point? (c) What is the slope of its path, and what does that number mean here?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Run $$10 - 2 = 8$$, rise $$5 - (-1) = 6$$.

$$d = \sqrt{8^2 + 6^2} = \sqrt{100} = 10 \text{ km}$$

**(b)** Average the coordinates: $$\left(\dfrac{2 + 10}{2}, \dfrac{-1 + 5}{2}\right) = (6, 2)$$.

**(c)** $$\dfrac{6}{8} = 0.75$$: for every kilometre to the east it moves 0.75 km to the north.

**Check.** From the start to the midpoint: run 4, rise 3, distance $$\sqrt{16 + 9} = 5$$, which is half of 10.

**Answer:** (a) 10 km, (b) at $$(6, 2)$$, (c) 0.75 km north per km east

</details>

**10.** Two phones are left playing video, and the battery level is noted every 30 minutes.

| Minutes | 0 | 30 | 60 | 90 |
| --- | --- | --- | --- | --- |
| Phone A (%) | 100 | 88 | 76 | 64 |
| Phone B (%) | 100 | 90 | 81 | 72.9 |

(a) For which phone is a line the right model? (b) For that phone, when is the battery at 50%, and when is it empty? (c) What is steady about the other phone?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Compare the drops over equal steps of 30 minutes.

Phone A: 12, 12, 12. Equal steps, equal drops: a line.

Phone B: 10, 9, 8.1. The drops shrink. Not a line.

**(b)** Phone A loses 12 points in 30 minutes, which is 0.4 per minute: $$L = 100 - 0.4t$$.

$$\begin{aligned} &50 = 100 - 0.4t \quad\text{gives}\quad t = 125 \\[4pt] &0 = 100 - 0.4t \quad\text{gives}\quad t = 250 \end{aligned}$$

**(c)** Phone B's level is *multiplied* by the same number in every step: $$90 \div 100 = 0.9$$, $$81 \div 90 = 0.9$$, $$72.9 \div 81 = 0.9$$. It loses a fixed *fraction* of what is left, where phone A loses a fixed *amount*. That is the other great pattern of change, and it has its own stage in this track: Stage 4, on exponentials. A line through B's first two points would say "empty after 300 minutes", and it would be wrong.

**Check.** Phone A at t = 90: $$100 - 36 = 64$$. It fits the table.

**Answer:** (a) phone A, (b) at 125 minutes and at 250 minutes, (c) phone B keeps the same ratio, 0.9, from one reading to the next

</details>

### Stretch

**11.** Find the mistake, and say how a glance at the points would have exposed it.

"The line through $$(2, 5)$$ and $$(6, -3)$$ has slope $$\dfrac{5 - (-3)}{6 - 2} = \dfrac{8}{4} = 2$$. With the point $$(2, 5)$$: $$y - 5 = 2(x - 2)$$, so $$y = 2x + 1$$."

<details class="check" markdown="1">
<summary>Solution</summary>

On top, the subtraction runs from the second point to the first, $$5 - (-3)$$. At the bottom it runs from the first to the second, $$6 - 2$$. The order must be the same in both:

$$\begin{aligned} &m = \frac{-3 - 5}{6 - 2} = \frac{-8}{4} = -2 \\[4pt] &y - 5 = -2(x - 2) \quad\text{so}\quad y = -2x + 9 \end{aligned}$$

**The glance.** From x = 2 to x = 6 the y-value goes *down*, from 5 to −3. A rising line with slope 2 cannot do that.

**The test.** The unused point shows it too. The wrong line gives $$2 \times 6 + 1 = 13$$ at x = 6, not −3. The right one gives $$-12 + 9 = -3$$. Notice that the wrong line *does* pass through $$(2, 5)$$, the point it was built with. That is why the check must use the other one.

**Answer:** the slope is −2, and the line is $$y = -2x + 9$$

</details>

**12.** A triangle has its corners at $$A(1, 1)$$, $$B(7, 4)$$ and $$C(5, 8)$$. (a) Show with slopes that it has a right angle, and say at which corner. (b) Confirm it a second way, with the lengths of the sides. (c) Find its area.

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** The slopes of the three sides:

$$\begin{aligned} &AB:\ \frac{4 - 1}{7 - 1} = \frac{1}{2} \\[4pt] &BC:\ \frac{8 - 4}{5 - 7} = -2 \\[4pt] &AC:\ \frac{8 - 1}{5 - 1} = \frac{7}{4} \end{aligned}$$

$$\tfrac{1}{2} \times (-2) = -1$$, so AB and BC are perpendicular. They meet at B: the right angle is at B.

**(b)** The squares of the lengths:

$$\begin{aligned} &AB^2 = 6^2 + 3^2 = 45 \\[4pt] &BC^2 = 2^2 + 4^2 = 20 \\[4pt] &AC^2 = 4^2 + 7^2 = 65 \end{aligned}$$

$$45 + 20 = 65$$. The theorem of Pythagoras also works in reverse: if the squares of two sides add up to the square of the third, the angle between those two is a right angle. That is a second theorem, and [Stage 2](/math/reading-and-reasoning/) explains why the two must be kept apart. So the right angle is opposite AC, which is at B. Both methods agree.

**(c)** In a right-angled triangle the two short sides are base and height:

$$\text{area} = \tfrac{1}{2} \times \sqrt{45} \times \sqrt{20} = \tfrac{1}{2}\sqrt{900} = 15$$

**Answer:** (a) and (b) the right angle is at B, (c) the area is 15 square units

</details>

## In a paper

An enzyme is a molecule that speeds up a chemical reaction. The more of the starting material S there is, the faster the reaction runs, up to a ceiling. The rate v follows a curve, not a line, and the two constants that describe the enzyme are hard to read off a curve. In 1934 Hans Lineweaver and Dean Burk rewrote the law so that it becomes a line. In today's notation:

> $$\dfrac{1}{v} = \dfrac{K_m}{V_{max}} \cdot \dfrac{1}{[S]} + \dfrac{1}{V_{max}}$$
>
> after H. Lineweaver and D. Burk, *The Determination of Enzyme Dissociation Constants*, Journal of the American Chemical Society 56, 1934

Read it with this lesson in mind. It has the shape $$y = mx + b$$, with

- $$y = \dfrac{1}{v}$$, one over the measured rate,
- $$x = \dfrac{1}{[S]}$$, one over the concentration of the starting material,
- slope $$m = \dfrac{K_m}{V_{max}}$$ and intercept $$b = \dfrac{1}{V_{max}}$$.

So the recipe is: measure v for several concentrations, plot one over each against one over the other, and draw the line. Suppose it comes out as $$y = 0.5x + 0.02$$. Then:

- the intercept gives the ceiling of the rate: $$V_{max} = \dfrac{1}{0.02} = 50$$,
- the slope gives the other constant: $$K_m = m \times V_{max} = 0.5 \times 50 = 25$$,
- and the x-intercept is $$-\dfrac{0.02}{0.5} = -0.04 = -\dfrac{1}{K_m}$$, a third way to read the same number.

The paper became one of the most cited in all of chemistry, for a single idea: **if a law is not a line, look for new variables in which it is one**, because slopes and intercepts can be read off a line with a ruler. You will meet the same move with logarithms in Stage 4. It has a price, which the authors already discussed: taking one over a small, uncertain measurement turns it into a large, very uncertain point, and such points can pull the line away.

## In code

Optional. The line through two points, with exact fractions, and the test from Example 3.

```python
from fractions import Fraction


def line_through(p, q):
    """Slope and y-intercept of the line through two points, or None for a vertical line."""
    (x1, y1), (x2, y2) = p, q
    if x1 == x2:
        return None
    m = Fraction(y2 - y1, x2 - x1)
    return m, y1 - m * x1


def is_line(points) -> bool:
    """Do all the points lie on one line? True when every neighbouring pair gives the same line."""
    return len({line_through(p, q) for p, q in zip(points, points[1:])}) == 1


def main() -> None:
    m, b = line_through((200, 1900), (500, 3100))
    print("print shop: slope", m, "intercept", b, "-> 800 copies cost", m * 800 + b)
    print("vertical:", line_through((4, 1), (4, 6)))

    stopping = [(20, 12), (30, 23), (40, 36), (50, 53), (60, 73), (70, 96)]
    print("stopping distances on a line?", is_line(stopping))
    m, b = line_through(stopping[0], stopping[1])
    for v, d in stopping:
        print(f"  {v} mph: table {d:3d} m, line {float(m * v + b):5.1f} m")


if __name__ == "__main__":
    main()
```

The last loop prints how the line through the first two points falls behind the table: 34 against 36 at 40 mph, 67 against 96 at 70 mph. Measured data are never exactly on a line. Write `is_nearly_line`, which accepts points whose slopes between neighbours differ by at most a tolerance.

<details class="check" markdown="1">
<summary>One way</summary>

```python
def is_nearly_line(points, tolerance) -> bool:
    slopes = [line_through(p, q)[0] for p, q in zip(points, points[1:])]
    return max(slopes) - min(slopes) <= tolerance
```

The largest slope minus the smallest is the greatest distance between any two of them. Comparing the slopes pair by pair would need the absolute value from the last lesson: `abs(s1 - s2) <= tolerance`.

</details>
