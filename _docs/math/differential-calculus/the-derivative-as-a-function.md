---
title: "The Derivative as a Function"
description: "A function has a slope at every place, and those slopes form a second function, the derivative. Read off a record of levels it is a record of flows, read off a speed it is what the passengers feel, and read off a bank balance it is the difference between a firm that is recovering and one that is dying more slowly. You learn to compute it, to read it off a graph, to write it in three notations with the right unit, to see what shifting and stretching do to it, where it has gaps, and what it forgets."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/differential-calculus/the-derivative-at-a-point/
  - /math/functions/reading-a-graph/
  - /math/functions/transformations/
  - /math/functions/functions-in-pieces/
next:
  - /math/differential-calculus/powers-multiples-and-sums/
---

## The problem

A village of 1,800 people gets its water from a tower. A pump fills the tank at the top, the houses draw from it, and a sensor writes down the level of the water. The tank is a cylinder with a floor of 50 square metres. A switch starts the pump when the level has fallen to 3.00 metres and stops it at 4.40 metres. The plate on the pump says 40 cubic metres an hour.

On her last day before retiring, the operator shows her successor yesterday's record.

{% include figure.html name="fun-tower" caption="Upper panel: the level in the tank through one day. Lower panel: the slope of that record, hour by hour, in metres an hour. Every stretch of the upper curve is straight, so every stretch of the lower one is level." %}

He looks at the upper curve. "Never below three metres, never above four forty. The switch works, the tank was never near empty. All in order."

She has looked at the same curve for ten seconds. "The pump is worn. It gives 30 cubic metres an hour, not 40. And we are losing 2 cubic metres an hour somewhere, day and night. I would dig near the school."

Nothing in the heights of that curve says so. She did not read the heights. She read the slopes.

The reasoning takes one line. The tank has a floor of 50 square metres, so a level that rises by 1 metre has taken in 50 cubic metres. A level that rises at 0.40 metres an hour is therefore gaining 20 cubic metres an hour: what flows in, minus what flows out. Every slope of the record is a flow.

$$\text{net flow} = 50 \cdot \text{slope of the level}$$

Now read the record her way.

**The night.** From midnight to five the pump is off and the village is asleep. The level ought to stand still. It falls from 4.00 to 3.80 metres: a slope of −0.04 metres an hour, a flow of −2 cubic metres an hour. Nobody runs 2,000 litres an hour at three in the morning. That is a leak, of 48 cubic metres a day. (A water works would first take off a little for the toilets and cisterns that fill at night.)

**The switch.** At seven the level reaches 3.00 and the pump starts. Just before, the slope is −0.40. Just after, it is +0.20. Nothing else happened in that instant: the people did not all turn off their taps as the pump came on. So the jump of the slope, 0.60 metres an hour, is the pump alone, and 0.60 · 50 = 30 cubic metres an hour. At eleven the pump stops and the slope drops from +0.40 to −0.20: again 0.60. At five in the afternoon it starts again, and the slope jumps from −0.40 to +0.20. Three times the same 30. The plate says 40.

**The evening.** From seven to nine in the evening the level does not move at all. The flattest stretch of the day is its busiest: the pump pushes in 30 cubic metres an hour and the village, with the leak, takes out 30. A level that stands still does not mean that nothing flows. And a sound pump would have gained 10 cubic metres an hour in those two hours. If the evening demand grows a little, the level will fall with the pump running.

The successor read one function, the level against the time. The operator read a second function off the first: at every moment, the slope. That second function tells a different story from the first, and often the more important one. This lesson is about it.

## Building the idea

### Step 1: A slope for every place

Lesson 9.1 found the derivative of a function at one place a: the limit of the difference quotient, a single number. Nothing there depended on which place it was. Do the same at every place, and each input gets a number of its own. That is a new function.

> The **derivative** of f is the function $$f'$$ that gives, for each x, the slope of f at x:
>
> $$f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}$$
>
> Its domain is the set of all x at which this limit exists. To **differentiate** a function is to find its derivative.

The word "derivative" now has two uses: $$f'(2)$$ is a number, and $$f'$$ is a function. The sentence around it tells you which.

For the level in the tower the derivative can be written out as a table, because the record is made of straight stretches. The slopes are in metres an hour, and the net flows in cubic metres an hour.

| hours | slope | net flow |
| --- | --- | --- |
| 0 to 5 | −0.04 | −2 |
| 5 to 7 | −0.40 | −20 |
| 7 to 8 | +0.20 | +10 |
| 8 to 11 | +0.40 | +20 |
| 11 to 16 | −0.20 | −10 |
| 16 to 17 | −0.40 | −20 |
| 17 to 19 | +0.20 | +10 |
| 19 to 21 | 0 | 0 |
| 21 to 24 | +0.30 | +15 |

At the eight moments in between, the record has a corner. Lesson 9.1 showed that a corner has a slope from the left and a slope from the right, and no derivative. So those eight moments are not in the domain of the derivative. Nothing is lost by that. Nobody needs the flow at seven o'clock exactly, and the two values on either side of seven were the operator's best evidence.

For a function given by a formula, the place stays a letter and the computation is done once for all places. Take f(x) = x³ − 3x. Expand, as lesson 9.1 did for the cube:

$$\begin{aligned} f(x + h) - f(x) &= (x + h)^3 - x^3 - 3\,(x + h) + 3x \\[4pt] &= 3x^2h + 3xh^2 + h^3 - 3h \end{aligned}$$

Every term has the factor h. Divide by it and let h go to 0:

$$\begin{aligned} &\frac{f(x + h) - f(x)}{h} = 3x^2 + 3xh + h^2 - 3 \\[4pt] &\quad \longrightarrow 3x^2 - 3 \end{aligned}$$

So $$f'(x) = 3x^2 - 3$$. During the computation, x stood still and h moved. Afterwards x is free again, and the result is a function of x.

| x | −2 | −1 | 0 | 1 | 2 |
| --- | --- | --- | --- | --- | --- |
| f(x) = x³ − 3x | −2 | 2 | 0 | −2 | 2 |
| $$f'(x) = 3x^2 - 3$$ | 9 | 0 | −3 | 0 | 9 |

{% include figure.html name="fun-pair" caption="Above, the graph of x³ − 3x. Below, the graph of its derivative, 3x² − 3, on the same horizontal scale. Where the upper curve rises, the lower one is above the axis. Where the upper curve has a hilltop or a valley floor, the lower one crosses the axis. Where the upper curve falls most steeply, the lower one is at its lowest." %}

Put the two graphs under each other and compare them place by place. The heights of the lower graph are the slopes of the upper one.

- Left of −1 and right of 1, f rises, and $$f'$$ is positive.
- Between −1 and 1, f falls, and $$f'$$ is negative.
- At −1 and at 1, the tangent line of f is level, and $$f'$$ is 0. Those are the hilltop and the valley floor.
- At 0, f falls most steeply, and there $$f'$$ has its lowest value, −3.

The two graphs do not look alike, and there is no reason why they should. One shows where the function is. The other shows where it is going.

A formula for $$f'$$ answers questions that a single derivative could not. *Where is the slope of this curve equal to 9?* Solve 3x² − 3 = 9: at x = 2 and at x = −2. *Where is the tangent line level?* Solve 3x² − 3 = 0. In lesson 9.1 you chose a place and got a slope. Now you can choose a slope and ask for the places.

{% include viz.html type="function-plot" family="trace" caption="Move the point along the thick curve. The dashed line is the tangent line there, and its slope is plotted at the same x as a point of a second, thinner curve. Drag from the far left to the far right and you draw the graph of the derivative. Watch what the thin curve does when the point passes the hilltop, the steepest place of the descent, and the valley." %}

### Step 2: Reading the derivative off a graph

Often there is no formula. There is a curve on paper or on a screen: a level, a temperature, a price. Then the derivative has to be read off the picture, and a few fixed moves do it.

The example is a train of the underground between two stations, 80 seconds apart. The upper panel of the figure shows its speed.

{% include figure.html name="fun-metro" caption="Upper panel: the speed of a train between two stations. Lower panel: the slope of the speed curve, which is the acceleration. The two short straight lines in the upper panel are tangent lines, each drawn with a triangle that measures its slope." %}

**Move 1: mark the places where the curve is level.** There the derivative is 0. The speed curve is level at the start, at the end, and all the way from 25 to 55 seconds, while the train runs at a steady 20 metres a second. On that whole stretch the derivative is 0.

**Move 2: between those places, decide the sign.** Rising curve, positive derivative. Falling curve, negative derivative. From 0 to 25 seconds the speed rises, from 55 to 80 it falls.

**Move 3: find the steepest places.** There the derivative has its peaks and its lowest points. The speed curve is steepest in the middle of the start, near 12 seconds, and it falls most steeply near 68 seconds.

**Move 4: measure a few slopes with the scales of the axes.** Lay a ruler along the curve at the place, draw the tangent line, and build a triangle on it: so much across, so much up, each read off its own axis. At 12.5 seconds the tangent line in the figure rises by 12 metres a second over a run of 10 seconds:

$$\frac{12 \text{ m/s}}{10 \text{ s}} = 1.2 \text{ metres a second, per second}$$

At 5 seconds the same construction gives about 0.8, and at 67.5 seconds −1.2.

**Move 5: plot those values and join them,** through the zeros of Move 1, with the signs of Move 2 and the peaks of Move 3. The result is the lower panel.

The derivative of a speed has a name of its own, the acceleration, and it is the one quantity in this story that the passengers can feel. Nobody in the train feels 20 metres a second. With the eyes shut, the steady run from 25 to 55 seconds cannot be told from standing in the station. What a standing passenger feels is the pull of the start and the push of the braking, and those are the lower curve: strongest near 12 and 68 seconds, absent in between. The body has no sense for a speed. It has a good one for the derivative of a speed.

Four things go wrong in this kind of reading, and all four are common.

**Height is taken for slope.** At 40 seconds the speed is at its highest and its derivative is 0. At 12.5 seconds the speed is only half of that, and the derivative is at its peak. Where a curve is high and where it is steep are different questions. In the tower, the level was highest at eleven in the morning, which is the moment the pump stopped.

**The steepness is judged by eye.** How steep a curve looks depends on how the axes were stretched to fit the page. Draw the same record on a sheet twice as wide and every slope looks half as steep. The derivative has not changed. So never read a slope as an angle on the paper. Read the two sides of the triangle off the axes, with their units, and divide.

**The curve is copied.** A first attempt at a derivative graph often looks like the function again, a little shifted. Check it against Move 1: under every smooth hilltop and every smooth valley floor of the function, the derivative must cross the axis. At a corner it jumps over the axis instead.

**A corner is smoothed over.** Where the curve has a corner, the derivative jumps, as the slope of the tower record did eight times. Draw the jump, with an open circle at each end.

### Step 3: Three ways of writing it

The derivative is written in several ways, and papers switch between them without warning. Each notation shows one thing well.

**The dash: $$f'(x)$$.** Introduced by Lagrange. It names the derivative as a function, and it has a slot for the place: $$f'(2)$$. It is the shortest. It does not say which variable was varied, which is harmless as long as there is only one.

**The quotient of d's.** Write a change of x as Δx and the change of y that goes with it as Δy, so that the difference quotient is $$\tfrac{\Delta y}{\Delta x}$$. For its limit, the notation of Leibniz keeps the shape and changes the letter:

$$\frac{dy}{dx} = \lim_{\Delta x \to 0} \frac{\Delta y}{\Delta x}$$

Read it "d y by d x", or "the derivative of y with respect to x". With y = x³ − 3x one writes $$\tfrac{dy}{dx} = 3x^2 - 3$$. This notation shows what was divided by what. So it shows the unit: for a level h in metres and a time t in hours, $$\tfrac{dh}{dt}$$ is in metres an hour. And it shows which input was varied, which matters as soon as a quantity can be seen as depending on more than one thing. The volume V of a balloon grows with the time t and with its radius r, and $$\tfrac{dV}{dt}$$, in litres a second, is a different quantity from $$\tfrac{dV}{dr}$$, in litres for each centimetre of radius.

The place is added with a bar or in words: $$\left.\tfrac{dy}{dx}\right\rvert_{x = 2} = 9$$, or "$$\tfrac{dy}{dx} = 9$$ at x = 2".

A warning that every text gives and that you should take seriously for now: $$\tfrac{dy}{dx}$$ is one symbol and not a fraction. There is no number dy and no number dx whose quotient it is. It is the limit of fractions, and a limit of fractions need not behave like one. Lessons 9.5 and 9.9 will show that it behaves like one surprisingly often, and why. Until then, do not cancel in it and do not take it apart.

**The instruction: $$\tfrac{d}{dx}$$.** Split off from the y, the symbol $$\tfrac{d}{dx}$$ means "differentiate what follows with respect to x":

$$\frac{d}{dx}\left(x^3 - 3x\right) = 3x^2 - 3$$

It is useful when the function has no name. Mathematicians call such a thing an operator: it takes a function and returns a function.

**The dot.** Newton put a dot on a quantity for its derivative with respect to time: $$\dot{s}$$ for a speed, $$\dot{h}$$ for the rate of a level. Physics and engineering still do that, and only for time.

| you read | it means | you find it in |
| --- | --- | --- |
| $$f'(x)$$, $$y'$$ | the derivative, as a function | mathematics |
| $$\tfrac{dy}{dx}$$, $$\tfrac{d}{dx} f(x)$$ | the same, with the variable named | everywhere |
| $$\dot{y}$$ | the derivative with respect to time | physics, control |
| Df | the same as $$f'$$ | some textbooks |
| ∂L/∂w | a derivative when there are several inputs | machine learning, Stage 13 |
| marginal cost, marginal rate | the derivative of a cost or of a tax | economics |
| rate, velocity, gradient, sensitivity | a derivative, named after what it does | engineering |

When you meet one of these in a paper, translate it at once into a sentence of the kind that lesson 9.1 asked for: at which place, which quantity changes, in which direction, in which unit for each unit of what.

### Step 4: Shift it, stretch it, change the unit

Lesson 3.3 moved and stretched graphs. Each of those changes does something simple to the derivative, and you can see what before proving anything.

**Move the graph up or down: f(x) + c.** Every tangent line moves with it and keeps its slope. The derivative does not change at all.

$$\frac{d}{dx}\bigl(f(x) + c\bigr) = f'(x)$$

If the tower had stood 100 metres higher on its hill, the record of flows would be the same.

**Stretch the graph upwards: c · f(x).** Every rise becomes c times as large over the same run. Every slope is multiplied by c.

$$\frac{d}{dx}\bigl(c \cdot f(x)\bigr) = c \cdot f'(x)$$

With c = −1 the graph is turned upside down, and every slope changes its sign.

**Move the graph sideways: f(x − c).** The graph moves c to the right and takes its slopes along. The slope that used to be at the place x − c is now at x.

$$\frac{d}{dx} f(x - c) = f'(x - c)$$

**Squeeze the graph sideways: f(kx).** This is the one that is done wrong. With k = 2 the graph is pressed together to half its width. Every rise now happens over half the run, so every slope is twice as large. And as with the shift, the slope that used to belong to the place kx is now found at x.

$$\frac{d}{dx} f(kx) = k \cdot f'(kx)$$

There are two changes, the factor in front and the place inside, and the factor in front is the one that people forget. Check it on a function whose derivative you know. Take f(x) = x², so that $$f'(x) = 2x$$, and k = 3. Then f(3x) = 9x², and by the rule for a multiple its derivative is 9 · 2x = 18x. The formula gives $$3 \cdot f'(3x) = 3 \cdot 6x = 18x$$. ✓ Without the factor it would be 6x.

{% include figure.html name="fun-stretch" caption="Left: a curve, and the same curve moved up. The tangent lines at the same x are parallel. Right: the same curve pressed to half its width. The tangent line at the matching point is twice as steep." %}

**A change of unit is one of these.** Suppose the level in the tower is written in centimetres. That is the function 100 · h(t), and its slopes are 100 times as large: 0.40 metres an hour is 40 centimetres an hour. Now suppose the time is counted in minutes, m = 60t. The level as a function of the minutes is $$h\left(\tfrac{m}{60}\right)$$, and by the last rule its derivative has the factor $$\tfrac{1}{60}$$: 0.40 metres an hour is 0.0067 metres a minute. Nobody needs a rule for that, since the unit says it already: a metre an hour is a sixtieth of a metre a minute. The point is the other way round. The rule for f(kx) is nothing but a change of the unit in which the input is measured, and whenever you are unsure about the factor k, think of hours and minutes.

One consequence is worth a line. Turn a graph over left to right: f(−x), which is k = −1. Its derivative is $$-f'(-x)$$. So if a function is even, with f(−x) = f(x), its derivative satisfies $$f'(x) = -f'(-x)$$ and is odd. And the derivative of an odd function is even. You have seen both: x² is even and 2x is odd, x³ − 3x is odd and 3x² − 3 is even. A graph that is its own mirror image has, at mirrored places, slopes that are equal and opposite.

### Step 5: Where the derivative has gaps

The domain of $$f'$$ can be smaller than the domain of f. Lesson 9.1 listed the places that drop out. Seen as features of a graph and of the graph of its derivative, they look like this.

{% include figure.html name="fun-gaps" caption="Three functions above, their derivatives below. A corner in the function is a jump in the derivative. A place where the function becomes vertical is a place where the derivative runs off beyond every bound. A jump in the function is a place where the derivative has no value, while on both sides of it the derivative may look perfectly calm." %}

| the function has | the derivative has | example |
| --- | --- | --- |
| a corner | a jump, and no value at the place | the tower record at 7 o'clock |
| a vertical direction | no value, and unbounded values nearby | $$\sqrt{x}$$ at 0 |
| a jump | no value at the place | a price list with a step |
| a smooth hilltop | a zero, crossed from above to below | x³ − 3x at −1 |
| its steepest rise | a peak | the train at 12.5 seconds |
| a straight stretch | a level stretch | the tower record between corners |

The third row needs care, and it is where functions given in pieces are differentiated wrongly. Take

$$g(x) = x^2 \text{ for } x \le 1, \qquad g(x) = 2x \text{ for } x > 1$$

The left piece has the derivative 2x, which is 2 at the place 1. The right piece has the derivative 2 everywhere. The two agree at the joint, and it is tempting to write $$g'(1) = 2$$. But g(1) = 1, and just to the right of 1 the values are just above 2. The graph has a jump of 1 there. A function with a jump is not continuous, and lesson 9.1 proved that it is then not differentiable. The difference quotient from the right is $$\tfrac{2\,(1 + h) - 1}{h} = \tfrac{1}{h} + 2$$, which grows beyond every bound.

The formulas of the pieces describe the slopes inside the pieces. At a joint, two things have to match: first the values, and then the slopes. The section on where the formulas come from states this as a rule.

When a function has a derivative at every place of an interval, it is called differentiable on that interval. At an end of the interval that belongs to the domain, the one-sided derivative of lesson 9.1 is meant: at the left end the right-hand one, at the right end the left-hand one.

And the derivative is a function like any other. It can have corners of its own: the acceleration of the train has corners at 25 and at 55 seconds, where the speed curve changes from a bend to a straight line. It can be differentiated again, and lesson 9.10 does that.

### Step 6: What the derivative forgets

The first rule of Step 4 said that f(x) + c has the same derivative as f(x), whatever the number c is. Read it backwards: from the derivative alone you cannot find the function. A record of flows fits a tank that started the day at 4.00 metres, and it fits one that started at 3.50 metres equally well.

The derivative keeps every change and forgets the height at which the changes began.

So what brings the function back is the derivative and one value. The operator's successor could rebuild the whole record of levels from the table of Step 1 and the one fact that the level at midnight was 4.00:

$$\begin{aligned} &4.00 \;\xrightarrow{\;5 \text{ h at } -0.04\;}\; 3.80 \;\xrightarrow{\;2 \text{ h at } -0.40\;}\; 3.00 \; \\[4pt] &\quad \xrightarrow{\;1 \text{ h at } +0.20\;}\; 3.20 \;\longrightarrow\; \dots \end{aligned}$$

Each stretch adds its slope times its length. With a starting level of 3.50 the same sums give a curve of the same shape, half a metre lower throughout.

{% include figure.html name="fun-forget" caption="Three curves with the same derivative. They have the same shape and differ only in height, so the distance between any two of them is the same at every place. One known value picks out one of them." %}

For a formula the same can be done by an informed guess. *Which function has the derivative 2x and the value 3 at x = 0?* The derivative of x² is 2x, and adding a constant does not change that, so every function x² + c qualifies. The value at 0 settles c = 3. Check by differentiating: the derivative of x² + 3 is 2x ✓, and at 0 its value is 3 ✓.

Are those all? Could a quite different function also have the derivative 2x? No, as long as the domain is an interval:

> Two functions that have the same derivative at every place of an interval differ by a constant.

That sounds obvious and is not easy to prove. It says that a function whose slope is 0 everywhere on an interval cannot change its value, and the proof needs the properties of the real numbers from lesson 8.9. Lesson 9.14 gives it. Until then the sentence is used and marked as a debt. The same lesson proves the rule that this lesson has been reading off pictures all along:

> If $$f'$$ is positive at every place of an interval, f rises on that interval. If $$f'$$ is negative, f falls.

Going from the derivative back to the function is the business of Stage 10, where it gets a name and a method that does not depend on guessing. Two things can be said about it already. It needs a starting value, always. And it adds up errors: if a flow meter reads half a cubic metre an hour too high, the level computed from it drifts further from the truth with every hour, while a derivative computed from a level has no memory of yesterday's mistakes.

### Step 7: Say which curve you mean

Most of what is said in public about quantities that change is said about the wrong curve.

There is the quantity itself: a debt, a price level, a number of cases, the cash of a firm. There is its derivative: the deficit, the inflation, the new cases a day, the monthly loss. And there is the direction in which that derivative is moving, which lesson 9.10 will call the second derivative. Everyday language has one small set of words for all three, "up", "down", "rising", "slowing", and uses them without saying which curve they describe.

| the sentence | is about | is silent on |
| --- | --- | --- |
| "The debt stands at 800 billion." | the function | whether it is growing |
| "The deficit is 40 billion a year." | the derivative: the debt grows by 40 a year | how large the debt is |
| "The deficit was halved." | the change of the derivative | the debt is still growing, half as fast |
| "Prices are rising more slowly." | the derivative is positive and getting smaller | nothing is getting cheaper |
| "The number of new cases a day has peaked." | the derivative has passed its highest value | the total is still rising, at nearly its fastest |

The last two rows are the ones that mislead. In both, the derivative is falling and still positive. A falling positive derivative describes a quantity that keeps growing. The quantity itself turns only when the derivative reaches 0 and changes its sign.

A reliable habit: when a sentence contains "slower", "less than last year", "shrinking" or "easing", ask three questions. Of which quantity is this the rate? What sign does the rate have now? And what is the level? Example 3 shows a firm in which the first of those questions was not asked.

## Where the formula comes from

The definition of $$f'$$ is the definition of lesson 9.1 with the place left open, and needs no new reason. What needs reasons is what the steps read off pictures.

**The four rules of Step 4.** Each is a line of algebra on the difference quotient. Write g for the changed function.

For g(x) = f(x) + c the constant drops out of the top, and the quotient of g is the quotient of f:

$$\begin{aligned} &\frac{g(x + h) - g(x)}{h} \\[4pt] &\quad = \frac{f(x + h) + c - f(x) - c}{h} \\[4pt] &\quad = \frac{f(x + h) - f(x)}{h} \end{aligned}$$

For g(x) = c · f(x) the constant comes out in front, and a limit law of lesson 8.3 lets it stay there.

For g(x) = f(x − c), the quotient of g at the place x is

$$\frac{f(x - c + h) - f(x - c)}{h}$$

and that is the quotient of f at the place x − c. Its limit is $$f'(x - c)$$.

For g(x) = f(kx) with k not 0, the step h of x is a step kh of the input of f. Make the bottom fit the top:

$$\frac{f(kx + kh) - f(kx)}{h} = k \cdot \frac{f(kx + kh) - f(kx)}{kh}$$

Rename kh as u, as lesson 8.3 renamed variables. When h goes to 0 and is not 0, so does u. The fraction on the right is the difference quotient of f at the place kx with the step u, and its limit is $$f'(kx)$$. So the whole goes to $$k \cdot f'(kx)$$. For k = 0 the function g is the constant f(0), its derivative is 0, and the formula says 0 as well.

The two sideways rules combine into one:

$$\frac{d}{dx} f(kx + c) = k \cdot f'(kx + c)$$

Lesson 9.5 will recognise this as the simplest case of a much more general rule.

**A derivative looks only at the neighbourhood.** Suppose two functions f and g have the same values on some open interval around a place a. For every step h that is small enough, a + h lies in that interval, so the difference quotients of f and of g at a are equal. A limit as h goes to 0 depends only on small h. So either both functions are differentiable at a with the same derivative, or neither is.

This is why a function given in pieces may be differentiated piece by piece at every place that lies inside a piece: near such a place the function is one formula, and no other. The joints are left over.

**The rule for a joint.** Let f(x) = p(x) for x ≤ a and f(x) = q(x) for x > a, where p and q are both differentiable at a.

> f is differentiable at a exactly when p(a) = q(a) and $$p'(a) = q'(a)$$. In words: the two pieces must meet, and they must meet with the same slope.

From the left, f is p, value at a included. So the left-hand derivative of f is $$p'(a)$$. From the right, the top of the quotient is q(a + h) − p(a). Add and subtract q(a):

$$\frac{q(a + h) - p(a)}{h} = \frac{q(a + h) - q(a)}{h} + \frac{q(a) - p(a)}{h}$$

The first part goes to $$q'(a)$$. The second part is 0 for every h if the values match. If they do not match, its top is a fixed number that is not 0 over a bottom that goes to 0, and the quotient has no limit. So the right-hand derivative exists exactly when q(a) = p(a), and then it is $$q'(a)$$. The two one-sided derivatives agree exactly when in addition $$p'(a) = q'(a)$$.

Read the rule once more as a recipe for building. To continue a curve p beyond a place a by a straight line without a kink, the line needs the value p(a) and the slope $$p'(a)$$ there. That is the tangent line of p at a. Continuing a curve smoothly by a straight piece means continuing it along its tangent line, and no other line will do.

**Rising functions have derivatives that are not negative.** One half of the sign rule of Step 6 can be proved now. Suppose f rises on an interval: a larger input never gives a smaller output. Take a place x in it. For a positive step, f(x + h) − f(x) is not negative, and the quotient is not negative. For a negative step, top and bottom are both not positive, and the quotient is again not negative. A limit of numbers that are not negative is not negative, as lesson 8.8 proved. So $$f'(x) \ge 0$$ wherever it exists.

Two cautions come with it. The result is "not negative" and cannot be improved to "positive": x³ rises all the way and has the derivative 0 at 0. And the other direction, from a positive derivative to a rising function, is the half that people use, and it is the half that this argument does not give.

**Why the other direction is hard.** Here is the argument that everybody tries. "If the slope is 0 at every place, then over a tiny step the function does not change. A long stretch is made of tiny steps. So the function does not change at all."

The first sentence is false as it stands. A derivative of 0 at x says that the change over a step h is small compared with h, an o(h) in the language of lesson 8.6. It does not say that the change is 0. Cut a stretch of length 1 into n steps, and you have n changes that are each small compared with $$\tfrac1n$$. Whether n of them together are small depends on whether "small" means the same at all n places at once. That is the question of lesson 8.8, one tolerance for all places or a different one at each, and it cannot be waved through. Lesson 9.14 settles it with a theorem that rests on lesson 8.9.

The interval in the statement is needed as well. Take the function that is 0 for all negative x and 1 for all positive x, and is not defined at 0. Its derivative is 0 at every place of its domain, and it is not constant. Across a gap in the domain, two pieces of a function know nothing of each other.

**Rebuild, do not memorise.** If the factor in the rule for f(kx) is gone from your head, change hours to minutes and it is back. If you are unsure what a joint needs, draw two pieces that meet with a step, and two that meet with a kink. And if you cannot recall what the graph of a derivative should look like, start from the level places of the function: under each of them the derivative is 0, and between them its sign is the direction of the curve.

## Worked by hand

### Example 1: A tablet, hour by hour

**Asked.** After a tablet is swallowed, the level of its drug in the blood rises, passes a peak and fades. For one painkiller a simple model of the first eight hours is

$$C(t) = \frac{20t}{t^2 + 4}$$

with C in milligrams per litre and t in hours. The drug works while the level is above 3.

- (a) Find the derivative $$C'(t)$$ from the definition, and give its unit.
- (b) When does the level rise, when does it fall, and how high is the peak?
- (c) How fast is the level changing at the start, after one hour and after four hours?
- (d) From when to when does the tablet work? How fast is the level changing at those two moments, and what follows for a patient who needs a level of 3.2?
- (e) When does the level fall fastest?

**Plan.** Part (a) is a difference quotient with a fraction, so the move is the common denominator. Everything else is read off $$C'$$: its sign for (b), its values for (c) and (d), and a small table of it for (e).

**Work.** (a) The two fractions have the denominators (t + h)² + 4 and t² + 4. On their common denominator the top is

$$\begin{aligned} &20\,(t + h)(t^2 + 4) - 20t\left((t + h)^2 + 4\right) \\[4pt] &\quad= 20\left(t^3 + 4t + ht^2 + 4h - t^3 - 2t^2h - th^2 - 4t\right) \\[4pt] &\quad= 20h\,(4 - t^2 - th) \end{aligned}$$

The factor h cancels against the h of the quotient:

$$\begin{aligned} &\frac{C(t + h) - C(t)}{h} = \frac{20\,(4 - t^2 - th)}{\left((t + h)^2 + 4\right)\left(t^2 + 4\right)} \\[4pt] &\quad \longrightarrow \frac{20\,(4 - t^2)}{(t^2 + 4)^2} \end{aligned}$$

So

$$C'(t) = \frac{20\,(4 - t^2)}{(t^2 + 4)^2}$$

in milligrams per litre for each hour.

(b) The bottom is a square and positive. So the sign of $$C'$$ is the sign of 4 − t². It is positive for t below 2 and negative for t above 2. The level rises for two hours and falls from then on. At t = 2 the derivative is 0, and the level there is $$C(2) = \tfrac{40}{8} = 5$$ milligrams per litre. That is the peak.

(c) $$C'(0) = \tfrac{20 \cdot 4}{16} = 5$$. $$C'(1) = \tfrac{20 \cdot 3}{25} = 2.4$$. $$C'(4) = \tfrac{20 \cdot (-12)}{400} = -0.6$$. At the start the level climbs at 5 milligrams per litre an hour. After one hour it still climbs, half as fast. After four hours it falls, at 0.6 an hour.

(d) Solve C(t) = 3: 20t = 3t² + 12, so 3t² − 20t + 12 = 0, and

$$t = \frac{20 \pm \sqrt{400 - 144}}{6} = \frac{20 \pm 16}{6}$$

That is $$t = \tfrac23$$ and t = 6. The tablet works from 40 minutes after it was taken until 6 hours after.

At $$t = \tfrac23$$: $$4 - t^2 = \tfrac{32}{9}$$ and $$t^2 + 4 = \tfrac{40}{9}$$, so $$C' = 20 \cdot \tfrac{32}{9} \cdot \tfrac{81}{1600} = 3.6$$. At t = 6: $$C' = \tfrac{20 \cdot (-32)}{1600} = -0.4$$. The level goes through 3 nine times as fast on the way up as on the way down.

For a patient who needs 3.2, use the reading of lesson 9.1: a change of 0.2 in the level belongs to a change of about 0.2 divided by the derivative in the time. At the start that is $$\tfrac{0.2}{3.6} = 0.056$$ hours, a little over 3 minutes later. At the end it is $$\tfrac{0.2}{0.4} = 0.5$$ hours earlier. The same raised bar costs three minutes in the morning and half an hour in the afternoon.

(e) Where is $$C'$$ most negative? Tabulate it.

| t in hours | $$C'(t)$$ |
| --- | --- |
| 3 | −0.592 |
| 3.5 | −0.625 |
| 4 | −0.600 |
| 5 | −0.499 |
| 6 | −0.400 |

The fall is fastest near three and a half hours, at about 0.62 milligrams per litre an hour, and it eases after that. Finding that place exactly means finding where $$C'$$ itself has a valley, and lesson 9.10 does it.

{% include figure.html name="fun-drug" caption="Above, the level of the drug with the line at 3. Below, its derivative. The derivative starts at 5, crosses the axis at two hours, where the level peaks, and is at its lowest near three and a half hours, where the level falls fastest." %}

**Close.** *Check the derivative with numbers.* $$C(1.01) = \tfrac{20.2}{5.0201} = 4.02382$$, and C(1) = 4. The quotient is 2.38, close to 2.4 and a little below it, as it should be on a curve that is flattening. *Check the end of the effect.* Exactly, C(t) = 3.2 gives 3.2t² − 20t + 12.8 = 0, with the larger solution $$\tfrac{20 + \sqrt{236.16}}{6.4} = 5.53$$ hours. That is 0.47 hours before 6, against the estimate of 0.5. ✓ *Check the units.* Milligrams per litre, divided by hours. *Check the model.* A fraction of this kind has the right shape for the first hours and fades too slowly later: for large t it behaves like $$\tfrac{20}{t}$$, while real levels fall off like the exponentials of Stage 4. Lesson 9.6 can differentiate those.

**Answer:** (a) $$C'(t) = \tfrac{20\,(4 - t^2)}{(t^2 + 4)^2}$$ milligrams per litre an hour. (b) Rising for two hours, then falling; the peak is 5. (c) 5, then 2.4, then −0.6. (d) From 40 minutes to 6 hours; the level passes 3 at +3.6 and at −0.4, so a patient who needs 3.2 loses about three minutes at the start and half an hour at the end. (e) Near three and a half hours.

### Example 2: Your move. The profile of a mountain stage

The road book of a cycling race shows the last climb of the day and the first part of the descent after it: the height H of the road in metres against the distance x in kilometres from the foot of the climb.

{% include figure.html name="fun-stage" caption="The profile of the climb. The straight line is the tangent line at kilometre 5, with a triangle that measures its slope." %}

- (a) Read off the figure where the gradient of the road is zero, and where the climb is steepest.
- (b) Measure the gradient at kilometre 5 with the triangle, in metres for each kilometre and in per cent.
- (c) The profile follows H(x) = 400 + 9x² − 0.3x³. Differentiate it from the definition and compare with (b).
- (d) Sketch the gradient against the distance from kilometre 0 to kilometre 24.
- (e) The road book says: "20 kilometres at an average of 6 per cent". At which places of the climb is the gradient exactly 6 per cent?
- (f) A rider gains 1,200 metres of height in an hour on any gradient she is likely to meet. How fast does she ride at kilometre 5 and at kilometre 10?

<details class="check" markdown="1">
<summary>Parts (a) and (b): reading the figure</summary>

(a) The road is level where the tangent line is level: at the foot, x = 0, and at the top of the pass, x = 20. The curve is steepest half-way up, near kilometre 10. Note that the steepest place is not the highest place. At the highest place the gradient is zero.

(b) The triangle runs 4 kilometres across and 270 metres up:

$$\frac{270 \text{ m}}{4 \text{ km}} = 67.5 \text{ metres for each kilometre}$$

A kilometre is 1,000 metres, so this is $$\tfrac{67.5}{1000} = 0.0675$$ metres of height for each metre of road: 6.75 per cent. A gradient in per cent is a derivative of a height by a distance, with both measured in the same unit, times 100.

On the page the tangent line climbs at about 34 degrees, because the two axes have different scales: a metre of height takes ten times as much paper as a metre of road. The road itself climbs at 3.9 degrees.

</details>

<details class="check" markdown="1">
<summary>Parts (c) and (d): the gradient as a function</summary>

(c) Expand, as for the cube:

$$\begin{aligned} &H(x + h) - H(x) \\[4pt] &\quad = 9\,(2xh + h^2) - 0.3\,(3x^2h + 3xh^2 + h^3) \\[4pt] &\quad = h\,(18x + 9h - 0.9x^2 - 0.9xh - 0.3h^2) \end{aligned}$$

Divide by h and let h go to 0:

$$H'(x) = 18x - 0.9x^2 = 0.9x\,(20 - x)$$

in metres for each kilometre. At x = 5: 0.9 · 5 · 15 = 67.5. ✓ The triangle was right.

(d) $$H'$$ is a parabola that opens downwards, with zeros at 0 and at 20 and its top half-way between, at x = 10: $$H'(10) = 0.9 \cdot 10 \cdot 10 = 90$$ metres for each kilometre, 9 per cent. Beyond 20 it is negative: $$H'(24) = 0.9 \cdot 24 \cdot (-4) = -86.4$$. The descent after the pass is soon as steep as the steepest part of the climb.

{% include figure.html name="fun-stage-grad" caption="The gradient of the road in per cent. It is zero at the foot and at the pass, largest at kilometre 10, and negative on the descent. The dashed line marks the average of the climb, 6 per cent." %}

</details>

<details class="check" markdown="1">
<summary>Parts (e) and (f): the average, and the rider</summary>

(e) Six per cent is 60 metres for each kilometre. First check the road book: H(20) − H(0) = 1600 − 400 = 1,200 metres over 20 kilometres, which is 60. ✓ Now solve $$H'(x) = 60$$:

$$\begin{aligned} 0.9x\,(20 - x) &= 60 \\[4pt] x^2 - 20x + 66.67 &= 0 \\[4pt] x &= 10 \pm \sqrt{33.33} = 10 \pm 5.77 \end{aligned}$$

At kilometre 4.23 and at kilometre 15.77 the gradient is exactly the average. Between them, for eleven and a half kilometres, the road is steeper than the "6 per cent" of the road book, and up to half as steep again. An average gradient says little about what the legs will meet. Lesson 9.14 proves that somewhere on every climb the gradient must equal the average. It is this picture, made exact.

(f) She gains 1,200 metres of height an hour. At kilometre 5 each kilometre of road brings 67.5 metres of height. So in an hour she covers $$\tfrac{1200}{67.5} = 17.8$$ kilometres of road at that gradient: 17.8 kilometres an hour. At kilometre 10 it is $$\tfrac{1200}{90} = 13.3$$ kilometres an hour.

Three derivatives are in play, and the units keep them apart: the height against the time, 1,200 metres an hour, the height against the distance, 67.5 metres a kilometre, and the distance against the time, which was asked for.

$$\frac{\text{metres}}{\text{hour}} = \frac{\text{metres}}{\text{kilometre}} \cdot \frac{\text{kilometres}}{\text{hour}}$$

Lesson 9.5 turns that line of units into a rule.

</details>

**Answer:** (a) Zero at the foot and at the pass, steepest near kilometre 10. (b) 67.5 metres a kilometre, which is 6.75 per cent. (c) $$H'(x) = 0.9x\,(20 - x)$$, and it gives 67.5 at kilometre 5. (d) A parabola with zeros at 0 and 20, the top 90 at kilometre 10, negative after the pass. (e) At kilometres 4.23 and 15.77. (f) 17.8 and 13.3 kilometres an hour.

### Example 3: Off the usual path. The losses are shrinking

**Asked.** A young firm has 520 thousand euros in the bank. This month it will lose 120 thousand, and its plan cuts the loss by 10 thousand every month from now on. The founder's slide for the board shows the monthly loss as a falling staircase, under the heading "Burn down every month. We are turning the corner." Is the firm turning the corner?

**The wrong turn.** The slide is true. Every month the loss is smaller than the month before: 120, 110, 100, 90. A curve that comes down that steadily looks like recovery, and the room relaxes. Nobody has drawn the bank balance.

What the slide shows is the direction in which the rate is moving. The firm does not live off that. It lives off the level, and the level obeys the rate itself, which is negative in every one of those months. A loss that shrinks is still a loss.

**Plan.** Name the three curves and keep them apart. The cash K is the function. The monthly result is its rate of change, here the difference quotient with a step of one month, which lesson 9.1 put in the place of the derivative for things that come in whole units. The change of that result from month to month is the third curve. Then compute the first curve, because that is the one that can hit zero.

**Work.**

| month | result of the month | cash at its end |
| --- | --- | --- |
| 1 | −120 | 400 |
| 2 | −110 | 290 |
| 3 | −100 | 190 |
| 4 | −90 | 100 |
| 5 | −80 | 20 |
| 6 | −70 | −50 |

In the sixth month the firm needs 70 and has 20. It runs dry about nine days into that month.

Where would the plan have ended? The loss of month n is 130 − 10n, which reaches 0 in month 13. Until then the firm would lose

$$120 + 110 + \dots + 10 = 10 \cdot \frac{12 \cdot 13}{2} = 780$$

thousand, by the sum of lesson 5.2. It has 520. The plan is short by 260.

So there are two ways out, and the derivative says how large each must be. Either the firm raises at least 260 thousand before month 6, and more to have a margin. Or it cuts faster. With a cut of 20 thousand a month the losses are 120, 100, 80, 60, 40, 20, together 420: the cash bottoms out at 100 thousand after month 6 and begins to rise in month 8. With a cut of 15 a month the losses add up to $$15 \cdot \tfrac{8 \cdot 9}{2} = 540$$, and the firm runs dry in month 7, with its loss down to 30 thousand and its books almost balanced.

{% include figure.html name="fun-runway" caption="Three curves of the same firm. Left, the cash, which reaches zero in the sixth month. Middle, the result of each month, negative throughout and rising towards zero. Right, the change of that result, a steady plus 10. The slide for the board showed the middle curve, and the room heard the right-hand one." %}

**Close.** The three curves point three ways. The cash falls. The monthly result is below zero and rising. The change of the result is positive and steady. Whoever says "it is getting better" is describing the third curve or the direction of the second, and whoever runs out of money is on the first.

In general: a level that falls more and more slowly either bottoms out above zero or hits zero first. Which of the two, the direction of the rate cannot tell you. It takes the size of the rate, the speed at which it improves, and the level. Take a loss L that shrinks by d each month, where d goes into L without a remainder. The losses still to come are L, L − d, and so on down to d. That is $$\tfrac{L}{d}$$ months with an average loss of $$\tfrac{L + d}{2}$$, so together they are $$\tfrac{L\,(L + d)}{2d}$$. For L = 120 and d = 10 that is $$\tfrac{120 \cdot 130}{20} = 780$$. The firm survives on its own only if its cash is larger than that.

*How to notice:* a chart whose title contains "falling", "slowing" or "improving" and whose vertical axis is a rate. Ask what the level is, and what sign the rate has. If the rate is still negative, add up what is still to come before it reaches zero.

**Answer:** No. The cash runs out in month 6, long before the losses end in month 13: the plan needs 780 thousand and the firm has 520. It must raise at least 260 thousand, or cut its loss by 20 thousand a month and not by 10.

## What people get wrong

- **Taking height for slope.** "The level is high, so it must be rising fast." The tower was at its highest when the pump stopped, and the train was at its fastest while its acceleration was 0. *How to notice:* you looked at where the curve is. Look at where a ruler laid along it would point.

- **Judging steepness by eye.** The angle on the paper depends on how the axes were stretched. The tangent line of Example 2 climbs across the page at 34 degrees and belongs to a road of 7 per cent. *How to notice:* your slope has no unit. A slope read correctly comes with one, because two sides of a triangle were read off two axes.

- **Drawing the derivative as a copy of the function.** The two graphs have different jobs and seldom look alike. *How to notice:* under a smooth hilltop of the function your derivative is not zero.

- **Forgetting the factor in f(kx).** The derivative of f(3x) is $$3 f'(3x)$$ and not $$f'(3x)$$. *How to notice:* change the unit of the input and see whether your answer changes with it. Kilometres an hour and kilometres a minute cannot be the same number.

- **Treating $$\tfrac{dy}{dx}$$ as a fraction.** Cancelling the d's turns $$\tfrac{dy}{dx}$$ into $$\tfrac{y}{x}$$, which is the slope of the line from the origin: the average of lesson 9.1, and the trainee's mistake again. *How to notice:* test with y = x². The derivative is 2x, and $$\tfrac{y}{x}$$ is x.

- **Leaving out the variable.** "The derivative of the volume" is not a quantity until you say with respect to what. *How to notice:* you cannot state the unit of your answer.

- **Differentiating the pieces and forgetting the joints.** Formulas for the pieces give slopes inside the pieces. At a joint the values must match first, and then the slopes. *How to notice:* put the joint into both formulas of the function itself, before you look at any derivative.

- **Using a formula for the derivative where the function has none.** The derivative of $$\sqrt{x}$$ is $$\tfrac{1}{2\sqrt{x}}$$ for positive x. At 0 the function exists and the derivative does not. *How to notice:* the formula for $$f'$$ divides by zero or takes the root of a negative number at a place where f itself is harmless.

- **Thinking that the derivative fixes the function.** It fixes the shape and leaves the height open. *How to notice:* you rebuilt a level from a flow and never used a starting value. Then your answer is one of infinitely many.

- **Reading a falling rate as a falling level.** Falling inflation is rising prices. A halved deficit is a growing debt. *How to notice:* ask for the sign of the rate, and say the sentence again with the level as its subject.

- **Carrying "same derivative, so equal up to a constant" across a gap.** The sentence holds on an interval. A function whose domain is in two parts may have a different constant on each part. *How to notice:* between the two places that you compare lies a place where the function is not defined.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Differentiate each function from the definition. Give the domain of the derivative, and say where the derivative is positive, negative and zero.

- (a) f(x) = x² − 4x + 1
- (b) $$g(x) = \tfrac{1}{x + 2}$$
- (c) $$k(x) = \sqrt{x - 1}$$
- (d) p(x) = 5 − x³

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f(x + h) - f(x) = 2xh + h^2 - 4h$$. The quotient is 2x + h − 4, and $$f'(x) = 2x - 4$$ for every x. It is negative for x below 2, zero at 2 and positive above: the parabola falls to its lowest point at 2 and rises from there.

(b) Common denominator:

$$\begin{aligned} &\frac{1}{h}\left(\frac{1}{x + h + 2} - \frac{1}{x + 2}\right) \\[4pt] &\quad = \frac{-1}{(x + h + 2)(x + 2)} \\[4pt] &\quad \longrightarrow -\frac{1}{(x + 2)^2} \end{aligned}$$

The derivative exists for every x except −2, where g itself is not defined. It is negative everywhere, and never zero. On each side of −2 the function falls. It does not fall as a whole: g(−3) = −1 and g(0) = 0.5. Between those two places lies the gap at −2, and a sign of a derivative says something about an interval only.

(c) The partner of the root:

$$\begin{aligned} &\frac{\sqrt{x + h - 1} - \sqrt{x - 1}}{h} \\[4pt] &\quad = \frac{1}{\sqrt{x + h - 1} + \sqrt{x - 1}} \\[4pt] &\quad \longrightarrow \frac{1}{2\sqrt{x - 1}} \end{aligned}$$

The function k is defined for x ≥ 1, and its derivative only for x > 1: at 1 the formula divides by zero, and the graph starts off vertically. Where it exists, the derivative is positive.

(d) $$p(x + h) - p(x) = -(3x^2h + 3xh^2 + h^3)$$, the quotient is −3x² − 3xh − h², and $$p'(x) = -3x^2$$ for every x. It is negative everywhere except at 0, where it is zero. The function falls all the way. At 0 it has a level tangent line and falls on both sides of it: a zero of the derivative need not be a hilltop or a valley.

**Check.** By Step 4, (b) is $$\tfrac1x$$ moved 2 to the left, and its derivative is $$-\tfrac{1}{x^2}$$ with x + 2 in place of x. ✓ In the same way (c) is $$\sqrt{x}$$ moved 1 to the right. ✓ For (a) with numbers: f(3.01) − f(3) = −1.9799 − (−2) = 0.0201, quotient 2.01, and 2 · 3 − 4 = 2. ✓

**Answer:** (a) 2x − 4, for all x; negative below 2, zero at 2, positive above. (b) $$-\tfrac{1}{(x + 2)^2}$$ for x ≠ −2; always negative. (c) $$\tfrac{1}{2\sqrt{x - 1}}$$ for x > 1; always positive. (d) −3x², for all x; zero at 0 and negative elsewhere.

</details>

**2.** The figure shows four functions, A to D, and below them four derivatives, 1 to 4, in a different order.

{% include figure.html name="fun-match" caption="Upper row: the graphs of four functions. Lower row: the graphs of their derivatives, shuffled. All eight panels have the same scales." %}

- (a) Match each function with its derivative, and give for each pair the feature that settled it.
- (b) One of the four derivatives has no value at one place. Which, and what does its function do there?
- (c) Function D rises all the way from left to right, and its derivative goes back to 0 at both ends. How do these go together?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Start with Move 1 of Step 2: where is each function level?

- A is a parabola with one valley, at 0. Its derivative must be negative on the left, zero at 0 and positive on the right, and since A gets steadily steeper, its derivative keeps growing. That is the straight line through the origin, graph 4.
- B has a hilltop at −1 and a valley at 1. Its derivative has two zeros, at −1 and at 1, and is negative between them. That is the parabola, graph 3.
- C is made of two straight pieces with a corner at 0. On the left its slope is −1 everywhere, on the right +1 everywhere. That is the step, graph 2.
- D is nowhere level and rises everywhere, so its derivative is positive throughout. D is steepest in the middle and nearly flat far out. That is the bump, graph 1.

(b) Graph 2, the derivative of C, has no value at 0. There C has its corner, with the slope −1 arriving and +1 leaving. The open circles at the two ends of the jump say so.

(c) A positive derivative says "rising", and its size says how fast. Far to the right D still rises, more and more slowly, and comes closer and closer to a level line without reaching it. A function can rise for ever and gain less than any amount you name from some place on. Its derivative is then positive and as small as you like.

**Check.** The functions were drawn from formulas: A is $$\tfrac12 x^2 - 2$$ with the derivative x, B is $$\tfrac13 x^3 - x$$ with the derivative x² − 1, C is $$\lvert x \rvert - 1$$, and D is $$\tfrac{2x}{\sqrt{1 + x^2}}$$. For B the derivative at 0 should be −1, and graph 3 passes through (0, −1). ✓

**Answer:** (a) A with 4, B with 3, C with 2, D with 1. (b) Graph 2, at the corner of C. (c) D rises more and more slowly towards a level line, so its slope is positive and goes to 0.

</details>

**3.** Notation and units.

- (a) F(s) is the fuel in the tank of a car in litres after s kilometres. Write "$$\tfrac{dF}{ds} = -0.062$$ at s = 300" as a sentence, and convert it into the unit that car makers print.
- (b) A meter counts the energy E that a flat has used, in kilowatt-hours, against the time t in hours. What is the unit of $$\tfrac{dE}{dt}$$, and what is this quantity called?
- (c) The volume of a ball of radius r is $$V = \tfrac43 \pi r^3$$. Use the results of lesson 9.1 to find $$\tfrac{dV}{dr}$$. Which known quantity is it, and why is that no surprise?
- (d) Write the statement "the derivative of x³ − 3x at the place 2 is 9" in the dash notation and in the notation of Leibniz.
- (e) A classmate simplifies $$\tfrac{dy}{dx}$$ to $$\tfrac{y}{x}$$ by cancelling the d's. Test this on y = x² at x = 3. Is there any function for which it gives the right result at every x?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *After 300 kilometres, the fuel in the tank is falling at a rate of 0.062 litres for each kilometre driven.* Car makers give the consumption for 100 kilometres: 6.2 litres per 100 kilometres. The minus sign is in the direction "falling", and a consumption is quoted without it.

(b) Kilowatt-hours for each hour, which is kilowatts. The quantity is the power that the flat is drawing at that moment. Energy is the function and power is its derivative. The unit of the meter says so itself: a kilowatt-hour is what one kilowatt delivers in one hour, a unit of the function that was built from the unit of its derivative.

(c) Lesson 9.1 found the derivative of x³ to be 3x², and a constant factor stays in front. So

$$\frac{dV}{dr} = \frac43 \pi \cdot 3r^2 = 4\pi r^2$$

in cubic centimetres for each centimetre of radius, if r is in centimetres. That is the surface of the ball. Lesson 9.1 saw the same for a disc: its area πr² has the derivative 2πr, the circumference. A ball that grows by a little in radius gains a thin shell, and the shell is as large as the surface that it covers.

(d) With f(x) = x³ − 3x: $$f'(2) = 9$$. In the notation of Leibniz:

$$\left.\frac{d}{dx}\left(x^3 - 3x\right)\right\rvert_{x = 2} = 9$$

or, with y = x³ − 3x, "$$\tfrac{dy}{dx} = 9$$ at x = 2".

(e) For y = x² the derivative is 2x, which is 6 at x = 3. The "cancelled" version gives $$\tfrac{y}{x} = \tfrac93 = 3$$. Wrong by a factor of 2.

$$\tfrac{y}{x}$$ is the slope of the line from the origin to the point of the graph, and $$\tfrac{dy}{dx}$$ is the slope of the tangent line. For a straight line through the origin, y = mx, the two lines are the same line, and both quotients are m. For those functions, and by accident, the cancelling gives the right number. (For $$\lvert x \rvert$$ it does so too, away from 0, because that graph is made of two such half-lines.)

**Check.** (c) With numbers: for r = 10, V = 4188.79, and for r = 10.01, V = 4201.37. The quotient is 1,258, and 4π · 100 = 1,256.6. ✓

**Answer:** (a) The tank loses 0.062 litres for each kilometre: 6.2 litres per 100 kilometres. (b) Kilowatts; it is the power. (c) $$\tfrac{dV}{dr} = 4\pi r^2$$, the surface of the ball. (d) $$f'(2) = 9$$, or $$\tfrac{dy}{dx} = 9$$ at x = 2. (e) It gives 3 where 6 is right; it is right for lines through the origin.

</details>

**4.** Of a function f only this table is known.

| x | −1 | 0 | 1 | 2 |
| --- | --- | --- | --- | --- |
| f(x) | 4 | 1 | 2 | 7 |
| $$f'(x)$$ | −5 | −1 | 3 | 7 |

- (a) Find the derivative at x = 1 of each of these functions: f(x) + 10, 5 · f(x), f(x − 1), f(x + 1), f(2x), f(−x), f(2x − 1).
- (b) A temperature T is recorded in degrees Celsius against the time in hours. At three o'clock its derivative is 6. What is the derivative of the same temperature in degrees Fahrenheit against the time in minutes? The conversion is F = 1.8 · C + 32.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each line uses one rule of Step 4 and one entry of the table. The care goes into the place at which $$f'$$ is read.

| function | its derivative | at x = 1 |
| --- | --- | --- |
| f(x) + 10 | $$f'(x)$$ | $$f'(1) = 3$$ |
| 5 · f(x) | $$5 f'(x)$$ | 5 · 3 = 15 |
| f(x − 1) | $$f'(x - 1)$$ | $$f'(0) = -1$$ |
| f(x + 1) | $$f'(x + 1)$$ | $$f'(2) = 7$$ |
| f(2x) | $$2 f'(2x)$$ | 2 · 7 = 14 |
| f(−x) | $$-f'(-x)$$ | −(−5) = 5 |
| f(2x − 1) | $$2 f'(2x - 1)$$ | 2 · 3 = 6 |

(b) Two changes of unit, one on each axis. On the output, F = 1.8 · C + 32: the 32 moves the graph up and does nothing to its slope, and the 1.8 multiplies every slope. So the derivative is 1.8 · 6 = 10.8 degrees Fahrenheit an hour. On the input, an hour is 60 minutes, and a rate for each minute is a sixtieth of the rate for each hour: 0.18 degrees Fahrenheit a minute.

**Check.** The table was made from f(x) = 2x² − x + 1, with the derivative 4x − 1 by the results of lesson 9.1. Then f(2x) = 8x² − 2x + 1 has the derivative 16x − 2, which is 14 at 1. ✓ f(−x) = 2x² + x + 1 has the derivative 4x + 1, which is 5. ✓ And f(2x − 1) = 8x² − 10x + 4 has the derivative 16x − 10, which is 6. ✓

**Answer:** (a) 3, 15, −1, 7, 14, 5 and 6. (b) 0.18 degrees Fahrenheit a minute.

</details>

### In the wild

**5.** The meter of a shared flat counts kilowatt-hours. One evening somebody notes its reading whenever they pass it.

| time | reading in kWh |
| --- | --- |
| 18:00 | 4812.40 |
| 18:15 | 4812.50 |
| 18:20 | 4812.70 |
| 18:30 | 4812.80 |
| 19:30 | 4815.40 |
| 19:36 | 4815.46 |

A flatmate types the readings into a spreadsheet and subtracts each from the next: 0.10, 0.20, 0.10, 2.60, 0.06. "There. At half past seven we were using 26 times as much as at six. And after that almost nothing."

- (a) Find the average power in each of the five intervals, in kilowatts.
- (b) What is wrong with the flatmate's two statements?
- (c) Between 18:15 and 18:20 a kettle of 2 kilowatts was on. Does the record agree?
- (d) Between 18:30 and 19:30 the oven was in use. Its heating element takes 3.3 kilowatts and is switched on and off by a thermostat. What does the record say about that hour, and what can it not say?
- (e) The bill counts kilowatt-hours. The contract with the supplier also sets a limit: above 4.6 kilowatts the meter cuts the flat off. Which of the two is about the function, and which about its derivative? A flatmate reasons: "The oven's hour ran at 2.6. The kettle adds 2. That is 4.6, so the kettle is safe while the oven is on." Is it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A rate is a change divided by the time it took. The intervals are 15, 5, 10, 60 and 6 minutes long, which is $$\tfrac14$$, $$\tfrac{1}{12}$$, $$\tfrac16$$, 1 and $$\tfrac{1}{10}$$ of an hour.

| from | kWh | hours | kW |
| --- | --- | --- | --- |
| 18:00 | 0.10 | 0.25 | 0.4 |
| 18:15 | 0.20 | 0.0833 | 2.4 |
| 18:20 | 0.10 | 0.1667 | 0.6 |
| 18:30 | 2.60 | 1 | 2.6 |
| 19:30 | 0.06 | 0.1 | 0.6 |

Each row is the interval that begins at the time in its first column. The last column is the second divided by the third.

(b) The spreadsheet column holds differences, and the flatmate read them as rates. A difference is a rate only after it is divided by its time, and here the times differ by a factor of twelve. The hour of the oven used 2.6 kilowatts on average, which is 6.5 times the 0.4 of six o'clock and not 26 times. And "almost nothing" after half past seven was 0.6 kilowatts, more than at six: the last interval is small in the column only because it lasted six minutes.

The five minutes of the kettle look modest in the column, 0.20, and were nearly as powerful as the oven's hour.

(c) Yes. Before and after, the flat draws about 0.4 to 0.6 kilowatts. The kettle adds 2: about 2.4 to 2.6. The record says 2.4.

(d) It says that 2.6 kilowatt-hours went through in that hour, an average of 2.6 kilowatts. With a base of about 0.5, the oven accounts for about 2.1 kilowatt-hours, so its element of 3.3 kilowatts was on for about $$\tfrac{2.1}{3.3} = 0.64$$ of the hour, a little under two thirds.

It cannot say when. The power in that hour was not a steady 2.6. It jumped between about 0.5 with the element off and about 3.8 with it on, and the two readings at the ends see only the total. An average rate over an interval hides everything inside the interval, as lesson 9.1 said of the trainee's 32.50.

(e) The bill is about the function: how far the counter has moved. The limit is about the derivative: how fast the counter is moving at this instant. The flatmate put an average into a rule about instants. The 2.6 was never the power of the flat. While the element was on, the flat drew about 3.8, and with the kettle 5.8, well above the limit. While it was off, the kettle was harmless. So the kettle is safe for about a third of the hour, and nobody in the kitchen knows which third. Readings an hour apart could never have shown this.

**Check.** The energies add up: 0.10 + 0.20 + 0.10 + 2.60 + 0.06 = 3.06, and 4815.46 − 4812.40 = 3.06. ✓ Rebuilding each from its rate: 0.4 · 0.25 = 0.10, 2.4 · 0.0833 = 0.20, 0.6 · 0.1667 = 0.10, 2.6 · 1 = 2.60, 0.6 · 0.1 = 0.06. ✓

**Answer:** (a) 0.4, 2.4, 0.6, 2.6 and 0.6 kilowatts. (b) Differences were read as rates although the intervals differ in length: the true ratio is 6.5, and the last interval was not a quiet one. (c) Yes, 2.4 is the base plus 2. (d) An average of 2.6 kilowatts, so the element was on for about two thirds of the hour; when, and how high the power went, it cannot say. (e) The bill is about the function, the limit about the derivative; the kettle is not safe, because with the element on the flat draws about 3.8 and not 2.6.

</details>

**6.** A road climbs at 4 per cent, passes a crest, and descends at 2 per cent. Road builders never let two such straight stretches meet in a kink. They join them with a curve, here over a length of 300 metres. With x in metres along the map and H in metres of height, the curve is to be

$$H(x) = 100 + bx + ax^2 \quad \text{for } 0 \le x \le 300$$

- (a) Find a and b so that the gradient is +0.04 at x = 0 and −0.02 at x = 300. Use the results of lesson 9.1 for the derivative.
- (b) Write the gradient as a function of x. Where is the top of the road, and how high is it?
- (c) Carry the two straight stretches on until they meet. Where is that point, how high is it, and how far below it does the finished road pass?
- (d) Sketch the gradient against x for the kink and for the curve. A car crosses at 25 metres a second. How does its vertical speed change in each design?
- (e) In (c) the two straight stretches met exactly above the middle of the curve. Show that this is no accident: the tangent lines of a parabola at two places x₁ and x₂ always meet at $$x = \tfrac{x_1 + x_2}{2}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The derivative of x² is 2x, of x it is 1, of a constant 0, and factors and sums carry over: $$H'(x) = b + 2ax$$. At x = 0 this must be 0.04, so b = 0.04. At x = 300: 0.04 + 600a = −0.02, so a = −0.0001.

$$H(x) = 100 + 0.04x - 0.0001x^2$$

(b) $$H'(x) = 0.04 - 0.0002x$$. The gradient falls in a straight line, by 0.0002 for every metre, which is 2 percentage points for every 100 metres. It is zero at x = 200. The top of the road is there, at H(200) = 100 + 8 − 4 = 104 metres. It is not in the middle of the curve: the steeper side needs more length to be turned level.

(c) The stretch from the left continues as y = 100 + 0.04x. The stretch on the right leaves the curve at H(300) = 100 + 12 − 9 = 103 with the gradient −0.02, so it is y = 103 − 0.02(x − 300) = 109 − 0.02x. They meet where 100 + 0.04x = 109 − 0.02x: at x = 150, at the height 106. The road passes that place at H(150) = 100 + 6 − 2.25 = 103.75 metres, which is 2.25 metres below the old kink.

(d) For the kink the gradient is 0.04 up to x = 150 and −0.02 after it: a step. For the curve it is the straight line of (b), from 0.04 at x = 0 down to −0.02 at x = 300.

A car at 25 metres a second gains height at 25 times the gradient: 1.0 metres a second on the climb, and −0.5 on the descent. Over the kink its vertical speed would have to change by 1.5 metres a second in no time. The body of the car cannot do that. It carries on upwards while the road falls away, the springs unload, and at a higher speed the wheels leave the ground. On the curve the same change is spread over 300 metres, which the car covers in 12 seconds: 0.125 metres a second less in every second. Nobody in the car notices.

{% include figure.html name="fun-crest" caption="Above, the two straight stretches with their kink, and the curve that replaces it. Below, the gradient: a step for the kink, a straight ramp for the curve." %}

(e) Let f(x) = ax² + bx + c. Its tangent line at a place p has the slope 2ap + b and passes through (p, f(p)):

$$\begin{aligned} y &= ap^2 + bp + c + (2ap + b)(x - p) \\[4pt] &= (2ap + b)\,x - ap^2 + c \end{aligned}$$

Write this for p = x₁ and for p = x₂ and set the two equal. The terms bx and c drop out:

$$\begin{aligned} &2a x_1 x - a x_1^2 = 2a x_2 x - a x_2^2 \\[4pt] &\Longrightarrow\quad 2a\,(x_1 - x_2)\,x = a\,(x_1^2 - x_2^2) \end{aligned}$$

Divide by $$2a\,(x_1 - x_2)$$, which is not 0, and use $$x_1^2 - x_2^2 = (x_1 - x_2)(x_1 + x_2)$$: $$x = \tfrac{x_1 + x_2}{2}$$. Road builders use this every day in the other direction. They fix the point where the straight stretches meet, choose a length, and know that the curve begins half that length before the point and ends half that length after it.

**Check.** (a) $$H'(300) = 0.04 - 0.06 = -0.02$$. ✓ (c) At x = 150 the two lines give 100 + 6 = 106 and 109 − 3 = 106. ✓

**Answer:** (a) a = −0.0001 and b = 0.04. (b) $$H'(x) = 0.04 - 0.0002x$$; the top is at x = 200, 104 metres high. (c) They meet at x = 150 at 106 metres, 2.25 metres above the road. (d) A step against a ramp; the vertical speed of the car changes by 1.5 metres a second at once, or over 12 seconds. (e) The tangent lines at x₁ and x₂ meet at the middle, for every parabola.

</details>

**7.** In an engine a cam pushes a valve open. While the cam turns from the angle θ = 0 to θ = 60 degrees, the valve is to be lifted by 8 millimetres. Before that it rests at 0, and after that it rests at 8. Two shapes of cam are proposed. With the lift s in millimetres:

- Design A: $$s = \tfrac{2}{15}\theta$$ for θ between 0 and 60.
- Design B: $$s = \tfrac{\theta^2}{225}$$ for θ between 0 and 30, and $$s = 8 - \tfrac{(60 - \theta)^2}{225}$$ for θ between 30 and 60.

- (a) Check that both designs reach 4 millimetres at 30 degrees and 8 millimetres at 60 degrees.
- (b) Find $$\tfrac{ds}{d\theta}$$ for both designs on every stretch, with the results of lesson 9.1 and the rules of Step 4.
- (c) Apply the rule for a joint at θ = 0, 30 and 60 to both designs. Which design has corners?
- (d) What does the valve have to do at θ = 0 in design A? What is the price of design B?
- (e) The cam turns through 9,000 degrees in a second. Find the greatest speed of the valve in design B in metres a second.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Design A: $$\tfrac{2}{15} \cdot 30 = 4$$ and $$\tfrac{2}{15} \cdot 60 = 8$$. Design B: $$\tfrac{900}{225} = 4$$ from the first formula, $$8 - \tfrac{900}{225} = 4$$ from the second, and $$8 - 0 = 8$$ at 60. ✓

(b) Design A is a straight line: $$\tfrac{ds}{d\theta} = \tfrac{2}{15} = 0.133$$ millimetres for each degree between 0 and 60, and 0 before and after.

Design B, first half: the derivative of θ² is 2θ, so $$\tfrac{ds}{d\theta} = \tfrac{2\theta}{225}$$. Second half: the constant 8 contributes nothing. The square $$(60 - \theta)^2$$ is the function u² with u = −θ + 60, which is the case k = −1 of the rule for f(kx + c). Its derivative is $$(-1) \cdot 2\,(60 - \theta)$$, and with the minus sign in front of the fraction:

$$\frac{ds}{d\theta} = \frac{2\,(60 - \theta)}{225}$$

Before 0 and after 60 the derivative is 0.

(c) Values first, then slopes.

| design | joint | values | slopes |
| --- | --- | --- | --- |
| A | 0 | 0 and 0 | 0 and 0.133 |
| A | 60 | 8 and 8 | 0.133 and 0 |
| B | 0 | 0 and 0 | 0 and 0 |
| B | 30 | 4 and 4 | 0.267 and 0.267 |
| B | 60 | 8 and 8 | 0 and 0 |

Both designs are continuous. At 30 design A has no joint, since one formula runs through. It has corners at 0 and at 60. Design B has none: it is differentiable at every angle.

(d) In design A the valve stands still up to θ = 0 and moves at 0.133 millimetres a degree from there on. Its speed would have to jump from nothing to its full value in no time. A piece of steel cannot do that without a blow. The cam strikes the valve, at every turn, and at 60 degrees the valve is stopped as abruptly as it was started. Such a cam is loud and wears out fast.

In design B the speed starts at 0, grows steadily to 0.267 at half-way and comes back to 0. The price is that greatest speed: twice that of design A. The valve has the same 8 millimetres to cover in the same 60 degrees, and a motion that starts and ends gently must be faster in the middle.

{% include figure.html name="fun-cam" caption="Above, the lift of the valve for the two designs. Below, the derivative of the lift. Design A gives a rectangle, with a jump at each end. Design B gives a triangle of twice the height, with no jump." %}

(e) The angle as a function of the time is θ = 9000t. By the rule for f(kx), the derivative with respect to the time is 9,000 times the derivative with respect to the angle:

$$\frac{ds}{dt} = 9000 \cdot \frac{60}{225} = 2400 \text{ millimetres a second}$$

That is 2.4 metres a second. The whole lift of 60 degrees is over in a hundred-and-fiftieth of a second.

**Check.** The units of (e): millimetres for each degree, times degrees for each second, give millimetres for each second. ✓ And $$\tfrac{2 \cdot 30}{225} = 0.2667$$ from both formulas of design B. ✓

**Answer:** (a) Both do. (b) A: 0.133 between 0 and 60. B: $$\tfrac{2\theta}{225}$$, then $$\tfrac{2\,(60 - \theta)}{225}$$. Outside, 0. (c) A has corners at 0 and 60; B is differentiable everywhere. (d) In A the valve must jump from rest to full speed, which is a blow; B avoids it and pays with twice the top speed. (e) 2.4 metres a second.

</details>

**8.** For each statement, name the quantity whose level is in question. Say whether the statement is about the level, about its rate of change, or about the change of that rate. Then judge the conclusion.

- (a) "Inflation has fallen from 8 to 5 per cent. At last things are getting cheaper."
- (b) "For ten years the glacier lost 30 metres of length a year. This year it lost 45. The retreat is speeding up."
- (c) "The city is growing more slowly than in the 1990s. Schools will soon have empty rooms."
- (d) "Unemployment rose by 20,000 last month, after 50,000 the month before. The labour market is recovering."
- (e) "The reservoir is 30 per cent full and gaining 2 points a day. In 35 days it will be full."
- (f) A price index stood at 100.0, 100.8, 101.5, 102.1, 102.6 and 103.0 in six successive months. Compute the monthly changes, and the changes of those changes. Which of these are true: "prices are rising", "inflation is falling", "prices are falling"? If the pattern continues, for how many more months do prices rise, and at what level do they stop?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The level is the price level. Inflation is its rate of change, in per cent a year. The statement is about a change of the rate: it went from 8 to 5. The rate is still positive. Prices are rising by 5 per cent a year, and nothing is getting cheaper. Things get cheaper only when inflation is below zero.

(b) The level is the length of the glacier. Its rate went from −30 to −45 metres a year. The statement is about the change of the rate, and the conclusion is right for this year: the length falls, and falls faster. One year is one reading, though, and only the next ones can show whether it lasts.

(c) The level is the number of inhabitants. Its rate is positive and smaller than it was. The city still gains people every year, so from this sentence alone the schools get fuller. Empty rooms would need a negative rate, or a fact about children that the sentence does not contain.

(d) The level is the number of unemployed. Its rate was +50,000 a month and is +20,000. The number is still rising. "Recovering" describes the change of the rate. The labour market is getting worse more slowly.

(e) This one gives a level, 30, and a rate, +2 a day, and makes a forecast along the tangent line: 70 points at 2 a day are 35 days. The arithmetic is right. The conclusion holds if the rate holds, and lesson 9.1 warned how far that can be trusted: for a while. Inflow after rain does not stay the same for five weeks.

(f) Monthly changes: 0.8, 0.7, 0.6, 0.5, 0.4. Changes of the changes: −0.1 each time.

"Prices are rising" is true: every monthly change is positive. "Inflation is falling" is true: the changes get smaller. "Prices are falling" is false. If the pattern continues, the next changes are 0.3, 0.2, 0.1 and then 0. The index goes to 103.3, 103.5 and 103.6, and in the month after that it stays at 103.6. Prices rise for three more months and then stand still, at the highest level they ever had.

**Check.** (f) The changes add up to the total: 0.8 + 0.7 + 0.6 + 0.5 + 0.4 = 3.0, and 103.0 − 100.0 = 3.0. ✓

**Answer:** (a) Change of the rate of the price level; the conclusion is false, prices still rise by 5 per cent a year. (b) Change of the rate of the length; correct. (c) The rate of the population is smaller and still positive; the conclusion does not follow. (d) The rate fell and is still positive; unemployment keeps rising. (e) A level and a rate; right as long as the rate holds. (f) Changes 0.8, 0.7, 0.6, 0.5, 0.4, each 0.1 less. Prices are rising, inflation is falling, prices are not falling; they would rise for three more months and then stand still at 103.6.

</details>

**9.** Find the mistake. A skate ramp begins with a curved part that follows y = 0.5x² from x = 0 to x = 2, in metres. From x = 2 on, a straight board is to carry the surface further up without a kink. The builder reasons:

> The derivative of 0.5x² is x. At x = 2 the curve has the slope 2. So the board must have the slope 2, and I cut it to follow y = 2x.

- (a) What does she see when she holds the board in place?
- (b) Which condition did she check, and which did she forget?
- (c) Give the right line for the board. What is this line called?
- (d) Check the corrected ramp with the rule for a joint.
- (e) Write the derivative of the corrected ramp as a function of x. Is it continuous? Does it have a corner?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At x = 2 the curve is at the height 0.5 · 4 = 2 metres. Her board is at 2 · 2 = 4 metres. The board hangs two metres above the end of the curve.

(b) She matched the slopes and forgot the values. A joint needs both, and the values come first. Two pieces that have the same slope at a place and different heights are parallel there. They do not meet.

(c) The board must pass through the point (2, 2) with the slope 2:

$$y = 2 + 2\,(x - 2) = 2x - 2$$

That is the tangent line of the curve at x = 2. Continuing a curve by a straight piece without a kink always means continuing it along its tangent line.

(d) Values at 2: the curve gives 2, the line gives 4 − 2 = 2. ✓ Slopes at 2: the curve gives 2, the line has the slope 2. ✓ The ramp is differentiable at the joint.

(e) The derivative is x for x between 0 and 2, and 2 from there on. At the joint both formulas give 2, so the derivative is continuous. It has a corner there: up to x = 2 it grows, and then it stops growing at once. The surface has no kink, but the bending of the surface ends abruptly. A skater feels that as a sudden end of the push into the board. Lesson 9.10 gives that feeling a number.

**Check.** A point just beyond the joint, x = 2.1. On the curve, if it were continued: 0.5 · 4.41 = 2.205. On the corrected board: 4.2 − 2 = 2.2. The two differ by 0.005, which is half the square of the step 0.1, as a curve and its tangent line should: by an amount of the order of the square of the step. On her first board: 4.2. ✓

**Answer:** (a) A step of two metres: the board is at 4 where the curve ends at 2. (b) She matched the slopes and not the values. (c) y = 2x − 2, the tangent line at x = 2. (d) Values 2 and 2, slopes 2 and 2. (e) The derivative is x up to 2 and then 2: continuous, with a corner at 2.

</details>

**10.** Neural networks are built from small functions with a bend in them. Four that are in use:

$$\begin{aligned} R(x) &= \max(0, x) \\[4pt] L(x) &= \max(0.1x,\, x) \\[4pt] H(x) &= \max(-1, \min(1, x)) \\[4pt] S(x) &= \max(0, \min(6, x)) \end{aligned}$$

- (a) Sketch each, and write its derivative as a function. At which places is there no derivative?
- (b) While a network learns, each of its units is corrected by an amount that is proportional to the derivative of its function at the input that the unit has just received. Lesson 9.5 shows why. Fill in a table of the four derivatives at the inputs −3, −0.5, 0.2, 2 and 7.
- (c) A unit with the function R receives a negative input for every example in the data. What happens to it during learning? What does L do about that, and at what price?
- (d) At exactly x = 0 the function R has no derivative. Programs return a number there all the same, usually 0. Is that a problem?
- (e) Find the derivative of R(2x) for positive x in two ways.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each function is made of straight pieces, so each derivative is made of level pieces, with a jump under every corner.

- R is 0 for negative x and x for positive x. $$R'(x) = 0$$ for x < 0 and 1 for x > 0. No derivative at 0.
- L is 0.1x for negative x and x for positive x. $$L'(x) = 0.1$$ for x < 0 and 1 for x > 0. No derivative at 0.
- H is −1 below −1, x between −1 and 1, and 1 above 1. $$H'(x) = 1$$ for x between −1 and 1, and 0 outside. No derivative at −1 and at 1.
- S is 0 below 0, x between 0 and 6, and 6 above 6. $$S'(x) = 1$$ for x between 0 and 6, and 0 outside. No derivative at 0 and at 6.

{% include figure.html name="fun-act" caption="Above, the four functions. Below, their derivatives. Every corner above is a jump below, and every level stretch above is a stretch below on which the derivative is zero." %}

(b)

| input | −3 | −0.5 | 0.2 | 2 | 7 |
| --- | --- | --- | --- | --- | --- |
| $$R'$$ | 0 | 0 | 1 | 1 | 1 |
| $$L'$$ | 0.1 | 0.1 | 1 | 1 | 1 |
| $$H'$$ | 0 | 1 | 1 | 0 | 0 |
| $$S'$$ | 0 | 0 | 1 | 1 | 0 |

(c) Its derivative is 0 for every example, so every correction that it receives is 0. Its own settings stand still from then on. Only a change in the units before it could still bring it a positive input. And since it also puts out 0 for every example, it contributes nothing. Such a unit is called dead. With L the derivative on the negative side is 0.1 and not 0: the unit still receives a tenth of the correction and can find its way back. The price is that L no longer switches anything off completely. A negative input leaks through, with a tenth of its size.

(d) Hardly. For the learning to go wrong at that place, an input would have to be 0 exactly. Even among numbers with seven digits or fewer, which networks mostly use, that is a rare accident. It is common only where everything that feeds the unit is 0 itself. When it does happen, any number from the left-hand derivative 0 to the right-hand derivative 1 is a defensible entry: a line through the corner with such a slope touches the graph there and nowhere rises above it, as a tangent line of this graph would. The choice of 0 treats the place as part of the left piece. A paper that says "the derivative of R" means the function of (a), with a value at 0 filled in by convention, and it is worth knowing that this value is a convention and not a result.

(e) For positive x, R(2x) = 2x, a line with the slope 2. By the rule: $$2 \cdot R'(2x) = 2 \cdot 1 = 2$$. ✓

**Check.** One entry from the definition. H at −0.5 with h = 0.1: H(−0.4) − H(−0.5) = −0.4 + 0.5 = 0.1, quotient 1. ✓ S at 7 with h = 0.1: S(7.1) − S(7) = 6 − 6 = 0. ✓

**Answer:** (a) $$R'$$: 0 then 1, gap at 0. $$L'$$: 0.1 then 1, gap at 0. $$H'$$: 1 between −1 and 1 and 0 outside, gaps at −1 and 1. $$S'$$: 1 between 0 and 6 and 0 outside, gaps at 0 and 6. (b) The table above. (c) Its derivative is 0 for every example, so it gets no correction as long as that lasts; L keeps a slope of 0.1 on that side and so lets a tenth of a negative input through. (d) No: the place is hit rarely, and any value from 0 to 1 is a fair convention. (e) 2, both as the slope of the line 2x and as $$2 R'(2x)$$.

</details>

### Stretch

**11.** Symmetry and the derivative.

- (a) Show that the derivative of an odd function is even.
- (b) A function is periodic with the period p if f(x + p) = f(x) for every x. Show that its derivative is periodic with the same period.
- (c) Is the converse true? If $$f'$$ is periodic, must f be?
- (d) Suppose $$f'$$ is periodic with the period p, and in addition f(p) = f(0). Show that f is periodic. You may use the sentence of Step 6 that lesson 9.14 will prove.
- (e) The flows of the water tower repeat exactly from one day to the next. On the day of the record the level began at 4.00 and ended at 4.30. What does the level do over a week of such days?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Odd means f(−x) = −f(x) for every x. Differentiate both sides. On the left, the rule for f(kx) with k = −1 gives $$-f'(-x)$$. On the right, the rule for a multiple gives $$-f'(x)$$. So $$-f'(-x) = -f'(x)$$, which is $$f'(-x) = f'(x)$$: the derivative is even.

(b) The function g(x) = f(x + p) is f moved sideways, so $$g'(x) = f'(x + p)$$. But g is the same function as f. So $$f'(x + p) = f'(x)$$.

(c) No. Take f(x) = x. Its derivative is the constant 1, which repeats with every period you like, and f itself never returns to a value. A periodic rate says that the changes repeat. Whether the function repeats depends on whether the changes of one period add up to zero.

(d) Let g(x) = f(x + p) − f(x). Its derivative is $$f'(x + p) - f'(x) = 0$$ at every place, because $$f'$$ is periodic. The functions g and 0 have the same derivative on the whole line, which is an interval, so they differ by a constant: g(x) = c for every x. At x = 0 this constant is f(p) − f(0) = 0. So f(x + p) = f(x) for every x.

(e) Part (d) says what would be needed for the level to repeat: the same level at the end of the day as at its start. Here one day adds 0.30 metres. With the same flows every day, g(t) = h(t + 24) − h(t) is the constant 0.30: every day the whole curve lies 0.30 metres higher than the day before. After a week that would be 2.10 metres, which is impossible for a tank whose pump stops at 4.40. So the flows cannot repeat exactly. The switch sees to that: on the following days the pump runs for a shorter time.

**Check.** (a) on an example: x³ − 3x is odd, and its derivative 3x² − 3 is even. ✓ (e) The flows of the day, each times its hours: −10 − 40 + 10 + 60 − 50 − 20 + 20 + 0 + 45 = 15 cubic metres. On a floor of 50 square metres that is 0.30 metres. ✓

**Answer:** (a) Differentiating f(−x) = −f(x) gives $$f'(-x) = f'(x)$$. (b) f(x + p) and f(x) are the same function, so their derivatives agree. (c) No: f(x) = x. (d) f(x + p) − f(x) has the derivative 0, so it is constant, and the constant is f(p) − f(0) = 0. (e) It would rise by 0.30 metres a day, 2.10 in a week, so the flows cannot repeat: the pump must run less.

</details>

**12.** Glued functions.

- (a) Let $$f(x) = x\,\lvert x \rvert$$. Show that f is differentiable at every place, and find $$f'$$.
- (b) Is $$f'$$ itself differentiable everywhere?
- (c) Find a and b so that the function with f(x) = x² for x ≤ 3 and f(x) = ax + b for x > 3 is differentiable at 3.
- (d) Find a parabola q(x) that continues p(x) = x² at x = 1 without a jump and without a kink, and that passes through the point (3, 1).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In pieces: f(x) = x² for x ≥ 0 and f(x) = −x² for x < 0. Inside the pieces the derivative is 2x for positive x and −2x for negative x. At the joint 0 the values are 0 and 0, and the slopes are 2 · 0 = 0 and −2 · 0 = 0. Both match, so by the rule for a joint f is differentiable at 0 with the derivative 0. All three cases in one formula:

$$f'(x) = 2\,\lvert x \rvert$$

Directly from the definition at 0: $$\tfrac{h\,\lvert h \rvert - 0}{h} = \lvert h \rvert$$, which goes to 0. ✓

(b) No. $$f'(x) = 2\,\lvert x \rvert$$ has a corner at 0, with the slope −2 on the left and 2 on the right. So f can be differentiated once at 0 and not twice. Multiplying $$\lvert x \rvert$$ by x has ironed the corner out of the function and left it in the derivative.

(c) The values must match at 3: 9 = 3a + b. The slopes must match: the derivative of x² at 3 is 6, and the line has the slope a. So a = 6 and b = 9 − 18 = −9. The line is y = 6x − 9, the tangent line of the parabola at 3.

(d) The joint needs q(1) = p(1) = 1 and $$q'(1) = p'(1) = 2$$. Write q around the place 1, which builds both conditions in:

$$q(x) = 1 + 2\,(x - 1) + a\,(x - 1)^2$$

Whatever a is, q(1) = 1, and by the rules of Step 4 $$q'(x) = 2 + 2a\,(x - 1)$$, so $$q'(1) = 2$$. The third condition fixes a: q(3) = 1 + 4 + 4a = 1 gives a = −1. So

$$q(x) = 1 + 2\,(x - 1) - (x - 1)^2 = -x^2 + 4x - 2$$

The outlines of letters on a screen and of the body of a car are made like this: short pieces of low degree, glued so that values and slopes agree at every joint. They are called splines.

**Check.** (c) At 3: 6 · 3 − 9 = 9 = 3². ✓ (d) q(1) = −1 + 4 − 2 = 1 ✓, q(3) = −9 + 12 − 2 = 1 ✓, and $$q'(x) = -2x + 4$$ is 2 at x = 1. ✓

**Answer:** (a) $$f'(x) = 2\,\lvert x \rvert$$ for every x. (b) No: $$f'$$ has a corner at 0. (c) a = 6 and b = −9. (d) q(x) = −x² + 4x − 2.

</details>

**13.** Back from the derivative.

- (a) A function has the derivative $$f'(x) = 3x^2 - 12$$ and the value f(0) = 5. Find f, and check your answer by differentiating.
- (b) Where does f rise, and where does it fall? Give the heights of its hilltop and of its valley.
- (c) How many solutions does f(x) = 0 have? Use (b) and the intermediate value theorem of lesson 8.7.
- (d) The function $$g(x) = -\tfrac1x$$ has the derivative $$\tfrac{1}{x^2}$$ at every x except 0. Give a function k that has the same derivative at every x except 0, and the same value as g at x = 1, and for which k(−1) = 4, while g(−1) = 1. Why does this not contradict the sentence of Step 6?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Guess from the results of lesson 9.1. The derivative of x³ is 3x², and the derivative of 12x is 12. So x³ − 12x has the derivative 3x² − 12, and so has x³ − 12x + c for every constant c. The value at 0 gives c = 5:

$$f(x) = x^3 - 12x + 5$$

Check: the derivative is 3x² − 12 ✓, and f(0) = 5 ✓. By the sentence of Step 6 there is no other function with this derivative and this value, since the whole line is an interval.

(b) $$f'(x) = 3\,(x^2 - 4) = 3\,(x - 2)(x + 2)$$. It is positive for x below −2, negative between −2 and 2, and positive above 2. So f rises up to −2, falls from −2 to 2 and rises again. The hilltop is at f(−2) = −8 + 24 + 5 = 21, and the valley at f(2) = 8 − 24 + 5 = −11.

(c) Take one stretch at a time.

- Up to −2 the function rises. f(−4) = −64 + 48 + 5 = −11 is below zero and f(−2) = 21 is above. A continuous function that goes from −11 to 21 passes 0, and a rising one passes it only once. One solution, between −4 and −2. Left of −4 the function is lower still, so there is none.
- From −2 to 2 it falls from 21 to −11. One solution.
- From 2 on it rises from −11. f(4) = 64 − 48 + 5 = 21. One solution between 2 and 4, and none after, since f keeps rising.

Three solutions. The intermediate value theorem says that there is at least one on each stretch, and the sign of the derivative says that there is at most one. This is the method that the mixed practice of Stage 8 had to leave open: count the solutions stretch by stretch, between the zeros of the derivative.

(d) Let k(x) = $$-\tfrac1x$$ for positive x, and k(x) = $$-\tfrac1x + 3$$ for negative x. Adding the constant 3 on the left piece changes no slope, so $$k'(x) = \tfrac{1}{x^2}$$ on both pieces. And k(1) = −1 = g(1), while k(−1) = 1 + 3 = 4.

The two functions g and k have the same derivative everywhere on their domain and do not differ by a constant: their difference is 0 on the right and 3 on the left. The sentence of Step 6 speaks of an interval, and the domain here, all numbers except 0, is two intervals with a gap between them. On each of them the sentence holds, with a constant of its own.

**Check.** (c) by halving, as in lesson 8.7: f(0) = 5 and f(1) = −6, so the middle solution lies between 0 and 1. f(0.5) = 0.125 − 6 + 5 = −0.875, so it lies between 0 and 0.5, near 0.42.

**Answer:** (a) f(x) = x³ − 12x + 5. (b) Rising below −2 and above 2, falling between; hilltop 21 at −2, valley −11 at 2. (c) Three, one on each stretch. (d) k(x) = $$-\tfrac1x$$ for x > 0 and $$-\tfrac1x + 3$$ for x < 0; the domain is not an interval, so each part has its own constant.

</details>

## In a paper

J. G. Ziegler and N. B. Nichols, "Optimum Settings for Automatic Controllers", Transactions of the American Society of Mechanical Engineers 64, November 1942, pages 759 to 768. The quotations follow the transcription that Walter Driedger made from the print.

A kiln, a still or a boiler is kept at its temperature by a controller. In 1942 that was a box with a pen. The pen drew the measured temperature on a paper chart, so that every reading in this paper is a length in inches, and the box answered by changing the air pressure on a valve, in pounds per square inch, psi. How strongly it answered was set with knobs, and setting the knobs was an art. The paper gave rules, and they are still the first thing an engineer tries. The controller is called PID today. Its D stands for derivative, and both halves of the paper's method are in this lesson.

**A derivative as an instruction.** The oldest response of a controller is proportional. If the pen is y inches away from where it should be, the pressure on the valve is changed by S · y, where S is the sensitivity in psi for each inch. The newest response of 1942 went by a trade name:

> Pre-act simply gives an additional valve movement proportional to the rate of pen movement.

The rate of pen movement is $$y'(t)$$: the derivative of the pen's record, worked out by the instrument all the time, at every instant. It is a derivative as a function, built from brass and air. With a second knob T, the output of the controller is

$$p(t) = S\,y(t) + S\,T\,y'(t)$$

**The unit of the knob.** Their next step is a habit from lesson 9.1. They ask for the unit:

> Since pre-act response is an additional output pressure change per rate of pen movement, its unit is the "pre-act time" in minutes

and they print the line "(psi) per (psi per min) = min". Check it. S · y is in psi, so $$S\,y'$$ is in psi for each minute. The pre-act term is in psi. A number of psi divided by a number of psi for each minute is a number of minutes. So T is a time, although nothing in the instrument waits.

**What the time means.** Take S out of the bracket:

$$p(t) = S\left(y(t) + T\,y'(t)\right)$$

The bracket is the tangent line of lesson 9.1, used as a forecast: where the pen will be T minutes from now if it keeps its present rate. A controller with pre-act answers the forecast and not the present reading. The paper says this with a picture, its Fig. 6. A pen moves away at a steady rate, so that the proportional response alone rises by 1 psi every minute. With a pre-act time of 1 minute the output runs 1 psi higher. With a pen twice as fast, it runs 2 psi higher. In both cases the line with pre-act is the line without it, one minute early. That is Step 4 read sideways: lifting a line of slope m by T · m is the same as moving it T to the left, whatever m is. The lead does not depend on the speed of the pen. For a pen that moves at a steady rate the forecast is exact.

For any other pen it is a tangent line, good for a while, as lesson 9.1 said. The authors report both outcomes. On some applications the improvement was remarkable, and then:

> On other applications it appeared to be worse than useless.

This lesson can name two reasons. A forecast along the tangent line fails when T is long against the time in which the rate itself changes. And a pen that jitters has a large derivative even when the temperature goes nowhere, so the valve is thrown about by the jitter. A third limit is in the paper, and it is Step 6: pre-act "ceases to act when the pen becomes stationary". A pen that has settled an inch from where it should be has the derivative 0, and a response that sees only the derivative does nothing about it.

**A derivative read off a curve.** How large should S be? The authors' answer needs one experiment. With the controller switched off, change the pressure on the valve by a fixed amount ΔF and leave it. The pen first does nothing, then moves faster and faster, then slower, and levels off at a new height. They call this S-shaped record the reaction curve, and take two numbers from it:

> The "reaction rate" (R), i.e., the maximum rate at which the pen moves occurs at the point of inflection in the reaction curve. A line drawn tangent to this point intersects the initial pen position a certain length of time after the change in valve position. This time we will call the "lag" (L) of our control circuit

R is the highest value that the derivative of the curve reaches. The point of inflection is the place where the curve is steepest, and lesson 9.10 takes that name up. L comes from the tangent line at that place: follow it down to the height at which the pen started, and read the time. Followed further, to the time 0, the tangent line is R · L below the start, because it falls at the rate R for L minutes. The rule is one line: set the sensitivity to ΔF divided by R · L. It is meant for a controller that has the proportional response alone.

For the curve in their Fig. 8 they give ΔF = 1.7 psi, R = 1.7 inches a minute and L = 0.2 minutes. So R · L = 0.34 inches, and

$$S = \frac{1.7}{0.34} = 5 \text{ psi for each inch}$$

They had tuned this very process by hand earlier in the paper, in many trial runs, and the prediction can be held against what they found. Divide R by ΔF to get the rate for each psi of valve change, R₁ = 1 inch a minute. Their other rules then predict:

- A good sensitivity is 1 / (R₁L). That predicts 5, and 5 psi for each inch is the setting whose curves they had picked as good.
- The sensitivity at which the loop swings for ever is 2 / (R₁L). That predicts 10, and they had measured 10.
- The period of that swing is about 4L. That predicts 0.8 minutes, and their chart shows "about 0.8 min".
- The best pre-act time is 0.5L. That predicts 0.1 minutes, and 0.1 is the setting they had arrived at.

One tangent line on one curve gives what took them a series of experiments. The first three lines are three separate agreements. The fourth is not independent of the third, because the rule 0.5L was made from the period.

**Your curve.** A kiln, with the controller off. At the time 0 the pressure on the gas valve is raised by ΔF = 2 psi. The pen is read every half minute, in inches above its old position:

| minutes | inches | minutes | inches |
| --- | --- | --- | --- |
| 0 | 0 | 3.5 | 1.24 |
| 0.5 | 0.01 | 4 | 1.49 |
| 1 | 0.09 | 4.5 | 1.73 |
| 1.5 | 0.24 | 5 | 1.94 |
| 2 | 0.45 | 5.5 | 2.13 |
| 2.5 | 0.70 | 6 | 2.29 |
| 3 | 0.97 | 10 | 2.89 |

Find R, L and the sensitivity that the rule recommends. Then give the pre-act time.

<details class="check" markdown="1">
<summary>Solution</summary>

The rate in each half minute is the rise divided by 0.5, which is twice the rise:

| from | rate | from | rate |
| --- | --- | --- | --- |
| 0 | 0.02 | 2.5 | 0.54 |
| 0.5 | 0.16 | 3 | 0.54 |
| 1 | 0.30 | 3.5 | 0.50 |
| 1.5 | 0.42 | 4 | 0.48 |
| 2 | 0.50 | 4.5 | 0.42 |

The rate climbs to 0.54 inches a minute, holds it in the two intervals on either side of the 3-minute mark, and falls. Each of these rates belongs to the middle of its interval, as lesson 9.1 found, so the steepest place lies between 2.75 and 3.25 minutes: at 3 minutes, where the pen stands at 0.97. The symmetric quotient there agrees: (1.24 − 0.70) / 1 = 0.54. So R = 0.54 inches a minute.

The tangent line at that place is y = 0.97 + 0.54 (t − 3). It is at the starting height 0 when t − 3 = −0.97 / 0.54 = −1.8, at t = 1.2. So L = 1.2 minutes. And R · L = 0.54 · 1.2 = 0.65 inches.

$$S = \frac{\Delta F}{R \cdot L} = \frac{2}{0.65} = 3.1 \text{ psi for each inch}$$

The pre-act time is 0.5 · L = 0.6 minutes. It does not go with the 3.1, which is for the proportional response alone. With all three responses of the paper in use, pre-act among them, the authors raise the sensitivity to between 1.2 and 2 times that value. The loop would swing with a period of about 4 · 1.2 = 4.8 minutes at the sensitivity 6.2, twice the recommended one.

{% include figure.html name="fun-reaction" caption="The reaction curve of the kiln with its readings, and the tangent line at the steepest place. The line passes the starting height 1.2 minutes after the valve was moved, and at the time 0 it is 0.65 inches below the start." %}

How sure is this? Each reading is rounded to a hundredth of an inch, so a rise over half a minute is uncertain by a hundredth, and its rate by 0.02. With R between 0.52 and 0.56 the lag comes out between 1.13 and 1.27 minutes. The rule does not need more: the authors call their own settings approximate throughout.

</details>

**A curve that never levels off.** One sentence of the paper leads back to the water tower:

> On some applications, notably liquid-level control, the curve may come to a maximum slope and continue indefinitely (or until the tank runs over).

Open the inlet of a tank a little further, and the level does not move to a new height and stop. It rises at a new rate, for good. The valve sets the derivative of the level and not the level, which is the sentence under the operator's ruler: net flow equals floor area times slope. The method survives this. It uses only R and L, the top of the derivative and one tangent line, and both exist for such a curve too.

**What to take from it.** A derivative as a function appears here twice, once as a signal that a machine computes without pause and once as a graph whose highest point is the number an engineer needs. Both times the unit said what the thing was. And the authors know what their two numbers leave out. R and L, they write, are

> only a rough measure of the entire re-action curve, telling nothing about its shape before and after the point of inflection, but they give enough of the story

(The hyphen in "re-action" is a line break of the print that the transcription kept.) One value of a derivative and one tangent line stand for a whole curve. That is a decision about what to forget, made in the open, and the four agreements above show that it was a good one for this process.

## In code

Optional. Nothing later depends on it.

The program treats a derivative as a function in three ways. It tabulates the slope of x³ − 3x by symmetric quotients, next to the formula 3x² − 3 of Step 1. It looks for the places where the slope changes sign and closes in on them by halving, as lesson 8.7 did for zeros. And it goes the way of Step 6: from the slopes and one value back to the function, walking along the slope in small steps.

```python
"""A derivative as a table, its zeros, and a function rebuilt from it."""


def f(x):
    return x**3 - 3 * x


def slope(g, x, h=1e-5):
    """The symmetric quotient of g at x: its derivative, nearly."""
    return (g(x + h) - g(x - h)) / (2 * h)


def zero_between(g, a, b, rounds=40):
    """Halve [a, b], on which g changes sign, until the zero is caught."""
    for _ in range(rounds):
        m = (a + b) / 2
        if g(a) * g(m) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2


def rebuild(rate, x0, y0, x1, n):
    """Walk from (x0, y0) to x1 in n steps, each along its starting slope."""
    step = (x1 - x0) / n
    x, y = x0, y0
    for _ in range(n):
        y += rate(x) * step
        x += step
    return y


if __name__ == "__main__":
    def df(x):
        return slope(f, x)

    print("    x     f(x)    slope   3x^2 - 3")
    xs = [round(-2.1 + 0.3 * k, 1) for k in range(15)]
    for x in xs:
        print(f"{x:5.1f} {f(x):8.3f} {df(x):8.3f} {3 * x * x - 3:8.3f}")

    print()
    print("where the slope changes sign")
    for a, b in zip(xs, xs[1:]):
        if df(a) * df(b) < 0:
            z = zero_between(df, a, b)
            kind = "hilltop" if df(a) > 0 else "valley"
            print(f"  between {a:4.1f} and {b:4.1f}: {kind:7s}"
                  f" at x = {z:7.4f}, f(x) = {f(z):7.4f}")

    print()
    print("f(2) rebuilt from f(0) = 0 and the slopes; the true value is 2")
    print("  steps   rebuilt     error")
    for n in (10, 100, 1000, 10000):
        y = rebuild(df, 0.0, 0.0, 2.0, n)
        print(f"{n:7d} {y:9.5f} {y - 2:9.5f}")
```

```text
    x     f(x)    slope   3x^2 - 3
 -2.1   -2.961   10.230   10.230
 -1.8   -0.432    6.720    6.720
 -1.5    1.125    3.750    3.750
 -1.2    1.872    1.320    1.320
 -0.9    1.971   -0.570   -0.570
 -0.6    1.584   -1.920   -1.920
 -0.3    0.873   -2.730   -2.730
  0.0    0.000   -3.000   -3.000
  0.3   -0.873   -2.730   -2.730
  0.6   -1.584   -1.920   -1.920
  0.9   -1.971   -0.570   -0.570
  1.2   -1.872    1.320    1.320
  1.5   -1.125    3.750    3.750
  1.8    0.432    6.720    6.720
  2.1    2.961   10.230   10.230

where the slope changes sign
  between -1.2 and -0.9: hilltop at x = -1.0000, f(x) =  2.0000
  between  0.9 and  1.2: valley  at x =  1.0000, f(x) = -2.0000

f(2) rebuilt from f(0) = 0 and the slopes; the true value is 2
  steps   rebuilt     error
     10   0.84000  -1.16000
    100   1.88040  -0.11960
   1000   1.98800  -0.01200
  10000   1.99880  -0.00120
```

The first table needs no formula for the derivative, and the program finds the hilltop and the valley without one. That is how the highest and lowest places of a function are found when it is given as a program and not as an expression.

The last table is Step 6 with a price tag. Each step follows the tangent line at its start, and the curve bends away from that line a little, always to the same side here. The small misses add up. With ten times as many steps the total miss is ten times smaller, which is slow: four more digits of f(2) cost ten thousand times the work. Stage 10 is about doing this well.

**Your turn.** The water works have lost the level record of the tower and kept the nine net flows of the opening: −2, −20, 10, 20, −10, −20, 10, 0 and 15 cubic metres an hour, beginning at the hours 0, 5, 7, 8, 11, 16, 17, 19 and 21. Use `rebuild` to print the level at the hours 5, 7, 11, 17, 21 and 24, starting from 4.00 metres on a floor of 50 square metres. Then make two mistakes on purpose. First start from 4.10 in place of 4.00. Second, let the flow meter read 0.5 cubic metres an hour too high all day. Which mistake keeps its size, and which grows?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
FLOWS = [(0, -2), (5, -20), (7, 10), (8, 20), (11, -10),
         (16, -20), (17, 10), (19, 0), (21, 15)]   # from this hour on, m^3/h


def flow(t, offset=0.0):
    """Net flow into the tank at the hour t, plus the meter's offset."""
    now = FLOWS[0][1]
    for start, value in FLOWS:
        if t >= start:
            now = value
    return now + offset


def level(t, start=4.00, offset=0.0):
    """The level at the hour t: walk along the slope, flow / 50."""
    return rebuild(lambda u: flow(u, offset) / 50, 0.0, start, t, 4 * t)


print("hour   level   start 4.10   meter + 0.5")
for t in (5, 7, 11, 17, 21, 24):
    print(f"{t:4d} {level(t):7.2f} {level(t, 4.10):10.2f}"
          f" {level(t, 4.00, 0.5):12.2f}")
```

```text
hour   level   start 4.10   meter + 0.5
   5    3.80       3.90         3.85
   7    3.00       3.10         3.07
  11    4.40       4.50         4.51
  17    3.00       3.10         3.17
  21    3.40       3.50         3.61
  24    4.30       4.40         4.54
```

The second column is the lost record, to the centimetre. The flows are constant over each stretch, so every step along the slope is exact, and nothing adds up.

A wrong start stays a wrong start: the third column is 0.10 above the second in every row. That is the constant that a derivative forgets. A wrong rate grows. A meter that reads 0.5 too high adds 0.5 / 50 = 0.01 metres of level in every hour: 0.05 after 5 hours and 0.24 after a day, and the rebuilt level ends at 4.54, above the 4.40 at which the pump switches off. Whoever rebuilds a quantity from its rate of change, a position from speeds, a stock from daily movements, an account from payments, lives with both: the start cannot be recovered from the rates at all, and every steady error in the rates grows with the time.

</details>
