---
title: "First Differential Equations"
description: "How can one person hold a ferry with one hand? You know how much a tiny piece of rope helps, and you want the whole rope. A rule that says how fast something changes, given how large it is right now, is a differential equation, and its answer is a function. You learn to solve the ones that separate, with one simple question: how long does each small piece take? You empty a pool of its chlorine, find the ceiling of a yeast culture, see when a pill is really gone, watch a fishery look healthy for decades and then collapse, and test a famous model of how a computer worm spread."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/integral-calculus/substitution/
  - /math/integral-calculus/integrating-rational-functions/
  - /math/integral-calculus/improper-integrals/
next:
  - /math/integral-calculus/mixed-practice/
---

## The problem

A small ferry comes to the quay. A deckhand throws a rope around an iron post on the shore, winds it round a few times and holds the loose end with one hand. The wind pushes the ferry away with 20,000 newtons, the weight of two tonnes. The hand holds 100 newtons, the weight of a full shopping bag. And the ferry stays.

How many turns does the deckhand need?

You cannot write down a formula for that at once. But you can say what *one small piece* of the rope does. The rope presses against the post, and where it presses, it rubs. The stronger the pull in the rope, the stronger it presses, and the more the friction takes over.

{% include figure.html name="fd-rope" caption="The rope from above, and one small piece of it. The two pulls at its ends point a little inwards, so together they press the piece against the post." %}

Let T be the pull at some place in the rope, and take a piece that covers the small angle dθ of the post. The two pulls at its ends turn inwards by half of dθ each. Together they press with 2T sin(dθ/2), and for a small angle that is T dθ (lesson 6.14). Friction can take over a fixed share μ of the pressing force. For this rope on iron μ = 0.25. So from one end of the piece to the other the pull may grow by

$$dT = 0.25\,T\,d\theta \qquad\text{or}\qquad \frac{dT}{d\theta} = 0.25\,T$$

Look at this equation. In all of Stage 10 a rate was given, and you added it up. Here the rate is given as well, but it contains *the very thing that you are looking for*. To know how fast T grows, you must already know T.

It looks like a circle. It is not. At the hand you do know T: it is 100. So you know the rate there, and with it T a little further on. Then you know the rate at that place, and so on around the post. The equation and one starting value fix everything. The only question is how to get the whole without walking through a million pieces.

## Building the idea

### Step 1: An equation whose answer is a function

An equation such as x² = 9 asks for a number. The equation T′ = 0.25 T asks for a *function*: which T(θ) has a slope that is a quarter of its own height, at every θ?

An equation for an unknown function in which its derivative appears is called a **differential equation**. It is a rule for the next small step. Here are some in words:

- The hotter the tea compared with the room, the faster it cools.
- The more people know a story, the more people hear it each day.
- The thicker the ice, the slower it grows.

Each of these sentences tells you a rate as soon as you know the state. That is how most laws of nature are found. People can see what happens in the next moment. They cannot see the formula for the next ten years.

To *check* a proposed answer is easy, much easier than to find it. Put it in. Take T = 100 $$e^{0.25\theta}$$. Its slope is 0.25 · 100 $$e^{0.25\theta}$$, and that is 0.25 T. It fits. And at θ = 0 it gives 100. So this is the pull in the deckhand's rope.

But T = 7 $$e^{0.25\theta}$$ fits the equation just as well. So does $$C e^{0.25\theta}$$ with any C. One equation has many solutions, and the **starting value** picks one of them.

You can see all of them at once. At every point (θ, T) the equation names a slope. Draw it there as a short line. The result is a **slope field**, and a solution is a curve that follows the lines everywhere, like a leaf on a river.

{% include figure.html name="fd-field" caption="The slope field of the rope, with the solutions that start at 50, 100 and 200 newtons. The higher the point, the steeper the line. No two solutions cross." %}

### Step 2: Ask how long, not how far

Now the main idea of this lesson. The rate depends on T. So do not ask how much T grows on the next piece of angle. Turn the question round: *how much angle does the next newton cost?*

- At T = 100 the rate is 25 newtons per radian. One newton costs $$\tfrac{1}{25}$$ = 0.04 radian.
- At T = 1,000 one newton costs 0.004 radian.
- At T = 10,000 it costs 0.0004 radian.

Asked in this way, the question has no circle in it. The cost of a newton depends on T, and T is now the thing that runs. It runs from 100 to 20,000. So you add up the costs, and that is an ordinary integral:

$$\theta = \int_{100}^{20{,}000} \frac{dT}{0.25\,T} = 4\,\ln\frac{20{,}000}{100}$$

So θ = 4 · 5.298 = 21.2 radians, and that is 3.4 turns. Four turns, and the deckhand can hold the ferry with 40 newtons.

{% include figure.html name="fd-clock" caption="What one newton costs, against the pull. The three shaded areas are equal: from 100 to 200, from 200 to 400 and from 400 to 800. Every doubling costs the same angle." %}

The picture shows more than the number. Every doubling costs 4 ln 2 = 2.77 radians, less than half a turn. That is why a few turns do so much.

And notice what does *not* appear in the answer: the thickness of the post. Only the angle counts.

### Step 3: Equations that separate

For time the idea is the same. If y grows at the rate f(y), then a small piece dy takes the time dy/f(y), and the whole way from the start to y takes

$$t = \int_{y_0}^{y} \frac{du}{f(u)}$$

It even works if the rate has a second factor that depends on the time, as when a tap is slowly opened. The rate must only be a *product*, one factor with y alone and one with t alone:

$$\frac{dy}{dt} = f(y)\,g(t)$$

Then you can bring all y to one side and all t to the other. Such an equation is called **separable**:

$$\int_{y_0}^{y} \frac{du}{f(u)} = \int_{0}^{t} g(s)\,ds$$

On the left is a clock that belongs to y, on the right one that belongs to t. Both must show the same.

Here is the whole method in four moves.

1. **Look for heights where f is 0.** There nothing moves. Each of them is a solution of its own, a horizontal line. This lesson calls them resting heights. In papers they are equilibria or steady states. Write them down now, because in the next move you divide by f and lose them.
2. **Separate**, and put the integral signs in front. Each side runs from its own start to its own end. Then you need no constant.
3. **Integrate both sides**, with everything you know from this stage.
4. **Solve for y, and put the result into the equation.** That takes a minute, and it finds nearly every mistake.

A short example with two factors: y′ = t/y with y(0) = 3. There is no resting height. Separated, it is y dy = t dt. The integrals are ½(y² − 9) = ½t², so y = √(9 + t²). The test: y′ = t/√(9 + t²) = t/y. It fits.

### Step 4: Towards a level

The more carbon dioxide there is in the air of a room, the more of it leaves through the window in each minute. A cup of tea loses the more heat, the hotter it is. Something comes in at a steady rate b, and a fixed share a of what is there goes out:

$$\frac{dy}{dt} = b - a\,y$$

First move: where is the rate 0? At A = b/a. That is the **level**: there in and out are equal. Now write the equation with the level in it:

$$\frac{dy}{dt} = -a\,(y - A)$$

So the only thing that counts is the *distance* from the level. And this distance does what every quantity does whose rate is a fixed share of itself. It falls exponentially:

$$y = A + (y_0 - A)\,e^{-at}$$

{% include figure.html name="fd-level" caption="Three starts and one level. A tangent at the start meets the level after exactly one time constant, whatever the start is." %}

You can now read such an equation without solving it. The level is b/a. The time constant is 1/a (lesson 4.2). After one time constant 63 per cent of the distance is gone, after three 95 per cent, after five more than 99.

The last lesson ended with A′ = 450 − 2A for the carbon dioxide in a classroom. The level is 225 litres and the time constant half an hour. You see at once that the air is not going to be much worse in the second hour than after the first. In lesson 10.14 it took a whole page to find that.

### Step 5: Growth that meets a ceiling

In a village live K = 1,000 people, and one of them has a good story. It is told when somebody who knows it meets somebody who does not. So the number of new listeners per day depends on both: many tellers, and many who have not heard it yet. If y people know the story,

$$\frac{dy}{dt} = r\,y\left(1 - \frac{y}{K}\right)$$

The bracket is the share of people who still do not know. In the beginning it is almost 1, and the equation says y′ = r y: exponential growth. In the end it is almost 0, and the growth stops.

{% include figure.html name="fd-logistic" caption="Left: the growth per day against the number of people who know the story. Right: the number who know it, day by day. The hill on the left is the reason for the shape on the right." %}

Two resting heights: 0 and K. In between, separate. The fraction splits as in lesson 10.8:

$$\frac{1}{y\left(1 - \frac yK\right)} = \frac1y + \frac{1}{K - y}$$

Its integral is ln y − ln(K − y). So

$$\ln\frac{y}{K - y} = \ln\frac{y_0}{K - y_0} + r\,t$$

Read this line before you solve it for y. The fraction y/(K − y) is the odds: those who know it to those who do not. *The logarithm of the odds grows evenly*, by r each day, from the first day to the last. In lesson 10.8 this was a promise, and here it is kept. The S-shaped curve is a straight line in disguise.

Solved for y, it is the **logistic function**:

$$y = \frac{K}{1 + \left(\frac{K}{y_0} - 1\right)e^{-rt}}$$

Put in K = 1,000, one teller and r = 1 per day. Half of the village knows the story when the odds are 1. They began at 1 to 999, so that takes ln 999 = 6.9 days. On day 3 it is only 20 people, on day 5 it is 129, on day 7 it is 523 and on day 9 it is 890. For a week it seems that nothing happens, and then it is everybody.

**And here is the danger.** Suppose it is day 3, and you want to know how many people live there. In a town of 10,000 the same story would have reached 20 people on day 3 as well (20.05 against 19.71). *Before the bend the ceiling cannot be seen.* The numbers do not contain it yet. A forecast of the final size made in the early days is a guess with a formula in front of it, and it can be wrong by a factor of ten.

### Step 6: The shape tells you the law

What if the rate depends on y in another way? Here are five laws. All start at height 1 with slope 1, and yet they lead to quite different places.

{% include figure.html name="fd-shapes" caption="Five laws with the same start and the same first slope. From the lowest curve to the highest: 1/y, a constant, √y, y and y²." %}

Separate each one, and you find a quantity that grows evenly:

| The rate is like | This runs evenly | The curve |
| --- | --- | --- |
| 1/y | y² | slower and slower, without end |
| a constant | y | a straight line |
| √y | √y | a parabola |
| y | ln y | exponential |
| y² | 1/y | infinite after a finite time |

This table works in both directions. If you have measurements and do not know the law, try the scales in the middle column. The one on which your numbers make equal steps tells you what the rate depends on. (If the quantity settles to a level, as tea does, take its *distance* from the level first.)

In lesson 3.9 a skating club measured the ice on a pond, and y² = 9t fitted. Nobody could say why. Differentiate: 2y y′ = 9, so y′ = 4.5/y. *The rate is one over the thickness.* The heat of the water has to go out through the ice that is already there, and double the ice lets half as much through.

### Step 7: Does it ever get there?

Tea comes closer and closer to the temperature of the room and never quite reaches it. A barrel with a hole in the bottom is empty after some minutes, and that is that. Both have a rate that goes to 0 at the end. What is the difference?

Ask the clock. The time that y needs to reach the height A is

$$\int_{y_0}^{A} \frac{du}{f(u)}$$

and at A the bottom of the fraction is 0. So this is an improper integral, and lesson 10.10 has told you when it is finite. Near the end the distance d is what matters.

- *Tea:* the rate is like d, and 1/d has an infinite area. The time is infinite.
- *The barrel:* the rate is like √d, and 1/√d has a finite area. The barrel runs dry.

The other end works in the same way. If y′ = y², then the way from 1 up to infinity takes the area under 1/y² from 1 on, and that is 1. After one unit of time the curve is beyond every bound. An exponential never does that.

The barrel has another odd property. Look at it when it is empty, and try to say when it was full. You cannot. An hour ago, or last year: it looks the same. From the empty barrel *many* pasts lead to the same present, and the equation h′ = −√h alone cannot tell them apart.

{% include figure.html name="fd-two" caption="Four barrels that obey the same law. After the last one is empty, nothing shows which was which. For tea the curves would come close to each other but never meet." %}

With tea this cannot happen, because nobody arrives. If the rate goes to 0 at least as fast as the distance does, every starting value has exactly one future and one past.

### Step 8: When it does not separate

Take y′ = t − y. The right side is a difference, not a product. You can divide by whatever you like, y and t stay together. This equation does have a formula, and Stage 15 shows how to find it. Most do not.

But the walk around the post from the beginning of this lesson needs no formula at all. It only needs steps that are short enough. Start at y(0) = 1 and take steps of 0.2. In each step pretend that the rate stays as it is.

| t | y | t − y | 0.2 · rate |
| --- | --- | --- | --- |
| 0 | 1 | −1 | −0.2 |
| 0.2 | 0.8 | −0.6 | −0.12 |
| 0.4 | 0.68 | −0.28 | −0.056 |
| 0.6 | 0.624 | −0.024 | −0.0048 |
| 0.8 | 0.6192 | 0.1808 | 0.0362 |
| 1 | 0.6554 | | |

The true value at t = 1 is 0.7358. (Here a lucky change of the unknown gives it. Take u = t − y. Then u′ = 1 − y′ = 1 − u, and that is Step 4 with the level 1. It starts at −1, so u = 1 − 2 $$e^{-t}$$, and y(1) = 1 − u(1) = 2/e.) We are 0.080 too low. With ten steps you would be 0.038 too low, with a hundred 0.0037. Ten times the work buys one more digit. That is the behaviour of the left sum in lesson 10.1, and it is the same thing: each step uses the rate at its left end. This is **Euler's method**.

Two warnings. *Steps that are too long do not only lose digits.* Take y′ = −10y with y(0) = 1 and steps of 0.3. The walk goes 1, −2, 4, −8, while the truth falls quietly to 0. The step must be short compared with the time constant, here 0.1. *And the walk does not see a pole.* For y′ = y² from 1 the solution ends at t = 1, but the walk goes on behind it with harmless numbers. So walk twice, the second time with half the step, and trust only the digits that stay.

Try some rules in the picture. Choose one, move the start up and down, and look for the heights where nothing moves.

{% include viz.html type="function-plot" family="field" caption="Each short line shows the slope that the rule demands there. The thick curve starts at the left edge at the height that you choose, and follows the lines." %}

## Where the formula comes from

**Why the two sides may be separated.** "Multiply by dt" is a good way to remember it, but it is not a reason. dy/dt is not a fraction. Here is the reason. Suppose y(t) is a solution and f(y) is not 0. Let G be an antiderivative of 1/f. Look at the function G(y(t)), and differentiate it with the chain rule:

$$\begin{aligned} \frac{d}{dt}\,G\bigl(y(t)\bigr) &= \frac{1}{f(y)}\cdot y'(t) \\[4pt] &= \frac{f(y)\,g(t)}{f(y)} = g(t) \end{aligned}$$

So G(y(t)) and the integral of g have the same slope everywhere. Then they also have the same change from 0 to t:

$$G\bigl(y(t)\bigr) - G(y_0) = \int_0^t g(s)\,ds$$

and the left side is the integral of 1/f from y₀ to y. It is substitution (lesson 10.5) with the ruler y. Nothing was multiplied by dt.

**Why there is only one answer.** As long as f is not 0, it keeps its sign, because it is continuous. So the clock G runs in one direction only, and it shows every time once. For each t there is exactly one y at which it shows the right value. That is the solution, and there is no other.

**Why nobody reaches the level.** Let the rate near a resting height A be at most L times the distance. Then the time for the way from distance d₀ to distance d is at least

$$\int_d^{d_0} \frac{du}{L\,u} = \frac1L\ln\frac{d_0}{d}$$

and that grows beyond every bound when d goes to 0. So no solution reaches A in a finite time, and none can leave it.

**The logistic formula.** From the line with the odds, take e to the power of both sides:

$$\frac{y}{K - y} = \frac{y_0}{K - y_0}\,e^{rt}$$

Turn both sides over. The left side is K/y − 1, so K/y = 1 + (K/y₀ − 1) $$e^{-rt}$$. Turn over once more, and there it is.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Everything here comes from one question: how long does the next small piece take? The answer is dt = dy/rate. Add these times up, and solve for y at the end. And before you divide by the rate, ask where it is 0. Those heights are the skeleton of the whole picture: everything else runs away from them or towards them.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Too much chlorine in the pool

The pool of a small hotel holds 50 cubic metres of water. Somebody has put in too much chlorine: 5 milligrams per litre. The house rule allows guests in at 1.5. Fresh water runs in at 2 cubic metres an hour, and the same amount runs over the edge. The fresh water itself contains 0.3 milligrams per litre. The pump mixes everything well. When may the pool open? And how much water does it cost?

**Asked.** The time at which y, the milligrams per litre, has come down from 5 to 1.5.

**Plan.** Say what happens in one small piece of time. Something comes in, something goes out, so there is a level. Then use the clock.

**Work.** In the time dt a volume of 2 dt runs in with 0.3 and the same volume runs out with y. The pool holds 50 y of chlorine. (Milligrams per litre are grams per cubic metre, so the units fit.) So

$$50\,dy = 2 \cdot 0.3\,dt - 2\,y\,dt$$

Divide by 50 dt:

$$\frac{dy}{dt} = -0.04\,(y - 0.3)$$

The level is 0.3, the value of the fresh water. That makes sense, for the pool cannot get cleaner than what runs in. The time constant is 1/0.04 = 25 hours, exactly the time in which 50 cubic metres run in. Now the clock:

$$\begin{aligned} t &= \int_{1.5}^{5} \frac{du}{0.04\,(u - 0.3)} = 25\,\ln\frac{5 - 0.3}{1.5 - 0.3} \\[4pt] &= 25 \cdot 1.365 = 34.1 \text{ hours} \end{aligned}$$

In this time 68.3 cubic metres run in, more than the whole pool.

**Close.** The formula y = 0.3 + 4.7 $$e^{-0.04t}$$ gives 1.50 at t = 34.1, and its slope is −0.04 · 4.7 $$e^{-0.04t}$$ = −0.04 (y − 0.3). Both conditions hold. (In sunlight chlorine also breaks down by itself. That is one more part that falls with y, so an outdoor pool is ready earlier. For the hotel 34 hours are the safe answer.)

The hotel manager had another number. The chlorine falls by 0.04 · 4.7 = 0.188 per hour in the beginning. From 5 to 1.5 are 3.5, so that should take 18.6 hours. At that time y is still 2.5. The manager had used the first rate for the whole way, but the rate falls with the chlorine.

Is there a cheaper way? Let out a part of the pool *first*, and then fill up. To come from 5 to 1.5 you must replace the share 3.5/4.7 = 74 per cent. That is 37 cubic metres instead of 68. Why so much less? In the overflow method a part of the water that runs over the edge is fresh water that came in an hour ago. If you do it in two halves, 49 cubic metres are needed, in four quarters 58, and with more and more steps you come to 68. *Mixing while you rinse wastes water.*

### Example 2: Your move. Yeast in a glass

In 1913 T. Carlson measured every hour how much yeast had grown in a vessel with sugar. Here is every fourth value, in the units of the experiment.

| Hour | 0 | 4 | 8 | 12 | 16 |
| --- | --- | --- | --- | --- | --- |
| Yeast | 9.6 | 71.1 | 350.7 | 594.8 | 655.9 |

At the end the sugar runs out, so there is a ceiling. The usual value for it is K = 665.

- (a) Does the yeast obey the law of Step 5? Test it on the scale on which it should run evenly, and find r.
- (b) When was half of the ceiling reached? How fast did the yeast grow then?
- (c) What does the formula say for the hours 6 and 14? The measured values are 174.6 and 640.8.
- (d) It is hour 8, and the rest of the table does not exist yet. A colleague says that the ceiling is 800. What do the first three values say about that? What do all five say?
- (e) A factory wants to harvest yeast without interruption, as much as possible per hour. How much yeast should it keep in this vessel?

<details class="check" markdown="1">
<summary>Part (a): the test</summary>

The logarithm of the odds, ln(y/(665 − y)):

| Hour | ln odds |
| --- | --- |
| 0 | −4.223 |
| 4 | −2.123 |
| 8 | 0.110 |
| 12 | 2.137 |
| 16 | 4.278 |

The steps are 2.10, 2.23, 2.03 and 2.14. That is as even as living things can be. The law fits, although the yeast itself grew by 62, 280, 244 and 61. From the first to the last value it is 8.501 in 16 hours, so r = 0.531 per hour.

</details>

<details class="check" markdown="1">
<summary>Part (b): the half</summary>

Half of the ceiling means odds of 1, and ln 1 = 0. The line starts at −4.223 and gains 0.531 per hour: t = 4.223/0.531 = 7.95 hours. The rate there is r · (K/2) · ½ = rK/4 = 0.531 · 665/4 = 88 units per hour.

</details>

<details class="check" markdown="1">
<summary>Part (c): two values that were not used</summary>

At hour 6 the line is at −4.223 + 3.188 = −1.035. So

$$y = \frac{665}{1 + e^{1.035}} = \frac{665}{3.815} = 174.3$$

and 174.6 was measured. At hour 14 the line is at 3.215, which gives 639.3 against 640.8. Two readings that were not used for r come out right to a quarter of a per cent. That is a much better reason to trust a formula than a nice curve through the points that made it.

</details>

<details class="check" markdown="1">
<summary>Part (d): the ceiling at hour 8</summary>

With K = 800 the scale gives −4.411, −2.327, −0.248, 1.064 and 1.516. The first two steps are 2.08 and 2.08. They are *more even* than those with 665. At hour 8 the data would have voted for the wrong ceiling.

The other two steps are 1.31 and 0.45. Now 800 is out. Only the values after the bend know where the ceiling is.

</details>

<details class="check" markdown="1">
<summary>Part (e): the harvest</summary>

The growth per hour r y (1 − y/K) is a parabola with its top in the middle between its zeros 0 and K. So keep the vessel at 332 units, and take out 88 per hour. A full vessel gives nothing, because nothing grows in it.

One condition is hidden here. The bracket stands for the sugar that is left. Whoever takes out only the yeast does not bring the sugar back, and the growth dies out all the same. The factory must take out yeast *together with the used liquid* and fill up with fresh sugar water.

</details>

{% include figure.html name="fd-yeast" caption="Left: Carlson's values, hour by hour, with the logistic curve. Right: the same values on the scale of the odds. The curve has become a line." %}

### Example 3: Off the usual path. The tablet with a half-life

A laboratory tests a round tablet in stirred water. After 10 minutes half of its weight has dissolved. The assistant writes into the report: "Half-life 10 minutes. After 20 minutes a quarter is left, after 30 minutes an eighth. After 66 minutes one per cent is left. The tablet never dissolves completely."

**The wrong turn.** A half-life belongs to one law only, y′ = −a y. There every gram has the same chance to go, wherever it is. That is true for radioactive atoms, and for a medicine that is dissolved in the blood. But in a tablet *only the outside is in the water*. The grams in the middle have to wait.

**The right law.** The rate goes with the surface. If the tablet keeps its shape, its surface goes with the square of its size, and its weight m with the cube (lesson 4.6). So the surface goes with $$m^{2/3}$$:

$$\frac{dm}{dt} = -c\,m^{2/3}$$

Ask the clock. An antiderivative of $$m^{-2/3}$$ is $$3\,m^{1/3}$$, so what runs evenly is the *cube root* of the weight. That is the size of the tablet. It gets thinner by the same amount each minute, and that is what you would expect.

Start with weight 1 and cube root 1. After 10 minutes the weight is ½, and its cube root is 0.7937. So the root loses 0.0206 per minute, and

$$m = (1 - 0.0206\,t)^3$$

After 20 minutes that is 0.203, after 30 minutes 0.055. And after 48.5 minutes the tablet is *gone*.

{% include figure.html name="fd-tablet" caption="Three continuations of the same first ten minutes: at a constant rate, with a half-life, and by the surface. At 10 minutes all three agree." %}

**The second trap.** Put t = 60 into this formula. It says −0.013. For t = 100 it says that the tablet weighs less than minus one. The formula does not know that a tablet cannot be less than nothing. At 48.5 minutes the resting height m = 0 is reached, and from there on the solution that describes the tablet is the horizontal line. The formula is only valid *until* then.

**How to notice.** Before you write "half-life", ask what the rate depends on: on the whole amount, or on a surface, a hole, a queue at the door? If you cannot say, measure a third time. One halving fits every law. The second one decides: a real half-life gives 25 per cent after 20 minutes, the surface gives 20 per cent, and after 30 minutes it is 12.5 against 5.5. And whenever a solution reaches a height at which the rate is 0, stop the formula there.

## What people get wrong

**The constant in the wrong place.** From ln y = kt + C follows y = $$e^{C}e^{kt}$$, a factor. It is not $$e^{kt} + C$$. The constant must be there *before* you solve for y. If you put the limits at the integrals from the beginning, this mistake cannot happen.

**The lost solution.** Divide y′ = y(4 − y) by the right side, and y = 0 and y = 4 are gone. If somebody then asks what happens when you start at 4, the formula with ln breaks down. The answer is: nothing happens. Always look for the resting heights first.

**The first rate for the whole way.** "It falls by 0.188 per hour, so it takes 18.6 hours." That is right only if the rate does not change. For a quantity that settles to a level, as in Step 4, it is always too short.

**Halving towards zero instead of towards the level.** Tea has 80 degrees, the room 20. After one halving the tea does not have 40 degrees but 50. It is the *distance* to 20 that has halved.

**A ceiling from the early days.** Someone fits an S-curve to data that have not bent yet and reports the ceiling with three digits. Try it out: change one of the values by two per cent and fit again. If the ceiling moves from 1,000 to 10,000, it was never in the data.

**Trusting a constant that stands in an exponent.** In the rain the rope is slippery, and μ is 0.15 instead of 0.25. With three and a half turns the hand must now hold not 82 but 739 newtons, nine times as much. Before you rely on an exponential, ask how well its rate is known.

**A formula beyond its last day.** y = 1/(1 − t) solves y′ = y² for all t except 1. But whoever starts at t = 0 never gets to t = 2. The curve on the other side of the pole is a different solution.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Somebody claims that these functions solve these equations. Check it by putting them in, and look out for values of t for which it is not true.

- (a) y = 3 $$e^{-2t}$$ for y′ = −2y
- (b) y = 5 − 2 $$e^{-t}$$ for y′ = 5 − y
- (c) y = t² for y′ = 2√y
- (d) y = 1/(1 − t) for y′ = y²
- (e) y = sin t for y′ = √(1 − y²)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) y′ = −6 $$e^{-2t}$$, and −2y is the same. Right for all t.

(b) y′ = 2 $$e^{-t}$$, and 5 − y = 2 $$e^{-t}$$. Right for all t.

(c) y′ = 2t, and 2√(t²) = 2 $$\lvert t\rvert$$. That is right for t ≥ 0. For t < 0 the parabola falls, but the equation demands a slope that is never negative. So there it is *not* a solution.

(d) y′ = 1/(1 − t)², and that is y². Right for all t except 1. The two pieces on the left and on the right of 1 are two different solutions.

(e) y′ = cos t, and √(1 − sin² t) = $$\lvert\cos t\rvert$$. Right as long as the cosine is not negative, so from −π/2 to π/2. At t = π/2 the height 1 is reached. The rate there is 0, and the solution can stay at 1 for ever.

**Check.** Test one number each. (c) at t = −1: the slope is −2, the right side is +2 ✓. (e) at t = 2: the slope is −0.42, the right side is +0.42 ✓. Both fail there, as they should.

**Answer:** (a) and (b) for all t. (c) only for t ≥ 0. (d) for t < 1, and separately for t > 1. (e) from −π/2 to π/2.

</details>

**2.** Separate and solve. Put your result in.

- (a) y′ = 2ty with y(0) = 3
- (b) y′ = $$e^{-y}$$ with y(0) = 0
- (c) y′ = 1 + y² with y(0) = 0. How long does this solution live?
- (d) y′ = y/t with y(1) = 4
- (e) y′ = t²/y² with y(0) = 2

<details class="check" markdown="1">
<summary>Solution</summary>

(a) dy/y = 2t dt, so ln(y/3) = t² and y = 3 $$e^{t^2}$$.

(b) $$e^{y}\,dy = dt$$, so $$e^{y} - 1 = t$$ and y = ln(1 + t).

(c) dy/(1 + y²) = dt, so arctan y = t and y = tan t. The tangent runs away to infinity at t = π/2 = 1.571. The solution lives until then and not longer.

(d) dy/y = dt/t, so ln(y/4) = ln t and y = 4t. A line through the origin.

(e) y² dy = t² dt, so (y³ − 8)/3 = t³/3 and y = $$\sqrt[3]{8 + t^3}$$.

**Check.** (b) y′ = 1/(1 + t), and $$e^{-y}$$ = 1/(1 + t) ✓. (e) y′ = t²/(8 + t³)$$^{2/3}$$, and that is t²/y² ✓.

**Answer:** (a) $$3e^{t^2}$$. (b) ln(1 + t). (c) tan t, until t = π/2. (d) 4t. (e) the cube root of 8 + t³.

</details>

**3.** Read the level and the time constant from the equation first. Only then calculate.

- (a) y′ = 12 − 3y with y(0) = 0. How large is y at t = 0.5?
- (b) y′ = −0.2(y − 20) with y(0) = 90. When is y = 40?
- (c) y′ = 0.5y − 10 with y(0) = 18. What happens?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Level 12/3 = 4, time constant ⅓. So y = 4(1 − $$e^{-3t}$$), and at t = 0.5 that is 4 · 0.7769 = 3.11.

(b) Level 20, time constant 5. The distance must fall from 70 to 20: t = 5 ln 3.5 = 6.26.

(c) The rate is 0 at y = 20. But this is a different kind of level. Above 20 the rate is positive, below it is negative. So y runs *away* from 20. The distance grows: y = 20 − 2 $$e^{0.5t}$$. At t = 2 ln 10 = 4.61 it reaches 0.

It is like an account of 18 with 50 per cent interest from which 10 is taken every year. At 20 the interest would just pay for it.

**Check.** (c) At the start y′ = 9 − 10 = −1. From the solution: −2 · 0.5 = −1 ✓.

**Answer:** (a) level 4, time constant ⅓, 3.11. (b) level 20, time constant 5, t = 6.26. (c) It moves away from the resting height 20 and is 0 at t = 4.61.

</details>

**4.** Five measurements, and no law. For each row find the scale on which it makes equal steps, and write down the equation.

| t | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| A | 5 | 8 | 11 | 14 |
| B | 5 | 7.50 | 11.25 | 16.88 |
| C | 5 | 6.67 | 10 | 20 |
| D | 5 | 7.07 | 8.66 | 10 |
| E | 100 | 81 | 64 | 49 |

- (a) The equations for A to E, with their constants.
- (b) What does each row show at t = 4? One of them is a trap.
- (c) When is E at 0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *A* makes equal steps itself: y′ = 3.

*B* has the same quotient 1.5 each time, so ln y makes equal steps of ln 1.5 = 0.405: y′ = 0.405 y.

*C*: the values of 1/y are 0.2, 0.15, 0.1 and 0.05. They fall evenly by 0.05. From (1/y)′ = −y′/y² = −0.05 follows y′ = 0.05 y².

*D*: the values of y² are 25, 50, 75 and 100. From 2y y′ = 25 follows y′ = 12.5/y.

*E*: the roots are 10, 9, 8 and 7. From y′/(2√y) = −1 follows y′ = −2√y.

(b) A: 17. B: 25.31. D: √125 = 11.18. E: 36. And C: 1/y would be 0. The curve is infinite at t = 4. Between the harmless numbers 5 and 20 there was nothing to see of that.

(c) The root loses 1 per unit of time, so at t = 10. After that E stays at 0, and the formula (10 − t)² does not apply any more.

**Check.** Rates from the table: for D the step from 2 to 3 is 1.34, and 12.5/9.33 = 1.34 with the value in the middle ✓.

**Answer:** (a) y′ = 3; 0.405y; 0.05y²; 12.5/y; −2√y. (b) 17, 25.31, infinite, 11.18, 36. (c) At t = 10.

</details>

**5.** The equation is y′ = y(y − 2)(5 − y). You do not have to solve it.

- (a) Where are the resting heights?
- (b) In which direction does y move between them?
- (c) What becomes of the starts −1, 1.9, 2.1 and 8?
- (d) A colony of birds that breed only in company behaves like this. What do the three resting heights mean for it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At 0, 2 and 5.

(b) Look at the signs of the three factors. Above 5: plus, plus, minus, so y falls. Between 2 and 5: plus, plus, plus, so y rises. Between 0 and 2: plus, minus, plus, so y falls. Below 0: minus, minus, plus, so y rises.

(c) −1 rises to 0. 1.9 falls to 0. 2.1 rises to 5. 8 falls to 5. None of them arrives in a finite time, because near each resting height the rate is like the distance.

(d) 5 is the number that the place can feed. 0 is the empty colony. And 2 is the *watershed*. If the colony becomes smaller than that, it dies out, although nobody shoots and there is enough food. The numbers 1.9 and 2.1 look alike in every report, and they have opposite futures.

**Check.** At y = 3 the rate is 3 · 1 · 2 = 6, at y = 1 it is 1 · (−1) · 4 = −4 ✓.

**Answer:** (a) 0, 2, 5. (b) Up below 0, down from 2 to 0, up from 2 to 5, down above 5. (c) To 0, 0, 5 and 5. (d) Died out, the smallest number that can survive, and the full colony.

</details>

### In the wild

**6.** On a silicon wafer a thin layer of glass is grown by heating it in oxygen. The layer is a part of every transistor. The oxygen must first go through the layer that is already there, and then it needs some time to react. For the thickness x in micrometres and the time t in hours a data sheet gives

$$\frac{dx}{dt} = \frac{B}{A + 2x}$$

with A = 0.165 and B = 0.0117 for dry oxygen at 1,000 °C. The wafer starts with x = 0.

- (a) What does the law say for a very thin layer, and what for a thick one? Which curves of Step 6 are these?
- (b) Solve the equation.
- (c) How long do the first 0.1 micrometres take? And the next 0.1?
- (d) A worker has noted: "0.1 takes 2.26 hours. So for 0.2 I set the clock to 4.53." How thick is the layer then?
- (e) In steam A = 0.226 and B = 0.287. How many minutes do 0.2 micrometres take?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Thin: the rate is B/A, a constant 0.071 micrometres an hour. The reaction is the slow part. The curve is a line. Thick: the rate is B/(2x), one over the thickness. The way through the glass is the slow part. It is the root curve of the pond.

(b) (A + 2x) dx = B dt, so

$$x^2 + A\,x = B\,t$$

(c) For 0.1: (0.01 + 0.0165)/0.0117 = 2.26 hours. For 0.2: (0.04 + 0.033)/0.0117 = 6.24 hours. The second tenth takes 3.97 hours, almost twice as long as the first.

(d) x² + 0.165x = 0.0117 · 4.53 = 0.0530. The positive root is

$$x = \frac{-0.165 + \sqrt{0.0272 + 0.2120}}{2} = 0.162$$

The layer is 19 per cent too thin. An electric field in it would be 23 per cent stronger than planned.

(e) (0.04 + 0.0452)/0.287 = 0.297 hours, or 17.8 minutes. In steam it takes minutes, in dry oxygen it takes hours.

**Check.** The slope at x = 0.2 is 0.0117/0.565 = 0.0207 micrometres an hour, at 0 it was 0.0709. The mean over the second tenth, 0.1/3.97 = 0.0252, lies between the rates at 0.1 (0.0321) and at 0.2 ✓.

**Answer:** (a) A line at first, a root later. (b) x² + Ax = Bt. (c) 2.26 hours and 3.97 hours. (d) 0.162 micrometres. (e) 17.8 minutes.

</details>

**7.** A bay can feed 200 thousand tonnes of fish. Without fishing the stock y (in thousand tonnes) would grow by 0.4 y (1 − y/200) per year. Now a fixed quota is taken out every year.

- (a) What is the largest quota that the bay can stand in the long run?
- (b) The quota is 18. Find the resting heights. What happens from the full stock? What happens if a bad year pushes the stock down to 60?
- (c) The quota is 22. How long does it take from the full stock to the last fish? (Complete the square. The integral is an arctangent, as in lesson 10.8.)
- (d) How long does the stock stay between 150 and 50? What do the people in the harbour see during that time?
- (e) Another rule: the boats may take the *share* e of the stock each year. Which level does e = 0.2 give, and how large is the catch? Why is this rule safer?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The growth is largest at half of the ceiling: 0.4 · 100 · ½ = 20 thousand tonnes a year. That is the edge and no advice. With a quota of exactly 20 the stock settles at 100, and the first bad year pushes it below 100. From there the catch is larger than the growth, and the stock falls to 0. A quota for real life must stay well below 20.

(b) 0.4y − 0.002y² = 18 gives y² − 200y + 9,000 = 0, so y = 100 ± √1,000. The resting heights are 68.4 and 131.6. Between them the fish grow faster than they are caught, outside of them slower. So the full stock falls to 131.6 and stays there. But from 60 it falls to 0, *with the same quota* that was harmless before.

(c) Now the rate is never 0:

$$\begin{aligned} \frac{dy}{dt} &= 0.4y - 0.002y^2 - 22 \\[4pt] &= -0.002\left((y - 100)^2 + 1{,}000\right) \end{aligned}$$

Turn it round and add up from 0 to 200:

$$\begin{aligned} t &= 500\int_0^{200}\frac{dy}{(y - 100)^2 + 1{,}000} \\[4pt] &= \frac{500}{31.62}\cdot 2\arctan\frac{100}{31.62} = 40 \text{ years} \end{aligned}$$

(d) The same integral from 50 to 150: 15.81 · 2 arctan(50/31.62) = 31.8 years. So for more than thirty of the forty years the stock is somewhere in the middle and falls by about 3 a year. That is less than a count of fish can show with certainty. The last 50 go in four years.

{% include figure.html name="fd-fish" caption="Left: the growth of the stock and the two quotas. The upper quota lies above the hill everywhere. Right: the stock in the forty years with the upper quota." %}

(e) 0.4(1 − y/200) = 0.2 gives y = 100, and the catch is 20. That is the largest possible catch as well. But now the catch falls when the stock falls, and the rate near y = 0 is +0.2y. So the bay recovers from every bad year. With the fixed quota the boats take the same amount from the last fish as from the first.

**Check.** At y = 100 and quota 22 the rate is 20 − 22 = −2, at 200 it is −22. With −2 to −22 the forty years for 200 are plausible ✓.

**Answer:** (a) 20 thousand tonnes. (b) 68.4 and 131.6; it settles at 131.6; it dies out. (c) 40 years. (d) 31.8 years; almost nothing. (e) Level 100, catch 20; the catch shrinks with the stock.

</details>

**8.** In the morning a restaurant finds its freezer without power. At 8:00 the food has −9 °C, at 10:00 it has −7 °C. The room has 20 °C, and before the failure the freezer had −18 °C.

- (a) Write down the law and find its constant from the two readings.
- (b) When did the power fail?
- (c) The thermometer may be wrong by 0.1 degrees in each reading. How much does that change the answer?
- (d) The cook wants to use the formula to find out when the food will have +5 degrees. Why is that not allowed?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) What counts is the distance to the room: d′ = −k d. At 8:00 d = 29, at 10:00 d = 27. So k = ½ ln(29/27) = 0.0357 per hour.

(b) Go backwards from 29 to 38: t = ln(38/29)/0.0357 = 7.6 hours. The power failed at about 0:25 in the night.

(c) In the worst case the distances are 29.1 and 26.9. Then k = 0.0393, and it is 6.8 hours from 38 to 29.1. Or they are 28.9 and 27.1, k = 0.0322, and it is 8.5 hours. So the failure was somewhere between 23:30 and 1:15. The two readings lie close together, and a small mistake in them is a large mistake in their difference.

(d) Food is mostly water, and at about −1 °C it begins to melt. During the melting all the heat goes into the ice and none into the temperature. The law has a resting place that the formula knows nothing about. It would promise +5 degrees much too early.

**Check.** 38 · $$e^{-0.0357 \cdot 7.6}$$ = 28.97 ✓.

**Answer:** (a) k = 0.0357 per hour. (b) At about 0:25. (c) By almost an hour in each direction. (d) At −1 °C the food melts, and the law stops.

</details>

**9.** An aircraft measures its height with a barometer. The pressure p falls with the height h because each layer of air carries the layers above it:

$$\frac{dp}{dh} = -\frac{M g}{R\,T}\,p$$

with Mg/R = 0.03417 kelvin per metre and T in kelvin.

- (a) Let T = 288 everywhere. Solve the equation. Where does the number 8,400 metres come from that was simply given in the mixed practice of Stage 4?
- (b) In truth the air gets colder on the way up: T = T₀ − 0.0065h. Separate again and solve.
- (c) The instrument in the cockpit is built for T₀ = 288. Today the ground has only 265 kelvin (−8 °C). The pressure on the ground is the usual one. The instrument shows 3,000 metres. How high is the aircraft?
- (d) On the map there is a mountain of 2,800 metres. What do pilots say about warm and cold air?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) dp/p = −(0.03417/288) dh, so p = p₀ $$e^{-h/H}$$ with H = 288/0.03417 = 8,430 metres.

(b) Now the right side has a factor that depends on h, and it separates all the same:

$$\begin{aligned} \ln\frac{p}{p_0} &= -\int_0^h \frac{0.03417\,ds}{T_0 - 0.0065\,s} \\[4pt] &= \frac{0.03417}{0.0065}\,\ln\frac{T_0 - 0.0065h}{T_0} \end{aligned}$$

The factor in front is 5.257, so

$$p = p_0\left(1 - \frac{0.0065\,h}{T_0}\right)^{5.257}$$

(c) The instrument measures only p. In the formula p depends on h/T₀ alone. The same pressure means the same value of h/T₀. So the true height is 3,000 · 265/288 = 2,760 metres. That is 240 metres *lower* than shown. No calculation of p is needed.

(d) The aircraft that shows 3,000 would hit the mountain of 2,800. Cold air is denser, so the layers of pressure lie closer together. Pilots learn the sentence "from warm to cold, look out below", and for cold days there are tables with corrections.

**Check.** The pressure at 3,000 metres on a normal day: 1,013 · 0.9323$$^{5.257}$$ = 701 hectopascals. With (a) it would be 710. The two models are close, because T changes by only 7 per cent on the way ✓.

**Answer:** (a) H = 288/0.03417 = 8,430 m. (b) p = p₀(1 − 0.0065h/T₀)$$^{5.257}$$. (c) 2,760 metres. (d) Cold air makes the instrument show too much.

</details>

**10.** A steel ball lies on the side of a bowl that is filled with honey. The honey is so thick that the ball has no swing. It simply creeps downhill, with a speed equal to the slope of the bowl. If the bowl has the shape h(x), then x′ = −h′(x). Take x = 1 at the start, and minutes for the time.

- (a) Bowl A is h = x²/2. When is the ball at 0.1, and when at 0.01?
- (b) Bowl B is h = x⁴/4. It has a flat bottom. The same questions.
- (c) A computer program looks for the lowest point of a function by always taking a small step downhill. On two different tasks its error falls like this. Task 1: 0.1 after 230 steps, 0.01 after 460. Task 2: 0.1 after 500 steps, 0.01 after 50,000. What do you know about the ground at the bottom?
- (d) In which bowl does the ball arrive? And what if h = $$x^{3/2}$$ for x ≥ 0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x′ = −x, so x = $$e^{-t}$$. For 0.1 it takes ln 10 = 2.3 minutes, for 0.01 it takes 4.6. Every further digit costs the same.

(b) x′ = −x³. Separate: the integral of du/u³ from x to 1 is ½(1/x² − 1). So

$$x = \frac{1}{\sqrt{1 + 2t}}$$

For 0.1: (100 − 1)/2 = 49.5 minutes. For 0.01: (10,000 − 1)/2 = 5,000 minutes, three and a half days. Every further digit costs a hundred times as much.

(c) Task 1 needs the same number of steps for each digit. The bottom is a normal bowl with a second derivative that is not 0. Task 2 needs a hundred times as many. The bottom is flat like x⁴. No faster computer helps there. You need a method that uses the curvature, such as Newton's method (lesson 9.16).

(d) In A and B the clock integrals ∫du/u and ∫du/u³ are infinite at 0. The ball never arrives. With h = $$x^{3/2}$$ the slope is 1.5√x, and ∫du/(1.5√u) from 0 to 1 is 1.33. The ball is at the bottom after 1 minute and 20 seconds. This bowl has a sharp bottom.

**Check.** (b) x′ = −(1 + 2t)$$^{-3/2}$$ = −x³ ✓.

**Answer:** (a) 2.3 and 4.6 minutes. (b) 49.5 and 5,000 minutes. (c) Task 1: curved. Task 2: flat, like x⁴. (d) In neither. With $$x^{3/2}$$ it arrives after 1.33 minutes.

</details>

### Stretch

**11.** In 1920 Raymond Pearl and Lowell Reed laid a logistic curve through the census of the United States. The population in millions was 3.929 in 1790, 23.192 in 1850 and 91.972 in 1910.

- (a) The three years have equal distances. What does that mean for the three odds y/(K − y)? Derive a formula for K that contains only the three numbers.
- (b) Calculate K.
- (c) Find r, and with it the forecasts for 1950, 2000 and 2020. The true values were 151, 281 and 331.
- (d) The forecast was excellent for a generation and then failed. Was the calculation wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The logarithms of the odds make equal steps, so the odds make equal *quotients*. The square of the middle one is the product of the others:

$$\left(\frac{y_1}{K - y_1}\right)^2 = \frac{y_0}{K - y_0}\cdot\frac{y_2}{K - y_2}$$

Multiply out. The terms without K cancel, and one K can be divided out:

$$K = \frac{y_1\bigl(y_1(y_0 + y_2) - 2y_0y_2\bigr)}{y_1^2 - y_0y_2}$$

(b) y₁(y₀ + y₂) = 2,224.1, 2y₀y₂ = 722.7, y₁² − y₀y₂ = 176.5. So

$$K = \frac{23.192 \cdot 1{,}501.4}{176.51} = 197.3$$

The country would never have more than 197 million people.

(c) The odds in 1850 are 23.192/174.08 = 0.1332, in 1910 91.972/105.30 = 0.8734. So r = ln(6.557)/60 = 0.03134 per year. With K/y₀ − 1 = 49.21:

$$y = \frac{197.3}{1 + 49.21\,e^{-0.03134\,(t - 1790)}}$$

1950: 148.7. 2000: 184.7. 2020: 190.3.

{% include figure.html name="fd-census" caption="The curve through three censuses, and what came later. Until 1950 it is a success. Then the country leaves it." %}

(d) No. The *law* stopped being true. A logistic curve says: the ceiling is fixed, and the growth depends on nothing but the number that is already there. Then came immigration under new laws, better medicine and a generation of large families. The curve knew nothing of that. A good fit in the past shows that the law was true in the past. It cannot promise that it stays true.

There is one more point. The last census lies almost at the bend, which came in 1914. That is why K could be calculated at all.

**Check.** The curve in 1850: 1 + 49.21 · $$e^{-1.880}$$ = 8.508, and 197.3/8.508 = 23.19 ✓.

**Answer:** (a) See the formula. (b) 197 million. (c) r = 0.0313; 148.7, 184.7 and 190.3 million. (d) The calculation was right, the assumption of a fixed ceiling was not.

</details>

**12.** In 1960 the journal Science printed an article by Heinz von Foerster and two colleagues with the title "Doomsday: Friday, 13 November, A.D. 2026". It says that on this day the number of people on earth would become infinite. Follow the idea with two values: 1.65 billion people in 1900 and 3.02 billion in 1960.

- (a) The authors noticed that the *share* by which mankind grows each year had itself risen with the number of people. Write this as an equation. On which scale does y run evenly?
- (b) Use the two values. When is doomsday?
- (c) What does your formula say for 1800, 2000 and 2020? The estimates are 1.0, 6.1 and 7.8 billion.
- (d) By how many per cent does mankind grow in 1960 according to the formula, and in 2000? In truth it was about 1.3 per cent in 2000. What had changed?
- (e) What should you think when a formula for something real becomes infinite?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The share is y′/y, and it is like y: y′/y = c y, so y′ = c y². By Step 6 the reciprocal 1/y runs evenly.

(b) 1/1.65 = 0.6061 and 1/3.02 = 0.3311. In 60 years it fell by 0.2750, that is 0.004583 a year. It is 0 after another 0.3311/0.004583 = 72 years, in 2032. With more data the authors came to 2026.

(c) y = 1/(0.004583 · (2032.3 − t)) = 218.2/(2032.3 − t).

1800: 0.94. 2000: 6.76. 2020: 17.7. (With more digits the last one is 17.8. So close to a pole every rounding counts.) The first is good, and it was not used. The second is 11 per cent too high. The third is more than twice the truth.

(d) c = 0.004583 per year and billion. 1960: 0.004583 · 3.02 = 1.4 per cent. 2000: 0.004583 · 6.76 = 3.1 per cent, instead of 1.3. In the late 1960s the share reached its highest value, about 2 per cent, and since then it has been falling. More people no longer meant faster growth, because families became smaller.

(e) That the law ends *before* that point. Nothing real becomes infinite. A pole in the formula is a reliable forecast of one thing only: some assumption will break before then. The useful question is which one, and when.

**Check.** 218.2/(2032.3 − 1900) = 1.65 and 218.2/72.3 = 3.02 ✓.

**Answer:** (a) y′ = cy², on the scale 1/y. (b) About 2032. (c) 0.94, 6.76 and 17.7 billion. (d) 1.4 and 3.1 per cent; the share stopped rising. (e) An assumption breaks before that.

</details>

**13.** A lorry pulls a long trailer. The hitch runs exactly along a straight line. The wheels of the trailer are a = 9 metres behind it, and they are still y₀ = 3 metres to the side after a bend. Wheels do not slide sideways. So the trailer's wheels always roll straight *towards the hitch*.

- (a) Let s be the way that the wheels have rolled. Show that dy/ds = −y/a.
- (b) How far must they roll until they are 30 centimetres beside the line? And 10 centimetres?
- (c) The hitch goes a different way X. Show that dX/ds = a/√(a² − y²), and find X for the way from 3 metres to 30 centimetres.
- (d) After a sharp corner of 90 degrees the wheels start at y₀ = a. How far must the hitch go until they are half a metre from the line? What does that mean for a cyclist on the inside of the corner?
- (e) When the lorry goes *backwards*, only a sign changes. Why is it so hard to push a trailer, and why is a short one harder than a long one?

<details class="check" markdown="1">
<summary>Solution</summary>

{% include figure.html name="fd-trailer" caption="The hitch runs along the line, the wheels follow. The rod between them is always 9 metres long and always a tangent to the path of the wheels." %}

(a) The rod has the length a, and it goes from the wheels down to the line, a height of y. So its slope per metre of rod is −y/a. The wheels roll in the direction of the rod. On a piece ds they lose the height (y/a) ds.

(b) That is the equation of the rope with a minus: y = 3 $$e^{-s/9}$$. For 0.3: 9 ln 10 = 20.7 metres. For 0.1: 9 ln 30 = 30.6 metres.

(c) The hitch is at X = x + √(a² − y²), where x is the place of the wheels along the line. On a piece ds the wheels go forward by √(a² − y²)/a · ds. And with y the root changes by −y dy/√(a² − y²) = y²/(a√(a² − y²)) ds. Together

$$\frac{dX}{ds} = \frac{(a^2 - y^2) + y^2}{a\sqrt{a^2 - y^2}} = \frac{a}{\sqrt{a^2 - y^2}}$$

Take y as the ruler. With ds = −a dy/y

$$\begin{aligned} X &= a^2\int_{y_1}^{y_0}\frac{dy}{y\sqrt{a^2 - y^2}} \\[4pt] &= a\left[\ln\frac{a + \sqrt{a^2 - y^2}}{y}\right]_{y_0}^{y_1} \end{aligned}$$

(the triangle of lesson 10.7). For y = 0.3 the logarithm is 4.094, for y = 3 it is 1.763. So X = 9 · 2.331 = 21.0 metres, hardly more than the 20.7 of the wheels.

(d) At y₀ = a the logarithm is ln 1 = 0. At 0.5 it is ln((9 + 8.986)/0.5) = 3.583. So X = 32 metres. The wheels cut the corner. For many metres they roll far inside the path of the cab. Whoever stands next to the cab on the inside of the bend stands exactly where the wheels will be. That is why you never wait there.

(e) Then dy/ds = +y/a, and every small mistake grows like $$e^{s/a}$$. After 10 metres a short trailer with a = 2 has made $$e^{5}$$ = 148 centimetres out of one. The long one with a = 9 has made 3. The driver has to correct all the time, and with a short trailer there is much less time for it.

**Check.** At y = 3 the factor dX/ds is 9/√72 = 1.06, and at 0.3 it is 1.0006. So X must be a little larger than s ✓.

**Answer:** (a) The rod is the tangent. (b) 20.7 and 30.6 metres. (c) 21.0 metres. (d) 32 metres; the wheels come far inside. (e) Mistakes grow by the factor e on every a metres.

</details>

## In a paper

**The paper.** Stuart Staniford, Vern Paxson and Nicholas Weaver, "How to 0wn the Internet in Your Spare Time", USENIX Security Symposium, 2002. (The 0 in the title is a zero. It is how people wrote in that corner of the internet.)

**The question.** On 19 July 2001 a program called Code Red spread by itself from one web server to the next. It did not need any person to open a file. Within a day hundreds of thousands of machines had it. The authors wanted to know how fast such a thing can be, because the people who defend a network have to be faster. For that they needed a law.

**The law.** They do what the deckhand did, and look at one small step. N is the number of machines with the weak spot, and a is the share of them that is already infected. In the time dt

> N da = (N a)K(1 − a)dt.

Read it from left to right. N da is the number of new victims. N a machines are searching. Each of them would find K others per hour if all were still free. But only the share 1 − a is still free. Divide by N dt, and you have the equation of Step 5 with the ceiling 1:

$$\frac{da}{dt} = K a\,(1 - a)$$

The authors write that this equation "has been well known for many years as the logistic equation". Their solution is

$$a = \frac{e^{K(t - T)}}{1 + e^{K(t - T)}}$$

"where T is a constant of integration that fixes the time position of the incident". You can say it more clearly: at t = T the exponent is 0 and a = ½. *T is the hour at which half of the machines are infected.*

**The numbers.** A chemistry service had counted how many attempts reached its own network in each hour of that day. The authors laid the curve through the counts and found K = 1.8 per hour and T = 11.9, that is six minutes before noon.

{% include figure.html name="fd-worm" caption="The share of infected machines on 19 July 2001, by the formula with K = 1.8 and T = 11.9. The time is that of the central United States. Between the two outer marks lie five hours." %}

**By hand.** The logarithm of the odds is K(t − T). One per cent means odds of 1 to 99, ninety-nine per cent the reverse. So from the first to the last the logarithm grows by 2 ln 99 = 9.19, and that takes 9.19/1.8 = 5.1 hours. At 9:21 in the morning one machine in a hundred had it, at 14:27 only one in a hundred did not.

And when did it begin? The paper speaks of upwards of 300,000 machines. If the first was a single one, the odds were 1 to 300,000. The way from there to ½ takes ln(300,000)/1.8 = 7.0 hours. So it started a little before five in the morning. *Seven hours for the first half, and for almost four and a half of them less than one machine in a hundred had it.*

**A trap in one sentence.** The paper says that in the early stages "each infected server was able to find about 1.8 other servers per hour". So one machine becomes 2.8 after an hour? No. The new ones begin to search at once. After one hour it is $$e^{1.8}$$ = 6.0, and the number doubles every 23 minutes. A rate per hour is not a factor per hour (lesson 4.2).

**A sentence that needs a footnote.** About the speed of the whole process the authors write:

> The rate at which this happens depends only on K (the rate at which one machine can compromise others), and not at all on the number of machines.

In the formula that is true, for N has cancelled. But what is K? The program chose its next address by chance among all 2³² addresses. The more machines have the weak spot, the more often it hits one. So N is *inside* K. A little later the authors use exactly that. On 1 August the program woke up again, and this time the counts gave only K = 0.7:

> this lower spread rate indicates that the number of vulnerable systems was a little less than 40% as many as the first time around.

0.7/1.8 = 0.39. Both sentences are right, but only if you ask each time what is kept fixed.

**Work it.**

- (a) Show that the solution of the paper fits the equation. Use the logarithm of the odds, and you need two lines.
- (b) A machine makes s attempts per second, each to a random address out of 2³² = 4.295 · 10⁹. Write K in terms of s and N. What was s in July, if N = 300,000?
- (c) For a test the authors let a computer play through a spread with 10 attempts a second and 300,000 machines. They fitted K = 2.6. What does your formula say?
- (d) Suppose half of all owners had repaired their machines before 19 July. What does that change for the *other* half? Compare the hours from the first machine to one half.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From the formula, 1 − a = 1/(1 + $$e^{K(t-T)}$$), so a/(1 − a) = $$e^{K(t-T)}$$ and ln a − ln(1 − a) = K(t − T). Differentiate both sides: a′/a + a′/(1 − a) = K. The left side is a′/(a(1 − a)). So a′ = Ka(1 − a) ✓.

(b) In an hour a machine makes 3,600 s attempts. Each hits a weak machine with the chance N/2³². So

$$K = \frac{3{,}600\,s\,N}{2^{32}}$$

For K = 1.8 and N = 300,000 that gives s = 1.8 · 4.295 · 10⁹/(1.08 · 10⁹) = 7.2 attempts per second.

(c) 3,600 · 10 · 300,000/2³² = 2.51. They found 2.6. The two are 3 per cent apart. In the beginning, when only a handful of machines are infected, chance decides, and no smooth formula can follow that exactly.

(d) N is halved, so K is halved: 0.9 per hour. The way from the first machine to one half of the 150,000 takes ln(150,000)/0.9 = 13.2 hours instead of 7.0. At midnight UTC, which was 19:00 there, the program stopped by itself. From about five in the morning that is 14 hours. So the others would have had almost a whole day to react. Whoever repairs a machine protects not only that one. It is the same with vaccination.

</details>

**Four things for a reader.** When a paper derives an equation, look for the sentence about one small step, and check each factor in words. When there is a constant like T in the solution, find out what happens at that moment. When a sentence says "does not depend on N", ask whether N hides inside another letter. And when a rate is given per hour, do not add it, use it in an exponent.

## In code

Optional. Nothing later depends on it.

The program has two tools. The clock adds up how long each piece takes, for equations in which the rate depends on y alone. Euler's method walks in small steps, and it can do every equation of this lesson, also the one that does not separate.

```python
from math import exp, log


def clock(rate, a, b, strips=1000):
    """How long y needs from a to b if y' = rate(y): Simpson's rule on 1/rate."""
    h = (b - a) / strips
    total = 1 / rate(a) + 1 / rate(b)
    for k in range(1, strips):
        total += (4 if k % 2 else 2) / rate(a + k * h)
    return total * h / 3


def euler(rule, t, y, end, steps):
    """Walk from t to end. Each step keeps the rate of its left end."""
    h = (end - t) / steps
    for k in range(steps):
        y += h * rule(t + k * h, y)
    return y


def compare(name, rule, t, y, end, truth, walk=euler):
    print(f"{name}: the truth is {truth:.4f}")
    last = None
    for steps in (10, 100, 1000, 10000):
        miss = walk(rule, t, y, end, steps) - truth
        better = "" if last is None else f"  {last / miss:6.1f} times better"
        print(f"  {steps:>6} steps: miss {miss:>16.7f}{better}")
        last = miss


if __name__ == "__main__":
    turns = clock(lambda pull: 0.25 * pull, 100, 20000)
    print(f"rope: {turns:.2f} radians, by hand {4 * log(200):.2f}")
    print(f"pool: {clock(lambda y: 0.04 * (y - 0.3), 1.5, 5):.2f} hours")
    story = lambda t, y: y * (1 - y / 1000)
    compare("t - y", lambda t, y: t - y, 0, 1, 1, 2 / exp(1))
    compare("story", story, 0, 1, 9, 1000 / (1 + 999 * exp(-9)))
```

```text
rope: 21.19 radians, by hand 21.19
pool: 34.13 hours
t - y: the truth is 0.7358
      10 steps: miss       -0.0384020
     100 steps: miss       -0.0036942    10.4 times better
    1000 steps: miss       -0.0003680    10.0 times better
   10000 steps: miss       -0.0000368    10.0 times better
story: the truth is 890.2449
      10 steps: miss     -437.3733128
     100 steps: miss      -22.3913550    19.5 times better
    1000 steps: miss       -2.0361247    11.0 times better
   10000 steps: miss       -0.2017186    10.1 times better
```

Ten times as many steps make the miss ten times smaller. But look at the story in the village. With ten steps the program says 453 people instead of 890. In the early days each step was a little too short, and in exponential growth a small delay at the beginning is a large one at the end.

**Your turn.** Each step uses the rate at its left end. In lesson 10.9 the middle of a strip was much better. Do that here: go half a step with the first rate, find the rate *there*, and use it for the whole step. How much better does it get when you take ten times as many steps?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def midpoint(rule, t, y, end, steps):
    """Feel half a step ahead, then use the rate found there."""
    h = (end - t) / steps
    for k in range(steps):
        s = t + k * h
        half = y + h / 2 * rule(s, y)
        y += h * rule(s + h / 2, half)
    return y


compare("t - y", lambda t, y: t - y, 0, 1, 1, 2 / exp(1), midpoint)
compare("story", lambda t, y: y * (1 - y / 1000), 0, 1, 9,
        1000 / (1 + 999 * exp(-9)), midpoint)
```

```text
t - y: the truth is 0.7358
      10 steps: miss        0.0013231
     100 steps: miss        0.0000124   107.1 times better
    1000 steps: miss        0.0000001   100.7 times better
   10000 steps: miss        0.0000000   100.1 times better
story: the truth is 890.2449
      10 steps: miss      -45.5864250
     100 steps: miss       -0.6258497    72.8 times better
    1000 steps: miss       -0.0065571    95.4 times better
   10000 steps: miss       -0.0000659    99.5 times better
```

Ten times as many steps, and the miss is a hundred times smaller. The method asks for the rate twice per step, so it costs twice as much. For t − y a hundred steps of this kind are better than ten thousand of the other. In Stage 15 the idea is taken two steps further.

</details>
