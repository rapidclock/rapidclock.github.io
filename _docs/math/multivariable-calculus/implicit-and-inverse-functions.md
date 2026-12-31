---
title: "Implicit and Inverse Functions"
description: "In an old holiday flat, no position of the two taps gives a cooler shower with the same jet: whoever turns down the hot tap and adds as much cold changes nothing at all. You learn to tell from one determinant whether two wishes can be fulfilled with two knobs, and how to answer when the world changes and the knobs must follow, without solving a single equation. With it you find out what a headwind costs on a bicycle, why an old sewing machine sometimes starts backwards, how a frost moves the price of cherries, and why nobody can say exactly how warm the Earth will get. In the paper millions of settings are tuned at once, and a printed recipe goes wrong in the first version."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/multivariable-calculus/jacobians-hessians-and-second-order-approximation/
  - /math/differential-calculus/implicit-differentiation-and-related-rates/
next:
  - /math/multivariable-calculus/maxima-minima-and-saddles/
---

## The problem

An old holiday flat has a small electric water heater on the bathroom wall. The guest opens only the hot tap: 10 litres a minute, 40 degrees. A little too hot, but a good strong jet.

"Then I mix in some cold," thinks the guest, and does it carefully. The hot tap goes down to 8 litres a minute, the cold one up to 2. That makes 10 litres again, and by the rule for mixing (8 · 40 + 2 · 10) : 10 = 34 degrees.

The thermometer shows 40.

The guest tries 6 and 4. Still 40. Only when the jet gets stronger does the water get cooler, and when it gets weaker the water gets hotter. A cooler shower with the same jet cannot be found.

At home, with a modern heater, every wish comes true with the same two taps.

**Why does mixing change nothing here? How can one see from the formulas whether two knobs can fulfil two wishes? And if the heater gets weaker while you stand in the shower, how must both taps be turned?**

## Building the idea

### Step 1: Two knobs, two wishes

Let h be the hot flow and c the cold flow, in litres a minute. The guest wishes for a temperature T and a total flow F. So there is a map from the knobs (h, c) to the wishes (T, F), and the guest wants to go *backwards*.

**The modern heater** always delivers 60 degrees. The cold water has 10. Then

$$T = \frac{60h + 10c}{h + c}, \qquad F = h + c$$

**The old heater** has a fixed *power*. A small flow gets very hot, a large flow lukewarm. This one has 21 kilowatts, and that warms the flow h by 300/h degrees. So the hot tap delivers 10 + 300/h degrees, and the mixture has

$$T = \frac{h\,(10 + 300/h) + 10c}{h + c} = 10 + \frac{300}{h + c}$$

Look at this. Only the *sum* h + c is left. The temperature depends on the total flow and on nothing else: T = 10 + 300/F. If you turn the hot tap down, less water passes the heater and gets hotter, and it makes up exactly for the cold that you add. *The guest has two knobs, but only one freedom.*

### Step 2: The determinant notices

Suppose nobody had seen the trick with the sum. The Jacobian sees it. For the old heater both taps have the same effect on T, −300/F². At F = 10:

$$J_{\text{old}} = \begin{pmatrix} -3 & -3 \\ 1 & 1 \end{pmatrix}, \qquad \det J_{\text{old}} = 0$$

The two columns point in the same direction. Whatever you do with the taps, (dT, dF) is a multiple of (−3, 1): one litre a minute more always costs 3 degrees. And the arrow (1, −1), more hot and less cold, changes nothing. That is what the guest has tried.

For the modern heater, at 38 degrees and 10 litres a minute, the taps stand at h = 5.6 and c = 4.4. The rates of T are (60 − T)/F = 2.2 and (10 − T)/F = −2.8. So

$$J_{\text{new}} = \begin{pmatrix} 2.2 & -2.8 \\ 1 & 1 \end{pmatrix}, \qquad \det J_{\text{new}} = 5$$

It has an inverse, and every small wish can be fulfilled:

$$\begin{pmatrix} dh \\ dc \end{pmatrix} = \begin{pmatrix} 0.2 & 0.56 \\ -0.2 & 0.44 \end{pmatrix} \begin{pmatrix} dT \\ dF \end{pmatrix}$$

One degree warmer with the same jet: 0.2 more hot and 0.2 less cold.

You can see the same in a picture. In the plane of the taps, draw the contour lines of T and the contour lines of F. A pair of wishes is a crossing of two lines. With the modern heater they cross everywhere. With the old one they are *the same lines*. Two contour lines cross properly when the two gradients point in different directions, and the gradients are the rows of J.

{% include figure.html name="mk-taps" caption="The plane of the taps: hot to the right, cold upwards. Dashed: equal total flow. Solid: equal temperature. Left: the old heater, where both families are the same. Right: the modern heater, where they cross." %}

### Step 3: When a way back exists

**The inverse function theorem.** Let a map have as many results as letters, with continuous partial derivatives. If det J is not 0 at a point, then near this point the map can be undone: every result close enough to the one you have belongs to exactly one setting close to the one you have. The way back has the Jacobian J⁻¹.

Two words in it matter.

*Near.* The theorem speaks about your neighbourhood, not about the whole world. The map z → z² of the plane has det J = 4r², where r is the distance of z from 0 (Problem 13 of the last lesson). It is not 0 anywhere except at the origin. And yet z and −z give the same result. Each of the two has its own neighbourhood in which everything can be undone.

*If.* When det J is 0, the theorem is silent. It does not say that there is no way back. Take x → x³ at 0. The derivative is 0, and still every number has exactly one cube root. Only, the way back has no finite slope there.

### Step 4: One equation, one unknown letter

Often the way back is not wanted. There is one equation, F(x, y) = 0, and it ties y to x. For one x this was lesson 9.8. The solution y(x) exists near a point of the curve if $$F_{y}$$ ≠ 0 there, and

$$\frac{dy}{dx} = -\frac{F_x}{F_y}$$

Now you see it as a chain rule. On the curve F stays 0, so $$F_{x}$$ + $$F_{y}$$ · y′ = 0. The road from x straight to F and the road over y must cancel.

With more letters nothing changes. If F(x, y, z) = 0 ties z to x and y, hold y and let x move:

$$\frac{\partial z}{\partial x} = -\frac{F_x}{F_z}, \qquad \frac{\partial z}{\partial y} = -\frac{F_y}{F_z}$$

*Divide by the rate of the letter that must answer.* If this rate is 0, the letter cannot answer: turning it changes nothing in F.

### Step 5: Several equations, several unknowns

Back to the shower with the modern heater. Somebody in the kitchen opens the hot tap, and the heater delivers less than 60 degrees. Call its temperature H. You want to keep 38 degrees and 10 litres. How must h and c answer?

Write the wishes as equations that must stay true:

$$\begin{aligned} G_1 &= Hh + 10c - 380 = 0 \\[2pt] G_2 &= h + c - 10 = 0 \end{aligned}$$

The letters are of two kinds. H is given from outside. The unknown letters h and c have to answer. So sort the rates into two tables, one for each kind. For the unknown letters, and for H, at H = 60:

$$\begin{aligned} A &= \begin{pmatrix} H & 10 \\ 1 & 1 \end{pmatrix} = \begin{pmatrix} 60 & 10 \\ 1 & 1 \end{pmatrix} \\[4pt] B &= \begin{pmatrix} h \\ 0 \end{pmatrix} = \begin{pmatrix} 5.6 \\ 0 \end{pmatrix} \end{aligned}$$

Both equations stay true, so A · (dh, dc) + B · dH = 0, and

$$\begin{pmatrix} dh \\ dc \end{pmatrix} = -A^{-1}B\,dH = \begin{pmatrix} -0.112 \\ 0.112 \end{pmatrix} dH$$

For each degree that the heater loses, 0.112 litres more hot and 0.112 less cold. If it loses 10 degrees, that makes h = 6.7. The exact answer is 7.0. (For 10 degrees the first order is a bit coarse.)

**The implicit function theorem.** Let there be n equations in n unknown letters and any number of given ones, with continuous partial derivatives, and one point at which all the equations hold. If there the n by n table A of the rates by the *unknown* letters has a determinant that is not 0, then near the point the equations define the unknown letters as functions of the given ones, and their Jacobian is

$$-A^{-1}B$$

It is −$$F_{x}$$/$$F_{y}$$ once more, with tables in place of numbers. *Count first: as many equations as unknown letters. Then look at the determinant.*

What the theorem does not know: that a tap cannot be turned below 0. When the heater falls to 38 degrees, c has arrived at 0, and there the story ends, although the determinant is still 28.

### Step 6: Circles in the map

In the last but one lesson we left a question open. What if a quantity depends on itself, over a circle?

Two people telephone in the same office. Each speaks louder when the other gets louder. For each decibel more from B, A adds 0.5. For each decibel more from A, B adds 0.4. Now a printer starts next to A, and A speaks 3 decibels louder because of it. Where does it end?

{% include figure.html name="mk-loop" caption="A map with a circle. The printer makes A louder, A makes B louder, and B makes A louder again." %}

*By walking around the circle.* The 3 decibels go to B as 1.2 and come back to A as 0.6. This goes around again and brings 0.12, and so on. Each round has the factor 0.4 · 0.5 = 0.2. The geometric series gives 3/(1 − 0.2) = 3.75 decibels for A and 0.4 · 3.75 = 1.5 for B.

*By the theorem.* Let G hold the rates inside the circle. Then d**y** = G d**y** + **b**, so (I − G) d**y** = **b**:

$$\begin{pmatrix} 1 & -0.5 \\ -0.4 & 1 \end{pmatrix}\begin{pmatrix} da \\ db \end{pmatrix} = \begin{pmatrix} 3 \\ 0 \end{pmatrix}$$

This has the same solution, 3.75 and 1.5. *As long as the walk settles, the two ways are one.* In lesson 12.12 you saw I + G + G² + … = (I − G)⁻¹, if all eigenvalues of G are smaller than 1 in size. The power Gᵏ collects all roads that go k steps inside the circle.

The determinant is 1 − 0.5 · 0.4 = 0.8. If the two factors were 1 and 1, it would be 0, and there would be no new balance. Both would shout louder and louder.

*And here the determinant alone deceives.* Let the factors be 2 and 1. Now the determinant is 1 − 2 = −1, not 0, and the equation has the solution 3/(1 − 2) = −3. Would the printer make A quieter? Walk around: 3, then 6 more, then 12 more. It runs away. The −3 is a balance on paper that nobody ever reaches. So with a circle ask two questions: is the determinant different from 0, and does a round make the push *smaller*?

{% include viz.html type="function-plot" family="taps" %}

Start with the modern heater. The small square of tap positions becomes a small parallelogram of wishes. Then switch to the old heater, and look for a position in which the square does not collapse.

## Where the formula comes from

**The formula itself** needs only the chain rule. If the unknown letters **y** are differentiable functions of the given letters **x** and **G**(**x**, **y**(**x**)) = 0 always, differentiate: B + A · (Jacobian of **y**) = 0. Multiply by A⁻¹ from the left.

**That a way back exists** is the deeper part. Let f be the map, **p** the old setting, J its Jacobian there, and **w** the new wish. We look for a setting **x** with f(**x**) = **w**. Guess, look how far you are off, and correct with the *old* table:

$$\mathbf x_{\text{new}} = \mathbf x + J^{-1}\big(\mathbf w - f(\mathbf x)\big)$$

If this rule leaves a point where it is, then **w** − f(**x**) = 0, and the point is what we look for. What does the rule do with two different guesses? Its own Jacobian is I − J⁻¹J(**x**), where J(**x**) is the table at the guess. At **p** this is I − I = 0. The partial derivatives are continuous, so close to **p** all its entries are tiny. So there is a small disc around **p** in which one step brings any two guesses at least twice as close together.

Now two things follow. *There is at most one solution in the disc:* two solutions would both stay where they are, and also come closer to each other. *There is one, if the wish is close enough to the old result:* then the first correction is so small that all following ones, each at most half as long as the one before, never lead out of the disc. By lesson 8.9 such a sequence has a limit. The rule leaves the limit where it is, so it is the solution.

*And the way back is smooth.* Take two settings in the disc that differ by the arrow Δ**x**, with results that differ by Δ**w**. Use the rule on both with one and the same wish. Afterwards they differ by Δ**x** − J⁻¹Δ**w**, and this is at most half as long as Δ**x**. So Δ**x** itself is at most twice as long as J⁻¹Δ**w**: a small change of the wish needs only a small change of the setting. Now start at **p**. There Δ**w** = J Δ**x** plus something that is small compared with Δ**x**. Multiply by J⁻¹: Δ**x** = J⁻¹Δ**w** plus something that is small compared with Δ**w**. That is what "the way back has the Jacobian J⁻¹" means.

In Problem 13 you do this with the taps. It is also how many machines do it: they keep the old table and correct a few times.

**From inverse to implicit.** Take the map (**x**, **y**) → (**x**, **G**(**x**, **y**)). It has as many results as letters, and its determinant is det A. So it can be undone near the point. Ask for the results (**x**, 0), and the way back tells you **y**.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Write what must stay true as "something = 0". Sort the letters: which are given, which must answer? Count the equations. Let everything move a little, and set the change to 0: rates of the answering letters times their steps, plus rates of the given letters times theirs. Solve for the answering steps. If that fails, the answering letters have no grip on the equations.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: What a headwind costs

A person on a bicycle, 80 kilograms with everything, puts out the power P, in watts. It goes into the air, into the tyres and into the hill:

$$0.2\,(v + w)^2v + 800\,(s + 0.005)\,v - P = 0$$

Here v is the speed in metres per second, w the headwind, and s the slope of the road, 0.01 for one per cent. On a level road without wind, 240 watts give v = 10, because 200 + 40 = 240.

**Asked.** How does the speed change with 20 watts more? With one per cent of slope? With one metre per second of headwind?

**Plan.** The equation has the degree 3 in v, and solving it would be unpleasant. We need not. One equation, one answering letter v, three given ones. Find four rates, and divide each time by $$F_{v}$$.

**Work.** At w = 0, s = 0, v = 10:

- $$F_{v}$$ = 0.6v² + 800 · 0.005 = 64
- $$F_{P}$$ = −1
- $$F_{s}$$ = 800v = 8,000
- $$F_{w}$$ = 0.4v² = 40

So

$$\begin{aligned} \frac{\partial v}{\partial P} &= \frac{1}{64} = 0.0156 \\[4pt] \frac{\partial v}{\partial s} &= -\frac{8{,}000}{64} = -125 \\[4pt] \frac{\partial v}{\partial w} &= -\frac{40}{64} = -0.625 \end{aligned}$$

20 watts more bring 0.31 metres per second. One per cent of slope costs 1.25. Each metre per second of wind costs 0.63.

{% include figure.html name="mk-bike" caption="The speed at 240 watts against the slope of the road, in per cent. The curve is drawn point by point, by solving the equation each time. The straight line is what one row of rates tells you." %}

**Close.** Solve the equation with a computer: 10.30 with 260 watts, 8.77 on one per cent, 9.39 against the wind. ✓ Now look at a steep hill of 8 per cent. There v = 3.41 and $$F_{v}$$ = 75. The wind costs only 0.4 · 3.41² : 75 = 0.06 for each metre per second. *On the hill the wind hardly matters, and on the plain it is nearly everything.* The rates belong to a point.

### Example 2: Your move. Frost in the cherry trees

In a valley, people spend 3,600 euros a day on cherries, whatever the price is. So the quantity q, in kilograms, and the price p tie each other by qp = 3,600. The farmers pick more when the price is good: q = 400p in a normal year. After a frost a share r of the blossoms is lost, and q = 400p(1 − r). Do each part before you open it.

- (a) What are p and q in a normal year?
- (b) Write two equations G₁ = 0 and G₂ = 0. Which letters are given, and which must answer? Find A and B.
- (c) Find dp/dr and dq/dr.
- (d) A frost takes 10 per cent. What do the rates say about price and quantity? What is the exact answer?
- (e) What happens to the income of all farmers together? And of a farmer whose trees had no frost?

<details class="check" markdown="1">
<summary>Part (a): the normal year</summary>

400p² = 3,600, so p = 3 euros and q = 1,200 kilograms.

</details>

<details class="check" markdown="1">
<summary>Part (b): the two tables</summary>

G₁ = qp − 3,600 and G₂ = q − 400p(1 − r). Given is r. The answering letters are p and q, in this order for the columns:

$$A = \begin{pmatrix} q & p \\ -400(1 - r) & 1 \end{pmatrix} = \begin{pmatrix} 1{,}200 & 3 \\ -400 & 1 \end{pmatrix}$$

and B = (0, 400p) = (0, 1,200), as a column. The determinant is 1,200 + 1,200 = 2,400.

</details>

<details class="check" markdown="1">
<summary>Part (c): the rates</summary>

Solve 1,200 dp + 3 dq = 0 and −400 dp + dq = −1,200 dr. From the first dq = −400 dp. Put it into the second: −800 dp = −1,200 dr. So dp/dr = 1.5 euros and dq/dr = −600 kilograms.

</details>

<details class="check" markdown="1">
<summary>Part (d): ten per cent</summary>

The rates say p = 3.15 and q = 1,140. Exactly: 360p² = 3,600 gives p = √10 = 3.162 and q = 1,138.4.

A tenth of the blossoms is lost, but the quantity falls by 5 per cent only. The better price makes it worth while to pick the last cherries too.

</details>

<details class="check" markdown="1">
<summary>Part (e): who loses?</summary>

All together still get 3,600 euros. That was put in with the first equation, and a real market will not obey it exactly. A farmer without frost gets 5 per cent more for each kilogram, and picks 5 per cent more too. So the others have lost what this one has gained.

**Check.** For the whole valley the percentages must cancel: +5 for the price and −5 for the quantity. ✓

</details>

### Example 3: Off the usual path. The sewing machine that starts backwards

An old sewing machine is driven by the feet. A rod of 25 centimetres joins the pedal to a crank of 5 centimetres on the wheel. Let x be the distance from the axle of the wheel to the end of the rod at the pedal, and measure the angle θ of the crank from the direction towards the pedal. At θ = 0 the crank points straight at the pedal, and x = 5 + 25 = 30. For any other angle, by Pythagoras

$$(x - 5\cos\theta)^2 + 25\sin^2\theta - 625 = 0$$

**Asked.** The foot decides x. How does the wheel answer? What is dθ/dx when the crank points straight at the pedal, at θ = 0 and x = 30?

**The wrong turn.** "$$F_{x}$$ = 2(x − 5 cos θ) = 50. And $$F_{\theta}$$ = 10x sin θ, which is 0 for θ = 0. So dθ/dx = −50 : 0. My calculator says error. I take θ = 0.001 instead, and get −167. So one millimetre of pedal turns the wheel by 17 radians, almost three full turns."

**What went wrong.** Where $$F_{\theta}$$ = 0, the theorem gives no function θ(x), and no rate. A rate from a point close by says nothing about a whole millimetre, because the rate changes enormously on this millimetre.

**How to notice.** The rate depends wildly on which small number you take. With θ = 0.0001 it would be ten times as large. Whenever a result hangs on an arbitrary choice of yours, it is not a result.

**The right way.** Ask the letters the other way round. $$F_{x}$$ = 50 is not 0. So x is a function of θ, with the slope 0 at θ = 0, and one goes to second order. From the equation, x = 5 cos θ + √(625 − 25 sin²θ), and near θ = 0

$$x \approx 5 - \tfrac52\theta^2 + 25 - \tfrac12\theta^2 = 30 - 3\theta^2$$

Now go back. If the pedal has moved by one millimetre, x = 29.9, then 3θ² = 0.1 and θ = ±0.183 radians, or 10.5 degrees. *There are two answers.* The wheel can turn to either side.

{% include figure.html name="mk-crank" caption="Left: the crank points straight at the pedal. (The picture stands on its head. In the real machine the pedal is below the wheel.) Rod and crank are in one line, and pushing cannot turn the wheel. Right: the distance x against the angle. Below the greatest distance each x belongs to two angles." %}

**Close.** This is the dead centre that everybody knows who has used such a machine. In the dead centre the foot can push as hard as it likes, and the wheel stands still. A little beside it, the wheel starts, forwards or backwards. That is why one helps with the hand first. *The zero of $$F_{\theta}$$ was no accident of the calculation. It was the machine itself.*

## What people get wrong

- **Dividing by the wrong rate.** One writes −$$F_{y}$$/$$F_{x}$$ for dy/dx. *How to notice:* the rate below belongs to the letter that *answers*. For dy/dx that is y. A test with a straight line helps: 2x + y = 5 has the slope −2, and $$F_{x}$$/$$F_{y}$$ = 2/1.
- **Losing the minus sign.** *How to notice:* if F grows with both letters, then more of one must be paid with less of the other. The rate is negative.
- **"The determinant is 0, so there is no solution."** There may be one solution, several, or none. *How to notice:* the theorem says "if", not "only if". Go to second order and look.
- **"The determinant is not 0, so there is exactly one solution."** Only one *nearby*. *How to notice:* ask for another start, far away. The square of 3 and the square of −3 are both 9.
- **Too few equations.** Two letters should answer, and there is one equation. *How to notice:* count before you calculate. A square table A is needed.
- **Knobs that do the same.** Two knobs do not mean two freedoms. *How to notice:* measure what each knob does to all results. If one column is a multiple of the other, the second knob is decoration.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find dy/dx at the point.

- (a) x² + xy + y² = 7 at (1, 2)
- (b) x³ + y³ = 9 at (1, 2)
- (c) y$$e^y$$ = x at (0, 0)
- (d) Where on the curve of (a) does the theorem give no function y(x)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$F_{x}$$ = 2x + y = 4, $$F_{y}$$ = x + 2y = 5. The slope is −0.8.

(b) $$F_{x}$$ = 3, $$F_{y}$$ = 12. The slope is −0.25.

(c) F = y$$e^y$$ − x, $$F_{x}$$ = −1, $$F_{y}$$ = (1 + y)$$e^y$$ = 1. The slope is 1.

(d) Where x + 2y = 0. With x = −2y the equation becomes 4y² − 2y² + y² = 3y² = 7, so y = ±1.53 and x = ∓3.06. These are the outermost points of the ellipse to the left and to the right. There the curve is upright.

**Check.** (b): y = (9 − x³)^⅓ at x = 1.01 is 1.99747. The step is −0.00253, and −0.25 · 0.01 = −0.0025. ✓

**Answer:** (a) −0.8. (b) −0.25. (c) 1. (d) At (−3.06, 1.53) and (3.06, −1.53).

</details>

**2.** Find ∂z/∂x and ∂z/∂y at the point.

- (a) x² + y² + z² = 14 at (1, 2, 3)
- (b) xyz = 6 at (1, 2, 3)
- (c) z³ + xz − y = 10 at (1, 0, 2)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rates are 2x, 2y, 2z. So −x/z = −1/3 and −y/z = −2/3.

(b) The rates are yz = 6, xz = 3, xy = 2. So −3 and −1.5.

(c) The rates are z = 2, −1, and 3z² + x = 13. So −2/13 and +1/13.

**Check.** (b) directly: z = 6/(xy), ∂z/∂x = −6/(x²y) = −3. ✓

**Answer:** (a) −1/3, −2/3. (b) −3, −1.5. (c) −2/13, 1/13.

</details>

**3.** Two numbers x and y have the sum u = x + y and the product v = xy.

- (a) Find the Jacobian and its determinant. What is the inverse at (3, 2)?
- (b) The sum grows by 0.1 and the product stays. How do the two numbers change?
- (c) Where is the determinant 0? What do you know about the quadratic equation t² − ut + v = 0 there?
- (d) Sum 5 and product 6 come from (3, 2). From where else? Why does this not contradict the theorem?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Rows (1, 1) and (y, x). The determinant is x − y. At (3, 2) it is 1, and the inverse has the rows (3, −1) and (−2, 1).

(b) dx = 0.3 and dy = −0.2.

(c) For x = y. The two numbers are the solutions of the quadratic equation. There it has a double solution.

(d) From (2, 3). The theorem promises one setting *near* (3, 2), and (2, 3) is far away, on the other side of the line x = y.

**Check.** (b): 3.3 + 1.8 = 5.1 ✓, and 3.3 · 1.8 = 5.94, nearly 6. ✓

**Answer:** (a) Determinant x − y; (3, −1), (−2, 1). (b) +0.3 and −0.2. (c) For x = y, a double solution. (d) From (2, 3), which is not near.

</details>

**4.** Two equations, three letters: x² + y² + z² = 14 and x + y + z = 6. The point (1, 2, 3) satisfies both.

- (a) What kind of thing is the set of all solutions near this point?
- (b) Let x be given, and let y and z answer. Find dy/dx and dz/dx.
- (c) Test with x = 1.01.
- (d) At which solutions can y and z not answer?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A curve. Three letters, two equations: one freedom is left. (A sphere and a plane meet in a circle.)

(b) 2x + 2y y′ + 2z z′ = 0 gives 1 + 2y′ + 3z′ = 0. And 1 + y′ + z′ = 0. So y′ = −1 − z′, and 1 − 2 − 2z′ + 3z′ = 0. This gives z′ = 1 and y′ = −2.

(c) y = 1.98 and z = 3.01: the sum is 6, and the squares give 1.0201 + 3.9204 + 9.0601 = 14.0006. ✓

(d) The determinant of the rates by y and z is 2y − 2z. So for y = z.

**Check.** Exchange of roles: at (1, 2, 3) one could just as well let x and y answer to z. Then dx/dz = 1. ✓

**Answer:** (a) A curve, a circle. (b) −2 and 1. (c) 14.0006. (d) Where y = z.

</details>

**5.** True or false?

- (a) If $$F_{y}$$ = 0 at a point of the curve, then no function y(x) runs through this point.
- (b) If det J is not 0 at any point, then different settings give different results.
- (c) If F(x, y) = 0 can be solved for y near a point, then it can be solved for x as well.
- (d) If det J = 0.001, the way back is dangerous.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. y³ = x at (0, 0): $$F_{y}$$ = 0, and y = ∛x is a function. Its slope is infinite.

(b) False. Leave the origin out of the plane, and take z → z². The determinant is never 0, and z and −z give the same.

(c) False. Take F = y − 5. Then y = 5, and x can be anything.

(d) That depends on the units. In millimetres instead of metres the same map has another determinant. Compare it with the product of the lengths of the columns, as in lesson 12.8.

**Check.** (b) with numbers: 1 + i and −1 − i both give 2i. ✓

**Answer:** (a) False. (b) False. (c) False. (d) Not decided by the number alone.

</details>

### In the wild

**6.** On the 21st of June the sun stands 23.4° north of the equator. At the latitude φ it rises H degrees before noon, with

$$\cos H + \tan\varphi\,\tan 23.4° = 0$$

and the sky turns 15 degrees in an hour. (Leave aside the bending of the light in the air.)

- (a) How long is the day at 50° north?
- (b) Show that dH/dφ = tan 23.4° : (cos²φ · sin H). By how many minutes is the day longer for each degree further north, at 50° and at 60°?
- (c) A family drives 300 kilometres north from 50°, for the holidays. One degree is 111 kilometres. How much more light do they get?
- (d) Where does the theorem stop working? What happens there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) tan 50° · tan 23.4° = 1.1918 · 0.4327 = 0.5157. So cos H = −0.5157, H = 121.0°, and the day has 2H/15 = 16.1 hours.

(b) $$F_{H}$$ = −sin H and $$F_{\varphi}$$ = tan 23.4°/cos²φ. So dH/dφ = −$$F_{\varphi}$$/$$F_{H}$$, which is the formula. (These rules need radians. But both angles are measured in the same unit, so the factor cancels, and the rate is also right in degrees per degree.) At 50°: 0.4327 : (0.4132 · 0.8568) = 1.222. Twice that, divided by 15, is 0.163 hours: 9.8 minutes for each degree. At 60°: H = 138.5°, and 0.4327 : (0.25 · 0.662) = 2.61, so 20.9 minutes.

(c) 2.7 degrees, about 26 minutes. A bit more in truth, since the rate grows on the way.

(d) Where sin H = 0. Then H = 180°, and tan φ · tan 23.4° = 1, at φ = 66.6°. The sun does not set any more. H cannot answer beyond this latitude.

**Check.** On both sides of 50°, with the formula of (a): at 49.5° the day has 16.06 hours, at 50.5° 16.22. The difference is 0.16 hours. ✓

**Answer:** (a) 16.1 hours. (b) 9.8 and 20.9 minutes. (c) About 26 minutes. (d) At 66.6° north, the polar circle.

</details>

**7.** A cow gets h kilograms of hay and k kilograms of grain a day, and gives M = 5√h + 6√k litres of milk. (A rough model.) Today h = 16 and k = 4.

- (a) How much milk is that?
- (b) The farmer wants to save grain and keep the milk. How many kilograms of hay replace one kilogram of grain, by the rates?
- (c) Hay costs 0.15 euros a kilogram and grain 0.40. Is the exchange worth it?
- (d) The farmer goes from 4 to 3 kilograms of grain. How much hay is really needed? What is the exchange rate now, and should the farmer go on?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 20 + 12 = 32 litres.

(b) $$M_{h}$$ = 2.5/√h = 0.625 and $$M_{k}$$ = 3/√k = 1.5. On the line M = 32 we have dh/dk = −1.5 : 0.625 = −2.4. So 2.4 kilograms of hay for one of grain.

(c) 2.4 · 0.15 = 0.36 euros of hay against 0.40 of grain. Just about.

(d) 5√h = 32 − 6√3 = 21.61, so h = 18.68. That is 2.68 kilograms more, not 2.4. At the new point $$M_{k}$$ : $$M_{h}$$ = 1.732 : 0.578 = 2.99. The next kilogram would need even more than 3 kilograms of hay, because this rate grows on the way too: exactly it is 3.44, for 0.52 euros. And look back: the first kilogram needed 2.68 · 0.15 = 0.40 euros of hay, just as much as it saved. The farmer should stop earlier. The best place is where the exchange rate equals the ratio of the prices, 0.40 : 0.15 = 2.67. (Keep this for lesson 13.8.)

**Check.** The new point: 5 · 4.322 + 6 · 1.732 = 21.61 + 10.39 = 32.0. ✓

**Answer:** (a) 32 litres. (b) 2.4 kg. (c) Yes, a little. (d) 2.68 kg; 2.99; stop where the rate is 2.67.

</details>

**8.** *Area and fence.* Somebody describes a rectangular field by its area A and the length P of its fence. You want the sides a and b back.

- (a) Find the Jacobian of (A, P) by (a, b), and its determinant. When is it 0?
- (b) The fence is 40 metres. What are the sides for the areas 96, 99 and 100 square metres?
- (c) The area is 100, but somebody measures 1 per cent too little. By how many per cent are the sides wrong? And what if they measure 1 per cent too much?
- (d) Which pairs (A, P) belong to no field at all? What has the border of these pairs to do with (a)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A = ab and P = 2a + 2b. Rows (b, a) and (2, 2), with the determinant 2(b − a). It is 0 for squares.

(b) a + b = 20. For 96: 12 and 8. For 99: 11 and 9. For 100: 10 and 10.

(c) From 99 to 100 the sides go from 11 and 9 to 10 and 10. So 1 per cent of area makes 10 per cent in the sides. Near the square the way back is extremely nervous. With 1 per cent too much, 101, there is no way back at all: no field with 40 metres of fence is so large.

(d) Those with A > P²/16. The square has the largest area for a given fence. On the border A = P²/16 lie exactly the squares, where the determinant is 0. The plane of the fields is *folded* there: the field (11, 9) and the field (9, 11) lie on top of each other.

{% include figure.html name="mk-field" caption="Sides a and b. The straight line: 40 metres of fence. The curves: areas of 84, 96 and 100. The two smaller ones cross the line, and the largest only touches it, at the square." %}

**Check.** Second order at the square: (10 + s)(10 − s) = 100 − s². An area of 99 needs s = 1. ✓

**Answer:** (a) 2(b − a), 0 for squares. (b) 12 and 8, 11 and 9, 10 and 10. (c) 10 per cent; with 101 there is no such field. (d) A > P²/16; the squares.

</details>

**9.** *How nervous is a zero?* The polynomial p(x) = x³ − 6x² + 11x − 6 has the zeros 1, 2 and 3. A computer has stored one of its numbers slightly wrong.

- (a) The last number is c instead of −6. Show that a zero x answers with dx/dc = −1/p′(x).
- (b) c = −6.01. Where are the zeros now, to first order?
- (c) Now the number 11 is a, and it becomes 11.01. Find dx/da and the new zeros.
- (d) x² − 2x + 1 has a double zero at 1. The last number becomes 0.9999. Where are the zeros? What does (a) say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) F(x, c) = x³ − 6x² + 11x + c. $$F_{x}$$ = p′(x) and $$F_{c}$$ = 1.

(b) p′ = 3x² − 12x + 11 is 2, −1 and 2 at the three zeros. With dc = −0.01: dx = +0.005, −0.01, +0.005. So 1.005, 1.990, 3.005.

(c) $$F_{a}$$ = x, so dx/da = −x/p′(x): −0.5, +2, −1.5. With da = 0.01: 0.995, 2.02, 2.985.

(d) (x − 1)² = 0.0001 gives 1.01 and 0.99. The number was wrong by a ten-thousandth, and the zeros are wrong by a hundredth. By (a) p′ = 0 at a double zero, and the rate does not exist.

**Check.** (b): p(1.005) with −6.01 is 1.01508 − 6.06015 + 11.055 − 6.01 = −0.00007. ✓ Nearly 0.

**Answer:** (a) $$F_{c}$$ = 1. (b) 1.005, 1.990, 3.005. (c) 0.995, 2.02, 2.985. (d) 0.99 and 1.01; the rate does not exist.

</details>

**10.** *Why nobody knows it exactly.* If the carbon dioxide in the air doubled and nothing else reacted, it would get about 1.2 degrees warmer. But warm air holds more water vapour, which warms again, snow and ice melt, and the ground gets darker. Say that for each degree of warming these answers together add k degrees.

- (a) Draw the circle. By how much does it get warmer in the end, for k = 0.6?
- (b) How much of it comes in the first round, and how much in the first three?
- (c) k is not known exactly. Say it is between 0.5 and 0.7. Between which limits does the warming lie? What do you notice about the two sides?
- (d) Give the rate by which the result answers to k. How large is it at 0.5, and how large at 0.7?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) D = 1.2 + kD, so D = 1.2/(1 − k) = 3.0 degrees.

(b) The direct 1.2 come first. The first round adds 0.72, the second 0.432, the third 0.259. After three rounds it is 2.61.

(c) 1.2/0.5 = 2.4 and 1.2/0.3 = 4.0. Downwards 0.6, upwards 1.0. An error in k that is equally large on both sides becomes unequal in the result. That is one reason why reports about the climate give a range with a long upper end.

(d) dD/dk = 1.2/(1 − k)²: 4.8 at 0.5, and 13.3 at 0.7. The stronger the circle, the more nervous it reacts.

**Check.** By the theorem: F = D − 1.2 − kD, $$F_{D}$$ = 1 − k, $$F_{k}$$ = −D. So dD/dk = D/(1 − k) = 3.0/0.4 = 7.5 at 0.6, and 1.2/0.16 = 7.5. ✓

**Answer:** (a) 3.0 degrees. (b) 0.72; 2.61 with the direct part. (c) 2.4 to 4.0, longer upwards. (d) 4.8 and 13.3.

</details>

### Stretch

**11.** In Example 2 of lesson 13.2 three partial derivatives of a gas had the product −1. Now prove it for *every* equation F(x, y, z) = 0.

- (a) Write ∂x/∂y (z held), ∂y/∂z (x held) and ∂z/∂x (y held) with the rates of F, and multiply.
- (b) Someone "cancels" and expects +1. Where is the mistake?
- (c) What comes out for four letters, F(x, y, z, w) = 0, if each one answers to the next in a circle and the others are held?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (−$$F_{y}$$/$$F_{x}$$) · (−$$F_{z}$$/$$F_{y}$$) · (−$$F_{x}$$/$$F_{z}$$) = −1. All rates cancel, and three minus signs remain. (None of the three rates may be 0 at the point. Otherwise one of the letters cannot answer, and one of the three derivatives does not exist.)

(b) The sign ∂x in the first factor is a step while z waits. The ∂x in the last factor is a step while y waits. They are different steps with the same name.

(c) Four minus signs: +1.

**Check.** For the plane x + y + z = 0 each of the three rates is −1, and (−1)³ = −1. ✓

**Answer:** (a) −1. (b) Different letters are held. (c) +1.

</details>

**12.** At the point (0, 0) of each of these curves, *both* $$F_{x}$$ and $$F_{y}$$ are 0. So the theorem says nothing at all. Find out what the curve does there.

- (a) y² = x²(x + 1)
- (b) y² = x³
- (c) x² + y² = 0
- (d) Which part of F decides between (a) and (c)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) y = ±x√(x + 1). Near 0 these are two smooth lines with the slopes +1 and −1. The curve crosses itself.

(b) y = ±x√x, only for x ≥ 0. Two branches come together with the slope 0 on both sides: a tip.

(c) Only the single point (0, 0).

(d) The second-order part. For (a) it is y² − x², a saddle, which is 0 along two lines. For (c) it is x² + y², a bowl, which is 0 only at the bottom. For (b) it is y² alone, a gutter. There the determinant of the Hessian is 0, and the third order has to decide.

{% include figure.html name="mk-odd" caption="A crossing, a tip and a single point. In all three both partial derivatives are 0 at the origin." %}

**Check.** (a) at x = 0.01: y = ±0.01005. The slope is nearly ±1. ✓

**Answer:** (a) A crossing with the slopes ±1. (b) A tip. (c) One point. (d) The Hessian.

</details>

**13.** *The proof, with taps.* The modern heater stands at h = 5.6 and c = 4.4. Your new wish is 40 degrees and 12 litres. Use the rule of the proof and keep the old inverse table with the rows (0.2, 0.56) and (−0.2, 0.44) all the time.

- (a) Do two corrections. What are T and F after each?
- (b) Find the exact answer, and list the errors of h. By which factor do they shrink?
- (c) Explain the factor. (Which is the Jacobian of the rule?)
- (d) What would Newton's method do differently, and what does it cost?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At the start T = 38 and F = 10, so the wish is off by (2, 2). The correction is (0.4 + 1.12, −0.4 + 0.88) = (1.52, 0.48). Now h = 7.12 and c = 4.88, F = 12 and T = (427.2 + 48.8)/12 = 39.667.

Off by (0.333, 0): the correction is (0.0667, −0.0667). Now h = 7.1867 and c = 4.8133, with F = 12 and T = 39.944.

(b) 60h + 10(12 − h) = 480 gives h = 7.2 and c = 4.8. The errors of h: 1.6, 0.08, 0.0133. The next one is 0.0022. After the first correction each error is a sixth of the one before.

(c) F is right now, so only T matters, along the direction (1, −1). A step of 1 in this direction changes T by 50/F = 50/12 = 4.17 degrees. The old table thinks it is 5. So a correction repairs 4.17 : 5 = 5/6 of the error, and 1/6 remains. That is I − J⁻¹J(**x**) in this direction.

(d) Newton calculates J again at each point. Then the error is about squared in each step. It costs a new table and a new inverse each time.

**Check.** 0.08 : 6 = 0.0133 ✓, and 0.0133 : 6 = 0.0022 ✓.

**Answer:** (a) (7.12, 4.88) with 39.667; (7.187, 4.813) with 39.944. (b) 7.2 and 4.8; a sixth. (c) 1 − (50/12)/5 = 1/6. (d) A new table at each step; faster, but dearer.

</details>

## In a paper

Jonathan Lorraine, Paul Vicol and David Duvenaud, "Optimizing Millions of Hyperparameters by Implicit Differentiation", Proceedings of Machine Learning Research 108 (AISTATS 2020), pages 1540 to 1552.

When a neural network is trained, a training loss $$L_{T}$$ is made small by changing the weights w. But some numbers must be chosen *before* the training. One of them says, for example, how strongly large weights are punished. Such a number is called a hyperparameter, λ. Different λ lead to different best weights w\*(λ). Whether the choice was good is judged by a second loss $$L_{V}$$, on examples that were not used in the training.

So the question is: how does $$L_{V}$$ answer to λ? The letter λ does not stand in $$L_{V}$$ at all. There is only one road, over the weights:

$$\frac{dL_V}{d\lambda} = \frac{\partial L_V}{\partial w}\cdot\frac{\partial w^*}{\partial\lambda}$$

And w\*(λ) has no formula. It is the result of a long training. But an *equation* is known: at the best weights the gradient of the training loss is 0. The authors write:

> **Theorem 1 (Cauchy, Implicit Function Theorem).** If for some (λ′, w′), $$\tfrac{\partial L_T}{\partial w}\big\vert_{\lambda',w'} = 0$$ and regularity conditions are satisfied, then surrounding (λ′, w′) there is a function w\*(λ) s.t. $$\tfrac{\partial L_T}{\partial w}\big\vert_{\lambda,w^*(\lambda)} = 0$$ and we have:

$$\frac{\partial w^*}{\partial\lambda} = -\left[\frac{\partial^2L_T}{\partial w\,\partial w}\right]^{-1} \times \frac{\partial^2L_T}{\partial w\,\partial\lambda}$$

This is −A⁻¹B. There is one equation for each weight, and one unknown letter for each weight. The table A of the rates of the gradient by the weights is the Hessian of the last lesson.

**Count along.** Take a single weight. The training pulls it to 4, the punishment pulls it to 0, and the best value for new examples would be 3:

$$\begin{aligned} L_T &= \tfrac12(w - 4)^2 + \tfrac12\lambda w^2 \\[4pt] L_V &= \tfrac12(w - 3)^2 \end{aligned}$$

The gradient of $$L_{T}$$ is w − 4 + λw. It is 0 for w\* = 4/(1 + λ), so here, for once, we can check everything. Take λ = 1. Then w\* = 2. The Hessian is 1 + λ = 2, and the mixed derivative is w = 2. So ∂w\*/∂λ = −2/2 = −1. The formula gives −4/(1 + λ)² = −1. ✓ And with ∂$$L_{V}$$/∂w = 2 − 3 = −1,

$$\frac{dL_V}{d\lambda} = (-1)\cdot(-1) = 1$$

More punishment makes the result worse. So λ must become smaller.

{% include figure.html name="mk-best" caption="The plane of λ and w. The thin lines are contour lines of the training loss. For each λ, training runs straight up or down to the thick curve. The dashed line is where new examples want the weight." %}

**The inverse.** With millions of weights nobody can invert A. The authors use the sum over circles from Step 6, with a small number α. Let D = I − αA. Then

$$A^{-1} \approx \alpha\,(I + D + D^2 + D^3 + \dots)$$

Each further term needs one more product of A with an arrow, and that was the paper of the last lesson. For A = 2 and α = ¼ the terms are ¼ · (1 + ½ + ¼ + …), which goes to ½. ✓

**Work it.** (a) Start again at λ = 0. Find $$w^*$$, $$\tfrac{dL_V}{d\lambda}$$ and $$L_V$$. Then take one step against the slope, λ = 0 + 0.1 · 4. What is $$L_{V}$$ now? (b) Which λ is best? (c) The authors write: "Scaling the Hessian by the learning rate α is key for convergence." Try the sum for A = 2 with α = 1. For which α does it converge? (d) A network has a million weights. How many numbers must be kept for A, and how many for the sum?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) w\* = 4. ∂w\*/∂λ = −4/1 = −4 and ∂$$L_{V}$$/∂w = 1, so the slope is −4. $$L_{V}$$ = 0.5. At λ = 0.4: w\* = 4/1.4 = 2.857 and $$L_{V}$$ = 0.0102.

(b) 4/(1 + λ) = 3 gives λ = 1/3.

(c) 1 − 1 · 2 = −1, and the sum is 1 − 1 + 1 − 1 + …, which does not settle. It converges if 1 − 2α lies between −1 and 1, so for 0 < α < 1. With tables this must hold for every eigenvalue of A.

(d) A million million for A. For the sum only a few lists of a million: the weights, the arrow, and the total so far.

</details>

**What came out.** Before, people had tried hyperparameters one after the other, and with more than a handful that is hopeless. Here every single weight of a network got its own punishment, more than 50 million of them, and the whole thing was, in the authors' words, "only a few times more costly in memory and compute than standard training". They also show the other side. With so many settings, and only 50 examples to judge by, the network got all of these 50 right, and did much worse on fresh ones. *Whoever tunes on a test has used it up.*

**Read closely.** This paper exists in two versions. In the first one, on the web in November 2019, the recipe for the sum has these lines:

> **v** −= α · grad(**f**, **w**, grad_outputs = **v**)
>
> **p** −= **v**

Try it with one number, A = 2, α = ¼ and **v** = 1. The recipe starts with **p** = **v** = 1. Then **v** is ½, ¼, ⅛, and **p** is ½, ¼, ⅛. It goes to 0, and it should go to ½. In the printed version of 2020 the line reads "**p** += **v**", and at the end α**p** is returned. Now **p** goes to 2, and ¼ · 2 = ½. ✓ Two slips in one recipe of five lines, and a test with one number finds both.

One slip has stayed in both versions. Theorem 2 demands that $$I + \tfrac{\partial^2L_T}{\partial w\,\partial w}$$ makes arrows shorter. In our case that is 1 + 2 = 3. At the bottom of a bowl it can never be true. It must be I *minus* the Hessian, as in the sum itself.

And one condition is easy to miss. The theorem starts from a point where the gradient *is* 0. Real training stops earlier. The authors say so: this is something "which we can only solve to a tolerance".

**Four things for a reader.**

- If a paper says "at the optimum", it has an equation in its hands: gradient = 0. Everything in this lesson applies.
- Test a recipe with a single number, for which you know the result.
- Look for the last version of a paper. And do not assume that it is free of slips.
- "Regularity conditions are satisfied" hides the determinant. Ask what happens if it is 0.

## In code

Optional. Nothing later depends on it.

The program takes a list of equations and sorts the letters into given and unknown. It measures both tables by small steps and solves for the answer.

```python
def rates(G, given, unknown, which, h=1e-6):
    """Rates of all equations by the given (0) or the unknown (1) letters."""
    letters = [list(given), list(unknown)]
    columns = []
    for i in range(len(letters[which])):
        up, low = [[list(part) for part in letters] for _ in range(2)]
        up[which][i] += h
        low[which][i] -= h
        columns.append([(p - q) / (2 * h) for p, q in zip(G(*up), G(*low))])
    return [list(row) for row in zip(*columns)]


def solve(A, b):
    """Elimination with the largest number of the column as pivot."""
    M = [row[:] + [v] for row, v in zip(A, b)]
    n = len(M)
    for k in range(n):
        best = max(range(k, n), key=lambda i: abs(M[i][k]))
        if abs(M[best][k]) < 1e-9:
            raise ValueError("the unknown letters have no grip here")
        M[k], M[best] = M[best], M[k]
        for i in range(n):
            if i != k:
                f = M[i][k] / M[k][k]
                M[i] = [x - f * y for x, y in zip(M[i], M[k])]
    return [M[i][n] / M[i][i] for i in range(n)]


def answer(G, given, unknown):
    """One list for each given letter: how all unknown letters answer to it."""
    A, B = (rates(G, given, unknown, which) for which in (1, 0))
    return [solve(A, [-row[j] for row in B]) for j in range(len(given))]


def shower(given, unknown):
    (heater,), (hot, cold) = given, unknown
    return [heater * hot + 10 * cold - 380, hot + cold - 10]


def bicycle(given, unknown):
    (power, slope, wind), (v,) = given, unknown
    return [0.2 * (v + wind) ** 2 * v + 800 * (slope + 0.005) * v - power]


def cherries(given, unknown):
    (frost,), (price, kilos) = given, unknown
    return [kilos * price - 3600, kilos - 400 * price * (1 - frost)]


def show(name, table):
    print(f"{name:9}", *[" ".join(f"{v:.4f}" for v in r) for r in table], sep="  ")


if __name__ == "__main__":
    show("shower", answer(shower, [60.0], [5.6, 4.4]))
    show("bicycle", answer(bicycle, [240.0, 0.0, 0.0], [10.0]))
    show("cherries", answer(cherries, [0.0], [3.0, 1200.0]))
```

It prints:

```text
shower     -0.1120 0.1120
bicycle    0.0156  -125.0000  -0.6250
cherries   1.5000 -600.0000
```

These are the shower of Step 5, the three rates of the cyclist and the frost of Example 2. No equation was solved for a letter.

**Your turn.** (a) The heater cools from 60 to 40 degrees, one degree at a time. Let the taps follow by the rates alone. Then repair the taps after each step with one step of Newton's method. Compare with the exact answer. (b) Run the two recipes of the paper.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def follow(repair):
    """The heater cools from 60 to 40 degrees; the taps follow step by step."""
    heater, taps = 60.0, [5.6, 4.4]
    for _ in range(20):
        (step,) = answer(shower, [heater], taps)
        heater -= 1.0
        taps = [t - s for t, s in zip(taps, step)]
        if repair:
            off = shower([heater], taps)
            A = rates(shower, [heater], taps, 1)
            taps = [t - s for t, s in zip(taps, solve(A, off))]
    return taps


print("rates only    : hot %.4f, cold %.4f" % tuple(follow(False)))
print("with a repair : hot %.4f, cold %.4f" % tuple(follow(True)))
print("exact         : hot %.4f, cold %.4f" % (280 / 30, 10 - 280 / 30))


def recipe(sign, v=1.0, H=2.0, alpha=0.25, rounds=30):
    p = v
    for _ in range(rounds):
        v -= alpha * H * v
        p += sign * v
    return p


print("first version :", round(recipe(-1), 6))
print("last version  :", round(0.25 * recipe(+1), 6), "and 1/H is", 1 / 2.0)
```

It prints:

```text
rates only    : hot 9.2129, cold 0.7871
with a repair : hot 9.3333, cold 0.6667
exact         : hot 9.3333, cold 0.6667
first version : 0.0
last version  : 0.5 and 1/H is 0.5
```

With rates alone the small errors add up. With one repair in each step they do not. This way of following a solution while something changes slowly is used for power grids, for bridges under a growing load, and for robots.

</details>
