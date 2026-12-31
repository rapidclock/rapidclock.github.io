---
title: "The Normal Distribution in One and Many Dimensions"
description: "In 1950 the American Air Force measured 4,063 men to build things that fit the average man. Then somebody counted how many of them were about average in ten measures at once. Nobody was. You learn to see that coming: one ruler that fits every bell curve, hills over a plane that are round, stretched or tilted, the matrix that describes them, and the slice that tells you what one number says about another. And you learn why, with many numbers at once, nobody lives near the middle. In the paper a machine that paints pictures begins with pure noise and walks back, one bell curve at a time."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/probability-and-statistics/several-random-variables/
  - /math/linear-algebra/symmetric-matrices-and-quadratic-forms/
next:
  - /math/probability-and-statistics/tail-bounds/
---

## The problem

In 1950 the American Air Force had 4,063 of its flying men measured, from the height to the neck. The numbers were meant for the people who design cockpits, seats and suits. The usual way was to take the average of each measure and to build for the *average man*.

A young researcher, Gilbert Daniels, had a doubt. He took ten measures and was generous: "about average" was everybody who lay within about 0.3 standard deviations of the mean. For each single measure that is the middle quarter of all men. Then he asked:

**How many of the 4,063 are about average in all ten?**

Guess before you read on. Many people say: a few hundred. After all, they are the *average* men, and there must be most of them.

He went through the measures one by one and each time kept only those who were still in. The numbers were 1,055, 302, 143, 73, 28, 12, 6, 3, 2, and 0. *There was no average man.* A suit cut for him in all ten measures would have fitted none of them.

Could we have known this without measuring anybody? We need the bell curve for one number, and then for ten numbers that hang together.

## Building the idea

### Step 1: One ruler for all bells

There are infinitely many bell curves, one for each μ and σ. But they differ only in where they stand and how wide they are. So measure each value on *its own ruler*: how many σ away from the average is it?

$$z = \frac{x-\mu}{\sigma}$$

This is called to **standardise**. The number z has no unit, its average is 0 and its standard deviation is 1. One table for this one bell is enough for all of them.

{% include figure.html name="nd-rulers" caption="One curve with two rulers under it. The upper one counts centimetres, the lower one counts standard deviations. The shaded part is what Daniels called about average." %}

The share of all values below z is written Φ(z). A few of them:

| z | Φ(z) | z | Φ(z) |
| --- | --- | --- | --- |
| 0 | 0.500 | 1.645 | 0.950 |
| 0.5 | 0.691 | 1.96 | 0.975 |
| 1 | 0.841 | 2.33 | 0.990 |
| 1.28 | 0.900 | 3.09 | 0.999 |

For a negative z use the mirror: Φ(−z) = 1 − Φ(z).

Now test it on the pilots. Their height had μ = 175.5 cm and σ = 6.2 cm. As "about average" Daniels took everything from 173.95 to 177.95 cm. In σ these are −0.250 and 0.395. A machine gives 0.4013 below the first and 0.6536 below the second. So the share is 0.2523, and of 4,063 men that is 1,025. *Counted were 1,055.* Two numbers, μ and σ, and the curve tells you to within 3 per cent what comes out.

It also works backwards. How high must a door be so that 95 per cent of these men pass without stooping? z = 1.645, so 175.5 + 1.645 · 6.2 = 185.7 cm.

In papers all this is written in short as

$$X \sim \mathcal N(\mu,\sigma^2)$$

"X is normally distributed with the mean μ and the variance σ²." *The second place holds the variance.* Most programs want σ there. Many errors have come from this small difference.

### Step 2: What keeps the bell

Stretch or move a normal number, and it stays normal: aX + b has the mean aμ + b and the standard deviation $$\lvert a\rvert\sigma$$. Add two independent normal numbers, and the sum is normal, with the squares of σ added. So every weighted sum of independent normal numbers is again a bell. You only have to work out its mean and its variance. *The shape takes care of itself.*

This is why so much is calculated with the bell. Most other curves change their shape with every step.

### Step 3: Hills over the plane

Take two independent numbers $$Z_1$$ and $$Z_2$$, both standard. Their map is a round hill, since $$e^{-z_1^2/2}\cdot e^{-z_2^2/2} = e^{-r^2/2}$$ depends only on the distance r from the middle.

Now make a pair that hangs together. Tall men have long arms, but not exactly. So let Y take *a part of the luck* from the same source as X, and the rest from a source of its own:

$$X = Z_1,\qquad Y = \rho\,Z_1 + \sqrt{1-\rho^2}\;Z_2$$

Check it: Var(Y) = ρ² + (1 − ρ²) = 1, and Cov(X, Y) = ρ. Any correlation you like. The round hill has become a *tilted* one. If you also stretch the axes and move the middle, you get every normal distribution in the plane there is.

{% include figure.html name="nd-hills" caption="The same points three times: round, then stretched along the axes, then tilted. The curves are lines of equal density. The tilt means that a large X makes a large Y likely." %}

All its parameters stand in a list and a table: the means in a vector **μ**, the variances and covariances in the symmetric matrix that you know from [lesson 14.5](/math/probability-and-statistics/variance-and-covariance/), the covariance matrix:

$$\Sigma = \begin{pmatrix} \sigma_X^2 & \rho\,\sigma_X\sigma_Y \\ \rho\,\sigma_X\sigma_Y & \sigma_Y^2 \end{pmatrix}$$

And the density, for two numbers or for n of them:

$$f(\mathbf x) = \frac{1}{(2\pi)^{n/2}\sqrt{\det\Sigma}}\;e^{-\frac12(\mathbf x-\boldsymbol\mu)^{\mathsf T}\Sigma^{-1}(\mathbf x-\boldsymbol\mu)}$$

It looks frightening, but it is the old bell with every letter replaced. In place of σ² stands Σ, in place of dividing by σ² stands $$\Sigma^{-1}$$, and in place of (x − μ)²/σ² stands the square of a distance:

$$d^2 = (\mathbf x-\boldsymbol\mu)^{\mathsf T}\,\Sigma^{-1}(\mathbf x-\boldsymbol\mu)$$

*It is the distance from the middle, measured in σ along the axes of the hill.* Split the way to the point into one piece along each axis, divide each piece by the σ of its axis, and add the squares, as Pythagoras does. All points with the same d lie on an ellipse. The eigenvectors of Σ are its axes, and the roots of the eigenvalues are the standard deviations along them. That is all of [lesson 12.14](/math/linear-algebra/symmetric-matrices-and-quadratic-forms/), put to work.

{% include viz.html type="function-plot" family="leaning" %}

*Try it:* leave x at 1.5 and move ρ from 0 to 0.9. The slice moves upwards and becomes narrower. Then make ρ negative.

### Step 4: What one number says about the other

You learn that X = x. What do you now know about Y? Cut the hill along the line at x. *Every slice of a bell is a bell*, and for standardised numbers you can read it off the recipe. If $$Z_1$$ = x is known, then only $$Z_2$$ is still open:

$$Y = \rho x + \sqrt{1-\rho^2}\;Z_2$$

So the mean is ρx, and the variance is 1 − ρ². In the original units:

$$\begin{aligned} E(Y\mid X=x) &= \mu_Y + \rho\,\frac{\sigma_Y}{\sigma_X}\,(x-\mu_X) \\[4pt] \mathrm{Var}(Y\mid X=x) &= (1-\rho^2)\,\sigma_Y^2 \end{aligned}$$

Two things are worth noticing. The news *moves* the guess and *narrows* it. How much it narrows it does not depend on x. And the guess goes only a part ρ of the way: somebody who is 2σ above the average in height is on the average only 2ρ times σ above it in arm length. With ρ = 0.8 that is 1.6σ. *Whoever is extreme in one thing is, on the average, less extreme in the other.*

If ρ = 0, the slice does not change at all. For numbers with a joint bell, "uncorrelated" really means "independent". In general you may not conclude that, as X and X² in lesson 14.5 have shown.

### Step 5: In many dimensions nobody is in the middle

At last the average man. If the ten measures were independent, we would multiply the ten shares that Daniels counted. Nine of them lie between 24 and 31 per cent, and one, with a rather wide range, at 42. From 4,063 men there would remain 0.01. So nobody.

But they are not independent. After six measures there would be 1.6 men left. In truth there were 12. Tall men have long arms and long legs, so whoever has passed one test has better chances in the next. *The dependence helps a little. It does not help enough.*

Something general is behind this. Take n independent standard numbers, one point in n dimensions. Its distance from the middle has the square $$z_1^2+\dots+z_n^2$$, and each term is 1 on the average. So the distance is about √n. For ten measures it is about 3, and hardly anybody is closer than 1.

{% include figure.html name="nd-far" caption="How far from the middle do the points lie? With one number most of them lie near it, with two at a distance of about 1, with ten at about 3. The place in the middle has the largest density, but there is no room there." %}

*The density is largest in the middle, and yet nobody is there.* Both are true, since chance is density times room, and in many dimensions nearly all the room is outside. To be unusual in at least some respect is the most usual thing in the world.

## Where the formula comes from

**The density with the matrix.** Every such hill comes from a round one: **x** = A**z** + **μ**, with independent standard numbers in **z**. By [lesson 13.12](/math/multivariable-calculus/changing-variables/) the density is divided by the factor with which A stretches areas:

$$\begin{aligned} f(\mathbf x) &= \frac{1}{(2\pi)^{n/2}\,\lvert\det A\rvert}\,e^{-\frac12\mathbf z^{\mathsf T}\mathbf z} \\[4pt] \text{with}\quad\mathbf z &= A^{-1}(\mathbf x-\boldsymbol\mu) \end{aligned}$$

Now $$\mathbf z^{\mathsf T}\mathbf z = (\mathbf x-\boldsymbol\mu)^{\mathsf T}(AA^{\mathsf T})^{-1}(\mathbf x-\boldsymbol\mu)$$. And $$AA^{\mathsf T}$$ is just the covariance matrix: the entry (i, j) of $$E\bigl(A\mathbf z\,\mathbf z^{\mathsf T}A^{\mathsf T}\bigr)$$ is the covariance of $$x_i$$ and $$x_j$$, and $$E(\mathbf z\mathbf z^{\mathsf T})$$ is the unit matrix. So Σ = $$AA^{\mathsf T}$$, det Σ = (det A)², and the formula stands there.

**Every weighted sum is a bell.** Each number in **x** = A**z** + **μ** is a mixture of the independent sources in **z**. So a weighted sum of them is one too, and by Step 2 it is a bell. With the weights in a vector **a**, the sum $$\mathbf a^{\mathsf T}\mathbf x$$ has the mean $$\mathbf a^{\mathsf T}\boldsymbol\mu$$ and the variance $$\mathbf a^{\mathsf T}\Sigma\,\mathbf a$$. This is the rule "squares and twice the products" for the variance of a sum, in one line. As no variance is negative, Σ can have no negative eigenvalue. *A table of numbers that breaks this rule is not a covariance matrix*, no matter who printed it.

**How much lies inside an ellipse.** For two numbers the hill can be made round, and then the ring between r and r + dr has the weight $$e^{-r^2/2}\,r\,dr$$. So

$$P(d > r) = e^{-r^2/2}$$

Inside d = 1 lie only 39 per cent, not 68, and inside d = 2 lie 86 per cent, not 95.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Start with z, one standard number for each source of luck. Everything normal is a mixture of such sources plus a constant. Mean, variance and covariance follow from the rules that you know. A slice means: some of the sources are now fixed, and the others are still open. And whenever a formula with $$\Sigma^{-1}$$ scares you, read it as "how many σ away, counted along the axes of the hill?"
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Two places at the same distance

**Asked.** In a street between tall houses a phone does not know exactly where it is. Its errors to the east and to the north are normal with the mean 0. Each has the variance 10 m², and because of the direction of the street they hang together, with the covariance 6 m². The phone shows a point. The bus stop lies 5 m east and 5 m north of it, the café 5 m east and 5 m south. Both are 7 m away. Where are you more likely to be?

**Plan.** The hill is tilted. Find its axes from the eigenvectors of Σ, and measure each place in σ along these axes. Then compare the densities.

**Work.** *The axes.*

$$\Sigma = \begin{pmatrix}10&6\\6&10\end{pmatrix}$$

Try the diagonals. Σ(1, 1) = (16, 16) = 16 · (1, 1), and Σ(1, −1) = (4, −4) = 4 · (1, −1). So the axes run to the north-east and to the south-east, and the standard deviations along them are √16 = 4 m and √4 = 2 m.

*The distances.* The bus stop (5, 5) lies on the long axis, 7.07 m away. In σ: d² = 50/16 = 3.1. The café (5, −5) lies on the short axis: d² = 50/4 = 12.5.

*The densities.* The factor in front is the same for both. So the ratio is

$$\frac{e^{-3.125/2}}{e^{-12.5/2}} = e^{4.69} = 109$$

The bus stop is about 100 times as likely.

{% include figure.html name="nd-street" caption="The ellipses with d = 1, 2 and 3. Both places are 7 metres from the point on the display. Measured in σ one of them is near, the other one far away." %}

**Close.** Check d² without the axes, with the inverse matrix. $$\Sigma^{-1} = \tfrac1{64}\bigl(\begin{smallmatrix}10&-6\\-6&10\end{smallmatrix}\bigr)$$, so for (5, 5): (250 − 300 + 250)/64 = 3.125. ✓ And for (5, −5): (250 + 300 + 250)/64 = 12.5. ✓ *"How far?" is a bad question if the errors have a direction. "How many σ?" is the good one.* A round circle on the map, as many apps draw it, throws away what the phone knows about the street.

### Example 2: Your move. A farm sorts eggs

The eggs of a farm weigh 62 g on the average with σ = 6 g, normally distributed. They are sold as S (below 53 g), M (53 to 63 g), L (63 to 73 g) and XL (above 73 g). A machine gives you Φ(−1.5) = 0.0668, Φ(0.167) = 0.566, Φ(1.833) = 0.967, Φ(0.842) = 0.80, Φ(−1.05) = 0.147, Φ(1.18) = 0.881 and Φ(−2.05) = 0.02.

- (a) Which share falls into each class?
- (b) From which weight on is an egg among the heaviest fifth?
- (c) A box holds ten eggs. How likely is it that their average is below 60 g?
- (d) You take two eggs. How likely is it that they differ by more than 10 g?
- (e) With better feed the mean goes up, and σ stays the same. Where must the mean be so that only 2 per cent are S?

<details class="check" markdown="1">
<summary>Part (a): the classes</summary>

The limits in σ: (53 − 62)/6 = −1.5, (63 − 62)/6 = 0.167, (73 − 62)/6 = 1.833.

S: 6.7 per cent. M: 0.566 − 0.067 = 50 per cent. L: 0.967 − 0.566 = 40 per cent. XL: 3.3 per cent.

</details>

<details class="check" markdown="1">
<summary>Part (b): the heaviest fifth</summary>

Backwards: z = 0.842, so 62 + 0.842 · 6 = 67.1 g.

</details>

<details class="check" markdown="1">
<summary>Part (c): the box</summary>

The average of ten has σ = 6/√10 = 1.90 g. So z = (60 − 62)/1.90 = −1.05, and the chance is 0.15. *For a single egg it would be 37 per cent.*

</details>

<details class="check" markdown="1">
<summary>Part (d): two eggs</summary>

The difference is normal with the mean 0 and σ = 6√2 = 8.49 g. 10/8.49 = 1.18, and both sides count: 2 · (1 − 0.881) = 0.24.

</details>

<details class="check" markdown="1">
<summary>Part (e): better feed</summary>

53 must lie 2.05σ below the mean: 53 + 2.05 · 6 = 65.3 g.

</details>

### Example 3: Off the usual path. All lamps are green

**Asked.** The control room of a ferry watches speed and fuel. From many trips it is known: both are normally distributed, and they hang together with ρ = 0.8, since who drives fast burns more. A lamp turns red if a value is more than 2σ from its mean. Today the speed is 1.8σ *below* its mean, and the fuel is 1.2σ *above* it. Is something wrong?

**The wrong turn.** "Both lamps are green. A value beyond −1.8 happens in 4 per cent of the trips, one beyond 1.2 in 12 per cent. That is not so rare. Carry on."

**What went wrong.** Each lamp looks at one shadow of the hill. The two together form a *box*. But the hill is a narrow ellipse, and in two corners of the box there is nothing. "Slow, and yet a lot of fuel" is such a corner.

**How to notice.** Ask what you would have expected of the second value after seeing the first. If the two normally go together and now go apart, a single limit for each is blind.

**The right way.** Take a slice. The speed is −1.8, so the fuel should be about 0.8 · (−1.8) = −1.44, with a scatter of only √(1 − 0.64) = 0.6. It is 1.2. That is

$$\frac{1.2-(-1.44)}{0.6} = 4.4$$

standard deviations away from what belongs to this speed. Or both together as one distance. For standardised numbers Σ has the rows (1, ρ) and (ρ, 1). Its inverse has the rows (1, −ρ) and (−ρ, 1), divided by 1 − ρ². So

$$\begin{aligned} d^2 &= \frac{z_1^2 - 2\rho z_1z_2+z_2^2}{1-\rho^2} \\[4pt] &= \frac{3.24+3.456+1.44}{0.36} = 22.6 \end{aligned}$$

The chance to be so far out or further is $$e^{-22.6/2}$$ = 0.000012, one trip in 80,000. *Something is wrong*: a dirty hull, a rope in the propeller, a leaking pipe.

{% include figure.html name="nd-lamps" caption="The square is the region in which both lamps are green. The ellipse with d = 2 is where the trips really lie. The point of today is inside the square and far outside the ellipse." %}

**Close.** Test the other direction: fast by 1.8σ with fuel up by 1.7σ. The lamps see it as worse than today, close to red twice. But d² = (3.24 − 4.896 + 2.89)/0.36 = 3.4, and $$e^{-1.7}$$ = 0.18. A trip in five is like that. *It is not the size of the numbers that is alarming but the combination.* The formula of the two steps agrees too: 1.8² + 4.4² = 3.24 + 19.36 = 22.6. ✓ First the surprise in the speed, then the surprise in the fuel, given the speed.

## What people get wrong

**Mixing up σ and σ².** $$\mathcal N(0, 4)$$ in a paper has σ = 2. The call gauss(0, 4) in a program has σ = 4. *How to notice:* draw a few numbers and look at how far they lie apart.

**Believing that everything is a bell.** Incomes, waiting times and sizes of towns are not. *How to notice:* count how many values lie beyond 3σ. With a bell it is 3 in 1,000. And look whether the two sides are alike.

**Taking a mixture for a sum.** If half of the values come from one bell and half from another, the result is not a bell. *How to notice:* is each value a sum of two things, or does it come from one of two groups?

**Reading 68 and 95 per cent off an ellipse.** In the plane the numbers are 39 and 86. *How to notice:* count the dimensions first.

**Checking each value alone.** *How to notice:* you have several limits and no covariance.

**Thinking that two bells make a joint bell.** X and Y can both be normal and yet lie on a cross or a bent line. *How to notice:* you have a correlation but no picture of the points. Draw it.

**Expecting the extreme to repeat itself.** From z = 2 in one number follows 2ρ in the other, not 2. *How to notice:* you use the slope of the long axis of the ellipse. The slice uses a flatter line.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. If the table in Step 1 is not enough, the values stand in the problem.

### Warm-up

**1.** In a marathon the finishers need 260 minutes on the average, with σ = 40 minutes. Say that it is a bell. (Φ(−2) = 0.023.)

- (a) Which share is faster than 220 minutes?
- (b) Which share needs between 220 and 300 minutes?
- (c) Which share finishes in under three hours?
- (d) Which time must you reach to be among the fastest tenth?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) z = −1: 1 − 0.841 = 0.16.

(b) From −1 to 1: 0.841 − 0.159 = 0.68.

(c) z = (180 − 260)/40 = −2: 0.023.

(d) z = −1.28: 260 − 1.28 · 40 = 209 minutes.

**Check.** (d) lies between (a) with 16 per cent and (c) with 2 per cent. ✓

**Answer:** (a) 0.16. (b) 0.68. (c) 0.023. (d) 209 minutes.

</details>

**2.** A small plane takes eight passengers with their bags. One of them weighs 78 kg on the average with σ = 15 kg, bag included. The limit for all eight is 700 kg. (Φ(1.79) = 0.963.)

- (a) How likely is it that eight strangers are too heavy?
- (b) Which limit would be passed only once in a thousand flights?
- (c) The next flight takes a rugby team. What does the calculation say about it?

<details class="check" markdown="1">
<summary>Solution</summary>

The sum has the mean 624 and σ = 15√8 = 42.4 kg.

(a) z = (700 − 624)/42.4 = 1.79: 0.037.

(b) 624 + 3.09 · 42.4 = 755 kg.

(c) Nothing. The eight are not independent draws from all passengers. What they have in common is just their weight. *Put them on the scales.*

**Check.** For a single passenger the limit is 700/8 = 87.5 kg, and that is only 0.63σ above the mean. Eight together are safer than one, since they balance each other. ✓

**Answer:** (a) 0.037. (b) 755 kg. (c) Nothing.

</details>

**3.** Which of these matrices are covariance matrices? For those that are, give the two σ, the correlation and a sketch of the ellipse.

- (a) (4, 0; 0, 9)
- (b) (4, −3; −3, 4)
- (c) (1, 2; 2, 1)
- (d) (4, 6; 6, 9)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes. σ = 2 and 3, ρ = 0. An ellipse along the axes, higher than it is wide.

(b) Yes. σ = 2 and 2, ρ = −¾. Tilted, falling to the right. The eigenvalues are 1 and 7.

(c) No. ρ would be 2. Or: the difference X − Y would have the variance 1 + 1 − 4 = −2.

(d) Yes, but only just. σ = 2 and 3, ρ = 1. The determinant is 0, the ellipse is a mere line, Y = 1.5X + constant. There is no density over the plane, since $$\Sigma^{-1}$$ does not exist.

**Check.** (b): the variance of X + Y is 4 + 4 − 6 = 2 and of X − Y it is 14. Along the diagonals that is half of it, 1 and 7. ✓

**Answer:** (a) Yes, ρ = 0. (b) Yes, ρ = −¾. (c) No. (d) Yes, ρ = 1, a line.

</details>

**4.** X and Y have a joint bell with the means 10 and 20 and Σ = (4, 3; 3, 9).

- (a) Find ρ.
- (b) You learn X = 14. What is the distribution of Y now?
- (c) You learn Y = 26 instead. What is the distribution of X?
- (d) In (b) and in (c) the news was 2σ above the mean. How far above its mean is the guess, in σ?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 3/(2 · 3) = ½.

(b) Mean 20 + ¾ · 4 = 23. Variance 9 · (1 − ¼) = 6.75, so σ = 2.6. A bell.

(c) Mean 10 + (3/9) · 6 = 12. Variance 4 · ¾ = 3, so σ = 1.7.

(d) (23 − 20)/3 = 1 and (12 − 10)/2 = 1. Both times half of it. *It works in both directions, so it cannot be a force that pulls anything back. It is only that the news is not perfect.*

**Check.** The slope ¾ in (b) is the covariance divided by the variance of the known number, 3/4. In (c) it is 3/9. ✓

**Answer:** (a) ½. (b) $$\mathcal N(23, 6.75)$$. (c) $$\mathcal N(12, 3)$$. (d) 1σ each.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) If X and Y are normal, then X + Y is normal.
- (b) If X and Y have a joint bell and the covariance 0, they are independent.
- (c) 68 per cent of all points of a joint bell in the plane lie within d = 1.
- (d) X + Y and X − Y are independent if X and Y are independent normal numbers with the same σ.
- (e) The matrix Σ has only positive entries.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False without more. Let X be standard and let a coin decide whether Y = X or Y = −X. Y is standard too, but X + Y is exactly 0 in half of the cases. With a joint bell it is true.

(b) True. With ρ = 0 the matrix is diagonal, and the density falls apart into two factors.

(c) False: 39 per cent.

(d) True. The covariance is Var(X) − Var(Y) = 0, and both are weighted sums of the same sources, so they have a joint bell. The round hill has been turned by 45 degrees.

(e) False. Covariances may be negative. Only the diagonal cannot.

**Check.** (c): 1 − $$e^{-1/2}$$ = 0.393. ✓

**Answer:** True: (b), (d). False: (a), (c), (e).

</details>

### In the wild

**6.** A village lives on wind and sun. In a day the wind brings 100 units with σ = 40, the sun 80 with σ = 30. When the wind blows, the sun often hides: ρ = −0.4. Say that it is a joint bell. The village needs 100 units a day. (Φ(−2.04) = 0.021, Φ(−1.6) = 0.055, Φ(−1.36) = 0.087, Φ(−0.87) = 0.19.)

- (a) How likely is it that a day brings too little?
- (b) What would it be with ρ = 0, and with ρ = +0.4?
- (c) The forecast says that the wind will bring only 20 units tomorrow. What do you expect from the sun, and how likely is a shortage?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum of two numbers that hang together, then a slice.

(a) Mean 180. Variance 1600 + 900 − 2 · 0.4 · 40 · 30 = 1540, so σ = 39.2. z = −80/39.2 = −2.04: 0.021. *About one day in 48.*

(b) With ρ = 0: σ = 50, z = −1.6, 0.055. With +0.4: σ = √3460 = 58.8, z = −1.36, 0.087. *What hangs together negatively is worth more than its average.*

(c) The wind lies 2σ below its mean. So the sun is expected 0.8σ above: 80 + 0.8 · 30 = 104, with σ = 30√0.84 = 27.5. Together 124. z = (100 − 124)/27.5 = −0.87: 0.19.

**Check.** Without the link the sun would be expected at 80, and 20 + 80 = 100 would be just enough in half of the cases. With it the shortage is less likely. ✓

**Answer:** (a) 0.021. (b) 0.055 and 0.087. (c) 104, 0.19.

</details>

**7.** A bathing lake has 20 °C on the average on a day in July, with σ = 3. A cheap sensor adds an error with the mean 0 and σ = 2, independent of the temperature. Both are bells. Today it shows 26 °C.

- (a) Write the true temperature X and the reading Y = X + error as a joint bell. Find Σ.
- (b) What is the best guess for X, and how sure is it?
- (c) How does the guess change if the sensor is very good? And if it is very bad?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** You know Y and want X. That is a slice of the joint bell, in the direction that is not given.

(a) Var(X) = 9, Var(Y) = 9 + 4 = 13, Cov(X, Y) = Var(X) = 9. Σ = (9, 9; 9, 13).

(b) 20 + (9/13) · 6 = 24.2 °C. Variance 9 − 81/13 = 2.77, so σ = 1.7. *That is better than the sensor alone with its 2.*

(c) With an error variance e the factor is 9/(9 + e). For e near 0 believe the sensor, for a very large e stay with 20.

**Check.** 24.2 as an average with weights: (4 · 20 + 9 · 26)/13 = 314/13 = 24.2. The weights are 1/9 and 1/4, enlarged by 36. It is the rule of the two measurements from Stage 13. ✓

**Answer:** (a) (9, 9; 9, 13). (b) 24.2 °C, σ = 1.7. (c) The factor goes to 1 or to 0.

</details>

**8.** A drill misses the marked point by independent normal errors to the right and upwards, each with σ = 0.1 mm.

- (a) How likely is a miss of more than 0.2 mm in total?
- (b) Which distance is passed only once in a hundred holes?
- (c) Another inspector uses a square: each error at most 0.2 mm. What share passes there? (Φ(2) = 0.977.)
- (d) Where do most of the holes lie: at distances up to 0.05 mm, or between 0.075 and 0.125?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two independent errors with the same σ: a round hill. So ask for d, and use $$e^{-d^2/2}$$.

(a) d = 2: $$e^{-2}$$ = 0.135.

(b) $$e^{-d^2/2}$$ = 0.01 gives d = √(2 ln 100) = 3.03, so 0.30 mm.

(c) (0.977 − 0.023)² = 0.954² = 0.91. More than the 0.865 in the circle, since the square has corners.

(d) Up to d = 0.5: 1 − $$e^{-0.125}$$ = 0.12. From 0.75 to 1.25: $$e^{-0.281}-e^{-0.781}$$ = 0.755 − 0.458 = 0.30. *The marked point is the most likely single place, but a ring has more room.*

**Check.** The circle lies inside the square, so (c) must be larger than 1 − (a). ✓

**Answer:** (a) 0.135. (b) 0.30 mm. (c) 0.91. (d) In the ring, 0.30 against 0.12.

</details>

**9.** From the table of Daniels, measured on 4,063 men: chest 98.6 ± 6.2 cm, "average" from 96.95 to 100.95, counted 1,023. Trunk (once around, lengthwise) 164.6 ± 7.3 cm, "average" from 162.95 to 166.95, counted 1,093. (Φ(−0.266) = 0.395, Φ(0.379) = 0.648, Φ(−0.226) = 0.411, Φ(0.322) = 0.626, Φ(−0.363) = 0.358, Φ(0.459) = 0.677.)

- (a) How many men does the bell promise for the chest? And for the trunk?
- (b) A count of n men with the share p scatters by √(np(1 − p)). Which of the two results is suspicious?
- (c) The limits were set in whole centimetres. Which misprint of a single digit in one of the two limits would explain it? Is there only one candidate?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two limits, one bell, a share. The counted number is a test.

(a) Chest: 0.648 − 0.395 = 0.253, so 1,028. Trunk: 0.626 − 0.411 = 0.215, so 874.

(b) The scatter is about √(4063 · 0.25 · 0.75) = 28. The chest is off by 5, that is nothing. The trunk is off by 219, about 8 times the scatter. *That is no chance.*

(c) If the lower limit was 161.95, the share is 0.626 − 0.358 = 0.268, so 1,089. Counted were 1,093. If instead the upper limit was 167.95, the share is 0.677 − 0.411 = 0.266, so 1,081. That fits too, since the scatter is 28. *The table probably has one digit wrong, but the count cannot tell you which one.*

**Check.** The corrected range is 5 cm wide. 0.6 · 7.3 = 4.4, and Daniels says that he rounded the ranges and made them a little wider. ✓

**Answer:** (a) 1,028 and 874. (b) The trunk. (c) 161.95 in place of 162.95, or 167.95 in place of 166.95.

</details>

**10.** In a sports club the men are 178 cm tall with σ = 7, the women 165 cm with σ = 6.5, both bells. There are as many men as women. (Φ(3.08) = 0.999.)

- (a) Which share of the members is taller than 185 cm?
- (b) Find the mean and the variance of the height of all members.
- (c) Somebody uses one bell with these two numbers. What does it say for (a)? (Φ(1.44) = 0.925.)
- (d) At a circus evening a man from the club stands on the shoulders of his wife, also a member. Is the sum of the two heights a bell? What must you know?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two groups under one roof are a *mixture*: add the densities, each with ½. In (d) two numbers are added.

(a) Men: z = 1, so 0.159. Women: z = 20/6.5 = 3.08, so 0.001. Half and half: 0.080.

(b) Mean 171.5. Variance: the average of 49 and 42.25 is 45.6, plus the variance of the two means, 6.5² = 42.25. Together 87.9, so σ = 9.4.

(c) z = 13.5/9.4 = 1.44: 0.075. Close here, but further out it goes wrong. For more than 195 cm the mixture gives about 0.004, the single bell 0.006.

(d) Yes, if the pairs form a joint bell. Its σ depends on whether tall people marry tall people: you need the covariance.

**Check.** (b) by averages: E(X²) = ½(178² + 49 + 165² + 42.25) = 29500.1, minus 171.5² = 29412.25 gives 87.9. ✓

**Answer:** (a) 0.080. (b) 171.5 and 87.9. (c) 0.075. (d) Yes with a joint bell; the covariance.

</details>

### Stretch

**11.** The village of Problem 6 may choose. Each unit of money buys either wind or sun, and both bring the same on the average. Per unit of money the covariance matrix is Σ = (16, −4.8; −4.8, 9). It invests the share w in wind and 1 − w in sun.

- (a) Write the variance of the yield as a function of w.
- (b) For which w is it smallest, and how small?
- (c) Compare with "all in sun", which looks like the safest single choice.
- (d) Show for n sources: the weights with the smallest variance are in proportion to $$\Sigma^{-1}\mathbf 1$$, where **1** is the vector of ones.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 16w² + 9(1 − w)² − 9.6w(1 − w) = 34.6w² − 27.6w + 9.

(b) 69.2w = 27.6, so w = 0.40. The variance is 9 − 27.6²/(4 · 34.6) = 3.5.

(c) All in sun: 9. *Adding the wilder source makes the whole calmer*, since it has its bad days at other times. σ falls from 3 to 1.9.

(d) Minimise $$\mathbf w^{\mathsf T}\Sigma\mathbf w$$ under the constraint $$\mathbf 1^{\mathsf T}\mathbf w = 1$$. With a price λ for the constraint: 2Σ**w** = λ**1**, so **w** = ½λ$$\Sigma^{-1}\mathbf 1$$. It is a lowest place, since no variance is negative and the bowl opens upwards. But look at the signs. With the variances 1 and 9 and the covariance 2.7 the weights are in proportion to 6.3 and −1.7. Nobody can buy a negative amount of wind. Then leave the second source out.

**Check.** The inverse has the rows (9, 4.8) and (4.8, 16), up to a factor. Their sums are 13.8 and 20.8, and 13.8/34.6 = 0.40. ✓

**Answer:** (b) w = 0.40, variance 3.5. (c) Against 9.

</details>

**12.** A small colour picture of 32 by 32 dots has 3,072 numbers. Fill it with independent standard normal numbers.

- (a) What are the mean and the variance of the squared length d² of this vector? (E(z⁴) = 3.)
- (b) So how long is the vector, and how much does the length scatter?
- (c) Make a second picture in the same way. How far apart are the two, and what is the angle between them, roughly?
- (d) What would the picture in the middle of the hill look like, the one with the largest density? Will you ever see it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) E(z²) = 1 and Var(z²) = 3 − 1 = 2. For the sum: mean 3,072, variance 6,144.

(b) d² = 3072 ± 78. The length is about √3072 = 55.4. By the linear approximation its scatter is 78/(2 · 55.4) = 0.71. *All these pictures have practically the same length.*

(c) The difference has the variance 2 in each number, so the distance is √6144 = 78. The two lengths and the distance fulfil 55.4² + 55.4² = 78.4². So the angle is about 90 degrees.

(d) All numbers 0: an evenly grey area. Nobody will ever see it. *The most likely picture is not a typical one.*

**Check.** For n = 1 the same formulas would give the length 1 ± 0.7, roughly the bell itself. ✓

**Answer:** (a) 3,072 and 6,144. (b) 55.4 ± 0.7. (c) 78, about 90 degrees. (d) Grey, never.

</details>

**13.** A walker takes three independent standard normal steps on a line: $$X_1 = Z_1$$, $$X_2 = X_1+Z_2$$, $$X_3 = X_2+Z_3$$.

- (a) Find the covariance matrix of the three positions.
- (b) Check that its inverse is (2, −1, 0; −1, 2, −1; 0, −1, 1).
- (c) The covariance of $$X_1$$ and $$X_3$$ is not 0, but the entry in the inverse is. What does the 0 say?
- (d) You know $$X_1$$ = 0 and $$X_3$$ = 2. What do you know about $$X_2$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$X_1$$ is part of all three, so all covariances with it are 1. $$\mathrm{Var}(X_2)$$ = 2, $$\mathrm{Cov}(X_2,X_3)$$ = 2, $$\mathrm{Var}(X_3)$$ = 3. Σ = (1, 1, 1; 1, 2, 2; 1, 2, 3).

(b) First row of Σ times the columns of the inverse: 2 − 1 + 0 = 1, −1 + 2 − 1 = 0, 0 − 1 + 1 = 0. The others in the same way.

(c) The density is $$e^{-\frac12\left(z_1^2+z_2^2+z_3^2\right)}$$ with $$z_1=x_1$$, $$z_2=x_2-x_1$$, $$z_3=x_3-x_2$$. No product $$x_1x_3$$ appears in it. So if $$x_2$$ is fixed, it falls apart into a part with $$x_1$$ and a part with $$x_3$$: *given the present, past and future are independent.* Σ shows what hangs together at all, $$\Sigma^{-1}$$ what hangs together directly.

(d) From the density: $$e^{-\frac12(x_2^2+(2-x_2)^2)} = e^{-(x_2-1)^2-1}$$. A bell with the mean 1 and the variance ½.

**Check.** (d) in words: halfway between, and surer than one step alone, since both sides hold it. ✓

**Answer:** (a) (1, 1, 1; 1, 2, 2; 1, 2, 3). (c) Independent, given $$X_2$$. (d) $$\mathcal N(1,\tfrac12)$$.

</details>

## In a paper

Jonathan Ho, Ajay Jain and Pieter Abbeel, "Denoising diffusion probabilistic models", *Advances in Neural Information Processing Systems* 33, 2020. The machine of this paper paints pictures of faces and rooms that do not exist. It begins with a picture of pure noise and makes it a little less noisy, a thousand times. How does it learn that? By watching the opposite. Take a real picture and add a little noise again and again, "until signal is destroyed". Every step of this is a bell curve, and you can work out all of it by hand.

**Count along.** A picture is a vector **x** with one number for each dot and colour. One step takes the picture $$\mathbf x_{t-1}$$, shrinks it a little, and adds noise. In the paper it stands like this:

$$q(\mathbf x_t\mid\mathbf x_{t-1}) = \mathcal N\bigl(\mathbf x_t;\ \sqrt{1-\beta_t}\,\mathbf x_{t-1},\ \beta_t\mathbf I\bigr)$$

Read it from the inside. It is a normal distribution for $$\mathbf x_t$$. Its mean is the old picture times $$\sqrt{1-\beta_t}$$. Its covariance matrix is $$\beta_t$$ times the unit matrix, so each dot gets its own noise with the variance $$\beta_t$$, independent of all others. For a single dot it says no more than

$$x_t = \sqrt{1-\beta_t}\;x_{t-1} + \sqrt{\beta_t}\;Z$$

You know this line. It is the recipe of Step 3. There are 1,000 steps, and $$\beta_t$$ grows evenly from 0.0001 to 0.02. For short they write $$\alpha_t = 1-\beta_t$$.

**Work it.**

- (a) Let the numbers of the picture have the variance 1. What is the variance after one step? And what would become of it after 1,000 steps if somebody left out the factor $$\sqrt{1-\beta_t}$$?
- (b) Put two steps into one. Show that $$x_2$$ is $$\sqrt{\alpha_1\alpha_2}\,x_0$$ plus noise with the variance $$1-\alpha_1\alpha_2$$.
- (c) With $$\bar\alpha_t = \alpha_1\alpha_2\cdots\alpha_t$$ the same holds for t steps. How much of the picture is left after 1,000? *Hint: ln(1 − β) is about −β.*
- (d) Now backwards. Let $$\bar\alpha_{t-1}=0.5$$ and $$\alpha_t=0.8$$. Somebody tells you the original $$x_0$$ and the noisy $$x_t$$. What is the distribution of $$x_{t-1}$$? *Hint: it is a slice.*

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (1 − β) · 1 + β = 1. *It stays 1 for ever.* That is what the factor is for. Without it the variance would be 1 plus the sum of all β: 1 + 1000 · 0.01005 = 11.05.

(b) $$x_2 = \sqrt{\alpha_2}\bigl(\sqrt{\alpha_1}\,x_0+\sqrt{1-\alpha_1}\,Z_1\bigr)+\sqrt{1-\alpha_2}\,Z_2$$. The two noises are independent, so their variances add: $$\alpha_2(1-\alpha_1)+1-\alpha_2 = 1-\alpha_1\alpha_2$$.

(c) The logarithm of $$\bar\alpha$$ is about −10.05, so $$\bar\alpha$$ is about $$e^{-10.05}$$ = 0.00004. The picture is multiplied by its root, 0.006. *Less than one per cent of it is left under full noise.* After 260 steps it is half and half.

(d) Before the step, $$x_{t-1}$$ has the mean $$\sqrt{0.5}\,x_0$$ = 0.707x₀ and the variance 0.5. The step gives $$x_t$$ the mean 0.632x₀, the variance 0.8 · 0.5 + 0.2 = 0.6, and the covariance with $$x_{t-1}$$ is √0.8 · 0.5 = 0.447. The slope of the slice is 0.447/0.6 = 0.745:

$$\begin{aligned} \text{mean} &= 0.707x_0 + 0.745\,(x_t - 0.632x_0) \\[4pt] &= 0.236\,x_0+0.745\,x_t \\[4pt] \text{variance} &= 0.5 - \frac{0.447^2}{0.6} = 0.167 \end{aligned}$$

</details>

Formula (7) of the paper gives the same for (d): the factors are $$\frac{\sqrt{\bar\alpha_{t-1}}\,\beta_t}{1-\bar\alpha_t}$$ = 0.707 · 0.2/0.6 = 0.236 and $$\frac{\sqrt{\alpha_t}\,(1-\bar\alpha_{t-1})}{1-\bar\alpha_t}$$ = 0.894 · 0.5/0.6 = 0.745, and the variance is $$\frac{1-\bar\alpha_{t-1}}{1-\bar\alpha_t}\,\beta_t$$ = (0.5/0.6) · 0.2 = 0.167. ✓ *What fills an appendix in many papers is the slice of a tilted hill.*

**What came out.** When it paints, the machine does not know $$x_0$$, of course. That is the only thing it has to learn: to guess from the noisy picture which noise was added. Since (b) goes from the original to any step in one leap, there are examples without end: take a picture, choose t, add noise, let it guess, compare. Then it walks back from pure noise in 1,000 small slices.

**Read closely.** Three things.

*Why a thousand small steps?* Each step back is *taken* to be a bell. The authors give the reason in half a sentence: "because both processes have the same functional form when $$\beta_t$$ are small". Without small steps it is wrong. Think of a world in which every picture is one dot, either black (−1) or white (+1). Add so much noise in a single step that you can hardly tell them apart, and ask what it was before. The answer is not a bell but two spikes: black or white. After one *small* step the answer is a narrow bell around the value that you see.

{% include figure.html name="nd-back" caption="You see the value 0.3 and ask where it came from. On the left there was one giant step from black or white, on the right one small step in the middle of the noise. Only the right answer looks like a bell." %}

*An experiment that could not decide.* For the scatter of a step back the authors tried $$\beta_t$$ and the value from (d), $$\frac{1-\bar\alpha_{t-1}}{1-\bar\alpha_t}\beta_t$$, and both "had similar results". Compute the ratio of the two: it is 0.45 for t = 2, 0.85 for t = 10, and from t = 100 on more than 0.98. *In nine steps out of ten they tried nearly the same number twice.*

*A weight that was thrown away.* The theory says that the errors of the guess should count with the weight $$\frac{\beta_t}{2\alpha_t(1-\bar\alpha_t)}$$ (for the first choice above). That is 0.5 at t = 1 and 0.0055 at t = 500, ninety times less. The authors leave all weights out, and the pictures get much better. They say so openly: this puts less weight on the terms "corresponding to small t", where only a trace of noise has to be removed. *A formula that is right for one aim need not be right for another.*

**Four things for a reader.** First, read $$\mathcal N(\mathbf x;\,\cdot\,,\,\cdot\,)$$ from the inside: which variable, which mean, which covariance. And remember that the last one is a variance. Second, $$\beta\mathbf I$$ says "independent and equally strong in every place". Ask whether that is true for your data. Third, when a paper puts several normal steps into one, check three things: the factor in front of the mean, the sum of the variances, and that the noises are independent. The shape takes care of itself. Fourth, look for the word "small". It often carries the whole argument.

## In code

Optional. Nothing later depends on it.

Is it possible to imitate the pilots? Give each man one source of luck that all his ten measures share, and one of its own for each. Then check the ellipses and the schedule of the paper.

```python
import random
from math import exp, prod, sqrt


def person(rho, n=10):
    """n standard numbers that share one source: correlation rho."""
    common = random.gauss(0, 1)
    return [sqrt(rho) * common + sqrt(1 - rho) * random.gauss(0, 1)
            for _ in range(n)]


def hurdles(rho, men=4063, limit=0.33):
    """How many are still about average after 1, 2, ... 10 measures?"""
    left = [person(rho) for _ in range(men)]
    counts = []
    for k in range(10):
        left = [one for one in left if abs(one[k]) < limit]
        counts.append(len(left))
    return counts


def keep(t, first=1e-4, last=0.02, steps=1000):
    """The share of the picture's variance that is left after t steps."""
    return prod(1 - first - (last - first) * i / (steps - 1)
                for i in range(t))


if __name__ == "__main__":
    random.seed(1950)
    seen = (1055, 302, 143, 73, 28, 12, 6, 3, 2, 0)
    print("Daniels", *(f"{n:4}" for n in seen))
    for rho in (0.0, 0.3, 0.6):
        print(f"rho {rho}", *(f"{n:4}" for n in hurdles(rho)))
    pairs = [person(0.6, 2) for _ in range(200_000)]
    for r in (1, 2):
        inside = sum((x * x - 1.2 * x * y + y * y) / 0.64 < r * r
                     for x, y in pairs) / len(pairs)
        print(f"inside d = {r}: {inside:.3f}, formula {1 - exp(-r*r/2):.3f}")
    for t in (1, 100, 260, 1000):
        print(f"step {t:4}: picture times {sqrt(keep(t)):.4f},",
              f"noise times {sqrt(1 - keep(t)):.4f}")
```

It prints:

```text
Daniels 1055  302  143   73   28   12    6    3    2    0
rho 0.0 1074  302   67   20    3    0    0    0    0    0
rho 0.3 1006  275   69   22    8    2    1    0    0    0
rho 0.6 1057  320   99   26    8    2    0    0    0    0
inside d = 1: 0.395, formula 0.393
inside d = 2: 0.865, formula 0.865
step    1: picture times 0.9999, noise times 0.0100
step  100: picture times 0.9471, noise times 0.3209
step  260: picture times 0.7054, noise times 0.7088
step 1000: picture times 0.0064, noise times 1.0000
```

The more the measures hang together, the slower the group shrinks. But even with ρ = 0.6 between all of them nobody, or hardly anybody, is left at the end. (Try other numbers in random.seed.)

**Your turn.** In the world with one black or white dot, the best guess can be calculated: from $$x_t$$ the average of $$x_0$$ is $$\tanh\bigl(\sqrt{\bar\alpha_t}\,x_t/(1-\bar\alpha_t)\bigr)$$. (It is Bayes' rule with two bells.) From it follows the average noise. Begin with a standard normal number and walk back with the rule of the paper,

$$\begin{aligned} x_{t-1} = {}&\frac1{\sqrt{\alpha_t}}\Bigl(x_t-\frac{\beta_t}{\sqrt{1-\bar\alpha_t}}\cdot\text{noise}\Bigr) \\[4pt] &+\sqrt{\beta_t}\,Z, \end{aligned}$$

without the Z in the last step. Where do you arrive?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from math import tanh


def walk_back(steps=1000, first=1e-4, last=0.02):
    """From pure noise back to one dot, with the true average noise."""
    x, left = random.gauss(0, 1), keep(steps)
    for t in range(steps, 0, -1):
        beta = first + (last - first) * (t - 1) / (steps - 1)
        guess = tanh(sqrt(left) * x / (1 - left))
        noise = (x - sqrt(left) * guess) / sqrt(1 - left)
        x = (x - beta / sqrt(1 - left) * noise) / sqrt(1 - beta)
        if t > 1:
            x += sqrt(beta) * random.gauss(0, 1)
        left /= 1 - beta
    return x


dots = [walk_back() for _ in range(1000)]
for name, a, b in (("black", -1.1, -0.9), ("white", 0.9, 1.1)):
    print(name, sum(a < x < b for x in dots))
print("in between", sum(abs(x) < 0.9 for x in dots))
```

```text
black 516
white 484
in between 0
```

*From pure noise, black and white in equal numbers, and nothing in between.* The machine of the paper does the same with faces. It only has to learn the guess, since nobody can calculate it there.

</details>
