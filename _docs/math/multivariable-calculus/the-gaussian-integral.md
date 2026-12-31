---
title: "The Gaussian Integral"
description: "The area under the curve e^(−x²) has resisted you for three stages. No antiderivative, only strips and a decimal, 1.7725. Now it falls out of a hill of clay that is cut in two ways, and it is √π. This one number fixes the constant in front of every bell curve, and with it you can say how often you miss a connecting train, which of two sources of error is worth fixing, when the salt from an accident reaches the water intake, and why most people earn less than the average. The paper is by James Clerk Maxwell. On one page and a half he finds how fast the particles of a gas fly, from one idea about directions, and seven years later he doubts one of his own sentences."
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/multivariable-calculus/changing-variables/
  - /math/multivariable-calculus/double-and-triple-integrals/
  - /math/integral-calculus/functions-defined-by-integrals/
next:
  - /math/multivariable-calculus/mixed-practice/
---

## The problem

For a model landscape somebody builds a hill out of clay. It is 1 metre high. At the distance r from the middle, in metres, its height is

$$h = e^{-r^2}$$

**How much clay is needed?** With the last lesson this takes one line. A ring at the distance r with the width dr has the area 2πr dr, so

$$\int_0^\infty e^{-r^2}\cdot 2\pi r\,dr = \pi\,\Big[-e^{-r^2}\Big]_0^\infty = \pi$$

About 3.14 cubic metres.

Then the hill is cut through the middle, so that visitors can look inside, and a sheet of glass is put in front of the cut. **How large is the cut?** That looks like the easier question. It has one letter instead of two:

$$A = \int_{-\infty}^\infty e^{-x^2}\,dx$$

But here every method of Stage 10 fails. The function $$e^{-x^2}$$ has no antiderivative that you could write down (lesson 10.14). You can add up narrow strips, and you get 1.7725 square metres. Lesson 10.14 told you that this is √π, and you took it on credit. But why? There is no circle anywhere in this curve.

*The volume was easy and the area is hard. So let the volume tell you the area.*

## Building the idea

### Step 1: One hill, cut in two ways

Put the x axis along the cut and the y axis across it. A point has the distance r with r² = x² + y². So the height of the hill is

$$e^{-(x^2 + y^2)} = e^{-x^2}\cdot e^{-y^2}$$

This is the only thing you need. *The hill is round, and at the same time it is a product.*

**Cut it into rings.** That was the first calculation. The volume is π.

**Cut it into slices,** all parallel to the glass. Take the slice at the distance y from the middle. Along this slice y does not change. So $$e^{-y^2}$$ is a fixed number, and the edge of the slice is this number times $$e^{-x^2}$$. Every slice has the same shape as the cut through the middle. It is only lower. Its area is $$e^{-y^2}\cdot A$$. Now add all slices:

$$\int_{-\infty}^\infty e^{-y^2}\cdot A\;dy = A\int_{-\infty}^\infty e^{-y^2}\,dy = A\cdot A$$

It is the same clay both times. So

$$A^2 = \pi, \qquad \int_{-\infty}^\infty e^{-x^2}\,dx = \sqrt\pi$$

And √π = 1.7725. ✓ This is the **Gaussian integral**.

{% include figure.html name="gi-heap" caption="The same hill in slices and in rings. All slices have the same shape and add up to A². The rings add up to π." %}

**Why was the plane easier than the line?** Because of the factor r. The function $$e^{-x^2}$$ alone has no antiderivative that you could write down. For $$x\,e^{-x^2}$$ there is one, $$-\tfrac12e^{-x^2}$$, since the x is just what the chain rule asks for. On the line this x is missing. In the plane the rings bring it along: a ring farther out is longer. *The circle has nothing to do with the line. It comes in through the round hill, and it leaves its π behind.*

{% include viz.html type="function-plot" family="heap" %}

*Try it:* let the slices run from one side to the other, and look at the volume so far. Then do the same with the rings, from the middle outwards. Which slice is the largest one? And which ring? (The slice is the middle one. The ring is not: it lies near r = 0.71. Farther in the rings are high but short. You will meet this again in the paper.)

### Step 2: One constant for all bells

A curve of this form is called a **bell curve**. In practice bells have different widths, and they do not stand at 0. The usual way to write them is

$$e^{-\tfrac{(x-\mu)^2}{2\sigma^2}}$$

with two letters, μ (mu) for the middle and σ (sigma) for the width. What is the area?

- *The middle.* If you push the curve to the right by μ, its area stays the same.
- *The width.* Put x − μ = σ√2 · u. The exponent becomes −u², and dx = σ√2 du. So the area is σ√2 · √π.

$$\int_{-\infty}^\infty e^{-\tfrac{(x-\mu)^2}{2\sigma^2}}\,dx = \sigma\sqrt{2\pi} = 2.5066\,\sigma$$

If the curve is to say how a quantity is spread, its whole area must be 1. (All shares together are 100 per cent.) So divide:

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\;e^{-\tfrac{(x-\mu)^2}{2\sigma^2}}$$

For σ = 1 the number in front is 1/√(2π) = 0.3989. You have used it since lesson 10.5. Its reciprocal √(2π) = 2.5066 stands in Stirling's formula, and lesson 11.8 reached it on a long detour, through coin tosses. Here it takes two lines.

{% include figure.html name="gi-bells" caption="Three bells with the area 1. Half the width means twice the height. The dots mark the places μ − σ and μ + σ, where each curve changes its bend." %}

The height of such a curve is *not* a share. It is a share per unit. For σ = 0.1 the top is at 3.99. Only areas are shares.

### Step 3: What the two letters tell you

**μ is the mean,** because the curve is symmetric about it.

**σ is the usual distance from the mean.** More exactly, it is the root of the mean squared distance. Statisticians call it the standard deviation. To see this, measure in units of σ. The letter is then z = (x − μ)/σ, and the mean of z² is

$$\begin{aligned} &\frac{1}{\sqrt{2\pi}}\int_{-\infty}^\infty z\cdot z\,e^{-z^2/2}\,dz \\[4pt] &\quad = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^\infty e^{-z^2/2}\,dz = 1 \end{aligned}$$

(By parts, lesson 10.6: the factor $$z\,e^{-z^2/2}$$ has the antiderivative $$-e^{-z^2/2}$$, and the edge gives 0.) So the mean of (x − μ)² is σ².

**You can see σ in the picture.** The second derivative of $$e^{-z^2/2}$$ is $$(z^2 - 1)\,e^{-z^2/2}$$. It is 0 at z = ±1. So the curve changes its bend one σ away from the middle. Up to there it is a hilltop, and from there on it is a slope that runs out.

### Step 4: One table for all shares

How large is the share between two places? There is no formula, but one table serves for all bells. Replace x by z = (x − μ)/σ, *how many σ is it away from the middle?* Then every bell becomes the same one.

| z | share to the left | z | share to the left |
| --- | --- | --- | --- |
| 0 | 0.5000 | 1.64 | 0.9495 |
| 0.5 | 0.6915 | 2 | 0.9772 |
| 1 | 0.8413 | 2.05 | 0.9798 |
| 1.28 | 0.8997 | 2.5 | 0.9938 |
| 1.5 | 0.9332 | 3 | 0.9987 |

For a negative z use the symmetry: the share left of −1 is the share right of 1, so 1 − 0.8413 = 0.1587. Between −1 and 1 lie 0.8413 − 0.1587 = 68 per cent. In the same way you find:

- within one σ of the mean: 68 per cent
- within two σ: 95 per cent
- within three σ: 99.7 per cent

These three numbers are worth knowing by heart. They turn every "mean 40, σ 5" into a picture at once.

### Step 5: Two bells add up, and their squares add

A result often has two independent causes. A train is late by some minutes, and the walk to the next platform takes a little more or less than usual. Both follow bells, one with $$\sigma_1$$ and one with $$\sigma_2$$. How is the *sum* spread?

Think of the round hill once more. This time it shows how often each pair (x, y) occurs, first with both σ equal to 1. *Independent* means that one cause tells you nothing about the other. If x lies in some place on 10 per cent of the days, and y in some place on 20 per cent, then both happen on 10 per cent of the 20 per cent, which is 2 per cent. The shares multiply, and $$e^{-x^2/2}\cdot e^{-y^2/2}$$ is the round hill again. All pairs with the same sum x + y = s lie on a slanted line. Its distance from the middle is s/√2.

*Now turn your head.* The hill is round, so it looks the same from every side. Along the diagonal it has the same bell as along the x axis. The number s/√2 is just the place along the diagonal. So s/√2 is spread like a bell with σ = 1, and s like a bell with σ = √2.

With different widths the direction changes, but not the argument (see below). The result is

$$\sigma^2 = \sigma_1^2 + \sigma_2^2$$

It is not the σ that add up but their squares, as with the two short sides of a right triangle. With 3 and 4 minutes you get 5 minutes and not 7. The reason is that the two causes often work against each other. *And for a difference it is the same sum. A minus sign turns a bell around, and it looks the same.*

One consequence is worth money. With $$\sigma_1$$ = 3 and $$\sigma_2$$ = 1, the total is 3.16. If you remove the small cause completely, 3 are left. *Work on the largest σ first.*

## Where the formula comes from

**The edge at infinity.** Step 1 cut an endless hill in two ways. Is that allowed? To be safe, stay finite. Let $$A_R$$ be the area from −R to R. Its square is the volume over the square with the side 2R. This square lies between two discs, one with the radius R inside it and one with the radius R√2 around it. The hill is positive everywhere, so

$$\pi\big(1 - e^{-R^2}\big) \;<\; A_R^2 \;<\; \pi\big(1 - e^{-2R^2}\big)$$

Both ends go to π. So $$A_R$$ goes to √π. ✓ And you learn how fast: for R = 3 the root of the left end is 1.77234 and the root of the right end is 1.77245. *Three units are nearly the whole line.*

{% include figure.html name="gi-squeeze" caption="The square lies between two discs. Over the discs the volume is known exactly." %}

**With a letter in the exponent.** For a > 0 put u = √a · x:

$$\int_{-\infty}^\infty e^{-ax^2}\,dx = \sqrt{\frac{\pi}{a}}$$

This form is easy to test: a larger a makes a narrower bell, and the area gets smaller. ✓ Step 2 is the case a = 1/(2σ²).

**The mean square, a second way.** The formula holds for every a. So both sides have the same derivative with respect to a. On the left differentiate inside the integral (lesson 10.14): each value is multiplied by −x². On the right √π · $$a^{-1/2}$$ gives −½√π · $$a^{-3/2}$$. So

$$\int_{-\infty}^\infty x^2e^{-ax^2}\,dx = \frac{\sqrt\pi}{2\,a^{3/2}}$$

*One formula with a letter in it is a whole family, and its derivatives are free.*

**The sum of two bells.** Measure each cause in its own σ: $$x = \sigma_1u$$ and $$y = \sigma_2v$$. The pairs (u, v) are spread like the round hill $$e^{-(u^2 + v^2)/2}$$. The sum is

$$s = \sigma_1u + \sigma_2v = \begin{pmatrix} \sigma_1 \\ \sigma_2 \end{pmatrix}\cdot\begin{pmatrix} u \\ v \end{pmatrix}$$

This is the length of the arrow $$(\sigma_1, \sigma_2)$$ times the shadow of (u, v) on its direction (lesson 12.2). The hill is round, so the shadow on *any* direction is spread like a bell with σ = 1. The length is $$\sqrt{\sigma_1^2 + \sigma_2^2}$$. This is the σ of the sum. ✓

What was used? That the two causes are independent, so that the chances of a pair multiply. If the walk takes longer *because* the train is late and the platform is full, the hill is not a product, and the rule fails.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** You need one picture: a round hill that is also a product. Rings give π, slices give A². From A = √π you get every constant by changing the unit. Then test: the bell with the height 1 has the area 2.5 σ, the same as a triangle with the height 1 and a base of 5σ. Draw both and look.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Will you catch the connecting train?

**Asked.** Your train arrives 1 minute late on average. The single days scatter around that like a bell with σ = 3 minutes. The walk to the other platform takes 3 minutes. The next train leaves 8 minutes after the *planned* arrival, always on time.

- How often do you miss it?
- How much later would it have to leave, so that only 2 per cent miss it?
- The walk does not take exactly 3 minutes. It scatters with σ = 1.5 minutes. What changes?

**Plan.** Find the lateness that just works. Count how many σ it is above the mean. Then the table gives the share.

**Work.** You miss the train if you are more than 8 − 3 = 5 minutes late. In units of σ:

$$z = \frac{5 - 1}{3} = 1.33$$

The table has 0.8997 for 1.28 and 0.9332 for 1.5. The value for 1.33 lies between them, near 0.91. (Exactly 0.9088 to the left, so 0.0912 to the right.) *You miss it on 9 days out of 100.*

For 2 per cent on the right you need 98 per cent on the left. The table says z = 2.05. That is a lateness of 1 + 2.05 · 3 = 7.2 minutes. With the walk it is 10.2 minutes. So the train would have to leave 2.2 minutes later.

Now the walk. The sum of lateness and walk has the mean 1 + 3 = 4 minutes. If the two are independent, the squares add:

$$\sigma = \sqrt{3^2 + 1.5^2} = \sqrt{11.25} = 3.35$$

You miss the train if the sum is above 8, so z = (8 − 4)/3.35 = 1.19. In the table this lies between 0.8413 and 0.8997, about two thirds of the way, near 0.88. That leaves 12 per cent on the right. (Exactly 11.7.)

{% include figure.html name="gi-train" caption="How late the train is. The dark part to the right of 5 minutes holds the days on which you miss the connection." %}

**Close.** The scatter of the walk is half as large as that of the train. But it moves the result only from 9 to 12 per cent, because the squares count. And a warning: *how good is the bell here?* It says that a train more than 13 minutes late, four σ above the mean, comes about 3 times in 100,000 days. Everybody who travels knows better. Delays have a long tail to the right, and no train arrives half an hour early. The bell describes the usual days well and the bad days badly. Use it for the 9 per cent, but not for one in a thousand.

### Example 2: Your move. Five areas

Bring each one to the form that you know. Say first, roughly, what must come out.

- (a) $$\displaystyle\int_{-\infty}^\infty e^{-3x^2}\,dx$$
- (b) $$\displaystyle\int_0^\infty e^{-x^2/50}\,dx$$
- (c) $$\displaystyle\int_{-\infty}^\infty e^{-x^2 + 4x}\,dx$$
- (d) $$\displaystyle\int_0^\infty\frac{e^{-x}}{\sqrt x}\,dx$$
- (e) $$\displaystyle\iint e^{-(x^2 + xy + y^2)}\,dA$$ over the whole plane

<details class="check" markdown="1">
<summary>Part (a): a narrower bell</summary>

a = 3, so √(π/3) = 1.02. It must be smaller than 1.77. ✓

</details>

<details class="check" markdown="1">
<summary>Part (b): half of a wide one</summary>

a = 1/50, so the whole line gives √(50π) = 12.53. Half of it is 6.27. Compare: 50 = 2σ² means σ = 5, and 5 · 2.5066 = 12.53. ✓

</details>

<details class="check" markdown="1">
<summary>Part (c): complete the square</summary>

Bring the exponent into the form −(x − something)² + rest (lesson 1.8):

$$-x^2 + 4x = -(x - 2)^2 + 4$$

So the function is $$e^4$$ times a bell that stands at 2. The shift changes nothing: $$e^4\sqrt\pi$$ = 54.60 · 1.7725 = 96.8.

Compare: at x = 2 the function is 54.6 high, and the curve is about 2 wide. ✓

</details>

<details class="check" markdown="1">
<summary>Part (d): the root hides a square</summary>

Put x = u², dx = 2u du. The root cancels:

$$\int_0^\infty\frac{e^{-u^2}}{u}\,2u\,du = 2\int_0^\infty e^{-u^2}\,du = \sqrt\pi$$

In the language of lesson 10.14 this is (−½)!. And since n! = n · (n − 1)!, you get ½! = ½ · √π = 0.886. *That is why the circle turned up in ½!.*

</details>

<details class="check" markdown="1">
<summary>Part (e): one letter after the other</summary>

Hold y still and complete the square in x:

$$x^2 + xy + y^2 = \big(x + \tfrac y2\big)^2 + \tfrac34y^2$$

The inner integral is √π, for every y, since y only shifts the bell. What remains is ∫ of $$e^{-\frac34y^2}$$, so √(4π/3). Together

$$\sqrt\pi\cdot\sqrt{\frac{4\pi}{3}} = \frac{2\pi}{\sqrt3} = 3.63$$

A little more than π. ✓ The hill has been pressed together in one direction and pulled apart in the other. Problem 12 finds the general rule.

</details>

### Example 3: Off the usual path. The trick on a short piece

**Asked.** How large is $$I = \int_0^1 e^{-x^2}\,dx$$? Somebody remembers the trick.

**The wrong turn.** "Square it and go over to polar coordinates. x and y go from 0 to 1, so r goes from 0 to 1, and θ over a quarter turn:"

$$\begin{aligned} I^2 &= \frac\pi2\int_0^1 e^{-r^2}\,r\,dr \\[4pt] &= \frac\pi4\big(1 - e^{-1}\big) = 0.4965 \end{aligned}$$

"So I = 0.7046."

**What went wrong.** I² is the volume over the pairs with x between 0 and 1 *and* y between 0 and 1. That is a square. The limits 0 ≤ r ≤ 1 describe a quarter disc. The corner of the square is missing. On the whole plane the same step was right, because "all x and all y" is also "all r and all θ".

**How to notice.** Draw the region before you change the letters. Or test with strips: with $$e^{-x^2}$$ = 1, 0.7788 and 0.3679 at 0, ½ and 1, Simpson's rule (lesson 10.9) gives (1 + 3.1152 + 0.3679)/6 = 0.7472. That is far from 0.7046.

{% include figure.html name="gi-quarter" caption="The square, the quarter disc inside it, and the quarter disc with the same area as the square." %}

**The right way.** There is no exact form for I. The number 0.7468 comes from a table or from strips. But the wrong turn can be made useful. The hill is highest in the middle. Among all regions with the same area, in this quarter of the plane, the quarter disc around the middle holds the most clay. The square has the area 1, and the quarter disc with this area has the radius 2/√π = 1.128, so r² goes up to 4/π:

$$\begin{aligned} I^2 &< \frac\pi4\big(1 - e^{-4/\pi}\big) = 0.5655\dots \\[4pt] I &< 0.7521 \end{aligned}$$

**Close.** So 0.7046 < I < 0.7521, without a table, and the upper bound is only 0.7 per cent too high. *A trick belongs to a region. Before you use it, ask what the region was.*

## What people get wrong

**Squaring over the wrong region.** The square of an integral belongs to a square, not to a disc. Only for the whole line do both cover the same plane. *How to notice:* draw all pairs (x, y).

**Using one letter twice.** The square of ∫ f(x) dx is not ∫ f(x)² dx. It is a double integral with two *different* letters. *How to notice:* test with f = 1 from 0 to 3. The square is 9, the other one 3.

**Mixing up a and σ.** In $$e^{-ax^2}$$ a large a makes the bell narrow, and with σ it is the other way round. *How to notice:* put a = 1/(2σ²) and look whether the 2 is still there.

**Reading a height as a share.** The curve may be 3.99 high. *How to notice:* a height has the unit "per minute" or "per gram", and a share has none.

**Adding the σ, or subtracting them for a difference.** *How to notice:* the result must be larger than each σ alone and smaller than their sum. With 3 and 4 it lies between 4 and 7. Two independent errors cannot make a difference *more* exact than each of them.

**Forgetting one of two tails.** "More than two σ away" means both sides, 4.6 per cent. "More than two σ above" means one side, 2.3 per cent. *How to notice:* say the sentence with "above" and "below".

**Trusting the bell far out.** *How to notice:* if it says "once in 100,000 years" and it happened last spring, the curve is wrong and not the spring.

**Adding squares for causes that hang together.** *How to notice:* ask whether you would change your guess about one of them if you knew the other.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. The table of Step 4 gives all shares.

### Warm-up

**1.** Find the areas. Two of them need no bell at all.

- (a) $$\displaystyle\int_{-\infty}^\infty e^{-5x^2}\,dx$$
- (b) $$\displaystyle\int_0^\infty e^{-x^2/9}\,dx$$
- (c) $$\displaystyle\int_{-\infty}^\infty e^{-(x-7)^2}\,dx$$
- (d) $$\displaystyle\int_{-\infty}^\infty x\,e^{-x^2}\,dx$$
- (e) $$\displaystyle\int_0^\infty x\,e^{-x^2}\,dx$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) √(π/5) = 0.793.

(b) a = 1/9 gives √(9π) = 5.317 for the whole line, half of it is 2.66.

(c) The shift does not matter: √π = 1.77.

(d) The function has the sign of x, and the two halves cancel: 0.

(e) Here the x is what the chain rule needs: $$\big[-\tfrac12e^{-x^2}\big]_0^\infty = \tfrac12$$.

**Check.** In (a) the bell is √5 = 2.24 times narrower than $$e^{-x^2}$$, and 1.772/2.236 = 0.793. ✓

**Answer:** (a) 0.793. (b) 2.66. (c) 1.77. (d) 0. (e) ½.

</details>

**2.** Constants of a bell.

- (a) Write down the curve with the mean 20, σ = 4 and the area 1. How high is it at 20 and at 28?
- (b) A bell with the area 1 has a top of the height 2. What is σ?
- (c) What is the area under $$12\,e^{-x^2/18}$$?
- (d) How wide is a bell at half of its height? (This width is easy to read off from a drawing.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f(x) = 0.0997\,e^{-(x-20)^2/32}$$, since 0.3989/4 = 0.0997. At 28, two σ away, multiply by $$e^{-2}$$ = 0.1353: 0.0135.

(b) 0.3989/σ = 2, so σ = 0.199.

(c) 18 = 2σ² means σ = 3. The area is 12 · 3 · 2.5066 = 90.2.

(d) $$e^{-z^2/2} = \tfrac12$$ gives z² = 2 ln 2 and z = 1.177. From side to side that is 2.355 σ.

**Check.** (d) A rectangle with this width and the full height has the area 2.355 σ, near the true 2.507 σ. ✓

**Answer:** (a) 0.0997 and 0.0135. (b) 0.199. (c) 90.2. (d) 2.355 σ.

</details>

**3.** Read the table.

- (a) What share lies below z = 1.5? Between −1 and 2? Below −0.5?
- (b) What share is more than 2.5 σ away from the mean?
- (c) Above which z lie the highest 5 per cent? Between which two values lie the middle 80 per cent?
- (d) The time for a run is spread like a bell with the mean 52 minutes and σ = 6. How many of 400 runners need less than 43 minutes?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 93.3 per cent. Then 0.9772 − 0.1587 = 81.9 per cent. Then 1 − 0.6915 = 30.9 per cent.

(b) On each side 1 − 0.9938 = 0.0062, together 1.24 per cent.

(c) z = 1.64. For the middle 80 per cent leave 10 per cent on each side: from −1.28 to 1.28.

(d) z = (43 − 52)/6 = −1.5. The share is 1 − 0.9332 = 0.0668, so about 27 runners.

**Check.** (a) Between −1 and 2 must be more than between −1 and 1, 68 per cent, and less than between −2 and 2, 95 per cent. ✓

**Answer:** (a) 93.3, 81.9 and 30.9 per cent. (b) 1.24 per cent. (c) 1.64, and ±1.28. (d) About 27.

</details>

**4.** True or false?

- (a) A curve with the area 1 can be higher than 1.
- (b) $$\int_{-\infty}^\infty e^{-x^2}dx$$ is the square of $$\int_0^\infty e^{-x^2}dx$$.
- (c) Two independent errors with σ = 3 and σ = 4 have a sum with σ = 7.
- (d) Their difference has σ = 5.
- (e) If σ is doubled, the bell with the area 1 becomes half as high.
- (f) Every quantity that has a mean and a σ follows a bell.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True, if it is narrow enough.

(b) False. It is twice that integral. √π is not (½√π)² = 0.785.

(c) False. √(9 + 16) = 5.

(d) True. Squares add for a difference as well.

(e) True. The area must stay 1.

(f) False. A coin with the values 0 and 1 has a mean of ½ and σ = ½, and it only ever takes two values. Every list of numbers has a mean and a σ.

**Check.** (d) If both errors were always equal, the difference would be 0. But then they would not be independent.

**Answer:** (a) True. (b) False. (c) False. (d) True. (e) True. (f) False.

</details>

**5.** Complete the square.

- (a) $$\displaystyle\int_{-\infty}^\infty e^{-x^2 + 2x}\,dx$$
- (b) $$\displaystyle\int_{-\infty}^\infty e^{-2x^2 - 8x}\,dx$$
- (c) Multiply the two bells $$e^{-(x-1)^2}$$ and $$e^{-(x-3)^2}$$. Show that the product is again a bell. Where does it stand, how wide is it, and how large is its area?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) −x² + 2x = −(x − 1)² + 1, so e√π = 4.82.

(b) −2x² − 8x = −2(x + 2)² + 8. The area is $$e^8\sqrt{\pi/2}$$ = 2981 · 1.2533 = 3736.

(c) Add the exponents: (x − 1)² + (x − 3)² = 2x² − 8x + 10 = 2(x − 2)² + 2. So the product is $$e^{-2}\,e^{-2(x-2)^2}$$. It stands at 2, in the middle of the two. It is narrower by the factor √2. The area is $$e^{-2}\sqrt{\pi/2}$$ = 0.170.

**Check.** (c) at x = 2 both bells have the height $$e^{-1}$$, and the product is $$e^{-2}$$. ✓

**Answer:** (a) 4.82. (b) 3736. (c) At 2, narrower by √2, area 0.170.

</details>

### In the wild

**6.** An app blurs photos. Each pixel is replaced by a mean of its neighbours, and a neighbour at the distance (x, y) gets the weight $$c\,e^{-(x^2 + y^2)/(2\sigma^2)}$$.

- (a) The weights must add up to 1, or the picture gets brighter or darker. Which c is right for σ = 3 pixels? A programmer has copied 0.3989/σ from a book. What happens to the picture?
- (b) The neighbourhood has 41 by 41 pixels. How many multiplications is that for each pixel? The weight is a product. How can you get the same result with 82?
- (c) The app blurs with σ = 3 and then once more with σ = 4. What single blur does the same?
- (d) Would the trick of (b) also work with weights that fall off with the distance itself, like $$e^{-r/\sigma}$$?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A round hill that is a product, over a plane of pixels.

(a) The volume of the hill is the product of two areas: σ√(2π) · σ√(2π) = 2πσ². So c = 1/(2π · 9) = 0.0177. The programmer uses 0.133, which is 7.5 times too much. The picture turns white. *Each direction needs its own factor 0.3989/σ.*

(b) 41² = 1,681. But first blur every row by itself, with 41 weights. Then blur the columns of the result, again with 41 weights. This is ∬ as an integral inside an integral. 82 in place of 1,681 is 20 times faster.

(c) The squares add: σ = 5. (Each blur moves light around like a random step.)

(d) No. $$e^{-\sqrt{x^2 + y^2}/\sigma}$$ is round, but it is not a product of a function of x and a function of y. Test it with σ = 1 at the point (3, 4). The height at 0 is 1, so the two factors would have to be the heights at (3, 0) and (0, 4), and $$e^{-3}\cdot e^{-4} = e^{-7}$$. But the point has the distance 5, and the height is $$e^{-5}$$. The bell is the only one that can do both, and the paper below shows why.

**Check.** (a) the ratio 0.133/0.0177 is σ√(2π) = 7.52. ✓

**Answer:** (a) 0.0177, with 0.133 the picture is 7.5 times too bright. (b) Rows first, then columns. (c) σ = 5. (d) No.

</details>

**7.** After a snowstorm a helicopter drops bales of hay for a herd. The bales land beside the target, to the east or west like a bell with σ = 4 m, and to the north or south like another one with σ = 4 m, independent of it.

- (a) Show that the share $$e^{-R^2/(2\sigma^2)}$$ falls farther away than R.
- (b) A round fence has a radius of 6 m. What share lands inside?
- (c) Within which distance does half of the hay land? How large must the fence be for 95 per cent?
- (d) A volunteer says: "6 metres are 1.5 σ. So 87 per cent land inside." What is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A round hill over the plane, and a disc. So rings.

(a) The density is $$\tfrac{1}{2\pi\sigma^2}\,e^{-r^2/(2\sigma^2)}$$. Outside R:

$$\frac{2\pi}{2\pi\sigma^2}\int_R^\infty e^{-r^2/(2\sigma^2)}\,r\,dr = e^{-R^2/(2\sigma^2)}$$

(b) 36/32 = 1.125, and 1 − $$e^{-1.125}$$ = 0.675. Two thirds.

(c) R² = 2σ² ln 2 gives R = 4 · 1.177 = 4.7 m. For 95 per cent: R² = 2σ² ln 20, R = 4 · 2.448 = 9.8 m.

(d) 87 per cent have an *east-west* error below 6 m, between z = −1.5 and 1.5. The north-south error must be small as well. *Two chances to miss are more than one.* Even both conditions together, 0.866² = 75 per cent, describe a square and not the round fence.

**Check.** The disc lies inside the square with the side 12 m: 67.5 < 75. ✓

**Answer:** (b) 67.5 per cent. (c) 4.7 m and 9.8 m. (d) That is only one of two directions.

</details>

**8.** A lorry tips over, and 40 kg of salt fall into a canal. The water stands still, and the canal has a cross-section of 20 m². Mixing spreads the salt along the canal. After t seconds it lies like a bell with the middle at the place of the accident and σ² = 2Dt, where D = 0.05 m² per second.

- (a) Write down the concentration at the distance x.
- (b) A town takes its water 100 m away. When is it worst there, and how bad does it get?
- (c) What if the mixing is twice as strong?
- (d) Some salt is in the water anyway. The town allows an accident to add at most 5 grams per cubic metre. Is that kept?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A bell whose area stays the same (the salt does not vanish), while σ grows.

(a) The bell with the area 1, times 40 kg, divided by 20 m²:

$$c = \frac{40}{20}\cdot\frac{1}{\sigma\sqrt{2\pi}}\,e^{-x^2/(2\sigma^2)}$$

(b) At first nothing arrives. At the end everything is spread thin. In between is the worst time. Take the logarithm and differentiate with respect to σ: −1/σ + x²/σ³ = 0. So σ = x. *It is worst when σ has just reached you.* Then 2Dt = 100², so t = 100,000 seconds, nearly 28 hours. The exponent is −½:

$$c = \frac{2}{100\cdot 2.5066}\cdot 0.6065 = 0.00484$$

That is 4.8 grams per cubic metre.

(c) It comes twice as early. The worst value is the same, since D does not occur in it.

(d) Yes, but only just. The worst value falls like 1/x: at 97 m it reaches 5 grams. With 42 kg of salt it would be too much.

{% include figure.html name="gi-salt" caption="The concentration at the water intake over four days." %}

**Check.** At half the distance: twice the value, 9.7 g, after a quarter of the time. ✓ (Why σ² grows in proportion to the time, you will see in Stage 15.)

**Answer:** (b) After 28 hours, 4.8 g per m³. (c) Earlier, but not worse. (d) Yes, just.

</details>

**9.** A workshop builds drawers. Their widths have the mean 400.0 mm and σ = 0.8 mm. The openings have the mean 402.0 mm and σ = 0.6 mm. Drawers and openings are put together at random.

- (a) How often does a drawer jam?
- (b) There is money for one better machine. It would halve the σ of the drawers or the σ of the openings. Which one?
- (c) Instead one could make the openings 0.3 mm wider. How often would a drawer jam then? What is the price of that?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A difference of two bells: the gap. It jams if the gap is negative.

(a) The gap has the mean 2.0 and σ = √(0.64 + 0.36) = 1.0. So z = (0 − 2)/1 = −2, and that is 2.3 per cent.

(b) Drawers: √(0.16 + 0.36) = 0.721, z = −2.77. Openings: √(0.64 + 0.09) = 0.854, z = −2.34. The table has 0.9938 for 2.5. So better drawers give far less than 0.62 per cent, and better openings more than that. (Exactly 0.28 and 0.96 per cent.) *Take the larger σ.*

(c) z = −2.3, about 1.1 per cent. It costs nothing, but half of the drawers now have more than 2.3 mm of play.

**Check.** With both σ at 0 nothing would jam, since 402 > 400. ✓

**Answer:** (a) 2.3 per cent. (b) The machine for the drawers. (c) About 1.1 per cent, with more play.

</details>

**10.** Making bell numbers. At the bottom, a computer draws random numbers U that are spread evenly between 0 and 1. Everything else must be made from them. In lesson 6.3 there was a recipe: take two of them, the direction $$\theta = 2\pi U_2$$ and the distance $$r = \sqrt{-2\ln U_1}$$. Then x = r cos θ and y = r sin θ both follow the bell with σ = 1. Now you can prove it.

- (a) Over the plane lies the hill $$\tfrac{1}{2\pi}e^{-(x^2 + y^2)/2}$$. What share lies farther out than r? Why does the recipe follow?
- (b) Why are x and y independent of each other, although both come from the same r and the same θ?
- (c) Calculate x and y for U₁ = 0.1 and U₂ = 0.2. Make from them two numbers with the mean 40 and σ = 5.
- (d) A computer draws U₁ as a whole number from 0 to 2³² − 1, divided by 2³². What can go wrong? What is the largest r that can come out?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Rings again, and the root trick from the round lake in lesson 13.12.

(a) By Problem 7 the share is $$e^{-r^2/2}$$. Let U₁ play the part of this share and solve for r: $$r = \sqrt{-2\ln U_1}$$. Test it: this r is larger than 2 when U₁ is smaller than $$e^{-2}$$ = 0.135. Since U₁ is spread evenly between 0 and 1, that happens in 13.5 per cent of the draws, just the share that the hill has outside 2. The same holds for every other distance. And every direction is equally likely, since the hill is round.

(b) The recipe makes points that are spread like the hill. And the hill is a product, $$e^{-x^2/2}\cdot e^{-y^2/2}$$ with its constants. So the share of the pairs in a small cell is the share of x times the share of y. That *is* independence.

(c) r = √(−2 · (−2.3026)) = 2.146, and θ = 72°. So x = 2.146 · 0.3090 = 0.663 and y = 2.146 · 0.9511 = 2.041. With mean and σ: 40 + 5 · 0.663 = 43.3 and 50.2.

(d) If U₁ = 0, the logarithm does not exist, and the program stops once in 4 billion draws. (Use 1 − U₁.) The smallest other value is 2⁻³², and r = √(2 · 32 · ln 2) = 6.66. Farther out nothing ever comes. For most work that does not matter. For the study of very rare events it does.

**Check.** r² = x² + y²: 0.440 + 4.166 = 4.606, and 2 · 2.3026 = 4.605. ✓

**Answer:** (c) 0.663 and 2.041, then 43.3 and 50.2. (d) ln 0, and the largest r is 6.66.

</details>

### Stretch

**11.** One letter gives all means. Start with $$\int e^{-ax^2}dx = \sqrt{\pi/a}$$ over the whole line.

- (a) Differentiate twice with respect to a. Find the mean of z⁴ for a bell with σ = 1.
- (b) Show that the mean of $$e^{tz}$$ is $$e^{t^2/2}$$.
- (c) In a country the *logarithm* of the yearly income follows a bell with the mean ln 30,000 and σ = 0.6. What is the income in the middle, so that half earn less? What is the mean income?
- (d) What share of the people earns less than the mean?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each derivative multiplies the inside by −x². The right side: √π · $$a^{-1/2}$$, then −½√π · $$a^{-3/2}$$, then ¾√π · $$a^{-5/2}$$. So ∫ x⁴ $$e^{-ax^2}$$ dx = ¾√π · $$a^{-5/2}$$. With a = ½ this is ¾√π · 5.657 = 3√(2π). Divided by √(2π): the mean of z⁴ is 3.

(b) Complete the square: −z²/2 + tz = −(z − t)²/2 + t²/2. The first part is a shifted bell with the area 1 (with its constant). The factor $$e^{t^2/2}$$ is left.

(c) The logarithm grows, so the middle stays the middle: 30,000. The mean is that of 30,000 · $$e^{0.6z}$$, so 30,000 · $$e^{0.18}$$ = 35,900.

(d) ln(35,900/30,000) = 0.18 = 0.3 · σ. So z = 0.3, a little above one half: about 62 per cent. *With such a curve most people earn less than the average, and nobody has made a mistake.*

**Check.** (b) with a small t: the mean of 1 + tz + t²z²/2 is 1 + t²/2. ✓

**Answer:** (a) 3. (c) 30,000 and about 35,900. (d) About 62 per cent.

</details>

**12.** Bells over many letters. Let A be a symmetric matrix with n rows and positive eigenvalues $$\lambda_1, \dots, \lambda_n$$.

- (a) Show that $$\displaystyle\int e^{-\frac12\mathbf x^{\mathsf T}A\,\mathbf x}\,d\mathbf x = \frac{(2\pi)^{n/2}}{\sqrt{\det A}}$$ over the whole space.
- (b) Calculate it for A = (2, 1; 1, 3). Check Example 2(e) with it.
- (c) What happens if an eigenvalue is 0?
- (d) In lesson 13.10, Problem 12, ln det came out of nowhere when a bell is fitted to data. Where does it come from?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Use the eigenvectors as new axes (lesson 12.14): x = Qw with a turn Q. The size of det Q is 1, so the factor is 1. The exponent becomes −½(λ₁w₁² + ⋯ + λₙwₙ²). The function is now a product, and so is the integral: √(2π/λ₁) · ⋯ · √(2π/λₙ). The product of the eigenvalues is det A.

(b) det A = 5, so 2π/√5 = 2.81. In Example 2(e) the exponent is −½ of 2x² + 2xy + 2y², so A = (2, 1; 1, 2) with the determinant 3: 2π/√3. ✓

(c) The hill becomes an endless ridge in that direction. The volume is infinite.

(d) The density needs the constant $$\sqrt{\det A}/(2\pi)^{n/2}$$ in front, or its volume is not 1. The logarithm of it is ½ ln det A plus a fixed number. *A narrow hill must be high.*

**Check.** (a) for n = 1 and A = 1/σ²: √(2π) · σ. ✓

**Answer:** (b) 2.81. (c) Infinite. (d) From the constant that makes the volume 1.

</details>

**13.** The ball from the bell. Let $$V_n$$ be the volume of the ball with radius 1 in n dimensions. Lesson 13.12 went from n − 2 to n. Here is a way to all at once.

- (a) What is the integral of $$e^{-(x_1^2 + \cdots + x_n^2)}$$ over the whole space?
- (b) Do it again in layers. The layer between r and r + dr has the volume $$nV_nr^{n-1}dr$$. Conclude that $$V_n = \pi^{n/2}/(\tfrac n2)!$$. *Hint: lesson 10.14 has* $$s! = \int_0^\infty t^se^{-t}\,dt$$ *for every s above −1.*
- (c) Find V₅ and V₂₀.
- (d) Draw n = 100 bell numbers with σ = 1 and take them as one point. At which distance from 0 is it most likely? What is strange about that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A product of n equal integrals: $$\pi^{n/2}$$.

(b) With t = r²:

$$nV_n\int_0^\infty r^{n-1}e^{-r^2}dr = \frac n2V_n\int_0^\infty t^{\frac n2 - 1}e^{-t}\,dt$$

The integral is (n/2 − 1)!, and times n/2 it is (n/2)!. So $$V_n\,(\tfrac n2)! = \pi^{n/2}$$.

(c) (5/2)! = 2.5 · 1.5 · ½√π = 3.323, and $$\pi^{2.5}$$ = 17.493. So V₅ = 5.26. V₂₀ = π¹⁰/10! = 0.026.

(d) The share of a layer is in proportion to $$r^{n-1}e^{-r^2/2}$$. The logarithm (n − 1) ln r − r²/2 is largest at r² = n − 1. For n = 100 that is r = 9.95.

Strange: the hill is highest at 0, and yet nobody is there. The layers near 0 are far too small. *In many dimensions a bell is not a hill with a crowd on its top. It is a shell.* The paper of lesson 13.12 turned pictures into such a cloud, with n = 3,072. Whoever takes the point 0 of it as "the typical picture" takes one that practically never occurs.

**Check.** (b) for n = 2: π/1! = π, and for n = 3: $$\pi^{1.5}$$/(1.5 · ½√π) = 4π/3. ✓

**Answer:** (a) $$\pi^{n/2}$$. (c) 5.26 and 0.026. (d) At about 10.

</details>

## In a paper

James Clerk Maxwell, "Illustrations of the Dynamical Theory of Gases", *Philosophical Magazine*, 1860, quoted from his *Scientific Papers*. It was known that a gas presses against its vessel because its particles hit the walls. The calculations before this one let all particles fly equally fast. Maxwell saw that they cannot stay equally fast, since they hit each other all the time. So he asked for the first time: *how are the speeds spread?* His answer, Proposition IV, takes about one page.

**The question.** The motion of a particle has three parts, x, y and z, along three directions at right angles. Let f(x) dx be the share of the particles whose first part lies between x and x + dx. What is f?

**The first idea.**

> Now the existence of the velocity x does not in any way affect that of the velocities y or z, since these are all at right angles to each other and independent

So the shares multiply. In a small box of the space of all velocities lie N f(x) f(y) f(z) dx dy dz particles.

**The second idea.** A gas has no preferred direction:

> But the directions of the coordinates are perfectly arbitrary, and therefore this number must depend on the distance from the origin alone

So

$$f(x)\,f(y)\,f(z) = \phi(x^2 + y^2 + z^2)$$

You know this sentence. *The cloud is round, and at the same time it is a product.* Then he writes "Solving this functional equation, we find" and gives the bell. No step is shown.

**Work it.**

- (a) Fill the gap. Which functions f fulfil the equation? *Hint: take logarithms, and use x² as the letter.*
- (b) He writes the result as $$C\,e^{-x^2/\alpha^2}$$. What is C? Why did he choose the minus sign?
- (c) His formula (2) gives the number of particles whose *actual* speed, in any direction, lies between v and v + dv: $$N\,\tfrac{4}{\alpha^3\sqrt\pi}\,v^2e^{-v^2/\alpha^2}\,dv$$. Where does the v² come from? What does the formula say about particles that stand still?
- (d) Find the mean speed and the mean of v². He gives 2α/√π and 3α²/2.
- (e) For nitrogen at 20 °C one has α = 417 m/s. How fast is a particle on average? What share is faster than 1,000 m/s?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put y = z = 0: $$f(x)f(0)^2 = \phi(x^2)$$. So φ is known from f. Let g(s) be ln φ(s) minus its value at 0. Then the equation says

$$g(x^2 + y^2 + z^2) = g(x^2) + g(y^2) + g(z^2)$$

So g turns sums into sums. A function that does this and does not jump is a multiple of its letter, g(s) = As. (Doubling s doubles g, half of s halves it, and so on for all fractions.) So $$f(x) = C\,e^{Ax^2}$$. *A round hill that is a product must be a bell. There is no other one.*

(b) The area must be 1, and $$\int e^{-x^2/\alpha^2}dx = \alpha\sqrt\pi$$. So C = 1/(α√π). With a plus sign the area would be infinite. In his words: "we should find the whole number of particles infinite."

(c) All velocities of the size v lie on a sphere with the area 4πv². The density there is C³ times the bell. So 4πv² · $$\tfrac{1}{\alpha^3\pi^{3/2}}e^{-v^2/\alpha^2}$$, and that is his formula. At v = 0 the share is 0, although the *density* is highest there. There is just no room.

(d) Put v = αu. Both integrals are half-line integrals of $$e^{-u^2}$$ with a power of u:

$$\frac{4\alpha}{\sqrt\pi}\int_0^\infty u^3e^{-u^2}\,du = \frac{4\alpha}{\sqrt\pi}\cdot\frac12 = \frac{2\alpha}{\sqrt\pi}$$

For u⁴ use Problem 11: ⅜√π on the half line. So the mean of v² is 4α²/√π · ⅜√π = 3α²/2. ✓ "This is greater than the square of the mean velocity, as it ought to be": 1.5 against 4/π = 1.27.

(e) The mean is 2 · 417/1.7725 = 471 m/s, faster than sound. For the share above 1,000 m/s, by strips over formula (2): 0.9 per cent.

{% include figure.html name="gi-maxwell" caption="The speeds in nitrogen at 20 °C. The top is at 417 metres per second, the mean at 471." %}

</details>

**What came out.** In a gas of two kinds, he finds that after many hits both have the same mean energy. And from the friction of air he gets, for the first time, how far a particle flies between two hits: 1/447,000 of an inch. One result surprised himself. The friction does not depend on how thin the gas is:

> Such a consequence of a mathematical theory is very startling, and the only experiment I have met with on the subject does not seem to confirm it.

Later experiments, some of them his own, did confirm it. From the 1920s on the speeds were measured directly, with turning discs whose slits let only one speed pass. The formula held.

It also explains why the Earth has kept its nitrogen. To leave the Earth a particle needs 11,200 m/s. At the hot upper edge of the air, at 1,000 degrees above absolute zero, α is 771 m/s for nitrogen. The factor $$e^{-v^2/\alpha^2}$$ is $$e^{-211}$$. For hydrogen molecules, 14 times lighter, α is 2,870 m/s, and the factor is $$e^{-15.2}$$, one part in four million. *That is little, but it happens again and again, for billions of years.*

**Count along.** Later in the paper he uses numbers for air at 60 degrees Fahrenheit. He writes the mean speed as 2√(2k/π), takes √k = 930 feet per second, and finds "therefore" 1,505 feet per second. Do it: 2 · 930 · √(2/π) = 2 · 930 · 0.7979 = 1,484. The two numbers do not belong together. With today's values √k is 944, and then the mean speed is 1,507. So it seems to be the 930 that is wrong, and his 1,505 feet, 459 metres per second, is excellent. *An error of one per cent in an auxiliary number is hard to see. You only find it if you calculate it again.*

**Read closely.** Look at the first idea again. "Does not in any way affect", *since* the directions are at right angles. Is that a reason? Imagine a gas in which all particles have the same speed 1, in all directions. Everything is round. But if you know that x is 1, then y and z must be 0. The parts are at right angles, and they are *not* independent. So the right angle proves nothing. Independence is an assumption, and it is the one that makes the bell.

Maxwell saw this himself. In his great paper of 1867, "On the Dynamical Theory of Gases", he looks back at this page and says that it was founded on an assumption. He goes on:

> As this assumption may appear precarious, I shall now determine the form of the function in a different manner.

Then he gets the same bell from the hits between the particles. The result was right, and the reason had to be repaired. *To doubt one's own proof is not a weakness. It is part of the work.*

**Four things for a reader.** First, where a paper says "solving this equation, we find", stop and solve it. Second, look at the word "since". Third, a formula for the *size* of an arrow is not the formula for one of its parts. The factor v² is the difference. Fourth, if an author returns to an old result, read the later paper too.

## In code

Optional. Nothing later depends on it.

The program adds the same hill in slices and in rings. Then it draws velocities at random, with three bells for the three directions, and compares them with Maxwell's formulas (3) and (4).

```python
import math
import random


def slices(width=6.0, n=600):
    """The hill exp(-(x*x + y*y)), added slice by slice."""
    d = 2 * width / n
    marks = [-width + (i + 0.5) * d for i in range(n)]
    cut = sum(math.exp(-x * x) for x in marks) * d
    return cut, sum(math.exp(-y * y) * cut for y in marks) * d


def rings(width=6.0, n=600):
    """The same hill, added ring by ring."""
    d = width / n
    radii = [(i + 0.5) * d for i in range(n)]
    return sum(math.exp(-r * r) * 2 * math.pi * r for r in radii) * d


def two_bells(first, second):
    """Two bell numbers from two draws, each spread evenly (Problem 10)."""
    r, angle = math.sqrt(-2 * math.log(1 - first)), 2 * math.pi * second
    return r * math.cos(angle), r * math.sin(angle)


def bell(mean, sigma):
    return mean + sigma * two_bells(random.random(), random.random())[0]


def left(z):
    """The share of a bell to the left of z (as in the table)."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


if __name__ == "__main__":
    cut, volume = slices()
    root = math.sqrt(math.pi)
    print(f"the cut through the middle {cut:.6f}   root of pi {root:.6f}")
    print(f"volume in slices {volume:.6f}   in rings {rings():.6f}")
    print(f"missed trains {1 - left(4 / 3):.4f}, with the walk ", end="")
    print(f"{1 - left(4 / math.sqrt(11.25)):.4f}")

    random.seed(1860)
    a, n = 417, 100000
    part = a / math.sqrt(2)
    speeds = []
    for _ in range(n):
        speeds.append(math.hypot(bell(0, part), bell(0, part), bell(0, part)))
    mean = sum(speeds) / n
    square = sum(v * v for v in speeds) / n
    fast = sum(v > 1000 for v in speeds) / n
    print(f"mean speed {mean:.1f}      Maxwell (3): {2 * a / root:.1f}")
    print(f"mean square {square:.0f}   Maxwell (4): {1.5 * a * a:.0f}")
    print(f"faster than 1000 m/s: {100 * fast:.2f} per cent")
```

It prints:

```text
the cut through the middle 1.772454   root of pi 1.772454
volume in slices 3.141593   in rings 3.141619
missed trains 0.0912, with the walk 0.1165
mean speed 470.4      Maxwell (3): 470.5
mean square 260566   Maxwell (4): 260834
faster than 1000 m/s: 0.91 per cent
```

**Your turn.** Test Problem 9. Put 200,000 random drawers into random openings. How often does one jam, with the machines of today and with each of the two better ones?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
random.seed(9)
n = 200000
plans = (
    ("today", 0.8, 0.6),
    ("drawers better", 0.4, 0.6),
    ("openings better", 0.8, 0.3),
)
for name, drawer, opening in plans:
    jams = sum(bell(402, opening) < bell(400, drawer) for _ in range(n)) / n
    exact = left(-2 / math.hypot(drawer, opening))
    print(f"{name:16s} jams {100 * jams:.2f} %   table {100 * exact:.2f}")
```

```text
today            jams 2.29 %   table 2.28
drawers better   jams 0.26 %   table 0.28
openings better  jams 0.95 %   table 0.96
```

</details>
