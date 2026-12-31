---
title: "The Derivative at a Point"
description: "How fast a quantity changes at one place is a single number, the derivative, and it is the number by which power grids are run, speeding is judged and a falling blood sugar is caught in time. You learn to define it as a limit of slopes, to read it as a slope, as a rate with units and as the factor by which small changes are passed on, to compute it from the definition with four moves, to recognise the places where it does not exist, and to estimate it from a table when there is no formula."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/limits-and-continuity/two-questions-algebra-cannot-answer/
  - /math/limits-and-continuity/computing-limits/
  - /math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/
  - /math/functions/reading-a-graph/
  - /math/functions/functions-in-pieces/
next:
  - /math/differential-calculus/the-derivative-as-a-function/
---

## The problem

Two power stations feed a region. Each burns fuel, and the fuel bill for an hour depends on how much power the station is asked to deliver. The engineers have measured those bills, and the control room works with them as formulas. For station A, which is small and old, and for station B, which is large:

$$\begin{aligned} &C_A(P) = 900 + 16P + 0.06P^2 \\[4pt] &C_B(P) = 3600 + 22P + 0.02P^2 \end{aligned}$$

P is the output in megawatts, and C is the fuel bill in dollars for one hour. The first number is what it costs to keep the boilers hot and the machines turning with no output at all. The second term is fuel in proportion to the output. The third is there because a station that is driven hard turns its fuel into power less well.

On this evening A delivers 200 megawatts and B delivers 400. The bills are

$$\begin{aligned} C_A(200) &= 900 + 3200 + 2400 = 6500 \\[4pt] C_B(400) &= 3600 + 8800 + 3200 = 15600 \end{aligned}$$

Divide each by the output. Station A makes its power for 32.50 dollars a megawatt-hour, and station B for 39.00.

At six o'clock the demand rises by 20 megawatts. A trainee in the control room has the table of those two numbers in front of him. "A is our cheap station," he says. "Take the 20 megawatts from A. They will cost 20 times 32.50, which is 650 dollars an hour." The shift engineer raises station B.

Who is right? Compute what the 20 megawatts cost at each station.

$$\begin{aligned} C_A(220) - C_A(200) &= 7324 - 6500 = 824 \\[4pt] C_B(420) - C_B(400) &= 16368 - 15600 = 768 \end{aligned}$$

From station A the 20 megawatts cost 824 dollars an hour, which is 41.20 for each. From station B they cost 768, which is 38.40 for each. The "cheap" station is the dear one, by 56 dollars in every hour, and the trainee's 650 is off by 174.

His arithmetic was faultless. He divided a correct bill by a correct output. What went wrong is the question that he answered. 32.50 is what a megawatt-hour of station A costs on average, over all 200 megawatts, the cheap first ones and the dear last ones together. Nobody asked about all 200. The question was what the bill does when the output moves a little away from 200. A number about the whole stretch from 0 to 200 was used to answer a question about the one place 200.

So what does a megawatt cost at 200? Ask station A for one more:

$$C_A(201) - C_A(200) = 6540.06 - 6500 = 40.06$$

Ask for a tenth of a megawatt more, and the bill rises by 4.0006, which is 40.006 for each megawatt. Ask for a tenth less, and it falls by 3.9994, which is 39.994 for each. The smaller the change, the closer the price of a megawatt comes to 40. For station B the same experiment gives 38.02, then 38.002, and closes in on 38.

Control rooms call these numbers the incremental costs of the stations, and they run the grid by them. When demand rises, the station with the lowest incremental cost is raised first. Here that is B, with 38 against 40, and that is what the shift engineer knew.

{% include figure.html name="der-cost" caption="The fuel bill of station A against its output. The line from the origin to the point at 200 megawatts has the slope 32.5: the average cost. The line that runs along the curve at that point has the slope 40: the cost of the next megawatt. The trainee used the first line for a question about the second." %}

Look at what kind of number the 40 is. It is not the price of the next megawatt, and not the price of the last one. The megawatt from 200 to 201 costs 40.06, and the one from 199 to 200 costs 39.94. The 40 is the number that all such prices close in on when the change shrinks. It is a limit. Lesson 8.1 found the speed of a car at one moment in the same way, as the number that the average speeds over shorter and shorter stretches settle on.

That limit is called the derivative of the bill at 200. This lesson is about it: how it is defined for any function, three ways to read it, how to compute it, where it does not exist, and how to get it from measurements when nobody hands you a formula.

## Building the idea

### Step 1: A slope at one place is a limit

Take any function f and a place a. Move away from a by a step h, which may be positive or negative but not 0. The function changes by f(a + h) − f(a) while the input changes by h. Their quotient

$$\frac{f(a + h) - f(a)}{h}$$

is the average rate of change of f between a and a + h. Lesson 3.2 read it off a graph as the slope of the secant line, the straight line through the two points of the graph. Here it gets a name of its own, because everything in this stage grows from it: the **difference quotient** of f at a.

For the bill of station A at a = 200 the difference quotient is the price per megawatt of a change by h megawatts. The numbers from above, in one table:

| step h | difference quotient |
| --- | --- |
| 20 | 41.2 |
| 1 | 40.06 |
| 0.1 | 40.006 |
| −0.1 | 39.994 |
| −1 | 39.94 |
| −20 | 38.8 |

From both sides the values close in on 40. At h = 0 itself the quotient is $$\tfrac00$$ and says nothing. That is the situation of lesson 8.3, and the cure is the same: simplify until the step is no longer in the bottom, and then take the limit.

$$\begin{aligned} &C_A(200 + h) - C_A(200) \\[4pt] &\quad = 16h + 0.06\left((200 + h)^2 - 200^2\right) \\[4pt] &\quad = 16h + 0.06\,(400h + h^2) \\[4pt] &\quad = 40h + 0.06h^2 \end{aligned}$$

Every term has the factor h. Divide by h, which is not 0:

$$\frac{C_A(200 + h) - C_A(200)}{h} = 40 + 0.06h$$

This reproduces the whole table: 41.2 for h = 20, 39.94 for h = −1. And its limit as h goes to 0 is 40, with no doubt left over from a table.

Now the definition.

> The **derivative** of f at a is the number
>
> $$f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}$$
>
> if this limit exists. In that case f is called **differentiable** at a.

Read $$f'(a)$$ as "f prime of a". For station A, $$C_A'(200) = 40$$.

The definition asks for three things, and it is worth seeing each.

- **Values on both sides.** The quotient needs f(a + h) for small positive and small negative h. So f must be defined at a and a little to both sides of it.
- **One limit from both sides.** The quotients for positive h and for negative h must close in on the same number. Lesson 8.2 called the two halves one-sided limits.
- **A number.** If the quotients grow beyond every bound, there is no derivative. "Infinitely steep" is not a value of $$f'(a)$$.

And it does not ask for one thing: the step is never 0. A limit never looks at the place itself, only at what happens near it. This is why "the rate at one single moment" is not a contradiction. Nobody divides a change of 0 by a time of 0. The derivative is the number that honest quotients, each over a real stretch, approach.

{% include figure.html name="der-chords" caption="Secant lines through the point of station A at 200 megawatts. Their other ends are at 300, at 250 and at 100 megawatts, and their slopes are 46, 43 and 34. As the other end slides towards 200 from either side, the slopes close in on 40, the slope of the thick line." %}

**The same definition with a second letter.** Write x for the moving place a + h. Then h = x − a, and h goes to 0 exactly when x goes to a:

$$f'(a) = \lim_{x \to a} \frac{f(x) - f(a)}{x - a}$$

Both forms say the same. The first is handier when you expand, the second when you factor. Step 3 uses both.

### Step 2: One number, three readings

The derivative at a place is one number. It can be read in three ways, and which reading you want depends on the question that you were asked.

**A slope.** The secant lines through the point (a, f(a)) turn as h shrinks, and their slopes settle on $$f'(a)$$. The line through that point with exactly this slope is the **tangent line** of the graph at a. In the point-slope form of lesson 1.6:

$$y = f(a) + f'(a)\,(x - a)$$

For station A at 200 megawatts the tangent line is y = 6500 + 40(P − 200). It is the line with the slope 40 in the two figures above.

School geometry describes a tangent of a circle as the line that touches the circle in one point and does not cut it. For graphs in general that description is wrong in both halves. A tangent line may meet the graph again somewhere else, and it may cross the graph at the very point where it is tangent. The graph of x³ has the x-axis as its tangent line at 0, and it passes from below the axis to above it right there. What makes a line the tangent is the limit of the slopes and nothing else.

**A rate.** The difference quotient divides a change of f by a change of x. So it carries the unit of f divided by the unit of x, and the derivative inherits that unit. The bill is in dollars an hour and the output in megawatts, so $$C_A'(200) = 40$$ is in dollars an hour for each megawatt, or 40 dollars a megawatt-hour. A full sentence for it:

*At an output of 200 megawatts, the fuel bill of station A grows at a rate of 40 dollars an hour for each further megawatt.*

Make a habit of writing that sentence. It has four parts: the place (at 200 megawatts), the quantity (the bill), the direction (grows), and the rate with its unit. A derivative without its place is like a speed without its moment. A negative derivative means that the quantity falls as the input grows.

When the input is time, the rate is a speed in the widest sense: metres a second, degrees a minute, customers a day. Lesson 8.1's car had the position s(t) = 30t − 3t² and the speed 18 metres a second at t = 2. In the language of this lesson, $$s'(2) = 18$$.

**A factor for small changes.** Solve the difference quotient for the change of f. For a small step h the quotient is close to $$f'(a)$$, so

$$f(a + h) \approx f(a) + f'(a)\,h$$

A small change of the input comes out as about $$f'(a)$$ times that change. The derivative is the exchange rate between small changes of the input and small changes of the output. For station A: one megawatt more costs about 40 dollars an hour more, and half a megawatt less saves about 20.

How good is "about"? Here it can be checked, because the exact change is 40h + 0.06h². The error of the rule is 0.06h².

| step h | exact change | the rule 40h | error |
| --- | --- | --- | --- |
| 1 | 40.06 | 40 | 0.06 |
| 20 | 824 | 800 | 24 |
| 100 | 4,600 | 4,000 | 600 |

For one megawatt the rule is off by 0.15 per cent of the change. For 20 megawatts it is off by 3 per cent, and for 100 by 13 per cent. The error does not just shrink with the step. It shrinks faster than the step: here, a step that is ten times smaller has an error that is a hundred times smaller. An error that shrinks faster than the step is the exact meaning of a sentence that you will hear often: near the point, the graph looks like its tangent line.

{% include figure.html name="der-zoom" caption="The curve of station A and its tangent line at 200 megawatts, in three windows. Each window is ten times narrower than the one before. In the first the curve bends away from the line. In the third the two cannot be told apart. A function is differentiable at a place when its graph becomes a straight line under the microscope there, and not an upright one, and the derivative is the slope of what you then see." %}

This third reading is the one that practice uses most. It answers "how sensitive is the result to this input?" A formula with a large derivative at the working point passes errors on enlarged. One with a small derivative swallows them. Lesson 9.9 builds a whole method on it.

The three readings are one number. Choose the reading by the question: a slope when you look at a graph, a rate when something changes in time or with a quantity, a factor when you ask what a small change or a small error does.

### Step 3: Computing it. Get the step out of the bottom

The derivative is a limit of the kind $$\tfrac00$$, always. The top f(a + h) − f(a) goes to 0 for every continuous function, and the bottom is h. So every computation of a derivative from the definition has the same plan.

1. Write f(a + h) with care, and subtract f(a).
2. Rework the top until h is a factor of it.
3. Cancel that h against the bottom. This is allowed because h is not 0.
4. Let h go to 0 in what is left.

Step 2 of the plan is where the work is, and lesson 8.3 supplied the moves for it: expand, bring to a common denominator, multiply by the partner of a root, factor. Here is each move on the function that needs it.

**Expand: the square.** For f(x) = x² at a place a:

$$\frac{(a + h)^2 - a^2}{h} = \frac{2ah + h^2}{h} = 2a + h \longrightarrow 2a$$

So the derivative of x² at a is 2a. At a = 1 it is 2, and lesson 3.2 saw that number arrive in a table: the average rates of x² from 1 were 4, 3, 2.5, 2.1.

There is a picture for this, and lesson 1.3 asked you to hold on to it. A square with the side a grows to the side a + h. It gains two strips, each a long and h wide, and a small corner, h by h. The strips are 2ah and the corner is h². Divide by h: the strips give 2a, and the corner gives h, which vanishes in the limit. The derivative of the square is its two growing edges.

{% include figure.html name="der-square" caption="A square of side a grows by h. The gain is two strips of area ah each and a corner of area h². For each unit of h the strips bring 2a. The corner brings h more, and that share goes to 0." %}

The cube works the same way with one more line of algebra:

$$\begin{aligned} &\frac{(a + h)^3 - a^3}{h} = \frac{3a^2h + 3ah^2 + h^3}{h} \\[4pt] &\quad = 3a^2 + 3ah + h^2 \\[4pt] &\quad \longrightarrow 3a^2 \end{aligned}$$

**Common denominator: one over x.** For $$f(x) = \tfrac1x$$ at a place a that is not 0:

$$\begin{aligned} &\frac{1}{h}\left(\frac{1}{a + h} - \frac{1}{a}\right) = \frac{1}{h} \cdot \frac{a - (a + h)}{a\,(a + h)} \\[4pt] &\quad = \frac{-1}{a\,(a + h)} \\[4pt] &\quad \longrightarrow -\frac{1}{a^2} \end{aligned}$$

The derivative is negative at every place, on both sides of 0: the graph of $$\tfrac1x$$ falls wherever you stand on it. Near 0 it is steep, far out it is nearly level.

**The partner: the square root.** For $$f(x) = \sqrt{x}$$ at a place a above 0, multiply top and bottom by the sum of the two roots:

$$\begin{aligned} &\frac{\sqrt{a + h} - \sqrt{a}}{h} \cdot \frac{\sqrt{a + h} + \sqrt{a}}{\sqrt{a + h} + \sqrt{a}} \\[4pt] &\quad = \frac{(a + h) - a}{h\left(\sqrt{a + h} + \sqrt{a}\right)} \\[4pt] &\quad = \frac{1}{\sqrt{a + h} + \sqrt{a}} \longrightarrow \frac{1}{2\sqrt{a}} \end{aligned}$$

**Factor: the second form.** With x in place of a + h, the cube can also be done by the factoring of lesson 5.9:

$$\begin{aligned} &\frac{x^3 - a^3}{x - a} = \frac{(x - a)(x^2 + ax + a^2)}{x - a} \\[4pt] &\quad = x^2 + ax + a^2 \\[4pt] &\quad \longrightarrow 3a^2 \end{aligned}$$

**Lines and constants.** For f(x) = mx + b the difference quotient is $$\tfrac{m h}{h} = m$$ for every h. A line has its own slope as derivative at every place, and a constant has the derivative 0.

The results, side by side:

| function | derivative at a | where |
| --- | --- | --- |
| a constant | 0 | everywhere |
| mx + b | m | everywhere |
| x² | 2a | everywhere |
| x³ | 3a² | everywhere |
| $$\tfrac1x$$ | $$-\tfrac{1}{a^2}$$ | a ≠ 0 |
| $$\sqrt{x}$$ | $$\tfrac{1}{2\sqrt{a}}$$ | a > 0 |

There is a pattern in the table. Write the functions as powers: x², x³, $$x^{-1}$$ and $$x^{1/2}$$. Each derivative is the exponent times a power that is one lower: $$2a^1$$, $$3a^2$$, $$(-1)\,a^{-2}$$ and $$\tfrac12 a^{-1/2}$$. Lesson 8.3 met this pattern among its limits. Lesson 9.3 proves it for whole exponents and turns it into a rule, and lesson 9.6 proves it for every exponent.

**Sums and multiples.** The difference quotient of a sum is the sum of the difference quotients, and a constant factor can be taken out of it. By the limit laws the same holds for the derivatives. So the bill of station A can be done term by term: the constant 900 gives 0, the term 16P gives 16, and 0.06P² gives 0.06 times 2P. At 200 megawatts that is 16 + 0.06 · 400 = 40, as before. For station B at 400 it is 22 + 0.02 · 800 = 38. Lesson 9.3 makes these rules official.

Two things that look like shortcuts and are not.

*Putting h = 0 first* gives $$\tfrac00$$ and ends the computation. The order matters: simplify for h not 0, and then take the limit.

*Putting in a tiny h on a calculator* gives an approximation, often a good one, but never a proof, and lesson 8.3 showed what happens when the step is made too small: the top is a difference of two nearly equal numbers, and the machine loses its digits there. The section "In a paper" at the end of this lesson measures that loss.

With the derivative of $$\tfrac1x$$ one old observation gets its formula. Lesson 8.8 checked speeds between two gantries 2 kilometres apart. A car that needs t seconds has the average speed $$\tfrac{7200}{t}$$ kilometres an hour, and the lesson found that this stays within 1 of 100 as long as t stays within about 0.71 seconds of 72. It remarked that 0.71 is one over the steepness of the curve. Now you can compute that steepness: the derivative of $$\tfrac{7200}{t}$$ at 72 is $$-\tfrac{7200}{72^2} = -1.39$$ kilometres an hour for each second. An error of 1 in the speed therefore belongs to an error of about $$\tfrac{1}{1.39} = 0.72$$ seconds in the time. The tolerance for the input is about the tolerance for the output, divided by the size of the derivative.

### Step 4: Where there is no derivative

The definition says "if this limit exists". Lesson 8.2 listed the three ways in which a limit can fail: two numbers, no bound, no rest. Each of them happens to difference quotients, and each has its own picture.

**A corner: two numbers.** Take $$f(x) = \lvert x \rvert$$ at 0. The difference quotient is $$\tfrac{\lvert h \rvert}{h}$$. For every positive h that is 1, and for every negative h it is −1. From the right the limit is 1, from the left it is −1, and so there is no limit. The graph has a corner at 0, and a corner has two directions.

The two halves have names. The limit of the difference quotient for positive h alone is the **right-hand derivative**, and for negative h alone the **left-hand derivative**. A function is differentiable at a exactly when both exist and are equal.

Corners are common in practice, because rules made by people come in pieces. Lesson 3.8 was full of them: tax bands, tariffs, overtime. Station A has one too. Above 250 megawatts it must light an extra burner that runs on dearer fuel, and each megawatt beyond 250 costs 12 dollars an hour more than the formula says. Just below 250 the incremental cost is 16 + 0.12 · 250 = 46. Just above, it is 58.

{% include figure.html name="der-corner" caption="The bill of station A near 250 megawatts, where the extra burner starts. The curve has no jump, so the bill is continuous. But its direction changes at once: the slope is 46 coming from the left and 58 going to the right." %}

What does a megawatt cost at exactly 250? There are two true answers, and the question decides which one you need. If the plan is to raise the output, the next megawatt costs 58. If the plan is to lower it, the megawatt that you give up saves 46. A control room carries both numbers for such a point.

That is the rule for every corner: **choose the side by the direction in which you are going to move.** Somebody who asks what an extra hour of work brings needs the right-hand derivative of the pay. Somebody who asks what an hour less would cost needs the left-hand one.

**A vertical direction: no bound.** Take $$f(x) = \sqrt[3]{x}$$ at 0. The difference quotient is

$$\frac{\sqrt[3]{h}}{h} = \frac{1}{h^{2/3}}$$

and that grows beyond every bound as h goes to 0, from both sides. The graph stands upright at 0. It has a tangent line there, the vertical line x = 0, but a vertical line has no slope, and the function has no derivative at 0. The square root does the same at the edge of its domain: its quotient at 0 is $$\tfrac{1}{\sqrt{h}}$$.

A sharper variant is $$f(x) = \sqrt[3]{x^2}$$, whose quotient at 0 is $$\tfrac{1}{\sqrt[3]{h}}$$. It goes to plus infinity from the right and to minus infinity from the left. The graph comes down steeply, turns in a point, and goes up steeply again. Such a point is called a cusp.

**A break.** At a jump the function is not even continuous, and then it cannot have a derivative. This is a theorem, and a useful one:

> If f is differentiable at a, then f is continuous at a.

The reason fits in a line. The change of f is the step times the difference quotient, and as h goes to 0 that is 0 times $$f'(a)$$, which is 0. So f(a + h) goes to f(a), and that is continuity.

Read the theorem in the direction that you will use most: where there is a break, there is no derivative. And do not read it backwards. $$\lvert x \rvert$$ is continuous at 0 and has no derivative there. Continuity says that the height of the graph does not break. Differentiability says that its direction does not break either, and that is more.

**A wobble: no rest.** Take $$f(x) = x \sin\tfrac{\pi}{x}$$ with the value 0 at 0. Lesson 8.3 trapped it between $$-\lvert x \rvert$$ and $$\lvert x \rvert$$, so it is continuous at 0. Its difference quotient at 0 is

$$\frac{h \sin\frac{\pi}{h} - 0}{h} = \sin\frac{\pi}{h}$$

and lesson 8.2 showed that this swings between −1 and 1 without end as h shrinks. No limit, no derivative. The secant lines through the origin never stop swinging.

Wobbling as such is not the obstacle, though. The function $$x^2 \sin\tfrac{\pi}{x}$$ wobbles just as often, but its quotient at 0 is $$h \sin\tfrac{\pi}{h}$$, which is trapped between $$-\lvert h \rvert$$ and $$\lvert h \rvert$$ and goes to 0. That function is differentiable at 0 with the derivative 0. The only question is always whether the slopes of the secant lines settle.

The four kinds side by side, with what the difference quotients do near the place:

| picture | example at 0 | the quotients |
| --- | --- | --- |
| a corner | $$\lvert x \rvert$$ | two numbers: −1 from the left, 1 from the right |
| a vertical direction or a cusp | $$\sqrt[3]{x}$$ | no bound: they grow beyond every number |
| a jump | a function in pieces | no bound, on at least one side |
| a wobble | $$x \sin\tfrac{\pi}{x}$$ | no rest: they keep swinging between −1 and 1 |

How do you tell a true corner from a bend that is only tight? From far away you cannot. In the visual, the curve is $$\sqrt{x^2 + w^2}$$, moved down so that it fits. With w = 0 this is $$\lvert x \rvert$$, a true corner. With a small w it is a smooth curve that looks like a corner from a distance. The zoom decides.

{% include viz.html type="function-plot" family="bend" caption="Set w to 0 and zoom in: the corner stays a corner at every magnification, and the two slopes stay −1 and 1. Set w to 0.05 and zoom in again. The bend opens up, the chords to both sides become level, and at the bottom the curve has the derivative 0." %}

### Step 5: When all you have is a table or a graph

Often there is no formula. There is a logger, a meter, a column in a spreadsheet. Then the limit cannot be taken, because the step cannot be made smaller than the spacing of the readings. What can be had is an estimate, and there are three candidates.

An electric car is plugged into a fast charger with its battery at 20 per cent. The display shows:

| minutes | 0 | 5 | 10 | 15 | 20 |
| --- | --- | --- | --- | --- | --- |
| charge in per cent | 20.00 | 33.33 | 42.86 | 50.00 | 55.56 |

How fast is the battery filling at minute 10?

- **Forward:** from 10 to 15. $$\tfrac{50.00 - 42.86}{5} = 1.43$$ per cent a minute.
- **Backward:** from 5 to 10. $$\tfrac{42.86 - 33.33}{5} = 1.91$$.
- **Symmetric:** from 5 to 15, across the place. $$\tfrac{50.00 - 33.33}{10} = 1.67$$.

The forward and the backward quotient are the difference quotients for h = 5 and h = −5. They disagree by a third, because charging slows down: the stretch after minute 10 is flatter than the stretch before it. The symmetric quotient is their average, and it is the better estimate.

Here this can be verified. The display follows $$L(t) = 100 - \tfrac{2000}{t + 25}$$, and with the move for $$\tfrac1x$$ its derivative at 10 comes out as $$\tfrac{2000}{35^2} = 1.633$$. With one more digit the three estimates are 1.428, 1.906 and 1.667. The forward one is off by 0.205, the backward one by 0.273, and the symmetric one by 0.034.

{% include figure.html name="der-table" caption="The charge of the car at five readings, and three estimates of the slope at minute 10. The chord from 5 to 15 minutes runs almost parallel to the tangent line at 10. The chords to one side are visibly too steep and too flat." %}

The picture shows why. A chord across the place is tilted the way the curve is tilted in the middle of it. A chord to one side reports the tilt of a stretch that lies wholly on that side. Lesson 8.6 put it in orders: the error of a one-sided quotient shrinks like h, and that of the symmetric one like h². With readings every 2.5 minutes the forward estimate would be 1.52, still off by 0.11, about half as much as before. The symmetric one would be 1.641, off by 0.008, a quarter.

Three cautions belong to every such estimate.

**Rounded readings.** Suppose the display shows whole per cents only: 20, 33, 43, 50, 56. A difference of two readings can then be wrong by up to 1, and a quotient over 5 minutes by up to 0.2. With a reading every minute the quotient over one minute could be wrong by a whole per cent a minute, more than half of the rate itself. A smaller step makes the error of the method smaller and the damage of the reading error larger. Lesson 8.1 met this in its crash test and found the best step in between. The rule of thumb: the difference of the readings should be several times larger than their uncertainty.

**The newest reading.** At the last row of a table there is nothing to the right. Only the backward quotient exists, and it describes the last stretch and not the present moment. Every instrument that shows "the rate now" lives with that lag. Example 3 is about one.

**A graph.** To read a derivative off a printed curve, lay a ruler along the curve at the point so that it runs in the direction of the curve, and draw the tangent line. Then take two points on that line, far apart, and divide the rise by the run, each in the units of its axis. The two points must lie on the line and not on the curve. And the units must come from the axes, because the look of a slope depends on how the axes are stretched, as lesson 3.2 warned.

### Step 6: What the number does not tell you

A derivative at a place answers one question well. Here are the questions that it does not answer, each of which somebody has asked of it.

**It is local.** $$C_A'(200) = 40$$ describes the bill near 200. For a step of 100 megawatts the rule of Step 2 was already off by 600 dollars, and beyond 250 megawatts the formula itself changes. A tangent line is a forecast for the neighbourhood. How large the neighbourhood is depends on how fast the curve bends, and that is the subject of lesson 9.10.

**It is a rate, and no amount.** A station can have a low bill that climbs steeply, or a high bill that hardly moves. The derivative at a says nothing about the value at a, and the value says nothing about the derivative. Whoever watches only the level of a quantity can be surprised by its rate, and Example 3 shows how.

**It is not the average.** The average cost $$\tfrac{C(P)}{P}$$ is the slope of the line from the origin to the point. The derivative is the slope of the tangent line. For a quantity that is proportional to its input the two agree at every place. Otherwise they agree only by coincidence or by design, and problem 13 finds the one output of station A at which they do.

**Zero does not mean that nothing happens.** A derivative of 0 says that the tangent line is level. That can be the top of a hill, the bottom of a valley, or a momentary pause on the way up, as for x³ at 0. Lessons 9.10 and 9.11 tell these apart.

**It is an idealisation.** Nobody orders 0.0001 megawatts. For whole things such as loaves or cars the smallest step is 1, and "the cost of the next one" is the difference quotient with h = 1. For station A that is 40.06 against the derivative's 40. When the quantities are large, the two are so close that people use the derivative and speak of the next unit.

**It may not exist.** Then say so, and give what does exist: the two one-sided derivatives at a corner, or the statement that the graph is vertical there.

## Where the formula comes from

The definition is a choice and needs no proof. What needs reasons is everything that was claimed about it.

**Two forms, one limit.** Put x = a + h. Then x − a = h, the top f(a + h) − f(a) becomes f(x) − f(a), and h is not 0 exactly when x is not a. As h goes to 0, x goes to a, and the other way round. Lesson 8.3 called this renaming the variable. So

$$\lim_{h \to 0} \frac{f(a + h) - f(a)}{h} = \lim_{x \to a} \frac{f(x) - f(a)}{x - a}$$

and if one of the two limits exists, so does the other.

**The power with a whole exponent, twice.** Let n be a whole number, 1 or more. The binomial theorem of lesson 5.8 gives

$$\begin{aligned} &(a + h)^n = a^n + n\,a^{n-1}h \\[4pt] &\quad {} + h^2 \cdot (\text{a polynomial in } a \text{ and } h) \end{aligned}$$

Subtract $$a^n$$ and divide by h:

$$\begin{aligned} &\frac{(a + h)^n - a^n}{h} \\[4pt] &\quad = n\,a^{n-1} \\[4pt] &\quad {} + h \cdot (\text{a polynomial in } a \text{ and } h) \\[4pt] &\quad \longrightarrow n\,a^{n-1} \end{aligned}$$

Only the first two terms of the binomial theorem matter. All the others carry at least h², and one h survives the division.

The second form leads to the same place by a different road. Lesson 5.9 factored

$$\begin{aligned} &x^n - a^n = (x - a) \\[4pt] &\quad \cdot \left(x^{n-1} + x^{n-2}a + x^{n-3}a^2 + \dots + a^{n-1}\right) \end{aligned}$$

The bracket has n terms. Divide by x − a and let x go to a. Each of the n terms goes to $$a^{n-1}$$, and the sum goes to $$n\,a^{n-1}$$.

Lessons 5.8 and 5.9 both ended on this number and said that Stage 9 would name it. Its name is the derivative of $$x^n$$ at a.

**Differentiable means continuous.** Write Q(h) for the difference quotient of f at a. For h not 0,

$$f(a + h) - f(a) = h \cdot Q(h)$$

If f is differentiable at a, then Q(h) goes to the number $$f'(a)$$, and h goes to 0. By the product law of lesson 8.3 the right side goes to $$0 \cdot f'(a) = 0$$. So f(a + h) goes to f(a) as h goes to 0. That is the definition of continuity at a.

**The tangent line is the best line, and the only one of its kind.** Take any line through the point (a, f(a)), with some slope m. At the place a + h the line has the height f(a) + mh, and the curve has the height f(a + h). Call the gap between them the error of the line:

$$E_m(h) = f(a + h) - f(a) - m\,h$$

Divide by h:

$$\frac{E_m(h)}{h} = Q(h) - m$$

Now suppose that f is differentiable at a. If $$m = f'(a)$$, the right side goes to 0. The error of the tangent line does not only go to 0, which the error of every line through the point does. It goes to 0 even after it has been divided by h. In the sign of lesson 8.6: the error is o(h). For any other slope the right side goes to $$f'(a) - m$$, which is not 0, so the error of that line is of the order of h itself.

Among all the lines through the point, exactly one has an error that vanishes faster than the step. The argument also runs backwards: if some line with the slope m has an error that is o(h), then Q(h) − m goes to 0, so f is differentiable at a and $$f'(a) = m$$. "Differentiable at a" and "has a best line at a" are the same property.

This is what the microscope of Step 2 shows. Magnify by the factor $$\tfrac1h$$, so that a stretch of length h fills the screen. On the screen the gap between the curve and a line is $$\tfrac{E_m(h)}{h}$$. For the tangent line it goes to 0 as you zoom. For every other line it stays.

**The symmetric quotient.** Split it into the two one-sided quotients:

$$\begin{aligned} &\frac{f(a + h) - f(a - h)}{2h} \\[4pt] &\quad = \tfrac12\left(\tfrac{f(a + h) - f(a)}{h} + \tfrac{f(a - h) - f(a)}{-h}\right) \\[4pt] &\quad = \frac{Q(h) + Q(-h)}{2} \end{aligned}$$

It is the average of the forward and the backward quotient. If f is differentiable at a, both go to $$f'(a)$$, and so does their average. The symmetric quotient finds every derivative that exists.

It also finds numbers where no derivative exists. For $$\lvert x \rvert$$ at 0 it is $$\tfrac{\lvert h \rvert - \lvert -h \rvert}{2h} = 0$$ for every h. The average of −1 and 1 is 0, and 0 is the slope of nothing at that corner. A symmetric quotient that settles does not prove that there is a derivative.

**Rebuild, do not memorise.** Three lines carry the lesson. The difference quotient is the change of f divided by the step. Simplify it until the step has left the bottom, and then let the step go to 0. If the quotients settle on one number from both sides, that number is the derivative, the slope of the tangent line and the factor for small changes. If they settle on two numbers, grow beyond every bound or never rest, there is no derivative, and you say which of the three it is.

## Worked by hand

### Example 1: What speeding buys

**Asked.** A stretch of motorway is 90 kilometres long. At a steady speed of v kilometres an hour it takes $$T(v) = \tfrac{90}{v}$$ hours.

- (a) Find $$T'(90)$$ from the definition, and then $$T'(v)$$ for any speed.
- (b) Say in a sentence what $$T'(90)$$ means, in minutes or seconds.
- (c) A driver goes at 100 where she used to go at 90. Estimate the time that she saves with the derivative, and compare with the exact saving.
- (d) Another driver goes at 140 where he used to go at 130. Do the same for him.

**Plan.** The function is of the kind one over x, so the move is the common denominator. After that the work is reading: unit, sign, and the rule for small changes.

**Work.** (a) At v = 90 the value is T(90) = 1. So

$$\begin{aligned} T(90 + h) - T(90) &= \frac{90}{90 + h} - 1 \\[4pt] &= \frac{90 - (90 + h)}{90 + h} \\[4pt] &= \frac{-h}{90 + h} \end{aligned}$$

The top has the factor h. Divide by h and let h go to 0:

$$\frac{T(90 + h) - T(90)}{h} = \frac{-1}{90 + h} \longrightarrow -\frac{1}{90}$$

For a general speed the same steps give

$$\begin{aligned} &\frac{1}{h}\left(\frac{90}{v + h} - \frac{90}{v}\right) = \frac{1}{h} \cdot \frac{90v - 90\,(v + h)}{v\,(v + h)} \\[4pt] &\quad = \frac{-90}{v\,(v + h)} \\[4pt] &\quad \longrightarrow -\frac{90}{v^2} \end{aligned}$$

and with v = 90 this is $$-\tfrac{90}{8100} = -\tfrac{1}{90}$$ again.

(b) T is in hours and v in kilometres an hour, so $$T'(90) = -\tfrac{1}{90}$$ is in hours for each kilometre an hour. One ninetieth of an hour is $$\tfrac{60}{90} = 0.667$$ minutes, or 40 seconds. The sentence:

*At 90 kilometres an hour, each further kilometre an hour shortens the 90 kilometres by about 40 seconds.*

The minus sign is in the word "shortens".

(c) The step is h = 10. The rule for small changes gives a change of time of about $$-\tfrac{1}{90} \cdot 10 = -0.111$$ hours, which is 6.67 minutes saved. Exactly, the drive takes 60 minutes at 90 and $$\tfrac{90}{100} \cdot 60 = 54$$ minutes at 100. She saves 6.00 minutes. The estimate is 11 per cent too high.

(d) $$T'(130) = -\tfrac{90}{130^2} = -\tfrac{90}{16900} = -0.005325$$ hours for each kilometre an hour. That is 0.320 minutes, or 19.2 seconds. For ten more: about 3.20 minutes saved. Exactly: $$\tfrac{90}{130} - \tfrac{90}{140} = 0.69231 - 0.64286 = 0.04945$$ hours, which is 2.97 minutes.

{% include figure.html name="der-time" caption="The time for 90 kilometres against the speed, with the tangent lines at 90 and at 130 kilometres an hour. The line at 90 falls about twice as steeply as the line at 130. Both lines lie below the curve, so a forecast along either line promises a little more saving than the curve delivers." %}

**Close.** *Is the sign right?* Yes. More speed, less time, at every speed, and $$-\tfrac{90}{v^2}$$ is negative for every v.

*What does the size say?* The same ten kilometres an hour bring 6 minutes at 90 and 3 minutes at 130. The derivative says so before anybody drives: its size falls with the square of the speed, and $$\left(\tfrac{90}{130}\right)^2 = 0.48$$. The faster you already go, the less each further kilometre an hour buys, while fuel and risk go the other way.

*Why were both estimates too high?* The curve bends upwards, away from its tangent lines, so it lies above them. Along the line the time falls further than along the curve. For a small step the difference does not matter: from 90 to 91 the exact saving is $$1 - \tfrac{90}{91} = 0.010989$$ hours, which is 39.6 seconds, against the derivative's 40. For a step of ten it is the 11 per cent of (c). The derivative prices the next kilometre an hour and not the next ten.

**Answer:** (a) $$T'(90) = -\tfrac{1}{90}$$ and $$T'(v) = -\tfrac{90}{v^2}$$, in hours for each kilometre an hour. (b) At 90, each further kilometre an hour saves about 40 seconds. (c) Estimated 6.67 minutes, exactly 6.00. (d) At 130 each further kilometre an hour saves about 19 seconds; ten more save an estimated 3.20 minutes, exactly 2.97.

### Example 2: Your move. The speed in a skid mark

After a crash, the police measure the black marks on the road. A car whose wheels are locked loses its speed to friction, and the length of the mark tells how much speed there was to lose. On a level road, a car that skids to a stop over d metres was moving at

$$v(d) = \sqrt{2\,\mu\,g\,d}$$

metres a second when the wheels locked. Here g = 9.81 metres a second squared, and μ is the grip between tyre and road. For dry asphalt the experts take a value near 0.7. Then $$2\mu g = 13.734$$, and

$$v(d) = \sqrt{13.734\,d}$$

At one crash site the mark is 30.0 metres long. The officer's report gives the tape reading as good to half a metre either way. The speed limit on the road is 70 kilometres an hour.

**Asked.** (a) What speed does the mark stand for, in kilometres an hour? (b) Find $$v'(30)$$ from the definition. (c) Say what it means, in kilometres an hour for each metre. (d) Between which speeds does the estimate lie if the mark was anywhere from 29.5 to 30.5 metres? Does "faster than 70" survive the doubt about the tape? (e) What would the derivative be at a mark of 60 metres, and why is it smaller?

**Plan.** A square root: the move is the partner. Then the derivative is used as the factor that turns an error of the tape into an error of the speed.

Work each part before you open it.

<details class="check" markdown="1">
<summary>Parts (a) and (b): the speed and the derivative</summary>

(a) $$v(30) = \sqrt{13.734 \cdot 30} = \sqrt{412.02} = 20.298$$ metres a second. Times 3.6: 73.07 kilometres an hour.

(b) The difference quotient is

$$\frac{\sqrt{412.02 + 13.734h} - \sqrt{412.02}}{h}$$

Multiply top and bottom by the sum of the two roots. The top becomes the difference of the two squares, which is 13.734h:

$$\begin{aligned} &\frac{13.734\,h}{h\left(\sqrt{412.02 + 13.734h} + \sqrt{412.02}\right)} \\[4pt] &\quad = \frac{13.734}{\sqrt{412.02 + 13.734h} + 20.298} \end{aligned}$$

Now h has left the bottom as a lone factor, and the limit can be taken:

$$v'(30) = \frac{13.734}{2 \cdot 20.298} = 0.3383$$

in metres a second for each metre of mark.

</details>

<details class="check" markdown="1">
<summary>Parts (c) and (d): what a metre of tape is worth</summary>

(c) Times 3.6: 1.218 kilometres an hour for each metre. *At a skid length of 30 metres, each further metre of mark stands for about 1.2 kilometres an hour more speed.*

(d) Half a metre of mark is worth about $$1.218 \cdot 0.5 = 0.61$$ kilometres an hour. The estimate lies between 72.46 and 73.68. The exact values agree: $$v(29.5) = \sqrt{405.153} = 20.128$$ metres a second, which is 72.46 kilometres an hour, and $$v(30.5) = \sqrt{418.887} = 20.467$$, which is 73.68.

"Faster than 70" survives easily. The estimate is 3.07 above the limit, and a metre is worth 1.218, so the mark would have to be about $$\tfrac{3.07}{1.218} = 2.5$$ metres shorter than measured. That is five times the doubt about the tape.

</details>

<details class="check" markdown="1">
<summary>Part (e): a longer mark</summary>

(e) Nothing in (b) depended on the 30 except through the number 20.298, which is v(30). The same steps at any length give

$$v'(d) = \frac{13.734}{2\,v(d)}$$

At 60 metres, $$v(60) = \sqrt{824.04} = 28.706$$ metres a second, or 103.3 kilometres an hour, and $$v'(60) = \tfrac{13.734}{57.412} = 0.2392$$. Times 3.6: 0.861 kilometres an hour for each metre.

It is smaller because the speed is in the bottom. A fast car covers a metre of skid in less time, so the brakes take less speed out of it on that metre. Twice the length means a speed that is $$\sqrt2$$ times larger and a derivative that is $$\sqrt2$$ times smaller: 1.218 divided by 1.414 is 0.861.

</details>

**Close.** *Does the result make sense?* Check it through the time. With μ = 0.7 the car loses 0.7 · 9.81 = 6.867 metres a second in every second, so losing 20.298 takes 2.956 seconds. Its average speed on the way down to 0 is half of 20.298, which is 10.149, and 10.149 · 2.956 = 30.0 metres. ✓ The derivative is positive: a longer mark, more speed.

*What the derivative did here.* It turned a question about a doubtful measurement into one multiplication. The court does not need the formula. It needs to know how much the conclusion moves when the measurement moves, and that is $$v'(30)$$.

*What it did not do.* The doubt about the tape is the small doubt. The grip μ was taken as 0.7, and on a damp road it is lower. The speed depends on that input too, with a derivative of its own, and lesson 9.9 shows how to carry two doubts through one formula. And the formula gives the speed that the skid used up. A car that was stopped by a wall and not by friction was faster than its mark says.

**Answer:** (a) 73.1 kilometres an hour. (b) $$v'(30) = 0.3383$$ metres a second for each metre. (c) 1.218 kilometres an hour for each metre of mark. (d) Between 72.46 and 73.68, and "faster than 70" stands, since the mark would have to be 2.5 metres shorter. (e) 0.861 kilometres an hour for each metre, smaller by the factor $$\sqrt2$$.

### Example 3: Off the usual path. The arrow on a glucose monitor

People with diabetes can wear a sensor that measures their blood sugar every five minutes and sends it to a phone. On a walk, somebody looks at the phone and sees 119 milligrams per decilitre. The comfortable range runs from 70 to 180, and the alarm for a low value is set at 70. So 119 looks fine.

Next to the number the phone shows an arrow that points straight down. The guide of one widely used monitor explains its arrows by rates: steady for a change of less than 1 milligram per decilitre in a minute, slowly rising or falling for 1 to 2, rising or falling for 2 to 3, and rapidly rising or falling for more than 3.

The last six readings were:

| minutes ago | 25 | 20 | 15 | 10 | 5 | now |
| --- | --- | --- | --- | --- | --- | --- |
| reading | 160 | 158 | 152 | 143 | 132 | 119 |

Suppose that each reading can be off by up to 4 in either direction, which is not unusual for such a sensor.

**Asked.** How fast is the level falling now? How sure is that? And what does it mean for the next twenty minutes?

**The wrong turn.** There are two, and they lead in opposite directions.

The first is to read the level alone. 119 is a good value, so nothing needs to be done. That is the mistake of Step 6: a level says nothing about a rate.

The second is to compute the rate from the last two readings, $$\tfrac{119 - 132}{5} = -2.6$$, and to believe both digits. Each reading can be off by 4, so the difference 13 can be off by 8, and the quotient by 1.6. All that the last two readings prove is a rate between −1.0 and −4.2. That covers three of the arrows.

**Plan.** There is no formula, so there is no limit to take. And the place is the newest row of the table, so only backward quotients exist. Compute them over several windows, attach to each the doubt that comes from the readings, and then choose.

**Work.** Each window ends now and starts some minutes ago. The doubt of a quotient is 8 divided by the length of the window. The table gives the length of each window in minutes, its backward quotient, and the doubt of that quotient either way.

| minutes | quotient | doubt |
| --- | --- | --- |
| 5 | −2.60 | 1.60 |
| 10 | −2.40 | 0.80 |
| 15 | −2.20 | 0.53 |
| 20 | −1.95 | 0.40 |
| 25 | −1.64 | 0.32 |

The table shows a trade. A short window is about the present, but its doubt is large. A long window has a small doubt, but it is about the past: the 25-minute window starts at a time when the level was nearly steady, and it mixes that calm into its average.

The quotients also show a pattern of their own. From the longest window to the shortest they grow steadily in size: 1.64, 1.95, 2.20, 2.40, 2.60. The fall is speeding up. So the long windows are too mild, and the true rate now is probably nearer to the short ones.

A sensible choice is the 15-minute window: **about 2.2 milligrams per decilitre a minute, give or take 0.5.** That is the arrow "falling", 2 to 3 a minute, with "slowly falling" not quite ruled out. The phone's arrow agrees.

Now use the number as Step 2 taught, as a forecast along the tangent line. In twenty minutes the level will have changed by about $$-2.2 \cdot 20 = -44$$, to about 75. With the doubt of 0.5 either way, that is somewhere from 65 to 85. The alarm level of 70 is $$\tfrac{119 - 70}{2.2} = 22$$ minutes away, and with the doubt, between 18 and 29 minutes. Both figures assume that the rate stays as it is, and the doubt of 0.5 covers only the errors of the readings. The five drops so far were 2, 6, 9, 11 and 13. If they go on growing by 2 each time, the next three are 15, 17 and 19, and the level is at 68 after 15 minutes. So 22 minutes is the hopeful answer.

{% include figure.html name="der-glucose" caption="The six readings with their doubt of 4 either way, and three backward chords that end at the newest reading, over 5, 15 and 25 minutes. The short chord is the steepest and the least certain. The long chord is the surest, and half of what it describes is a calm that is over." %}

**Close.** The level alone said "fine". The level and the rate together say "at the alarm line in about twenty minutes, and getting there faster and faster". That is a different message, and it arrives twenty minutes before the alarm would. It is the reason why the makers of such monitors tell their users to read the number and the arrow together.

For the mathematics, three things are worth keeping. A derivative from measurements is an estimate with a doubt, and an honest answer states both. The step cannot be shrunk at will, because the doubt of the quotient is the doubt of the readings divided by the step. And at the newest reading there is only one side. The rate ten minutes ago can be had from both sides: the symmetric quotient there is $$\tfrac{132 - 152}{10} = -2.0$$. The past can be measured from both sides, and the present cannot.

*How to notice:* compute the quotient over two or three windows before you trust one. If they agree within their doubts, take the longest of them, because its doubt is the smallest. If they drift in one direction, as here, the rate itself is changing, and the shorter windows are nearer to the present.

**Answer:** The level is falling at about 2.2 milligrams per decilitre a minute, give or take 0.5. At that rate it reaches 70 in about 22 minutes, somewhere between 18 and 29. The fall is speeding up, so it may well be sooner.

## What people get wrong

- **Answering with the average.** "Station A makes power for 32.50, so 20 megawatts more cost 650." The average is the slope of the line from the origin, and the question was about the slope of the curve. *How to notice:* the question contains "next", "more", "extra" or "one further", and your answer was made by dividing a total by a total.

- **Putting h = 0 before the step has left the bottom.** The result is $$\tfrac00$$, or a "cancelled" 0 that makes any answer come out. *How to notice:* you never used the words "for h not 0". The h must be cancelled as a factor first, and only then may it go to 0.

- **Writing f(a + h) as f(a) + h, or (a + h)² as a² + h².** Then the difference quotient of x² becomes h, and its limit is 0 at every place. *How to notice:* a derivative that comes out as 0 or as 1 for a function that visibly bends. Put a number in: at a = 3 and h = 1, is your f(a + h) really f(4)?

- **Differentiating the number f(a).** "f(3) = 9 is a constant, and the derivative of a constant is 0, so $$f'(3) = 0$$." The derivative at 3 is about how f changes near 3, not about the one value 9. *How to notice:* your answer would be 0 at every place of every function.

- **Leaving out the place or the unit.** "The derivative is 40." Of what, where, and 40 what? *How to notice:* write the full sentence of Step 2. If one of its four parts is missing, the number cannot be used.

- **Taking the tangent line for a line that touches once.** A tangent line may cut the graph elsewhere, and at the point itself it may cross from one side to the other. *How to notice:* you are arguing from a picture of a circle. Use the limit of the slopes.

- **Reading the slope off the curve and not off the tangent line.** Two points of the curve give a secant line, and its slope is an average rate. *How to notice:* your two points are a few millimetres apart and both lie on the curve. Draw the line first, and take two points on it that are far apart.

- **Believing that a continuous function has a derivative.** $$\lvert x \rvert$$ is continuous at 0 and has none there. *How to notice:* the function has pieces, an absolute value or a root that reaches 0. Compute the two one-sided quotients at the joint.

- **Trusting a symmetric quotient at a corner.** It reports the average of the two slopes, which is the slope of nothing. *How to notice:* compare it with the forward and the backward quotient. If these two do not come together as the step shrinks, there is a corner between them.

- **Shrinking the step in a table as far as it goes.** With measured values, the smallest step gives the noisiest quotient. *How to notice:* the difference of the two readings is of the size of their uncertainty.

- **Forecasting far along the tangent line.** The derivative at 200 megawatts says little about 300. *How to notice:* compute the rate at both ends of your step. If the two differ a lot, the forecast is rough.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** For f(x) = 3x² − 5x:

- (a) Find $$f'(2)$$ from the definition.
- (b) Write the tangent line at 2. Use it to estimate f(2.1), and compare with the exact value.
- (c) At which place a is the tangent line level?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write f(2 + h) with care:

$$\begin{aligned} f(2 + h) &= 3\,(4 + 4h + h^2) - 5\,(2 + h) \\[4pt] &= 2 + 7h + 3h^2 \end{aligned}$$

and f(2) = 12 − 10 = 2. The difference is 7h + 3h², which has the factor h. So the difference quotient is 7 + 3h for h not 0, and its limit is 7.

(b) The tangent line goes through (2, 2) with the slope 7: y = 2 + 7(x − 2), which is y = 7x − 12. At x = 2.1 it gives 2.7. Exactly, f(2.1) = 3 · 4.41 − 10.5 = 2.73. The line is off by 0.03, which is the term 3h² for h = 0.1.

(c) Do (a) with a in place of 2:

$$\begin{aligned} f(a + h) - f(a) &= 3\,(2ah + h^2) - 5h \\[4pt] &= h\,(6a - 5 + 3h) \end{aligned}$$

The difference quotient is 6a − 5 + 3h, and the derivative at a is 6a − 5. It is 0 at $$a = \tfrac56$$. That is the lowest point of the parabola, where lesson 1.8 found it with $$-\tfrac{b}{2a}$$: here $$\tfrac{5}{6}$$.

**Check.** With h = 0.01: f(2.01) = 3 · 4.0401 − 10.05 = 2.0703, and $$\tfrac{2.0703 - 2}{0.01} = 7.03$$, which is 7 + 3h. ✓

**Answer:** (a) $$f'(2) = 7$$. (b) y = 7x − 12; the estimate is 2.70, the exact value 2.73. (c) At $$a = \tfrac56$$, the lowest point of the parabola.

</details>

**2.** Find each derivative from the definition, and name the move that gets the step out of the bottom.

- (a) $$g(x) = \tfrac6x$$ at 3
- (b) $$k(x) = \sqrt{2x + 1}$$ at 4
- (c) p(x) = x³ − x at 1
- (d) q(x) = 7 − 4x at any place a

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Common denominator. g(3) = 2, and

$$\begin{aligned} &\frac{1}{h}\left(\frac{6}{3 + h} - 2\right) = \frac{1}{h} \cdot \frac{6 - 2\,(3 + h)}{3 + h} \\[4pt] &\quad = \frac{-2}{3 + h} \\[4pt] &\quad \longrightarrow -\frac23 \end{aligned}$$

(b) The partner. k(4) = 3, and

$$\begin{aligned} &\frac{\sqrt{9 + 2h} - 3}{h} = \frac{(9 + 2h) - 9}{h\left(\sqrt{9 + 2h} + 3\right)} \\[4pt] &\quad = \frac{2}{\sqrt{9 + 2h} + 3} \\[4pt] &\quad \longrightarrow \frac26 = \frac13 \end{aligned}$$

(c) Factoring, in the second form. p(1) = 0, and x³ − x = x(x − 1)(x + 1). So

$$\frac{p(x) - p(1)}{x - 1} = \frac{x\,(x - 1)(x + 1)}{x - 1} = x\,(x + 1) \longrightarrow 2$$

(d) No move is needed. q(a + h) − q(a) = −4h, the quotient is −4 for every h, and so is its limit.

**Check.** With h = 0.01. (a) $$\tfrac{6}{3.01} = 1.99336$$, quotient −0.664. (b) $$\sqrt{9.02} = 3.003331$$, quotient 0.3331. (c) p(1.01) = 1.030301 − 1.01 = 0.020301, quotient 2.0301. Each is close to its limit. ✓

**Answer:** (a) $$-\tfrac23$$, by a common denominator. (b) $$\tfrac13$$, by the partner. (c) 2, by factoring. (d) −4 at every place: a line has its own slope.

</details>

**3.** Each line gives a derivative. Write it as a full sentence with its place, its quantity, its direction and its unit. Then answer the question.

- (a) W(t) is the weight of a baby in grams, t days after birth. W(30) = 4,300 and $$W'(30) = 28$$. About what will the baby weigh a week later? What does this say about its weight at six months?
- (b) C(q) is the cost in euros of roasting q kilograms of coffee in a day. $$C'(300) = 4.20$$. On a day with 300 kilograms planned, a café offers 6 euros a kilogram for 10 kilograms more. The roaster's average cost on that day is 7.50 a kilogram. Should she accept?
- (c) p(h) is the air pressure in hectopascals at the height h metres. p(2000) = 795 and $$p'(2000) = -0.10$$. A hiker climbs from 2,000 to 2,050 metres. What does her barometer show? With the same number she estimates the pressure at 5,000 metres as 495. The true value is about 540. What went wrong?
- (d) N(t) is the number of people inside a museum at the time t, in hours. $$N'(14.5) = 0$$. "So at half past two the museum was empty." Is that right?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *At 30 days, the baby's weight grows at a rate of 28 grams a day.* A week later: about 4300 + 28 · 7 = 4,496 grams. About six months it says nothing. The number describes the neighbourhood of day 30, and the growth of a baby slows down long before day 180.

(b) *At 300 kilograms a day, the cost grows at a rate of 4.20 euros for each further kilogram.* Ten kilograms more cost about 42 euros and bring 60. She should accept, and she gains about 18. The average of 7.50 contains the rent and the wages, which she pays whether she roasts those 10 kilograms or not. It answers a different question: what she must charge on the whole to stay in business.

(c) *At 2,000 metres, the pressure falls at a rate of 0.10 hectopascals for each metre of height.* Fifty metres up, the barometer shows about 795 − 5 = 790. For 5,000 metres she followed the tangent line for 3,000 metres: 795 − 0.10 · 3000 = 495. That is far outside the neighbourhood. The air gets thinner with height, each metre of it weighs less, and the pressure falls more and more slowly. The curve lies above its tangent line, and the forecast is too low by 45.

(d) No. A derivative of 0 says that the number of people did not change at that moment: as many came in as went out. It says nothing about how many were inside.

**Check.** (a) 28 · 7 = 196. (b) 10 · 4.20 = 42 and 10 · 6 = 60. (c) 0.10 · 50 = 5 and 0.10 · 3000 = 300.

**Answer:** (a) About 4,496 grams; nothing about six months. (b) Yes: about 42 euros of extra cost against 60. (c) About 790; she followed the tangent line 3,000 metres beyond its neighbourhood. (d) No: the count stood still for a moment, at whatever level it had.

</details>

**4.** A curling stone has been released and slides towards the place where it will come to rest. The figure shows its distance D from that place, in metres, against the time t in seconds, and the tangent line at t = 4.

{% include figure.html name="der-curling" caption="The distance of the stone from its resting place. The straight line is the tangent line at t = 4. It passes through the points (0, 28) and (14, 0)." %}

- (a) Read $$D'(4)$$ off the figure. Give its unit and say what it means.
- (b) A camera gave the positions D(2) = 24.2, D(4) = 20.0 and D(6) = 16.2. Compute the forward, the backward and the symmetric quotient at t = 4. Which one agrees with (a)?
- (c) A player takes the two points (2, 24.2) and (4, 20.0) of the curve and announces: "At t = 4 the slope is −2.1." What did she compute?
- (d) If the stone kept the rate of (a), when would it arrive? It really stops at t = 24. Why so much later?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take the two given points of the line. The rise is 0 − 28 = −28 metres over a run of 14 seconds: $$D'(4) = -2$$ metres a second. At t = 4 the stone closes on its resting place at 2 metres a second.

(b) Forward: $$\tfrac{16.2 - 20.0}{2} = -1.9$$. Backward: $$\tfrac{20.0 - 24.2}{2} = -2.1$$. Symmetric: $$\tfrac{16.2 - 24.2}{4} = -2.0$$. The symmetric quotient agrees with the tangent line.

(c) The backward quotient: the average speed over the two seconds before t = 4. The stone was faster then, so the number is too large in size. Two points of the curve give a secant line. The slope at 4 belongs to the tangent line.

(d) At 2 metres a second the remaining 20 metres would take 10 seconds, so the stone would arrive at t = 14. That is where the tangent line meets the axis. In fact the stone keeps losing speed, and the last metres take very long. The tangent line is a forecast for the next moments and not for the next twenty seconds.

**Check.** The curve of the figure is D(t) = 0.05(24 − t)². Its difference quotient at 4 is $$\tfrac{0.05\,(20 - h)^2 - 20}{h} = \tfrac{0.05\,(-40h + h^2)}{h} = -2 + 0.05h$$. That is −1.9 for h = 2 and −2.1 for h = −2, and its limit is −2. ✓

**Answer:** (a) −2 metres a second: the stone is closing at 2 metres a second. (b) −1.9, −2.1 and −2.0; the symmetric one agrees. (c) The backward quotient, an average speed over the two seconds before. (d) At t = 14; the stone keeps slowing, and the forecast along the tangent line holds only for a short while.

</details>

### In the wild

**5.** A joinery builds garden benches. A month in which it builds q benches costs

$$C(q) = 6000 + 120q - 0.04q^2$$

euros, for up to 1,000 benches. The last term is there because wood is cheaper in large lots. This month 500 benches are planned, and all of them are sold at 150 euros. Then a hotel asks for 20 more, at 95 euros each. The manager refuses: "A bench costs us 112. We never sell below cost."

- (a) Where does his 112 come from?
- (b) Find $$C'(500)$$ from the definition and say what it means.
- (c) What do the 20 benches really cost, and what does the order bring?
- (d) What is the lowest price at which the order still pays?
- (e) The manager's rule is not nonsense. For which question is 112 the right number?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) C(500) = 6000 + 60000 − 10000 = 56,000, and 56,000 divided by 500 is 112. It is the average cost of a bench.

(b) $$C(500 + h) - C(500) = 120h - 0.04\,(1000h + h^2) = 80h - 0.04h^2$$

The difference quotient is 80 − 0.04h, and $$C'(500) = 80$$. *At 500 benches a month, the cost grows at a rate of 80 euros for each further bench.*

(c) Exactly: C(520) − C(500) = 80 · 20 − 0.04 · 400 = 1,584 euros. The order brings 20 · 95 = 1,900. Accepting it leaves 316 euros more in the till than refusing it. The derivative alone gives nearly the same: about 80 · 20 = 1,600 of extra cost.

(d) 1,584 divided by 20 is 79.20 euros a bench. Any price above that makes the month better than it would be without the order.

(e) 112 answers: what must a bench bring on average so that the month covers all its costs? If every bench went out at 95, the joinery would take in 95 · 520 = 49,400 and spend 57,584. The fixed 6,000 and the dear first benches have to be paid by somebody. They are paid already, though, by the 500 benches at 150. The hotel's order was never going to carry them. For the decision about one more order, the number that counts is the cost that the order adds.

**Check.** One more bench: C(501) − C(500) = 80 − 0.04 = 79.96, close to 80. ✓

**Answer:** (a) The average cost, 56,000 divided by 500. (b) $$C'(500) = 80$$ euros a bench. (c) They cost 1,584 and bring 1,900: a gain of 316. (d) 79.20 euros. (e) For the price that all benches together must reach on average.

</details>

**6.** The heating wire of a toaster has a resistance of R = 52.9 ohms when it is hot. On 230 volts it turns

$$P(R) = \frac{230^2}{R} = \frac{52900}{R}$$

watts into heat, which is 1,000 watts for this wire.

- (a) Find $$P'(52.9)$$ from the definition and say what it means.
- (b) The wire is delivered with a resistance that may be off by 5 per cent either way. By about how many watts can two toasters differ from 1,000? Compare with the exact values at both ends.
- (c) The maker wants every toaster within 10 watts of 1,000. What tolerance must he ask of the wire, in ohms and in per cent?
- (d) In (b) and (c), compare the per cent of the wire with the per cent of the power. What do you notice, and why is it so?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With the common denominator:

$$\frac{1}{h}\left(\frac{52900}{R + h} - \frac{52900}{R}\right) = \frac{-52900}{R\,(R + h)} \longrightarrow -\frac{52900}{R^2}$$

At R = 52.9 that is $$-\tfrac{52900}{2798.41} = -18.90$$. *At 52.9 ohms, the power falls at a rate of 18.9 watts for each further ohm.*

(b) Five per cent of 52.9 is 2.645 ohms. The power moves by about 18.90 · 2.645 = 50 watts, the other way: a wire with more resistance heats less. Exactly: $$\tfrac{52900}{55.545} = 952.4$$ and $$\tfrac{52900}{50.255} = 1052.6$$. That is 47.6 below and 52.6 above. The tangent line says 50 on both sides. The curve bends, so the true changes are not equal, but 50 is a fair figure for both.

(c) An error of 10 watts belongs to an error of about $$\tfrac{10}{18.90} = 0.53$$ ohms. That is 1.0 per cent of 52.9.

(d) Five per cent of resistance made 5 per cent of power, and 1 per cent made 1 per cent, each in the opposite direction. The reason is in the formula of (a). The change of P for a small change h of R is about $$-\tfrac{52900}{R^2}\,h$$. Divide by P itself, which is $$\tfrac{52900}{R}$$: the relative change of P is about $$-\tfrac{h}{R}$$, the relative change of R with a minus sign. A quantity that goes like one over its input passes on small per cents unchanged and reversed.

**Check.** One ohm more: $$\tfrac{52900}{53.9} = 981.45$$, a fall of 18.55 against the derivative's 18.90. ✓ And 52.9² = 2798.41.

**Answer:** (a) $$P'(52.9) = -18.90$$ watts for each ohm. (b) About 50 watts either way; exactly 47.6 below and 52.6 above. (c) About 0.53 ohms, which is 1 per cent. (d) The per cents are equal and opposite, because P goes like one over R.

</details>

**7.** A farm waters a round field with a pipe on wheels that turns about the centre. With a pipe of r metres the watered area is A(r) = πr² square metres.

- (a) Find $$A'(r)$$ from the definition.
- (b) The pipe is 400 metres long. About how much land does one further metre of pipe water? Compare with the exact gain, and with the area that the first 28 metres of the pipe water.
- (c) The derivative of the area turned out to be a length that you know. Which one, and why is that no accident?
- (d) A square plot has the side s and the area s². Its derivative is 2s, which is only half of the boundary. Why half? And for which measure of the square's size is the derivative of the area the whole boundary?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\frac{\pi (r + h)^2 - \pi r^2}{h} = \frac{\pi\,(2rh + h^2)}{h} = \pi\,(2r + h) \longrightarrow 2\pi r$$

(b) $$A'(400) = 2\pi \cdot 400 = 2513$$ square metres for each metre: about a quarter of a hectare. Exactly, the 401st metre adds π(401² − 400²) = π · 801 = 2,516 square metres. The first 28 metres of the pipe water π · 28² = 2,463 square metres. The last metre of the pipe waters as much land as the first 28 metres together.

(c) 2πr is the circumference of the circle. When the radius grows by h, the field gains a ring. The ring is about as long as the circumference and h wide, so it has the area 2πr · h, apart from a sliver that is of the order h². Divided by h, the ring gives the circumference. The derivative of the area by the radius is the boundary along which the area grows.

(d) When the side s grows by h while one corner of the square stays where it is, the square gains strips on two of its four sides only. That is the picture of Step 3: two strips of length s. Measure the square from its centre instead, by the distance r from the centre to each side. Then s = 2r and the area is 4r². Its difference quotient is $$\tfrac{4\,(2rh + h^2)}{h}$$, with the limit 8r. That is 4s, the whole boundary. Now the square grows on all four sides at once, by h on each.

**Check.** (b) 401² − 400² = (401 − 400)(401 + 400) = 801, and π · 801 = 2516.4. The radius whose circle has that area is $$\sqrt{801} = 28.3$$ metres. ✓

**Answer:** (a) $$A'(r) = 2\pi r$$. (b) About 2,513 square metres, exactly 2,516, as much as the first 28 metres water together. (c) The circumference: the field grows by a ring along its boundary. (d) A square measured by its side grows on two sides only. Measured from its centre to a side, the derivative of 4r² is 8r, the whole boundary.

</details>

**8.** The rear wheel of a small car hangs on a spring that pushes back with 20 newtons for each millimetre by which it is pressed together. After 60 millimetres of travel the axle meets a rubber stop, and from there on the stop adds 50 newtons for each further millimetre. So the force at the travel x is

$$\begin{aligned} &F(x) = 20x \text{ for } x \le 60, \\[4pt] &F(x) = 1200 + 70\,(x - 60) \text{ for } x > 60 \end{aligned}$$

Engineers call the derivative of this force the stiffness of the suspension.

- (a) Is F continuous at 60?
- (b) What is the stiffness at 40 millimetres, at 70, and at exactly 60?
- (c) The loaded car rests at exactly 60 millimetres. A bump presses the wheel 5 millimetres further in. A dip lets it out by 5 millimetres. By how much does the force change in each case?
- (d) Somebody divides F(70) by 70 and calls the result "the stiffness at 70". What is that number, and what is it not?
- (e) A test rig shakes the wheel by 1 millimetre either way around 60 and reports a stiffness of 45. Then it shakes by 0.1 millimetres and reports 45 again. What has it measured?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes. From the left the limit is 20 · 60 = 1,200, from the right it is 1200 + 0 = 1,200, and the value is 1,200. The force has no jump.

(b) Each piece is a line, and a line has its slope as derivative. At 40 the stiffness is 20 newtons a millimetre, at 70 it is 70. At 60 the left-hand derivative is 20 and the right-hand derivative is 70. They differ, so F has no derivative at 60: the graph has a corner.

(c) The bump goes to the right of 60, where the slope is 70: the force rises by 350 newtons. The dip goes to the left, where the slope is 20: the force falls by 100 newtons. The side is chosen by the direction of the move.

(d) $$\tfrac{F(70)}{70} = \tfrac{1900}{70} = 27.1$$. It is the average stiffness over the whole travel from 0 to 70, the slope of the line from the origin. It is not what the wheel feels at 70. There, one further millimetre costs 70 newtons.

(e) The symmetric quotient: $$\tfrac{F(61) - F(59)}{2} = \tfrac{1270 - 1180}{2} = 45$$, and with 0.1 millimetres the same. It is the average of 20 and 70. It does not come closer to either as the stroke shrinks, and that is the mark of a corner. The rig has measured a true average over a stroke that crosses the corner. No movement that starts from 60 is met by 45 newtons a millimetre: it is 70 on the way in and 20 on the way out.

**Check.** F(65) = 1200 + 350 = 1,550 and F(55) = 1,100: changes of 350 and of −100 from 1,200. ✓

**Answer:** (a) Yes. (b) 20 and 70 newtons a millimetre; at 60 there is no derivative, only 20 from the left and 70 from the right. (c) Up by 350 newtons, down by 100. (d) 27.1, the average over the whole travel, and not the stiffness at 70. (e) The average of the two one-sided slopes, which is the slope of nothing at the corner.

</details>

**9.** Find the mistake. A student differentiates $$f(x) = \tfrac{1}{x^2}$$ at a = 1:

> $$\begin{aligned} &\frac{f(1 + h) - f(1)}{h} = \frac{1}{h}\left(\frac{1}{(1 + h)^2} - 1\right) \\[4pt] &\quad = \frac{1 - (1 + h)^2}{h} \\[4pt] &\quad = \frac{-2h - h^2}{h} = -2 - h \longrightarrow -2 \end{aligned}$$

A calculator confirms the result: with h = 0.01 the quotient is −1.970. The student uses the same method at a = 2 and gets −4. This time the calculator says −0.248.

- (a) Which step is wrong?
- (b) Why did the answer at a = 1 come out right all the same?
- (c) Do the derivative at a = 2 correctly.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The second equals sign. Bringing the two terms to the common denominator (1 + h)² gives

$$\frac{1}{(1 + h)^2} - 1 = \frac{1 - (1 + h)^2}{(1 + h)^2}$$

The student wrote the new top and dropped the bottom.

(b) With the bottom in place, the quotient is

$$\frac{-2 - h}{(1 + h)^2}$$

and as h goes to 0 the forgotten factor (1 + h)² goes to 1. Dividing by something that goes to 1 does not change a limit. The limit −2 is right, and the line before it is wrong for every h that is not 0: at h = 0.01 the student's formula gives −2.01, and the true quotient is −1.970.

(c) At a = 2, with the denominator 4(2 + h)²:

$$\begin{aligned} &\frac{1}{h}\left(\frac{1}{(2 + h)^2} - \frac14\right) = \frac{1}{h} \cdot \frac{4 - (2 + h)^2}{4\,(2 + h)^2} \\[4pt] &\quad = \frac{-4 - h}{4\,(2 + h)^2} \\[4pt] &\quad \longrightarrow \frac{-4}{16} = -\frac14 \end{aligned}$$

The student's method drops a bottom that goes to 16 this time, and the answer is 16 times too large.

A right answer does not show that the method was right. Test a method at a second place before you rely on it, and compare with a number from the calculator there.

**Check.** $$\tfrac{1}{2.01^2} = 0.247519$$, and $$\tfrac{0.247519 - 0.25}{0.01} = -0.248$$, close to $$-\tfrac14$$. ✓ The pattern of Step 3 agrees: for $$x^{-2}$$ it predicts $$-2\,a^{-3}$$, which is −2 at 1 and $$-\tfrac14$$ at 2.

**Answer:** (a) The common denominator (1 + h)² was dropped. (b) The dropped factor goes to 1 at a = 1, so the limit survived by luck. (c) $$f'(2) = -\tfrac14$$.

</details>

**10.** A country road bends. On the map, with 100 metres as the unit, it follows the curve y = x². A car that loses its grip on ice does not follow the bend. It slides straight on, along the tangent line at the point where the grip was lost.

- (a) Write the tangent line at the point of the road with x = a.
- (b) A tree stands at (2, 3). At which points of the road must a car lose its grip to hit it? Which of them is the dangerous one for a car that drives in the direction of growing x?
- (c) A second tree stands at (1, 2). Show that no sliding car can hit it.
- (d) Show that a tangent line of this road never enters the region above the curve. On which side of a bend do the crash barriers belong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By Step 3 the derivative of x² at a is 2a. The tangent line goes through (a, a²) with that slope:

$$y = a^2 + 2a\,(x - a) = 2a\,x - a^2$$

(b) The line must pass through (2, 3): 3 = 4a − a², so a² − 4a + 3 = 0, and (a − 1)(a − 3) = 0. There are two points: (1, 1) and (3, 9). A car that drives towards growing x and loses its grip at (1, 1) slides on to the right and reaches the tree at x = 2. At (3, 9) the same car is already past x = 2 and slides away from the tree. For it, the dangerous point is (1, 1). For a car that comes the other way it is (3, 9).

(c) The line would have to pass through (1, 2): 2 = 2a − a², so a² − 2a + 2 = 0. The discriminant is 4 − 8 = −4. There is no such a. No tangent line of the road passes through this tree.

(d) Compare the road with its tangent line at a, at any x:

$$x^2 - (2a\,x - a^2) = (x - a)^2 \ge 0$$

The road is never below its tangent line, and it meets the line only at x = a. So the line stays on or below the curve, and it never enters the region above. The second tree stands there: at x = 1 the road is at y = 1, and the tree at y = 2. The region above the curve is the inside of the bend. Sliding cars leave a bend towards the outside, and that is where the barriers belong.

{% include figure.html name="der-tree" caption="The road and the two trees. Two tangent lines of the road pass through the tree outside the bend. They touch the road at x = 1 and at x = 3. No tangent line reaches the tree inside the bend." %}

**Check.** (b) The line at a = 1 is y = 2x − 1, and at x = 2 it has y = 3. ✓ The line at a = 3 is y = 6x − 9, and at x = 2 it has y = 3. ✓

**Answer:** (a) y = 2ax − a². (b) At (1, 1) and at (3, 9); for a car driving towards growing x the dangerous point is (1, 1). (c) a² − 2a + 2 = 0 has no solution. (d) The road minus its tangent line is (x − a)², which is never negative. The barriers belong on the outside of the bend.

</details>

### Stretch

**11.** Let $$g(x) = x^2 \sin\tfrac{\pi}{x}$$ for x not 0, and g(0) = 0.

- (a) Show that $$g'(0) = 0$$.
- (b) So the tangent line at 0 is the x-axis. How many times does the graph of g cross it between 0 and 0.01?
- (c) Let $$f(x) = x \sin\tfrac{\pi}{x}$$ with f(0) = 0. Give one sequence of steps along which its difference quotient at 0 is always 0, and one along which it is always 1.
- (d) Step 2 said that a differentiable function looks like its tangent line under the microscope. The graph of g wobbles across its tangent line again and again, however far you zoom in. Is that a contradiction?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The difference quotient at 0 is

$$\frac{h^2 \sin\frac{\pi}{h} - 0}{h} = h\,\sin\frac{\pi}{h}$$

The sine lies between −1 and 1, so the quotient lies between $$-\lvert h \rvert$$ and $$\lvert h \rvert$$. Both walls go to 0, and by the squeeze of lesson 8.3 so does the quotient.

(b) g is 0 wherever the sine is 0: at $$\tfrac{\pi}{x} = k\pi$$, which is $$x = \tfrac1k$$ for every whole number k. Between 0 and 0.01 lie all the places $$\tfrac1k$$ with k above 100. There are infinitely many, and the sine changes its sign at each. The graph crosses its own tangent line infinitely often in every neighbourhood of the point.

(c) The quotient of f at 0 is $$\sin\tfrac{\pi}{h}$$. For $$h = \tfrac1k$$ it is sin kπ = 0. For $$h = \tfrac{2}{4k + 1}$$ it is $$\sin\left(2k\pi + \tfrac{\pi}{2}\right) = 1$$. Both sequences of steps go to 0. Two sequences with different limits: f has no derivative at 0.

(d) No. "Looks like the tangent line" means that the gap between curve and line, measured on the screen, goes to 0 as you zoom. At a zoom that makes the stretch of length h fill the screen, the gap is $$\tfrac{g(h)}{h} = h \sin\tfrac{\pi}{h}$$, which is at most $$\lvert h \rvert$$. The wobbles are still there at every zoom, but their height on the screen shrinks to nothing. For f the height of the wobbles on the screen is $$\sin\tfrac{\pi}{h}$$, which stays as large as 1, and f does not flatten.

**Check.** (a) At h = 0.013 the quotient is $$0.013 \cdot \sin\tfrac{\pi}{0.013}$$, and whatever the sine is, that lies between −0.013 and 0.013. (c) For k = 1: $$h = \tfrac25$$, and $$\sin\tfrac{5\pi}{2} = 1$$. ✓

**Answer:** (a) The quotient $$h \sin\tfrac{\pi}{h}$$ is trapped between $$-\lvert h \rvert$$ and $$\lvert h \rvert$$. (b) Infinitely often, at every $$x = \tfrac1k$$ with k above 100. (c) $$h = \tfrac1k$$ gives 0, and $$h = \tfrac{2}{4k + 1}$$ gives 1. (d) No: the wobbles shrink faster than the window.

</details>

**12.** The symmetric quotient, at its best and at its worst.

- (a) Show that for a quadratic f(x) = px² + qx + r the symmetric quotient at a equals $$f'(a)$$ for every step h, large or small.
- (b) A steel ball is dropped and has fallen s(t) = 4.9t² metres after t seconds. Two light gates catch it at t = 1.0 and at t = 1.4. Compute its average speed between the gates. At which single moment did it have exactly that speed?
- (c) Work out the forward and the symmetric quotient of x³ at a, and their errors. Put in a = 2 and h = 0.1.
- (d) For $$\lvert x \rvert$$ at 0 the symmetric quotient is 0 for every h. Why does that not contradict (a)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The constant r drops out of the difference. From the term qx there remains q(a + h) − q(a − h) = 2qh. From the square, p(a + h)² − p(a − h)² = 4pah. So

$$\frac{f(a + h) - f(a - h)}{2h} = \frac{4pah + 2qh}{2h} = 2pa + q$$

with no h left. And $$f'(a) = 2pa + q$$ by Step 3, term by term. The two agree for every h. In the forward quotient the square leaves a term ph. Here the two h² cancel each other.

(b) s(1.0) = 4.9 and s(1.4) = 4.9 · 1.96 = 9.604. The average speed is $$\tfrac{9.604 - 4.9}{0.4} = 11.76$$ metres a second. By (a), that is the derivative at the middle of the interval, t = 1.2: the derivative of 4.9t² at t is 9.8t, and 9.8 · 1.2 = 11.76. For every motion with steady acceleration, the average speed over a stretch of time is the speed at the middle moment of that stretch. Two gates measure the speed at a moment exactly, and the moment is half-way between them in time.

(c) Forward: $$\tfrac{(a + h)^3 - a^3}{h} = 3a^2 + 3ah + h^2$$, with the error 3ah + h². Symmetric:

$$\frac{(a + h)^3 - (a - h)^3}{2h} = \frac{6a^2h + 2h^3}{2h} = 3a^2 + h^2$$

with the error h². For a = 2 and h = 0.1 the derivative is 12, the forward quotient is 12.61 and the symmetric one 12.01.

(d) $$\lvert x \rvert$$ is not a quadratic, and it has no derivative at 0 for the quotient to equal. Part (a) says that the symmetric quotient is exact where the function is a parabola across the whole stretch from a − h to a + h. At a corner the function is one line on the left and another on the right, and the symmetric quotient reports the average of their slopes.

**Check.** (a) With f(x) = x², a = 3 and the large step h = 2: $$\tfrac{25 - 1}{4} = 6 = 2 \cdot 3$$. ✓ (c) 2.1³ = 9.261 and 1.9³ = 6.859: $$\tfrac{9.261 - 8}{0.1} = 12.61$$ and $$\tfrac{9.261 - 6.859}{0.2} = 12.01$$. ✓

**Answer:** (a) The quotient is 2pa + q for every h. (b) 11.76 metres a second, the speed at t = 1.2 exactly. (c) Forward 3a² + 3ah + h², symmetric 3a² + h²; at a = 2 and h = 0.1 they are 12.61 and 12.01 against 12. (d) $$\lvert x \rvert$$ is no parabola across 0, and there is no derivative there to be found.

</details>

**13.** Where the average and the next megawatt cost the same. Station A of the opening has the bill C(P) = 900 + 16P + 0.06P². Its average cost is $$A(P) = \tfrac{C(P)}{P}$$, and its incremental cost is $$C'(P) = 16 + 0.12P$$.

- (a) Compute both at 100, 150 and 200 megawatts.
- (b) Find the output at which the average cost is lowest. The inequality of lesson 5.10 for a sum of two positive numbers with a constant product does it. What is the incremental cost there?
- (c) Show that the average cost falls with growing output exactly as long as the incremental cost is below it.
- (d) In the figure of the opening, the average cost was the slope of the line from the origin. What is special about that line at the output of (b)?
- (e) Explain (c) without a formula, to somebody who knows what happens to the average mark of a class when a new pupil joins.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$A(P) = \tfrac{900}{P} + 16 + 0.06P$$.

| P | 100 | 150 | 200 |
| --- | --- | --- | --- |
| average cost | 31.0 | 31.0 | 32.5 |
| incremental cost | 28.0 | 34.0 | 40.0 |

At 100 the next megawatt is cheaper than the average. At 150 and 200 it is dearer.

(b) The parts $$\tfrac{900}{P}$$ and 0.06P have the product 54, whatever P is. Lesson 5.10: the sum of two positive numbers with a fixed product is smallest when they are equal, and then it is twice the root of the product. So $$\tfrac{900}{P} = 0.06P$$, which gives P² = 15,000 and P = 122.47 megawatts. The lowest average cost is $$16 + 2\sqrt{54} = 30.70$$ dollars a megawatt-hour. The incremental cost there is 16 + 0.12 · 122.47 = 30.70. They are equal.

(c) Subtract: $$C'(P) - A(P) = 0.06P - \tfrac{900}{P}$$. This is negative exactly when 0.06P² is less than 900, which is for P below 122.47. For the average, take two outputs with P₁ below P₂:

$$\begin{aligned} A(P_1) - A(P_2) &= \left(\frac{900}{P_1} - \frac{900}{P_2}\right) - 0.06\,(P_2 - P_1) \\[4pt] &= (P_2 - P_1)\left(\frac{900}{P_1 P_2} - 0.06\right) \end{aligned}$$

If both outputs are below 122.47, their product is below 15,000, the bracket is positive, and A(P₁) is larger than A(P₂): the average falls. If both are above, the bracket is negative and the average rises. So the average falls up to 122.47 megawatts and rises after it, and that is the output at which the incremental cost passes it.

(d) At that output the line from the origin has the same slope as the tangent line and goes through the same point. So it is the tangent line. Among all the lines from the origin to points of the curve it is the lowest, and it touches the curve where every other such line cuts it.

{% include figure.html name="der-ray" caption="Lines from the origin to the bill of station A. Their slopes are the average costs. The lowest of them touches the curve, at 122.5 megawatts, and there the average cost and the cost of the next megawatt are the same number." %}

(e) A class has an average mark. A new pupil whose mark is below the average pulls the average down, and one whose mark is above it pulls it up. The next megawatt is the new pupil. As long as it costs less than the average of those before it, the average falls. When it costs more, the average rises. The average is lowest where the newcomer costs exactly the average.

**Check.** (a) $$\tfrac{900}{100} + 16 + 6 = 31$$, $$\tfrac{900}{150} + 16 + 9 = 31$$ and $$\tfrac{900}{200} + 16 + 12 = 32.5$$. (b) $$\sqrt{15000} = 122.47$$, $$\sqrt{54} = 7.348$$, and $$\tfrac{900}{122.47} = 7.349$$ against 0.06 · 122.47 = 7.348. ✓

**Answer:** (a) Average 31.0, 31.0, 32.5 and incremental 28.0, 34.0, 40.0. (b) At 122.47 megawatts the average is lowest, 30.70, and the incremental cost is 30.70 too. (c) $$C' - A = 0.06P - \tfrac{900}{P}$$ is negative exactly below 122.47, and there the average falls. (d) It is the tangent line: the lowest line from the origin touches the curve. (e) A newcomer below the average pulls the average down.

</details>

## In a paper

Atılım Güneş Baydin, Barak Pearlmutter, Alexey Radul and Jeffrey Siskind, "Automatic Differentiation in Machine Learning: a Survey", Journal of Machine Learning Research 18, 2018. The quotations follow the fourth version of the preprint, of February 2018.

A neural network learns by changing its settings a little, again and again, each time in the direction that makes its error smaller. For that it needs the derivative of the error by every setting, and there can be millions of them. The survey is about the ways in which a computer can get a derivative. One of the ways is the definition of this lesson, used as a recipe:

> Numerical differentiation is the finite difference approximation of derivatives using values of the original function evaluated at some sample points […]. In its simplest form, it is based on the limit definition of a derivative.

The paper's example is a function that you have met. Start with x and apply three times the rule that Paper Lab 5 took from Robert May's paper, with the rate 4: v → 4v(1 − v). The result is a polynomial of degree 8, $$f(x) = 64x\,(1 - x)(1 - 2x)^2(1 - 8x + 8x^2)^2$$. In the paper's Figure 2 the numerical recipe for its derivative is two lines of a program:

```text
h = 0.000001
return (f(x + h) - f(x)) / h
```

That is a difference quotient with a small step and no limit. The authors do not think much of it. A footnote says:

> Using the limit definition of the derivative for finite difference approximation commits both cardinal sins of numerical analysis: "thou shalt not add small numbers to big numbers", and "thou shalt not subtract numbers which are approximately equal".

Both sins are in the quotient: x + h adds a small number to a larger one, and f(x + h) − f(x) subtracts two numbers that are nearly equal. Here is what they cost, at the place x = 0.2 that the paper uses for its Figure 3.

**The value.** Three rounds of the rule: 0.2 → 0.64 → 0.9216 → 0.28901376. So f(0.2) = 0.28901376.

**The exact derivative.** The paper's Figure 2 prints the derivative as a formula with four products. At x = 0.2 the brackets are 1 − x = 0.8, 1 − 2x = 0.6, 1 − 8x + 8x² = −0.28 and −8 + 16x = −4.8, and the four products come to 9.9090432, 1.4450688, −0.3612672 and −1.9267584. Their sum is 9.0660864. The figure also prints a program of three lines that carries the derivative along with the value, by the rule (v, dv) → (4v(1 − v), 4dv − 8v·dv). From (0.2, 1) it gives (0.64, 2.4), then (0.9216, −2.688), then (0.28901376, 9.0660864). The two agree. Why that second rule is right is the subject of lesson 9.5. Here it is enough that $$f'(0.2) = 9.0660864$$.

**The error of the step that is too large.** By hand, three rounds from 0.21 give f(0.21) = 0.38239212, and three rounds from 0.201 give f(0.201) = 0.29811289.

| step h | difference quotient | error |
| --- | --- | --- |
| 0.01 | $$\tfrac{0.38239212 - 0.28901376}{0.01} = 9.337836$$ | 0.2717 |
| 0.001 | $$\tfrac{0.29811289 - 0.28901376}{0.001} = 9.09913$$ | 0.0330 |

A step ten times smaller, an error about ten times smaller. The paper calls this the truncation error and says in another footnote that it is "proportional to a power of h". For the forward quotient the power is the first.

The paper's remedy is the symmetric quotient of Step 5, which it calls the center difference and for which it writes an error of O(h²). With f(0.19) = 0.20238468 and f(0.199) = 0.27998203:

| step h | symmetric quotient | error |
| --- | --- | --- |
| 0.01 | $$\tfrac{0.38239212 - 0.20238468}{0.02} = 9.000372$$ | −0.0657 |
| 0.001 | $$\tfrac{0.29811289 - 0.27998203}{0.002} = 9.06543$$ | −0.00066 |

A step ten times smaller, an error a hundred times smaller. That is the second power, as the paper says and as problem 12 found for the cube.

**The error of the step that is too small.** So why not take h = 0.0000000000000001 and be done? Figure 3 of the paper answers with a plot of the error against the step, both on log scales. From the right, the error of the forward quotient falls in a straight line as the step shrinks, down to a step of about a hundred-millionth. There it turns and climbs again, in a ragged line, all the way up. The paper labels the two sides "Truncation error dominant" and "Round-off error dominant".

The climb is the two sins. A computer keeps about 16 digits. The values f(x + h) and f(x) are right to about 16 digits each, but for a tiny h they agree in most of those digits, and the subtraction leaves only the few digits in which they differ. Dividing by h then blows up whatever error is in those. At h = 10⁻¹⁷ the end is reached: the machine cannot tell 0.2 + h from 0.2, the top of the quotient is exactly 0, and the "derivative" comes out as 0. The error is then 9.07, the whole derivative. That is the upper left corner of the paper's plot.

The program in the next section reproduces the plot as a table. In that table the best that the forward quotient does is an error of about 3 · 10⁻⁷, at a step near 10⁻⁸, and the symmetric quotient reaches about 7 · 10⁻¹⁰ near 10⁻⁶. The step h = 0.000001 of the paper's two-line program gives 9.066120 with the forward quotient. It is right to five digits, and with 16 digits to work with, the method cannot do much better than seven.

{% include figure.html name="der-vee" caption="The error of the forward and of the symmetric quotient for the paper's function at 0.2, against the step, both axes logarithmic. On the right each error falls as the step shrinks, the symmetric one twice as steeply. On the left both rise again, because the machine subtracts numbers that agree in almost all their digits." %}

**The main obstacle.** For a neural network the paper names a different one, and calls it the main one: the number of runs. A difference quotient varies one setting at a time, and each needs one more run of the whole function. With a million settings that is a million runs for one small step of learning. The errors measured above, the authors say, would be tolerated there.

**What to take from it.** The definition says what a derivative is. As a recipe for a machine it is the weakest of the methods in the survey, and a smaller step does not cure it. What people and programs use instead are rules: the derivative of a sum, of a product, of a chain. The next lessons build them, and the three-line program above is those rules, applied to a program line by line.

## In code

Optional. Nothing later depends on it.

The program computes the forward and the symmetric quotient of the paper's function at 0.2 for steps from a tenth down to 10⁻¹⁷, and prints how far each is from the exact derivative.

```python
"""Difference quotients on a machine: steps that are too large or too small."""


def f(x):
    """Three rounds of the rule v -> 4v(1 - v)."""
    v = x
    for _ in range(3):
        v = 4 * v * (1 - v)
    return v


def exact(x):
    """The derivative of f, carried along with the value (lesson 9.5)."""
    v, dv = x, 1.0
    for _ in range(3):
        v, dv = 4 * v * (1 - v), 4 * dv - 8 * v * dv
    return dv


def forward(g, a, h):
    """The difference quotient of g at a with the step h."""
    return (g(a + h) - g(a)) / h


def symmetric(g, a, h):
    """The quotient across a, from a - h to a + h."""
    return (g(a + h) - g(a - h)) / (2 * h)


if __name__ == "__main__":
    a = 0.2
    true = exact(a)
    print(f"f({a}) = {f(a):.8f}, exact derivative {true:.7f}")
    print("  step    forward      error    symmetric    error")
    for k in range(1, 18):
        h = 10.0 ** -k
        fw, sy = forward(f, a, h), symmetric(f, a, h)
        print(f"  1e-{k:02d} {fw:11.7f} {abs(fw - true):9.1e}"
              f" {sy:11.7f} {abs(sy - true):9.1e}")
```

```text
f(0.2) = 0.28901376, exact derivative 9.0660864
  step    forward      error    symmetric    error
  1e-01   7.0533120   2.0e+00   3.5266560   5.5e+00
  1e-02   9.3378363   2.7e-01   9.0003722   6.6e-02
  1e-03   9.0991265   3.3e-02   9.0654283   6.6e-04
  1e-04   9.0694496   3.4e-03   9.0660798   6.6e-06
  1e-05   9.0664233   3.4e-04   9.0660863   6.6e-08
  1e-06   9.0661201   3.4e-05   9.0660864   6.9e-10
  1e-07   9.0660898   3.4e-06   9.0660864   6.1e-10
  1e-08   9.0660867   3.1e-07   9.0660864   3.8e-09
  1e-09   9.0660858   6.3e-07   9.0660862   2.4e-07
  1e-10   9.0660857   7.4e-07   9.0660857   7.4e-07
  1e-11   9.0660701   1.6e-05   9.0660868   3.7e-07
  1e-12   9.0655816   5.0e-04   9.0659424   1.4e-04
  1e-13   9.0616403   4.4e-03   9.0671914   1.1e-03
  1e-14   9.0649710   1.1e-03   9.0621954   3.9e-03
  1e-15   8.2711615   7.9e-01   8.9928065   7.3e-02
  1e-16   3.8857806   5.2e+00   9.4368957   3.7e-01
  1e-17   0.0000000   9.1e+00   0.0000000   9.1e+00
```

Read the two error columns from the top. Both fall at first: the forward error by a factor of ten for each line, the symmetric one by a factor of a hundred. The symmetric error reaches its floor near a step of a millionth, the forward error at a hundred-millionth. Below that both climb. In the last line the machine has returned 0 for the derivative.

**Your turn.** Add the fuel bill of station A and let the program estimate its derivative at 200 megawatts with steps from 10 down to 10⁻¹². Problem 12 says that the symmetric quotient of a quadratic is exact for every step. Is it, on the machine? Then give the program the absolute value at 0, and compare the forward, the backward and the symmetric quotient.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def bill(p):
    return 900 + 16 * p + 0.06 * p * p


print("station A at 200 megawatts, exact derivative 40")
for h in (10.0, 1.0, 1e-3, 1e-6, 1e-9, 1e-12):
    fw, sy = forward(bill, 200.0, h), symmetric(bill, 200.0, h)
    print(f"  step {h:7.0e}: forward {fw:.8f}, symmetric {sy:.8f}")
print("the absolute value at 0")
for h in (1.0, 1e-3, 1e-6):
    print(f"  step {h:7.0e}: forward {forward(abs, 0.0, h):.1f},"
          f" backward {forward(abs, 0.0, -h):.1f},"
          f" symmetric {symmetric(abs, 0.0, h):.1f}")
```

```text
station A at 200 megawatts, exact derivative 40
  step   1e+01: forward 40.60000000, symmetric 40.00000000
  step   1e+00: forward 40.06000000, symmetric 40.00000000
  step   1e-03: forward 40.00006000, symmetric 40.00000000
  step   1e-06: forward 39.99999990, symmetric 39.99999990
  step   1e-09: forward 39.99957698, symmetric 39.99957698
  step   1e-12: forward 40.01776688, symmetric 40.01776688
the absolute value at 0
  step   1e+00: forward 1.0, backward -1.0, symmetric 0.0
  step   1e-03: forward 1.0, backward -1.0, symmetric 0.0
  step   1e-06: forward 1.0, backward -1.0, symmetric 0.0
```

For large steps the symmetric quotient of the bill is 40 to every digit shown, as problem 12 promised, while the forward quotient is off by 0.06h. For small steps both drift away from 40. That drift is not in the mathematics. It is round-off: for a step of a billionth of a megawatt the two bills differ by 0.00000004 dollars in a total of 6,500, and the machine has only 16 digits for all of it. The lesson of the paper holds even where the method has no error of its own: with a tiny step, the subtraction loses the digits.

At the corner of the absolute value the forward quotient is 1 and the backward one −1 at every step, and the symmetric quotient is 0. Three numbers, and none of them is a derivative, because there is none. A program that reports only the symmetric quotient would call the corner a level place.

</details>
