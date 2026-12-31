---
title: "Maxima, Minima and Saddles"
description: "A surveyor stands in thick fog, high in the mountains. To the east the ground is level, and to the north it is level, too. It is no plain, and exactly here the road must cross. You learn to find all the flat places of a landscape from its formula, to tell a summit from a hollow and both from a pass, and to say when none of the usual tests may be trusted. With it you prove that a gutter is the best of all, see how two managers ruin each other with low prices, and roll a marble off a surface that rises in every straight direction. In the paper a network learns without bad valleys, and a sentence without a proof waits 27 years."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/multivariable-calculus/implicit-and-inverse-functions/
  - /math/linear-algebra/symmetric-matrices-and-quadratic-forms/
  - /math/differential-calculus/maxima-and-minima/
next:
  - /math/multivariable-calculus/constraints-and-lagrange-multipliers/
---

## The problem

Two villages lie in two valleys, both at 400 metres. Between them stand mountains of 2,000 metres. For a hundred years people have gone the long way around. Now a road is to go across, and it should stay as low as it can. In winter each hundred metres of height counts.

A surveyor goes up with an altimeter, and gets into thick fog. At one spot the altimeter shows 1,200 metres. A walk to the east: 1,200. To the west: 1,200. To the north and to the south: 1,200 everywhere.

"A plain at 1,200 metres," writes the surveyor into the book, "no use for the road. It must be somewhere else that one gets across."

But it was exactly this spot. The road goes over it today, and there is no lower one.

**How can one tell what kind of place it is, from numbers alone? Where must one look for the highest, the lowest and the cheapest place, when two or more things can be chosen at once? And what does the surveyor have to do in the fog, which was not done?**

## Building the idea

### Step 1: Where to look

Suppose you stand on a slope. The gradient is an arrow with some length. A small step along it leads higher, and a small step against it leads lower. So you stand neither on a summit nor in a hollow.

*A highest or lowest place inside a landscape can only be where the gradient is 0,* or where there is no gradient at all, as on the tip of a cone. Where the gradient is 0, the tangent plane is level. We call such a point a **flat place**. In papers it is called a **critical point** or a **stationary point**.

This gives as many equations as letters. For the mountains there is a formula. x goes to the east and y to the north, both in units of 5 kilometres, and h is in hundreds of metres:

$$h(x, y) = 12 + 4xy\,(x^2 + y^2 - 4)$$

The map shows x and y from −1.4 to 1.4. The two partial derivatives must be 0:

$$\begin{aligned} h_x &= 4y\,(3x^2 + y^2 - 4) = 0 \\[2pt] h_y &= 4x\,(x^2 + 3y^2 - 4) = 0 \end{aligned}$$

Each of them is a *product*, and a product is 0 when one of its factors is. So go through the cases, and lose none.

- **y = 0.** The second equation becomes 4x(x² − 4) = 0. So x = 0, or x = ±2. The last two lie outside our map.
- **y is not 0, but x = 0.** The first equation gives y² = 4, outside the map as well.
- **Neither is 0.** Then 3x² + y² = 4 and x² + 3y² = 4. Subtract: 2x² − 2y² = 0, so y = ±x. Then 4x² = 4 and x = ±1.

There are five flat places on the map:

| place | height |
| --- | --- |
| (1, 1) and (−1, −1) | 400 m |
| (1, −1) and (−1, 1) | 2,000 m |
| (0, 0) | 1,200 m |

The first two are the villages, the next two the summits. And (0, 0) is the spot in the fog.

{% include figure.html name="ms-road" caption="The map with lines of equal height, every 200 metres. V: the villages. S: the summits. The road goes from village to village, over the spot in the fog. The thick lines of 1,200 metres cross there." %}

### Step 2: What kind of place is it?

At a flat place the first-order part of the change is 0. So the second-order part decides, and from lesson 13.5 you know it: for a small step **d**,

$$f(\mathbf p + \mathbf d) \approx f(\mathbf p) + \tfrac12\,\mathbf d^{\mathsf T}H\,\mathbf d$$

The kind of the place is the kind of the form of H. In lesson 12.14 you sorted these forms by the signs of the eigenvalues.

- **All positive.** It goes up in every direction. The place is a **local minimum**, a hollow.
- **All negative.** It goes down in every direction. A **local maximum**, a summit.
- **Some positive, some negative.** Up in some directions, down in others. A **saddle point**, a pass.
- **One or more are 0, and the others all have the same sign.** The test is silent. The terms of higher order must decide.

At the spot in the fog, the second derivatives are $$h_{xx}$$ = 24xy = 0, $$h_{yy}$$ = 24xy = 0 and $$h_{xy}$$ = 12x² + 12y² − 16 = −16:

$$\begin{aligned} H &= \begin{pmatrix} 0 & -16 \\ -16 & 0 \end{pmatrix} \\[4pt] \tfrac12\,\mathbf d^{\mathsf T}H\,\mathbf d &= -16\,d_1d_2 \end{aligned}$$

There it is. To the east, d₂ = 0: nothing changes. To the north, d₁ = 0: nothing changes. But to the *northeast*, d₁ and d₂ are both positive, and it goes down. One kilometre to the northeast is a step of 0.141 in both letters, and the ground is lower by 16 · 0.02 = 0.32 hundred metres, so by 32 metres. One kilometre to the northwest it is 32 metres higher.

The surveyor had walked in the only two directions in which nothing happens. *Two walks along the axes measure $$h_{xx}$$ and $$h_{yy}$$. The whole truth about this place was in $$h_{xy}$$.*

### Step 3: The quick test for two letters

For two letters you need not calculate the eigenvalues. Their product is the determinant

$$D = f_{xx}f_{yy} - f_{xy}^2$$

- **D > 0:** both eigenvalues have the same sign. Then $$f_{xx}$$ and $$f_{yy}$$ have this sign, too. If $$f_{xx}$$ > 0, it is a hollow. If $$f_{xx}$$ < 0, it is a summit.
- **D < 0:** the signs are different. It is a saddle.
- **D = 0:** the test is silent.

Read D as a contest. On one side stand the bends along the two axes, on the other side the interplay of the two letters. If the interplay is stronger, it bends the surface down in a diagonal direction, whatever the axes say.

Look at x² + 3xy + y² at (0, 0). Along both axes it is a parabola that opens upwards. Someone who walks from west to east notes a lowest point here, and someone who walks from south to north does, too. But $$f_{xx}$$ = $$f_{yy}$$ = 2 and $$f_{xy}$$ = 3, so D = 4 − 9 < 0. On the line y = −x the height is −x². *Lowest in both directions, and still no hollow.*

For three and more letters there is no such short rule for D alone. Use the eigenvalues, or the pivots of lesson 12.14.

{% include viz.html type="function-plot" family="fog" %}

Choose a place, and turn the direction of the walk. On the left is the map, on the right what you would see on this walk. Try to find out what kind of place it is with as few walks as possible. Leave the plaster surface for later. It is the subject of Example 3.

### Step 4: A saddle is a pass

In lesson 9.8 you saw a ground with two hollows and a pass between them, and the water rose until two lakes became one. Now we can say what a pass is.

**It is the highest point of the lowest road.** In our mountains you can see it without any calculus. On both axes xy = 0, so the height is exactly 12 all along. A road from the northeastern village to the southwestern one must cross an axis somewhere. So no road can stay below 1,200 metres. And the road along the diagonal y = x has the height 12 + 8x²(x² − 2), which on our map is never above 12. So this is the best possible road, and its highest point is the spot in the fog. (In other mountains there can be a lower way round, by a third valley. Then the sentence holds only for the roads close by. Problem 10 has such a pass.)

*Along the road the pass is the highest point, and across the road it is the lowest.* It is a maximum and a minimum at once, each in its own direction. That is what the two signs mean.

**The line of equal height crosses itself there.** Close to the pass, the line of 1,200 metres is where −16d₁d₂ = 0. These are two straight lines. On a map you recognise a pass by this crossing, or by four families of lines that bend away from one point. Around a summit or a hollow the lines are closed rings.

{% include figure.html name="ms-flood" caption="The same mountains under water. Left: at 1,000 metres there are two lakes. Middle: at 1,200 metres they touch in the pass. Right: at 1,400 metres it is one water with two islands." %}

### Step 5: The highest and the lowest of all

A hollow is the lowest place in its neighbourhood. Is it the lowest of all? Lesson 9.11 had a list of candidates for one letter: level places, corners, edges. With two letters the edge is no longer two points. It is a whole line, and on it you have a problem with one letter.

*First: is there a lowest and a highest place at all?* If the region is **closed**, which means that its edge belongs to it, and does not stretch to infinity, and f is continuous, then yes. Otherwise look at what f does far out and near the missing edge.

*Then make the list.*

1. The flat places inside.
2. Places inside without a gradient, such as the tip of a cone.
3. The edge. Write each piece of it with one letter, and find its level places.
4. The corners.

*Compare the values.* The Hessian is not needed for this.

For our map: on the eastern edge x = 1.4, and h = 12 + 5.6y(y² − 2.04). This is level where 3y² = 2.04, so at y = ±0.825, with the heights 5.7 and 18.3. The corners have 11.4 and 12.6. The three other edges give the same values. So the villages are the lowest places of the whole map, and the summits are the highest.

One thing from lesson 9.11 is lost. The **rule of one** said: if there is only one level place, and it is a local maximum, then it is the highest of all. *With two letters this is false.* Problem 11 has a landscape with a single flat place, a summit, and far away the ground is higher.

### Step 6: How exactly must you hit it?

Near the best place the loss is $$\tfrac12\,\mathbf d^{\mathsf T}H\,\mathbf d$$. This has two consequences for everyday life.

*A small miss costs very little.* Half the miss costs a quarter. So an answer that is a little wrong is often good enough.

*But it matters in which direction you miss.* If one eigenvalue is 25 times the other, then in the gentle direction you may be off five times as far for the same loss. The set of all points with a loss below some limit is an ellipse, long in the gentle direction. When two settings can make up for each other, this ellipse is long and slanted. You can then turn one of them to where it is cheap, and let the other follow. Example 2 and Problem 8 live from this.

## Where the formula comes from

**A flat place is necessary.** Let the gradient at **p** be **g**, not 0. The slope in the direction of **g** is the length of **g**, and that is more than 0. So a small step along **g** leads higher, and the same step backwards leads lower. **p** is neither a maximum nor a minimum.

**The test.** Let ∇f(**p**) = 0 and let all eigenvalues of H be positive, the smallest one λ. Let r be the length of the step **d**. Then **d**ᵀH**d** ≥ λr² for all **d** (lesson 12.14). Now walk from **p** along a straight line. This is a function of one letter, and lesson 11.7 gives its value with an exact remainder:

$$f(\mathbf p + \mathbf d) = f(\mathbf p) + \tfrac12\,\mathbf d^{\mathsf T}H(\mathbf q)\,\mathbf d$$

where **q** is some point between **p** and **p** + **d**. The second derivatives are continuous. So there is a disc around **p** in which H(**q**) is so close to H that **d**ᵀH(**q**)**d** is still at least ½λr². In this disc, f is larger than f(**p**) everywhere except at **p** itself.

Look at the word *disc*. Its radius is good for all directions at once, because one single λ > 0 stands below all of them. If λ = 0, this argument breaks down, and Example 3 shows that something really can happen then.

For negative eigenvalues use −f. If H has a positive and a negative eigenvalue, walk along the two eigenvectors: up on one line, down on the other.

**The test with D.** Let a = $$f_{xx}$$, b = $$f_{xy}$$, c = $$f_{yy}$$, and complete the square, for a ≠ 0:

$$\begin{aligned} & au^2 + 2buv + cv^2 \\[4pt] & \qquad = a\left(u + \tfrac{b}{a}v\right)^2 + \frac{ac - b^2}{a}\,v^2 \end{aligned}$$

If D = ac − b² > 0, both squares have the sign of a. If D < 0, they have different signs. And if a = 0, as for the surveyor, then D = −b². For b ≠ 0 the form is v(2bu + cv). Hold a small v fixed: with u far to one side it is positive, and far to the other side negative. A saddle again.

**Units do not matter for the signs.** If you measure y in centimetres and no longer in metres, $$f_{yy}$$ is divided by 100² and $$f_{xy}$$ by 100. So D is divided by 100². Its size changes, and its sign does not. This is good to know when one letter is a length and the other an angle.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Set all partial derivatives to 0 and go through all cases. At each flat place ask: is there a direction that goes up, and is there one that goes down? The form ½**d**ᵀH**d** answers it. For two letters: own bends times each other, against the interplay squared. Then look at the edge and far out, and compare values.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The gutter, now with proof

In lesson 9.12 a gutter was bent from a strip of sheet 30 centimetres wide. Two walls of the length x stand at the angle θ, and the floor between them is 30 − 2x wide. We found x = 10 and 60 degrees: with thirds, no other angle was better, and with 60 degrees, no other length. Then the lesson said that this proves nothing about changing both at once.

**Asked.** Is it the best of all such gutters?

**Plan.** Write the area with both letters. Find all flat places inside the region, test them, and then walk along the edge.

**Work.** The height is x sin θ, and the mean width 30 − 2x + x cos θ:

$$A(x, \theta) = (30 - 2x + x\cos\theta)\,x\sin\theta$$

with x from 0 to 15 and θ from 0 to 180 degrees. Write c for cos θ. The partial derivatives are

$$\begin{aligned} A_x &= \sin\theta\,(30 - 4x + 2xc) \\[2pt] A_\theta &= x\,\big((30 - 2x)\,c + x\,(2c^2 - 1)\big) \end{aligned}$$

Inside the region, sin θ and x are not 0. So both brackets must be 0. The first says 30 = 4x − 2xc. Put this into the second and divide by x:

$$(4 - 2c)\,c - 2c + 2c^2 - 1 = 0$$

The squares cancel, and 2c = 1 remains. So c = ½, θ = 60 degrees, and 30 = 4x − x, x = 10. *There is one single flat place inside.*

The second derivatives there are

$$\begin{aligned} A_{xx} &= \sin\theta\,(-4 + 2c) = -2.598 \\[2pt] A_{\theta\theta} &= -259.8 \\[2pt] A_{x\theta} &= -2x\sin^2\theta = -15 \end{aligned}$$

D = 2.598 · 259.8 − 225 = 675 − 225 = 450 > 0, and $$A_{xx}$$ < 0. It is a local maximum, with 129.9 square centimetres.

Now the edge, since the rule of one is gone. For x = 0, for θ = 0 and for θ = 180° the area is 0. For x = 15 there is no floor, and the cross-section is a triangle with 225 sin θ cos θ = 112.5 sin 2θ, at most 112.5. The region is closed, so there is a highest value, and the list has only one better candidate: 129.9.

**Close.** Yes. Among all gutters with two equal straight walls, thirds at 60 degrees are the best. The interplay $$A_{x\theta}$$ = −15 was not 0. If you bend the walls a little too steep, the best x changes, too. But the interplay was too weak to make a pass of the summit: 225 against 675.

### Example 2: Your move. Two managers and one swimming pool

A small indoor pool sells tickets for the morning at the price a and for the evening at the price b, in euros. Many guests simply take the cheaper time. The count says: in the morning 104 − 10a + 4b guests come, in the evening 160 − 10b + 4a. Do each part before you open it.

- (a) Write the takings R(a, b) of a day. Find the flat place.
- (b) What kind of place is it? Is it the best of all? What are the takings?
- (c) The prices are 8 and 9 euros today. How much is lost?
- (d) Now the pool gives the morning to one manager and the evening to another. Each sets the price of their half so that the takings of this half are as large as possible, and reacts to the other. Where does this end?
- (e) Compare. Why does each manager make a price that is too low?

<details class="check" markdown="1">
<summary>Part (a): the flat place</summary>

$$R = 104a + 160b - 10a^2 - 10b^2 + 8ab$$

$$R_{a}$$ = 104 − 20a + 8b = 0 and $$R_{b}$$ = 160 − 20b + 8a = 0. From the first, b = 2.5a − 13. Put it in: 160 − 50a + 260 + 8a = 0, so a = 10 and b = 12.

</details>

<details class="check" markdown="1">
<summary>Part (b): the kind of place</summary>

H has −20 and −20 on the diagonal and 8 beside it. D = 400 − 64 = 336 > 0, and −20 < 0: a maximum. R is a polynomial of degree 2, so the second order is exact, not only near the place. The form of H is negative in every direction, however far you go. So it is the highest of all.

R(10, 12) = 10 · 52 + 12 · 80 = 520 + 960 = 1,480 euros.

</details>

<details class="check" markdown="1">
<summary>Part (c): today's prices</summary>

8 · 60 + 9 · 102 = 480 + 918 = 1,398 euros. By the form: **d** = (−2, −3), and ½(−20 · 4 − 20 · 9 + 2 · 8 · 6) = ½ · (−164) = −82. ✓ They lose 82 euros a day.

</details>

<details class="check" markdown="1">
<summary>Part (d): each for itself</summary>

The morning manager looks at a(104 − 10a + 4b) and holds b: 104 − 20a + 4b = 0. The evening manager: 160 − 20b + 4a = 0. Both must hold. From the first, b = 5a − 26. Then 160 − 100a + 520 + 4a = 0, so a = 680/96 = 7.08 and b = 9.42.

The takings are 502 and 887 euros, together 1,388.

</details>

<details class="check" markdown="1">
<summary>Part (e): why too low?</summary>

Together 1,480, each for itself 1,388. If the morning manager raises the price by one euro, 4 guests go to the evening and pay there. This gain of 4b is missing in the manager's equation, because it lands in the other till. So each one sees only the loss and stays too low.

It is the same with two shops of one owner, with two fishing boats on one lake, and with two teams that each make "their" number good. *The flat place of each part is not the flat place of the whole.*

{% include figure.html name="ms-pool" caption="Lines of equal takings over the two prices. The two straight lines show the best answer of each manager to the price of the other. They cross at a point that is too low for both." %}

**Check.** At the point of the two managers $$R_{a}$$ = 104 − 141.67 + 75.33 = 37.66 > 0. The takings of the whole pool would still rise with a. ✓

</details>

### Example 3: Off the usual path. The marble on the plaster

A physics class has cast a surface in plaster. Around the middle its height is, in decimetres,

$$h(x, y) = (y - x^2)(y - 3x^2)$$

**Asked.** Is the middle (0, 0) a lowest point? Will a marble stay there?

**The wrong turn.** "Multiply out: y² − 4x²y + 3x⁴. The gradient at 0 is 0. H has the entries 0, 0 and 2, so D = 0, and the test is silent. So I check every direction myself. On the line y = mx the height is m²x² − 4mx³ + 3x⁴. For m ≠ 0 the second derivative at 0 is 2m² > 0, so it goes up on both sides. For m = 0 it is 3x⁴, up again. And for x = 0 it is y², up. *It rises in each straight direction.* So the middle is a lowest point, and the marble stays."

**What went wrong.** After the smallest push the marble rolls away. On the curve y = 2x² the height is x² · (−x²) = −x⁴. This is below 0 everywhere except in the middle. A marble does not have to roll on a straight line.

How can this be, if every line goes up? On the line y = mx the height is x²(m − x)(m − 3x). As long as x is closer to 0 than m/3, this is positive. Beyond that, on one side, it goes below 0. For m = 0.3 the climb ends at x = 0.063 already, and at x = 0.1, after one centimetre, you are back at the height of the middle. The flatter the line, the shorter the climb. *Each direction has its own distance on which it goes up, and there is no distance that is good for all of them.*

**How to notice.** "In each direction there is a neighbourhood" and "there is a neighbourhood for all directions" are different sentences. It is the difference between two orders of "for each" and "there is", from lesson 2.4. As soon as you have checked cases one at a time, ask whether the promise holds for all with the *same* number.

**The right way.** When D = 0, look at the function itself. Where is it negative? h is a product, so it is negative where exactly one factor is: between the parabolas y = x² and y = 3x². This narrow strip reaches into the middle from both sides. So there are lower points in every disc, however small. The middle is a kind of saddle.

{% include figure.html name="ms-plaster" caption="The plaster surface from above. In the shaded strip between the two parabolas it is lower than the middle. Every straight line through the middle starts outside of the strip. The dashed curve runs inside it." %}

**Close.** If H has only positive eigenvalues, this cannot happen: then one disc is good for all directions, as the proof has shown. If one eigenvalue is 0, then straight walks are not enough, not even all of them.

## What people get wrong

- **Checking only the axes.** $$f_{xx}$$ > 0 and $$f_{yy}$$ > 0 do not make a hollow. The interplay $$f_{xy}$$ can bend the surface down on a diagonal. *How to notice:* you have used two numbers of the Hessian, and it has three.
- **Taking a flat place for the answer.** Gradient descent stops at a saddle, too, and a solver returns whatever satisfies the equations. *How to notice:* nobody has said which signs the eigenvalues have. Make a small step in a few directions and compare the values.
- **Dividing by a letter that can be 0.** From 4y(3x² + y² − 4) = 0 somebody divides by y and loses the pass. *How to notice:* before you divide, ask what happens if this letter is 0. Write each equation as a product, and go through all cases.
- **Forgetting the edge.** On a region with an edge, the best place is often on it, where the gradient is not 0. *How to notice:* the flat places give values, but you have not looked at a single point of the edge. And with prices or doses, an "edge" can be as simple as "not below 0".
- **D = 0 read as "neither".** The test is silent then. x⁴ + y⁴ has a hollow at 0, x⁴ − y⁴ a saddle, and for both D = 0. *How to notice:* you conclude something from a 0. Go back to the function itself.
- **"Only one flat place, so it is the best of all."** This is right for one letter and wrong for two. *How to notice:* the region has no end or no edge, and nobody has looked far out.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find all flat places, say what kind they are, and give the height.

- (a) x² + xy + y² − 3x
- (b) x³ + y³ − 3xy
- (c) x · $$e^{-(x^2 + y^2)/2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2x + y − 3 = 0 and x + 2y = 0. So x = −2y, −3y = 3, y = −1, x = 2. H has 2, 2 and 1, D = 4 − 1 = 3 > 0. A hollow with the height 4 − 2 + 1 − 6 = −3.

(b) 3x² − 3y = 0 and 3y² − 3x = 0. So y = x² and x = y² = x⁴. This gives x = 0 or x = 1. H has 6x, 6y and −3, so D = 36xy − 9. At (0, 0): D = −9, a saddle with the height 0. At (1, 1): D = 27 and 6 > 0, a hollow with the height −1.

(c) $$f_{x}$$ = (1 − x²)E and $$f_{y}$$ = −xyE, where E is the part with e. E is never 0. So x = ±1, and then y = 0. At (1, 0): $$f_{xx}$$ = −2$$e^{-1/2}$$, $$f_{yy}$$ = −$$e^{-1/2}$$, $$f_{xy}$$ = 0. A summit with the height $$e^{-1/2}$$ = 0.607. At (−1, 0) all signs are reversed: a hollow with −0.607.

**Check.** (b) at (1.1, 1): 1.331 + 1 − 3.3 = −0.969, above −1. ✓

**Answer:** (a) (2, −1), hollow, −3. (b) (0, 0), saddle, 0; (1, 1), hollow, −1. (c) (1, 0), summit, 0.607; (−1, 0), hollow, −0.607.

</details>

**2.** At five flat places somebody has measured $$f_{xx}$$, $$f_{xy}$$ and $$f_{yy}$$, in this order:

- A: 4, 2, 3
- B: 1, 3, 4
- C: −2, 1, −1
- D: 1, 2, 4
- E: 0, 5, 0

Name the kind of each place. Which of them would look like a hollow to somebody who walks only west to east and south to north?

<details class="check" markdown="1">
<summary>Solution</summary>

A: D = 12 − 4 = 8 and 4 > 0, a hollow. B: 4 − 9 = −5, a saddle. C: 2 − 1 = 1 and −2 < 0, a summit. D: 4 − 4 = 0, the test is silent. E: −25, a saddle.

On the two walks A, B and D look like hollows. Only for A is it proved.

**Check.** B in the direction (3, −1): ½(9 · 1 − 2 · 3 · 3 + 4) = −2.5, downhill. ✓

**Answer:** A hollow, B saddle, C summit, D silent, E saddle. A, B and D.

</details>

**3.** Read the map. The lines are lines of equal height. What kind of place is each of the marked points, and in which two directions does the ground go up from the pass?

{% include figure.html name="ms-map" caption="A map with six marked points. Lines with a thicker stroke are higher." %}

<details class="check" markdown="1">
<summary>Solution</summary>

A and B: closed rings around them, and the lines get thicker towards the middle. Two summits. C: closed rings, thinner towards the middle. A hollow. D: four families of lines bend away from it. A pass. E and F: a line runs straight through. They are ordinary places on a slope, not flat.

From D it goes up towards A and towards B, and down across, to the north and to the south.

**Check.** Between two neighbouring summits, the way from one to the other must have a lowest point. ✓

**Answer:** A, B summits; C hollow; D pass; E, F slope. Up to the west and to the east.

</details>

**4.** A round metal plate has the radius 1. Its temperature, in tens of degrees above the room, is T = x² + 2y² − x. The rim belongs to the plate. Find the coldest and the hottest places.

<details class="check" markdown="1">
<summary>Solution</summary>

*Inside:* 2x − 1 = 0 and 4y = 0, so (½, 0). T = ¼ − ½ = −¼.

*On the rim:* y² = 1 − x², so T = x² + 2 − 2x² − x = 2 − x − x², for x from −1 to 1. Level at x = −½: T = 2 + ½ − ¼ = 2.25. At the ends: T(1) = 0 and T(−1) = 2.

So the coldest place is (½, 0), and the hottest are (−½, ±0.866).

**Check.** H has 2 and 4 on the diagonal, everywhere. So there can be no summit inside, and the highest value had to be on the rim. ✓

**Answer:** Coldest (½, 0) with −¼, hottest (−½, ±0.866) with 2.25.

</details>

**5.** True or false? Give a reason or a counterexample. All functions have continuous second derivatives.

- (a) If at a flat place $$f_{xx}$$ and $$f_{yy}$$ have different signs, it is a saddle.
- (b) If a function has its largest value on a closed disc at a point, then the gradient is 0 there.
- (c) If D = 0 at a flat place, then it is neither a maximum nor a minimum.
- (d) If f has two summits on the whole plane, then there is a pass or a hollow somewhere.
- (e) A linear function ax + by + c, not constant, has its largest value over a triangle at a corner.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. $$f_{xx}$$ $$f_{yy}$$ < 0, and $$f_{xy}^2$$ is subtracted, so D < 0. You also see it directly: up along one axis and down along the other.

(b) False. It can be on the edge. Take f = x on the unit disc, at (1, 0).

(c) False. x⁴ + y⁴ at (0, 0).

(d) False, and this is surprising. In one letter there is always a valley between two hills. In the plane, the pass can move away to infinity. An example is f = −(x² − 1)² − (x²y − x − 1)². It is never above 0, and it is 0 only where both brackets are 0: at (1, 2) and at (−1, 0). These are two summits. There is no other flat place. For $$f_{y}$$ = −2x²(x²y − x − 1) is 0 only if x = 0 or if the bracket is 0. For x = 0 you get $$f_{x}$$ = −2. If the bracket is 0, then $$f_{x}$$ = −4x(x² − 1), which leaves only x = ±1. (Problem 11 shows where the pass has gone.)

(e) True. The gradient is never 0, so not inside. On each side it is a linear function of one letter, so its largest value is at an end. *(If two corners have the same value, the whole side has it.)*

**Check.** (a) with −1, 0 and 1: D = −1. ✓

**Answer:** (a) True. (b) False. (c) False. (d) False. (e) True.

</details>

### In the wild

**6.** A box without a lid is to hold 32 litres and to need as little cardboard as possible. The floor is x by y decimetres, the height z.

- (a) Write the area with x and y only.
- (b) Find the flat place and its kind.
- (c) Why is it the smallest of all, although the region has no end?
- (d) Someone builds it 5 by 4 at the floor, with the right height. How many per cent of cardboard more is that? Compare with the second-order prediction.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) z = 32/(xy). The floor has xy, two walls have xz = 32/y each, and two have yz = 32/x. So S = xy + 64/x + 64/y.

(b) $$S_{x}$$ = y − 64/x² = 0 and $$S_{y}$$ = x − 64/y² = 0. So y = 64/x², and x = 64 · x⁴/64² = x⁴/64, x³ = 64, x = 4. Then y = 4 and z = 2. S = 16 + 16 + 16 = 48 square decimetres. $$S_{xx}$$ = 128/x³ = 2, $$S_{yy}$$ = 2, $$S_{xy}$$ = 1: D = 3 > 0, a hollow.

(c) If x or y goes to 0, one of the fractions grows without limit. If x grows and y is not tiny, xy grows. So outside of some large closed region S is above 48. Inside this region there is a lowest place, and it must be the flat one.

(d) S(5, 4) = 20 + 12.8 + 16 = 48.8, so 1.7 per cent more. Prediction: ½ · 2 · 1² = 1, that is 49. The base is wrong by a quarter in one side, and it hardly matters.

**Check.** Floor, front and back together, left and right together: 16 each. At the best place all three parts are equal. ✓

**Answer:** (a) xy + 64/x + 64/y. (b) 4 by 4, height 2, a hollow, 48 dm². (c) S grows beyond all limits towards every edge. (d) 1.7 per cent.

</details>

**7.** A gas cartridge for a camping stove is weighed after 1, 2 and 4 evenings. It still holds 200, 180 and 130 grams. A straight line mx + b is to fit as well as possible: the sum of the squares E(m, b) should be smallest.

- (a) Set the two partial derivatives to 0. Which equations do you get?
- (b) Solve them. When is the cartridge empty?
- (c) Show that D = 4(3 · 21 − 7²), and that it is a hollow.
- (d) Suppose it had been weighed three times on the same evening, x = 2, 2, 2. What is D? What does the landscape of E look like, and what does that say about the experiment?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) E = Σ(mx + b − y)². $$E_{m}$$ = 2Σx(mx + b − y) = 0 and $$E_{b}$$ = 2Σ(mx + b − y) = 0. With Σx = 7, Σx² = 21, Σy = 510 and Σxy = 200 + 360 + 520 = 1,080:

$$\begin{aligned} 21m + 7b &= 1{,}080 \\[2pt] 7m + 3b &= 510 \end{aligned}$$

These are the normal equations of lesson 12.13. There they came from a right angle, here from a flat place.

(b) Three times the first minus seven times the second: 14m = 3,240 − 3,570 = −330, m = −23.6. b = (510 + 165)/3 = 225. Empty after 225 : 23.57 = 9.5 evenings, if it goes on like this.

(c) $$E_{mm}$$ = 2 · 21, $$E_{bb}$$ = 2 · 3, $$E_{mb}$$ = 2 · 7. D = 42 · 6 − 14² = 252 − 196 = 56 = 4(63 − 49). And $$E_{mm}$$ > 0.

(d) Σx = 6 and Σx² = 12: D = 4(36 − 36) = 0. E depends only on 2m + b. It is a gutter: a whole line of best places. Each line through the right height at x = 2 fits equally well. *Measurements at a single x say nothing about the slope*, and D = 0 is how the formula says it.

**Check.** The line gives 201.4, 177.9 and 130.7. The errors +1.4, −2.1 and +0.7 have the sum 0. ✓

**Answer:** (a) 21m + 7b = 1,080 and 7m + 3b = 510. (b) −23.6 and 225; after 9.5 evenings. (c) D = 56 > 0, $$E_{mm}$$ > 0. (d) D = 0, a gutter.

</details>

**8.** *The chair that must hold.* A workshop glues thin sheets of wood into bent chair backs. The strength depends on the temperature of the press and on the time. After some trials, with a for the temperature and b for the time, each counted in steps from the usual setting, the formula is

$$S(a, b) = 74 + 2a + 2b - 5a^2 + 8ab - 5b^2$$

- (a) Find the best setting, its strength and its kind.
- (b) Find the eigenvalues of H and their directions.
- (c) How far may you be off in each of the two directions, if at most 1 may be lost? Give the length of the step **d**.
- (d) The press is too hot today, a = 2, and it cannot be changed. The worker keeps the time b = 1, "since that is the best time". What is lost? Which b would be better?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2 − 10a + 8b = 0 and 2 + 8a − 10b = 0. Subtract: −18a + 18b = 0, so a = b, and 2 − 2a = 0, a = b = 1. S = 74 + 4 − 5 + 8 − 5 = 76. D = 100 − 64 = 36 > 0 and −10 < 0: a summit.

(b) H has −10, −10 and 8. In the direction (1, 1): −10 + 8 = −2. In the direction (1, −1): −10 − 8 = −18.

(c) ½ · 2 · s² = 1 gives s = 1. ½ · 18 · s² = 1 gives s = ⅓. So the step may have the length 1 if both go up together, and only the length ⅓ if one goes up and the other down. In the two settings themselves this is 1/√2 = 0.71 for each in the first case, and 0.24 for each in the second.

(d) S(2, 1) = 74 + 4 + 2 − 20 + 16 − 5 = 71. So 5 is lost. For a = 2 the best b satisfies 2 + 16 − 10b = 0, b = 1.8, with S = 74.2. Then only 1.8 is lost.

*"The best time" is a time for the best temperature.* If one setting is off, the best value of the other moves, too.

**Check.** By the form: **d** = (1, 0) gives ½ · (−10) = −5 ✓, and **d** = (1, 0.8) gives ½(−10 − 6.4 + 12.8) = −1.8 ✓.

**Answer:** (a) (1, 1), 76, a summit. (b) −2 along (1, 1), −18 along (1, −1). (c) 1 and ⅓. (d) 5; with b = 1.8 only 1.8.

</details>

**9.** *Why nothing floats at rest.* A small charged ball is to float in the air, held only by fixed charges around it. In empty space the energy V(x, y, z) of the ball in the field of fixed charges always satisfies $$V_{xx}$$ + $$V_{yy}$$ + $$V_{zz}$$ = 0. (Stage 16 shows why.) To float safely, the ball needs a hollow of V.

- (a) What is the sum of the eigenvalues of H? Why can they not all be positive?
- (b) Take V = x² + y² − 2z². Is the middle a flat place? What happens to a ball there?
- (c) Can all three eigenvalues be 0, and is it a hollow then? What does lesson 13.5 say about the mean over the neighbours?
- (d) Some machines hold single charged atoms for weeks. They switch the sign of the field many times in a microsecond. What does V look like in the two states, and why is this no contradiction to (a)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sum of the eigenvalues is the trace, $$V_{xx}$$ + $$V_{yy}$$ + $$V_{zz}$$ = 0. If all were positive, the sum would be positive.

(b) The gradient is (2x, 2y, −4z), which is 0 in the middle. H has 2, 2, −4: a saddle. It is held sideways and escapes upwards or downwards.

(c) They can all be 0. But then it is no hollow either. By lesson 13.5 the trace tells how the mean of the close neighbours differs from the middle, and here it is 0 at *every* place, not only in the middle. So the neighbours cannot all be higher. (Why this holds for whole balls and not only to second order comes in Stage 16.)

(d) In one state V = x² + y² − 2z², in the other −x² − y² + 2z². Each time the atom begins to escape in one direction, this direction turns into a valley. It never stands in a hollow. It is held by the change. The sentence in (a) is about fixed charges. (It is from 1842, by Samuel Earnshaw.)

**Check.** One can try with a marble: on a saddle it rolls away. If the saddle turns at the right speed, the marble stays. ✓

**Answer:** (a) 0, so not all positive. (b) Flat, a saddle, it escapes along z. (c) Yes, but it is no hollow. (d) A saddle at each moment, in turn in different directions.

</details>

**10.** *The water rises.* In a mountain region there are five valleys, A to E. A new dam will flood them, slowly. The passes between them have the heights, in metres:

- A–B 900, A–C 1,100, B–C 1,000
- B–D 1,400, C–D 1,300, C–E 1,500, D–E 800

Assume that all valley floors are below 800 metres and that all valleys fill at the same time.

- (a) In which order do the lakes join? At which level is it one lake?
- (b) At 1,100 metres the water reaches the pass A–C. What happens there?
- (c) Somebody wants a road from A to E whose highest point is as low as possible. Read it from (a).
- (d) How many passes did you need in (a)? State a rule for any number of valleys. Do you know this method from another track?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 800: D and E. 900: A and B. 1,000: C joins A and B. 1,300: the two lakes ABC and DE join. So at 1,300 metres it is one lake.

(b) A and C are already one lake, by way of B. The water now closes a ring around the mountain between the three passes, and this mountain becomes an island.

(c) A and E come into one lake at 1,300. So there is a road with the highest point 1,300: from A over 900 to B, over 1,000 to C, over 1,300 to D, over 800 to E. No road can do better, because below 1,300 the two lie in different lakes.

(d) Four passes for five valleys. Each joining makes one lake less, so n valleys need n − 1 passes. Sort all passes by height, take each one that joins two separate lakes, and skip the others. This is Kruskal's method for the cheapest net, which the Algorithms track has. The best road between *any* two valleys runs inside this net.

**Check.** The road from A straight to C has 1,100. By way of B it is 1,000, although it is longer. ✓

**Answer:** (a) DE, AB, ABC, all at 1,300. (b) An island forms. (c) 1,300, by way of B, C and D. (d) n − 1.

</details>

### Stretch

**11.** *The only flat place, and yet not the best.* Let f(x, y) = 3x$$e^y$$ − x³ − $$e^{3y}$$.

- (a) Find all flat places.
- (b) What kind is it, and what is the height?
- (c) Find a point that is higher.
- (d) In one letter this is impossible. Where does the proof of lesson 9.11 break down?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f_{x}$$ = 3$$e^y$$ − 3x² = 0 and $$f_{y}$$ = 3x$$e^y$$ − 3$$e^{3y}$$ = 0. The first gives $$e^y$$ = x². The second, divided by 3$$e^y$$, gives x = $$e^{2y}$$ = x⁴. x = 0 is not possible, since $$e^y$$ is not 0. So x = 1 and y = 0. One single flat place.

(b) $$f_{xx}$$ = −6x = −6, $$f_{xy}$$ = 3$$e^y$$ = 3, $$f_{yy}$$ = 3x$$e^y$$ − 9$$e^{3y}$$ = −6. D = 36 − 9 = 27 > 0: a summit, with the height 3 − 1 − 1 = 1.

(c) f(−3, 0) = −9 + 27 − 1 = 17.

(d) The proof said: before the level place the slope never changes its sign, and after it, never. A single point cuts a line into two pieces. It does not cut a plane into pieces. One can walk around the summit. On each road from (1, 0) to (−3, 0) there is a lowest point, of course. But one can always find another road with a higher lowest point, far to the south. The pass between the two heights has moved to infinity.

**Check.** For very negative y, f is nearly −x³: high in the west, low in the east, without any flat place. ✓

**Answer:** (a) (1, 0). (b) A summit with the height 1. (c) (−3, 0) with 17. (d) A point does not cut the plane into two pieces.

</details>

**12.** *Count the summits.* An island lies in the sea. It has S summits, P passes and T hollows (inland lakes, seen without their water). All its flat places are of the ordinary kind, with D not 0. Arthur Cayley (1859) and James Clerk Maxwell (1870) knew the rule

$$S - P + T = 1$$

- (a) An island has two summits and no hollow. How many passes?
- (b) Prove the rule. Let the sea start above the highest summit and sink slowly. Count K = pieces of land − lakes enclosed by land. What happens to K at a summit, at a pass, and at a hollow?
- (c) A map of an island shows 4 summits, 2 passes and 1 hollow. What has the person who drew it forgotten?
- (d) Three ridges meet in one point, as on x³ − 3xy². What does K do there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2 − P + 0 = 1, so one pass.

(b) At the start there is no land, and K = 0.

*A summit appears:* one piece more, K + 1.

*A pass appears:* land from two sides joins. If these were two different pieces, there is one piece less. If it was the same piece, it closes a ring, and there is one enclosed lake more. Both times K − 1.

*A hollow falls dry:* one enclosed lake less, K + 1.

In between nothing changes. At the end the sea is at its place, the island is one piece without lakes, and K = 1. So S − P + T = 1.

(c) 4 − P + 1 = 1 gives P = 4. Two passes are missing.

(d) There, three pieces of land come together at one point at the same moment. That makes two pieces less, so K − 2. Such a place counts as two passes.

**Check.** The flood of Problem 10 is the same from below, and ring and island appear there, too. ✓

**Answer:** (a) One. (b) K goes from 0 to 1, with +1, −1, +1. (c) Two passes. (d) K − 2, it counts twice.

</details>

**13.** *Who runs into a saddle?* Take f(x, y) = ½x² − ½y² + ¼y⁴.

- (a) Find all flat places and their kinds.
- (b) Gradient descent makes the step **p** − 0.1∇f. Start at (1, 0.01). What happens to x and to y in each step, as long as y is small? After about how many steps is y larger than 0.5?
- (c) Take starting points with y between −3 and 3. From which of them does gradient descent run into the saddle?
- (d) Newton's method solves H**d** = −∇f. Start at (1, 0.3) and make two steps. Where does it go?
- (e) Explain (d) in one sentence.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ∇f = (x, −y + y³). So x = 0 and y = 0, 1 or −1. H has 1 and −1 + 3y² on the diagonal. (0, 0) is a saddle, (0, ±1) are hollows with the height −¼.

(b) x is multiplied by 0.9 and y by about 1.1. After n steps y is about 0.01 · 1.1ⁿ, and this is 0.5 for n = ln 50 : ln 1.1 = 41. The exact calculation says 43. In all this time f hardly changes, and it looks as if the search were finished.

(c) Only from points with y = 0 exactly. The next y is y(1.1 − 0.1y²), and for these y the bracket is positive. So a y above 0 stays above 0, and as long as it is small, it grows. The line y = 0 is a single line in the plane. The slightest shake leads away from it. (Far outside, a step can jump. From y = √11 = 3.317 the bracket is 0, and the next y is exactly 0. But this, too, is only a single line.)

(d) For x: 1 − 1 = 0 at once. For y the rule is y − (−y + y³)/(−1 + 3y²) = 2y³/(3y² − 1). From 0.3: 0.054 : (−0.73) = −0.074. Then 0.0008. It goes straight into the saddle.

(e) Newton's method looks for a place where the gradient is 0, and does not ask what kind of place it is.

**Check.** Near the saddle, for descent the number for y is 1 + 0.1 > 1, so it moves away. For Newton it is about −2y², much smaller than 1. ✓

**Answer:** (a) (0, 0) saddle; (0, ±1) hollows. (b) · 0.9 and · 1.1; about 43 steps. (c) Only with y = 0. (d) (0, −0.074), (0, 0.0008): the saddle. (e) It looks for flat places of any kind.

</details>

## In a paper

Pierre Baldi and Kurt Hornik, "Neural Networks and Principal Component Analysis: Learning from Examples Without Local Minima", Neural Networks 2 (1989), pages 53 to 58.

A network learns by going downhill on its error E, as a function of its weights. So it could get stuck in some small valley, high above the best one. Many simulations had led people to believe that this is no serious problem. But there was, as the authors write, a "complete absence, to this date, of any analytical result supporting these claims". They take the simplest network in which the question makes sense. Its units only add and multiply. It has n inputs, a narrow layer of p units, and n outputs, and it must give back at the output what it got at the input. So it has to press n numbers through a narrow place, with as little loss as possible.

> The main thrust of this paper is not the study of a specific algorithm but rather a precise description of the salient features of the surface attached to E when the units are linear.

And this is the result:

> E has, up to equivalence, a unique local and global minimum corresponding to an orthogonal projection onto the subspace spanned by the first principal eigenvectors of a covariance matrix associated with the training patterns. All other critical points of E are saddle points.

**Count along.** Take two inputs, one narrow unit, and only two examples: (2, 0) and (0, 1). To be able to draw it, let the network use the same two weights (x, y) on the way in and on the way out. The narrow unit gets the number s = (x, y) · (example), and the output is (sx, sy).

For the example (2, 0): s = 2x, the output is (2x², 2xy), and the squared error 4(1 − x²)² + 4x²y². For (0, 1): s = y, the output is (xy, y²), and the squared error x²y² + (1 − y²)². Together

$$E(x, y) = 4(1 - x^2)^2 + (1 - y^2)^2 + 5x^2y^2$$

The two partial derivatives, as products:

$$\begin{aligned} E_x &= 2x\,(8x^2 + 5y^2 - 8) = 0 \\[2pt] E_y &= 2y\,(5x^2 + 2y^2 - 2) = 0 \end{aligned}$$

**Work it.** (a) Find all flat places and their heights. (b) What kind is each of them? (c) The matrix of the paper is here 4 and 1 on the diagonal. The paper says that at a flat place with full rank, E is the sum of all eigenvalues minus those that are kept. Compare. (d) What does "up to equivalence" mean in your list?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x = 0 and y = 0: E = 5. x = 0 and y = ±1: E = 4. y = 0 and x = ±1: E = 1. If neither is 0, then 8x² + 5y² = 8 and 5x² + 2y² = 2. From these, 9x² = −6, which is impossible. So there are five flat places.

(b) $$E_{xx}$$ = 48x² + 10y² − 16, $$E_{yy}$$ = 10x² + 12y² − 4, $$E_{xy}$$ = 20xy. At (±1, 0): 32 and 6, hollows. At (0, ±1): −6 and 8, saddles. At (0, 0): −16 and −4, a summit.

(c) Keep the 4: 5 − 4 = 1 ✓. Keep the 1: 5 − 1 = 4 ✓. In the hollow the network keeps the direction in which the examples differ most, and gives up the other.

(d) (1, 0) and (−1, 0) are the same network for the outside: two minus signs, on the way in and on the way out, cancel.

{% include figure.html name="ms-net" caption="Lines of equal error over the two weights of the small network. Five flat places: a summit in the middle, two hollows with the error 1, and two saddles with the error 4." %}

</details>

**What came out.** For this kind of network the fear had no ground. There are flat places at which the search can lose time, but no bad valley in which it stays. The authors are careful about it: "although E has no local minima, both gradient descent and Newton's type of methods could get stuck in a saddle point". In Problem 13 you have seen both.

**Read closely.** Three things.

*First,* our count has a summit at (0, 0), and the paper knows only one minimum and saddles. Who is right? In the paper the weights on the way out are free. Give them the values (t, 0), and on the way in (−t, 0). Then the first example has the error 4(1 + t²)², which is *more* than 4. So with free weights it also goes up from 0, and it is a saddle. *When you tie letters together, you look at a slice, and on a slice a saddle can look like a summit.*

*Second,* "no local minima" means: none besides the global ones.

*Third,* near the end of section 2 there is this sentence, without a proof:

> However, our results, and in particular the main features of the landscape of E, hold true in the case of linear networks with several hidden layers.

In 2016, after 27 years, Kenji Kawaguchi proved it: with any number of layers, each local minimum is a global one, and every other flat place is a saddle. But the saddles change their character. You can see it with the smallest example. Two layers with one weight each, which must learn "times 1", have the error (1 − ab)². Three layers have (1 − abc)². At 0:

- **Two layers.** The Hessian has the rows (0, −2) and (−2, 0). It has a negative eigenvalue. A search with second derivatives sees the way down.
- **Three layers.** All second derivatives are 0. The first term that does anything is −2abc. The test is silent, and the ground is much flatter. With 0.1 for every weight, the error has fallen by 0.02 with two layers, and by 0.002 with three.

Kawaguchi calls such places "bad" saddle points. *The sentence of 1989 was right: there are no bad valleys, and all other flat places are saddles. What it did not say is that with more layers some of these saddles are much harder to leave.*

**Four things for a reader.**

- "Without local minima" in a title is good news about valleys. Ask about the saddles.
- Look for the sentence that comes without a proof. Often a later paper lives on it.
- Try the smallest example that is not trivial. Here it had two examples and two weights.
- If your small example disagrees with the paper, look for what you have tied together or left out.

## In code

Optional. Nothing later depends on it.

The program starts Newton's method from many points of the map, collects all flat places, and sorts them by the eigenvalues of the Hessian.

```python
import math


def height(x, y):
    return 12 + 4 * x * y * (x * x + y * y - 4)


def slopes(f, x, y, h=1e-4):
    """Gradient and Hessian, measured with small steps."""
    gx = (f(x + h, y) - f(x - h, y)) / (2 * h)
    gy = (f(x, y + h) - f(x, y - h)) / (2 * h)
    a = (f(x + h, y) - 2 * f(x, y) + f(x - h, y)) / h**2
    c = (f(x, y + h) - 2 * f(x, y) + f(x, y - h)) / h**2
    b = (f(x + h, y + h) - f(x + h, y - h)
         - f(x - h, y + h) + f(x - h, y - h)) / (4 * h**2)
    return gx, gy, a, b, c


def flat_place(f, x, y):
    """Newton's method for gradient = 0. None if it does not settle."""
    for _ in range(40):
        gx, gy, a, b, c = slopes(f, x, y)
        det = a * c - b * b
        if abs(det) < 1e-9 or abs(x) + abs(y) > 50:
            return None
        x, y = x - (c * gx - b * gy) / det, y - (a * gy - b * gx) / det
    return (round(x, 4) + 0.0, round(y, 4) + 0.0)


def kind(f, x, y):
    _, _, a, b, c = slopes(f, x, y)
    middle, reach = (a + c) / 2, math.hypot((a - c) / 2, b)
    low, high = middle - reach, middle + reach
    if min(abs(low), abs(high)) < 1e-3:
        return "test is silent"
    return "hollow" if low > 0 else "summit" if high < 0 else "saddle"


def all_flat_places(f, half=2.5, n=12):
    starts = [-half + 2 * half * (i + 0.37) / n for i in range(n)]
    found = {flat_place(f, x, y) for x in starts for y in starts}
    return sorted(p for p in found if p)


if __name__ == "__main__":
    for x, y in all_flat_places(height):
        print(f"({x:4.1f}, {y:4.1f})  height {height(x, y):5.2f}  "
              f"{kind(height, x, y)}")
```

It prints:

```text
(-2.0,  0.0)  height 12.00  saddle
(-1.0, -1.0)  height  4.00  hollow
(-1.0,  1.0)  height 20.00  summit
( 0.0, -2.0)  height 12.00  saddle
( 0.0,  0.0)  height 12.00  saddle
( 0.0,  2.0)  height 12.00  saddle
( 1.0, -1.0)  height 20.00  summit
( 1.0,  1.0)  height  4.00  hollow
( 2.0,  0.0)  height 12.00  saddle
```

These are the nine flat places of the mountain formula. Four of the five passes lie outside of our map, all at the same height.

**Your turn.** (a) Let the program find the lowest road between the two villages, without any derivative. Use a grid, and always go on from the lowest point that can be reached. (b) Try the plaster surface: how far does the line y = 0.1x stay above the middle, and how high is the curve y = 2x² at x = 0.05?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import heapq


def lowest_road(f, start, goal, half=1.4, n=140):
    """The smallest possible highest point of a road on a grid."""
    step = 2 * half / n
    cell = lambda p: tuple(round((v + half) / step) for v in p)
    at = lambda c: f(-half + step * c[0], -half + step * c[1])
    first, last = cell(start), cell(goal)
    shore, seen, highest = [(at(first), first)], {first}, -math.inf
    while shore:
        h, (i, j) = heapq.heappop(shore)
        highest = max(highest, h)
        if (i, j) == last:
            return highest
        for c in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if c not in seen and 0 <= min(c) and max(c) <= n:
                seen.add(c)
                heapq.heappush(shore, (at(c), c))


def plaster(x, y):
    return (y - x * x) * (y - 3 * x * x)


print("lowest road:", round(lowest_road(height, (1, 1), (-1, -1)), 6))
print("the middle :", kind(plaster, 0.0, 0.0))
x = 0.0
while plaster(x + 0.001, 0.1 * (x + 0.001)) > 0:
    x += 0.001
print("line y = 0.1x goes below 0 at about x =", round(x, 3))
print("curve y = 2x² at x = 0.05:", round(plaster(0.05, 2 * 0.05**2), 8))
```

It prints:

```text
lowest road: 12.0
the middle : test is silent
line y = 0.1x goes below 0 at about x = 0.033
curve y = 2x² at x = 0.05: -6.25e-06
```

The search knows nothing of gradients. It always takes the lowest point on the shore, exactly as rising water does, and the highest point that it had to take is the pass.

</details>
