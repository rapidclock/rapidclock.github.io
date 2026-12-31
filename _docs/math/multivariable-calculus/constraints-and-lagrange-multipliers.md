---
title: "Constraints and Lagrange Multipliers"
description: "Two exams, 25 hours left, and every hour can be used only once. You learn to find the best place when something is limited: money, time, material, power. The answer comes with a number that most people throw away, and it is the most useful of all, because it says what one more hour is worth. With it you see why the most expensive power plant sets the price for all, why the mean of three thermometers can be worse than one of them, how two factories find the cheapest way without a boss, and why a limit that does not pinch costs nothing. In the paper downhill steps run away from the answer, and one changed sign brings them home."
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/multivariable-calculus/maxima-minima-and-saddles/
  - /math/multivariable-calculus/gradient-and-directional-derivatives/
next:
  - /math/multivariable-calculus/convexity-and-gradient-descent/
---

## The problem

Two exams are close, mathematics and history. There are 25 hours left to study, and no more. From earlier exams the student knows roughly what hours bring: a hours of mathematics give 12√a points, and b hours of history give 16√b.

"History brings more for each hour," says a friend. "Put everything into history." That makes 16 · 5 = 80 points.

"Be fair, take half and half," says another one. That makes 99.

"I can do your washing-up tomorrow," says a third. "That gives you one hour more. How many points is that worth to you?"

Without the limit there would be no question at all: study forever, more is always better. No partial derivative of the points is ever 0. *It is the limit alone that makes the problem.*

**How does one find the best place on a limit? And what is one more hour worth?**

## Building the idea

### Step 1: Move one hour

Take the fair plan, 12.5 hours for each. What would the next hour bring?

$$\frac{\partial P}{\partial a} = \frac{6}{\sqrt a} = 1.70, \qquad \frac{\partial P}{\partial b} = \frac{8}{\sqrt b} = 2.26$$

An hour of mathematics brings 1.70 points, an hour of history 2.26. So move an hour from mathematics to history. It costs 1.70 and brings 2.26, a gain of about half a point. Move another one. The rates come closer: the less mathematics there is, the more its next hour brings, and history gets tired.

When does it stop? *When both rates are equal.* Then moving an hour changes nothing any more, to first order. So

$$\frac{6}{\sqrt a} = \frac{8}{\sqrt b}, \qquad a + b = 25$$

The first equation gives √b : √a = 8 : 6, so b : a = 16 : 9. Together with the 25 hours: a = 9 and b = 16. The points are 12 · 3 + 16 · 4 = 100.

*At the best place, the last hour brings the same everywhere.* If it did not, you would move it.

Look at the first friend's plan with this. All hours in history: the last one brings 8/5 = 1.6 points. The first *minutes* of mathematics would bring far more, since 6/√a is huge for a small a. "More for each hour" was true for the whole, and what counts is the *next* hour.

### Step 2: The line that only touches

Draw the plane of the two letters. The plans with 25 hours lie on the straight line a + b = 25. The lines of equal points are curves, and higher ones lie further out.

{% include figure.html name="lg-hours" caption="Hours for mathematics to the right, for history upwards. The straight line: all plans with 25 hours. The curves: plans with equal points. The curve of 100 points only touches the line, at (9, 16)." %}

Walk along the straight line. As long as it *cuts* a curve, you go over from one level to another, so you can still get higher by walking on. At the best place this is no longer possible. The line cannot cut the curve there. It touches it.

Two curves touch when they have the same direction, and then the arrows that stand at right angles to them have the same direction, too. For the curve of equal points, this arrow is the gradient of P. The straight line is also a line of equal height, namely of g(a, b) = a + b, and its arrow is the gradient of g. So

$$\nabla P = \lambda\,\nabla g$$

for some number λ. For our exams, ∇g = (1, 1), and the equation says: both partial derivatives of P are λ. This is Step 1 again.

In the bakery of lesson 13.1 it was the other way round. The number of cakes was fixed, and the cost was to be small. The cheapest line of equal cost only touched the curve of 72 cakes, at (3, 12). It is the same picture.

### Step 3: The recipe

**Lagrange's method.** To make f largest or smallest on the set g = c, solve

$$\nabla f = \lambda\,\nabla g, \qquad g = c$$

With n letters these are n + 1 equations for n + 1 unknowns: the letters and λ. The number λ is called the **Lagrange multiplier**.

The work is easier if you do it in this order.

1. *Write what is limited as g = c.* Say what the letters and the units are.
2. *Write one equation for each letter,* and get rid of λ: divide two equations by each other, or solve each for λ and set them equal. What is left are the *proportions* of the best plan.
3. *Put the proportions into the limit.* Now the size comes out.
4. *Calculate λ.* It is worth it, as you will see.
5. *Compare.* The recipe finds all places that are flat along the limit: the best one, the worst one, and some that are neither. Look at the values, and at the ends of the set.

In papers all equations are often packed into one function, the **Lagrangian**:

$$L(\mathbf x, \lambda) = f(\mathbf x) - \lambda\,\big(g(\mathbf x) - c\big)$$

Its partial derivatives by the letters of **x** are 0 exactly if ∇f = λ∇g. Its derivative by λ is 0 exactly if g = c. So "all partial derivatives of L are 0" says everything at once. Some authors write + λ instead. Then their λ has the opposite sign.

### Step 4: What the multiplier measures

At the best place, λ = 6/√9 = 8/√16 = 2. The unit is points per hour. Here is the answer for the third friend:

*λ is the value of one more unit of what is limited.* One hour more is worth about 2 points.

Check it. With 26 hours the same proportions give a = 9.36 and b = 16.64, and P = 20√26 = 101.98. ✓

And on which subject should the student spend the extra hour? It does not matter. At the best place each of them brings 2 points for the next hour. (All of it for mathematics: 101.95. All for history: 101.97. The best division: 101.98.)

You have met this number before, under the name shadow price: in lesson 9.11 it was the slope at the end of an interval. Nobody pays it, but it tells you what you should be willing to pay. If someone offers an hour for the price of 3 points, say no.

{% include figure.html name="lg-price" caption="The best number of points for each number of hours. The slope of this curve is the multiplier. At 25 hours it is 2 points for each hour." %}

### Step 5: At most, at least

Real limits are mostly "at most". Suppose the history books are in a library, and only 12 hours are possible there: b ≤ 12. Then the best plan is a = 13, b = 12, with 98.7 points. What are the prices now?

- One more hour altogether would go to mathematics and bring 6/√13 = 1.66 points.
- One more hour *in the library* would bring 8/√12 = 2.31 points in history, and it would be taken from mathematics, which costs 1.66. So the price of the library limit is 2.31 − 1.66 = 0.65.

If the library were open for 20 hours, the best plan would still be 9 and 16. The limit b ≤ 20 does not pinch, and one hour more of it is worth nothing. Its price is 0.

*Each "at most" either pinches, and then it has a price that is not negative, or it does not pinch, and then its price is 0.* There is no third case. (This is for a largest value. If f is a cost and is to be as small as possible, more room can only make the best value smaller. Then the λ of an "at most" is 0 or negative, and −λ is what one more unit saves.) So with several limits you go through the cases: assume which ones pinch, solve, and check whether all prices have the right sign and all limits are kept. In papers you find this as the **KKT conditions**. Karush wrote them down in 1939, in a master's thesis that was never published. Kuhn and Tucker published them in 1951.

With several limits that pinch, the gradient of f is built from all of their gradients:

$$\nabla f = \lambda_1\nabla g_1 + \lambda_2\nabla g_2 + \dots$$

and each λ is the price of its own limit.

### Step 6: Where the recipe says nothing

**Where ∇g is 0.** The recipe assumes that the set g = c is a smooth curve or surface at the place in question. By lesson 13.6 this is so where ∇g is not 0. At a crossing or a tip, the best place can sit without satisfying any equation. Example 3 shows how you can even make this trouble yourself. With two limits there is one more trap: their gradients may lie on one line. Take y = 0 and y − x² = 0. Both are kept only at (0, 0), so this is the best place for f = x. But both gradients are (0, 1) there, and ∇f = (1, 0) cannot be built from them.

**At the ends.** a and b cannot be negative. If the best place lies at a = 0, that is a limit that pinches, with its own price.

**If there is no best place.** The smallest value of x · y on the line x + y = 1 does not exist, since x = 1,000 and y = −999 gives almost minus a million. The recipe finds x = y = ½ all the same. It is the largest value.

{% include viz.html type="function-plot" family="budget" %}

Move the point along the limit until the two arrows lie on one line. Then change the limit, and watch how fast the best value changes.

## Where the formula comes from

**Why the gradients are parallel.** Let **p** be the best place on g = c, with ∇g not 0 there. By lesson 13.6 the set g = c is smooth near **p**. So for each direction **d** at a right angle to ∇g there is a road through **p** that stays on the set and starts in the direction **d**. Along this road, f is a function of one letter and has its largest value inside. So its derivative is 0, and by the chain rule

$$\nabla f\cdot\mathbf d = 0 \quad \text{whenever} \quad \nabla g\cdot\mathbf d = 0$$

Now take the shadow of ∇f on ∇g away: ∇f = λ∇g + **r**, with **r** at a right angle to ∇g (lesson 12.2). Then **r** is one of these directions. So 0 = ∇f · **r** = λ∇g · **r** + **r** · **r** = **r** · **r**. An arrow with the length 0 is no arrow: **r** = 0, and ∇f = λ∇g.

{% include figure.html name="lg-rest" caption="The thick curve is the limit. Left: the gradient of f has a rest r along the curve, so there is something to gain by walking. Right: no rest is left. Both gradients have one direction." %}

The proof tells you how to use a wrong place as well. If **r** is not 0, it points along the limit, and it is the direction in which f rises fastest without breaking the limit.

**Why λ is the price.** Let **x**(c) be the best place for the limit c, and V(c) = f(**x**(c)) the best value. Then g(**x**(c)) = c for all c. Differentiate both by the chain rule:

$$\begin{aligned} \nabla g\cdot\frac{d\mathbf x}{dc} &= 1 \\[4pt] \frac{dV}{dc} = \nabla f\cdot\frac{d\mathbf x}{dc} &= \lambda\,\nabla g\cdot\frac{d\mathbf x}{dc} = \lambda \end{aligned}$$

(This needs that **x**(c) is differentiable. By lesson 13.6 one determinant decides it.) *How* the plan changes is d**x**/dc, and it has dropped out. That is why the extra hour may go anywhere.

**Why the price of "at most" is not negative.** More room cannot make the best plan worse, because the old plan is still allowed. So V does not fall when c grows, and dV/dc ≥ 0. (If V is the smallest cost, "not worse" means "not larger", and dV/dc ≤ 0.)

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Think of moving one unit from here to there. At the best place it must not matter. So for each letter: what the next unit brings, divided by what it uses up of the limit, is the same number. This number is λ, and it is the price of the limit.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Who switches on the expensive plant?

Three power plants serve a region. If they deliver a, b and c megawatts, the fuel costs in euros for each hour are

- A: 20a + 0.05a²
- B: 10b + 0.1b²
- C: 50c + 0.05c²

**Asked.** The region needs 500 megawatts. Who delivers how much? What does one more megawatt cost? And in the evening, at 560?

**Plan.** The sum of the costs is to be smallest, with a + b + c = 500 and no plant below 0. For each plant, what does the *next* megawatt cost? Where plants run, these numbers must be equal.

**Work.** The next megawatt costs 20 + 0.1a, 10 + 0.2b and 50 + 0.1c. Set each of them equal to λ and solve for the power:

$$\begin{aligned} a &= 10\lambda - 200 \\[2pt] b &= 5\lambda - 50 \\[2pt] c &= 10\lambda - 500 \end{aligned}$$

Try with A and B alone: 15λ − 250 = 500, so λ = 50, a = 300 and b = 200. Plant C would cost 50 for its very first megawatt, just as much as the others for their last one. So at 500 it stands still, and is just about to start.

In the evening all three run: 25λ − 750 = 560, so λ = 52.4 and a = 324, b = 212, c = 24.

And at night, with 440 megawatts? A and B: 15λ − 250 = 440, λ = 46, a = 260, b = 180. C costs 50 for its first megawatt, more than 46. It stays off, and "not below 0" pinches. *The equation for c is not satisfied, and it need not be.* For a plant that stands still, it is enough that its first megawatt costs more than λ.

{% include figure.html name="lg-power" caption="What the next megawatt costs, for each plant. A level line at the height of 50 shows how much each one delivers at 500 megawatts. Plant C is just about to start." %}

**Close.** 500 megawatts cost 16,500 euros. If A and B shared equally, 250 each, it would be 16,875. The multiplier is 50 euros for one more megawatt, held for an hour. This is how the price on power markets is made: *the last plant that is needed sets the price for all.* Plant B makes its first megawatt for 10 euros and gets 50. This is not a trick of the owners. If each plant is told only the number 50, and each one runs as long as its next megawatt costs less, exactly the best plan comes out.

### Example 2: Your move. Three thermometers, one number

Three thermometers hang in a cold store. Each shows the true temperature plus a random error of its own. The usual size of the error is 1 degree for the first one and 2 degrees for each of the others. You want one number: u times the first reading, plus v times the second, plus w times the third. The weights must have the sum 1, so that a common reading stays as it is. From lesson 9.9 you know that independent errors add in squares. So the square of the error of your number is

$$E(u, v, w) = u^2 + 4v^2 + 4w^2$$

Do each part before you open it.

- (a) Many people take the mean, ⅓ each. How large is the error then? Compare with the first thermometer alone.
- (b) Write the equations with λ and find the best weights.
- (c) How large is the error now?
- (d) State a rule for any number of instruments with the errors σ₁, σ₂, …
- (e) The three show 18.6, 19.5 and 18.0 degrees. What do you report?

<details class="check" markdown="1">
<summary>Part (a): the mean</summary>

(1 + 4 + 4)/9 = 1. The error is 1 degree, just as large as with the first thermometer alone. The two bad ones have brought nothing. With only slightly worse instruments, the mean of all three would be *worse* than the best one alone.

</details>

<details class="check" markdown="1">
<summary>Part (b): the best weights</summary>

∇g = (1, 1, 1), so 2u = λ, 8v = λ and 8w = λ. Then v = w = u/4, and u + u/4 + u/4 = 1 gives u = ⅔, v = w = ⅙.

</details>

<details class="check" markdown="1">
<summary>Part (c): the error</summary>

4/9 + 4/36 + 4/36 = 6/9 = 0.667. The root is 0.82 degrees. So the two bad thermometers help after all, if they have only a small say.

</details>

<details class="check" markdown="1">
<summary>Part (d): the rule</summary>

2uᵢσᵢ² = λ for each one. So the weights are proportional to 1/σᵢ². *An instrument with twice the error gets a quarter of the say.* The best E is 1 divided by the sum of all 1/σᵢ², here 1/(1 + ¼ + ¼) = ⅔. This rule is used wherever results of different quality are put together: in the satellite navigation of a phone, in medicine when many studies are combined, and in physics.

</details>

<details class="check" markdown="1">
<summary>Part (e): the report</summary>

⅔ · 18.6 + ⅙ · 19.5 + ⅙ · 18.0 = 12.4 + 3.25 + 3.0 = 18.65 degrees, with an error of about 0.8.

**Check.** Move a little weight from the first to the second: u = 0.65, v = 0.183, w = 0.167. E = 0.4225 + 0.1340 + 0.1116 = 0.668. A little more than 0.667. ✓

</details>

### Example 3: Off the usual path. The limit that was squared

A student writes the plan for the exams into a program: make 12√a + 16√b as large as possible with a + b = 25. "I write the limit as (a + b − 25)² = 0," says the student. "It is the same condition, and it can never become negative, which looks safer."

**Asked.** What does the recipe find now?

**The wrong turn.** "With g = (a + b − 25)² the gradient is 2(a + b − 25) in both letters. On the limit the bracket is 0, so ∇g = (0, 0). The equation ∇P = λ∇g becomes 6/√a = 0. This has no solution. So there is no best plan."

**What went wrong.** There is a best plan, 9 and 16, as before. The set of all allowed plans has not changed at all. But the *function* that describes it has no slope there. It lies at the bottom of a valley, and its gradient does not know in which direction the limit runs. The recipe needs an arrow at a right angle to the limit, and here there is none.

**How to notice.** A solver reports that λ becomes larger and larger and does not settle. Or on paper: an equation comes out in which λ stands beside a 0. Always check: is ∇g different from 0 on the limit?

**The right way.** Write the limit so that g goes *through* the value c, with different signs on the two sides: a + b − 25. Then ∇g = (1, 1).

And if the set itself has a tip, no other description helps. Take the smallest x on the curve y² = x³. The curve lives only where x ≥ 0, so the smallest x is 0, in the tip. The gradient of f = x is (1, 0). The gradient of g = y² − x³ at the tip is (0, 0). No λ exists. *So add all points of the limit with ∇g = 0 to your list, and look at them one by one.*

**Close.** The square does have its place. If you add C · (a + b − 25)² to the cost, breaking the limit becomes expensive. This is called a penalty. It is not the same as a limit: the paper below shows that it always gives way a little.

## What people get wrong

**Putting everything where the average is best.** "History brings more for each hour, so all hours go into history." What counts is what the *next* unit brings. *How to notice:* the plan leaves out something whose first unit would be very good.

**Sharing equally.** "Fair" is best only when all rates are the same. *How to notice:* ask what one unit moved from here to there would do. If the answer is not 0, the plan is not the best one.

**Throwing λ away.** Many solve for the letters and never look at λ. It is the answer to the next question that will be asked: is it worth it to raise the limit? *How to notice:* you are solving the whole problem a second time with c + 1.

**Believing that λ holds far away.** λ is a slope. For one more hour, 2 points. For 25 more hours not 50 points, but 41. *How to notice:* you multiply λ by an amount that is not small against the limit.

**Getting lost over the sign.** With L = f − λ(g − c), λ is dV/dc. With L = f + λ(g − c), it is the opposite. Books and programs use both. *How to notice:* raise the limit in your head. If the best value has to go up and your price is negative, you have the other version.

**Taking a flat place for the best one.** The recipe finds the best place, the worst place, and places that are neither. *How to notice:* you have not compared any values, and you have not looked at the ends.

**Treating "at most" like "equal".** Then the recipe forces you to use up something that you do not even want. *How to notice:* you look for a largest value and a price comes out negative, or you look for a smallest cost and a λ comes out positive. That means: less of it would be better. Drop this limit and calculate again.

**Using the recipe for whole things.** You cannot take 0.6 of a sofa. *How to notice:* the letters count things. Then the prices still help, but they no longer decide (Problem 13).

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the best place with the recipe.

- (a) The largest value of xy with 2x + y = 12, x and y positive.
- (b) The smallest value of x² + y² with 3x + 4y = 25.
- (c) The largest and the smallest value of x + 2y on the circle x² + y² = 5.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) y = 2λ and x = λ. So y = 2x, and 2x + y = 4x = 12. x = 3, y = 6, and xy = 18, with λ = 3. At the ends (x = 0 or y = 0) the product is 0, so 18 is the largest value. Notice that both terms of the limit, 2x and y, are 6: each one takes half.

(b) 2x = 3λ and 2y = 4λ. So x : y = 3 : 4. With x = 3t and y = 4t: 9t + 16t = 25, t = 1. The place is (3, 4), the value 25, and λ = 2. Far out on the line the value becomes as large as you like, so 25 is the smallest one.

(c) 1 = 2λx and 2 = 2λy. So y = 2x, and x² + 4x² = 5 gives x = 1 or x = −1. The largest value is 5 at (1, 2), with λ = ½. The smallest is −5 at (−1, −2), with λ = −½. The recipe finds both and does not say which is which. The values say it.

**Check.** (b) is the distance of the line from the origin: 25/√(9 + 16) = 5, and 5² = 25. ✓

**Answer:** (a) 18 at (3, 6). (b) 25 at (3, 4). (c) 5 at (1, 2) and −5 at (−1, −2).

</details>

**2.** Read the multiplier.

- (a) In Problem 1(a), the limit is raised from 12 to 12.5. Estimate the new largest value without solving again. Then compare with the exact one, c²/8.
- (b) A cement works may emit 800 tonnes of CO₂ this month. With this limit, its cheapest plan has λ = −65, in euros for each tonne. Permits for one more tonne are traded at 80 euros. Should it buy or sell?
- (c) The best plan of a farm has λ = 0 for the limit "at most 3,000 cubic metres of water". What does that tell you? And what if λ = 0.40 euros?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) λ = 3, so 18 + 3 · 0.5 = 19.5. The exact value is 12.5²/8 = 19.53.

(b) λ is the derivative of the best value, here of the smallest *cost*, by the limit. One more tonne allowed lowers the cost by 65 euros. That is less than the 80 which a permit costs. So do not buy. The other way round it pays: one tonne less costs 65 euros, and the permit can be sold for 80. So it should sell, until its own price for a tonne has risen to 80.

(c) The farm would not use more water if it had more, at least to first order. Mostly this means that the limit does not pinch. With λ = 0.40, one more cubic metre brings 40 cents. That is what a second well or a drip hose may cost for each cubic metre.

**Check.** In (a) the slope of c²/8 at 12 is c/4 = 3. ✓

**Answer:** (a) 19.5, exactly 19.53. (b) Sell. (c) Water is not what holds the farm back. At 0.40, one more cubic metre is worth 40 cents.

</details>

**3.** The map shows a hill with its summit at the crossing of the two axes, with lines of equal height, and a road (thick). Five places on the road are marked.

{% include figure.html name="lg-map" caption="The lines of equal height are circles. The road is a curve. A and E are the ends of the road on this map." %}

- (a) At which of the places is ∇f = λ∇g satisfied, where g = c is the road? How do you see it?
- (b) Where on the road is it highest? What is C?
- (c) At E, in which direction along the road does it go up? What does the arrow **r** of the proof do there?
- (d) Someone says: "At B the gradient of the height is 0, since B is the highest place." What is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At B, C and D. There the road only touches a circle. At A and E it crosses the circles at a clear angle.

(b) At B and at D, equally high. They lie on the innermost circle that the road reaches. C lies on a circle further out. Going from C in either direction, the road comes to inner circles, so it goes up. C is the lowest place between the two summits of the road. The recipe finds it just as well.

(c) Back towards D. **r** is what is left of the gradient when the part across the road is taken away. It points along the road, uphill, so towards D.

(d) At B the hill still goes up, but across the road and towards the summit. The gradient is not 0. It only has no part *along* the road. A walker on the road does not notice the slope, or only by one foot standing higher than the other.

**Check.** The road is y = ½x² − 2. The square of the distance from the summit is x² + (½x² − 2)², with the derivative x(x² − 2). It is 0 at x = 0 (that is C) and at x = ±1.41 (B and D). ✓

**Answer:** (a) B, C, D. (b) Highest at B and D; C is a lowest place in between. (c) Towards D, and **r** points that way. (d) The gradient is not 0 there. It stands across the road.

</details>

**4.** Which point of the plane 2x + 2y + z = 18 is nearest to the origin?

- (a) Find it with the recipe, using the square of the distance.
- (b) Which direction does the arrow from the origin to this point have? Why must it be so?
- (c) Now two limits: x + y + z = 6 and x − y = 2. Find the nearest point with two multipliers.
- (d) What do the two multipliers say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2x = 2λ, 2y = 2λ, 2z = λ. So x = y = λ and z = λ/2. Then 2λ + 2λ + λ/2 = 4.5λ = 18, λ = 4. The point is (4, 4, 2), with the distance √(16 + 16 + 4) = 6.

(b) (4, 4, 2) is 2 · (2, 2, 1), the direction of the normal of the plane. The gradient of the squared distance is twice the arrow itself, and the recipe wants it parallel to ∇g. In lesson 12.3 you found such a nearest point in the same way: from the origin you went along the normal until you met the plane.

(c) 2x = λ + μ, 2y = λ − μ, 2z = λ. The sum gives 2 · 6 = 3λ, so λ = 4. The difference gives 2 · 2 = 2μ, so μ = 2. The point is (3, 1, 2), and the square of the distance is 14.

(d) If the 6 grows a little, the square of the distance grows 4 times as much. If the 2 grows, it grows twice as much.

**Check.** 3 + 1 + 2 = 6 and 3 − 1 = 2 ✓. In general the square of the distance is c²/3 + d²/2, with c = 6 and d = 2: 12 + 2 = 14, with the slopes 2c/3 = 4 and d = 2. ✓

**Answer:** (a) (4, 4, 2), distance 6. (b) At a right angle to the plane. (c) (3, 1, 2), with λ = 4 and μ = 2. (d) They are the slopes of the smallest squared distance by the two limits.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) Where ∇f = λ∇g holds on the limit, f is largest or smallest along the limit, at least nearby.
- (b) If λ = 0 comes out, then the place is a flat place of f itself.
- (c) If you write the limit of the exams as 2a + 2b = 50, then a, b and λ stay the same.
- (d) Whoever has found the most points for 25 hours has also found the fewest hours for 100 points.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. Take f = y on the curve y − x³ = 0. At the origin ∇f = (0, 1) and ∇g = (0, 1), so λ = 1. But along the curve f = x³, which only pauses there and then goes on rising.

(b) True. ∇f = 0 · ∇g = **0**. The limit does no work there. The place would be flat without it, too.

(c) False. The plan stays the same, a = 9 and b = 16, but λ is now 1. The limit is now counted in half-hours, and half an hour brings 1 point. λ always belongs to the *way in which the limit is written*, and its unit tells you which.

(d) True here. If 100 points were possible with fewer than 25 hours, the hours left over would bring still more than 100, against what we found. The two lines touch in the same place. The new multiplier is 1/2: half an hour for each further point.

**Check.** (d) For the fewest hours, 1 = μ · 6/√a gives μ = √9/6 = ½. ✓

**Answer:** (a) False. (b) True. (c) False: λ is halved. (d) True, with the multiplier ½.

</details>

### In the wild

**6.** The cow of lesson 13.6 gives 5√h + 6√k litres of milk for h kilograms of hay (0.15 euros each) and k kilograms of grain (0.40 euros each). It has to give 32 litres. There the farmer went one kilogram at a time. Now find the cheapest feed at once.

- (a) Write the two equations and solve them.
- (b) What does the multiplier say, and in which unit?
- (c) In fact this cow cannot eat more than 20 kilograms a day in all. What is the plan now?
- (d) What is one more kilogram of appetite worth?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.15 = μ · 2.5/√h and 0.40 = μ · 3/√k. So √h = 16.667μ and √k = 7.5μ. The milk: 5 · 16.667μ + 6 · 7.5μ = 128.33μ = 32, so μ = 0.2494. Then √h = 4.156 and √k = 1.870, which gives h = 17.3 and k = 3.5. The cost is 0.15 · 17.27 + 0.40 · 3.50 = 3.99 euros.

(b) One more litre costs 0.25 euros. That is the price to compare with what the dairy pays.

(c) 17.3 + 3.5 = 20.8 is more than 20. So this limit pinches as well. Now two equations fix the plan: h + k = 20 and 5√h + 6√k = 32. The feed of today, h = 16 and k = 4, satisfies both: 20 + 12 = 32. It costs 4.00 euros. (There is a second solution with little hay and much grain. It costs far more.) *The feed of today had been right all along, because of a limit that nobody had written down.*

(d) Now there are two multipliers, μ for the milk and one more for the 20 kilograms. More room *lowers* the cost, so this second one is negative (Step 5). Write it as −ν. Then ν is what one more kilogram saves. The two equations are 0.15 = μ · 2.5/4 − ν and 0.40 = μ · 3/2 − ν. The difference is 0.25 = 0.875μ, so μ = 0.2857 and ν = 0.1786 − 0.15 = 0.029. One more kilogram of appetite saves about 3 cents a day.

**Check.** Without the limit the cost was 3.99, just 1 cent less. ν is the *first* step only: at 20.8 kilograms the price is down to 0. ✓

**Answer:** (a) 17.3 kg of hay and 3.5 kg of grain, 3.99 euros. (b) 0.25 euros for one more litre. (c) 16 and 4, for 4.00 euros. (d) About 3 cents a day.

</details>

**7.** A band has 6,000 euros for a concert: x for the sound, y for advertising and z for the light. From experience the takings go with x to the power ½, y to the power 0.3 and z to the power 0.2, all multiplied together.

- (a) Maximise the *logarithm* of the takings: 0.5 ln x + 0.3 ln y + 0.2 ln z. Why is that allowed?
- (b) What are the best amounts? State the rule.
- (c) The hall allows light for at most 900 euros. What now?
- (d) A parcel may have a length plus girth of 300 cm: L + 2w + 2h = 300. Which sides give the greatest volume? Use the rule of (b).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The logarithm grows when its input grows. So it is largest in the same place. And it turns the product into a sum, in which each letter stands alone.

(b) 0.5/x = λ, 0.3/y = λ, 0.2/z = λ. So x : y : z = 5 : 3 : 2. The exponents have the sum 1, so x = 3,000, y = 1,800 and z = 1,200. *For a product of powers with a limited sum, the money is shared in the proportion of the exponents.* It does not matter how much money there is.

(c) 1,200 is more than 900, so this limit pinches: z = 900. The other 5,100 euros are shared 5 : 3, so x = 3,187.50 and y = 1,912.50.

(d) The volume is L · w · h, all exponents are 1. The three terms of the sum are L, 2w and 2h, and the volume is L · (2w) · (2h)/4. So each *term* gets a third: L = 100, 2w = 100, 2h = 100. The box is 100 by 50 by 50 cm, with 250 litres. The mixed practice of Stage 9 had to assume first that the ends are squares. Here it comes out by itself.

**Check.** In (b), moving 100 euros from sound to light: 0.5 ln(2,900/3,000) + 0.2 ln(1,300/1,200) = −0.01695 + 0.01601, less than 0. ✓

**Answer:** (b) 3,000, 1,800 and 1,200 euros. (c) 3,187.50, 1,912.50 and 900. (d) 100 cm by 50 cm by 50 cm.

</details>

**8.** A current of 5 amperes comes to a fork and divides: x amperes go through a wire of 2 ohms, y through one of 3 ohms. The heat in watts is 2x² + 3y².

- (a) Which division gives the least heat?
- (b) By Ohm's law, the voltage over a wire is resistance times current. What are the two voltages? What does the condition of the recipe say in the language of electricity?
- (c) What is λ, compared with this voltage? Explain the factor.
- (d) A third wire of 6 ohms is added. Find the new currents without solving a new system.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 4x = λ and 6y = λ, with x + y = 5. So λ/4 + λ/6 = 5λ/12 = 5, λ = 12, x = 3 and y = 2. The heat is 18 + 12 = 30 watts. (Half and half would be 31.25.)

(b) 2 · 3 = 6 volts and 3 · 2 = 6 volts. The condition 4x = 6y says: the voltages are the same. And that is what really happens, because both wires hang between the same two points. *The current divides so that the least heat arises,* and nobody has told it to.

(c) λ = 12, twice the voltage. If the total current I grows, the heat grows by dP/dI. With the resistance R of the fork, P = RI² and dP/dI = 2RI = 2U. The factor 2 is the 2 of the square.

(d) The currents are in the proportion ½ : ⅓ : ⅙ = 3 : 2 : 1. So 2.5, 1.67 and 0.83 amperes. The voltage is 2 · 2.5 = 5 volts.

**Check.** 2.5 + 1.67 + 0.83 = 5 ✓. And 6 · 0.833 = 5 volts ✓.

**Answer:** (a) 3 and 2 amperes, 30 watts. (b) Both 6 volts. (c) λ = 12, twice the voltage. (d) 2.5, 1.67 and 0.83 amperes.

</details>

**9.** A radio can send in three channels. Their noise is 1, 2 and 5, and the transmitter has the power 6 to share out. A channel with the noise n and the power p carries $$\log_2(1 + p/n)$$ units of information. (Stage 17 shows where this formula comes from.)

- (a) Write the condition for all channels that are used. Simplify it.
- (b) How should the power be shared? Watch out for negative powers.
- (c) Compare with two simple plans: 2 for each, and everything into the best channel.
- (d) Draw a picture in which the solution is a level of water. At which total power does the third channel start?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The derivative of ln(1 + p/n) is 1/(n + p). (Using ln instead of log₂ only changes λ by a factor.) So 1/(n + p) = λ for each channel in use: *noise plus power is the same in all of them.*

(b) With all three: 3 · level = 1 + 2 + 5 + 6 = 14, level 4.67, and the third would get 4.67 − 5, less than 0. That is not allowed. So it gets 0, and the other two share: 2 · level = 1 + 2 + 6 = 9, level 4.5. The powers are 3.5, 2.5 and 0.

(c) The best plan: log₂ 4.5 + log₂ 2.25 = 2.17 + 1.17 = 3.34. Equal shares: log₂ 3 + log₂ 2 + log₂ 1.4 = 3.07. All in the best one: log₂ 7 = 2.81.

(d) The noise is the ground of a basin with three steps, and the power is water poured in. It finds the same level everywhere. A step that sticks out stays dry. The third step, at 5, gets wet when the level is 5: (5 − 1) + (5 − 2) = 7. So from a power of 7 on.

{% include figure.html name="lg-water" caption="The noise of the three channels is the ground. The power is the water above it. With 6 units of water the level stands at 4.5, and the third channel stays dry." %}

Engineers really call it **water-filling**. Every modem and every mobile phone network does something like it.

**Check.** Move 0.1 from the first to the third: log₂(4.4) + log₂(2.25) + log₂(1.02) = 2.1375 + 1.1699 + 0.0286 = 3.336, less than 3.340. ✓

**Answer:** (b) 3.5, 2.5 and 0. (c) 3.34 against 3.07 and 2.81. (d) From a power of 7.

</details>

**10.** Two workshops of one company make the same machine. Making x of them in a month costs the first one 2x² euros, and making y costs the second one ½y². Together they have to deliver 100.

- (a) Find the cheapest plan, its cost, and λ. Compare with 50 and 50.
- (b) Now nobody plans. The company only names a price p for each machine, and each workshop makes as many as are best for itself. How many does each make?
- (c) The company starts with p = 40. After each month it raises the price by 0.4 for each machine that was missing. Follow four months. Where does this lead?
- (d) What does the company *not* have to know? And what happens if a workshop's next machine gets cheaper the more it makes?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 4x = λ and y = λ. So λ/4 + λ = 100, λ = 80, x = 20 and y = 80. The cost is 800 + 3,200 = 4,000 euros. Half and half costs 5,000 + 1,250 = 6,250.

(b) The first maximises px − 2x², so p = 4x and x = p/4. The second maximises py − ½y², so y = p. Together they make 1.25p.

(c) p = 40: 50 machines, 50 missing, so p = 60. Then 75 machines, 25 missing, p = 70. Then 87.5, p = 75. Then 93.75, p = 77.5. The gap to 80 is halved each month. The price goes to 80, *the multiplier,* and at 80 the workshops make 20 and 80.

(d) It need not know the costs of the workshops, only the total. That is the great strength of prices. (One thing can go wrong: the rise for each missing machine must not be too large. With 2 euros in place of 0.4 the prices would be 40, 140, −10, 215, and so on. The next lesson shows where the limit is.) But they need rising costs for the next machine. If the next one gets cheaper and cheaper, a workshop makes either nothing or as many as it can, and no price leads to 100. The next lesson gives this condition a name.

**Check.** At p = 80: 1.25 · 80 = 100 ✓. And 4 · 20 = 80 = 1 · 80 ✓.

**Answer:** (a) 20 and 80, 4,000 euros, λ = 80. (b) p/4 and p. (c) 40, 60, 70, 75, 77.5, towards 80. (d) The costs. With falling costs the method fails.

</details>

### Stretch

**11.** Let f(x, y) = 5x² + 4xy + 2y², and look for its largest and smallest value on the circle x² + y² = 1.

- (a) Write the equations of the recipe. Divide by 2 and write them with a matrix. What do you recognise?
- (b) Find both values and the directions.
- (c) Show: at each place that the recipe finds, f is equal to λ.
- (d) What does this prove for a symmetric matrix with n rows? (Use that a continuous function reaches its largest value on the sphere.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 10x + 4y = 2λx and 4x + 4y = 2λy. After dividing by 2:

$$\begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \lambda\begin{pmatrix} x \\ y \end{pmatrix}$$

This is the equation of the eigenvectors, and λ is the eigenvalue. The letter was not chosen by chance.

(b) (5 − λ)(2 − λ) − 4 = λ² − 7λ + 6 = 0, so λ = 6 or λ = 1. For 6: −x + 2y = 0, direction (2, 1). For 1: 4x + 2y = 0, direction (1, −2). The largest value is 6, the smallest is 1.

(c) f = **x**ᵀA**x** = **x**ᵀ(λ**x**) = λ · **x**ᵀ**x** = λ, since **x** has the length 1.

(d) On the sphere f = **x**ᵀA**x** reaches a largest value somewhere, because the sphere is closed and bounded. There ∇g = 2**x** is not 0, so the recipe holds: A**x** = λ**x** with a real λ. *So each symmetric matrix has at least one real eigenvector.* No polynomial and no complex numbers were needed. Then you go on in the space at right angles to it, and so on. In lesson 12.14 this was the main theorem on symmetric matrices.

**Check.** At (2, 1)/√5: (5 · 4 + 4 · 2 + 2 · 1)/5 = 30/5 = 6 ✓. At (1, −2)/√5: (5 − 8 + 8)/5 = 1 ✓.

**Answer:** (b) 6 in the direction (2, 1), and 1 in the direction (1, −2). (c) f = λ. (d) A symmetric matrix always has a real eigenvector.

</details>

**12.** Lesson 5.10 proved for two positive numbers that the geometric mean is never larger than the arithmetic mean. Now for n numbers.

- (a) Fix the sum: x₁ + x₂ + … + xₙ = s, with no number negative. Find the place where the product is largest.
- (b) Why does a largest value exist, and why is it not on the rim?
- (c) Conclude: the n-th root of the product is at most the arithmetic mean. When are they equal?
- (d) Shares go up by 60 per cent, then down by 40 per cent, and up by 5 per cent. A report says "8.3 per cent a year on average". What does the inequality say about this?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The derivative of the product P by xᵢ is P/xᵢ. So P/xᵢ = λ for each i. Then all xᵢ are P/λ, *the same number:* s/n.

(b) The set is closed and bounded, so a largest value exists. On the rim one of the numbers is 0, and the product is 0. Inside it is positive. So the largest value lies inside, and there the recipe has to hold. It gives only one place.

(c) For any numbers with the sum s, the product is at most (s/n)ⁿ. Take the n-th root:

$$\sqrt[n]{x_1x_2\cdots x_n} \le \frac{x_1 + x_2 + \dots + x_n}{n}$$

They are equal only when all numbers are the same.

(d) The factors are 1.6, 0.6 and 1.05. Their arithmetic mean is 3.25/3 = 1.083, and this is the 8.3 per cent. But factors are multiplied: 1.6 · 0.6 · 1.05 = 1.008, and the third root is 1.0027. The money has grown by 0.27 per cent a year. The arithmetic mean *never* says too little here. It is too high whenever the years differ, and the more they differ, the more.

**Check.** 1.0027³ = 1.0081 ✓.

**Answer:** (a) All equal to s/n. (c) The inequality, with "equal" only for equal numbers. (d) The true growth is 0.27 per cent a year.

</details>

**13.** A backpack may hold 50 kilograms. Three things are there, and each can be taken whole or not at all: a tent (10 kg, value 60), a camera set (20 kg, value 100) and a telescope (30 kg, value 120).

- (a) Find the best choice by going through all of them.
- (b) Now use a price: each kilogram costs w. Each thing decides for itself, and it comes along if its value is more than its weight times w. What is packed for w = 5.5, for w = 4.5, and for w = 3.5?
- (c) Show: for *every* price w ≥ 0, no allowed choice is worth more than 50w plus the sum of all positive "value minus weight times w".
- (d) Calculate this bound for w = 4. What do you know now, if you have found only the choice "tent and camera"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Tent and camera: 30 kg, 160. Tent and telescope: 40 kg, 180. Camera and telescope: 50 kg, 220. All three are too heavy. The best is 220.

(b) The value for each kilogram is 6, 5 and 4. For 5.5 only the tent comes, for 4.5 the tent and the camera (30 kg), for 3.5 all three (60 kg, too heavy). *No price gives the best choice.* The backpack is either not full, or too full. For amounts that can be divided, there would always be a price in between.

(c) Take an allowed choice. Its value is the sum of its (value − weight · w), plus w times its weight. The first sum is at most the sum of all the *positive* ones among the three. The weight is at most 50, and w is not negative. Together that is the bound.

(d) 50 · 4 = 200, and then 60 − 40 = 20, 100 − 80 = 20 and 120 − 120 = 0. The bound is 240. So you know: the best choice is worth at most 240, and yours is worth 160. This does not yet say that yours is good. With "camera and telescope" you would know that at most 20 are missing, *without having tried the others.*

For three things this is not needed. For a million yes-or-no decisions nobody can try everything, and such a bound tells you how good a plan is. Hugh Everett, better known in physics for his "many worlds", studied multipliers of this kind in 1963. His method does not find a plan for every limit, as here. But if a price happens to fill the backpack exactly, that plan is the best one. The exact answer for small backpacks is the subject of the [knapsack page](/algorithms/dynamic-programming/knapsack/).

**Check.** For w = 4.5 the bound is 225 + 15 + 10 + 0 = 250, and for w = 3 it is 150 + 30 + 40 + 30 = 250. So 4 is the best of these prices. ✓

**Answer:** (a) 220. (b) 60, 160, and all three (too heavy). (d) 240, so at most 80 are missing.

</details>

## In a paper

John C. Platt and Alan H. Barr, "Constrained Differential Optimization", Neural Information Processing Systems 1987, pages 612 to 621. Neural networks of that time were often built so that they roll down into a hollow of some function, and the lowest point was the answer. But what if the answer also has to obey a rule? Each city exactly once, for example, or: exactly one light on.

**First try: a rubber band.** Add the square of the violation to the function, with a strength c. Then the state is drawn to the rule.

> The penalty method is analogous to adding a rubber band which attracts the neural state to the subspace g(x) = 0.

What is wrong with it?

> First, for finite constraint strengths $$c_\alpha$$, it doesn't fulfill the constraints exactly. Using multiple rubber band constraints is like building a machine out of rubber bands: the machine would not hold together perfectly.

**Work it.** The paper's own small example is the point of the line x + y = 1 that is nearest to the origin. With a rubber band, make x² + y² + c(x + y − 1)² smallest. By symmetry x = y. Which x comes out for c = 1, 10 and 100?

<details class="check" markdown="1">
<summary>Solution</summary>

The derivative by x: 2x + 2c(2x − 1) = 0, so x(1 + 2c) = c and

$$x = \frac{c}{1 + 2c}$$

For c = 1 this is 0.333, for 10 it is 0.476 and for 100 it is 0.498. The right answer is ½. It is never reached, however large c is.

It must be so. In the lowest point the pull of the rubber band has to balance the pull of the function. A rubber band that is not stretched does not pull.

Look at the pull, 2c(2x − 1): it is −0.667, −0.952 and −0.995. It goes to −1. Remember this number.

</details>

**Second try: the multiplier as a letter of its own.** The paper writes the Lagrangian with a plus sign, L = x² + y² + λ(x + y − 1). Setting the derivatives to 0 gives x = y = ½ and λ = −1. So the multiplier is exactly the pull that the rubber band only comes close to, *without* being stretched.

Now a machine should find it by itself. Let everything roll downhill, x, y and λ? The heading of section 3.1 says: "Gradient Descent does not work with Lagrange Multipliers". The reason:

> Energies involving Lagrange multipliers, however, have critical points which tend to be saddle points.

A "critical point" is our flat place. Check it with lesson 13.7. In the direction of λ, L is a straight line, so its second derivative there is 0, while a mixed derivative is not 0. For x and λ alone: 2 · 0 − 1² = −1, less than 0. So it is a pass, always. And nothing that rolls downhill stays on a pass.

**The turned sign.** Their remedy is a single sign. x and y go downhill, but λ goes *uphill*.

> Notice, however, the sign inversion in the equation for λ̇, as compared to equation (9). The equation (10) is performing gradient ascent on λ. The sign flip makes the BDMM stable

The dot means the derivative by time, and BDMM is the name of their method, the basic differential multiplier method. In words: *as long as the rule is broken, the price goes on rising.* This is the company of Problem 10.

**Count along.** Go in steps of ½. Let s = x + y. A step downhill gives new s = s − ½(2s + 2λ) = −λ, and a step uphill gives new λ = λ + ½(s − 1). Start with s = 0 and λ = 0, and always use the old numbers for both.

| step | s | λ | wrong s | wrong λ |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | −0.5 | 0 | 0.5 |
| 2 | 0.5 | −1 | −0.5 | 1 |
| 3 | 1 | −1.25 | −1 | 1.75 |
| 4 | 1.25 | −1.25 | −1.75 | 2.75 |
| 5 | 1.25 | −1.125 | −2.75 | 4.125 |
| 6 | 1.125 | −1 | −4.125 | 6 |

With the turned sign the pair circles round (1, −1) and comes closer. With the other sign it runs away.

{% include figure.html name="lg-spiral" caption="The sum s to the right, the multiplier upwards. With the turned sign the steps circle into the right place, s = 1 and λ = −1. With both downhill they leave it for good." %}

The circling is no accident. The price goes on rising until the rule is kept, and then it is too high, so the state swings through. The paper compares it with a weight on a spring. To calm it down, they add the rubber band as well, as a brake. *Now* a small c is enough, because it no longer has to do the pulling.

**What came out.** They let an elastic ring find a round trip through 120 cities. Its length was 6 per cent, give or take 2, above that of another good method of the time. The multipliers made sure that the ring really reached each city. The idea has stayed. Today, when a model has to keep a limit while it learns, such as a cost or a risk that must not be exceeded, the multiplier is often trained like this: down in the weights, up in λ.

**Read closely.** Two formulas in the paper cannot be meant as they are printed. For a rule of the form h ≥ 0, the authors propose a function g that is to be held at 0:

> if h(x) ≥ 0, then the optimization can be constrained with g(x) = h(x), when h(x) ≥ 0; and g(x) = 0 otherwise.

**Work it.** Test this with one letter and the rule x ≥ 1, so h(x) = x − 1. For which x is g = 0? Then look at the length of the ring in equation (29), $$\sum (x_{i+1} - x_i)^2 - (y_{i+1} - y_i)^2$$. What would a ring do that makes this as small as possible?

<details class="check" markdown="1">
<summary>Solution</summary>

By the printed rule g(x) = x − 1 for x ≥ 1, and 0 for x < 1. So g = 0 exactly for x ≤ 1. That is the wrong side: the rule x ≥ 1 has turned into x ≤ 1. It must be g = h when h is *negative,* and 0 otherwise. Then g pulls only when the rule is broken.

In (29) it has to be a plus. With the minus, a ring can pull its points far apart in the direction of y, and the number falls without end. There would be no smallest value. With the plus it is the sum of the squared pieces. (That is still not the length, which would be the sum of the roots. But it is simpler, it also pulls the ring together, and it spreads the points evenly.)

The drawings and results of the paper show that the authors calculated with the right signs. The slips are in the print.

</details>

**Four things for a reader.** Find out first which sign the Lagrangian has, because the sign of every multiplier hangs on it. Ask whether a method keeps a rule exactly, or only nearly. Test each condition with the simplest case, one letter and one number. And when a paper says "downhill", ask: in all the letters?

## In code

Optional. Nothing later depends on it.

In this lesson, three problems had the same shape: each letter only needs to know the price. So one search for the price solves them all. For each price, ask everybody how much they want, and add it up. Too much? Then the price is wrong in one direction, otherwise in the other. Halve the interval.

```python
"""One search for the price solves three problems with a limit."""


def price(wishes, total, low, high):
    """Halve the interval until the wishes add up to the total."""
    rising = sum(w(high) for w in wishes) > sum(w(low) for w in wishes)
    for _ in range(100):
        middle = (low + high) / 2
        too_much = sum(w(middle) for w in wishes) > total
        if too_much == rising:
            high = middle
        else:
            low = middle
    return (low + high) / 2


def show(title, wishes, total, low, high):
    lam = price(wishes, total, low, high)
    shares = "  ".join(f"{w(lam):7.2f}" for w in wishes)
    print(f"{title:<10}{total:>6}{lam:>9.3f}   {shares}")
    return lam


# What each one takes when a unit costs p.
exams = [lambda p: (6 / p) ** 2, lambda p: (8 / p) ** 2]
plants = [
    lambda p: max(0, 10 * p - 200),
    lambda p: max(0, 5 * p - 50),
    lambda p: max(0, 10 * p - 500),
]
channels = [lambda p, n=n: max(0, 1 / p - n) for n in (1, 2, 5)]


def main():
    print("problem    limit    price   who gets how much")
    for hours in (25, 26):
        show("hours", exams, hours, 0.01, 100)
    for power in (440, 500, 560):
        show("plants", plants, power, 0, 1000)
    for power in (6, 7, 10):
        lam = show("channels", channels, power, 0.001, 1)
    print(f"level of the water at 10 units: {1 / lam:.2f}")


if __name__ == "__main__":
    main()
```

It prints:

```text
problem    limit    price   who gets how much
hours         25    2.000      9.00    16.00
hours         26    1.961      9.36    16.64
plants       440   46.000    260.00   180.00     0.00
plants       500   50.000    300.00   200.00     0.00
plants       560   52.400    324.00   212.00    24.00
channels       6    0.222      3.50     2.50     0.00
channels       7    0.200      4.00     3.00     0.00
channels      10    0.167      5.00     4.00     1.00
level of the water at 10 units: 6.00
```

For the exams, the wishes fall when the price rises. For the power plants they grow. The first line of `price` finds out which it is. For the channels, the level of the water is 1 divided by the price.

**Your turn.** Let the machine of the paper run: the nearest point of x + y = 1, in steps of ½, once with λ downhill and once with λ uphill. Then print what the rubber band gives for some strengths.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def walk(sign, steps, h=0.5):
    """Nearest point of x + y = 1: x steps downhill, lam by the sign."""
    x = y = lam = 0.0
    path = []
    for _ in range(steps):
        dx, dy, miss = 2 * x + lam, 2 * y + lam, x + y - 1
        x, y, lam = x - h * dx, y - h * dy, lam + sign * h * miss
        path.append((x, lam))
    return path


print("step   downhill in lam       uphill in lam")
down, up = walk(-1, 20), walk(+1, 20)
for k in (1, 2, 3, 5, 10, 20):
    (a, la), (b, lb) = down[k - 1], up[k - 1]
    print(f"{k:4}{a:11.3f}{la:10.3f}{b:12.4f}{lb:9.4f}")
print("penalty c:  x = c / (1 + 2c)")
for c in (1, 10, 100, 1000):
    print(f"{c:9}   {c / (1 + 2 * c):.5f}")
```

It adds:

```text
step   downhill in lam       uphill in lam
   1      0.000     0.500      0.0000  -0.5000
   2     -0.250     1.000      0.2500  -1.0000
   3     -0.500     1.750      0.5000  -1.2500
   5     -1.375     4.125      0.6250  -1.1250
  10     -8.422    23.375      0.4844  -1.0000
  20   -201.357   550.483      0.5005  -1.0010
penalty c:  x = c / (1 + 2c)
        1   0.33333
       10   0.47619
      100   0.49751
     1000   0.49975
```

One sign decides between −201 and 0.5005. And the rubber band with the strength 1,000 is not yet as exact as the multiplier will be after a few more steps.

</details>
