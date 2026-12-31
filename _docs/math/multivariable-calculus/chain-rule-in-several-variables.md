---
title: "The Chain Rule in Several Variables"
description: "The thermometer in the hull of a ferry shows colder and colder water, and a passenger says that the sea is cooling down. In truth it is warming up. You learn to follow a change along every road by which it arrives, to multiply along a road and to add over the roads, and to draw the little map that makes it impossible to forget one. With it you raise the price of an ice cream, find out how fast a tree becomes more valuable, and explain why leaves on the ground can disappear although nothing in the formula seems to take them away. In the paper a camera sees that something moves and cannot see where to."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/multivariable-calculus/gradient-and-directional-derivatives/
  - /math/differential-calculus/the-chain-rule/
next:
  - /math/multivariable-calculus/jacobians-hessians-and-second-order-approximation/
---

## The problem

A ferry crosses the sea from the warm south to the cold north. A thermometer in the hull measures the water, and a screen in the lounge shows the numbers of the last hour. They fall, by 0.6 degrees in an hour.

"Look," says a passenger, "the sea is cooling down."

A sailor shakes their head. "It is a sunny morning in May. The sea is warming up."

Both look at the same screen. The ferry goes 20 kilometres in an hour, and in this sea the water is colder by 0.05 degrees for every kilometre further north.

**Who is right? How fast does the water really warm up or cool down? And what must be added to a rate, or taken away, when the one who measures is moving?**

## Building the idea

### Step 1: Two reasons for one change

The temperature T of the water depends on two things, the place x and the time t. The thermometer shows T(x, t) at the place where the ferry is. So its number changes for two reasons:

- *Time passes.* Even at a fixed place the water gets warmer or colder. This rate is ∂T/∂t. It is what a buoy at anchor would show.
- *The place changes.* In an hour the ferry is 20 kilometres further north, and there the water is colder. For each kilometre the change is ∂T/∂x = −0.05, so for each hour it is −0.05 · 20 = −1.0.

Small effects add. That was the total differential of lesson 13.2. So

$$\frac{dT}{dt} = \frac{\partial T}{\partial t} + \frac{\partial T}{\partial x}\cdot\frac{dx}{dt}$$

The screen shows the left side, −0.6. Put in what you know:

$$-0.6 = \frac{\partial T}{\partial t} - 1.0$$

so ∂T/∂t = +0.4. *At every fixed place the sea gets warmer by 0.4 degrees in an hour.* The sailor is right. The ferry just runs into colder water faster than the sun can warm it.

Notice the two signs. ∂T/∂t is the change at a fixed place. dT/dt, with straight letters, is the change for the one who travels. They are different numbers, −0.6 and +0.4, and they do not even have the same sign.

{% include figure.html name="mr-ferry" caption="Time to the right, place upwards. The slanted lines connect equal temperatures. The buoy goes straight to the right and comes to warmer lines. The ferry climbs steeply and comes to colder ones." %}

### Step 2: The rule

Let z depend on x and y, and let x and y both depend on t. When t moves by dt, x moves by $$\tfrac{dx}{dt}\,dt$$ and y by $$\tfrac{dy}{dt}\,dt$$. Each passes its share on to z, and the shares add:

$$\frac{dz}{dt} = \frac{\partial z}{\partial x}\,\frac{dx}{dt} + \frac{\partial z}{\partial y}\,\frac{dy}{dt}$$

This is the **chain rule in several variables**. You have already used it. In the last lesson it read ∇f · **v**, the change per second for somebody who moves with the velocity **v**.

Try it: z = x²y with x = 3t and y = t² + 1. The rates are ∂z/∂x = 2xy, ∂z/∂y = x², dx/dt = 3 and dy/dt = 2t. At t = 1 we have x = 3 and y = 2. So

$$\frac{dz}{dt} = 12 \cdot 3 + 9 \cdot 2 = 54$$

Put x and y in first, and you get z = 9t⁴ + 9t², with the derivative 36t³ + 18t. At t = 1 that is 54 as well.

### Step 3: Draw the roads

With more letters it is easy to forget a term. So draw it. Every quantity is a point, and an arrow goes from each letter to everything that depends on it *directly*. On each arrow write its rate.

{% include figure.html name="mr-roads" caption="Two small maps of dependence. Left: t reaches z over x and over y. Right: t reaches T over the place x, and also directly." %}

Now ask how a change gets from t to z, and count the roads.

**Along a road, multiply the rates. Over all roads, add.**

That is the whole lesson. The first half is the chain rule of lesson 9.5. The second half is new. In the right picture there are two roads from t to T, one over x and one direct. They are the two terms of the ferry.

You know this sum from another place. In lesson 12.5, an entry of a matrix product was a sum over all routes, with the numbers multiplied along each route. It is the same picture, and in the next lesson the rates will move into a matrix.

### Step 4: Old rules, seen again

Take z = x · y, where both depend on t. The two rates of a product are y and x. So

$$\frac{dz}{dt} = y\,\frac{dx}{dt} + x\,\frac{dy}{dt}$$

That is the product rule. For z = x/y the rates are 1/y and −x/y², and you get the quotient rule.

And here is the debt from lesson 9.6. In $$x^x$$ the letter stands in two places. Give the places two names: $$z = u^v$$ with u = x and v = x. By Problem 1 of lesson 13.2 the two rates are $$v\,u^{v-1}$$ and $$u^v\ln u$$. Both roads start at x with the rate 1:

$$\frac{d}{dx}\,x^x = x \cdot x^{x-1} + x^x\ln x = x^x\,(1 + \ln x)$$

There it was "one part moving while the other waits, and then the sum". *Whenever a letter stands in several places, give each place its own name, differentiate for each while the others wait, and add.* That is a road for each place.

### Step 5: Several letters at the start

Often there is more than one letter at the start as well. Say z depends on x and y, and both depend on r and θ. Then there is one rule for each letter at the start:

$$\begin{aligned} \frac{\partial z}{\partial r} &= \frac{\partial z}{\partial x}\,\frac{\partial x}{\partial r} + \frac{\partial z}{\partial y}\,\frac{\partial y}{\partial r} \\[6pt] \frac{\partial z}{\partial\theta} &= \frac{\partial z}{\partial x}\,\frac{\partial x}{\partial\theta} + \frac{\partial z}{\partial y}\,\frac{\partial y}{\partial\theta} \end{aligned}$$

Nothing new has happened. When r moves, θ waits, and the change runs over the roads that start at r.

For polar coordinates, x = r cos θ and y = r sin θ. Walk outwards (r grows), and x gains cos θ and y gains sin θ for each metre. So ∂z/∂r = $$z_{x}$$ cos θ + $$z_{y}$$ sin θ. That is the slope in the direction away from the origin, a directional derivative.

### Step 6: One walk back instead of a million walks forward

Suppose that a result L depends on a million letters, over many steps in between. You want all million partial derivatives. You could start at each letter and follow the change forward to L. That is a million walks through the whole map.

Go backwards instead. Start at L, and ask of each quantity just before it: *how much does L care about you?* Write the answer next to it. Then go one step further back. A quantity has a few arrows that lead forward, to neighbours that already carry their answer. Its own answer is

$$\begin{aligned} &\text{the sum over all arrows forward:} \\[2pt] &\text{rate on the arrow} \times \text{answer at its end} \end{aligned}$$

When you arrive at the million letters, all of them have their answer, and every arrow has been used once. *One walk back gives all the partial derivatives at once.* You did this by hand in the paper lab of Stage 9, where it was called back-propagation. Nearly every program that trains a neural network does it. The program at the end of this page does it in forty lines.

{% include viz.html type="function-plot" family="ferry" %}

Go back to the sea. Move the speed of the ship, and find the speed at which the thermometer stands still although the sea is getting warmer. Then turn the ship around.

## Where the formula comes from

Let t move by a small h. Then x moves by some Δx and y by some Δy. The function z = f(x, y) is differentiable, so by lesson 13.2

$$\Delta z = f_x\,\Delta x + f_y\,\Delta y + \varepsilon\,\Delta x + \delta\,\Delta y$$

where ε and δ go to 0 when Δx and Δy do. Divide by h:

$$\frac{\Delta z}{h} = f_x\,\frac{\Delta x}{h} + f_y\,\frac{\Delta y}{h} + \varepsilon\,\frac{\Delta x}{h} + \delta\,\frac{\Delta y}{h}$$

Now let h go to 0. The quotients Δx/h and Δy/h go to the derivatives of x and y. These are ordinary numbers. Since x and y are differentiable, they are continuous, so Δx and Δy go to 0, and with them ε and δ. The last two terms are "something that goes to 0" times "an ordinary number", so they disappear. What is left is the chain rule.

*Again the word differentiable is needed for f.* Take f = x²y/(x² + y²) with f(0, 0) = 0, the crumpled function of the last lesson. Both partial derivatives are 0 at the origin. Walk through it with x = t and y = t. The rule says 0 + 0 = 0. But f(t, t) = t/2, and its derivative is ½.

**More roads.** With three or more letters in the middle, the total differential has three or more terms, and the proof is the same. If t also acts directly, count t itself as one of the letters in the middle, with the rate dt/dt = 1. That is the ferry.

**Longer roads.** If the road has more than one stop, use the rule for the last piece first, and then for the rates that stand in it. Multiplying out gives one product for each road from the start to the end. *That is why the picture is right for every map that has no circles in it.* (If a quantity depends on itself over a circle, there are infinitely many roads. Then their sum is a geometric series, or one solves an equation, as in lesson 13.6.)

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw a point for every quantity and an arrow for every direct dependence, with its rate. A small push at the start arrives at the end over every road. Along a road each rate multiplies the push. At the end all pushes add up. Then check that no arrow is missing. The one that is most often forgotten is the direct arrow from the first letter to the last.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The price takes three roads

A stand at a lake sells one kind of ice cream. The price is p = 2 euros, a portion has q = 100 grams, and 300 portions are sold in a day. The owner knows from trials:

- With one more euro on the price, 120 fewer portions are sold.
- With one more gram in the portion, 4 more portions are sold.

Last year the owner raised the price without changing the portion. Now there is a new idea: *for each euro more, give 20 grams more.*

**Asked.** How do the takings change with the price now? How did they change with the old way? And is it worth it, if a gram of ice cream costs half a cent?

**Plan.** Draw the roads from p to the takings R = p · n, where n is the number of portions. The price acts on R directly (each portion brings more), through n (guests stay away), and through q and then n (guests come for the larger portion). Multiply along the roads, and add.

**Work.** The rates at the end are ∂R/∂p = n = 300 and ∂R/∂n = p = 2.

| road | product | value |
| --- | --- | --- |
| p to R | 300 | +300 |
| p to n to R | −120 · 2 | −240 |
| p to q to n to R | 20 · 4 · 2 | +160 |

Together dR/dp = 220 euros a day for each euro on the price. With the old way the third road does not exist, and the sum is only 60.

{% include figure.html name="mr-price" caption="From the price to the takings there are three roads. The numbers are the rates on the arrows." %}

Now the cost K = 0.005 · q · n. It grows with q at the rate 0.005 · 300 = 1.5 euros per gram, and with n at the rate 0.005 · 100 = 0.5 euros per portion. The price reaches q at the rate 20, and n at the rate −120 + 80 = −40. So

$$\begin{aligned} \frac{dK}{dp} &= 1.5 \cdot 20 + 0.5 \cdot (-40) \\[2pt] &= 30 - 20 = 10 \end{aligned}$$

What remains of the 220 is 210. To judge the idea, do the same for the old way. There the portions stay as they are and 120 fewer are sold, so the cost *falls* by 0.5 · 120 = 60, and 60 + 60 = 120 remain. The new idea brings 90 euros more than the old one. It is worth it.

**Close.** Test it with 10 cents more: p = 2.10, q = 102, n = 300 − 12 + 8 = 296. The takings are 2.10 · 296 = 621.60, so 21.60 more than 600. The rule says 22. The difference is the second-order term. The two rates −120 and 4 were measured near today's price. Nobody knows what a portion for 5 euros would do.

### Example 2: Your move. What a tree earns in a year

A spruce has a trunk of d = 30 centimetres in diameter and is h = 25 metres high. Its wood has about half the volume of a cylinder of this size, V = ½ · (π/4)d²h, with d in metres. Every year d grows by 4 millimetres and h by 30 centimetres. Thick logs are worth more: a cubic metre brings 85 euros now, and 1.50 euros more for each further centimetre of diameter. Do each part before you open it.

- (a) Draw the roads from the time t to the value W of the tree. How many are there?
- (b) How many cubic metres is V, and by how much does it grow in a year?
- (c) By how many euros does W grow in a year? Which road brings most?
- (d) The owner could cut the tree, sell it, and get 3 per cent of interest on the money. What should the owner do now, and what in later years?

<details class="check" markdown="1">
<summary>Part (a): the roads</summary>

W = V · P with the price P of a cubic metre. The time acts on d and on h. Then d acts on V and on P, and h acts on V. So there are three roads: t, d, V, W; then t, d, P, W; and t, h, V, W.

</details>

<details class="check" markdown="1">
<summary>Part (b): the volume</summary>

V = 0.5 · 0.7854 · 0.09 · 25 = 0.8836 cubic metres.

The rates are ∂V/∂d = 2V/d and ∂V/∂h = V/h, because V is a power of each. So

$$\frac{dV}{dt} = \frac{2V}{d}\cdot 0.004 + \frac Vh \cdot 0.30$$

The first part is 0.8836 · 0.02667 = 0.02357, the second 0.8836 · 0.012 = 0.0106. Together 0.034 cubic metres a year.

</details>

<details class="check" markdown="1">
<summary>Part (c): the value</summary>

Over the volume: 85 · 0.02357 = 2.00 euros through the diameter and 85 · 0.0106 = 0.90 through the height. Over the price: in a year d grows by 0.4 centimetres, so P by 0.60 euros, and with 0.8836 cubic metres that makes 0.53.

Together 3.43 euros a year. The diameter brings most, and it works over two roads.

</details>

<details class="check" markdown="1">
<summary>Part (d): cut or wait?</summary>

The tree is worth 0.8836 · 85 = 75.1 euros. It grows by 3.43 : 75.1 = 4.6 per cent a year. That is more than the bank gives. The owner should wait.

Later the percentages fall. The rings stay about as thick, but 0.4 centimetres are a smaller and smaller share of a trunk that gets thicker and thicker. When the growth of the value has come down to 3 per cent, it is time.

**Check.** In percentages the roads are easy to add: 2 · 1.33 + 1.2 + 0.71 = 4.6. The 0.71 is 0.60 : 85.

</details>

### Example 3: Off the usual path. The leaves that never rot

In autumn, leaves fall on the ground of a forest, 200 grams on each square metre in a month. What lies there rots, at each moment at the rate of a tenth of itself per month. So a gram which has been there for the time s has become $$e^{-0.1s}$$ grams. (After one month that is 0.905 and not 0.9, because the rate falls together with what is left.) How much lies there after t months? Every moment u before t has left something, and that has been rotting for t − u:

$$A(t) = \int_0^t 200\,e^{-0.1(t - u)}\,du$$

**Asked.** How fast does the layer grow?

**The wrong turn.** "The derivative of an integral with respect to its upper limit is the function at the limit. That is the fundamental theorem. At u = t the exponent is 0, so A′(t) = 200."

**What went wrong.** The letter t stands in *two* places, at the upper limit and inside. The theorem follows only the first road. It asks what is added at the end. It does not ask what happens in the meantime to all that is already there.

**How to notice.** Put the formula to a test that you can judge without calculating. After two months the leaves stop falling. Then nothing is added, and by the wrong rule A′ would be 0. The leaves would lie there for ever. Or look at the formula and count: *in how many places does the letter stand?* As many roads as places.

**The right way.** Give the two places two names: b for the upper limit, s for the t inside.

$$G(b, s) = \int_0^b 200\,e^{-0.1(s - u)}\,du$$

For b the fundamental theorem gives the integrand at u = b, which is 200 when b = s = t. For s the limit waits, and each piece of the sum changes at its own rate, −0.1 times itself. So the whole sum changes at the rate −0.1 · A. Both letters run with t at the rate 1:

$$A'(t) = 200 - 0.1\,A(t)$$

*What comes in, minus a tenth of what is there.* This is one of the differential equations of lesson 10.15, and now you see where it comes from.

{% include figure.html name="mr-leaves" caption="The layer of leaves when the leaves fall for two months. The dashed line is the wrong rule. It knows only what comes in, so it is too high, and after two months it stays level." %}

**Close.** Work out the integral: A(t) = 2000(1 − $$e^{-0.1t}$$). After one month there are 190 grams, and A′ = 200 · $$e^{-0.1}$$ = 181. The rule gives 200 − 19.0 = 181. ✓ After two months there are 363 grams. Then the leaves stop, and the layer shrinks by 36 grams a month.

## What people get wrong

- **Forgetting the direct road.** The temperature depends on the place, and the place on the time, so someone writes only one term. *How to notice:* ask whether anything would change if the traveller stood still. If yes, there is a direct road.
- **Taking ∂T/∂t for dT/dt.** The first is what a fixed observer sees, the second what the traveller sees. *How to notice:* read the letters. Straight d means "everything that depends on t moves along". Round ∂ means "the other letters are held".
- **Cancelling.** In $$\tfrac{\partial z}{\partial x}\tfrac{dx}{dt} + \tfrac{\partial z}{\partial y}\tfrac{dy}{dt}$$ one cancels dx and dy and gets twice $$\tfrac{dz}{dt}$$. *How to notice:* each term is only a *part* of the change, the one that comes over its own road.
- **Rates from the wrong place.** The rates must be taken where the traveller is at this moment. *How to notice:* after calculating x and y, put these numbers in, and no others.
- **Multiplying across roads, adding along them.** *How to notice:* the units. Along a road they cancel one after the other (euros per portion times portions per gram times grams per euro). Between roads the units must be equal, since only equal things can be added.
- **One letter in two places, and only one of them moves.** That was the forest. *How to notice:* mark every place in which the letter stands, with a pen, before you start.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find dz/dt with the chain rule. Then put x and y in first, and check.

- (a) z = x² + y², x = 3 cos t, y = 3 sin t
- (b) z = xy², x = t², y = 1 − t, at t = 2
- (c) z = ln(x + y), x = $$e^t$$, y = $$2e^t$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2x · (−3 sin t) + 2y · 3 cos t = −18 cos t sin t + 18 sin t cos t = 0. Of course: z = 9 on the whole circle.

(b) x = 4, y = −1. The rates: $$z_{x}$$ = y² = 1, $$z_{y}$$ = 2xy = −8, x′ = 2t = 4, y′ = −1. So 1 · 4 + (−8)(−1) = 12.

(c) Both rates of z are 1/(x + y) = 1/(3eᵗ). So (eᵗ + 2eᵗ)/(3eᵗ) = 1.

**Check.** (b): z = t²(1 − t)² = (t − t²)², with the derivative 2(t − t²)(1 − 2t) = 2 · (−2) · (−3) = 12. (c): z = ln 3 + t.

**Answer:** (a) 0. (b) 12. (c) 1.

</details>

**2.** Draw the roads, and write down the rule.

- (a) w = f(x, y, z), and all three depend on t. Find dw/dt.
- (b) z = f(x, y), x and y both depend on u and v. Find ∂z/∂v.
- (c) z = f(x, y), and y = g(x). Find dz/dx.
- (d) z = f(x, y), y = g(x, t), and x = h(t). Find dz/dt.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Three roads: $$f_{x}$$ x′ + $$f_{y}$$ y′ + $$f_{z}$$ z′.

(b) Two roads from v: $$f_{x}$$ $$x_{v}$$ + $$f_{y}$$ $$y_{v}$$.

(c) x reaches z directly and over y: dz/dx = $$f_{x}$$ + $$f_{y}$$ g′(x).

(d) From t: over x to z; over x and then y to z; directly to y and then to z. Three roads: $$f_{x}$$ h′ + $$f_{y}$$ $$g_{x}$$ h′ + $$f_{y}$$ $$g_{t}$$.

**Check.** (c) with f = xy and g = x²: $$f_{x}$$ + $$f_{y}$$ g′ = x² + x · 2x = 3x². And z = x³.

**Answer:** (a) $$f_{x}$$ x′ + $$f_{y}$$ y′ + $$f_{z}$$ z′. (b) $$f_{x}$$ $$x_{v}$$ + $$f_{y}$$ $$y_{v}$$. (c) $$f_{x}$$ + $$f_{y}$$ g′. (d) $$f_{x}$$ h′ + $$f_{y}$$ $$g_{x}$$ h′ + $$f_{y}$$ $$g_{t}$$.

</details>

**3.** At a certain point all rates are known: $$z_{x}$$ = 3, $$z_{y}$$ = −2, $$x_{u}$$ = 1, $$x_{v}$$ = 2, $$y_{u}$$ = 4, $$y_{v}$$ = −1.

- (a) Find ∂z/∂u and ∂z/∂v.
- (b) u grows by 0.01 and v by 0.03. By how much does z change?
- (c) In which proportion must u and v change so that z stays the same?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ∂z/∂u = 3 · 1 + (−2) · 4 = −5. ∂z/∂v = 3 · 2 + (−2)(−1) = 8.

(b) −5 · 0.01 + 8 · 0.03 = 0.19.

(c) −5 du + 8 dv = 0. So du : dv = 8 : 5.

**Check.** For (b), step by step: x changes by 0.01 + 0.06 = 0.07, y by 0.04 − 0.03 = 0.01. Then z changes by 0.21 − 0.02 = 0.19.

**Answer:** (a) −5 and 8. (b) 0.19. (c) 8 : 5.

</details>

**4.** Give each place its own name, and find the derivative by x.

- (a) $$x^{1/x}$$
- (b) $$(\sin x)^{\cos x}$$ at x = π/2
- (c) x · eˣ · cos x (three places)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$u^v$$ with u = x and v = 1/x. The rates of the power are $$v\,u^{v-1}$$ and $$u^v\ln u$$, and v′ = −1/x². Together

$$x^{1/x}\left(\frac{1}{x^2} - \frac{\ln x}{x^2}\right) = x^{1/x}\cdot\frac{1 - \ln x}{x^2}$$

(b) At π/2: u = 1, v = 0, u′ = cos(π/2) = 0, v′ = −1. The first road gives 0 because u′ = 0 (and v = 0). The second gives $$1^0 \cdot \ln 1 \cdot (-1) = 0$$. Together 0.

(c) One factor moves, and the other two wait: eˣ cos x + x eˣ cos x − x eˣ sin x.

**Check.** (a) is 0 where ln x = 1, at x = e. There $$x^{1/x}$$ is largest, 1.4447. At 2 it is 1.4142, at 3 it is 1.4422. ✓

**Answer:** (a) $$x^{1/x}(1 - \ln x)/x^2$$. (b) 0. (c) eˣ(cos x + x cos x − x sin x).

</details>

**5.** True or false?

- (a) If dT/dt = 0 for a traveller all the time, then at any fixed moment the temperature is the same everywhere on the way.
- (b) If dT/dt = 0 for a traveller, then ∂T/∂t = 0.
- (c) If f depends on x and y, and y does not depend on t, then dz/dt has only one term.
- (d) If all rates on a road are positive, a longer road brings more.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. The traveller always reads the same number. But the water could cool with the distance exactly as fast as it warms with the time.

(b) False, for the same reason.

(c) True, if t does not act on z directly. The road over y has the rate 0.

(d) False. Rates below 1 make the push smaller at each stop: 0.5 · 0.5 is less than 0.5.

**Check.** (b): in Step 1, a ship with 8 kilometres per hour has 0.4 − 0.05 · 8 = 0.

**Answer:** (a) False. (b) False. (c) True, without a direct road. (d) False.

</details>

### In the wild

**6.** A cold front comes from the west and moves to the east at 40 kilometres per hour. In the front the air gets colder by 6 degrees over a width of 20 kilometres. Ahead of it the air is warm, behind it cold.

- (a) Write the temperature as T = g(s) with s = x − 40t. What is g′(s) inside the front?
- (b) By how many degrees per hour does the temperature fall for somebody who stands still? How long does the front take to pass?
- (c) A cyclist rides to the east with 20 kilometres per hour, away from the front. Answer the same questions.
- (d) And a cyclist who rides to the west at 20? Whose jacket has to be out of the bag fastest?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) To the east it is warmer: g′ = 6 : 20 = +0.3 degrees per kilometre.

(b) ∂T/∂t = g′ · (−40) = −12 degrees per hour. The front takes 20 : 40 = half an hour, and in this time it gets colder by 6 degrees. ✓

(c) dT/dt = ∂T/∂t + ∂T/∂x · 20 = −12 + 0.3 · 20 = −6 degrees per hour. It takes a whole hour. The front catches up with the cyclist at only 20 kilometres per hour.

(d) −12 + 0.3 · (−20) = −18 degrees per hour, and it takes 20 minutes. This cyclist needs the jacket fastest.

**Check.** In one line: s = x − 40t changes by v − 40 for the one who rides at v. So dT/dt = 0.3(v − 40).

**Answer:** (a) 0.3 degrees per km. (b) −12 per hour, half an hour. (c) −6 per hour, one hour. (d) −18 per hour, 20 minutes; the one who rides towards it.

</details>

**7.** An icicle is a cone, 30 centimetres long and with a radius of 2 centimetres at the top. In the sun the radius shrinks by 1 millimetre in an hour and the length by 2 centimetres.

- (a) How fast does its volume V = πr²h/3 shrink?
- (b) Which of the two roads takes away more?
- (c) A drop has 0.05 cubic centimetres. How many drops fall in a minute? (Leave aside that ice takes a tenth more room than water.)
- (d) Somebody calculates: "The radius shrinks by 5 per cent and the length by 6.7 per cent, so the volume shrinks by 11.7 per cent." Correct this.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) dV/dt = (π/3)(2rh r′ + r² h′) = 1.047 · (120 · (−0.1) + 4 · (−2)) = 1.047 · (−12 − 8) = −20.9 cubic centimetres an hour.

(b) The radius: 12 parts against 8.

(c) 20.9 : 0.05 = 419 drops an hour, 7 in a minute.

(d) The radius stands in the formula as a square, so its percentage counts twice: 2 · 5 + 6.7 = 16.7 per cent. With V = 125.7 that is 20.9. ✓

**Check.** After an hour: r = 1.9, h = 28, V = 105.9. The loss is 19.8. That is a little less, since the rates fall on the way.

**Answer:** (a) −20.9 cm³ per hour. (b) The radius. (c) 7 drops. (d) 16.7 per cent.

</details>

**8.** *Growth rates add.* Let z = x · y/w, and all three change with time.

- (a) Show that z′/z = x′/x + y′/y − w′/w.
- (b) A town grows by 1 per cent a year. Each person uses 2 per cent less water a year. The price of a cubic metre rises by 4 per cent. By how many per cent do the takings of the waterworks change?
- (c) A country's income grows by 3 per cent, its population by 2.5 per cent. How fast does the income per person grow? In how many years does it double?
- (d) Why do the rules in (b) and (c) hold only for small percentages?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ln z = ln x + ln y − ln w, and the derivative of ln z by t is z′/z. Each letter has its own road. (Without the logarithm: z′ = (y/w)x′ + (x/w)y′ − (xy/w²)w′, and divided by z it is the same.)

(b) Takings are people times use times price: 1 − 2 + 4 = 3 per cent.

(c) 3 − 2.5 = 0.5 per cent. To double takes about 70 : 0.5 = 140 years. (The two numbers are nearly equal, so a small change in one of them changes their difference a lot. If the income grew by 3.5 per cent, it would be 70 years.)

(d) Over a whole year the percentages are not small steps but factors: 1.01 · 0.98 · 1.04 = 1.0294, so 2.94 per cent. The products of the changes are missing in the rule. For a 50 per cent rise and a 50 per cent fall the rule says 0, and the truth is 1.5 · 0.5 = 0.75.

**Check.** (c): 1.03 : 1.025 = 1.00488.

**Answer:** (a) By the logarithm. (b) +3 per cent. (c) 0.5 per cent, about 140 years. (d) They leave out the products of the changes.

</details>

**9.** *The slope does not care about your grid.* Let z = f(x, y), with x = r cos θ and y = r sin θ.

- (a) Find $$z_{r}$$ and $$z_{\theta}$$.
- (b) Show that $$z_x^2 + z_y^2 = z_r^2 + \tfrac{1}{r^2}z_\theta^2$$.
- (c) What does the left side mean? Why must there be a 1/r² on the right?
- (d) A radar at the origin finds: outwards it gets warmer by 0.3 degrees per kilometre. At a distance of 20 kilometres it gets warmer by 8 degrees per radian when one turns to the left. How large is the greatest slope there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$z_{r}$$ = $$z_{x}$$ cos θ + $$z_{y}$$ sin θ. $$z_{\theta}$$ = −$$z_{x}$$ r sin θ + $$z_{y}$$ r cos θ.

(b) $$z_{\theta}$$/r = −$$z_{x}$$ sin θ + $$z_{y}$$ cos θ. Square both and add. The mixed terms cancel, and cos² + sin² = 1 leaves $$z_{x}^2$$ + $$z_{y}^2$$.

(c) It is the square of the length of the gradient. A step of one radian is r kilometres long. To get a slope per kilometre one must divide $$z_{\theta}$$ by r, and in the square by r².

(d) 8 : 20 = 0.4 degrees per kilometre to the left. √(0.3² + 0.4²) = 0.5 degrees per kilometre.

**Check.** f = x: $$z_{r}$$ = cos θ, $$z_{\theta}$$ = −r sin θ. Then cos²θ + sin²θ = 1. ✓

**Answer:** (a) See above. (b) Squares and cos² + sin² = 1. (c) The square of the steepest slope; a radian is r long. (d) 0.5 degrees per kilometre.

</details>

**10.** *One walk back.* A sports club rents a bus for a trip. The bus costs B = 600 euros, the guide G = 40 euros an hour for H = 8 hours, and lunch L = 12 euros a head. N = 40 people come. The price of a ticket is

$$P = \frac{B + G \cdot H}{N} + L$$

- (a) Name the stops in between: F = G · H, S = B + F, Q = S/N. Draw the map from the five letters to P.
- (b) Walk back from P. Write at each point how much P changes for one more unit there.
- (c) What does an extra hour cost each person? What does it save each one if one more person comes?
- (d) How many multiplications did (b) need? How many would be needed if each of the five letters were followed forward on its own?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) G and H lead to F, then B and F to S, then S and N to Q, and Q and L to P. Going forward once, you find the values: F = 320, S = 920, Q = 23, P = 35.

{% include figure.html name="mr-bus" caption="The ticket for the bus trip. Each point carries its value." %}

(b) P itself: 1. P = Q + L, so Q: 1 and L: 1. Q = S/N, so S: 1/N = 0.025, and N: −S/N² = −920/1600 = −0.575. S = B + F, so B: 0.025 and F: 0.025. F = G · H, so G: 0.025 · 8 = 0.20, and H: 0.025 · 40 = 1.00.

(c) An extra hour costs each one 1.00 euro. One more person saves each about 0.58 euros.

(d) One for each arrow, so 8 at most, and most of them are times 1. Forward one would multiply along each of the five roads from its start: G, F, S, Q, P has 4 arrows, H as well, B has 3, N has 2, L has 1. That makes 14, and with longer maps the difference grows and grows.

**Check.** With 41 people: 920 : 41 + 12 = 34.44, so 0.56 less.

**Answer:** (b) L 1, N −0.575, B 0.025, G 0.20, H 1.00. (c) 1 euro; 0.58 euros. (d) 8 against 14.

</details>

### Stretch

**11.** In lesson 13.2 you found that every function F(x − ct) + G(x + ct) satisfies the wave equation $$u_{tt} = c^2u_{xx}$$. Are there others?

- (a) Use the new letters ξ = x − ct and η = x + ct. Write $$u_{x}$$ and $$u_{t}$$ with $$u_{\xi}$$ and $$u_{\eta}$$.
- (b) Do it again for $$u_{xx}$$ and $$u_{tt}$$.
- (c) What does the wave equation become?
- (d) Solve it. What have you proved?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\xi_{x}$$ = 1, $$\eta_{x}$$ = 1, $$\xi_{t}$$ = −c, $$\eta_{t}$$ = c. So $$u_{x}$$ = $$u_{\xi}$$ + $$u_{\eta}$$, and $$u_{t}$$ = c($$u_{\eta}$$ − $$u_{\xi}$$).

(b) The same rule for $$u_{\xi}$$ and $$u_{\eta}$$: $$u_{xx}$$ = $$u_{\xi \xi}$$ + 2$$u_{\xi \eta}$$ + $$u_{\eta \eta}$$, and $$u_{tt}$$ = c²($$u_{\eta \eta}$$ − 2$$u_{\xi \eta}$$ + $$u_{\xi \xi}$$).

(c) $$u_{tt} - c^2u_{xx} = -4c^2u_{\xi\eta}$$. So the equation says $$u_{\xi \eta}$$ = 0.

(d) The mixed derivative is 0 everywhere, so by lesson 13.2 (Problem 5) u = F(ξ) + G(η). *Every* solution is a wave to the right plus a wave to the left. In the right letters the hard equation is a trivial one.

**Check.** u = sin x cos ct solves it. It must be a sum of two waves: ½ sin(x − ct) + ½ sin(x + ct). ✓ (lesson 6.8)

**Answer:** (a) $$u_{x}$$ = $$u_{\xi}$$ + $$u_{\eta}$$, $$u_{t}$$ = c($$u_{\eta}$$ − $$u_{\xi}$$). (b) See above. (c) $$u_{\xi \eta}$$ = 0. (d) All solutions are F(x − ct) + G(x + ct).

</details>

**12.** In Example 3 each piece of a sum changed at its own rate, and the whole sum changed at the sum of these rates. So a letter inside an integral, with fixed limits, may be differentiated inside. (This is safe when the derivative inside is continuous in both letters, the ends included. For a ≤ 0 it is not quite so here at x = 0, but the area near 0 is small enough, and the rule holds.) Use this to find an integral that resists all methods of Stage 10. For a > −1 let

$$I(a) = \int_0^1 \frac{x^a - 1}{\ln x}\,dx$$

- (a) What is the derivative of $$x^a$$ by a?
- (b) Find I′(a).
- (c) What is I(0)? Find I(a).
- (d) What is the integral of (x² − 1)/ln x from 0 to 1? Check it roughly with the midpoint rule and two strips.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x^a \ln x$$, since x is the constant here.

(b) The ln x cancels: $$I'(a) = \int_0^1 x^a\,dx = \tfrac{1}{a + 1}$$.

(c) I(0) = 0, because the numerator is 0. So I(a) = ln(a + 1).

(d) a = 2: ln 3 = 1.0986. Midpoints: at 0.25 the function is −0.9375/(−1.3863) = 0.676. At 0.75 it is −0.4375/(−0.2877) = 1.521. The mean is 1.099. ✓

**Check.** For a = 1 the integral is ln 2 = 0.693. The function (x − 1)/ln x goes from 0 at x = 0 to 1 at x = 1 and bulges upwards on its way (it is 0.72 at ½). So a mean of 0.69 is plausible.

**Answer:** (a) $$x^a\ln x$$. (b) 1/(a + 1). (c) 0, and ln(a + 1). (d) ln 3 = 1.099.

</details>

**13.** A van drives over a landscape z = f(x, y), with x and y as functions of the time.

- (a) Differentiate z′ = $$f_{x}$$ x′ + $$f_{y}$$ y′ once more. (Each of the two rates depends on x and y as well.)
- (b) The result has two kinds of terms. What does each kind say in words?
- (c) The van goes at a constant 20 metres per second straight to the east, over the top of a ridge with f = 30 − 0.01x². How large is z″? Compare it with g = 9.8 metres per second squared. What does the driver feel?
- (d) At which speed do the wheels leave the ground?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$z'' = f_{xx}x'^2 + 2f_{xy}x'y' + f_{yy}y'^2 + f_xx'' + f_yy''$$

(b) The first three terms: the ground bends under the van, and this counts with the square of the speed. The last two: the van itself speeds up or turns, on a slope.

(c) x″ = 0, y = 0 all the time. z″ = $$f_{xx}$$ · 400 = −0.02 · 400 = −8. That is most of g. The driver presses on the seat with only 1.8 of 9.8, less than a fifth of the usual weight.

(d) −0.02v² = −9.8 gives v² = 490 and v = 22 metres per second, 80 kilometres per hour. Then the ground falls away faster than a stone.

**Check.** With z = 30 − 0.01(20t)² = 30 − 4t² one gets z″ = −8 at once.

**Answer:** (a) See above. (b) The ground bends; the path bends or speeds up. (c) −8 m/s², the driver feels nearly weightless. (d) At 22 m/s.

</details>

## In a paper

Berthold K. P. Horn and Brian G. Schunck, "Determining Optical Flow", Artificial Intelligence 17 (1981), pages 185 to 203.

A camera takes one picture after another. Something in the picture moves. How can a computer find out which way and how fast, when all it has is the brightness of the picture cells? The paper begins with the difficulty:

> Optical flow cannot be computed locally, since only one independent measurement is available from the image sequence at a point, while the flow velocity has two components. A second constraint is needed.

**The idea.** Let E(x, y, t) be the brightness at the point (x, y) at the time t. The authors follow one point of the thing that moves:

> The brightness of a particular point in the pattern is constant, so that

$$\frac{dE}{dt} = 0$$

This is the ferry again, with *straight* letters d. The traveller is a spot on a moving coat, and the spot does not change its brightness. "Using the chain rule for differentiation we see that",

$$\frac{\partial E}{\partial x}\frac{dx}{dt} + \frac{\partial E}{\partial y}\frac{dy}{dt} + \frac{\partial E}{\partial t} = 0$$

Three roads from t to E: over x, over y, and direct. With u and v for the two parts of the velocity they write it as

$$E_x\,u + E_y\,v + E_t = 0$$

The camera can measure all three partial derivatives. $$E_x$$ and $$E_y$$ come from neighbouring cells, $$E_t$$ from the next picture. The two numbers u and v are wanted.

**Count along.** The authors take the eight corners of a small cube: four neighbouring cells, in two pictures one after the other. Each rate is the average of four differences. Here are eight numbers, with x to the right and y upwards:

| | first picture | second picture |
| --- | --- | --- |
| upper cells | 104, 107 | 102, 105 |
| lower cells | 100, 103 | 98, 101 |

To the right it gets brighter by 3 each time, so $$E_x = 3$$. Upwards by 4, so $$E_y = 4$$. From the first picture to the second each cell loses 2, so $$E_t = -2$$. The equation is

$$3u + 4v = 2$$

One equation for two unknowns. All velocities on a straight line fit: (2, −1), (0, 0.5), (−2, 2) and many more. What *can* be known is the part of the velocity in the direction of the gradient (3, 4): it is 2 : 5 = 0.4 cells per picture. The part along the stripes of equal brightness stays hidden.

{% include figure.html name="mr-pole" caption="Left: a barber's pole. Its stripes move sideways, and the eye sees them climb. Right: all velocities that fit the eight numbers lie on a line. The shortest arrow to it stands at a right angle to the line." %}

You have seen this with your own eyes. A barber's pole turns, so every bit of the paint moves sideways. You see the stripes climb. Your eye gets one equation as well, and fills in the rest.

**The second condition.** Neighbouring points of one object have similar velocities, so among all flows that fit, the authors look for the smoothest. That leads to a rule that is applied again and again to every cell. Take the averages ū and v̄ of the velocities around the cell. See how badly they fit, and correct them in the direction of the gradient:

$$\begin{aligned} u &= \bar u - E_x\,\frac{E_x\bar u + E_y\bar v + E_t}{\alpha^2 + E_x^2 + E_y^2} \\[4pt] v &= \bar v - E_y\,\frac{E_x\bar u + E_y\bar v + E_t}{\alpha^2 + E_x^2 + E_y^2} \end{aligned}$$

**Work it.** (a) Start with ū = v̄ = 0 and α = 0, and use the eight numbers. Which velocity do you get? (b) A second place on the same object gives $$E_x = 4$$, $$E_y = -3$$, $$E_t = -11$$. Both places move alike. What is the true velocity? When would the second place not help? (c) At the first place the neighbours now say (1, 0). What does the rule make of it, with α = 0? And what does α = 5 change? (d) A fence with equal upright boards, 10 cells wide each with its gap, moves by exactly 10 cells to the right between two pictures. What is $$E_t$$? What does the equation say? What has gone wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The fraction is −2/25 = −0.08. So u = 3 · 0.08 = 0.24 and v = 4 · 0.08 = 0.32. The length is 0.4. It is the shortest of all velocities that fit.

(b) 3u + 4v = 2 and 4u − 3v = 11. From these u = 2 and v = −1. It would not help if its gradient had the same direction as the first. Then the two equations would say the same thing, and the table of the system would be singular (lesson 12.6). That is why corners are good places to see motion, and long edges are not.

(c) The fraction is (3 · 1 + 0 − 2)/25 = 0.04. So u = 1 − 0.12 = 0.88 and v = −0.16. Test: 3 · 0.88 − 4 · 0.16 = 2.00 ✓. The rule goes from the guess of the neighbours straight to the line. With α = 5 the denominator is 50, and it goes only half the way: (0.94, −0.08). The larger α is, the more the neighbours are believed and the less the measurement.

(d) Every board stands where another one stood before. So $$E_t = 0$$ in every cell. The boards are upright, so $$E_y = 0$$ as well, and what is left is $$E_x\,u = 0$$. At every edge of a board the equation says u = 0: nothing has moved. The chain rule speaks about small steps. A step as long as the pattern is not small. It is the same with wagon wheels in old films that seem to stand still or to turn backwards.

</details>

**What came out.** With pictures of only 32 by 32 cells and a motion of half a cell to the right and one cell upwards per picture, "few changes occur after 32 iterations when the velocity vectors have errors of about 10%." The one equation with three partial derivatives stands at the start of a whole field. It is used in the compression of video, in drones that hold their place above the ground, and in the study of how animals see.

**Read closely.** The equation speaks of the brightness *pattern*, not of the object. The authors give an example in which the two have nothing to do with each other:

> Consider, for example, a uniform sphere which exhibits shading because its surface elements are oriented in many different directions. Yet, when it is rotated, the optical flow is zero at all points in the image, since the shading does not move with the surface.

A white billiard ball that spins on the spot does not seem to move at all. And the other way round, a lamp that moves makes the shadows on a resting ball wander. "The brightness of a particular point is constant" is an assumption about light and paint, and the chain rule only does with it what it is told.

**Four things for a reader.**

- When a paper says that a quantity is "constant", ask *for whom*. Constant for the traveller means dE/dt = 0. Constant at a place means ∂E/∂t = 0.
- Count equations and unknowns before you hope for an answer. One measurement gives one equation.
- If a condition is added so that there is a solution at all, find out which one. Here it is smoothness, and at the edge of an object, where velocities jump, it is wrong. The authors say so.
- Rates from differences need steps that are small compared with the pattern.

## In code

Optional. Nothing later depends on it.

This is Step 6 as a program. A number remembers from which numbers it was made, and with which rates. One walk back from the end gives the partial derivatives by all letters. It is tested with the bus of Problem 10.

```python
import math


class Num:
    """A number that remembers from which numbers it was made."""

    def __init__(self, value, roads=()):
        self.value = value
        self.roads = roads          # pairs: (earlier number, rate)
        self.care = 0.0             # how much the end cares about it

    def __add__(self, other):
        other = wrap(other)
        return Num(self.value + other.value, ((self, 1), (other, 1)))

    def __mul__(self, other):
        other = wrap(other)
        return Num(self.value * other.value,
                   ((self, other.value), (other, self.value)))

    def __truediv__(self, other):
        other = wrap(other)
        rate = -self.value / other.value**2
        return Num(self.value / other.value,
                   ((self, 1 / other.value), (other, rate)))


def wrap(x):
    return x if isinstance(x, Num) else Num(x)


def order(end):
    """All numbers behind the end, each one after those it is made of."""
    seen, out = set(), []

    def visit(n):
        if id(n) not in seen:
            seen.add(id(n))
            for earlier, _ in n.roads:
                visit(earlier)
            out.append(n)

    visit(end)
    return out


def walk_back(end):
    end.care = 1.0
    for n in reversed(order(end)):
        for earlier, rate in n.roads:
            earlier.care += rate * n.care


def ticket(b, g, h, n, lunch):
    return (b + g * h) / n + lunch


if __name__ == "__main__":
    values = {"bus": 600, "guide": 40, "hours": 8, "people": 40, "lunch": 12}
    letters = {name: Num(v) for name, v in values.items()}
    price = ticket(*letters.values())
    walk_back(price)
    print("ticket", price.value)
    print("letter   walk back   small step")
    for name, v in values.items():
        up = ticket(*(values | {name: v + 1e-4}).values())
        down = ticket(*(values | {name: v - 1e-4}).values())
        step = (up - down) / 2e-4
        print(f"{name:7}{letters[name].care:11.4f}{step:13.4f}")
```

It prints:

```text
ticket 35.0
letter   walk back   small step
bus         0.0250       0.0250
guide       0.2000       0.2000
hours       1.0000       1.0000
people     -0.5750      -0.5750
lunch       1.0000       1.0000
```

The formula in `ticket` is ordinary Python. It does not know that it is being recorded. The large programs for neural networks work in the same way, with matrices in place of numbers.

**Your turn.** (a) Add the functions `exp` and `log`, and find the derivative of xˣ at x = 2 from $$x^x = e^{x\ln x}$$. (b) The walk back takes the numbers in a certain order: none passes anything on before *all* its forward neighbours have reported. What happens if you do not wait? Try it with x³ + x² at x = 3, where x² is used twice.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def exp(a):
    e = math.exp(a.value)
    return Num(e, ((a, e),))


def log(a):
    return Num(math.log(a.value), ((a, 1 / a.value),))


def walk_carelessly(end):
    """Passes on what it has, without waiting for the other roads."""
    end.care = 1.0
    todo = [end]
    while todo:
        n = todo.pop(0)
        for earlier, rate in n.roads:
            earlier.care += rate * n.care
            todo.append(earlier)


x = Num(2.0)
walk_back(exp(x * log(x)))
print("x^x at 2: ", x.care, " formula:", 4 * (1 + math.log(2)))

for walk in (walk_back, walk_carelessly):
    x = Num(3.0)
    square = x * x
    cube = square * x
    walk(cube + square)         # x^3 + x^2 has the slope 27 + 6
    print(walk.__name__, x.care)
```

It prints:

```text
x^x at 2:  6.772588722239782  formula: 6.772588722239782
walk_back 33.0
walk_carelessly 57.0
```

The slope is 3 · 9 + 2 · 3 = 33. The careless walk says 57. The square was asked twice, once by the sum and once by the cube. The first time it passed on what it had. The second time it had more, and it passed on *everything* again, the old part included. *Add up at each point first, and pass on once.*

</details>
