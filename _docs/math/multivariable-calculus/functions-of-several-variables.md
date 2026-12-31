---
title: "Functions of Several Variables"
description: "A school in the far north needs one line on a wall chart that tells when the children stay inside. You learn to read a formula with two letters as a landscape: hold one letter still and get a curve, cut at one height and get a line on a map. With that you find the safe water of a lake whose level drops, choose the settings of a camera, see why nobody can lay a water pipe with a hiking map, and find out what a cut through a landscape can hide. In the paper somebody draws maps of a land with a million directions."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/symmetric-matrices-and-quadratic-forms/
  - /math/functions/reading-a-graph/
  - /math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/
next:
  - /math/multivariable-calculus/partial-derivatives/
---

## The problem

A school in the far north has a rule for the long break. When it feels like −20 degrees or colder outside, the children stay in.

*Feels like*: the thermometer alone does not decide this. Wind carries the warm layer of air away from your skin, and so a windy day at −10 can bite harder than a calm one at −15. In 2001 the weather services of Canada and the United States agreed on a formula. With the air temperature T in degrees Celsius and the wind speed V in kilometres per hour, it feels like

$$\begin{aligned} W ={}& 13.12 + 0.6215\,T \\[2pt] &- 11.37\,V^{0.16} + 0.3965\,T\,V^{0.16} \end{aligned}$$

This morning the thermometer shows −12, and the weather station reports a wind of 25 kilometres per hour. In or out?

You can put the two numbers in. The power is 1.6737, so W = 13.12 − 7.46 − 19.03 − 7.96 = −21.3. In.

But the teacher on duty has ten minutes for a coffee, and no wish to spend them with a calculator. She asks for something on the wall: a chart on which she finds the thermometer on one side, the wind on the other, and sees the answer at once.

**Can a formula with two letters be turned into one picture? What does a single line on such a picture say, and what does it leave out?**

Behind this small question stands a large one. So far a function took in one number, and its graph was a curve. Most things in the world depend on two numbers, or ten, or a million. What becomes of the graph?

## Building the idea

### Step 1: Two numbers in, one number out

A **function of two variables** is a rule that takes a pair of numbers and gives back one number. Nothing else is new. The feeling of cold is

$$W(T, V)$$

and W(−12, 25) = −21.3. The order counts: W(25, −12) would be a hot day with a negative wind, and that has no meaning.

The set of pairs that may be put in is the **domain**, as in lesson 3.1. For one variable it was a piece of a line. For two variables it is a piece of the plane, because a pair of numbers is a point. Here it is

$$T \le 10 \quad\text{and}\quad V \ge 5$$

The formula was fitted to volunteers in a cold wind tunnel, and the weather services use it only for wind of about 5 kilometres per hour or more. Does it matter? Put in calm air at 0 degrees, V = 0. You get W = 13.12. In still air at 0 degrees it would feel like a mild 13 degrees. *The formula does not warn you when you leave its domain. It answers, and the answer is nonsense.*

### Step 2: Hold one letter still

You know how to deal with functions of one letter. So make one out of W: pick a wind and keep it. At V = 20 the power is 1.615, and the formula becomes

$$W = 1.26\,T - 5.24$$

a straight line. Such a cut is called a **slice**. This one says: at this wind, one degree less on the thermometer feels like 1.26 degrees less.

Now hold the temperature at −10 and let the wind grow:

| wind | 10 | 20 | 30 | 40 | 60 |
| --- | --- | --- | --- | --- | --- |
| feels like | −15 | −18 | −20 | −21 | −23 |

It falls fast at first and then more and more slowly. The first light wind does most of the harm.

{% include figure.html name="mv-slices" caption="Left: the temperature is held still, and the wind moves. Each curve is one slice. Right: the wind is held still, and the slices are straight lines, steeper for the stronger wind." %}

Every slice is an ordinary graph from Stage 3, and there are as many as you like, for each letter. *A function of two letters is a whole family of curves, in two ways.*

### Step 3: All slices together are a landscape

Set the slices up one behind the other. For every point (x, y) of the ground, go up by f(x, y), and mark the point (x, y, f(x, y)) in space. All these points form a **surface**. It is the graph of the function, a landscape above a floor.

{% include figure.html name="mv-surface" caption="Left: a hill as a surface, with four lines on it that each stay at one height. Right: the same lines, seen from straight above. The map is flat, and the numbers on it bring back the height." %}

A drawing like the one on the left looks good. But try to read a height from it. You can't, and the back of the hill is hidden as well. For work, one needs the picture on the right.

### Step 4: Cut at one height

The makers of maps have had an answer for more than two hundred years. Ask which points have one given height, and draw them as a line on the map. Such a line is called a **contour line** or **level curve**. It is the set of all (x, y) with

$$f(x, y) = c$$

for a fixed number c. The line lies in the plane of the inputs, not up on the hill.

That is what the school needs. Which weather feels like exactly −20? Set W = −20 and solve for T:

$$T = \frac{-20 - 13.12 + 11.37\,V^{0.16}}{0.6215 + 0.3965\,V^{0.16}}$$

| V | 5 | 10 | 20 | 30 | 40 | 60 |
| --- | --- | --- | --- | --- | --- | --- |
| T | −16.2 | −14.0 | −11.7 | −10.4 | −9.4 | −8.1 |

Draw these six points, join them, and the chart is finished.

{% include figure.html name="mv-chill" caption="The chart for the wall. Below the middle line it feels colder than −20, and the children stay in. The dot is this morning: −12 degrees and a wind of 25. The lowest line, −28, is the one from which bare skin can freeze within half an hour." %}

*One line replaces the formula.* Every point below it is a cold day, every point above it a day for the yard. The chart also shows something that the formula hides: at −8 and warmer the children always go out, whatever the wind does (up to 60), and at −17 and colder they never do, as soon as there is a wind of 5. Between the two the wind decides. (In calm air −17 feels like −17, and they may go out. The chart is silent there, because the formula begins only at a wind of 5.)

### Step 5: What the lines say

Draw contours for heights in equal steps, say every 5 degrees or every 10 metres. Then the map tells you more than where the lines are.

- **Lines close together: steep. Lines far apart: gentle.** Between two neighbours the height changes by the same amount, so the shorter the way, the steeper.
- **Lines of different heights never meet.** A point has one height, not two. (A single line may cross itself. You will see it at each pass.)
- **Closed rings** surround a top or a hollow. Which of the two? The lines alone do not say. You need the numbers.

Some landscapes come back again and again. Learn to see them from the formula:

{% include figure.html name="mv-gallery" caption="Six maps with equal steps of height. Top: a slope, a bowl, a cone. Bottom: a saddle, a gutter, and two hills with a pass between them." %}

- **x + 2y** gives straight lines, all parallel and equally far apart. The land is a tilted board, a **plane**.
- **x² + y²** depends only on the distance from the middle, so its lines are circles. The heights 1, 2, 3, 4 have the radii 1, 1.41, 1.73, 2. The rings crowd together, because a bowl gets steeper outwards.
- **√(x² + y²)** is the distance itself. Again circles, but equally spaced. This is a cone, with a sharp tip.
- **xy** is positive in two opposite corners and negative in the other two. It is the saddle of lesson 12.14. Its line of height 0 is a cross, both axes together.
- **(x + y)²** depends only on the sum x + y. Along x + y = const nothing changes. It is a gutter.

*Ask what the formula really depends on.* If two letters enter only through one combination, the contour lines are made of the lines of that combination. (Several of them may share one height: (x + y)² = 4 is x + y = 2 *and* x + y = −2.)

### Step 6: Look along any line

The slices of Step 2 ran along the axes. But you may cut anywhere. Start at a point, walk in a straight line, and write down the height after each step t. For f(x, y) = xy, start at (0, 0) and walk along (1, 1), that is, x = t and y = t:

$$g(t) = f(t, t) = t^2$$

A valley. Now walk along (1, −1): g(t) = −t², a hill. And along both axes you get g(t) = 0, flat ground. Four walks through the same point, and three different stories.

Turn the cut yourself.

{% include viz.html type="function-plot" family="knife" %}

Choose the pass, put the cut through the middle, and turn it. *The profile changes from hill to valley, and in between it is almost flat.* Then choose the two hills. Find a cut that shows only one of them, and a cut that shows a hill where there is no top at all.

### Step 7: Three letters and more

With three inputs, say the temperature at each point (x, y, z) of a room, a graph would need four directions. Nobody can draw it. But a set of one height can still be drawn. It is now a surface, a **level surface**. For x² + y² + z² = c it is a sphere, and for 2x − y + 3z = c a plane, by lesson 12.3.

With more letters than that, all pictures end, and the slices remain. Hold all letters still but one, or but two. Or walk along a line: from the point **a** in the direction **d**, both lists of numbers from Stage 12, and draw

$$g(t) = f(\mathbf a + t\,\mathbf d)$$

This is one number in and one number out, however many letters f has. *It is the most useful trick of this whole stage.* The paper at the end of this page does it with a million letters.

### Step 8: What the slices can hide

Is a function harmless when all its slices are? Look at

$$f(x, y) = \frac{xy}{x^2 + y^2}$$

with the value 0 at the origin, where the fraction has no meaning. Along the x-axis it is 0 everywhere. Along the y-axis, 0 too. Two slices, as smooth as they can be.

Now come in along the diagonal y = x. The value is $$\tfrac{x^2}{2x^2} = \tfrac12$$, all the way to the origin, and there it drops to 0. Along y = −x it is −½. *Around the origin the land has all heights between −½ and ½ at once, as close to the origin as you please.*

So for two letters, **continuous** has to mean more than "each slice is continuous". It means what lesson 8.8 said, with a disc in place of an interval: for every tolerance there is a disc around the point in which all values of f stay within the tolerance of the value in the middle. All of them, from every side, on every path.

There is a good test. Write x = r cos θ and y = r sin θ, as in lesson 6.13. Then r is the distance from the origin, and the question is what happens as r goes to 0, whatever θ does:

$$\begin{aligned} \frac{xy}{x^2 + y^2} &= \cos\theta\,\sin\theta \\[4pt] \frac{x^2y}{x^2 + y^2} &= r\cos^2\theta\,\sin\theta \end{aligned}$$

In the first the r has gone. The value depends on the direction and not on the distance, and so there is no limit. In the second it is at most r in size, whatever the angle. It goes to 0 from all sides at once.

Sums, products and compositions of continuous functions are again continuous, for the same reasons as in lesson 8.7, and so are quotients where the denominator is not 0. You have to look closely only at the places where a formula breaks.

## Where the formula comes from

Everything in Step 5 rests on short arguments. They are worth knowing, because they also say what a map does *not* promise.

**Two lines never meet.** Suppose a point lies on the line of height 500 and on the line of height 520. Then f has two values there. A function has one.

**What lies between the lines.** Let f be continuous, and let somebody walk from A to B without stepping on a line. The heights drawn are 500, 520, 540 and so on. Claim: on the whole walk the height stays between two neighbouring lines, say between 500 and 520. The height along the walk is a continuous function of time. If it were 510 at one moment and 530 at another, then by the intermediate value theorem of lesson 8.7 it would be 520 at a moment in between, and at that moment the walker stands on the line. So a map with lines every 20 metres guarantees the height *up to 20 metres*, and nothing better. What the ground does in between is not on the map.

**Slope from the spacing.** Take a tilted board, f = ax + by + c. The line of height k is ax + by = k − c, and the line of height k + h is ax + by = k + h − c. By lesson 12.3 two such lines are parallel, with the distance

$$s = \frac{h}{\sqrt{a^2 + b^2}}$$

Going straight across, you climb h on a way of length s. So the slope is

$$\frac hs = \sqrt{a^2 + b^2}$$

For the board x + 2y it is √5 = 2.24, more than either slice shows: 1 along x and 2 along y. The steepest way lies between the axes. For other landscapes this is true nearly, for lines that are close to each other. Lesson 13.3 makes it exact.

**One combination.** Suppose f(x, y) = g(u(x, y)), where u is a simpler function of the two letters. If two points have the same u, they have the same f. So on every contour line of u the height f does not change. That is why x² + y², $$e^{-(x^2 + y^2)}$$ and $$\tfrac{1}{1 + x^2 + y^2}$$ all have the same circles on their maps. Only the numbers beside the circles differ.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A function of two letters is a height above a map. Hold one letter still: a curve. Hold the height still: a line on the map. Walk along a line: a profile. If you meet a formula with many letters, ask three things. What does it depend on? Along which paths does nothing change? And which walk have I not tried yet?
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The lake that sinks

A reservoir in the hills has the shape of an oval bowl. With x (east) and y (north) in hundreds of metres from the deepest point, its depth in metres is, when it is full,

$$d(x, y) = 20 - 0.8x^2 - 3.2y^2$$

A passenger boat needs 2 metres of water, and the owner wants 1 metre to spare. By the end of a dry summer the level is 5 metres lower.

**Asked.** Where is the shore when the lake is full, and where in autumn? Where may the boat go in autumn? And can it still make its usual trip straight from west to east, 100 metres north of the deepest point?

**Plan.** Every question is of one kind: where is the depth at least so much? So each answer is bounded by a contour line of d. The lines have the form 0.8x² + 3.2y² = const, and by lesson 5.12 they are ellipses.

**Work.** *The shore when the lake is full* is the line d = 0:

$$0.8x^2 + 3.2y^2 = 20$$

With y = 0 it gives x² = 25, so x = ±5. With x = 0 it gives y² = 6.25, so y = ±2.5. The lake is 1,000 metres long and 500 metres wide.

*Autumn.* The water is 5 metres lower everywhere. So the shore is now where the full lake was 5 metres deep, the line d = 5. That gives x² = 15 : 0.8 = 18.75 and x = ±4.33, and y² = 15 : 3.2 and y = ±2.17. *You do not need a new map for each level. The new shore was already on the old map.*

*The boat in autumn* needs 3 metres of water, and so 8 metres on the map of the full lake:

$$0.8x^2 + 3.2y^2 \le 12$$

The half-axes are √15 = 3.87 and √3.75 = 1.94. The boat has to stay inside an oval that reaches 387 metres to the east and to the west, and 194 metres to the north and to the south.

*The usual trip* runs along y = 1. This is a slice:

$$d(x, 1) = 16.8 - 0.8x^2$$

It must be at least 8, so x² ≤ 11, and x lies between −3.32 and 3.32. The trip can begin 332 metres west of the middle and end 332 metres east of it.

{% include figure.html name="mv-lake" caption="The map of the full lake, with depths every 5 metres. The dashed line is the limit for the boat in autumn, and the arrow is its trip." %}

**Close.** Test one point with the formula. At the end of the trip, (3.32, 1), the full lake has 20 − 8.82 − 3.2 = 7.98 metres, and 5 less is 2.98. Just at the limit, as it should be.

Now look at the spacing. Along the x-axis the depths 20, 15, 10, 5 and 0 lie at 0, 250, 354, 433 and 500 metres. The gaps are 250, 104, 79 and 67 metres. The bottom is flat in the middle and steep near the shore. To the north all these gaps are half as long, so there the shore is twice as steep. A good bathing place is on the east or on the west side.

### Example 2: Your move. The right light

How much light falls onto the sensor of a camera? The light comes through a hole in the lens, and it comes for a short time t. The size of the hole is given by the *f-number* N. A large N means a small hole, because the diameter is the focal length divided by N. The area goes with the square of the diameter. So the amount of light is, up to a fixed factor for the scene,

$$L(N, t) = \frac{t}{N^2}$$

For a dancer on a stage a test shot was well exposed at N = 4 and t = 1/256 second. Do each part before you open it.

- (a) Which times go with N = 2, 2.8, 5.6 and 8, if the light shall stay the same? (Take 2.8² = 8 and 5.6² = 32, as the makers of lenses do.)
- (b) The contour lines of L are curves t = cN². On a chart whose axes are marked with the logarithms to base 2 they become something simpler. What?
- (c) The dancer moves fast, and only times of 1/512 second or shorter give a sharp picture. Behind the dancer stands a second one, and both are sharp only with N = 5.6 or more. Is there a setting?
- (d) The camera has a third knob, the sensitivity S, and the picture is well exposed when tS/N² has the right value. S = 1 was the test shot. What now?

<details class="check" markdown="1">
<summary>Part (a): stay on the line</summary>

The test shot has L = (1/256)/16 = 1/4096. So t = N²/4096.

N = 2: 4/4096 = 1/1024. N = 2.8: 8/4096 = 1/512. N = 5.6: 32/4096 = 1/128. N = 8: 64/4096 = 1/64.

All five settings give an equally bright picture. *They are one contour line, and the pictures differ in everything else*: what is blurred by movement, and what is blurred by distance.

</details>

<details class="check" markdown="1">
<summary>Part (b): take logarithms</summary>

Let a be the logarithm of N and b the logarithm of t, both to base 2. Then the logarithm of L is

$$\log_2 L = b - 2a$$

a tilted board. Its lines are straight, all parallel, with the slope 2: b = 2a + const. Twice the light is one unit higher. So all lines for "twice as bright", "four times as bright" have the same distance from each other. A power law with two letters becomes a plane on log axes, just as in lesson 4.7 a power law with one letter became a straight line.

</details>

<details class="check" markdown="1">
<summary>Part (c): a corner that the line misses</summary>

Allowed are t ≤ 1/512 and N² ≥ 32. This is a corner region of the chart. The brightest setting in it is the corner itself, the longest time and the largest hole:

$$L = \frac{1/512}{32} = \frac{1}{16384}$$

This is a quarter of the 1/4096 that the picture needs. Every other allowed setting is darker still. So there is no such setting. The line of the right brightness does not enter the region.

</details>

<details class="check" markdown="1">
<summary>Part (d): the third knob moves the line</summary>

With S = 4 the condition is t/N² = 1/16384. Now the contour line runs exactly through the corner: N = 5.6 and t = 1/512. It is the only setting that satisfies both wishes. With S = 8 the line passes through the region, and there is a choice again. (A high sensitivity makes the picture grainy, so nothing is free.)

With three letters the well-exposed settings form a surface. Turning the knob S moves you from one slice of that surface to the next.

**Check.** S t/N² = 4 · (1/512)/32 = 4/16384 = 1/4096, the value of the test shot.

</details>

{% include figure.html name="mv-light" caption="The chart of Example 2, with an axis for the hole and one for the time, each step a factor of 2 in light. The lines join settings of equal brightness. The shaded corner is what the picture with two dancers allows, and the line through the test shot passes it by." %}

### Example 3: Off the usual path. The spring above the hut

A mountain hut wants water from a spring. The spring lies 400 metres away. A sign there says 748 metres above the sea, and the hut lies at 742. The builders want a pipe in which the water runs down by itself: a straight trench, a pipe with a steady fall, one metre under the ground at both ends. They dig down to 2 metres, but not deeper.

They look at the hiking map. It has a line every 10 metres. Between the spring and the hut there is no line at all.

**Asked.** Can the pipe be laid like this?

**The wrong turn.** "No line between them, so the ground is almost flat. It goes down by 6 metres on 400, that is 1.5 centimetres per metre. The pipe goes down by just as much. We dig one metre deep all the way." The material is ordered.

**What went wrong.** The map promises that the height stays between 740 and 750 on the whole way, because no line is crossed. It promises nothing else. Within these 10 metres the ground may do what it likes, and a trench of one metre cares about every single metre.

**How to notice.** Compare two numbers: the step between the lines, 10 metres, and the accuracy that your question needs, about 1 metre. *If the step is larger than what you need to know, the map cannot answer.* An empty piece of map is not flat land. It is land about which the map is silent.

**The right way.** Measure the slice. The builders take a level and write down the height every 50 metres. The pipe would start at 747 and end at 741, so it falls by 0.75 metres on each piece:

| way | ground | pipe | depth |
| --- | --- | --- | --- |
| 0 | 748.0 | 747.00 | 1.00 |
| 50 | 745.5 | 746.25 | −0.75 |
| 100 | 743.0 | 745.50 | −2.50 |
| 150 | 741.0 | 744.75 | −3.75 |
| 200 | 740.5 | 744.00 | −3.50 |
| 250 | 741.5 | 743.25 | −1.75 |
| 300 | 744.5 | 742.50 | 2.00 |
| 350 | 745.0 | 741.75 | 3.25 |
| 400 | 742.0 | 741.00 | 1.00 |

For more than half of the way the pipe would hang in the air, up to 3.75 metres high, and near the hut it would lie more than 3 metres deep. The plan is dead.

{% include figure.html name="mv-pipe" caption="The profile between the spring and the hut. The dashed line is the planned pipe. Both dotted lines are the only thing that the map says: the ground stays between them." %}

There is a way out, and it is an old one. Water in a *closed* pipe also runs uphill, as long as no point of the pipe lies higher than its beginning. So let the pipe follow the ground, one metre deep. It starts at 747, falls to 739.5 (after 200 metres), climbs again to 744 (after 350 metres) and ends at 741. The high point at 350 metres lies 3 metres lower than the beginning, so the water gets to the hut. At this high point air will collect, and there the builders put a small valve. (The builders have measured only every 50 metres. Before they dig, they walk the line once and look whether a hump between two measured points rises above 748.)

**Close.** Is the profile in agreement with the map? All heights lie between 740.5 and 748. No line is crossed, and so the map was right. It was only asked the wrong question. A map with lines every 10 metres may be used for a question about 100 metres of climbing, and not for one about a trench.

## What people get wrong

- **"The axes look harmless, so the function is harmless."** xy is 0 on both axes and climbs to any height between them. *How to notice:* put in one point where both letters are different from 0, and one where they have opposite signs. If the value surprises you, the slices along the axes have hidden something.
- **Taking a ring for a top.** A closed contour line may surround a hollow just as well. *How to notice:* read the numbers on two neighbouring rings. If the inner number is smaller, you are looking into a hole. If the map has no numbers, you don't know.
- **Taking an empty piece of map for flat land.** It means only that no line is crossed. *How to notice:* look for the step between the lines. Whatever is smaller than the step is invisible.
- **Comparing the spacing on two maps.** Lines that lie close mean steep ground only if the step is the same. *How to notice:* before you compare, turn each map into a number: step divided by distance.
- **Leaving the domain.** A formula with two letters gives a number for almost any pair, for calm air and for a wind of −12. *How to notice:* put in the most extreme pair that you plan to use, and ask whether you believe the answer.
- **Drawing the contour line up on the hill.** The line f = c is a set of *inputs*. It lies on the map. *How to notice:* its points have two coordinates, not three.
- **"Every straight way in gives 0, so the limit is 0."** Problem 11 shows a function that goes to 0 on every straight line and still has no limit. *How to notice:* a proof for a limit must cover all points of a small disc at once. Look for a bound that contains only the distance.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Give the value at the point, and say which points may be put in.

- (a) f(x, y) = √(9 − x² − y²) at (1, 2)
- (b) f(x, y) = ln(x − y) at (3, 1)
- (c) $$f(x, y) = \tfrac{x + y}{x - y}$$ at (3, 1)
- (d) f(x, y) = xʸ for x > 0, at (2, 3) and at (3, 2)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) √(9 − 1 − 4) = 2. The root needs x² + y² ≤ 9. This is the disc of radius 3 around the origin, with its edge. The surface is the upper half of a ball.

(b) ln 2 = 0.693. The logarithm needs x > y: all points below the line y = x, without the line itself.

(c) 4/2 = 2. All points except those on the line y = x.

(d) 2³ = 8 and 3² = 9. The order of the letters matters. Allowed are all x > 0 and any y.

**Check.** In (a) the point (1, 2) lies inside the disc, since 5 ≤ 9. In (b) and (c) 3 is larger than 1, so the point lies below the line.

**Answer:** (a) 2, the disc of radius 3. (b) 0.693, the half-plane y < x. (c) 2, everything except y = x. (d) 8 and 9, all points with x > 0.

</details>

**2.** The figure shows four maps with equal steps of height, all for x and y from −3 to 3. Below are five formulas. Which belongs to which map, and which one is left over?

- (a) x² − y²
- (b) 2x − y
- (c) y − x²
- (d) (x + y)²
- (e) $$\tfrac{1}{1 + x^2 + y^2}$$

{% include figure.html name="mv-match" caption="Four maps without numbers." %}

<details class="check" markdown="1">
<summary>Solution</summary>

Ask of each formula where it does not change.

(b) 2x − y is a tilted board: parallel straight lines, equally spaced, with the slope 2. That is map B.

(c) y − x² = c means y = x² + c. It is one parabola, moved up and down. Map D.

(e) depends only on the distance from the middle: circles. Map A. They crowd together where the hill is steepest, and further out they spread, because the ground flattens.

(a) x² − y² = 0 is the pair of lines y = x and y = −x, and the other heights give hyperbolas. Map C.

(d) would be a set of parallel lines with the slope −1, crowding together away from the line x + y = 0. No map shows this. It is left over.

**Check.** One test point for each pair would settle doubts. For map D, the points (0, 0) and (1, 1) must lie on one line, and indeed 0 − 0 = 1 − 1.

**Answer:** A is (e), B is (b), C is (a), D is (c). The gutter (d) is left over.

</details>

**3.** Let f(x, y) = x²y − y.

- (a) Find the slices y = 1 and y = −1. What kind of curves are they?
- (b) Find the slices x = 1 and x = 2.
- (c) Walk along the diagonal, x = y = t. Where is the profile level?
- (d) Where is f = 0? Draw this contour line.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f(x, 1) = x² − 1, a parabola that opens upwards. f(x, −1) = 1 − x², the same one upside down.

(b) f(1, y) = y − y = 0. Along this line the land is flat, at height 0. f(2, y) = 4y − y = 3y, a straight line with the slope 3.

(c) g(t) = t³ − t. Its derivative is 3t² − 1, and it is 0 at t = ±1/√3 = ±0.577. At −0.577 there is a small hill of height 0.385, and at 0.577 a hollow of depth 0.385.

(d) f = y(x² − 1) = 0 if y = 0 or x = 1 or x = −1. The line of height 0 consists of three straight lines, the x-axis and two parallels to the y-axis. They cut the map into six fields, and the sign changes whenever you step over a line.

**Check.** g(−0.577) = −0.192 + 0.577 = 0.385. And in the field x > 1, y > 0, the point (2, 1) has f = 3 > 0. Its neighbour across the x-axis, (2, −1), has −3.

**Answer:** (a) x² − 1 and 1 − x². (b) 0 and 3y. (c) t³ − t, level at ±0.577. (d) The lines y = 0, x = 1 and x = −1.

</details>

**4.** Describe the contour lines of each function in words, and give the equation for the height c.

- (a) f(x, y) = y/x
- (b) $$f(x, y) = y\,e^{-x}$$
- (c) $$f(x, y) = \lvert x\rvert + \lvert y\rvert$$
- (d) f(x, y) = the larger of x and y

<details class="check" markdown="1">
<summary>Solution</summary>

(a) y = cx, straight lines through the origin. But the origin itself does not belong to any of them, and neither does any other point with x = 0. On this map lines of all heights run towards one point. That is allowed, because they never reach it. f has no value there and no limit.

(b) $$y = c\,e^{x}$$. Each line is an exponential curve. For c = 0 it is the x-axis, for negative c the curves hang downwards.

(c) For c > 0 a square that stands on its corner, with the corners at (±c, 0) and (0, ±c). For c = 0 a single point. For c < 0 nothing.

(d) Points where the larger one is c: an angle with its corner at (c, c). One arm goes straight down from the corner (x = c, y ≤ c), the other goes to the left (y = c, x ≤ c).

**Check.** (d) at (3, −5): the larger is 3, and the point lies on the arm x = 3 with y ≤ 3.

**Answer:** (a) Lines through the origin, without the origin, y = cx. (b) Exponential curves, y = c eˣ. (c) Squares on a corner. (d) Right angles with the corner at (c, c).

</details>

**5.** True or false? Give a reason or an example.

- (a) If all slices parallel to the axes are straight lines, the surface is a plane.
- (b) If two functions have the same curves on their maps, they are the same function.
- (c) If you walk without crossing a line on a map with lines every 10 metres, you climb at most 10 metres in total.
- (d) A contour line can be a single point.
- (e) A contour line can be a whole disc.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. In xy every slice parallel to an axis is a straight line: for y = 3 it is 3x. And the surface is a saddle.

(b) False. x² + y² and its double, or its square, have the same circles. The numbers on the lines are part of the map.

(c) False. Your *height* changes by less than 10 metres from the lowest to the highest point. But you may go up and down as often as you like, and the climbs add up. Many a walker has been surprised by that.

(d) True. x² + y² = 0 holds only at the origin. Tops and the bottoms of hollows are such points.

(e) True. A lake on a hiking map, or a function with a flat piece. For example f = 0 inside the unit circle and x² + y² − 1 outside it. The word "line" describes the usual case only.

**Check.** For (e): at the circle itself both parts give 0, so this function is even continuous.

**Answer:** (a) False. (b) False. (c) False. (d) True. (e) True.

</details>

### In the wild

**6.** A weather map shows the air pressure at sea level. Its contour lines are called *isobars*, and there is one for every 4 hectopascals (hPa). Some hundred metres above the sea the wind blows along the isobars, and the closer they lie, the stronger it is. Over the North Sea the rule for this height is roughly: speed in metres per second = 6.7 times G, where G is the change of pressure in hPa per 100 kilometres, measured straight across the lines.

- (a) In one place neighbouring isobars are 500 kilometres apart, in another 200. How strong is the wind?
- (b) A map from another service shows lines that are 500 kilometres apart as well. But it draws one for every 5 hPa. What is the wind?
- (c) Between a low of 980 hPa and a high of 1,030 lie 1,500 kilometres. How many lines of the first map does the straight way cross, if the pressure rises steadily? What is the wind on average?
- (d) A closed ring carries the number 1012, and nothing is written inside. Low or high?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 4 hPa on 500 km is G = 0.8, so 5.4 metres per second, a gentle breeze. 4 on 200 is G = 2, and the wind is 13.4 metres per second. This is a strong wind, in which umbrellas break.

(b) G = 5 : 5 = 1, so 6.7 metres per second. It is a quarter more than on the first map, although the lines have the same distance.

(c) The lines are the multiples of 4: 980, 984, and so on up to 1,028. The first is the centre of the low itself. That leaves 984 to 1,028, which is (1,028 − 984) : 4 + 1 = 12 lines. On average G = 50 : 15 = 3.33, and the wind is 22 metres per second, a storm.

(d) It can't be decided from the ring. Look at the next line outside. If it says 1008, the pressure rises inwards, and it is a high. If it says 1016, it is a low.

**Check.** 12 lines at a distance of 1,500 : 12.5 = 120 km each. 4 hPa on 120 km is 3.33 per 100 km, as before.

**Answer:** (a) 5.4 and 13.4 metres per second. (b) 6.7. (c) 12 lines, on average 22 metres per second. (d) Not without a second number.

</details>

**7.** A small bakery makes cakes. With x hours of helpers and y hours of the oven in a day, it can make about

$$Q(x, y) = 12\sqrt{xy}$$

cakes. An hour of help costs 20 euros, an hour of the oven 5.

- (a) How many cakes are possible with 4 hours of help and 9 hours of the oven?
- (b) Which other pairs give 72 cakes?
- (c) Which of them is cheapest? (Express the cost with x alone.)
- (d) What happens to Q if both hours are doubled? And if only one is?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 12 · √36 = 72.

(b) √(xy) = 6, so xy = 36. A hyperbola: 2 and 18, 3 and 12, 6 and 6, 12 and 3.

(c) The cost is 20x + 5y with y = 36/x:

$$C(x) = 20x + \frac{180}{x}$$

By lesson 9.12 such a sum is smallest where both parts are equal: 20x = 180/x, so x² = 9 and x = 3. Then y = 12, and the cost is 60 + 60 = 120 euros. The pair of part (a) costs 80 + 45 = 125.

(d) Both doubled: 12√(4xy), exactly twice as many. Only one doubled: 12√(2xy), 1.41 times as many. An hour of the oven without a helper brings little.

**Check.** For the pair (2, 18) the cost is 40 + 90 = 130, for (6, 6) it is 150. Both are more than 120.

On the map the lines of equal cost are straight, 20x + 5y = const. The cheapest one that still reaches the curve of 72 cakes only touches it. Keep this picture for lesson 13.8.

**Answer:** (a) 72. (b) All with xy = 36. (c) 3 hours of help and 12 of the oven, for 120 euros. (d) Twice as many; 1.41 times as many.

</details>

**8.** On a cold beach two fires burn, 6 metres apart. With the fires at (−3, 0) and (3, 0), the warmth that reaches you is, in suitable units,

$$w(x, y) = \frac{1}{(x + 3)^2 + y^2} + \frac{1}{(x - 3)^2 + y^2}$$

one part for each fire.

- (a) How warm is it in the middle, at (0, 0)? One metre from there towards a fire? One metre sideways, at (0, 1)?
- (b) What kind of place is the middle?
- (c) A cat wants the coolest place *between* the fires, on the line that joins them. Where does it lie down? Is this the coolest place on the beach?
- (d) The contour line through the middle has a special shape. Where else does it cross the x-axis? (Put y = 0 and solve w = 2/9.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At (0, 0): 1/9 + 1/9 = 0.222. At (1, 0): 1/16 + 1/4 = 0.3125. At (0, 1): 1/10 + 1/10 = 0.2.

(b) Along the line of the fires it is the lowest point. Sideways it is the highest. So it is a pass, a saddle.

(c) In the middle, with 0.222. It is not the coolest place on the beach: any step sideways is cooler. *Lowest along one cut and lowest in the landscape are two things.*

(d) With y = 0 the two fractions add up to

$$\frac{(x - 3)^2 + (x + 3)^2}{(x^2 - 9)^2} = \frac{2x^2 + 18}{(x^2 - 9)^2}$$

Set this equal to 2/9: 9(x² + 9) = (x² − 9)², so 9x² + 81 = x⁴ − 18x² + 81. This leaves x⁴ = 27x². So x = 0, twice, or x = ±√27 = ±5.20.

The line through the middle is a figure eight. Each loop goes around one fire, and it crosses itself at the pass. Lines of greater warmth are two separate rings. Lines of less warmth are one ring around both fires.

{% include figure.html name="mv-fires" caption="The warmth on the beach. The line through the pass crosses itself. Inside its loops it is warmer than in the middle, outside it is cooler." %}

**Check.** At x = 5.196: 1/8.196² + 1/2.196² = 0.0149 + 0.2074 = 0.222.

**Answer:** (a) 0.222, 0.3125, 0.2. (b) A pass. (c) In the middle, and no. (d) At x = ±5.20.

</details>

**9.** People who take coffee seriously measure two things. The *strength* S says how much of the cup is dissolved coffee, in per cent. The *extraction* E says how much of the powder has gone into the cup, in per cent. If you use r grams of powder for each gram of finished coffee, then S = r · E.

Most people like cups with a strength between 1.15 and 1.35 per cent and an extraction between 18 and 22 per cent. Less extraction tastes sour, more tastes bitter.

- (a) Three cups all have the strength 1.2. They were made with 50, 60 and 80 grams of powder for each kilogram of coffee. Find the extraction of each. Which will taste good?
- (b) On a chart with E to the right and S upwards, what do the lines of equal r look like?
- (c) Which r can lead into the region that most people like at all?
- (d) Your cup is too strong, S = 1.5, and too bitter, E = 24. A friend says: "Take less powder." What does the chart say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) E = S/r. With r = 0.05: 24 per cent, bitter. With 0.06: 20 per cent, good. With 0.08: 15 per cent, sour. *Three cups on one contour line of the strength, and three tastes.* Someone who measures the strength alone cannot tell them apart.

(b) S = rE is a straight line through the origin, with the slope r. The lines of equal r are rays.

(c) The region is a rectangle. The flattest ray that touches it goes through its lower right corner: r = 1.15/22 = 0.0523. The steepest one goes through the upper left corner: r = 1.35/18 = 0.075. So between 52 and 75 grams per kilogram.

(d) r = 1.5/24 = 0.0625, or 62.5 grams. The same ray passes through E = 20 and S = 1.25, almost in the middle of the good region. *So the amount of powder is right.* What has to change is the way along the ray: less extraction, for example with a coarser powder or a shorter time. With less powder and everything else the same, the cup would be weaker, and it would stay bitter.

**Check.** 0.0625 · 20 = 1.25.

**Answer:** (a) 24, 20 and 15 per cent; only the second. (b) Rays from the origin. (c) From 52 to 75 grams per kilogram. (d) Keep the powder, extract less.

</details>

**10.** Under a car park a gas pipe leaks. The gas spreads evenly in all directions through the ground. At the distance s from the leak its concentration is Q/s, where Q tells how strong the leak is. Workers measure at the surface and draw a map. They find circles. In the centre the value is 10, and the circle with the value 5 has a radius of 3.46 metres.

- (a) What are the level surfaces of the concentration under the ground?
- (b) Why are the lines on the surface circles?
- (c) How deep is the leak, and how strong?
- (d) A second leak gives 10 in the centre as well, but the circle of 5 has a radius of 6.9 metres. What is different?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Q/s = c means s = Q/c: spheres around the leak.

(b) The surface of the ground is a plane, and a plane cuts a sphere in a circle. The map is a slice of a function of three letters.

(c) Let h be the depth. In the centre the distance is h, so Q/h = 10. On the circle it is √(h² + 12), because 3.46² = 12, so Q/√(h² + 12) = 5. Divide the first equation by the second:

$$\frac{\sqrt{h^2 + 12}}{h} = 2$$

So h² + 12 = 4h², h² = 4 and h = 2 metres. Then Q = 20.

(d) With 6.9² = 48: h² + 48 = 4h², so h = 4 and Q = 40. The leak is twice as deep and twice as strong. In the centre nobody would notice the difference. *Only the width of the rings tells the depth.* In the same way people look for ore with the map of a field that they can measure only at the surface.

**Check.** For (c): 20/2 = 10, and 20/√16 = 5.

**Answer:** (a) Spheres around the leak. (b) A plane cuts a sphere in a circle. (c) 2 metres deep, Q = 20. (d) 4 metres deep, Q = 40.

</details>

### Stretch

**11.** Let $$f(x, y) = \tfrac{x^2y}{x^4 + y^2}$$, with f(0, 0) = 0.

- (a) Walk to the origin along the line y = kx. What is the limit?
- (b) What happens along the y-axis?
- (c) Walk to the origin along the parabola y = x². What now?
- (d) Is f continuous at the origin? A friend has tested 1,000 directions with a computer and says yes. Where is the mistake in the test?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For k ≠ 0:

$$f(x, kx) = \frac{kx^3}{x^4 + k^2x^2} = \frac{kx}{x^2 + k^2}$$

As x goes to 0, this goes to 0 : k² = 0. For k = 0 the value is 0 all along.

(b) x = 0 gives 0 everywhere.

(c) f(x, x²) = x⁴/(x⁴ + x⁴) = ½. All along the parabola the height is ½, up to the origin.

(d) No. In every disc around the origin, however small, there are points of the parabola, and there f is ½ and not 0. The friend has tested straight lines only. Along each of them f gets small, but *how soon* depends on the line. For flat lines, with small k, it takes longer and longer. The parabola runs in from the side, flatter than every line, and stays always in the region where it has not happened yet. No finite number of directions proves a limit.

**Check.** At (0.1, 0.01) the value is 0.0001/(0.0001 + 0.0001) = ½. On the line y = 0.1x through this very point, f at x = 0.001 is 0.0001/(0.000001 + 0.01) = 0.01.

**Answer:** (a) 0 for every k. (b) 0. (c) ½. (d) No; straight lines are not all the ways in.

</details>

**12.** A program that draws maps knows the heights only at the corners of a grid. In one square, with the corners (0, 0), (1, 0), (0, 1) and (1, 1), the heights are 0, 10, 10 and 0. The program fills the square with

$$f(x, y) = 10\,(x + y - 2xy)$$

- (a) Does this formula fit the four corners?
- (b) Show that f = 5 − 5(2x − 1)(2y − 1).
- (c) Find the lines of height 4 and of height 6. Which corners does each cut off?
- (d) Another program has the same four heights. It draws the line of height 5 as two separate curves around the high corners. Is it wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (0, 0): 0. (1, 0): 10. (0, 1): 10. (1, 1): 10(2 − 2) = 0. Yes.

(b) (2x − 1)(2y − 1) = 4xy − 2x − 2y + 1. Minus five times this, plus 5, is −20xy + 10x + 10y. That is f.

(c) Height 4: (2x − 1)(2y − 1) = 0.2. Both factors have the same sign, so the points lie near (0, 0) and near (1, 1). The lines cut off the two *low* corners. The high corners are joined by a strip of land above 4.

Height 6: (2x − 1)(2y − 1) = −0.2. Opposite signs: the lines cut off the two *high* corners. The low corners are joined.

At height 5 one factor must be 0. The line is a cross through the middle of the square, and there is the pass.

(d) No. Four corner heights do not say how the land runs between them. If the pass in the middle is a bit lower than 5, the high corners are islands. If it is a bit higher, they are joined by a ridge. The four numbers allow both. *A computer has to decide something here, and the picture does not show that it has guessed.* Only a measurement in the middle of the square would tell.

{% include figure.html name="mv-square" caption="One square, four corner heights, and two ways to draw the line of height 5. The numbers at the corners fit both." %}

**Check.** The middle has the height 10(1 − 0.5) = 5. This is also the average of the four corners.

**Answer:** (a) Yes. (b) Multiply out. (c) 4 cuts off the low corners, 6 the high ones. (d) No, both are possible.

</details>

**13.** When do two influences simply add up? Say that f has the form f(x, y) = g(x) + h(y).

- (a) Show that then f(a, p) + f(b, q) = f(a, q) + f(b, p), for any two values a, b of x and any two values p, q of y.
- (b) A table gives the monthly rent of flats in euros, by size and by district. For 50 square metres it is 600 in the west and 750 in the east, for 80 square metres 900 and 1,110. Do size and district simply add up?
- (c) Show the other direction: if the equation in (a) holds for all values, then f has the form g(x) + h(y). (Fix one pair, say x = 0 and y = 0.)
- (d) The feeling of cold: at 0 degrees, a wind of 20 gives −5.2 and a wind of 60 gives −8.8. At −20 degrees it is −30.5 and −36.5. What does this say about wind and cold together?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The left side is g(a) + h(p) + g(b) + h(q). The right side is g(a) + h(q) + g(b) + h(p). These are the same four numbers.

(b) 600 + 1,110 = 1,710, and 750 + 900 = 1,650. Not equal. The district adds 150 euros for the small flat and 210 for the large one. So the two influences do not add up. Do they multiply? 750 : 600 = 1.25 and 1,110 : 900 = 1.233. Nearly, but not exactly.

(c) Take b = 0 and q = 0 in the equation, with a = x and p = y. Then f(x, y) + f(0, 0) = f(x, 0) + f(0, y), and so

$$f(x, y) = \bigl[f(x, 0) - f(0, 0)\bigr] + f(0, y)$$

The bracket depends on x alone, and the last term on y alone. So g and h are found.

(d) At 0 degrees the stronger wind makes it 3.6 degrees colder, at −20 degrees 6.0. *The wind bites harder when it is cold.* The two influences strengthen each other. In the formula this comes from the term with T and V together. Lesson 13.2 gives this strengthening a name and a number.

**Check.** In (d): −5.2 − 36.5 = −41.7, and −8.8 − 30.5 = −39.3. Not equal, so no sum of the form g + h can give this table.

**Answer:** (a) The same four numbers stand on both sides. (b) No, 1,710 against 1,650. (c) Put b = 0 and q = 0. (d) Wind costs 3.6 degrees at 0 and 6.0 at −20, so they strengthen each other.

</details>

## In a paper

Hao Li, Zheng Xu, Gavin Taylor, Christoph Studer and Tom Goldstein, "Visualizing the Loss Landscape of Neural Nets", Advances in Neural Information Processing Systems 31 (2018).

A neural network has weights, often millions of them. For every choice of the weights there is a number that says how wrong its answers are: the *loss* L. To train a network is to walk downhill in this landscape. So everybody would like to see it. The paper says what stands in the way:

> Neural nets contain many parameters, and so their loss functions live in a very high-dimensional space. Unfortunately, visualizations are only possible using low-dimensional 1D (line) or 2D (surface) plots.

**What they do.** It is Step 7 of this page. One chooses a centre θ*, usually the place where the training ended, and two random directions δ and η. "One then plots a function of the form f(α) = L(θ* + αδ) in the 1D (line) case, or"

$$f(\alpha, \beta) = L(\theta^* + \alpha\delta + \beta\eta)$$

"in the 2D (surface) case". Two letters are left, α and β, and the result is an ordinary map with contour lines.

**The trap.** With such cuts others had compared two places where a training can end. One lay in a wide valley, the other in a narrow one, and wide valleys were said to be better. The authors show that the width in the picture can be an illusion. In many networks one may multiply the weights of one layer by 10 and divide those of the next by 10, and the network does exactly what it did before.

**Count along.** Take the smallest network that has this property, with two weights a and b. It answers with a · b · x to the input x (for positive numbers). Say the right answer to x = 1 is 2. The loss is

$$L(a, b) = (ab - 2)^2$$

Here are two networks: P with a = 2 and b = 1, and Q with a = 20 and b = 0.1. Both answer 2x, to everything. They are the same network. Now cut through P and through Q in the direction of b:

$$\begin{aligned} \text{P:}\quad L(2,\ 1 + \beta) &= (2\beta)^2 = 4\beta^2 \\[4pt] \text{Q:}\quad L(20,\ 0.1 + \beta) &= (20\beta)^2 = 400\beta^2 \end{aligned}$$

In the picture, Q sits in a valley that is 100 times as steep. *And nothing about the network is different.* A step of 0.1 is a small change for the weight 1 and doubles the weight 0.1.

{% include figure.html name="mv-loss" caption="The map of the loss (ab − 2)². All points of the dashed curve are the same perfect network. The cuts through P and Q have the same length, and they show a wide valley and a narrow one." %}

**The repair.** The authors measure each step in units of the weights themselves. Every random direction is scaled, for each group of weights, to the length of that group. In our example the step is a share of the weight:

$$\begin{aligned} \text{P:}\quad L\bigl(2,\ 1 \cdot (1 + \beta)\bigr) &= 4\beta^2 \\[4pt] \text{Q:}\quad L\bigl(20,\ 0.1 \cdot (1 + \beta)\bigr) &= 4\beta^2 \end{aligned}$$

Now the same network gives the same picture.

**Work it.** (a) Cut through P and Q in the direction of a, first with plain steps α, then with shares. (b) With shares in both weights, a(1 + α) and b(1 + β), find the loss near P and near Q. (c) Go from the centre along β = α, and along β = −α. How steep is it? (d) What does this say about a single cut in a random direction?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Plain: L(2 + α, 1) = α², and L(20 + α, 0.1) = (0.1α)² = 0.01α². This time Q looks 100 times flatter. With shares: L(2(1 + α), 1) = (2α)² = 4α², and L(20(1 + α), 0.1) = 4α². Equal again.

(b) The product becomes 2(1 + α)(1 + β) in both cases, so

$$L = 4(\alpha + \beta + \alpha\beta)^2$$

One map for both networks, as it should be.

(c) β = α gives 4(2α + α²)², which is about 16α² for small α. β = −α gives 4(−α²)² = 4α⁴. At α = 0.1 these are 0.1764 and 0.0004. One way is steep, and the other is almost flat, because it runs along the bottom of the valley.

(d) It shows one width out of many. A second random direction would show another. The repair takes away the illusion from the scale. The dependence on the direction stays.

</details>

**What came out.** With the repaired pictures the authors compared networks with 20, 56 and 110 layers. Without the shortcuts that they call skip connections, deep networks sit in a wild land of peaks and cliffs. With the shortcuts, the same networks sit in a smooth bowl. The pictures became famous.

**Read closely.** A map of a million dimensions with two letters leaves out nearly everything, and the authors say so themselves, in a "note of caution":

> However, apparent convexity in the low-dimensional surface does not mean the high-dimensional function is truly convex. Rather it means that the positive curvatures are dominant (more formally, the mean curvature, or average eigenvalue, is positive).

Convex means, roughly, shaped like a bowl. You can check this warning with three letters: f(x, y, z) = 30x² + 30y² − z². Along (0, 0, 1) it goes down. But cut along two random directions, and in about 8 of 10 cases you will see a bowl, since two of the three curvatures are positive and large. It is the lamp of lesson 12.14 again: the tester looks in two directions and does not see the third.

**Four things for a reader.**

- Before you look at a landscape in a paper, find out what the axes are. Here they are two random directions and not two weights.
- Two pictures can be compared only if a step means the same in both. Ask for the scale of the axes, and for the step between the contour lines.
- A cut can prove that the land is *not* a bowl: one hill in the profile is enough. It cannot prove that it is one. A valley in the profile may be a pass in the land, as between the two fires of Problem 8.
- If the thing that is drawn does not change when you rescale something, the picture should not change either. If it does, it shows the scale.

## In code

Optional. Nothing later depends on it.

A map can be printed with letters and digits. This program draws any function of two letters: each character stands for a band of heights.

```python
def digit_map(f, x_range, y_range, columns, rows, low, step):
    """Lines of text: each character is the band of height at that point."""
    x0, x1 = x_range
    y0, y1 = y_range
    text = []
    for r in range(rows):
        y = y1 - (y1 - y0) * r / (rows - 1)
        line = ""
        for c in range(columns):
            x = x0 + (x1 - x0) * c / (columns - 1)
            band = int((f(x, y) - low) // step)
            line += str(max(0, min(9, band)))
        text.append(line)
    return text


def fires(x, y):
    """The warmth of two fires at (-3, 0) and (3, 0)."""
    left = (x + 3) ** 2 + y * y + 1e-9
    right = (x - 3) ** 2 + y * y + 1e-9
    return 1 / left + 1 / right


def wall(x, y):
    """A wall of height 1 and width 0.04 across a flat field."""
    return 1.0 if abs(x - 0.3 * y) < 0.02 else 0.0


if __name__ == "__main__":
    print("two fires, a new digit for every 0.05")
    for line in digit_map(fires, (-7, 7), (-4, 4), 57, 17, 0, 0.05):
        print(line)
    print()
    print("a wall, seen on a grid of 48 columns")
    for line in digit_map(wall, (-2, 2), (-2, 2), 48, 9, 0, 1):
        print(line.replace("0", "."))
```

It prints:

```text
two fires, a new digit for every 0.05
000011111111111111111111111111111111111111111111111110000
001111111111111222222211111111111112222222111111111111100
011111111122222222222222222222222222222222222221111111110
111111122222333333333332222222222233333333333222221111111
111111222333445555554443333333333344455555544333222111111
111122233445678999876654433333334456678999876544332221111
111122334568999999999875544434445578999999999865433221111
111222345689999999999987554444455789999999999986543222111
111222345699999999999997654444456799999999999996543222111
111222345689999999999987554444455789999999999986543222111
111122334568999999999875544434445578999999999865433221111
111122233445678999876654433333334456678999876544332221111
111111222333445555554443333333333344455555544333222111111
111111122222333333333332222222222233333333333222221111111
011111111122222222222222222222222222222222222221111111110
001111111111111222222211111111111112222222111111111111100
000011111111111111111111111111111111111111111111111110000

a wall, seen on a grid of 48 columns
................................................
.............................1..................
...........................1....................
................................................
................................................
................................................
....................1...........................
..................1.............................
................................................
```

The upper map shows the warmth around the two fires of Problem 8. The borders between two digits are the contour lines. Around each fire the digits rise to 9, and between the fires you see the pass.

**Your turn.** The lower map shows a wall that is 0.04 wide and runs across a flat field. On the map there are only a few lonely spots. Find out why, and how fine the grid must be for the wall to appear as a line.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
for columns in (24, 48, 97, 193):
    picture = digit_map(wall, (-2, 2), (-2, 2), columns, 41, 0, 1)
    seen = sum("1" in line for line in picture)
    gap = 4 / (columns - 1)
    print(f"{columns:4d} columns, {gap:.3f} apart: "
          f"the wall is seen in {seen} of 41 rows")
```

It prints:

```text
  24 columns, 0.174 apart: the wall is seen in 10 of 41 rows
  48 columns, 0.085 apart: the wall is seen in 20 of 41 rows
  97 columns, 0.042 apart: the wall is seen in 39 of 41 rows
 193 columns, 0.021 apart: the wall is seen in 41 of 41 rows
```

With 48 columns on a width of 4 the points are 0.085 apart. The wall is 0.04 wide, so in most rows it falls between two points, and the program never asks there. With 97 columns the distance is 0.042, and almost every row has a point on the wall. With 193 columns none is missed. In each row the wall takes up a piece 0.04 wide, so as soon as the points are less than 0.04 apart, one of them must fall into it. That needs 4 : 0.04 = 100 gaps and a little more, so 102 columns. *A map made of samples can miss whatever is narrower than the distance between the samples.* The program cannot know that something is missing.

</details>
