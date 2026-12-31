---
title: "The Definite Integral"
description: "The sums of the last lesson come closer and closer to something. To what? Two crews fill the same hollow with gravel, one measures it in columns and the other in layers, and both sums run towards one number. You learn to define that number, to write it with the sign that every paper uses and to read the sign aloud, to know which functions have such a number and which do not, to get it from a triangle, a circle or a mirror without any limit, and to use the few rules that it obeys. You also learn the rule that it does not obey, which costs one family two euros a day."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/integral-calculus/adding-up-change/
  - /math/limits-and-continuity/the-exact-definition/
  - /math/advanced-algebra/sums-worth-knowing/
  - /math/advanced-algebra/infinite-geometric-series/
next:
  - /math/integral-calculus/the-fundamental-theorem-of-calculus/
---

## The problem

Behind a house the ground falls away from the edge of the terrace. At a distance of x metres it lies x²/12 metres lower. A wall has been built at 6 metres, where the hollow is 3 metres deep, and now the hollow is to be filled with gravel up to the level of the terrace. It is 5 metres long. How much gravel has to be ordered?

Everybody agrees on the plan: find the area of the cross-section and multiply by 5.

- **Ana** goes along with a measuring rod. Every metre she takes the depth: 0, 0.083, 0.333, 0.75, 1.333, 2.083 and 3. With slanting roofs, or floors in this case, she gets 6.08 square metres.
- **Ben** will do the filling, and one fills in *layers* and stamps down each one. So he measures how wide the hollow is at every metre of depth: 6, 2.536, 1.101 and 0. He gets 6.64 square metres.
- **Chen** remembers a rule of Archimedes for such a shape: a third of the box around it. The box is 6 by 3, so the hollow has 6 square metres.
- **The gravel dealer:** "I deliver what you order. But what are you all measuring? If you measure again every ten centimetres, you will have two new numbers. Is there one that is *right*?"

This is a better question than it sounds. In the last lesson every sum was compared with a true value that came from somewhere else, from the position of a ship. Here is no ship. There are only sums, one for every way of cutting. If there is a right number, it has to come out of the sums themselves.

There is one, and it is Chen's. At the end of this lesson you can say what it is the value *of*, and you can get 6 out of Ben's layers too.

{% include figure.html name="di-terrace" caption="One hollow, cut in two ways. Left: Ana's columns, one for each metre of distance. Right: Ben's layers, one for each metre of depth." %}

## Building the idea

### Step 1: Two walls that leave room for one number

Take Ana's columns. The depth grows with x, so in each piece the smallest depth is at its left end and the largest at its right end. Columns with the smallest depth stay inside the hollow. Columns with the largest depth stick out of it. With n pieces, the cut number k is at 6k/n, and the depth there is (6k/n)²/12 = 3k²/n². Times the width 6/n that makes 18k²/n³. The upper sum adds this up for k from 1 to n, the lower sum for k from 0 to n − 1. The sum of the squares from [lesson 5.3](/math/advanced-algebra/sums-worth-knowing/) turns both into formulas:

$$\begin{aligned} \text{lower}_n &= 6\left(1 - \tfrac1n\right)\left(1 - \tfrac1{2n}\right) \\[4pt] \text{upper}_n &= 6\left(1 + \tfrac1n\right)\left(1 + \tfrac1{2n}\right) \end{aligned}$$

| pieces | lower | upper |
| --- | --- | --- |
| 6 | 4.583 | 7.583 |
| 60 | 5.851 | 6.151 |
| 600 | 5.985 | 6.015 |
| 6,000 | 5.9985 | 6.0015 |

Whatever the area of the hollow is, no lower sum may be larger and no upper sum smaller. And the walls come as close to each other as you like. So there is room for exactly one number between them. It cannot be 5.999, because some lower sum is larger. It cannot be 6.001, because some upper sum is smaller. It is 6.

Turn that round, and you have a definition. You do not need to know beforehand what "area" is.

> The **definite integral** of f from a to b is the one number that is at least as large as every lower sum and at most as large as every upper sum. If there is only one such number, f is called **integrable** from a to b.

A **lower sum** takes the smallest value of f in each piece, an **upper sum** the largest. (A function with jumps may come as close as you like to a value in a piece and not reach it. Then take the least upper bound of [lesson 8.9](/math/limits-and-continuity/what-the-real-numbers-guarantee/) for the largest value, and the greatest lower bound for the smallest.) The pieces do not have to be equal.

{% include figure.html name="di-squeeze" caption="The hollow turned over, so that depth points up. With 6 pieces and with 24. The dark part is certainly inside, the light blocks are the doubt. All the blocks together fit into one column, as wide as one piece." %}

### Step 2: The sign, and how to read it

The number is written like this:

$$\int_0^6 \frac{x^2}{12}\,dx = 6$$

Read it aloud: "the integral from 0 to 6 of x squared over 12, d x". The sign was made by Leibniz. It is a long S, for *summa*. Each part has a counterpart in the sums of lesson 10.1:

| in the sum | in the integral |
| --- | --- |
| add up over all pieces | $$\displaystyle\int$$ |
| from the first piece to the last | 0 below, 6 above |
| the height, taken in the piece | $$\tfrac{x^2}{12}$$ |
| times the width of the piece | dx |

So the integral is *not* a new operation with a mysterious ending. It is a sum of products, height times width, driven to its limit. Four things follow from that.

- **It has a unit:** the unit of f times the unit of x. Here metres times metres. In a paper this is the fastest check there is.
- **The dx is not decoration.** It says which letter runs, and it carries the unit of the width. In $$\displaystyle\int_0^6 k x^2\,dx$$ the letter k stands still.
- **It is a number.** After the adding up no x is left. The letter inside is only a name for the place, so $$\displaystyle\int_0^6 \tfrac{x^2}{12}\,dx$$ and $$\displaystyle\int_0^6 \tfrac{t^2}{12}\,dt$$ are the same number, as $$\sum k^2$$ and $$\sum j^2$$ are. Such a letter is called a **dummy variable**.
- **The two numbers at the sign are its limits**, the lower limit 0 and the upper limit 6. This word has nothing to do with the limits of Stage 8. They are just the ends of the stretch. The function between the sign and the dx is called the **integrand**.

### Step 3: Every way of cutting leads to it

Ana reads at the left end, somebody else in the middle, a third person cuts unequal pieces and reads wherever they like. A sum with one reading in each piece is a Riemann sum. In each piece the reading lies between the smallest and the largest value. So *every* Riemann sum lies between the lower and the upper sum that belong to its cuts. If these close in on one number, all Riemann sums are dragged along.

With the words of [lesson 8.8](/math/limits-and-continuity/the-exact-definition/):

> For every tolerance ε there is a width δ such that every Riemann sum whose pieces are all shorter than δ lies within ε of the integral.

That is the form you will find in most books. It says "all pieces shorter than δ" and not "many pieces". A million cuts in the left half and none in the right half are no use.

{% include viz.html type="function-plot" family="cuts" caption="Random cuts, and in each piece a random place for the reading. Press the deal slider for a new choice. With few pieces the sum jumps about. With many it hardly moves, although nothing was chosen with care." %}

What about Ben? His cuts are not cuts of the x axis at all. In the depth y the ground is at $$x = \sqrt{12y}$$, so a layer at this depth reaches from there to the wall and is $$6 - \sqrt{12y}$$ long. His sums go to another integral:

$$\int_0^3 \left(6 - \sqrt{12y}\right) dy$$

It has another function, other limits and another letter. But it measures the same hollow. Lower sums of columns and lower sums of layers are both made of blocks that lie *inside* the hollow, and upper sums cover it. So a lower sum of one kind can never be larger than an upper sum of the other kind. The two numbers must be the same, 6. With 300 layers, Ben has 6.001.

Keep this trick in mind. The integral of a root is hard to get at from its own sums. Turn the picture on its side, and it becomes the integral of a square.

### Step 4: Who has an integral, and who does not

The blocks between the walls have to vanish. When do they?

**A continuous function on a closed stretch has one, always.** It changes only a little inside a short piece, and "short" can be chosen for the whole stretch at once. The next section turns this into a proof.

**A function with a few jumps has one too.** At a jump of the size J, the piece that contains it leaves a block of the height J, however narrow the piece is. But its *area* is J times the width, and that goes to 0. A price list with steps, a lamp that is switched on and off: no trouble at all. It does not even matter which value the function takes at the jump itself, because one single place has no width.

**A function that jumps everywhere has none.** Let f be 1 at every fraction and 0 at every other number. Each piece, as short as you like, contains both kinds. So every lower sum is 0 and every upper sum is the full length. Between them there is room for any number, and so there is no integral in the sense of this lesson. With readings at fractions you get one answer, with readings at $$\sqrt2$$, $$\sqrt3$$ and their relatives another.

**A function without a ceiling has none.** For 1/x from 0 to 1 the first piece contains values as large as you like, so there is no upper sum. Lesson 10.10 finds a way to give some of these a value all the same.

{% include figure.html name="di-who" caption="Left: at a jump the doubt is one narrow block, and it dies out with the width. Middle: a function that is 1 at the fractions and 0 elsewhere. The doubt fills the whole box, however fine the cuts are. Right: near 0 there is no highest value." %}

### Step 5: Areas with a sign, and the ones that you know already

Where f is below the axis, height times width is negative. So the integral counts area above the axis with a plus and area below with a minus. It is the net change of lesson 10.1. If you want the area as a painter wants it, integrate $$\lvert f\rvert$$.

Many integrals can be had without any limit, because the shape is known:

$$\begin{aligned} \int_a^b c\,dx &= c\,(b - a) \\[4pt] \int_a^b x\,dx &= \frac{b^2 - a^2}{2} \\[4pt] \int_{-r}^{r} \sqrt{r^2 - x^2}\,dx &= \frac{\pi r^2}{2} \end{aligned}$$

A box, a trapezoid, a half disc. Look for them first. $$\displaystyle\int_0^{10} (x - 4)\,dx$$ is a triangle of 8 below the axis and one of 18 above it, so it is 10.

There is one more family, and the next section derives it: for every power p that is not negative,

$$\int_0^b x^p\,dx = \frac{b^{p+1}}{p+1}$$

For p = 1 it is the triangle, for p = 2 it is the third of the box, for $$p = \tfrac12$$ it is two thirds of the box. In general the curve $$x^p$$ takes the share $$\tfrac{1}{p+1}$$ of its box.

{% include figure.html name="di-signed" caption="The integral of a curve made of a line, a half circle and a line. Three known shapes, one of them below the axis." %}

### Step 6: The rules, and why each one is plain

All of these are true for sums, and the limit keeps them.

$$\begin{aligned} \int_a^b \bigl(f + g\bigr)\,dx &= \int_a^b f\,dx + \int_a^b g\,dx \\[4pt] \int_a^b c\,f\,dx &= c\int_a^b f\,dx \\[4pt] \int_a^b f\,dx + \int_b^c f\,dx &= \int_a^c f\,dx \end{aligned}$$

In words: columns on top of columns, every column c times as high, one stretch after the other. The third rule suggests what to do when the limits stand the wrong way round. If you go from a to b and then back to a, you have been nowhere. So one agrees that

$$\int_a^a f\,dx = 0, \qquad \int_b^a f\,dx = -\int_a^b f\,dx$$

The widths are negative when you walk to the left. With this, the third rule holds for *any* order of a, b and c.

**Comparing.** If f ≤ g everywhere on the stretch, then the integral of f is at most the integral of g. In particular, if f lies between m and M, then

$$m\,(b - a) \;\le\; \int_a^b f\,dx \;\le\; M\,(b - a)$$

This is the rule for a quick estimate, and it needs no formula for the integral. It holds for a < b. With the limits the other way round both sides change their sign, and "at most" becomes "at least". And from $$-\lvert f\rvert \le f \le \lvert f\rvert$$ follows $$\left\lvert\int f\,dx\right\rvert \le \int \lvert f\rvert\,dx$$: the net change is never larger than the total.

**Mirrors.** From −a to a, an odd function has the integral 0, because the two halves cancel. An even function has twice the integral of the right half. Look for this *before* you compute. It often saves the whole calculation.

**Shifting and stretching.** A picture that is moved to the right keeps its area if the limits move with it. A picture that is c times as wide has c times the area:

$$\begin{aligned} \int_{a+s}^{b+s} f(x - s)\,dx &= \int_a^b f(x)\,dx \\[4pt] \int_{ca}^{cb} f\!\left(\tfrac xc\right) dx &= c\int_a^b f(x)\,dx \end{aligned}$$

{% include figure.html name="di-rules" caption="Six rules as pictures: one stretch after the other, columns on columns, an even function, an odd function, a shift, and a function held between a floor and a ceiling." %}

**There is no rule for a product.** The integral of f · g is not the product of the integrals. The units alone say so: metres would come in twice. Example 3 shows what this mistake costs in money. There is none for a quotient or for a root either.

### Step 7: The level that does the same

Pour the area below a curve into a box with the same width, and let it settle. At which height does it stand? At

$$\frac{1}{b - a}\int_a^b f(x)\,dx$$

That is the **mean value** of f on the stretch. For the hollow it is 6/6 = 1 metre: the gravel would fill a trench with a flat floor 1 metre deep. By the comparison rule the mean lies between the smallest and the largest value. And if f is continuous, it takes every value in between ([lesson 8.7](/math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/)). So there is a place c with

$$\int_a^b f(x)\,dx = f(c)\,(b - a)$$

One single column does the work of the whole integral, if you know where to read. For the hollow, c²/12 = 1 gives c = 3.46 metres. The next lesson leans on this line, and lesson 10.12 is about means.

## Where the formula comes from

**Why a continuous function always has an integral.** Take a continuous f on the closed stretch from a to b. Two walls have to be brought within ε of each other, for any ε that somebody names.

The largest and the smallest value in a piece exist, because a continuous function on a closed stretch takes both ([lesson 8.9](/math/limits-and-continuity/what-the-real-numbers-guarantee/)). Call their difference the swing of the piece. The same lesson says something stronger. There is *one* δ that works everywhere: two places closer than δ have values closer than $$\tfrac{\varepsilon}{b - a}$$. (This is called uniform continuity, and it needs the closed stretch. The function 1/x from 0 to 1 does not have it.)

Now cut into pieces shorter than δ. In each of them the swing is less than $$\tfrac{\varepsilon}{b - a}$$. So

$$\begin{aligned} \text{upper} - \text{lower} &= \sum (\text{swing}) \cdot (\text{width}) \\[4pt] &< \frac{\varepsilon}{b - a} \sum (\text{width}) = \varepsilon \end{aligned}$$

because the widths add up to b − a. That closes the gap.

Is there a number between all lower and all upper sums? Every lower sum is at most as large as every upper sum, even if the two have different cuts: put both sets of cuts together, and the lower sum can only have grown and the upper sum only shrunk. So the lower sums have a ceiling, and by the axiom of lesson 8.9 a smallest ceiling. That number is the integral. There is not a second one, because the gap goes below every ε.

**All powers at once.** To integrate $$x^p$$ with equal pieces you need a formula for $$1^p + 2^p + \dots + n^p$$, a new one for each p, and for the root there is none. In the middle of the seventeenth century Pierre de Fermat found a cut that needs no such formula. He let the pieces shrink towards 0 *in a fixed proportion*. Take a number q a little below 1 and cut at

$$b,\quad bq,\quad bq^2,\quad bq^3,\quad \dots$$

These cuts never reach 0, so there are infinitely many pieces. That is no trouble. If you stop after m of them, one piece is left, from 0 to $$bq^m$$. Its column is at most $$(bq^m)^p$$ high, so it is worth at most $$(bq^m)^{p+1}$$, and that goes to 0 as m grows. A geometric series adds all the others. The piece from $$bq^{k+1}$$ to $$bq^k$$ has the width $$bq^k(1 - q)$$, and at its right end the height $$(bq^k)^p$$. So the column is worth

$$b^p q^{kp} \cdot b q^k (1 - q) = b^{p+1}(1 - q)\,\bigl(q^{p+1}\bigr)^k$$

From one column to the next there is a constant factor, $$q^{p+1}$$. By [lesson 5.4](/math/advanced-algebra/infinite-geometric-series/) all columns together make

$$\text{upper} = b^{p+1}\,\frac{1 - q}{1 - q^{p+1}}$$

Now let q go to 1, which makes all the pieces narrow. The fraction reads 0/0. Turn it over, and it is the slope of a chord:

$$\frac{1 - q^{p+1}}{1 - q} \;\longrightarrow\; p + 1$$

This is the derivative of $$q^{p+1}$$ at q = 1, by the power rule of [lesson 9.3](/math/differential-calculus/powers-multiples-and-sums/). The lower sum takes the height at the left end, which is $$q^p$$ times as much, and this factor goes to 1. Both walls go to the same number, and

> $$\int_0^b x^p\,dx = \frac{b^{p+1}}{p+1} \qquad (p \ge 0)$$

Now Ben's layers. $$\sqrt{12y} = \sqrt{12}\,y^{1/2}$$, so $$\displaystyle\int_0^3 \sqrt{12y}\,dy = \sqrt{12} \cdot \tfrac23 \cdot 3^{3/2} = \tfrac23\sqrt{324} = 12$$, and 18 − 12 = 6. ✓

{% include figure.html name="di-fermat" caption="Fermat's cut for a square root, with q = 0.8. Each column is narrower and lower than the one to its right, always by the same factors, so their areas form a geometric series." %}

Look at what happened in the last step. A *derivative* turned up in the middle of an area. It was not invited. The next lesson shows that this is no accident.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Two staircases, one inside and one outside. Shrink the widths. If the walls close, what is left between them is the integral. Every rule is a sentence about columns, and if a sentence is not true for columns, like the one about products, it is not true for integrals.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A blanket for the pool

An open-air pool is kept at 26 °C through the summer. The air around it is warmest in the afternoon and coldest at 4 o'clock in the morning. On a typical day the air temperature s hours after 4 o'clock is

$$14 - 6\cos\frac{\pi s}{12}$$

degrees. The pool loses heat in proportion to the difference between water and air, 3.75 kilowatts for each degree. A blanket that is rolled out at night would save 2.5 of these 3.75. It could lie on the water from 22 o'clock until 10 in the morning, when the pool opens. It costs 15,000 euros, the season has 120 days, and a kilowatt-hour of heat costs 10 cents.

**Asked.** (a) How much heat does the pool lose in a day without the blanket? (b) How much does the blanket save in a night? Nobody in the office knows a formula for the area under a cosine. (c) After how many seasons has it paid for itself?

**Plan.** The loss is a rate, so the total is an integral. The difference in degrees is 12 plus a cosine. Take the two parts separately. For the whole day the cosine makes one full wave, and that is a case for symmetry. For the night it makes a hump, and there walls will do.

**Work.** (a) The difference between water and air is

$$\begin{aligned} D(s) &= 26 - \left(14 - 6\cos\tfrac{\pi s}{12}\right) \\[4pt] &= 12 + 6\cos\tfrac{\pi s}{12} \end{aligned}$$

Over 24 hours the cosine has as much area below the axis as above it, so its integral is 0. What is left is the constant:

$$\int_0^{24} D\,ds = 12 \cdot 24 = 288$$

The unit is degrees times hours. Times 3.75 kilowatts per degree this makes 1,080 kilowatt-hours a day.

(b) The night runs from s = −6 to s = 6. The constant gives 12 · 12 = 144. The hump gives 6 times

$$C = \int_{-6}^{6} \cos\tfrac{\pi s}{12}\,ds$$

The hump starts at 0, rises to 1 and goes back to 0, and it bends like a dome. So two chords, from the ends to the top, stay below it. They make a triangle with the area ½ · 12 · 1 = 6. And the tangents at s = −3 and s = 3 stay above it. By lesson 10.1 they have the area of two flat columns with the height of the hump at these places, cos 45° = 0.7071. That is 12 · 0.7071 = 8.485. So

$$6 < C < 8.49$$

The night has between 144 + 36 = 180 and 144 + 50.94 = 194.94 degree-hours. The blanket saves 2.5 kilowatts for each degree, and so between 450 and 488 kilowatt-hours.

(c) A night saves between 45.00 and 48.80 euros, a season between 5,400 and 5,856. The blanket has paid for itself after 15,000/5,856 = 2.6 seasons at the earliest and 15,000/5,400 = 2.8 at the latest. In the third summer, in any case.

**Close.** Divide the degree-hours by the twelve hours: the mean difference in the night lies between 180/12 = 15 and 194.94/12 = 16.2 degrees. It has to lie between the 12 degrees at 22 o'clock and the 18 at 4 o'clock, and under a dome nearer to the 18. ✓ And the night takes more than half of the daily 1,080 kilowatt-hours, because it is the cold half. It takes at most 3.75 · 194.94 = 731, about two thirds. ✓

The exact value of C is 24/π = 7.64, and you will find it in two lines in the next lesson. The decision did not need it. It needed a guarantee, and that came from a triangle and two tangents.

{% include figure.html name="di-pool" caption="Left: water minus air over a day, around the level 12. The two shaded parts are equal, so they cancel. Right: the hump of the night between a triangle and two flat columns." %}

### Example 2: Your move. A jump on a force plate

In a sports laboratory a jumper stands on a plate that measures the force of the feet on the ground. Standing still, the jumper presses with 700 newtons, the weight. Then the knees bend, the legs push, and the feet leave the plate. The readings in newtons, with straight lines between them:

| s | 0 | 0.15 | 0.30 | 0.45 | 0.60 | 0.70 |
| --- | --- | --- | --- | --- | --- | --- |
| N | 700 | 350 | 700 | 1,650 | 1,500 | 0 |

The force that is left after the weight, times the time, is what gives the body its speed: the integral of (force − 700) from 0 to 0.70 is mass times take-off speed. The mass is 700/9.8 = 71.43 kilograms.

- (a) From 0 to 0.30 the plate shows less than the weight. What does the negative area mean?
- (b) Find the integral of force − 700 from 0 to 0.70.
- (c) Find the take-off speed and the height of the jump, v²/(2 · 9.8).
- (d) Suppose that the plate had an offset. It shows 10 newtons too little all the time, so the list would begin with 690. The laboratory does not notice, and still subtracts the 700 that it knows from a bathroom scale. How much height is lost?

<details class="check" markdown="1">
<summary>Part (a): the negative area</summary>

The body is held up by less than its weight, so it starts to fall. The knees bend. The area is negative, and so is the speed at 0.30 seconds: downwards.

</details>

<details class="check" markdown="1">
<summary>Part (b): the integral</summary>

Subtract 700 from every reading: 0, −350, 0, 950, 800, −700. Now add trapezoids and triangles.

| from | to | area |
| --- | --- | --- |
| 0 | 0.30 | −½ · 0.30 · 350 = −52.5 |
| 0.30 | 0.45 | ½ · 0.15 · 950 = 71.25 |
| 0.45 | 0.60 | 0.15 · 875 = 131.25 |
| 0.60 | 0.70 | 0.10 · 50 = 5 |

In the last piece the line crosses the axis. The mean of 800 and −700 is 50, and the signs take care of the rest. Together: 155 newton-seconds.

</details>

<details class="check" markdown="1">
<summary>Part (c): speed and height</summary>

v = 155/71.43 = 2.17 metres per second. The height is 2.17²/19.6 = 0.240 metres, so 24 centimetres.

</details>

<details class="check" markdown="1">
<summary>Part (d): the offset</summary>

An offset of −10 newtons over 0.70 seconds takes away 7 newton-seconds. Then v = 148/71.43 = 2.072 and the height is 0.219 metres. Two centimetres are missing, nearly a tenth of the jump, from an error of a seventieth in the force.

The careful laboratory takes the mean of the plate while the person stands still and subtracts *that*, not the weight from the bathroom scale. Then the offset cancels in every piece.

</details>

**Close.** The area above the line has to pay for the area below it first. That is why the net 155 is so much smaller than the 224 above the line. And no formula for the force was needed. The integral of a list of readings with straight lines between them is a sum of trapezoids, exactly.

{% include figure.html name="di-plate" caption="The force on the plate. The level line is the weight. The area below it makes the body fall, the area above it stops the fall and then throws it up." %}

### Example 3: Off the usual path. The price of the evening

A family changes to an electricity contract with a price that depends on the hour. The supplier writes: *"Last month the average price was 30 cents, exactly as in your old contract. For you nothing changes."* At the end of the month the bill is almost half as high again as before.

Here is a typical day. P is the power that the house draws in kilowatts, p the price in euros for a kilowatt-hour.

| hours | length | p | P |
| --- | --- | --- | --- |
| 0 to 6 | 6 | 0.10 | 0.2 |
| 6 to 17 | 11 | 0.30 | 0.4 |
| 17 to 21 | 4 | 0.60 | 2.0 |
| 21 to 24 | 3 | 0.30 | 0.6 |

**Asked.** (a) Check the supplier's sentence. (b) What does the day cost? (c) What is the family's own average price? (d) What does it save to charge a bicycle battery with 2 kilowatt-hours after midnight and not in the evening?

**Plan.** The cost runs up at the rate p · P, euros per hour. So the cost of the day is the integral of the product.

**The wrong turn.** "Energy is the integral of P, and the average of p is known. So: energy times average price."

$$15.4 \cdot 0.30 = 4.62 \text{ euros}$$

**Work.** (a) The integral of p over the day is 6 · 0.10 + 11 · 0.30 + 4 · 0.60 + 3 · 0.30 = 7.20, and divided by 24 hours that is 0.30. The supplier has told the truth. The energy is 1.2 + 4.4 + 8.0 + 1.8 = 15.4 kilowatt-hours. So the old contract cost 4.62 euros a day.

(b) The product first, then the sum:

$$\begin{aligned} \int_0^{24} p\,P\,dt &= 0.12 + 1.32 + 4.80 + 0.54 \\ &= 6.78 \end{aligned}$$

That is 2.16 euros more, every day.

(c) 6.78/15.4 = 0.44 euros for a kilowatt-hour. The average of the supplier gives every *hour* the same weight. The family's average gives every *kilowatt-hour* the same weight, and more than half of these are bought in the four dearest hours.

(d) 2 · (0.60 − 0.10) = 1.00 euro each time.

**How to notice.** There are three signs. The units: ∫p dt has the unit euros times hours per kilowatt-hour, and nobody has a use for that. An extreme case: if the family used electricity only between 17 and 21 o'clock, each kilowatt-hour would cost 60 cents, whatever the average says. And the question "when would it be right?": the integral of a product is the product of one mean and the other integral if one of the two is *constant*. If both are high at the same hours, the true cost is larger than that. If one is high when the other is low, it is smaller.

**Close.** The three numbers 0.30, 0.44 and 0.60 are all "the price of electricity". Before you use a mean of somebody else, ask what it was weighted with. The same trap lies between the average speed of the wind and its average force, and between the average class size that a school reports and the one that its pupils sit in.

{% include figure.html name="di-tariff" caption="Price above, power below, and the cost per hour as their product at the bottom. The cost is made in the evening, where both are high." %}

## What people get wrong

**Multiplying integrals.** ∫fg is not ∫f · ∫g, and not mean times integral either. **How to notice:** put f = g = 1 on a stretch of the length 2. The left side is 2, the right side is 4. Mean times integral passes this test. For that one take f = g = x from 0 to 1: the left side is ⅓, and mean times integral is ½ · ½ = ¼.

**Taking the integral for the area when the curve goes below the axis.** $$\displaystyle\int_0^{2\pi}\sin x\,dx = 0$$, and nobody would paint that with an empty tin. **How to notice:** find the zeros of f before you integrate. If there is one inside the stretch, decide which question was asked.

**Leaving out the dx.** It seems harmless, until there are two letters or a change of unit. **How to notice:** check the unit of the result. Without the width it is the unit of the height.

**Carrying the letter out of the integral.** "∫ x² dx from 0 to 3 is x³/3." **How to notice:** the result of a definite integral contains only the limits and the constants. If the running letter is still there, something is not finished.

**Using symmetry with limits that are not symmetric.** An odd function gives 0 from −a to a, and not from 0 to a or from −1 to 3. **How to notice:** fold the x axis at 0. The two ends of the stretch must fall on each other.

**Moving the limits without moving the function.** The integral of $$\sqrt{x}$$ from 1 to 4 is not that of $$\sqrt x$$ from 0 to 3. **How to notice:** step by step, the root is higher on the way from 1 to 4 than on the way from 0 to 3, so by comparison the two cannot be equal.

**Forgetting to flip the sign.** If the limits are exchanged, the sign changes. **How to notice:** for a positive function and a lower limit *above* the upper one, the integral must be negative.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find these without any limit, from a sketch.

- (a) $$\displaystyle\int_{2}^{7} 3\,dx$$
- (b) $$\displaystyle\int_{-3}^{5} (2x - 4)\,dx$$
- (c) $$\displaystyle\int_{-4}^{4} \sqrt{16 - x^2}\,dx$$
- (d) $$\displaystyle\int_{-2}^{3} \lvert x\rvert\,dx$$
- (e) $$\displaystyle\int_{0}^{3} \sqrt{9 - x^2}\,dx + \int_3^0 \sqrt{9 - x^2}\,dx$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A box, 5 wide and 3 high: 15.

(b) The line is 0 at x = 2. On the left there is a triangle below the axis, 5 wide and 10 deep: −25. On the right there is one above it, 3 wide and 6 high: 9. Together −16.

(c) y = √(16 − x²) is the upper half of the circle with the radius 4. Half of 16π is 8π = 25.13.

(d) Two triangles, both above the axis: ½ · 2 · 2 + ½ · 3 · 3 = 6.5.

(e) The second integral goes back over the same stretch. The sum is 0. There is nothing to compute.

**Check.** For (b) with the rules: 2 · (25 − 9)/2 − 4 · 8 = 16 − 32 = −16. ✓

**Answer:** (a) 15 (b) −16 (c) 8π ≈ 25.13 (d) 6.5 (e) 0

</details>

**2.** It is known that $$\displaystyle\int_0^4 f\,dx = 10$$, $$\displaystyle\int_0^9 f\,dx = 4$$ and $$\displaystyle\int_0^9 g\,dx = -3$$. Find each of these, or say why it cannot be found.

- (a) $$\displaystyle\int_4^9 f\,dx$$
- (b) $$\displaystyle\int_9^4 f\,dx$$
- (c) $$\displaystyle\int_0^9 (2f - 5g)\,dx$$
- (d) $$\displaystyle\int_0^9 (f + 1)\,dx$$
- (e) $$\displaystyle\int_0^9 f\,g\,dx$$
- (f) What does (a) tell you about the sign of f?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The two stretches from 0 to 4 and from 4 to 9 make up the whole: 10 + ? = 4, so −6.

(b) The other way round: 6.

(c) 2 · 4 − 5 · (−3) = 23.

(d) 4 + 1 · 9 = 13. The 1 is a column of its own, 9 wide.

(e) It cannot be found. There is no rule for products, and different f and g with the same integrals give different results.

(f) f is negative somewhere between 4 and 9. If it were never negative there, its integral could not be. It need not be negative everywhere.

**Check.** An example with the given values: f = 2.5 up to 4 and −1.2 after it. Then the integral from 0 to 9 is 10 − 6 = 4. ✓

**Answer:** (a) −6 (b) 6 (c) 23 (d) 13 (e) Cannot be found. (f) It is negative somewhere between 4 and 9.

</details>

**3.** Each of these is the limit of a Riemann sum as n goes to infinity. Write the integral, and give its value if this lesson knows it.

- (a) $$\displaystyle\sum_{k=1}^{n} \left(\frac kn\right)^4 \cdot \frac1n$$
- (b) $$\displaystyle\sum_{k=1}^{n} \sqrt{\frac{9k}{n}} \cdot \frac9n$$
- (c) $$\displaystyle\frac{1^3 + 2^3 + \dots + n^3}{n^4}$$
- (d) $$\displaystyle\sum_{k=1}^{n} \frac{n}{n^2 + k^2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

Look for the width first. It is the factor that goes to 0 like 1/n. Then see what the running place is.

(a) The width is 1/n and the place is k/n, from 0 to 1. So it is $$\displaystyle\int_0^1 x^4\,dx = \tfrac15$$.

(b) The width is 9/n and the place is 9k/n, from 0 to 9: $$\displaystyle\int_0^9 \sqrt x\,dx = \tfrac23 \cdot 27 = 18$$.

(c) Take 1/n out as the width. What is left is k³/n³: $$\displaystyle\int_0^1 x^3\,dx = \tfrac14$$.

(d) There is no width in sight. Divide the top and the bottom by n²:

$$\frac{n}{n^2 + k^2} = \frac{1}{1 + (k/n)^2} \cdot \frac1n$$

So it is $$\displaystyle\int_0^1 \frac{1}{1 + x^2}\,dx$$. This lesson has no value for it. The next one has: it is π/4.

**Check.** (c) by lesson 5.3: the sum of the cubes is n²(n + 1)²/4, divided by n⁴ that is ¼(1 + 1/n)², which goes to ¼. ✓ For (d) with n = 100 the sum is 0.7829, and π/4 = 0.7854. ✓

**Answer:** (a) $$\int_0^1 x^4\,dx = \tfrac15$$ (b) $$\int_0^9 \sqrt x\,dx = 18$$ (c) $$\int_0^1 x^3\,dx = \tfrac14$$ (d) $$\int_0^1 \tfrac{1}{1 + x^2}\,dx$$

</details>

**4.** Which of these have an integral from 0 to 1 in the sense of this lesson? For those that have one, give its value if you can.

- (a) f(x) = 5 for x = ½, and 0 everywhere else
- (b) f(x) = 1/√x for x > 0, and f(0) = 0
- (c) f(x) = 0 for x < ⅓, and 6 for x ≥ ⅓
- (d) f(x) = x at every fraction, and 0 at every other number
- (e) f(x) = sin(1/x) for x > 0, and f(0) = 0

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes, 0. All lower sums are 0. The upper sum has at most two columns that are not empty, and their area is at most 5 times two widths.

(b) No. Near 0 the function has no ceiling, so there is no upper sum.

(c) Yes. One jump does no harm. The value is 6 · ⅔ = 4.

(d) No. In each piece the smallest value is 0, because every piece contains numbers that are not fractions. The largest is as good as the right end. So the lower sums are 0, and the upper sums go to ½.

(e) Yes, although the function swings infinitely often near 0. It stays between −1 and 1. Take one piece from 0 to a small number s. It is worth a doubt of at most 2s. On the rest, from s to 1, the function is continuous, and there the walls close. So the doubt as a whole can be made as small as you like. The value is about 0.504, but no formula of this lesson gives it.

**Check.** The difference between (b) and (e) is not how wild the function is. It is whether it has a ceiling and a floor.

**Answer:** (a) Yes, 0. (b) No, there is no upper sum. (c) Yes, 4. (d) No. (e) Yes.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) If $$\int_a^b f\,dx = 0$$, then f is 0 on the whole stretch.
- (b) If f ≥ 0 is continuous and its integral is 0, then f is 0 on the whole stretch.
- (c) If the integral of f is larger than that of g, then f is larger than g everywhere.
- (d) $$\int_{-1}^{1} x^3 \cos x\,dx = 0$$
- (e) If f has the mean value 5 on a stretch and is continuous, then it is 5 somewhere.
- (f) The mean value of f on [0, 10] is the mean of its mean values on [0, 2] and on [2, 10].

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. f(x) = x from −1 to 1.

(b) True. Suppose that f is positive at one place, with the value v. Because f is continuous, it is above v/2 on a short piece around this place. That piece alone gives a lower sum above 0, and nothing negative can make up for it.

(c) False. From 0 to 1 take f = 10 up to 0.2 and 0 after it, and g = 1. The integrals are 2 and 1, and yet f is smaller than g on four fifths of the way.

(d) True. x³ is odd and cos x is even, so the product is odd: it changes its sign when x does. And the limits are symmetric.

(e) True, by Step 7.

(f) False. The second stretch is four times as long and must count four times. For f = 0 up to 2 and f = 10 after it, the mean is 8 and not 5.

**Check.** For (b) the word "continuous" matters. The function of Problem 4 (a) is not 0 everywhere, and its integral is 0.

**Answer:** (a) False. (b) True. (c) False. (d) True. (e) True. (f) False.

</details>

### In the wild

**6.** A small river carries 20 cubic metres per second. After a storm the flow rises along a straight line to 140 within 6 hours and falls back to 20 within the next 15 hours.

- (a) How much water does the storm add to the usual flow?
- (b) The bed can carry 80 cubic metres per second. Everything above that is led into a basin beside the river. How large must the basin be?
- (c) 80 is halfway between 20 and 140. Why is the answer to (b) a quarter of the answer to (a) and not a half?
- (d) The peak of the next storm may be a tenth higher above the usual flow, with the same times. By how many per cent must the basin be larger?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Above the level 20 there is a triangle, 21 hours wide and 120 high. An hour has 3,600 seconds:

$$\tfrac12 \cdot 21 \cdot 3{,}600 \cdot 120 = 4{,}536{,}000 \text{ m}^3$$

(b) What goes into the basin is the integral of (flow − 80), but only where that is positive. This is the tip of the triangle. The tip is 60 high, half of the whole, and so it is also half as wide, 10.5 hours: ½ · 10.5 · 3,600 · 60 = 1,134,000 cubic metres.

(c) Cutting at half the height halves both the height and the width. ½ · ½ = ¼. The threshold cuts off the wide foot of the flood, and there is most of the water.

(d) The peak is now 132 above the usual flow, and the tip is 72 high. The whole triangle is still 21 hours wide, so the tip is 72/132 · 21 = 11.45 hours wide. Its volume is ½ · 11.4545 · 3,600 · 72 = 1,484,500 cubic metres. That is 31 per cent more. A tenth more flood needs nearly a third more basin.

{% include figure.html name="di-flood" caption="The flood. Above the capacity of the bed only the tip is left, half as high and half as wide as the whole." %}

**Check.** In (d) the ratio is (72/60)² · (120/132) = 1.44 · 0.909 = 1.309. ✓

**Answer:** (a) 4.54 million cubic metres. (b) 1.13 million cubic metres. (c) The tip has half the height and half the width. (d) By 31 per cent.

</details>

**7.** A telephone hotline has forgotten to store how long each caller waited. It only has a graph of how many callers were *still waiting* after t minutes, as a share of all callers: all of them at 0, 70 per cent at 2 minutes, 40 at 5, 20 at 10, 5 at 20 and none at 30.

- (a) Draw 10 callers as 10 bars on top of each other, each as long as the waiting time, the longest at the bottom. How can you read "the share that is still waiting after t minutes" off this picture?
- (b) Show from the picture: the mean waiting time is the area below the curve of those still waiting.
- (c) Estimate the mean waiting time, with straight lines between the readings.
- (d) The manager says: "Half of our callers wait less than four minutes, so the mean is about four minutes." Compare.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Draw a vertical line at t. It meets exactly those bars that are longer than t. Their number divided by 10 is the share.

(b) The area of all bars is the sum of the waiting times, if each bar is 1 high. If each bar is 1/10 high, the area is the sum divided by 10, and that is the mean. The outline of the pile is the curve of the share. So the mean is

$$\int_0^{30} S(t)\,dt$$

with S for the share. The callers are the layers of the picture, and the minutes are its columns. It is the hollow of Ana and Ben again.

(c) The means of the pieces are 0.85, 0.55, 0.30, 0.125 and 0.025, with the widths 2, 3, 5, 10 and 10:

$$\begin{aligned} 1.70 + 1.65 + 1.50 &+ 1.25 + 0.25 \\ &= 6.35 \text{ minutes} \end{aligned}$$

(d) The straight line from 70 to 40 per cent passes 50 per cent at 4 minutes. So the sentence about the half is right. But the mean is 6.35 minutes, more than half as long again. The few who wait for a quarter of an hour or longer pull the mean up and leave the middle caller where they are.

{% include figure.html name="di-wait" caption="Left: ten callers as bars, the longest at the bottom. Their outline is the curve of those still waiting. Right: the curve of the hotline. The area below it is the mean waiting time." %}

**Check.** If everybody waited exactly 6 minutes, S would be 1 up to 6 and then 0. The area is 6. ✓

**Answer:** (a) Count the bars that a vertical line at t meets. (b) Bars of the height 1/10 have the mean as their total area. (c) About 6.35 minutes. (d) The middle caller waits 4 minutes, the mean is 6.35.

</details>

**8.** A bakery's oven is heated from 20 °C. Its temperature after t minutes is $$20 + 24\sqrt{t}$$ degrees, for the first 64 minutes.

- (a) What is the temperature at the beginning, after 16 minutes and after 64 minutes?
- (b) Find the mean temperature over the 64 minutes.
- (c) A trainee takes the mean of the first and the last temperature. By how much is that wrong, and could you have known the side without a calculation?
- (d) After how many minutes does the oven have its mean temperature?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 20, 20 + 96 = 116 and 20 + 192 = 212 °C.

(b) The root takes two thirds of its box: $$\displaystyle\int_0^{64} \sqrt t\,dt = \tfrac23 \cdot 64 \cdot 8 = \tfrac{1024}{3}$$. So

$$\begin{aligned} \int_0^{64} \left(20 + 24\sqrt t\right) dt &= 1{,}280 + 8{,}192 \\ &= 9{,}472 \end{aligned}$$

Divided by 64 minutes: 148 °C.

(c) (20 + 212)/2 = 116, which is 32 degrees too low. The curve is a dome, so the chord runs below it.

(d) $$24\sqrt t = 128$$ gives t = (16/3)² = 28.4 minutes, well before the middle of the time.

**Check.** The mean of the root over its box is ⅔ of the last value: 20 + ⅔ · 192 = 148. ✓

**Answer:** (a) 20, 116 and 212 °C. (b) 148 °C. (c) 32 degrees too low, because the curve bends like a dome. (d) After 28.4 minutes.

</details>

**9.** An online helper has answered four questions. Three of the answers are wrong. Find them without computing the right value first, and name the rule that was broken. Then give the right value where this lesson allows it.

- (a) "$$\int_{-3}^{3} x^2\,dx = 0$$, because the limits are symmetric."
- (b) "$$\int_0^2 x \cdot x\,dx = \int_0^2 x\,dx \cdot \int_0^2 x\,dx = 2 \cdot 2 = 4$$"
- (c) "$$\int_1^4 \sqrt x\,dx = \int_0^3 \sqrt x\,dx$$, because both stretches are 3 long."
- (d) "$$\int_0^1 e^{-x^2}\,dx$$ lies between 0.36 and 1."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x² is positive everywhere except at 0, so its integral cannot be 0. Symmetric limits give 0 for *odd* functions, and x² is even. Right: 2 · 27/3 = 18.

(b) There is no rule for products. On this stretch x² is at most 4, so its integral is at most 8, and that does not show the mistake. But x² bends below the chord, which is 2x, so the integral is less than the 4 of the triangle. Right: 8/3.

(c) A shift moves the function too. On the way from 1 to 4 the root is everywhere larger than on the way from 0 to 3. Right: ⅔ · 8 − ⅔ · 1 = 14/3 = 4.67. The other one is ⅔ · 3√3 = 3.46.

(d) Right. The function falls from 1 to $$e^{-1} = 0.368$$, so the integral lies between these two. The value is 0.747. No formula with the functions of Stage 9 gives it, and lesson 10.14 comes back to it.

**Check.** For (d) with the last lesson's sums: two pieces with a slanting roof give 0.731, and a midpoint sum gives 0.755. ✓

**Answer:** (a) Wrong, 18. (b) Wrong, 8/3. (c) Wrong, 14/3. (d) Right.

</details>

**10.** Economists put all people of a country in a row, from the poorest to the richest. L(x) is the share of the total income that goes to the poorest share x. If all earned the same, L(x) = x. The **Gini coefficient** G is twice the area between that diagonal and the curve L.

In a small country the five fifths of the people, from poor to rich, get 4, 12, 20, 28 and 36 per cent of the income.

- (a) Give L at 0, 0.2, 0.4, 0.6, 0.8 and 1.
- (b) Find G from the table, with straight lines between the points. Is this too small or too large?
- (c) The points lie exactly on L(x) = x². Find G for this curve.
- (d) Find G for $$L(x) = x^p$$ with p ≥ 1. Which p gives G = 0.5? Which share do the richest tenth get then?
- (e) Two countries have the same G. Do the poorest fifth get the same share in both?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Add up from the left: 0, 0.04, 0.16, 0.36, 0.64 and 1.

(b) The trapezoid sum of L is 0.2 · (0.04 + 0.16 + 0.36 + 0.64 + 0.5) = 0.34. The area between is 0.5 − 0.34 = 0.16, and G = 0.32. A curve L always bends like a bowl, because the people are sorted: each further person adds at least as much as the one before. So the chords run above it, the area of L comes out too large, and G too *small*. A table with few groups hides the inequality within the groups.

(c) $$\int_0^1 x^2\,dx = \tfrac13$$, so G = 2 · (½ − ⅓) = ⅓ = 0.333.

(d) $$G = 1 - \dfrac{2}{p+1} = \dfrac{p - 1}{p + 1}$$. For G = 0.5 we need p = 3. Then the poorest nine tenths get 0.9³ = 0.729, and the richest tenth gets 27.1 per cent.

(e) No. One number cannot hold a whole curve. Example: in the first country four fifths of the people share 50 per cent of the income equally and the rest share the other 50. In the second, 30 per cent have nothing, and all others earn the same. Both have G = 0.3, as you can check with triangles. In the second the poorest fifth get nothing, in the first they get 12.5 per cent.

{% include figure.html name="di-gini" caption="Left: the curve x² with the five pieces of the table. The chords cut off a part of the area. Right: two countries with the same coefficient 0.3 and different curves." %}

**Check.** For (e): the first curve goes through (0.8, 0.5). The area below it is ½ · 0.8 · 0.5 + 0.2 · 0.75 = 0.35, so G = 1 − 0.70 = 0.3. The second starts at (0.3, 0): ½ · 0.7 · 1 = 0.35. ✓

**Answer:** (a) 0, 0.04, 0.16, 0.36, 0.64, 1. (b) 0.32, too small. (c) ⅓. (d) (p − 1)/(p + 1), p = 3, 27.1 per cent. (e) No.

</details>

### Stretch

**11.** The integral of $$e^x$$ from a to b, straight from the sum.

- (a) Write the left sum with n equal pieces of the width h. Take $$e^a h$$ out of it. What kind of sum is left?
- (b) Add it up and show that the left sum is $$\left(e^b - e^a\right)\dfrac{h}{e^h - 1}$$.
- (c) What happens to the last fraction as h goes to 0? What is the integral?
- (d) How far is the left sum off for a = 0, b = 1 and 10 pieces? Compare with the end correction of Problem 13 in lesson 10.1.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\displaystyle\sum_{k=0}^{n-1} e^{a + kh}\,h = e^a h \sum_{k=0}^{n-1} \left(e^h\right)^k$$, a geometric sum with the ratio $$e^h$$.

(b) By lesson 5.2 it is $$\dfrac{e^{nh} - 1}{e^h - 1}$$. And nh = b − a, so

$$e^a h\,\frac{e^{b - a} - 1}{e^h - 1} = \left(e^b - e^a\right)\frac{h}{e^h - 1}$$

(c) $$\tfrac{e^h - 1}{h}$$ is the slope of the chord of $$e^x$$ at 0, and it goes to 1 ([lesson 9.6](/math/differential-calculus/exponentials-and-logarithms/)). So the fraction goes to 1 and

$$\int_a^b e^x\,dx = e^b - e^a$$

(d) h = 0.1 and $$\tfrac{0.1}{e^{0.1} - 1} = 0.950833$$. The left sum is 1.718282 · 0.950833 = 1.633799, too small by 0.0845. The end correction says (h/2)(f(b) − f(a)) = 0.05 · 1.718282 = 0.0859.

**Check.** The function rises, so the left sum has to be too small. ✓

**Answer:** (a) A geometric sum. (b) See the solution. (c) It goes to 1, and the integral is $$e^b - e^a$$. (d) By 0.0845. The correction says 0.0859.

</details>

**12.** A function with infinitely many jumps that has an integral all the same. Let f(x) = 1/q if x is the fraction p/q in lowest terms, and f(x) = 0 if x is not a fraction. Look at x from 0 to 1.

- (a) Give f(½), f(⅔), f(0.4), f(√½), f(0) = f(0/1) and f(1).
- (b) How many places are there with f(x) ≥ ¼? List them.
- (c) Choose a tolerance ε. Show that there are only finitely many places with f(x) > ε/2.
- (d) Put a very short piece around each of these places. Show that the upper sum can be made smaller than ε. What is the integral?
- (e) The function that is 1 at *every* fraction has no integral. What is the difference?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ½, ⅓, f(0.4) = f(2/5) = ⅕, 0, 1 and 1.

(b) The bottom may be 1, 2, 3 or 4: the places are 0, 1, ½, ⅓, ⅔, ¼ and ¾. Seven places.

(c) f(x) > ε/2 means q < 2/ε. For each such q there are at most q + 1 fractions between 0 and 1. That is a finite number, however large it may be. Call it m.

(d) Put a piece of a width below $$\tfrac{\varepsilon}{2m}$$ around each of the m places. The function is at most 1 there, so these pieces give less than m · $$\tfrac{\varepsilon}{2m}$$ = ε/2. In all other pieces f is at most ε/2, and their widths add up to at most 1. That gives at most ε/2 more. So the upper sum is below ε. Every lower sum is 0, because each piece contains numbers that are not fractions. So the integral is 0.

(e) Both functions jump at every fraction. But here only finitely many jumps are higher than any given size, and these can be fenced in by pieces of almost no width. In the other function *all* jumps have the height 1, and they are everywhere.

**Check.** For ε = ½ the places with f > ¼ are 0, 1, ½, ⅓ and ⅔, so m = 5, and pieces of the width 0.04 give 5 · 0.04 + ¼ = 0.45 < ½. ✓

**Answer:** (a) ½, ⅓, ⅕, 0, 1, 1. (b) Seven: 0, 1, ½, ⅓, ⅔, ¼, ¾. (c) Only bottoms q < 2/ε come into question. (d) It is 0. (e) Here only finitely many jumps are higher than any given size.

</details>

**13.** A toothpick on a wooden floor. The boards are d wide, the toothpick is as long as the boards are wide, and you throw it on the floor. How likely is it to lie across a joint between two boards?

- (a) Let θ be the angle between the toothpick and the joints, from 0 to π. Show that it covers a strip of the height d · sin θ, measured across the boards. So with this angle it crosses a joint with the probability sin θ.
- (b) All angles are equally likely. Explain why the probability is the mean value of sin θ from 0 to π.
- (c) To find the integral of the sine, use a sum that comes out of the last problems of [lesson 6.8](/math/trigonometry/angle-sums/): $$\displaystyle\sum_{k=1}^{n-1} \sin\frac{k\pi}{n} = \cot\frac{\pi}{2n}$$. Write the sum for n equal pieces and find its limit.
- (d) What is the probability? What could you measure with 1,000 toothpicks?
- (e) What changes for a toothpick that is half as long?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The toothpick is the long side of a right triangle, and the side across the boards is d · sin θ. Its lower end lies somewhere on a board, and every place is equally likely. It reaches the next joint if the distance from the lower end to that joint is less than d · sin θ. This distance is between 0 and d, so the probability is d · sin θ divided by d.

(b) Cut the angles into n equal pieces. Each piece has the probability 1/n, and in it the chance of a crossing is about sin θ. Adding up: $$\sum \sin\theta_k \cdot \tfrac1n$$, which is a Riemann sum for $$\tfrac1\pi\displaystyle\int_0^\pi \sin\theta\,d\theta$$.

(c) The sum with the width π/n is

$$\frac{\pi}{n}\cot\frac{\pi}{2n} = 2 \cdot \frac{u}{\tan u} \quad\text{with } u = \frac{\pi}{2n}$$

For a small u the tangent is as good as u ([lesson 6.14](/math/trigonometry/small-angles/)), so the limit is 2:

$$\int_0^\pi \sin\theta\,d\theta = 2$$

(d) 2/π = 0.6366, nearly two throws in three. Turn it round, and you can measure π: with N throws and K crossings, π is about 2N/K. With 1,000 throws the count will scatter by about 15 around 637, so π comes out right to about 0.07. It is the worst way to compute π and the best way to believe that chance and area belong together.

(e) The strip is half as high, so all probabilities are halved: 1/π = 0.318.

{% include figure.html name="di-needle" caption="Left: a toothpick and the strip that it covers across the boards. Right: every throw is a point in this box, with its angle and the distance to the next joint. The throws below the curve cross a joint." %}

**Check.** For n = 6 the sum is π/6 · cot 15° = 0.5236 · 3.7321 = 1.954, a little below 2. A trapezoid sum under a dome has to be too small. ✓

**Answer:** (a) See the solution. (b) Equal pieces of the angle have equal probabilities. (c) 2. (d) 2/π = 0.637. You could measure π. (e) It is halved, 1/π.

</details>

## In a paper

Tom Fawcett, "An introduction to ROC analysis", *Pattern Recognition Letters* 27, 2006, pages 861 to 874. It is the usual reference for a number that stands in thousands of papers about tests and classifiers, the **AUC**.

**What is being drawn.** A program gives every patient a score. The higher the score, the more likely the disease. Among 20 patients, 10 are ill, called **p**, and 10 are well, called **n**. Sorted by the score, highest first, the paper's example reads

> p p n p p p n n p n p n p n n n p n p n

Where should one draw the line between "ill" and "well"? Put it above everybody and lower it past one patient after the other. The curve starts at the lower left corner. For each p that you pass, go up by a tenth: one more ill person has been found. For each n, go right by a tenth: one more false alarm. At the end you are in the upper right corner. A perfect score goes straight up and then to the right. A useless one stumbles along the diagonal. The name "ROC" comes from the days of radar.

**One number for the whole curve.** The paper says:

> A common method is to calculate the area under the ROC curve, abbreviated AUC

Work it out in columns. The curve moves to the right only at an n, and the column under this step is as high as the number of p that came before. For the ten n in their order these are 2, 5, 5, 6, 7, 8, 8, 8, 9 and 10, together 68. Each is a tenth wide and counts tenths, so the area is 68/100 = 0.68.

**And in layers.** Each p lifts the curve by a tenth. The layer that it starts reaches from there to the right edge, and it is as long as the number of n that are still to come: 10, 10, 9, 9, 9, 7, 6, 5, 2 and 1. Together 68 again.

{% include figure.html name="di-roc" caption="The curve of the paper's Figure 3. The region below it consists of 68 small squares. Each belongs to one ill person, its row, and one well person, its column, where the ill one has the higher score." %}

**What the area means.** Look at one small square. It lies in the row of some p and in the column of some n. It is below the curve exactly if this p came *before* this n, so if the ill person has the higher score. There are 100 such pairs, and 68 of them are in the right order. So the area is a probability, and the paper states it without a proof:

> the AUC of a classifier is equivalent to the probability that the classifier will rank a randomly chosen positive instance higher than a randomly chosen negative instance.

You have just proved it. It is the hollow of this lesson a third time: one region, cut in columns, in layers and in little squares, and always the same number.

**Work it.**

- (a) What is the area for a perfect score, for one that puts everybody in the wrong order, and for coins that are tossed? The paper says: "no realistic classifier should have an AUC less than 0.5." What would you do with a score that has 0.2?
- (b) All ten p get the score 0.8, five n get 0.8 as well, and five n get 0.3. The patients with equal scores have no order. The paper joins the points before and after such a group by a straight line. Find the area. What does a tie count in the language of pairs?
- (c) The paper also names the Gini coefficient, "which is twice the area between the diagonal and the ROC curve", and quotes "Gini + 1 = 2 · AUC". Show it.
- (d) Two tests both have the area 0.75. The first goes from (0, 0) through (0, 0.5) to (1, 1), the second through (0.5, 1) to (1, 1). For which illness would you take the first, for which the second?
- (e) The paper gives the calculation as a program. It goes down the sorted list and adds a trapezoid whenever the score changes. After the last patient one trapezoid is still missing, from the last point to the corner. For it the program has the line "A ← A + TRAPEZOID_AREA(N, FPprev, N, TPprev)". The first two entries are the horizontal ends, the last two are the heights. FPprev and TPprev are the false alarms and the hits up to the group before the last. P and N are the numbers of ill and of well people. Which letter is wrong? Why does nobody notice it with the paper's own example? What does the program say about a score that gives the same value to all of 10 ill and 90 well people?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1, 0 and about 0.5. A score with 0.2 knows a lot and says it the wrong way round. Turn all its answers over, and it has 0.8.

(b) The group of 0.8 leads from (0, 0) straight to (0.5, 1). Then five n go to the right at the height 1. The area is ½ · 0.5 · 1 + 0.5 · 1 = 0.75. In pairs: of the 100 pairs, 50 are in the right order and 50 are ties. So a tie counts one half. The straight line is the mean of the best and the worst order that the ties could have. It is the trapezoid as the mean of the left and the right sum.

(c) The diagonal has the area ½ below it. So Gini = 2 · (AUC − ½) = 2 · AUC − 1.

(d) The first finds half of the ill without a single false alarm. After that it is no better than coins. Take it when a false alarm is terrible, for example before an operation. The second misses nobody, at the price of raising a false alarm for half of the well. Take it for a first check, when it must not miss anybody and a second test will follow. The two areas are equal, and the two tests are not. By Step 7 the area is a mean: the share of the ill that are found, averaged over all shares of false alarms from 0 to 1. It forgets which share of false alarms you can afford.

(e) The trapezoid ends in the corner, and the corner lies N to the right and **P** high. So the third entry must be P. As printed, the program takes N for the height. In the example there are 10 of each kind, and the two letters have the same value.

With one single score for all 100 people the curve is the diagonal, and the area must be ½. There is only this last trapezoid: 90 wide, with the heights 0 and 90 in place of 0 and 10. That gives 90 · 45/(10 · 90) = 4.5. An area of 4.5 within a square with the area 1.

</details>

**Four things for a reader.**

- **When a paper calls an area a probability, count the squares.** An area in a box is a share of pairs.
- **One area can be cut in several ways.** If a claim is hard to see in columns, look at the layers.
- **A mean over everything is an answer to no particular question.** Before you compare two areas, ask which part of the curve you will ever use.
- **Test a program with unequal numbers.** An example in which two quantities happen to be equal hides every mix-up between them.

## In code

Optional. Nothing later depends on it.

The first function finds the two walls for a function that goes one way, with cuts at random places. The second deals out random readings in the same pieces. It is done once for Ana's columns and once for Ben's layers.

```python
"""Two walls and a random sum for the hollow behind the terrace."""
import math
import random


def cuts(a, b, n):
    """n pieces from a to b, cut at random places."""
    return [a] + sorted(random.uniform(a, b) for _ in range(n - 1)) + [b]


def walls(f, xs):
    """Lower and upper sum, for a function that only rises or only falls."""
    low = high = 0.0
    for u, v in zip(xs, xs[1:]):
        low += min(f(u), f(v)) * (v - u)
        high += max(f(u), f(v)) * (v - u)
    return low, high


def dealt(f, xs):
    """A Riemann sum with a random reading in each piece."""
    return sum(f(random.uniform(u, v)) * (v - u) for u, v in zip(xs, xs[1:]))


def depth(x):
    return x * x / 12


def layer(y):
    return 6 - math.sqrt(12 * y)


if __name__ == "__main__":
    random.seed(10)
    for name, f, b in (("columns", depth, 6), ("layers", layer, 3)):
        print(name)
        for n in (10, 100, 1000, 10000):
            xs = cuts(0, b, n)
            low, high = walls(f, xs)
            print(f"{n:6d} {low:8.4f} {dealt(f, xs):8.4f} {high:8.4f}")
```

```text
columns
    10   4.7405   6.4126   7.4165
   100   5.8302   5.9830   6.1726
  1000   5.9823   6.0010   6.0178
 10000   5.9982   6.0000   6.0018
layers
    10   4.5599   5.2725   7.7089
   100   5.8112   5.9746   6.1986
  1000   5.9824   6.0015   6.0178
 10000   5.9983   6.0000   6.0017
```

The walls close in on 6 from both sides, although the cuts are random and nobody took care that they are equal. The random readings lie between the walls every time. They are far better than the walls guarantee, because too much in one piece makes up for too little in another.

**Your turn.** Write the program of the paper, with the letter corrected. Give it a list of scores and a list of kinds. Test it on the example, on the ties of (b) and on the 100 people with one score. Then count pairs, a tie as one half, and compare.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def area(scores, kinds, printed=False):
    """The area under the ROC curve, by trapezoids."""
    p, n = kinds.count("p"), kinds.count("n")
    hits = alarms = hits0 = alarms0 = total = 0
    last = None
    for s, kind in sorted(zip(scores, kinds), reverse=True):
        if s != last:
            total += (alarms - alarms0) * (hits + hits0) / 2
            last, hits0, alarms0 = s, hits, alarms
        if kind == "p":
            hits += 1
        else:
            alarms += 1
    corner = n if printed else p
    total += (n - alarms0) * (corner + hits0) / 2
    return total / (p * n)


def pairs(scores, kinds):
    ill = [s for s, k in zip(scores, kinds) if k == "p"]
    well = [s for s, k in zip(scores, kinds) if k == "n"]
    good = sum((u > v) + (u == v) / 2 for u in ill for v in well)
    return good / (len(ill) * len(well))


paper = "ppnpppnnpnpnpnnnpnpn"
tests = {
    "the paper's list": (list(range(20, 0, -1)), paper),
    "with ties": ([0.8] * 15 + [0.3] * 5, "p" * 10 + "n" * 10),
    "one score for all": ([0.5] * 100, "p" * 10 + "n" * 90),
}
for name, (scores, kinds) in tests.items():
    print(f"{name:18} {area(scores, kinds):.3f} {pairs(scores, kinds):.3f}")
print("as printed:", area(*tests["one score for all"], printed=True))
```

```text
the paper's list   0.680 0.680
with ties          0.750 0.750
one score for all  0.500 0.500
as printed: 4.5
```

Both ways agree on all three lists. The last line is the program as printed, with N for the height of the corner.

</details>
