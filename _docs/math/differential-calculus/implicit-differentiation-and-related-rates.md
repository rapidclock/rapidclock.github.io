---
title: "Implicit Differentiation and Related Rates"
description: "An equation that stays true while things change can be differentiated as it stands, without being solved first. That one move gives the speed of a boat from the speed of a rope, the slope of a curve that is not the graph of any function, and the rate at which the solution of an equation moves when a number in the equation moves. You learn the five moves for rates that hang together, how to read an equation in x and y as a shoreline, where a shoreline has no slope, and why a solution reacts without bound when feedback reaches 1."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/differential-calculus/the-chain-rule/
  - /math/differential-calculus/products-and-quotients/
  - /math/differential-calculus/exponentials-and-logarithms/
  - /math/differential-calculus/trigonometric-inverse-and-hyperbolic-functions/
  - /math/advanced-algebra/conic-sections/
next:
  - /math/differential-calculus/linear-approximation-and-error-propagation/
---

## The problem

A dinghy is being hauled in to a harbour wall. An electric winch stands on top of the wall, 3 metres above the ring on the bow of the boat, and winds in rope at a steady half metre a second. The owner stands beside it with a hand on the switch. The rope comes in evenly, the boat comes closer, and everything looks under control. A few seconds later the boat strikes the wall hard enough to crack its bow.

The winch did nothing wrong. It never turned faster than at the start. The trouble is in the triangle. The rope is the slanted side of a right triangle, the wall is the upright side, and the boat moves along the level side. If L is the length of rope that is still out and x the distance of the boat from the wall, both in metres, then at every moment

$$x^2 + 3^2 = L^2$$

The winch decides how fast L shrinks. The owner needed to know how fast x shrinks.

There is a way to find out with the tools that the stage already has. Solve the relation for x, which gives $$x = \sqrt{L^2 - 9}$$, write L as a function of the time, and differentiate the chain. Lesson 9.5 did this for a passing ambulance. It works here because this relation can be solved for x. Most relations cannot be solved for the letter that is wanted, and some of the most useful ones cannot be solved for any letter.

This lesson differentiates the relation without solving it. The equation holds at every moment. So its two sides are one and the same function of the time, written in two ways, and they must change at the same rate. Differentiate each side as it stands, and out comes an equation between the two rates. Step 1 does it in two lines. Here is the result for the dinghy.

| rope out | boat from wall | boat's speed |
| --- | --- | --- |
| 7.80 m | 7.20 m | 0.542 m/s |
| 5.00 m | 4.00 m | 0.625 m/s |
| 3.75 m | 2.25 m | 0.833 m/s |
| 3.25 m | 1.25 m | 1.300 m/s |
| 3.05 m | 0.55 m | 2.773 m/s |

The boat is faster than the rope at every moment, and the nearer it comes the worse it gets. Over the last half metre it moves at more than five times the speed of the rope.

{% include figure.html name="impl-winch" caption="From each position of the boat to the next the winch has taken in the same length of rope, 1.2 metres. The boat has to cover more water than that each time, and far more when the rope is steep. The small arrows on the right show why: only the part of the boat's motion that points along the rope shortens the rope." %}

The same move answers two other kinds of question, and they look different only at first sight.

A circle is not the graph of a function, because a vertical line meets it twice. It has a tangent at every point all the same. The equation of the circle holds at every point of it, so it can be differentiated as it stands, and the slope comes out without a formula for y.

An equation with a number in it, such as a price, a load or the weight of a network, has a solution that moves when the number moves. The equation holds for every value of the number, so it can be differentiated as it stands, and the rate at which the solution moves comes out without a formula for the solution. In a paper this is called **implicit differentiation**, and there are neural networks that are trained with it. The section "In a paper" reads the paper that introduced one kind of them.

## Building the idea

### Step 1: Differentiate the relation, not a formula

During the haul, x and L are functions of the time t. Nobody has written them down, and nobody needs to. What is known is that

$$x(t)^2 + 9 = L(t)^2$$

at every moment t. Two expressions that are equal at every moment of a stretch of time are one function, and one function has one derivative. So the derivative of the left side is the derivative of the right side.

*The left side.* $$x(t)^2$$ is a chain: the time gives x, and x is squared. By the chain rule of lesson 9.5 its derivative is the outer rate 2x times the inner rate x′. The 9 does not change, so its derivative is 0.

*The right side.* In the same way, the derivative of $$L(t)^2$$ is 2L times L′.

$$2x\,x' = 2L\,L'$$

Divide by 2x.

$$x' = \frac{L}{x}\,L'$$

That is an equation between the two rates, and it holds at every moment. Take the moment with 5 metres of rope out. Then x = 4, and the winch gives L′ = −0.5, with a minus because the rope gets shorter.

$$x' = \frac{5}{4} \cdot (-0.5) = -0.625 \text{ m/s}$$

The boat closes on the wall at 0.625 metres a second while the rope comes in at 0.5.

Test it with a real step. A fifth of a second later the rope is 4.9 metres long, and the boat is at $$\sqrt{4.9^2 - 9} = \sqrt{15.01} = 3.8743$$ metres. It has moved 0.1257 metres in 0.2 seconds, which is 0.629 metres a second. That is the average over a step during which the boat was already speeding up, so it lies a little above 0.625. ✓

**Three things to read off the result.**

*The boat is always faster than the rope.* The factor $$\tfrac{L}{x}$$ is the slanted side of a right triangle over a shorter side, so it is larger than 1 at every moment.

*There is no limit to it.* Near the wall, L is close to 3 and x is close to 0. The factor grows without bound. A winch that never slows down pulls the boat into the wall at whatever speed the rope, the bow or the wall will stand.

*Nothing was solved.* No square root was differentiated, and the functions x(t) and L(t) were never found. The calculation needed the relation, the values at the moment in question and one of the two rates.

**Why the boat has to be faster.** The rope gets shorter only through motion along the rope. The boat moves along the water, and only a share of that motion points along the rope. If the rope makes the angle θ with the water, that share is cos θ, which is $$\tfrac{x}{L}$$ in the triangle. The boat's speed v, times that share, has to equal the speed of the rope:

$$v \cdot \frac{x}{L} = 0.5 \qquad\text{so}\qquad v = 0.5 \cdot \frac{L}{x}$$

Far out, the rope lies nearly flat, almost all of the boat's motion is along the rope, and the two speeds are nearly equal. Close in, the rope is steep. The boat then moves almost at a right angle to the rope, and it has to move a long way to shorten the rope a little.

Mixed practice 6 had this picture once before, with a ladder that slides down a wall. It multiplied out the relation for a small step of each end, dropped the squares of the small steps, and concluded that the two ends "must move by the same amount along the ladder". The derivative of the relation does all of that in one move.

**One relation, read in both directions.** The ambulance of lesson 9.5 drove along one side of such a triangle at 25 metres a second, and the question was how fast the slanted side changes. The answer there was 25 times $$\tfrac{x}{d}$$, less than 25. That is the equation $$2x\,x' = 2L\,L'$$ again, solved for the other rate. A formula such as $$x = \sqrt{L^2 - 9}$$ has a direction: it turns L into x. A relation between rates has none. Whichever rate is known, the other one follows.

### Step 2: Five moves, and the mistake that everybody makes once

Problems of this kind are called **related rates**: two or more quantities change, a relation ties them together, and one rate is asked for from the others. They are all worked in the same five moves. Here they are on a second case.

A conveyor belt drops road salt on the floor of a depot, half a cubic metre a minute. Loose salt will not lie steeper than a certain slope. So the pile is a cone that keeps its shape while it grows, and its height is always 0.6 times the radius of its base. How fast does the top of the pile rise?

**Move 1: draw the thing at a general moment, and give a letter to everything that changes.** The radius r, the height h and the volume V change. The slope 0.6 and the flow 0.5 do not. A number written into the picture is a claim that this quantity never changes. A letter says that it may.

**Move 2: write down what holds at every moment.** A cone has the volume $$V = \tfrac{\pi}{3}\,r^2 h$$, and this pile has h = 0.6r.

**Move 3: differentiate with respect to the time.** Every letter that changes hands on its own rate as a factor. It is shortest to remove one letter first. With $$r = \tfrac{h}{0.6}$$,

$$V = \frac{\pi}{3} \cdot \frac{h^2}{0.36} \cdot h = 2.909\,h^3$$

$$V' = 8.727\,h^2\,h'$$

**Move 4: now, and only now, put in the numbers of the moment.** When the pile is 1.5 metres high,

$$\begin{aligned} 0.5 &= 8.727 \cdot 2.25 \cdot h' \\[4pt] \text{so}\quad h' &= 0.0255 \end{aligned}$$

metres a minute. That is 2.5 centimetres a minute. When the pile is 3 metres high, the same line gives 0.0064 metres a minute, a quarter of that.

**Move 5: check the sign, the unit and the size, and find a second route.** The height grows, and h′ is positive. Cubic metres a minute over square metres are metres a minute. For the second route, use the volume. At 1.5 metres the pile holds $$2.909 \cdot 1.5^3 = 9.82$$ cubic metres. A minute later it holds 10.32, and its height is the cube root of $$\tfrac{10.32}{2.909}$$, which is 1.525 metres. It rose by 2.5 centimetres. ✓

{% include figure.html name="impl-pile" caption="Left: the pile when it is 1.5 metres and 3 metres high. The salt of ten more minutes lies on the old pile as a layer of even thickness, measured straight up: 22 centimetres on the small pile and 6 on the large one. Right: the height against the time. The belt runs evenly, and the top rises more and more slowly." %}

**What the factor is.** The number $$8.727\,h^2$$ is $$\tfrac{\pi h^2}{0.36} = \pi r^2$$, the area of the floor under the pile. So the result reads

$$h' = \frac{V'}{\pi r^2}$$

The rate of the height is the flow divided by the area that the new material has to cover. The figure shows why. The pile keeps its slope, so the new surface is the old surface lifted straight up by the same small amount everywhere, and the new salt is a layer of that thickness over the whole floor of the pile. The same rule holds for water in a tank of any shape: the level rises at the flow divided by the area of the water surface. Problem 6 uses it for a swimming pool.

**The mistake: numbers too early.** Almost everybody makes it once. It goes like this.

> At the moment in question the radius is 2.5 metres. So $$V = \tfrac{\pi}{3} \cdot 6.25 \cdot h = 6.545\,h$$, and V′ = 6.545 h′. With V′ = 0.5, the height rises at 0.0764 metres a minute.

That is three times the true rate. The slip is in the first line. Putting r = 2.5 into the relation before differentiating says that the radius is 2.5 at every moment. A number has the derivative 0, so the rate of the radius has been thrown away. The formula $$6.545\,h$$ describes a different pile: a cone on a fixed base that gets steeper as it gets higher. Such a cone needs a third of the salt for each centimetre of height.

The unit of the wrong answer is right, and so is its sign. Two things do catch it. One is the second route of move 5. The other is a question: what would the picture look like if this number really stayed as it is?

**Two smaller rules.** A quantity that shrinks has a negative rate. Write a given rate with its sign, as in L′ = −0.5, and read the sign of the answer back into words. And when one of the quantities is an angle, measure it in radians. By lesson 9.7 the rules for the sine and the tangent hold in that unit only.

### Step 3: Rates in per cent

Many relations in science are products of powers. For those there is a shorter way, and it gives the answer in the form in which it is usually wanted.

Take the slow flow of a liquid through a thin tube: a drip line in a greenhouse, an injection needle, a small blood vessel. The volume Q that passes in a second is proportional to the pressure p that drives it and to the fourth power of the inner radius r. This is Poiseuille's law, and it is taken on trust here.

$$Q = k\,p\,r^4$$

The constant k holds the length of the tube and the thickness of the liquid. Suppose that p and r change with the time. Take the logarithm of both sides first. By the laws of lesson 4.4 the product becomes a sum.

$$\ln Q = \ln k + \ln p + 4 \ln r$$

Now differentiate. By lesson 9.6 the derivative of ln Q is $$\tfrac{Q'}{Q}$$, the rate of Q as a share of Q itself.

$$\frac{Q'}{Q} = \frac{p'}{p} + 4\,\frac{r'}{r}$$

In words: **the per cent rates add, and each one is weighted with its exponent.** Lesson 9.4 found that per cents add in a product, and lesson 9.6 that $$(\ln f)' = \tfrac{f'}{f}$$. Here the two serve a relation in which several things move at once.

Read it. A drip line slowly furs up with lime, and its inner radius shrinks by 1 per cent a month. If the pressure stays as it is, the flow falls by 4 per cent a month. If the flow is to stay as it is, the left side must be 0, and the pressure has to rise by 4 per cent a month.

**Two cautions.** A per cent rate is a rate. It describes small changes, and for a large one it is a first estimate only. A tube that has lost half its radius does not need $$4 \cdot 50 = 200$$ per cent more pressure. It needs $$2^4 = 16$$ times the pressure.

The second caution matters more. The relation has three letters that can change, and the equation between the rates has three rates. One equation gives one of them from the other two. So a question such as "how does the pressure react to the radius?" has no answer until somebody says what the third quantity does. "At the same flow" and "at the same pump setting" are different questions with different answers. Problem 9 is about a famous case in which the wrong thing was held fixed.

### Step 4: A curve that is not the graph of a function

Now leave the time out. The points (x, y) with

$$x^2 + y^2 = 25$$

are the circle of radius 5 round the origin. Lesson 3.1 had a circle among its curves that are not the graph of a function: a vertical line through the middle meets it twice. Above x = 3 lie the two points (3, 4) and (3, −4).

Every point of the circle has a tangent, though. And a short arc round the point (3, 4) is the graph of a function: on that arc there is one y for each x. Call it y(x). Nobody needs its formula. What matters is that the equation

$$x^2 + y(x)^2 = 25$$

holds for every x along the arc. So the two sides are the same function of x, and their derivatives with respect to x are equal. The derivative of $$x^2$$ is 2x. The derivative of $$y(x)^2$$ is a chain, exactly as $$x(t)^2$$ was in Step 1: the outer rate 2y times the inner rate y′. The right side is a constant.

$$2x + 2y\,y' = 0 \qquad\text{so}\qquad y' = -\frac{x}{y}$$

At (3, 4) the slope is $$-\tfrac34$$. At (3, −4) it is $$+\tfrac34$$.

{% include figure.html name="impl-circle" caption="The circle with its tangents at (3, 4) and (3, −4). Above one x lie two points with two slopes, so no formula in x alone can give the slope. At (5, 0) the tangent stands upright and has no slope at all." %}

**The answer contains y.** A formula y = f(x) gives a slope from x alone. A curve that a vertical line meets twice cannot do that, because above one x lie two points with two different slopes. The result $$-\tfrac{x}{y}$$ needs the whole point, and that is a feature of the method and no flaw.

**A check by the long way.** The upper half of the circle is the graph of $$y = \sqrt{25 - x^2}$$. By the chain rule its derivative is $$\tfrac{-x}{\sqrt{25 - x^2}}$$, which is $$-\tfrac{x}{y}$$. ✓ The lower half needs a second formula with a minus in front and a second differentiation. The one line above covered both.

**What the result means.** The radius from the origin to the point (x, y) has the slope $$\tfrac{y}{x}$$. The tangent has the slope $$-\tfrac{x}{y}$$. The product of the two is −1, and by lesson 1.6 that makes them perpendicular. The tangent to a circle stands at a right angle to the radius. Lesson 9.7 built the derivative of the sine on this fact. Here it falls out of two lines of algebra.

**The name.** A formula y = f(x) gives the function *explicitly*. An equation that x and y satisfy together gives it *implicitly*: the function is in there, but it has not been taken out. Differentiating such an equation as it stands is **implicit differentiation**.

You have done it four times already. A problem of lesson 9.5 found the derivative of the cube root from $$w^3 = x$$. Lesson 9.6 found the derivative of the logarithm from $$e^y = x$$. Lesson 9.7 found the derivatives of the arcsine and the arctangent from $$\sin y = x$$ and $$\tan y = x$$. Each of those curves was the graph of an inverse function. The method does not care whether the curve is the graph of anything.

**A second curve, with a product in it.** Take

$$x^2 + xy + y^2 = 7$$

and the point (1, 2) on it: 1 + 2 + 4 = 7. ✓ The middle term is a product of x and y(x), so it needs the product rule: its derivative is $$1 \cdot y + x \cdot y'$$.

$$2x + y + x\,y' + 2y\,y' = 0$$

Collect the terms with y′, and solve.

$$\begin{aligned} (x + 2y)\,y' &= -(2x + y) \\[4pt] \text{so}\quad y' &= -\frac{2x + y}{x + 2y} \end{aligned}$$

At (1, 2) that is $$-\tfrac{4}{5}$$. A check with a neighbour: for x = 1.01 the equation gives y = 1.99198, a fall of 0.00802 over a run of 0.01. ✓

However tangled the curve, the equation for y′ is of the first degree in y′: each term has either no y′ or one. So the last move is always the same: collect, factor out y′, divide. Step 5 says what the two collected pieces mean.

### Step 5: An equation as a shoreline

Lesson 5.12 took all points whose distances to two fixed points add up to a constant and got an ellipse. With a constant difference it got a hyperbola. Now keep the product of the two distances constant. Put the two fixed points at (3, 0) and (−3, 0). The squares of the distances from (x, y) to them are $$(x - 3)^2 + y^2$$ and $$(x + 3)^2 + y^2$$, and their product multiplies out to $$(x^2 + y^2 + 9)^2 - 36x^2$$. So the curve is

$$(x^2 + y^2 + 9)^2 - 36\,x^2 = c$$

where c is the square of the constant product. It is an equation of the fourth degree, and nobody would want to solve it for y.

**Read the left side as a height.** Think of a map, and of the number

$$F(x, y) = (x^2 + y^2 + 9)^2 - 36\,x^2$$

as the height of the ground at the point (x, y). The height is 0 at the two fixed points, where one of the distances is 0, and positive everywhere else. So the ground has two hollows. On the straight way from one hollow to the other the height is $$(x^2 - 9)^2$$: it climbs to 81 at the origin and falls again. Northwards from the origin it is $$(y^2 + 9)^2$$, which rises from 81. The origin is a pass, the lowest place on the ridge between the two hollows.

Now let water stand in this ground up to the level c. The curve F(x, y) = c is the shoreline. Below the level 81 there are two lakes. At 81 the water reaches the pass and the two lakes touch. Above 81 there is one lake.

{% include figure.html name="impl-shore" caption="Three shorelines of the same ground: at the level 52 two lakes, at 81 the two lakes touch at the pass, at 160 one lake. The tangent is drawn at the point (1, 2). Every place where a shoreline runs level lies on the dashed circle or on the vertical axis." %}

**The slope of a shore.** Differentiate the equation as it stands, with y = y(x). The first term is a chain: a square outside, and inside it $$x^2 + y(x)^2 + 9$$, whose derivative is 2x + 2y y′.

$$2\,(x^2 + y^2 + 9)\,(2x + 2y\,y') - 72\,x = 0$$

Sort the terms. Without y′ there is $$4x\,(x^2 + y^2 + 9) - 72x$$, which is $$4x\,(x^2 + y^2 - 9)$$. With y′ there is $$4y\,(x^2 + y^2 + 9)$$. Call the two pieces A and B.

$$\begin{aligned} A + B\,y' &= 0 \\[4pt] A &= 4x\,(x^2 + y^2 - 9) \\[4pt] B &= 4y\,(x^2 + y^2 + 9) \end{aligned}$$

$$y' = -\frac{A}{B}$$

Take the point (1, 2). The height there is $$(1 + 4 + 9)^2 - 36 = 160$$, so the point lies on the shore of the level 160. There $$A = 4 \cdot 1 \cdot (5 - 9) = -16$$ and $$B = 4 \cdot 2 \cdot 14 = 112$$, and the slope is $$\tfrac{16}{112} = \tfrac17$$, about 0.143. A check with a neighbour: above x = 1.1 the same shore lies at y = 2.0143, a rise of 0.0143 over a run of 0.1. ✓

The level c has dropped out. One formula gives the slope of every shoreline of this ground, and the level comes in only through the point that is put in.

**What A and B are.** Look at how A arose: from the x that stand in the open, with every y left as it was. It is the derivative of F with respect to x while y is held still. On the map that is the rate at which the ground rises when you walk east. In the same way B is the derivative with respect to y while x is held still, the rate at which the ground rises when you walk north. Lesson 9.3 had the name for such rates: A and B are the **partial derivatives** of F.

At (1, 2) the ground falls at the rate 16 towards the east and rises at the rate 112 towards the north. A small step of dx to the east and dy to the north changes the height by about

$$A\,dx + B\,dy$$

one part for each direction. Lesson 9.6 saw this pattern in $$x^x$$, with one part moving while the other waits, and Stage 13 makes a rule of it. To stay on the shore, the two parts have to cancel:

$$-16\,dx + 112\,dy = 0 \qquad\text{so}\qquad \frac{dy}{dx} = \frac{16}{112}$$

The shore runs in the one direction in which the height gained towards the north pays exactly for the height lost towards the east. That is all that $$y' = -\tfrac{A}{B}$$ says, for this ground and for every other.

{% include viz.html type="function-plot" family="shore" caption="Set the water level and move the place along the upper shore. The picture shows the tangent, and beside it the two rates A and B from which its slope is made. Try the levels 52, 81 and 160, and take the place towards an end of a lake and towards the pass." %}

**The recipe for any equation in x and y.**

1. Check that the point satisfies the equation.
2. Differentiate both sides with respect to x. Every y is a function of x: a term in y gets the factor y′ by the chain rule, and a product of x and y needs the product rule.
3. The result has the form A + B y′ = 0. Solve it: $$y' = -\tfrac{A}{B}$$.
4. Put the point in.

### Step 6: Where a shoreline has no slope

The formula $$-\tfrac{A}{B}$$ fails most often in one of three ways, and the ground with the two hollows shows all three. A fourth failure is the most dangerous, because the formula does not fail at all.

**B is 0 and A is not: the shore stands upright.** At the level 256 the shore passes through (5, 0), since $$(25 + 9)^2 - 36 \cdot 25 = 256$$. There A = 320 and B = 0. The ground does not rise towards the north at that place, so the only way to stay level is to walk north or south. The tangent is vertical. Near such a point the curve is not the graph of a function of x: to the left of x = 5 there are two points of the shore close by, and to the right there is none. It is the graph of a function of y, though. Swap the roles, treat x as x(y), and the same differentiation gives $$x' = -\tfrac{B}{A} = 0$$.

**A and B are both 0, on a shore that crosses itself.** The pass (0, 0) lies on the shore of the level 81, and there A = 0 and B = 0. The formula reads $$\tfrac00$$. At a pass the ground is level towards the east and towards the north, so the demand "stay level" does not pick out a direction. The shoreline crosses itself there and has two tangents. Problem 11 finds them.

**A and B are both 0, at a single point.** At the level 0 the "shoreline" consists of the two points (3, 0) and (−3, 0), the bottoms of the hollows. A and B are 0 there too. A single point has no tangent.

These two are the common cases and not the only ones. The curve $$y^2 = x^3$$ consists of $$y = x^{3/2}$$ and its mirror image, and at the origin the two meet in a sharp tip. There $$A = -3x^2$$ and $$B = 2y$$ are both 0 as well. So A = B = 0 does not say what the curve looks like. It says that the formula has nothing to tell, and that you have to look at the curve itself, as Problem 11 does.

**There is no curve, and the formula answers all the same.** At the level −5 the equation has no solution: the height is nowhere negative. Yet the differentiation runs through without a hitch and delivers the same A and B. In the same way, somebody who asks for the slope of the circle $$x^2 + y^2 = 25$$ at the point (2, 3) gets $$-\tfrac23$$ from the formula of Step 4. But 4 + 9 is 13, and the point is not on that circle. The number $$-\tfrac23$$ is the slope of another circle, the one through (2, 3).

{% include figure.html name="impl-fail" caption="Four ways in which an equation fails to give a slope. An upright tangent, a crossing, a single point, and an equation with no points at all. In the last case the formula still returns a number." %}

Implicit differentiation answers a question with an "if" in it: if there is a curve through this point, and if near the point it is the graph of a function with a derivative, what is the slope? It never tests the "if". Two checks do, and they are steps 1 and 3 of the recipe: put the point into the equation, and look at B.

**The guarantee.** If the point satisfies the equation and B is not 0 there, then near the point the curve is the graph of one function y(x), that function has a derivative, and the derivative is $$-\tfrac{A}{B}$$. This is the **implicit function theorem**. It needs A and B to be continuous near the point. For equations built from powers, exponentials, logarithms and waves they are, wherever they exist. The next section says why the theorem is true.

### Step 7: When a number in the equation moves

Lesson 6.9 solved the equation $$x = \cos x$$ by pressing the cosine key again and again, and found x = 0.7391. No formula gives that number. Now put a knob into the equation:

$$x = a \cos x$$

For a = 1 the solution is 0.739085. For another a it is another number, so the solution is a function x(a). Nobody can write it down. How fast does it move when the knob is turned?

The equation holds for every a. Differentiate both sides with respect to a. On the right stands a product of a and cos x(a), and the cosine is a chain.

$$x' = \cos x - a \sin x \cdot x'$$

Collect, and solve.

$$x' = \frac{\cos x}{1 + a \sin x}$$

At a = 1, with cos x = 0.739085 and sin x = 0.673612, that is $$\tfrac{0.739085}{1.673612} = 0.4416$$.

Use it. For a = 1.01 the solution should be near $$0.739085 + 0.01 \cdot 0.4416 = 0.743501$$. Pressing keys for a = 1.01 gives 0.743479. ✓ One solved equation and one derivative give good estimates for the solutions of all the equations nearby, without solving any of them, and the nearer the better. In applied work such a rate is called a **sensitivity**: how strongly the answer reacts to a number that went into the problem. Lesson 9.5 met the word for the same thing counted in per cent.

{% include figure.html name="impl-root" caption="The solution of x = a cos x is the place where the line y = x meets the curve y = a cos x. Raising a lifts the curve, and the crossing slides up along the line. Because the curve falls where it crosses, the crossing moves by less than the curve was lifted." %}

**Direct effect and feedback.** The same calculation works for every equation of the form x = f(x, a), where the unknown stands alone on the left and the right side contains both x and the knob. Differentiating the right side gives two parts. One comes from the a that stands in the open, with x held still. Call it D, the *direct effect* of the knob. The other comes from x, and it is some factor k times x′. Call k the *feedback*: it is the rate at which the right side reacts to x itself.

$$x' = D + k\,x' \qquad\text{so}\qquad x' = \frac{D}{1 - k}$$

For $$x = a \cos x$$ the direct effect is cos x and the feedback is −a sin x.

Here is what the formula means. Turn the knob a little. The right side moves at once by the direct effect, and x moves with it. But x also stands on the right, so the right side moves again, by k times as much. That moves x again, and the right side again, by k times k as much. The whole movement is the direct effect times

$$1 + k + k^2 + k^3 + \cdots = \frac{1}{1 - k}$$

by the geometric series of lesson 5.4, as long as k lies between −1 and 1. For the cosine equation k = −0.674: the feedback works against every push, and the solution moves only $$\tfrac{1}{1.674} = 0.60$$ times as far as the direct effect alone would carry it. A feedback of +0.8 would do the opposite and carry it 5 times as far. Economists call the factor $$\tfrac{1}{1 - k}$$ a multiplier, and engineers meet it in every circuit that feeds its output back to its input.

**The same k decides two things.** Lesson 5.6 found that a rule of the form "next x = r times x plus a constant" pulls every start towards its fixed point when r lies between −1 and 1, and lab 5 read a paper that applies the same test to curved rules, with the steepness at the fixed point in the place of r. That steepness is this k. So as long as k lies strictly between −1 and 1, pressing the key again and again closes in on the solution from any start near it, the rounds of feedback die out as well, and the formula for x′ is safe. For other k the story of the rounds breaks down, because its series has no sum. The formula does not break down with it. It came from differentiating the equation, and all it needs is that k is not 1. Example 3 uses it with k = 2.22.

When k comes close to 1, the bottom 1 − k comes close to 0, and the solution reacts more and more violently to the knob. At k = 1 the formula has nothing to divide by. That is the B = 0 of Step 6 in another place. Usually it means that the solution is about to vanish or to split in two. (Not always: the solution of $$x^3 = a$$ passes a = 0 unharmed, only infinitely fast.) Example 3 walks up to a place where it vanishes.

### Step 8: Where the method stops

- **The relation has to hold along a stretch, not at one moment.** "The two cars are 500 metres apart right now" is a fact about one moment, and it says nothing about any rate: two cars side by side can have any two speeds. $$s^2 = x^2 + y^2$$ holds as long as the cars drive, and it can be differentiated. Before you differentiate an equation, ask for which times, or for which points, it is true.
- **The answer belongs to one moment or one point.** The boat's speed was 0.625 metres a second with 5 metres of rope out, and it was different a second later. A rate from this method is a snapshot.
- **It does not test whether the point exists.** Step 6: put the point into the equation, and look at B.
- **What is held fixed is part of the question.** Step 3: a relation between three changing quantities gives one rate from two others, and the answer changes with what the third quantity is told to do.
- **It needs smooth pieces.** The points with $$\lvert x \rvert + \lvert y \rvert = 1$$ form a square that stands on a corner. Along each side the method gives the slope 1 or −1. At the four corners there is no slope, and no differentiation will find one.
- **More than one free letter waits for Stage 13.** In this lesson everything moves along one line: all quantities depend on the time alone, or y depends on x alone. The height of a ground depends on two free letters, and this lesson only walked along its shorelines. Stage 13 leaves the shoreline.

## Where the formula comes from

Three things were used in the steps without proof: that both sides of an equation may be differentiated, that the result is always of the first degree in the unknown rate, and that there really is a function behind the curve. Here are the reasons.

**Both sides may be differentiated, if the equation holds on a stretch.** The derivative of a function at a place is the limit of difference quotients, and a difference quotient uses the values of the function at that place and at places nearby. If two expressions give the same value at every x of an interval, their difference quotients inside that interval are the same numbers, and so are the limits. That is the whole argument.

It needs the stretch. The expressions $$x^2$$ and x are equal at x = 1, and their derivatives there are 2 and 1. Equal at one place says nothing about the places nearby, and a derivative is made of those.

**The result is of the first degree in y′.** An equation in x and y is built from x, from y and from constants by adding, multiplying and chaining. Go through the three rules that differentiate such a build.

- The sum rule adds the derivatives of the parts.
- The product rule gives a sum in which every term contains the derivative of one factor and the other factors untouched.
- The chain rule multiplies an outer rate, which contains no derivative of x or y, by the derivative of what is inside.

So however deep the build, every term of the result contains exactly one derivative of a single letter at its far end. For the letter x that derivative is 1. For the letter y it is y′. Collect the terms that end in x, and call their sum A. Collect the terms that end in y, and call their sum B y′. Then

$$\bigl(F(x, y(x))\bigr)' = A + B\,y'$$

with no $$y'^2$$ and no y′ inside another function. This also shows what A and B are. If y were a constant, every term that ends in y would vanish, and A alone would remain: A is the derivative with respect to x with y held still. In the same way B is the derivative with respect to y with x held still. A single term shows the pattern:

$$\left(x^m\,y^n\right)' = m\,x^{m-1}\,y^n + n\,x^m\,y^{n-1}\,y'$$

The first part treats $$y^n$$ as a constant factor. The second treats $$x^m$$ as one, and ends in y′.

**Rates with respect to the time are the same thing.** If x and y both depend on the time, the same sorting gives

$$\bigl(F(x(t), y(t))\bigr)' = A\,x' + B\,y'$$

The winch is the case $$F = x^2 - L^2$$ with the letters x and L: A = 2x, B = −2L, and $$2x\,x' - 2L\,L' = 0$$. Divide the general line by x′, and you are back at $$A + B\,\tfrac{y'}{x'} = 0$$. The slope of a curve is the ratio of the two rates of a point that runs along it, whatever its speed.

**The knob is the same thing once more.** In Step 7 the equation had the letters a and x. Write it as F(a, x) = 0, draw a on the level axis and x on the upright one, and the solutions x(a) are a shoreline on that map. The rate at which the solution moves is the slope of the shore: minus the derivative of F with respect to a, over the derivative of F with respect to x. For $$F = x - a\cos x$$ those are −cos x and 1 + a sin x, which gives the result of Step 7. The feedback reaching 1 there, and B reaching 0 in Step 6, are one event: the shore of the solutions stands upright.

**Why there is a function behind the curve.** Take a point of the curve, and let B be positive there. (If B is negative, turn the map upside down: −F(x, y) = −c is the same curve, and its B is positive.) So the ground rises towards the north at the point. B is continuous, so it is positive in a small box round the point as well.

Stand on the point and look along the vertical line through it. The height is c at the point, less than c at the bottom of the box and more than c at the top, because the ground rises all the way up the line. Now step a little to the side, to a vertical line nearby. The height is continuous, so at the bottom of the box it is still below c and at the top still above c, as long as the step was small enough. By the intermediate value theorem of lesson 8.7, the height c is taken somewhere on that line inside the box. And it is taken only once, because the ground rises all the way up this line too.

{% include figure.html name="impl-box" caption="Why a curve with B not 0 is the graph of a function near the point. In the box the ground rises all the way up every vertical line. Each line starts below the level c and ends above it, so it meets the shore once and only once." %}

So above every x near the point there is exactly one point of the curve inside the box. That is a function y(x). One step of this argument is borrowed: that a function with a positive derivative rises. It is one of the two sentences that lesson 9.2 left as a debt to lesson 9.14.

That the function has a derivative, and that the derivative is $$-\tfrac{A}{B}$$, comes from the two parts of Step 5. Go from a point of the curve to a neighbour on the curve, dx to the east and dy to the north. The height has not changed, and to the first order the change is A dx + B dy. So $$\tfrac{dy}{dx}$$ is $$-\tfrac{A}{B}$$ up to an error that vanishes with the step. Making "to the first order" exact for a function of two letters is work for Stage 13, and the full proof is given there.

**The rate of a distance.** Half the related rates in this lesson are about the distance s between two things. With the gaps Δx and Δy between them along the two axes,

$$s^2 = (\Delta x)^2 + (\Delta y)^2$$

$$s\,s' = \Delta x \cdot (\Delta x)' + \Delta y \cdot (\Delta y)'$$

The right side is the dot product of lesson 6.12, of the arrow from one thing to the other with the velocity of one thing as seen from the other. Divided by s, it is the part of that velocity that points along the line between them. So the distance between two things changes at the rate at which one moves along the line to the other. Motion across that line changes the direction and, for the moment, leaves the distance alone. The winch, the ladder and the ambulance are three readings of this one sentence, and Problem 8 is a fourth.

**Rebuild, do not memorise.** There is one idea in this lesson. An equation that stays true may be differentiated as it stands. Every letter that changes hands on its own rate as a factor. The result is of the first degree in the rate you want, so you can always solve for it. Before you trust the number, put the point into the equation and look at what you divided by.

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A tipper truck raises its bed

The bed of a tipper truck turns about a hinge H at the rear end of the frame, and a hydraulic ram pushes it up. The foot of the ram is pinned to the frame at A, 2.6 metres from the hinge. Its head is pinned to the bed at B, 2.0 metres from the hinge. The foot sits low in the frame, so even with the bed down the lines HA and HB stand 15° apart. With the bed fully up they stand 65° apart, which is a tilt of 50°. The ram gets longer at a steady 5 centimetres a second.

{% include figure.html name="impl-tipper" caption="Left: the triangle of the hinge H, the foot A and the head B of the ram, with the bed down and with the bed up. Two sides keep their lengths, and the ram is the third. Right: how fast the bed turns while the ram lengthens evenly. The solid curve is this truck. The dashed curve is a design with the foot level with the hinge." %}

**Asked.** (a) How long is the ram with the bed down and with the bed up, and how long does tipping take? (b) How fast does the bed turn at the start, half-way and at the end? (c) The bed and its load weigh 12 tonnes, and their centre of mass lies 2.4 metres ahead of the hinge. Which force must the ram deliver to start the lift? (d) A cheaper design puts the foot level with the hinge, so that HA and HB lie on each other when the bed is down. What is wrong with it?

**Plan.** H, A and B form a triangle. Two of its sides never change, 2.6 and 2.0. The third is the ram, of length c, and it lies opposite the angle φ at the hinge. The law of cosines of lesson 6.10 ties c and φ together at every moment. Differentiate it as it stands. For (c), the ram must supply the power that lifting takes.

**Work.** (a) The law of cosines, with the two fixed sides put in as numbers and the two changing quantities as letters:

$$\begin{aligned} c^2 &= 2.6^2 + 2.0^2 - 2 \cdot 2.6 \cdot 2.0 \cos\varphi \\[4pt] &= 10.76 - 10.4\cos\varphi \end{aligned}$$

With the bed down, cos 15° = 0.96593 gives $$c^2 = 0.7143$$ and c = 0.845 metres. With the bed up, cos 65° = 0.42262 gives $$c^2 = 6.3648$$ and c = 2.523 metres. The ram has to grow by 1.678 metres, and at 0.05 metres a second that takes 34 seconds.

(b) Differentiate both sides with respect to the time. On the left $$c^2$$ gives 2c c′. On the right the cosine gives −sin φ times φ′, and the minus in front turns that into a plus.

$$\begin{aligned} 2c\,c' &= 10.4 \sin\varphi \cdot \varphi' \\[4pt] \text{so}\quad \varphi' &= \frac{c\,c'}{5.2 \sin\varphi} \end{aligned}$$

Now the numbers of three moments, with c′ = 0.05. The rule for the cosine holds in radians, so φ′ comes out in radians a second, and the last column converts it.

| angle φ | ram c | φ′ in rad/s | in degrees |
| --- | --- | --- | --- |
| 15° | 0.845 m | 0.03140 | 1.80 a second |
| 40° | 1.671 m | 0.02500 | 1.43 a second |
| 65° | 2.523 m | 0.02677 | 1.53 a second |

For the first row: sin 15° = 0.25882, and $$\tfrac{0.8452 \cdot 0.05}{5.2 \cdot 0.25882} = \tfrac{0.04226}{1.3459} = 0.0314$$. The bed turns at an even pace all the way, between 1.4 and 1.8 degrees a second. That is no accident. Somebody chose the places of A and B to make it so.

(c) With the bed down and level, the centre of mass is 2.4 metres in front of the hinge and moves straight up as the bed starts to turn. A point at the distance 2.4 from a hinge that turns at φ′ radians a second moves at 2.4 φ′ metres a second. The weight is $$12{,}000 \cdot 9.81 = 117{,}720$$ newtons. To lift a weight at a certain speed takes the power weight times speed, as in the example of the car in lesson 9.5.

$$117{,}720 \cdot 2.4 \cdot 0.0314 = 8{,}871 \text{ watts}$$

The ram delivers its force F at its own speed of 0.05 metres a second. If nothing is lost, the two powers are equal.

$$\begin{aligned} F \cdot 0.05 &= 8{,}871 \\[4pt] \text{so}\quad F &= 177{,}400 \text{ newtons} \end{aligned}$$

That is the weight of 18 tonnes, to lift a load of 12. The ratio of the two speeds is the reason: the load's centre rises at $$2.4 \cdot 0.0314 = 0.075$$ metres a second while the ram moves at 0.05. Whatever moves faster than the ram can be pushed only with less force than the ram's. The equation between the rates is the gearing of the machine.

(d) With the foot level with the hinge, the bed starts at φ = 0, where sin φ = 0, and the formula for φ′ has nothing to divide by. Take the moment when the bed has reached 2°. Then $$c^2 = 10.76 - 10.4 \cdot 0.999391 = 0.36633$$, so c = 0.6053, and with sin 2° = 0.034899

$$\varphi' = \frac{0.6053 \cdot 0.05}{5.2 \cdot 0.034899} = 0.1668 \text{ rad/s}$$

which is 9.6 degrees a second, more than five times as fast as before. By the power balance of (c), the force is more than five times as large too: about 940,000 newtons. And at φ = 0 itself no force is enough. The ram then lies along the line from A to H and pushes straight at the hinge. Engineers call that a dead point. Real tippers have the foot of the ram below the hinge line for this reason.

**Close.** Test one row of the table with a real step. At φ = 40° the ram is 1.6713 metres long. One second later it is 1.7213, and the law of cosines gives $$\cos\varphi = \tfrac{10.76 - 1.7213^2}{10.4} = 0.74972$$, so φ = 41.43°. The bed turned 1.43° in that second. ✓

The force of (c) can be had without any rates, from the lever law: the load's turning effect, divided by the distance of the hinge from the line of the ram. That distance is $$\tfrac{5.2 \sin\varphi}{c}$$, which is 1.592 metres at the start, and $$\tfrac{117{,}720 \cdot 2.4}{1.592} = 177{,}500$$. ✓ The same expression stands in the rate: φ′ is c′ divided by that distance. A linkage that turns fast for a small stroke of the ram has a short lever arm and needs a large force, and the equation between the rates shows both at once.

**Answer:** (a) 0.845 m and 2.523 m, and 34 seconds. (b) 1.80, 1.43 and 1.53 degrees a second. (c) About 177,000 newtons. (d) The bed would start with a jerk, and the ram would need more than five times the force. At the dead point it could not lift at all.

### Example 2: Your move. A water channel round a hill

A farmer wants to lead water round a hill in an open channel. Water in a channel creeps along only if the channel is very nearly level, so the channel has to follow a line of equal height. On the farmer's map, x counts hundreds of metres to the east of the summit and y hundreds of metres to the north. The height of the ground in metres is

$$H(x, y) = 400 - x^2 - xy - 2y^2$$

The channel is to pass through the point P = (5, 5), 500 metres east and 500 metres north of the summit.

**Asked.** (a) At which height does the channel run, and which equation do its points satisfy? (b) In which direction does it leave P? (c) A surveyor sets the next stake 100 metres further east, on the tangent at P. How far north or south of the true line does the stake stand, and how much too low? What if the stake is set 10 metres further east? (d) Where does the channel run exactly north and south, and where exactly east and west? (e) The line of equal height passes a second point with x = 5. Where, and with which slope? And which way does rain water run at P?

Work each part before you open it.

<details class="check" markdown="1">
<summary>Part (a): the height and the equation</summary>

$$H(5, 5) = 400 - 25 - 25 - 50 = 300$$

The channel runs at 300 metres. Its points are those with H(x, y) = 300, which is

$$x^2 + xy + 2y^2 = 100$$

Step 1 of the recipe is done with that: P satisfies the equation, because the equation was made from P.

</details>

<details class="check" markdown="1">
<summary>Part (b): the direction at P</summary>

Differentiate both sides with respect to x. The middle term is a product, and the last one is a chain.

$$2x + y + x\,y' + 4y\,y' = 0$$

$$y' = -\frac{2x + y}{x + 4y}$$

At P the top is 15 and the bottom is 25, so the slope is −0.6. Going east, the channel bears to the south: 60 metres south for every 100 metres east. As an angle that is arctan 0.6 = 31° to the south of east.

In the language of Step 5, A = 15 and B = 25 are the rates at which the left side rises towards the east and towards the north. The left side is 400 minus the height. So at P the ground falls 15 metres for each 100 metres towards the east and 25 metres for each 100 metres towards the north.

</details>

<details class="check" markdown="1">
<summary>Part (c): the surveyor's stake</summary>

The tangent at P falls 0.6 for each unit to the east. The stake at x = 6 stands at y = 5 − 0.6 = 4.4.

The true line at x = 6 satisfies $$36 + 6y + 2y^2 = 100$$, which is $$y^2 + 3y - 32 = 0$$. Its positive solution is $$\tfrac{-3 + \sqrt{137}}{2} = 4.3523$$. The stake stands 0.0477 units to the north of the true line. That is 4.8 metres.

The height of the ground at the stake is $$400 - 36 - 26.4 - 38.72 = 298.88$$ metres. A channel dug to the stake would be 1.12 metres too low after 100 metres. A channel may fall a few centimetres in 100 metres and no more.

For a stake 10 metres to the east, at x = 5.1, the tangent gives y = 4.94. The true line satisfies $$2y^2 + 5.1y - 73.99 = 0$$ there, with the solution 4.93955. The stake is 0.00045 units off, which is 4.5 centimetres, and the ground at the stake is at 299.989 metres, 1.1 centimetres too low.

A step of a tenth of the length gave an error of a hundredth. A tangent is a good guide over a short step and a poor one over a long step, and the error grows with the square of the step. Lesson 9.9 is about this.

</details>

<details class="check" markdown="1">
<summary>Part (d): north and south, east and west</summary>

The channel runs north and south where its tangent stands upright, and that is where B = 0:

$$x + 4y = 0 \qquad\text{so}\qquad x = -4y$$

Put that into the equation of the line: $$16y^2 - 4y^2 + 2y^2 = 14y^2 = 100$$, so y = ±2.673 and x = ∓10.69. Those are the points (10.69, −2.67) and (−10.69, 2.67), the places where the line of equal height reaches furthest east and furthest west.

It runs east and west where the slope is 0, and that is where A = 0:

$$2x + y = 0 \qquad\text{so}\qquad y = -2x$$

Then $$x^2 - 2x^2 + 8x^2 = 7x^2 = 100$$, so x = ±3.780 and y = ∓7.559: the points (3.78, −7.56) and (−3.78, 7.56), furthest south and furthest north.

</details>

<details class="check" markdown="1">
<summary>Part (e): a second point above x = 5, and the rain</summary>

With x = 5 the equation reads $$25 + 5y + 2y^2 = 100$$, which is $$2y^2 + 5y - 75 = 0$$. The solutions are

$$y = \frac{-5 \pm \sqrt{25 + 600}}{4} = \frac{-5 \pm 25}{4}$$

so y = 5 or y = −7.5. The second point is (5, −7.5), on the south side of the hill. There the top of the slope formula is 2.5 and the bottom is 5 − 30 = −25, and the slope is +0.1. One x, two points, two slopes: the formula needed the y.

The rain. Close to P the ground is very nearly a flat, tilted board, and the channel's tangent is a level line on that board. A ball on a tilted board rolls at a right angle to the level lines. The tangent has the slope −0.6, so by lesson 1.6 the way straight down has the slope $$\tfrac{1}{0.6} = \tfrac53$$. The ground falls towards the east and towards the north at P, so the water runs to the north-east, 5 metres north for every 3 metres east. Stage 13 calls this direction the gradient, with a minus sign, and proves the right angle.

</details>

{% include figure.html name="impl-canal" caption="Left: the line of equal height at 300 metres round the summit. The channel leaves P along the tangent. At the four marked points the line runs due north or due east. The short arrow at P is the way of the rain. Right: the small frame at P, enlarged. The stake of part (c) stands on the tangent and outside the line, on lower ground. After 10 metres the tangent and the line cannot be told apart." %}

**Close.** Look at what was needed. Not a formula for the line of the channel: the two rates A and B at the one point were enough, and they are what a surveyor's level measures on the spot, the fall of the ground in two directions. Every question of this example was answered from those two numbers or from the equation that they satisfy.

**Answer:** (a) At 300 metres, on the curve $$x^2 + xy + 2y^2 = 100$$. (b) With the slope −0.6, which is 31° south of east. (c) 4.8 metres off and 1.12 metres too low after 100 metres. 4.5 centimetres off and 1.1 centimetres too low after 10 metres. (d) North and south at (±10.69, ∓2.67). East and west at (±3.78, ∓7.56). (e) At (5, −7.5), with the slope 0.1. The rain runs north-east with the slope $$\tfrac53$$.

### Example 3: Off the usual path. The watt that was counted once

A power transistor sits on a cooling fin inside a closed box. The fin carries away half a watt for every kelvin by which the part is warmer than the air in the box. The part turns its load into heat, a watts, and the engineer sets a through the current. On top of that it has a leakage loss, which depends on its own temperature: half a watt when the part is as cool as the air, and twice as much for every 10 kelvin that it is warmer. With u for the kelvin above the air, the leakage is

$$g(u) = 0.5 \cdot 2^{u/10} \text{ watts}$$

At a load of 4 watts the part settles 10 kelvin above the air. The data sheet allows 60. How far can the load be raised?

**The wrong turn.** "When the temperature has settled, as much heat leaves as arrives: 0.5u = a + g(u). At 4 watts that is 5 = 4 + 1, as measured. Now differentiate with respect to the load. The leakage is one watt out of five, a small term, and it is not the thing I am changing. So 0.5u′ = 1 and u′ = 2: every extra watt costs 2 kelvin. From 10 kelvin to the allowed 60 there is room for 25 more watts, which makes 29. To be safe I shall run it at 20 watts, where it will be $$10 + 2 \cdot 16 = 42$$ kelvin above the air."

At 20 watts the part destroys itself. So it does at 13.

The slip is the oldest one in implicit differentiation, with a respectable reason attached. The balance was differentiated with respect to a, and g(u) was treated as a constant because a does not occur in it. But u is a function of a, the very function that is asked for, and it stands on both sides. Every watt of load warms the part, the warmth raises the leakage, and the leakage warms the part again. The engineer counted each watt once.

**Plan.** The balance holds for every load. Differentiate both sides with respect to a, with u = u(a) wherever it stands. Then look at what the result divides by.

**Work.** By lesson 9.6 the derivative of $$2^{u/10}$$ with respect to u is $$\tfrac{\ln 2}{10} \cdot 2^{u/10}$$. So $$g'(u) = 0.0693\,g(u)$$: the leakage grows by 6.93 per cent of itself for each kelvin. The chain rule adds the factor u′.

$$0.5\,u' = 1 + 0.0693\,g(u)\,u'$$

Multiply by 2 and it has the form of Step 7, with the direct effect 2 and the feedback $$k = 0.13863\,g(u)$$:

$$u' = 2 + k\,u' \qquad\text{so}\qquad u' = \frac{2}{1 - k}$$

The engineer's 2 kelvin for each watt is the direct effect. It would be the whole answer if k were 0.

The balance is easy to solve at a few round temperatures. At u = 20 the leakage is 2 watts, the fin removes 10, so the load is 8. At u = 30 the leakage is 4, the fin removes 15, and the load is 11.

| load a | u | leakage | k | u′ |
| --- | --- | --- | --- | --- |
| 4 W | 10 | 1 W | 0.1386 | 2.32 |
| 8 W | 20 | 2 W | 0.2773 | 2.77 |
| 11 W | 30 | 4 W | 0.5545 | 4.49 |
| 12 W | 36.96 | 6.48 W | 0.8983 | 19.7 |

The temperature u is in kelvin above the air, and u′ in kelvin for each extra watt. Already at 4 watts the true rate is 2.32 and not 2. At 11 watts it is 4.49, and at 12 watts it is 19.7: a hundredth of a watt more costs a fifth of a kelvin.

The bottom 1 − k is 0 where the leakage reaches $$\tfrac{1}{0.13863} = 7.21$$ watts. That happens at u = 38.5, where the fin removes 19.25 watts, so the load there is 19.25 − 7.21 = 12.04 watts. Above 12.04 watts the balance has no solution at all: at every temperature more heat arrives than leaves. The part gets warmer, leaks more, gets warmer still, and nothing stops it. This is called thermal runaway.

{% include figure.html name="impl-heat" caption="Left: the heat that the fin removes is a straight line, and the heat that arrives is the load plus the leakage, a curve that bends upwards. Where they cross, the temperature can settle. A larger load lifts the curve, and above 12.04 watts it clears the line. Right: the settled temperature against the load. The straight line is the engineer's 2 kelvin for each watt. The dashed branch is the upper crossing, which is a threshold and no resting place." %}

**The second crossing.** The figure shows that the balance has two solutions for each load below 12.04. At 9 watts, for instance, u = 50 is one: the leakage is 16 watts, and 9 + 16 = 25 is what the fin removes at 50 kelvin. Put it into the formula: k = 0.13863 · 16 = 2.22, and $$u' = \tfrac{2}{1 - 2.22} = -1.64$$. More load, and a lower temperature?

Yes, and it makes sense once you see what this solution is. It is no resting place. Just above it more heat arrives than leaves, and the part runs away. Just below it more leaves than arrives, and the part cools down to the lower solution, 22.9 kelvin. The upper crossing is a threshold, and a larger load pulls the threshold down. At 12.04 watts the resting place, which has been climbing, and the threshold, which has been sinking, meet at 38.5 kelvin and are both gone.

**Close.** Check one rate by solving the balance twice. At 8.1 watts the lower solution is u = 20.278, a rise of 0.278 for a tenth of a watt. The table says 2.77 for a whole watt. ✓ The engineer's rule says 0.2.

*How to notice:* three signs, in the order in which they would have been cheap.

- On paper: the unknown stood on both sides of the equation, and one of the two was differentiated as if it were a number. A letter that depends on the variable never has the derivative 0.
- On the bench: measure the rate twice. Between 4 and 8 watts the part warmed by 10 kelvin, which is 2.5 for each watt, and between 8 and 11 by 10 kelvin again, which is 3.3 for each watt. A rate that grows as you go is the mark of a feedback that helps the push, and a straight line drawn through the first measurements will be wrong in the dangerous direction.
- In the formula: look at 1 − k before you trust the quotient. A sensible limit is k below one half, which here means a leakage below 3.61 watts, a temperature of 28.5 kelvin above the air and a load of 10.6 watts.

**Answer:** Not to 29 watts and not to 20. Above 12.04 watts there is no settled temperature at all, and the part runs away at 38.5 kelvin above the air, far below the 60 of the data sheet. With a feedback of at most one half the load may go up to about 10.6 watts.

## What people get wrong

- **Numbers too early.** A length that changes is replaced by its value at the moment before the relation is differentiated, and its rate is lost. *How to notice:* ask of every number in the relation whether it is true at every moment or only now. And work one check by a second route, with two nearby states and a difference.
- **Tied together, so equally fast.** The boat is taken to move as fast as the rope, or the top of a ladder as fast as its foot. *How to notice:* differentiate the relation. The two rates are equal only if the factor between them, here $$\tfrac{L}{x}$$, happens to be 1.
- **A y without its y′.** The derivative of $$y^2$$ is written as 2y. *How to notice:* y is a function of x, so every term of the equation that contains y must leave behind a term with y′. (A product such as xy leaves a second one without it.) Count them: if the finished line has fewer terms with y′ than the equation had terms with y, one was dropped.
- **The product xy as if it were one letter.** Its derivative is y + x y′, and not y′ or x y′. *How to notice:* the curve xy = 12 falls everywhere in the first quarter of the plane. A derivative of 0 would make it level.
- **The constant on the right survives.** From $$x^2 + y^2 = 25$$ comes 2x + 2y y′ = 25. *How to notice:* both sides are differentiated, and a constant has the derivative 0. The slope of a circle cannot depend on its radius in this way: try the point (3, 4) and compare with the picture.
- **The answer may only contain x.** People try to remove the y from $$-\tfrac{x}{y}$$, or think they have made a mistake. *How to notice:* above one x the curve may have several points with different slopes. The y says which one is meant.
- **A slope for a point that is not on the curve.** The formula returns a number for any pair (x, y). *How to notice:* put the point into the equation before anything else.
- **Dividing without looking at the bottom.** Where B = 0 the tangent stands upright, or the curve crosses itself, or there is only a single point. *How to notice:* work out B first. If it is 0, work out A too, and draw.
- **A rate without its sign.** "The rope gets shorter at half a metre a second" becomes L′ = 0.5, and the boat sails away from the wall. *How to notice:* read the sign of the answer back into words, and ask whether the thing really moves that way.
- **The unknown treated as a number because the knob is not in it.** In 0.5u = a + g(u) the term g(u) is differentiated to 0 with respect to a. *How to notice:* the unknown stands on both sides. Every place where it stands gets its rate.
- **Per cents added over a large change.** A tube with half the radius is said to need 200 per cent more pressure. *How to notice:* put the large change into the relation itself. Per cent rates are for small steps.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the slope of each curve at the point named. Check first that the point is on the curve.

- (a) $$x^2 + y^2 = 100$$ at (6, −8)
- (b) $$x^2 - xy + y^2 = 7$$ at (1, 3)
- (c) $$x^3 + y^3 = 9xy$$ at (2, 4)
- (d) $$\sqrt{x} + \sqrt{y} = 5$$ at (4, 9)
- (e) $$y\,e^y = x$$ at (e, 1)
- (f) $$x^2 y^3 = 72$$ at (3, 2)

<details class="check" markdown="1">
<summary>Solution</summary>

All six points satisfy their equations: 36 + 64 = 100, 1 − 3 + 9 = 7, 8 + 64 = 72 = 9 · 8, 2 + 3 = 5, 1 · e = e, and 9 · 8 = 72.

(a) 2x + 2y y′ = 0, so $$y' = -\tfrac{x}{y} = -\tfrac{6}{-8} = 0.75$$. The point lies below the axis and to the right, where the circle rises.

(b) The product xy gives y + x y′, with a minus in front: 2x − y − x y′ + 2y y′ = 0. So $$y' = \tfrac{y - 2x}{2y - x} = \tfrac{3 - 2}{6 - 1} = 0.2$$.

(c) On the right stands a product: $$3x^2 + 3y^2 y' = 9y + 9x\,y'$$. Collect: $$(3y^2 - 9x)\,y' = 9y - 3x^2$$, so $$y' = \tfrac{36 - 12}{48 - 18} = 0.8$$.

(d) $$\tfrac{1}{2\sqrt x} + \tfrac{1}{2\sqrt y}\,y' = 0$$, so $$y' = -\tfrac{\sqrt y}{\sqrt x} = -\tfrac32$$.

(e) The left side is a product of y and $$e^y$$, both functions of x: $$(e^y + y\,e^y)\,y' = 1$$. So $$y' = \tfrac{1}{(1 + y)\,e^y} = \tfrac{1}{2e} = 0.184$$.

(f) $$2x\,y^3 + x^2 \cdot 3y^2\,y' = 0$$, so $$y' = -\tfrac{2y}{3x} = -\tfrac49$$. The shorter way is Step 3: take logarithms, 2 ln x + 3 ln y = ln 72, and differentiate: $$\tfrac2x + \tfrac{3y'}{y} = 0$$.

**Check.** A neighbour for (c): with x = 2.01 the equation $$8.1206 + y^3 = 18.09\,y$$ has the solution y = 4.00798 near 4. The rise is 0.00798 over a run of 0.01. ✓ The curve of (e) is the graph of the inverse of $$x\,e^x$$, a function that papers call Lambert's W. Nobody has a formula for it, and you have just found its slope.

**Answer:** (a) 0.75. (b) 0.2. (c) 0.8. (d) −1.5. (e) $$\tfrac{1}{2e} = 0.184$$. (f) $$-\tfrac49$$.

</details>

**2.** Tangents to the three kinds of conic of lesson 5.12.

- (a) Find the slope of the ellipse $$4x^2 + 9y^2 = 72$$ at (3, 2) and the equation of the tangent there. Where does the tangent cut the two axes?
- (b) Find the tangent to the hyperbola xy = 12 at (3, 4), and at (2, 6). Each tangent cuts a triangle off the first quarter of the plane. Find the two areas. Then show what they suggest for every point of the curve.
- (c) The parabola $$y^2 = 8x$$ has its focus at F = (2, 0). Find the slope at P = (8, 8) and the point T where the tangent there cuts the x-axis. Compare the distances FP and FT. What does that say about a ray of light that arrives at P along a line parallel to the axis?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 8x + 18y y′ = 0, so $$y' = -\tfrac{4x}{9y} = -\tfrac{12}{18} = -\tfrac23$$. The tangent is $$y - 2 = -\tfrac23\,(x - 3)$$, which tidies up to 2x + 3y = 12. It cuts the axes at (6, 0) and (0, 4).

(b) y + x y′ = 0, so $$y' = -\tfrac{y}{x}$$. At (3, 4) the slope is $$-\tfrac43$$ and the tangent is 4x + 3y = 24, which cuts the axes at (6, 0) and (0, 8). The triangle has the area $$\tfrac12 \cdot 6 \cdot 8 = 24$$. At (2, 6) the slope is −3 and the tangent is 3x + y = 12, with the crossings (4, 0) and (0, 12) and the area 24 again.

In general, take the point (p, q) with pq = 12. The tangent $$y - q = -\tfrac{q}{p}\,(x - p)$$ meets the x-axis where $$x - p = p$$, at (2p, 0), and the y-axis at (0, 2q). The area is $$\tfrac12 \cdot 2p \cdot 2q = 2pq = 24$$, the same for every point. The point of contact is always the middle of the piece of tangent between the axes.

(c) 2y y′ = 8, so $$y' = \tfrac4y = \tfrac12$$ at P. The tangent $$y - 8 = \tfrac12\,(x - 8)$$ cuts the x-axis where x − 8 = −16, at T = (−8, 0).

FP is $$\sqrt{6^2 + 8^2} = 10$$, and FT is 2 + 8 = 10. The triangle FPT has two equal sides, so its angles at P and at T are equal. The angle at T is the angle between the tangent and the axis. A ray that comes in parallel to the axis meets the tangent at that same angle. The angle at P is the angle between the tangent and the line PF. So the ray meets the mirror at the angle at which the line to F leaves it, and it is thrown to the focus.

**Check.** For (a), the tangent 2x + 3y = 12 passes through (3, 2): 6 + 6 = 12. ✓ For (c), lesson 5.12 proved with a mirror argument that a parabola sends every ray that is parallel to its axis to the focus. The slope confirms it at this point, and the same lines work at every point: the tangent at $$(x_0, y_0)$$ cuts the axis at $$-x_0$$, and both distances are $$x_0 + 2$$.

**Answer:** (a) Slope $$-\tfrac23$$, tangent 2x + 3y = 12, through (6, 0) and (0, 4). (b) 4x + 3y = 24 and 3x + y = 12. Both triangles have the area 24, and so has every other. (c) Slope $$\tfrac12$$, T = (−8, 0), FP = FT = 10. The ray is thrown to the focus.

</details>

**3.** Rates that hang together. In each part, the quantities change with the time.

- (a) $$x^2 + y^2 = 169$$. At the moment when x = 5 and y = 12, x grows at 3 units a second. Find y′.
- (b) xy = 60. When x = 5, it grows at 2 units a second. Find y′.
- (c) $$z^2 = x^2 + y^2$$ with z positive. At one moment x = 8 and y = 6, x grows at 3 units a second and y shrinks at 2. Find z′.
- (d) A ball is pumped up with 100 cubic centimetres of air a second. Its volume is $$V = \tfrac43\pi r^3$$. How fast does the radius grow when it is 5 centimetres?
- (e) $$\tan\theta = \tfrac{y}{40}$$, and y grows at 5 units a second. How fast does the angle grow when y = 30, in radians and in degrees a second?
- (f) The period of a pendulum of length L is $$T = 2\pi\sqrt{\tfrac{L}{g}}$$. In summer the rod of a pendulum clock is 0.02 per cent longer than in winter. By how many per cent does the period change, and how many seconds a day does the clock lose?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2x x′ + 2y y′ = 0, so $$y' = -\tfrac{x\,x'}{y} = -\tfrac{5 \cdot 3}{12} = -1.25$$.

(b) x′ y + x y′ = 0, so $$y' = -\tfrac{y\,x'}{x}$$. At x = 5 the other factor is y = 12, and $$y' = -\tfrac{12 \cdot 2}{5} = -4.8$$.

(c) 2z z′ = 2x x′ + 2y y′. With z = 10: $$z' = \tfrac{8 \cdot 3 + 6 \cdot (-2)}{10} = 1.2$$.

(d) $$V' = 4\pi r^2\,r'$$, so $$r' = \tfrac{100}{4\pi \cdot 25} = \tfrac{100}{314.16} = 0.318$$ centimetres a second. The bottom is the surface of the ball. It is the rule of Step 2 again: the flow divided by the area that the new layer has to cover.

(e) Differentiate both sides. The left side gives $$\tfrac{1}{\cos^2\theta}\,\theta'$$, by lesson 9.7, and the right side gives $$\tfrac{y'}{40}$$. When y = 30 the slanted side of the triangle is 50, so $$\cos\theta = 0.8$$.

$$\theta' = \cos^2\theta \cdot \frac{y'}{40} = 0.64 \cdot \frac{5}{40} = 0.08 \text{ rad/s}$$

That is 4.6 degrees a second.

(f) Take logarithms: $$\ln T = \ln 2\pi + \tfrac12 \ln L - \tfrac12 \ln g$$. With g fixed, $$\tfrac{T'}{T} = \tfrac12 \cdot \tfrac{L'}{L}$$. A rod that is 0.02 per cent longer gives a period that is 0.01 per cent longer. A day has 86,400 seconds, and the clock loses 0.01 per cent of them: 8.6 seconds a day.

**Check.** For (c) with real steps: a tenth of a second later x = 8.3 and y = 5.8, and $$z = \sqrt{68.89 + 33.64} = 10.126$$. The gain of 0.126 in 0.1 seconds is 1.26 a second, near 1.2. ✓ The gap is real. The rate 1.2 belongs to the first moment, and z speeds up during the step.

**Answer:** (a) −1.25. (b) −4.8. (c) 1.2. (d) 0.318 cm a second. (e) 0.08 radians, or 4.6 degrees, a second. (f) 0.01 per cent, and 8.6 seconds a day.

</details>

**4.** Find the mistakes. A student hands in six slopes. Beside each one stands the slope that two neighbouring points of the curve give. Say which lines are right. For each wrong one, name the slip and give the right line.

- (1) $$x^2 + y^3 = 12$$ at (2, 2). Handed in: $$y' = -\tfrac{2x}{3y^2} = -0.333$$. Measured: −0.333.
- (2) $$xy = 12$$ at (3, 4). Handed in: x y′ = 0, so y′ = 0. Measured: −1.333.
- (3) $$x^2 + y^2 = 25$$ at (3, 4). Handed in: 2x + 2y y′ = 25, so y′ = 2.375. Measured: −0.75.
- (4) $$y^3 + y = x$$ at (2, 1). Handed in: $$y' = 3y^2 + 1 = 4$$. Measured: 0.25.
- (5) $$(x + y)^3 = 27x$$ at (1, 2). Handed in: $$3(x + y)^2\,y' = 27$$, so y′ = 1. Measured: 0.
- (6) $$x^2 - y^2 = 7$$ at (4, 3). Handed in: $$y' = \tfrac{x}{y} = 1.333$$. Measured: 1.333.

<details class="check" markdown="1">
<summary>Solution</summary>

Lines 1 and 6 are right.

Line 2 treats x as a constant factor. The product rule gives y + x y′ = 0, so $$y' = -\tfrac{y}{x} = -\tfrac43$$.

Line 3 keeps the constant on the right. Its derivative is 0: 2x + 2y y′ = 0, and $$y' = -\tfrac34$$.

Line 4 has differentiated the left side with respect to y and stopped. The chain rule gives $$(3y^2 + 1)\,y' = 1$$, so $$y' = \tfrac14$$. The handed-in 4 is the slope of x as a function of y, the reciprocal of what was asked.

Line 5 forgets that the bracket contains x as well. The inside x + y has the derivative 1 + y′, so $$3(x + y)^2\,(1 + y') = 27$$. At (1, 2) that reads 27 (1 + y′) = 27, and y′ = 0.

**Check.** The measured slopes agree with the corrected lines. For line 5, take x = 1.01: $$(1.01 + y)^3 = 27.27$$ gives 1.01 + y = 3.00997, so y = 1.99997. The curve is level at that point to the accuracy of the step. ✓

**Answer:** 1 and 6 are right. 2: the product rule was left out, $$-\tfrac43$$. 3: a constant has the derivative 0, $$-\tfrac34$$. 4: the factor y′ is missing, $$\tfrac14$$. 5: the inside of the bracket has the derivative 1 + y′, so the slope is 0.

</details>

**5.** A solution that moves. In each part an equation contains a number a, and one solution is known.

- (a) $$x^5 + x = a$$ has the solution x = 1 for a = 2. Find x′, the rate at which the solution moves with a. Estimate the solution of $$x^5 + x = 2.3$$.
- (b) $$x\,e^x = a$$ has the solution x = 1 for a = e. Find x′ there, and estimate the solution for a = 3.
- (c) In a simple model of an economy, the income Y of a year is what is spent in that year: a fixed amount a, plus spending that depends on the income, $$12\sqrt{Y}$$. So $$Y = a + 12\sqrt{Y}$$. For a = 28 the solution is Y = 196. Name the direct effect and the feedback in the sense of Step 7, and find Y′. By how much does the income rise when a rises by 1?
- (d) $$x^2 = a$$. Find x′. What happens at a = 0, and what does the picture of Step 6 look like?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Differentiate with respect to a: $$(5x^4 + 1)\,x' = 1$$, so $$x' = \tfrac{1}{5x^4 + 1} = \tfrac16$$ at x = 1. For a = 2.3 the knob has moved by 0.3, and the solution is near $$1 + \tfrac{0.3}{6} = 1.05$$.

(b) $$(e^x + x\,e^x)\,x' = 1$$, so $$x' = \tfrac{1}{(1 + x)\,e^x} = \tfrac{1}{2e} = 0.1839$$. From e = 2.7183 to 3 the knob moves by 0.2817, and the solution is near $$1 + 0.2817 \cdot 0.1839 = 1.0518$$.

(c) The right side has the a in the open, so the direct effect is 1. The feedback is the rate of $$12\sqrt{Y}$$ with respect to Y, which is $$\tfrac{6}{\sqrt Y} = \tfrac{6}{14} = 0.4286$$.

$$Y' = \frac{1}{1 - 0.4286} = 1.75$$

One more unit of fixed spending raises the income by 1.75 units. The extra 0.75 is the feedback: the first unit is somebody's income, 43 per cent of it is spent again, and so on down the geometric series.

(d) 2x x′ = 1, so $$x' = \tfrac{1}{2x}$$. For a positive a there are two solutions, $$\sqrt a$$ and $$-\sqrt a$$, and they move in opposite directions. As a falls to 0 they run into each other at x = 0, where the formula has nothing to divide by. For a negative a there is no solution. On a map with a along the level axis and x along the upright one, the solutions form the parabola $$a = x^2$$, lying on its side. At the origin its tangent stands upright. It is the first failure of Step 6, and the meeting of the two solutions is the same event that ended Example 3.

**Check.** (a) $$1.05^5 + 1.05 = 1.2763 + 1.05 = 2.3263$$, a little over 2.3, so the true solution is a little under 1.05. It is 1.0463. (b) $$1.0518 \cdot e^{1.0518} = 3.011$$. The true solution is 1.0499. (c) For a = 29 the equation $$Y = 29 + 12\sqrt Y$$ has the solution 197.747, a rise of 1.747. ✓

**Answer:** (a) $$\tfrac16$$, and about 1.05. (b) 0.1839, and about 1.052. (c) Direct effect 1, feedback 0.4286, Y′ = 1.75. (d) $$x' = \tfrac{1}{2x}$$. At a = 0 two solutions meet and vanish, and the curve of the solutions has an upright tangent.

</details>

### In the wild

**6.** A swimming pool is 25 metres long and 10 metres wide. Its floor slopes evenly from the shallow end, where the full pool is 1.0 metre deep, to the deep end, where it is 2.5 metres deep. The empty pool is filled by hoses that deliver 30 cubic metres an hour. Let d be the depth of the water at the deep end.

{% include figure.html name="impl-pool" caption="The pool from the side, with the water at two levels. At first the water covers only a part of the sloping floor. Later it covers all of it. The depths are drawn larger than the lengths." %}

- (a) As long as the water has not reached the shallow end, it forms a wedge. Find the rate d′ as a function of d, and its value for d = 0.3, 0.75 and 1.5 metres.
- (b) A helper says, when the water is 0.75 metres deep: "The wet part of the floor is 12.5 metres long now. So the volume is $$\tfrac12 \cdot 12.5 \cdot d \cdot 10 = 62.5\,d$$, and the water rises at $$\tfrac{30}{62.5} = 0.48$$ metres an hour." What went wrong?
- (c) How fast does the water rise once it covers the whole floor? Does the rate jump at the moment when the water reaches the shallow end?
- (d) How long does it take to fill the pool?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The floor rises 1.5 metres over 25 metres. Water that is d deep at the deep end reaches $$\tfrac{25}{1.5}\,d = 16.67\,d$$ metres along the floor. From the side the water is a triangle with that base and the height d, and the pool is 10 metres wide.

$$V = \tfrac12 \cdot \tfrac{25}{1.5}\,d \cdot d \cdot 10 = 83.33\,d^2$$

$$\begin{aligned} V' &= 166.7\,d\,d' \\[4pt] \text{so}\quad d' &= \frac{30}{166.7\,d} = \frac{0.18}{d} \end{aligned}$$

At d = 0.3 the water rises at 0.6 metres an hour, at 0.75 at 0.24, and at 1.5 at 0.12.

(b) The helper put the wet length in as the number 12.5 before differentiating. That freezes it. But the wet length grows together with the depth, and it is the reason why the water rises more and more slowly. The helper's formula describes a wedge that can only get steeper, and it gives twice the true rate, 0.48 for 0.24.

(c) Then every new layer has to cover the whole pool, 250 square metres, and $$d' = \tfrac{30}{250} = 0.12$$ metres an hour. Part (a) gave 0.12 for d = 1.5 as well. So the rate does not jump. The reason is the rule of Step 2: the level rises at the flow divided by the area of the water surface. In the wedge that area is $$10 \cdot 16.67\,d = 166.7\,d$$, the very bottom of the fraction in (a), and it grows evenly to 250 and then stays there. The rate would jump only if the surface did, for example where the water spills onto a wide ledge.

(d) The wedge holds $$83.33 \cdot 1.5^2 = 187.5$$ cubic metres when it is complete, which takes $$\tfrac{187.5}{30} = 6.25$$ hours. The remaining metre of depth holds 250 cubic metres and takes 8.33 hours. Together 14.58 hours, a little over fourteen and a half.

**Check.** For (a) by a second route: at d = 0.75 the pool holds $$83.33 \cdot 0.5625 = 46.87$$ cubic metres. Six minutes later it holds 49.87, and $$d = \sqrt{\tfrac{49.87}{83.33}} = 0.7736$$. That is a rise of 0.0236 metres in a tenth of an hour, 0.24 metres an hour. ✓

**Answer:** (a) $$d' = \tfrac{0.18}{d}$$: 0.6, 0.24 and 0.12 metres an hour. (b) The wet length was frozen at its present value, which doubles the rate. (c) 0.12 metres an hour, and there is no jump, because the water surface grows without a jump. (d) About 14.6 hours.

</details>

**7.** A photographer stands at the finish of a race with a lens of 200 millimetres focal length. A sprinter runs straight towards the camera at 10 metres a second. A lens gives a sharp picture when the distance u from the lens to the runner and the distance v from the lens to the sensor satisfy

$$\frac1u + \frac1v = \frac1f$$

with the focal length f, here 0.2 metres. The motor of the lens has to keep moving the lens so that this stays true.

- (a) Find v when the runner is 40, 10 and 4 metres away.
- (b) Differentiate the lens equation as it stands, and find v′ in terms of u, v and u′.
- (c) How fast must the motor move the lens at those three distances?
- (d) The motor can move the lens at 20 millimetres a second and no faster. From which distance on is the runner out of focus?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac1v = \tfrac{1}{0.2} - \tfrac1u = 5 - \tfrac1u$$. For u = 40 that is 4.975, so v = 0.20101 metres. For u = 10 it is 4.9, so v = 0.20408. For u = 4 it is 4.75, so v = 0.21053. The lens has to move out by 9.5 millimetres in all while the runner covers 36 metres.

(b) Both u and v depend on the time, and f does not. The derivative of $$\tfrac1u$$ is $$-\tfrac{1}{u^2}\,u'$$.

$$-\frac{u'}{u^2} - \frac{v'}{v^2} = 0 \qquad\text{so}\qquad v' = -\left(\frac{v}{u}\right)^2 u'$$

(c) The runner comes closer, so u′ = −10, and $$v' = 10\left(\tfrac{v}{u}\right)^2$$.

| u | v ÷ u | v′ |
| --- | --- | --- |
| 40 m | 0.005025 | 0.25 mm/s |
| 10 m | 0.020408 | 4.2 mm/s |
| 4 m | 0.052632 | 27.7 mm/s |

(d) The limit is reached where $$10\left(\tfrac{v}{u}\right)^2 = 0.02$$, so $$\tfrac{v}{u} = \sqrt{0.002} = 0.04472$$. From (a), $$v = \tfrac{0.2\,u}{u - 0.2}$$, so $$\tfrac{v}{u} = \tfrac{0.2}{u - 0.2}$$. That equals 0.04472 for u − 0.2 = 4.472. Closer than 4.67 metres the motor cannot follow.

**Check.** With real steps: a tenth of a second after u = 10 the runner is at 9 metres, and $$v = \tfrac{1}{5 - 0.11111} = 0.204545$$. At 10 metres it was 0.204082. The lens moved 0.46 millimetres in 0.1 seconds, 4.6 millimetres a second. That is a little above the 4.2 of the table, as it must be, because the rate grows quickly during the step. ✓

The ratio $$\tfrac{v}{u}$$ is the size of the picture on the sensor compared with the size of the runner. So the result of (b) says: the sharp picture moves along the axis at the square of that scale, times the speed of the thing. For a distant subject the scale is tiny and its square tinier, and the lens hardly has to move. Close by, the motor has to work hard.

**Answer:** (a) 201.0, 204.1 and 210.5 millimetres. (b) $$v' = -\left(\tfrac{v}{u}\right)^2 u'$$. (c) 0.25, 4.2 and 27.7 millimetres a second. (d) From 4.67 metres on.

</details>

**8.** You stand on the bridge of a ship. On the radar another ship appears 4 kilometres to the east and 3 kilometres to the north of you. Seen from your ship, it moves with the velocity (−8, −5), in kilometres an hour towards the east and the north. Take your own ship as the origin.

- (a) How far away is the other ship, and how fast does the distance change?
- (b) The compass bearing β of the other ship is the angle between north and the line to it, so that $$\tan\beta = \tfrac{x}{y}$$. Find β′, in degrees a minute.
- (c) How close will the ship come, and when?
- (d) A second ship is at the same place with the velocity (−8, −6). Find its β′ and the rate of its distance. Sailors have a rule: "A bearing that does not change, at a distance that shrinks, means a collision." Why?
- (e) For the first ship, how fast does the bearing change at the moment when it is closest? What does that say about judging a ship by its bearing while it is still far away?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$r = \sqrt{16 + 9} = 5$$ kilometres. From $$r^2 = x^2 + y^2$$ comes r r′ = x x′ + y y′:

$$r' = \frac{4 \cdot (-8) + 3 \cdot (-5)}{5} = -9.4 \text{ km/h}$$

(b) Differentiate $$\tan\beta = \tfrac{x}{y}$$. The left side gives $$\tfrac{1}{\cos^2\beta}\,\beta'$$ and the right side, by the quotient rule, $$\tfrac{x'y - x\,y'}{y^2}$$. In the triangle $$\cos\beta = \tfrac{y}{r}$$, so the factor $$\cos^2\beta$$ turns the $$y^2$$ of the bottom into $$r^2$$.

$$\begin{aligned} \beta' &= \frac{x'y - x\,y'}{x^2 + y^2} \\[4pt] &= \frac{-24 + 20}{25} = -0.16 \text{ rad/h} \end{aligned}$$

That is −9.2 degrees an hour, or −0.15 degrees a minute.

(c) The ship is closest when the distance stops shrinking, r′ = 0, which means x x′ + y y′ = 0. After t hours it is at (4 − 8t, 3 − 5t).

$$\begin{aligned} -8\,(4 - 8t) - 5\,(3 - 5t) &= 0 \\[4pt] \text{so}\quad t &= \frac{47}{89} = 0.528 \end{aligned}$$

That is after 32 minutes. The ship is then at (−0.225, 0.360), at a distance of 0.424 kilometres.

(d) $$\beta' = \tfrac{(-8) \cdot 3 - 4 \cdot (-6)}{25} = 0$$ and $$r' = \tfrac{-32 - 18}{5} = -10$$ kilometres an hour. The velocity (−8, −6) is −2 times the position (4, 3): the ship moves straight along the line towards you. So its direction from you does not change, and all of its speed goes into the distance. It arrives in $$\tfrac{5}{10}$$ of an hour. In the words of the section on where the formula comes from: the motion along the line between two things changes the distance, and the motion across it changes the bearing. A bearing that stands still says that there is no motion across.

(e) The top of the fraction in (b) is $$x'y - x\,y'$$. Put the positions of (c) in: $$-8\,(3 - 5t) + 5\,(4 - 8t) = -4$$, and the t has gone. The top is −4 at every moment. The bottom is $$r^2$$, which falls from 25 to $$0.424^2 = 0.18$$. So at the closest point $$\beta' = \tfrac{-4}{0.18} = -22$$ radians an hour, which is 21 degrees a minute, about 140 times as fast as at the start.

So a ship that will pass 400 metres away shows a bearing that creeps by 0.15 degrees a minute while it is 5 kilometres off. A hand compass cannot tell that from standing still. The rule of (d) has to be applied with patience: take the bearing again after several minutes, and treat "hardly changing" as "not changing".

{% include figure.html name="impl-ships" caption="The other ship as seen from your own, which sits at the origin. The first ship passes you at 424 metres. The second one, at the same place with a slightly different velocity, runs straight down the line of sight." %}

**Check.** For (c): the distance of a line from the origin can be found without calculus. The track has the direction (−8, −5) of length $$\sqrt{89} = 9.434$$, and the expression $$\lvert x'y - x\,y' \rvert = 4$$ divided by that length is 0.424. ✓

**Answer:** (a) 5 km, shrinking at 9.4 km/h. (b) −0.15 degrees a minute. (c) 0.424 km, after 32 minutes. (d) β′ = 0 and r′ = −10 km/h: it comes straight at you and arrives in half an hour. (e) 21 degrees a minute. Far away the bearing changes too slowly to be read at a glance.

</details>

**9.** The speed of sound, and what was held fixed. In a sound wave the air is squeezed and released many times a second. Physics shows that the speed of sound c depends on how strongly the pressure P of the air reacts to its density ρ:

$$c^2 = \frac{dP}{d\rho}$$

Take this on trust. Air at 15 °C and at sea level has P = 101,325 pascals and ρ = 1.225 kilograms per cubic metre. Sound is measured to travel at 340 metres a second in it.

- (a) If the air keeps its temperature while it is squeezed, P is proportional to ρ. Find the per cent rate of P for each per cent of ρ, then $$\tfrac{dP}{d\rho}$$ and c. This is in effect the calculation of Isaac Newton in 1687.
- (b) Sound squeezes the air too fast for the heat to get away. Then P is proportional to $$\rho^{1.4}$$. Find the same three things.
- (c) For a gas, P is proportional to ρ times the absolute temperature T. By how many per cent does T rise in case (b) when the air is squeezed by 1 per cent in density? Why does a bicycle pump get hot?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From P = Kρ, with logarithms: ln P = ln K + ln ρ, so $$\tfrac{P'}{P} = \tfrac{\rho'}{\rho}$$. One per cent more density, one per cent more pressure. The ratio of the two rates is $$\tfrac{dP}{d\rho} = \tfrac{P}{\rho}$$.

$$\begin{aligned} \frac{P}{\rho} &= \frac{101{,}325}{1.225} = 82{,}714 \\[4pt] \text{so}\quad c &= 287.6 \text{ m/s} \end{aligned}$$

That is 15 per cent below the measured 340.

(b) From $$P = K\rho^{1.4}$$: ln P = ln K + 1.4 ln ρ, so $$\tfrac{P'}{P} = 1.4\,\tfrac{\rho'}{\rho}$$. One per cent more density, 1.4 per cent more pressure, and $$\tfrac{dP}{d\rho} = 1.4\,\tfrac{P}{\rho}$$.

$$\begin{aligned} 1.4 \cdot 82{,}714 &= 115{,}800 \\[4pt] \text{so}\quad c &= 340.3 \text{ m/s} \end{aligned}$$

(c) From P = RρT with a constant R: $$\tfrac{P'}{P} = \tfrac{\rho'}{\rho} + \tfrac{T'}{T}$$. In case (b) the left side is 1.4 per cent for each per cent of density, so the temperature rises by 0.4 per cent. At 288 kelvin that is 1.15 kelvin. A bicycle pump squeezes its air fast, like a sound wave, and by far more than 1 per cent. The air has no time to hand its heat to the barrel during the stroke, so its temperature rises. For a large squeeze the per cent rule is only a first estimate, and the exact law $$T \propto \rho^{0.4}$$ has to be used: air squeezed to 3 times its density gets $$3^{0.4} = 1.552$$ times as hot on the absolute scale. From 288 kelvin that is 447 kelvin, or 174 °C.

**Check.** The two speeds differ by the factor $$\sqrt{1.4} = 1.183$$, and $$287.6 \cdot 1.183 = 340.2$$. ✓

Both calculations are correct mathematics. They answer different questions, because the relation between P, ρ and T has three changing quantities, and "how does P react to ρ" has no answer until the third one is spoken for. Newton held the temperature fixed. More than a century later Pierre-Simon Laplace saw that in a sound wave it is the heat that stays where it is, and the missing 15 per cent were found.

**Answer:** (a) 1 per cent, $$\tfrac{P}{\rho}$$ = 82,714 and 287.6 m/s. (b) 1.4 per cent, 115,800 and 340.3 m/s. (c) By 0.4 per cent, about 1.15 kelvin. The pump squeezes the air too fast for the heat to leave.

</details>

**10.** Lesson 8.9 trained the smallest classifier there is, with one weight w and the loss $$L(w) = \ln\left(1 + e^{-w}\right)$$. That loss has no lowest point, so the lesson added a penalty and minimised

$$L(w) + c\,w^2$$

with c = 0.005. It found the best weight near 3.36 from a table. The number c is chosen by hand, and anybody who trains such a model wants to know how much the result depends on that choice.

- (a) At the best weight the derivative with respect to w is 0. Write that condition down, and bring it into the form $$2c\,w\,(1 + e^{w}) = 1$$.
- (b) The condition holds for every c, with its own best weight w(c). Differentiate it with respect to c and solve for w′.
- (c) For c = 0.005 the best weight is w = 3.3593, to four decimals. Find w′ there. Estimate the best weight for c = 0.006.
- (d) Find the per cent rate: by how many per cent does the best weight change for each per cent of c? What does the answer suggest for somebody who has to choose c?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By lesson 9.6 and the chain rule, $$L'(w) = \tfrac{-e^{-w}}{1 + e^{-w}}$$. Multiply top and bottom by $$e^{w}$$: $$L'(w) = -\tfrac{1}{1 + e^{w}}$$. The penalty has the derivative 2cw.

$$\begin{aligned} -\frac{1}{1 + e^{w}} + 2c\,w &= 0 \\[4pt] \text{so}\quad 2c\,w\,(1 + e^{w}) &= 1 \end{aligned}$$

(b) The left side is a product of c and $$w\,(1 + e^{w})$$, and the second factor is itself a product. Its derivative with respect to w is $$1 + e^{w} + w\,e^{w}$$.

$$2w\,(1 + e^{w}) + 2c\,(1 + e^{w} + w\,e^{w})\,w' = 0$$

$$w' = -\frac{w\,(1 + e^{w})}{c\,(1 + e^{w} + w\,e^{w})}$$

(c) With w = 3.3593: $$e^{w} = 28.769$$, so $$1 + e^{w} = 29.769$$, and $$w\,(1 + e^{w}) = 100.0$$, as the condition demands for c = 0.005. Further $$w\,e^{w} = 96.64$$, and the long bracket is 126.41.

$$w' = -\frac{100.0}{0.005 \cdot 126.41} = -158.2$$

From 0.005 to 0.006 the knob moves by 0.001, so the best weight moves by about −0.158, to 3.20.

(d) The per cent rate is $$\tfrac{w'}{w}$$ over $$\tfrac{1}{c}$$, which is $$\tfrac{c\,w'}{w}$$:

$$\begin{aligned} \frac{c\,w'}{w} &= -\frac{1 + e^{w}}{1 + e^{w} + w\,e^{w}} \\[4pt] &= -\frac{29.769}{126.41} = -0.235 \end{aligned}$$

One per cent more penalty, 0.235 per cent less weight. The best weight is not sensitive to c: even a change of c by a fifth moved it by less than a twentieth. So there is no point in tuning c to three digits. Try values that differ by factors, such as 0.001, 0.01 and 0.1, which is how such numbers are searched in practice.

**Check.** Solving the condition afresh for c = 0.006, where $$w\,(1 + e^{w})$$ must be 83.33, gives w = 3.2155. The estimate was 3.20. The step of 20 per cent in c is not small, and the curve w(c) bends, but the tangent has the right size and the right direction. ✓

Look at what part (c) did not need: a second training run. The rate came from the one trained weight and from the equation that it satisfies. With millions of weights and several numbers like c, the same idea finds the effect of each of them without training the model again for each. Papers call that implicit differentiation of the training.

**Answer:** (a) $$-\tfrac{1}{1 + e^{w}} + 2cw = 0$$. (b) $$w' = -\tfrac{w\,(1 + e^{w})}{c\,(1 + e^{w} + w\,e^{w})}$$. (c) −158.2, and about 3.20. (d) −0.235 per cent for each per cent. The result depends only weakly on c, so c is searched in factors.

</details>

### Stretch

**11.** Two tangents at the pass. The shoreline of Step 5 at the level 81,

$$(x^2 + y^2 + 9)^2 - 36\,x^2 = 81$$

passes through the origin, where A = 0 and B = 0.

- (a) Multiply out, and bring the equation into the form $$(x^2 + y^2)^2 = 18\,(x^2 - y^2)$$.
- (b) Very close to the origin the left side is of the fourth order in the small numbers x and y, and the right side of the second. Use that to find what the ratio $$\tfrac{y}{x}$$ tends to along the curve. What are the tangents at the pass?
- (c) Put a point that is close to the origin, with y nearly equal to x, into the slope formula $$-\tfrac{A}{B}$$ of Step 5. What comes out?
- (d) Do the same as in (b) for the curve $$x^3 + y^3 = 9xy$$ of Problem 1, which also passes through the origin.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write s for $$x^2 + y^2$$. Then $$(s + 9)^2 = s^2 + 18s + 81$$, and the equation reads $$s^2 + 18s + 81 - 36x^2 = 81$$. The 81 cancels, and $$18s - 36x^2 = 18y^2 - 18x^2$$. So $$s^2 = 18\,(x^2 - y^2)$$.

(b) The left side is a square, so the right side cannot be negative: on the curve $$y^2 \le x^2$$. Then $$x^2 + y^2 \le 2x^2$$, and the left side is at most $$4x^4$$. Divide the equation by $$18x^2$$:

$$1 - \frac{y^2}{x^2} = \frac{(x^2 + y^2)^2}{18\,x^2} \le \frac{4x^4}{18\,x^2} = \frac{2x^2}{9}$$

As the point runs into the origin along the curve, x tends to 0 and so does the right side. By the squeeze of lesson 8.3, $$\tfrac{y^2}{x^2}$$ tends to 1, and $$\tfrac{y}{x}$$ tends to 1 on one branch and to −1 on the other. The shoreline crosses itself at the pass along the two lines y = x and y = −x, at a right angle.

(c) $$-\tfrac{A}{B} = -\tfrac{x\,(x^2 + y^2 - 9)}{y\,(x^2 + y^2 + 9)}$$. Close to the origin the two brackets are close to −9 and 9, so the slope is close to $$\tfrac{x}{y}$$. For a point with y nearly equal to x that is nearly 1. The formula agrees with (b) on the way in, on both branches. Only at the pass itself it has nothing to say, because there it would have to return two numbers.

(d) Here the left side is of the third order and the right side of the second. Close to the origin the equation can hold only if xy is far smaller than x and y would make it, which means that one of the two is far smaller than the other. On one branch y is tiny compared with x: the curve leaves the origin along the x-axis. On the other x is tiny compared with y: it leaves along the y-axis. The two tangents are the axes. A closer look at the first branch: if y is about $$\tfrac{x^2}{9}$$, then 9xy is about $$x^3$$, which matches the left side, since $$y^3$$ is of the sixth order.

{% include figure.html name="impl-pass" caption="Left: the shoreline at the level of the pass, with its two tangents at the crossing. Right: the curve of part (d), which passes through the origin twice, once along each axis." %}

**Check.** A point of the level-81 shore near the pass: take x = 0.3. Then $$(0.09 + y^2)^2 = 18\,(0.09 - y^2)$$ has the solution y = 0.2970, and $$\tfrac{y}{x} = 0.990$$. The bound of (b) allows $$1 - \tfrac{y^2}{x^2}$$ to be at most $$\tfrac{2 \cdot 0.09}{9} = 0.02$$, and it is 0.0196. ✓

The method of (b) is general. Where A and B are both 0, the terms of lowest order decide. Keep only those, and what is left is an equation for the directions.

**Answer:** (a) As stated. (b) $$\tfrac{y}{x}$$ tends to 1 or to −1. The tangents are y = x and y = −x. (c) Nearly 1: the formula agrees on the way in. (d) The two axes.

</details>

**12.** A circle that will not close. A program is to move a point round the circle $$x^2 + y^2 = 25$$ in small straight steps, each one along the tangent at the place where the point stands. It starts at (3, 4).

- (a) Take one step that moves x by 0.5. Where does the point land, and what is $$x^2 + y^2$$ there?
- (b) Show that every step of length s along the tangent raises $$x^2 + y^2$$ by exactly $$s^2$$, wherever the point stands.
- (c) The program takes steps of length 0.1 until it has gone round about once. How far from the origin is the point then? What changes with steps of length 0.01?
- (d) Suggest a cure that keeps the step.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The slope at (3, 4) is $$-\tfrac34$$. A step of 0.5 in x changes y by −0.375. The point lands at (3.5, 3.625), where $$x^2 + y^2 = 12.25 + 13.140625 = 25.390625$$. It has left the circle towards the outside.

(b) The tangent stands at a right angle to the radius, by Step 4. So the old position, the step and the new position form a right triangle with the right angle at the old position. By Pythagoras the square of the new distance from the origin is the square of the old one plus $$s^2$$. In (a) the step had the length $$\sqrt{0.5^2 + 0.375^2}$$, with the square 0.390625, and that is what was gained.

(c) One round is about $$2\pi \cdot 5 = 31.4$$ long, which takes 314 steps of 0.1. Each adds 0.01 to the square of the distance.

$$\begin{aligned} 25 + 314 \cdot 0.01 &= 28.14 \\[4pt] \text{so}\quad r &= 5.30 \end{aligned}$$

The point is 6 per cent too far out, and it has not quite closed the round, because the round has become longer on the way. With steps of 0.01 it takes 3,142 steps, each adding 0.0001: the square is 25.31 and r = 5.03. Ten times as many steps for a tenth of the error. The path is a spiral in both cases.

(d) After every step, pull the point back onto the circle: multiply both coordinates by $$\tfrac{5}{r}$$, with r the distance that the step has reached. The direction of the point from the origin stays as the step left it, and the distance is right again. This is cheap, because the equation of the curve is known. In general: a step along the tangent is a prediction, and the equation is there to correct it.

{% include figure.html name="impl-spiral" caption="Steps along the tangent, drawn with a long step so that the effect can be seen. Each step leaves the circle towards the outside, and the next one starts from the wrong place. The dots drift outwards in a spiral." %}

**Check.** Three steps of (a), each with 0.5 in x, land at (3.5, 3.625), (4, 3.14224) and (4.5, 2.50575). The squares of the distances are 25.3906, 25.8737 and 26.5288. The gains are the squares of the three step lengths, 0.3906, 0.4831 and 0.6551. ✓

Simulations of planets and of molecules meet this drift in every time step. With the simplest stepping rule an orbit spirals slowly outwards and the energy grows from nothing. Better rules look at the midpoint of the step or correct with a conserved quantity, as in (d).

**Answer:** (a) At (3.5, 3.625), where $$x^2 + y^2 = 25.39$$. (b) The step is at a right angle to the radius, so Pythagoras adds $$s^2$$. (c) 5.30 from the origin after one round, and 5.03 with the shorter steps. (d) Rescale the point to the distance 5 after every step.

</details>

**13.** The last metre. Go back to the winch of the opening: $$x^2 + 9 = L^2$$, with L′ = −0.5 at every moment.

- (a) The equation between the rates, x x′ = L L′, holds at every moment too. Differentiate it once more with respect to the time, and find the acceleration x″ of the boat in terms of x, x′ and L′. Note that L″ = 0, because the winch runs evenly.
- (b) Use $$x' = \tfrac{L}{x}\,L'$$ to bring the result into the form $$x'' = -\tfrac{9\,L'^2}{x^3}$$.
- (c) Find the acceleration at x = 4, 1.25 and 0.55 metres. Compare the last value with g = 9.81.
- (d) The dinghy has a mass of 400 kilograms. Leave the water out of it. Which level force must act on the boat at x = 0.55, and which force does that put on the rope, which pulls at a slant? What happens in reality?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both sides are products. The left side gives x′ x′ + x x″, the right side L′ L′ + L L″, and the last term is 0.

$$x'^2 + x\,x'' = L'^2 \qquad\text{so}\qquad x'' = \frac{L'^2 - x'^2}{x}$$

The boat is faster than the rope, so the top is negative: the acceleration points towards the wall, like the velocity. The boat speeds up.

(b) $$x'^2 = \tfrac{L^2}{x^2}\,L'^2$$, so the top is $$L'^2\left(1 - \tfrac{L^2}{x^2}\right) = L'^2 \cdot \tfrac{x^2 - L^2}{x^2}$$. By the relation itself $$x^2 - L^2 = -9$$.

$$x'' = -\frac{9\,L'^2}{x^3} = -\frac{2.25}{x^3}$$

(c) At x = 4: $$-\tfrac{2.25}{64} = -0.035$$ metres a second squared. At 1.25: $$-\tfrac{2.25}{1.953} = -1.15$$. At 0.55: $$-\tfrac{2.25}{0.1664} = -13.5$$, which is 1.4 times g. Half a metre from the wall the boat would be speeding up harder than a stone that is dropped.

(d) Force is mass times acceleration: $$400 \cdot 13.5 = 5{,}400$$ newtons along the water. The rope pulls at a slant, and only the share $$\tfrac{x}{L} = \tfrac{0.55}{3.05}$$ of its force acts along the water. So the rope has to carry $$5{,}400 \cdot \tfrac{3.05}{0.55}$$ newtons, which is about 30,000, the weight of three tonnes, to move a boat of 400 kilograms.

No small winch does that, and hardly the thin rope of a dinghy. In reality one of three things gives. The winch slows down, and then L′ is no longer −0.5. Or the bow is lifted out of the water, and then the 3 metres are no longer fixed. Or the rope or the ring breaks. In each case one of the things that the calculation took as constant stops being so. The mathematics had said so in its own way: a result that runs off to infinity usually means that a number in the picture should have been a letter.

**Check.** For (a) with the values of the opening: at x = 4 the boat's speed is 0.625, and $$\tfrac{0.25 - 0.390625}{4} = -0.0352$$, the same as $$-\tfrac{2.25}{64}$$. ✓ And with real steps: at L = 5.0, 4.9 and 4.8 the boat is at 4.0000, 3.8743 and 3.7470. The two steps are 0.1257 and 0.1273 long, each in 0.2 seconds. The speed rose by 0.0080 metres a second in 0.2 seconds, which is 0.04 metres a second squared, the size that the formula gives. ✓

**Answer:** (a) $$x'' = \tfrac{L'^2 - x'^2}{x}$$. (b) As stated. (c) −0.035, −1.15 and −13.5 metres a second squared, the last 1.4 times g. (d) 5,400 newtons on the boat and about 30,000 on the rope. Something that was assumed fixed gives way first.

</details>

## In a paper

Shaojie Bai, J. Zico Kolter and Vladlen Koltun, "Deep Equilibrium Models" (2019; quoted here from the second version on arXiv). A deep network sends its input through many layers, one after the other. Some networks use one and the same layer again and again, with the same weights each time. The authors noticed that in such networks the later layers change very little: what comes out of layer 60 is almost what went in. So they ask why anybody should run the layers at all. In the quotations below, indices that the paper typesets are written on the line.

**A fixed point in place of the layers.** Let f be the layer, x the input, θ the weights, and z what the layer hands on. The paper looks for the z that the layer would hand on unchanged. Its equation (2), written here for one number in place of a whole sequence, is

$$z^\star = f_\theta(z^\star;\,x)$$

That is a fixed point in the sense of lesson 5.6, and the equation has the form of Step 7: the unknown alone on the left, and on the right an expression that contains the unknown and the knobs. The paper says of the layers that lead up to it:

> each additional layer has a smaller and smaller contribution until the network reaches an equilibrium

Try it with the smallest network of this kind: one number z, one weight w, one input x, and the layer $$f = \tanh(w\,z + x)$$. Take w = 0.8 and x = 0.5, and start with z = 0.

| layer | z |
| --- | --- |
| 1 | 0.4621 |
| 2 | 0.7012 |
| 3 | 0.7860 |
| 4 | 0.8106 |
| 6 | 0.8190 |
| 8 | 0.8196 |

The numbers settle at $$z^\star = 0.8196$$. The steps are 0.239, 0.085 and 0.025: each is about a third of the one before, and later the factor comes down to 0.26. That factor is the feedback k of Step 7. By lesson 9.7 the derivative of tanh is 1 − tanh², and at the fixed point the tanh is z itself. With one more digit the settled value is 0.81964, so that $$1 - z^2 = 0.3282$$, and

$$k = w\,(1 - z^2) = 0.8 \cdot 0.3282 = 0.2626$$

{% include figure.html name="impl-deq" caption="The layer as a curve, and the fixed point as its crossing with the line on which output equals input. The staircase is the stack of layers: each step is one layer, and the steps shrink by the factor k. The dashed curve is the same layer with the weight 1 in place of 0.8. Its crossing lies a little higher. Training needs the rate of that shift: how far the crossing moves for a small change of the weight." %}

**The backward pass in one line.** To train the network, one needs the rate at which the output changes with a weight. The usual way runs the chain rule through all the layers, and the introduction says what that costs:

> the models need to store intermediate hidden units for backpropagation and thus cannot be trained beyond a certain depth that depends on the available memory.

The paper's way is the method of this lesson. The proof of its main theorem starts by writing the fixed-point condition down and goes on, in its own words, "By implicitly differentiating two sides of this condition". Do that for the small network. Differentiate $$z = \tanh(w\,z + x)$$ with respect to w, with z = z(w). The inside is a product of w and z, plus a constant.

$$z' = (1 - z^2)\,(z + w\,z')$$

Sort it into the direct effect and the feedback, and solve.

$$\begin{aligned} z' &= \frac{(1 - z^2)\,z}{1 - w\,(1 - z^2)} \\[4pt] &= \frac{0.3282 \cdot 0.8196}{1 - 0.2626} \\[4pt] &= \frac{0.2690}{0.7374} = 0.3648 \end{aligned}$$

A check that uses no calculus: with w = 0.801 the layers settle at 0.820001. Without rounding, the settled value for w = 0.8 is 0.819637, so it rose by 0.000364 for a thousandth more weight. ✓

Nothing in that line refers to a layer. It needs one number, the settled z. This is the paper's claim in the abstract:

> Using this approach, training and prediction in these networks require only constant memory, regardless of the effective “depth” of the network.

**Theorem 1, with one number of everything.** The theorem gives the rate of a loss ℓ, which measures how wrong the output is. Its equation (8), with the indices for sequences left out, reads

$$\frac{\partial \ell}{\partial(\cdot)} = -\frac{\partial \ell}{\partial z^\star}\,\Bigl(J_{g_\theta}^{-1}\Big\vert_{z^\star}\Bigr)\,\frac{\partial f_\theta(z^\star;\,x)}{\partial(\cdot)}$$

It looks forbidding, and every piece of it is in this lesson.

- The curly ∂ marks a partial derivative, the kind of rate that Step 5 called A and B: differentiate with respect to one letter and hold the others still.
- The dot in brackets stands for whatever one differentiates with respect to, a weight or the input.
- The last factor is the derivative of the layer with respect to that quantity, with z held still. That is the direct effect D.
- g is defined in the paper as f minus z, so that the fixed point is a zero of g. J is its Jacobian, the table of all partial derivatives of g with respect to the entries of z. With a single number the table has one entry, k − 1. The raised −1 asks for the inverse, which for one number is the reciprocal. Together with the minus sign in front, the middle factor is $$\tfrac{1}{1 - k}$$.
- The first factor is the rate of the loss with respect to the output. It is one more link of the chain rule.

So equation (8) says: rate of the loss = rate of the loss with respect to z, times $$\tfrac{D}{1 - k}$$. For the small network with the loss $$\ell = \tfrac12\,(z - 1)^2$$, which asks for the output 1: the first factor is z − 1 = −0.1804, and the rate of the loss with respect to w is $$-0.1804 \cdot 0.3648 = -0.0658$$. A larger weight lowers the loss, so a training step raises w.

**What "independent of the root-finding algorithm" covers.** After the theorem the paper adds:

> Note that this result is independent of the root-finding algorithm we choose or the internal structure of the transformation fθ, and thus does not require any storage of the intermediate hidden states, which is necessary for backpropagation in conventional deep networks.

That is Step 7 once more: the rate came from the equation that the solution satisfies, and not from the way in which the solution was found. Pressing a key, halving an interval or Newton's method of lesson 9.16 all end at the same z for our small network, which has only one fixed point, and the rate belongs to z. Where an equation has several solutions, as in Example 3, two methods can end at different ones. Then each solution has its own rate, and the formula gives the rate of the one that you put in.

But it belongs to the exact z. The line above was worked with the settled value. Stop after three layers, at z = 0.7860, and put that into the formula: it returns $$\tfrac{0.3822 \cdot 0.7860}{1 - 0.8 \cdot 0.3822} = 0.433$$ in place of 0.365. That is the slope at a point that is not on the curve, the fourth failure of Step 6, and the formula does not complain. The authors know this. In the section on experiments they write:

> Ideally, the values of ε should be as small as possible so as to ensure that the analytical gradients from Theorem 1 are accurate.

Here ε is the tolerance at which the search for the fixed point stops.

**What the theorem divides by.** Equation (8) needs the inverse of J to exist, which for one number means that k is not 1. The theorem does not say what happens near that place. The paper says it elsewhere, in two sentences that are far apart. The first:

> However, to find the equilibrium in a reliable and efficient manner, generally fθ needs to be stable and constrained.

That stands among the properties of the model. The second sentence stands in the experiments, pages later:

> We find that in general the number of Broyden iterations gradually increases with training epochs

Broyden's method is the paper's way of searching for the fixed point. For the second observation the authors offer a reason: training may push "the operator norm of Jfθ to larger values, making the fixed point harder to solve". The operator norm of that table is, for one number, the size of k. So in the language of this lesson: training may turn the feedback up. (A size says nothing about the sign. With k close to −1 the search would be just as slow, but $$\tfrac{1}{1 - k}$$ would stay near ½.) The program below shows both consequences at once. As k approaches 1 the layers need more and more rounds to settle, and the settled value reacts more and more violently to its input. They are the two faces of one number, and Example 3 showed where the road ends.

**Four things for a reader.**

- When a paper says "by implicit differentiation", find the equation that holds at the solution, write it for one number of everything, and differentiate both sides. The result has the shape direct effect over 1 minus feedback.
- An inverse Jacobian with a minus sign in front is the $$\tfrac{1}{1 - k}$$ of this lesson, grown to many numbers. Wherever one appears, ask what happens when it does not exist.
- "Independent of how the solution was found" is true of the exact solution. A formula that is fed an approximate solution gives the rate of a neighbouring problem.
- Read the practical sections against the theorem. What a theorem assumes in half a line, here that an inverse exists, often comes back there as the thing that costs the most time.

## In code

Optional. Nothing later depends on it.

The program builds the small network of the paper section and finds the rate of its settled value with respect to the weight in three ways: through the layers, one by one, with the rule that the paper section derived for a single layer; from the settled value alone; and by settling twice more with slightly different weights.

```python
"""A layer that is applied until nothing changes, and the rate of its result."""
import math


def layer(z, w, x):
    return math.tanh(w * z + x)


def settle(w, x, start=0.0, rounds=1_000_000, tol=1e-12):
    """Apply the layer until it stops changing. Return z and the rounds used."""
    z = start
    for n in range(1, rounds + 1):
        new = layer(z, w, x)
        if abs(new - z) < tol:
            return new, n
        z = new
    return z, rounds


def unrolled(w, x, layers):
    """Carry the rate with respect to w through every layer, one by one."""
    z, rate = 0.0, 0.0
    rows = []
    for n in range(1, layers + 1):
        new = layer(z, w, x)
        rate = (1 - new * new) * (z + w * rate)
        z = new
        rows.append((n, z, rate))
    return rows


def implicit(w, x):
    """The rate with respect to w, from the settled value alone."""
    z, _ = settle(w, x)
    direct = (1 - z * z) * z
    feedback = w * (1 - z * z)
    return direct / (1 - feedback)


if __name__ == "__main__":
    w, x = 0.8, 0.5
    z, n = settle(w, x)
    print(f"settled at z = {z:.6f} after {n} rounds")
    print("layer      z       rate through the layers")
    for n, zn, rate in unrolled(w, x, 16):
        if n in (1, 2, 3, 4, 6, 8, 12, 16):
            print(f"{n:5d}  {zn:.6f}  {rate:.6f}")
    print(f"from the settled value alone:      {implicit(w, x):.6f}")
    h = 1e-6
    up, _ = settle(w + h, x)
    down, _ = settle(w - h, x)
    print(f"two more settlings and a quotient: {(up - down) / (2 * h):.6f}")
```

```text
settled at z = 0.819637 after 22 rounds
layer      z       rate through the layers
    1  0.462117  0.000000
    2  0.701218  0.234891
    3  0.786037  0.339778
    4  0.810618  0.362738
    6  0.819010  0.365342
    8  0.819593  0.364864
   12  0.819636  0.364776
   16  0.819637  0.364776
from the settled value alone:      0.364776
two more settlings and a quotient: 0.364776
```

The rate that is carried through the layers starts at 0, overshoots a little and settles at 0.364776 after about a dozen layers. The one line of the implicit formula gives the same six decimals from a single number. So does the difference quotient, but it had to settle the network twice more, and with a million weights it would have to do so a million times.

**Your turn.** Set the input to x = 0. Then z = 0 is a fixed point for every weight. For w = 0.5, 0.9, 0.99, 0.999 and 1, start the layers at z = 0.5 and let them run until one more layer changes z by less than $$10^{-9}$$. Print the feedback k at the place where they stop, the number of rounds, and the rate of the settled value with respect to the input x, which is $$\tfrac{1 - z^2}{1 - k}$$. What do the last two columns have in common, and what has happened in the last row?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
print("    w    feedback k    rounds   rate with respect to x")
for w in (0.5, 0.9, 0.99, 0.999, 1.0):
    z, n = settle(w, 0.0, start=0.5, tol=1e-9)
    k = w * (1 - z * z)
    rate = (1 - z * z) / (1 - k)
    print(f"{w:6.3f}  {k:10.6f}  {n:8d}   {rate:12.1f}")
```

```text
    w    feedback k    rounds   rate with respect to x
 0.500    0.500000        29            2.0
 0.900    0.900000       167           10.0
 0.990    0.990000      1426          100.0
 0.999    0.999000     10901         1000.0
 1.000    0.999998    721118       480749.5
```

In the first four rows z has settled at 0, so the feedback is k = w. The rate is $$\tfrac{1}{1 - w}$$: 2, 10, 100, 1,000. The number of rounds grows along with it, from 29 to 10,901, because each round shrinks the distance to the fixed point by about the factor k, and a k close to 1 shrinks it slowly. A network in this state is slow to evaluate and touchy at once, and for one and the same reason.

The last row is a warning of another kind. With w = 1 the feedback at z = 0 is exactly 1. The layers still creep towards 0, but more and more slowly, without any fixed factor. After 721,118 rounds one more round changed z by less than the tolerance, and the loop stopped. It had not arrived: z was still 0.0014, and that is why k prints as 0.999998 and the rate as a meaningless 480,750. Lesson 8.9 had the sentence for it: "A stopping rule on neighbours is a statement about the last step." At k = 1 the formula has no answer, and a program that stops on small steps will hand you a number all the same.

</details>
