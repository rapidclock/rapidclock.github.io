---
title: "Convexity and Gradient Descent"
description: "Two screws hold the mirror of a telescope, and a program turns them against the slope until the star is sharp. With one step size it creeps, with another it zigzags, and with a slightly larger one the picture gets worse and worse. You learn to read the right step off the bends of the landscape, and why a long narrow valley takes hundreds of steps. Then you learn the condition under which every valley is the deepest one. On the way, a line through five numbers takes one step or a whole year, depending on where the clock starts, four sensors agree on their mean without a centre, and in the paper a neural network lives for thousands of steps on the very edge that you have calculated."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/multivariable-calculus/maxima-minima-and-saddles/
  - /math/linear-algebra/symmetric-matrices-and-quadratic-forms/
next:
  - /math/multivariable-calculus/derivatives-with-respect-to-vectors-and-matrices/
---

## The problem

The mirror of an old telescope is held by two screws. If they are not set right, a star is a blur. A small program is to set them. It can measure how large the blur is, and how it changes when a screw is turned a little. So it knows the slope in both directions, and nothing else.

It follows the simplest rule there is: *turn each screw against its slope, by k times the slope.* Then measure again, and so on.

On the first night k is 0.1. The star gets sharper and sharper, but it takes a very long time. On the second night somebody sets k to 0.2, and it takes half as long. On the third night it is 0.23. For a while everything looks well. Then the star begins to grow, and in the end one screw is turned wildly to and fro.

**Why is there a limit for the step, and how can you know it beforehand?** And even if the program comes to rest: **how do you know that there is no better setting somewhere else?**

## Building the idea

### Step 1: The rule at work

Let x and y say how far the two screws are from their best places. The program does not know these numbers, but we do. The second screw acts more strongly. The blur, in units of its own, is

$$E(x, y) = \tfrac12\,(x^2 + 9y^2), \qquad \nabla E = (x,\, 9y)$$

The rule says: new place = old place − k∇E. This is called **gradient descent**, because the gradient points uphill, and minus the gradient points downhill. The number k is the **step size**. In papers it is mostly written η and called the learning rate. Written out:

$$\begin{aligned} \text{new } x &= x - k\,x = (1 - k)\,x \\[4pt] \text{new } y &= y - 9k\,y = (1 - 9k)\,y \end{aligned}$$

Start at (9, 1) with the blur 45, and follow three nights:

| k | after 1 step | after 2 | after 3 |
| --- | --- | --- | --- |
| 0.1 | (8.1, 0.1) | (7.29, 0.01) | (6.56, 0.001) |
| 0.2 | (7.2, −0.8) | (5.76, 0.64) | (4.61, −0.51) |
| 0.23 | (6.93, −1.07) | (5.34, 1.14) | (4.11, −1.23) |

With 0.1 the second screw is right at once, and the first one crawls. With 0.2 the second screw jumps over its goal each time, but it lands a little nearer. With 0.23 it lands a little *farther away* each time. At first you do not notice, since x is still getting better and the blur falls: 45, 29.2, 20.1, 15.2. But the factor −1.07 wins in the end.

{% include figure.html name="gd-nights" caption="The lines of equal blur are long ellipses. Top: k = 0.1, first into the valley, then slowly along it. Middle: k = 0.2, a zigzag that closes. Bottom: k = 0.23, a zigzag that opens." %}

### Step 2: One factor for each direction

Each step multiplies x by 1 − k and y by 1 − 9k. The 1 and the 9 are the second derivatives, the *bends* in the two directions. So in general:

*A part of the error along a direction with the bend λ is multiplied by 1 − kλ in each step.*

It becomes smaller if this factor is between −1 and 1, so if kλ is between 0 and 2. This has to be so for *all* directions, and the largest bend decides:

$$k < \frac{2}{\lambda_{\max}}$$

For the telescope this is 2/9 = 0.222. On the third night, 0.23 was just above it.

And which direction is slow? The one with the smallest bend, because its factor is nearest to 1. *The steepest direction limits the step, and the flattest one has to pay for it.* In the long direction of the valley you could walk with a step of 1 and be there at once. But the walls of the valley do not allow it.

What is the best step? Increase k until the steep direction has become just as slow as the flat one, on the other side of 0: 1 − kλ_min = −(1 − kλ_max). This gives

$$k = \frac{2}{\lambda_{\min} + \lambda_{\max}}, \qquad \text{factor} = \frac{\kappa - 1}{\kappa + 1}$$

where κ = $$\lambda_{\max}$$/$$\lambda_{\min}$$ is the condition number, as in lesson 12.14. For the telescope: k = 2/10 = 0.2 and the factor 0.8. So the second night had the best step of all.

How many steps does it take until the error is a thousandth? (The error is here the distance from the best place, and so it is in Problems 1, 2 and 8. The blur is made of squares, so it is down to a thousandth after half as many steps.)

| κ | factor | steps |
| --- | --- | --- |
| 1 | 0 | 1 |
| 9 | 0.8 | 31 |
| 100 | 0.98 | 346 |
| 10,000 | 0.9998 | 34,539 |

For large κ it is about 3.5 times κ. *The shape of the valley decides, not the number of letters.* A million letters with round valleys are quick. Two letters in a gorge are slow.

### Step 3: Slanted valleys, and landscapes that are no parabolas

Mostly the valley does not lie along the axes. Then the directions are the eigenvectors of the Hessian H, and the bends are its eigenvalues (lesson 12.14). For E = ½**x**ᵀH**x** the rule is new **x** = (I − kH)**x**, and along an eigenvector this is again the factor 1 − kλ. Nothing else changes.

And if the landscape is not a parabola? Near a lowest place it looks like one, so close to the goal everything holds with the Hessian there. On the way, the bends change from place to place. What you need is a bound: a number L such that no bend anywhere on the way is larger than L. Then each step with k < 2/L goes down. The section after next proves it, and says by how much:

$$f(\text{new}) \le f(\text{old}) - k\left(1 - \frac{kL}{2}\right)\lvert\nabla f\rvert^2$$

The bracket is positive exactly when k < 2/L. If you have no idea of L, there is a rule that works in practice: *try a step. If the value has not fallen, go back and halve k.* Example 3 uses it.

### Step 4: Is it the deepest valley?

Going downhill leads to a place where the slope is 0. Whether it is the lowest place *of all*, the slope cannot say. For this you need a property of the whole landscape.

A function is **convex** if each straight string between two points of its graph lies on or above the graph. In a formula, for all places **p** and **q** and all t between 0 and 1:

$$f\big((1 - t)\,\mathbf p + t\,\mathbf q\big) \le (1 - t)\,f(\mathbf p) + t\,f(\mathbf q)$$

For one letter you know it from lesson 9.10. With several letters it says: *each straight walk shows a curve that bends upwards or is straight.*

(The places themselves must form a set without dents and holes, so that each straight walk stays inside. Problem 3 is about this.)

Then there can be no false valley. Suppose you stand on a flat place **p** and a deeper place **q** exists. Stretch a string from **p** to **q**. It goes down all the way. The graph has to lie below the string, so it also goes down right from the beginning. Then **p** is not flat. *In a convex landscape each flat place is a lowest place of all.*

{% include figure.html name="gd-string" caption="Left: all strings lie above the curve. There is one valley. Right: a string cuts through the curve, and there are two valleys. Whoever starts on the wrong side ends in the higher one." %}

### Step 5: Three tests, and a kit

How do you see whether a function is convex?

1. **The string.** Find two places and one point between them where the function is *above* the string. One such case is enough to say no. To say yes, you need it for all.
2. **The tangent plane.** Convex means: the graph lies above each of its tangent planes, f(**q**) ≥ f(**p**) + ∇f(**p**) · (**q** − **p**).
3. **The Hessian.** Convex means: *everywhere*, no eigenvalue of H is negative. For two letters: both numbers on the diagonal are ≥ 0, and so is the determinant.

Often you need no test at all, because the function is built from convex pieces. These are allowed:

- *Sums* of convex functions, and positive multiples.
- The *largest* of several convex functions.
- A convex function of something *straight*, such as (2x − 3y + 1)² or $$e^{x + 2y}$$.

Differences and products are not allowed: x² − y² is a saddle, and so is x · y.

This is why so many methods add up squares. Each square of something straight is convex, and so is the sum. A line fit has a landscape with only one valley, for a thousand data as well. For a neural network this is not so, since weights are multiplied by weights.

*Lowest* does not mean *only one*. In a gutter all places on the bottom are equally good. If all eigenvalues of H are positive everywhere, there is at most one lowest place. And there need not be any: eˣ is convex and falls for ever.

### Step 6: Change the units, and the valley becomes round

Let us measure the second screw in other units: write z = 3y. Then 9y² = z², and

$$E = \tfrac12\,(x^2 + z^2)$$

The ellipses have become circles. The arrow against the gradient points straight at the centre, κ = 1, and with k = 1 *one single step* is enough.

{% include figure.html name="gd-units" caption="One landscape in two units. Left, the arrow against the gradient misses the lowest place. Right, it points straight at it." %}

So a good step depends on the units in which you count. This was the riddle of the bread in lesson 13.3: between degrees and minutes there is no steepest direction by nature. Now you know which units are the best: *those in which the bends are the same in all directions.*

Newton's method (lesson 13.5) finds these units by itself. It takes H⁻¹∇f instead of k∇f, so it divides by the bend in each direction. For a million letters H has a million times a million entries, and you cannot do this. Then people scale each letter by itself, as well as they can. The next picture lets you try.

{% include viz.html type="function-plot" family="valley" %}

Set the step to 100 per cent of the limit and a little more. Then take the gorge, and see how many steps it needs even with the best step.

## Where the formula comes from

**How much one step brings.** Let L be a number such that no bend is larger: in each place and each direction **u** of length 1, **u**ᵀH**u** ≤ L. Start at **p** and walk against the gradient. The value on the way is a function of one letter:

$$g(t) = f(\mathbf p - t\,\nabla f)$$

Let s be the squared length of the gradient at **p**. By the chain rule g′(0) = −∇f · ∇f = −s. And g″(t) = ∇fᵀH∇f with the H of that place, so g″ ≤ L · s. Now integrate twice, from 0 to k:

$$\begin{aligned} g'(t) &\le -s + L\,s\,t \\[4pt] g(k) &\le g(0) - s\,k + \tfrac12\,L\,s\,k^2 \\[4pt] &= f(\mathbf p) - k\left(1 - \tfrac{kL}{2}\right)s \end{aligned}$$

For k < 2/L the bracket is positive, and each step goes down as long as the gradient is not 0. This guarantee is best for k = 1/L: then the value falls by at least s/(2L). (This is a guarantee for the worst case. On a parabola with its bends known, the k of Step 2 is better.)

**Why the three tests say the same.** A function of several letters is convex exactly when each straight walk g(t) = f(**p** + t**d**) is convex as a function of t. That is only the definition, read along one line. For one letter you know from lesson 9.10: convex means the slope never falls, so g″ ≥ 0, and this means the curve lies above its tangents. Now translate. g″(t) = **d**ᵀH**d**, and "≥ 0 for each **d**" is what "no negative eigenvalue" means. And "g lies above its tangent at 0", read at t = 1, is f(**p** + **d**) ≥ f(**p**) + ∇f · **d**.

**Why a flat place is a lowest place.** Put ∇f(**p**) = **0** into the last inequality: f(**q**) ≥ f(**p**) for all **q**. That is all.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Take one direction with the bend λ. The slope is λ times the error, so the step takes away kλ times the error, and 1 − kλ of it is left. If this is to be smaller than the error, on either side, kλ must be less than 2. Everything else is this sentence for the steepest and for the flattest direction.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: One line, and four clocks

Somebody counts the stork nests in a village: 4, 7, 8, 11 and 15 in the years 2021 to 2025. A program is to fit the line u + v · t by gradient descent. What is to become small is half the mean of the squared gaps:

$$E(u, v) = \tfrac12\ \text{mean of}\ (u + v\,t - y)^2$$

**Asked.** How many steps are needed until the distance of (u, v) from the best place is a thousandth of what it was, if t is the year, 2021 to 2025? And if t runs from 1 to 5? Or from −2 to 2?

**Plan.** Find the Hessian. Its eigenvalues give the condition number, and this gives the number of steps.

**Work.** E is quadratic. ∂E/∂u is the mean of the gaps, and ∂E/∂v is the mean of t times the gap. Differentiate once more:

$$H = \begin{pmatrix} 1 & \text{mean of } t \\ \text{mean of } t & \text{mean of } t^2 \end{pmatrix}$$

The counts of the nests do not appear in it. *Only the clock decides about the valley.*

*Clock A: t = 2021 to 2025.* The mean is 2023, and the mean of the squares is 2023² + 2 = 4,092,531. The trace is 4,092,532, and the determinant 4,092,531 − 2023² = 2. So one eigenvalue is about 4,092,532, and the other is 2/4,092,532 = 0.00000049. The condition number is 8.4 · 10¹², and the number of steps about 3.5 times as much, 2.9 · 10¹³. At a million steps a second, the program needs eleven months. For five numbers.

*Clock B: t = 1 to 5.* The mean is 3, the mean of the squares 11. The determinant is 11 − 9 = 2 again. λ² − 12λ + 2 = 0 gives 11.83 and 0.169, so κ = 70, and the best k is 2/12 = 1/6. About 240 steps.

*Clock C: t = −2 to 2.* The mean is 0, the mean of the squares 2. H is diagonal with 1 and 2. κ = 2, the best k is ⅔, the factor ⅓. Seven steps are enough, and you can do them by hand. Now ∂E/∂u = u − 9 and ∂E/∂v = 2v − 5.2, since the mean of t · y is 26/5. From (0, 0):

| step | u | v |
| --- | --- | --- |
| 1 | 6 | 3.47 |
| 2 | 8 | 2.31 |
| 3 | 8.67 | 2.70 |

*Clock D: t = −2 to 2, divided by √2.* Now the mean of the squares is 1 and H = I. One step with k = 1, and you are there.

**Close.** The line is the same in all four cases: 9 nests in the middle year and 2.6 more each year. Only the letters are different. With clock A, u is the number of nests in the year 0, two thousand years away from the data. If the slope changes by only 0.1, the number for the year 0 moves by 202. *This is what makes the valley long: a letter that asks about a place far from the data.* So before each such search, subtract the mean from every column of the data and divide by the spread. It costs two lines and here saves eleven months.

{% include figure.html name="gd-clocks" caption="The lines of equal error for clock B (left) and clock D (right), with the way of the search. On the left the path jumps to and fro across the narrow valley and hardly moves along it. On the right it takes one step." %}

### Example 2: Your move. Which landscapes have only one valley?

Decide for each function whether it is convex, on the whole plane or where it is defined. Use the test or the kit that is quickest.

- (a) x² + xy + y², and then x² + 4xy + y²
- (b) √(x² + y²), the distance from the origin
- (c) the largest of the three numbers x, y and −x − y
- (d) −ln x − ln y, for positive x and y
- (e) the square of the distance from the origin, minus 1, squared: (x² + y² − 1)²

<details class="check" markdown="1">
<summary>Part (a): two forms</summary>

The first has the Hessian (2, 1; 1, 2) with the determinant 3 and a positive diagonal: convex. The second has (2, 4; 4, 2) with the determinant −12: not convex. Look along (1, −1): t² − 4t² + t² = −2t². A mixed term is harmless as long as it is small against the squares.

</details>

<details class="check" markdown="1">
<summary>Part (b): the distance</summary>

At the origin it has a tip and no Hessian. Take the string: for two places **p** and **q**, the point between them is (1 − t)**p** + t**q**, and its length is at most (1 − t) times the length of **p** plus t times the length of **q**. That is the triangle inequality, and it says exactly that the string lies on or above. Convex. The graph is a cone.

</details>

<details class="check" markdown="1">
<summary>Part (c): the largest of three</summary>

Each of the three is straight, so it is convex, and the largest of convex functions is convex. The graph is an inverted pyramid with three faces. Its lowest place is (0, 0), and there it has no gradient.

</details>

<details class="check" markdown="1">
<summary>Part (d): two logarithms</summary>

The Hessian is diagonal with 1/x² and 1/y², both positive. Convex. It has no lowest place: for large x and y it falls for ever.

</details>

<details class="check" markdown="1">
<summary>Part (e): a square of something convex</summary>

The square of something *straight* is convex. But x² + y² − 1 is not straight. Take the places (1, 0) and (−1, 0), where the function is 0. In the middle, at (0, 0), it is 1. The graph is above the string, so it is not convex. It has a whole circle of lowest places, with a hill in the middle, like the bottom of a wine bottle.

**Check.** At the origin the Hessian is (−4, 0; 0, −4): a summit. ✓

</details>

### Example 3: Off the usual path. The step that was tested at the goal

The error of a machine is E = ¼(x² + y²)², a very flat bowl with steep walls. "I have tested k = 0.1," says the engineer. "I started at (1, 1), and it got better in each step. At the bottom all bends are 0. So 2/λ is infinite, and I could take an even larger step." The next day the machine starts at (4, 3).

**Asked.** What happens?

**The wrong turn.** "At the goal the Hessian is zero. So the limit 2/$$\lambda_{\max}$$ allows any step."

Let us see. The gradient is (x² + y²) · (x, y). So each step multiplies the place by 1 − k(x² + y²). At (4, 3), x² + y² is 25, and the factor is 1 − 2.5 = −1.5:

$$\begin{aligned} (4, 3) &\to (-6,\, -4.5) \\[2pt] &\to (27.75,\, 20.81) \\[2pt] &\to (-3311,\, -2483) \end{aligned}$$

**What went wrong.** The bend at the *goal* says how the last steps go. For the first ones, the bend *on the way* counts. In the direction outwards it is 3(x² + y²), and at (4, 3) this is 75. There, 2/75 = 0.027 is the limit that is always safe, and 0.1 is far above it. In fact, k = 0.1 works for all starts inside the circle x² + y² < 20 and for none outside. (4, 1) is all right with 17, and (4, 3) is not.

**How to notice.** The error rises from one step to the next. Watch E, not the place. A single rise may be harmless, but rising twice in a row by growing amounts is a clear warning. On a landscape with fixed bends it is the beginning of the end. (Where the bends change, the search may still save itself. The paper below shows such a case.) And ask of each test: did it start as far away as the real case?

**The right way.** Try, look, and halve if necessary. At (4, 3), E is ¼ · 25² = 156. With k = 0.1 you come to (−6, −4.5) with E = 791. Worse, so go back and halve: k = 0.05 has the factor 1 − 1.25 = −0.25 and leads to (−1, −0.75), with E = 0.61. Accepted.

**Close.** Three notes on this rule. It needs only values of E, no Hessian. Good programs demand a little more than "lower": the value has to fall by a fair share of k times the squared length of the gradient, otherwise the steps could shrink before the goal is reached. And after some good steps they try a larger k again, because at the bottom, where the bowl is flat, a small step crawls.

## What people get wrong

**Looking at the size of the steps to judge the progress.** In a long valley the steps get small far away from the goal. *How to notice:* the program stops because "nothing changes any more". Then try a start from another side. If it stops somewhere else, then stopping does not prove that you have arrived. Compare the two values, and look at the size of the gradient at both places.

**Making the step smaller whenever something goes wrong.** A smaller k cures growing zigzags. It does not cure slowness, wrong valleys or wrong gradients. *How to notice:* with half the step, the same thing happens in twice as many steps.

**Blaming the number of letters.** The condition number decides how many steps are needed. The letters only decide how long each step takes. *How to notice:* a problem with two letters takes as long as one with thousands.

**Testing convexity at one place.** The Hessian has to be without negative eigenvalues *everywhere*. *How to notice:* the test was made at the lowest place. There it always comes out well.

**Calling a function not convex because it has a tip.** The distance and the largest of several numbers are convex and have places without a gradient. *How to notice:* the argument needs a derivative where there is none. Then use the string.

**Believing that convex means "has a lowest place".** eˣ has none. *How to notice:* the value goes on falling, and the letters grow and grow.

**Forgetting the units.** One column in millimetres and one in kilometres makes a gorge. *How to notice:* the numbers in the columns have very different sizes, or none of them is near 0.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Let f(x, y) = x² + 2y², and start at (4, 2).

- (a) Make two steps with k = 0.1.
- (b) Up to which k does the method arrive?
- (c) Which k is the best, and by which factor does the error shrink? Make one step.
- (d) What happens for k = 0.5 exactly?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The gradient is (2x, 4y). So x is multiplied by 0.8 and y by 0.6: (3.2, 1.2), then (2.56, 0.72).

(b) The bends are 2 and 4, *not* 1 and 2. So k < 2/4 = 0.5.

(c) k = 2/(2 + 4) = ⅓, with the factor (4 − 2)/(4 + 2) = ⅓. One step: x · (1 − ⅔) = 1.33 and y · (1 − 4/3) = −0.67.

(d) x is multiplied by 0 and is right at once. y is multiplied by −1: 2, −2, 2, −2, for ever. The method does not run away and does not arrive.

**Check.** In (c) both parts have shrunk to a third, with different signs. ✓

**Answer:** (a) (3.2, 1.2) and (2.56, 0.72). (b) k < 0.5. (c) k = ⅓, factor ⅓, (1.33, −0.67). (d) y jumps to and fro between 2 and −2.

</details>

**2.** Let f(x, y) = 1.5x² + xy + 1.5y².

- (a) Find the Hessian and its eigenvalues. Is f convex?
- (b) Up to which k does the method arrive? Which one is the best?
- (c) Start at (3, 1) and make one step with k = ¼. Then split (3, 1) into the two own directions and explain what has happened.
- (d) How many steps with the best k make the error less than a thousandth?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) H = (3, 1; 1, 3), with the eigenvalues 4 for (1, 1) and 2 for (1, −1). Both are positive, so f is convex.

(b) k < 2/4 = 0.5. The best one is 2/(2 + 4) = ⅓.

(c) The gradient is (3x + y, x + 3y) = (10, 6). New place: (3 − 2.5, 1 − 1.5) = (0.5, −0.5). Now split: (3, 1) = 2 · (1, 1) + 1 · (1, −1). With k = ¼ the factor of the first direction is 1 − 1 = 0, and that of the second is 1 − ½ = ½. So the first part has vanished in one step, and half of the second is left: (0.5, −0.5). ✓

(d) The factor is ⅓. 3⁶ = 729 and 3⁷ = 2,187, so 7 steps.

**Check.** f(3, 1) = 13.5 + 3 + 1.5 = 18 and f(0.5, −0.5) = 0.375 − 0.25 + 0.375 = 0.5. ✓

**Answer:** (a) 4 and 2, convex. (b) k < 0.5, best ⅓. (c) (0.5, −0.5). (d) 7.

</details>

**3.** A *set* is convex if with any two of its points it also contains the straight line between them.

- (a) Which of these are convex: a full disc, its rim alone, a half-plane such as x + 2y ≤ 4, a star, a single point?
- (b) Two convex sets overlap. Is the common part convex? And the two together?
- (c) f is convex. Show that the set of all places with f ≤ c is convex, for each c.
- (d) In lesson 13.8, a plan had to keep several limits of the form "straight ≤ number". Why is the set of allowed plans convex? Why does this help if the cost is convex, too?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The disc, the half-plane and the point are convex. The rim is not (the line between two of its points runs through the inside), and the star is not.

(b) The common part is convex: if two points lie in both sets, the line between them lies in both. The two together are in general not, think of two discs that overlap a little.

(c) Let f(**p**) ≤ c and f(**q**) ≤ c. In between, the string is at most c, and f is below the string. So f ≤ c there as well.

(d) Each limit allows a half-plane (with more letters, a half-space), and the common part of convex sets is convex. So the straight walk between two allowed plans stays allowed. Then the argument with the string works again: *no plan can be the best one nearby without being the best of all.* This is why such problems can be solved for thousands of letters.

**Check.** For f = x² + y² and c = 4, the set in (c) is the disc with the radius 2. ✓

**Answer:** (a) Disc, half-plane, point. (b) Yes, and in general no. (c) By the string. (d) It is an overlap of half-planes, and there is no false best plan.

</details>

**4.** True or false? Give a reason or a counterexample.

- (a) On a landscape with the same bends everywhere: if the value rises in a step, k was above 2/$$\lambda_{\max}$$.
- (b) If the value falls in every step, k was well chosen.
- (c) If f and g are convex, then f · g is convex.
- (d) A convex function has exactly one lowest place.
- (e) If f is convex and **p** is flat, no other place has a lower value.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True for a parabola landscape with the correct gradient: for k < 2/$$\lambda_{\max}$$ each part of the error shrinks. If the bends change on the way, it is the largest bend on this step that counts, and that may be larger than the one at the start or at the goal.

(b) False. k = 0.000001 makes the value fall in each step and never arrives. And k = 0.23 for the telescope makes it fall for a while.

(c) False. x and y are both straight, so convex, and their product is a saddle.

(d) False. It can have none (eˣ), or a whole line of them, such as (x − y)².

(e) True. The graph lies above the tangent plane, and that is level at the height f(**p**).

**Check.** (b) With k = 0.23 the telescope showed 45, 29.2, 20.1, 15.2. ✓

**Answer:** (a) True, for a landscape with fixed bends. (b) False. (c) False. (d) False. (e) True.

</details>

**5.** In lesson 13.8 a company wanted 100 machines from two workshops and named a price p. The workshops then made 1.25p machines together. Each month the company raised the price by k for each missing machine.

- (a) Write the new price. By which factor does the distance from the right price, 80, change?
- (b) What was the factor for k = 0.4? Which k reaches 80 in one month?
- (c) Above which k does the price run away? Follow k = 2 from p = 70 for three months.
- (d) A third workshop is built, and now 2p machines are made. Nobody tells the company, and it keeps k = 1.2. What happens?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) New p = p + k(100 − 1.25p). For p = 80 + e the bracket is −1.25e. So the distance e is multiplied by 1 − 1.25k.

(b) 1 − 0.5 = 0.5: the distance is halved, as we saw. For k = 0.8 the factor is 0.

(c) For each k above 2/1.25 = 1.6. (At 1.6 exactly the factor is −1, and the price swings for ever.) With k = 2 the factor is −1.5: the distances are −10, 15, −22.5, 33.75, so the prices are 70, 95, 57.5, 113.75.

(d) The factor was 1 − 1.5 = −0.5, a safe zigzag. Now it is 1 − 1.2 · 2 = −1.4, and the price runs away. *The workshops answer more strongly than before, and a rule that was tested becomes too strong.* This happens in real markets, and in each control system in which a part is exchanged for a stronger one.

**Check.** From 70: 100 − 87.5 = 12.5 missing, times 2 is 25, so 95. ✓

**Answer:** (a) 1 − 1.25k. (b) 0.5; k = 0.8. (c) Above 1.6; 70, 95, 57.5, 113.75. (d) The factor is −1.4, and the price runs away.

</details>

### In the wild

**6.** Four searches have written down their error after each step. All four want to reach 0.

{% include figure.html name="gd-logs" caption="The error after each step, for four searches. The scale upwards is logarithmic: each line is ten times the one below." %}

- (a) In which search was the step too large?
- (b) In which one is the valley narrow?
- (c) Which one has perhaps arrived in a wrong valley? What else could it be?
- (d) For each one, what would you do next?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) C. At first the error falls. The flat directions are getting better, and the steep part is still tiny. But this part grows by the same factor in each step, and on this scale that is a straight line upwards. After a while it takes over.

(b) B. First it falls quickly, as long as the steep directions are getting better. Then it falls along a straight line with a small slope, and goes on doing so. That is the flattest direction with its factor near to 1.

(c) D. It has become level, and not at 0. It may be a wrong valley. It may also be the *right* place, with an error that cannot become smaller, because the data do not fit any better. Or it is a plain or a saddle, on which the gradient is nearly 0.

(d) A is healthy, leave it alone. B: change the units, subtract the means and divide by the spreads, or use momentum (Problem 8). C: go back to the last good place, and halve k. D: look at the size of the gradient. If it is 0, look at the bends, and start again from other places. If these all end at the same height, it is probably the best that can be done.

**Check.** On a logarithmic scale, "the same factor in each step" is a straight line (lesson 4.7). A, B and C show such lines at the end. ✓

**Answer:** (a) C. (b) B. (c) D, or an error that cannot be avoided. (d) As above.

</details>

**7.** Three readings in a row are 6, 16 and 2. They are shaky, and neighbours should not differ so much. Look for three smoother numbers u, v, w that make this smallest:

$$\begin{aligned} E = {}&\tfrac12\left[(u - 6)^2 + (v - 16)^2 + (w - 2)^2\right] \\[2pt] &+ \tfrac12\left[(v - u)^2 + (w - v)^2\right] \end{aligned}$$

- (a) What do the two brackets want? Why is E convex, without any calculation?
- (b) Write ∇E = **0** as a system of equations. Show that (8, 10, 6) solves it.
- (c) The Hessian has the own directions (1, 1, 1), (1, 0, −1) and (1, −2, 1). Find the bends, the largest allowed step and the best one.
- (d) Which pattern in the data is flattened most? What does that have to do with the bends?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first one wants to stay near the readings, the second one wants small differences between neighbours. E is a sum of squares of straight expressions, so it is convex.

(b) By u: (u − 6) − (v − u) = 0, so 2u − v = 6. By v: −u + 3v − w = 16. By w: −v + 2w = 2. With (8, 10, 6): 16 − 10 = 6, −8 + 30 − 6 = 16, −10 + 12 = 2. ✓

(c) H has the rows (2, −1, 0), (−1, 3, −1), (0, −1, 2). H(1, 1, 1) = (1, 1, 1), bend 1. H(1, 0, −1) = (2, 0, −2), bend 2. H(1, −2, 1) = (4, −8, 4), bend 4. So k < ½, and the best is 2/(1 + 4) = 0.4, with the factor 0.6.

(d) The readings are 8 · (1, 1, 1) + 2 · (1, 0, −1) − 4 · (1, −2, 1). The system in (b) says: H times (u, v, w) is the list of the readings. H multiplies each part by its bend. So the solution has each part of the readings *divided* by its bend: 8/1, 2/2 and −4/4, that is 8, 1 and −1. *The mean stays, the slope is halved, and the zigzag keeps only a quarter.* The bend 4 belongs to the pattern that goes up and down the most. Such a filter lets slow changes pass and weakens fast ones. In Stage 17 you meet it with waves.

**Check.** 8 + 1 − 1 = 8, 8 + 0 + 2 = 10, 8 − 1 − 1 = 6. ✓

**Answer:** (b) (8, 10, 6). (c) Bends 1, 2 and 4, k < 0.5, best 0.4. (d) The zigzag (1, −2, 1), because its bend is the largest.

</details>

**8.** A long valley: E = ½(x² + 100y²).

- (a) How many steps with the best k make the error less than a thousandth?
- (b) In the paper lab of Stage 9 you met momentum: each step keeps a part of the last one. For a parabola valley, the best momentum changes the factor from (κ − 1)/(κ + 1) to (√κ − 1)/(√κ + 1). (You may believe this.) How many steps are needed now?
- (c) Compare for κ = 10,000. State a rule of thumb.
- (d) A step costs 0.02 seconds, and changing the units so that κ = 1.5 costs you an hour of work. The search has κ = 1,000,000. What do you do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) κ = 100, factor 99/101 = 0.980198. (ln 1000)/0.0200007 = 345.4, so 346 steps.

(b) √κ = 10, factor 9/11 = 0.818. (ln 1000)/0.20067 = 34.4, so 35 steps.

(c) Without momentum 34,539. With it, √κ = 100, and this is as in (a): 346. *Momentum replaces κ by its root.* The worse the valley, the more it helps.

(d) Without anything: 3.45 million steps, 19 hours. With momentum: √κ = 1,000, 3,454 steps, 69 seconds. With new units: factor 0.2, 5 steps. If the search runs once, take momentum and go for a coffee. If it is to run every day, or if you do not trust the best momentum (it needs both bends), do the hour of work.

**Check.** 0.818³⁴ = 0.00108 and 0.818³⁵ = 0.00088. ✓

**Answer:** (a) 346. (b) 35. (c) 34,539 against 346: κ becomes √κ. (d) Once: momentum. Often: better units.

</details>

**9.** A ship hears two buoys. One lies at (−3, 0), the other at (3, 0), and both seem to be exactly 5 km away. A program looks for the place **p** that makes this smallest:

$$E = (d_1 - 5)^2 + (d_2 - 5)^2$$

Here d₁ and d₂ are the distances of **p** from the buoys.

- (a) Find two places with E = 0. Show with one string that E is not convex.
- (b) Where does gradient descent end from (1, 1), and where from (1, −0.1)? Answer by symmetry.
- (c) What happens from (1, 0)?
- (d) The program says "(0, 4), error 0". What must it say as well? What would make the answer unique?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (0, 4) and (0, −4), since √(9 + 16) = 5. In the middle of the string, at (0, 0), E = (3 − 5)² + (3 − 5)² = 8. That is above the string, which is at 0.

(b) The x-axis is a mirror for E. On it, the gradient has no part across it, so no path crosses it with small steps. And above the axis there is only one flat place. The gradient is built from the two arrows of length 1 that point away from the buoys, with the factors 2(d₁ − 5) and 2(d₂ − 5). Off the axis these arrows do not lie on one line, so they cancel only if both factors are 0. That is the place with d₁ = d₂ = 5. From (1, 1) the search ends at (0, 4), and from (1, −0.1) at (0, −4). The start decides.

(c) It stays on the x-axis for ever and comes to (0, 0), with E = 8. This is a saddle: a lowest place along the axis, a highest one across it. With an exact zero it never leaves. With rounding errors it would, at some time.

(d) "There may be a second place with the same error, and I have looked on one side only." The other solution is the mirror image. A third buoy that is not on the x-axis decides between them. So does the knowledge which side is land, or the place of one hour ago.

**Check.** At (0, 1): E = 2(√10 − 5)² = 6.75, less than 8. So it goes down when you leave the axis. ✓

**Answer:** (a) (0, 4) and (0, −4), with E = 8 between them. (b) (0, 4) and (0, −4). (c) The saddle (0, 0). (d) That there may be a second answer. A third buoy off the line of the two decides.

</details>

**10.** Four sensors stand in a ring around a field. Each one can only talk to its two neighbours. They have measured 10, 40, 20 and 50 and want to agree on the mean, without a centre. Each one adds k times the sum of the differences to its two neighbours:

$$\text{new } x_1 = x_1 + k\left[(x_2 - x_1) + (x_4 - x_1)\right]$$

- (a) Make one round with k = ¼, and a second one.
- (b) Which function goes downhill here? Is it convex? What are its lowest places?
- (c) Why does the mean never change?
- (d) The bends are 0, 2, 2 and 4. Up to which k does it work, and which k is the best? What happens for k = ½?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First: 10 + ¼(30 + 40) = 27.5. Second: 40 + ¼(−30 − 20) = 27.5. Third: 20 + ¼(20 + 30) = 32.5. Fourth: 50 + ¼(−40 − 30) = 32.5. Next round: 28.75, 28.75, 31.25, 31.25. The mean 30 is near.

(b) E = ½[(x₁ − x₂)² + (x₂ − x₃)² + (x₃ − x₄)² + (x₄ − x₁)²]. Its derivative by x₁ is (x₁ − x₂) + (x₁ − x₄), and minus that is the bracket. It is a sum of squares of straight expressions, so convex. It is 0 when all four numbers are equal, so there is a whole line of lowest places.

(c) Each difference appears twice, once with plus and once with minus. What one gives, the other takes. So of the whole line, the search comes to the point with the right mean.

(d) k < 2/4 = ½. The direction with the bend 0 is "all equal", and that is where nothing is to be changed. So the others count, 2 and 4: the best k is 2/(2 + 4) = ⅓. For k = ½: 45, 15, 45, 15, then 15, 45, 15, 45, for ever.

**Check.** With k = ½: 10 + ½ · 70 = 45 and 40 − ½ · 50 = 15. ✓

**Answer:** (a) 27.5, 27.5, 32.5, 32.5, then 28.75, 28.75, 31.25, 31.25. (b) Half the sum of the squared differences, convex, lowest where all are equal. (c) Gains and losses cancel. (d) k < ½, best ⅓; for ½ it swings for ever.

</details>

### Stretch

**11.** Lesson 8.4 let the temperature T of the softmax go to zero. Here is a function that stands behind it, a smooth version of "the larger of two numbers":

$$f(x, y) = T\,\ln\left(e^{x/T} + e^{y/T}\right)$$

- (a) Find the gradient. What are the two partial derivatives together? Where have you seen them?
- (b) Find the Hessian. Write p for the first partial derivative. Show that f is convex.
- (c) How large can the largest bend become? What does that mean for the step if T becomes small?
- (d) Show that the largest of x and y is at most f, and f is at most the largest plus T ln 2.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The T and the 1/T cancel:

$$f_x = \frac{e^{x/T}}{e^{x/T} + e^{y/T}}, \qquad f_y = \frac{e^{y/T}}{e^{x/T} + e^{y/T}}$$

Together they are 1. They are the shares of the softmax function. *The softmax is the gradient of the smoothed maximum.*

(b) With p = 1/(1 + $$e^{(y-x)/T}$$), the derivative of p by x is p(1 − p)/T, and by y the opposite. So

$$H = \frac{p(1 - p)}{T}\begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$$

The matrix has the eigenvalues 2 and 0, and the factor is positive. No eigenvalue is negative, so f is convex.

(c) The largest bend is 2p(1 − p)/T. p(1 − p) is at most ¼, for p = ½. So L = 1/(2T), and k must be below 4T. *The colder, the sharper the edge between x and y, and the smaller the step.* For T → 0 the function becomes the maximum, with a real edge and no bend that could be bounded.

(d) Let x be the larger one. The sum of the two powers is at least $$e^{x/T}$$ and at most twice that. Take the logarithm and multiply by T: between x and x + T ln 2.

**Check.** T = 1, x = 2, y = 1: f = ln(e² + e) = 2.313, between 2 and 2.693. ✓

**Answer:** (a) The softmax shares, together 1. (b) Eigenvalues 2p(1 − p)/T and 0. (c) At most 1/(2T), so k < 4T. (d) By comparing the sum with its largest term.

</details>

**12.** The number of steps in this lesson needs a smallest bend. What if the valley becomes flatter and flatter? Let f be convex with no bend above L, let **b** be a lowest place, and k ≤ 1/L.

- (a) Let d be the distance of **p** from **b**. Expand the squared distance of the new place p − k∇f from **b**.
- (b) Use two inequalities of the lesson to show: 2k · (f(new) − f(**b**)) ≤ (old distance)² − (new distance)².
- (c) Add this up over n steps. Conclude that after n steps the value is above the lowest one by at most d²/(2kn), where d is the distance at the start.
- (d) For clock B of Example 1, start (0, 0), goal (1.2, 2.6) and k = 0.08: what is guaranteed after 100 steps?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write **e** = **p** − **b**, and let s be the squared length of ∇f. Then

$$\lvert\mathbf e - k\nabla f\rvert^2 = \lvert\mathbf e\rvert^2 - 2k\,\nabla f\cdot\mathbf e + k^2 s$$

(b) *First:* the graph lies above the tangent plane at **p**. For the place **b**: f(**b**) ≥ f(**p**) − ∇f · **e**, so ∇f · **e** ≥ f(**p**) − f(**b**). *Second:* a step with k ≤ 1/L lowers the value by at least ks/2, so k²s ≤ 2k(f(**p**) − f(new)). Put both into (a):

$$\begin{aligned} (\text{new distance})^2 \le{} &(\text{old distance})^2 \\ &- 2k\,(f(\mathbf p) - f(\mathbf b)) \\ &+ 2k\,(f(\mathbf p) - f(\text{new})) \end{aligned}$$

f(**p**) cancels, and what is left is the claim.

(c) On the right the distances cancel in a chain (lesson 5.3), and at most d² is left. On the left are n terms. The values fall in each step, so the last one is the smallest, and n times it is at most the sum. So 2kn · (last gap) ≤ d².

(d) d² = 1.44 + 6.76 = 8.2. L = 11.83, and 1/L = 0.0845, so 0.08 is allowed. 8.2/(2 · 0.08 · 100) = 0.51.

*This guarantee does not need any smallest bend.* It holds in gutters and for tails that become ever flatter. But it is weak: ten times the accuracy costs ten times the steps.

**Check.** At the start the gap is ½(mean of y²) minus the lowest error, 47.5 − 0.24 = 47.3, so 0.51 is a real gain. ✓

**Answer:** (c) At most d²/(2kn). (d) At most 0.51.

</details>

**13.** Two numbers are multiplied, and the product is to be 1: f(x, y) = ½(xy − 1)². It is the smallest picture of a neural network with two layers.

- (a) Is f convex? What are its lowest places?
- (b) Show: at a lowest place the Hessian has the eigenvalues x² + y² and 0. What are the own directions?
- (c) At which lowest places can gradient descent come to rest if k = 0.25? And if k = 0.2?
- (d) For which k can it not come to rest at any of them?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Its lowest places are the hyperbola xy = 1, with both branches. (1, 1) and (−1, −1) both have the value 0, and between them, at (0, 0), it is ½. So it is not convex.

(b) $$f_x$$ = (xy − 1)y and $$f_y$$ = (xy − 1)x. Then $$f_{xx}$$ = y², $$f_{yy}$$ = x² and $$f_{xy}$$ = 2xy − 1, which is 1 = xy on the hyperbola. So

$$H = \begin{pmatrix} y^2 & xy \\ xy & x^2 \end{pmatrix} = \begin{pmatrix} y \\ x \end{pmatrix}\begin{pmatrix} y & x \end{pmatrix}$$

It has rank 1. Along (y, x), across the valley, the bend is x² + y². Along (x, −y), in the direction of the valley, it is 0.

(c) The bend has to be at most 2/k, otherwise each small error grows. (A start exactly on the hyperbola stays there for every k. Such lucky hits are left aside here.) For k = 0.25: x² + y² ≤ 8. For k = 0.2: x² + y² ≤ 10. For example, (3, ⅓) has 9.11. With k = 0.2 the search can stay there, and with k = 0.25 it cannot. *A larger step does not only change how quickly you arrive. It decides at which places you can arrive.*

(d) On the hyperbola, x² + y² is smallest at (1, 1) and (−1, −1), where it is 2 (lesson 5.10: x² + y² ≥ 2xy). So for 2/k < 2, k > 1, no place is left.

**Check.** At (3, ⅓): the trace of H is 9 + 1/9 = 9.11, the determinant x²y² − x²y² = 0. ✓

**Answer:** (a) No. The hyperbola xy = 1. (b) x² + y² across the valley and 0 along it. (c) Where x² + y² is at most 8, or at most 10. (d) For k > 1.

</details>

## In a paper

Jeremy Cohen, Simran Kaur, Yuanzhi Li, J. Zico Kolter and Ameet Talwalkar, "Gradient Descent on Neural Networks Typically Occurs at the Edge of Stability", International Conference on Learning Representations (ICLR), 2021.

You have just learned: k must be below 2/$$\lambda_{\max}$$. So when a neural network is trained, one should first find its largest bend and then stay below the limit. This paper looked at what really happens.

**Their Section 2 is your Step 2.** The paper writes η for the step and calls the largest eigenvalue of the Hessian the *sharpness*.

> The update rule is $$x_{t+1} = x_t - \eta(ax_t + b)$$, which means that the error $$x_t - x^*$$ evolves as $$(x_{t+1} - x^*) = (1 - \eta a)(x_t - x^*)$$.

**Count along.** Their Figure 2 shows a parabola landscape with the eigenvalues 20 and 1, once with η = 0.09 and once with η = 0.11. Find the four factors before you go on.

<details class="check" markdown="1">
<summary>Solution</summary>

| η | 1 − 20η | 1 − η |
| --- | --- | --- |
| 0.09 | −0.8 | 0.91 |
| 0.11 | −1.2 | 0.89 |

The limit is 2/20 = 0.1. With 0.09 both factors are between −1 and 1. With 0.11 the steep direction grows by a fifth in each step: after 10 steps six times, after 40 steps 1,470 times. The flat direction gets *better* with the larger step, 0.89 instead of 0.91.

In the paper: "gradient descent converges along q₂ yet diverges along q₁, so diverges overall."

</details>

**First surprise: the valley becomes steeper.** They trained a network with a very small step and measured the largest bend on the way.

> so long as the sharpness is less than the value 2/η, it tends to continually rise

On one of their networks, with steps as small as one likes, it went up from 6.3 to a peak of 2,227.6. The authors call this progressive sharpening, and they say openly: "We do not know why progressive sharpening occurs".

**Second surprise: at the limit it does not explode.** With a usual step the sharpness rises until it is 2/η. Now the calculation says: a growing zigzag, and then the end. It begins just like that. The part along the steepest direction swings and grows, and the error jumps up once. But then:

> Instead, it enters a regime we call the Edge of Stability (§3.2), in which (1) the sharpness hovers right at, or just above, the value 2/η; and (2) the train loss behaves non-monotonically, yet consistently decreases over long timescales.

So the training lives for thousands of steps on exactly the edge that you have calculated.

**Work it.** How can this be? The parabola knows only "arrives" or "explodes". Use Problem 13, f = ½(xy − 1)², with k = 0.25, so with the limit 2/k = 8.

- (a) At the lowest place (3, ⅓) the bend is 9.11. What does a small error across the valley do there?
- (b) Start at (3, 0.3) and make three steps. The new x is x − k(xy − 1)y, and the new y is y − k(xy − 1)x.
- (c) What happens to x² + y² while the search swings? Why does the swinging end by itself?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Its factor is 1 − 0.25 · 9.11 = −1.28. It swings and grows.

(b) xy − 1 = −0.1. So x = 3 + 0.25 · 0.1 · 0.3 = 3.0075 and y = 0.3 + 0.25 · 0.1 · 3 = 0.375. Then xy − 1 = 0.1278, which gives x = 2.9955 and y = 0.2789. Then xy − 1 = −0.1645, and x = 3.0070, y = 0.4021. The gap grows and changes its sign each time: −0.1, 0.128, −0.165, 0.209.

(c) Look at x² − y². One step multiplies it by 1 − k²(xy − 1)²: write out (x − kry)² − (y − krx)² with r = xy − 1, and the mixed terms cancel. This factor is a little less than 1. *Each swing makes x² − y² smaller,* and the larger the swing, the more. So the search slides along the valley to places where x and y are more alike. There the bend x² + y² is smaller, because (x² + y²)² = (x² − y²)² + 4x²y², and in the valley the last term stays near 4. When it is below 8, the swings die out, and the search comes to rest: at (2.55, 0.39), with the bend 6.66.

*The error along the steep direction itself pushes the search away from the steep region.* In 2022 Damian, Nichani and Lee showed that something similar goes on in large networks, and called it self-stabilization.

{% include figure.html name="gd-edge" caption="The way of the search along the valley xy = 1, from the right. It swings across the valley, more and more, and slides to a place where the bend is below the limit. There it comes to rest." %}

</details>

**What came out.** The rule "k below 2/$$\lambda_{\max}$$" is right for parabolas. But whoever sets the step of a network by the bend *at the start* has not understood the landscape: the bend changes with the search, and it goes where the step sends it. The authors draw a careful conclusion:

> We hope that our empirical findings will both nudge the optimization community away from widespread presumptions that appear to be untrue in the case of neural network training …

**Read closely.** On page 2 there is a footnote on the sentence that gradient descent diverges if an eigenvalue exceeds 2/η:

> For convex quadratics, this is "if and only if."

So for a convex function with only squares, straight terms and a constant, the search should run away *only* if some eigenvalue is above 2/η. Test this with the simplest cases: f(x) = x, and f(x, y) = ½x² + y. And test the "if": does it always run away when an eigenvalue is too large?

<details class="check" markdown="1">
<summary>Solution</summary>

f(x) = x is a convex quadratic function with a = 0. No eigenvalue is above 2/η. But each step takes η away from x, so x runs to minus infinity. The same holds for y in the second one. The sentence is right if the function *has* a lowest place, and that is what the authors have in mind (they write "with a > 0" for one letter).

The "if" has an exception as well. When the start has *no part at all* along the steep direction, there is nothing that could grow. In exact arithmetic such a start arrives. With a computer, a rounding error is enough, and it grows as well. So in practice the "if" holds.

And what if an eigenvalue is exactly 2/η? Then the factor is −1, and the search swings for ever without growing.

</details>

**Four things for a reader.** Ask whether a statement is a proof, or a measurement on some networks: here it is a measurement, and the authors say so. Test an "if and only if" in both directions, and with a zero. If the theory of the simple case and the experiment disagree, look for the assumption that broke: here, a bend that stays the same. And build the smallest example that shows the effect. Two letters were enough.

## In code

Optional. Nothing later depends on it.

The program fits the stork line of Example 1 with four clocks. For each one it finds the bends of the 2 by 2 Hessian, takes the best step, and counts the steps until the line is right to a hundredth of a nest.

```python
"""One line through five numbers, four clocks, gradient descent."""
import math

YEARS = [2021, 2022, 2023, 2024, 2025]
NESTS = [4, 7, 8, 11, 15]


def mean(values):
    return sum(values) / len(values)


def bends(clock):
    """The two eigenvalues of the Hessian (1, m; m, s)."""
    m, s = mean(clock), mean([t * t for t in clock])
    det = mean([(t - m) ** 2 for t in clock])
    large = (1 + s + math.sqrt((1 + s) ** 2 - 4 * det)) / 2
    return det / large, large


def search(clock, k, most=100_000):
    """Steps until each value on the line is right to 0.01."""
    goal = [3.8, 6.4, 9.0, 11.6, 14.2]
    u = v = 0.0
    for step in range(1, most + 1):
        gaps = [u + v * t - y for t, y in zip(clock, NESTS)]
        slope_v = mean([g * t for g, t in zip(gaps, clock)])
        u, v = u - k * mean(gaps), v - k * slope_v
        line = [u + v * t for t in clock]
        if max(abs(a - b) for a, b in zip(line, goal)) < 0.01:
            return str(step)
    return f"over {most:,}"


def main():
    clocks = {
        "the year": YEARS,
        "1 to 5": [y - 2020 for y in YEARS],
        "-2 to 2": [y - 2023 for y in YEARS],
        "scaled": [(y - 2023) / math.sqrt(2) for y in YEARS],
    }
    print("clock        small bend   large bend     kappa   steps")
    for name, clock in clocks.items():
        low, high = bends(clock)
        steps = search(clock, 2 / (low + high))
        print(f"{name:<10}{low:13.3g}{high:13.4g}{high / low:10.3g}   {steps}")


if __name__ == "__main__":
    main()
```

It prints:

```text
clock        small bend   large bend     kappa   steps
the year       4.89e-07    4.093e+06  8.37e+12   over 100,000
1 to 5            0.169        11.83        70   254
-2 to 2               1            2         2   7
scaled                1            1         1   1
```

The first clock gives up after 100,000 steps, and it would need a few hundred million times more. In all four cases it is the same line.

**Your turn.** Let f = ½(xy − 1)² start at (3, 0.3) with several step sizes. Print where the search ends, the bend x² + y² there, and the limit 2/k.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def settle(k, x=3.0, y=0.3, most=50_000):
    """Gradient descent on (xy - 1)^2 / 2 until it rests."""
    for step in range(1, most + 1):
        r = x * y - 1
        if abs(r) < 1e-9:
            return x, y, step - 1
        if abs(x) + abs(y) > 1e6:
            return None
        x, y = x - k * r * y, y - k * r * x
    return None


print("   k   limit 2/k     x      y    bend   steps")
for k in (0.05, 0.1, 0.2, 0.25, 0.3, 0.4, 0.5):
    end = settle(k)
    if end is None:
        print(f"{k:5}{2 / k:9.2f}    runs away")
        continue
    x, y, n = end
    print(f"{k:5}{2 / k:9.2f}{x:9.3f}{y:7.3f}{x * x + y * y:7.2f}{n:7}")
```

It adds:

```text
   k   limit 2/k     x      y    bend   steps
 0.05    40.00    3.003  0.333   9.13     31
  0.1    20.00    3.003  0.333   9.13      8
  0.2    10.00    3.002  0.333   9.12     96
 0.25     8.00    2.550  0.392   6.66     64
  0.3     6.67    1.677  0.596   3.17     16
  0.4     5.00    0.499  2.005   4.27     77
  0.5     4.00    runs away
```

With small steps it always ends at the same place, with the bend 9.13. As soon as the limit 2/k comes below that, the search ends somewhere else, and each time the bend is *below* the limit. With k = 0.4 it has even crossed to the side where y is the larger number. And with k = 0.5 the swings are too strong from the beginning, and the search runs away after all. The rescue has limits, too.

</details>
