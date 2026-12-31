---
title: "Double and Triple Integrals"
description: "Snow lies on a flat roof, thin at one edge and deep in one corner, and somebody has to say whether the roof will hold. You learn to add up over a whole surface or a whole body, strip by strip, to write the limits for any shape from a sketch, and to change the order of the strips when the first order leads nowhere. On the way you clean a field by a river, swap a sum over months for a sum over customers, weigh the dust in a valley, find the hook point of a crooked slab, and meet one harmless formula that gives two different answers. The paper is the one that made cameras find faces, and it runs on a table of double sums."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/multivariable-calculus/partial-derivatives/
  - /math/multivariable-calculus/chain-rule-in-several-variables/
  - /math/integral-calculus/averages-and-accumulated-quantities/
next:
  - /math/multivariable-calculus/changing-variables/
---

## The problem

A workshop has a flat roof, 6 m long and 4 m wide. Two higher walls stand at its north and its east side. After a storm from the south-west the snow is thin at the open edges and deep in the corner between the walls. Somebody has cut out a few blocks and weighed them. With x metres from the west edge and y metres from the south edge, the snow presses with about

$$q(x, y) = 60 + 5xy$$

kilograms on each square metre. That is 60 at the open edges and 180 in the far corner. The roof was built for 2,400 kg in all.

**Will it hold?** If the snow lay evenly, you would multiply: load per square metre times area. It does not. You need an integral. But an integral as you know it runs along *one* line, and here the load changes in two directions.

## Building the idea

### Step 1: Cut into cells

The old idea works again. Cut the roof into small cells, so small that the load hardly changes inside one. Multiply load by area for each cell, and add.

With six cells of 2 m by 2 m, measured in the middle of each:

| | x = 1 | x = 3 | x = 5 |
| --- | --- | --- | --- |
| y = 3 | 300 | 420 | 540 |
| y = 1 | 260 | 300 | 340 |

Each number is q in the middle times 4 square metres. Together they are 2,160 kg. (For this load the six cells already give the exact value. In general you need smaller and smaller cells.)

What the sums approach when the cells shrink in both directions is called the **double integral** of q over the region R:

$$\iint_R q\;dA$$

dA is the area of one tiny cell. So the unit of the result is the unit of q times an area: kilograms per square metre times square metres are kilograms.

### Step 2: Add in strips

Nobody adds a million cells in random order. You take them strip by strip. Think of two people with shovels.

The first one walks from west to east and clears one narrow north-south strip after another. Take the strip at the place x, one metre wide in thought. Along the strip only y changes, and x waits:

$$\int_0^4 (60 + 5xy)\,dy = 240 + 40x$$

These are kilograms per metre of width: 240 at the west edge, 480 at the east wall. Now add the strips:

$$\int_0^6 (240 + 40x)\,dx = 1440 + 720 = 2160$$

The second person clears west-east strips. For them y waits: ∫₀⁶ (60 + 5xy) dx = 360 + 90y. And then ∫₀⁴ (360 + 90y) dy = 1440 + 720 = 2,160. *It is the same snow.*

{% include figure.html name="di-roof" caption="The load as a body over the roof. The marked slice is one north-south strip: its area is the inner integral, and the outer integral adds the slices." %}

Written in one line, the first plan is

$$\int_0^6\int_0^4 (60 + 5xy)\;dy\,dx$$

Read it from the inside out. The inner integral belongs to the inner letter, here dy. *It is a partial integral: the other letter is held still, exactly as in a partial derivative.* Its result still contains x. The outer integral then removes x, and a number is left.

The roof carries 2,160 kg, and that is below 2,400. But look at the strips before you celebrate. The last metre at the east wall carries 460 kg, almost twice as much as the first one. A roof does not break by its total. It breaks where a single beam gets too much. *The inner integral is not only a step on the way. It is often the more useful answer.*

**A gift for products.** If the function is one factor with x times one factor with y, and the region is a rectangle, both integrals fall apart:

$$\begin{aligned} &\int_a^b\int_c^d g(x)\,h(y)\;dy\,dx \\[4pt] &\quad = \int_a^b g(x)\,dx\,\cdot\int_c^d h(y)\,dy \end{aligned}$$

because g(x) is a constant for the inner integral, and the whole inner result is a constant for the outer one. So the part 5xy gives 5 · 18 · 8 = 720 at once.

### Step 3: When the region is not a rectangle

Beside the workshop there is a glass canopy with the shape of a triangle. In the same coordinates its corners are (0, 0), (6, 0) and (6, 4). It lies under the line y = 2x/3. The snow has the same load q. How much does the canopy carry?

Draw the region. Then draw *one* strip in it, at a general place, and ask two questions.

- **Where does the strip enter the region, and where does it leave?** For a north-south strip at x: it enters at y = 0 and leaves at y = 2x/3. These are the inner limits. They may contain x.
- **From where to where do the strips go?** From x = 0 to x = 6. These are the outer limits. They must be numbers.

{% include figure.html name="di-canopy" caption="The same triangle in two orders. On the left each strip runs from the floor line to the slanted edge. On the right each strip runs from the slanted edge to the wall." %}

$$\begin{aligned} &\int_0^6\int_0^{2x/3}(60 + 5xy)\,dy\,dx \\[4pt] &\quad = \int_0^6\Big(40x + \tfrac{10}{9}x^3\Big)dx \\[4pt] &\quad = 720 + 360 = 1080 \end{aligned}$$

Now with west-east strips. At the height y a strip enters at the slanted edge, x = 3y/2, and leaves at x = 6. The strips go from y = 0 to y = 4:

$$\begin{aligned} &\int_0^4\int_{3y/2}^{6}(60 + 5xy)\,dx\,dy \\[4pt] &\quad = \int_0^4\Big(360 - \tfrac{45}{8}y^3\Big)dy \\[4pt] &\quad = 1440 - 360 = 1080 \end{aligned}$$

The same number, from limits that look completely different. *You cannot get the second pair of limits by moving the letters of the first pair about. You get them from the sketch.*

### Step 4: Swap the order on purpose

Usually both orders are possible. Sometimes only one of them can be done by hand. Look at

$$\int_0^1\int_x^1 e^{y^2}\,dy\,dx$$

The inner integral has no formula. (It is a close relative of the bell curve, lesson 10.14.) You are stuck in the first step. So do not calculate. *Draw.*

The strip at x goes from y = x up to y = 1, and x goes from 0 to 1. That is a triangle with the corners (0, 0), (0, 1) and (1, 1). Now take the strips the other way. At the height y a strip enters at x = 0 and leaves at x = y. The heights go from 0 to 1:

$$\begin{aligned} \int_0^1\int_0^y e^{y^2}\,dx\,dy &= \int_0^1 y\,e^{y^2}\,dy \\[4pt] &= \tfrac12(e - 1) \approx 0.859 \end{aligned}$$

The inner integral only multiplied by the length of the strip, y. And this y is just what the substitution of lesson 10.5 needs.

{% include figure.html name="di-swap" caption="Upright strips need the area under a curve without a formula. Level strips have one value of y each, so the function is constant along them." %}

So the recipe has three moves. **Read the limits as a region. Sketch it. Read new limits off the sketch.** The choice between the orders has two reasons: one of them can be integrated, or one of them does not have to be cut in pieces.

### Step 5: What else can be added

The thing under the integral decides what you get.

| Under the integral | Result |
| --- | --- |
| 1 | the area of R |
| a height | a volume |
| a load or density | a total mass |
| a value, then divide by the area | the average of the value |
| x · density, then divide by the mass | the x of the centre of mass |
| a share per area | a chance (Stage 14) |

For the snow: the average load is 2160/24 = 90 kg on a square metre. For the centre of the load, add x · q over the roof: the part 60x gives 60 · 18 · 4 = 4,320, and the part 5x²y gives 5 · 72 · 8 = 2,880. Together 7,200, and divided by 2,160 this is x = 3.33. In the same way y · q gives 4,800, so y = 2.22. This is not the middle (3, 2), since the snow is heavier in the north-east. A single prop under the roof should stand there.

### Step 6: A third letter

A body has three directions. Cut it into tiny boxes, and add density times volume dV: this is a **triple integral**. It is three integrals, one inside the other. *The innermost limits may contain both other letters, the middle ones only the outermost letter, and the outermost limits are numbers.*

**Example.** A water tank is built into the corner of a boat. Three of its walls meet at right angles, and the fourth is a slanted plate that cuts off 6, 3 and 2 decimetres on the three edges. The plate is x/6 + y/3 + z/2 = 1. How many litres go in?

An upright stick at (x, y) goes from z = 0 up to the plate, z = 2(1 − x/6 − y/3). The floor of the tank is a triangle: y goes from 0 to 3(1 − x/6), and x from 0 to 6. Write s = 1 − x/6 for short:

$$\begin{aligned} &\int_0^6\int_0^{3s}\int_0^{2(s - y/3)} dz\,dy\,dx \\[4pt] &\quad = \int_0^6\int_0^{3s}2\Big(s - \frac y3\Big)dy\,dx \\[4pt] &\quad = \int_0^6 3s^2\,dx = 6 \end{aligned}$$

Six cubic decimetres are 6 litres. In general such a corner has the volume abc/6.

{% include figure.html name="di-corner" caption="The tank in the corner. One stick is the innermost integral, one sheet of sticks the middle one, and the sheets side by side are the outer one." %}

There are six orders for three letters. A good one is often: *take the slice of which you already know the area.* At the height z the tank has a triangular cross-section with the legs 6(1 − z/2) and 3(1 − z/2), so the area is 9(1 − z/2)². Then ∫₀² 9(1 − z/2)² dz = 6 is a single integral.

### Step 7: Four corners

Let F(a, b) be the load on the part of the roof from the corner (0, 0) to the point (a, b):

$$\begin{aligned} F(a, b) &= \int_0^a\int_0^b(60 + 5xy)\,dy\,dx \\[4pt] &= 60ab + \tfrac54a^2b^2 \end{aligned}$$

Now somebody asks for the load on a small rectangle, x from 2 to 4 and y from 1 to 3. No new integral is needed. Take F at the far corner. Subtract the part to the left and the part below. The piece at the lower left was then taken away twice, so give it back once:

$$\begin{aligned} &F(4, 3) - F(2, 3) - F(4, 1) + F(2, 1) \\[4pt] &\quad = 900 - 405 - 260 + 125 = 360 \end{aligned}$$

Check: 4 square metres with 90 in the middle. ✓

{% include figure.html name="di-four" caption="Whole minus left minus below plus the corner that was taken away twice." %}

This is the fundamental theorem for two letters. Differentiate F by a and by b, and you get the function back: ∂²F/∂a∂b = 60 + 5ab. So the double integral of a mixed derivative is a sum over four corners with the signs plus, minus, minus, plus. You have seen this pattern in lesson 13.2, where it measured whether two things help each other.

{% include viz.html type="function-plot" family="slices" %}

*Try it:* take the triangle with north-south strips and move the strip slowly. Then change the order and compare the strips and their limits. The sum in the end is the same. Then take the lens with west-east strips, and find the height at which the left end of the strip changes its rule.

## Where the formula comes from

**Why the order does not matter for cells.** The cells form a table. If you add each column and then the column sums, or each row and then the row sums, you have added the same numbers. That is lesson 5.1. With small cells the inner sum is close to an integral, and so is the outer one. For a continuous function on a closed rectangle all these sums settle to one value, as in lesson 10.2.

**A proof with calculus.** Here is another way to see it, without cells. Let the east edge of the rectangle move, and call its place t. Compute the load up to t in both orders:

$$\begin{aligned} A(t) &= \int_a^t\Big(\int_c^d f(x, y)\,dy\Big)dx \\[4pt] B(t) &= \int_c^d\Big(\int_a^t f(x, y)\,dx\Big)dy \end{aligned}$$

At t = a both are 0. How fast do they grow? For A the fundamental theorem gives the strip at the edge, ∫ f(t, y) dy. For B put the derivative under the integral sign, as in lesson 13.4. The inner integral has the derivative f(t, y), so B grows by ∫ f(t, y) dy as well. *Two quantities that start together and always grow at the same rate stay together.* So A = B, also when t reaches b.

**The triangle.** Take the region 0 ≤ y ≤ x ≤ t, and let t grow. In the first order,

$$A(t) = \int_0^t\int_0^x f(x, y)\,dy\,dx$$

grows by ∫₀ᵗ f(t, y) dy. In the other order $$B(t) = \int_0^t\int_y^t f\,dx\,dy$$, and t stands in two places. By lesson 13.4 each place gives its own part. The upper limit of the outer integral adds the strip at y = t, and that strip has the length 0. The inner limit adds ∫₀ᵗ f(t, y) dy. The same rate again. A region with curved edges can be cut into pieces that are treated in the same way.

**When is this allowed?** The statement that both orders agree is called **Fubini's theorem**. It is safe

- if f is continuous on a closed and bounded region of the kind drawn here,
- or if f is never negative (then both orders agree even if the region has no end, or both are infinite),
- or if the integral of the *size* of f is finite.

If f has both signs *and* the positive and the negative part are both infinite, the order can change the result. Problem 12 shows such a function.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw the region. Draw one strip in it. Where does it enter, where does it leave? These are the inner limits, and they may depend on where the strip stands. Where does the first strip stand, and where the last? These are the outer limits, and they are numbers. For the other order turn the strip by a right angle and ask again.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The field by the river

**Asked.** A field lies between a straight road and a river. Measure in units of 100 m: the road is y = 0, the river is y = √x, and a fence closes the field at x = 4. Old mud from the river has left lead in the ground, and more of it the farther you go from the road: c = 6y kilograms per hectare. How much lead is there, and how much per hectare on average? The office allows 5 kg per hectare. Is the field in order?

**Plan.** One unit square is 100 m by 100 m, so one hectare. The mass is ∬ 6y dA, the area is ∬ 1 dA. Do the mass in both orders, as a test of the limits.

**Work.** North-south strips: at x the strip goes from y = 0 to y = √x, and x goes from 0 to 4.

$$\int_0^4\int_0^{\sqrt x}6y\,dy\,dx = \int_0^4 3x\,dx = 24$$

Strips along the road: at the height y the strip enters at the river, x = y², and leaves at the fence, x = 4. The highest point of the field is y = √4 = 2.

$$\begin{aligned} \int_0^2\int_{y^2}^{4}6y\,dx\,dy &= \int_0^2 6y\,(4 - y^2)\,dy \\[4pt] &= 48 - 24 = 24 \end{aligned}$$

Both give 24 kg. The area is ∫₀⁴ √x dx = 16/3 = 5.33 hectares. So the average is 24/(16/3) = 4.5 kg per hectare. That is below 5.

{% include figure.html name="di-river" caption="The field in units of 100 metres. In the shaded part the ground holds more than 5 kilograms per hectare, although the average over the whole field is only 4.5." %}

But is the field in order? The limit is passed where 6y > 5, so above y = 5/6. The strips there have the lengths 4 − y², and

$$\int_{5/6}^{2}(4 - y^2)\,dy = 4.667 - 2.474 = 2.193$$

These are 2.19 of 5.33 hectares, 41 per cent of the field. At the far corner there are 12 kg per hectare.

**Close.** The two orders are a free test: if the limits of one of them are wrong, the numbers hardly ever agree. And the question behind the question was not the average. *An integral answers "how much in all". For "is it too much somewhere" you have to look at the function itself.*

### Example 2: Your move. Five regions

Sketch each region before you write a single limit.

- (a) The region between y = x² and y = 2x. Write its area in both orders, and calculate it.
- (b) Calculate $$\displaystyle\int_0^1\int_{3y}^{3}e^{x^2}\,dx\,dy$$.
- (c) Two friends want to meet in a café between five and six. Each comes at a random time and waits for a quarter of an hour. How likely is it that they meet? And if the second one tends to be late, with the density 2y instead of 1?
- (d) The triangle with the corners (0, 0), (2, 0) and (1, 1). Find ∬ y dA. Which order is better?
- (e) Find $$\displaystyle\int_0^\infty\frac{e^{-x} - e^{-3x}}{x}\,dx$$. Hint: what is ∫ $$e^{-xy}$$ dy from 1 to 3?

<details class="check" markdown="1">
<summary>Part (a): between a parabola and a line</summary>

They meet where x² = 2x, at x = 0 and x = 2. Between them the line is above. North-south strips: from x² to 2x. West-east strips: at the height y the strip enters at the *line*, x = y/2, and leaves at the parabola, x = √y. The heights go from 0 to 4.

$$\int_0^2\int_{x^2}^{2x}dy\,dx = \int_0^4\int_{y/2}^{\sqrt y}dx\,dy$$

The first is 4 − 8/3 = 4/3. The second is 16/3 − 4 = 4/3. ✓

</details>

<details class="check" markdown="1">
<summary>Part (b): no formula inside</summary>

For each y from 0 to 1 the letter x goes from 3y to 3. This is the triangle with the corners (0, 0), (3, 0) and (3, 1). Upright strips: x from 0 to 3, and y from 0 to x/3.

$$\int_0^3\int_0^{x/3}e^{x^2}\,dy\,dx = \int_0^3\frac x3e^{x^2}\,dx = \frac{e^9 - 1}{6}$$

That is about 1,350. Is it believable? The region has the area 1.5, and at its right edge the function is e⁹ = 8,103. ✓

</details>

<details class="check" markdown="1">
<summary>Part (c): a chance is an area</summary>

Let x and y be the times of arrival, in hours after five. All pairs together are a square of area 1. They meet if x and y differ by at most ¼. The pairs that miss each other are two triangles with legs of ¾, together (¾)² = 9/16. So they meet with the chance 7/16, a little under one half.

With the density 2y the two triangles no longer weigh the same. Where the second one comes first, x is above y + ¼: the integral of 2y(¾ − y) from 0 to ¾ is 9/64. Where the second one comes last, y is above x + ¼: the integral of 2y(y − ¼) from ¼ to 1 is 27/64. Together 36/64 = 9/16. *The chance to meet is 7/16 again.*

Did you guess a smaller one? Turn the square by half a turn: (x, y) becomes (1 − x, 1 − y). The band of meetings goes to itself, and the density 2y becomes 2 − 2y. So these two densities give the same chance. Their average is the density 1, so its chance is the average of two equal numbers. All three are 7/16. In other words: who comes at ten to six has just as good a chance of a meeting as who comes at ten past five. So being late instead of early changes nothing.

</details>

<details class="check" markdown="1">
<summary>Part (d): one piece or two</summary>

Upright strips change their upper edge at x = 1: first y = x, then y = 2 − x. That needs two integrals. Level strips always enter at the left edge x = y and leave at the right edge x = 2 − y:

$$\begin{aligned} \int_0^1\int_y^{2-y}y\,dx\,dy &= \int_0^1 y\,(2 - 2y)\,dy \\[4pt] &= 1 - \tfrac23 = \tfrac13 \end{aligned}$$

The area is 1, so the average height is ⅓. That is the height of the centre of any triangle. ✓

</details>

<details class="check" markdown="1">
<summary>Part (e): bring in a second letter</summary>

For x > 0, ∫₁³ $$e^{-xy}$$ dy = ($$e^{-x}$$ − $$e^{-3x}$$)/x. So the integral is a double integral in disguise. The function $$e^{-xy}$$ is never negative, and the orders may be swapped:

$$\int_1^3\int_0^\infty e^{-xy}\,dx\,dy = \int_1^3\frac{dy}{y} = \ln 3$$

About 1.10. No antiderivative of the original function exists among the functions you know, and none was needed.

</details>

### Example 3: Off the usual path. The limits that travelled along

**Asked.** For the base of a tower, concrete is poured for ten hours without a break, 8 cubic metres in each hour. As it hardens it gives off heat, slowly at first: a cubic metre of the age u gives 0.5u megajoules an hour in this first phase. How much heat has the block given off after the ten hours?

What was poured at the time s, 8 ds cubic metres, has the age t − s at the time t. So it gives 8 · 0.5(t − s) = 4(t − s). Add over all t from s to 10, and then over all s:

$$\int_0^{10}\int_s^{10}4(t - s)\,dt\,ds$$

**The wrong turn.** "I would rather add up hour by hour. So I swap: first ds, then dt."

$$\int_s^{10}\int_0^{10}4(t - s)\,ds\,dt$$

The inner integral is 40t − 200. The outer one gives 20(100 − s²) − 200(10 − s) = 200s − 20s².

**What went wrong.** Each integral sign has taken its limits along. But the limits belong to a *region*, and not to a letter. In the new order the outer limits contain s, and s has already been used up.

**How to notice.** *The answer still contains a letter.* It should be a number of megajoules. If an outermost limit contains a letter over which you have already added, stop. (A letter that stands for a fixed number from outside, like the t in the proof above, may stand there.)

Some people see this and repair it in the wrong way: they put 0 and 10 everywhere. Then the letter is gone, and the result is ∫₀¹⁰ (40t − 200) dt = 0. No heat at all. How to notice this one? Ask what a point of the region means. In the full square there are points with t < s: heat from concrete that has not been poured yet, and with a minus sign.

**The right way.** The region is 0 ≤ s ≤ t ≤ 10. Fix the hour t. Which concrete is already there? What was poured from 0 to t.

$$\begin{aligned} \int_0^{10}\int_0^{t}4(t - s)\,ds\,dt &= \int_0^{10}2t^2\,dt \\[4pt] &= \frac{2000}{3} \approx 667 \end{aligned}$$

And the first plan: ∫₀¹⁰ 2(10 − s)² ds = 2000/3. ✓

**Close.** Both sums have a meaning. The first follows each load of concrete through its life. The second stands beside the block and reads the total heat in each hour. Whenever things arrive one after another and then go on for a while, you have this triangle, and you may count by *arrival* or by *hour*.

## What people get wrong

**Writing limits without a sketch.** *How to notice:* you cannot say in words where the strip enters the region and where it leaves it.

**Leaving a letter in the outermost limit.** *How to notice:* the result is not a number.

**Swapping the signs together with their limits.** That works for rectangles only. *How to notice:* test it with f = 1. Both orders must give the area.

**Turning the inner limits round.** Then the length of the strip is negative. *How to notice:* put a middle value of the outer letter into both limits and compare. The upper one must be larger.

**Taking a product apart over a triangle.** You may split ∬ g(x)h(y) dA into a product of two integrals only if the region is a rectangle with its sides along the axes (or if both ranges have no end and do not depend on each other). *How to notice:* one of the limits contains a letter.

**Overlooking a corner in the edge.** If a strip leaves through one curve on the left and through another one on the right, one integral is not enough. *How to notice:* move the strip over the whole region in your mind. Does the rule for its end change?

**Dividing by the wrong thing.** The average over a region needs the area of the region, not the area of the box around it. *How to notice:* put f = 1 into your calculation. Its average must come out as 1. If you divide by the box, it is less.

**Reading the total as if it were the worst place.** *How to notice:* the question was whether something holds, hurts or poisons.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Calculate. Sketch the region where it is not a rectangle or a box.

- (a) $$\displaystyle\int_0^2\int_0^3(x + 2y)\,dy\,dx$$
- (b) $$\displaystyle\int_0^1\int_0^x 12xy\,dy\,dx$$
- (c) $$\displaystyle\int_1^e\int_0^{1/x}dy\,dx$$
- (d) $$\displaystyle\int_0^\pi\int_0^1 y\sin x\;dy\,dx$$
- (e) $$\displaystyle\int_0^1\int_0^2\int_0^3 xyz\,dz\,dy\,dx$$
- (f) $$\displaystyle\int_0^1\int_{y^2}^{y}dx\,dy$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Inside: 3x + 9. Outside: 6 + 18 = 24.

(b) Inside: 12x · x²/2 = 6x³. Outside: 6/4 = 1.5. The region is the triangle below y = x.

(c) Inside: 1/x. Outside: ln e = 1. It is the area under 1/x.

(d) A product over a rectangle: 2 · ½ = 1.

(e) A product over a box: ½ · 2 · 4.5 = 4.5.

(f) Inside: y − y². Outside: ½ − ⅓ = 1/6. The area between the parabola x = y² and the line x = y.

**Check.** (a) the average of x + 2y over the rectangle is 1 + 3 = 4, and 4 times the area 6 is 24. ✓

**Answer:** (a) 24. (b) 1.5. (c) 1. (d) 1. (e) 4.5. (f) 1/6.

</details>

**2.** Describe each region in one sentence, sketch it, and write the integral in the other order.

- (a) $$\displaystyle\int_0^2\int_0^x f\;dy\,dx$$
- (b) $$\displaystyle\int_0^1\int_{x^2}^{1}f\;dy\,dx$$
- (c) $$\displaystyle\int_0^4\int_{y/2}^{2}f\;dx\,dy$$
- (d) $$\displaystyle\int_{-1}^{1}\int_0^{1-x^2}f\;dy\,dx$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The triangle below the line y = x, up to x = 2. At the height y the strip enters at x = y and leaves at x = 2:

$$\int_0^2\int_y^2 f\,dx\,dy$$

(b) Above the parabola y = x² and below y = 1, to the right of the y-axis:

$$\int_0^1\int_0^{\sqrt y}f\,dx\,dy$$

(c) To the right of the line x = y/2, up to x = 2. The line is y = 2x:

$$\int_0^2\int_0^{2x}f\,dy\,dx$$

(d) Under the arch y = 1 − x². At the height y the strip goes from the left branch to the right branch:

$$\int_0^1\int_{-\sqrt{1-y}}^{\sqrt{1-y}}f\,dx\,dy$$

**Check.** With f = 1 the areas are 2, 2/3, 4 and 4/3 in both orders. For (d) in the new order: ∫₀¹ 2√(1 − y) dy = 4/3. ✓

**Answer:** as above. The areas are 2, 2/3, 4 and 4/3.

</details>

**3.** True or false? Give a reason or an example against it.

- (a) If f is nowhere negative, the integral over a part of a region is at most the integral over the whole region.
- (b) If ∬ f dA = 0, then f is 0 everywhere in the region.
- (c) ∬ g(x)h(y) dA is the product of two single integrals for every region.
- (d) The average of f over a region lies between the smallest and the largest value of f there.
- (e) A region is cut in two. The average over the whole is the mean of the two averages.
- (f) $$\displaystyle\int_0^1\int_0^x f\,dy\,dx$$ and $$\displaystyle\int_0^1\int_0^y f\,dx\,dy$$ are the same number.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. The rest of the region adds something that is not negative.

(b) False. Take f = x on the square from −1 to 1. Left and right cancel.

(c) False. Take 1 · 1 over the triangle below y = x in the unit square. The area is ½, and the product of ∫₀¹ dx and ∫₀¹ dy is 1.

(d) True. If f is between m and M, then ∬ f dA is between m times the area and M times the area.

(e) False in general. It holds if the two parts have equal areas (or equal averages). Otherwise the larger part counts more.

(f) False. The first is the triangle below the diagonal, the second the triangle above it. For f = x the first is ⅓ and the second 1/6. They agree for functions that do not change when x and y are exchanged, such as xy.

**Check.** (f): ∫₀¹ x · x dx = ⅓, and ∫₀¹ y²/2 dy = 1/6. ✓

**Answer:** (a) True. (b) False. (c) False. (d) True. (e) False. (f) False.

</details>

**4.** Only set up the integrals. (Then compare with the values, which a computer found.)

- (a) The area between y = x² and y = x + 2.
- (b) The mass of a triangular metal sheet with the corners (0, 0), (4, 0) and (0, 2), if 1 + x is the mass per unit of area.
- (c) The volume under the arched roof z = 4 − x² above the square 0 ≤ x ≤ 2, 0 ≤ y ≤ 2.
- (d) The average distance from one corner of a unit square to the points of the square.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) They meet where x² − x − 2 = 0, at −1 and 2:

$$\int_{-1}^{2}\int_{x^2}^{x+2}dy\,dx = 4.5$$

(b) The slanted edge is y = 2 − x/2:

$$\int_0^4\int_0^{2-x/2}(1 + x)\,dy\,dx = 9.33$$

(c) y does not appear in the function, but it has its integral:

$$\int_0^2\int_0^2(4 - x^2)\,dy\,dx = 10.67$$

(d) The distance is √(x² + y²), and the area is 1:

$$\int_0^1\int_0^1\sqrt{x^2 + y^2}\;dy\,dx = 0.765$$

**Check.** (b) can be done in the head: the area is 4, and the centre of the triangle has x = 4/3. The average of 1 + x is 7/3, and 4 · 7/3 = 9.33. ✓

**Answer:** as above. In (d) it is easy to forget that an average needs a division by the area. Here the area is 1.

</details>

**5.** A harbour basin is 40 m long and 30 m wide. A boat measured the depth in the middle of each of twelve cells of 10 m by 10 m, in metres. (Above each column stands x, to the left of each row y.)

| | 5 | 15 | 25 | 35 |
| --- | --- | --- | --- | --- |
| 25 | 1.2 | 1.8 | 2.1 | 1.5 |
| 15 | 2.0 | 3.1 | 3.4 | 2.3 |
| 5 | 1.6 | 2.4 | 2.7 | 1.9 |

- (a) Estimate the volume of the water and the average depth.
- (b) The basin is to be at least 2.5 m deep everywhere. How much mud has to go? Why is it not (2.5 − average) times the area?
- (c) What can this estimate not know?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rows add up to 6.6, 10.8 and 8.6, together 26.0. Each cell has 100 square metres: 2,600 cubic metres. The average is 26/12 = 2.17 m.

(b) In each cell that is too shallow, take 2.5 minus the depth: 1.3 + 0.7 + 0.4 + 1.0 in the first row, 0.5 + 0.2 in the second, 0.9 + 0.1 + 0.6 in the third. Together 5.7, so 570 cubic metres.

With the average it would be 0.33 · 1,200 = 400 cubic metres. This wrong way fills the shallow places with the extra depth of the deep ones. The missing 170 cubic metres are exactly the water below 2.5 m in the three deep cells.

(c) What lies between the points. A rock with a width of 4 m can stand between two readings, and it will be found by a ship. The method assumes that the depth changes slowly from cell to cell.

**Check.** 570 − 170 = 400. ✓

**Answer:** (a) About 2,600 m³, 2.17 m. (b) About 570 m³. (c) Anything narrower than the grid.

</details>

### In the wild

**6.** A building plot is 40 m long and 20 m wide. It slopes in both directions: at (x, y) the ground is h = 0.05x + 0.1y metres above the lowest corner. The plot is to be made level. What is dug away at the high end is used to fill the low end.

- (a) At which height L is as much dug away as filled in?
- (b) How many cubic metres have to be moved?
- (c) Earth that has been dug out and pressed down again fills only 90 per cent of its old space. Is the best level higher or lower, and by how much?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Dug minus filled is ∬ (h − L) dA. It is 0 when L is the average of h.

(a) The average of 0.05x is 1, and the average of 0.1y is 1. So L = 2 m.

(b) The ground is higher than 2 where 0.05x + 0.1y > 2, above the line y = 20 − x/2. That is the triangle with the corners (40, 0), (40, 20) and (0, 20). For a fixed x put v = y − (20 − x/2). Then the height above the level is 0.1v, and v goes from 0 to x/2:

$$\begin{aligned} \int_0^{40}\int_0^{x/2}0.1v\,dv\,dx &= \int_0^{40}0.0125x^2\,dx \\[4pt] &\approx 266.7 \end{aligned}$$

About 267 cubic metres.

(c) At L = 2 the 267 cubic metres become only 240, and 26.7 are missing. So the level must be *lower*: more is dug, and less has to be filled. If the level sinks by a small d, the filling gets smaller by about 400d, since the low half has 400 square metres. The digging gets larger by about 400d, and 90 per cent of it counts. So 26.7 = 400d + 360d, and d = 0.035 m. The level is 1.965 m.

**Check.** (b) is a pyramid with a triangular floor of 400 square metres and the height h(40, 20) − 2 = 2 m: ⅓ · 400 · 2 = 266.7. ✓

**Answer:** (a) 2 m, the average. (b) About 267 m³. (c) Lower, by about 3.5 cm.

</details>

**7.** A music app gains 200 new subscribers every month, evenly spread. Of those who joined at some moment, the share $$e^{-u/10}$$ is still there u months later. Everybody pays 9 euros a month, in small daily parts.

- (a) How many subscribers are there after t months? How much has the app taken in after 12 months? Count by *month*.
- (b) Count the same money by *customer*: how much has somebody paid until month 12 who joined at month s?
- (c) How much will those who are there at month 12 still pay in the future, if nobody new comes? Use (b) with a longer time, and compare.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Things arrive one after another and then go on for a while: the triangle 0 ≤ s ≤ t ≤ 12.

(a) From the 200 ds who joined at s, the share $$e^{-(t-s)/10}$$ is left at t:

$$\int_0^t 200\,e^{-(t-s)/10}\,ds = 2000\,\big(1 - e^{-t/10}\big)$$

After 12 months these are 1,398 people. The money is 9 times the integral over t:

$$\begin{aligned} &18000\int_0^{12}\big(1 - e^{-t/10}\big)\,dt \\[4pt] &\quad = 18000\,\big(12 - 10(1 - e^{-1.2})\big) \end{aligned}$$

That is about 90,200 euros.

(b) Somebody who joined at s pays on average

$$\int_s^{12}9\,e^{-(t-s)/10}\,dt = 90\,\big(1 - e^{-(12-s)/10}\big)$$

and 200 times the integral of this over s from 0 to 12 is the same number. The two views are the two orders of one double integral.

(c) Without an end each customer brings 90 euros on average. The 2,400 people who have joined will have paid 216,000 in the end. So 216,000 − 90,200 = 125,800 are still to come. That is 90 euros for each of the 1,398 who are there now. *With this kind of leaving, an old customer is worth as much as a new one.*

**Check.** 1,398 · 90 = 125,820. ✓ (The digits differ because of the rounding.)

**Answer:** (a) 2000(1 − $$e^{-t/10}$$), about 90,200 euros. (b) 90(1 − $$e^{-(12-s)/10}$$). (c) About 125,800 euros.

</details>

**8.** How hard is it to set something turning? Each piece of mass dm at the distance r from the axis counts with r² dm. The sum over the whole body is its **moment of inertia**. A door is 0.9 m wide and 2 m high, has a mass of 30 kg, and is equally thick everywhere.

- (a) Find the moment of inertia about its hinges.
- (b) A revolving door leaf of the same size turns about its own middle line. How much easier is it to set it turning?
- (c) A table top of 1.2 m by 0.8 m and 20 kg turns flat on a disc under its centre. Find its moment of inertia.
- (d) Show: if a body of mass m turns about an axis at the distance p from its centre of mass instead of about the parallel axis through it, mp² is added.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A density times r², added over a rectangle.

(a) The density is 30/(0.9 · 2) = 16.67 kg per square metre. The distance is x, and the height only gives the factor 2:

$$\begin{aligned} \int_0^{0.9}\int_0^2 16.67\,x^2\,dy\,dx &= 33.33\cdot\frac{0.9^3}{3} \\[4pt] &= 8.1 \end{aligned}$$

8.1 kg m². In letters: mb²/3 for the width b.

(b) Now x goes from −0.45 to 0.45, and the result is mb²/12 = 2.025. A quarter. The far edge is only half as far away, and distances count squared.

(c) The squared distance from the centre is x² + y². The integral falls into two parts, one with x² and one with y²: m(a² + b²)/12 = 20 · (1.44 + 0.64)/12 = 3.47 kg m².

(d) Put the centre of mass at the origin and the axis at (p, 0). The squared distance is (x − p)² + y² = x² + y² − 2px + p². Add over all mass: the first two terms give the value for the centre. The third is −2p ∬ x dm = 0, since the centre is at 0. The last is p²m.

**Check.** The door: 2.025 + 30 · 0.45² = 2.025 + 6.075 = 8.1. ✓

**Answer:** (a) 8.1 kg m². (b) Four times as easy, 2.025. (c) 3.47 kg m². (d) See above.

</details>

**9.** A valley is 8 km long and has the shape of a V. At the height z above its bottom it is 4z wide. On a winter day a layer of warm air lies on it like a lid, 300 m above the bottom. Fine dust from stoves and cars collects under the lid, and z metres above the bottom each cubic metre of air holds 60$$e^{-z/200}$$ micrograms.

- (a) How much dust hangs in the valley?
- (b) What is the average value for the air under the lid? Compare it with the air that the people in the village at the bottom breathe.
- (c) Somebody sets up the integral with upright sticks. Write its limits, with x across the valley and y along it.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The density depends on z only. So take slices of which you know the area: level sheets.

(a) The sheet at the height z has the area 8,000 · 4z square metres. So the dust is 8,000 · 60 · 4 times

$$\begin{aligned} \int_0^{300}z\,e^{-z/200}\,dz &= 200^2\,\big(1 - 2.5\,e^{-1.5}\big) \\[4pt] &= 17687 \end{aligned}$$

(by parts, lesson 10.6). That gives 3.40 · 10¹⁰ micrograms, so 34 kg.

(b) The volume is ∫₀³⁰⁰ 32,000z dz = 1.44 · 10⁹ cubic metres. The average is 3.40 · 10¹⁰/1.44 · 10⁹ = 23.6 micrograms per cubic metre. At the bottom there are 60, two and a half times as much. *Most of the air is high up, and most of the people are not.*

(c) Across the valley the ground at x is at z = $$\lvert x\rvert$$/2, since the width 4z reaches from −2z to 2z. The lid is at 300, and the valley is 1,200 m wide there:

$$\int_0^{8000}\int_{-600}^{600}\int_{\lvert x\rvert/2}^{300}60\,e^{-z/200}\,dz\,dx\,dy$$

**Check.** Without any thinning the dust would be 60 · 1.44 · 10⁹ micrograms = 86 kg. With thinning it must be less. ✓

**Answer:** (a) 34 kg. (b) 23.6 against 60. (c) z from $$\lvert x\rvert$$/2 to 300, x from −600 to 600, y from 0 to 8,000.

</details>

**10.** A stone slab for a garden step is a right triangle with the corners (0, 0), (6, 0) and (0, 3), in decimetres. It is a wedge: its thickness is 0.4 + 0.1x decimetres. A cubic decimetre of the stone has 2.7 kg.

- (a) Find its volume and mass.
- (b) A crane is to lift it with a single rope so that it hangs level. Where must the hook be?
- (c) How far is this from the centre of a slab with even thickness?

You may use these integrals over the triangle, or check them first: ∬ x dA = 18, ∬ y dA = 9, ∬ x² dA = 54, ∬ xy dA = 13.5.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Volume, and centre of mass with a density that is not even.

(a) The area is 9. Volume = 0.4 · 9 + 0.1 · 18 = 5.4 cubic decimetres. Mass = 14.6 kg.

(b) The stone balances at the centre of mass. The 2.7 cancels:

$$\begin{aligned} \bar x &= \frac{0.4\cdot 18 + 0.1\cdot 54}{5.4} = \frac{12.6}{5.4} = 2.33 \\[4pt] \bar y &= \frac{0.4\cdot 9 + 0.1\cdot 13.5}{5.4} = \frac{4.95}{5.4} = 0.92 \end{aligned}$$

(c) With even thickness it is (18/9, 9/9) = (2, 1). The hook moves by 0.33 to the thick end and 0.08 towards the edge y = 0. That is about 3.4 cm in all, enough to make the slab tilt.

**Check.** One of the four: ∬ x² dA = ∫₀⁶ x²(3 − x/2) dx = 216 − 162 = 54. ✓

**Answer:** (a) 5.4 dm³ and 14.6 kg. (b) At (2.33, 0.92). (c) About 3.4 cm away.

</details>

### Stretch

**11.** An integral of an integral.

- (a) Show by swapping the order: $$\displaystyle\int_0^x\int_0^s f(t)\,dt\,ds = \int_0^x (x - t)\,f(t)\,dt$$
- (b) Test it with f(t) = 6t.
- (c) What do you get for three integrals, one inside the other? And for n?
- (d) A telephone lies still for 60 seconds. Its sensor reports an acceleration that is wrong by 0.02 m/s², but only during *one* second. How wrong is the place after the minute, if it was the first second? If it was the last?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The region is 0 ≤ t ≤ s ≤ x. Fix t. Then s goes from t to x, and f(t) does not depend on s:

$$\int_0^x\int_t^x f(t)\,ds\,dt = \int_0^x (x - t)\,f(t)\,dt$$

(b) Left: ∫₀ˢ 6t dt = 3s², and ∫₀ˣ 3s² ds = x³. Right: ∫₀ˣ (6xt − 6t²) dt = 3x³ − 2x³ = x³. ✓

(c) Integrate the result once more: ∫₀ˣ∫₀ˢ (s − t)f(t) dt ds. Swap: for fixed t, ∫ₜˣ (s − t) ds = (x − t)²/2. Each further integral raises the power by one and divides by it. So n integrals give

$$\int_0^x\frac{(x - t)^{n-1}}{(n - 1)!}\,f(t)\,dt$$

This is the miss of a Taylor polynomial from lesson 11.7, if f is the n-th derivative of the function that is approximated.

(d) Velocity is one integral, place is two. So an error at the time t counts with the 60 − t seconds that are left. First second: 0.02 · 59.5 = 1.19 m. Last second: 0.02 · 0.5 = 0.01 m.

**Check.** The first second leaves a speed of 0.02 m/s. In the 59 seconds after it that is 1.18 m, and 0.01 m came during the second itself. ✓

**Answer:** (a) The strip in the direction of s has the length x − t. (c) (x − t)²/2, and in general (x − t)ⁿ⁻¹/(n − 1)!. (d) 1.19 m and 0.01 m.

</details>

**12.** One function, two answers. Take

$$f(x, y) = \frac{x^2 - y^2}{(x^2 + y^2)^2}$$

on the square from 0 to 1 in both directions.

- (a) Show that f = ∂/∂y of y/(x² + y²). Then calculate the integral with dy inside.
- (b) Calculate it with dx inside. Use what happens to f when x and y are exchanged.
- (c) The two results differ. Which condition is broken, and where in the square?
- (d) The same thing without calculus: on each day n somebody borrows one euro and pays back the euro of the day before. Add up all payments, first loan by loan, then day by day.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By the quotient rule the derivative is (x² + y² − 2y²)/(x² + y²)² = f. So for x > 0

$$\int_0^1 f\,dy = \frac{1}{x^2 + 1}, \qquad \int_0^1\frac{dx}{1 + x^2} = \frac\pi4$$

(b) Exchanging x and y changes the sign of f. So the other order gives −π/4.

(c) f is not continuous at the corner (0, 0). Near it f is huge, positive below the diagonal and negative above it. It has both signs, and the integral of its size is infinite: on the part below the diagonal alone ∫₀ˣ f dy = 1/(2x), and ∫ dx/(2x) from 0 has no finite value. The result depends on the way in which the two infinite parts are allowed to cancel.

(d) Loan by loan: each loan is +1 on its day and −1 on the next. Each gives 0, so the sum is 0. Day by day: day 1 is +1. Each later day is +1 − 1 = 0. The sum is 1. Both are right. Each loan is paid back, and yet somebody has a euro in the hand on every evening for ever.

**Check.** In a finite world the paradox disappears: if the borrowing stops after 100 days, the last euro is paid back on day 101, and the days add up to 0 as well. ✓

**Answer:** (a) π/4. (b) −π/4. (c) f has both signs, and the integral of its size is infinite, because of the corner at 0. (d) 0 and 1.

</details>

**13.** Random portions. A bucket holds 1 litre. You pour in portions, each of a random size between 0 and 1 litre, all sizes equally likely. How many portions does it take on average until it runs over?

- (a) How likely is it that two portions still fit? Draw the region in the unit square.
- (b) Three portions: this is the volume of the corner x + y + z ≤ 1 of the unit cube. Find it.
- (c) Show that n portions fit with the chance 1/n!.
- (d) Let N be the number of the portion that makes the bucket run over. N is the number of all n = 0, 1, 2, … for which n portions still fit. Use this to find the average of N.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x + y ≤ 1 is the triangle under the diagonal: ½.

(b) By Step 6 with a = b = c = 1: 1/6.

(c) Ask a little more: let Vₙ(t) be the volume of all n portions with a sum of at most t, for t between 0 and 1. V₁(t) = t. If the last portion is s, the others must fit into t − s:

$$\begin{aligned} V_n(t) &= \int_0^t V_{n-1}(t - s)\,ds \\[4pt] &= \int_0^t V_{n-1}(u)\,du \end{aligned}$$

So each step integrates once: t, t²/2, t³/6, and in general tⁿ/n!. At t = 1 it is 1/n!.

(d) N = 4 means: 0, 1, 2 and 3 portions fit, and 4 do not. These are four numbers n. So N counts the n for which n portions fit, and its average is the sum of the chances that n portions fit:

$$1 + 1 + \frac12 + \frac16 + \frac1{24} + \cdots = e$$

On average it takes 2.718 portions.

**Check.** It cannot be below 2, since the first portion always fits. With portions of exactly ½ litre it would take 3 to run over. ✓

**Answer:** (a) ½. (b) 1/6. (c) 1/n!. (d) e. The code section lets you try it.

</details>

## In a paper

Paul Viola and Michael Jones, "Rapid Object Detection using a Boosted Cascade of Simple Features", presented at the conference on Computer Vision and Pattern Recognition in 2001. After it, small cameras began to draw a frame around every face. The heart of the method is Step 7 of this lesson.

**The problem.** A face can be anywhere in the picture and of any size. So a program has to look at a great many small windows. For their test with 130 pictures the authors count 75,081,800 of them. The number of operations for one window decides whether this takes a second or an hour.

**What is measured.** Not single points of the picture, but differences between the brightness of whole rectangles:

> The value of a two-rectangle feature is the difference between the sum of the pixels within two rectangular regions.

The first one that their program chose by itself compares the strip across the eyes with the strip below it. "The feature capitalizes on the observation that the eye region is often darker than the cheeks."

**The trick.** Adding up thousands of pixels for each rectangle would be slow. So they do it once, for all rectangles from the upper left corner. They call this the **integral image**:

> The integral image at location x, y contains the sum of the pixels above and to the left of x, y, inclusive

$$ii(x, y) = \sum_{x'\le x,\;y'\le y}i(x', y')$$

This is F(a, b) from Step 7, for cells instead of a smooth load, and with y counted downwards. And then, about four numbered corners of a rectangle D, "The sum within D can be computed as 4 + 1 − (2 + 3)."

**Work it.** Here is a tiny picture with 4 rows and 6 columns. Large numbers are bright.

$$\begin{array}{rrrrrr} 7 & 8 & 7 & 9 & 8 & 7 \\ 2 & 1 & 3 & 2 & 1 & 2 \\ 8 & 9 & 8 & 7 & 9 & 8 \\ 9 & 7 & 8 & 9 & 8 & 9 \end{array}$$

Three questions about it:

- (a) Build the first three rows of the integral image.
- (b) The feature: the four middle cells of row 3 minus the four middle cells of row 2. Find it from the integral image. How many entries do you have to look up?
- (c) How many would it be for two rectangles of 100 by 100 cells?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Add along the row, and add what stands above:

$$\begin{array}{rrrrrr} 7 & 15 & 22 & 31 & 39 & 46 \\ 9 & 18 & 28 & 39 & 48 & 57 \\ 17 & 35 & 53 & 71 & 89 & 106 \end{array}$$

(b) Row 2, columns 2 to 5: whole minus above minus left plus corner, 48 − 39 − 9 + 7 = 7. Row 3: 89 − 48 − 17 + 9 = 33. The feature is 33 − 7 = 26. Directly: 1 + 3 + 2 + 1 = 7 and 9 + 8 + 7 + 9 = 33. ✓

The entries 48 and 9 were used by both rectangles. So there are 6 different entries, as the paper says: "six array references".

(c) Also 6. Without the table it would be 20,000 additions.

{% include figure.html name="di-face" caption="The two rectangles of the feature share two corners. Six entries of the table are enough, for rectangles of any size." %}

</details>

**Count along.** The window has 24 by 24 pixels. How many such features are there? Take two equal cells side by side, each w wide and h high. The pair is 2w wide, and it has 25 − 2w places from left to right. Over all w from 1 to 12 that is 23 + 21 + ⋯ + 1 = 144. From top to bottom h goes from 1 to 24, with 25 − h places: 300. Together 144 · 300 = 43,200. And 43,200 again for two cells on top of each other. In the same way 27,600 for three side by side, 27,600 for three on top of each other, and 144 · 144 = 20,736 for the pattern of four. The sum is 162,336.

**What came out.** On a computer of that time the detector needed about 0.067 seconds for a picture of 384 by 288 pixels. This was, in their comparison, about 15 times as fast as the fastest detector before. The second half of the reason is a chain of tests. Most windows are thrown out by the first or second of them, and on average only ten features are calculated for a window.

**Read closely.** Three lines of this famous paper do not fit, and you can find all three.

*The number of features.* The paper says "over 180,000". With the shapes that it describes, the count above gives 162,336 at most. In the longer version of 2004 the same sentence says "160,000".

*The variance.* To correct for dark and bright pictures they divide by the standard deviation σ in the window, and write: "Recall that σ² = m² − (1/N) Σ x²", where m is the mean of the N pixels x. Try it with two pixels, 1 and 3. The mean is 2 and m² = 4. The mean of the squares is 5. So σ² would be −1. A square cannot be negative: the two terms are exchanged. It must be the mean of the squares minus the square of the mean, 5 − 4 = 1. The version of 2004 has the same slip.

*The row that is a column.* The integral image is built in one pass by s(x, y) = s(x, y − 1) + i(x, y) and ii(x, y) = ii(x − 1, y) + s(x, y). The text calls s "the cumulative row sum". But in s the letter x stands still and y grows. With x to the right and y downwards, as in the definition, that is a sum down a *column*. The result is right all the same, and by now you know why: *the order of the two sums does not matter.*

**Four things for a reader.** First, look for the old idea under the new name. An integral image is a double integral with moving corners. Second, put two small numbers into every formula that a paper asks you to "recall". Third, if a paper counts something, count along. Fourth, a slip in a formula says little about the method. The program of the authors worked.

## In code

Optional. Nothing later depends on it.

The function `double` adds in strips, with limits that may depend on the outer letter. `block` is the rule of the four corners.

```python
import math


def double(f, a, b, low, high, n=400):
    """Add f over the region: outer letter from a to b,
    inner letter from low(outer) to high(outer)."""
    total = 0.0
    dx = (b - a) / n
    for i in range(n):
        x = a + (i + 0.5) * dx
        start, end = low(x), high(x)
        dy = (end - start) / n
        strip = sum(f(x, start + (j + 0.5) * dy) for j in range(n))
        total += strip * dy * dx
    return total


def collect(picture):
    """The integral image, with an extra row and column of zeros."""
    rows, cols = len(picture), len(picture[0])
    I = [[0] * (cols + 1) for _ in range(rows + 1)]
    for r in range(rows):
        line = 0
        for c in range(cols):
            line += picture[r][c]
            I[r + 1][c + 1] = I[r][c + 1] + line
    return I


def block(I, top, left, height, width):
    """The sum over a rectangle, from four entries."""
    r, c = top + height, left + width
    return I[r][c] - I[top][c] - I[r][left] + I[top][left]


def count(w, h, size=24):
    """How many features of w by h equal cells fit in a window?"""
    wide = sum(size - k * w + 1 for k in range(1, size // w + 1))
    high = sum(size - k * h + 1 for k in range(1, size // h + 1))
    return wide * high


if __name__ == "__main__":
    q = lambda x, y: 60 + 5 * x * y
    flipped = lambda y, x: q(x, y)
    print("roof, strips along y:  ", end="")
    print(f"{double(q, 0, 6, lambda x: 0, lambda x: 4):9.3f}")
    print("roof, strips along x:  ", end="")
    print(f"{double(flipped, 0, 4, lambda y: 0, lambda y: 6):9.3f}")
    print("canopy, strips along y:", end="")
    print(f"{double(q, 0, 6, lambda x: 0, lambda x: 2 * x / 3):9.3f}")
    print("canopy, strips along x:", end="")
    print(f"{double(flipped, 0, 4, lambda y: 1.5 * y, lambda y: 6):9.3f}")
    bell = lambda x, y: math.exp(y * y)
    print("exp(y^2) on the triangle:", end="")
    print(f"{double(bell, 0, 1, lambda x: x, lambda x: 1):8.4f}", end="")
    print(f"   by hand {(math.e - 1) / 2:.4f}")

    picture = [
        [7, 8, 7, 9, 8, 7],
        [2, 1, 3, 2, 1, 2],
        [8, 9, 8, 7, 9, 8],
        [9, 7, 8, 9, 8, 9],
    ]
    I = collect(picture)
    print("integral image:")
    for row in I[1:]:
        print("  ", *(f"{v:4d}" for v in row[1:]))
    dark, light = block(I, 1, 1, 1, 4), block(I, 2, 1, 1, 4)
    print("row of the eyes", dark, " cheeks", light, " feature", light - dark)

    kinds = {"2 side by side": (2, 1), "2 on top": (1, 2),
             "3 side by side": (3, 1), "3 on top": (1, 3), "4": (2, 2)}
    for name, (w, h) in kinds.items():
        print(f"{name:15s}{count(w, h):7d}")
    print(f"{'together':15s}{sum(count(*k) for k in kinds.values()):7d}")
```

It prints:

```text
roof, strips along y:   2160.000
roof, strips along x:   2160.000
canopy, strips along y: 1079.999
canopy, strips along x: 1080.001
exp(y^2) on the triangle:  0.8591   by hand 0.8591
integral image:
      7   15   22   31   39   46
      9   18   28   39   48   57
     17   35   53   71   89  106
     26   51   77  104  130  156
row of the eyes 7  cheeks 33  feature 26
2 side by side   43200
2 on top         43200
3 side by side   27600
3 on top         27600
4                20736
together        162336
```

**Your turn.** Test Problem 13. Pour random portions into a bucket until it runs over, a great many times. How many portions does it take on average, and how often do two or three portions still fit?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random

random.seed(4)
runs = 200000
portions, two, three = 0, 0, 0
for _ in range(runs):
    level, n = 0.0, 0
    while level <= 1:
        level += random.random()
        n += 1
    portions += n
    two += n > 2
    three += n > 3
print(f"average number of portions {portions / runs:.3f}  e = {math.e:.3f}")
print(f"two still fit   {two / runs:.3f}  1/2 = 0.500")
print(f"three still fit {three / runs:.3f}  1/6 = {1 / 6:.3f}")
```

```text
average number of portions 2.717  e = 2.718
two still fit   0.498  1/2 = 0.500
three still fit 0.166  1/6 = 0.167
```

</details>
